"""Offline repository checks. Needs Python 3.11+. Pixel tests use Pillow when available."""
import hashlib, json, re
from pathlib import Path
r=Path(__file__).resolve().parents[1]
for f in r.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
        if '://' not in target:assert (f.parent/target.split('#')[0]).exists(),(f,target)
src=json.loads((r/'tools/sources.json').read_text())
assert sum(len(s['skills']) for s in src)==14
assert sum(len(s['files']) for s in src)==109
for s in src:
    assert re.fullmatch('[a-f0-9]{40}',s['revision'])
    for n in s['skills']:assert any(p.endswith('/'+n+'/SKILL.md') for p in s['files'])
a=json.loads((r/'checks/character.json').read_text())
assert a['pass'] and not a['errors'] and len(a['objects'])==41 and len(a['warnings'])==5
full=json.loads((r/'checks/all.json').read_text())
assert not full['pass'] and len(full['errors'])==7
assert all('Twinkle' in s or 'Sun disc' in s for s in full['errors'])
for row in (r/'checks/SHA256SUMS').read_text().splitlines():
    sha,path=row.split('  ',1)
    assert hashlib.sha256((r/path).read_bytes()).hexdigest()==sha,path
print('Links, sources, QA and checksums OK')
try:
    from PIL import Image,ImageChops
except ImportError:
    print('Pillow absent, pixel checks skipped')
else:
    before,after=[Image.open(r/'examples/sora'/f).convert('RGB') for f in ('Before.png','Sora.png')]
    d=ImageChops.difference(before,after)
    assert d.getbbox()==(361,683,539,804)
    assert sum(any(d.getpixel((x,y))) for y in range(683,804) for x in range(361,539))==11800
    print('Pixel difference OK')
