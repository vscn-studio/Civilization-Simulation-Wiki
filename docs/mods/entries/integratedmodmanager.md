<!-- generated:start -->
# 游戏内模组管理

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Integrated Mod Manager |
| 模组 ID | <code>integratedmodmanager</code> |
| 模组版本 | 1.1.4 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 依赖、兼容与管理工具 |

## 使用教程 {#guide}

进入世界后打开模组管理器界面，查看依赖、冲突和可用更新提示。修改或应用补丁前先阅读界面列出的目标与重启要求，完成后按提示重启游戏。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/integratedmodmanager/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/integratedmodmanager/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Options</code> | 允许选择的选项。 |
| <code>Configuration[].Settings[].Options[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Options[].Value</code> | 选中后写入的值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
