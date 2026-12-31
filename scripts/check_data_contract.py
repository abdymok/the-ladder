#!/usr/bin/env python3
"""Validate the published Ladder release against its current pointer and manifest."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MANIFEST_PATH = DATA / "exports" / "ladder" / "manifest.json"
CURRENT_PATH = DATA / "exports" / "ladder" / "current.json"
PAGE_PATH = ROOT / "index.html"


def fail(message: str) -> None:
    raise SystemExit(f"DATA CONTRACT FAILED: {message}")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest_bytes = MANIFEST_PATH.read_bytes()
manifest = json.loads(manifest_bytes)
current = json.loads(CURRENT_PATH.read_text(encoding="utf-8"))
page = PAGE_PATH.read_text(encoding="utf-8")

actual_manifest_sha = hashlib.sha256(manifest_bytes).hexdigest()
if current.get("manifest_sha256") != actual_manifest_sha:
    fail("current.json manifest_sha256 does not match manifest.json")
if current.get("current_release") != manifest.get("publication_release"):
    fail("current.json release does not match manifest publication_release")
if current.get("page_pin") != current.get("current_release"):
    fail("current.json page_pin does not match current_release")

match = re.search(r'const\s+DATA_COMMIT\s*=\s*["\']([^"\']+)["\']', page)
if not match:
    fail("index.html DATA_COMMIT pin not found")
if match.group(1) != current["current_release"]:
    fail(f"index.html pins {match.group(1)}, current.json names {current['current_release']}")

files = manifest.get("publication_files")
if not isinstance(files, list) or not files:
    fail("manifest publication_files list is missing")

for item in files:
    relative = item.get("path")
    expected = item.get("sha256")
    if not relative or not expected:
        fail("every publication_files item must have path and sha256")
    path = ROOT / relative
    if not path.is_file():
        fail(f"publication file is missing: {relative}")
    actual = sha256(path)
    if actual != expected:
        fail(f"SHA-256 mismatch for {relative}: {actual} != {expected}")

    if relative.endswith(".json") and "sector-asset-observations-" in relative:
        dataset = json.loads(path.read_text(encoding="utf-8"))
        expected_dataset = next(
            (d for d in manifest["datasets"] if d.get("month") == dataset.get("month")),
            None,
        )
        if expected_dataset is None:
            fail(f"no manifest dataset entry for month {dataset.get('month')}")
        counts = dataset.get("counts", {})
        for key in ("observations", "approved", "review"):
            if counts.get(key) != expected_dataset.get(key):
                fail(f"{relative}: {key} count differs from manifest")
        if len(dataset.get("records", [])) != counts.get("observations"):
            fail(f"{relative}: record length differs from observations count")
        if dataset.get("dataset_version") != expected_dataset.get("dataset_version"):
            fail(f"{relative}: dataset_version differs from manifest")

    if relative.endswith(".json") and "fatality-register-current-" in relative:
        dataset = json.loads(path.read_text(encoding="utf-8"))
        expected_dataset = next(
            (d for d in manifest["datasets"] if d.get("type") == "current_fatality_register_input"),
            None,
        )
        if expected_dataset is None:
            fail("fatality dataset missing from manifest")
        measures = dataset.get("measures", {})
        if len(dataset.get("records", [])) != expected_dataset.get("incidents"):
            fail("fatality incident count differs from manifest")
        if measures.get("current_ledger_toll") != expected_dataset.get("documented_deaths"):
            fail("fatality ledger toll differs from manifest")
        if measures.get("accepted_incident_contribution") != expected_dataset.get("accepted_incident_contribution"):
            fail("accepted contribution differs from manifest")
        if measures.get("public_minimum") != expected_dataset.get("public_minimum"):
            fail("public minimum differs from manifest")
        visual_total = sum(int((row.get("visual_mark_contribution") or {}).get("value") or 0) for row in dataset.get("records", []))
        aggregate_total = sum(int((row.get("aggregate_symbol") or {}).get("value") or 0) for row in dataset.get("records", []))
        if visual_total != expected_dataset.get("visual_mark_total") or measures.get("visual_mark_total") != visual_total:
            fail("legacy visual mark selection does not reconcile")
        if aggregate_total != expected_dataset.get("aggregate_symbol_total") or measures.get("aggregate_symbol_total") != aggregate_total:
            fail("aggregate fatality symbol count does not reconcile")
        accepted = measures.get("accepted_incident_contribution", {})
        if accepted.get("status") != "NOT_COMPUTED" or accepted.get("value") is not None:
            fail("accepted incident contribution A must remain NOT_COMPUTED")

inventory_items = [x for x in files if x.get("path", "").endswith("source-inventory-v1.11.jsonl")]
if len(inventory_items) != 1:
    fail("expected exactly one pinned source inventory")
inventory_path = ROOT / inventory_items[0]["path"]
inventory_count = sum(1 for line in inventory_path.read_text(encoding="utf-8").splitlines() if line.strip())
if inventory_count != current.get("source_inventory_entries"):
    fail("source inventory row count differs from current.json")

print(
    "Data contract passed: "
    f"{current['current_release']}; "
    f"{len(files)} pinned files; "
    f"{inventory_count} inventory entries."
)
