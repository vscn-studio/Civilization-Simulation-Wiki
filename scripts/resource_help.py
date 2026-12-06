"""How to use packaged resources that live under assets/*/config/."""


def asset_help(path):
    relative = path.split('/config/')[1]
    directory, _, filename = relative.rpartition('/')
    group = directory.split('/')[0]
    if filename == 'configlib-patches.json':
        return '定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。'
    if filename == 'imm.json':
        return 'Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。'
    if group in ('weatherevents', 'weatherpatterns', 'windpatterns'):
        subject = {'weatherevents':'天气事件', 'weatherpatterns':'云层、雾与降水组合', 'windpatterns':'风型'}[group]
        return '定义此'+subject+'。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。'
    if group == 'tradelists':
        return '此类商人的商品与资金。money 控制资金，buying 列出商人收购的物品，selling 列出出售物及报价。'
    if group == 'transformtemplates':
        return '设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。'
    if group == 'restrictions':
        return '规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。'
    if group == 'transformations':
        return '按物品代码设置其摆在这种储具上的位置、旋转和缩放。'
    if group == 'platforms':
        return '为对应载具设置可行走区域。entityPrefix 或 requiredClass 匹配实体，boxes 与 attachmentBoxes 分别描述平台和附属部位的碰撞盒。'
    if group == 'footprints':
        return '指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。'
    if group == 'toolsmith':
        kind = directory.split('/')[1]
        subject = {'bindings':'绑扎件','grips':'握把','handles':'工具柄','treatments':'处理材料','bluntheadedtools':'钝头工具','partblacklist':'排除的部件','singleparttools':'单部件工具','tinkerabletools':'可组装工具','toolheads':'工具头','woodinbindingshapes':'绑扎模型带木料的工具'}[directory.split('/')[2]]
        if kind == 'regex':
            return '匹配'+subject+'的物品代码。数组每项是一条匹配式，用来识别文件名所指来源的物品。'
        if kind == 'parts':
            return '登记可用的'+subject+'，用 id 和属性标签关联部件、模型、纹理及属性组。'
        return '定义'+subject+'的属性组。id 供部件引用，耐久、速度或材料字段参与组装结算。'
    if group == 'vatrecipes':
        return '大缸密封加工配方。ingredients 指定投料，sealHours 控制密封小时数，output 指定产物。'
    if group == 'evaporation':
        return '蒸发池配方。input 指定原液，litres 是每批用量，output 指定结晶产物。'
    lookup = {
        'weathering':'stages 定义材料在风化架上经历的各个阶段。',
        'draftprofiles':'HitchWhitelist 指定可挂接动物，DefaultProfile 为默认牵引参数，EntityProfiles 按动物覆盖，TeamSpeedMode 决定两匹马的速度如何合并。',
        'rkncrafting_animations':'defaultAnimation 指定默认制作动作，toolCraftingAnimation 和 tagMatch 分别按工具及标签替换动作。',
        'compat/extremeweather':'把极端天气的风暴、龙卷风设置映射到海况与船舶模拟。',
        'person':'body、carried 和 breaking 分别设定游泳者身体、携带重量和碎浪作用。',
        'propulsion':'rower、pole、strokes 分别设定划手出力、撑篙和划桨行程。',
        'remapentities':'列出需要重映射船型或材质的实体代码。',
        'remaps':'按船型选择船壳或芦苇材料的对应关系。',
        'sailing':'设置帆的曲度、单位面积质量、船员、索具和风对船帆的作用。',
        'seaweather':'设置海况成长时间、主导风向、天气系统、洋流与波浪。',
        'shore':'设置岸浪爬升、水层、海床类型与沿岸过渡范围。',
        'soundscape':'设置海声探测间隔、岸浪声、波峰声、船壳声和划桨音量。',
        'storms':'设置风暴更新间隔、舱底进水、系泊受力、搁浅、雷击和风眼。',
        'wind':'设置空气密度、参考高度、风速梯度及船体风阻。',
        'vessels/canoebarks':'按树皮材料指定树皮舟的物理参数。','vessels/damage':'定义船体受损条件和损伤响应。','vessels/drag':'定义船型的水阻和速度损失。','vessels/hides':'定义皮船使用的兽皮材料。','vessels/hull':'定义船壳几何及浮力模拟参数。','vessels/mass':'定义船体质量相关参数。','vessels/materials':'定义造船材料的物理属性。','vessels/notwood':'列出应从木材匹配中排除的代码。','vessels/rapids':'定义船只在急流中的响应。','vessels/woodrecipes':'按制船配方识别所用木料。',
        'braisingfats':'按 code 匹配焖煮油脂，rendered 指定熬制后的对应材料。','braisingliquids':'按 code 匹配焖煮液，look 指定成品显示外观。','braisingmeats':'按 code 匹配可焖煮的肉类，meat 指定对应肉类类别。','eggsides':'登记蛋料理配菜的物品代码、模型与纹理。','toppings':'登记装盘配料代码及其显示纹理。',
        'compatibility':'记录本版识别的外部模组、版本、能力归属及配套处理。用 /vsslssmod compat 查看实际加载结果。',
        'foods':'定义食材匹配规则、每份重量和每百克组成。覆盖文件及逐项用途见本页的 vsslssmod.Foods.json。',
        'traits':'按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。',
        'rockdata':'按岩种对应原岩、裂纹岩、石料、抛光石、砖、砾石和沙的物品或方块代码。',
        'torchescontributeheat':'heatStrength 控制火把供热强度，maxDistance 控制有效距离。',
        'characterclasses':'注册角色职业，enabled 决定是否启用，traits 指定特质，gear 指定初始装备。',
        'drum-durations':'以打击乐音符编号为键，值为该音符的声音持续时间。',
        'package-record':'schemaVersion 标记结构，modId 与 packageVersion 标记汉化包，entries 记录所收录翻译。由更新器维护。',
    }
    return lookup[relative[:-5]]
