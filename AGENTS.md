# AGENTS.md – Guía para Agentes de IA en Aequa

Este archivo define las reglas, arquitectura, convenciones y restricciones que todo agente de IA debe respetar al trabajar en el repositorio **Aequa**.

---

## 1. Visión del Producto
- **Nombre:** Aequa (*"Tu práctica en equilibrio"*).
- **Propósito:** SaaS minimalista para psicólogos independientes y pequeños consultorios en Argentina.
- **Idioma de la interfaz y copy:** 100% **español rioplatense** profesional, calmo y claro (evitar anglicismos innecesarios y tono "startup hype").
- **Principio rector de UX:** Ultra-minimalismo, abundante espacio en blanco, cero sobrecarga cognitiva.

---

## 2. Stack Tecnológico Obligatorio
- **Backend / SSR:** Go (`GOOS=js GOARCH=wasm`) sobre **Cloudflare Workers** usando `github.com/syumai/workers`.
- **Templates HTML:** **`templ`** (`github.com/a-h/templ`). **No usar `html/template`** para vistas principales (evitar reflexión en runtime y mantener el binario `.wasm` liviano).
- **Frontend:**
  - **HTMX** (vendored en `assets/js/htmx.min.js`) para navegación (`hx-boost`), formularios, swaps parciales y modales/drawers.
  - **Alpine.js** (vendored en `assets/js/alpine.min.js`) únicamente para estado local efímero de UI (dropdowns, toasts, selector de tema, toggles).
  - **Tailwind CSS** (CLI standalone, compilado a `assets/css/app.css`) + **CSS Custom Properties** en `assets/css/themes.css`.
  - **Prohibido:** No introducir React, Vue, Next.js, Node runtime en producción ni dependencias de CDNs externos en runtime.
- **Base de Datos:** **Cloudflare D1** (SQLite serverless) vía `syumai/workers/cloudflare/d1` (`database/sql`).
- **Storage, Cron y Seguridad Edge:**
  - **Cloudflare R2:** Documentos clínicos, consentimientos y comprobantes (siempre privados, servidos vía endpoint autenticado en Go).
  - **Cloudflare Cron Triggers:** Recordatorios por email y sincronización de Google Calendar.
  - **Cloudflare Turnstile:** Protección anti-bot en registro, login y vistas públicas (`/t/{token}`).

---

## 3. Reglas de Arquitectura y Código

### 3.1 Aislamiento Multi-Tenant (Crítico)
- Cloudflare D1 (SQLite) **no tiene Row Level Security (RLS)**.
- **Regla estricta:** Toda consulta `SELECT`, `INSERT`, `UPDATE` o `DELETE` en `internal/db/queries` sobre datos del consultorio (`patients`, `appointments`, `recurrence_rules`, `clinical_notes`, `patient_documents`, `transactions`, `reminder_jobs`, `audit_logs`) **DEBE** filtrar explícitamente por `psychologist_id = ?` obtenido desde la sesión autenticada en el contexto (`middleware.PsychologistID(ctx)`).
- Nunca confiar en IDs enviados por el cliente sin verificar pertenencia al `psychologist_id` autenticado.

### 3.2 Convenciones de Datos en D1 (SQLite)
- **IDs:** UUIDv7 almacenados como `TEXT`.
- **Fechas y horas:** Almacenar siempre en UTC formato ISO-8601 (`TEXT`, ej. `2026-11-29T13:00:00Z`). Convertir a la zona horaria del psicólogo (`America/Argentina/Buenos_Aires` por defecto) únicamente en la capa de dominio/presentación.
- **Dinero:** Almacenar siempre en centavos (`INTEGER`, ej. `amount_cents`). Nunca usar `FLOAT` o `REAL` para importes.
- **Migraciones:** Numeradas secuencialmente en `internal/db/migrations/` (ej. `0001_init.sql`). Nunca editar una migración ya aplicada.

### 3.3 Seguridad y Privacidad (Ley 25.326 Argentina)
- **Notas clínicas (`clinical_notes`):** Deben cifrarse con **AES-256-GCM** (`internal/crypto`) en Go antes de persistirse en D1 (`content_ciphertext`, `content_nonce`, `key_version`). Nunca almacenar notas clínicas en texto plano ni loguear su contenido.
- **Auditoría:** Registrar en `audit_logs` toda lectura, creación, modificación o exportación de notas clínicas y documentos.
- **Cookies y CSRF:** Sesiones con tokens opacos aleatorios (hash SHA-256 en D1), cookies `HttpOnly; Secure; SameSite=Lax`. Validar CSRF y headers `Origin`/`HX-Request` en mutaciones (`POST`, `PUT`, `PATCH`, `DELETE`).
- **Workers CPU Limit:** Evitar operaciones bloqueantes pesadas en Wasm (calibrar hashing de contraseñas para respetar límites de CPU de Cloudflare Workers).

### 3.4 Sistema de Temas Visuales
- Soportar múltiples paletas mediante `<html data-theme="...">` y tokens CSS (`--bg-canvas`, `--bg-surface`, `--color-primary`, `--color-accent`, `--text-primary`, `--text-muted`, `--border-subtle`).
- Paletas iniciales: `sage-mineral` (default) y `deep-indigo`.
- **Regla:** Nunca hardcodear colores hexadecimales en componentes `templ`; usar siempre las clases/variables semánticas del tema.

---

## 4. Estructura del Repositorio

```text
cmd/worker/          # Entrypoint syumai/workers (HTTP + Cron Scheduled)
internal/config/     # Bindings Cloudflare (D1, R2, Secrets)
internal/crypto/     # AES-256-GCM, HMAC, hashing
internal/db/         # Migraciones SQL y repositorios tipados
internal/middleware/ # Auth, CSRF, SecurityHeaders, Audit
internal/domain/     # auth, agenda, patients, notes, finance, reminders, integrations, billing
internal/ui/         # layouts, components, pages (templ) + themes.go
assets/              # CSS (Tailwind + themes) y JS vendored (htmx, alpine)
docs/                # Documentación de producto, roadmap, identidad visual y prompts
PLAN.md              # Plan maestro de desarrollo (Fases 0 a 6)
```

---

## 5. Comandos Estándar de Desarrollo y Verificación

```bash
# Generar código Go desde templates .templ
templ generate

# Compilar Tailwind CSS
tailwindcss -i assets/css/input.css -o assets/css/app.css --minify

# Compilar binario Go a WebAssembly para Cloudflare Workers
GOOS=js GOARCH=wasm go build -o build/app.wasm ./cmd/worker

# Ejecutar tests unitarios y de integración
go test ./...

# Levantar entorno local (Workers + D1 + R2)
npx wrangler dev

# Validar bundle y configuración sin desplegar
npx wrangler deploy --dry-run
```

---

## 6. Flujo de Trabajo para Agentes
1. Antes de implementar cualquier feature nueva, consultar [`PLAN.md`](file:///Users/freeedoo/Work/Aequa/PLAN.md) y [`docs/ROADMAP-AEQUA.md`](file:///Users/freeedoo/Work/Aequa/docs/ROADMAP-AEQUA.md) para respetar el alcance de la fase actual.
2. Mantener handlers HTMX delgados: validar input → llamar servicio de dominio → renderizar fragmento `templ` (para `HX-Request: true`) o página completa (para navegación directa).
3. Todo cambio en lógica de negocio (especialmente recurrencia de turnos, cifrado y finanzas) debe incluir tests en `go test ./...`.
4. Nunca commitear secretos, `.dev.vars`, credenciales OAuth ni claves de cifrado.

---

## 7. GitHub y Flujo Git
- **Usuario de GitHub:** `develpudu`
- **Herramienta CLI:** Utilizar **GitHub CLI (`gh`)** para crear el repositorio remoto, gestionar PRs, issues, releases y secretos de acciones cuando corresponda.
