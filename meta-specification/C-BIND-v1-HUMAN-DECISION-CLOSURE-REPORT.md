# C-BIND v1 — HUMAN DECISION CLOSURE REPORT

```text
STATUS: WORKING REPORT
NORMATIVE AUTHORITY: NONE
IMPLEMENTATION STATUS: NONE
SURFACE: meta-specification (análisis / registro de decisiones; NO enmienda; NO es el Draft)
```

Este reporte **no** es Constitución, **no** es Libro, **no** es CDR, **no** es C-BIND v1 publicado y **no** modifica:

- `meta-specification/C-BIND-v1-SPECIFICATION-GOVERNANCE-DRAFT.md` (sigue `STATUS: DRAFT` / `NORMATIVE AUTHORITY: PENDING`)
- Libros, manifests, CDR-001…007

```text
RECOMMENDED        ≠  HUMAN APPROVED
HUMAN APPROVED     ≠  NORMATIVE ACCEPTED
HUMAN APPROVED     ≠  CANONICAL
```

Ninguna fila de este reporte es `ACCEPTED` (eso es solo CDR Accepted / norma publicada).

El siguiente agente **no** debe tratar recomendaciones como aprobadas, ni aprobaciones humanas como artículos constitucionales.

---

# REGISTRATION — HUMAN APPROVED DECISIONS

**Fecha de registro:** 2026-09-07  
**Fuente:** mandato explícito del custodio humano en esta sesión.  
**Efecto:** cierra interpretación de esas decisiones para la fase de especificación. **No** publica C-BIND. **No** crea CDR. **No** autoriza implementación.

| ID | Tema | Contenido HUMAN APPROVED (literal de aprobación) | Estado |
| -- | ---- | ------------------------------------------------ | ------ |
| D01 | Naturaleza | C-BIND v1 = Protocol Integration Profile. No es Constitutional Primitive, blockchain protocol, framework ni platform. | `HUMAN APPROVED` |
| D02 | Proof | Proof obligatorio como requisito de suficiencia, sin imponer formato criptográfico. | `HUMAN APPROVED` |
| D03 | Actor creation | Bind NO crea Actor. Identity Provisioning ≠ Identity Binding. C-BIND referencia un Actor existente. | `HUMAN APPROVED` |
| D04 | BindingStatus | `VIGENTE` \| `REVOCADO`. `NOT_FOUND` no es BindingStatus. | `HUMAN APPROVED` |
| D05 | Linking | Multi-Issuer Linking fuera de C-BIND v1. No account linking, correlación de issuers, identity merging ni asociación automática. Capacidad futura posible. | `HUMAN APPROVED` |
| D06 | ActorRef | Solo semántica. No UUID, DID, address, hash, wallet ni encoding concreto. | `HUMAN APPROVED` |
| D07 | Revocation | Revoke invalida únicamente el Binding. No implica delete/block de Actor, TrustState, borrado de identidad ni de historia. BindingStatus ≠ ActorCondition ≠ TrustState. | `HUMAN APPROVED` |
| D08 | Authority | Authority es contextual. No rol universal, admin global, autoridad central ni gobernanza específica de bindings inventada por C-BIND. | `HUMAN APPROVED` |
| D09 | Versioning | Profile `C-BIND/1`. Release `1.0.0`. Family/major ≠ release version. | `HUMAN APPROVED` |
| D11 | Wallet | Separación explícita: Actor ≠ Wallet; ActorRef ≠ Wallet Address; AuthSubject ≠ Wallet Address. C-BIND no define wallet identity. | `HUMAN APPROVED` |
| D14 | Idempotency | Idempotencia semántica para retry del mismo contexto de binding. Retry ≠ Rebind. Retry no crea Binding nuevo ni otro ActorRef. Bind que cambia el vínculo no es retry. Idempotencia ≠ múltiples ActorRef vigentes por AuthSubject. “Mismo contexto” es concepto normativo, no idempotency key / request ID / nonce / hash / storage. | `HUMAN APPROVED` |
| D15 | CDR | CDR después de cerrar las decisiones necesarias y antes de materialización normativa posterior. No crear `CDR-008.md` ahora. El ID lo asigna el mecanismo de gobernanza vigente. | `HUMAN APPROVED` |
| D23 | BindingContext / purpose (cierra F-01) | Purpose **NO** forma parte del BindingContext normativo de C-BIND v1. BindingContext := `C-BIND/1` + AuthSubject + ActorRef objetivo. Un cambio de purpose no convierte la operación en un nuevo Binding ni permite un segundo Binding. Purpose puede existir como metadata contextual fuera del contrato de identidad de `C-BIND/1`. | `HUMAN APPROVED` |
| D24 | Cardinalidad AuthSubject ↔ ActorRef (cierra F-02) | C-BIND v1 **NO** permite vincular un segundo AuthSubject al mismo ActorRef. Linking entre distintos AuthSubject, incluido multi-issuer linking, queda fuera de C-BIND v1. Una futura versión/perfil podrá definir linking; `C-BIND/1` no lo permite ni lo presupone. | `HUMAN APPROVED` |

**Human Decision Closure:** `COMPLETE` (2026-09-07, mandato del custodio). D10, D12, D13 permanecen `DERIVABLE` (no HUMAN APPROVED). D16–D22 no están HUMAN APPROVED.

**Addendum de cierre de hallazgos de review (2026-09-07):** F-01 y F-02 del Normative Review Gate están `HUMAN APPROVED` como D23 y D24, y aplicadas a la Final Specification y al CDR Proposal. Eso **no** es NORMATIVE ACCEPTED.

**Siguiente fase:** Custodian / Governance Review de Final Specification + CDR proposal. `HUMAN APPROVED ≠ NORMATIVE ACCEPTED`. No schemas, conformance ni publicación.

---

## 1. Executive Decision Summary

**Contrato mínimo provisional tras HUMAN APPROVED (aún no normativo):**

```text
C-BIND v1 = Protocol Integration Profile
            Identity Binding only

AuthSubject  :=  issuer + subject
Bind         :=  vincular AuthSubject a un ActorRef YA existente
Resolve      :=  leer vigencia del vínculo
Revoke       :=  invalidar el vínculo, no el Actor

ActorRef     :=  semántica estable; formato NO impuesto
Proof        :=  requisito conceptual de suficiencia; formato NO impuesto
BindingStatus:=  VIGENTE | REVOCADO
NOT_FOUND    :=  resultado operacional, no estado del vínculo
Linking      :=  fuera de v1
```

**Pregunta central — respuesta recomendada:**

C-BIND v1 debe ser el contrato mínimo, estable, IdP-agnostic, domain-agnostic e implementation-agnostic que permite afirmar y consultar:

```text
este AuthSubject namespaced está (o no está) vigente como referencia de identidad de este Actor
```

sin convertirse en IdP, registro de identidad, motor de autorización, Trust Engine, wallet layer, blockchain identity ni capa de una vertical.

**Lote mínimo que el humano debe cerrar ahora** (el resto se deja fuera de v1 a propósito):

| ID | Decisión | Recomendación |
|----|----------|----------------|
| D01 | Naturaleza | **A** — Protocol Integration Profile |
| D02 | Proof | **A acotada** — obligatorio como suficiencia conceptual; sin formato |
| D03 | ¿Bind crea Actor? | **C** (con Bind = **B**) — provisioning ≠ binding |
| D04 | BindingStatus | **Modelo B** — `VIGENTE`/`REVOCADO`; ausencia = `NOT_FOUND` |
| D05 | Linking / multi-issuer unificado | **B/C** — fuera de v1 |
| D06 | ActorRef | **B** — solo semántica |
| D07 | Revocation | Solo invalida el Binding |
| D08 | Authority | Contextual; no inventar rol global |
| D09 | Versioning | Pin `C-BIND/1` + release `1.0.0` |
| D11 | Wallet | Sí, requisito explícito del perfil |
| D14 | Idempotency | Retry ≠ Rebind |
| D15 | CDR | Sí, **después** de aprobación humana; no crear el archivo ahora |

D01–D09, D11, D14, D15, D23, D24 están `HUMAN APPROVED`. D10, D12, D13 permanecen `DERIVABLE`. D16–D22 no están HUMAN APPROVED. Human Decision Closure **COMPLETE**. Ninguna fila es `ACCEPTED`.

---

## 2. Current Status

| Hecho | Evidencia | Categoría |
|-------|-----------|-----------|
| C-BIND no está en el canon | Cero ocurrencias en Libros/CDR salvo metaspec Draft | **CANONICAL** (hecho de repo) |
| Draft existe | `meta-specification/C-BIND-v1-SPECIFICATION-GOVERNANCE-DRAFT.md` | **PROPOSED** |
| Autoridad del Draft | `NORMATIVE AUTHORITY: PENDING` | declarado en el Draft |
| CDRs | CDR-001…007 **ACCEPTED**; ninguno adopta C-BIND | **CANONICAL** |
| `schemas/`, `conformance/`, `compiler/`, `standard/publication/` | No materializados | **CANONICAL** |
| Implementación | Ninguna | **CANONICAL** |
| Este reporte | Working report | **NORMATIVE AUTHORITY: NONE** |

Libros (manifests, no se re-auditan aquí): L0–L2 Draft `human-reviewed`; L3 migración `official` de Libro, ecosistema Draft; L3-DA `pending-human-review`; L4–L8 Libro `Published` ≠ contract release C-BIND.

---

## 3. Canonical Constraints

Límites que **ninguna** decisión humana de C-BIND puede contradecir. Si una opción los viola, es inválida aunque sea cómoda para una vertical.

| Constraint | Ancla | Implicación para C-BIND |
|------------|-------|-------------------------|
| Actor soberano; no fila `users` | L0 VI | C-BIND no es user database |
| `Actor ≠ Wallet` | L0 VI; L1 V; L2 IV | ActorRef ≠ address |
| Autenticado ≠ autorizado | L0 XVII | Bind es escritura; proof ≠ autoridad |
| Lectura por consentimiento/autoridad/regla | L0 XVIII | Resolve no es público por defecto |
| Identidad ≠ autenticación ≠ autorización ≠ address | L2 V; L5-003/004/005 | C-BIND = binding, no esos otros espacios |
| `Actor { identificador, referenciasDeIdentidad, tipo, estado }` | L2 IV | Binding especializa `referenciasDeIdentidad`; no redefine Actor |
| Relación es vínculo semántico | L2 XIV | Binding es una Relación, no una identidad |
| `REVOCADO ≠ NUNCA EXISTIÓ` | L2 XXXVII | Revoke conserva historia |
| Confianza emerge de relaciones | L0 VII | No hay `TrustState` que C-BIND deba setear |
| Minimización | L1 XIX–XX; L5 | Sin PII |
| Neutralidad tecnológica | L0; L1 LXI; L6 | Sin IdP, chain, DB, framework |
| L3 ≠ L3-DA ≠ C-BIND | Libros / README L3-DA | C-BIND no es Canon de Dominio ni Lenguaje Formal |
| Metaspec no legisla | CDR-001 | Este reporte y el Draft no son norma |
| Version ≠ estado; publicación citable ≠ `master` | CDR-003 | Vertical no pinean rama |

**DERIVED (no nombrado en Libros):** el *espacio* “Identity Binding” como perfil C-BIND. El campo canónico más cercano es `referenciasDeIdentidad`.

**PROPOSED (solo Draft):** nombres `C-BIND`, `AuthSubject`, `ActorRef`, `Bind`, `Resolve`, `BindingStatus`.

---

## 4. Decision Matrix

Estados permitidos en esta tabla: `OPEN` · `RECOMMENDED` · `REQUIRES HUMAN DECISION` · `OUT OF SCOPE`.

**Ninguna fila es `ACCEPTED`.**

| ID | Decisión | Opciones | Recomendación | Impacto | Estado |
| -- | -------- | -------- | ------------- | ------- | ------ |
| D01 | Naturaleza de C-BIND | A perfil / B primitivo / C componente de Libro / D otro | **A** | Sin enmienda L0–L8; evolución independiente | `HUMAN APPROVED` |
| D02 | Proof en Bind | A obligatorio / B opcional / C según método / D otro | **A acotada**: suficiencia conceptual; sin formato | Seguridad vs sobreespecificación | `HUMAN APPROVED` |
| D03 | ¿Bind crea Actor? | A crea / B solo vincula existente / C separar provisioning / D otro | **C**, con firma v1 = **B** | Evita identity registry | `HUMAN APPROVED` |
| D04 | BindingStatus | A incluye `NO_ENCONTRADO` / B status ≠ NOT_FOUND | **B** | Semántica de estado vs error | `HUMAN APPROVED` |
| D05 | Multi-issuer linking | A en v1 / B excluir / C operación futura / D otro | **B** ahora; **C** después | Privacidad, autoridad, correlación | `HUMAN APPROVED` |
| D06 | ActorRef | A formato / B semántica / C id cripto / D delegar todo | **B** | Neutralidad de implementación | `HUMAN APPROVED` |
| D07 | Efecto de Revoke | ¿borra Actor/historia/Trust? | **Solo invalida Binding** | Alineado a L2 XXXVII | `HUMAN APPROVED` |
| D08 | Quién Bind/Rebind/Revoke/Resolve | Rol global vs contextual | **Contextual**; no rol inventado | Evita gobernanza ficticia | `HUMAN APPROVED` |
| D09 | Version pin | `C-BIND/1` vs `1.0.0` vs ambos | **Ambos**: profile `C-BIND/1` + release `1.0.0` | Pin de vertical ≠ bump editorial | `HUMAN APPROVED` |
| D10 | Frontera vertical / MOC | ¿conceptos de vertical en contrato? | **NO** (recomendación) | `MOC → C-BIND` solamente | `DERIVABLE` (no HUMAN APPROVED) |
| D11 | Wallet inequality en el perfil | ¿requisito explícito v1? | **SÍ** | Impide wallet-identity | `HUMAN APPROVED` |
| D12 | Privacidad / correlación | Minimización vs registro rico | **Minimización**; sin legislación nueva | Correlación issuer+subject+ActorRef | `DERIVABLE` (no HUMAN APPROVED) |
| D13 | Error model | Catálogo amplio vs mínimo | **Mínimo de protocolo** | No errores de vertical | `DERIVABLE` en resultados; nombres `OPEN DECISION` menores |
| D14 | Idempotency | Retry = Rebind? | **Retry ≠ Rebind**; idempotencia semántica | Concurrencia / conflictos | `HUMAN APPROVED` |
| D15 | ¿CDR-008? | Crear ahora / después / no CDR | **Después** de aprobación; ID lo asigna el custodio | Gobernanza STANDARD.md | `HUMAN APPROVED` |
| D16 | ActorCondition en v1 | Incluir / excluir | **Excluir** de BindingView v1 | Evita colapsar con BindingStatus | `RECOMMENDED` · `REQUIRES HUMAN DECISION` |
| D17 | Rebind en v1 | Operación v1 / solo CONFLICT | **CONFLICT en v1**; Rebind como operación nombrada **mínima** o futura | Superficie | `RECOMMENDED` · `REQUIRES HUMAN DECISION` |
| D18 | Nombre `C-BIND` | Sí / otro | **Sí**, si se adopta el perfil | Léxico | `RECOMMENDED` · `REQUIRES HUMAN DECISION` |
| D19 | Issuer syntax / registry | En C-BIND / en dominio | **Campo en C-BIND; política en dominio** | No allowlist global | `RECOMMENDED` · `REQUIRES HUMAN DECISION` |
| D20 | Formalizar en L3-DA | Ahora / después / nunca v1 | **Fuera de v1** | L3-DA pending-human-review | `OUT OF SCOPE` (v1) |
| D21 | Formato cripto de Proof | JWT/VC/… | **Fuera de v1** | Neutralidad | `OUT OF SCOPE` |
| D22 | DID / UUID / address como ActorRef | Imponer | **Fuera de v1** | D06 | `OUT OF SCOPE` |
| D23 | ¿Purpose en BindingContext? (F-01) | Incluir / excluir | **Excluir.** BindingContext := `C-BIND/1` + AuthSubject + ActorRef | Unicidad de retry vs segundo Binding | `HUMAN APPROVED` |
| D24 | ¿Segundo AuthSubject al mismo ActorRef? (F-02) | Permitir / prohibir / linking | **Prohibir** en C-BIND/1; linking fuera de v1 | Cierra account linking operativo | `HUMAN APPROVED` |

---

## 5. Detailed Decision Analysis

Cada bloque: pregunta humana, opciones, recomendación, evidencia, qué **no** se cierra.

### D01 — Naturaleza de C-BIND

**Pregunta:** ¿A perfil / B primitivo constitucional / C componente de Libro / D otro?

**HUMAN DECISION REQUIRED**

| Opción | Encaje | Coste |
|--------|--------|-------|
| **A. Protocol Integration Profile** | Especializa L2 `referenciasDeIdentidad` + Relación sin nuevo artículo | CDR + spec versionada; **no** `CONSTITUTION UPDATE REQUIRED` |
| B. Constitutional Primitive | Nuevos artículos (probablemente L2) | Enmienda; mezcla integración con Constitución; frena evolución del contrato |
| C. Book-level (p. ej. insertar en L3 o Libro nuevo) | L3 es Canon de **Dominio** → contaminaría verticales; Libro nuevo = invención de capa | Rompe L3 ≠ integración; productiza el estándar |
| D | Solo si el humano nombra otra superficie ya existente (p. ej. solo CDR sin spec) | Débil: CDR no sustituye contrato pineable |

**Por qué A (RECOMMENDED):**

- La arquitectura ya separa Constitución / protocolo / implementación (L2 II: protocolo ≠ implementación).
- Un perfil vive en gobernanza/metaspec + release de contrato (CDR-003), no en L0.
- Permite `C-BIND/1` → `C-BIND/2` sin enmendar Actor.
- Evita que Trust-Native se lea como framework: no hay runtime, hay contrato.
- B o C convertirían un corte de *integración* en norma constitucional o de dominio.

**Respuesta esperada del humano:** `A` | `B` | `C` | `D: …`

---

### D02 — Proof obligatorio

**Pregunta:** ¿Bind requiere Proof en v1?

**HUMAN DECISION REQUIRED**

| Opción | Seguridad | Interop IdP | Privacidad | Complejidad | Riesgo |
|--------|-----------|-------------|------------|-------------|--------|
| A. Obligatorio (formato impuesto) | Alta | Baja: favorece un IdP/JWT | Puede filtrar claims | Alta | Sobreespecificación; viola L6 |
| **A acotada. Suficiencia conceptual, sin formato** | Alta *de contrato* | Alta | Proof sin PII | Media | Implementaciones deben definir *cómo* verifican |
| B. Opcional | Depende del canal | Fácil en un producto | Canal puede loguear más | Baja | Bind por “confianza de red” = Web2.5 |
| C. Según método | Variable | Fragmenta el perfil | Variable | Alta | C-BIND se vuelve menú de métodos |
| D | — | — | — | — | El humano debe nombrar |

**Qué significa “proof suficiente” (RECOMMENDED, no esquema cripto):**

```text
Proof suficiente  :=  evidencia verificable de que el AuthSubject
                      (issuer + subject) fue autenticado por ese issuer,
                      con vigencia y audiencia adecuadas al Bind,
                      sin exigir PII ni un algoritmo concreto.
```

C-BIND **no autentica** (L5-004). Consume evidencia. No es JWT spec, ni VC spec, ni OIDC OP.

Anti-replay (`nonce`, `issuedAt`, `expiresAt`): **recomendados como propiedades**, no como campos JSON congelados. Detalle de encoding: `OUT OF SCOPE` v1.

**Respuesta esperada:** `A acotada` | `B` | `C` | `D: …`

---

### D03 — ¿Bind crea Actor?

**Pregunta crítica.** El Draft deja OPEN si Bind puede crear ActorRef.

**HUMAN DECISION REQUIRED**

```text
A  Bind(AuthSubject) → crea Actor + Binding     = identity registry
B  Bind(AuthSubject, ActorRef existente) → Binding
C  Provisioning ⊥ Binding   (dos actos; C-BIND solo el segundo)
```

**RECOMMENDED: C como arquitectura; B como firma de Bind v1.**

```text
[fuera de C-BIND]  reconocimiento / alta de Actor  →  ActorRef
[C-BIND v1]        Bind(AuthSubject, ActorRef, Proof?, Context?, Version)
                   → Binding vigente | Error
```

**Por qué no A:**

- Convierte C-BIND en mecanismo de alta de identidad (L6-013 / L5-003 viven en otros espacios).
- Acopla onboarding de cada vertical al contrato.
- El Actor es primitivo **CANONICAL** (L0/L2); C-BIND no debe *producirlo*.
- Superficie normativa mayor: ciclo de vida de Actor, unicidad, recuperación.

**Consecuencia para verticales:** alguien *fuera* de C-BIND (protocolo de dominio, institución, perfil futuro de provisioning) debe existir o crear el Actor. Eso no es un “user signup” de Trust-Native; es no fingir que Bind = CREATE USER.

**Respuesta esperada:** `B` | `C` | `B+C` | `A` | `D: …`

---

### D04 — BindingStatus

**Pregunta:** ¿`NO_ENCONTRADO` es estado del vínculo?

**HUMAN DECISION REQUIRED**

**Modelo A (Draft candidato):** `VIGENTE | REVOCADO | NO_ENCONTRADO`

**Modelo B (RECOMMENDED):**

```text
BindingStatus  :=  VIGENTE | REVOCADO     // de un Binding que existió o existe
Resolve        →   BindingView | NOT_FOUND | Error
```

`NO_ENCONTRADO` describe **ausencia de conocimiento / ausencia de Binding**, no la vigencia de un Binding existente. Mezclarlo con status viola L2 XLI (estado = lo vigente de *algo que el protocolo considera*) y L2 XXXVII (revocado sigue existiendo históricamente).

Consecuencias B:

- `REVOKED` ≠ `NOT_FOUND` (historia vs nunca/no visible).
- Implementaciones no persisten un Binding “fantasma” con status NOT_FOUND.
- ActorCondition sigue fuera (D16).

**Respuesta esperada:** `B` | `A` | `D: …`

---

### D05 — Multi-issuer / Linking

**Pregunta:** ¿Unificar Issuer A+X y Issuer B+Y en el mismo Actor en v1?

**HUMAN DECISION REQUIRED**

**RECOMMENDED: B (excluir de v1) + C (operación futura de linking).**

v1 **sí** debe decir (esto no es linking):

```text
(issuer:A, subject:123) ≠ (issuer:B, subject:123)
```

Eso es namespacing, no account linking.

| Si linking entra en v1 | Riesgo |
|------------------------|--------|
| Seguridad | Hijack: demostrar control de dos IdP y fusionar Actores |
| Autoridad / consentimiento | ¿Quién afirma que A y B son el mismo soberano? L2 VIII no lo resuelve en C-BIND |
| Privacidad | Correlación cruzada de issuers (L1 XX; L0 VIII) |
| Complejidad | Consentimiento, pruebas duales, conflictos, revocación parcial |
| Normativa | Casi un producto de identity graph |

Sin linking, dos Bind a distintos issuers **no** implican el mismo Actor. La vertical **no** debe asumir fusión.

**Respuesta esperada:** `B` | `C` | `B+C` | `A`

---

### D06 — ActorRef

**Pregunta:** ¿Formato concreto, solo semántica, identificador cripto, o delegación total?

**HUMAN DECISION REQUIRED**

**RECOMMENDED: B — semántica.**

ActorRef **representa** una referencia estable a un Actor protocolario (L2 IV `identificador` + L2 VI continuidad). **No** es la Identidad Ontológica (L3-DA-013).

v1 debe **prohibir** equivalencias, no imponer encoding:

```text
ActorRef ≠ wallet address ≠ email ≠ IdP user ≠ usuario de vertical ≠ DID necesariamente
```

A/C congelan tecnología (viola L6). D (“el ecosistema decide todo”) deja el contrato ininterpretable (no hay invariante de igualdad/idempotencia).

**Respuesta esperada:** `B` | `A: <formato>` | `C` | `D`

---

### D07 — Revocation

**Pregunta:** ¿Qué invalida `Revoke(Binding)`?

**HUMAN DECISION REQUIRED**

**RECOMMENDED:**

```text
Revoke(Binding)  ⇒  BindingStatus = REVOCADO
                 ≠  eliminar Actor
                 ≠  eliminar AuthSubject en el IdP
                 ≠  borrar historial
                 ≠  bloquear Actor (ActorCondition)
                 ≠  modificar Trust
```

**CANONICAL:** L2 XXXVI–XXXVII. BindingStatus ≠ ActorCondition ≠ Trust (L0 VII; L3-DA-016 Estado ≠ Identidad).

Retry de Bind sobre vínculo revocado **no** reactiva (D14). Reactivar = Rebind autorizado (D17).

**Respuesta esperada:** `YES — solo Binding` | `NO — también …`

---

### D08 — Authority

**Qué está definido (CANONICAL):** Bind/Rebind/Revoke son escrituras ⇒ requieren autoridad contextual (L0 XVII; L2 VII–VIII). Resolve es lectura (L0 XVIII). Orígenes posibles: propiedad, atestación, credencial, consentimiento, delegación, gobernanza, regla de protocolo, autoridad institucional/legal (L2 VIII).

**Qué no está definido:** un rol `Binder` / `C-BIND Authority`. Inventarlo sería primitivo nuevo.

**RECOMMENDED:** C-BIND v1 declara:

```text
Bind, Rebind, Revoke  requieren autoridad verificable de procedencia
Resolve               requiere legitimidad de lectura
WHO                   lo especializa el dominio / gobernanza de la implementación
C-BIND                no publica un órgano global de bindings
```

**Fuera de v1:** matriz universal de quién puede Bind en todos los ecosistemas.

**Respuesta esperada:** `YES — contextual` | `NO — definir rol: …`

---

### D09 — Versioning / pin

**HUMAN DECISION REQUIRED** (no cerrada por este reporte)

| Plano | Identificador | Función |
|-------|---------------|---------|
| Profile / family | `C-BIND/1` | Negociación; breaking = `C-BIND/2` |
| Release | `1.0.0` | Artefacto citable (CDR-003) |

**RECOMMENDED:** ambos. Vertical pinean `C-BIND/1`. Release notes llevan `1.0.0`. Prohibido pin a `master`.

**Respuesta esperada:** `C-BIND/1 + 1.0.0` | `solo C-BIND/1` | `solo 1.0.0` | `otro: …`

---

### D10 — MOC

C-BIND **puede** ser consumido por una vertical **sin** conocerla.

```text
PERMITIDO (concepto):     Vertical → adapter → C-BIND → ActorRef
PROHIBIDO:                C-BIND → Privy / MOC / Artist / chain
PROHIBIDO:                Trust-Native → MOC
```

El contrato **no** nombra: Privy, Artist, Fan, Collaborator, Music Work, Track, Release, Split, Royalty, Marketplace, Order, USDC, Base, Avalanche, NestJS, Prisma.

Draft §37 y §43: **PASS** (menciones = exclusión / ejemplo etiquetado).

**RECOMMENDED:** el humano **afirma** esta frontera como requisito de adopción (D10 = YES, cero conceptos de vertical en el contrato).

**Respuesta esperada:** `YES — frontera cerrada` | `NO — incluir …` (esto último sería BOUNDARY VIOLATION)

---

### D11 — Wallet

**CANONICAL** `Actor ≠ Wallet ≠ Address`. **PROPOSED** en Draft: `ActorRef ≠ Wallet`.

**RECOMMENDED: SÍ** — dejarlo como **requisito normativo del perfil** C-BIND v1 (no hace falta enmendar L0: el perfil *repite la frontera* para implementadores que no leen L0).

Inconformidad: tratar address como ActorRef, o AuthSubject = address sin namespace de issuer.

**Respuesta esperada:** `YES` | `NO`

---

### D12 — Privacy

Riesgo real: el par `(AuthSubjectKey, ActorRef)` permite correlación entre IdP y protocolo.

**CANONICAL:** L1 XIX–XX, L5 privacidad. **No** se inventa legislación (GDPR-as-article).

**RECOMMENDED** que el perfil exija, en términos de arquitectura:

| Tema | Exigencia v1 |
|------|----------------|
| Minimización | Solo issuer, subject, proof sin PII, context de propósito, ActorRef, status, asOf, version |
| Exposición | Resolve ≠ perfil; no listar PII |
| Logging | Evidencia de Evento L2, no dump de IdP |
| Correlación | Linking fuera de v1 reduce cruce de issuers |
| Almacenamiento | No persistir PII “por si acaso” |
| Disclosure | Selective: Proof(condition) (L1 XX), no el expediente |

**Respuesta esperada:** `YES — minimización` | `modificación: …`

---

### D13 — Error model

**RECOMMENDED — taxonomía mínima** (no exhaustiva):

| Clase | Códigos | Naturaleza |
|-------|---------|------------|
| Entrada del contrato | `INVALID_SUBJECT`, `INVALID_ISSUER` (malformado), `UNSUPPORTED_VERSION` | Protocolo |
| Evidencia | `INVALID_PROOF` | Protocolo si D02 = A acotada |
| Autoridad | `UNAUTHORIZED_BIND` | Protocolo (escritura sin autoridad) |
| Invariante | `CONFLICT`, `REVOKED` | Protocolo |
| Resolución | `UNKNOWN_ACTOR`, `NOT_FOUND` | Protocolo / operacional (D04 B) |
| **No v1 / no protocolo** | `UNAUTHENTICATED` | Sesión/IdP; unificar con `INVALID_PROOF` |
| **No v1** | `SUSPENDED`, errores de dominio | ActorCondition / vertical |

`UNAUTHENTICATED` en el Draft es condicional: **RECOMMENDED** no adoptarlo como error C-BIND (escapa responsabilidad hacia autenticación).

**Respuesta esperada:** `YES — mínimo D13` | `añadir/quitar: …`

---

### D14 — Idempotency

**RECOMMENDED:**

```text
mismo AuthSubjectKey
+ mismo ActorRef objetivo (D03 B)
+ mismo contexto de contrato relevante
+ Bind repetido sin CONFLICT
⇒ mismo Binding vigente, mismo ActorRef
```

| Situación | Garantía v1 |
|-----------|-------------|
| Retry / duplicate | Idempotencia **semántica** |
| Concurrent Bind idéntico | Un vínculo vigente, no dos |
| Concurrent Bind a otro ActorRef | `CONFLICT` |
| Rebind | **No** es retry; exige autoridad distinta; no entra por Bind repetido |
| Bind tras `REVOCADO` | No reactiva |

C-BIND **no** especifica algoritmo de locks. Eso es implementación.

**Respuesta esperada:** `YES` | `modificación: …`

---

### D15 — ¿CDR-008?

**No crear el archivo en esta tarea.**

**RECOMMENDED:** el paso **correcto después** de aprobación humana de D01–D14 (lote mínimo) es un CDR Accepted que registre:

- adopción de C-BIND como **perfil** (si D01 = A);
- decisiones cerradas (no el texto largo del Draft entero);
- que schemas/conformance/runtime quedan **fuera** de ese CDR.

**Autoridad:** custodio humano (STANDARD.md; Agent no auto-Accepted).

**ID:** el siguiente libre *aparente* es 008. **El custodio asigna el ID.** No asumir el número.

**Relación con el Draft:** el CDR apunta a una spec que se *cierre* después (o en el mismo acto editorial humano). El Draft actual permanece no normativo hasta ese cierre.

**Alternativa peor:** publicar spec sin CDR → contradice “modificación significativa → CDR” (STANDARD.md).

**Alternativa B/C de D01:** CDR + **enmienda** / Libro — no recomendado.

**Respuesta esperada:** `YES — CDR tras aprobación, ID a asignar` | `NO — porque …`

---

### D16 / D17 / D18 / D19 (lote secundario, igual de humano)

- **D16 ActorCondition:** fuera de BindingView v1. `RECOMMENDED`.
- **D17 Rebind:** v1 debe prohibir overwrite silencioso (`CONFLICT`). Operación `Rebind` nombrada: recomendada **mínima** o **futura**; no bloquear v1 si CONFLICT+Revoke bastan. Humano elige.
- **D18 Nombre:** `C-BIND` si D01 = A. `RECOMMENDED`.
- **D19 Issuer:** campo obligatorio; **política de issuers reconocidos = dominio**, no allowlist en el perfil. `RECOMMENDED`.

---

## 6. Recommended Decisions

Paquete mínimo para que el siguiente paso sea **cerrar spec**, no reabrir arquitectura.

```text
D01  A     Protocol Integration Profile
D02  A*    Proof = suficiencia conceptual obligatoria; sin formato
D03  C+B   Provisioning fuera de C-BIND; Bind solo a ActorRef existente
D04  B     BindingStatus = VIGENTE | REVOCADO; NOT_FOUND operacional
D05  B/C   Linking fuera de v1
D06  B     ActorRef semántico
D07  YES   Revoke = Binding only
D08  CTX   Autoridad contextual; sin rol global
D09  BOTH  C-BIND/1 + release 1.0.0
D10  YES   Cero conceptos de vertical en el contrato
D11  YES   Actor ≠ Wallet explícito en el perfil
D12  MIN   Minimización; sin ley nueva
D13  MIN   Errores de protocolo listados; sin UNAUTHENTICATED
D14  YES   Idempotencia semántica; retry ≠ rebind
D15  LATER CDR tras aprobación humana; no crear archivo ahora
D16  OUT   ActorCondition fuera de v1 view
D18  C-BIND nombre de perfil
D19  Campo issuer en contrato; registry en dominio
```

Firma Bind recomendada (cambio respecto del Draft, **no aplicado** al Draft):

```text
Bind(AuthSubject, ActorRef, Proof, Context?, Version) → BindingView | Error
Resolve(ActorRef | AuthSubjectKey, Version) → BindingView | NOT_FOUND | Error
RevokeBinding(...) → BindingStatus=REVOCADO | Error
```

`ResolveBySubject`: útil para la vertical; **recomendado** como lectura simétrica; el humano puede decir NO.

---

## 7. Decisions Requiring Human Approval

El humano debe responder **explícitamente** (copiar y rellenar):

```text
D01 Naturaleza ............ [ A | B | C | D: ____ ]
D02 Proof ................. [ A acotada | B | C | D: ____ ]
D03 Bind crea Actor? ...... [ A | B | C | B+C | D: ____ ]
D04 BindingStatus ......... [ A | B | D: ____ ]
D05 Linking v1 ............ [ A | B | C | B+C ]
D06 ActorRef .............. [ A | B | C | D ]
D07 Revoke solo Binding ... [ YES | NO: ____ ]
D08 Authority contextual .. [ YES | NO, rol: ____ ]
D09 Version ............... [ C-BIND/1+1.0.0 | otro: ____ ]
D10 Cero MOC en contrato .. [ YES | NO: ____ ]
D11 Wallet explícito ...... [ YES | NO ]
D12 Minimización .......... [ YES | modificación: ____ ]
D13 Errores mínimos ....... [ YES | lista: ____ ]
D14 Retry ≠ Rebind ........ [ YES | NO ]
D15 CDR tras aprobación ... [ YES | NO ]
D16 ActorCondition out .... [ YES | NO ]
D17 Rebind en v1 .......... [ operación | solo CONFLICT | otro ]
D18 Nombre C-BIND ......... [ YES | otro: ____ ]
D19 Issuer policy en dominio [ YES | NO ]
```

Hasta que existan respuestas humanas, el estado de todas es `REQUIRES HUMAN DECISION`.

---

## 8. Explicitly Out of Scope

No resolver ahora (no afectan el corte interoperable mínimo si D01–D14 se cierran):

| Tema | Por qué fuera de v1 |
|------|---------------------|
| Wallet identity / address-as-Actor | Frontera D11; no diseñar wallet-bind |
| Blockchain identity | L1 LXI |
| DID como formato obligatorio | D06 |
| Privy / OAuth / IdP concreto | Neutralidad |
| Account linking | D05 |
| Trust scoring / reputation | No canónico; L0 VII |
| Authorization policy / roles | L5-005 / L3 |
| Payment, settlement | Dominio |
| Dominio de una vertical | L3 / producto |
| Formato de credential / proof cripto | D02 / D21 |
| Identity recovery | L2 VI / L3 LIX — otro perfil |
| Universal identity registry | D03 |
| Formalización L3-DA | Libro pending-human-review |
| Schemas productivos, conformance ejecutable, SDK, runtime | Tras spec + CDR + mandato de carpeta |
| Quién, en todos los mundos, puede Bind | D08 contextual |

---

## 9. Architectural Consequences

Decisiones de **deuda irreversible** (priorizadas):

```text
D01 = B o C
↓ primitivo o Libro
↓ CONSECUENCIA ARQUITECTÓNICA: C-BIND escala con la Constitución/dominio
↓ CONSECUENCIA NORMATIVA: CONSTITUTION UPDATE o contaminación L3
↓ IMPLEMENTACIÓN: cada bump de contrato parece enmienda
↓ RIESGO: Trust-Native se lee como framework de identidad
```

```text
D03 = A  (Bind crea Actor)
↓ C-BIND = registry
↓ NORMA: ciclo de vida de Actor dentro del perfil de integración
↓ IMPL: onboarding de todas las verticales pasa por C-BIND
↓ RIESGO: user database constitucional de facto
```

```text
D02 = B  (proof opcional) o formato JWT obligatorio
↓ canal-trust o un IdP
↓ RIESGO: Web2.5 o vendor lock
```

```text
D05 = A  (linking v1)
↓ grafo de correlación
↓ RIESGO: C-BIND = account linking product
```

```text
D04 = A  (NOT_FOUND como status)
↓ estados fantasma
↓ RIESGO: REVOCADO se confunde con ausencia; se pierde historia L2 XXXVII
```

```text
D06 = A/C  (UUID/DID/address)
↓ identidad = identificador técnico
↓ RIESGO: contradice L3-DA-013 / L5-003 / L0 VI
```

```text
D08 = rol global inventado
↓ gobernanza ficticia
↓ RIESGO: primitivo no canónico
```

D09/D10/D11 mal elegidos son graves pero **reversibles editorialmente** si aún no hay implementaciones; D03/D01/D05 mal cerrados generan deuda de datos.

---

## 10. MOC Boundary

```text
MOC  →  C-BIND     PERMITIDO (consumo futuro de contrato publicado)
C-BIND → MOC       PROHIBIDO
Trust-Native → MOC PROHIBIDO
```

**Violación en este reporte:** ninguna. **Violación en el Draft:** ninguna normativa (solo ejemplo etiquetado).

Una vertical puede **esperar** sin construir Web2.5 *si*:

1. Trata al sujeto del IdP como **AuthSubject**, no como Actor.
2. No iguala wallet = usuario = autoridad.
3. Mantiene mapeos de producto (roles de dominio) **dentro** de la vertical.
4. No publica un “Actor MOC” pretendiendo ser Trust-Native.

Web2.5 sería: `users` + Privy + address como identidad canónica. Eso **no** es un puente hacia C-BIND; es el anti-patrón que C-BIND existe para evitar. Esperar = no solidificar ese colapso.

---

## 11. Wallet Boundary

```text
Actor     ≠ Wallet
ActorRef  ≠ Wallet Address
AuthSubject ≠ Wallet Address   (address, si acaso, sería subject namespaced por un issuer de wallets; aún así ≠ ActorRef)
```

Requisito de perfil **RECOMMENDED** (D11). Implementación que use address como Actor viola el perfil y L0/L1/L2.

---

## 12. Privacy Boundary

Cruce mínimo: `issuer + subject + ActorRef + status`. Linking v1 multiplicaría correlaciones: por eso D05 fuera.

C-BIND no es base de perfiles. Eventos L2 no son analytics de producto.

---

## 13. Governance Consequences

Si el humano aprueba el paquete §6:

1. Sigue **sin** haber norma C-BIND hasta CDR Accepted + spec cerrada + (eventual) release.
2. Agent **no** inserta CDR, **no** cambia el Draft, **no** crea `schemas/`.
3. Custodio es el único que puede `ACCEPTED`.
4. `standard/publication/` y `conformance/` siguen reservados hasta mandato.
5. L5/L6 `Published` de Libro **no** publica este contrato.

---

## 14. Normative Path After Approval

```text
HUMAN DECISION CLOSURE     ← este reporte (análisis)
        ↓
HUMAN APPROVED             ← respuestas §7 (solo el custodio)
        ↓
C-BIND v1 APPROVED         ← paquete de decisiones, aún no spec final
        ↓
FINAL SPECIFICATION        ← cerrar texto del perfil (otro acto; no este)
        ↓
CDR (ID asignado; ~008)    ← adopción procesal; NO crear ahora
        ↓
SCHEMAS                    ← mandato de carpeta schemas/
        ↓
TEST VECTORS
        ↓
CONFORMANCE                ← mandato conformance/
        ↓
VERSIONED PUBLICATION      ← citable ≠ master (CDR-003)
        ↓
ONLY THEN
        ↓
VERTICAL ADAPTER / CONSUMPTION
```

**Prohibido:** Draft → Implementation.

---

## 15. Implementation Gate

| Gate | ¿Pasado? |
|------|----------|
| Decisiones humanas §7 respondidas | **NO** |
| Spec final (no este Draft) | **NO** |
| CDR Accepted de adopción | **NO** |
| Schema / vectores / conformance | **NO** |
| Release citable `C-BIND/1` | **NO** |
| Runtime / SDK / adapter de vertical | **BLOQUEADO** |

Hasta el release citable, ninguna vertical debe importar implementación interna de Trust-Native ni pinear `master`.

---

## 16. Nota sobre el texto previo

Las secciones 1–15 y el formulario §7 se conservan como **histórico de recomendaciones**. Donde contradigan el registro `HUMAN APPROVED` del encabezado, **prevalece el registro**. El siguiente agente no debe relitigar D01–D09, D11, D14, D15, D23, D24.

---

# GATE REPORT — APPROVED DECISIONS REGISTRATION

```text
RECOMMENDED ≠ HUMAN APPROVED
HUMAN APPROVED ≠ NORMATIVE ACCEPTED
```

## HUMAN APPROVED DECISIONS

| ID | Tema | Decisión humana | Estado |
| -- | ---- | --------------- | ------ |
| D01 | Naturaleza | **A** — Protocol Integration Profile | `HUMAN APPROVED` |
| D02 | Proof | Obligatorio como suficiencia; sin formato cripto | `HUMAN APPROVED` |
| D03 | Actor creation | Bind **no** crea Actor; provisioning ≠ binding | `HUMAN APPROVED` |
| D04 | BindingStatus | `VIGENTE` \| `REVOCADO`; `NOT_FOUND` no es status | `HUMAN APPROVED` |
| D05 | Linking | Multi-issuer linking **fuera** de v1 | `HUMAN APPROVED` |
| D06 | ActorRef | Solo semántica; sin formato | `HUMAN APPROVED` |
| D07 | Revocation | Solo invalida el Binding | `HUMAN APPROVED` |
| D08 | Authority | Contextual; sin rol/admin global | `HUMAN APPROVED` |
| D09 | Versioning | Profile `C-BIND/1` + release `1.0.0` | `HUMAN APPROVED` |
| D11 | Wallet | Separación explícita Actor/ActorRef/AuthSubject ≠ wallet/address | `HUMAN APPROVED` |
| D15 | CDR | Después del cierre de decisiones; **no** crear el archivo ahora; ID según gobernanza | `HUMAN APPROVED` |
| D23 | BindingContext / purpose (F-01) | Purpose **no** forma parte del BindingContext. BindingContext := `C-BIND/1` + AuthSubject + ActorRef objetivo. Cambio de purpose ≠ nuevo Binding | `HUMAN APPROVED` |
| D24 | Segundo AuthSubject (F-02) | **No** vincular un segundo AuthSubject al mismo ActorRef. Linking fuera de v1; `C-BIND/1` no lo presupone | `HUMAN APPROVED` |

Ninguna de estas filas es `ACCEPTED` ni canon.

### Invariantes cerrados por esas aprobaciones

```text
1. Bind ≠ Authenticate          (D02 consume proof; no es IdP; L5-004 CANONICAL)
2. Bind ≠ Provision Actor       (D03)
3. BindingStatus ≠ TrustState   (D07; L0 VII CANONICAL)
4. Revoke(Binding) ≠ Delete(Actor)  (D07; L2 XXXVII CANONICAL)
5. ActorRef ≠ Wallet Address    (D11; L0 VI CANONICAL)
6. C-BIND ≠ MOC / vertical      (D01 perfil ≠ dominio; ver D10 DERIVABLE)
7. Vertical → C-BIND            nunca C-BIND → Vertical  (D01; D10 DERIVABLE)
```

### Reversibilidad (C-BIND/1)

| Decisión | ¿Reversible en C-BIND/1 sin romper el pin? | Dependencia |
|----------|--------------------------------------------|-------------|
| D01 perfil | Elevar a primitivo exige enmienda; no cambia el wire de /1 | Gobernanza |
| D02 proof obligatorio | Quitar el requisito = **breaking** `/1`. Añadir formatos = aditivo | **Fuerte en /1** |
| D03 no crea Actor | Permitir CREATE en /1 = **breaking**. Otro perfil/major puede provisionar | **Fuerte en /1** |
| D04 status | Añadir valores puede ser minor; reintroducir NOT_FOUND como status confunde /1 | Media |
| D05 linking fuera | Linking futuro = capacidad **aditiva** (`/1.x` o `/2`), no obliga a quitar /1 | Baja (ausencia es reversible por adición) |
| D06 semántica only | Imponer UUID/DID/address en /1 = **breaking** | Fuerte si se congela mal; hoy **agnóstico** es reversible por adición en major |
| D07 revoke = binding | Side-effects sobre Actor/Trust en /1 = **breaking** | Fuerte |
| D08 contextual | Un rol global nuevo sería superficie nueva, no reinterpretar /1 | Media |
| D09 `C-BIND/1` + `1.0.0` | El pin **es** la dependencia de las verticales | **Fuerte** |
| D11 wallet | Relajar = contradice L0; no es opcional | **Fuerte (canónica)** |
| D15 CDR posterior | Procesal; no afecta el contrato wire | Nula |
| D23 purpose fuera de BindingContext | Incluir purpose como discriminante de Binding en /1 = **breaking** | **Fuerte en /1** |
| D24 no segundo AuthSubject vigente | Permitir linking / segundo vigente en /1 = **breaking**; linking futuro = aditivo en otro perfil/major | **Fuerte en /1** |

### Test de no-scope

Las aprobaciones **no** introducen Privy, OAuth, OIDC, DID, VC, Ethereum, Base, Avalanche, USDC, Payments, Royalty, Artist, Fan, Marketplace, Order, NestJS, Prisma como dependencias. DID/VC aparecen solo como formatos **prohibidos de imponer** (D02, D06).

---

## ADDENDUM — F-01 / F-02 HUMAN APPROVED (2026-09-07)

Cierra los hallazgos MATERIAL del Normative Review Gate. **No** es aceptación normativa.

### D23 — BindingContext (F-01)

**Fuente:** mandato explícito del custodio.

```text
Purpose NO forma parte del BindingContext normativo de C-BIND v1.

BindingContext := C-BIND/1 + AuthSubject + ActorRef objetivo.

Un cambio de purpose no convierte la operación en un nuevo binding
ni permite un segundo binding.

Purpose puede existir como metadata contextual
fuera del contrato de identidad de C-BIND/1.
```

**No se decide aquí:** encoding de purpose en una capa superior. C-BIND/1 no lo consume para identidad ni para idempotencia.

### D24 — Segundo AuthSubject (F-02)

**Fuente:** mandato explícito del custodio.

```text
C-BIND v1 NO permite vincular un segundo AuthSubject al mismo ActorRef.

El linking entre distintos AuthSubject, incluyendo multi-issuer linking,
queda fuera de C-BIND v1.

Una futura versión/perfil podrá definir explícitamente linking,
pero C-BIND/1 no lo permite ni lo presupone.
```

**Caso cerrado:** `Bind(AuthSubject₂, ActorRef con Binding VIGENTE de AuthSubject₁)` no está permitido; no es linking; resultado de trabajo `CONFLICT`.

**No se inventa aquí:** operación de sucesor/linking tras `REVOCADO` del primer AuthSubject. C-BIND/1 no define esa operación. Reactivar el mismo BindingContext sobre `REVOCADO` sigue sin ser retry (D14).

---

## OPEN / DERIVABLE DECISIONS

| ID | Tema | Recomendación previa | Decisión humana | Estado |
| -- | ---- | -------------------- | --------------- | ------ |
| D10 | Frontera vertical / MOC | Cero conceptos de vertical en el contrato; `Vertical → C-BIND` | **No respondida** | `DERIVABLE` |
| D12 | Privacy | Minimización; sin legislación nueva; sin PII | **No respondida** | `DERIVABLE` |
| D13 | Error model | Catálogo mínimo de protocolo; sin `UNAUTHENTICATED` | **No respondida** | `DERIVABLE` (resultados) / `OPEN DECISION` (nombres literales, no bloqueante si la spec usa códigos de trabajo) |
| D14 | Idempotency | Mismo contexto de binding; retry ≠ rebind; no segundo ActorRef vigente | **YES — aprobado (2026-09-07)** | `HUMAN APPROVED` |

### D10 — DERIVABLE (no HUMAN APPROVED)

**Derivación inequívoca:** D01 (perfil de integración, no platform/dominio) + L3 ≠ C-BIND (**CANONICAL**) + D05 (no merging/asociación automática) ⇒ el contrato **no puede** contener tipos de vertical. Flecha: `Vertical → C-BIND`.

### D12 — DERIVABLE (no HUMAN APPROVED)

**Derivación:** L1 XIX–XX y L5 (**CANONICAL**) + D02 + D05 + D06 ⇒ C-BIND no exige PII; cruce mínimo = campos del contrato.

### D13 — DERIVABLE (resultados; códigos de trabajo en spec)

Resultados implicados por D02/D03/D04/D07/D08/D09. Códigos de trabajo en la Final Specification. `UNAUTHENTICATED` no se deriva.

### D14 — HUMAN APPROVED (2026-09-07)

Idempotencia semántica para retry del mismo contexto de binding. Retry ≠ Rebind. Retry no crea Binding nuevo ni ActorRef distinto. Bind que cambia el vínculo no es retry. Idempotencia ≠ múltiples ActorRef vigentes por AuthSubject. Sin formato de idempotency key / request ID / nonce / hash / storage.

---

## NORMATIVE CONSEQUENCES

- Perfil, no enmienda L0–L8.
- Human Decision Closure **COMPLETE**.
- `HUMAN APPROVED ≠ NORMATIVE ACCEPTED`.
- CDR: propuesta en metaspec; **no** `standard/cdr/CDR-008.md` hasta asignación de ID y aceptación (D15).
- Draft de gobernanza permanece histórico (`PENDING`).
- Spec final: `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md`.
- Propuesta CDR: `meta-specification/C-BIND-v1-CDR-PROPOSAL.md`.

---

## C-BIND v1 CONTRACT AFTER HUMAN APPROVAL

Ver `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md`. Resumen:

```text
Bind(AuthSubject, existing ActorRef, sufficient Proof, C-BIND/1)
  mismo BindingContext + retry     → mismo Binding / mismo ActorRef
  purpose distinto                 → sigue siendo el mismo BindingContext (D23)
  distinto ActorRef                → no es retry (CONFLICT)
  segundo AuthSubject, mismo ActorRef vigente → no permitido (D24; CONFLICT; no linking)
Revoke → Binding REVOCADO ≠ Delete(Actor)
Resolve → BindingView | NOT_FOUND | Error
```

---

## IMPLEMENTATION BLOCKERS

- Spec final **aún no** es NORMATIVE ACCEPTED.
- CDR **PROPOSED**, no ACCEPTED.
- Sin schemas, conformance, publication, runtime.

**Prohibido:** spec file → implementation.

---

## FINALIZATION GATE

```text
HUMAN DECISION CLOSURE: COMPLETE
FINAL SPECIFICATION:    PREPARED (pending CDR Accepted)
NORMATIVE ACCEPTED:     NO
PUBLICATION:            NO
IMPLEMENTATION:         NO

GATE TO IMPLEMENTATION: BLOCKED
GATE TO CDR REVIEW:     READY
```

---

## NEXT REQUIRED HUMAN ACTION

```text
HUMAN DECISION CLOSURE COMPLETE.
F-01 / F-02 (D23 / D24) HUMAN APPROVED and applied to Final Specification + CDR Proposal.

Next phase:
Custodian / Governance Review of C-BIND v1 Final Specification
+ CDR proposal (ID to be assigned; do not treat as ACCEPTED).

No implementation yet.
No schemas.
No conformance.
No publication.
```

```text
STATUS: WORKING REPORT
NORMATIVE AUTHORITY: NONE
IMPLEMENTATION STATUS: NONE
HUMAN DECISION CLOSURE: COMPLETE
```
