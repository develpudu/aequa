---
name: aequa-d1-migration
description: >-
  Use this skill when creating or modifying Cloudflare D1 (SQLite) migrations or Go
  database repositories in internal/db. Enforces sequential migrations, UUIDv7 TEXT IDs,
  UTC ISO-8601 timestamps, integer cents for money, and psychologist_id filtering.
---

# Migraciones y Repositorios D1 (SQLite) – Aequa

Convenciones estrictas para la capa de persistencia en **Cloudflare D1** (`syumai/workers/cloudflare/d1`).

## Reglas de Esquema SQL

1. **Archivos secuenciales:** Crear `internal/db/migrations/NNNN_descripcion.sql` (ej. `0002_patients.sql`). **Nunca** editar una migración ya aplicada.
2. **Tipos de datos SQLite:**
   - IDs: `TEXT PRIMARY KEY` (UUIDv7 generados en Go).
   - Fechas/horas: `TEXT` en UTC formato ISO-8601 (`2026-11-29T13:00:00Z`) o `YYYY-MM-DD` para fechas calendario puras.
   - Dinero: `INTEGER` en centavos (ej. `amount_cents`). Nunca `REAL` ni `FLOAT`.
   - Booleanos: `INTEGER` (`0` o `1`).
3. **Índices y Multi-Tenancy:**
   - Toda tabla operativa debe tener columna `psychologist_id TEXT NOT NULL` con índice compuesto acorde a las consultas (ej. `(psychologist_id, starts_at)` en `appointments`).

## Verificación

1. Aplicar migraciones en D1 local:
   `npx wrangler d1 migrations apply aequa-db --local`
2. Ejecutar tests de repositorio en Go (`go test ./internal/db/...`) contra SQLite verificando el esquema actualizado y el aislamiento por `psychologist_id`.
