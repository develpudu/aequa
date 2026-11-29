# PLAN.md – Plan Maestro de Desarrollo de Aequa

> **Estado:** Borrador para revisión y aprobación del Tech Lead. **No iniciar implementación hasta aprobación explícita.**  
> **Stack:** Go (`GOOS=js GOARCH=wasm` + `syumai/workers` + `templ`) + HTMX + Alpine.js + Tailwind CSS + Cloudflare (Workers, D1, R2, Cron Triggers, Turnstile)

---

## 1. Visión y Contexto del Producto

**Aequa** (*"Tu práctica en equilibrio"*) es un SaaS minimalista para psicólogos independientes y pequeños consultorios en Argentina, 100% en español rioplatense. Resuelve la gestión integral del consultorio sin sobrecarga visual:
1. **Agenda inteligente:** turnos simples, recurrentes, excepciones puntuales y cambios semi-permanentes.
2. **Pacientes e historial clínico:** ficha completa, notas clínicas cifradas vinculadas a turnos y documentos adjuntos, cumpliendo la **Ley 25.326** (Argentina).
3. **Finanzas claras:** ingresos, egresos, estado de pagos por turno y resumen mensual.
4. **Recordatorios automáticos:** emails configurables con link de confirmación/reprogramación para el paciente.
5. **Ecosistema:** sincronización con Google Calendar (Fase 5) y suscripciones con Mercado Pago / Stripe (Fase 6).

---

## 2. Decisiones Técnicas y Aclaraciones Críticas

### 2.1 Cloudflare D1 (SQLite) vs. PostgreSQL + Hyperdrive
- **Cloudflare D1** es **SQLite serverless** en el edge (no PostgreSQL) y se conecta directamente mediante el binding nativo en `syumai/workers/cloudflare/d1` (`database/sql`), sin necesidad de **Hyperdrive** (que aplica solo a PostgreSQL/MySQL externos).
- **Implicancias en el diseño:**
  - IDs UUIDv7 almacenados como `TEXT`.
  - Fechas almacenadas en UTC ISO-8601 (`TEXT`) + timezone del profesional (`America/Argentina/Buenos_Aires`) para cálculos locales.
  - Valores monetarios almacenados en centavos (`INTEGER`) para evitar errores de punto flotante.
  - **Aislamiento multi-tenant:** al no existir Row Level Security (RLS) en SQLite, **toda query SQL** en `internal/db/queries` debe exigir `psychologist_id = ?` en el `WHERE` y validarse en tests de integración.
  - El uso de interfaces Repository en Go permitirá migrar a PostgreSQL + Hyperdrive en el futuro sin reescribir handlers ni vistas.

### 2.2 Go en Cloudflare Workers (Wasm)
- Se usará **Go estándar (`GOOS=js GOARCH=wasm`)** con [`github.com/syumai/workers`](https://github.com/syumai/workers) y **`templ`** para vistas HTML/HTMX.
- **Por qué `templ` y no `html/template`:** `templ` compila los templates a funciones Go tipadas sin usar `reflect` en runtime, lo que reduce el tamaño del binario `.wasm` y mejora los tiempos de cold start y ejecución en Workers.
- **Criptografía y límites de CPU en Workers:** El hashing de contraseñas debe calibrarse para no exceder el presupuesto de CPU de Workers (usar WebCrypto `PBKDF2-SHA256` nativo vía binding V8 o parámetros de `Argon2id` validados bajo el plan Workers Paid).

---

## 3. Arquitectura del Sistema

```mermaid
flowchart LR
    U["Navegador (HTMX + Alpine.js + CSS Themes)"] -->|HTTPS + Turnstile| CF["Cloudflare Edge / WAF"]
    CF -->|Static Assets| AS["Assets (CSS, HTMX, Alpine, Icons)"]
    CF -->|HTTP Request| W["Cloudflare Worker (Go Wasm + syumai/workers + templ)"]
    W -->|database/sql| D1[("Cloudflare D1 (SQLite)")]
    W -->|R2 Binding| R2[("Cloudflare R2 (Docs/PDFs)")]
    W -->|HTTP Fetch| EM["Resend / Email API"]
    W -->|HTTP Fetch| GC["Google Calendar API (Fase 5)"]
    W -->|HTTP Fetch| MP["Mercado Pago / Stripe (Fase 6)"]
    CRON["Cloudflare Cron Triggers"] -->|Scheduled Event| W
```

### 3.1 Sistema de Diseño Multi-Tema (Extensible)
Implementado mediante CSS Custom Properties en `assets/css/themes.css` y atributo `<html data-theme="...">` controlado por la preferencia del usuario (`psychologists.theme_preference`) y previsualizable en vivo con Alpine.js:

| Token CSS | `sage-mineral` (Default) | `deep-indigo` |
|---|---|---|
| `--bg-canvas` | `#F8F9FA` | `#FAFAFC` |
| `--bg-surface` | `#FFFFFF` | `#FFFFFF` |
| `--color-primary` | `#2A4B40` | `#2D3A56` |
| `--color-accent` | `#5E8C77` | `#6366F1` |
| `--text-primary` | `#1E2421` | `#121826` |
| `--text-muted` | `#5C6660` | `#5A6275` |
| `--border-subtle` | `#E4E7E5` | `#E5E7EB` |

Para sumar nuevas paletas en el futuro solo se agrega una entrada en `internal/ui/themes.go` y su bloque `[data-theme="nombre"]` en `themes.css`.

---

## 4. Modelo de Datos Completo (Cloudflare D1)

### 4.1 Diagrama Entidad-Relación
```mermaid
erDiagram
    psychologists ||--o{ sessions : has
    psychologists ||--o{ patients : manages
    psychologists ||--o{ recurrence_rules : defines
    psychologists ||--o{ appointments : schedules
    psychologists ||--o{ clinical_notes : writes
    psychologists ||--o{ transactions : records
    psychologists ||--o{ audit_logs : generates
    patients ||--o{ recurrence_rules : has
    patients ||--o{ appointments : attends
    patients ||--o{ clinical_notes : owns
    patients ||--o{ patient_documents : stores
    recurrence_rules ||--o{ appointments : materializes
    appointments ||--o| clinical_notes : links
    appointments ||--o{ transactions : settles
    appointments ||--o{ reminder_jobs : triggers
```

### 4.2 Esquema SQL Inicial (`migrations/0001_init.sql` y evoluciones)
- **`psychologists`**: `id`, `email` (UNIQUE), `password_hash`, `full_name`, `license_number`, `timezone`, `theme_preference`, `default_session_duration_min`, `default_session_price_cents`, `currency`, `reschedule_min_hours`, `plan_tier`, `trial_ends_at`, `onboarding_completed_at`, `created_at`, `updated_at`.
- **`sessions`**: `id`, `psychologist_id`, `token_hash` (UNIQUE), `expires_at`, `ip_address`, `user_agent`, `created_at`.
- **`password_reset_tokens`**: `id`, `psychologist_id`, `token_hash` (UNIQUE), `expires_at`, `used_at`, `created_at`.
- **`patients`**: `id`, `psychologist_id`, `full_name`, `email`, `phone`, `dni`, `birth_date`, `emergency_contact`, `default_fee_cents`, `status` (`active` | `archived`), `consent_signed_at`, `created_at`, `updated_at`.
- **`recurrence_rules`**: `id`, `psychologist_id`, `patient_id`, `frequency` (`weekly` | `biweekly` | `monthly`), `day_of_week`, `start_time_local`, `duration_min`, `starts_on`, `ends_on`, `is_active`, `created_at`.
- **`appointments`**: `id`, `psychologist_id`, `patient_id`, `recurrence_rule_id`, `original_starts_at`, `starts_at`, `ends_at`, `modality` (`in_person` | `online`), `status` (`scheduled` | `confirmed` | `completed` | `cancelled` | `no_show`), `is_exception`, `cancellation_reason`, `public_token_hash`, `google_event_id`, `created_at`, `updated_at`.
- **`appointment_history`** (Fase 5): `id`, `appointment_id`, `psychologist_id`, `changed_by`, `action`, `previous_starts_at`, `new_starts_at`, `created_at`.
- **`clinical_notes`**: `id`, `psychologist_id`, `patient_id`, `appointment_id`, `title`, `content_ciphertext` (AES-256-GCM), `content_nonce`, `key_version`, `created_at`, `updated_at`.
- **`patient_documents`**: `id`, `psychologist_id`, `patient_id`, `r2_key`, `filename`, `mime_type`, `size_bytes`, `created_at`.
- **`transactions`**: `id`, `psychologist_id`, `patient_id`, `appointment_id`, `type` (`income` | `expense`), `category`, `amount_cents`, `currency`, `payment_method`, `status` (`paid` | `pending`), `occurred_on`, `description`, `created_at`.
- **`reminder_configs` & `reminder_jobs`**: preferencias de recordatorio y cola idempotente (`appointment_id`, `channel`, `scheduled_for`, `sent_at`, `status`).
- **`calendar_integrations`** (Fase 5): `id`, `psychologist_id`, `provider`, `access_token_enc`, `refresh_token_enc`, `expires_at`, `calendar_id`, `sync_token`, `updated_at`.
- **`subscriptions`** (Fase 6): `id`, `psychologist_id`, `provider` (`mercadopago` | `stripe`), `external_id`, `status`, `current_period_end`, `created_at`, `updated_at`.
- **`audit_logs`**: `id`, `psychologist_id`, `actor_type`, `action`, `resource_type`, `resource_id`, `ip_address`, `created_at`.

---

## 5. Estructura de Carpetas

```text
Aequa/
├── cmd/worker/main.go               # Entrypoint syumai/workers (HTTP + Cron)
├── internal/
│   ├── config/                      # Variables de entorno y bindings Cloudflare
│   ├── crypto/                      # AES-256-GCM, HMAC, hashing de sesiones/passwords
│   ├── db/
│   │   ├── migrations/              # SQL migraciones para wrangler d1
│   │   └── queries/                 # Repositorios por dominio
│   ├── middleware/                  # Auth, CSRF, Headers seguridad, Audit, RateLimit
│   ├── domain/
│   │   ├── auth/                    # Registro, login, reset, onboarding
│   │   ├── agenda/                  # Turnos, motor de recurrencia y excepciones
│   │   ├── patients/                # Pacientes + documentos R2
│   │   ├── notes/                   # Notas clínicas cifradas
│   │   ├── finance/                 # Ingresos, egresos, pagos y reportes
│   │   ├── reminders/               # Cron dispatcher, Resend, link público
│   │   ├── integrations/            # Google Calendar OAuth2 + Sync (Fase 5)
│   │   └── billing/                 # Mercado Pago + Stripe + Planes (Fase 6)
│   └── ui/
│       ├── layouts/                 # Base, AppShell (Sidebar+Topbar), Auth
│       ├── components/              # Botones, Modales, Calendario, Toasts
│       ├── pages/                   # Páginas completas y fragmentos HTMX
│       └── themes.go                # Definición de paletas disponibles
├── assets/
│   ├── css/                         # input.css, themes.css, app.css (compilado)
│   └── js/                          # htmx.min.js, alpine.min.js (vendored)
├── wrangler.toml                    # Config Workers, D1, R2, Cron, Assets, Envs
├── Makefile                         # Comandos dev, build, migrate, test, deploy
├── go.mod
└── PLAN.md
```

---

## 6. Plan Detallado por Fases (End-to-End)

### Fase 0 – Fundamentos e Infraestructura Cloudflare
1. Inicializar módulo Go (`go.mod`) con `github.com/syumai/workers` y `github.com/a-h/templ`.
2. Configurar `wrangler.toml` con entornos `dev`, `staging` y `production`, bindings `DB` (D1), `BUCKET` (R2), `[assets]` estáticos y `[triggers] crons = ["*/15 * * * *"]`.
3. Vendorear `htmx.min.js` y `alpine.min.js` en `assets/js/` (sin dependencias de CDN externos en runtime).
4. Configurar Tailwind CSS standalone CLI y `themes.css` con `sage-mineral` y `deep-indigo`.
5. Crear `Makefile` con targets: `generate`, `css`, `build-wasm`, `dev`, `test`, `migrate-local`, `deploy-staging`, `deploy-prod`.

### Fase 1 – Fundación Técnica, Auth, Layout y Onboarding
1. Aplicar `0001_init.sql` en D1 local y configurar runner de migraciones.
2. Implementar `internal/crypto` (tokens aleatorios, SHA-256 para sesiones, AES-256-GCM para datos sensibles).
3. Implementar flujo de Auth completo:
   - `GET/POST /registro` (validación Turnstile + aceptación de T&C / Ley 25.326).
   - `GET/POST /login` y `POST /logout`.
   - `GET/POST /recuperar-clave` y `GET/POST /restablecer-clave`.
4. Implementar middlewares: `RequireAuth`, `CSRFProtect` (token + validación de `Origin`/`HX-Request`), `SecurityHeaders` (CSP, HSTS, `X-Frame-Options: DENY`).
5. Construir AppShell minimalista (`Sidebar` + `Topbar` + contenedor `#main-content` con `hx-boost="true"`).
6. Implementar **Onboarding** (`/onboarding`): matrícula, duración/valor por defecto de sesión, horario laboral y **selector interactivo de paleta visual**.

### Fase 2 – Agenda Core (Turnos, Recurrencia y Excepciones)
1. CRUD de turnos simples (`GET/POST /agenda/turnos`, `PATCH /agenda/turnos/{id}`, `DELETE`).
2. **Motor de Recurrencia (`internal/domain/agenda/recurrence.go`):**
   - Al crear un turno recurrente (`weekly`, `biweekly`, `monthly`), se guarda la `recurrence_rule` y se materializan ocurrencias en `appointments` para los próximos 90 días (y bajo demanda si el usuario navega más adelante).
   - **Edición puntual ("Solo este turno"):** actualiza únicamente esa fila en `appointments` con `is_exception = 1` y conserva `original_starts_at`.
   - **Edición semi-permanente ("Este y los siguientes"):** cierra la regla vigente (`ends_on = fecha_corte - 1 día`), crea una nueva `recurrence_rule` desde `fecha_corte`, elimina ocurrencias futuras no modificadas (`is_exception = 0`) de la regla anterior y materializa la nueva serie.
   - Detección de conflictos horarios antes de confirmar.
3. Vistas de calendario con HTMX + Alpine.js: **Día**, **Semana**, **Mes**, navegación rápida (`Hoy`, `<`, `>`), modal/drawer lateral para alta y edición rápida.
4. Cambio rápido de estado (`scheduled`, `confirmed`, `completed`, `cancelled`, `no_show`) vía `hx-patch` + widget de **Próximas citas** en el Dashboard.

### Fase 3 – Pacientes, Notas Clínicas Cifradas y Documentos
1. CRUD de pacientes (`/pacientes`), búsqueda en vivo (`hx-get` con debounce) y archivado lógico (`status = 'archived'`).
2. Ficha de paciente (`/pacientes/{id}`) con pestañas HTMX: Resumen, Turnos, Notas Clínicas, Finanzas, Documentos.
3. **Notas Clínicas Cifradas:**
   - Cifrado AES-256-GCM en Go previo al `INSERT/UPDATE` en D1 (`content_ciphertext`, `content_nonce`, `key_version`).
   - Vinculación opcional a un `appointment_id` y creación rápida desde la vista del turno.
   - Registro automático en `audit_logs` ante cada lectura/escritura/borrado de nota.
4. **Documentos en Cloudflare R2:** subida multipart validada (PDF/JPG/PNG, máx. 10 MB), descarga por endpoint autenticado que verifica `psychologist_id` (nunca URLs públicas de R2).

### Fase 4 – Finanzas y Recordatorios por Email
1. Módulo de Finanzas (`/finanzas`): registro de ingresos y egresos, filtros por mes y categoría.
2. Asociación de pagos a turnos: botón "Registrar pago" directo desde el detalle del turno o ficha del paciente (`status: paid | pending`).
3. Resumen financiero mensual: cards minimalistas (Cobrado, Pendiente, Egresos, Neto) + gráfico de tendencia en SVG puro generado en servidor.
4. **Recordatorios por Email (Cron Trigger):**
   - Handler `Scheduled` en `cmd/worker/main.go` cada 15 min: busca turnos en ventana configurable (ej. 24h antes) sin job enviado, inserta en `reminder_jobs` (idempotencia) y envía email vía API de Resend.
   - **Link público de paciente (`/t/{token}`):** vista pública minimalista (protegida con Turnstile) para **Confirmar asistencia** o **Solicitar cambio/cancelación** respetando `reschedule_min_hours` del psicólogo.

### Fase 5 – Pulido, Google Calendar y Beta Cerrada
1. **Google Calendar Sync:** OAuth2 desde `/configuracion/integraciones`, almacenamiento cifrado de `access_token` / `refresh_token` en D1, sincronización al crear/editar/cancelar turno y sync incremental en Cron.
2. **Historial de cambios de turno (`appointment_history`):** timeline en el detalle del turno mostrando quién y cuándo modificó/canceló.
3. Pulido UX: empty states en todas las vistas, loading indicators (`hx-indicator`), toasts de feedback con Alpine.js, mejoras de accesibilidad (navegación por teclado, contraste AA en ambas paletas).
4. Despliegue de ambiente **Staging** en Cloudflare (`staging.aequa.app`) para 15–40 beta testers.

### Fase 6 – Beta Abierta, Monetización y Lanzamiento
1. **Pasarela de pagos:**
   - **Mercado Pago** (Suscripciones / Preapproval en ARS) + **Stripe** (opcional).
   - Endpoint de webhook con verificación criptográfica de firma para actualizar `subscriptions` y `psychologists.plan_tier`.
2. Flujo de Trial (14 días sin tarjeta) → Suscripción activa → Modo solo-lectura si vence el plan.
3. Landing page pública minimalista (`/`), Términos y Condiciones, Política de Privacidad y plantilla de Consentimiento Informado (Ley 25.326).
4. Optimización final de tamaño `.wasm`, cache headers en `/assets/*`, alertas de errores en Workers y checklist de seguridad pre-lanzamiento.

---

## 7. Estrategia de Verificación

### Tests Automatizados
- **Unitarios (`go test ./...`):**
  - `internal/crypto`: round-trip AES-256-GCM, manipulación de ciphertext/nonce, verificación de tokens HMAC.
  - `internal/domain/agenda`: generación de recurrencias (semanal/quincenal/mensual), excepciones puntuales, corte semi-permanente y detección de solapamientos.
  - `internal/domain/finance`: sumatorias en centavos, pagos parciales/pendientes.
- **Integración DB (SQLite en memoria / archivo temporal con mismas migraciones D1):**
  - Ejecución secuencial de `migrations/*.sql`.
  - Tests de aislamiento multi-tenant: verificar que un `psychologist_id` A nunca accede ni modifica pacientes, turnos o notas de `psychologist_id` B.
- **Build & Deploy Dry-Run:**
  - `templ generate`
  - `GOOS=js GOARCH=wasm go build -o build/app.wasm ./cmd/worker`
  - `npx wrangler deploy --dry-run`

### Verificación Manual (E2E en `wrangler dev`)
1. Registro + Onboarding + cambio en vivo de paleta (`Sage & Mineral` ↔ `Deep Indigo`).
2. Creación de paciente + subida de PDF a R2 local + descarga autenticada.
3. Creación de turno recurrente semanal → excepción en una fecha → cambio semi-permanente de horario.
4. Creación de nota clínica → verificar en D1 local que `content_ciphertext` no contiene texto plano.
5. Registro de pago desde turno → verificación en resumen mensual de Finanzas.
6. Disparo de Cron local (`/__scheduled`) → verificación de `reminder_jobs` y flujo público `/t/{token}`.
