<!-- generated:start -->
# 生存配置字段（默认值）

本表列出发布版本新建配置时使用的值。已运行实例的覆盖值见[当前字段与校验](/admin/seraph-config-semantics)。

## 主配置

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>EnableDrowsyMovement</code> | <code>true</code> | 控制角色因困倦合眼时是否出现一次视角偏转。 |
| <code>EnableClinicalEffects</code> | <code>true</code> | 控制生存模式下症状、护理和临床伤害等效果是否作用于角色。 |
| <code>EnableSymptomVisuals</code> | <code>true</code> | 开启后，在生存模式且临床效果启用时向客户端发送症状视觉反馈。 |
| <code>WoundInfectionHazardPerSecond</code> | <code>0.00005</code> | 伤口感染危险率／秒 |
| <code>RespiratoryTransmissionUnitsPerSecond</code> | <code>0.005</code> | 呼吸道传播单位／秒 |
| <code>RespiratoryProtectionByCode</code> | <code>{}</code> | 物品呼吸防护比例表 |
| <code>ChemicalGasProtectionByCode</code> | <code>{}</code> | 物品化学气体防护比例表 |
| <code>RespiratorySourcesByBlockCode</code> | <code>{}</code> | 方块呼吸道病原来源表 |
| <code>BathWaterCoolingHalfLifeSeconds</code> | <code>5400</code> | 浴水降温半衰期（秒） |
| <code>BathWaterThermalKillPerDegreeSecond</code> | <code>0.00002</code> | 浴水热灭活系数／度秒 |
| <code>DiseaseExposure</code> | <code>见下方分组</code> | 疾病暴露参数。 |
| <code>SurfaceWater</code> | <code>见下方分组</code> | 地表水参数。 |
| <code>Sanitation</code> | <code>见下方分组</code> | 卫生参数。 |
| <code>ThermalAdaptation</code> | <code>见下方分组</code> | 冷热适应参数。 |
| <code>Pain</code> | <code>见下方分组</code> | 疼痛参数。 |
| <code>Circulation</code> | <code>见下方分组</code> | 血液循环参数。 |
| <code>Exertion</code> | <code>见下方分组</code> | 体力参数。 |
| <code>DigestionGPerGameHour</code> | <code>1667</code> | 消化吞吐量（克／游戏小时） |
| <code>Digestion</code> | <code>见下方分组</code> | 消化参数。 |
| <code>BasalWaterLossGPerGameHour</code> | <code>75</code> | 基础失水量（克／游戏小时） |
| <code>UrineProductionMlPerGameHour</code> | <code>60</code> | 旧版每游戏小时的尿量（毫升）。当前生存模拟将尿量维持在 0，修改此值不会改变失水。 |
| <code>EntericWaterLossLPerHour</code> | <code>0.5</code> | 肠道疾病失水参数（升／小时） |
| <code>ClinicalDamageMultiplier</code> | <code>1</code> | 临床伤害倍率 |
| <code>EnableInjuryActionEffects</code> | <code>true</code> | 伤势行动效果开关 |
| <code>Format</code> | <code>"seraph.release.config"</code> | 配置格式标识 |
| <code>ConfigVersion</code> | <code>1</code> | 配置格式版本 |
| <code>SleepPressureRiseGameHours</code> | <code>null</code> | 睡压上升时间（显式游戏小时，非空时覆盖秒值） |
| <code>SleepPressureRecoveryGameHours</code> | <code>null</code> | 睡压恢复时间（显式游戏小时，非空时覆盖秒值） |
| <code>FatigueRiseGameHours</code> | <code>null</code> | 疲劳上升时间（显式游戏小时，非空时覆盖秒值） |
| <code>FatigueSleepRecoveryGameHours</code> | <code>null</code> | 睡眠恢复疲劳时间（显式游戏小时，非空时覆盖秒值） |
| <code>FatigueSeatedRecoveryGameHours</code> | <code>null</code> | 坐姿恢复疲劳时间（显式游戏小时，非空时覆盖秒值） |
| <code>Mode</code> | <code>"survival"</code> | 运行模式 |
| <code>PhysiologySpeed</code> | <code>1</code> | 调节生理模拟时间的推进速度，1 为常速。 |
| <code>FatigueRiseSeconds</code> | <code>172800</code> | 疲劳上升时间（规范化游戏秒） |
| <code>FatigueSleepRecoverySeconds</code> | <code>28800</code> | 睡眠恢复疲劳时间（规范化游戏秒） |
| <code>FatigueSeatedRecoverySeconds</code> | <code>74805.19481</code> | 坐姿恢复疲劳时间（规范化游戏秒） |
| <code>SleepPressureRiseSeconds</code> | <code>90000</code> | 睡压上升时间（规范化游戏秒） |
| <code>SleepPressureRecoverySeconds</code> | <code>28800</code> | 睡压恢复时间（规范化游戏秒） |
| <code>BedSleepPressureRecoveryMultiplier</code> | <code>2</code> | 床上睡眠的睡压恢复倍率 |
| <code>TelemetryEnabled</code> | <code>false</code> | 开启后定期记录生理诊断采样。 |
| <code>CheckpointSeconds</code> | <code>30</code> | 自动保存玩家生理状态的间隔（现实秒）。 |
| <code>EnableMovementEffects</code> | <code>true</code> | 移动效果开关 |
| <code>EnableWoundTracking</code> | <code>true</code> | 伤口追踪开关 |
| <code>EnableGroundWaterDrinking</code> | <code>true</code> | 控制玩家能否对世界中的水源直接饮水。 |
| <code>EnableMedicalActions</code> | <code>true</code> | 控制能否对角色执行止血和其他护理，需同时开启临床效果。 |
| <code>EnableEstimatedFoodEnergy</code> | <code>false</code> | 食物能量估算开关 |
| <code>EstimatedKJPerSaturation</code> | <code>8</code> | 每饱食度的估算能量（千焦） |
| <code>DrinkServingL</code> | <code>0.25</code> | 单次饮水份量（升） |
| <code>DrinkCooldownRealSeconds</code> | <code>3</code> | 同一角色两次饮水之间的最短间隔（现实秒）。 |
| <code>EnableDefecation</code> | <code>true</code> | 排泄开关 |
| <code>BowelUnitsPerSaturation</code> | <code>0.2</code> | 饱食度到排泄游戏单位的换算 |
| <code>FreshWaterHazardPerL</code> | <code>0.02</code> | 淡水每升危险参数 |
| <code>RainWaterHazardPerL</code> | <code>0.005</code> | 雨水每升危险参数 |
| <code>FecalWaterHazardPerL</code> | <code>0.5</code> | 粪便污染水每升危险参数 |
| <code>WaterPollutionHazardPerLByBlockCode</code> | <code>{}</code> | 方块水污染来源映射 |
| <code>AnimalWastePathogens</code> | <code>{"ecoli": 0.6, "salmonella": 0.4}</code> | 动物排泄物病原组成 |
| <code>CarrionPathogens</code> | <code>{"salmonella": 0.7, "wound-staph": 0.3}</code> | 腐肉病原组成 |
| <code>DefaultRelativeHumidity</code> | <code>0.5</code> | 默认相对湿度 |
| <code>DefaultClothingClo</code> | <code>0.6</code> | 默认服装保温值（clo） |
| <code>WindGameUnitToMps</code> | <code>1</code> | 风速游戏单位到米／秒换算 |
| <code>HeatCacheToRadiantC</code> | <code>4</code> | 附近热源到辐射温度换算 |
| <code>SolarPowerWAtFullExposure</code> | <code>120</code> | 无遮挡且达到峰值日照时角色吸收的太阳功率（瓦） |
| <code>RoomHeatMaxBonusC</code> | <code>18</code> | 室内增温上限（摄氏度） |
| <code>RoomHeatCelsiusPerStrength</code> | <code>1.8</code> | 每热源强度的室内增温（摄氏度） |
| <code>RoomHeatHalfLifeHours</code> | <code>4</code> | 室内热量半衰期（小时） |
| <code>RainGameUnitToFilmKgPerSecond</code> | <code>0.0001</code> | 雨量到表面水膜质量速率换算 |
| <code>ClothingCloByCode</code> | <code>{}</code> | 物品保温值表（clo） |
| <code>HeadgearDefaultShadeFraction</code> | <code>0.35</code> | 未单独列出的头饰遮挡头顶日晒的比例，0 完全透光，1 完全遮挡 |
| <code>HeadgearShadeByCode</code> | <code>{}</code> | 头部装备遮阳比例表 |
| <code>CsvMaximumMiB</code> | <code>16</code> | 遥测文件容量上限（MiB） |

## 疾病暴露

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>IndirectHazardPerGameHour</code> | <code>0.1</code> | 间接暴露危险率／游戏小时 |
| <code>VectorLandingHazardPerGameHour</code> | <code>0.05</code> | 虫媒附着危险率／游戏小时 |
| <code>VectorMaturationGameHours</code> | <code>2</code> | 虫媒成熟时间（游戏小时） |
| <code>VectorInfectiousChance</code> | <code>0.1</code> | 虫媒带病概率参数 |
| <code>VectorBiteHazard</code> | <code>0.2</code> | 虫媒叮咬危险参数 |
| <code>BiteHazard</code> | <code>0.8</code> | 咬伤危险参数 |
| <code>SepsisHpPerTenGameMinutes</code> | <code>5</code> | 败血症每 10 游戏分钟伤害 |
| <code>SepsisOnsetHours</code> | <code>2</code> | 败血症危险条件持续时间（小时） |
| <code>SepsisRecoveryHours</code> | <code>2</code> | 败血症恢复条件持续时间（小时） |

## 地表水

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>PondTurbidity</code> | <code>0.30</code> | 池塘水的基础浑浊度 |
| <code>LakeTurbidity</code> | <code>0.16</code> | 湖水的基础浑浊度 |
| <code>RiverTurbidity</code> | <code>0.1</code> | 河水的基础浑浊度 |
| <code>PondShigellaPerL</code> | <code>50</code> | 池塘天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |
| <code>LakeShigellaPerL</code> | <code>35</code> | 湖泊天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |
| <code>RiverShigellaPerL</code> | <code>20</code> | 河流天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |

## 卫生

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>DirtyGroundPerGameHour</code> | <code>0.0025</code> | 脏污地面引起的脏污增量／游戏小时 |
| <code>PollutionPerPointPerGameHour</code> | <code>0.00025</code> | 每污染点的脏污增量／游戏小时 |
| <code>DirtyWaterRisePerGameHour</code> | <code>0.006</code> | 脏水造成的脏污增量／游戏小时 |
| <code>CleanWaterFallPerGameHour</code> | <code>0.5</code> | 洁净水清洁速率／游戏小时 |
| <code>RainWashPerGameHour</code> | <code>0.1</code> | 雨水清洗速率／游戏小时 |
| <code>CleanGameHours</code> | <code>24</code> | 清洁状态时长（游戏小时） |
| <code>BathedGameHours</code> | <code>72</code> | 洗浴状态时长（游戏小时） |

## 冷热适应

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>TrainingHours</code> | <code>168</code> | 冷热适应训练时间（小时） |
| <code>DecayHalfLifeHours</code> | <code>72</code> | 适应衰减半衰期（小时） |

## 疼痛

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>AcuteHalfLifeHours</code> | <code>2</code> | 急性疼痛半衰期（小时） |
| <code>SlowAcuteHalfLifeHours</code> | <code>6</code> | 慢速急性疼痛半衰期（小时） |

## 血液循环

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>RegenerationMlPerGameHour</code> | <code>180</code> | 基础造血速率（毫升／游戏小时） |
| <code>FiltrationMlPerGameHour</code> | <code>72</code> | 基础过滤速率（毫升／游戏小时） |
| <code>LactateClearanceGPerGameHour</code> | <code>400</code> | 按游戏日历单独推进休息时的乳酸清除量（克／游戏小时）。角色的站立、步行与坐姿恢复使用下列现实秒半衰期。 |
| <code>LactateStandingHalfLifeSeconds</code> | <code>180</code> | 站立乳酸半衰期（现实秒） |
| <code>LactateWalkingHalfLifeSeconds</code> | <code>300</code> | 步行乳酸半衰期（现实秒） |
| <code>LactateSeatedHalfLifeSeconds</code> | <code>150</code> | 坐姿乳酸半衰期（现实秒） |
| <code>RenalToxicityThreshold</code> | <code>0.5</code> | 肾脏反应毒性阈值 |
| <code>RenalBasalMultiplier</code> | <code>1.55</code> | 肾脏反应基础倍率 |
| <code>RenalClearanceMultiplier</code> | <code>2</code> | 肾脏反应清除倍率 |
| <code>RenalElectrolytesMgPerExtraMl</code> | <code>0</code> | 兼容旧版的电解质扣除系数。当前版本的额外肾脏过滤不消耗电解质。 |

## 体力

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>BurstSeconds</code> | <code>3</code> | 疾跑爆发时长（现实秒） |
| <code>BurstTransitionSeconds</code> | <code>1</code> | 疾跑转为快跑的过渡时间（现实秒） |
| <code>BurstRearmSeconds</code> | <code>2</code> | 疾跑爆发再次就绪的间隔（现实秒） |
| <code>RunningSpeedGain</code> | <code>0.8</code> | 快跑速度增益参数 |
| <code>RunningStaminaPerSecond</code> | <code>0.009</code> | 快跑每现实秒耐力消耗 |
| <code>JoggingSpeedGain</code> | <code>0.25</code> | 慢跑速度增益参数 |
| <code>RunningSlowdownStamina</code> | <code>0.20</code> | 快跑降速的耐力阈值 |
| <code>RestDelaySeconds</code> | <code>2</code> | 停止强动作后的体力恢复等待时间（现实秒） |
| <code>SeatedRecoverySeconds</code> | <code>25</code> | 坐姿恢复时间（现实秒） |
| <code>StandingRecoverySeconds</code> | <code>50</code> | 站立恢复时间（现实秒） |
| <code>WalkingRecoverySeconds</code> | <code>100</code> | 步行恢复时间（现实秒） |
| <code>UnlockStamina</code> | <code>0.20</code> | 解除体力锁定的耐力阈值 |
| <code>ExhaustedJumpCooldownSeconds</code> | <code>3</code> | 力竭跳跃冷却（现实秒） |
| <code>UnlockLactateRatio</code> | <code>0.6</code> | 解除锁定的乳酸比例阈值 |

## 消化

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| <code>WaterHalfLifeHours</code> | <code>0.3333333333</code> | 胃水排空半衰期（小时） |
| <code>CarbohydrateHalfLifeHours</code> | <code>1.5</code> | 碳水排空半衰期（小时） |
| <code>ProteinHalfLifeHours</code> | <code>2</code> | 蛋白质排空半衰期（小时） |
| <code>FatHalfLifeHours</code> | <code>3</code> | 脂肪排空半衰期（小时） |
| <code>ResidueHalfLifeHours</code> | <code>3</code> | 残渣排空半衰期（小时） |
| <code>MicronutrientHalfLifeHours</code> | <code>2</code> | 胃内微量营养素排空一半所需的游戏小时 |
| <code>ProteinDigestSlowMul</code> | <code>2.25</code> | 蛋白质消化相对基础吞吐量的减慢倍率 |
| <code>WaterMlPerHour</code> | <code>2000</code> | 水吸收速率上限（毫升／小时） |

## 校验边界

调整前核对[各项范围和单位](/admin/seraph-config-semantics)。保存后重启服务端，再由管理员在游戏中输入 `/vsslssmod probe` 检查。
<!-- generated:end -->
