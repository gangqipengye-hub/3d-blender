import asyncio,sys,os,tomllib,json
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def run(files):
    cfg=Path(os.environ.get("CODEX_HOME",Path.home()/".codex"))/"config.toml"
    if os.getenv("BAM_TEST_ROOT"):
        c=dict(command=sys.executable,args=[os.environ["BAM_TEST_ROOT"]+"/launch.py"])
    else:c=tomllib.loads(cfg.read_text(encoding='utf8'))['mcp_servers']['blender_anime']
    async with stdio_client(StdioServerParameters(command=c["command"],args=c["args"])) as streams:
        async with ClientSession(*streams) as s:
            print((await s.initialize()).serverInfo,flush=True)
            names=[t.name for t in (await s.list_tools()).tools]
            print(names,flush=True)
            for name in ['get_scene_info','execute_blender_code','get_addon_status']:assert name in names
            for name in ['get_addon_status','get_scene_info']:
                r=await s.call_tool(name,{})
                print(name,r.isError,r.content[0].text[:650],flush=True)
                assert not r.isError and 'Error checking' not in r.content[0].text and ('protocol_version' in r.content[0].text if name=='get_addon_status' else 'Scene' in r.content[0].text)
            for path in files:
                code=Path(path).read_text(encoding='utf8').replace('OUTPUT_BASE',Path.cwd().as_posix().replace(chr(39),chr(92)+chr(39)))
                r=await s.call_tool('execute_blender_code',{'code':code})
                out=r.content[0].text
                print(path,out[-1250:],flush=True)
                assert not r.isError and 'Code executed successfully' in out and 'BAM_OK' in out
asyncio.run(run(sys.argv[1:]))
