# Roadmap Detallado – Aequa
**Fecha de inicio:** 14 de octubre 2026  
**Objetivo:** Llegar a MVP → Beta → Primeros ingresos  

**Stack confirmado:** Go + HTMx + AlpineJS + Supabase + Vercel  
**Modo de trabajo:** Tech Lead full-time + Agentes de IA

---

## Fase 0 – Fundamentos (Semana 0)
**14 – 20 octubre 2026**

### Hitos
- [ ] Ejecutar ciclo completo de Agentes (PM → PO → Arquitecto → UX → Security)
- [ ] Definir y documentar visión, alcance MVP, arquitectura y sistema de diseño
- [ ] Registrar dominios (aequa.app + aequa.com.ar)
- [ ] Crear repositorio, proyecto en Supabase y proyecto en Vercel
- [ ] Configurar entorno de desarrollo local (Go + HTMx + AlpineJS)
- [ ] Definir estructura de carpetas y convenciones de código

**Entregable:** Documentación base completa + entorno listo para codear

---

## Fase 1 – Fundación Técnica + Auth (Semanas 1-2)
**21 octubre – 3 noviembre 2026**

### Hitos
- [ ] Modelo de datos principal en Supabase (usuarios, psicólogos, pacientes, turnos, notas, finanzas)
- [ ] Row Level Security (RLS) básico implementado
- [ ] Autenticación completa (registro, login, logout, recuperación de contraseña)
- [ ] Layout base de la aplicación (sidebar + topbar + estructura de páginas)
- [ ] Sistema de diseño implementado (colores, tipografía, componentes base)
- [ ] Página de onboarding / primer ingreso

**Entregable:** Usuario puede registrarse, iniciar sesión y ver un dashboard vacío funcional

---

## Fase 2 – Agenda Core (Semanas 3-5)
**4 – 24 noviembre 2026**

### Hitos
- [ ] CRUD de turnos simples
- [ ] Vista de calendario (día / semana / mes)
- [ ] Turnos recurrentes (creación y generación automática)
- [ ] Excepciones a turnos recurrentes
- [ ] Cambio de horario semi-permanente
- [ ] Listado de próximas citas en dashboard
- [ ] Estados de turno (confirmado, cancelado, completado, no-show)

**Entregable:** Agenda completamente usable para gestionar turnos reales

---

## Fase 3 – Pacientes + Notas Clínicas (Semanas 6-7)
**25 noviembre – 8 diciembre 2026**

### Hitos
- [ ] CRUD de pacientes
- [ ] Ficha de paciente
- [ ] Notas clínicas (crear, editar, listar por paciente)
- [ ] Vinculación de notas a turnos
- [ ] Búsqueda y filtrado de pacientes
- [ ] Protección básica de datos sensibles (RLS reforzado)

**Entregable:** Gestión completa de pacientes e historial clínico básico

---

## Fase 4 – Finanzas + Recordatorios (Semanas 8-9)
**9 – 22 diciembre 2026**

### Hitos
- [ ] Registro de ingresos y egresos
- [ ] Asociación de pagos a turnos
- [ ] Resumen financiero mensual / dashboard
- [ ] Sistema de recordatorios por email (configurables para psico y paciente)
- [ ] Link de edición/confirmación en el recordatorio
- [ ] Configuración de reglas básicas de cambio de turno

**Entregable:** **MVP funcional completo** (listo para pruebas internas)

---

## Hito MVP
**Fecha objetivo: 22 – 29 diciembre 2026**

- Producto usable de punta a punta
- Pruebas internas + 3-5 psicólogos amigos
- Corrección de bugs críticos
- Documentación mínima de uso

---

## Fase 5 – Pulido + Beta Cerrada (Semanas 10-13)
**30 diciembre 2026 – 26 enero 2027**

### Hitos
- [ ] Mejoras de UX basadas en feedback interno
- [ ] Onboarding guiado
- [ ] Historial de cambios de turnos
- [ ] Mejoras en seguridad y auditoría básica
- [ ] Conexión más robusta con Google Calendar
- [ ] Empty states, loading states y mensajes de error pulidos
- [ ] Preparación de ambiente de staging
- [ ] Invitación de 15-40 beta testers reales

**Entregable:** **Beta cerrada** lista para usuarios reales

---

## Fase 6 – Beta Abierta + Iteración (Semanas 14-16)
**27 enero – 16 febrero 2027**

### Hitos
- [ ] Recolección sistemática de feedback
- [ ] Corrección de bugs y fricciones reportadas
- [ ] Ajustes de reglas de negocio
- [ ] Mejoras de performance
- [ ] Preparación de planes de precios y pasarela de pago (Mercado Pago / Stripe)
- [ ] Términos y condiciones + política de privacidad finales

**Entregable:** Producto estable y listo para monetizar

---

## Hito Beta → Monetización
**Fecha objetivo: 17 febrero – 15 marzo 2027**

- Primeros usuarios de pago (early adopters)
- Activación de suscripciones
- Inicio de generación de ingresos

---

## Resumen Visual de Fechas Clave

| Hito                        | Fecha estimada              |
|----------------------------|-----------------------------|
| Inicio del proyecto        | 14 octubre 2026            |
| Fundación + Auth listos    | 3 noviembre 2026           |
| Agenda Core lista          | 24 noviembre 2026          |
| Pacientes + Notas listas   | 8 diciembre 2026           |
| **MVP completo**           | **22-29 diciembre 2026**   |
| Inicio Beta cerrada        | 30 diciembre 2026          |
| **Beta cerrada lista**     | **26 enero 2027**          |
| Beta abierta + iteración   | Febrero 2027               |
| **Inicio de monetización** | **Marzo 2027**             |

---

## Notas importantes

- Este roadmap asume dedicación full-time del Tech Lead y uso constante de los agentes de IA.
- Hay un buffer de ~1 semana en cada fase grande para imprevistos.
- Si se suma un desarrollador adicional a partir de la Fase 3, se puede adelantar el MVP 1,5–2 semanas.
- El cuello de botella más probable suele ser la Agenda (turnos recurrentes + excepciones).

---

**Última actualización:** 14 de octubre 2026
```
