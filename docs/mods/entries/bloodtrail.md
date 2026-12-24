<!-- generated:start -->
# 血迹追踪

| 项目 | 内容 |
| --- | --- |
| 模组名称 | BloodTrail |
| 模组 ID | <code>bloodtrail</code> |
| 模组版本 | 1.2.14 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

动物受伤后沿地面血迹判断逃跑方向。下雨、涉水和经过的时间会影响线索的可见程度，可先在近处确认血迹样式。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [BloodTrail-Client.json](/reference/configs/b0cf462804b5) | 客户端 | 调节 BleedEffect 或血粒子数量，观察受伤动物的血迹显示。 |
| [BloodTrail-Server.json](/reference/configs/2b81f6212d3a) | 服务端 | 调整 BleedingDuration 和 DamageThreshold 后，用相同伤害比较流血是否触发及持续多久。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/bloodtrail/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/bloodtrail/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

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
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
