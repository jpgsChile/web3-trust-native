# Consumo de Web3 Trust-Native (mínimo)

Este documento explica cómo una **vertical externa** consume artefactos versionados. No convierte Trust-Native en runtime, framework, IdP ni blockchain.

Fuente de verdad normativa: `constitution/`.  
Perfil de Identity Binding aceptado: **C-BIND/1** (CDR-008).

---

## 1. Identificar una versión

Hay **planos distintos** (CDR-003). No mezclarlos.

| Plano | Identificador actual | Qué pinnea una vertical |
|-------|----------------------|-------------------------|
| Perfil C-BIND | `C-BIND/1` | Contrato de Identity Binding |
| Release del perfil | `1.0.0` | Artefacto de ese perfil |
| Libros / estándar | `0.1.0` Draft | Constitución y STANDARD; **no** es `C-BIND/1` |
| `constitutionalVersion` publicada | **no existe** | No afirmar Constitución Official 1.0.0 |

Una vertical de Identity Binding pinnea:

```text
profile = C-BIND/1
release = 1.0.0
```

Catálogo:

```text
schemas/c-bind/1/release.json
```

---

## 2. Obtener artefactos

**No** importar el repositorio entero ni paths arbitrarios de `constitution/` como API.

Unidad consumible del perfil:

| Artefacto | Ruta |
|-----------|------|
| Catálogo | `schemas/c-bind/1/release.json` |
| Contrato | `meta-specification/C-BIND-v1-FINAL-SPECIFICATION.md` |
| CDR | `standard/cdr/CDR-008-c-bind-v1.md` |
| Schemas de forma | `schemas/c-bind/1/*.schema.json` |
| Conformance | `conformance/c-bind/1/` |
| Validador | `compiler/validate.py` |

Copiar o referenciar **ese conjunto**. Git preserva; no es autoridad (CDR-003).

---

## 3. Validar forma

```text
python3 compiler/validate.py
```

Comprueba el catálogo, la presencia de CDR-008 y del contrato, y la forma de `AuthSubject` / `BindingView`.

Los schemas **no** definen significado constitucional.

---

## 4. Conformance C-BIND/1

```text
python3 compiler/validate.py --conformance
```

Cubre, entre otros: Actor ≠ Wallet; AuthSubject ≠ Actor; Bind no crea Actor; retry ≠ rebind; segundo AuthSubject vigente = CONFLICT; Revoke no elimina Actor; Proof obligatorio como suficiencia; `C-BIND/1` / `1.0.0`.

`proof.sufficient` en los vectores es un **stand-in del arnés**. El perfil no impone JWT, OAuth, DID ni VC.

---

## 5. Consumir C-BIND/1

Contrato:

```text
Bind(AuthSubject, existing ActorRef, sufficient Proof, C-BIND/1)
  → BindingView | Error

Resolve(ActorRef, C-BIND/1)
  → BindingView | NOT_FOUND | Error

Revoke(...)
  → BindingStatus REVOCADO | Error
```

Reglas cerradas (no reabrir):

- BindingContext = `C-BIND/1` + AuthSubject + ActorRef. `purpose` queda fuera.
- BindingStatus = `VIGENTE` \| `REVOCADO`. `NOT_FOUND` no es status.
- Un ActorRef: como máximo un AuthSubject **VIGENTE**.
- Authority contextual. Sin IdP, wallet protocol ni blockchain obligatorios.
- Flecha: Vertical → C-BIND. Nunca C-BIND → MOC.

La implementación de Bind/Resolve/Revoke **vive en la vertical**. Trust-Native entrega el contrato y la medición de forma/conformance.

---

## 6. Límites

Este consumo **no** autoriza por sí solo: runtime Trust-Native, schemas de dominio, compiler WTNC, publicación constitucional Official, adapter MOC, Privy ni chain.
