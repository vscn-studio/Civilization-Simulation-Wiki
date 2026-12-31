"""How to use packaged resources that live under assets/*/config/."""


def asset_help(path):
    relative = path.split('/config/')[1]
    directory, _, filename = relative.rpartition('/')
    group = directory.split('/')[0]
    if filename == 'configlib-patches.json':
        return '定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。'
    if path == 'assets/craftablelocusts/config/imm.json':
        return '定义模组管理器可调整的机械蝗虫零件平均掉落量及寻宝商人的交易参数。'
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
    if group == 'carryanimations':
        return '定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。'
    if group == 'carrytypes':
        return '定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。'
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
    if group == 'flocks-species':
        return '定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。'
    if group == 'loadingsteps':
        return '定义对应枪械的装填与操作步骤，包括顺序、动作、耗时和所需材料。'
    lookup = {
        'weathering':'stages 定义材料在风化架上经历的各个阶段。',
        'rkncrafting_animations':'defaultAnimation 指定默认制作动作，toolCraftingAnimation 和 tagMatch 分别按工具及标签替换动作。',
        'remaps':'定义脚手架相关资源代码的重映射关系。',
        'braisingfats':'按 code 匹配焖煮油脂，rendered 指定熬制后的对应材料。','braisingliquids':'按 code 匹配焖煮液，look 指定成品显示外观。','braisingmeats':'按 code 匹配可焖煮的肉类，meat 指定对应肉类类别。','eggsides':'登记蛋料理配菜的物品代码、模型与纹理。','toppings':'登记装盘配料代码及其显示纹理。',
        'compatibility':'记录本版识别的外部模组、版本、能力归属及配套处理。用 /vsslssmod compat 查看实际加载结果。',
        'foods':'定义食材匹配规则、每份重量和每百克组成。覆盖文件及逐项用途见本页的 vsslssmod.Foods.json。',
        'traits':'按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。',
        'rockdata':'按岩种对应原岩、裂纹岩、石料、抛光石、砖、砾石和沙的物品或方块代码。',
        'torchescontributeheat':'heatStrength 控制火把供热强度，maxDistance 控制有效距离。',
        'characterclasses':'注册角色职业，enabled 决定是否启用，traits 指定特质，gear 指定初始装备。',
        'defaultstyle':'定义 VS ImGui 界面的控件间距、颜色、字体、边框和圆角等样式参数。',
        'metals':'按金属类型定义相关枪械材料参数。','woods':'按木材类型定义枪械系统使用的数值倍率。',
        'hod.additemhydration':'为草药饮品和酊剂指定摄入后的水分补充量。',
        'infusions':'定义草药效果、发酵、调配、陈化及制作参数。',
        'medicinals':'定义药物类别、药剂效果、制作材料及相关成长参数。',
        'smokeables':'定义烟草、烟斗、香类和咀嚼物品的效果与使用参数。',
        'starter':'未安装自定义任务书时生成的示例内容，包含章节、目标、关联代码和多语言教程。',
        'commands-zh-cn':'任务书内指令清单的中文说明，仅用于显示。',
        'calibers':'按游戏内口径类别定义弹药与配件的匹配参数。',
        'recipe-domains':'列出生存指南配方索引收录的资源域。',
        'seraphguide/workshops':'定义手册制作演示及其步骤、材料、动作和结果。',
        'limeproducing':'定义可用于煅烧生石灰的石块代码模式。',
        'barkdrops':'按树种定义树皮采集时可获得的材料与概率。',
        'chapters':'定义生存指南章节及其包含的模组、手册页和配方。',
        'news':'模组附带的版本与更新摘要元数据。',
        'drum-durations':'以打击乐音符编号为键，值为该音符的声音持续时间。',
        'package-record':'schemaVersion 标记结构，modId 与 packageVersion 标记汉化包，entries 记录所收录翻译。由更新器维护。',
        'refrigerants':'按冰类物品代码映射制冷设备使用的冷却值。',
        'stationnames':'生成运输站名时使用的开头、词干、结尾和特殊名称列表。',
        'trackmaterialspeeds':'按轨道类型和木质或金属材料定义车辆运行速度。',
    }
    return lookup[relative[:-5]]
