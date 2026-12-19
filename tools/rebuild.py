"""Rebuild the same asset with Blender alone. Run from a terminal, not from the Text Editor."""
import argparse,sys,shutil,subprocess,tempfile
from pathlib import Path
here=Path(__file__).resolve().parents[1]
demo=here/'examples/sora'
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--blender',default=shutil.which('blender'))
    ap.add_argument('--out',type=Path,default=here/'build')
    a=ap.parse_args()
    if not a.blender: ap.error('Use --blender with the full path to Blender')
    target=a.out.resolve()
    target.mkdir(parents=True,exist_ok=True)
    dest=Path(tempfile.mkdtemp(prefix='sora-',dir=target))
    code='\n'.join((demo/f).read_text(encoding='utf8') for f in ['model.py','before.py','recolor.py','finish.py'])
    script=dest/'session.py'
    script.write_text(code.replace("'OUTPUT_BASE/", "'"+dest.as_posix().replace("'","\\'")+"/"),encoding='utf8')
    base=[a.blender,'--factory-startup','--disable-autoexec','-b']
    subprocess.run([*base,'-t','4','--python-exit-code','9','-P',str(script)],check=True)
    subprocess.run([*base,str(dest/'Sora.blend'),'-t','4','--python-exit-code','9','-P',str(demo/'reopen.py')],check=True)
    for f in ['Before.png','Sora.png','Sora.blend']:
        if (dest/f).stat().st_size<1024:raise RuntimeError(f)
    if (dest/'Before.png').read_bytes()==(dest/'Sora.png').read_bytes():raise RuntimeError('No change in PNG')
    print('Saved to',dest)
if __name__=='__main__':main()
