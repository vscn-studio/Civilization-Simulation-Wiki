<!-- generated:start -->
# 野生种植

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Wild Farming Fork |
| 模组 ID | <code>wildfarmingfork</code> |
| 模组版本 | 2.1.9 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

按手册选择要繁育的野生植物。栽培花、菇或灌木时分别查其生长条件，繁育浆果灌木还可查看插条与嫁接配方。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [WildFarmingConfig119.json](/reference/configs/880ba4fffa97) | 服务端 | 按种植目标调 FlowersEnabled、CropSeedsEnabled 或 SeedlingGrowthRateMultiplier，用同种植物观察一轮生长。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>SeedlingGrowthRateMultiplier</code> | float | <code>1</code> | {"min": 0, "max": 1} | 提高此数字来加速幼苗生长。仅对新种植的植物有效。 |
| <code>SaplingToTreeSize</code> | float | <code>0.6</code> | {"min": 0, "max": 1} | 树苗长成树木时的初始大小。 |
| <code>TreeSizePerGrowthStage</code> | float | <code>0.125</code> | {"min": 0, "max": 1} | 树木每个生长阶段能长多大。 |
| <code>TreeRevertGrowthTempThreshold</code> | float | <code>5</code> | {"min": 0, "max": 20} | 超过适宜温度范围多少度后树木的生长及再生会被重置。 |
| <code>TreeRegenMultiplier</code> | float | <code>1</code> | {"min": 0, "max": 1} | 影响树木树叶再生速度。 |
| <code>TreeRepopChance</code> | float | <code>0.2</code> | {"min": 0, "max": 1} | 树木传播树苗的概率。 |
| <code>TreeFoilageChance</code> | float | <code>1</code> | {"min": 0, "max": 1} | 树木推动森林地表化的概率。 |
| <code>MaxTreeGrowthStages</code> | integer | <code>4</code> | {"min": 1, "max": 5} | 树木完全成熟所需的生长阶段数。 |
| <code>FernRepopRate</code> | integer | <code>20</code> | {"min": 0, "max": 100} | 实际被种植的蕨类的比率。 |
| <code>GrownTreeRepopMinimum</code> | integer | <code>8</code> | {"min": 1, "max": 20} | 树木传播树苗的最小范围及土壤森林地表化的最大范围。 |
| <code>GrownTreeRepopVertSearch</code> | integer | <code>5</code> | {"min": 1, "max": 10} | 成熟树木尝试传播植物的最高及最低范围。 |
| <code>TreeFoilageTriesPerDay</code> | integer | <code>5</code> | {"min": 1, "max": 20} | 当找不到合适地点时树木进行森林地表化的尝试次数。 |
| <code>MaxTreeGrowthCatchupDays</code> | integer | <code>30</code> | {"min": 1, "max": 365} | 活树所在区块重新加载后，单次最多补算多少个游戏日的成长。数值越高，长期未加载的活树越快追上时间，但大量活树同时加载时更容易造成卡顿。推荐服务器使用 14-30，单人使用 30-90。 |
| <code>PropogateIntoWater</code> | boolean | <code>false</code> | — | 植物及树苗可在水中传播。 |
| <code>PropogateIntoClaims</code> | boolean | <code>false</code> | — | 植物及树苗可在领地(例如商人领地)内传播。 |
| <code>HarshWildPlants</code> | boolean | <code>true</code> | — | 禁用后野生植物生长会无视温度。 |
| <code>FlowersEnabled</code> | boolean | <code>true</code> | — | 可制作花卉种子。 |
| <code>SeedPanningEnabled</code> | boolean | <code>true</code> | — | 启用后泥砾层可被淘洗以获取贝壳和种子。 |
| <code>CropSeedsEnabled</code> | boolean | <code>true</code> | — | 可提取作物种子。 |
| <code>BushSeedsEnabled</code> | boolean | <code>true</code> | — | 可制作灌木种子。(Wildcraft模组启用时自动禁用此选项) |
| <code>CactiSeedsEnabled</code> | boolean | <code>true</code> | — | 可制作仙人掌种子。 |
| <code>BerryCuttingsEnabled</code> | boolean | <code>true</code> | — | 允许使用小刀和浆果制作浆果灌木剪枝，用剪刀嫁接/合并剪枝特性，并加载用于手册显示这些嫁接路径的辅助配方。 |
| <code>MushroomFarmingEnabled</code> | boolean | <code>true</code> | — | 可制作蘑菇培养基 |
| <code>VineGrowthEnabled</code> | boolean | <code>false</code> | — | 启用藤蔓生长。 |
| <code>LogScoringEnabled</code> | boolean | <code>true</code> | — | 松树和金合欢树可被切口以便流出树脂。 |
| <code>ReedCloningEnabled</code> | boolean | <code>true</code> | — | 香蒲根可被种植。 |
| <code>LivingTreesEnabled</code> | boolean | <code>false</code> | — | 树木将会有动态的需求和生长阶段。 |
| <code>HarshSaplingsEnabled</code> | boolean | <code>false</code> | — | 启用后树苗需求会与树木一致。关闭后使用原版机制。 |
| <code>SeaweedGrowthEnabled</code> | boolean | <code>true</code> | — | 启用后海草将会生长。 |
| <code>TermitesEnabled</code> | boolean | <code>true</code> | — | 白蚁丘白蚁将会再生。 |
| <code>ResinGrowthEnabled</code> | boolean | <code>false</code> | — | 如果启用，生长的树木上可能会出现树脂。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/wildfarmingfork/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/wildfarmingfork/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/wildfarmingfork)

[返回模组清单](/mods/)
<!-- generated:end -->
