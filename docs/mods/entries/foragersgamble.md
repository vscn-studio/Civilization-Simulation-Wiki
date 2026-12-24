<!-- generated:start -->
# 野外食物辨识

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Foragers Gamble |
| 模组 ID | <code>foragersgamble</code> |
| 模组版本 | 1.3.2 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

初次遇到未知采集物时检查物品提示和已识别状态。识别后再查看同种食物的名称与资料，未知食材要与已确认的食材分开储存。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [ForagersGambleConfig.json](/reference/configs/42909f31a688) | 服务端 | 在 Main 中分别调整 UnknownMushrooms、UnknownPlants 等类别。用尚未识别过的角色查看物品名称。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/foragersgamble/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foragersgamble/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/foragersgamble)

[返回模组清单](/mods/)
<!-- generated:end -->
