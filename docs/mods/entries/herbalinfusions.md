<!-- generated:start -->
# 草药浸饮

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Herbal Infusions |
| 模组 ID | <code>herbalinfusions</code> |
| 模组版本 | 1.48.2 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

用手册查茶叶和茶具，喝茶后悬停睡压查看提神时间。草药原料、陈酿与聚饮效果可在右上角查看。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [herbalinfusions.json](/reference/configs/9dc3c1ed2177) | 服务端 | 依次饮用不同原料的饮品，悬停状态图标核对时长与替换顺序。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/herbalinfusions/config/hod.additemhydration.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/herbalinfusions/config/hod.additemhydration.json</code> | 为草药饮品和酊剂指定摄入后的水分补充量。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Patches[].Code</code> | 用于匹配的物品或方块代码。 |
| <code>Patches[].hydration</code> | 该条目提供的水分补充量。 |
| <code>Priority</code> | 多个匹配补丁之间的应用优先级。 |

</details>

<details><summary>assets/herbalinfusions/config/infusions.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/herbalinfusions/config/infusions.json</code> | 定义草药效果、发酵、调配、陈化及制作参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>aging</code> | 饮品陈化周期及成熟强度参数。 |
| <code>aging.hours</code> | 包内值为 168。 |
| <code>aging.hoursPerLitre</code> | 包内值为 4。 |
| <code>aging.wellAgedHours</code> | 包内值为 552。 |
| <code>aging.wellAgedMultiplier</code> | 包内值为 1.5。 |
| <code>bitter</code> | 苦味原料的类型、用量和饮品适用范围。 |
| <code>bitter.also</code> | 包内值为 ["herbalinfusions:sprig-westerngorse"]。 |
| <code>bitter.drinks</code> | 包内值为 ["herbalaleportion", "herbalmeadportion", "teawineportion", "birchwineportion", "maplewineportion"]。 |
| <code>bitter.duration</code> | 包内值为 1.25。 |
| <code>bitter.hours</code> | 包内值为 18。 |
| <code>bitter.item</code> | 包内值为 "game:flower-westerngorse-*"。 |
| <code>bitter.keeps</code> | 包内值为 3。 |
| <code>bitter.perLitre</code> | 包内值为 1。 |
| <code>blend</code> | 调配时按液量计算的数值参数。 |
| <code>blend.hours</code> | 包内值为 18。 |
| <code>blend.perLitre</code> | 包内值为 1。 |
| <code>blend.strength</code> | 包内值为 0.7。 |
| <code>buffs</code> | 草药加成定义，包括效果目标、数值和适用的饮品或物品。每个子项对应一种草药效果。 |
| <code>buffs.catmint.items</code> | 包内值为 ["game:flower-catmint-*", "herbalinfusions:sprig-catmint"]。 |
| <code>buffs.catmint.stat</code> | 包内值为 "walkspeed"。 |
| <code>buffs.catmint.value</code> | 包内值为 0.05。 |
| <code>buffs.cornflower.items</code> | 包内值为 ["game:flower-cornflower-*", "herbalinfusions:sprig-cornflower"]。 |
| <code>buffs.cornflower.stat</code> | 包内值为 "rangedWeaponsAcc"。 |
| <code>buffs.cornflower.value</code> | 包内值为 0.08。 |
| <code>buffs.cowparsley.items</code> | 包内值为 ["game:flower-cowparsley-*", "herbalinfusions:sprig-cowparsley"]。 |
| <code>buffs.cowparsley.stat</code> | 包内值为 "forageDropRate"。 |
| <code>buffs.cowparsley.value</code> | 包内值为 0.1。 |
| <code>buffs.edelweiss.flat</code> | 包内值为 true。 |
| <code>buffs.edelweiss.items</code> | 包内值为 ["game:flower-edelweiss-*", "herbalinfusions:sprig-edelweiss"]。 |
| <code>buffs.edelweiss.stat</code> | 包内值为 "maxhealth"。 |
| <code>buffs.edelweiss.value</code> | 包内值为 2。 |
| <code>buffs.fennel.items</code> | 包内值为 ["game:vegetable-fennel"]。 |
| <code>buffs.fennel.stat</code> | 包内值为 "wildCropDropRate"。 |
| <code>buffs.fennel.value</code> | 包内值为 0.1。 |
| <code>buffs.goldenpoppy.items</code> | 包内值为 ["game:flower-goldenpoppy-*", "herbalinfusions:sprig-goldenpoppy"]。 |
| <code>buffs.goldenpoppy.stat</code> | 包内值为 "miningSpeedMul"。 |
| <code>buffs.goldenpoppy.value</code> | 包内值为 0.06。 |
| <code>buffs.heather.items</code> | 包内值为 ["game:flower-heather-*", "herbalinfusions:sprig-heather"]。 |
| <code>buffs.heather.stat</code> | 包内值为 "animalSeekingRange"。 |
| <code>buffs.heather.value</code> | 包内值为 -0.1。 |
| <code>buffs.horsetail.items</code> | 包内值为 ["game:flower-horsetail-*", "herbalinfusions:sprig-horsetail"]。 |
| <code>buffs.horsetail.stat</code> | 包内值为 "healingeffectivness"。 |
| <code>buffs.horsetail.value</code> | 包内值为 0.1。 |
| <code>buffs.licorice.items</code> | 包内值为 ["game:spice-licorice-*"]。 |
| <code>buffs.licorice.stat</code> | 包内值为 "oreDropRate"。 |
| <code>buffs.licorice.value</code> | 包内值为 0.05。 |
| <code>buffs.mugwort.items</code> | 包内值为 ["game:flower-mugwort-*", "herbalinfusions:sprig-mugwort"]。 |
| <code>buffs.mugwort.stat</code> | 包内值为 "rangedWeaponsDamage"。 |
| <code>buffs.mugwort.value</code> | 包内值为 0.05。 |
| <code>buffs.mushroom.items</code> | 包内值为 ["game:mushroom-fieldmushroom-*"]。 |
| <code>buffs.mushroom.stat</code> | 包内值为 "vesselContentsDropRate"。 |
| <code>buffs.mushroom.value</code> | 包内值为 0.1。 |
| <code>buffs.resin.items</code> | 包内值为 ["game:resin"]。 |
| <code>buffs.resin.stat</code> | 包内值为 "armorDurabilityLoss"。 |
| <code>buffs.resin.value</code> | 包内值为 -0.1。 |
| <code>buffs.wilddaisy.items</code> | 包内值为 ["game:flower-wilddaisy-*", "herbalinfusions:sprig-wilddaisy"]。 |
| <code>buffs.wilddaisy.stat</code> | 包内值为 "hungerrate"。 |
| <code>buffs.wilddaisy.value</code> | 包内值为 -0.08。 |
| <code>cake</code> | 草药饼制作与陈化参数，包括压制时间、材料用量和强度。 |
| <code>cake.agedHours</code> | 包内值为 720。 |
| <code>cake.driedStrength</code> | 包内值为 1.1。 |
| <code>cake.dryHours</code> | 包内值为 72。 |
| <code>cake.duration</code> | 包内值为 [1, 1.15, 1.3, 1.5]。 |
| <code>cake.heirloomHours</code> | 包内值为 4320。 |
| <code>cake.leafPerCake</code> | 包内值为 8。 |
| <code>cake.litresPerPiece</code> | 包内值为 2。 |
| <code>cake.oldHours</code> | 包内值为 2160。 |
| <code>cake.pressHours</code> | 包内值为 24。 |
| <code>cake.strength</code> | 包内值为 [1, 1.3, 1.6, 2]。 |
| <code>cellar</code> | 地窖陈化时间、强度和外部环境速率参数。 |
| <code>cellar.barrelSpeed</code> | 包内值为 1.5。 |
| <code>cellar.cellaredHours</code> | 包内值为 240。 |
| <code>cellar.cellaredStrength</code> | 包内值为 1.15。 |
| <code>cellar.outsideRate</code> | 包内值为 0.25。 |
| <code>cellar.topUpShare</code> | 包内值为 0.33。 |
| <code>cellar.vintageHours</code> | 包内值为 720。 |
| <code>cellar.vintageStrength</code> | 包内值为 1.3。 |
| <code>cloth</code> | 过滤布回收数量范围。 |
| <code>cloth.recoverMax</code> | 包内值为 0.65。 |
| <code>cloth.recoverMin</code> | 包内值为 0.25。 |
| <code>drunk</code> | 醉酒效果阈值参数。 |
| <code>drunk.strength</code> | 包内值为 0.5。 |
| <code>drunk.threshold</code> | 包内值为 0.8。 |
| <code>fermenting</code> | 发酵阶段的温度阈值、速率与培养物持续时间参数。 |
| <code>fermenting.coolBelow</code> | 包内值为 16。 |
| <code>fermenting.cultureKeepsHours</code> | 包内值为 240。 |
| <code>fermenting.hotRate</code> | 包内值为 2。 |
| <code>fermenting.stallBelow</code> | 包内值为 2。 |
| <code>fermenting.warmBelow</code> | 包内值为 26。 |
| <code>fermenting.warmRate</code> | 包内值为 1.5。 |
| <code>fermenting.wildRate</code> | 包内值为 0.5。 |
| <code>filter</code> | 过滤流程的处理速率、容量和布料耐用参数。 |
| <code>filter.clothDuration</code> | 包内值为 1.25。 |
| <code>filter.litresPerFilter</code> | 包内值为 20。 |
| <code>filter.litresPerHour</code> | 包内值为 5。 |
| <code>foodPrefs</code> | 草药效果的食物偏好分组及数值缩放参数。 |
| <code>foodPrefs.buffScale</code> | 包内值为 1。 |
| <code>foodPrefs.groupByHerb</code> | 包内值为 true。 |
| <code>found</code> | 容器生成概率参数。 |
| <code>found.vesselChance</code> | 包内值为 0.04。 |
| <code>herbBox</code> | 草药盒容量、日照需求及温室效果参数。 |
| <code>herbBox.greenhouseBonus</code> | 包内值为 5。 |
| <code>herbBox.hours</code> | 包内值为 72。 |
| <code>herbBox.maxSprigs</code> | 包内值为 7。 |
| <code>herbBox.minSunlight</code> | 包内值为 12。 |
| <code>herbBox.minTemperature</code> | 包内值为 5。 |
| <code>herbBox.sprigs</code> | 包内值为 1。 |
| <code>honey</code> | 蜂蜜作为原料时的物品类型、用量和液量参数。 |
| <code>honey.also</code> | 包内值为 ["herbalinfusions:treesugar-*"]。 |
| <code>honey.duration</code> | 包内值为 1.5。 |
| <code>honey.hours</code> | 包内值为 18。 |
| <code>honey.item</code> | 包内值为 "game:honeycomb"。 |
| <code>honey.litres</code> | 包内值为 5。 |
| <code>honey.perLitre</code> | 包内值为 1。 |
| <code>hot</code> | 热饮品质与温度参数。 |
| <code>hot.minTemperature</code> | 包内值为 45。 |
| <code>hot.quality</code> | 包内值为 "mulled"。 |
| <code>hot.teapotTemperature</code> | 包内值为 95。 |
| <code>hot.warmPerLitre</code> | 包内值为 3。 |
| <code>leftovers</code> | 剩余原料对应的液量换算参数。 |
| <code>leftovers.enabled</code> | 包内值为 true。 |
| <code>leftovers.perLitre</code> | 包内值为 0.5。 |
| <code>mixing</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.ciderKinds.amaranth</code> | 包内值为 "ale"。 |
| <code>mixing.ciderKinds.apple</code> | 包内值为 "applecider"。 |
| <code>mixing.ciderKinds.breadfruit</code> | 包内值为 "ale"。 |
| <code>mixing.ciderKinds.cassava</code> | 包内值为 "ale"。 |
| <code>mixing.ciderKinds.cherry</code> | 包内值为 "fruitcider"。 |
| <code>mixing.ciderKinds.lychee</code> | 包内值为 "fruitcider"。 |
| <code>mixing.ciderKinds.mango</code> | 包内值为 "fruitcider"。 |
| <code>mixing.ciderKinds.mead</code> | 包内值为 "mead"。 |
| <code>mixing.ciderKinds.orange</code> | 包内值为 "fruitcider"。 |
| <code>mixing.ciderKinds.peach</code> | 包内值为 "fruitcider"。 |
| <code>mixing.ciderKinds.pear</code> | 包内值为 "perry"。 |
| <code>mixing.ciderKinds.rice</code> | 包内值为 "sake"。 |
| <code>mixing.ciderKinds.rye</code> | 包内值为 "ale"。 |
| <code>mixing.ciderKinds.spelt</code> | 包内值为 "ale"。 |
| <code>mixing.drinks</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[]</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].code</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].herb</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].parts</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].parts[]</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].parts[].kinds</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.drinks[].parts[].min</code> | 混合饮品的组成数量、强度规则和原料类别定义。 |
| <code>mixing.exponent</code> | 包内值为 0.5。 |
| <code>mixing.maxParts</code> | 包内值为 3。 |
| <code>mixing.namedStrength</code> | 包内值为 1.1。 |
| <code>mixing.spiritKinds.amaranth</code> | 包内值为 "whiskey"。 |
| <code>mixing.spiritKinds.breadfruit</code> | 包内值为 "vodka"。 |
| <code>mixing.spiritKinds.cassava</code> | 包内值为 "vodka"。 |
| <code>mixing.spiritKinds.mead</code> | 包内值为 "meadspirit"。 |
| <code>mixing.spiritKinds.rice</code> | 包内值为 "whiskey"。 |
| <code>mixing.spiritKinds.rye</code> | 包内值为 "whiskey"。 |
| <code>mixing.spiritKinds.spelt</code> | 包内值为 "whiskey"。 |
| <code>poultice</code> | 药膏的作用强度和持续时间（小时）。 |
| <code>poultice.hours</code> | 包内值为 1。 |
| <code>poultice.strength</code> | 包内值为 1。 |
| <code>qualities</code> | 不同品质饮品的效果强度和持续时间调整。 |
| <code>qualities.fine.duration</code> | 包内值为 1.5。 |
| <code>qualities.fine.strength</code> | 包内值为 1.5。 |
| <code>qualities.mulled.duration</code> | 包内值为 0.5。 |
| <code>qualities.mulled.strength</code> | 包内值为 1。 |
| <code>qualities.plain.duration</code> | 包内值为 1。 |
| <code>qualities.plain.strength</code> | 包内值为 1。 |
| <code>qualities.pure.duration</code> | 包内值为 1。 |
| <code>qualities.pure.strength</code> | 包内值为 1。 |
| <code>qualities.rough.duration</code> | 包内值为 0.75。 |
| <code>qualities.rough.strength</code> | 包内值为 0.6。 |
| <code>round</code> | 调配批次的属性、范围及处理时间参数。 |
| <code>round.hours</code> | 包内值为 2。 |
| <code>round.kegRange</code> | 包内值为 6。 |
| <code>round.playerRange</code> | 包内值为 8。 |
| <code>round.stat</code> | 包内值为 "hungerrate"。 |
| <code>round.value</code> | 包内值为 -0.05。 |
| <code>round.windowHours</code> | 包内值为 1。 |
| <code>skills</code> | 不同草药制作操作对应的技能经验参数。 |
| <code>skills.ageBatch</code> | 包内值为 1.5。 |
| <code>skills.blendPerLitre</code> | 包内值为 0.05。 |
| <code>skills.cellarPerLitre</code> | 包内值为 0.5。 |
| <code>skills.distilPerLitre</code> | 包内值为 0.5。 |
| <code>skills.enabled</code> | 包内值为 true。 |
| <code>skills.fermentBatch</code> | 包内值为 3。 |
| <code>skills.filterPerLitre</code> | 包内值为 0.05。 |
| <code>skills.fullBatchLitres</code> | 包内值为 10。 |
| <code>skills.mullPerLitre</code> | 包内值为 0.1。 |
| <code>skills.roundEach</code> | 包内值为 0.5。 |
| <code>skills.sprigMinPerFarmingLevel</code> | 包内值为 0.25。 |
| <code>skills.steepPerLitre</code> | 包内值为 0.05。 |
| <code>skills.tinctureEach</code> | 包内值为 0.25。 |
| <code>skills.trimEach</code> | 包内值为 0.25。 |
| <code>spoil</code> | 饮品变质时间、强度及瓶塞相关参数。 |
| <code>spoil.corkedChance</code> | 包内值为 0.08。 |
| <code>spoil.enabled</code> | 包内值为 true。 |
| <code>spoil.foulAfter</code> | 包内值为 3。 |
| <code>spoil.pourBackHours</code> | 包内值为 24。 |
| <code>spoil.scrubItem</code> | 包内值为 "game:drygrass"。 |
| <code>spoil.staleHours</code> | 包内值为 120。 |
| <code>spoil.staleStrength</code> | 包内值为 0.75。 |
| <code>still</code> | 蒸馏时间、产出比例和设备档位参数。 |
| <code>still.brewYield</code> | 包内值为 0.15。 |
| <code>still.heads</code> | 包内值为 0.15。 |
| <code>still.hoursPerLitre</code> | 包内值为 0.2。 |
| <code>still.redistilYield</code> | 包内值为 0.5。 |
| <code>still.tails</code> | 包内值为 0.25。 |
| <code>still.tierSpeed.bronze</code> | 包内值为 1.25。 |
| <code>still.tierSpeed.iron</code> | 包内值为 1.5。 |
| <code>still.yield</code> | 包内值为 0.2。 |
| <code>tiers</code> | 不同饮品等级的陈化时间参数。 |
| <code>tiers.birchwineportion.hoursPerLitre</code> | 包内值为 5。 |
| <code>tiers.birchwineportion.strength</code> | 包内值为 0.8。 |
| <code>tiers.essenceportion.hoursPerLitre</code> | 包内值为 8。 |
| <code>tiers.essenceportion.strength</code> | 包内值为 2。 |
| <code>tiers.herbalaleportion.hoursPerLitre</code> | 包内值为 4。 |
| <code>tiers.herbalaleportion.strength</code> | 包内值为 0.5。 |
| <code>tiers.herbalmeadportion.hoursPerLitre</code> | 包内值为 5。 |
| <code>tiers.herbalmeadportion.strength</code> | 包内值为 0.8。 |
| <code>tiers.infusedciderportion.hoursPerLitre</code> | 包内值为 4。 |
| <code>tiers.infusedciderportion.strength</code> | 包内值为 0.6。 |
| <code>tiers.infusedpotentciderportion.hoursPerLitre</code> | 包内值为 6。 |
| <code>tiers.infusedpotentciderportion.strength</code> | 包内值为 0.9。 |
| <code>tiers.infusedpotentspiritportion.hoursPerLitre</code> | 包内值为 9。 |
| <code>tiers.infusedpotentspiritportion.strength</code> | 包内值为 1.4。 |
| <code>tiers.infusedspiritportion.hoursPerLitre</code> | 包内值为 6。 |
| <code>tiers.infusedspiritportion.strength</code> | 包内值为 1。 |
| <code>tiers.infusedstrongciderportion.hoursPerLitre</code> | 包内值为 5。 |
| <code>tiers.infusedstrongciderportion.strength</code> | 包内值为 0.75。 |
| <code>tiers.infusedstrongspiritportion.hoursPerLitre</code> | 包内值为 7.5。 |
| <code>tiers.infusedstrongspiritportion.strength</code> | 包内值为 1.2。 |
| <code>tiers.maplewineportion.hoursPerLitre</code> | 包内值为 5。 |
| <code>tiers.maplewineportion.strength</code> | 包内值为 0.8。 |
| <code>tiers.teaportion.hoursPerLitre</code> | 包内值为 2。 |
| <code>tiers.teaportion.strength</code> | 包内值为 0.35。 |
| <code>tiers.teawineportion.hoursPerLitre</code> | 包内值为 4。 |
| <code>tiers.teawineportion.strength</code> | 包内值为 0.55。 |
| <code>tincture</code> | 草药酊剂的配方容量参数。 |
| <code>tincture.hours</code> | 包内值为 1。 |
| <code>tincture.litres</code> | 包内值为 0.1。 |
| <code>tincture.strength</code> | 包内值为 3。 |
| <code>woods</code> | 不同木材对陈化参数的倍率修正。 |
| <code>woods.acacia.stat</code> | 包内值为 "forageDropRate"。 |
| <code>woods.acacia.value</code> | 包内值为 0.03。 |
| <code>woods.baldcypress.stat</code> | 包内值为 "animalSeekingRange"。 |
| <code>woods.baldcypress.value</code> | 包内值为 -0.04。 |
| <code>woods.birch.stat</code> | 包内值为 "walkspeed"。 |
| <code>woods.birch.value</code> | 包内值为 0.02。 |
| <code>woods.ebony.stat</code> | 包内值为 "rangedWeaponsDamage"。 |
| <code>woods.ebony.value</code> | 包内值为 0.02。 |
| <code>woods.kapok.drawback</code> | 包内值为 true。 |
| <code>woods.kapok.stat</code> | 包内值为 "walkspeed"。 |
| <code>woods.kapok.value</code> | 包内值为 -0.02。 |
| <code>woods.larch.drawback</code> | 包内值为 true。 |
| <code>woods.larch.stat</code> | 包内值为 "animalSeekingRange"。 |
| <code>woods.larch.value</code> | 包内值为 0.05。 |
| <code>woods.maple.stat</code> | 包内值为 "healingeffectivness"。 |
| <code>woods.maple.value</code> | 包内值为 0.03。 |
| <code>woods.oak.stat</code> | 包内值为 "hungerrate"。 |
| <code>woods.oak.value</code> | 包内值为 -0.03。 |
| <code>woods.pine.drawback</code> | 包内值为 true。 |
| <code>woods.pine.stat</code> | 包内值为 "hungerrate"。 |
| <code>woods.pine.value</code> | 包内值为 0.04。 |
| <code>woods.purpleheart.stat</code> | 包内值为 "miningSpeedMul"。 |
| <code>woods.purpleheart.value</code> | 包内值为 0.03。 |
| <code>woods.redwood.flat</code> | 包内值为 true。 |
| <code>woods.redwood.stat</code> | 包内值为 "maxhealth"。 |
| <code>woods.redwood.value</code> | 包内值为 0.5。 |
| <code>woods.walnut.stat</code> | 包内值为 "rangedWeaponsAcc"。 |
| <code>woods.walnut.value</code> | 包内值为 0.03。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/herbalinfusions)

[返回模组清单](/mods/)
<!-- generated:end -->
