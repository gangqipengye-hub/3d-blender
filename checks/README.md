# Sora 验收记录

测试环境为 Linux x86_64、Blender 4.3.2、Cycles CPU、宿主 Python 3.12、MCP SDK 1.29.0。使用独立 Codex 配置，标准 MCP 客户端读取其命令。没有接管桌面 Blender 窗口，也没有运行第三方生成或云渲染。

| 检查 | 证据与结论 |
| --- | --- |
| 握手 | 列出工具并调用 get_addon_status。插件版本 2.9，协议 22 与预期 22 一致。get_scene_info 读到新场景默认的 Cube、Camera、Light。 |
| 建模 | 通过 execute_blender_code 运行 [model.py](../examples/sora/model.py)，建立 90 个场景对象。Smile 曲线包含 Basis 和 Grin。 |
| 改材质 | 经第二次独立操作修改 Ribbon 的 CelBands 三档和视口颜色。中间档线性 RGB 从约 (0.325, 0.325, 0.325) 改到 (0.953, 0.106, 0.162)。 |
| 渲染 | 900 × 960，16 采样。比较两次渲染的 RGB，有 11,800 个像素不同。左上为原点，横坐标 361–538，纵坐标 683–803，覆盖蝴蝶结。 |
| 保存与重开 | MCP 保存 Sora.blend，独立 Blender 执行 [reopen.py](../examples/sora/reopen.py)，读回 90 个对象、15 个实际使用的材质名、Grin 值 0.38、相机与红色色带。无外链 .blend 库。 |
| 独立复现 | 用 [rebuild.py](../tools/rebuild.py) 在另一目录重建，前后两张图的 RGB 分别与 MCP 输出逐像素一致。PNG 元数据和哈希可能不同。 |
| 专项工具 | env_report 读取了已保存工程，toon_setup 在另一空白工程为 Cube 生成三档材质并保存。groom、shapekeys、rig_check、sculpt_ops、uv_pack 仅测试参数帮助，未对角色完成整套生产验证。 |

## 读懂两份 QA

[角色网格检查](character.json) 在 render 模式下检查 41 个网格，0 个错误，5 条警告。四条是眼部叠层内部相向的隐藏面，一条是底座最低点高于世界零平面约 0.0195 个场景单位。曲线和相机不在此网格检查内。对静帧保留眼睛独立叠层，游戏优化前应复核这些面。

[全场景检查](all.json) 未通过。把整幅布景视为一个实体后，独立背景圆盘与六颗星被标出悬空。角色检查排除 Sky、Sun disc 和六颗 Twinkle。两份原始数据都保留，方便区分装饰安排与真正脱离的部件。初版还发现脸颊、高光与发饰离开载体，最终版增加了接触厚度和发卡背托。

未验证项包括真实参考图还原精度、整套骨骼和权重、发丝模拟、重拓扑质量、引擎导出，以及 Windows、macOS 和 Blender 5.x 的执行表现。

在仓库根目录运行 `python tools/check.py` 可以离线检查文件校验值、文档内链、来源计数和质量记录。安装 Pillow 后还会核对差异像素数量和边界。
