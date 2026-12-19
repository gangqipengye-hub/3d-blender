# 运行、安装与排错

## 只想学习或重建 Sora

下载仓库并解压。已有 Blender 时直接打开 examples/sora/Sora.blend 即可。想复现实验，在仓库根目录运行以下命令。Windows 可将 python 换成 py -3。

```sh
python tools/rebuild.py
```

macOS 示例

```sh
python3 tools/rebuild.py --blender "/Applications/Blender.app/Contents/MacOS/Blender"
```

脚本用独立的后台 Blender。它只对新场景清理默认物体，拒绝在已保存的工程上执行。请通过外层脚本运行，不要将内部阶段脚本贴进正在编辑的窗口。要做新配色，先看 [recolor.py](../examples/sora/recolor.py)，改三个线性 RGBA 值后再次重建。原始工程保持不变。

## 可选的 Codex 用户级安装

这一步需要 Python 3.11 或更高版本、可用的 venv 和 pip、Blender、Codex 及访问 GitHub 和 PyPI 的网络。推荐先用 Python 3.12。使用前请查看 [安装代码](../tools/install.py) 和 [固定版本](../tools/sources.json)。下列第一条仅打印计划，第二条才执行。

```sh
python tools/install.py
python tools/install.py --apply
```

如果找不到 Blender，在第二条后加 `--blender "完整可执行文件路径"`。例如 Windows 下可在 Blender 快捷方式属性中查找 blender.exe 的真实位置。安装器不需要管理员权限。

1. 从四个固定版本中提取清单内文件，检查 Git blob 标识。安装到独立的用户目录 `~/.local/share/blender-anime-lab-2.6.7`。目标已存在就停止，避免覆盖。Python 依赖由 pip 解析，未锁定全部间接依赖。
2. 在专用虚拟环境中启动服务端和后台 Blender。通过标准 MCP 客户端执行场景读取、建模、改色、渲染、保存和独立重开。查看安装目录的 verification 子目录。上游日志可能含代码与路径，请勿直接公开。
3. 测试通过后给当前 CODEX_HOME 下的 config.toml 增加 blender_anime。默认路径为 `~/.codex/config.toml`。已有配置先旁路备份，检查 TOML 语义与原有内容，配置同名冲突时拒绝修改。不会覆盖 Blender 偏好、启动文件或桌面插件。
4. 向 `~/.agents/skills` 添加 14 个技能，跳过已有的同名目录。实际新建的目录列表写入 installed.json。不同路径中可能已有重名技能，合并前请检查 `codex mcp get blender_anime` 和技能列表。

安装脚本按步骤执行，不保证失败时自动回滚。失败后先看错误和已生成文件，保留旧目录以便诊断。要撤回配置，运行 `codex mcp remove blender_anime`，仅在确认该条目由本次新建后执行。按 installed.json 核对哪些技能由本次添加，移动这些目录和独立运行目录到备份位置。若之后还改过其他设置，请勿直接覆盖整份配置。

## MCP 工作方式与边界

原版插件的启动器在后台 Blender 中会拒绝启动，因为常规界面计时器不会驱动其队列。这里的 [bridge.py](../tools/bridge/bridge.py) 使用插件自己的套接字处理和命令队列，在 Blender 主线程上轮询。它依赖上游内部接口，升级后需再次检查。源代码快照没有 telemetry 使用的 config 模块，安装器仅在缺失时补入禁用遥测的本地设置。

每个 stdio 会话对应一个新进程，使用临时偏好和 127.0.0.1 随机端口。仅允许 Codex 使用状态、场景和 Python 三个工具。启动器启用上游脚本检查，关闭遥测与自动更新检查。**本机端口没有身份认证，安全模式也不能提供完整隔离。** 请只在可信的单用户机器使用，不要转发端口，不要执行陌生来源的代码。断开连接前保存到新的绝对路径。这个配置不会操控已打开的 Blender 窗口，也不提供实时视口截屏。

在新的 Codex 会话里可用下面的任务验收。

> 使用 blender_anime 读取插件状态和场景。核对插件协议和预期值。创建一个小球，增加新材质后把颜色从灰色改为红色，渲染并另存到我指定的空目录。用新进程打开保存的工程，核对物体、材质和相机。每项返回实际结果。

本仓库的复现实验在 Linux 上使用独立配置完成。完整的联网安装、Windows、macOS、默认配置的全局发现和 GUI 插件均未实机验收。

## 故障定位

| 现象 | 首先检查 |
| --- | --- |
| 工具列表存在，调用返回错误 | 同时看 isError 和文本。早期排查时遇到过状态工具把模块缺失作为正常字符串返回。 |
| 能读取场景，无法渲染 | 确认场景有活动相机。先试低采样 Cycles CPU，单次调用避免超过上游 180 秒套接字等待时间。 |
| 工程重新打开后颜色没变 | 检查色带节点是否真的接入材质输出，改动是否保存到了同一份工程。 |
| 4.x 上某个技能报参数错误 | 对照实际版本和脚本帮助。上游部分工具面向 5.2 和 5.3，不要直接批量运行。 |
| 画面相同而 PNG 校验值不同 | 渲染用时等元数据可能不同，比较解码后的 RGB 像素。 |
