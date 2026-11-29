---
name: aequa-agenda-recurrence
description: >-
  Use this skill when implementing or debugging recurring appointments, single-occurrence
  exceptions, semi-permanent schedule changes, overlap checks, or timezone conversions
  in internal/domain/agenda.
---

# Motor de Recurrencia y Agenda – Aequa

Guía técnica para el módulo más sensible de Aequa (`internal/domain/agenda`), según `PLAN.md` Fase 2.

## Modelo Híbrido de Recurrencia

1. **Regla base (`recurrence_rules`):** Almacena `frequency` (`weekly` | `biweekly` | `monthly`), `day_of_week`, `start_time_local`, `duration_min`, `starts_on` y `ends_on`.
2. **Materialización:** Al crear una serie, generar filas en `appointments` para una ventana móvil (ej. 90 días) y materializar bajo demanda al navegar fechas futuras.
3. **Tres modos de edición obligatorios:**
   - **Solo este turno (excepción puntual):** actualizar únicamente esa fila en `appointments` con `is_exception = 1`, preservando `original_starts_at`.
   - **Este y los siguientes (cambio semi-permanente):** cerrar la regla vigente (`ends_on = fecha_corte - 1 día`), crear una nueva `recurrence_rule` desde `fecha_corte`, eliminar ocurrencias futuras con `is_exception = 0` de la regla anterior y materializar la nueva serie.
   - **Toda la serie:** actualizar la regla y regenerar todas las ocurrencias futuras con `is_exception = 0`.
4. **Zonas horarias (DST/Local):**
   - Calcular ocurrencias en la zona horaria del psicólogo (`America/Argentina/Buenos_Aires`) usando `start_time_local` y convertir cada slot a UTC ISO-8601 al guardar en `appointments`.
5. **Solapamientos:**
   - Validar conflictos horarios (`starts_at < new_ends_at AND ends_at > new_starts_at` excluyendo `cancelled`) antes de confirmar altas o cambios.

## Verificación

- Cubrir con tests unitarios en `go test ./internal/domain/agenda/...`: semanal, quincenal, mensual (fin de mes 29/30/31), excepción puntual + cambio semi-permanente posterior, y detección de solapamiento.
