<!-- generated:start -->
# C 键数值：单位与读法

按 C 打开角色窗口，在下表查找属性名称。展开“标识与计算”可查看属性标识和计算式。百分比标尺不一定代表概率；移动倍率可以含原版、负重及其他模组的修正。

## 操作与窗口固定

按 C 打开角色窗口。将指针停在数值上查看原因和收支趋势；有滚动条的窗口可向下查看。可固定的六个窗口在标题栏有固定按钮：身体、血液循环、疾病恢复、功能、能量平衡、体温调节。固定后关闭 C 仍可显示；环境窗口没有固定按钮，退出世界会清除本次固定记录。

## 按问题找指标

| 想判断的问题 | 连着看哪些值 | 如何读 |
| --- | --- | --- |
| 喝水为什么没恢复 | 水量、胃水、消化、出汗、出血 | 胃内水尚未等于可用水；吸收和损失可同时发生，悬停看两路流量。 |
| 吃饱为什么还没力气 | 胃内容物、糖原、血糖、耐力、疲劳 | 食物需要消化；耐力、疲劳、能量库存互不等同。 |
| 血液废物越来越多 | 血液废物、过滤、排废速率、肠道、水量 | 排废需要肠道空间与循环/水分；看速率，不能把过滤能力百分比当作 mL/h。 |
| 移动变慢 | 移动悬停来源、腿伤、耐力、Carry On 搬运 | 移动显示合并后的 行走速度属性，不能全部归因于生存模组。 |
| 发热还是环境过热 | 核心温度、发热设定点、体感、产热/散热 | 发热提高设定点；热平衡反映环境和代谢，两个来源可同时存在。 |
| 免疫储备为何不等于免疫效率 | 免疫储备、实际免疫、毒性、营养、躯干伤势 | 实际效率经过修正，可超出 100%，不是基础储备的重复显示。 |

## 身体状态

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 水量 | g | 0–8000 g 是已吸收的可用补水储备。喝水和食物水分先入胃，吸收后才增加；基础流失、出汗、腹泻与失血等使其减少。缺水限制行动、循环和食物消化。分次饮安全水，减轻热暴露，观察悬浮中的吸收与流失速率。 | <details><summary>标识与计算</summary>标识：<code>bodywater</code><br><code>ReserveDisplay.HydrationG(s.State, s.Profile)</code></details> |
| 肌肉量 | kg | kg 表示肌肉质量，影响生命上限、近战加成和乳酸容量；严重不足也限制动作。有效训练积累刺激，休息、补水、蛋白和能量支持增长；燃料不足时可能被消耗。训练后立即看不到增肌不代表失效，持续透支不等于更快增长。 | <details><summary>标识与计算</summary>标识：<code>musclemass</code><br><code>s.State.MuscleMassG / 1000</code></details> |

## 血液循环

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 血量 | L | L 表示实际血量，默认参考为 5 L。流血减少血量，严重不足会降低循环和意识，并缩小废物容量。先止血，再补水、蛋白、能量及铁储备，等待再生；喝水不会立即补回失去的红细胞。 | <details><summary>标识与计算</summary>标识：<code>blood</code><br><code>s.State.BloodVolumeL(s.Profile)</code></details> |
| 心率 | bpm | bpm 是每分钟心跳次数的状态读数；活动、疼痛、疲劳、缺水、感染和肾上腺素会提高它。停止强活动、处理病因后逐渐回落。当前心率本身不单独扣生命，不要只为降低这个数字反复用药。 | <details><summary>标识与计算</summary>标识：<code>heartrate</code><br><code>AdrenalineEffects.HeartRate(s.Framework)</code></details> |
| 呼吸频率 | min⁻¹ | 每分钟呼吸次数反映当前呼吸需求。劳动、低氧、呼吸功能下降和肾上腺素可使它上升；回到有空气处、停工和恢复呼吸功能后下降。它不是氧气储备，也不是烟雾剂量；危险时同时查看氧气、呼吸能力和烟雾负荷。 | <details><summary>标识与计算</summary>标识：<code>breathrate</code><br><code>s.Framework.BreathDemandPerMinute</code></details> |
| 出血速率 | mL/min | mL/游戏分钟是当前实际失血速率，越高越危险。持续按 P 压住最大出血伤口，完成绷带或已识别药敷动作以止血；松开按压后效果停止。数值为零只说明此刻不流血，不表示伤口、血量或感染已恢复。 | <details><summary>标识与计算</summary>标识：<code>bleeding</code><br><code>ClinicalBleeding(s) * 60000</code></details> |
| 血液废物 | mL | mL 表示尚未过滤的代谢废物。供能、蛋白修复和造血会增加，过滤后转入肠道；肠满会阻塞出口。浑浊饮水不直接增加这项废物。降低持续强劳动、止血、补水并及时排便，再观察生成与清除速率。 | <details><summary>标识与计算</summary>标识：<code>bloodwaste</code><br><code>s.Framework.Blood.WasteMl</code></details> |
| 血液毒性 | %（0–100 标尺） | 这是废物负荷造成的功能毒性，不是病原感染率。废物容量为当前血量的 25%；负荷超过容量 40% 开始影响身体，85% 达到满毒性，限制意识、耐受和免疫。清除废物与恢复血量可降低；排便只是解除过滤阻塞，不能瞬间清空血液。 | <details><summary>标识与计算</summary>标识：<code>bloodtoxicity</code><br><code>s.Framework.Blood.Toxicity * 100</code></details> |
| 血液再生 | mL/h | mL/游戏小时是实际造血速率，不是固定奖励。缺血、循环、可用蛋白和能量决定速度；脱水或持续明显出血可使其停下。先处理这些限制。血量已经充足时 0 是正常的，无需强行提高。 | <details><summary>标识与计算</summary>标识：<code>bloodregen</code><br><code>s.Framework.Blood.RegenerationMlPerGameHour</code></details> |
| 血液过滤 | %（0–100 标尺） | 百分比是过滤能力，受血量、补水状态和躯干损伤限制；它不是已经排掉的废物比例。止血、补水和修复躯干可改善能力。即使能力正常，肠满或无废物可滤时，实际清除速率也可能为零。 | <details><summary>标识与计算</summary>标识：<code>bloodfiltration</code><br><code>BloodCirculation.Filtration(s.Framework, s.State, s.Profile) * 100</code></details> |
| 排废速率 | mL/h | mL/游戏小时是实际过滤出的废物；默认基础上限约 72 mL/h，再受能力和肠道空间限制。高废物负荷时电解质可支持额外过滤。低速可能只是废物少；先看废物负荷、过滤能力和肠容量，不要只追求高数值。 | <details><summary>标识与计算</summary>标识：<code>bloodclearance</code><br><code>s.Framework.Blood.FiltrationMlPerGameHour</code></details> |
| 血糖 | mmol/L | mmol/L 是随可用碳水储备平滑变化的参考读数。吸收碳水使其目标上升，碳水消耗后逐渐回落。当前不以这个数字直接触发低血糖伤害或意识惩罚；能量不足应查看糖原、脂肪、酮症及身体功能。 | <details><summary>标识与计算</summary>标识：<code>bloodglucose</code><br><code>s.Framework.Clinical.BloodGlucoseMmol</code></details> |
| 乳酸 | g | g 表示乳酸负荷；仅疾跑爆发增加，默认每现实秒 0.1 g。满载阻止爆发并强制慢跑，普通劳动、攻击和跳跃不增加它。清醒时站立/步行/坐姿半衰期为 180/300/150 现实秒；睡着后另按游戏时间清除，健康半衰期约 30 游戏分钟。循环不足会减慢清除。 | <details><summary>标识与计算</summary>标识：<code>lactate</code><br><code>s.Framework.Blood.LactateG</code></details> |

## 能量状态

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 耐力 | %（0–100 标尺） | 短时行动储备，越低越容易透支。疾跑、劳动、攻击、跳跃等消耗；停止强动作满 2 现实秒后可站立、步行或坐下恢复，坐下最快。疲劳、心肺与循环限制会降低表现。透支后恢复到至少 20% 才解除限制，持续慢跑不会回耐力。 | <details><summary>标识与计算</summary>标识：<code>stamina</code><br><code>s.Framework.Stamina * 100</code></details> |
| 疲劳 | %（0–100 标尺） | 持续活动积累的疲劳负担。高值限制移动和劳动表现，也削弱恢复支持；休息和睡眠降低。它不会因为耐力回满而自动清零。长时间劳动后安排真正休息，同时检查睡压、补水和能量。 | <details><summary>标识与计算</summary>标识：<code>fatigue</code><br><code>s.Framework.Fatigue * 100</code></details> |
| 睡压 | %（0–100 标尺） | 清醒时间积累的困倦，默认每游戏小时增加 4 点。70% 后有视野影响，90% 起可能不自主闭眼；完全闭眼时无法闪避。超过 70% 会积累睡眠不足。床上或地面入睡后按质量恢复，清醒休息只能把睡压降到约 50%。改善床、温度和环境，并查看床的恢复预览。 | <details><summary>标识与计算</summary>标识：<code>sleeppressure</code><br><code>s.State.SleepPressure * 100</code></details> |

## 能量需求

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 基础代谢 | kcal/h | kcal/游戏小时表示维持身体的基础耗能需求，静止也存在；身体状态和代谢负荷会影响它。食物消化后供能。休息不会将基础需求关掉；不要把这个速率当作已储存热量。 | <details><summary>标识与计算</summary>标识：<code>energybasal</code><br><code>s.HasEnergySnapshot ? s.EnergyBasalKcalPerGameHour : null</code></details> |
| 寒冷产热 | kcal/h | kcal/游戏小时表示额外御寒需求，冷暴露与发抖使其增加。避风雨、干燥保暖和合适热源可降低。持续高值会更快消耗燃料，储能不足时更难保温；温暖时为零正常。 | <details><summary>标识与计算</summary>标识：<code>energycold</code><br><code>s.HasEnergySnapshot ? s.EnergyColdKcalPerGameHour : null</code></details> |
| 活动消耗 | kcal/h | kcal/游戏小时表示走跑、攀爬、工具、攻击等活动需求。脂肪超过 30 kg 后，身体需要承担额外重量，额外活动耗能由脂肪供给。强活动提高，停止活动后下降；间歇操作按窗口平均。高值消耗燃料并增加活动负担，不能用反复点按避免实际劳动费用；坐姿手工可减轻部分费用。 | <details><summary>标识与计算</summary>标识：<code>energyactivity</code><br><code>s.HasEnergySnapshot ? s.EnergyActivityKcalPerGameHour : null</code></details> |
| 修复 | kcal/h | kcal/游戏小时表示恢复过程的能量需求。伤口修复、造血等需要资源，恢复工作减少后速率降低。高值不一定是坏事；结合伤势改善、实际储能与蛋白补给判断。缺资源时低速也可能表示恢复受限。 | <details><summary>标识与计算</summary>标识：<code>energyrecovery</code><br><code>s.HasEnergySnapshot ? s.EnergyRecoveryKcalPerGameHour : null</code></details> |
| 总需求 | kcal/h | kcal/游戏小时为基础、御寒、活动和恢复的合计需求，悬浮显示实际燃料来源。需求不是已支付热量，也不是进食量。通过休息和改善冷暴露减少，靠消化吸收补充燃料；看糖原、脂肪趋势判断是否入不敷出。 | <details><summary>标识与计算</summary>标识：<code>energytotal</code><br><code>s.HasEnergySnapshot ? s.EnergyTotalKcalPerGameHour : null</code></details> |

## 功能倍率

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 意识 | % | 相对意识能力，低值会限制动作与闪避。头伤、循环不足、缺氧、气体、酒精、镇静和血液废物等会降低；肾上腺素可短时提高。按悬浮原因处理，优先脱离危险、止血和恢复呼吸，不能靠冲刺提神替代治疗。 | <details><summary>标识与计算</summary>标识：<code>consciousness</code><br><code>(f.Consciousness) * 100</code></details> |
| 移动 | % | 悬停查看生理能力和其他模组的加成。腿伤、疲劳、缺水、异常体温、肠道过满和脂肪过多等限制中，只有最强的一项决定移动上限。脂肪超过 30 kg 后，每多 1 kg，上限降低 2 个百分点，最低为 60%。糖原耗尽时再乘以 0.85，吃富含碳水的食物可补充糖原。肌肉量过低、B 族维生素缺乏会进一步减速，肾上腺素可短时提速。 | <details><summary>标识与计算</summary>标识：<code>mobility</code><br><code>(NativeStatInputs.Multiplier(s.Player.Entity, "行走速度属性")) * 100</code></details> |
| 呼吸 | % | 相对呼吸能力，低值影响耐受与氧气恢复。胸部损伤、呼吸道疾病、烟雾及气体负荷会降低。离开烟雾、恢复可呼吸空气并休息，伤病需要时间恢复；空气污染降到零不代表体内剂量已消失。 | <details><summary>标识与计算</summary>标识：<code>respiratory</code><br><code>(f.RespiratoryCapacity) * 100</code></details> |
| 泵血 | % | 相对循环能力，支撑行动耐受、造血、过滤及乳酸清除。低血量、脱水和躯干损伤使其降低。先止血，再补水与恢复伤势；心率高不代表循环能力高。 | <details><summary>标识与计算</summary>标识：<code>circulation</code><br><code>(f.Circulation) * 100</code></details> |
| 食物消化 | % | 食物消化倍率；缺水、腹部损伤、肠病、胃部温度损伤、危险体温和能量不足可降低。补水、调温并处理病因有助恢复。吸水有独立路径，不随严重脱水造成的食物消化降至 15%，睡眠也不把吸水降至 35%；腹伤和肠病仍可减慢吸水。 | <details><summary>标识与计算</summary>标识：<code>digestion</code><br><code>(f.Digestion) * 100</code></details> |
| 免疫 | % | 有效免疫效率，与免疫系统窗口的有效值相同。免疫储备、微量营养支持、躯干损伤和毒性共同决定；低值提高易感性并拖慢病程恢复。改善营养、睡眠、体温和伤势可逐渐恢复；高值不等于绝对不会感染。 | <details><summary>标识与计算</summary>标识：<code>immunity</code><br><code>(f.Immunity) * 100</code></details> |
| 操作 | % | 相对手部操作能力，手臂或手部损伤、严重肌肉不足、疲劳和意识等工作限制会降低。实际攻击、挖掘、拉弓还各有动作门槛；严重伤势可禁用。停工恢复耐力和疲劳，护理对应部位并补给，查看具体受限原因。 | <details><summary>标识与计算</summary>标识：<code>manipulation</code><br><code>(f.Manipulation) * 100</code></details> |
| 跳跃能力 | % | 实际起跳速度倍率；受腿部功能、冷却与是否允许跳跃影响。不要把语言资源中旧的“跳跃增加乳酸”描述代替当前体力系统实现。 | <details><summary>标识与计算</summary>标识：<code>jump</code><br><code>(NativeInjuryActionBridge.AppliedJumpMultiplier(f.Jump, JumpAllowed(s))) * 100</code></details> |
| 滤血 | % | 与血液窗口的过滤能力为同一功能百分比。失血、缺水和躯干损伤降低它，止血、补水和修复可恢复。实际清除量还受待滤废物与肠道空间限制；高能力不等于每小时必定排出固定量。 | <details><summary>标识与计算</summary>标识：<code>filtration</code><br><code>(f.Filtration) * 100</code></details> |
| 闪避 | % | 基础闪避概率，仅适用于支持闪避的战斗命中。意识与供能不足降低，肾上腺素暂时提高；睡眠、K 休息或不自主完全闭眼时为零。睁眼、恢复意识与燃料可恢复；高睡压本身不直接扣此概率。 | <details><summary>标识与计算</summary>标识：<code>dodge</code><br><code>(eyesClosed ? 0 : f.Dodge) * 100</code></details> |
| 正面闪避 | % | 面对攻击者时的闪避概率，通常高于基础值和背后值。完全闭眼为零，意识和供能条件仍生效。转身面向威胁有帮助，但闪避不保证成功，也不能抵消火焰、寒冷等持续环境伤害。 | <details><summary>标识与计算</summary>标识：<code>dodgefront</code><br><code>(eyesClosed ? 0 : CombatFunctions.FacingDodge(f.Dodge, 1)) * 100</code></details> |
| 背后闪避 | % | 背对攻击者时的闪避概率，通常低于正面值。闭眼为零；意识、供能与短时肾上腺素影响其基础。保持警觉、面向敌人并恢复身体状态，不能靠满耐力保证背后免伤。 | <details><summary>标识与计算</summary>标识：<code>dodgeback</code><br><code>(eyesClosed ? 0 : CombatFunctions.FacingDodge(f.Dodge, -1)) * 100</code></details> |
| 脂肪减伤 | % | 脂肪带来的战斗减伤比例，每 kg 约 1%，上限 50%；脂肪增加时上升、消耗时下降。它不覆盖所有环境或内部损伤。脂肪过多还会降低动作表现，不能把增脂当作无代价护甲。 | <details><summary>标识与计算</summary>标识：<code>fatprotection</code><br><code>(f.FatDamageReduction) * 100</code></details> |
| 近战加成 | % | 肌肉量提供的近战伤害加成，达到 25 kg 为 5%、45 kg 为 10%。训练刺激后还需蛋白、能量、水和恢复时间才能增肌；饥饿供能可能消耗肌肉。此值不代表所有动作或采矿统一加速。 | <details><summary>标识与计算</summary>标识：<code>musclemelee</code><br><code>(f.MuscleMeleeBonus) * 100</code></details> |
| 愈合速率 | 愈合百分点/游戏小时 | 每游戏小时增加的伤口愈合百分点；多伤口可能显示范围，无伤口时显示新伤口护理条件下的速率。休息、清洁和包扎有助，缺铁及感染会拖慢。实际恢复仍需蛋白和能量支付，速率不是直接回 HP，缺资源时不能保证照此愈合。 | <details><summary>标识与计算</summary>标识：<code>healingrate</code><br><code>text: healing</code></details> |
| 暗适应 | 由对应专用控件提供 | 进入黑暗并保持睁眼后逐渐增加，约 60 现实秒适应；亮光约 5 秒使其消退，闭眼不积累。它帮助看清近处暗部，6 m 外不增强；维生素 A 缺乏降低效果。离开强光、保持 A 储备，仍应为远处危险准备照明。 | <details><summary>标识与计算</summary>标识：<code>darkadaptation</code><br>不在 Server/Metric 静态调用中；需看专用控件，不能填零。</details> |

## 疾病恢复

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 脏污度 | % | 身体污垢 0–100%。污地移动、烟雾/生物污染、屠宰、排便及腐败食物接触可增加；雨、较清洁水、身体清洗和洗澡可降低。高脏污提高新开放伤口污染与部分暴露风险；80% 有脏污提示，携带粪污会维持至少 80%。悬浮查当前来源、净速率及近期事件；洗后仍有水质残留和再污染。 | <details><summary>标识与计算</summary>标识：<code>dirtiness</code><br><code>frame.Dirtiness * 100</code></details> |
| 免疫储备 | % | 缓慢变化的免疫储备。能量不足、疲劳、睡压和危险体温降低恢复支持，改善这些条件后储备逐渐恢复；呕吐等事件也可消耗。它是有效免疫的基础，不是当前感染百分比；不会一顿饭或洗一次澡立即回满。 | <details><summary>标识与计算</summary>标识：<code>immune</code><br><code>frame.ImmuneReserve * 100</code></details> |
| 有效免疫 | % | 有效免疫效率，与身体功能的免疫读数相同；微量营养支持可使其超过 100%。储备不足、躯干损伤和毒性会降低，营养、休息与恢复伤势有助改善。低值提高易感性并延长症状/恢复期，但不会凭空制造无来源疾病。 | <details><summary>标识与计算</summary>标识：<code>immunesystem</code><br><code>ImmuneSystem.Effective(frame) * 100</code></details> |
| 愈合速率 | 愈合百分点/游戏小时 | 每游戏小时增加的伤口愈合百分点；多伤口可能显示范围，无伤口时显示新伤口护理条件下的速率。休息、清洁和包扎有助，缺铁及感染会拖慢。实际恢复仍需蛋白和能量支付，速率不是直接回 HP，缺资源时不能保证照此愈合。 | <details><summary>标识与计算</summary>标识：<code>healingrate</code><br><code>text: healing</code></details> |
| 白细胞 | % | 0–100% 的白细胞储备参考读数，随感染负荷增加而降低，感染减轻后逐渐回升。当前不单独用它结算免疫清除或感染概率；实际免疫能力看免疫储备与有效免疫，疾病看具体病程。 | <details><summary>标识与计算</summary>标识：<code>whitecells</code><br><code>s.Framework.Clinical.WhiteCellReserve * 100</code></details> |
| 疼痛 | %（0–100 标尺） | 0–100% 表示伤口、肌肉酸痛或冷/热饮水胃伤中当前主要痛感；肾上腺素可暂时减轻。受伤、强活动或不合适水温可提高，伤口恢复、休息及已识别治疗可降低。先看部位图和病程找来源；痛感下降不证明出血、结构损伤或胃伤已治愈。 | <details><summary>标识与计算</summary>标识：<code>pain</code><br><code>s.Framework.Pain * 100</code></details> |

## 体温调节

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 核心温度 | °C | 核心体温，默认参考约 37°C。产热、环境换热和发热共同决定；低于 35°C 出现失温，达到 39.5°C 会警告过热；缺水时可更早热应激。过热停工、遮阳降温并补水；过冷避风雨、干燥保暖和供能。只看空气温度不能判断身体是否安全。 | <details><summary>标识与计算</summary>标识：<code>coretemp</code><br><code>s.State.CoreTemperatureC</code></details> |
| 皮肤温度 | °C | 平均皮肤温度，比核心更快响应风、衣服、日晒和水温；皮肤与核心之间仍需时间传热。低值不证明核心已经恢复，平均温暖也不能排除暴露手脚冻伤。改变接触水温和衣物、离开冷热源，连同核心及局部伤口观察。 | <details><summary>标识与计算</summary>标识：<code>skintemp</code><br><code>s.State.SkinTemperatureC</code></details> |
| 体感温度 | °C | 当前环境换热条件折算的体感温度，用于理解风湿等影响；它不是皮肤温度，也不独立触发一套伤害。遮蔽、衣物和环境变化会改变热交换，最终安全仍看核心、皮肤、热收支及局部损伤。 | <details><summary>标识与计算</summary>标识：<code>feelslike</code><br><code>feelsLike</code></details> |
| 辐射温度 | °C | 周围辐射环境的温度，反映邻近热源等对皮肤的辐射换热。高于皮肤时可能使身体得热，较低时有助散热；改变与热源的距离或位置可改变暴露。即使空气不热，火源和日晒仍可能增加热负荷。 | <details><summary>标识与计算</summary>标识：<code>radianttemp</code><br><code>s.Environment?.RadiantTemperatureC</code></details> |
| 调节目标 | °C | 身体调温目标，基础约 37°C，发热病程可推高至约 39°C；不是实际核心温度。感染负荷缓解后目标回落。补水、休息并处理实际疾病，同时监测核心；冷却皮肤不会直接把发热病程清除。 | <details><summary>标识与计算</summary>标识：<code>feversetpoint</code><br><code>DiseaseSyndromes.FeverSetpointC(s.Framework)</code></details> |
| 衣物保暖 | 格式化文本 | 显示衣物相对裸露状态减少了多少当前干性散热；悬浮可看 clo 与有无衣物的散热对照。保温增加通常减少冷天散热，也可能妨碍热天降温。没有向外散热时不显示保温百分比。换装并保持干燥，结合天气选择，数值不是越大越好。 | <details><summary>标识与计算</summary>标识：<code>clothing</code><br><code>text: losingHeat ? L(s.Player, "clothing-insulation-value", Math.Clamp(100 * (1 - clothed!.Value / bare!.Value), 0, 100)) : L(s.Player, "clothing-no-outward-loss")</code></details> |
| 湿润度 | % | 皮肤/衣物湿润程度，淋雨、浸水等使其上升，干燥使其下降。湿润改变保温与蒸发，热时可能帮助冷却，寒风中会加重散热。离开水和雨、在适宜环境晾干；清洗后尤其要复查体温。 | <details><summary>标识与计算</summary>标识：<code>wetness</code><br><code>s.Player.Entity.WatchedAttributes.TryGetFloat("wetness") is { } wet ? wet * 100 : null</code></details> |
| 产热 | kcal/h | kcal/游戏小时是实际留在体内的代谢产热，包含劳动与发抖等，不等于食物热量或总耗能需求。活动和御寒可使其升高，停工与保暖可降低额外部分。高值有助抗冷，却可能加重过热。 | <details><summary>标识与计算</summary>标识：<code>heatproduction</code><br><code>Rate(t.HeatInW * 3600 / 4184)</code></details> |
| 散热 | kcal/h | kcal/游戏小时表示净向外换热，含空气、辐射、接触水、呼吸和蒸发。正值散热，负值表示环境净加热。风、湿度、衣物、水温和热源改变它。过热要增加有效散热，寒冷要减少；不必把所有情况下的高值都当作好事。 | <details><summary>标识与计算</summary>标识：<code>heatloss</code><br><code>Rate(t.HeatOutW * 3600 / 4184)</code></details> |
| 净热变化 | kcal/h | kcal/游戏小时为产热减散热。正值蓄热、负值失热；核心与皮肤各有热容量，核心可能滞后。降低劳动、改变衣物和环境会改变收支。观察一段时间的趋势，不能用一帧负值断言核心应立即降温。 | <details><summary>标识与计算</summary>标识：<code>heatbalance</code><br><code>Rate(t.NetW * 3600 / 4184)</code></details> |
| 出汗 | L/h | L/游戏小时是实际出汗速率，热负荷使其增加，冷却后降低。只有蒸发部分有效散热，潮湿环境下大量出汗未必充分降温。出汗消耗水和电解质；补水补给、减少热暴露，不要只追求汗量越高越好。 | <details><summary>标识与计算</summary>标识：<code>sweat</code><br><code>Rate(t.SweatLPerGameHour)</code></details> |
| 寒战 | kcal/h | kcal/游戏小时表示发抖产热，冷需求使其升高，回暖后降低；它消耗真实燃料。避风、干燥保暖和热源可降低需求，补食物供能。若储能不足，低发抖读数不一定代表已暖和，应看核心体温。寒战随核心超过调节目标而减弱，高出 0.5°C 时停止；皮肤很冷也不会抵消核心过热信号。发烧升温期仍可寒战。 | <details><summary>标识与计算</summary>标识：<code>shivering</code><br><code>Rate(t.ShiveringW * 3600 / 4184)</code></details> |
| 出汗负担 | L | L 表示汗液产生与蒸发收支形成的累计记录，出汗增加、蒸发可抵消部分。当前不以此值单独扣行动能力，也不是必须喝同等升数才能清零的欠水量。补水依据可用水量及其流失，降温依据核心和热收支。 | <details><summary>标识与计算</summary>标识：<code>sweatdebt</code><br><code>s.State.SweatDebtL</code></details> |
| 热适应 | % | 显示热适应带来的出汗反应增幅，范围 0–15%，不是训练进度。持续非发热热需求使其缓慢增加，没有热需求时逐渐衰退。增汗仍消耗水、电解质并受上限限制；不能靠故意过热获得免伤。 | <details><summary>标识与计算</summary>标识：<code>heatadaptation</code><br><code>s.Framework.HeatAdaptation * 15</code></details> |
| 冷适应 | % | 显示冷需求下核心向皮肤传热的减少比例，范围 0–10%，不是可耐受温度。持续冷需求使其缓慢增加，无冷需求时衰退。它有助保留核心热量，但不防止局部冻伤；仍需衣物、遮蔽和燃料。 | <details><summary>标识与计算</summary>标识：<code>coldadaptation</code><br><code>s.Framework.ColdAdaptation * 10</code></details> |

## 环境

| 属性 | 单位 | 含义与读法 | 技术说明 |
| --- | --- | --- | --- |
| 环境温度 | °C | 当前位置空气温度，受天气、季节和局部环境影响；它不是核心体温。低温增加散热与御寒需求，高温会妨碍散热。通过转移地点、避风雨、遮阳或调整热源改善暴露，再观察核心温度趋势。 | <details><summary>标识与计算</summary>标识：<code>airtemp</code><br><code>s.Environment?.AirTemperatureC</code></details> |
| 湿度 | % | 空气相对湿度，不是衣服湿度。高湿会降低蒸发散热效率，低湿有利蒸发但仍消耗体水。热天高湿时降低劳动、寻找较凉环境并补水；寒冷中不要把弄湿衣服当作安全通风办法。 | <details><summary>标识与计算</summary>标识：<code>humidity</code><br><code>s.Environment?.RelativeHumidity * 100</code></details> |
| 风速 | m/s | m/s 表示当前位置风速。风可加强皮肤换热和蒸发，在冷湿环境增加失温风险，在合适温度下帮助散热。进入遮蔽处可减弱暴露，离开遮蔽可增强；是否有益取决于气温、衣物和皮肤温度。 | <details><summary>标识与计算</summary>标识：<code>wind</code><br><code>s.Environment?.WindSpeedMps</code></details> |
| 室内增温 | °C | 同一封闭房间内，热源让整屋空气升温。房间越大、通风越强，单个篝火的增温越小。熄火后余热逐渐散去。靠近火源还能直接取暖，留意烟雾。 | <details><summary>标识与计算</summary>标识：<code>roomheat</code><br><code>s.Environment?.RoomHeatDeltaC</code></details> |
| 通风 | % | 房间换气条件的百分比，开放处通常高于封闭处。低值会降低睡眠环境支持，并增加近距离呼吸道传播的空气滞留因素。改变房间开敞情况或到室外可改善；它不是烟雾浓度，实际排烟还取决于烟道和 Real Smoke 气流。 | <details><summary>标识与计算</summary>标识：<code>ventilation</code><br><code>s.Environment?.RoomVentilation * 100</code></details> |
| 空气污染 | % | 当前环境烟雾读数，与烟雾造成的脏污使用同一最终采样。悬浮列出眼部烟雾及附属来源；目前不能定位每团烟对应哪座火塘。离开烟团、停火或改善排烟可降低。0% 不表示既有烟雾剂量已清除，也不排除土壤污染和直接弄脏事件。 | <details><summary>标识与计算</summary>标识：<code>airpollution</code><br><code>s.Environment?.AirPollution * 100</code></details> |
| 环境污染 | % | 环境生物污染，取局部生物污染与区域土壤病原残留中的较高值。粪便/堆肥、动物聚集、尸体和腐败物可贡献；移除来源后残留仍需时间衰减。悬浮查看来源，再搬离、清理或密封暴露废物，并保护水源；它不是空气烟雾百分比。土壤残留是本区块的历史生物污染，篝火不会产生它；15°C 时约 2 游戏小时减半，低温更慢，离线不推进。 | <details><summary>标识与计算</summary>标识：<code>environmentalcontamination</code><br><code>s.Environment?.EnvironmentalContamination * 100</code></details> |

## 面板之外与动态行

血糖、酮症、肾过滤、氧气、肠道等键可能由服务器生成但未进入上述所有固定数组；窗口实际展示由客户端键清单决定。疾病、伤口和综合征是动态行，不是固定 58 个字段的全部。

疾病行用 `Treatments.Burden` 显示当前负担，悬停剩余小时由当前免疫病程与治疗速度计算。伤口行显示部位、种类、剩余结构损伤，悬停看愈合百分比及该伤口出血。无伤口时的愈合速率为“当前姿态下新伤口的预计速率”，不是角色正在回血。

## 显示转换

热流从 W 乘 `3600 / 4184` 变为 kcal/h；能量从 kJ 除 `4.184` 变为 kcal；肌肉克数除 1000 成 kg。产热/散热无有效采样间隔时留空；快照过期不能解释成所有值都为零。热适应显示内部 0–1 ×15%，冷适应 ×10%，它们不是 0–100% 的适应进度。

[面板布局](/guide/character-panel) · [全部窗口](/guide/windows) · [营养](/guide/nutrition) · [公式](/develop/formulas)
<!-- generated:end -->
