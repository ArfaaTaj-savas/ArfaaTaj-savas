"""Validate local profile links, SVG XML, JSON and workflow structure."""
from pathlib import Path
import re
import json
import subprocess
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit, unquote
import yaml

ROOT = Path(__file__).resolve().parents[1]
checks = []
for p in sorted(ROOT.rglob("*.svg")):
    tree = ET.parse(p)
    assert tree.getroot().tag == "{http://www.w3.org/2000/svg}svg", p
    assert tree.getroot().get("viewBox"), p
    checks.append(f"SVG XML: {p.relative_to(ROOT)}")

for p in sorted(ROOT.rglob("*.json")):
    json.loads(p.read_text())
    checks.append(f"JSON: {p.relative_to(ROOT)}")

for p in sorted(ROOT.rglob("*.md")):
    txt = p.read_text()
    refs = re.findall(r'(?:src|srcset|href)="([^"]+)"', txt)
    refs += re.findall(r'\]\(([^)]+)\)', txt)
    for ref in refs:
        parts = urlsplit(ref)
        if parts.scheme or parts.netloc:
            continue
        dest = p.parent / unquote(parts.path) if parts.path else p
        assert dest.exists(), f"Missing path: {p} -> {ref}"
        if parts.fragment and dest.suffix == ".md":
            headings = re.findall(r"^#+\s+(.+)$", dest.read_text(), re.M)
            slugs = [re.sub(r"[^a-z0-9_ -]", "", h.lower()).replace(" ", "-") for h in headings]
            assert parts.fragment in slugs, f"Missing anchor: {ref}"
        checks.append(f"Local link: {p.relative_to(ROOT)} -> {ref}")

for p in sorted((ROOT / ".github/workflows").glob("*.yml")):
    w = yaml.safe_load(p.read_text())
    assert isinstance(w["name"], str)
    assert "workflow_dispatch" in w["on"] and w["on"]["schedule"]
    assert all(len(s["cron"].split()) == 5 for s in w["on"]["schedule"])
    assert w["permissions"]["contents"] == "write"
    assert w["concurrency"]["group"] == "savas-profile-assets"
    for job in w["jobs"].values():
        assert job["runs-on"] == "ubuntu-latest"
        for step in job["steps"]:
            assert ("uses" in step) != ("run" in step)
            if "uses" in step:
                assert "@" in step["uses"]
            if "run" in step:
                subprocess.run(["bash", "-n"], input=step["run"], text=True, check=True)
    checks.append(f"Workflow YAML / structure / Bash syntax: {p.name}")

snake = yaml.safe_load((ROOT / ".github/workflows/snake.yml").read_text())
steps = snake["jobs"]["generate"]["steps"]
outputs = steps[1]["with"]["outputs"].splitlines()
for output in outputs:
    path = output.split("?")[0]
    assert (ROOT / path).is_file()
    assert path in (ROOT / "README.md").read_text()
assert "profile-3d-contrib/profile-night-green.svg" in (ROOT / "README.md").read_text()
assert (ROOT / "profile-3d-contrib/profile-night-green.svg").exists()
checks.append("Generated output filenames match README paths")
checks.append("Remote URLs, GitHub permissions and live Action execution not tested locally")
print("\n".join(checks))
print(f"PASS: {len(checks)-1} local checks")
