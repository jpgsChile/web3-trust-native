# C-BIND v1 — FINAL SPECIFICATION

```text
Profile:                 C-BIND/1
Release (artefacto):     1.0.0
Type:                    Protocol Integration Profile
STATUS:                  ACCEPTED AS PROTOCOL INTEGRATION PROFILE (CDR-008)
NORMATIVE AUTHORITY:     CDR-008 (procedural; not Constitution; not a Book)
HUMAN APPROVED:          YES (Decision Closure COMPLETE)
NORMATIVE ACCEPTED:      YES (profile via CDR-008)
IMPLEMENTATION STATUS:   NONE
PUBLICATION:             NONE
```

```text
HUMAN APPROVED  ≠  NORMATIVE ACCEPTED  ≠  CANONICAL
```

Este documento **no** es Constitución y **no** es Libro. Es el texto de contrato del perfil adoptado por **CDR-008** (`ACCEPTED`, 2026-09-07). **No** publica el ecosistema ni autoriza implementación por sí solo.

Incorpora las decisiones `HUMAN APPROVED` D01–D09, D11, D14, D15, D23 (F-01) y D24 (F-02). D10, D12 y D13 entran solo como `DERIVABLE` (no HUMAN APPROVED). D16–D22 del closure report no están HUMAN APPROVED.

El Draft `C-BIND-v1-SPECIFICATION-GOVERNANCE-DRAFT.md` permanece histórico. CDR: `standard/cdr/CDR-008-c-bind-v1.md`.

Antecedentes: `C-BIND-v1-HUMAN-DECISION-CLOSURE-REPORT.md`, CDR-001, CDR-003, L0, L1, L2, L5.

---

## 1. Purpose

C-BIND/1 define el contrato mínimo de **Identity Binding**:

```text
AuthSubject  --Bind-->  Binding(existing ActorRef)
ActorRef     --Resolve-->  BindingView | NOT_FOUND
Binding      --Revoke-->  REVOCADO
```

Permite a una vertical vincular un sujeto autenticado *externo* a un Actor protocolario **ya existente**, sin que Trust-Native se convierta en IdP, registry de identidad, motor de autorización, Trust Engine, wallet provider, blockchain identity ni aplicación de dominio.

**CANONICAL (hogar):** L2 Art. IV `referenciasDeIdentidad`; L2 Art. XIV Relación.  
**HUMAN APPROVED (D01):** perfil de integración, no primitivo constitucional.

---

## 2. Classification of statements

| Marca | Significado |
|-------|-------------|
| **CANONICAL** | Libro / CDR Accepted |
| **HUMAN APPROVED** | Decisión de custodio registrada |
| **DERIVABLE** | Consecuencia de lo anterior; no decisión independiente |
| **PROPOSED** | Redacción de este perfil; no canon hasta NORMATIVE ACCEPTED |
| **OUT OF SCOPE** | Fuera de C-BIND/1 |

---

## 3. Position

```text
Authentication  ≠  Identity Binding  ≠  Identity
        ≠  Authority  ≠  Authorization  ≠  Trust  ≠  Wallet
```

C-BIND/1 ocupa **solo** Identity Binding. **HUMAN APPROVED (D01).**

```text
Identity Provisioning  ≠  Identity Binding     HUMAN APPROVED (D03)
```

---

## 4. Identifiers

| Plano | Valor | Fuente |
|-------|-------|--------|
| Profile family / major | `C-BIND/1` | **HUMAN APPROVED (D09)** |
| Release version | `1.0.0` | **HUMAN APPROVED (D09)** |

Una vertical pinea `C-BIND/1`. El número `1.0.0` identifica el artefacto de release **cuando exista** (CDR-003). **Prohibido** pinear `master`.

Cambio de semántica Bind / ActorRef / Conflict / idempotencia ⇒ `C-BIND/2`. Campos opcionales no breaking ⇒ minor de release, mismo `C-BIND/1`. **PROPOSED** (política de compatibilidad).

---

## 5. Terms

| Término | Estatus | Definición |
|---------|---------|------------|
| Actor | **CANONICAL** | Entidad protocolaria soberana; ≠ wallet ≠ address (L0 VI; L2 IV) |
| Identidad | **CANONICAL** | Distinta de autenticación, autorización y address (L2 V; L5-003) |
| AuthSubject | **PROPOSED** / **DERIVABLE (D05)** | Sujeto autenticado externo, namespaced: `issuer` + `subject` |
| AuthSubjectKey | **PROPOSED** | `issuer` concatenado conceptualmente con `subject` |
| Issuer | **PROPOSED** | Namespace del emisor del subject; no es allowlist global |
| Subject | **PROPOSED** | Identificador opaco *dentro de* un issuer |
| ActorRef | **HUMAN APPROVED (D06)** | Referencia semántica estable a un Actor; sin formato impuesto |
| Binding | **PROPOSED** | Relación `AuthSubject ──REFERENCIA_DE_IDENTIDAD──> Actor` |
| BindingStatus | **HUMAN APPROVED (D04)** | `VIGENTE` \| `REVOCADO` |
| BindingContext | **HUMAN APPROVED (D14, D23)** | Identidad conceptual del intento de Bind; ver §11. **No** incluye purpose |
| Proof | **HUMAN APPROVED (D02)** | Evidencia de suficiencia de autenticación ya ocurrida; sin formato |
| BindingView | **PROPOSED** | Resultado mínimo de Resolve |
| Retry | **HUMAN APPROVED (D14)** | Reintento del **mismo** BindingContext |
| Rebind | **HUMAN APPROVED (D14)** | Operación **distinta**: cambiar el vínculo; no es retry |

---

## 6. AuthSubject

```text
AuthSubject := (issuer, subject)
```

**DERIVABLE (D05):** `(issuer:A, subject:S) ≠ (issuer:B, subject:S)`.

`issuer` es obligatorio. Un string `subject` solo no es namespace. **DERIVABLE (D05, colisión).**

Sintaxis concreta de `issuer` (URI u otra): **no impuesta**. Política de issuers reconocidos: dominio / gobernanza de la implementación, **no** este perfil. **DERIVABLE (D08).**

**Prohibido en AuthSubject (DERIVABLE D12 / L1 XX):** email, nombre, teléfono, perfil, datos de vertical.

```text
AuthSubject ≠ ActorRef ≠ Wallet Address     HUMAN APPROVED (D11)
```

---

## 7. ActorRef

ActorRef nombra un Actor (L2 IV `identificador` + continuidad L2 VI) **sin** ser la Identidad Ontológica.

**HUMAN APPROVED (D06):** este perfil **no** impone UUID, DID, address, hash, wallet ni encoding.

```text
ActorRef ≠ Wallet
ActorRef ≠ Wallet Address
ActorRef ≠ email
ActorRef ≠ usuario de IdP
ActorRef ≠ usuario de vertical
ActorRef ≠ DID necesariamente
```

**HUMAN APPROVED (D11)** las desigualdades wallet/address. El resto **DERIVABLE**.

Revocar un Binding **no** destruye el ActorRef. **HUMAN APPROVED (D07).**

---

## 8. Binding

Un Binding es la Relación protocolaria (**CANONICAL** género: L2 XIV) que asocia un AuthSubjectKey a un ActorRef.

Invariantes **HUMAN APPROVED**:

1. Bind no crea Actor (**D03**).
2. Un AuthSubjectKey tiene **como máximo un** ActorRef **vigente** (**D05** + **D14**: idempotencia ≠ múltiples vigentes).
3. Un ActorRef tiene **como máximo un** AuthSubjectKey **vigente**. Bind de un AuthSubject distinto hacia un ActorRef con Binding `VIGENTE` de otro AuthSubject **no está permitido** (**D24** / F-02).
4. BindingStatus ∈ {`VIGENTE`, `REVOCADO`} (**D04**).
5. `REVOCADO ≠ NUNCA EXISTIÓ` (**CANONICAL** L2 XXXVII; **D07**).
6. Binding no otorga autoridad ni capacidades (**CANONICAL** L0 XVII; L5-005).

Linking entre distintos AuthSubject — incluido multi-issuer linking, account linking, subject merging, issuer correlation, identity merging, automatic linking e implicit cross-issuer equivalence — está **fuera de C-BIND/1**. **HUMAN APPROVED (D05, D24).** Una futura versión/perfil podrá definir linking; `C-BIND/1` no lo permite ni lo presupone.

---

## 9. Proof

**HUMAN APPROVED (D02).** Bind **requiere** Proof de **suficiencia**. C-BIND **no autentica**.

```text
Proof suficiente := evidencia verificable de que el AuthSubject
                    (issuer + subject) fue autenticado por ese issuer,
                    con vigencia adecuada al Bind,
                    sin exigir PII ni un algoritmo, firma, JWT, OAuth,
                    DID, VC ni proveedor concreto.
```

C-BIND no es IdP (**CANONICAL** L5-004).

---

## 10. Operations

Firma conceptual (**PROPOSED** alineada a D03/D02/D09/D23):

```text
Bind(AuthSubject, ActorRef, Proof, ProfileVersion)
  → BindingView | Error

Resolve(ActorRef, ProfileVersion)
  → BindingView | NOT_FOUND | Error

Revoke(Binding | AuthSubjectKey, ProfileVersion)
  → BindingStatus REVOCADO | Error
```

Purpose/alcance **no** forma parte del contrato de identidad de `C-BIND/1`. **HUMAN APPROVED (D23 / F-01).** Puede existir como metadata contextual **fuera** de este contrato; un cambio de purpose **no** convierte la operación en un Binding nuevo ni permite un segundo Binding.

Resolve por AuthSubjectKey: **no** está HUMAN APPROVED como operación separada. Una implementación **puede** ofrecerlo como lectura; no forma parte del lote cerrado. Si se expone, hereda L0 XVIII.

**Rebind** no se especifica como operación nombrada de C-BIND/1. Un Bind con **otro** ActorRef para un AuthSubjectKey ya vigente **no** es retry (**D14**) y **no** fusiona (**D05**). Resultado: `CONFLICT` (código de trabajo, **DERIVABLE D13**).

Un Bind de un **AuthSubject distinto** hacia un ActorRef que ya tiene Binding `VIGENTE` de otro AuthSubject **no está permitido** en C-BIND/1. **No** es linking. Resultado: `CONFLICT` (código de trabajo, **DERIVABLE D13**). **HUMAN APPROVED (D24 / F-02).**

---

## 11. BindingContext and idempotency

**HUMAN APPROVED (D14, D23).**

### 11.1 BindingContext

El **mismo contexto de binding** es la identidad conceptual del intento, **no** una clave técnica.

**HUMAN APPROVED (D23 / F-01):**

```text
BindingContext :=
  profile C-BIND/1
  + AuthSubject (issuer + subject)
  + ActorRef objetivo
```

Purpose **no** forma parte del BindingContext normativo de C-BIND v1. Un cambio de purpose no produce un Binding distinto ni un segundo Binding.

No incluye: purpose, proveedor de IdP como marca, blockchain, wallet, request ID, nonce, hash, idempotency key, ni mecanismo de almacenamiento.

Dos intentos tienen el **mismo** BindingContext cuando coinciden esos tres elementos conceptuales. Un intento que cambia el ActorRef objetivo tiene **otro** contexto.

**No se aprueba** formato de idempotency key, request ID, nonce, hash ni storage.

### 11.2 Retry

Un **retry** es un Bind posterior con el **mismo** BindingContext.

Garantías:

```text
retry
  ⇒ no crea un Binding nuevo
  ⇒ no produce un ActorRef diferente
  ⇒ si ya existe Binding VIGENTE para ese contexto,
     el resultado semántico es ese mismo Binding / mismo ActorRef
```

Un Bind posterior con el mismo `C-BIND/1` + AuthSubject + ActorRef objetivo, **aunque** la implementación adjunte purpose distinto como metadata externa, **es retry**. **HUMAN APPROVED (D23).**

La implementación **puede** registrar evidencia de reintento (L2 Evento). Eso no duplica el vínculo vigente.

### 11.3 Retry ≠ Rebind

```text
Retry   = mismo BindingContext
Rebind  = pretender cambiar el vínculo (p. ej. otro ActorRef)
```

Cambiar purpose **no** es Rebind. **HUMAN APPROVED (D23).**

Rebind no se trata como retry. Idempotencia **no** autoriza múltiples ActorRef vigentes para un AuthSubject ni múltiples AuthSubject vigentes para un ActorRef (**D24**).

### 11.4 Retry y REVOCADO

Un retry **no** reactiva un Binding `REVOCADO`. **DERIVABLE (D07 + D14).** Reactivar exige autoridad de cambio de vigencia (fuera de retry). C-BIND/1 no nombra esa operación.

---

## 12. BindingStatus and Resolve

**HUMAN APPROVED (D04).**

```text
BindingStatus := VIGENTE | REVOCADO
```

`NOT_FOUND` **no** es BindingStatus. Es resultado operacional de Resolve cuando no hay Binding conocido para el ActorRef (o clave consultada).

```text
BindingStatus  ≠  ActorCondition  ≠  Trust     HUMAN APPROVED (D07)
```

ActorCondition **no** forma parte de BindingView en C-BIND/1. **DERIVABLE** (evitar colapso; no HUMAN APPROVED como D16).

BindingView mínimo **PROPOSED** / **DERIVABLE (D12)**:

```text
actorRef
bindingStatus          // ausente si NOT_FOUND
asOf
profileVersion         // C-BIND/1
```

Sin nombre, email, perfil, wallet, balances, roles de dominio, Trust Score.

---

## 13. Revocation

**HUMAN APPROVED (D07).**

`Revoke` pone BindingStatus = `REVOCADO`. Conserva historia (**CANONICAL** L2 XXXVII).

No implica: delete Actor, block Actor, cambio de TrustState, delete identidad, delete historial, revoke wallet, revoke capacidades de negocio.

---

## 14. Authority

**HUMAN APPROVED (D08)** + **CANONICAL** L0 XVII / L2 VII–VIII / L0 XVIII.

```text
Bind, Revoke  = escrituras ⇒ autoridad contextual verificable
Resolve       = lectura    ⇒ legitimidad de lectura
Proof         ≠ autoridad
authenticated ≠ authorized
```

C-BIND/1 **no** inventa rol universal, admin global, autoridad central ni órgano de bindings.

Quién concreta Bind/Revoke/Resolve lo especializa el dominio o la gobernanza de la implementación.

---

## 15. Wallet

**HUMAN APPROVED (D11)** + **CANONICAL** L0 VI, L1 V, L2 IV.

```text
Actor     ≠ Wallet
ActorRef  ≠ Wallet Address
AuthSubject ≠ Wallet Address
```

Una address no es ActorRef. Una address no es AuthSubject salvo como `subject` *dentro de* un `issuer` que namespacingie ese esquema; aún así ≠ ActorRef.

C-BIND/1 no define wallet identity.

---

## 16. Privacy

**DERIVABLE (D12)** — L1 XIX–XX, L5. No legislación nueva. No HUMAN APPROVED.

C-BIND/1 no exige PII. Campos que cruzan el boundary de identidad: AuthSubject (issuer, subject), Proof sin PII, ActorRef, BindingStatus, asOf, profile version. Purpose, si existe, es metadata **fuera** del contrato de identidad (D23).

---

## 17. Vertical boundary

**DERIVABLE (D10)** — D01 + L3 ≠ perfil. No HUMAN APPROVED.

```text
Vertical → C-BIND/1     permitido (consumo futuro)
C-BIND/1 → Vertical     prohibido
Trust-Native → Vertical prohibido
```

El contrato **no** contiene conceptos de una vertical (música, roles de producto, pagos, chains, IdP nombrados, frameworks).

---

## 18. Error outcomes

**DERIVABLE (D13).** Códigos = **PROPOSED** (trabajo). No HUMAN APPROVED como catálogo.

| Código de trabajo | Cuándo |
|-------------------|--------|
| `INVALID_SUBJECT` | subject ausente o no usable como identificador opaco |
| `INVALID_ISSUER` | issuer ausente (malformación). Issuer no reconocido = política de dominio, no un código global obligatorio |
| `INVALID_PROOF` | proof ausente o no suficiente (D02) |
| `UNAUTHORIZED_BIND` | falta autoridad contextual (D08; L0 XVII) |
| `UNKNOWN_ACTOR` | ActorRef no denota un Actor existente (D03) |
| `CONFLICT` | AuthSubjectKey con Binding VIGENTE hacia **otro** ActorRef (**D14**); **o** ActorRef con Binding VIGENTE hacia **otro** AuthSubjectKey (**D24**). No es linking |
| `REVOKED` | retry o Bind sobre Binding REVOCADO sin operación de cambio de vigencia (D07, D14) |
| `NOT_FOUND` | Resolve: no hay Binding conocido — **no** es BindingStatus (D04) |
| `UNSUPPORTED_VERSION` | profile ≠ `C-BIND/1` (D09) |

No usar `UNAUTHENTICATED` (sería autenticación). No errores de dominio.

---

## 19. Evidence

**DERIVABLE** L2 XLVI. Evento mínimo de Bind/Revoke: acción, AuthSubjectKey, ActorRef, tiempo, indicación de autoridad/proof — sin perfil. C-BIND no es sistema de logs.

---

## 20. Conformance (design only)

**OUT OF SCOPE de este acto.** Tras CDR Accepted y mandato de carpeta `conformance/`:

Golden: Bind nuevo a Actor existente; retry idempotente (mismo BindingContext, incluido Bind con purpose distinto); issuer distinto ≠ mismo AuthSubject; ActorRef ≠ address.  
Negative: issuer/subject inválido; proof insuficiente; CONFLICT (otro ActorRef **o** segundo AuthSubject al mismo ActorRef vigente); unauthorized; retry sobre REVOCADO; PII exigida; address-as-Actor; contrato de un IdP concreto; purpose como discriminante de un segundo Binding.

No hay test vectors ni suite en este repositorio.

---

## 21. Out of scope

```text
Actor provisioning
Authentication / IdP / login UX
Authorization / roles / capabilities de negocio
Trust scoring / TrustState
Wallet identity
Blockchain identity
DID/VC/JWT/OAuth como formato impuesto
Multi-issuer linking / merging / segundo AuthSubject al mismo ActorRef
Identity recovery
Universal identity registry
Runtime, SDK, schemas productivos, conformance ejecutable
```

---

## 22. Implementation neutrality

**CANONICAL** L6; L1 LXI. C-BIND/1 no impone chain, DB, lenguaje, cloud, IdP, wallet. Cabe off-chain, on-chain, hybrid, institutional o distributed **si** se preservan los invariantes.

Ninguna implementación es el estándar (STANDARD.md).

---

## 23. Normative path

```text
HUMAN APPROVED (complete)
    ↓
this Final Specification
    ↓
CDR-008 ACCEPTED                  ← AQUÍ (perfil adoptado procesalmente)
    ↓
schemas / test vectors            ← mandato de carpeta
    ↓
conformance
    ↓
versioned publication ≠ master
    ↓
implementation / vertical adapter
```

**CONSTITUTION UPDATE REQUIRED:** no, mientras C-BIND siga siendo perfil (D01).

---

## 24. Document control

| Artefacto | Rol |
|-----------|-----|
| Este archivo | Texto de contrato del perfil (CDR-008) |
| `standard/cdr/CDR-008-c-bind-v1.md` | CDR Accepted |
| `C-BIND-v1-CDR-PROPOSAL.md` | Propuesta histórica |
| `C-BIND-v1-SPECIFICATION-GOVERNANCE-DRAFT.md` | Histórico; DRAFT |
| `C-BIND-v1-HUMAN-DECISION-CLOSURE-REPORT.md` | Registro de decisiones; no norma |
| `constitution/**` | Canon; no modificado |

```text
STATUS: ACCEPTED AS PROTOCOL INTEGRATION PROFILE (CDR-008)
NORMATIVE AUTHORITY: CDR-008
IMPLEMENTATION STATUS: NONE
PUBLICATION: NONE
```
