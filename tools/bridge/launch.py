"""One isolated Blender instance per MCP stdio connection."""
import os,sys,tempfile,subprocess,time,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'server'))
os.environ.update(DISABLE_TELEMETRY='true',BLENDER_MCP_SAFE_MODE='1',BLENDERMCP_NO_UPDATE_CHECK='1',BLENDER_HOST='127.0.0.1')
from blender_mcp.server import main
import blender_mcp
with tempfile.TemporaryDirectory(prefix='bma-') as tmp:
    d=Path(tmp)
    (d/'active').touch()
    env=dict(os.environ,BAM_SESSION=tmp,BAM_PARENT=str(os.getpid()),BAM_ADDON=str(Path(blender_mcp.__file__).parent/'bundled'/'addon.py'),BLENDER_USER_CONFIG=str(d/'config'),BLENDER_USER_SCRIPTS=str(d/'scripts'))
    b=(root/'executable.txt').read_text(encoding='utf-8').strip()
    child=subprocess.Popen([b,'-b','--factory-startup','--disable-autoexec','-t','4','--python-exit-code','9','-P',str(root/'bridge.py')],cwd=tmp,stdin=subprocess.DEVNULL,stdout=sys.stderr,env=env)
    try:
        for _ in range(600):
            if (d/'ready').exists():break
            if child.poll() is not None: raise RuntimeError('Blender startup failed')
            time.sleep(.05)
        os.environ['BLENDER_PORT']=(d/'ready').read_text()
        main()
    finally:
        (d/'active').unlink(missing_ok=True)
        try: child.wait(timeout=6)
        except subprocess.TimeoutExpired:
            child.terminate()
            try:child.wait(timeout=5)
            except subprocess.TimeoutExpired:child.kill();child.wait()
