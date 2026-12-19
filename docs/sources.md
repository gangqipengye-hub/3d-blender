# 来源、名称与版本

以下链接固定到整理时读取的版本。清单按实际存在的 SKILL.md 计数，重复镜像只算一次。

## [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills/tree/164b01d081a3a45920402b527c0dddb4b02a3b14)

仓库有 28 份技能，选择 8 份。上游以 Blender 5.2 LTS 和 5.3 为目标。4.3.2 实测范围见[验收记录](../checks/README.md)。

[许可文件](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/LICENSE) · MIT

| 工作 | 技能原文 | 使用方法 |
| --- | --- | --- |
| 核心调度 | [blender-core](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-core/SKILL.md) | 确认版本、目标镜头和工程路径。用 env_report 记录基线。 |
| 发型 | [blender-hair-grooming](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-hair-grooming/SKILL.md) | 建立头皮和主导向线，再增加聚束。二次元大块发束也可使用普通曲线。 |
| 三渲二 | [blender-stylized-npr](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-stylized-npr/SKILL.md) | 区分固定方向分色与 EEVEE 场景光分色，单独试轮廓线。 |
| 质量检查 | [blender-asset-qa](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-asset-qa/SKILL.md) | 检查悬空、重面、法线、UV 和权重，按资产分组并保留跳过项。 |
| 雕刻 | [blender-sculpting](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-sculpting/SKILL.md) | 分开高模与可变形网格，在多级细分前确认大形。 |
| 重拓扑和 UV | [blender-retopology-uv](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-retopology-uv/SKILL.md) | 根据关节动作安排环线，用棋盘格检查拉伸和密度。 |
| 表情 | [blender-facial-shapekeys](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-facial-shapekeys/SKILL.md) | 区分通道创建与实际形变，检查左右拆分和表情叠加。 |
| 骨骼 | [blender-character-rigging](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-character-rigging/SKILL.md) | 拟合骨架，测试权重和极限动作。 |

## [arjun988/blender-skills](https://github.com/arjun988/blender-skills/tree/7b6c2b12b00c9774d4e504f785db32ce9761f250)

在 .claude/skills 中数到 95 份独立定义，选择 5 份。部分引用指向整套技能库的公共资料，精简安装未带齐其余专科。

[许可文件](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/LICENSE) · MIT

| 工作 | 技能原文 | 使用方法 |
| --- | --- | --- |
| 日系美术 | [anime-style](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/anime-style/SKILL.md) | 压缩明暗档数，优先照顾剪影、眼神和色块。 |
| 角色设计 | [character-artist](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/character-artist/SKILL.md) | 建立人体比例和面部环线，服装分件再传递权重。 |
| 手绘 | [hand-painted-style](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/hand-painted-style/SKILL.md) | 控制固有色大笔触，限制高光和粗糙度噪声。实际名称带 -style。 |
| 贴图 | [texture-workflow](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/texture-workflow/SKILL.md) | 分离高低模，安排烘焙、图集与通道打包。 |
| 视觉开发 | [lookdev](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/lookdev/SKILL.md) | 固定灯光和相机，一次只改一个材质变量。 |

[reference-image-match.md](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/references/reference-image-match.md) 是公共参考文档，随 anime-style 收录。核心做法是先分析参照，匹配相机，再在每个主要阶段叠图比较。

## [majidmanzarpour/blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills/tree/f5a1a73aad4a75911185df76dcafd60b1a506c6d)

仓库只有 1 份技能。作者声明支持 Blender 4.2 起。部分检查工具需要 Pillow，运行前先核对依赖。

[许可文件](https://github.com/majidmanzarpour/blender-game-skills/blob/f5a1a73aad4a75911185df76dcafd60b1a506c6d/LICENSE) · MIT

| 工作 | 技能原文 | 使用方法 |
| --- | --- | --- |
| 参考图到三维 | [blender-image-to-3d](https://github.com/majidmanzarpour/blender-game-skills/blob/f5a1a73aad4a75911185df76dcafd60b1a506c6d/skills/blender-image-to-3d/SKILL.md) | 分阶段校准、剪影测量、烘焙和重导入。需要实际建模，没有随包图生三维权重。 |

## [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender/tree/4cae3ff6fd797c89a04a954a27f837d7dbcebc78)

原链接 [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) 已转到这个地址。此版本提供 MCP 服务端和 Blender 插件，没有独立 SKILL.md。pyproject.toml 标记为 2.6.7，要求 Python ≥ 3.10。打包的插件版本为 2.9，测试时协议版本为 22。

[许可文件](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/LICENSE) · GPL-3.0-or-later，另见仓库的 LICENSE-MIT


## 如何更新

[sources.json](../tools/sources.json) 记录 4 个版本和 109 个上游文件的 Git blob 标识。升级时先看版本变动，再核对文件路径、许可和工具参数。安装器拒绝内容不符的文件。哈希用于比对版本，不能证明源代码经过安全审计。
