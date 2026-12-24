<!-- generated:start -->
# 原始生存

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Primitive Survival |
| 模组 ID | <code>primitivesurvival</code> |
| 模组版本 | 5.1.4 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 未列出 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

按手册制作鱼篓或落石陷阱，放到适合的水域或动物路径，装饵后定时返回查看收获。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [primitivesurvival5.json](/reference/configs/e6b5cfe415a2) | 服务端 | FishBasketCatchPercent 和 FishBasketBaitedCatchPercent 分别调整鱼篓空置、装饵时的捕获机会。在同一水域放两个鱼篓比较。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>DeadfallMaxAnimalHeight</code> | float | <code>0.7</code> | {"min": 0.1, "max": 2} | 眼高低于此值的生物会受到陷阱的严重伤害（例如狐狸或更小的生物）。 |
| <code>FishBasketUpdateMinutes</code> | float | <code>2.2</code> | {"min": 0.1, "max": 100} | 鱼篓更新的现实时间间隔（分钟）。 |
| <code>FurrowedLandBlockageChancePercent</code> | float | <code>0.05</code> | {"min": 0, "max": 100} | 每次更新时犁地发生堵塞的概率（%）。 |
| <code>FurrowedLandMinMoistureClose</code> | float | <code>0.85</code> | {"min": 0.75, "max": 1} | 邻近犁地的耕地最大湿度（%）。 |
| <code>FurrowedLandMinMoistureFar</code> | float | <code>0.6</code> | {"min": 0.5, "max": 1} | 远离犁地的耕地最大湿度（%）。 |
| <code>LimbTrotlineUpdateMinutes</code> | float | <code>2.4</code> | {"min": 0.1, "max": 100} | 枝线/延绳更新的现实时间间隔（分钟）。 |
| <code>RaftWaterSpeedModifier</code> | float | <code>0.1</code> | {"min": 0.01, "max": 1} | 木筏速度修正系数。调整需谨慎。 |
| <code>RaftFlotationModifier</code> | float | <code>0.025</code> | {"min": 0, "max": 1} | 木筏从水下浮出水面的速度（浮力修正）。调整需谨慎。 |
| <code>SnareMaxAnimalHeight</code> | float | <code>0.8</code> | {"min": 0.1, "max": 3} | 眼高低于此值的生物会受到套索的严重伤害（例如猪或更小的生物）。 |
| <code>SpawnMultiplierBioluminescentGlobe</code> | float | <code>1</code> | {"min": 0, "max": 5} | 发光生物的生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierBioluminescentJelly</code> | float | <code>1</code> | {"min": 0, "max": 5} | 发光生物的生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierBioluminescentOrangeJelly</code> | float | <code>1</code> | {"min": 0, "max": 5} | 发光生物的生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierBioluminescentWorm</code> | float | <code>1</code> | {"min": 0, "max": 5} | 发光生物的生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierCrabBairdi</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierCrabLand</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierLivingDead</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierSnakeBlackRat</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierSnakeChainViper</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierSnakeCoachWhip</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierSnakePitViper</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierWillowispGreen</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierWillowispWhite</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>SpawnMultiplierWillowispYellow</code> | float | <code>1</code> | {"min": 0, "max": 5} | 生成率将乘以该系数以调整默认生成频率。 |
| <code>TreeHollowsSpawnProbability</code> | float | <code>0.15</code> | {"min": 0, "max": 1} | 新区块中生成树洞的概率。 |
| <code>TreeHollowsUpdateMinutes</code> | float | <code>360</code> | {"min": 10, "max": 9999} | 树洞内容物补充的时间间隔（现实分钟）。 |
| <code>WeirTrapUpdateMinutes</code> | float | <code>5</code> | {"min": 0.1, "max": 100} | 鱼梁陷阱更新的现实时间间隔（分钟）。 |
| <code>DeadfallBaitStolenPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 诱饵被盗且陷阱未触发的概率（%）。 |
| <code>DeadfallMaxDamageSet</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 未放置诱饵的陷阱造成的最大伤害。 |
| <code>DeadfallMaxDamageBaited</code> | integer | <code>20</code> | {"min": 0, "max": 100} | 放置诱饵的陷阱造成的最大伤害。 |
| <code>DeadfallTrippedPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 陷阱触发但未造成伤害的概率（%）。 |
| <code>FallDamageMultiplierWoodSpikes</code> | integer | <code>25</code> | {"min": 0, "max": 100} | 木刺的伤害倍率（坠落速度也会影响）。 |
| <code>FallDamageMultiplierMetalSpikes</code> | integer | <code>80</code> | {"min": 0, "max": 100} | 钉床的伤害倍率（坠落速度也会影响）。 |
| <code>FishBasketCatchPercent</code> | integer | <code>5</code> | {"min": 0, "max": 100} | 未放置诱饵的鱼篓每次更新时的捕获概率（%）。 |
| <code>FishBasketBaitedCatchPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 放置诱饵的鱼篓每次更新时的捕获概率（%）。 |
| <code>FishBasketBaitStolenPercent</code> | integer | <code>5</code> | {"min": 0, "max": 100} | 鱼篓每次更新时诱饵被盗的概率（%）。 |
| <code>FishBasketEscapePercent</code> | integer | <code>15</code> | {"min": 0, "max": 100} | 鱼篓每次更新时鱼类逃脱的概率（%）。 |
| <code>FishBasketRotRemovedPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 鱼篓每次更新时腐坏物品被清除的概率（%）。 |
| <code>FishChanceOfEggsPercent</code> | integer | <code>20</code> | {"min": 20, "max": 20} | 处理鱼时获得鱼卵的概率（%）。其中50%为普通鱼卵，50%为排卵鱼卵。 |
| <code>FishChunkDepletionRate</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 每次捕获鱼后，区块内鱼类数量减少的百分比。反之，若鱼被放生或逃脱，区块将补充相同百分比。 |
| <code>FishChunkRepletionRate</code> | integer | <code>1</code> | {"min": 0, "max": 100} | 每隔一定时间（分钟），区块内鱼类补充的百分比。 |
| <code>FishChunkRepletionMinutes</code> | integer | <code>20</code> | {"min": 0, "max": 999} | 鱼类补充的间隔时间（现实分钟）。 |
| <code>FishEggsChunkRepletionRate</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 将排卵鱼卵投入水域后，区块鱼类补充的百分比。 |
| <code>FishChunkMaxDepletionPercent</code> | integer | <code>95</code> | {"min": 0, "max": 100} | 区块内鱼类最大消耗百分比。 |
| <code>FurrowedLandUpdateFrequency</code> | integer | <code>120</code> | {"min": 1, "max": 999} | 犁地更新周围湿度和堵塞概率的时间间隔（秒）。 |
| <code>LimbTrotlineCatchPercent</code> | integer | <code>1</code> | {"min": 0, "max": 100} | 未放置诱饵或假饵的枝线/延绳每次更新时的捕获概率（%）。 |
| <code>LimbTrotlineBaitedCatchPercent</code> | integer | <code>3</code> | {"min": 0, "max": 100} | 放置诱饵的枝线/延绳每次更新时的捕获概率（%）。 |
| <code>LimbTrotlineLuredCatchPercent</code> | integer | <code>3</code> | {"min": 0, "max": 100} | 放置假饵的枝线/延绳每次更新时的捕获概率（%）。 |
| <code>LimbTrotlineBaitedLuredCatchPercent</code> | integer | <code>6</code> | {"min": 0, "max": 100} | 同时放置诱饵和假饵的枝线/延绳每次更新时的捕获概率（%）。 |
| <code>LimbTrotlineBaitStolenPercent</code> | integer | <code>5</code> | {"min": 0, "max": 100} | 枝线/延绳每次更新时诱饵被盗的概率（%）。 |
| <code>LimbTrotlineRotRemovedPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 枝线/延绳每次更新时腐坏物品被清除的概率（%）。 |
| <code>MonkeyBridgeMaxLength</code> | integer | <code>120</code> | {"min": 10, "max": 999} | 默认：60格 |
| <code>SnareBaitStolenPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 套索诱饵被盗且未触发的概率（%）。 |
| <code>SnareMaxDamageSet</code> | integer | <code>12</code> | {"min": 0, "max": 100} | 未放置诱饵的套索造成的最大伤害。 |
| <code>SnareMaxDamageBaited</code> | integer | <code>24</code> | {"min": 0, "max": 100} | 放置诱饵的套索造成的最大伤害。 |
| <code>SnareTrippedPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 套索触发但未造成伤害的概率（%）。 |
| <code>TreeHollowsMaxItems</code> | integer | <code>8</code> | {"min": 0, "max": 8} | 树洞内可容纳的最大物品数量。 |
| <code>TreeHollowsMaxPerChunk</code> | integer | <code>1</code> | {"min": 0, "max": 10} | 新区块中树洞的最大生成数量。 |
| <code>WeirTrapCatchPercent</code> | integer | <code>2</code> | {"min": 0, "max": 100} | 鱼梁陷阱每次更新时的捕获概率（%）。 |
| <code>WeirTrapEscapePercent</code> | integer | <code>15</code> | {"min": 0, "max": 100} | 鱼梁陷阱每次更新时生物逃脱的概率（%）。 |
| <code>WeirTrapRotRemovedPercent</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 鱼梁陷阱每次更新时腐坏物品被清除的概率（%）。 |
| <code>WormFoundPercentRock</code> | integer | <code>1</code> | {"min": 0, "max": 100} | 右键拾取普通岩石时发现蚯蚓的概率（%）。 |
| <code>WormFoundPercentStickFlint</code> | integer | <code>10</code> | {"min": 0, "max": 100} | 右键拾取木棍或燧石时发现蚯蚓的概率（%）。 |
| <code>FurrowedLandEnabled</code> | boolean | <code>true</code> | — | 启用锄头创建犁地功能。若使用其他模组的锄头或不喜欢犁地，可关闭此选项。 |
| <code>RaftEnabled</code> | boolean | <code>true</code> | — | 禁用原始生存模组的木筏。 |
| <code>ShowModNameInHud</code> | boolean | <code>true</code> | — | 在HUD中显示本模组名称。 |
| <code>ShowModNameInGuis</code> | boolean | <code>false</code> | — | 在GUI弹窗中显示本模组名称（已弃用）。 |
| <code>TreeHollowsEnableDeveloperTools</code> | boolean | <code>false</code> | — | 启用以协助向树洞添加新物品。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/primitivesurvival/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/primitivesurvival/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

<details><summary>assets/primitivesurvival/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/primitivesurvival/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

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

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/hollow</code> | controlserver，游戏内玩家 | 放置带随机物品的树洞。 | <code>/hollow</code> |
| <code>.hollowTfEdit</code> | 客户端 | 编辑准星所指树洞中展示物的模型变换。 | <code>.hollowTfEdit</code> |

[配方与游戏内手册](/reference/recipes/primitivesurvival)

[返回模组清单](/mods/)
<!-- generated:end -->
