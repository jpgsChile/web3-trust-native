# L8 PRE-MATERIALIZATION REVIEW

## Revisión previa a la materialización del Libro

**Libro:** L8 — Reglas de los Agentes Institucionales  
**Proyecto:** Web3 Trust-Native  
**Naturaleza:** revisión técnico-documental. **No** es un PASS. **No** toma decisiones normativas nuevas. **No** ejecuta materialización.

**Fecha/hora:** 2026-09-02 21:58:36 -0400

---

## 1. Identificación

| Campo | Valor |
|--------|--------|
| Gate | L8 PRE-MATERIALIZATION REVIEW |
| Pregunta | ¿Puede convertirse fielmente el DOCX histórico en `BOOK.md` sin inventar estructura normativa? |
| Autorización previa | Human Decision Gate Second Act: `MATERIALIZATION_AUTHORIZATION=CONDITIONAL` |
| Este paso | Verifica ruta documental segura. **No** materializa. |

---

## 2. Fuentes

**Primaria**

- `constitution/L8/original/L8-001-Reglas-de-los-Agentes-Institucionales.docx`

**Estado del Libro**

- `constitution/L8/BOOK.md` — stub (13 líneas); pendiente de migración
- `constitution/L8/README.md` — Draft `0.1.0`; artículos Pendiente; niveles 5
- `constitution/L8/manifest.json` — Draft; `articles: 0`; `levels: 5`; `dependsOn` L0…L7; sin `source.migration`

**Estado de ciclo (no reabiertos)**

- L8 PASS 01, PASS 02, PASS 03
- HUMAN DECISION GATE — FIRST ACT (`DEFER_DEFAULT`)
- HUMAN DECISION GATE — SECOND ACT (`SUBSTANTIVE_DECISIONS`; `constitution/L8/L8-HUMAN-DECISION-GATE-SECOND-ACT.md`)

Cadena: **HISTORICAL SOURCE → FIDELITY → STRUCTURAL TRACEABILITY → NO INVENTION**

---

## 3. Estado histórico verificado

Contrastado de nuevo contra el DOCX (454 párrafos). **No corregido.**

| Hecho | Verificación 2026-09-02 |
|--------|-------------------------|
| 5 niveles | YES — encabezados H2 P[047], P[139], P[239], P[331], P[433] |
| Artículos formalmente numerados | **NO** |
| Identificadores de artículo `L8-NNN` | **NO** |
| Estructura explícita `Artículo` | **NO** |
| Preámbulo / Propósito General | YES — P[001]–P[044] |
| Encabezado `Arquitectura del Libro L8` | YES — P[046] H1; **sin cuerpo**; siguiente no vacío = Nivel I |
| Secciones I–IV (plantilla de 5 bloques) | YES |
| Nivel V estructura distinta | YES — solo `Propósito` + 3 párrafos; sin Fundamentación / Implicaciones / Observaciones IA |
| `Principio Rector del Libro L8` | YES — P[439] H1, **después** del Propósito de V |
| Afiliación formal del Principio Rector | **indeterminada** (`DEFERRED`) |
| Marcador `FIN` | **NO** |
| Anomalías PASS 01 | presentes (véase §3.1) |
| Corpus íntegro | YES |

### 3.1 Anomalías históricas (preservar, no normalizar)

- Encabezado extra Nivel I: `Propósito de la Identidad del Agente Institucional` (P[048] H1) antes de `Propósito`
- Encabezados extra Nivel III: `L8 — Nivel III` (P[240] H1) y `Propósito de la Operación del Agente Institucional` (P[241] H1)
- Heading 1 **vacío** P[303] inmediatamente antes de `Implicaciones Arquitectónicas` del Nivel III
- Asimetría de estilo: `Propósito` es H2 en I y III; H3 en II, IV y V
- Separador horizontal VML en P[045] (no es imagen; no hay tablas)
- Filename `L8-001-…docx` ≠ artículo L8-001
- 7 unidades históricas; 0 artículos

### 3.2 Siete unidades históricas — fidelidad de segmentación

| # | Unidad PASS 01 / Gate | ¿Sigue fiel al DOCX? |
|---|------------------------|----------------------|
| 1 | Propósito General | YES |
| 2 | Nivel I — Identidad del Agente Institucional | YES |
| 3 | Nivel II — Capacidades del Agente Institucional | YES |
| 4 | Nivel III — Operación del Agente Institucional | YES |
| 5 | Nivel IV — Aseguramiento del Agente Institucional | YES |
| 6 | Nivel V — Evolución del Agente Institucional | YES (rango corto: P[433]–P[438]) |
| 7 | Principio Rector del Libro L8 | YES (P[439]–P[452]; no fusionar con 6) |

**Arquitectura del Libro L8** no es la 8.ª unidad normativa: es encabezado estructural **sin cuerpo**.

No convertir estas unidades en artículos. No asignar IDs. No numerar.

---

## 4. Verificación de integridad DOCX

| Comprobación | Resultado |
|--------------|-----------|
| Ruta | `constitution/L8/original/L8-001-Reglas-de-los-Agentes-Institucionales.docx` |
| Tamaño | 24778 bytes |
| SHA-256 actual | `e9ae868a92095a61db500c254b8990a5fdab52a5e5712e5ff0a168c4c525d616` |
| SHA-256 baseline PASS 01 | idéntico |
| `L8_DOCX_INTACT` | YES |
| `L8_DOCX_INTEGRITY` | **PASS** |

No hay `L8_DOCX_INTEGRITY=FAIL`. No se detiene por corrupción.

---

## 5. Mapa de unidades históricas

```text
P[000]     Título del Libro
P[001-044] Propósito General
P[045]     Separador (regla horizontal)
P[046]     Arquitectura del Libro L8          ← encabezado sin cuerpo
P[047-138] Nivel I
P[139-238] Nivel II
P[239-330] Nivel III  (incluye P[240], P[241], P[303] vacío)
P[331-432] Nivel IV
P[433-438] Nivel V (Propósito + tres párrafos + vacío)
P[439-452] Principio Rector del Libro L8
P[453]     vacío / fin de documento
           (sin FIN)
```

---

## 6. Matriz de fidelidad

| Unidad histórica | Representación propuesta en BOOK | Fidelidad | Riesgo de interpretación | Acción |
|------------------|----------------------------------|-----------|--------------------------|--------|
| Título `L8 — REGLAS DE LOS AGENTES INSTITUCIONALES` | `# L8 — Reglas de los Agentes Institucionales` | Alta (casing/título operativo del repo ya alineado con CDR-002 / manifest) | Normalizar mayúsculas del H1 histórico | PRESERVE |
| Sobre `## Fuente histórica` (hipótesis) | Front-matter documental del Libro, **no** sección del DOCX | N/A histórica | Confundir metadatos de repo con norma | PRESERVE_AS_CONTEXT |
| Propósito General | `## Propósito General` + prosa P[002]–[044] | Alta | Convertirlo en Nivel 0 / artículo / principio | PRESERVE_AS_CONTEXT |
| Arquitectura del Libro L8 | Encabezado equivalente **sin cuerpo inventado** | Alta si se deja vacío de invención | Omitir sin rastro, o rellenar lista de niveles | PRESERVE_AS_CONTEXT |
| Nivel I | `## Nivel I — …` + plantilla de 5 bloques **más** el H1 histórico `Propósito de la Identidad…` | Alta solo si se conserva el encabezado extra | La hipótesis de §7 omite P[048] | PRESERVE |
| Nivel II | `## Nivel II — …` + 5 bloques | Alta | Convertir bloques en artículos | PRESERVE |
| Nivel III | `## Nivel III — …` + `L8 — Nivel III` + `Propósito de la Operación…` + 5 bloques + H1 vacío P[303] | Alta solo si se conservan anomalías | La hipótesis omite P[240], P[241], P[303] | PRESERVE |
| Nivel IV | `## Nivel IV — …` + 5 bloques | Alta | Igual que II | PRESERVE |
| Nivel V | `## Nivel V — …` + `### Propósito` + los **tres párrafos históricos** | Alta si no se añade encabezado inventado | Hipótesis `### Contenido histórico disponible` **no está en el DOCX** | PRESERVE |
| Encabezado hipotético `### Contenido histórico disponible` | No existe en fuente | **No respaldado** | Falsa incompleción o sección nueva | DO_NOT_MATERIALIZE |
| Principio Rector del Libro L8 | Unidad `##` **separada**, en el **mismo orden** (después de V, no dentro de V) | Alta | Integrarlo a V; llamarlo artículo o principio constitucional | PRESERVE_AS_SEPARATE_UNIT |
| Afiliación del Principio Rector | No resolver en Markdown | — | Cerrar N-05 por la jerarquía de headings | DEFER |
| Listas con viñeta | Listas Markdown | Alta | Convertir viñetas en artículos numerados | PRESERVE |
| P[303] H1 vacío | Encabezado vacío o marcador documental de anomalía, **sin texto inventado** | Anomalía | Borrar «porque está vacío» o rellenar | PRESERVE |
| Ausencia de FIN | No añadir `FIN` | Alta | Añadir cierre canónico de otros Libros | DO_NOT_MATERIALIZE |
| IDs / Artículos | No crear | — | Inferir L8-001… desde unidades o filename | DO_NOT_MATERIALIZE |

---

## 7. Propuesta de estructura documental

La hipótesis del mandato es **parcialmente viable**. Se autoriza como **esqueleto**, no como texto literal.

### 7.1 Autorizado (equivalente histórico)

```text
# L8 — Reglas de los Agentes Institucionales
[front-matter documental: fuente, versión, estado — PRESERVE_AS_CONTEXT]
## Propósito General
## Arquitectura del Libro L8          ← sin cuerpo inventado
## Nivel I — Identidad del Agente Institucional
### Propósito de la Identidad del Agente Institucional   ← histórico; no omitir
### Propósito
### Fundamentación Conceptual
### Implicaciones Metodológicas
### Implicaciones Arquitectónicas
### Observaciones para Agentes de Inteligencia Artificial
## Nivel II — Capacidades del Agente Institucional
### Propósito
### Fundamentación Conceptual
### Implicaciones Metodológicas
### Implicaciones Arquitectónicas
### Observaciones para Agentes de Inteligencia Artificial
## Nivel III — Operación del Agente Institucional
### L8 — Nivel III                   ← histórico; no omitir
### Propósito de la Operación del Agente Institucional
### Propósito
### Fundamentación Conceptual
### Implicaciones Metodológicas
### [H1 vacío histórico P303 — preservar anomalía, no rellenar]
### Implicaciones Arquitectónicas
### Observaciones para Agentes de Inteligencia Artificial
## Nivel IV — Aseguramiento del Agente Institucional
### Propósito
### Fundamentación Conceptual
### Implicaciones Metodológicas
### Implicaciones Arquitectónicas
### Observaciones para Agentes de Inteligencia Artificial
## Nivel V — Evolución del Agente Institucional
### Propósito
[tres párrafos históricos; sin secciones I–IV inventadas]
## Principio Rector del Libro L8     ← unidad separada; orden histórico
```

Niveles de heading Markdown pueden **aplanar** H1/H2/H3 del Word (el DOCX usa H1 para subsecciones). Eso es transformación **documental** de jerarquía visual, no invención de artículos, **siempre que** no se reordenen ni se fusionen unidades.

### 7.2 No autorizado (hipótesis)

| Elemento de la hipótesis | Motivo |
|--------------------------|--------|
| `### Contenido histórico disponible` bajo Nivel V | **No existe** en el DOCX. Introduce interpretación de «contenido disponible vs faltante». |
| Omitir `Arquitectura del Libro L8` «por carecer de contenido» | El encabezado **existe**. Preservar el marcador; no inventar cuerpo. |
| Integrar el Principio Rector como subsección de Nivel V | Resolvería N-05. **Prohibido.** |
| Copiar plantilla I–IV en V | Completaría V. **Prohibido.** |
| Cualquier `## ARTÍCULO` / `L8-NNN` | Formalización no histórica. |

### 7.3 Estados de representación

```text
L8_PREAMBLE_MATERIALIZATION=CONTEXTUAL_PREAMBLE
L8_ARCHITECTURE_HEADING_STATUS=HISTORICAL_HEADING_NO_INVENTED_CONTENT
L8_LEVELS_I_IV_MATERIALIZATION=FIDELITY_PRESERVING
L8_LEVEL_V_MATERIALIZATION=HISTORICALLY_UNDETERMINED
L8_PRINCIPLE_RECTOR_AFFILIATION=DEFERRED
```

Propósito General: preliminar/contextual. **No** Nivel 0, artículo, principio constitucional, regla independiente ni categoría nueva.

---

## 8. Control de ausencia de artículos

El DOCX no contiene artículos formalmente numerados.

**Prohibido en materialización:** `L8-001`…; `Artículo L8-001`; tabla artificial de artículos; inferir artículos desde párrafos; transformar cada sección en artículo.

```text
L8_ARTICLE_FORMALIZATION=NOT_PERFORMED
L8_ARTICLE_NUMBERING=NOT_INTRODUCED
```

El filename `L8-001-Reglas-de-los-Agentes-Institucionales.docx` permanece identificador de **archivo**, no de artículo.

---

## 9. Control de ausencia de IDs

No generar `L8-001`, `L8-002`, `L8-N-001`, `L8-AGENT-001` ni equivalentes.

Los IDs N-21…N-27 / PASS / Gate son **metadatos de auditoría**. No entran como artículos del Libro. Un front-matter de BOOK puede **citar** el estado del Gate (como L5–L7) sin convertir N-xx en norma.

```text
L8_NEW_NORMATIVE_IDS=NONE
```

---

## 10. Tratamiento de Level V

- No asumir incompleto ni completo.
- No copiar estructura I–IV.
- No asignar el Principio Rector a V.
- Preservar `L8_LEVEL_V_STATUS=HISTORICALLY_UNDETERMINED`.
- Materializar: encabezado de nivel + `Propósito` + tres párrafos + vacío histórico.
- **No** encabezado `Contenido histórico disponible`.

`L8_LEVEL_V_MATERIALIZATION=HISTORICALLY_UNDETERMINED`

---

## 11. Tratamiento del Principio Rector

- No mover, no duplicar, no integrar a V, no declarar artículo ni principio constitucional, no resolver afiliación.
- Conservar como **unidad documental separada** en el orden histórico (después de V).

`L8_PRINCIPLE_RECTOR_AFFILIATION=DEFERRED`

---

## 12. Verificación de decisiones humanas

El BOOK futuro **no** debe contradecir el Second Act. Esta revisión **no** las reinterpreta.

| Ítem | Estado a preservar en materialización |
|------|----------------------------------------|
| N-21 | `AGENT_ONTOLOGY_STATUS=PRESERVED_AS_LAYER_SPECIALIZATION` — no definir ontología en BOOK |
| N-22 | `CAPABILITY_STATUS=LAYER_SPECIALIZED` — no igualar a L3-DA-014 |
| N-23 | `IDENTITY_STATUS=OPEN` |
| N-24 | `UNE_AGENT_STATUS=ROLE_SPECIALIZATION` — no UNE = Agente |
| N-25 | `AUTHORIZATION_STATUS=ESCALATED` — **no resolver**; conservar frase histórica |
| N-26 | `L3DA_BOUNDARY=OPEN` · `LEXICON_RELATION_STATUS=CONTEXTUAL_PENDING_FORMAL_MAPPING` — no mapear a términos canónicos |
| N-27 | `MATERIALIZATION_STATUS=CONTEXTUAL_L7_DERIVED` · `L7_L8_BOUNDARY=OPEN` |
| Nivel V | `L8_LEVEL_V_STATUS=HISTORICALLY_UNDETERMINED` |
| Principio Rector | `L8_PRINCIPLE_RECTOR_AFFILIATION=DEFERRED` |
| IA | `IA_BOUNDARY_STATUS=OPEN` — no retitular el Libro |
| Autoridad | `AGENT_AUTHORITY_PRINCIPLE=ACCEPTED` · `AUTHORITY_STATUS=OPEN` |
| Acción | `ACTION_STATUS=EXPRESSION_SLOT` |
| Precondiciones | `PRECONDITION_STATUS=OPEN` |
| Conocimiento | `KNOWLEDGE_STATUS=CONSUMPTION_WITH_OPEN_GOVERNANCE` |
| Evolución | `EVOLUTION_STATUS=SUBORDINATE_AGENT_EVOLUTION` |

`L8_HUMAN_DECISIONS_PRESERVED=YES`  
`L8_OPEN_ITEMS_PRESERVED=YES`

---

## 13. Verificación de dependencias

`dependsOn` (L0…L7) = **trazabilidad documental**. No es transferencia de autoridad. No introducir dependencias. **No modificar el manifest en esta revisión.**

`DEPENDENCY_STATUS=DOCUMENTARY_TRACEABILITY`

---

## 14. Estructuras prohibidas

La materialización **no** requiere:

- `constitution/L8/articles/`
- `constitution/L8/LEVEL-*.md`
- `constitution/L8-D/`
- `constitution/L8-DA/`

El artefacto principal puede ser el libro único `constitution/L8/BOOK.md`.

README y manifest: **no** se modifican aquí. Podrán actualizarse en una **etapa posterior y separada** de la materialización (p. ej. notas de migración, `articles` sigue 0, `levels` sigue 5, versión/status no se incrementan en esta revisión). No cambiar en este paso: version, status, articles, levels, dependencies, source.

---

## 15. Riesgos residuales

| Riesgo | Mitigación en la fase de materialización |
|--------|------------------------------------------|
| Hipótesis con `### Contenido histórico disponible` | No usar ese encabezado |
| Omision de encabezados extra I/III y P[303] | Transcribirlos |
| Front-matter que «cierra» OPEN/ESCALATE | Solo citar estados; no doctrinar |
| Copiar patrón L5–L7 (`## ARTÍCULO Lx-NNN`) | Prohibido; L8 no tiene esos IDs |
| Añadir `FIN` por analogía | Prohibido |
| Resolver N-25 al «aclarar» autorización implícita | Conservar literal; tensión escalada |
| Aplanar headings de forma que V absorba el Principio Rector | Mantener `##` separado |
| Notas editoriales en el cuerpo | Fuera del cuerpo histórico (blockquote de estado, no glosas intra-párrafo) |

Ninguno de estos riesgos **impide** una ruta fiel si se respetan los límites. Ninguno exige resolver OPEN/DEFER/ESCALATE ni editar L0–L7.

---

## 16. Resultado del Gate

Criterios §21:

| Criterio | ¿Cumple? |
|----------|----------|
| DOCX íntegro | YES |
| Cinco niveles reproducibles | YES |
| Preámbulo sin convertirlo en nivel | YES |
| Ausencia de artículos preservable | YES |
| Sin necesidad de inventar IDs | YES |
| Nivel V sin falsa completitud | YES (si no se inventa encabezado ni plantilla) |
| Principio Rector sin resolver afiliación | YES (unidad separada) |
| Decisiones humanas intactas | YES |
| Sin modificar L0–L7 | YES |
| Sin resolver OPEN/DEFER/ESCALATE | YES |

La hipótesis **tal cual** no es 100 % autorizada (encabezado inventado en V; omisiones de anomalías). Existe **ruta documental segura** si la materialización usa la estructura de §7.1, no la de §7.2.

**Opción B**

```text
PRE_MATERIALIZATION_REVIEW=PASS_WITH_OBSERVATIONS
MATERIALIZATION_READY=CONDITIONAL
```

Alineado con el Second Act (`MATERIALIZATION_AUTHORIZATION=CONDITIONAL`).  
**No** se ejecuta materialización.

Respuesta a la pregunta del Gate: **sí se puede** convertir fielmente el DOCX en `BOOK.md` **sin** inventar estructura normativa, **a condición** de transcribir anomalías, no numerar, no completar V, no absorber el Principio Rector y no usar encabezados ausentes en la fuente.

No BLOCKED: nada impide la fidelidad salvo incumplir esos límites.

---

## 17. Recomendación para la siguiente fase

```text
NEXT_PHASE=L8_MATERIALIZATION
MATERIALIZATION_EXECUTED=NO
```

La fase `L8_MATERIALIZATION` debe ser **operación separada y explícitamente autorizada**. Condiciones de esa fase:

1. Fuente = DOCX; transformación documental DOCX → Markdown.
2. Preservar texto, orden, títulos, niveles, anomalías, ambigüedades, alcance.
3. No mejorar redacción, no modernizar, no añadir doctrina ni referencias externas.
4. Estructura = §7.1; prohibiciones = §7.2, §8, §9, §14.
5. Front-matter puede registrar estados del Gate **sin** resolverlos.
6. No crear `articles/` ni `LEVEL-*.md`.
7. README/manifest: solo si esa fase lo manda **aparte**; esta revisión no los toca.
8. No commit, no push, no publicación, no Official, salvo mandato humano posterior.
9. N-25 permanece `ESCALATED` en el literal histórico.
10. Diff humano antes de cualquier Publication Gate.

---

## 18. Estados finales

```text
L8_PRE_MATERIALIZATION_REVIEW=COMPLETED
PRE_MATERIALIZATION_REVIEW=PASS_WITH_OBSERVATIONS
MATERIALIZATION_READY=CONDITIONAL
L8_DOCX_INTEGRITY=PASS
L8_HISTORICAL_FIDELITY=PASS
L8_ARTICLE_FORMALIZATION=NOT_PERFORMED
L8_ARTICLE_NUMBERING=NOT_INTRODUCED
L8_NEW_NORMATIVE_IDS=NONE
L8_LEVEL_STRUCTURE=PRESERVED
L8_LEVEL_V_STATUS=HISTORICALLY_UNDETERMINED
L8_LEVEL_V_MATERIALIZATION=HISTORICALLY_UNDETERMINED
L8_PRINCIPLE_RECTOR_AFFILIATION=DEFERRED
L8_PREAMBLE_MATERIALIZATION=CONTEXTUAL_PREAMBLE
L8_ARCHITECTURE_HEADING_STATUS=HISTORICAL_HEADING_NO_INVENTED_CONTENT
L8_LEVELS_I_IV_MATERIALIZATION=FIDELITY_PRESERVING
L8_OPEN_ITEMS_PRESERVED=YES
L8_HUMAN_DECISIONS_PRESERVED=YES
L8_DOCX_INTACT=YES
L8_DOCX_SHA256=e9ae868a92095a61db500c254b8990a5fdab52a5e5712e5ff0a168c4c525d616
DEPENDENCY_STATUS=DOCUMENTARY_TRACEABILITY
REPOSITORY_MODIFICATIONS=REVIEW_REPORT_ONLY
MATERIALIZATION_EXECUTED=NO
PUBLICATION_EXECUTED=NO
COMMIT_EXECUTED=NO
PUSH_EXECUTED=NO
NEXT_PHASE=L8_MATERIALIZATION
```

Este informe es el único archivo creado en esta revisión. No se modificó BOOK, README, manifest ni DOCX. No hay commit ni push.
