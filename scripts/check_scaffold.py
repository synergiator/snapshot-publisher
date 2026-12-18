"""Offline scaffold sanity checks, not a production manifest validator."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for path in root.rglob("*.json"):
    json.loads(path.read_text())
example = root / "examples/generic"
manifest = json.loads((example / "integration.json").read_text())
schema = json.loads((root / "schemas/integration-v1.schema.json").read_text())
assert set(manifest) == set(schema["required"])
for entry in [manifest["source"], *manifest["artifacts"]]:
    data = (example / entry["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    assert len(data) == entry["size_bytes"]
assert manifest["rights"]["status"] == "unverified"
assert manifest["validation"]["build"]["status"] == "not_run"
assert json.loads((root / "examples/publisher.example.json").read_text())["publication_enabled"] is False
print("Scaffold OK: JSON syntax, fixture hashes and disabled publication defaults.")
