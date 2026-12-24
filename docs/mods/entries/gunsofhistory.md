<!-- generated:start -->
# 历史火器

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Guns of History |
| 模组 ID | <code>gunsofhistory</code> |
| 模组版本 | 1.1.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

查手册核对游戏内武器、配件和弹药类别。操作时看当前步骤图标，检查主副手和物品耐久。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [gunsofhistory.json](/reference/configs/ac36f3cc9444) | 服务端 | 用相同枪械与弹药比较调整前后的磨损。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/gunsofhistory/config/loadingsteps/firelance.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/firelance.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].sound</code> | 播放的声音资源。 |

</details>

<details><summary>assets/gunsofhistory/config/loadingsteps/locks.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/locks.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].group</code> | 界面中归属的步骤组。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].itemAnimation</code> | 显示供给物品时使用的动画名称。 |
| <code>[].requiresParts</code> | 执行步骤前必须具备的部件。 |
| <code>[].sound</code> | 播放的声音资源。 |
| <code>[].supply.consumed</code> | 执行步骤时是否消耗供给物品。 |
| <code>[].supply.kind</code> | 该步骤要求的供给类别。 |
| <code>[].supply.tag</code> | 匹配供给物品的标签。 |
| <code>[].supply.wear</code> | 执行步骤时对供给工具造成的损耗。 |

</details>

<details><summary>assets/gunsofhistory/config/loadingsteps/matchlock.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/matchlock.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].group</code> | 界面中归属的步骤组。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].itemAnimation</code> | 显示供给物品时使用的动画名称。 |
| <code>[].requiresParts</code> | 执行步骤前必须具备的部件。 |
| <code>[].sound</code> | 播放的声音资源。 |
| <code>[].supply.kind</code> | 该步骤要求的供给类别。 |
| <code>[].supply.tag</code> | 匹配供给物品的标签。 |

</details>

<details><summary>assets/gunsofhistory/config/loadingsteps/muzzleloading.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/muzzleloading.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].group</code> | 界面中归属的步骤组。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].itemAnimation</code> | 显示供给物品时使用的动画名称。 |
| <code>[].optional</code> | 该步骤是否可以跳过。 |
| <code>[].requiresParts</code> | 执行步骤前必须具备的部件。 |
| <code>[].sound</code> | 播放的声音资源。 |
| <code>[].supply.kind</code> | 该步骤要求的供给类别。 |
| <code>[].supply.matchCaliber</code> | 供给弹药需要匹配武器口径。 |
| <code>[].supply.tag</code> | 匹配供给物品的标签。 |
| <code>[].timingWindow.length</code> | 动作时间窗口的长度。 |
| <code>[].timingWindow.start</code> | 动作时间窗口的起点。 |

</details>

<details><summary>assets/gunsofhistory/config/loadingsteps/rounds.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/rounds.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].covers</code> | 该步骤处理或覆盖的对象列表。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].group</code> | 界面中归属的步骤组。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].requiresParts</code> | 执行步骤前必须具备的部件。 |
| <code>[].sound</code> | 播放的声音资源。 |
| <code>[].supply.kind</code> | 该步骤要求的供给类别。 |
| <code>[].supply.matchCaliber</code> | 供给弹药需要匹配武器口径。 |
| <code>[].supply.tag</code> | 匹配供给物品的标签。 |

</details>

<details><summary>assets/gunsofhistory/config/loadingsteps/stickram.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/loadingsteps/stickram.json</code> | 定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].action</code> | 该步骤执行的动作类型。 |
| <code>[].animation</code> | 动作期间播放的动画名称。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].duration</code> | 该动作步骤持续的时间。 |
| <code>[].group</code> | 界面中归属的步骤组。 |
| <code>[].icon</code> | 界面中显示的图标资源。 |
| <code>[].requiresParts</code> | 执行步骤前必须具备的部件。 |
| <code>[].sound</code> | 播放的声音资源。 |
| <code>[].supply.consumed</code> | 执行步骤时是否消耗供给物品。 |
| <code>[].supply.kind</code> | 该步骤要求的供给类别。 |
| <code>[].supply.offhandOnly</code> | 该供给物品必须放在副手。 |
| <code>[].supply.tag</code> | 匹配供给物品的标签。 |
| <code>[].timingWindow.length</code> | 动作时间窗口的长度。 |
| <code>[].timingWindow.start</code> | 动作时间窗口的起点。 |

</details>

<details><summary>assets/gunsofhistory/config/metals.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/metals.json</code> | 按金属类型定义相关枪械材料参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>bismuth.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>bismuth.durability</code> | 该金属材料的耐久度参数。 |
| <code>bismuth.weight</code> | 同条件下被选中的相对权重。 |
| <code>bismuthbronze.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>bismuthbronze.durability</code> | 该金属材料的耐久度参数。 |
| <code>bismuthbronze.weight</code> | 同条件下被选中的相对权重。 |
| <code>blackbronze.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>blackbronze.durability</code> | 该金属材料的耐久度参数。 |
| <code>blackbronze.weight</code> | 同条件下被选中的相对权重。 |
| <code>brass.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>brass.durability</code> | 该金属材料的耐久度参数。 |
| <code>brass.weight</code> | 同条件下被选中的相对权重。 |
| <code>copper.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>copper.durability</code> | 该金属材料的耐久度参数。 |
| <code>copper.weight</code> | 同条件下被选中的相对权重。 |
| <code>electrum.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>electrum.durability</code> | 该金属材料的耐久度参数。 |
| <code>electrum.weight</code> | 同条件下被选中的相对权重。 |
| <code>gold.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>gold.durability</code> | 该金属材料的耐久度参数。 |
| <code>gold.weight</code> | 同条件下被选中的相对权重。 |
| <code>iron.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>iron.durability</code> | 该金属材料的耐久度参数。 |
| <code>iron.weight</code> | 同条件下被选中的相对权重。 |
| <code>lead.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>lead.durability</code> | 该金属材料的耐久度参数。 |
| <code>lead.weight</code> | 同条件下被选中的相对权重。 |
| <code>meteoriciron.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>meteoriciron.durability</code> | 该金属材料的耐久度参数。 |
| <code>meteoriciron.weight</code> | 同条件下被选中的相对权重。 |
| <code>molybdochalkos.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>molybdochalkos.durability</code> | 该金属材料的耐久度参数。 |
| <code>molybdochalkos.weight</code> | 同条件下被选中的相对权重。 |
| <code>nickel.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>nickel.durability</code> | 该金属材料的耐久度参数。 |
| <code>nickel.weight</code> | 同条件下被选中的相对权重。 |
| <code>silver.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>silver.durability</code> | 该金属材料的耐久度参数。 |
| <code>silver.weight</code> | 同条件下被选中的相对权重。 |
| <code>steel.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>steel.durability</code> | 该金属材料的耐久度参数。 |
| <code>steel.weight</code> | 同条件下被选中的相对权重。 |
| <code>tin.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>tin.durability</code> | 该金属材料的耐久度参数。 |
| <code>tin.weight</code> | 同条件下被选中的相对权重。 |
| <code>tinbronze.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>tinbronze.durability</code> | 该金属材料的耐久度参数。 |
| <code>tinbronze.weight</code> | 同条件下被选中的相对权重。 |
| <code>zinc.deformation</code> | 决定该金属在相关工艺中的变形特性。 |
| <code>zinc.durability</code> | 该金属材料的耐久度参数。 |
| <code>zinc.weight</code> | 同条件下被选中的相对权重。 |

</details>

<details><summary>assets/gunsofhistory/config/woods.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/gunsofhistory/config/woods.json</code> | 按木材类型定义枪械系统使用的数值倍率。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>木材代码</code> | 按木材代码映射枪械系统使用的对应参数倍率。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/gunsofhistory)

[返回模组清单](/mods/)
<!-- generated:end -->
