<!-- generated:start -->
# 草药药剂

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Herbal Infusions - Medicinals |
| 模组 ID | <code>herbalmedicinals</code> |
| 模组版本 | 1.3.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0、[草药浸饮](/mods/entries/herbalinfusions) 1.48.2 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

在角色面板的免疫系统中按药物家族查看中毒、依赖与耐受。悬停药瓶图标核对症状和来源。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [herbalmedicinals.json](/reference/configs/7fe01ffe55cc) | 服务端 | 用测试角色查看用药后的免疫系统记录和画面效果。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/herbalmedicinals/config/medicinals.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/herbalmedicinals/config/medicinals.json</code> | 定义药物类别、药剂效果、制作材料及相关成长参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>doses</code> | 定义各药剂的摄入类别、缓解或治疗效果、眩晕和属性变化。具体作用取决于药剂条目。 |
| <code>doses.absinthe.haze</code> | 包内值为 0.35。 |
| <code>doses.absinthe.heal</code> | 包内值为 0。 |
| <code>doses.absinthe.hours</code> | 包内值为 2。 |
| <code>doses.absinthe.loads.absinthe</code> | 包内值为 1。 |
| <code>doses.absinthe.relief</code> | 包内值为 0.05。 |
| <code>doses.absinthe.returns</code> | 包内值为 "phial"。 |
| <code>doses.absinthe.stats.meleeWeaponsDamage</code> | 包内值为 0.1。 |
| <code>doses.absinthe.stats.rangedWeaponsAcc</code> | 包内值为 -0.1。 |
| <code>doses.agedabsinthe.haze</code> | 包内值为 0.35。 |
| <code>doses.agedabsinthe.heal</code> | 包内值为 0。 |
| <code>doses.agedabsinthe.hours</code> | 包内值为 3。 |
| <code>doses.agedabsinthe.loads.absinthe</code> | 包内值为 1。 |
| <code>doses.agedabsinthe.relief</code> | 包内值为 0.08。 |
| <code>doses.agedabsinthe.returns</code> | 包内值为 "phial"。 |
| <code>doses.agedabsinthe.stats.meleeWeaponsDamage</code> | 包内值为 0.15。 |
| <code>doses.agedabsinthe.stats.rangedWeaponsAcc</code> | 包内值为 -0.1。 |
| <code>doses.agedlaudanum.haze</code> | 包内值为 0.3。 |
| <code>doses.agedlaudanum.heal</code> | 包内值为 5。 |
| <code>doses.agedlaudanum.hours</code> | 包内值为 4。 |
| <code>doses.agedlaudanum.loads.opiate</code> | 包内值为 1.2。 |
| <code>doses.agedlaudanum.relief</code> | 包内值为 0.4。 |
| <code>doses.agedlaudanum.returns</code> | 包内值为 "phial"。 |
| <code>doses.agedlaudanum.stats.hungerrate</code> | 包内值为 -0.2。 |
| <code>doses.agedlaudanum.stats.walkspeed</code> | 包内值为 -0.05。 |
| <code>doses.belladonnatincture.haze</code> | 包内值为 0.3。 |
| <code>doses.belladonnatincture.heal</code> | 包内值为 0。 |
| <code>doses.belladonnatincture.hours</code> | 包内值为 2。 |
| <code>doses.belladonnatincture.loads.nightshade</code> | 包内值为 0.8。 |
| <code>doses.belladonnatincture.relief</code> | 包内值为 0.15。 |
| <code>doses.belladonnatincture.returns</code> | 包内值为 "phial"。 |
| <code>doses.belladonnatincture.stats.hungerrate</code> | 包内值为 0.2。 |
| <code>doses.belladonnatincture.stats.meleeWeaponsDamage</code> | 包内值为 0.15。 |
| <code>doses.betelquid.haze</code> | 包内值为 0。 |
| <code>doses.betelquid.heal</code> | 包内值为 0。 |
| <code>doses.betelquid.hours</code> | 包内值为 2。 |
| <code>doses.betelquid.loads.betel</code> | 包内值为 0.5。 |
| <code>doses.betelquid.relief</code> | 包内值为 0。 |
| <code>doses.betelquid.stats.hungerrate</code> | 包内值为 -0.1。 |
| <code>doses.betelquid.stats.rangedWeaponsAcc</code> | 包内值为 0.1。 |
| <code>doses.charcoaldraught.haze</code> | 包内值为 0。 |
| <code>doses.charcoaldraught.heal</code> | 包内值为 0。 |
| <code>doses.charcoaldraught.hours</code> | 包内值为 0.5。 |
| <code>doses.charcoaldraught.loads</code> | 包内值为 {}。 |
| <code>doses.charcoaldraught.purges</code> | 包内值为 0.6。 |
| <code>doses.charcoaldraught.relief</code> | 包内值为 0。 |
| <code>doses.charcoaldraught.returns</code> | 包内值为 "claycup"。 |
| <code>doses.charcoaldraught.stats</code> | 包内值为 {}。 |
| <code>doses.cocaextract.haze</code> | 包内值为 0。 |
| <code>doses.cocaextract.heal</code> | 包内值为 0。 |
| <code>doses.cocaextract.hours</code> | 包内值为 2。 |
| <code>doses.cocaextract.loads.coca</code> | 包内值为 1.4。 |
| <code>doses.cocaextract.relief</code> | 包内值为 0。 |
| <code>doses.cocaextract.stats.hungerrate</code> | 包内值为 -0.3。 |
| <code>doses.cocaextract.stats.miningSpeedMul</code> | 包内值为 0.18。 |
| <code>doses.cocaextract.stats.walkspeed</code> | 包内值为 0.18。 |
| <code>doses.cocaquid.haze</code> | 包内值为 0。 |
| <code>doses.cocaquid.heal</code> | 包内值为 0。 |
| <code>doses.cocaquid.hours</code> | 包内值为 2。 |
| <code>doses.cocaquid.loads.coca</code> | 包内值为 0.7。 |
| <code>doses.cocaquid.relief</code> | 包内值为 0。 |
| <code>doses.cocaquid.stats.hungerrate</code> | 包内值为 -0.2。 |
| <code>doses.cocaquid.stats.miningSpeedMul</code> | 包内值为 0.1。 |
| <code>doses.cocaquid.stats.walkspeed</code> | 包内值为 0.1。 |
| <code>doses.digitalis.haze</code> | 包内值为 0.2。 |
| <code>doses.digitalis.heal</code> | 包内值为 6。 |
| <code>doses.digitalis.hours</code> | 包内值为 3。 |
| <code>doses.digitalis.loads.foxglove</code> | 包内值为 0.7。 |
| <code>doses.digitalis.relief</code> | 包内值为 0。 |
| <code>doses.digitalis.returns</code> | 包内值为 "phial"。 |
| <code>doses.digitalis.stats.healingeffectivness</code> | 包内值为 0.4。 |
| <code>doses.driedhemp.draws</code> | 包内值为 3。 |
| <code>doses.driedhemp.haze</code> | 包内值为 0.2。 |
| <code>doses.driedhemp.heal</code> | 包内值为 0。 |
| <code>doses.driedhemp.hours</code> | 包内值为 1.5。 |
| <code>doses.driedhemp.loads.hemp</code> | 包内值为 0.5。 |
| <code>doses.driedhemp.relief</code> | 包内值为 0.05。 |
| <code>doses.driedhemp.stats.healingeffectivness</code> | 包内值为 0.15。 |
| <code>doses.driedhemp.stats.hungerrate</code> | 包内值为 0.2。 |
| <code>doses.ephedratea.haze</code> | 包内值为 0。 |
| <code>doses.ephedratea.heal</code> | 包内值为 0。 |
| <code>doses.ephedratea.hours</code> | 包内值为 3。 |
| <code>doses.ephedratea.loads.ephedra</code> | 包内值为 0.6。 |
| <code>doses.ephedratea.relief</code> | 包内值为 0。 |
| <code>doses.ephedratea.returns</code> | 包内值为 "claycup"。 |
| <code>doses.ephedratea.stats.hungerrate</code> | 包内值为 -0.1。 |
| <code>doses.ephedratea.stats.miningSpeedMul</code> | 包内值为 0.06。 |
| <code>doses.ephedratea.stats.walkspeed</code> | 包内值为 0.06。 |
| <code>doses.hashish.draws</code> | 包内值为 5。 |
| <code>doses.hashish.haze</code> | 包内值为 0.35。 |
| <code>doses.hashish.heal</code> | 包内值为 0。 |
| <code>doses.hashish.hours</code> | 包内值为 2。 |
| <code>doses.hashish.loads.hemp</code> | 包内值为 0.8。 |
| <code>doses.hashish.relief</code> | 包内值为 0.1。 |
| <code>doses.hashish.stats.healingeffectivness</code> | 包内值为 0.25。 |
| <code>doses.hashish.stats.hungerrate</code> | 包内值为 0.3。 |
| <code>doses.hashish.stats.walkspeed</code> | 包内值为 -0.05。 |
| <code>doses.hempextract.haze</code> | 包内值为 0.3。 |
| <code>doses.hempextract.heal</code> | 包内值为 0。 |
| <code>doses.hempextract.hours</code> | 包内值为 5。 |
| <code>doses.hempextract.loads.hemp</code> | 包内值为 1.2。 |
| <code>doses.hempextract.relief</code> | 包内值为 0.15。 |
| <code>doses.hempextract.stats.healingeffectivness</code> | 包内值为 0.3。 |
| <code>doses.hempextract.stats.hungerrate</code> | 包内值为 0.3。 |
| <code>doses.hemptincture.haze</code> | 包内值为 0.1。 |
| <code>doses.hemptincture.heal</code> | 包内值为 0。 |
| <code>doses.hemptincture.hours</code> | 包内值为 4。 |
| <code>doses.hemptincture.loads.hemp</code> | 包内值为 0.6。 |
| <code>doses.hemptincture.relief</code> | 包内值为 0.08。 |
| <code>doses.hemptincture.returns</code> | 包内值为 "phial"。 |
| <code>doses.hemptincture.stats.healingeffectivness</code> | 包内值为 0.15。 |
| <code>doses.hemptincture.stats.hungerrate</code> | 包内值为 0.15。 |
| <code>doses.henbanedraught.haze</code> | 包内值为 0.4。 |
| <code>doses.henbanedraught.heal</code> | 包内值为 0。 |
| <code>doses.henbanedraught.hours</code> | 包内值为 2。 |
| <code>doses.henbanedraught.loads.nightshade</code> | 包内值为 0.8。 |
| <code>doses.henbanedraught.relief</code> | 包内值为 0.35。 |
| <code>doses.henbanedraught.returns</code> | 包内值为 "claycup"。 |
| <code>doses.henbanedraught.stats.rangedWeaponsAcc</code> | 包内值为 -0.2。 |
| <code>doses.henbanesalve.haze</code> | 包内值为 0。 |
| <code>doses.henbanesalve.heal</code> | 包内值为 3。 |
| <code>doses.henbanesalve.hours</code> | 包内值为 6。 |
| <code>doses.henbanesalve.loads</code> | 包内值为 {}。 |
| <code>doses.henbanesalve.relief</code> | 包内值为 0.15。 |
| <code>doses.henbanesalve.returns</code> | 包内值为 "claycup"。 |
| <code>doses.henbanesalve.stats</code> | 包内值为 {}。 |
| <code>doses.laudanum.haze</code> | 包内值为 0.3。 |
| <code>doses.laudanum.heal</code> | 包内值为 4。 |
| <code>doses.laudanum.hours</code> | 包内值为 3。 |
| <code>doses.laudanum.loads.opiate</code> | 包内值为 1.2。 |
| <code>doses.laudanum.relief</code> | 包内值为 0.3。 |
| <code>doses.laudanum.returns</code> | 包内值为 "phial"。 |
| <code>doses.laudanum.stats.hungerrate</code> | 包内值为 -0.15。 |
| <code>doses.laudanum.stats.walkspeed</code> | 包内值为 -0.05。 |
| <code>doses.meadowsweetessence.haze</code> | 包内值为 0。 |
| <code>doses.meadowsweetessence.heal</code> | 包内值为 3。 |
| <code>doses.meadowsweetessence.hours</code> | 包内值为 5。 |
| <code>doses.meadowsweetessence.loads.salicin</code> | 包内值为 0.8。 |
| <code>doses.meadowsweetessence.relief</code> | 包内值为 0.2。 |
| <code>doses.meadowsweetessence.returns</code> | 包内值为 "phial"。 |
| <code>doses.meadowsweetessence.stats.healingeffectivness</code> | 包内值为 0.2。 |
| <code>doses.meadowsweetessence.wantEase</code> | 包内值为 0.5。 |
| <code>doses.meadowsweetpowder.haze</code> | 包内值为 0。 |
| <code>doses.meadowsweetpowder.heal</code> | 包内值为 0。 |
| <code>doses.meadowsweetpowder.hours</code> | 包内值为 3。 |
| <code>doses.meadowsweetpowder.loads.salicin</code> | 包内值为 0.5。 |
| <code>doses.meadowsweetpowder.relief</code> | 包内值为 0.1。 |
| <code>doses.meadowsweetpowder.stats.healingeffectivness</code> | 包内值为 0.1。 |
| <code>doses.meadowsweetsalve.haze</code> | 包内值为 0。 |
| <code>doses.meadowsweetsalve.heal</code> | 包内值为 5。 |
| <code>doses.meadowsweetsalve.hours</code> | 包内值为 6。 |
| <code>doses.meadowsweetsalve.loads</code> | 包内值为 {}。 |
| <code>doses.meadowsweetsalve.relief</code> | 包内值为 0。 |
| <code>doses.meadowsweetsalve.returns</code> | 包内值为 "claycup"。 |
| <code>doses.meadowsweetsalve.stats.healingeffectivness</code> | 包内值为 0.1。 |
| <code>doses.meadowsweettea.haze</code> | 包内值为 0。 |
| <code>doses.meadowsweettea.heal</code> | 包内值为 2。 |
| <code>doses.meadowsweettea.hours</code> | 包内值为 4。 |
| <code>doses.meadowsweettea.loads.salicin</code> | 包内值为 0.5。 |
| <code>doses.meadowsweettea.relief</code> | 包内值为 0.1。 |
| <code>doses.meadowsweettea.returns</code> | 包内值为 "claycup"。 |
| <code>doses.meadowsweettea.stats.healingeffectivness</code> | 包内值为 0.15。 |
| <code>doses.meadowsweettea.wantEase</code> | 包内值为 0.5。 |
| <code>doses.morphine.haze</code> | 包内值为 0.4。 |
| <code>doses.morphine.heal</code> | 包内值为 3。 |
| <code>doses.morphine.hours</code> | 包内值为 5。 |
| <code>doses.morphine.loads.opiate</code> | 包内值为 1.6。 |
| <code>doses.morphine.relief</code> | 包内值为 0.55。 |
| <code>doses.morphine.stats.hungerrate</code> | 包内值为 -0.2。 |
| <code>doses.morphine.stats.walkspeed</code> | 包内值为 -0.1。 |
| <code>doses.opiumpill.haze</code> | 包内值为 0.15。 |
| <code>doses.opiumpill.heal</code> | 包内值为 3。 |
| <code>doses.opiumpill.hours</code> | 包内值为 4。 |
| <code>doses.opiumpill.loads.opiate</code> | 包内值为 0.8。 |
| <code>doses.opiumpill.loads.salicin</code> | 包内值为 0.3。 |
| <code>doses.opiumpill.relief</code> | 包内值为 0.2。 |
| <code>doses.opiumpill.stats</code> | 包内值为 {}。 |
| <code>doses.poppytea.haze</code> | 包内值为 0.1。 |
| <code>doses.poppytea.heal</code> | 包内值为 2。 |
| <code>doses.poppytea.hours</code> | 包内值为 2。 |
| <code>doses.poppytea.loads.opiate</code> | 包内值为 0.6。 |
| <code>doses.poppytea.relief</code> | 包内值为 0.1。 |
| <code>doses.poppytea.returns</code> | 包内值为 "claycup"。 |
| <code>doses.poppytea.stats</code> | 包内值为 {}。 |
| <code>doses.rawopium.haze</code> | 包内值为 0.2。 |
| <code>doses.rawopium.heal</code> | 包内值为 0。 |
| <code>doses.rawopium.hours</code> | 包内值为 2。 |
| <code>doses.rawopium.loads.opiate</code> | 包内值为 1。 |
| <code>doses.rawopium.relief</code> | 包内值为 0.2。 |
| <code>doses.rawopium.stats.walkspeed</code> | 包内值为 -0.05。 |
| <code>doses.sleepingdraught.haze</code> | 包内值为 0.6。 |
| <code>doses.sleepingdraught.heal</code> | 包内值为 8。 |
| <code>doses.sleepingdraught.hours</code> | 包内值为 3。 |
| <code>doses.sleepingdraught.loads.nightshade</code> | 包内值为 1。 |
| <code>doses.sleepingdraught.relief</code> | 包内值为 0.2。 |
| <code>doses.sleepingdraught.returns</code> | 包内值为 "claycup"。 |
| <code>doses.sleepingdraught.sleepy</code> | 包内值为 true。 |
| <code>doses.sleepingdraught.stats.walkspeed</code> | 包内值为 -0.3。 |
| <code>doses.smokingopium.draws</code> | 包内值为 4。 |
| <code>doses.smokingopium.haze</code> | 包内值为 0.5。 |
| <code>doses.smokingopium.heal</code> | 包内值为 0。 |
| <code>doses.smokingopium.hours</code> | 包内值为 1.5。 |
| <code>doses.smokingopium.loads.opiate</code> | 包内值为 0.7。 |
| <code>doses.smokingopium.relief</code> | 包内值为 0.4。 |
| <code>doses.smokingopium.stats.walkspeed</code> | 包内值为 -0.15。 |
| <code>doses.soporificsponge.haze</code> | 包内值为 0.8。 |
| <code>doses.soporificsponge.heal</code> | 包内值为 6。 |
| <code>doses.soporificsponge.hours</code> | 包内值为 1。 |
| <code>doses.soporificsponge.loads.nightshade</code> | 包内值为 1。 |
| <code>doses.soporificsponge.loads.opiate</code> | 包内值为 1.5。 |
| <code>doses.soporificsponge.relief</code> | 包内值为 0.6。 |
| <code>doses.soporificsponge.stats.walkspeed</code> | 包内值为 -0.4。 |
| <code>doses.theriac.haze</code> | 包内值为 0。 |
| <code>doses.theriac.heal</code> | 包内值为 4。 |
| <code>doses.theriac.hours</code> | 包内值为 4。 |
| <code>doses.theriac.loads.opiate</code> | 包内值为 0.3。 |
| <code>doses.theriac.purges</code> | 包内值为 0.5。 |
| <code>doses.theriac.relief</code> | 包内值为 0.1。 |
| <code>doses.theriac.stats.healingeffectivness</code> | 包内值为 0.1。 |
| <code>doses.theriac.wantEase</code> | 包内值为 0.5。 |
| <code>doses.valerianessence.haze</code> | 包内值为 0。 |
| <code>doses.valerianessence.heal</code> | 包内值为 0。 |
| <code>doses.valerianessence.hours</code> | 包内值为 6。 |
| <code>doses.valerianessence.loads.valerian</code> | 包内值为 0.8。 |
| <code>doses.valerianessence.relief</code> | 包内值为 0。 |
| <code>doses.valerianessence.returns</code> | 包内值为 "phial"。 |
| <code>doses.valerianessence.stability</code> | 包内值为 0.15。 |
| <code>doses.valerianessence.stats</code> | 包内值为 {}。 |
| <code>doses.valerianessence.wantEase</code> | 包内值为 0.4。 |
| <code>doses.valeriantea.haze</code> | 包内值为 0。 |
| <code>doses.valeriantea.heal</code> | 包内值为 0。 |
| <code>doses.valeriantea.hours</code> | 包内值为 4。 |
| <code>doses.valeriantea.loads.valerian</code> | 包内值为 0.5。 |
| <code>doses.valeriantea.relief</code> | 包内值为 0。 |
| <code>doses.valeriantea.returns</code> | 包内值为 "claycup"。 |
| <code>doses.valeriantea.stability</code> | 包内值为 0.1。 |
| <code>doses.valeriantea.stats</code> | 包内值为 {}。 |
| <code>doses.valeriantea.wantEase</code> | 包内值为 0.3。 |
| <code>doses.weaningtonic.habitFade</code> | 包内值为 3。 |
| <code>doses.weaningtonic.haze</code> | 包内值为 0。 |
| <code>doses.weaningtonic.heal</code> | 包内值为 0。 |
| <code>doses.weaningtonic.hours</code> | 包内值为 8。 |
| <code>doses.weaningtonic.loads</code> | 包内值为 {}。 |
| <code>doses.weaningtonic.relief</code> | 包内值为 0。 |
| <code>doses.weaningtonic.returns</code> | 包内值为 "phial"。 |
| <code>doses.weaningtonic.stats</code> | 包内值为 {}。 |
| <code>doses.weaningtonic.wantEase</code> | 包内值为 1。 |
| <code>drawSeconds</code> | 相关吸入或使用动作的持续时间参数。 |
| <code>extraPerLevel</code> | 随技能等级增加的额外效果参数。 |
| <code>families</code> | 按药物类别定义耐受、依赖、戒断预期和毒性参数。子项描述不同药物类别的个体设置。 |
| <code>families.absinthe.habitGain</code> | 包内值为 0.08。 |
| <code>families.absinthe.habitLostPerDay</code> | 包内值为 0.4。 |
| <code>families.absinthe.limit</code> | 包内值为 3。 |
| <code>families.absinthe.look</code> | 包内值为 "soft"。 |
| <code>families.absinthe.name</code> | 包内值为 "absinthe"。 |
| <code>families.absinthe.poisonPerHour</code> | 包内值为 1。 |
| <code>families.absinthe.toleranceGain</code> | 包内值为 0.1。 |
| <code>families.absinthe.toleranceLostPerDay</code> | 包内值为 0.3。 |
| <code>families.absinthe.want.miningSpeedMul</code> | 包内值为 -0.05。 |
| <code>families.absinthe.want.rangedWeaponsAcc</code> | 包内值为 -0.15。 |
| <code>families.absinthe.wantAche</code> | 包内值为 0。 |
| <code>families.absinthe.wantAfterHours</code> | 包内值为 16。 |
| <code>families.absinthe.wantAt</code> | 包内值为 2。 |
| <code>families.absinthe.wearsPerHour</code> | 包内值为 0.4。 |
| <code>families.betel.habitGain</code> | 包内值为 0.08。 |
| <code>families.betel.habitLostPerDay</code> | 包内值为 0.5。 |
| <code>families.betel.limit</code> | 包内值为 4。 |
| <code>families.betel.look</code> | 包内值为 "none"。 |
| <code>families.betel.name</code> | 包内值为 "betel"。 |
| <code>families.betel.poisonPerHour</code> | 包内值为 0。 |
| <code>families.betel.toleranceGain</code> | 包内值为 0.05。 |
| <code>families.betel.toleranceLostPerDay</code> | 包内值为 0.4。 |
| <code>families.betel.want.rangedWeaponsAcc</code> | 包内值为 -0.1。 |
| <code>families.betel.wantAche</code> | 包内值为 0。 |
| <code>families.betel.wantAfterHours</code> | 包内值为 12。 |
| <code>families.betel.wantAt</code> | 包内值为 2。 |
| <code>families.betel.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.coca.habitGain</code> | 包内值为 0.12。 |
| <code>families.coca.habitLostPerDay</code> | 包内值为 0.4。 |
| <code>families.coca.limit</code> | 包内值为 3。 |
| <code>families.coca.look</code> | 包内值为 "sharp"。 |
| <code>families.coca.name</code> | 包内值为 "coca"。 |
| <code>families.coca.poisonPerHour</code> | 包内值为 1。 |
| <code>families.coca.toleranceGain</code> | 包内值为 0.1。 |
| <code>families.coca.toleranceLostPerDay</code> | 包内值为 0.3。 |
| <code>families.coca.want.hungerrate</code> | 包内值为 0.2。 |
| <code>families.coca.want.miningSpeedMul</code> | 包内值为 -0.1。 |
| <code>families.coca.want.walkspeed</code> | 包内值为 -0.08。 |
| <code>families.coca.wantAche</code> | 包内值为 0。 |
| <code>families.coca.wantAfterHours</code> | 包内值为 8。 |
| <code>families.coca.wantAt</code> | 包内值为 1.5。 |
| <code>families.coca.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.ephedra.habitGain</code> | 包内值为 0.06。 |
| <code>families.ephedra.habitLostPerDay</code> | 包内值为 0.5。 |
| <code>families.ephedra.limit</code> | 包内值为 3。 |
| <code>families.ephedra.look</code> | 包内值为 "sharp"。 |
| <code>families.ephedra.name</code> | 包内值为 "ephedra"。 |
| <code>families.ephedra.poisonPerHour</code> | 包内值为 1。 |
| <code>families.ephedra.toleranceGain</code> | 包内值为 0.1。 |
| <code>families.ephedra.toleranceLostPerDay</code> | 包内值为 0.4。 |
| <code>families.ephedra.want.miningSpeedMul</code> | 包内值为 -0.05。 |
| <code>families.ephedra.want.walkspeed</code> | 包内值为 -0.05。 |
| <code>families.ephedra.wantAche</code> | 包内值为 0。 |
| <code>families.ephedra.wantAfterHours</code> | 包内值为 12。 |
| <code>families.ephedra.wantAt</code> | 包内值为 2。 |
| <code>families.ephedra.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.foxglove.habitGain</code> | 包内值为 0。 |
| <code>families.foxglove.habitLostPerDay</code> | 包内值为 1。 |
| <code>families.foxglove.limit</code> | 包内值为 1。 |
| <code>families.foxglove.look</code> | 包内值为 "warm"。 |
| <code>families.foxglove.name</code> | 包内值为 "foxglove"。 |
| <code>families.foxglove.poisonPerHour</code> | 包内值为 6。 |
| <code>families.foxglove.toleranceGain</code> | 包内值为 0。 |
| <code>families.foxglove.toleranceLostPerDay</code> | 包内值为 1。 |
| <code>families.foxglove.want</code> | 包内值为 {}。 |
| <code>families.foxglove.wantAche</code> | 包内值为 0。 |
| <code>families.foxglove.wantAfterHours</code> | 包内值为 24。 |
| <code>families.foxglove.wantAt</code> | 包内值为 99。 |
| <code>families.foxglove.wearsPerHour</code> | 包内值为 0.2。 |
| <code>families.hemp.habitGain</code> | 包内值为 0.03。 |
| <code>families.hemp.habitLostPerDay</code> | 包内值为 0.5。 |
| <code>families.hemp.limit</code> | 包内值为 4。 |
| <code>families.hemp.look</code> | 包内值为 "soft"。 |
| <code>families.hemp.name</code> | 包内值为 "hemp"。 |
| <code>families.hemp.poisonPerHour</code> | 包内值为 0。 |
| <code>families.hemp.toleranceGain</code> | 包内值为 0.1。 |
| <code>families.hemp.toleranceLostPerDay</code> | 包内值为 0.5。 |
| <code>families.hemp.want.miningSpeedMul</code> | 包内值为 -0.05。 |
| <code>families.hemp.wantAche</code> | 包内值为 0。 |
| <code>families.hemp.wantAfterHours</code> | 包内值为 24。 |
| <code>families.hemp.wantAt</code> | 包内值为 2。 |
| <code>families.hemp.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.nightshade.habitGain</code> | 包内值为 0。 |
| <code>families.nightshade.habitLostPerDay</code> | 包内值为 1。 |
| <code>families.nightshade.limit</code> | 包内值为 1.5。 |
| <code>families.nightshade.look</code> | 包内值为 "bright"。 |
| <code>families.nightshade.name</code> | 包内值为 "nightshade"。 |
| <code>families.nightshade.poisonPerHour</code> | 包内值为 4。 |
| <code>families.nightshade.toleranceGain</code> | 包内值为 0.02。 |
| <code>families.nightshade.toleranceLostPerDay</code> | 包内值为 0.5。 |
| <code>families.nightshade.want</code> | 包内值为 {}。 |
| <code>families.nightshade.wantAche</code> | 包内值为 0。 |
| <code>families.nightshade.wantAfterHours</code> | 包内值为 24。 |
| <code>families.nightshade.wantAt</code> | 包内值为 99。 |
| <code>families.nightshade.wearsPerHour</code> | 包内值为 0.25。 |
| <code>families.opiate.habitGain</code> | 包内值为 0.2。 |
| <code>families.opiate.habitLostPerDay</code> | 包内值为 0.3。 |
| <code>families.opiate.limit</code> | 包内值为 3。 |
| <code>families.opiate.look</code> | 包内值为 "warm"。 |
| <code>families.opiate.name</code> | 包内值为 "poppy"。 |
| <code>families.opiate.poisonPerHour</code> | 包内值为 2。 |
| <code>families.opiate.toleranceGain</code> | 包内值为 0.15。 |
| <code>families.opiate.toleranceLostPerDay</code> | 包内值为 0.25。 |
| <code>families.opiate.want.healingeffectivness</code> | 包内值为 -0.2。 |
| <code>families.opiate.want.hungerrate</code> | 包内值为 0.25。 |
| <code>families.opiate.want.walkspeed</code> | 包内值为 -0.1。 |
| <code>families.opiate.wantAche</code> | 包内值为 0.15。 |
| <code>families.opiate.wantAfterHours</code> | 包内值为 12。 |
| <code>families.opiate.wantAt</code> | 包内值为 1.5。 |
| <code>families.opiate.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.salicin.habitGain</code> | 包内值为 0。 |
| <code>families.salicin.habitLostPerDay</code> | 包内值为 1。 |
| <code>families.salicin.limit</code> | 包内值为 4。 |
| <code>families.salicin.look</code> | 包内值为 "none"。 |
| <code>families.salicin.name</code> | 包内值为 "meadowsweet"。 |
| <code>families.salicin.poisonPerHour</code> | 包内值为 0.5。 |
| <code>families.salicin.toleranceGain</code> | 包内值为 0。 |
| <code>families.salicin.toleranceLostPerDay</code> | 包内值为 1。 |
| <code>families.salicin.want</code> | 包内值为 {}。 |
| <code>families.salicin.wantAche</code> | 包内值为 0。 |
| <code>families.salicin.wantAfterHours</code> | 包内值为 24。 |
| <code>families.salicin.wantAt</code> | 包内值为 99。 |
| <code>families.salicin.wearsPerHour</code> | 包内值为 0.5。 |
| <code>families.valerian.habitGain</code> | 包内值为 0。 |
| <code>families.valerian.habitLostPerDay</code> | 包内值为 1。 |
| <code>families.valerian.limit</code> | 包内值为 4。 |
| <code>families.valerian.look</code> | 包内值为 "none"。 |
| <code>families.valerian.name</code> | 包内值为 "valerian"。 |
| <code>families.valerian.poisonPerHour</code> | 包内值为 0.5。 |
| <code>families.valerian.toleranceGain</code> | 包内值为 0。 |
| <code>families.valerian.toleranceLostPerDay</code> | 包内值为 1。 |
| <code>families.valerian.want</code> | 包内值为 {}。 |
| <code>families.valerian.wantAche</code> | 包内值为 0。 |
| <code>families.valerian.wantAfterHours</code> | 包内值为 24。 |
| <code>families.valerian.wantAt</code> | 包内值为 99。 |
| <code>families.valerian.wearsPerHour</code> | 包内值为 0.5。 |
| <code>fillItems</code> | 可用于装填流程的物品配置。 |
| <code>fills</code> | 容器装填条目对应的容器类型与药剂类型。 |
| <code>fills.absintheportion.dose</code> | 包内值为 "absinthe"。 |
| <code>fills.absintheportion.holder</code> | 包内值为 "phial"。 |
| <code>fills.belladonnatinctureportion.dose</code> | 包内值为 "belladonnatincture"。 |
| <code>fills.belladonnatinctureportion.holder</code> | 包内值为 "phial"。 |
| <code>fills.digitalisportion.dose</code> | 包内值为 "digitalis"。 |
| <code>fills.digitalisportion.holder</code> | 包内值为 "phial"。 |
| <code>fills.ephedrateaportion.dose</code> | 包内值为 "ephedratea"。 |
| <code>fills.ephedrateaportion.holder</code> | 包内值为 "claycup"。 |
| <code>fills.hemptinctureportion.dose</code> | 包内值为 "hemptincture"。 |
| <code>fills.hemptinctureportion.holder</code> | 包内值为 "phial"。 |
| <code>fills.henbanedraughtportion.dose</code> | 包内值为 "henbanedraught"。 |
| <code>fills.henbanedraughtportion.holder</code> | 包内值为 "claycup"。 |
| <code>fills.laudanumportion.dose</code> | 包内值为 "laudanum"。 |
| <code>fills.laudanumportion.holder</code> | 包内值为 "phial"。 |
| <code>fills.meadowsweetteaportion.dose</code> | 包内值为 "meadowsweettea"。 |
| <code>fills.meadowsweetteaportion.holder</code> | 包内值为 "claycup"。 |
| <code>fills.poppyteaportion.dose</code> | 包内值为 "poppytea"。 |
| <code>fills.poppyteaportion.holder</code> | 包内值为 "claycup"。 |
| <code>fills.sleepingdraughtportion.dose</code> | 包内值为 "sleepingdraught"。 |
| <code>fills.sleepingdraughtportion.holder</code> | 包内值为 "claycup"。 |
| <code>fills.valerianteaportion.dose</code> | 包内值为 "valeriantea"。 |
| <code>fills.valerianteaportion.holder</code> | 包内值为 "claycup"。 |
| <code>fuels</code> | 可用于相关设备的燃料及其对应值。 |
| <code>fuels.game:beeswax</code> | 包内值为 1.5。 |
| <code>fuels.game:charcoal</code> | 包内值为 2。 |
| <code>fuels.game:coke</code> | 包内值为 3。 |
| <code>fuels.game:fat</code> | 包内值为 1。 |
| <code>hazeSway</code> | 眩晕状态下视觉摇摆的参数。 |
| <code>laced</code> | 混入其他物品后的药剂效果参数。 |
| <code>laced.haze</code> | 包内值为 0.1。 |
| <code>laced.heal</code> | 包内值为 0。 |
| <code>laced.hours</code> | 包内值为 1。 |
| <code>laced.loads.opiate</code> | 包内值为 0.15。 |
| <code>laced.relief</code> | 包内值为 0.1。 |
| <code>laced.stats</code> | 包内值为 {}。 |
| <code>latexPerPoppy</code> | 每株罂粟对应的乳胶产量参数。 |
| <code>maxFuelHours</code> | 燃料系统的最大持续时间参数。 |
| <code>maxRelief</code> | 缓解效果的上限参数。 |
| <code>richSoil</code> | 肥沃土壤相关的种植参数。 |
| <code>set</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[]</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].charge</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].chargeCount</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].hours</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].kind</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].makes</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].quantity</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].reagent</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].reagentCount</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>set[].returns</code> | 设置或制作条目的材料、数量和产出参数。 |
| <code>sleepMends</code> | 睡眠对状态恢复的参数。 |
| <code>smokes</code> | 吸入物品与对应药剂效果的关联。 |
| <code>smokes.hempcigarette</code> | 包内值为 "driedhemp"。 |
| <code>smokes.smokingpipe-hashish</code> | 包内值为 "hashish"。 |
| <code>smokes.smokingpipe-opium</code> | 包内值为 "smokingopium"。 |
| <code>stations</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[]</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].bonus</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].makes</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.betelleaf</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.claycup</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.driedcoca</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.driedhemp</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.driedhenbane</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.game:charcoal</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.game:fat</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.game:honeycomb</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.game:quicklime</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.hashish</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.herbalsmokeables:rollingpaper</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.herbalsmokeables:smokingpipe-empty</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.mandrakepowder</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.meadowsweetessence</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.meadowsweetpowder</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.rawopium</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.smokingopium</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.theriacbase</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.valerianessence</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].needs.valerianpowder</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].quantity</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.bench[].work</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[]</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].makes</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].needs</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].needs.driedhemp</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].needs.driedmeadowsweet</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].needs.mandrakeroot</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].needs.valerianroot</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].quantity</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>stations.mortar[].work</code> | 药物制作站的配方输入、成品和工作参数。 |
| <code>toleranceWeakens</code> | 耐受性随时间减弱的全局参数。 |
| <code>workXp</code> | 相关工作的基础经验参数。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/herbalmedicinals)

[返回模组清单](/mods/)
<!-- generated:end -->
