<!-- generated:start -->
# 工具锻造

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Toolsmith |
| 模组 ID | <code>toolsmith</code> |
| 模组版本 | 1.2.20 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

制作工具头、柄及绑扎部件，在工作台组装。使用中同时关注锋利度与耐久，损坏或磨钝后检查可修磨和可替换的部件。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [Toolsmith.json](/reference/configs/1f3e91ff9462) | 服务端 | EnableGridRecipesForToolCrafting 控制工具网格配方，SharpnessMult 调整锋利度倍率。用同一种工具查看配方与加工结果。 |
| [ToolsmithClient.json](/reference/configs/8127b665e0e9) | 客户端 | 调 ShouldRenderWorkbenchSlotMarkers 后打开工作台查看槽位标记。 |
| [ToolsmithPartsStats.json](/reference/configs/54191480cc3a) | 服务端 | 先检查 EnableEdits，再按柄、握把、处理与绑扎材料修改对应数据。组装两件仅部件不同的工具，对比属性。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/toolsmith/config/toolsmith/parts/bindings/bindings-ancienttools.json 等 5 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-ancienttools.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-primitivesurvival.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-stringsense.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-tailorsdelight.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-wool.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].bindingShapePath</code> | 绑扎件使用的模型路径。 |
| <code>[].bindingStatTag</code> | 指定绑扎件引用的属性组。 |
| <code>[].bindingTextureOverride</code> | 覆盖绑扎件默认纹理。 |
| <code>[].id</code> | 供其他条目引用的标识。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/parts/bindings/bindings-butchery.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-butchery.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/bindings/bindings-vanilla.json</code> | 登记可用的绑扎件，用 id 和属性标签关联部件、模型、纹理及属性组。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].bindingShapePath</code> | 绑扎件使用的模型路径。 |
| <code>[].bindingStatTag</code> | 指定绑扎件引用的属性组。 |
| <code>[].bindingTextureOverride</code> | 覆盖绑扎件默认纹理。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].isLiquid</code> | 这种处理材料是否按液体计量。 |
| <code>[].litersUsed</code> | 每次处理消耗的液体升数。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/parts/grips/grips-ancienttools.json 等 4 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/parts/grips/grips-ancienttools.json</code> | 登记可用的握把，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/grips/grips-tailorsdelight.json</code> | 登记可用的握把，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/grips/grips-vanilla.json</code> | 登记可用的握把，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/grips/grips-wool.json</code> | 登记可用的握把，用 id 和属性标签关联部件、模型、纹理及属性组。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].gripShapePath</code> | 握把使用的模型路径。 |
| <code>[].gripStatTag</code> | 指定握把引用的属性组。 |
| <code>[].gripTextureOverride</code> | 覆盖握把默认纹理。 |
| <code>[].id</code> | 供其他条目引用的标识。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/parts/handles/handles-vanilla.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/parts/handles/handles-vanilla.json</code> | 登记可用的工具柄，用 id 和属性标签关联部件、模型、纹理及属性组。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].canBeTreated</code> | 这个柄能否进行处理。 |
| <code>[].canHaveGrip</code> | 这个柄能否加装握把。 |
| <code>[].dryingTimeMult</code> | 处理后干燥用时的倍率。 |
| <code>[].handleShapePath</code> | 柄的模型资源路径。 |
| <code>[].handleStatTag</code> | 指定此柄使用哪一组柄部属性。 |
| <code>[].id</code> | 供其他条目引用的标识。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/parts/treatments/treatments-expandedfoods.json 等 3 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/parts/treatments/treatments-expandedfoods.json</code> | 登记可用的处理材料，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/treatments/treatments-oilsandmore.json</code> | 登记可用的处理材料，用 id 和属性标签关联部件、模型、纹理及属性组。 |
| <code>assets/toolsmith/config/toolsmith/parts/treatments/treatments-vanilla.json</code> | 登记可用的处理材料，用 id 和属性标签关联部件、模型、纹理及属性组。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].dryingHours</code> | 处理完成后干燥所需的小时。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].isLiquid</code> | 这种处理材料是否按液体计量。 |
| <code>[].litersUsed</code> | 每次处理消耗的液体升数。 |
| <code>[].treatmentStatTag</code> | 指定处理材料使用的属性组。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-ageofgrowing.json 等 35 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-ageofgrowing.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-ancienttools.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-base.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-chiseltools.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-expandedfoods.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-spyglass.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/bluntheadedtools/bluntheadedtools-stonequarry.json</code> | 匹配钝头工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-admintools.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-armory.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-base.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-molds.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-saws.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/partblacklist/partblacklist-tailorsdelight.json</code> | 匹配排除的部件的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-ancienttools.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-artofgrowing.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-base.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-canjewelry.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-chiseltools.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-expandedfoods.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/singleparttools/singleparttools-spyglass.json</code> | 匹配单部件工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-ageofgrowing.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-ancienttools.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-base.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-butchery.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-chiselpick.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-huntingknife.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-indappledgroves.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-paxel.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-stonequarry.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/tinkerabletools/tinkerabletools-tailorsdelight.json</code> | 匹配可组装工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/toolheads/toolheads-base.json</code> | 匹配工具头的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/toolheads/toolheads-butchery.json</code> | 匹配工具头的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/toolheads/toolheads-stonequarry.json</code> | 匹配工具头的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/toolheads/toolheads-tailorsdelight.json</code> | 匹配工具头的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |
| <code>assets/toolsmith/config/toolsmith/regex/woodinbindingshapes/woodinbindingshapes-vanilla.json</code> | 匹配绑扎模型带木料的工具的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[]</code> | 每项是一条物品代码匹配式，决定哪些工具归入本文件所指的类别。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/stats/bindings/bindings-vanilla.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/stats/bindings/bindings-vanilla.json</code> | 定义绑扎件的属性组。id 供部件引用，耐久、速度或材料字段参与组装结算。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].baseHPfactor</code> | 部件基础耐久倍率。 |
| <code>[].handleHPBonus</code> | 施加给工具柄的耐久加成。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].isMetal</code> | 是否将这种部件材料视为金属。 |
| <code>[].langTag</code> | 界面显示名称对应的翻译键。 |
| <code>[].metalType</code> | 用于金属性质匹配的金属类别。 |
| <code>[].recoveryPercent</code> | 拆卸或回收时的可回收百分比。 |
| <code>[].selfHPBonus</code> | 增加部件自身的耐久。 |
| <code>[].texturePath</code> | 用于显示该部件的纹理资源路径。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/stats/grips/grips-vanilla.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/stats/grips/grips-vanilla.json</code> | 定义握把的属性组。id 供部件引用，耐久、速度或材料字段参与组装结算。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].chanceToDamage</code> | 使用时触发部件损伤的机会。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].langTag</code> | 界面显示名称对应的翻译键。 |
| <code>[].speedBonus</code> | 部件给工具操作速度的加成。 |
| <code>[].texturePath</code> | 用于显示该部件的纹理资源路径。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/stats/handles/handles-vanilla.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/stats/handles/handles-vanilla.json</code> | 定义工具柄的属性组。id 供部件引用，耐久、速度或材料字段参与组装结算。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].baseHPfactor</code> | 部件基础耐久倍率。 |
| <code>[].bindingHPBonus</code> | 对绑扎件耐久的加成。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].selfHPBonus</code> | 增加部件自身的耐久。 |
| <code>[].speedBonus</code> | 部件给工具操作速度的加成。 |

</details>

<details><summary>assets/toolsmith/config/toolsmith/stats/treatments/treatments-vanilla.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/toolsmith/config/toolsmith/stats/treatments/treatments-vanilla.json</code> | 定义处理材料的属性组。id 供部件引用，耐久、速度或材料字段参与组装结算。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].handleHPbonus</code> | 施加给工具柄的耐久加成。 |
| <code>[].id</code> | 供其他条目引用的标识。 |
| <code>[].langTag</code> | 界面显示名称对应的翻译键。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/setMultiPartRenderingRotation &lt;部件&gt; &lt;X&gt; &lt;Y&gt; &lt;Z&gt;</code> | controlserver，游戏内玩家 | 手持有组合模型的工具，填写模型内的部件键，再依次输入 X、Y、Z 三轴的旋转值。 | <code>/setMultiPartRenderingRotation head 10 100 10</code><br>别名 <code>/smprr head 10 100 10</code> |
| <code>/setMultiPartRenderingOffset &lt;部件&gt; &lt;X&gt; &lt;Y&gt; &lt;Z&gt;</code> | controlserver，游戏内玩家 | 手持有组合模型的工具，填写模型内的部件键，再依次输入 X、Y、Z 三轴的偏移量。 | <code>/setMultiPartRenderingOffset head 10 100 10</code><br>别名 <code>/smpro head 10 100 10</code> |
| <code>/changeToolsmithAttribute &lt;目标部件&gt; &lt;当前或最大项&gt; &lt;整数&gt;</code> | controlserver，游戏内玩家 | 主手持可调工具或部件，填写目标部件、current（当前）或 max（上限）及整数。组装工具的 head 只能改当前耐久。 | <code>/changeToolsmithAttribute head current 50</code><br>别名 <code>/cta head current 50</code> |
| <code>/printAttributesToLog</code> | controlserver，游戏内玩家 | 将手持物属性写入日志，别名 /pa。 | <code>/printAttributesToLog</code><br>别名 <code>/pa</code> |

[配方与游戏内手册](/reference/recipes/toolsmith)

[返回模组清单](/mods/)
<!-- generated:end -->
