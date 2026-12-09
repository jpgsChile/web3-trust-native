# CDR proposal — Adoptar C-BIND v1 como Protocol Integration Profile

```text
STATUS: SUPERSEDED BY CDR-008 ACCEPTED
NORMATIVE AUTHORITY: NONE (historical proposal)
IMPLEMENTATION STATUS: NONE
```

```text
Este archivo es la propuesta histórica.
CDR Accepted: standard/cdr/CDR-008-c-bind-v1.md
HUMAN GOVERNANCE DECISION = ACCEPT (2026-09-07)
```

**D15:** el ID lo asignó el custodio en el acto de ACCEPT: **CDR-008**.

---

| Campo | Valor |
|-------|--------|
| ID | **CDR-008** (asignado por custodio, 2026-09-07) |
| Título | Adoptar C-BIND v1 como Protocol Integration Profile |
| Estado | Histórico `PROPOSED` → depositado **ACCEPTED** como CDR-008 |
| Fecha de propuesta | 2026-09-07 |
| Dependencias | CDR-001, CDR-003; decisiones humanas D01–D09, D11, D14, D15, D23, D24 |
| Spec asociada | `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md` |
| Implementación | **Ninguna.** Este CDR, si se acepta, no crea runtime, schemas, conformance ni release. |

---

## 1. Contexto

Las verticales necesitan vincular un sujeto autenticado externo a un Actor protocolario. Sin contrato versionado, colapsan IdP, usuario de producto, wallet y Actor, en tensión con L0 Art. VI y XVII, L2 Art. IV–V y L5-003/004/005.

Existe un Draft de gobernanza y un Human Decision Closure **COMPLETE**. Las decisiones D01–D09, D11, D14, D15, D23 (F-01) y D24 (F-02) están `HUMAN APPROVED`. Eso **no** es norma.

C-BIND no aparece en Libros. `schemas/`, `conformance/`, `compiler/` y `standard/publication/` no están materializados.

---

## 2. Problem

1. No hay perfil pineable distinto de `master`.
2. Sin CDR, un archivo de spec en `meta-specification/` puede leerse erróneamente como Constitución o como Official.
3. El riesgo opuesto: implementar adapters (p. ej. hacia una vertical) **antes** de adoptar el contrato.

---

## 3. Decision (propuesta)

Adoptar **C-BIND v1** como **Protocol Integration Profile** (no primitivo constitucional, no Libro, no blockchain protocol, no framework, no platform).

- Profile: `C-BIND/1`
- Release del artefacto, cuando se publique: `1.0.0`
- Texto de contrato: `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md` (o sucesor citable tras aceptación)
- Identity Binding only: Bind a Actor **existente** + Proof de suficiencia (sin formato) + idempotencia semántica de retry (Retry ≠ Rebind)
- BindingContext normativo: `C-BIND/1` + AuthSubject + ActorRef objetivo. Purpose **no** forma parte del BindingContext (D23 / F-01)
- BindingStatus: `VIGENTE` \| `REVOCADO`; `NOT_FOUND` operacional
- Cardinalidad vigente: un AuthSubjectKey → a lo más un ActorRef; un ActorRef → a lo más un AuthSubjectKey. Segundo AuthSubject al mismo ActorRef **no** permitido (D24 / F-02)
- Linking entre distintos AuthSubject (incluido multi-issuer): fuera de v1; C-BIND/1 no lo presupone
- ActorRef: semántica, sin formato
- Revoke: solo Binding
- Authority: contextual
- Wallet: Actor ≠ Wallet; ActorRef ≠ address; AuthSubject ≠ address
- D10/D12/D13: derivables; no se elevan a decisiones independientes

**No** enmendar L0–L8. **No** CONSTITUTION UPDATE REQUIRED.

---

## 4. Scope

Contrato de Identity Binding: AuthSubject namespaced, ActorRef, Bind, Resolve, Revoke, BindingContext (`C-BIND/1` + AuthSubject + ActorRef; purpose fuera del contrato de identidad), BindingStatus, cardinalidad vigente 1:1 AuthSubjectKey↔ActorRef, evidencia mínima, minimización, pin `C-BIND/1`.

---

## 5. Non-goals

IdP, provisioning de Actor, autorización de negocio, Trust Score, wallet identity, chain identity, linking / segundo AuthSubject al mismo ActorRef, SDK, DB de Actores, schemas productivos, conformance ejecutable, publicación Official, implementación, adapter de vertical.

---

## 6. Rationale

L2 Art. IV ya contempla `referenciasDeIdentidad`. Un perfil nombra el contrato de integración sin legislar L0 (CDR-001: metaspec/tooling no sustituyen Constitución). Permite evolución `C-BIND/1` → `C-BIND/2` independiente de `bookVersion`. Human Decision Closure cierra la ambigüedad de interpretación.

---

## 7. Alternatives

| Alt | Veredicto propuesto |
|-----|---------------------|
| No adoptar; cada vertical inventa el mapping | Rechazar: colapso identitario |
| Primitivo nuevo en L2 / Libro nuevo | Rechazado por D01 HUMAN APPROVED |
| Runtime o schemas en el mismo CDR | Rechazar: D15; primero contrato |
| Publicar desde `master` | Rechazar: CDR-003 |

---

## 8. Consequences

- Tras **ACCEPTED**: el perfil queda adoptado **procesalmente**; la spec asociada no es Constitución.
- Verticales podrán *prepararse* a pinear `C-BIND/1` **solo** tras publicación citable posterior (otro acto).
- Schemas / conformance / release: mandatos **separados**.
- Agent no auto-Accepted (STANDARD.md).

---

## 9. Compatibility

Aditivo respecto de L0–L8. No rompe Libros. Conformidad C-BIND/1 ≠ `constitutionalVersion` Official del ecosistema.

---

## 10. Governance

Custodio humano acepta o rechaza. ID asignado al depositar en `standard/cdr/`. Git preserva; no crea autoridad (CDR-003).

---

## 11. Status

```text
SUPERSEDED BY standard/cdr/CDR-008-c-bind-v1.md
CDR-008 STATUS = ACCEPTED
NOT PUBLISHED
NO IMPLEMENTATION
```
