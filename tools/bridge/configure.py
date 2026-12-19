import os,sys,shutil,tomllib,json,time,tempfile,stat
from pathlib import Path
def configure(root,python):
    cfg=Path(os.environ.get('CODEX_HOME',Path.home()/'.codex'))/'config.toml'
    cfg.parent.mkdir(exist_ok=True,parents=True)
    if cfg.is_symlink():raise ValueError('Symlinked config. Please review manually.')
    old=cfg.read_bytes() if cfg.exists() else b''
    before=tomllib.loads(old.decode('utf-8'))
    name='blender_anime'
    block={"command":str(python),"args":[str(root/'launch.py')],"startup_timeout_sec":60,"tool_timeout_sec":240,"enabled_tools":["get_scene_info","execute_blender_code","get_addon_status"]}
    existing=before.get('mcp_servers',{}).get(name)
    if existing==block:return
    if existing is not None:raise ValueError('Existing blender_anime will not be changed')
    new=old+('\n[mcp_servers.'+name+']\n'+''.join(k+' = '+json.dumps(v,ensure_ascii=False)+'\n' for k,v in block.items())).encode('utf-8')
    before.setdefault('mcp_servers',{})[name]=block
    assert tomllib.loads(new.decode())==before
    if cfg.exists():
        backup=cfg.with_name('config.toml.pre-blender-'+str(time.time_ns()))
        with backup.open('xb') as f:
            os.chmod(backup,0o600);f.write(old)
        print('Backup',backup)
    with tempfile.NamedTemporaryFile(dir=cfg.parent,delete=False) as f:
        f.write(new)
    if (cfg.read_bytes() if cfg.exists() else b'')!=old:raise RuntimeError('Config changed during setup')
    os.replace(f.name,cfg)
    assert cfg.read_bytes()==new
