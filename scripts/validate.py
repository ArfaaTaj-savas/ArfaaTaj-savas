"""Validate bundled assets, expected generation paths, workflow structure and archive inputs."""
from pathlib import Path
import re
import json
import subprocess
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit, unquote
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
checks=[]
workflow_dir=ROOT / ".github/workflows"
workflow_files={p.name:yaml.safe_load(p.read_text()) for p in workflow_dir.glob("*.yml")}
def steps(name):
    return workflow_files[name]["jobs"]["generate"]["steps"]
snake_outputs=next(step["with"]["outputs"] for step in steps("snake.yml") if "outputs" in step.get("with",{}))
expected_generated={item.split("?")[0] for item in snake_outputs.splitlines()}
expected_generated.update(step["with"]["path"] for step in steps("github-stats.yml") if "path" in step.get("with",{}))
# Upstream 3D contribution action's documented output.
expected_generated.add("profile-3d-contrib/profile-night-green.svg")
for path in expected_generated:
    assert path in (ROOT / "README.md").read_text(), f"Generated path not referenced: {path}"

for p in sorted(ROOT.rglob("*.svg")):
    root=ET.parse(p).getroot()
    assert root.tag=="{http://www.w3.org/2000/svg}svg",p
    # The bundled artwork has a viewBox; upstream generated SVGs may differ.
    if p.relative_to(ROOT).as_posix() not in expected_generated:
        assert root.get("viewBox"),p
    checks.append(f"SVG XML: {p.relative_to(ROOT)}")

with Image.open(ROOT / "assets/savas-bot.gif") as im:
    assert im.format=="GIF" and im.n_frames>1 and im.info.get("loop")==0
    n=im.n_frames
    assert im.info.get("transparency") is not None
    for i in range(n):
        im.seek(i)
        im.load()
    checks.append(f"Animated mascot GIF: {n} readable frames, looping, transparent")

for p in sorted(ROOT.rglob("*.json")):
    json.loads(p.read_text())
    checks.append(f"JSON: {p.relative_to(ROOT)}")

for p in sorted(ROOT.rglob("*.md")):
    txt=p.read_text()
    refs=re.findall(r'(?:src|srcset|href)="([^"]+)"',txt)
    refs+=re.findall(r'\]\(([^)]+)\)',txt)
    for ref in refs:
        parts=urlsplit(ref)
        if parts.scheme or parts.netloc:
            continue
        dest=p.parent/unquote(parts.path) if parts.path else p
        relative=dest.resolve().relative_to(ROOT).as_posix()
        if not dest.exists() and relative in expected_generated:
            checks.append(f"Expected generated output (not bundled): {relative}")
            continue
        assert dest.exists(),f"Missing path: {p} -> {ref}"
        if parts.fragment and dest.suffix==".md":
            headings=re.findall(r"^#+\s+(.+)$",dest.read_text(),re.M)
            slugs=[re.sub(r"[^a-z0-9_ -]","",h.lower()).replace(" ","-") for h in headings]
            assert parts.fragment in slugs,f"Missing anchor: {ref}"
        checks.append(f"Local link: {p.relative_to(ROOT)} -> {ref}")

for name,w in sorted(workflow_files.items()):
    assert isinstance(w["name"],str)
    assert "workflow_dispatch" in w["on"] and w["on"]["schedule"]
    assert all(len(s["cron"].split())==5 for s in w["on"]["schedule"])
    assert w["permissions"]["contents"]=="write"
    assert w["concurrency"]["group"]=="savas-profile-assets"
    for job in w["jobs"].values():
        assert job["runs-on"]=="ubuntu-latest"
        for step in job["steps"]:
            assert ("uses" in step)!=("run" in step)
            if "uses" in step:
                assert "@" in step["uses"]
            if "run" in step:
                subprocess.run(["bash","-n"],input=step["run"],text=True,check=True)
    checks.append(f"Workflow YAML / structure / Bash syntax: {name}")
assert len(expected_generated)==5
checks.append("Five expected generated SVG paths match workflow outputs and README")
print("\n".join(checks))
print(f"PASS: {len(checks)} local checks")
print("GitHub Actions runtime and external services not live-tested.")
