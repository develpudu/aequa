---
name: aequa-security-compliance
description: >-
  Use this skill when implementing or reviewing authentication, D1 queries, clinical notes,
  R2 document uploads, public links, or webhooks in Aequa. Enforces multi-tenant isolation,
  AES-256-GCM encryption, audit logging, and Argentine Law 25.326 compliance.
---

# Seguridad y Compliance (Ley 25.326) – Aequa

Checklist obligatorio para proteger datos sensibles de salud mental en **Cloudflare Workers + D1 + R2**.

## Controles Obligatorios

1. **Aislamiento Multi-Tenant en D1 (Crítico):**
   - SQLite/D1 no tiene RLS. **Toda** query en `internal/db/queries` sobre datos del consultorio debe incluir `WHERE psychologist_id = ?` tomando el ID exclusivamente del contexto autenticado (`middleware.PsychologistID(ctx)`).
   - Nunca aceptar `psychologist_id` desde el body o query string del cliente.
2. **Cifrado de Notas Clínicas (`clinical_notes`):**
   - Cifrar contenido en Go con **AES-256-GCM** (`internal/crypto`) antes de persistir (`content_ciphertext`, `content_nonce`, `key_version`).
   - Prohibido loguear contenido de notas, nombres de pacientes o datos clínicos en `console`/logs de Workers.
3. **Auditoría (`audit_logs`):**
   - Registrar toda lectura, creación, edición o exportación de `clinical_notes` y `patient_documents` con `psychologist_id`, `action`, `resource_id`, `ip_address` y timestamp UTC.
4. **Autenticación, Sesiones y CSRF:**
   - Sesiones con token aleatorio (32 bytes) almacenado como hash SHA-256 en D1.
   - Cookies `HttpOnly; Secure; SameSite=Lax`.
   - Hashing de contraseñas calibrado para no exceder límites de CPU en Workers Wasm.
   - Mutaciones (`POST`, `PUT`, `PATCH`, `DELETE`): validar token CSRF + header `Origin` / `HX-Request`.
5. **Documentos en R2 y Links Públicos:**
   - Bucket R2 siempre privado; servir descargas solo tras verificar sesión + pertenencia al `psychologist_id`.
   - Vistas públicas (`/login`, `/registro`, `/t/{token}`) protegidas con **Cloudflare Turnstile** y tokens opacos con hash en D1.

## Verificación

- Ejecutar `go test ./internal/crypto/... ./internal/db/...` incluyendo tests negativos de acceso cruzado entre dos `psychologist_id` distintos.
