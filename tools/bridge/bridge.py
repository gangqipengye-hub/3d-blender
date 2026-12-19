"""Run the upstream addon in a dedicated background Blender. No GUI timers in -b."""
import bpy, importlib.util, os, sys, time, socket, threading
from pathlib import Path
folder=Path(os.environ["BAM_SESSION"])
spec=importlib.util.spec_from_file_location("isolated_blender_mcp",os.environ["BAM_ADDON"])
addon=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=addon
spec.loader.exec_module(addon)
addon.register()
bridge=addon.BlenderMCPServer(host="127.0.0.1",port=0)
bridge.socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
bridge.socket.bind((bridge.host,0))
bridge.port=bridge.socket.getsockname()[1]
bridge.socket.listen(5)
bridge.running=True
bpy.types.blendermcp_server=bridge
bpy.context.scene.blendermcp_server_running=True
bridge.server_thread=threading.Thread(target=bridge._server_loop,args=(bridge.socket,),daemon=True)
bridge.server_thread.start()
(folder/'ready.tmp').write_text(str(bridge.port))
(folder/'ready.tmp').replace(folder/'ready')
try:
    while bridge.running and (folder/'active').exists():
        if os.name=='posix' and os.getppid()!=int(os.environ['BAM_PARENT']):break
        bridge._drain_command_queue()
        time.sleep(.012)
finally:
    bridge.running=False
    bridge.server_thread.join(timeout=1.3)
    addon.unregister()
