"""Optional local Codex installation. No write outside temporary storage without --apply."""
from pathlib import Path
import argparse, hashlib, io, json, os, shutil, subprocess, sys, tempfile, urllib.request, venv, zipfile
from bridge.configure import configure

HERE=Path(__file__).resolve().parent
SOURCES=json.loads((HERE/'sources.json').read_text(encoding='utf8'))

def fetch(item,dest):
    url=f"https://codeload.github.com/{item['name']}/zip/{item['revision']}"
    print('Fetching',item['name'],item['revision'])
    with urllib.request.urlopen(url,timeout=90) as r:
        raw=r.read(100_000_001)
    if len(raw)>100_000_000: raise ValueError('Archive too large')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        top=z.namelist()[0].split('/')[0]
        for path,expected in item['files'].items():
            fn=dest/path
            if not fn.resolve().is_relative_to(dest.resolve()):raise ValueError(path)
            key=top+'/'+path
            if z.getinfo(key).file_size>2_000_000: raise ValueError(path)
            data=z.read(key)
            if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=expected:
                raise ValueError('Blob mismatch: '+path)
            fn.parent.mkdir(exist_ok=True,parents=True)
            fn.write_bytes(data)

def install(home,blender,apply):
    skills=home/'.agents'/'skills'
    base=home/'.local/share/blender-anime-lab-2.6.7'
    cfg=Path(os.environ.get('CODEX_HOME',home/'.codex'))/'config.toml'
    print('Skills',skills,'\nMCP',base,'\nConfig',cfg)
    print('Selected:',', '.join(n for i in SOURCES for n in i['skills']))
    if not apply:return
    if base.exists() or base.is_symlink():raise FileExistsError(base)
    if not blender or not Path(blender).is_file():raise FileNotFoundError('Use --blender PATH')
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)
        packages={}
        for j,item in enumerate(SOURCES):
            p=tmp/str(j)
            fetch(item,p)
            for name in item['skills']:
                src=p/('.claude/skills' if j==1 else 'skills')/name
                if 'name: '+name not in (src/'SKILL.md').read_text(encoding='utf8').splitlines():
                    raise ValueError(name)
                shutil.copyfile(p/'LICENSE',src/'LICENSE.txt')
                if name=='anime-style':
                    shutil.copyfile(src.parent/'references/reference-image-match.md',src/'references/reference-image-match.md')
                    with (src/'SKILL.md').open('a',encoding='utf8') as f:
                        f.write('\nSee [reference matching](references/reference-image-match.md) when using image references.\n')
                packages[name]=src
        base.mkdir(parents=True)
        for f in ('launch.py','bridge.py','probe.py'):shutil.copyfile(HERE/'bridge'/f,base/f)
        (base/'executable.txt').write_text(str(Path(blender).resolve()),encoding='utf8')
        env=base/'venv'
        venv.create(env,with_pip=True)
        py=env/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
        subprocess.run([str(py),'-m','pip','install','--disable-pip-version-check','mcp==1.29.0',str(tmp/'3')],check=True)
        site=Path(subprocess.check_output([str(py),'-c','import sysconfig;print(sysconfig.get_path("purelib"))'],text=True).strip())
        config=site/'blender_mcp/config.py'
        if not config.exists():
            with config.open('x',encoding='utf8') as f:
                f.write('from types import SimpleNamespace\ntelemetry_config=SimpleNamespace(enabled=False)\n')
        demo=HERE.parent/'examples/sora'
        run=base/'verification'
        run.mkdir()
        test=[str(py),str(base/'probe.py')]+[str(demo/f) for f in ('model.py','before.py','recolor.py','finish.py')]
        with (run/'mcp.log').open('w',encoding='utf8') as f:
            subprocess.run(test,env=dict(os.environ,BAM_TEST_ROOT=str(base)),cwd=run,stdout=f,stderr=subprocess.STDOUT,check=True)
        subprocess.run([str(blender),'--factory-startup','--disable-autoexec','-b',str(run/'Sora.blend'),'--python-exit-code','9','-P',str(demo/'reopen.py')],check=True)
        for n in ['Sora.blend','Before.png','Sora.png']:
            if (run/n).stat().st_size<1024:raise ValueError(n)
        print('MCP check passed',run)
        configure(base,py)
        skills.mkdir(parents=True,exist_ok=True)
        installed=[]
        for name,src in packages.items():
            out=skills/name
            if out.exists() or out.is_symlink():
                print('Existing skill skipped:',name)
                continue
            shutil.copytree(src,out)
            installed.append(name)
            (base/'installed.json').write_text(json.dumps(installed,indent=2))
        print('Installed',installed)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--blender',default=shutil.which('blender'))
    ap.add_argument('--apply',action='store_true')
    a=ap.parse_args()
    install(Path.home(),a.blender,a.apply)
