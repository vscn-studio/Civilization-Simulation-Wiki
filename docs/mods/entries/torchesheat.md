<!-- generated:start -->
# 火把热量

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Torches Contribute Heat |
| 模组 ID | <code>torchesheat</code> |
| 模组版本 | 2.0.1 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

点燃火把并靠近已放置的火把，观察环境热源读数。比较不同距离时保持房间和其他热源条件一致。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>heat_strength</code> | float | <code>1.5</code> | {"min": 0, "max": 10} | 火把供热强度 |
| <code>max_distance</code> | float | <code>5</code> | {"min": 1, "max": 16} | 火把供热范围 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/torchesheat/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/torchesheat/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

<details><summary>assets/torchesheat/config/torchescontributeheat.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/torchesheat/config/torchescontributeheat.json</code> | heatStrength 控制火把供热强度，maxDistance 控制有效距离。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>heatStrength</code> | 每个火把贡献的热源强度。 |
| <code>maxDistance</code> | 受到火把供热的最远距离。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
