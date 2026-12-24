<!-- generated:start -->
# 旅行与移动

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Jaunt: Extended Riding System |
| 模组 ID | <code>jaunt</code> |
| 模组版本 | 3.4.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

骑上支持的坐骑后逐步切换步态，留意耐力条。赶路与游泳前预留恢复时间，马匹牵引装备另见[马车教程](/guide/patches#马拉手推车)。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [jaunt.json](/reference/configs/9268e0bdce60) | 两端分项 | EnableStamina 控制耐力，GlobalStaminaRegenMultiplier 调整恢复。StaminaBarLocation 调显示位置。试骑后观察消耗与恢复。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/jaunt/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/jaunt/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Options</code> | 允许选择的选项。 |
| <code>Configuration[].Settings[].Options[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Options[].Value</code> | 选中后写入的值。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/jaunt)

[返回模组清单](/mods/)
<!-- generated:end -->
