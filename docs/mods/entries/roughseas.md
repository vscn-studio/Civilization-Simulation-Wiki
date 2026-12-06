<!-- generated:start -->
# 海浪

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Rough Seas |
| 模组 ID | <code>roughseas</code> |
| 模组版本 | 5.0.1 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

出海前留意风浪，航行中检查船体损伤和舱底积水。调整海洋玩法前可先在世界设置中分别查看船体、洋流与划船疲劳选项。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 世界创建与世界设置

创建世界时在自定义选项中选择下列值。表中列出安装包声明的默认值，已有世界读取自己的设置。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>bilgeWater</code> | bool | <code>true</code> | — | 允许船舱进水及排水。 |
| <code>hullDamage</code> | bool | <code>true</code> | — | 启用船体损伤。 |
| <code>stormLightning</code> | bool | <code>true</code> | — | 允许风暴闪电。 |
| <code>mooringStrain</code> | bool | <code>true</code> | — | 启用系泊绳受力。 |
| <code>oceanCurrents</code> | bool | <code>true</code> | — | 让洋流推动船只。 |
| <code>rowerFatigue</code> | bool | <code>true</code> | — | 让划桨者随划行积累疲劳。 |
| <code>poleDepth</code> | bool | <code>true</code> | — | 设定撑篙适用的水深。 |
| <code>realisticSwimming</code> | bool | <code>true</code> | — | 启用游泳者受到海况影响的规则。 |
| <code>swimmerBreakers</code> | bool | <code>true</code> | — | 允许碎浪冲击游泳者。 |
| <code>sailWind</code> | dropdown | <code>1</code> | ["1", "2", "3"] | 设定风对帆船推进的作用。 |
| <code>swimmingStrength</code> | dropdown | <code>1</code> | ["1", "2", "3"] | 调节游泳者抵抗水流的能力。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/roughseas/config/compat/extremeweather.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/compat/extremeweather.json</code> | 把极端天气的风暴、龙卷风设置映射到海况与船舶模拟。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>settings.BlizzardEventChance</code> | 兼容时的暴雪机会。 |
| <code>settings.HurricaneEventChance</code> | 对接极端天气时的飓风机会。 |
| <code>settings.MonsoonEventChance</code> | 兼容时的季风机会。 |
| <code>settings.TornadoStormCloudsEnabled</code> | 兼容时是否使用龙卷风风暴云。 |
| <code>tornadoes.checkSeconds</code> | 两次检查之间的秒数。 |
| <code>tornadoes.minPresence</code> | 当地被风暴覆盖的最低强度比例。 |
| <code>tornadoes.stormCode</code> | 匹配的风暴代码。 |

</details>

<details><summary>assets/roughseas/config/person.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/person.json</code> | body、carried 和 breaking 分别设定游泳者身体、携带重量和碎浪作用。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>body.ageYears</code> | 计算身体参数的年龄（年）。 |
| <code>body.atmospherePascals</code> | 计算气体体积的大气压（帕）。 |
| <code>body.dragAreaAcross</code> | 横身方向的迎水阻力面积。 |
| <code>body.dragAreaAlong</code> | 顺身方向的迎水阻力面积。 |
| <code>body.dragAreaSwimming</code> | 游动时的阻力面积。 |
| <code>body.fatDensity</code> | 脂肪组织密度。 |
| <code>body.fatShare</code> | 体脂占比。 |
| <code>body.heightMetres</code> | 游泳者身高（米）。 |
| <code>body.leanDensity</code> | 瘦体组织密度。 |
| <code>body.legs.metresPerSecond</code> | 相应动作的速度（米／秒）。 |
| <code>body.legs.newtonsPerKg</code> | 每千克体重可施加的推力（牛）。 |
| <code>body.legs.pushMetres</code> | 一次推进的有效行程（米）。 |
| <code>body.massKg</code> | 游泳者的基础质量（千克）。 |
| <code>body.segments[].density</code> | 材料或身体节段的密度，用来计算浮力和质量。 |
| <code>body.segments[].from</code> | 身体节段在身高轴上的起始比例。 |
| <code>body.segments[].lungs</code> | 计入此节段的肺容积参数。 |
| <code>body.segments[].massShare</code> | 这一节段占总质量的比例。 |
| <code>body.segments[].name</code> | 此项定义的名称。 |
| <code>body.segments[].to</code> | 身体节段的结束比例。 |
| <code>body.swimming.metresPerSecond</code> | 相应动作的速度（米／秒）。 |
| <code>body.swimming.usefulWatts</code> | 有效推进功率（瓦）。 |
| <code>body.swimming.wastedWatts</code> | 未转为推进的功率（瓦）。 |
| <code>body.tlc</code> | 计算总肺容量的系数。 |
| <code>breaking.aeration</code> | 碎浪的含气比例。 |
| <code>breaking.aerationAfterPeriod</code> | 一个周期后剩余的含气比例。 |
| <code>breaking.plumeDepthPerHeight</code> | 气羽深度相对浪高的倍率。 |
| <code>breaking.rollerSeconds</code> | 碎浪滚动阶段的持续秒数。 |
| <code>breaking.rollerSpeedRatio</code> | 滚动水体相对波速的倍率。 |
| <code>carried.alike</code> | 给缺少数据的材料指定相似材质。 |
| <code>carried.armourKgPerWalkSpeed</code> | 按护甲减速换算重量的千克系数。 |
| <code>carried.densities</code> | 每种材料的密度。 |
| <code>carried.handlePrefix</code> | 识别工具柄材质的代码前缀。 |
| <code>carried.tools.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>carried.tools.*.haft.kg</code> | 部件质量（千克）。 |
| <code>carried.tools.*.haft.of</code> | 部件采用的材料代码。 |
| <code>carried.tools.*.head.kg</code> | 部件质量（千克）。 |
| <code>carried.tools.*.head.of</code> | 部件采用的材料代码。 |
| <code>carried.unknownArmourMaterial</code> | 未知护甲采用的参考材料。 |
| <code>carried.unslowingArmourKg</code> | 按甲种补充不降低步速的装备重量。 |

</details>

<details><summary>assets/roughseas/config/propulsion.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/propulsion.json</code> | rower、pole、strokes 分别设定划手出力、撑篙和划桨行程。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>pole.workedMetres</code> | 每划有效做功的距离（米）。 |
| <code>pole.workingDegrees</code> | 桨做功时扫过的角度。 |
| <code>rower.metabolicWatts</code> | 划桨消耗的代谢功率（瓦）。 |
| <code>rower.satietyPerKilojoule</code> | 每千焦对应的饱食度消耗。 |
| <code>rower.vanillaPace</code> | 用来校准划行的原版速度。 |
| <code>strokes.paddling.dragCoefficient</code> | 计算桨或篙水阻的系数。 |
| <code>strokes.paddling.driveShare</code> | 一划中用于驱动的时间比例。 |
| <code>strokes.paddling.grossEfficiency</code> | 消耗能量转为推进的总效率。 |
| <code>strokes.paddling.strokesPerMinute</code> | 每分钟划桨次数。 |
| <code>strokes.paddling.veerDegrees</code> | 相对参考方向的偏转角。 |
| <code>strokes.pole.driveShare</code> | 一划中用于驱动的时间比例。 |
| <code>strokes.pole.grossEfficiency</code> | 消耗能量转为推进的总效率。 |
| <code>strokes.pole.pushMetres</code> | 一次推进的有效行程（米）。 |
| <code>strokes.pole.pushNewtons</code> | 撑篙时的推力（牛）。 |
| <code>strokes.pole.strokesPerMinute</code> | 每分钟划桨次数。 |
| <code>strokes.rowing.dragCoefficient</code> | 计算桨或篙水阻的系数。 |
| <code>strokes.rowing.driveShare</code> | 一划中用于驱动的时间比例。 |
| <code>strokes.rowing.grossEfficiency</code> | 消耗能量转为推进的总效率。 |
| <code>strokes.rowing.strokesPerMinute</code> | 每分钟划桨次数。 |
| <code>strokes.sculling.dragCoefficient</code> | 计算桨或篙水阻的系数。 |
| <code>strokes.sculling.driveShare</code> | 一划中用于驱动的时间比例。 |
| <code>strokes.sculling.grossEfficiency</code> | 消耗能量转为推进的总效率。 |
| <code>strokes.sculling.strokesPerMinute</code> | 每分钟划桨次数。 |
| <code>strokes.seatedpole.driveShare</code> | 一划中用于驱动的时间比例。 |
| <code>strokes.seatedpole.grossEfficiency</code> | 消耗能量转为推进的总效率。 |
| <code>strokes.seatedpole.pushMetres</code> | 一次推进的有效行程（米）。 |
| <code>strokes.seatedpole.pushNewtons</code> | 撑篙时的推力（牛）。 |
| <code>strokes.seatedpole.strokesPerMinute</code> | 每分钟划桨次数。 |

</details>

<details><summary>assets/roughseas/config/remapentities.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/remapentities.json</code> | 列出需要重映射船型或材质的实体代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[]</code> | 列出用于转换船型实体的映射。 |

</details>

<details><summary>assets/roughseas/config/remaps.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/remaps.json</code> | 按船型选择船壳或芦苇材料的对应关系。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 将船型或部件映射到替代资源。 |

</details>

<details><summary>assets/roughseas/config/sailing.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/sailing.json</code> | 设置帆的曲度、单位面积质量、船员、索具和风对船帆的作用。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>camber</code> | 帆面弯曲度。 |
| <code>clothKgPerSquareMetre</code> | 每平方米帆布重量（千克）。 |
| <code>crew.haulMetresPerSecond</code> | 船员收绳速度（米／秒）。 |
| <code>crew.walkMetresPerSecond</code> | 船员步速（米／秒）。 |
| <code>flow.deltas</code> | 三角帆形的角度和气动力查表值。 |
| <code>flow.deltas[]</code> | 三角帆形的角度和气动力查表值。 |
| <code>flow.normalPlate.across</code> | 板面侧向阻力系数。 |
| <code>flow.normalPlate.aspect</code> | 板面展弦比修正。 |
| <code>flow.plates</code> | 板面展弦比和气动力的查表值。 |
| <code>flow.plates[]</code> | 板面展弦比和气动力的查表值。 |
| <code>flow.vortexSweepDegrees</code> | 涡流作用的后掠角。 |
| <code>jumpMetresPerSecond</code> | 船上起跳速度（米／秒）。 |
| <code>line.material</code> | 本项采用的材质。 |
| <code>line.measuredMetres</code> | 参考部件的实测长度（米）。 |
| <code>logSeconds</code> | 记录诊断日志的间隔（秒）。 |

</details>

<details><summary>assets/roughseas/config/seaweather.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/seaweather.json</code> | 设置海况成长时间、主导风向、天气系统、洋流与波浪。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>background</code> | 是否播放背景海声。 |
| <code>background.landMeanMps</code> | 陆地背景平均风速（米／秒）。 |
| <code>background.seaMeanMps</code> | 海上背景平均风速（米／秒）。 |
| <code>background.seaRampBlocks</code> | 陆风过渡为海风的距离（格）。 |
| <code>background.spatialScale</code> | 背景天气变化的空间尺度。 |
| <code>background.spreadFraction</code> | 围绕平均风力的离散比例。 |
| <code>background.timeScaleHours</code> | 背景天气变化的时间尺度（小时）。 |
| <code>background.veerDegrees</code> | 相对参考方向的偏转角。 |
| <code>beaufort[].force</code> | 蒲福风级编号。 |
| <code>beaufort[].minMps</code> | 进入该风级的最低米每秒风速。 |
| <code>beaufort[].name</code> | 此项定义的名称。 |
| <code>currents.basinReachBlocks</code> | 识别海盆的范围（格）。 |
| <code>currents.boundaryFraction</code> | 边界洋流相对海盆的宽度比例。 |
| <code>currents.easternBoundaryCelsius</code> | 东边界洋流的温度修正。 |
| <code>currents.gyreDegrees</code> | 大洋环流的偏转角。 |
| <code>currents.interiorMps</code> | 海盆内部流速（米／秒）。 |
| <code>currents.seawaterFreezingCelsius</code> | 海水冰点（摄氏度）。 |
| <code>currents.westernBoundaryCelsius</code> | 西边界洋流的温度修正。 |
| <code>currents.westernBoundaryMps</code> | 西部边界洋流速度（米／秒）。 |
| <code>map.cellBlocks</code> | 模拟网格尺寸（格）。 |
| <code>map.staleHours</code> | 数据多少小时后过期。 |
| <code>map.tickBudgetMilliseconds</code> | 每刻允许的计算耗时（毫秒）。 |
| <code>map.updateSeconds</code> | 更新计算的秒数间隔。 |
| <code>ocean.calibrationSamples</code> | 校准海洋图的取样数。 |
| <code>ocean.defaultSeaFrom</code> | 海洋图判定海域的默认分界。 |
| <code>prevailingWinds[].maxLatitude</code> | 盛行风带的纬度上限。 |
| <code>prevailingWinds[].northFromDegrees</code> | 北半球盛行风来源角度。 |
| <code>prevailingWinds[].southFromDegrees</code> | 南半球盛行风来源角度。 |
| <code>seaBuildHours</code> | 海况在各风级下形成的小时数。 |
| <code>seaSampleHours</code> | 海况采样的游戏小时间隔。 |
| <code>showers.dryThreshold</code> | 进入干燥状态的门槛。 |
| <code>showers.span</code> | 降水场的变化跨度。 |
| <code>showers.spatialScale</code> | 背景天气变化的空间尺度。 |
| <code>showers.timeScaleHours</code> | 背景天气变化的时间尺度（小时）。 |
| <code>showers.wetThreshold</code> | 进入潮湿状态的门槛。 |
| <code>showers.wettestRain</code> | 最湿条件下的雨量。 |
| <code>storm.fallFraction</code> | 风暴减弱期所占比例。 |
| <code>storm.gradientSpanKm</code> | 估算温度梯度的跨度（公里）。 |
| <code>storm.inflowDegrees</code> | 气流向风暴中心的流入角。 |
| <code>storm.riseFraction</code> | 风暴增强期所占比例。 |
| <code>storm.trackSpreadDegrees</code> | 风暴路径的随机偏角。 |
| <code>storm.weatherEventThreshold</code> | 触发天气事件的最低强度。 |
| <code>storms[].birthsPerMillionKm2PerDay</code> | 每百万平方公里每天生成的风暴数。 |
| <code>storms[].cellKm</code> | 天气网格边长（公里）。 |
| <code>storms[].code</code> | 供游戏匹配的资源代码。 |
| <code>storms[].cyclonic</code> | 采用气旋式环流。 |
| <code>storms[].eyeFraction</code> | 风眼占风暴半径的比例。 |
| <code>storms[].latitude.max</code> | 适用条件的上界。 |
| <code>storms[].latitude.min</code> | 适用条件的下界。 |
| <code>storms[].latitude.optimum</code> | 最高生成权重对应的条件。 |
| <code>storms[].lifetimeHours.max</code> | 适用条件的上界。 |
| <code>storms[].lifetimeHours.min</code> | 适用条件的下界。 |
| <code>storms[].monthlyWeight</code> | 各月风暴生成权重。 |
| <code>storms[].overLand</code> | 风暴进入陆地后的修正。 |
| <code>storms[].peakMps.deviation</code> | 随机风暴参数的离散程度。 |
| <code>storms[].peakMps.max</code> | 适用条件的上界。 |
| <code>storms[].peakMps.mean</code> | 这个分布的均值。 |
| <code>storms[].peakMps.min</code> | 适用条件的下界。 |
| <code>storms[].radiusKm.max</code> | 适用条件的上界。 |
| <code>storms[].radiusKm.min</code> | 适用条件的下界。 |
| <code>storms[].rain</code> | 风暴带来的降雨。 |
| <code>storms[].rainfallExponent</code> | 降雨影响风暴机会的指数。 |
| <code>storms[].rimFraction</code> | 风暴外缘所占比例。 |
| <code>storms[].slotHours</code> | 事件生成时间窗（小时）。 |
| <code>storms[].speedKmPerHour.max</code> | 适用条件的上界。 |
| <code>storms[].speedKmPerHour.min</code> | 适用条件的下界。 |
| <code>storms[].strengthByGradient.exponent</code> | 气候效应曲线的幂指数。 |
| <code>storms[].strengthByGradient.referenceCelsiusPer1000Km</code> | 每千公里参考温度梯度。 |
| <code>storms[].temperature.max</code> | 适用条件的上界。 |
| <code>storms[].temperature.min</code> | 适用条件的下界。 |
| <code>storms[].temperature.optimum</code> | 最高生成权重对应的条件。 |
| <code>storms[].weatherEvent</code> | 关联的天气事件代码。 |
| <code>vanilla.cloudSpeedPerMps</code> | 单位风速对应的云移动速度。 |
| <code>vanilla.regionRefreshHours</code> | 区域天气刷新间隔（小时）。 |
| <code>vanilla.stormCloudBrightness</code> | 风暴云的亮度。 |
| <code>vanilla.unitsPerMps</code> | 每米每秒折算的游戏风力单位。 |
| <code>vanilla.windLeaseHours</code> | 接管原版风场的持续小时。 |
| <code>vanilla.windResendStrength</code> | 重新发送风力的变化阈值。 |
| <code>waves.ceilingMetres</code> | 浪高上限（米）。 |
| <code>waves.fetchCacheHours</code> | 风区缓存保留的小时。 |
| <code>waves.fetchDirections</code> | 测量风区的方位数。 |
| <code>waves.fetchStepBlocks</code> | 测量上风向连续水面的步距（格）。 |
| <code>waves.kneeMetres</code> | 浪高曲线开始弯折的高度（米）。 |
| <code>waves.maxFetchBlocks</code> | 用于风浪计算的最长上风向水面（格）。 |
| <code>waves.openSeaDepthMetres</code> | 判为开阔深海的水深（米）。 |
| <code>waves.openSeaStepBlocks</code> | 检查开阔水面的步距（格）。 |
| <code>waves.realPolarEquatorMetres</code> | 纬度换算使用的赤道至极点参考距离（米）。 |
| <code>waves.soundingBlocks</code> | 海床测深间距（格）。 |

</details>

<details><summary>assets/roughseas/config/shore.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/shore.json</code> | 设置岸浪爬升、水层、海床类型与沿岸过渡范围。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>band.haloBlocks</code> | 岸线计算向外扩展的格数。 |
| <code>band.highestRiseBlocks</code> | 岸浪爬升的最高格数。 |
| <code>band.refreshMinutes</code> | 岸线数据刷新间隔（分钟）。 |
| <code>band.tickBudgetMilliseconds</code> | 每刻允许的计算耗时（毫秒）。 |
| <code>beds[].conductivity</code> | 海床材料的渗透系数。 |
| <code>beds[].material</code> | 本项采用的材质。 |
| <code>beds[].roughness</code> | 海床表面粗糙度。 |
| <code>beds[].sandy</code> | 此底质是否视作沙质海滩。 |
| <code>faces.foamDecaySeconds</code> | 泡沫的衰减秒数。 |
| <code>faces.impulsiveBreak</code> | 冲击越浪的破碎判定门槛。 |
| <code>faces.impulsiveFactor</code> | 冲击式越浪的强度系数。 |
| <code>faces.impulsiveFreeboard</code> | 冲击式越浪的干舷参数。 |
| <code>faces.impulsivePower</code> | 冲击强度幂指数。 |
| <code>faces.impulsivePowerFactor</code> | 冲击强度幂函数的系数。 |
| <code>faces.jetSpeedRatio</code> | 喷流水速相对参考速度的比例。 |
| <code>faces.largestParcelSide</code> | 最大浪花单元边长。 |
| <code>faces.parcelsPerMetre</code> | 每米生成的浪花单元数。 |
| <code>faces.radiusBlocks</code> | 浪花作用半径（格）。 |
| <code>faces.reachBlocks</code> | 岸浪或反射波的延伸距离（格）。 |
| <code>faces.reflectedSlopeLimit</code> | 反射波允许的最大坡度。 |
| <code>faces.reflectionFactor</code> | 反射波的强度倍率。 |
| <code>faces.reflectionRoughnessRate</code> | 粗糙度削弱反射的速率。 |
| <code>faces.reflectionShape</code> | 反射曲线形状。 |
| <code>faces.reflectionShapeBase</code> | 反射曲线的基础形状。 |
| <code>faces.reflectionShapeRoughness</code> | 粗糙度对形状的修正。 |
| <code>faces.smallestParcelSide</code> | 最小浪花单元边长。 |
| <code>faces.smoothingMaxBlocks</code> | 平滑所用最大距离（格）。 |
| <code>faces.smoothingWavelengths</code> | 以几个波长平滑岸面。 |
| <code>faces.sprayFromFaceBlocks</code> | 从岸壁发射飞沫的偏移（格）。 |
| <code>faces.sprayLandingSeconds</code> | 飞沫落回水面所需秒数。 |
| <code>faces.sprayScatterMetresPerSecond</code> | 飞沫速度的散布（米／秒）。 |
| <code>faces.taperFrom</code> | 波幅开始衰减的位置。 |
| <code>faces.tickMilliseconds</code> | 浪花更新间隔（毫秒）。 |
| <code>faces.toeDepthWaveHeights</code> | 用多少个浪高估计坡脚水深。 |
| <code>runUp.dissipativeFactor</code> | 耗散型海滩的爬升倍率。 |
| <code>runUp.dissipativeIribarren</code> | 判定耗散型海滩的 Iribarren 数。 |
| <code>runUp.eurotopCeiling</code> | 越浪估算的上界系数。 |
| <code>runUp.eurotopCeilingRoot</code> | 越浪上界中根式项的系数。 |
| <code>runUp.eurotopFactor</code> | EurOtop 越浪公式的系数。 |
| <code>runUp.incidentSwashFactor</code> | 入射波对上冲水层幅度的系数。 |
| <code>runUp.infragravitySwash</code> | 长周期重力波对冲洗带的作用量。 |
| <code>runUp.sandyMaxSlope</code> | 判为沙滩的最大坡度。 |
| <code>runUp.setupSlopeFactor</code> | 滩坡使平均水位升高的系数。 |
| <code>runUp.slopeSearchBlocks</code> | 测算滩坡的范围（格）。 |
| <code>runUp.spectralPeriodRatio</code> | 频谱周期的换算比例。 |
| <code>runUp.stockdonFactor</code> | Stockdon 岸浪爬升模型的倍率。 |
| <code>runUp.wallSlope</code> | 岸壁计算使用的坡度。 |
| <code>sheet.lensDepthRatio</code> | 薄水层深度相对浪高的比例。 |
| <code>sheet.uprushFriction</code> | 上冲水层与海床的摩擦。 |

</details>

<details><summary>assets/roughseas/config/soundscape.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/soundscape.json</code> | 设置海声探测间隔、岸浪声、波峰声、船壳声和划桨音量。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>background</code> | 是否播放背景海声。 |
| <code>beds.easeSeconds</code> | 声音淡入淡出的秒数。 |
| <code>beds.loops[].lufs</code> | 声音响度的校准值或曲线（LUFS）。 |
| <code>beds.loops[].share</code> | 各声音层的混合权重曲线。 |
| <code>beds.loops[].share[]</code> | 各声音层的混合权重曲线。 |
| <code>beds.loops[].sound</code> | 播放的声音资源。 |
| <code>beds.lufs</code> | 声音响度的校准值或曲线（LUFS）。 |
| <code>beds.lufs[]</code> | 声音响度的校准值或曲线（LUFS）。 |
| <code>crests.hiss.perSecond</code> | 每秒触发音效的频率。 |
| <code>crests.hiss.sound</code> | 播放的声音资源。 |
| <code>crests.hiss.volume</code> | 播放音量或其变化曲线。 |
| <code>crests.hiss.volume[]</code> | 播放音量或其变化曲线。 |
| <code>crests.metres</code> | 所用距离阈值（米）。 |
| <code>crests.plunge.perSecond</code> | 每秒触发音效的频率。 |
| <code>crests.plunge.sound</code> | 播放的声音资源。 |
| <code>crests.plunge.volume</code> | 播放音量或其变化曲线。 |
| <code>crests.plunge.volume[]</code> | 播放音量或其变化曲线。 |
| <code>crests.range</code> | 这个音源可听见的范围。 |
| <code>crests.spreadDegrees</code> | 音源方向的角度分布。 |
| <code>hull.breakVolume</code> | 船体破损音量。 |
| <code>hull.hardFromSeverity</code> | 播放猛烈船体冲击声所需的严重程度。 |
| <code>hull.models.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>hull.models.*.bark.break</code> | 部件破裂时使用的音效。 |
| <code>hull.models.*.bark.harm</code> | 船体受损时的音效。 |
| <code>hull.models.*.bark.knock</code> | 轻撞时的音效。 |
| <code>hull.models.*.hide.break</code> | 部件破裂时使用的音效。 |
| <code>hull.models.*.hide.harm</code> | 船体受损时的音效。 |
| <code>hull.models.*.hide.knock</code> | 轻撞时的音效。 |
| <code>hull.models.*.reed.break</code> | 部件破裂时使用的音效。 |
| <code>hull.models.*.reed.hard</code> | 猛烈撞击的声音。 |
| <code>hull.models.*.reed.knock</code> | 轻撞时的音效。 |
| <code>hull.models.*.wood.break</code> | 部件破裂时使用的音效。 |
| <code>hull.models.*.wood.harm</code> | 船体受损时的音效。 |
| <code>hull.models.*.wood.knock</code> | 轻撞时的音效。 |
| <code>hull.range</code> | 这个音源可听见的范围。 |
| <code>hull.volume</code> | 播放音量或其变化曲线。 |
| <code>hull.volume[]</code> | 播放音量或其变化曲线。 |
| <code>seaFromMetres</code> | 开始计入海声的距离阈值（米）。 |
| <code>seaProbeBlocks</code> | 检测海面的距离（格）。 |
| <code>shore.breakingStrength</code> | 碎浪强度到声音响应的映射。 |
| <code>shore.breakingStrength[]</code> | 碎浪强度到声音响应的映射。 |
| <code>shore.surfBlockCount</code> | 用多少个岸浪方块估算音量。 |
| <code>shore.surf[].fromMetres</code> | 开始应用此音效的米数门槛。 |
| <code>shore.surf[].gain</code> | 该声部的增益。 |
| <code>shore.surf[].sound</code> | 播放的声音资源。 |
| <code>updateSeconds</code> | 更新计算的秒数间隔。 |
| <code>vanillaRowingVolume</code> | 原版划桨音量。 |
| <code>water.leak.sound</code> | 播放的声音资源。 |
| <code>water.leak.volume</code> | 播放音量或其变化曲线。 |
| <code>water.leak.volume[]</code> | 播放音量或其变化曲线。 |
| <code>water.listenMetres</code> | 水声的监听距离（米）。 |
| <code>water.pour.sound</code> | 播放的声音资源。 |
| <code>water.pour.volume</code> | 播放音量或其变化曲线。 |
| <code>water.pour.volume[]</code> | 播放音量或其变化曲线。 |
| <code>water.range</code> | 这个音源可听见的范围。 |
| <code>water.slam.sound</code> | 播放的声音资源。 |
| <code>water.slam.volume</code> | 播放音量或其变化曲线。 |
| <code>water.slam.volume[]</code> | 播放音量或其变化曲线。 |
| <code>water.slap.sound</code> | 播放的声音资源。 |
| <code>water.slap.volumePerMetre</code> | 每米波动对音量的增量。 |
| <code>water.slosh.sound</code> | 播放的声音资源。 |
| <code>water.slosh.volume</code> | 播放音量或其变化曲线。 |
| <code>water.slosh.volume[]</code> | 播放音量或其变化曲线。 |
| <code>water.splash.fullFromMetres</code> | 达到满音量的距离（米）。 |
| <code>water.splash.sound</code> | 播放的声音资源。 |
| <code>water.splash.volumePerMetre</code> | 每米波动对音量的增量。 |
| <code>water.strongSlap.sound</code> | 播放的声音资源。 |
| <code>water.strongSlap.volumePerMetre</code> | 每米波动对音量的增量。 |
| <code>water.strongSlapFromMetres</code> | 转为强拍水声的距离门槛（米）。 |

</details>

<details><summary>assets/roughseas/config/storms.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/storms.json</code> | 设置风暴更新间隔、舱底进水、系泊受力、搁浅、雷击和风眼。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>ashore.coarseSearchStride</code> | 粗略搜索的步长。 |
| <code>ashore.fineSearchBlocks</code> | 精细搜索的范围（格）。 |
| <code>ashore.hazardPerSquareMetreHour</code> | 每平方米每小时的危险率。 |
| <code>ashore.maxSamples</code> | 一次处理的采样数上限。 |
| <code>ashore.minHours</code> | 搁浅状态所需的最少小时。 |
| <code>ashore.rollDelaySeconds</code> | 搁浅后计算横摇的延迟秒数。 |
| <code>ashore.shoreSearchBlocks</code> | 搜寻岸线的格数。 |
| <code>ashore.surfReachPerMetre</code> | 每米浪高对应的岸浪影响距离。 |
| <code>bilge.rainMillimetresPerHour</code> | 舱底雨水的降雨强度（毫米／小时）。 |
| <code>drift.logSeconds</code> | 记录诊断日志的间隔（秒）。 |
| <code>drift.syncSeconds</code> | 同步船体漂移的秒数间隔。 |
| <code>eye.shiftAboveBlocks</code> | 开始应用视点偏移的高度门槛（格）。 |
| <code>eye.shiftPerBlock</code> | 随格数变化的视点偏移倍率。 |
| <code>lightning</code> | 闪电和雷鸣参数。 |
| <code>lightning.attractBlocksPerMastMetre</code> | 每米桅高增加的引雷范围（格）。 |
| <code>lightning.minCelsius</code> | 允许雷击的最低摄氏温度。 |
| <code>lightning.minPresence</code> | 当地被风暴覆盖的最低强度比例。 |
| <code>lightning.rangeBlocks</code> | 判定范围（格）。 |
| <code>lightning.strikesPerMinute</code> | 每分钟落雷次数。 |
| <code>lightning.tallestMastMetres</code> | 计算引雷时使用的桅杆高度上界（米）。 |
| <code>mooring.anchorFullScope</code> | 锚绳充分伸展的长度比。 |
| <code>mooring.anchorStoneDensity</code> | 石锚密度。 |
| <code>mooring.anchoredExposure</code> | 锚泊时对风暴的暴露比例。 |
| <code>mooring.rockHold</code> | 岩底锚的抓力。 |
| <code>mooring.sandHold</code> | 沙底锚的抓力。 |
| <code>mooring.stakeRope</code> | 系船桩绳索参数。 |
| <code>response.heaveDamping</code> | 船体升沉的阻尼。 |
| <code>response.rollDamping</code> | 船体横摇的阻尼。 |
| <code>surface.aimSeconds</code> | 水面追随目标状态的时间（秒）。 |
| <code>surface.fullFoamMetres</code> | 泡沫达到完整效果的阈值（米）。 |
| <code>surface.minLengthBlocks</code> | 最短波长（格）。 |
| <code>surface.settleSeconds</code> | 水面模拟趋于稳定的秒数。 |
| <code>surface.shore.boreCelerityShare</code> | 涌潮相对参考波速的比例。 |
| <code>surface.shore.boreFrontSlope</code> | 涌潮前缘的坡度。 |
| <code>surface.shore.breakingDissipation</code> | 碎浪耗散的强度。 |
| <code>surface.shore.deepestBlocks</code> | 纳入模拟的最深水层（格）。 |
| <code>surface.shore.edgeFadeBlocks</code> | 边缘逐渐淡出的距离（格）。 |
| <code>surface.shore.mapBlocks</code> | 水面计算图的尺寸（格）。 |
| <code>surface.shore.moveBlocks</code> | 刷新位置时的移动门槛（格）。 |
| <code>surface.shore.refreshSeconds</code> | 刷新海床或水面数据的秒数。 |
| <code>surface.shore.waterAttenuation</code> | 光在水中衰减的程度。 |
| <code>surface.shore.wetReflectance</code> | 湿表面反射率。 |
| <code>surface.shortWaves.bands[].anglesDegrees</code> | 波分量的方向角列表。 |
| <code>surface.shortWaves.bands[].fromBlocks</code> | 开始切换波面效果的距离（格）。 |
| <code>surface.shortWaves.bands[].toBlocks</code> | 结束切换波面效果的距离（格）。 |
| <code>surface.shortWaves.phillipsConstant</code> | 波谱能量的 Phillips 常数。 |
| <code>surface.steepness</code> | 波的陡度。 |
| <code>surface.stretch</code> | 波面的延伸倍率。 |
| <code>surface.tessellation.maxLevel</code> | 水面细分或效果的最高层级。 |
| <code>surface.tessellation.reachMetres</code> | 波面效果延伸的距离（米）。 |
| <code>surface.trains[].angleDegrees</code> | 该波分量的角度。 |
| <code>surface.trains[].energy</code> | 波分量的能量。 |
| <code>surface.trains[].lengthFactor</code> | 波长倍率。 |
| <code>surface.turnDegrees</code> | 波向转变的角度。 |
| <code>surface.whitecaps[].caps</code> | 此风级白浪覆盖的份额。 |
| <code>surface.whitecaps[].force</code> | 蒲福风级编号。 |
| <code>surface.whitecaps[].spray</code> | 此风级飞沫的强度。 |
| <code>surface.whitecaps[].streaks</code> | 此风级泡沫条纹的强度。 |
| <code>swamping.capsizes</code> | 允许船体因涌水而倾覆。 |
| <code>swamping.freeSurfaceCapsize</code> | 舱内自由水面造成倾覆的系数。 |
| <code>swamping.freeSurfaceRoll</code> | 舱内自由水面对横摇的加成。 |
| <code>swamping.speedExponent</code> | 涌水效应随航速增长的指数。 |
| <code>tickSeconds</code> | 风暴模拟每次更新间隔（秒）。 |
| <code>waves.breakingCrestRatio</code> | 碎浪波峰占浪高的比例。 |
| <code>waves.breakingDepthRatio</code> | 水深和浪高达到何种比例时碎浪。 |
| <code>waves.breakingSteepness</code> | 达到何种陡度时浪峰破碎。 |
| <code>waves.crestRatio</code> | 正常波峰占浪高的比例。 |
| <code>waves.freshWaterDensity</code> | 淡水密度。 |
| <code>waves.minHeight</code> | 参加结算的最小浪高。 |
| <code>waves.plungeDistance</code> | 卷破波的落水距离区间。 |
| <code>waves.plungingIribarren</code> | 卷破波适用的 Iribarren 数区间。 |
| <code>waves.plungingShareAtSea</code> | 远海中卷破波的比例。 |
| <code>waves.plungingSpeedRatio</code> | 卷破时的相对速度倍率。 |
| <code>waves.shippedWaterFraction</code> | 上浪水量中进入船舱的比例。 |
| <code>waves.slamCoefficient</code> | 浪拍船体的冲击系数。 |
| <code>waves.waterDensity</code> | 海水密度。 |
| <code>waves.whitecapCoefficient</code> | 白浪覆盖率公式的系数。 |
| <code>waves.whitecapExponent</code> | 白浪覆盖率的风速指数。 |

</details>

<details><summary>assets/roughseas/config/vessels/canoebarks.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/canoebarks.json</code> | 按树皮材料指定树皮舟的物理参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按树种登记可用于造舟的树皮和说明。 |

</details>

<details><summary>assets/roughseas/config/vessels/damage.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/damage.json</code> | 定义船体受损条件和损伤响应。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>broadSources</code> | 按广域受力处理的伤害来源。 |
| <code>cutShare</code> | 切割伤害的份额。 |
| <code>defaultJoulesPerDamage</code> | 无专属规则时每点船损需多少焦耳。 |
| <code>joulesPerDamage</code> | 按来源指定每点船体损伤对应的焦耳数。 |
| <code>variation</code> | 按冲击类型设置伤害的变动范围。 |

</details>

<details><summary>assets/roughseas/config/vessels/drag.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/drag.json</code> | 定义船型的水阻和速度损失。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>bowDrag</code> | 船首阻力。 |
| <code>formFactor</code> | 船型对阻力的修正系数。 |
| <code>kinematicViscosity</code> | 水的运动黏度。 |
| <code>sideDrag</code> | 船侧阻力。 |
| <code>transitionReynolds</code> | 判断阻力状态转换的雷诺数。 |

</details>

<details><summary>assets/roughseas/config/vessels/hides.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/hides.json</code> | 定义皮船使用的兽皮材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>dryDays</code> | 干燥所需天数。 |
| <code>keepCelsius</code> | 计算保存期时的参考摄氏温度。 |
| <code>keepQ10</code> | 温度每升高 10°C 对保存期的倍率。 |
| <code>kilogramsASquareMetre</code> | 每平方米皮革的重量（千克）。 |
| <code>squareMetresASection</code> | 每段皮船壳需要的皮革面积（平方米）。 |
| <code>stages.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>stages.*.keepDays</code> | 这种皮料的基准保存天数。 |
| <code>stages.*.uptake</code> | 该阶段皮料吸水的程度。 |

</details>

<details><summary>assets/roughseas/config/vessels/hull.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/hull.json</code> | 定义船壳几何及浮力模拟参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>crackSquareCentimetres</code> | 裂口面积（平方厘米）。 |
| <code>dischargeCoefficient</code> | 裂口的流量系数。 |
| <code>sideCrackShare</code> | 侧面裂口占比。 |
| <code>soakedStrengthShare</code> | 湿透后保留的材料强度比例。 |

</details>

<details><summary>assets/roughseas/config/vessels/mass.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/mass.json</code> | 定义船体质量相关参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>containerKg</code> | 按种类指定空容器的重量（千克）。 |

</details>

<details><summary>assets/roughseas/config/vessels/materials.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/materials.json</code> | 定义造船材料的物理属性。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.crushStrength</code> | 材料抗压强度。 |
| <code>*.cutToughness</code> | 材料抗切割破坏的韧性。 |
| <code>*.densificationStrain</code> | 材料压实的应变阈值。 |
| <code>*.density</code> | 材料或身体节段的密度，用来计算浮力和质量。 |
| <code>*.elongation</code> | 材料失效前的伸长量。 |
| <code>*.strength</code> | 材料抵抗载荷的强度。 |
| <code>*.tensileStrength</code> | 材料抗拉强度。 |
| <code>*.toughness</code> | 材料抵抗断裂的韧性。 |

</details>

<details><summary>assets/roughseas/config/vessels/notwood.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/notwood.json</code> | 列出应从木材匹配中排除的代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按代码排除被误认作木材的物品。 |

</details>

<details><summary>assets/roughseas/config/vessels/rapids.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/rapids.json</code> | 定义船只在急流中的响应。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>block</code> | 识别该急流水体的方块代码。 |
| <code>joulesPerSecond</code> | 急流每秒向船施加的能量（焦耳）。 |

</details>

<details><summary>assets/roughseas/config/vessels/woodrecipes.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/vessels/woodrecipes.json</code> | 按制船配方识别所用木料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].height</code> | 合成布局高度。 |
| <code>[].ingredientPattern</code> | 各原料在合成网格中的排列。 |
| <code>[].ingredients.*.allowedVariants</code> | 允许的物品变体。 |
| <code>[].ingredients.*.code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients.*.isTool</code> | 此材料是否作为工具参与配方。 |
| <code>[].ingredients.*.name</code> | 此项定义的名称。 |
| <code>[].ingredients.*.returnedStack.code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients.*.returnedStack.type</code> | 选择物品、方块或数据类型。 |
| <code>[].ingredients.*.tags</code> | 匹配用的物品标签。 |
| <code>[].ingredients.*.type</code> | 选择物品、方块或数据类型。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].output.code</code> | 供游戏匹配的资源代码。 |
| <code>[].output.quantity</code> | 每批件数。 |
| <code>[].output.type</code> | 选择物品、方块或数据类型。 |
| <code>[].shapeless</code> | 是否忽略配方形状。 |
| <code>[].width</code> | 合成布局宽度。 |

</details>

<details><summary>assets/roughseas/config/wind.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/wind.json</code> | 设置空气密度、参考高度、风速梯度及船体风阻。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>airKgPerCubicMetre</code> | 空气密度（千克／立方米）。 |
| <code>airMetresSquaredPerSecond</code> | 空气运动黏度（平方米／秒）。 |
| <code>bluffDrag</code> | 钝体对风的阻力系数。 |
| <code>gradientExponent</code> | 风速随高度变化的指数。 |
| <code>logSeconds</code> | 记录诊断日志的间隔（秒）。 |
| <code>referenceHeightMetres</code> | 参考风速的高度（米）。 |

</details>

<details><summary>assets/roughseas/config/windpatterns/beaufort.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/roughseas/config/windpatterns/beaufort.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].strength</code> | 材料抵抗载荷的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].strengthNoise</code> | 为基础风力添加噪声。 |
| <code>[].strengthNoise.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].strengthNoise.frequencies</code> | 各层噪声的频率。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/seas here</code> | controlserver，游戏内玩家 | 读取本人位置的海况与风浪。 | <code>/seas here</code> |
| <code>/seas ocean</code> | controlserver，游戏内玩家 | 查看本人位置的海洋图、世界校准结果与上风向风区长度。 | <code>/seas ocean</code> |
| <code>/seas budget</code> | controlserver | 读取服务端海况模拟耗时。 | <code>/seas budget</code> |
| <code>/seas storms [范围]</code> | controlserver，游戏内玩家 | 按距离列出活动风暴，默认 10000 格。 | <code>/seas storms 1000</code> |
| <code>/seas forecast &lt;类型&gt; [天数] [范围] [条数] [位置]</code> | controlserver，游戏内玩家 | 预报风暴峰值。类型为 squall、gale、hurricane 或 any，条数为 0 时列出全部。 | <code>/seas forecast any 3 10000 3</code> |
| <code>/seas passing &lt;类型&gt; [天数] [边长] [条数] [位置]</code> | controlserver，游戏内玩家 | 按到达顺序查看经过该地区的风暴。 | <code>/seas passing any 3 800 3</code> |
| <code>/seas stage &lt;squall&#124;gale&#124;hurricane&#124;clear&gt; [峰值] [半径]</code> | controlserver，游戏内玩家 | 在当地试演风暴，clear 取消。 | <code>/seas stage clear</code> |
| <code>/seas currents [范围]</code> | controlserver，游戏内玩家 | 列出附近最暖、最冷与最快的洋流，最大 8000 格。 | <code>/seas currents 1000</code> |
| <code>/vessels budget</code> | controlserver | 查看船体模拟耗时。 | <code>/vessels budget</code> |
| <code>/storms budget</code> | controlserver | 查看风暴作用于船只的耗时。 | <code>/storms budget</code> |
| <code>/shore here</code> | controlserver，游戏内玩家 | 查看脚下海岸地形和岸浪爬升情况。 | <code>/shore here</code> |
| <code>/shore budget</code> | controlserver | 读取岸边水面模拟的服务端耗时。 | <code>/shore budget</code> |
| <code>/roughseas extremeweather</code> | controlserver | 查看海浪系统接入的 Extreme Weather 设置。 | <code>/roughseas extremeweather</code> |
| <code>.seas</code> | 客户端 | 读取客户端接收到的当地海况。 | <code>.seas</code> |
| <code>.sounds shore [半径]</code> | 客户端 | 检查岸边浪声来源，默认 24 格。 | <code>.sounds shore 8</code> |
| <code>.sounds vessels</code> | 客户端 | 检查听距内各船的声音。 | <code>.sounds vessels</code> |
| <code>.surface waves &lt;true&#124;false&gt;</code> | 客户端 | 开关海浪的调试显示。 | <code>.surface waves true</code> |
| <code>.surface foam &lt;true&#124;false&gt;</code> | 客户端 | 开关海面泡沫的显示。 | <code>.surface foam true</code> |
| <code>.surface shore &lt;true&#124;false&gt;</code> | 客户端 | 开关岸线效果的调试显示。 | <code>.surface shore true</code> |
| <code>.surface reflection &lt;true&#124;false&gt;</code> | 客户端 | 开关水面反射。 | <code>.surface reflection true</code> |
| <code>.surface lag &lt;true&#124;false&gt;</code> | 客户端 | 切换波峰是否随海床转向，关闭可比较直线波峰。 | <code>.surface lag true</code> |
| <code>.surface energy &lt;true&#124;false&gt;</code> | 客户端 | 切换海床对波列能量和波高的影响，关闭后按深水波高绘制。 | <code>.surface energy true</code> |
| <code>.surface tessellation &lt;true&#124;false&gt;</code> | 客户端 | 对玩家附近的水面细分绘制，关闭后每个水方块只绘制一个四边形。 | <code>.surface tessellation true</code> |
| <code>.surface colours &lt;true&#124;false&gt; [最低] [最高]</code> | 客户端 | 用颜色显示水面高度，可选高度范围。 | <code>.surface colours true 0 2</code> |
| <code>.surface map &lt;height&#124;phase&#124;breaking&#124;foam&#124;sheet&gt;</code> | 客户端 | 选择海面调试图层。 | <code>.surface map height</code> |
| <code>.surface profile [格数] [前移格数]</code> | 客户端 | 采样沿线的海面剖面。 | <code>.surface profile 16 0</code> |
| <code>.surface bed [格数]</code> | 客户端 | 读取附近海床与冲浪带。 | <code>.surface bed 16</code> |
| <code>.surface probe &lt;X偏移&gt; &lt;Z偏移&gt;</code> | 客户端 | 查询指定点的水面组成。 | <code>.surface probe 5 0</code> |
| <code>.surface watch &lt;X偏移&gt; &lt;Z偏移&gt; [秒]</code> | 客户端 | 连续记录指定点，默认 30 秒。 | <code>.surface watch 5 0 10</code> |
| <code>.surface trace [秒]</code> | 客户端 | 逐帧记录船姿，默认 3 秒。 | <code>.surface trace 10</code> |
| <code>.surface samplers</code> | 客户端 | 列出海面着色器的纹理采样单元。 | <code>.surface samplers</code> |
| <code>.surface reload</code> | 客户端 | 重新编译本机海面着色器。 | <code>.surface reload</code> |

[配方与游戏内手册](/reference/recipes/roughseas)

[返回模组清单](/mods/)
<!-- generated:end -->
