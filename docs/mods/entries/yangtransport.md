<!-- generated:start -->
# Yang 运输系统

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Yang&#x27;s Transport Tycoon |
| 模组 ID | <code>yangtransport</code> |
| 模组版本 | 1.0.5 |
| 声明运行端 | 通用 |
| 声明依赖 | [多方块碰撞依赖](/mods/entries/collisionflowfields) 1.2.1、[交互距离兼容](/mods/entries/evilinteractionrangehack) 6.9.0、[游戏内模组管理](/mods/entries/integratedmodmanager) 1.1.4 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

按手册查阅运输设备和轨道部件的材料与放置方式。先铺设短直线并测试车辆运行，再扩建线路；碰撞与交互范围支持由随包依赖提供。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/yangtransport/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/yangtransport/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Code</code> | 此设置项的稳定标识，用于关联补丁设置。 |
| <code>Configuration[].Settings[].Default</code> | 该设置的初始值。 |
| <code>Configuration[].Settings[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings[].ElementType</code> | 列表元素类型。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Targets</code> | 此设置要修改的资源目标。 |
| <code>Configuration[].Settings[].Targets[].Asset</code> | 目标资源的模组和资源代码。 |
| <code>Configuration[].Settings[].Targets[].Path</code> | 资源内要读取或修改的数据路径。 |
| <code>Configuration[].Settings[].Targets[].Paths</code> | 此设置要修改的多个资源内数据路径。 |
| <code>Configuration[].Settings[].Targets[].ResultType</code> | 目标数据写入时采用的值类型。 |
| <code>Configuration[].Settings[].Targets[].Side</code> | 由客户端或服务端应用此目标。 |
| <code>Configuration[].Settings[].Targets[].Timing</code> | 应用此设置的资源加载阶段。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

<details><summary>assets/yangtransport/config/refrigerants.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/yangtransport/config/refrigerants.json</code> | 按冰类物品代码映射制冷设备使用的冷却值。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>制冷剂代码</code> | 按冰类物品代码指定运输系统制冷设备使用的冷却值。 |

</details>

<details><summary>assets/yangtransport/config/stationnames.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/yangtransport/config/stationnames.json</code> | 生成运输站名时使用的开头、词干、结尾和特殊名称列表。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>End</code> | 生成名称结尾部分的词语列表。 |
| <code>Prefix</code> | 生成名称开头使用的词语列表。 |
| <code>Special</code> | 可直接抽取使用的特殊站名列表。 |
| <code>Start</code> | 生成名称起始部分的词语列表。 |
| <code>Suffix</code> | 生成名称末尾使用的词语列表。 |

</details>

<details><summary>assets/yangtransport/config/trackmaterialspeeds.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/yangtransport/config/trackmaterialspeeds.json</code> | 按轨道类型和木质或金属材料定义车辆运行速度。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>0.metal</code> | 该轨道类型使用此材料时的车辆运行速度。 |
| <code>0.wood</code> | 该轨道类型使用此材料时的车辆运行速度。 |
| <code>1.metal</code> | 该轨道类型使用此材料时的车辆运行速度。 |
| <code>1.wood</code> | 该轨道类型使用此材料时的车辆运行速度。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/yangtransport)

[返回模组清单](/mods/)
<!-- generated:end -->
