<!-- generated:start -->
# SmokeScentConfig.json

[Smoke and Scent](/mods/entries/smokescent) · 服务端 · `ModConfig/SmokeScentConfig.json`

RepelEnabled、MeatEnabled 分别控制烟驱避和生肉引诱。编辑后用 /smokescent reload，再在篝火旁观察。

路径用 / 分隔，数组下标从 0 开始。

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/RepelEnabled</code> | boolean | <code>true</code> | 允许火烟驱赶动物。 |
| <code>/MeatEnabled</code> | boolean | <code>true</code> | 允许生肉气味吸引动物。 |
| <code>/TanninEnabled</code> | boolean | <code>true</code> | 启用鞣液的气味影响。 |
| <code>/CarcassEnabled</code> | boolean | <code>true</code> | 启用尸骸引诱。 |
| <code>/TrapEnabled</code> | boolean | <code>true</code> | 启用诱饵陷阱。 |
| <code>/IgnoreCreativePlayers</code> | boolean | <code>true</code> | 气味机制忽略创造模式玩家。 |
| <code>/IgnoreTamedAnimals</code> | boolean | <code>true</code> | 忽略已驯服的动物。 |
| <code>/UseDietClassification</code> | boolean | <code>true</code> | 按动物食性判定受何种气味吸引。 |
| <code>/BathtimeIntegration</code> | boolean | <code>true</code> | 启用与 Bathtime 的气味兼容。 |
| <code>/BathtimePerfumeMaskFactor</code> | number | <code>0.5</code> | 香水掩盖气味的倍率。 |
| <code>/BathtimeStinkRangeBonus</code> | number | <code>0.5</code> | 恶臭增加的寻味范围。 |
| <code>/RepelRadius</code> | number | <code>20</code> | 火烟驱避动物的半径。 |
| <code>/RepelCooldownSec</code> | number | <code>15</code> | 同类烟雾驱避再次结算前的冷却秒数。 |
| <code>/ContainerScentEnabled</code> | boolean | <code>true</code> | 容器中的物品也散发气味。 |
| <code>/HotbarScentFactor</code> | number | <code>1</code> | 快捷栏物品的气味倍率。 |
| <code>/BackpackScentFactor</code> | number | <code>0.7</code> | 背包物品的气味倍率。 |
| <code>/StorageVesselScentFactor</code> | number | <code>0.2</code> | 储物罐内物品的气味倍率。 |
| <code>/ScentTrailsEnabled</code> | boolean | <code>true</code> | 沿移动路线留下气味踪迹。 |
| <code>/ScentTrailDurationHours</code> | number | <code>3</code> | 气味踪迹保留的小时数。 |
| <code>/ScentTrailDropIntervalSec</code> | number | <code>10</code> | 放下相邻气味点的时间间隔，单位为秒。 |
| <code>/ScentTrailRainDecayMul</code> | number | <code>4</code> | 雨天气味踪迹的衰减倍率。 |
| <code>/ScentTrailSnowDecayMul</code> | number | <code>0.5</code> | 雪天气味踪迹的衰减倍率。 |
| <code>/ScentSeekRange</code> | number | <code>48</code> | 动物搜索气味源的距离。 |
| <code>/ScentSeekCooldownSec</code> | number | <code>25</code> | 重复寻找气味源前的等待秒数。 |
| <code>/ScentSeekStuckCooldownSec</code> | number | <code>90</code> | 动物寻路受阻后再次寻味的等待秒数。 |
| <code>/PredatorFilterEnabled</code> | boolean | <code>true</code> | 按捕食者条件筛选寻味动物。 |
| <code>/IgnoreEntityPatterns</code> | array | <code>[]</code> | 不参与规则的实体代码匹配式。 |
| <code>/AlertCooldownEnabled</code> | boolean | <code>true</code> | 给重复的气味警报设置冷却。 |
| <code>/AlertCooldownSeconds</code> | number | <code>30</code> | 两次警报之间的最短秒数。 |
| <code>/FoulFumesEnabled</code> | boolean | <code>true</code> | 启用腐臭气体影响。 |
| <code>/RotBarrelScavRange</code> | number | <code>25</code> | 腐烂桶吸引食腐动物的范围。 |
| <code>/CompostBarrelScavRange</code> | number | <code>15</code> | 堆肥桶吸引食腐动物的范围。 |
| <code>/DyeBarrelSatDrainPerSec</code> | number | <code>4</code> | 染液桶臭气每秒消耗的饱食度。 |
| <code>/FoulItemPatterns/0</code> | string | <code>"rot"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulItemPatterns/1</code> | string | <code>"compost"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulItemPatterns/2</code> | string | <code>"-rotten"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulItemPatterns/3</code> | string | <code>"dung"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulItemPatterns/4</code> | string | <code>"manure"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulItemPatterns/5</code> | string | <code>"poop"</code> | 被认定为恶臭来源的物品代码样式。 |
| <code>/FoulBlockPatterns/0</code> | string | <code>"dung"</code> | 被认定为恶臭来源的方块代码样式。 |
| <code>/FoulBlockPatterns/1</code> | string | <code>"manure"</code> | 被认定为恶臭来源的方块代码样式。 |
| <code>/FoulBlockPatterns/2</code> | string | <code>"poop"</code> | 被认定为恶臭来源的方块代码样式。 |
| <code>/FoulBlockPatterns/3</code> | string | <code>"feces"</code> | 被认定为恶臭来源的方块代码样式。 |
| <code>/FoulBlockPatterns/4</code> | string | <code>"droppings"</code> | 被认定为恶臭来源的方块代码样式。 |
| <code>/TanninSatDrainPerSec</code> | number | <code>6</code> | 鞣液气味每秒消耗的饱食度。 |
| <code>/TanninScentRange</code> | number | <code>10</code> | 鞣液散发气味的范围。 |
| <code>/FuelSmokeDifferentiationEnabled</code> | boolean | <code>true</code> | 根据燃料类型区分烟的驱避效果。 |
| <code>/PeatRepelMultiplier</code> | number | <code>1.4</code> | 泥炭烟的驱避倍率。 |
| <code>/CoalRepelMultiplier</code> | number | <code>1.3</code> | 煤烟的驱避倍率。 |
| <code>/CharcoalRepelMultiplier</code> | number | <code>0.7</code> | 木炭烟的驱避倍率。 |
| <code>/FirewoodRepelMultiplier</code> | number | <code>1</code> | 柴火烟的驱避倍率。 |
| <code>/SmokeExposureEffectsEnabled</code> | boolean | <code>true</code> | 启用烟雾暴露对玩家的效果。 |
| <code>/SmokeExposureRange</code> | number | <code>2.5</code> | 烟雾暴露检查的半径。 |
| <code>/SmokeExposureInSealedRooms</code> | boolean | <code>true</code> | 密闭房间计算烟雾暴露。 |
| <code>/SmokeIconThresholdSec</code> | number | <code>30</code> | 烟雾暴露多少秒后显示图标。 |
| <code>/SmokeCoughThresholdSec</code> | number | <code>90</code> | 烟雾暴露多少秒后触发咳嗽。 |
| <code>/SmokeSatDrainPerSec</code> | number | <code>1.5</code> | 烟雾暴露每秒消耗的饱食度。 |
| <code>/ProtectiveGearEnabled</code> | boolean | <code>true</code> | 允许穿戴装备提供气味或烟雾防护。 |
| <code>/LeatherReinforcedMaskProtection</code> | number | <code>0.6</code> | 加固皮面罩提供的防护量。 |
| <code>/ApronProtection</code> | number | <code>0.35</code> | 围裙提供的防护量。 |
| <code>/BloodSiteEnabled</code> | boolean | <code>true</code> | 启用血迹地点的气味。 |
| <code>/BloodSiteDurationHours</code> | number | <code>3</code> | 血迹地点保留气味的小时数。 |
| <code>/BloodSiteRange</code> | number | <code>30</code> | 血迹地点吸引动物的范围。 |
| <code>/ScentMaskingEnabled</code> | boolean | <code>true</code> | 启用材料掩盖气味。 |
| <code>/PowderCharcoalMaskFactor</code> | number | <code>0.45</code> | 木炭粉的掩味倍率。 |
| <code>/CharcoalMaskFactor</code> | number | <code>0.65</code> | 木炭的掩味倍率。 |
| <code>/ResinMaskFactor</code> | number | <code>0.55</code> | 树脂的掩味倍率。 |
| <code>/BonemealMaskFactor</code> | number | <code>0.7</code> | 骨粉的掩味倍率。 |
| <code>/MeatTrapTiersEnabled</code> | boolean | <code>true</code> | 按诱饵种类区分诱捕距离。 |
| <code>/OffalBaseRange</code> | number | <code>50</code> | 内脏诱饵的基础吸引范围。 |
| <code>/BloodBaseRange</code> | number | <code>45</code> | 血液诱饵的基础吸引范围。 |
| <code>/MeatBaseRange</code> | number | <code>40</code> | 肉类诱饵的基础吸引范围。 |
| <code>/MarrowBaseRange</code> | number | <code>35</code> | 骨髓诱饵的基础吸引范围。 |
| <code>/FishBaseRange</code> | number | <code>30</code> | 鱼类诱饵的基础吸引范围。 |

[返回全部配置表](/admin/config-tables)
<!-- generated:end -->
