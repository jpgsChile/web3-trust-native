#!/usr/bin/env python3
"""Validador mínimo C-BIND/1. Forma (schemas) + arnés de conformance.

No es runtime Trust-Native. No autentica. No crea Actores de producción.
Los códigos de error son de trabajo (spec §18), no artículos constitucionales.
"""

from __future__ import annotations

import argparse
import json
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas" / "c-bind" / "1"
VECTOR_DIR = ROOT / "conformance" / "c-bind" / "1" / "vectors"


class SchemaError(Exception):
    pass


def validate(instance, schema, path="$"):
    if "const" in schema and instance != schema["const"]:
        raise SchemaError(f"{path}: expected const {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        raise SchemaError(f"{path}: {instance!r} not in enum {schema['enum']}")
    t = schema.get("type")
    if t == "object":
        if not isinstance(instance, dict):
            raise SchemaError(f"{path}: expected object")
        props = schema.get("properties") or {}
        if schema.get("additionalProperties") is False:
            extra = set(instance) - set(props)
            if extra:
                raise SchemaError(f"{path}: additional properties {sorted(extra)}")
        for key in schema.get("required") or []:
            if key not in instance:
                raise SchemaError(f"{path}: missing {key}")
        for key, sub in props.items():
            if key in instance:
                validate(instance[key], sub, f"{path}.{key}")
    elif t == "array":
        if not isinstance(instance, list):
            raise SchemaError(f"{path}: expected array")
        item_schema = schema.get("items")
        if item_schema:
            for i, item in enumerate(instance):
                validate(item, item_schema, f"{path}[{i}]")
    elif t == "string":
        if not isinstance(instance, str):
            raise SchemaError(f"{path}: expected string")
        if "minLength" in schema and len(instance) < schema["minLength"]:
            raise SchemaError(f"{path}: minLength")
    elif t == "boolean":
        if not isinstance(instance, bool):
            raise SchemaError(f"{path}: expected boolean")
    elif t is not None:
        raise SchemaError(f"{path}: unsupported type {t}")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def key_of(issuer: str, subject: str) -> str:
    return issuer + "\0" + subject


def apply_bind(store, op):
    if op.get("createsActor"):
        return {"outcome": "UNKNOWN_ACTOR"}
    if op.get("actorRefIsWalletAddress"):
        return {"outcome": "NONCONFORMANT"}
    profile = op.get("profileVersion")
    if profile != "C-BIND/1":
        return {"outcome": "UNSUPPORTED_VERSION"}
    subject = (op.get("authSubject") or {})
    issuer = subject.get("issuer")
    sub = subject.get("subject")
    if not issuer:
        return {"outcome": "INVALID_ISSUER"}
    if not sub:
        return {"outcome": "INVALID_SUBJECT"}
    proof = op.get("proof") or {}
    if proof.get("sufficient") is not True:
        return {"outcome": "INVALID_PROOF"}
    actor_ref = op.get("actorRef")
    if not actor_ref:
        return {"outcome": "UNKNOWN_ACTOR"}
    if actor_ref not in store["actors"]:
        return {"outcome": "UNKNOWN_ACTOR"}

    k = key_of(issuer, sub)
    vigente_for_key = [
        b
        for b in store["bindings"]
        if key_of(b["issuer"], b["subject"]) == k and b["bindingStatus"] == "VIGENTE"
    ]
    if vigente_for_key:
        current = vigente_for_key[0]
        if current["actorRef"] != actor_ref:
            return {"outcome": "CONFLICT"}
        return {
            "outcome": "BindingView",
            "bindingStatus": "VIGENTE",
            "actorRef": actor_ref,
            "sameBinding": True,
        }

    revoked_same = [
        b
        for b in store["bindings"]
        if key_of(b["issuer"], b["subject"]) == k
        and b["actorRef"] == actor_ref
        and b["bindingStatus"] == "REVOCADO"
    ]
    if revoked_same:
        return {"outcome": "REVOKED"}

    vigente_on_actor = [
        b
        for b in store["bindings"]
        if b["actorRef"] == actor_ref
        and b["bindingStatus"] == "VIGENTE"
        and key_of(b["issuer"], b["subject"]) != k
    ]
    if vigente_on_actor:
        return {"outcome": "CONFLICT"}

    store["bindings"].append(
        {
            "issuer": issuer,
            "subject": sub,
            "actorRef": actor_ref,
            "bindingStatus": "VIGENTE",
        }
    )
    return {
        "outcome": "BindingView",
        "bindingStatus": "VIGENTE",
        "actorRef": actor_ref,
        "sameBinding": False,
    }


def apply_resolve(store, op):
    actor_ref = op.get("actorRef")
    if not actor_ref:
        return {"outcome": "NOT_FOUND"}
    matches = [b for b in store["bindings"] if b["actorRef"] == actor_ref]
    if not matches:
        return {"outcome": "NOT_FOUND"}
    vigente = [b for b in matches if b["bindingStatus"] == "VIGENTE"]
    chosen = vigente[0] if vigente else matches[-1]
    return {
        "outcome": "BindingView",
        "bindingStatus": chosen["bindingStatus"],
        "actorRef": actor_ref,
    }


def apply_revoke(store, op):
    subject = op.get("authSubject") or {}
    issuer = subject.get("issuer")
    sub = subject.get("subject")
    actor_ref = op.get("actorRef")
    found = False
    for b in store["bindings"]:
        if issuer and sub and key_of(b["issuer"], b["subject"]) != key_of(issuer, sub):
            continue
        if actor_ref and b["actorRef"] != actor_ref:
            continue
        b["bindingStatus"] = "REVOCADO"
        found = True
    if not found:
        return {"outcome": "NOT_FOUND"}
    return {"outcome": "BindingView", "bindingStatus": "REVOCADO", "actorRef": actor_ref}


def run_vector(vector: dict) -> None:
    setup = vector.get("setup") or {}
    store = {
        "actors": list(setup.get("actors") or []),
        "bindings": deepcopy(setup.get("bindings") or []),
    }
    actors_before = set(store["actors"])
    op = vector["op"]
    op_type = op["type"]
    if op_type == "Bind":
        got = apply_bind(store, op)
    elif op_type == "Resolve":
        got = apply_resolve(store, op)
    elif op_type == "Revoke":
        got = apply_revoke(store, op)
    else:
        raise SchemaError(f"unknown op {op_type}")

    expect = vector["expect"]
    if got["outcome"] != expect["outcome"]:
        raise SchemaError(
            f"{vector['id']}: outcome {got['outcome']!r} != {expect['outcome']!r}"
        )
    if "bindingStatus" in expect and got.get("bindingStatus") != expect["bindingStatus"]:
        raise SchemaError(f"{vector['id']}: bindingStatus mismatch")
    if "actorRef" in expect and got.get("actorRef") != expect["actorRef"]:
        raise SchemaError(f"{vector['id']}: actorRef mismatch")
    if expect.get("sameBinding") is True and got.get("sameBinding") is not True:
        raise SchemaError(f"{vector['id']}: expected retry/same Binding")
    if expect.get("actorsUnchanged") is True and set(store["actors"]) != actors_before:
        raise SchemaError(f"{vector['id']}: Bind created or removed Actor")


def validate_release() -> None:
    schema = load_json(SCHEMA_DIR / "release.schema.json")
    catalog = load_json(SCHEMA_DIR / "release.json")
    validate(catalog, schema)
    for rel in (catalog["cdrPath"], catalog["contractPath"]):
        if not (ROOT / rel).is_file():
            raise SchemaError(f"missing artifact {rel}")


def expect_invalid(instance, schema, label):
    try:
        validate(instance, schema)
    except SchemaError:
        return
    raise SchemaError(f"{label}: expected INVALID form")


def validate_form_negatives():
    auth_schema = load_json(SCHEMA_DIR / "auth-subject.schema.json")
    view_schema = load_json(SCHEMA_DIR / "binding-view.schema.json")
    expect_invalid(
        {"issuer": "ns", "subject": "s", "email": "a@b.c"},
        auth_schema,
        "PII AuthSubject",
    )
    expect_invalid(
        {
            "actorRef": "a1",
            "bindingStatus": "VIGENTE",
            "asOf": "t0",
            "profileVersion": "C-BIND/1",
            "wallet": "0xabc",
        },
        view_schema,
        "wallet on BindingView",
    )
    expect_invalid(
        {
            "actorRef": "a1",
            "bindingStatus": "NOT_FOUND",
            "asOf": "t0",
            "profileVersion": "C-BIND/1",
        },
        view_schema,
        "NOT_FOUND as BindingStatus",
    )


def validate_vectors() -> int:
    vector_schema = load_json(SCHEMA_DIR / "conformance-vector.schema.json")
    files = sorted(VECTOR_DIR.glob("*.json"))
    if not files:
        raise SchemaError("no conformance vectors")
    for path in files:
        vector = load_json(path)
        validate(vector, vector_schema)
        run_vector(vector)
    return len(files)


def main() -> int:
    parser = argparse.ArgumentParser(description="C-BIND/1 form validator + conformance")
    parser.add_argument("--conformance", action="store_true")
    args = parser.parse_args()
    try:
        validate_release()
        auth_schema = load_json(SCHEMA_DIR / "auth-subject.schema.json")
        view_schema = load_json(SCHEMA_DIR / "binding-view.schema.json")
        validate({"issuer": "ns", "subject": "s"}, auth_schema)
        validate(
            {
                "actorRef": "a1",
                "bindingStatus": "VIGENTE",
                "asOf": "t0",
                "profileVersion": "C-BIND/1",
            },
            view_schema,
        )
        n = 0
        if args.conformance:
            validate_form_negatives()
            n = validate_vectors()
    except SchemaError as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    if args.conformance:
        print(f"VALID: C-BIND/1 1.0.0 form + {n} conformance vectors")
    else:
        print("VALID: C-BIND/1 1.0.0 form (release catalog + schemas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
