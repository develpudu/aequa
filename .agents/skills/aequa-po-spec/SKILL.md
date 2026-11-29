---
name: aequa-po-spec
description: >-
  Use this skill when defining, refining, or reviewing a feature, epic, or user story
  for Aequa before implementation. Enforces phase scope from PLAN.md, MoSCoW prioritization,
  business rules (agenda, clinical notes, finance, reminders), and Rioplatense Spanish copy.
---

# Especificación de Producto – Aequa (PO / PM)

Guía para traducir requerimientos de **Aequa** (*"Tu práctica en equilibrio"*) en especificaciones listas para desarrollo, alineadas con `PLAN.md` y `docs/ROADMAP-AEQUA.md`.

## Pasos

1. **Verificar alcance de fase:**
   - Leer la fase correspondiente en [`PLAN.md`](../../../PLAN.md) y [`docs/ROADMAP-AEQUA.md`](../../../docs/ROADMAP-AEQUA.md).
   - Rechazar o diferir a fases posteriores cualquier funcionalidad fuera de alcance (anti-bloat).
2. **Redactar User Stories con criterio MoSCoW:**
   - Formato: *"Como [psicólogo / paciente], quiero [acción] para [beneficio]"*.
   - Definir **criterios de aceptación testeables** (casos felices, bordes, errores y permisos multi-tenant).
3. **Validar reglas de negocio críticas:**
   - **Agenda:** recurrencia, excepciones puntuales vs. cambios semi-permanentes, ventana mínima de reprogramación (`reschedule_min_hours`).
   - **Clínica:** privacidad Ley 25.326, consentimiento informado, notas vinculadas a turno.
   - **Finanzas:** importes en ARS/centavos, asociación de pago a turno, estados `paid` / `pending`.
4. **Revisar microcopy:**
   - 100% **español rioplatense** calmo, profesional y cercano (voseo natural cuando corresponda en acciones: *"Guardá"*, *"Confirmar turno"*, *"Sin turnos pendientes"*).
   - Evitar tono "startup hype" o anglicismos innecesarios.
5. **Checklist de salida:**
   - [ ] Alcance validado contra `PLAN.md`.
   - [ ] Criterios de aceptación y casos borde definidos.
   - [ ] Endpoints HTMX (fragmento vs. página completa) identificados.
