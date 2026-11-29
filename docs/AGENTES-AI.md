# AGENTES-AI.md – Recomendación de Modelos y Costos Estimados  
**Proyecto: Aequa**

Este documento recomienda los modelos de IA más adecuados para cada agente, junto con una estimación de costos (precios aproximados a octubre 2026, en USD). Los costos se calculan por ejecución típica de un documento completo (prompt + respuesta de 3.000–6.000 tokens de salida).

---

## Resumen de Agentes

| Agente                            | Rol Principal                              | Modelo Recomendado              | Alternativa más económica     | Costo estimado por ejecución |
|-----------------------------------|--------------------------------------------|---------------------------------|-------------------------------|------------------------------|
| Product Manager / Stakeholder     | Visión, problema, alcance comercial        | Claude 3.5 Sonnet / Claude 4   | GPT-4o                        | $0.08 – $0.18               |
| Product Owner / Business Analyst  | Requerimientos detallados y priorización   | Claude 3.5 Sonnet / Claude 4   | GPT-4o                        | $0.12 – $0.25               |
| Arquitecto de Software / CTO      | Arquitectura, modelo de datos, viabilidad  | Claude 3.5 Sonnet / o1 / o3    | GPT-4o                        | $0.15 – $0.35               |
| UX / UI Designer                  | Experiencia de usuario y sistema de diseño | Claude 3.5 Sonnet / Claude 4   | GPT-4o                        | $0.12 – $0.22               |
| Security & Compliance             | Seguridad y privacidad de datos clínicos   | Claude 3.5 Sonnet / o1 / o3    | GPT-4o                        | $0.15 – $0.30               |
| Marketing – Demanda y Marca       | Generación de demanda, contenido y marca   | Claude 3.5 Sonnet / Claude 4   | GPT-4o                        | $0.12 – $0.25               |

---

## Detalle por Agente

### 1. Product Manager / Stakeholder
- **Modelo principal recomendado**: Claude 3.5 Sonnet o Claude 4 (mejor razonamiento de negocio, escritura clara y visión estratégica).
- **Alternativa**: GPT-4o (más barato y muy bueno).
- **Por qué**: Necesita capacidad de síntesis de mercado, buyer personas y visión de producto. Claude destaca en documentos estratégicos largos y coherentes.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.10 – $0.18
  - GPT-4o: ≈ $0.06 – $0.12
- **Tokens típicos**: 1.500 input + 4.000 output

### 2. Product Owner / Business Analyst
- **Modelo principal recomendado**: Claude 3.5 Sonnet o Claude 4.
- **Alternativa**: GPT-4o.
- **Por qué**: Requiere generación de User Stories de alta calidad, criterios de aceptación precisos y priorización MoSCoW. Claude es excelente para estructurar documentos largos y detallados sin perder consistencia.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.15 – $0.25
  - GPT-4o: ≈ $0.08 – $0.15
- **Tokens típicos**: 2.500 input (incluye visión del PM) + 5.000–6.000 output

### 3. Arquitecto de Software / CTO
- **Modelo principal recomendado**: Claude 3.5 Sonnet / Claude 4 o modelos de razonamiento profundo (o1 / o3 de OpenAI).
- **Alternativa**: GPT-4o.
- **Por qué**: Necesita razonamiento técnico sólido, diseño de modelos de datos, integración de stack específico (Go + HTMx + AlpineJS + Supabase) y consideraciones de seguridad. Los modelos de razonamiento (o1/o3) son superiores para arquitectura.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.15 – $0.28
  - o1 / o3: ≈ $0.25 – $0.45 (más caro pero mayor calidad técnica)
  - GPT-4o: ≈ $0.10 – $0.20
- **Tokens típicos**: 3.000 input + 5.000–7.000 output

### 4. UX / UI Designer
- **Modelo principal recomendado**: Claude 3.5 Sonnet o Claude 4.
- **Alternativa**: GPT-4o.
- **Por qué**: Excelente para generar sistemas de diseño coherentes, principios claros, microcopy y descripciones detalladas de interfaces minimalistas. Claude produce documentos de diseño muy bien estructurados y con buen criterio estético.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.12 – $0.22
  - GPT-4o: ≈ $0.08 – $0.15
- **Tokens típicos**: 2.000–3.000 input + 4.500–6.000 output

### 5. Security & Compliance
- **Modelo principal recomendado**: Claude 3.5 Sonnet / Claude 4 o o1 / o3.
- **Alternativa**: GPT-4o.
- **Por qué**: Requiere conocimiento preciso de normativa argentina (Ley 25.326), buenas prácticas de seguridad en Supabase y razonamiento sobre riesgos de datos sensibles de salud. Los modelos de razonamiento profundo aportan mayor rigor.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.15 – $0.28
  - o1 / o3: ≈ $0.25 – $0.40
  - GPT-4o: ≈ $0.10 – $0.18
- **Tokens típicos**: 2.500–3.500 input + 5.000–6.500 output

### 6. Marketing – Generación de Demanda y Marca
- **Modelo principal recomendado**: Claude 3.5 Sonnet o Claude 4.
- **Alternativa**: GPT-4o.
- **Por qué**: Excelente para estrategia de posicionamiento, tono de voz, pilares de contenido y planes de lanzamiento. Claude genera documentos de marketing coherentes, accionables y con buen criterio de marca.
- **Costo estimado**:
  - Claude 3.5 Sonnet: ≈ $0.12 – $0.25
  - GPT-4o: ≈ $0.08 – $0.16
- **Tokens típicos**: 2.000–3.000 input + 5.000–6.500 output

---

## Estimación de Costo Total por Ciclo Completo

Un ciclo completo (ejecutar los 6 agentes, pasando outputs relevantes entre ellos):

| Escenario                              | Costo estimado |
|----------------------------------------|----------------|
| Solo modelos Claude 3.5 Sonnet         | $0.80 – $1.40 |
| Mix Claude + GPT-4o                    | $0.60 – $1.10 |
| Con o1/o3 en Arquitectura + Security   | $1.00 – $1.75 |

**Recomendación de uso práctico**:
- Usar **Claude 3.5 Sonnet / Claude 4** para todos los agentes (mejor calidad de documentos en español, coherencia y rigor).
- Si el presupuesto es ajustado: GPT-4o para Product Manager, Product Owner, UX/UI y Marketing; Claude o o1 para Arquitecto y Security & Compliance.

---

## Estimación de Costo para 1 Mes de Desarrollo Intensivo

### Supuestos de uso (realistas para un MVP en fase intensiva)

| Agente                            | Ejecuciones estimadas en 1 mes | Justificación |
|-----------------------------------|-------------------------------|-------------|
| Product Manager / Stakeholder     | 1 – 2                         | Visión inicial + posible ajuste menor |
| Product Owner / Business Analyst  | 4 – 6                         | Refinamientos frecuentes de User Stories y alcance |
| Arquitecto de Software / CTO      | 3 – 5                         | Ajustes de modelo de datos, APIs y decisiones técnicas |
| UX / UI Designer                  | 3 – 4                         | Iteraciones de flujos, componentes y microcopy |
| Security & Compliance             | 2 – 3                         | Revisión inicial + ajustes post-arquitectura |
| Marketing – Demanda y Marca       | 2 – 4                         | Estrategia inicial + calendario de contenidos + ajustes |

**Total de ejecuciones estimadas**: 15 – 24 por mes

### Costo total estimado – 1 Mes Intensivo

| Escenario                                      | Costo mensual estimado |
|------------------------------------------------|------------------------|
| **Conservador** (Claude 3.5 Sonnet en todos)   | **$11 – $22**         |
| **Mix económico** (GPT-4o + Claude selectivo)  | **$8 – $17**          |
| **Máxima calidad** (Claude + o1/o3 en Arquitectura y Security) | **$14 – $30** |

### Opinión del orquestador

**Sí, estoy de acuerdo** con el marco de “1 Mes de Desarrollo Intensivo”.

En la práctica, para un equipo pequeño (1 Tech Lead + posiblemente 1 desarrollador) construyendo el MVP de Aequa, entre **15 y 24 ejecuciones** de agentes es un rango realista y saludable.  

No se trata de ejecutar todo el ciclo completo cada día, sino de:
- Una corrida completa al inicio
- Varias iteraciones focalizadas (especialmente Product Owner, Arquitecto, UX y Marketing)
- Revisiones puntuales de Security

El costo total se mantiene **muy bajo** (menos de U$S 30 incluso en el escenario de máxima calidad), lo que hace que el uso de agentes de IA sea extremadamente rentable comparado con el tiempo de un especialista humano.

---

## Notas adicionales

- Los precios son aproximados y pueden variar según el proveedor y descuentos por volumen.
- Se recomienda guardar todos los outputs en un repositorio (Notion, GitHub o similar) para mantener trazabilidad.
- El Tech Lead humano debe revisar especialmente los documentos de **Arquitectura** y **Security & Compliance** antes de iniciar el desarrollo.
- Stack fijo confirmado por el Tech Lead: **Go + HTMx + AlpineJS + Supabase + Vercel**.
- El Agente UX/UI, Security y Marketing pueden ejecutarse en paralelo una vez que existan la visión y los requerimientos del Product Manager.

---

**Archivo actualizado**: octubre 2026  
**Proyecto**: Aequa – Sistema de gestión de turnos y más para psicólogos
```
