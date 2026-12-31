<!-- generated:start -->
# 领地科技树

| 项目 | 内容 |
| --- | --- |
| 模组名称 | 炽天使：科技树 |
| 模组 ID | <code>vssttmod</code> |
| 模组版本 | 26.12.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

按 N 打开任务书，在「示例 · 第一夜」查看篝火、床和木箱的要求。成员可以在同一领地内分工完成。[共享进度与任务书编辑](/guide/technology)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [vssttmod.json](/reference/configs/d00e4e8fc704) | 服务端 | 调整补查量后，走近领地内已有设施核对进度。另见 [vssttmod/questbook.json 任务书与发布方法](/guide/technology#编辑与发布)。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vssttmod/config/commands-zh-cn.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vssttmod/config/commands-zh-cn.json</code> | 任务书内指令清单的中文说明，仅用于显示。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>指令或子指令</code> | 键为指令，值为清单使用的中文说明。可用指令由游戏按已加载的模组及玩家权限提供。 |

</details>

<details><summary>assets/vssttmod/config/starter.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vssttmod/config/starter.json</code> | 未安装自定义任务书时生成的示例内容，包含章节、目标、关联代码和多语言教程。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Chapters[].Cards</code> | 本节关联的卡片或卡片 ID。 |
| <code>Chapters[].Cards[].Codes</code> | 目标检测使用的代码列表。 |
| <code>Chapters[].Cards[].Event</code> | 卡片使用的目标检测事件类型。 |
| <code>Chapters[].Cards[].Goal</code> | 卡片要求完成的目标。 |
| <code>Chapters[].Cards[].GoalEn</code> | 卡片英文目标。 |
| <code>Chapters[].Cards[].Icon</code> | 在卡片上显示的物品或方块代码。 |
| <code>Chapters[].Cards[].Id</code> | 该条目的唯一标识。 |
| <code>Chapters[].Cards[].Mods</code> | 与本项科技关联的模组 ID。 |
| <code>Chapters[].Cards[].Parent</code> | 科技树连线指向的建议先修卡片 ID，不限制记录顺序。 |
| <code>Chapters[].Cards[].Tip</code> | 帮助玩家达成目标的提示。 |
| <code>Chapters[].Cards[].TipEn</code> | 卡片英文提示。 |
| <code>Chapters[].Cards[].Title</code> | 显示标题或对应的翻译键。 |
| <code>Chapters[].Cards[].TitleEn</code> | 卡片英文标题。 |
| <code>Chapters[].Name</code> | 此项定义的名称。 |
| <code>Chapters[].NameEn</code> | 阶段英文名称。 |
| <code>Chapters[].Theme</code> | 此章节的主题说明。 |
| <code>Chapters[].ThemeEn</code> | 阶段英文主题。 |
| <code>Format</code> | 任务书数据格式版本。 |
| <code>Guide.Introduction.En</code> | 介绍或教程的英文正文。 |
| <code>Guide.Introduction.Zh</code> | 介绍或教程的简体中文正文。 |
| <code>Guide.Lessons[].Cards</code> | 本节关联的卡片或卡片 ID。 |
| <code>Guide.Lessons[].En</code> | 介绍或教程的英文正文。 |
| <code>Guide.Lessons[].Zh</code> | 介绍或教程的简体中文正文。 |
| <code>Guide.MainPath</code> | 点击继续引导时的推荐任务顺序。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
