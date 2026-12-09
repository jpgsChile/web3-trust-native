# WEB3 TRUST-NATIVE — OPERATIONAL BASELINE

```text
STATUS: OPERATIONAL BASELINE
NORMATIVE AUTHORITY: NONE (this file is metaspec)
IMPLEMENTATION: C-BIND/1 form validator + conformance harness only
```

Trust-Native permanece **Constitución + estándar + protocolos + artefactos versionados consumibles**. Este archivo no es runtime, framework, IdP ni blockchain.

C-BIND v1 **no se reabre**.

---

## 1. Estado real del repositorio

### A. Qué existe

| Superficie | En disco |
|------------|----------|
| `constitution/L0`–`L8`, `L3-DA` | BOOK + README + manifest + `original/` |
| `standard/cdr/CDR-001` … `CDR-008-c-bind-v1.md` | Sí |
| `STANDARD.md`, `CONSTITUTION.md`, `Readme.md` | Sí |
| `meta-specification/` | Architecture + paquete C-BIND |
| `schemas/c-bind/1/` | Materializado en este baseline |
| `compiler/validate.py` | Materializado en este baseline |
| `conformance/c-bind/1/` | Materializado en este baseline |
| `docs/CONSUMPTION.md` | Materializado en este baseline |
| `ontology/`, `knowledge/`, WTNC IR, `standard/publication/` | Ausentes |

### B. Formalmente aceptado (gobernanza / perfil)

| Ítem | Estado |
|------|--------|
| CDR-001…007 | ACCEPTED (otros asuntos) |
| **CDR-008 C-BIND v1** | **ACCEPTED** |
| Contrato C-BIND/1 | `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md` |
| Release perfil | `1.0.0` |

### C. Draft / proposed

| Ítem | Estado |
|------|--------|
| `standardVersion` / Libros | `0.1.0` Draft (planos CDR-003) |
| L0–L2 migración | `human-reviewed` (Draft de ecosistema) |
| L3 migración Libro | `official` de Libro; ecosistema Draft |
| L3-DA | `pending-human-review`; **L3 ≠ L3-DA** |
| D10, D12, D13 C-BIND | DERIVABLE |
| Códigos de error C-BIND | trabajo / PROPOSED en spec §18 |

### D. Reservado / no implementado

`standard/publication|versioning|lifecycle/`, WTNC, registry remoto, SDK, runtime.

### E. Qué faltaba para un tercero (resuelto en este baseline)

Faltaba unidad pinneable distinta del git tree, schemas de forma, validador y conformance mínima de C-BIND/1. Eso está materializado. **No** se publica constitucionalVersion Official.

---

## 2. Trazabilidad C-BIND

```text
CDR-008 ACCEPTED
        ↓
C-BIND v1
        ↓
C-BIND/1
        ↓
Release 1.0.0
        ↓
schemas/c-bind/1/release.json
```

Decisiones D01–D09, D11, D14, D15, D23, D24: vigentes en spec + CDR-008. Semántica **no** modificada. El arnés solo mide el contrato.

---

## 3. Artefacto consumible

```text
SOURCE REPOSITORY
  constitution/, standard/cdr/, meta-specification/, …

PUBLISHED / CONSUMABLE UNIT (perfil)
  schemas/c-bind/1/release.json
    → CDR-008
    → Final Specification
    → schemas de forma
    → conformance/c-bind/1
    → compiler/validate.py
```

Una vertical **no** debe depender de `/home/pablo/Pablo/Web3/web3-trust-native` como path de máquina. Debe pinnear `C-BIND/1` + `1.0.0` vía el catálogo.

Registry remoto: **POST-BASELINE / FUTURE WORK**.

---

## 4. Versionado (existente; no se inventa un sistema)

CDR-003 + D09:

| Pregunta | Respuesta |
|----------|-----------|
| ¿Qué versión de Trust-Native? | Ecosistema `0.1.0` Draft; no constitutionalVersion publicada |
| ¿Qué versión de C-BIND? | Profile `C-BIND/1`, release `1.0.0` |
| ¿Qué artefactos? | Lista en `release.json` |
| ¿Reproducible? | Rutas + IDs en el catálogo; Git preserva, no autoriza |

---

## 5. Schemas

Solo forma de artefactos **aceptados** del perfil:

- `AuthSubject` (issuer, subject; sin PII)
- `BindingView` (`VIGENTE` \| `REVOCADO`; no `NOT_FOUND`)
- catálogo `release.json`
- vectores de conformance (arnés)

No hay schemas de dominio, MOC, wallet ni chain.

---

## 6. Validation

`python3 compiler/validate.py`

No es compilador WTNC. No ejecuta trust.

---

## 7. Conformance

`python3 compiler/validate.py --conformance`

Cubre Actor ≠ Wallet; AuthSubject ≠ Actor; Bind no crea Actor; retry ≠ rebind; CONFLICT de segundo AuthSubject vigente; Revoke ≠ delete Actor; Proof como suficiencia; `C-BIND/1` / `1.0.0`.

---

## 8. Límites

- Constitución / Books **no** editados.
- MOC / Privy / blockchain **no** integrados.
- Publicación constitucional Official **no** ejecutada.
- Implementación de Bind en una vertical **no** está en este repo.

**POST-BASELINE / FUTURE WORK:** WTNC, tarball/`standard/publication/`, schemas de manifests de Libros, L3-DA, adapter MOC (fuera de este árbol).

---

## 9. Estado operativo

```text
[x] Constitution vigente identificada
[x] Books vigentes identificados
[x] CDR-008 ACCEPTED registrado
[x] C-BIND/1 Release 1.0.0 identificado
[x] frontera source/publication definida
[x] artefacto consumible definido
[x] versionado reproducible
[x] schemas mínimos disponibles
[x] validation mínima disponible
[x] conformance mínima disponible
[x] documentación de consumo disponible
[x] no existe dependencia de MOC
[x] no existe dependencia de Privy
[x] no existe dependencia de blockchain
```

```text
WEB3 TRUST-NATIVE = OPERATIONAL BASELINE READY
```

Siguiente fase de **consumo**: MOC como vertical → C-BIND/1. No se implementa aquí.
