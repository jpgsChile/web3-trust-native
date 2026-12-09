# C-BIND v1 — SPECIFICATION & GOVERNANCE DRAFT

```text
STATUS: DRAFT
NORMATIVE AUTHORITY: PENDING
IMPLEMENTATION STATUS: NONE
SURFACE: meta-specification (explica / propone; NO enmienda la Constitución)
```

Este documento **no** es Constitución, **no** es Libro, **no** es CDR Accepted y **no** es publicación Official.

Toda afirmación lleva una de estas categorías:

| Categoría | Significado |
|-----------|-------------|
| **CANONICAL** | Está explícitamente en un Libro con autoridad de trabajo o efectiva según CDR-001. |
| **DERIVED** | Consecuencia razonable de principios canónicos; no está nombrada literalmente. |
| **PROPOSED** | Propuesta nueva de C-BIND v1. No es canon. |
| **OPEN DECISION** | Requiere decisión humana antes de formar parte del contrato. |
| **OUT OF SCOPE** | No pertenece a C-BIND v1. |

**PROPOSED ≠ CANONICAL.** Ninguna sección de este Draft se aplica como norma por el solo hecho de existir en el repositorio.

---

## 1. Document Status

| Campo | Valor | Estatus |
|-------|-------|---------|
| Nombre propuesto | C-BIND | **PROPOSED — OPEN DECISION** |
| Versión propuesta | 1.0.0 | **PROPOSED — OPEN DECISION** |
| Identificador de contrato propuesto | `C-BIND/1` | **PROPOSED — OPEN DECISION** |
| Estado de este artefacto | Draft / Human Review Required | **PROPOSED** |
| Tipo propuesto | Protocol Integration Profile | **PROPOSED — OPEN DECISION** |
| Autoridad normativa | Ninguna hasta CDR Accepted + mandato de publicación | **CANONICAL** (CDR-001: metaspec no legisla) |
| Implementación | Ninguna | **CANONICAL** (hecho del repositorio) |
| Superficie | `meta-specification/` | **DERIVED** (carpeta existente; este archivo es nuevo) |

**Inspección de repositorio (2026-09-07), no se asume el audit previo:**

- Cero ocurrencias de `C-BIND`, `AuthSubject`, `ActorRef`, `BindingStatus` en el árbol. **CANONICAL** (hecho).
- `schemas/`, `compiler/`, `conformance/`, `examples/`, `standard/publication/`, `standard/versioning/`: **no materializados**. **CANONICAL** (Repository Architecture; Readme).
- CDRs existentes: CDR-001 … CDR-007, todos **ACCEPTED**. Ninguno adopta C-BIND. **CANONICAL**.
- `constitutionalVersion` publicada: **no existe**. Ecosistema Draft `0.1.0`. **CANONICAL** (CDR-003, STANDARD.md).
- Este Draft **no** modifica Libros, manifests ni CDR Accepted.

Libros citados (plano operativo de manifests, 2026-09-07):

| Libro | Identidad | Migración | status JSON | Nota |
|-------|-----------|-----------|-------------|------|
| L0 | Constitución | `human-reviewed` | Draft | No Official de ecosistema |
| L1 | Arquitectura | `human-reviewed` | Draft | |
| L2 | Protocolo | `human-reviewed` | Draft | |
| L3 | Canon de Dominio | `official` (cierre de Libro) | Draft | ≠ L3-DA; no Official de ecosistema |
| L3-DA | Lenguaje Formal | `pending-human-review` | Draft | Autoridad de trabajo; ≠ L3 ≠ L3-D |
| L4 | UNE | `human-reviewed` | Published (Libro) | ≠ contract release C-BIND |
| L5 | Seguridad y Privacidad | `human-reviewed` | Published (Libro) | ≠ API de integración |
| L6 | Infraestructura | `human-reviewed` | Published (Libro) | ≠ runtime de identidad |
| L7 | Materialización Institucional | `human-reviewed` | Published (Libro) | Fuera de C-BIND |
| L8 | Agentes Institucionales | `human-reviewed` | Published (Libro) | Fuera de C-BIND |

**CANONICAL:** publicación de Libro ≠ `constitutionalVersion` Official del ecosistema (CDR-001, CDR-003).

Divergencia observada (no “corregida”): `meta-specification/Repository Architecture.md` aún describe L3-DA y L4–L8 como `historical-only` / stub. Los manifests y BOOK actuales no coinciden con esa frase. Este Draft usa manifests + Libros. **HUMAN REVIEW** de la metaspec de arquitectura queda fuera de C-BIND.

---

## 2. Executive Summary

C-BIND v1 se propone como **perfil de integración protocolaria** que formaliza un único corte:

```text
AuthSubject  --Bind-->  ActorRef  --Resolve-->  BindingView
```

**DERIVED:** ese corte es compatible con L0 Art. VI (`Actor ≠ Wallet`), L0 Art. XVII (autenticado ≠ autorizado), L2 Art. IV (`referenciasDeIdentidad`), L2 Art. V (identidad ≠ autenticación ≠ autorización ≠ address), L5-003/004/005 y L6-013.

**PROPOSED:** el nombre, las operaciones y el contrato versionado.

**No hace** de Trust-Native un IdP, backend, framework, plataforma, user database, wallet provider ni protocolo de una vertical.

Una vertical consume, si se publica, una **superficie de contrato versionada**. No consume `constitution/`, `.cursor/`, `master` ni una implementación interna.

**Recomendación (no decisión):** adoptar C-BIND v1 como perfil derivado, no como primitivo constitucional nuevo. **PROPOSED — HUMAN DECISION REQUIRED.** Camino perfil: **no** exige `CONSTITUTION UPDATE REQUIRED`. Camino primitivo: sí.

---

## 3. Authority Classification

Precedencia **CANONICAL** (CDR-001):

```text
L0 > L1 > L2 > L3 > L3-DA > L4 > L5 > L6 > L7 > L8
```

Superficies **CANONICAL**:

```text
Constitución (Libros)  >  STANDARD / CDR  >  Metaespecificación  >  Tooling (.cursor)
```

Este Draft es **metaspecificación propuesta**. Si contradice un Libro, prevalece el Libro.

| Afirmación | Categoría |
|------------|-----------|
| Actor es primitivo protocolario | **CANONICAL** (L0 VI, L2 IV) |
| Actor ≠ Wallet ≠ Address | **CANONICAL** (L0 VI, L1 V, L2 IV) |
| Identidad ≠ autenticación ≠ autorización | **CANONICAL** (L2 V, L5-004, L5-005) |
| `referenciasDeIdentidad` forma parte del Actor | **CANONICAL** (L2 IV) |
| C-BIND, AuthSubject, ActorRef, Bind, Resolve | **PROPOSED** |
| C-BIND es perfil, no Libro | **PROPOSED — OPEN DECISION** |
| Enum BindingStatus congelado | **OPEN DECISION** |
| Autoridad concreta de Bind/Rebind/Revoke | **OPEN DECISION** |

---

## 4. Problem Statement

**CANONICAL (problema institucional):** las personas no deben modelarse como filas `users` (L0 VI). El protocolo modela Actores soberanos. Una wallet no es el Actor. Estar autenticado no autoriza a escribir (L0 XVII).

**DERIVED (problema de integración):** una vertical obtiene un sujeto de un sistema de autenticación externo y necesita una referencia protocolaria al Actor, sin colapsar:

```text
sesión de IdP  =  usuario de producto  =  wallet  =  Actor  =  autoridad
```

**PROPOSED (qué C-BIND cubre):** el vínculo namespaced `AuthSubject → ActorRef` y la resolución de vigencia de ese vínculo.

**OUT OF SCOPE:** autenticar al humano; emitir sesiones de aplicación; modelar roles de dominio; custodiar perfiles.

---

## 5. Architectural Placement

Separación verificada contra el repositorio:

| Espacio | Estatus | Ancla |
|---------|---------|-------|
| Authentication | **CANONICAL** | L5-004 Autenticación Institucional; L2 V |
| Identity Binding | **DERIVED** | L2 IV `referenciasDeIdentidad`; L5-004 “autenticación vinculada a identidad reconocida” |
| Identity | **CANONICAL** | L2 V; L5-003 Identidad Digital Soberana; L3-DA-013 Identidad Ontológica (trabajo, pending-human-review) |
| Authority | **CANONICAL** | L0 XVII; L1 VI–VII; L2 VII–VIII |
| Authorization | **CANONICAL** | L5-005; L0 XVII |
| Trust | **CANONICAL** | L0 VII (emerge de relaciones); **no** hay primitivo `TrustState` |
| Wallet | **CANONICAL** | L0 VI; L1 V; L2 IV — cuenta criptográfica, no Actor |
| Domain User | **CANONICAL** como Actor de dominio | L3 IX–XI (artista, paciente, … son ejemplos de dominio, no tipos C-BIND) |

```text
Authentication  ≠  Identity Binding  ≠  Identity
        ≠  Authority  ≠  Authorization  ≠  Trust
        ≠  Wallet  ≠  Domain User
```

**PROPOSED:** C-BIND ocupa **solo** Identity Binding.

No absorbe autenticación (IdP / L5-004), identidad ontológica (L3-DA-013), autoridad (L2 VII), autorización de negocio (L5-005), grafo de confianza (L1 VIII–IX) ni tipos L3.

Hogar conceptual **DERIVED**:

```text
L0  Actor soberano; autenticado ≠ autorizado
L1  Modelo de Actores; minimización; Claim → Attestation → Proof
L2  Actor.referenciasDeIdentidad; Relación; Estado; Evento; Revocación
L5  Identidad ≠ identificador ≠ autenticación ≠ autorización
L6  Infraestructura de Identidad materializa; no legisla el contrato
```

L3 **no** es el hogar: convertiría C-BIND en canon de un dominio. L3-DA **no** es el contrato publicable mientras esté `pending-human-review`; puede ser lenguaje futuro de formalización. **OPEN DECISION:** cuándo (si acaso) expresar C-BIND en L3-DA.

---

## 6. Scope

**PROPOSED — IN SCOPE v1** (contrato mínimo):

| Tema | Qué cubre |
|------|-----------|
| AuthSubject namespaced | `issuer` + `subject` |
| Vínculo | AuthSubject vigente → un ActorRef |
| ActorRef | Referencia protocolaria al Actor, no la identidad misma |
| Bind | Crear o reafirmar el vínculo |
| Resolve | Leer vigencia / vista mínima |
| BindingStatus | Estado del *vínculo* (valores no congelados) |
| Idempotencia | Bind repetido sin conflicto = mismo ActorRef |
| Conflictos | Mismo AuthSubject → otro ActorRef = CONFLICT |
| Revocación del binding | Vigencia mutable; historia inmutable |
| Autoridad del binding | Bind es escritura; requiere autoridad (quién: OPEN) |
| Versionamiento | Pin de contrato ≠ `master` |
| Evidencia mínima | Evento / prueba de que Bind ocurrió y fue autorizado |
| Privacidad | Referencias mínimas; sin PII |
| Interoperabilidad | IdP-agnostic, domain-agnostic, implementation-agnostic |

---

## 7. Non-Goals

**OUT OF SCOPE** — justificación:

| Exclusión | Por qué |
|-----------|---------|
| Autenticación | L5-004 es proceso distinto; C-BIND no demuestra “quién eres” |
| IdP / login UX | Neutralidad tecnológica (L0; L6); no subordinar a un proveedor |
| Sesiones de aplicación | Materialización L7 / vertical, no protocolo de binding |
| Perfiles, email, nombre, teléfono | L1 XX minimización; L5 privacidad |
| Artist / Fan / Collaborator / roles de dominio | L3 Canon de Dominio; meterlos aquí = **BOUNDARY VIOLATION** |
| Royalties, payments, marketplace | Dominio / producto |
| Wallet como identidad | Contradice L0 VI, L1 V, L2 IV |
| Authorization de negocio | L5-005; Bind no concede capacidades |
| Trust Score / reputation | No existen como primitivos; L0 VII es relacional |
| Blockchain específica | L1 LXI Chain Neutrality; L3 LXX blockchain es consecuencia |
| Base de datos / backend / SDK | Trust-Native no es software; STANDARD.md lo prohíbe como identidad del estándar |
| UNE runtime / WTNC | `compiler/` no materializado; WTNC no es autoridad (STANDARD.md) |

---

## 8. Terminology

| Término | Estatus | Definición | Fuente / fundamento |
| ------- | ------- | ---------- | ------------------- |
| Actor | **CANONICAL** | Entidad reconocible en el dominio, capaz de relaciones protocolarias; soberana; ≠ cuenta de operación | L0 VI; L2 IV |
| Identidad | **CANONICAL** | Lo que permite determinar qué entidad actúa o es referenciada; distinta de autenticación, autorización y address | L2 V; L5-003 |
| Identidad Ontológica | **CANONICAL** (L3-DA trabajo) | Continuidad conceptual de una Entidad; no es UUID/DID/address | L3-DA-013 (`pending-human-review`) |
| Identidad Digital Soberana | **CANONICAL** | Representación institucional verificable; ≠ identificador técnico, cuenta, address ni mecanismo de autenticación | L5-003 |
| Authentication / Autenticación Institucional | **CANONICAL** | Proceso de demostrar identidad; no es login ni la identidad misma | L5-004; L2 V |
| Authority / Autoridad | **CANONICAL** | Legitimidad de un Actor para una acción en contexto; no se infiere de autenticación ni de `msg.sender` | L0 XVII; L2 VII–VIII |
| Authorization / Autorización | **CANONICAL** | Capacidades conferidas; no es consecuencia automática de autenticación | L5-005 |
| Wallet | **CANONICAL** | Cuenta criptográfica / mecanismo de control; no identidad completa | L0 VI; L1 XXV; L2 IV |
| Resource / Recurso | **CANONICAL** | Entidad protocolaria con semántica de dominio; identidad estable ≠ URL/SQL | L2 XII–XIII; L3 XIII |
| Relationship / Relación | **CANONICAL** | Vínculo semántico entre Actores, Recursos u otras entidades | L2 XIV; L3-DA-015 |
| Revocation / Revocación | **CANONICAL** | Mecanismo explícito que produce estado verificable; `REVOCADO ≠ NUNCA EXISTIÓ` | L2 XXXVI–XXXVII |
| Proof / Prueba | **CANONICAL** (concepto) | Lo demostrable (cadena Claim → Attestation → Proof) | L1 XXIV; L2 vocabulario |
| Estado | **CANONICAL** | Lo que el protocolo considera vigente; deriva de transiciones válidas | L2 XLI–XLII |
| Evento | **CANONICAL** | Registro de transición relevante `{actor, acción, recurso, contexto, tiempo}` | L2 XLVI |
| referenciasDeIdentidad | **CANONICAL** | Campo conceptual del Actor | L2 IV |
| Actor.identificador | **CANONICAL** | Campo conceptual del Actor; no prescribe formato | L2 IV |
| Actor.estado | **CANONICAL** (campo) | Existe; **sin** enum canónico | L2 IV |
| Confianza / Universo de Confianza | **CANONICAL** | Emerge de relaciones verificables; no es un enum C-BIND | L0 VII |
| **C-BIND** | **PROPOSED** | Perfil de integración: Bind/Resolve de referencias de identidad | Este Draft |
| **AuthSubject** | **PROPOSED** | Sujeto autenticado *externo*, namespaced por issuer | Este Draft; ancla L5 identificador técnico / identidad operacional |
| **Issuer** | **PROPOSED** (nombre) | Namespace del emisor del sujeto; no es por sí la Autenticación Institucional | L5-004 “mecanismo”; política de reconocimiento = OPEN |
| **Subject** | **PROPOSED** (nombre) | Identificador opaco *dentro de* un issuer | — |
| **ActorRef** | **PROPOSED** | Referencia protocolaria estable a un Actor | L2 `identificador` + continuidad L2 VI |
| **Binding** | **PROPOSED** (nombre) | Relación `AuthSubject ──REFERENCIA_DE_IDENTIDAD──> Actor` | L2 IV, XIV |
| **BindingStatus** | **PROPOSED** | Vigencia del vínculo, no de la persona ni de la confianza | L2 XXXVII; L3-DA-016 (Estado ≠ Identidad) |
| **ActorCondition** | **PROPOSED** (nombre) | Condición de ciclo de vida del Actor si el protocolo la modela | L2 IV `estado`; L3-DA-016 ejemplos |
| **BindingView** | **PROPOSED** | Resultado mínimo de Resolve | — |
| **Bind** / **Resolve** | **PROPOSED** | Operaciones del contrato | — |
| **Rebind** | **PROPOSED** | Cambio autorizado de ActorRef para un AuthSubject; ≠ retry | — |
| **Linking** | **PROPOSED** | Asociar varios AuthSubjects a un mismo ActorRef | L5-003 múltiples identificadores |
| TrustState | **OUT OF SCOPE** | No es primitivo canónico ni de C-BIND v1 | — |
| Trust Score | **OUT OF SCOPE** | No canónico | — |

---

## 9. AuthSubject

**PROPOSED:**

```text
AuthSubject := (issuer, subject)
AuthSubjectKey := issuer + subject
```

`issuer` es **obligatorio** en v1. **DERIVED:** sin namespace, `subject` colisiona entre proveedores y viola unicidad institucional (L6-013) y la no equivalencia de identidades entre contextos (L0 VIII: compartir criptografía ≠ compartir información/dominio).

Campos evaluados:

| Campo | v1 | Estatus |
|-------|----|---------|
| `issuer` | Obligatorio | **PROPOSED** (obligatoriedad); fundamento **DERIVED** |
| `subject` | Obligatorio | **PROPOSED** |
| `proof` | Ver §18 | **OPEN DECISION** (obligatorio vs opcional) |
| `context` | Recomendado (propósito / alcance / audiencia) | **DERIVED** (L0 VIII propósito+autoridad+consentimiento+alcance) |
| `version` | Versión del contrato C-BIND, no del IdP | **PROPOSED** |

**Prohibido en AuthSubject (PROPOSED, alineado a L1 XX / L5):** email, nombre, teléfono, perfil, datos de vertical, datos de negocio.

AuthSubject **no** es el Actor. **DERIVED** de L5-003 (identificador técnico ≠ identidad institucional) y L5-004 (autenticación ≠ identidad).

---

## 10. Issuer

**PROPOSED:** `issuer` identifica el **namespace del emisor** del `subject`. Es un identificador de procedencia, no una “autoridad universal”.

Forma concreta (URI vs identificador institucional vs string libre): **OPEN DECISION**.

Recomendación **PROPOSED** (no congelada): URI o identificador estable del emisor (p. ej. issuer OIDC / DID del IdP / identificador institucional), **sin** enumerar proveedores en el contrato.

**No** asumir que cualquier string es un issuer confiable. **DERIVED** de L2 VIII (autoridad con procedencia) y L5-004 (resistencia a suplantación).

| Pregunta | Dónde vive | Estatus |
|----------|------------|---------|
| Campo `issuer` en AuthSubject | Contrato C-BIND | **PROPOSED** |
| Sintaxis del identificador | Contrato o schema futuro | **OPEN DECISION** |
| **Política de qué issuers se reconocen** | Dominio + gobernanza institucional, **no** el texto C-BIND | **OPEN DECISION** — **DERIVED** que no pertenece al perfil genérico |
| Autenticar contra el IdP | IdP / vertical / L5-004 | **OUT OF SCOPE** de C-BIND |

C-BIND valida que `issuer` esté presente y bien formado según el contrato. **Quién** está en la allowlist es política del dominio que implementa.

---

## 11. Subject

**PROPOSED:** `subject` solo tiene significado dentro del namespace de su `issuer`.

```text
(issuer:A, subject:123)  ≠  (issuer:B, subject:123)
```

aunque el string `123` sea idéntico.

**DERIVED:** L0 VIII (contextos de dominio no se fusionan por compartir un identificador); L5-003 (múltiples identificadores técnicos).

`subject` es opaco para C-BIND: no se interpreta como email, handle, address ni user id de producto.

---

## 12. ActorRef

**PROPOSED:** ActorRef es una referencia **estable** a un Actor protocolario (L2 IV), suficiente para nombrarlo en Bind/Resolve/Eventos, **sin** ser la Identidad Ontológica (L3-DA-013) ni un identificador técnico único obligatorio.

**DERIVED:**

- Continúa ante rotación de claves, cambio de wallet, sustitución de proveedor (L2 VI).
- Puede corresponder a `Actor.identificador` en una implementación, pero el contrato **no** congela el formato.
- Relación con `referenciasDeIdentidad`: el AuthSubject es **una** referencia; ActorRef nombra al Actor.

```text
ActorRef ≠ wallet
ActorRef ≠ blockchain address
ActorRef ≠ email
ActorRef ≠ usuario de un IdP concreto
ActorRef ≠ usuario de una vertical
ActorRef ≠ DID necesariamente
```

**CANONICAL** las desigualdades wallet/address (L0 VI, L2 IV). **DERIVED** el resto.

Formato (UUID, DID, URN, hash, otro): **OPEN DECISION**. Prohibido afirmar un formato en v1 sin esa decisión.

Un ActorRef **no** se destruye porque se revoque un binding (L2 XXXVII).

---

## 13. Binding

**PROPOSED:** Binding es la Relación protocolaria:

```text
AuthSubject  ──REFERENCIA_DE_IDENTIDAD──>  Actor
```

**DERIVED** del género Relación (L2 XIV) y del campo `referenciasDeIdentidad` (L2 IV).

Invariantes **PROPOSED** (derivados de L2 XLV / L6 unicidad):

1. Un `AuthSubjectKey` tiene **como máximo un** ActorRef **vigente**.
2. Un ActorRef **puede** tener varios AuthSubjects (linking: §22, posiblemente no v1).
3. Bind no otorga Autoridad ni Capacidades.
4. Historia del Binding ≠ vigencia actual (L2 XXXVII) — **CANONICAL** el principio; **PROPOSED** aplicarlo al Binding.

El Binding es información protocolaria, no una fila privada de la vertical (L1 XIII estado autoritativo, cuando el dominio exija verificabilidad independiente). **DERIVED:** no obliga blockchain (L1 LXI).

---

## 14. Bind Operation

**PROPOSED:**

```text
Bind(AuthSubject, Proof?, Context?, ContractVersion) → ActorRef | Error
```

### Entradas

| Entrada | Obligatorio v1 | Notas |
|---------|----------------|-------|
| AuthSubject (`issuer`, `subject`) | Sí | §9–§11 |
| Proof | **OPEN DECISION** | Recomendación: sí, §18 |
| Context | Recomendado | propósito, alcance, audiencia |
| ContractVersion | Sí | p. ej. `C-BIND/1` |

### Precondiciones **PROPOSED** (plantilla L2 XLII–XLIII)

```text
TRANSICIÓN VÁLIDA  ⇔
  ENTRADA VÁLIDA (issuer, subject, version)
+ AUTORIDAD VÁLIDA para Bind
+ PROOF suficiente según política v1
+ CONTEXTO VÁLIDO
+ NO CONFLICTO de AuthSubjectKey vigente con otro ActorRef
+ REGLAS DEL PERFIL
```

### Autoridad

Bind es **escritura**. **CANONICAL:** no basta `authenticated == true` (L0 XVII). Quién posee la capacidad de Bind: **OPEN DECISION** (§24).

### Resultado

- Éxito: `ActorRef` del vínculo vigente.
- Idempotente si el mismo AuthSubjectKey ya apunta a ese ActorRef (§19).
- Error: §31.

### Efectos **PROPOSED**

- Si no existe vínculo vigente ni ActorRef previo bajo las reglas de creación: crear Binding vigente y, **si** la política de autoridad lo permite, asociar/crear ActorRef. **OPEN DECISION:** si Bind puede *crear* Actor o solo *vincular* a un Actor ya existente.
- No duplicar Actor por reintento.
- No fusionar Actores.
- No publicar PII.

### Evidencia **DERIVED** (L2 XLVI; L5-004 patrón de evidencia)

Evento mínimo: acción Bind, AuthSubjectKey, ActorRef, contexto, tiempo, indicación de autoridad/proof (no el perfil del usuario).

---

## 15. Resolve Operation

**PROPOSED:**

```text
Resolve(ActorRef, ContractVersion) → BindingView | Error
```

**OPEN DECISION:** si Resolve también admite lookup por AuthSubjectKey (`ResolveBySubject`). Recomendación v1: **sí**, como operación de lectura simétrica; si se rechaza, documentarlo.

### BindingView mínimo **PROPOSED**

| Campo | Incluir | Motivo |
|-------|---------|--------|
| `actorRef` | Sí | Identificar el Actor |
| `bindingStatus` | Sí | Vigencia del vínculo consultado |
| `asOf` | Sí | Momento de la vista |
| `contractVersion` | Sí | Negociación |
| AuthSubjectKeys vigentes (issuer+subject, sin PII) | Opcional / OPEN | Necesario para interoperar; no es perfil |
| `actorCondition` | Solo si se adopta §17 | No por defecto |
| Evidencia de procedencia (issuer namespaced) | Mínima | No email/nombre |

### Prohibido en BindingView **PROPOSED**

nombre, email, teléfono, Artist, Fan, Collaborator, wallet, balance, royalties, marketplace, perfil de vertical, Trust Score.

Resolve **no** es `GetUserProfile()`.

### Lectura

**CANONICAL:** READ requiere ownership ∨ consent ∨ delegated capability ∨ protocol rule (L0 XVIII). Quién puede Resolve: **OPEN DECISION** (§24). Recomendación **PROPOSED:** más amplia que Bind, pero no pública universal por defecto.

---

## 16. BindingStatus

**PROPOSED — no congelar sin decisión humana.**

Candidatos iniciales:

```text
VIGENTE
REVOCADO
NO_ENCONTRADO
```

| Valor | Significado propuesto | Estatus |
|-------|----------------------|---------|
| `VIGENTE` | Existe Binding y su vigencia actual es afirmativa | **PROPOSED** |
| `REVOCADO` | Existió Binding; vigencia actual negativa; historia conservada | **DERIVED** de L2 XXXVII |
| `NO_ENCONTRADO` | Resolve no conoce el ActorRef / AuthSubjectKey | **PROPOSED** — es resultado, no estado almacenado del Actor |

**Prohibido** tratar BindingStatus como equivalente a ActorCondition o a Trust.

**OPEN DECISION:** adoptar este conjunto, ampliarlo (`SUSPENDIDO` del *vínculo*) o dejarlo abierto a perfiles de dominio.

Este Draft **no** congela el enum. Hasta decisión humana, los tres valores son **candidatos de trabajo**.

---

## 17. ActorCondition

**CANONICAL:** el Actor tiene `estado` (L2 IV) sin valores; las máquinas de estado son de dominio (L2 XLVIII–L); L3-DA-016: el Estado no es Identidad Ontológica (ejemplos: activa, suspendida — ilustración, no catálogo C-BIND).

**PROPOSED:** ActorCondition es opcional en C-BIND v1.

**Recomendación:** **v1 no incluye** ActorCondition en BindingView por defecto.

Si una implementación modela condición del Actor, **no** la use como BindingStatus ni como confianza.

```text
ActorCondition  ≠  BindingStatus  ≠  Trust
existencia/ciclo del Actor  ≠  vigencia del vínculo  ≠  relaciones verificables
```

**OPEN DECISION:** incluir o excluir ActorCondition de v1.

---

## 18. Proof

Pregunta: ¿C-BIND autentica o consume evidencia de autenticación ya realizada?

**Recomendación PROPOSED:** C-BIND **NO autentica**. Consume evidencia suficiente para el Binding.

**CANONICAL:** Autenticación Institucional es proceso distinto (L5-004); cadena Claim → Attestation → Proof (L1 XXIV); C-BIND no es IdP.

| Opción | Descripción | Estatus |
|--------|-------------|---------|
| A. Proof obligatorio en Bind | Máxima independencia de canal | **PROPOSED** (recomendada para v1) |
| B. Proof opcional | Vertical garantiza el canal | **OPEN DECISION** — reduce portabilidad |
| C. Proof delegado | Un atestador institucional afirma el sujeto | **DERIVED** posible (L2 atestador); detalle **OPEN** |

Elementos anti-replay **PROPOSED** (no implementación): `nonce`, `issuedAt`, `expiresAt`, audiencia del proof. Obligatoriedad de cada uno: **OPEN DECISION**.

Proof **no** transporta PII innecesaria (L1 XX).

C-BIND no define el formato criptográfico del proof (JWT, VC, firma, atestación). Neutralidad **CANONICAL** (L6). El contrato exige *suficiencia verificable*, no un algoritmo.

---

## 19. Idempotency

**PROPOSED:**

```text
Bind(X) ; Bind(X) ; Bind(X)
```

sin conflicto y con el mismo AuthSubjectKey ⇒ **el mismo ActorRef vigente**.

| Aspecto | Comportamiento |
|---------|----------------|
| ActorRef | Idéntico |
| Binding vigente | El mismo; no N vínculos vigentes |
| Duplicación de Actor | Prohibida |
| Reintento | Éxito semántico igual; **puede** emitir Evento de reintento |
| Historia | Reintentos no reescriben el Bind original como si no hubiera existido |

```text
Retry idempotente  ≠  Rebind
```

**Rebind** = cambiar el ActorRef asociado a un AuthSubjectKey, o reactivar un vínculo revocado. Requiere autoridad de Rebind (§24), no un Bind repetido.

Si el Binding está `REVOCADO`, Bind(X) **no** lo reactiva por idempotencia. Resultado: error `REVOKED` (u homólogo) salvo Rebind autorizado.

---

## 20. Conflict

**PROPOSED:**

```text
AuthSubject A → ActorRef 1   (vigente)
intento: AuthSubject A → ActorRef 2
```

⇒ `CONFLICT`

Salvo Rebind con autoridad explícita.

**Prohibido:**

- reasignación silenciosa
- fusión automática de ActorRef 1 y 2
- overwrite del vínculo vigente
- segundo Binding vigente para el mismo AuthSubjectKey

**DERIVED:** L6-013 no duplicar ilegítimamente identidad; L2 XLV invariantes; L3 LVII disputa de IDENTIDAD no se resuelve dentro de Bind.

C-BIND v1 **detecta y rechaza**. No es tribunal de identidad. **OUT OF SCOPE:** mediación, KYC, fusión de personas reales.

---

## 21. Multi-Issuer

**PROPOSED / DERIVED:**

```text
(issuer:A, subject:123)  y  (issuer:B, subject:123)
```

son dos AuthSubjects. No se unifican por igualdad de string.

Un Actor **puede** conceptualmente tener varios AuthSubjects (L5-003: múltiples identificadores técnicos; L2 VI: sustitución de proveedor).

Si v1 permite que Bind cree un ActorRef **nuevo** para el segundo issuer: son dos Actores distintos hasta Linking.

---

## 22. Linking

**PROPOSED:** Linking = asociar AuthSubject adicional a un ActorRef ya existente.

```text
ActorRef
  ├── AuthSubject A
  ├── AuthSubject B
  └── AuthSubject C
```

| Tema | v1 | Estatus |
|------|----|---------|
| ¿Linking en v1? | Recomendación: **aplazar** | **OPEN DECISION / FUTURE VERSION** |
| Autoridad de link | Más estricta que Bind inicial (prueba de control de ambos sujetos o autoridad institucional) | **OPEN DECISION** |
| Proof | De ambos issuers o atestación institucional | **OPEN DECISION** |
| Conflicto | AuthSubject ya vigente en otro ActorRef → CONFLICT, no merge | **PROPOSED** (igual §20) |
| Revocación | Un AuthSubject revocable sin borrar Actor ni los demás vínculos | **DERIVED** L2 XXXVI–XXXVII |

Si Linking queda fuera de v1: cada issuer produce su propio Binding/ActorRef según política de creación; la vertical **no** debe asumir que son la misma persona.

---

## 23. Revocation

**CANONICAL:** revocación explícita, estado verificable, `REVOCADO ≠ NUNCA EXISTIÓ`, historia inmutable + vigencia mutable (L2 XXXVI–XXXVII).

**PROPOSED:** `RevokeBinding(AuthSubjectKey | BindingId)` pone BindingStatus en `REVOCADO` (si se adopta ese valor).

Revocar binding **no** significa:

- eliminar el Actor
- borrar historia
- negar que el vínculo existió
- revocar wallets, capacidades de negocio o relaciones de dominio

Quién puede revocar: **OPEN DECISION** (§24).

Reactivación = Rebind, no retry.

---

## 24. Authority

Separación **CANONICAL:**

```text
Authentication  ≠  Identity Binding  ≠  Authority  ≠  Authorization
```

| Operación | ¿Escritura? | Ancla | Quién |
|-----------|-------------|-------|-------|
| Bind | Sí | L0 XVII | **OPEN DECISION** |
| Resolve | Lectura | L0 XVIII | **OPEN DECISION** |
| Rebind | Sí (crítica) | L2 VIII procedencia | **OPEN DECISION** — más estricta que Bind |
| Revoke | Sí | L2 XXXVI; L3 LXIX “¿quién puede revocar?” | **OPEN DECISION** |

**No se inventa** un rol institucional (`Binder`, `IdP Admin`, etc.) como canon.

Orígenes de autoridad **CANONICAL** (L2 VIII), aplicables *cuando el dominio los especialice*:

```text
PROPIEDAD | ATESTACIÓN | CREDENCIAL | CONSENTIMIENTO
DELEGACIÓN | GOBERNANZA | REGLA DEL PROTOCOLO
AUTORIDAD INSTITUCIONAL | AUTORIDAD LEGAL O REGULATORIA
```

**PROPOSED (no normativo):** Bind inicial podría ser regla de protocolo + proof válido + issuer reconocido; Rebind/Revoke exigir gobernanza o consentimiento del Actor. Hasta decisión humana, el contrato **exige** autoridad verificable y **no nombra** al titular.

**OPEN DECISION adicional:** ¿Bind crea Actor o solo vincula a Actor preexistente con autoridad de “reconocer sujeto”?

---

## 25. Authentication Boundary

```text
IdP / vertical / L5-004     produce AuthSubject + Proof
C-BIND                      consume Proof, no opera el IdP
```

C-BIND **no** es:

- mecanismo de inicio de sesión (**CANONICAL** L5-004: autenticación ≠ login)
- password, OTP, Passkey, OAuth dance
- sesión de aplicación

Si no hay autenticación previa suficiente, Bind falla; C-BIND no “loguea” al usuario.

---

## 26. Authorization Boundary

**CANONICAL:** autenticación demuestra quién; autorización determina qué puede hacer (L5-005). Bind no concede capacidades.

Tras Bind, la vertical **no** debe inferir:

```text
tiene ActorRef  ⇒  puede publicar / pagar / administrar
```

Eso es Matriz de Autoridad (L1 VI) y capacidades de dominio (L3, L5-005). **OUT OF SCOPE.**

---

## 27. Wallet Boundary

**CANONICAL:**

```text
Actor ≠ Wallet ≠ Address
```

**PROPOSED:**

```text
ActorRef ≠ Wallet
```

Relación eventual de una wallet con un Actor (no v1 normativa):

| Rol posible | Estatus | Nota |
|-------------|---------|------|
| Credential / control criptográfico | **DERIVED** | L1 XXV |
| `referenciaDeIdentidad` | **DERIVED** | L2 IV–V (wallet *puede* apoyar identidad; no *es* el Actor) |
| Resource | **DERIVED** | si el dominio la trata como recurso |
| Capability | **OPEN DECISION** | no asumir |
| El Actor mismo | **Prohibido** | contradice L0/L1/L2 |

C-BIND v1 **no** acepta address como `subject` *sin* `issuer` que namespacingie el esquema (y aun así el ActorRef no es esa address). Usar “la address es el ActorRef” es no conformidad.

---

## 28. Privacy

**CANONICAL:** privacidad desde la arquitectura (L1 XIX); mínima información necesaria (L1 XX); privacidad institucional (L5).

**PROPOSED — mínimo que cruza el boundary:**

```text
issuer, subject, proof (sin PII), context (propósito/alcance),
ActorRef, BindingStatus, asOf, contractVersion
```

**No cruza:** email, nombre, teléfono, documento, perfil, datos de vertical, metadatos de producto, grafos sociales.

Implementaciones **no** deben persistir PII “por si C-BIND la necesita”. C-BIND no la necesita.

---

## 29. Security

| Amenaza | Mitigación | Capa responsable |
| ------------------- | ---------- | ---------------- |
| Subject collision | `issuer` obligatorio; clave = issuer+subject | **C-BIND** (contrato) |
| Issuer spoofing | No confiar strings arbitrarios; política de issuers reconocidos | **Gobernanza / dominio**; C-BIND exige el campo |
| Replay | nonce / issuedAt / expiresAt de Proof | **C-BIND** (si proof obligatorio) + emisor del proof |
| Binding hijacking | CONFLICT; no reasignación silenciosa; autoridad de Bind | **C-BIND** + **Authority** |
| Unauthorized rebind | Rebind ≠ retry; UNAUTHORIZED_BIND | **C-BIND** + **gobernanza** |
| Revocation bypass | Resolve consulta vigencia; vertical no cachea ActorRef como eterno | **C-BIND** (contrato) + **vertical** (no ignorar status) |
| Impersonation | Proof insuficiente → rechazo | **IdP** (autenticidad) + **C-BIND** (no bind sin proof suficiente) |
| Proof forgery | Verificación según tipo de proof; C-BIND no define algoritmo | **IdP / atestador** + implementador; contrato exige verificabilidad |

```text
C-BIND     forma, invariantes, conflictos, vigencia
IdP        autenticidad del sujeto
Vertical   UX, sesión, no tratar ActorRef como perfil; respetar revocación
Governance issuers reconocidos; quién Bind/Rebind/Revoke
```

---

## 30. Evidence

**DERIVED** de L2 XLVI, L2 XLVII, L5-004 (quién, mecanismo, condiciones, alcance, momento, resultado), L1 XIII (autoritativo vs derivado).

Evidencia mínima **PROPOSED**:

| Hecho | Evidencia |
|-------|-----------|
| Bind ocurrió | Evento Bind + AuthSubjectKey + ActorRef + tiempo |
| Bind autorizado | Indicación del origen de autoridad (L2 VIII), no un rol inventado |
| ActorRef resuelto | BindingView; evento de Resolve solo si el dominio lo exige |
| Estado actual | BindingStatus reconstruible; no solo log de producto |
| Revocación | Evento + status `REVOCADO`; historia conservada |

C-BIND **no** es un SIEM ni un log centralizado. **OUT OF SCOPE:** agregación de logs de verticales.

---

## 31. Error Model

**PROPOSED** — no hay catálogo canónico de errores. Nombres de trabajo:

| Código | ¿v1? | Cuándo |
|--------|:----:|--------|
| `INVALID_SUBJECT` | Sí | subject ausente/malformado |
| `INVALID_ISSUER` | Sí | issuer ausente/malformado **o** no reconocido por *política del dominio* (esta segunda rama depende de OPEN DECISION de registro) |
| `INVALID_PROOF` | Sí si proof obligatorio | proof ausente, expirado, audiencia incorrecta, no verificable |
| `UNAUTHENTICATED` | Condicional | Solo si se modela “no hay autenticación previa” distinto de INVALID_PROOF. **OPEN DECISION** si se usa o se unifica con INVALID_PROOF |
| `UNAUTHORIZED_BIND` | Sí | Proof/auth pueden ser válidos; falta autoridad de Bind |
| `CONFLICT` | Sí | AuthSubjectKey vigente → otro ActorRef |
| `REVOKED` | Sí | Bind sobre vínculo revocado sin Rebind; o Resolve de vínculo revocado según política |
| `UNKNOWN_ACTOR` | Sí (Resolve) | ActorRef desconocido |
| `NO_ENCONTRADO` | Opcional | Equivalente de BindingStatus; **OPEN DECISION** si es error o status |
| `UNSUPPORTED_VERSION` | Sí | Vertical pide versión no soportada |
| `SUSPENDED` | No por defecto | Solo si se adopta ActorCondition/suspensión del vínculo. **OPEN DECISION** |

Prohibido: errores de dominio (`ARTIST_NOT_FOUND`, etc.).

---

## 32. Versioning

**CANONICAL:** planos independientes; no mezclar versión y estado; no depender de un número de archivo raíz; publicación citable ≠ working tree (CDR-003, STANDARD.md).

**PROPOSED — OPEN DECISION** el identificador. Candidatos:

| Candidato | Lectura | Nota |
|-----------|---------|------|
| `C-BIND/1` | Major negociable | Recomendado para pin de vertical |
| `C-BIND/1.0` | Major.minor | Útil si hay minor aditivo publicado |
| `C-BIND/1.0.0` | Semver completo | Más preciso; más frágil en negociación |

**Recomendación PROPOSED:** negociar `C-BIND/1` (major); documentar semver `1.0.0` en el artefacto de release. **OPEN DECISION.**

Principios **PROPOSED**:

| Cambio | Major | Minor | Patch |
|--------|:-----:|:-----:|:-----:|
| Semántica Bind/ActorRef/Conflict | ● | | |
| Campo obligatorio nuevo | ● | | |
| Campo opcional / error adicional no breaking | | ● | |
| Corrección editorial del Draft | | | ● |

- **Breaking:** nueva major; v1 permanece interpretable.
- **Deprecation:** estado del contrato `DEPRECATED` + sucesor; historia conservada.
- **Unsupported:** `UNSUPPORTED_VERSION`.
- **Prohibido:** `vertical → Trust-Native master`.

Este Draft **no** es `C-BIND/1` publicado.

---

## 33. Publication

**CANONICAL:** publicación oficial requiere identidad, versión, estado, trazabilidad, compatibilidad (STANDARD.md). `standard/publication/` y `releases/` **no materializados**. Tags Official de constitución **no** existen como `constitutionalVersion`.

**PROPOSED:** “C-BIND v1 está publicado” significa **todos** los siguientes, no la existencia de este Markdown:

| Artefacto | Hoy | Para publicar |
|-----------|-----|----------------|
| Specification | Este Draft (pending) | Texto adoptado + versión |
| Version + status | Propuestos | p. ej. Draft release o Official del *contrato* |
| Release/tag citable | No | Mandato humano; Git preserva, no crea autoridad (CDR-003) |
| Schema | Carpeta **no existe** | Requiere **mandato** para materializar `schemas/` |
| Test vectors | No | Mandato; pueden vivir junto a spec o en `conformance/` |
| Conformance | Carpeta **no existe** | Requiere **mandato** |

Libro L5/L6 `status: Published` **no** publica C-BIND. **CANONICAL** la distinción CDR-001.

Hasta release citable del contrato, **no hay** C-BIND v1 publicable a terceros.

---

## 34. Conformance

**PROPOSED** — diseño conceptual. **NO** implementado. Crear `conformance/` exige mandato humano.

Afirmación futura: “Esta implementación cumple C-BIND v1” = pasar reglas trazadas a **este contrato adoptado** + artículos citados, no a un runtime Trust-Native.

### Golden cases (futuros)

| Caso | Espera |
|------|--------|
| Bind nuevo | AuthSubjectKey inédito + autoridad → ActorRef |
| Bind idempotente | Mismo X N veces → mismo ActorRef, sin duplicar Actor |
| Multi-issuer | Mismo `subject` string, distinto issuer → no colapsar |
| Actor ≠ wallet | Address no es ActorRef |

### Negative cases (futuros)

| Caso | Espera |
|------|--------|
| Issuer ausente | `INVALID_ISSUER` |
| Subject inválido | `INVALID_SUBJECT` |
| Conflicto | `CONFLICT` |
| Unauthorized bind | `UNAUTHORIZED_BIND` |
| Revoked binding | no reactivación por retry |
| PII indebida | no conformidad (contrato no la pide; implementación que la *exija* falla) |
| Address-as-Actor | no conformidad |
| Contrato específico de un IdP concreto | no conformidad (el contrato no nombra proveedores) |

### Test vectors — estructura conceptual **PROPOSED**

```text
id
contractVersion
class: golden | negative
input: AuthSubject, Proof?, Context?, priorBindings
expected: ActorRef | Error
invariants: idempotency, no-pii, actor-neq-wallet
citations: L0-VI, L2-IV, …
```

No crear archivos ejecutables en este acto.

---

## 35. L3 vs L3-DA vs C-BIND

```text
L3
= Canon de Dominio
= cómo descubrir y formalizar UN dominio
= actores de dominio (ejemplos: artista, paciente, …)
≠ L3-DA
≠ C-BIND

L3-DA
= Fundamentos del Lenguaje Formal
= Entidad, Identidad Ontológica, Relación, Estado, …
= pending-human-review (autoridad de trabajo)
≠ L3
≠ L3-D (convención de specs derivadas DENTRO de L3; no es este Libro)
≠ C-BIND

C-BIND
= Perfil de integración protocolaria PROPUESTO
= Binding AuthSubject → ActorRef
= domain-agnostic
≠ tipo de vertical
≠ Canon de Dominio
```

**CANONICAL:** L3 ≠ L3-DA (README L3-DA; identity del Libro).

C-BIND **no** se inserta en L3 (sería dominio). **No** se declara “artículo L3-DA” en este Draft. Formalización L3-DA: **OPEN DECISION**, posterior al cierre humano de L3-DA si se desea.

L3 Art. XI usa “artista” como **ejemplo** de Actor soberano. Eso **no** introduce tipos de una vertical en C-BIND.

---

## 36. L5 / L6 Relationship

C-BIND **se apoya** conceptualmente en:

| Libro | Aporte | No implica |
|-------|--------|------------|
| L5-003 | Identidad ≠ identificador ≠ address ≠ auth | API de identidad |
| L5-004 | Autenticación produce evidencia; C-BIND no autentica | C-BIND sea IdP |
| L5-005 | Bind ≠ autorización | |
| L5 privacidad | Minimización | |
| L6-013 | Infraestructura de Identidad ≠ autenticación ≠ wallet ≠ plataforma | Un servidor Trust-Native |

**CANONICAL:** L5/L6 manifests pueden decir `Published` a nivel **Libro**. Eso **no** es contract release de C-BIND ni habilita a una vertical a importar implementación.

```text
Libro publicado     ≠  contract release
norma de seguridad  ≠  endpoint
infraestructura de identidad (capacidad institucional)  ≠  runtime
```

---

## 37. MOC Reference Integration

**Ejemplo explicativo — no normativo.** Los nombres siguientes **no** forman parte del contrato C-BIND.

```text
[EJEMPLO — no normativo]
Vertical (p. ej. un producto de catálogo)
    │  sujeto emitido por EL IdP QUE ELIJA LA VERTICAL
    ▼
AuthSubject (issuer + subject + proof)
    ▼
C-BIND v1
    ▼
ActorRef + BindingStatus
    ▼
Mapeo / sesión de la vertical
    ▼
Roles de dominio (viven SOLO en la vertical)
```

La vertical **no** debe aparecer en el contrato. Trust-Native **no** define tipos de usuario de producto.

Privy, Artist, Fan, Music, Royalty, redes y stablecoins citados en prompts de integración son **OUT OF SCOPE** del contrato. Mención aquí: **ejemplo / exclusión**, no dependencia.

---

## 38. Responsibility Matrix

| Responsabilidad | C-BIND | Trust-Native (Libros) | Vertical | IdP |
| -------------------- | -----: | -----------: | -------: | --: |
| Authentication | | principio L5-004 | UX / integración | **emite** autenticación |
| AuthSubject issuance | define forma | | puede ensamblar el objeto | **emite** issuer+subject |
| Binding | **contrato** | L2 referenciasDeIdentidad (canon) | invoca Bind | |
| Actor | | **primitivo L0/L2** | no redefine | |
| ActorRef | **contrato** | | almacena referencia en su sesión | |
| Proof | consume / exige suficiencia | L1 Proof | transporta | **emite** |
| Authority (para Bind) | exige procedencia | L0/L2 autoridad | no la inventa en silencio | no basta autenticar |
| Authorization (negocio) | | primitivas L5-005 | **políticas de producto** | |
| Wallet | prohíbe = Actor | L0/L1/L2 | puede asociar wallet a *su* usuario | |
| Domain user | | L3 formaliza dominios | **tipos de producto** | |
| Trust | | L0 VII relaciones | reputación de producto | |

Celdas vacías = no es responsable principal. Ambigüedad intencionalmente cerrada: Binding es C-BIND; Actor es Constitución; autenticación es IdP+L5; usuario de dominio es vertical+L3, no C-BIND.

---

## 39. Governance Proposal

**PROPOSED — no es el governance oficial actual.**

El governance oficial actual es: CDRs Accepted en `standard/cdr/`; STANDARD.md; custodio humano. Ciclos `PROPOSED → Official` de *contratos de integración* **no** están materializados (`standard/lifecycle/` y `standard/publication/` reservados).

Ciclo propuesto para C-BIND:

```text
PROPOSED          (este Draft)
   ↓
HUMAN REVIEW      (custodio)
   ↓
CDR ACCEPTED      (adopción procesal del perfil)
   ↓
DRAFT RELEASE     (artefacto citable ≠ master)
   ↓
CONFORMANCE       (tras mandato de capa)
   ↓
OFFICIAL          (contrato; no constitucionalVersion 1.0.0 por arte de magia)
```

| Paso | Agent | Custodio humano | CDR | Revisión constitucional | Release |
|------|:-----:|:---------------:|:---:|:-----------------------:|:-------:|
| Redactar Draft | asiste | | | | |
| Adoptar perfil vs primitivo | | **decide** | sí | solo si primitivo | |
| Cerrar OPEN DECISIONS | | **decide** | puede | si enmienda | |
| Materializar `schemas/` / `conformance/` | no por iniciativa | **mandato** | opcional | no | |
| Draft release del contrato | no etiqueta Official | **mandato** | | no | sí |
| Official del contrato | prohibido auto-promover | **mandato** | sí | no (si perfil) | sí |
| Enmienda L2 (si primitivo) | no aplica | **decide** | + enmienda | **sí** | |

**CONSTITUTION UPDATE REQUIRED** solo si se elige primitivo constitucional, no si se elige perfil.

---

## 40. CDR Proposal

**PROPOSED — HUMAN REVIEW REQUIRED.** No se crea `standard/cdr/CDR-00X.md`. No se modifica CDR-001…007. El ID numérico lo asigna el custodio (**OPEN DECISION**; el siguiente libre aparente es 008).

```text
Título: Adoptar C-BIND v1 como perfil de integración Trust-Native
Estado propuesto: PROPOSED
Tipo: Protocol Integration Profile (no Libro nuevo, no enmienda L0–L8)
```

### Problem

Las verticales necesitan vincular un sujeto autenticado externo a un Actor protocolario. Sin contrato, colapsan IdP, usuario de producto, wallet y Actor, contradiciendo L0/L1/L2/L5. No existe artefacto versionado que una vertical pueda pinear sin depender de `master` ni de implementación interna.

### Decision (propuesta)

Adoptar **C-BIND v1** como **perfil de protocolo derivado**, IdP-agnostic y domain-agnostic, con operaciones Bind y Resolve, AuthSubject namespaced (`issuer`+`subject`) y ActorRef ≠ wallet. No crear primitivo constitucional nuevo en este acto.

### Scope

Contrato de Identity Binding: AuthSubject, ActorRef, Bind, Resolve, BindingStatus (valores a cerrar), idempotencia, CONFLICT, revocación del vínculo, version pin, evidencia mínima, privacidad por minimización.

### Non-goals

IdP, backend, SDK, DB de Actores, tipos de dominio, wallets como Actor, autorización de negocio, Trust Score, blockchain concreta, schemas/conformance ejecutables en el mismo acto que este CDR.

### Rationale

L2 IV ya contempla `referenciasDeIdentidad`. Un perfil nombra el contrato de integración sin legislar L0. Evita productizar Trust-Native y evita contaminar L3.

### Alternatives

| Alt | Veredicto propuesto |
|-----|---------------------|
| No contrato; cada vertical inventa el mapping | Rechazar: colapso identitario |
| Primitivo nuevo en L2 / Libro nuevo | Coste de enmienda; innecesario si el perfil basta |
| Implementar runtime primero | Rechazar: primero contrato |
| SDK / paquete como superficie primaria | Rechazar: impone implementación |

### Consequences

- Verticales pinean versión de contrato, no `master`.
- OPEN DECISIONS de autoridad, proof, linking y enum de status deben cerrarse antes de Official.
- Materializar `schemas/` o `conformance/` exigirá mandato aparte.
- No cambia artículos de Libros.

### Compatibility

Perfil aditivo respecto del canon. No rompe L0–L8. Implementaciones futuras de C-BIND/1 no se declaran conformes al ecosistema Official constitucional por este CDR.

### Governance

Custodio humano acepta o rechaza. Agent no auto-Accepted. Publicación del contrato sigue CDR-003 (release citable; Git preserva).

### Status

```text
PROPOSED — HUMAN REVIEW REQUIRED
```

---

## 41. Compatibility

Principios **PROPOSED**:

| C-BIND versión | Cambio (ilustrativo) | Compatible | Acción vertical |
| -------------- | ------ | ---------- | --------------- |
| 1.0 | Contrato inicial adoptado | — | Pinear `C-BIND/1`; no `master` |
| 1.1 | Campos opcionales / errores adicionales | Sí (minor) | Puede ignorar lo nuevo |
| 2.0 | Cambio de semántica Bind/ActorRef/Conflict | No | Migrar; v1 sigue disponible hasta deprecation |

No existen 1.0/1.1/2.0 publicados. La tabla es **política futura**, no historia.

---

## 42. Open Decisions

El custodio humano debe cerrar:

1. **Perfil vs enmienda constitucional** (recomendado: perfil).
2. **Nombre oficial** (`C-BIND` u otro).
3. **Version identifier** (`C-BIND/1` vs `1.0.0` vs ambos).
4. **AuthSubject exacto** (¿solo issuer+subject? ¿context obligatorio?).
5. **Proof obligatorio / opcional / delegado.**
6. **Autoridad para Bind** (y si Bind crea Actor o solo vincula).
7. **Autoridad para Rebind.**
8. **Autoridad para Revocation.**
9. **Resolve visibility** (quién lee; ¿ResolveBySubject?).
10. **BindingStatus** — congelar candidatos o no.
11. **ActorCondition** — dentro o fuera de v1.
12. **Multi-issuer** — comportamiento por defecto sin linking.
13. **Linking** — v1 o versión futura.
14. **Issuer registry/policy** — dónde vive y quién la gobierna.
15. **Publication mechanism** — tag, path, mandato `schemas/`.
16. **Schema authority** — forma vs significado; mandato de carpeta.
17. **Conformance authority** — quién firma “cumple C-BIND v1”.
18. **Relación con L3-DA** — formalizar ahora, después, o nunca en v1.
19. **Governance owner** — custodio del estándar vs otro órgano.
20. **Transición Draft → Official** del *contrato* (gates, no bump silencioso).
21. **Formato de ActorRef** (no afirmar UUID/DID/hash).
22. **UNAUTHENTICATED vs INVALID_PROOF.**
23. **Sintaxis de `issuer`.**

---

## 43. Boundary Violation Check

Búsqueda en el **contrato normativo propuesto** (secciones de operaciones, términos, errores, superficie):

| Término | ¿Dependencia normativa? | Resultado |
|---------|-------------------------|-----------|
| Privy, Auth0, Google, Apple | No | **PASS** — solo exclusión / ejemplo etiquetado |
| MOC | No | **PASS** — §37 ejemplo no normativo |
| Artist, Fan, Collaborator | No | **PASS** — OUT OF SCOPE |
| Music, Track, Release | No | **PASS** |
| Royalty, Split | No | **PASS** |
| Marketplace, Order, License | No | **PASS** |
| Base, Avalanche | No | **PASS** — chain neutrality |
| USDC, Circle, Alchemy | No | **PASS** |
| NestJS, Prisma | No | **PASS** |

Si un texto futuro del contrato *requiriera* cualquiera de esos términos para cumplir C-BIND: **BOUNDARY VIOLATION**.

L0/L3 mencionan “artista” como ejemplo de Actor soberano. Citar esos artículos como **fundamento canónico del primitivo Actor** no introduce un tipo de vertical en C-BIND.

---

## 44. Implementation Neutrality

**CANONICAL:** la Constitución no regula tecnologías específicas; L6 Neutralidad Tecnológica e Independencia de Plataforma; L1 LXI Chain Neutrality.

C-BIND v1 **no impone:** blockchain, base de datos, lenguaje, framework, cloud, IdP, wallet, proveedor de infraestructura.

Puede haber implementaciones **PROPOSED** (ejemplos de posibilidad, no perfiles oficiales):

```text
off-chain | on-chain | hybrid | institutional | distributed
```

siempre que preserven invariantes del contrato (idempotencia, CONFLICT, Actor ≠ wallet, minimización, evidencia suficiente). Ninguna implementación es el estándar (STANDARD.md).

---

## 45. Draft Contract Surface

**PROPOSED** — lo que una vertical **debería** consumir *cuando exista publicación*:

```text
C-BIND v1 specification (versionada)
+ schema de forma          (tras mandato schemas/)
+ test vectors
+ conformance rules        (tras mandato conformance/)
+ versioned release        (citable; ≠ master)
```

Una vertical **no** debería consumir:

```text
constitution/          (norma; no API)
.cursor/               (tooling del editor)
compiler / WTNC interno
estructura interna del repo
rama master como pin
implementación interna de quien ejecute Bind
```

**Hoy** la única superficie existente es **este Draft**, sin autoridad. No hay schema, vectores ni release.

Operaciones del contrato (resumen **PROPOSED**):

```text
Bind(AuthSubject, Proof?, Context?, Version) → ActorRef | Error
Resolve(ActorRef, Version) → BindingView | Error
RevokeBinding(...)                         [autoridad OPEN]
Rebind(...)                                [autoridad OPEN; ≠ retry]
```

---

## 46. Definition of Done

### Contract

| Ítem | Estado en este Draft |
|------|----------------------|
| Bind definido | Sí — **PROPOSED** |
| Resolve definido | Sí — **PROPOSED** |
| AuthSubject definido | Sí — **PROPOSED** (`issuer`+`subject`) |
| ActorRef definido | Sí — **PROPOSED**; formato **OPEN** |
| BindingStatus definido o explícitamente abierto | Abierto — candidatos **PROPOSED**, no congelados |
| Conflict definido | Sí — **PROPOSED** |
| Idempotency definido | Sí — **PROPOSED**; retry ≠ rebind |
| Revocation definida | Sí — **PROPOSED**; no borra Actor |
| Authority identificada | Exigida; titular **OPEN DECISION** |

### Boundary

| Invariante | Cubierto |
|------------|----------|
| Authentication ≠ Binding | Sí |
| Binding ≠ Authorization | Sí |
| Actor ≠ Wallet | Sí (canónico + contrato) |
| ActorRef ≠ wallet | Sí |
| Trust ≠ BindingStatus | Sí |
| C-BIND ≠ IdP | Sí |
| C-BIND ≠ backend | Sí |
| C-BIND ≠ vertical / dominio | Sí |

### Governance

| Ítem | Estado |
|------|--------|
| Perfil vs primitivo | Recomendado perfil; **OPEN / HUMAN DECISION** |
| CDR draft | §40 **PROPOSED — HUMAN REVIEW** |
| Versionamiento | §32 propuesto; identificador **OPEN** |
| Publicación | §33; capas no materializadas reconocidas |
| Autoridad humana | Custodio; Agent no Accepted |

### Evidence of classification

Cada bloque mayor lleva CANONICAL / DERIVED / PROPOSED / OPEN DECISION / OUT OF SCOPE. Citas a L0, L1, L2, L3, L3-DA, L5, L6, CDR-001/003. Ninguna propuesta se presenta como canon.

### Interoperability

IdP agnostic, implementation agnostic, blockchain agnostic, domain agnostic: **sí**, como diseño. **No** hay aún artefacto publicado que una vertical pinée.

**Este Draft cumple el DoD de *especificación revisable*. No cumple el DoD de *C-BIND v1 publicable a terceros*.**

---

## 47. Recommendation

1. El custodio trata este archivo como **propuesta**, no como norma.
2. Decidir **perfil derivado** (recomendado) vs primitivo (enmienda).
3. Aceptar o rechazar un CDR al estilo de §40 **sin** que el Agent lo inserte en `standard/cdr/`.
4. Cerrar un lote mínimo de OPEN DECISIONS: proof, autoridad de Bind, BindingStatus, linking v1 sí/no, identificador de versión.
5. Solo entonces: Draft release citable del contrato.
6. Schemas y conformance: **otro mandato**, otras carpetas hoy reservadas.
7. **No** implementar runtime, IdP, chain, DB de Actores ni SDK.

Camino perfil: **no** `CONSTITUTION UPDATE REQUIRED`.

---

# Criterio final

> ¿Tenemos ahora una especificación suficientemente precisa para que un custodio humano pueda decidir si adopta C-BIND v1 como perfil de integración Trust-Native?

```text
YES
```

El custodio puede adoptar, rechazar o pedir cierre de OPEN DECISIONS. No puede, con solo este Draft, tratar C-BIND como Official ni pin de producción.

> ¿Existe algo en esta especificación que obligue a MOC (u otra vertical) a conocer la implementación interna de Trust-Native?

```text
NO
```

La superficie prevista es spec + (futuro) schema + vectores + release. Prohibido: `constitution/` como API, `.cursor/`, compiler interno, `master`.

> ¿Existe algo en esta especificación que convierta Trust-Native en backend, framework, IdP o plataforma?

```text
NO
```

C-BIND se define como perfil de contrato. Runtime, IdP, DB y SDK están fuera de alcance y no se implementaron.

```text
IMPLEMENTATION STATUS: NONE
NORMATIVE AUTHORITY: PENDING
```
