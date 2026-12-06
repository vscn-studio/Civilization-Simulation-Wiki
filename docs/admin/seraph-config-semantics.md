<!-- generated:start -->
# 生存配置：中文含义、当前值与校验

这里列出服务器配置表中的当前值。修改文件后按[配置操作流程](/pack/configuration)重启并验证。

## 阅读方法

每项先给中文含义，再保留可搜索的原字段。危险参数、病原负荷和概率不是同一种数值，不能统一换算为百分比。

| 中文含义 | 原字段路径 | 当前值 | 校验说明 |
| --- | --- | --- | --- |
| 控制角色因困倦合眼时是否出现一次视角偏转。 | <code>/EnableDrowsyMovement</code> | <code>true</code> | true 开启，false 关闭。 |
| 控制生存模式下症状、护理和临床伤害等效果是否作用于角色。 | <code>/EnableClinicalEffects</code> | <code>true</code> | true 开启，false 关闭。 |
| 开启后，在生存模式且临床效果启用时向客户端发送症状视觉反馈。 | <code>/EnableSymptomVisuals</code> | <code>true</code> | true 开启，false 关闭。 |
| 伤口感染危险率／秒 | <code>/WoundInfectionHazardPerSecond</code> | <code>5e-05</code> | 0～0.01，含两端。 |
| 呼吸道传播单位／秒 | <code>/RespiratoryTransmissionUnitsPerSecond</code> | <code>0.005</code> | 0～1，含两端。 |
| 物品呼吸防护比例表 | <code>/RespiratoryProtectionByCode</code> | <code>{}</code> | 最多 256 项。每项键长 1～128，值为 0～1 的防护比例。 |
| 方块呼吸道病原来源表 | <code>/RespiratorySourcesByBlockCode</code> | <code>{}</code> | 最多 256 项。键须含资源域和冒号，长度 1～128。每项强度大于 0 且不超过 1。 |
| 浴水降温半衰期（秒） | <code>/BathWaterCoolingHalfLifeSeconds</code> | <code>5400</code> | 60～604800，含两端。 |
| 浴水热灭活系数／度秒 | <code>/BathWaterThermalKillPerDegreeSecond</code> | <code>2e-05</code> | 0～0.01，含两端。 |
| 间接暴露危险率／游戏小时 | <code>/DiseaseExposure/IndirectHazardPerGameHour</code> | <code>0.1</code> | 0～10，含两端。 |
| 虫媒附着危险率／游戏小时 | <code>/DiseaseExposure/VectorLandingHazardPerGameHour</code> | <code>0.05</code> | 0～10，含两端。 |
| 虫媒成熟时间（游戏小时） | <code>/DiseaseExposure/VectorMaturationGameHours</code> | <code>2</code> | 0.01～1000，含两端。 |
| 虫媒带病概率参数 | <code>/DiseaseExposure/VectorInfectiousChance</code> | <code>0.1</code> | 0～1，含两端。 |
| 虫媒叮咬危险参数 | <code>/DiseaseExposure/VectorBiteHazard</code> | <code>0.2</code> | 0～100，含两端。 |
| 咬伤危险参数 | <code>/DiseaseExposure/BiteHazard</code> | <code>0.8</code> | 0～100，含两端。 |
| 败血症每 10 游戏分钟伤害 | <code>/DiseaseExposure/SepsisHpPerTenGameMinutes</code> | <code>5</code> | 0～100，含两端。 |
| 败血症危险条件持续时间（小时） | <code>/DiseaseExposure/SepsisOnsetHours</code> | <code>2</code> | 0.01～1000，含两端。 |
| 败血症恢复条件持续时间（小时） | <code>/DiseaseExposure/SepsisRecoveryHours</code> | <code>2</code> | 0.01～1000，含两端。 |
| 池塘水的基础浑浊度 | <code>/SurfaceWater/PondTurbidity</code> | <code>0.3</code> | 0～1。 |
| 湖水的基础浑浊度 | <code>/SurfaceWater/LakeTurbidity</code> | <code>0.16</code> | 0～1。 |
| 河水的基础浑浊度 | <code>/SurfaceWater/RiverTurbidity</code> | <code>0.1</code> | 0～1。 |
| 池塘天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 | <code>/SurfaceWater/PondShigellaPerL</code> | <code>50</code> | 0～100。 |
| 湖泊天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 | <code>/SurfaceWater/LakeShigellaPerL</code> | <code>35</code> | 0～100。 |
| 河流天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 | <code>/SurfaceWater/RiverShigellaPerL</code> | <code>20</code> | 0～100。 |
| 水质参数是否通过校验，由模组计算 | <code>/SurfaceWater/Valid</code> | <code>true</code> | 只读。由本组浑浊度和微生物负荷的校验结果自动生成。 |
| 脏污地面引起的脏污增量／游戏小时 | <code>/Sanitation/DirtyGroundPerGameHour</code> | <code>0.0025</code> | 每游戏小时允许 0～10。 |
| 每污染点的脏污增量／游戏小时 | <code>/Sanitation/PollutionPerPointPerGameHour</code> | <code>0.00025</code> | 每游戏小时允许 0～10。 |
| 脏水造成的脏污增量／游戏小时 | <code>/Sanitation/DirtyWaterRisePerGameHour</code> | <code>0.006</code> | 每游戏小时允许 0～10。 |
| 洁净水清洁速率／游戏小时 | <code>/Sanitation/CleanWaterFallPerGameHour</code> | <code>0.5</code> | 每游戏小时允许 0～10。 |
| 雨水清洗速率／游戏小时 | <code>/Sanitation/RainWashPerGameHour</code> | <code>0.1</code> | 每游戏小时允许 0～10。 |
| 清洁状态时长（游戏小时） | <code>/Sanitation/CleanGameHours</code> | <code>24</code> | 0～1000，含两端。 |
| 洗浴状态时长（游戏小时） | <code>/Sanitation/BathedGameHours</code> | <code>72</code> | 0～1000，含两端。 |
| 冷热适应训练时间（小时） | <code>/ThermalAdaptation/TrainingHours</code> | <code>168</code> | 1～10000，含两端。 |
| 适应衰减半衰期（小时） | <code>/ThermalAdaptation/DecayHalfLifeHours</code> | <code>72</code> | 1～10000，含两端。 |
| 急性疼痛半衰期（小时） | <code>/Pain/AcuteHalfLifeHours</code> | <code>2</code> | 0.01～1000，含两端。 |
| 慢速急性疼痛半衰期（小时） | <code>/Pain/SlowAcuteHalfLifeHours</code> | <code>6</code> | 0.01～1000，含两端。 |
| 基础造血速率（毫升／游戏小时） | <code>/Circulation/RegenerationMlPerGameHour</code> | <code>180</code> | 0～10000，含两端。 |
| 基础过滤速率（毫升／游戏小时） | <code>/Circulation/FiltrationMlPerGameHour</code> | <code>72</code> | 0～10000，含两端。 |
| 按游戏日历单独推进休息时的乳酸清除量（克／游戏小时）。角色的站立、步行与坐姿恢复使用下列现实秒半衰期。 | <code>/Circulation/LactateClearanceGPerGameHour</code> | <code>400</code> | 0～10000，含两端。 |
| 站立乳酸半衰期（现实秒） | <code>/Circulation/LactateStandingHalfLifeSeconds</code> | <code>180</code> | 60～1800，含两端。 |
| 步行乳酸半衰期（现实秒） | <code>/Circulation/LactateWalkingHalfLifeSeconds</code> | <code>300</code> | 60～3600，含两端。 |
| 坐姿乳酸半衰期（现实秒） | <code>/Circulation/LactateSeatedHalfLifeSeconds</code> | <code>150</code> | 60～1800，含两端。 |
| 肾脏反应毒性阈值 | <code>/Circulation/RenalToxicityThreshold</code> | <code>0.5</code> | 0～1，含两端。 |
| 肾脏反应基础倍率 | <code>/Circulation/RenalBasalMultiplier</code> | <code>1.55</code> | 1～3，含两端。 |
| 肾脏反应清除倍率 | <code>/Circulation/RenalClearanceMultiplier</code> | <code>2</code> | 1～3，含两端。 |
| 兼容旧版的电解质扣除系数。当前版本的额外肾脏过滤不消耗电解质。 | <code>/Circulation/RenalElectrolytesMgPerExtraMl</code> | <code>0</code> | 0～1000，含两端。 |
| 疾跑爆发时长（现实秒） | <code>/Exertion/BurstSeconds</code> | <code>3</code> | 1～10，含两端。 |
| 疾跑转为快跑的过渡时间（现实秒） | <code>/Exertion/BurstTransitionSeconds</code> | <code>1</code> | 0.2～5，含两端。 |
| 疾跑爆发再次就绪的间隔（现实秒） | <code>/Exertion/BurstRearmSeconds</code> | <code>2</code> | 1～30，含两端。 |
| 快跑速度增益参数 | <code>/Exertion/RunningSpeedGain</code> | <code>0.8</code> | 0.5～0.95，含两端。慢跑增益必须低于快跑增益。 |
| 快跑每现实秒耐力消耗 | <code>/Exertion/RunningStaminaPerSecond</code> | <code>0.009</code> | 大于 0 且小于或等于 0.02。 |
| 慢跑速度增益参数 | <code>/Exertion/JoggingSpeedGain</code> | <code>0.25</code> | 0.05～0.5，含两端。慢跑增益必须低于快跑增益。 |
| 快跑降速的耐力阈值 | <code>/Exertion/RunningSlowdownStamina</code> | <code>0.2</code> | 0.1～0.5，含两端。 |
| 停止强动作后的体力恢复等待时间（现实秒） | <code>/Exertion/RestDelaySeconds</code> | <code>2</code> | 0～60，含两端。 |
| 坐姿恢复时间（现实秒） | <code>/Exertion/SeatedRecoverySeconds</code> | <code>25</code> | 1～3600，含两端。 |
| 站立恢复时间（现实秒） | <code>/Exertion/StandingRecoverySeconds</code> | <code>50</code> | 1～3600，含两端。 |
| 步行恢复时间（现实秒） | <code>/Exertion/WalkingRecoverySeconds</code> | <code>100</code> | 1～3600，含两端。 |
| 解除体力锁定的耐力阈值 | <code>/Exertion/UnlockStamina</code> | <code>0.2</code> | 0.1～1，含两端。 |
| 力竭跳跃冷却（现实秒） | <code>/Exertion/ExhaustedJumpCooldownSeconds</code> | <code>3</code> | 1～10，含两端。 |
| 解除锁定的乳酸比例阈值 | <code>/Exertion/UnlockLactateRatio</code> | <code>0.6</code> | 大于 0 且小于 1。 |
| 消化吞吐量（克／游戏小时） | <code>/DigestionGPerGameHour</code> | <code>1667</code> | 1～10000，含两端。 |
| 胃水排空半衰期（小时） | <code>/Digestion/WaterHalfLifeHours</code> | <code>0.3333333333333333</code> | 0.01～168，含两端。 |
| 碳水排空半衰期（小时） | <code>/Digestion/CarbohydrateHalfLifeHours</code> | <code>1.5</code> | 0.01～168，含两端。 |
| 蛋白质排空半衰期（小时） | <code>/Digestion/ProteinHalfLifeHours</code> | <code>2</code> | 0.01～168，含两端。 |
| 脂肪排空半衰期（小时） | <code>/Digestion/FatHalfLifeHours</code> | <code>3</code> | 0.01～168，含两端。 |
| 残渣排空半衰期（小时） | <code>/Digestion/ResidueHalfLifeHours</code> | <code>3</code> | 0.01～168，含两端。 |
| 胃内微量营养素排空一半所需的游戏小时 | <code>/Digestion/MicronutrientHalfLifeHours</code> | <code>2</code> | 0.01～168，含两端。 |
| 蛋白质消化相对基础吞吐量的减慢倍率 | <code>/Digestion/ProteinDigestSlowMul</code> | <code>2.25</code> | 1～10，含两端。 |
| 水吸收速率上限（毫升／小时） | <code>/Digestion/WaterMlPerHour</code> | <code>2000</code> | 1～10000，含两端。 |
| 基础失水量（克／游戏小时） | <code>/BasalWaterLossGPerGameHour</code> | <code>75</code> | 0～10000，含两端。 |
| 旧版每游戏小时的尿量（毫升）。当前生存模拟将尿量维持在 0，修改此值不会改变失水。 | <code>/UrineProductionMlPerGameHour</code> | <code>60</code> | 兼容旧配置。此版本的服务端不会读取该值来推进尿量。 |
| 肠道疾病失水参数（升／小时） | <code>/EntericWaterLossLPerHour</code> | <code>0.5</code> | 0～10，含两端。 |
| 临床伤害倍率 | <code>/ClinicalDamageMultiplier</code> | <code>1</code> | 0～10，含两端。 |
| 伤势行动效果开关 | <code>/EnableInjuryActionEffects</code> | <code>true</code> | true 开启，false 关闭。 |
| 配置格式标识 | <code>/Format</code> | <code>"seraph.release.config"</code> | 固定填写 seraph.release.config。 |
| 配置格式版本 | <code>/ConfigVersion</code> | <code>1</code> | 此版本固定为整数 1。 |
| 睡压上升时间（显式游戏小时，非空时覆盖秒值） | <code>/SleepPressureRiseGameHours</code> | <code>null</code> | 可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。 |
| 睡压恢复时间（显式游戏小时，非空时覆盖秒值） | <code>/SleepPressureRecoveryGameHours</code> | <code>null</code> | 可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。 |
| 疲劳上升时间（显式游戏小时，非空时覆盖秒值） | <code>/FatigueRiseGameHours</code> | <code>null</code> | 可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。 |
| 睡眠恢复疲劳时间（显式游戏小时，非空时覆盖秒值） | <code>/FatigueSleepRecoveryGameHours</code> | <code>null</code> | 可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。 |
| 坐姿恢复疲劳时间（显式游戏小时，非空时覆盖秒值） | <code>/FatigueSeatedRecoveryGameHours</code> | <code>null</code> | 可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。 |
| 运行模式 | <code>/Mode</code> | <code>"survival"</code> | survival 启用生存效果，shadow 在后台推进模拟，observe 仅观察。 |
| 调节生理模拟时间的推进速度，1 为常速。 | <code>/PhysiologySpeed</code> | <code>1</code> | 0.1～20，含两端。 |
| 疲劳上升时间（规范化游戏秒） | <code>/FatigueRiseSeconds</code> | <code>172800</code> | 60～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。 |
| 睡眠恢复疲劳时间（规范化游戏秒） | <code>/FatigueSleepRecoverySeconds</code> | <code>28800</code> | 30～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。 |
| 坐姿恢复疲劳时间（规范化游戏秒） | <code>/FatigueSeatedRecoverySeconds</code> | <code>74805.1948051948</code> | 30～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。 |
| 睡压上升时间（规范化游戏秒） | <code>/SleepPressureRiseSeconds</code> | <code>90000</code> | 60～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。 |
| 睡压恢复时间（规范化游戏秒） | <code>/SleepPressureRecoverySeconds</code> | <code>28800</code> | 30～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。 |
| 床上睡眠的睡压恢复倍率 | <code>/BedSleepPressureRecoveryMultiplier</code> | <code>2</code> | 1～8，含两端。 |
| 开启后定期记录生理诊断采样。 | <code>/TelemetryEnabled</code> | <code>false</code> | true 开启，false 关闭。 |
| 自动保存玩家生理状态的间隔（现实秒）。 | <code>/CheckpointSeconds</code> | <code>30</code> | 10～300，含两端。 |
| 移动效果开关 | <code>/EnableMovementEffects</code> | <code>true</code> | true 开启，false 关闭。 |
| 伤口追踪开关 | <code>/EnableWoundTracking</code> | <code>true</code> | true 开启，false 关闭。 |
| 控制玩家能否对世界中的水源直接饮水。 | <code>/EnableGroundWaterDrinking</code> | <code>true</code> | true 开启，false 关闭。 |
| 控制能否对角色执行止血和其他护理，需同时开启临床效果。 | <code>/EnableMedicalActions</code> | <code>true</code> | true 开启，false 关闭。 |
| 食物能量估算开关 | <code>/EnableEstimatedFoodEnergy</code> | <code>false</code> | true 开启，false 关闭。 |
| 每饱食度的估算能量（千焦） | <code>/EstimatedKJPerSaturation</code> | <code>8</code> | 0～100，含两端。 |
| 单次饮水份量（升） | <code>/DrinkServingL</code> | <code>0.25</code> | 0.01～1，含两端。 |
| 同一角色两次饮水之间的最短间隔（现实秒）。 | <code>/DrinkCooldownRealSeconds</code> | <code>3</code> | 1～60，含两端。 |
| 排泄开关 | <code>/EnableDefecation</code> | <code>true</code> | true 开启，false 关闭。 |
| 饱食度到排泄游戏单位的换算 | <code>/BowelUnitsPerSaturation</code> | <code>0.2</code> | 0～2，含两端。 |
| 淡水每升危险参数 | <code>/FreshWaterHazardPerL</code> | <code>0.02</code> | 每升危险值允许 0～100。 |
| 雨水每升危险参数 | <code>/RainWaterHazardPerL</code> | <code>0.005</code> | 每升危险值允许 0～100。 |
| 粪便污染水每升危险参数 | <code>/FecalWaterHazardPerL</code> | <code>0.5</code> | 每升危险值允许 0～100。 |
| 方块水污染来源映射 | <code>/WaterPollutionHazardPerLByBlockCode</code> | <code>{}</code> | 最多 256 项。键须含资源域和冒号，长度 1～128，可用末尾星号匹配。每项危险值为 0～100。 |
| 动物排泄物病原组成 / ecoli | <code>/AnimalWastePathogens/ecoli</code> | <code>0.6</code> | 最多 32 种已登记的病原。每种负荷允许 0～100。 |
| 动物排泄物病原组成 / salmonella | <code>/AnimalWastePathogens/salmonella</code> | <code>0.4</code> | 最多 32 种已登记的病原。每种负荷允许 0～100。 |
| 腐肉病原组成 / salmonella | <code>/CarrionPathogens/salmonella</code> | <code>0.7</code> | 最多 32 种已登记的病原。每种负荷允许 0～100。 |
| 腐肉病原组成 / wound-staph | <code>/CarrionPathogens/wound-staph</code> | <code>0.3</code> | 最多 32 种已登记的病原。每种负荷允许 0～100。 |
| 默认相对湿度 | <code>/DefaultRelativeHumidity</code> | <code>0.5</code> | 0～1，含两端。 |
| 默认服装保温值（clo） | <code>/DefaultClothingClo</code> | <code>0.6</code> | 0～10，含两端。 |
| 风速游戏单位到米／秒换算 | <code>/WindGameUnitToMps</code> | <code>1</code> | 0～20，含两端。 |
| 附近热源到辐射温度换算 | <code>/HeatCacheToRadiantC</code> | <code>4</code> | 0～30，含两端。 |
| 无遮挡且达到峰值日照时角色吸收的太阳功率（瓦） | <code>/SolarPowerWAtFullExposure</code> | <code>120</code> | 0～2000，含两端。 |
| 室内增温上限（摄氏度） | <code>/RoomHeatMaxBonusC</code> | <code>18</code> | 0～50，含两端。 |
| 每热源强度的室内增温（摄氏度） | <code>/RoomHeatCelsiusPerStrength</code> | <code>1.8</code> | 0～10，含两端。 |
| 室内热量半衰期（小时） | <code>/RoomHeatHalfLifeHours</code> | <code>4</code> | 0.1～48，含两端。 |
| 雨量到表面水膜质量速率换算 | <code>/RainGameUnitToFilmKgPerSecond</code> | <code>0.0001</code> | 0～0.01，含两端。 |
| 物品保温值表（clo） | <code>/ClothingCloByCode</code> | <code>{}</code> | 最多 2048 项。每项键长 1～128，保温值为 0～10 clo。 |
| 未单独列出的头饰遮挡头顶日晒的比例，0 完全透光，1 完全遮挡 | <code>/HeadgearDefaultShadeFraction</code> | <code>0.35</code> | 0～1，含两端。 |
| 头部装备遮阳比例表 | <code>/HeadgearShadeByCode</code> | <code>{}</code> | 最多 2048 项。每项键长 1～128，遮光比例为 0～1。 |
| 遥测文件容量上限（MiB） | <code>/CsvMaximumMiB</code> | <code>16</code> | 1～128，含两端。 |

## 配置变更与单位

- 格式要求为 `Format=seraph.release.config` 和 `ConfigVersion=1`。
- `ResolveUnits()` 将五项非空的游戏小时字段乘 3600，覆盖对应秒字段；空值保留原秒值。
- 模式支持 `survival`、`shadow`、`observe`；生理速度必须为有限数，范围 0.1～20。
- 运行时设置会校验权限和修订号；无效变更不会提交。启动加载失败与运行时拒绝变更应分别排查。
- 字典项要求依各字段校验而定。水污染来源支持完整代码及末尾星号模式，不能笼统要求所有映射都必须是精确物品代码。

[全部配置表](/admin/config-tables) · [默认值](/admin/survival-config-full)
<!-- generated:end -->
