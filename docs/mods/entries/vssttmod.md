<!-- generated:start -->
# 领地科技树

| 项目 | 内容 |
| --- | --- |
| 模组名称 | 炽天使：科技树 |
| 模组 ID | <code>vssttmod</code> |
| 模组版本 | 26.12.1 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

按 N 选阶段和卡片，在有建造权的领地完成目标。走近已有设施也能补记部分科技。[阶段与目标](/guide/technology)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [vssttmod.json](/reference/configs/d00e4e8fc704) | 服务端 | 把补查量调低后，走近领地内已有设施，再放置新设施比较登记时间。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vssttmod/config/coverage.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vssttmod/config/coverage.json</code> | 将整合包模组关联到科技树卡片，并记录其目录角色与说明。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Archive</code> | 对应的整合包模组文件名称。 |
| <code>[].Cards</code> | 此模组关联的科技卡片 ID 列表。 |
| <code>[].ModId</code> | 对应的模组代码。 |
| <code>[].Note</code> | 此条目的补充说明。 |
| <code>[].Role</code> | 此模组在科技树目录中的分类角色。 |

</details>

<details><summary>assets/vssttmod/config/tree.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vssttmod/config/tree.json</code> | 定义科技树主题、卡片连线、目标、提示和关联代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Cards</code> | 阶段内的科技卡片定义，包含目标、提示和记录条件。 |
| <code>[].Cards[].Codes</code> | 目标检测使用的代码列表。 |
| <code>[].Cards[].Event</code> | 卡片使用的目标检测事件类型。 |
| <code>[].Cards[].Flavor</code> | 科技卡片的标题或风味短句。 |
| <code>[].Cards[].Goal</code> | 卡片要求完成的目标。 |
| <code>[].Cards[].Id</code> | 该条目的唯一标识。 |
| <code>[].Cards[].Mods</code> | 与本项科技关联的模组 ID。 |
| <code>[].Cards[].Parent</code> | 科技树连线指向的建议先修卡片 ID，不限制记录顺序。 |
| <code>[].Cards[].Tip</code> | 帮助玩家达成目标的提示。 |
| <code>[].Cards[].Title</code> | 显示标题或对应的翻译键。 |
| <code>[].Name</code> | 此项定义的名称。 |
| <code>[].Sound</code> | 触发时播放的音效资源。 |
| <code>[].SoundVolume</code> | 音效播放音量倍率。 |
| <code>[].Theme</code> | 此章节的主题说明。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
