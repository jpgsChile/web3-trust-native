# CDR-008 — Adoptar C-BIND v1 como Protocol Integration Profile

| Campo | Valor |
|-------|--------|
| ID | CDR-008 |
| Título | Adoptar C-BIND v1 como Protocol Integration Profile |
| Estado | **ACCEPTED** |
| Fecha | 2026-09-07 |
| Autor / Custodio | Custodio humano del estándar Web3 Trust-Native |
| Decision | ACCEPT |
| Decision Authority | Human Governance Custodian |
| Decision Basis | Explicit human approval in current governance action (“APRUEBO C-BIND v1”) |
| Dependencias | CDR-001, CDR-003; decisiones humanas D01–D09, D11, D14, D15, D23, D24 |
| Spec asociada | `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md` |
| Implementación | **Ninguna** en este archivo: no crea runtime, schemas, conformance, publicación ni adapter de vertical |

---

## 1. Contexto

Las verticales necesitan vincular un sujeto autenticado externo a un Actor protocolario. Sin contrato versionado, colapsan IdP, usuario de producto, wallet y Actor, en tensión con L0 Art. VI y XVII, L2 Art. IV–V y L5-003/004/005.

El Human Decision Closure está **COMPLETE**. La Normative Review **PASSED**. La Governance Review **PASSED**. El Formal CDR Submission estaba **READY** con `CDR-ID = TBD`.

El custodio humano declaró explícitamente (2026-09-07):

> APRUEBO C-BIND v1. Autorizo su aceptación formal mediante el procedimiento CDR correspondiente.

Esta declaración es `HUMAN GOVERNANCE DECISION = ACCEPT`. No es inferencia del agente.

El siguiente ID disponible en `standard/cdr/` (CDR-001…007 ACCEPTED; ningún hueco; sin CDR-008 previo) es **CDR-008**. Queda asignado por esta decisión humana.

---

## 2. Problema

1. No había perfil pineable distinto de `master`.
2. Sin CDR Accepted, la spec en `meta-specification/` podía leerse como Constitución o como Official.
3. El riesgo opuesto: implementar adapters **antes** de adoptar el contrato.

---

## 3. Decisión (Accepted)

Quedando este CDR **ACCEPTED**, queda decidido que:

Se adopta **C-BIND v1** como **Protocol Integration Profile** (no primitivo constitucional, no Libro, no blockchain protocol, no framework, no platform).

- Profile family / major: `C-BIND/1`
- Release del artefacto: `1.0.0`
- Texto de contrato: `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md`

El contrato cerrado (D01–D09, D11, D14, D15, D23, D24) es:

1. C-BIND v1 es un Protocol Integration Profile.
2. `AuthSubject` no es `Actor`. Identity Provisioning ≠ Identity Binding.
3. `ActorRef` es referencia semántica; no prescribe UUID, DID, address, hash ni encoding.
4. `Bind` no autentica. C-BIND no es IdP.
5. `Bind` no crea Actor. Opera sobre un ActorRef **existente**.
6. Proof es obligatorio como suficiencia, sin formato criptográfico impuesto.
7. `Resolve` consulta el estado del Binding.
8. `BindingStatus` normativo: `VIGENTE` \| `REVOCADO`. `NOT_FOUND` no es BindingStatus.
9. `Revoke` invalida el Binding. No elimina Actor, identidad, historia ni TrustState.
10. Un AuthSubjectKey tiene como máximo un ActorRef **vigente**. Un ActorRef tiene como máximo un AuthSubject **vigente**. Un segundo AuthSubject sobre un ActorRef que ya tiene Binding `VIGENTE` produce `CONFLICT`. No es linking.
11. Multi-issuer linking / merging / federation queda **fuera** de `C-BIND/1`.
12. BindingContext normativo: `C-BIND/1` + AuthSubject + ActorRef objetivo. `purpose` no forma parte del contrato de identidad.
13. Retry ≠ Rebind. Idempotencia semántica. Retry no crea Binding, no produce otro ActorRef, no reactiva `REVOCADO`.
14. Actor ≠ Wallet; ActorRef ≠ Wallet Address; AuthSubject ≠ Wallet Address.
15. Authority es contextual; no hay rol universal, admin global ni órgano C-BIND.

**No** enmendar L0–L8. **No** CONSTITUTION UPDATE REQUIRED.

---

## 4. Alcance

Contrato de Identity Binding: AuthSubject namespaced, ActorRef, Bind, Resolve, Revoke, BindingContext, BindingStatus, cardinalidad vigente 1:1 AuthSubjectKey ↔ ActorRef, evidencia mínima, minimización, pin `C-BIND/1`.

---

## 5. Fuera de alcance (este CDR no autoriza)

IdP; provisioning de Actor; autorización de negocio; Trust Score; wallet identity; chain identity; linking; SDK; DB de Actores; schemas productivos; compiler; conformance ejecutable; publicación externa automática; implementación; runtime Trust-Native; adapter de vertical (incl. MOC); integración Privy; blockchain deployment; modificación de Constitución o Libros.

D10, D12 y D13 permanecen `DERIVABLE` (no se elevan a decisiones independientes). D16–D22 no se congelan.

---

## 6. Fundamento

- L2 Art. IV `referenciasDeIdentidad`; L2 Art. XIV Relación.
- CDR-001: metaspec/tooling no sustituyen Constitución; CDR no es artículo.
- CDR-003: pin ≠ `master`; publicación citable es acto separado; Git preserva, no crea autoridad.
- Human Decision Closure COMPLETE; Normative Review PASSED; Governance Review PASSED; Formal Submission READY.
- Decisión humana explícita ACCEPT (2026-09-07).

---

## 7. Alternativas

| Alt | Veredicto |
|-----|-----------|
| No adoptar; cada vertical inventa el mapping | Rechazada: colapso identitario |
| Primitivo nuevo en L2 / Libro nuevo | Rechazada por D01 |
| Runtime o schemas en el mismo CDR | Rechazada por D15 |
| Publicar desde `master` | Rechazada por CDR-003 |

---

## 8. Consecuencias

- El perfil queda **adoptado procesalmente**. La spec asociada **no** es Constitución ni Libro.
- `C-BIND/1` y release `1.0.0` quedan reconocidos como identificadores del perfil.
- Publicación citable e implementación quedan **sujetas al procedimiento de gobernanza existente** (mandatos separados). Este CDR **no** las ejecuta.
- Conformidad `C-BIND/1` ≠ `constitutionalVersion` Official del ecosistema.
- Flecha permitida: Vertical → C-BIND. Nunca C-BIND → MOC. Este CDR **no** modifica MOC.

---

## 9. Compatibilidad

Aditivo respecto de L0–L8. No rompe Libros. Independiente de Privy, MOC, Base, Avalanche, USDC y blockchain.

---

## 10. Criterios de aceptación (cumplidos)

Este CDR quedó **ACCEPTED** tras confirmación humana explícita de que:

1. C-BIND v1 se adopta como Protocol Integration Profile.
2. El contrato es el de la Final Specification + decisiones D01–D09, D11, D14, D15, D23, D24.
3. No hay enmienda constitucional ni cambio de Libros en este acto.
4. Schemas, conformance, publicación e implementación **no** se ejecutan por este CDR.

---

## 11. Estado

**ACCEPTED** — aceptación humana de gobernanza materializada (2026-09-07).

```text
Decision = ACCEPT
Decision Authority = Human Governance Custodian
Decision Basis = Explicit human approval in current governance action
Profile = C-BIND/1
Release = 1.0.0
```

Mantener explícito tras Accepted:

- Constitución y Libros **no modificados**.
- MOC **no modificado**.
- `schemas/`, `conformance/`, `compiler/` **no creados**.
- Publicación e implementación: **no ejecutadas**; permitidas solo según procedimiento de gobernanza existente y mandato posterior.

---

## 12. Historial del documento

| Fecha | Evento |
|-------|--------|
| 2026-09-07 | CDR Proposal en `meta-specification/` (`PROPOSED`; ID TBD). |
| 2026-09-07 | Formal CDR Submission READY. Custodian Decision Gate: PENDING. |
| 2026-09-07 | Custodio: ACCEPT C-BIND v1. Asignación de ID **CDR-008**. Depósito **ACCEPTED** en el mismo acto. |
