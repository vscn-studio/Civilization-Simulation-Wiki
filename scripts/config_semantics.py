"""Resolve server fields in their owning config type, never by first name match."""
import html, json, re
from wiki_content import write_generated

GROUP_FILES={
 'DiseaseExposure':('Seraph.Core/Framework/DiseaseSyndromes.cs','DiseaseExposureOptions','疾病暴露'),
 'SurfaceWater':('Seraph.Core/Framework/SurfaceWater.cs','SurfaceWaterOptions','地表水'),
 'Sanitation':('Seraph.Core/Framework/Sanitation.cs','SanitationOptions','卫生'),
 'ThermalAdaptation':('Seraph.Core/Framework/ThermalAdaptation.cs','ThermalAdaptationOptions','冷热适应'),
 'Pain':('Seraph.Core/Framework/WoundPain.cs','PainOptions','疼痛'),
 'Circulation':('Seraph.Core/Framework/BloodCirculation.cs','CirculationOptions','血液循环'),
 'Exertion':('Seraph.Core/Framework/Exertion.cs','ExertionOptions','体力'),
 'Digestion':('Seraph.Core/Framework/DigestionOptions.cs','DigestionOptions','消化')
}
LABELS={
 'BurstTransitionSeconds':'疾跑转为快跑的过渡时间（现实秒）','BurstRearmSeconds':'疾跑爆发再次就绪的间隔（现实秒）','RunningSpeedGain':'快跑速度增益参数','RunningStaminaPerSecond':'快跑每现实秒耐力消耗','JoggingSpeedGain':'慢跑速度增益参数','RunningSlowdownStamina':'快跑降速的耐力阈值','RestDelaySeconds':'停止强动作后的体力恢复等待时间（现实秒）',
 'EnableDrowsyMovement':'控制角色因困倦合眼时是否出现一次视角偏转。','EnableClinicalEffects':'控制生存模式下症状、护理和临床伤害等效果是否作用于角色。','EnableSymptomVisuals':'开启后，在生存模式且临床效果启用时向客户端发送症状视觉反馈。',
 'WoundInfectionHazardPerSecond':'伤口感染危险率／秒','RespiratoryTransmissionUnitsPerSecond':'呼吸道传播单位／秒',
 'RespiratoryProtectionByCode':'物品呼吸防护比例表','ChemicalGasProtectionByCode':'物品化学气体防护比例表','RespiratorySourcesByBlockCode':'方块呼吸道病原来源表',
 'BathWaterCoolingHalfLifeSeconds':'浴水降温半衰期（秒）','BathWaterThermalKillPerDegreeSecond':'浴水热灭活系数／度秒',
 'MicronutrientHalfLifeHours':'胃内微量营养素排空一半所需的游戏小时','ProteinDigestSlowMul':'蛋白质消化相对基础吞吐量的减慢倍率','UrineProductionMlPerGameHour':'旧版每游戏小时的尿量（毫升）。当前生存模拟将尿量维持在 0，修改此值不会改变失水。','SolarPowerWAtFullExposure':'无遮挡且达到峰值日照时角色吸收的太阳功率（瓦）','HeadgearDefaultShadeFraction':'未单独列出的头饰遮挡头顶日晒的比例，0 完全透光，1 完全遮挡',
 'IndirectHazardPerGameHour':'间接暴露危险率／游戏小时','VectorLandingHazardPerGameHour':'虫媒附着危险率／游戏小时','VectorMaturationGameHours':'虫媒成熟时间（游戏小时）','VectorInfectiousChance':'虫媒带病概率参数','VectorBiteHazard':'虫媒叮咬危险参数','BiteHazard':'咬伤危险参数',
 'SepsisHpPerTenGameMinutes':'败血症每 10 游戏分钟伤害','SepsisOnsetHours':'败血症危险条件持续时间（小时）','SepsisRecoveryHours':'败血症恢复条件持续时间（小时）',
 'PondTurbidity':'池塘水的基础浑浊度','LakeTurbidity':'湖水的基础浑浊度','RiverTurbidity':'河水的基础浑浊度','Valid':'水质参数是否通过校验，由模组计算',
 'DirtyGroundPerGameHour':'脏污地面引起的脏污增量／游戏小时','PollutionPerPointPerGameHour':'每污染点的脏污增量／游戏小时','DirtyWaterRisePerGameHour':'脏水造成的脏污增量／游戏小时','CleanWaterFallPerGameHour':'洁净水清洁速率／游戏小时','RainWashPerGameHour':'雨水清洗速率／游戏小时','CleanGameHours':'清洁状态时长（游戏小时）','BathedGameHours':'洗浴状态时长（游戏小时）',
 'TrainingHours':'冷热适应训练时间（小时）','DecayHalfLifeHours':'适应衰减半衰期（小时）','AcuteHalfLifeHours':'急性疼痛半衰期（小时）','SlowAcuteHalfLifeHours':'慢速急性疼痛半衰期（小时）',
 'RegenerationMlPerGameHour':'基础造血速率（毫升／游戏小时）','FiltrationMlPerGameHour':'基础过滤速率（毫升／游戏小时）','LactateClearanceGPerGameHour':'按游戏日历单独推进休息时的乳酸清除量（克／游戏小时）。角色的站立、步行与坐姿恢复使用下列现实秒半衰期。','LactateStandingHalfLifeSeconds':'站立乳酸半衰期（现实秒）','LactateWalkingHalfLifeSeconds':'步行乳酸半衰期（现实秒）','LactateSeatedHalfLifeSeconds':'坐姿乳酸半衰期（现实秒）','RenalToxicityThreshold':'肾脏反应毒性阈值','RenalBasalMultiplier':'肾脏反应基础倍率','RenalClearanceMultiplier':'肾脏反应清除倍率','RenalElectrolytesMgPerExtraMl':'兼容旧版的电解质扣除系数。当前版本的额外肾脏过滤不消耗电解质。',
 'BurstSeconds':'疾跑爆发时长（现实秒）','TransitionSeconds':'爆发后过渡时长（现实秒）','RecoveryDelaySeconds':'体力恢复等待时间（现实秒）','SeatedRecoverySeconds':'坐姿恢复时间（现实秒）','StandingRecoverySeconds':'站立恢复时间（现实秒）','WalkingRecoverySeconds':'步行恢复时间（现实秒）','UnlockStamina':'解除体力锁定的耐力阈值','ExhaustedJumpCooldownSeconds':'力竭跳跃冷却（现实秒）','UnlockLactateRatio':'解除锁定的乳酸比例阈值',
 'WaterHalfLifeHours':'胃水排空半衰期（小时）','CarbohydrateHalfLifeHours':'碳水排空半衰期（小时）','ProteinHalfLifeHours':'蛋白质排空半衰期（小时）','FatHalfLifeHours':'脂肪排空半衰期（小时）','ResidueHalfLifeHours':'残渣排空半衰期（小时）','WaterMlPerHour':'水吸收速率上限（毫升／小时）','DigestionGPerGameHour':'消化吞吐量（克／游戏小时）','BasalWaterLossGPerGameHour':'基础失水量（克／游戏小时）','EntericWaterLossLPerHour':'肠道疾病失水参数（升／小时）',
 'ClinicalDamageMultiplier':'临床伤害倍率','EnableInjuryActionEffects':'伤势行动效果开关','Format':'配置格式标识','ConfigVersion':'配置格式版本','Mode':'运行模式','PhysiologySpeed':'调节生理模拟时间的推进速度，1 为常速。','TelemetryEnabled':'开启后定期记录生理诊断采样。','CheckpointSeconds':'自动保存玩家生理状态的间隔（现实秒）。','EnableMovementEffects':'移动效果开关','EnableWoundTracking':'伤口追踪开关','EnableGroundWaterDrinking':'控制玩家能否对世界中的水源直接饮水。','EnableMedicalActions':'控制能否对角色执行止血和其他护理，需同时开启临床效果。','EnableEstimatedFoodEnergy':'食物能量估算开关','EstimatedKJPerSaturation':'每饱食度的估算能量（千焦）','DrinkServingL':'单次饮水份量（升）','DrinkCooldownRealSeconds':'同一角色两次饮水之间的最短间隔（现实秒）。','EnableDefecation':'排泄开关','BowelUnitsPerSaturation':'饱食度到排泄游戏单位的换算',
 'FreshWaterHazardPerL':'淡水每升危险参数','RainWaterHazardPerL':'雨水每升危险参数','FecalWaterHazardPerL':'粪便污染水每升危险参数','WaterPollutionHazardPerLByBlockCode':'方块水污染来源映射','AnimalWastePathogens':'动物排泄物病原组成','CarrionPathogens':'腐肉病原组成','DefaultRelativeHumidity':'默认相对湿度','DefaultClothingClo':'默认服装保温值（clo）','WindGameUnitToMps':'风速游戏单位到米／秒换算','HeatCacheToRadiantC':'附近热源到辐射温度换算','RoomHeatMaxBonusC':'室内增温上限（摄氏度）','RoomHeatCelsiusPerStrength':'每热源强度的室内增温（摄氏度）','RoomHeatHalfLifeHours':'室内热量半衰期（小时）','RainGameUnitToFilmKgPerSecond':'雨量到表面水膜质量速率换算','ClothingCloByCode':'物品保温值表（clo）','HeadgearShadeByCode':'头部装备遮阳比例表','CsvMaximumMiB':'遥测文件容量上限（MiB）','BedSleepPressureRecoveryMultiplier':'床上睡眠的睡压恢复倍率'
}
for field, water in [('Pond', '池塘'), ('Lake', '湖泊'), ('River', '河流')]:
    LABELS[field+'ShigellaPerL'] = water+'天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。'
for stem,label in [('SleepPressureRise','睡压上升'),('SleepPressureRecovery','睡压恢复'),('FatigueRise','疲劳上升'),('FatigueSleepRecovery','睡眠恢复疲劳'),('FatigueSeatedRecovery','坐姿恢复疲劳')]:
    LABELS[stem+'GameHours']=label+'时间（显式游戏小时，非空时覆盖秒值）'
    LABELS[stem+'Seconds']=label+'时间（规范化游戏秒）'

def esc(s): return html.escape(str(s),quote=False).replace('|','&#124;').replace('`','&#96;')


def type_body(src, filename, owner):
    text = (src/filename).read_text(encoding='utf-8-sig')
    return re.search(r'\b(?:record|class)\s+'+owner+r'\b[^\n]*\n\{(.*?)\n\}', text, re.S).group(1)


def validation_note(parent, name, kind, body, constants):
    if name == 'Valid' and parent == 'SurfaceWater':
        return '只读。由本组浑浊度和微生物负荷的校验结果自动生成。'
    if kind == 'boolean':
        return 'true 开启，false 关闭。'
    special = {
        'Format': '固定填写 seraph.release.config。',
        'ConfigVersion': '此版本固定为整数 1。',
        'Mode': 'survival 启用生存效果，shadow 在后台推进模拟，observe 仅观察。',
        'UrineProductionMlPerGameHour': '兼容旧配置。此版本的服务端不会读取该值来推进尿量。',
        'RespiratoryProtectionByCode': '最多 256 项。每项键长 1～128，值为 0～1 的防护比例。',
        'ChemicalGasProtectionByCode': '最多 256 项。每项键长 1～128，值为 0～1 的防护比例。',
        'RespiratorySourcesByBlockCode': '最多 256 项。键须含资源域和冒号，长度 1～128。每项强度大于 0 且不超过 1。',
        'WaterPollutionHazardPerLByBlockCode': '最多 256 项。键须含资源域和冒号，长度 1～128，可用末尾星号匹配。每项危险值为 0～100。',
        'AnimalWastePathogens': '最多 32 种已登记的病原。每种负荷允许 0～100。',
        'CarrionPathogens': '最多 32 种已登记的病原。每种负荷允许 0～100。',
        'ClothingCloByCode': '最多 2048 项。每项键长 1～128，保温值为 0～10 clo。',
        'HeadgearShadeByCode': '最多 2048 项。每项键长 1～128，遮光比例为 0～1。'
    }
    if name in special:
        return special[name]
    if name.startswith(('SleepPressure', 'Fatigue')) and name.endswith('GameHours'):
        return '可留 null 以采用秒值。填入时允许 1/60～27777 游戏小时，乘 3600 后覆盖对应秒值。'
    if name.startswith(('SleepPressure', 'Fatigue')) and name.endswith('Seconds'):
        low = 60 if name.endswith('RiseSeconds') else 30
        return f'{low}～100000000 游戏秒。对应的游戏小时字段有值时优先采用小时设置。'
    if parent == 'SurfaceWater':
        return '0～1。' if name.endswith('Turbidity') else '0～100。'
    if name in ('RainWaterHazardPerL', 'FreshWaterHazardPerL', 'FecalWaterHazardPerL'):
        return '每升危险值允许 0～100。'
    key = r'\b'+re.escape(name)
    bound = r'([\d.]+(?:e\d+)?|SchedulerOptions\.\w+)'
    match = re.search(key+r' is (<|<=) '+bound+r' or (>|>=) '+bound, body)
    if match:
        left, low, right, high = match.groups()
    else:
        match = re.search(r'BodyProfile\.In\('+key+r', '+bound+r', '+bound+r'\)', body)
        if not match:
            if parent == 'Sanitation' and name.endswith('PerGameHour'):
                return '每游戏小时允许 0～10。'
            raise ValueError(f'Unknown survival config validation: {parent}/{name}')
        low, high = match.groups()
        left, right = '<', '>'
    low, high = (constants.get(v, v) for v in (low, high))
    low, high = ('0'+v if v.startswith('.') else v for v in (low, high))
    if left == '<' and right == '>':
        note = f'{low}～{high}，含两端。'
    else:
        note = ('大于 ' if left == '<=' else '大于或等于 ')+low+(' 且小于 ' if right == '>=' else ' 且小于或等于 ')+high+'。'
    if name in ('JoggingSpeedGain', 'RunningSpeedGain'):
        note += '慢跑增益必须低于快跑增益。'
    return note


def generate_config_defaults(root, src):
    groups = {'': ('Seraph.Application/SeraphServerConfig.cs', 'SeraphServerConfig', '主配置'), **GROUP_FILES}
    out = ['# 生存配置字段（默认值）', '', '本表列出发布版本新建配置时使用的值。已运行实例的覆盖值见[当前字段与校验](/admin/seraph-config-semantics)。', '']
    for group, (filename, owner, title) in groups.items():
        out.extend(['## '+title, '', '| 字段 | 默认值 | 作用 |', '| --- | --- | --- |'])
        for typ, key, expr in re.findall(r'public ([\w<>?, ]+) (\w+) \{ get; init; \}(?: = ([^;\n]+);)?', type_body(src,filename,owner)):
            if key in GROUP_FILES:
                value, help_text = '见下方分组', GROUP_FILES[key][2]+'参数。'
            else:
                help_text = LABELS[key]
                value = expr if expr else ('null' if typ.endswith('?') else 'false' if typ == 'bool' else '0')
                if typ.startswith('Dictionary'):
                    value = json.dumps({k:float(v) for k,v in re.findall(r'\["([^"]+)"\] = ([.\d]+)', expr)}, ensure_ascii=False)
                elif '/' in expr:
                    a,b = expr.replace('d','').split('/')
                    value = format(float(a)/float(b), '.10g')
                elif re.fullmatch(r'\.\d+',value):
                    value = '0'+value
            out.append(f'| <code>{key}</code> | <code>{esc(value)}</code> | {esc(help_text)} |')
        out.append('')
    out += ['## 校验边界', '', '调整前核对[各项范围和单位](/admin/seraph-config-semantics)。保存后重启服务端，再由管理员在游戏中输入 `/vsslssmod probe` 检查。']
    write_generated(root/'docs/admin/survival-config-full.md','\n'.join(out))

def generate_config_semantics(root,src):
    rows=[]
    groups = {'': ('Seraph.Application/SeraphServerConfig.cs', 'SeraphServerConfig', '主配置'), **GROUP_FILES}
    bodies = {group: type_body(src,filename,owner) for group,(filename,owner,_) in groups.items()}
    scheduler = type_body(src,'Seraph.Core/Simulation/BoundedTimeScheduler.cs','SchedulerOptions')
    constants = {'SchedulerOptions.'+k:v for k,v in re.findall(r'public const double (\w+) = ([\d.]+);',scheduler)}
    for line in (root/'docs/reference/configs/9ed44761146e.md').read_text(encoding='utf-8').splitlines():
        m=re.match(r'\| <code>(.*?)</code> \| (.*?) \| <code>(.*?)</code> \|',line)
        if m: rows.append(m.groups())
    out=['# 生存配置：中文含义、当前值与校验','','这里列出服务器配置表中的当前值。修改文件后按[配置操作流程](/pack/configuration)重启并验证。','',
      '## 阅读方法','','每项先给中文含义，再保留可搜索的原字段。危险参数、病原负荷和概率不是同一种数值，不能统一换算为百分比。','',
      '| 中文含义 | 原字段路径 | 当前值 | 校验说明 |','| --- | --- | --- | --- |']
    for path,typ,val in rows:
        parts=html.unescape(path).strip('/').split('/'); parent=parts[0]; name=parts[-1]
        property_name=name if parent in GROUP_FILES else parent
        label=LABELS[property_name]
        if parent not in GROUP_FILES and name!=parent: label+=' / '+name
        limits=validation_note(parent,property_name,typ,bodies.get(parent,bodies['']),constants)
        out.append(f'| {esc(label)} | <code>{path}</code> | <code>{val}</code> | {esc(limits)} |')
    out += ['', '## 配置变更与单位','','- 格式要求为 `Format=seraph.release.config` 和 `ConfigVersion=1`。','- `ResolveUnits()` 将五项非空的游戏小时字段乘 3600，覆盖对应秒字段；空值保留原秒值。','- 模式支持 `survival`、`shadow`、`observe`；生理速度必须为有限数，范围 0.1～20。','- 运行时设置会校验权限和修订号；无效变更不会提交。启动加载失败与运行时拒绝变更应分别排查。','- 字典项要求依各字段校验而定。水污染来源支持完整代码及末尾星号模式，不能笼统要求所有映射都必须是精确物品代码。','', '[全部配置表](/admin/config-tables) · [源码默认值](/admin/survival-config-full)']
    write_generated(root/'docs/admin/seraph-config-semantics.md','\n'.join(out))
