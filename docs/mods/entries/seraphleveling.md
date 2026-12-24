<!-- generated:start -->
# 技能成长

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph Leveling |
| 模组 ID | <code>seraphleveling</code> |
| 模组版本 | 1.23.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

挖矿、行走或加工猎物积累对应特质。用 `/trait mining` 查看采矿进度，或在 C 键角色面板打开“技能效果”检查当前加成。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SeraphLeveling.json](/reference/configs/3c1e1a2f48c4) | 服务端 | MiningBaseBlocksPerIncrement 和 MiningIncrementStep 控制采矿进阶。保存后由管理员运行 /trait reloadconfig，再用 /trait mining 查看。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/seraphleveling/config/traits.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/seraphleveling/config/traits.json</code> | 按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].attributes</code> | 按属性代码给角色施加特质修正。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].type</code> | 选择物品、方块或数据类型。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

武器专长和稳定瞄准的扩展指令需要 Combat Overhaul 兼容。当前整合包未安装 Combat Overhaul。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/trait</code> | 玩家 | 显示特质进阶总览。 | <code>/trait</code> |
| <code>/trait mining</code> | 玩家 | 查看本人的采矿进度。 | <code>/trait mining</code> |
| <code>/trait miningbase [方块数]</code> | controlserver | 查询或设置采矿每级所需基础累计量。 | <code>/trait miningbase 100</code> |
| <code>/trait mininglevel [等级] [工具名]</code> | controlserver | 查询或设置本人的采矿等级。 | <code>/trait mininglevel 2</code> |
| <code>/trait miningmax [百分比]</code> | controlserver | 查询或设置采矿效果的加成上限。 | <code>/trait miningmax 10</code> |
| <code>/trait miningincrement [步长]</code> | controlserver | 查询或设置采矿每点进度的增量。 | <code>/trait miningincrement 1</code> |
| <code>/trait melee</code> | 玩家 | 查看本人的近战进度。 | <code>/trait melee</code> |
| <code>/trait meleebase [伤害值]</code> | controlserver | 查询或设置近战每级所需基础累计量。 | <code>/trait meleebase 50</code> |
| <code>/trait meleelevel [等级] [工具名]</code> | controlserver | 查询或设置本人的近战等级。 | <code>/trait meleelevel 2</code> |
| <code>/trait meleemax [百分比]</code> | controlserver | 查询或设置近战效果的加成上限。 | <code>/trait meleemax 10</code> |
| <code>/trait meleeincrement [步长]</code> | controlserver | 查询或设置近战每点进度的增量。 | <code>/trait meleeincrement 1</code> |
| <code>/trait ranged</code> | 玩家 | 查看本人的远程进度。 | <code>/trait ranged</code> |
| <code>/trait rangedbase [伤害值]</code> | controlserver | 查询或设置远程每级所需基础累计量。 | <code>/trait rangedbase 50</code> |
| <code>/trait rangedlevel [等级] [工具名]</code> | controlserver | 查询或设置本人的远程等级。 | <code>/trait rangedlevel 2</code> |
| <code>/trait rangedmax [百分比]</code> | controlserver | 查询或设置远程效果的加成上限。 | <code>/trait rangedmax 10</code> |
| <code>/trait rangedmaxacc [百分比]</code> | controlserver | 设置远程命中加成上限（百分比）。 | <code>/trait rangedmaxacc 10</code> |
| <code>/trait rangedmaxdist [百分比]</code> | controlserver | 设置射程加成上限（百分比）。 | <code>/trait rangedmaxdist 10</code> |
| <code>/trait rangedincrement [步长]</code> | controlserver | 查询或设置远程每点进度的增量。 | <code>/trait rangedincrement 1</code> |
| <code>/trait walking</code> | 玩家 | 查看本人的步行进度。 | <code>/trait walking</code> |
| <code>/trait walkingbase [方块数]</code> | controlserver | 查询或设置步行每级所需基础累计量。 | <code>/trait walkingbase 100</code> |
| <code>/trait walkinglevel [等级]</code> | controlserver | 查询或设置本人的步行等级。 | <code>/trait walkinglevel 2</code> |
| <code>/trait walkingmax [百分比]</code> | controlserver | 查询或设置步行效果的加成上限。 | <code>/trait walkingmax 10</code> |
| <code>/trait walkingincrement [步长]</code> | controlserver | 查询或设置步行每点进度的增量。 | <code>/trait walkingincrement 1</code> |
| <code>/trait hunger</code> | 玩家 | 查看本人的饥饿消耗进度。 | <code>/trait hunger</code> |
| <code>/trait hungerbase [秒]</code> | controlserver | 查询或设置饥饿消耗每级所需基础累计量。 | <code>/trait hungerbase 10</code> |
| <code>/trait hungerlevel [等级]</code> | controlserver | 查询或设置本人的饥饿消耗等级。 | <code>/trait hungerlevel 2</code> |
| <code>/trait hungermax [百分比]</code> | controlserver | 查询或设置饥饿消耗效果的加成上限。 | <code>/trait hungermax 10</code> |
| <code>/trait hungerincrement [步长]</code> | controlserver | 查询或设置饥饿消耗每点进度的增量。 | <code>/trait hungerincrement 1</code> |
| <code>/trait armor</code> | 玩家 | 查看本人的护甲进度。 | <code>/trait armor</code> |
| <code>/trait armorlevel [等级] [护甲部件]</code> | controlserver | 查询或设置本人的护甲等级。 | <code>/trait armorlevel 2</code> |
| <code>/trait armorwalkspeedlevel [等级]</code> | controlserver | 查询或调整护甲移速惩罚减免等级。 | <code>/trait armorwalkspeedlevel 2</code> |
| <code>/trait armordurabilitymax [百分比]</code> | controlserver | 设置护甲耐久加成上限。 | <code>/trait armordurabilitymax 10</code> |
| <code>/trait armorwalkspeedmax [百分比]</code> | controlserver | 设置护甲移速惩罚减免上限。 | <code>/trait armorwalkspeedmax 10</code> |
| <code>/trait armortimebase [秒]</code> | controlserver | 调整进阶所需穿甲秒数。 | <code>/trait armortimebase 10</code> |
| <code>/trait armordamagebase [伤害值]</code> | controlserver | 调整进阶所需格挡伤害。 | <code>/trait armordamagebase 50</code> |
| <code>/trait armorrepairbase [修理次数]</code> | controlserver | 调整进阶所需维修次数。 | <code>/trait armorrepairbase 5</code> |
| <code>/trait testwalkspeed [百分比]</code> | controlserver | 应用测试移速修正，输入 0 清除。 | <code>/trait testwalkspeed 10</code> |
| <code>/trait clothier</code> | 玩家 | 查看本人的制衣进度。 | <code>/trait clothier</code> |
| <code>/trait clothierrequired [数量]</code> | controlserver | 调整解锁缝纫包需要制作的不同服装数量。 | <code>/trait clothierrequired 10</code> |
| <code>/trait clothierlevel [等级]</code> | controlserver | 查看或修改已制作的不同服装数量。 | <code>/trait clothierlevel 2</code> |
| <code>/trait mender</code> | 玩家 | 查看本人的修补进度。 | <code>/trait mender</code> |
| <code>/trait menderbase [修理次数]</code> | controlserver | 查询或设置修补每级所需基础累计量。 | <code>/trait menderbase 5</code> |
| <code>/trait menderlevel [等级]</code> | controlserver | 查询或设置本人的修补等级。 | <code>/trait menderlevel 2</code> |
| <code>/trait mendermax [百分比]</code> | controlserver | 查询或设置修补效果的加成上限。 | <code>/trait mendermax 10</code> |
| <code>/trait pilferer</code> | 玩家 | 查看本人的搜掠进度。 | <code>/trait pilferer</code> |
| <code>/trait pilfererbase [点数]</code> | controlserver | 查询或设置搜掠每级所需基础累计量。 | <code>/trait pilfererbase 1</code> |
| <code>/trait pilfererlevel [等级]</code> | controlserver | 查询或设置本人的搜掠等级。 | <code>/trait pilfererlevel 2</code> |
| <code>/trait pilferermax [百分比]</code> | controlserver | 查询或设置搜掠效果的加成上限。 | <code>/trait pilferermax 10</code> |
| <code>/trait resourceful</code> | 玩家 | 查看本人的屠宰收益进度。 | <code>/trait resourceful</code> |
| <code>/trait resourcefulbase [动物数]</code> | controlserver | 查询或设置屠宰收益每级所需基础累计量。 | <code>/trait resourcefulbase 10</code> |
| <code>/trait resourcefullevel [等级]</code> | controlserver | 查询或设置本人的屠宰收益等级。 | <code>/trait resourcefullevel 2</code> |
| <code>/trait resourcefulmax [百分比]</code> | controlserver | 查询或设置屠宰收益效果的加成上限。 | <code>/trait resourcefulmax 10</code> |
| <code>/trait forager</code> | 玩家 | 查看本人的采集进度。 | <code>/trait forager</code> |
| <code>/trait foragerbase [作物数]</code> | controlserver | 查询或设置采集每级所需基础累计量。 | <code>/trait foragerbase 10</code> |
| <code>/trait foragerlevel [等级]</code> | controlserver | 查询或设置本人的采集等级。 | <code>/trait foragerlevel 2</code> |
| <code>/trait foragermax [百分比]</code> | controlserver | 查询或设置采集效果的加成上限。 | <code>/trait foragermax 10</code> |
| <code>/trait furtive</code> | 玩家 | 查看本人的潜行进度。 | <code>/trait furtive</code> |
| <code>/trait furtivelevel [等级]</code> | controlserver | 查询或设置本人的潜行等级。 | <code>/trait furtivelevel 2</code> |
| <code>/trait precise</code> | 玩家 | 查看本人的机械伤害进度。 | <code>/trait precise</code> |
| <code>/trait preciselevel [等级] [工具名]</code> | controlserver | 查询或设置本人的机械伤害等级。 | <code>/trait preciselevel 2</code> |
| <code>/trait technical</code> | 玩家 | 查看本人的技术进度。 | <code>/trait technical</code> |
| <code>/trait technicalunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定技术特质。 | <code>/trait technicalunlock true</code> |
| <code>/trait hardyhealth</code> | 玩家 | 查看本人的强健体质进度。 | <code>/trait hardyhealth</code> |
| <code>/trait hardyhealthunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定强健体质特质。 | <code>/trait hardyhealthunlock true</code> |
| <code>/trait bowyer</code> | 玩家 | 查看本人的制弓进度。 | <code>/trait bowyer</code> |
| <code>/trait bowyerunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定制弓特质。 | <code>/trait bowyerunlock true</code> |
| <code>/trait improviser</code> | 玩家 | 查看本人的应变进度。 | <code>/trait improviser</code> |
| <code>/trait improviserunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定应变特质。 | <code>/trait improviserunlock true</code> |
| <code>/trait tinkerer</code> | 玩家 | 查看本人的修造进度。 | <code>/trait tinkerer</code> |
| <code>/trait tinkererunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定修造特质。 | <code>/trait tinkererunlock true</code> |
| <code>/trait merciless</code> | 玩家 | 查看本人的无情进度。 | <code>/trait merciless</code> |
| <code>/trait mercilessunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定无情特质。 | <code>/trait mercilessunlock true</code> |
| <code>/trait claustrophobic</code> | 玩家 | 查看本人的幽闭恐惧进度。 | <code>/trait claustrophobic</code> |
| <code>/trait claustrophobicunlock &lt;true&#124;false&gt;</code> | controlserver | 手动解锁或锁定幽闭恐惧特质。 | <code>/trait claustrophobicunlock true</code> |
| <code>/trait reset</code> | controlserver | 将本人的全部特质进度归零。 | <code>/trait reset</code> |
| <code>/trait resetplayer &lt;玩家名&gt;</code> | controlserver | 重置指定玩家的特质。 | <code>/trait resetplayer Ari</code> |
| <code>/trait resetall [confirm]</code> | controlserver | 传 confirm 确认重置所有在线与离线玩家的特质。 | <code>/trait resetall confirm</code> |
| <code>/trait export [玩家名]</code> | controlserver | 将本人或指定玩家的全部进度导出为 JSON。 | <code>/trait export Ari</code> |
| <code>/trait import &lt;文件名&gt; [玩家名]</code> | controlserver | 从指定文件恢复本人或目标玩家的进度，会替换当前记录。 | <code>/trait import Ari.json Ari</code> |
| <code>/trait resetconfig</code> | controlserver | 将基础值、增量和上限恢复默认。 | <code>/trait resetconfig</code> |
| <code>/trait reloadconfig</code> | controlserver | 立即重读 SeraphLeveling.json。 | <code>/trait reloadconfig</code> |
| <code>/trait verify</code> | controlserver | 显示本模组写入的合成属性及各项贡献。 | <code>/trait verify</code> |
| <code>/trait maxall</code> | controlserver | 将全部特质提升到最高以便测试。 | <code>/trait maxall</code> |
| <code>/trait testsuite [类别]</code> | controlserver | 运行特质计算自检。省略类别或填 all 运行全套，list 列出分类。可选 mining、melee、ranged、walking、hunger、armor、negative、detection 或 persistence。 | <code>/trait testsuite</code> |
| <code>/trait testsuite1</code> | controlserver | 将所有技能设为 1 点以检查特质显示。 | <code>/trait testsuite1</code> |
| <code>/trait coproficiency</code> | 玩家 | 查看 Combat Overhaul 的武器熟练度，需另有相应兼容模组。 | <code>/trait coproficiency</code> |
| <code>/trait colevel &lt;专长&gt; &lt;点数&gt; [工具名]</code> | controlserver | 设置 Combat Overhaul 专长点数，工具可选。 | <code>/trait colevel bows 1</code> |
| <code>/trait coreset</code> | controlserver | 清空 Combat Overhaul 熟练度。 | <code>/trait coreset</code> |
| <code>/trait comaxall</code> | controlserver | 将 Combat Overhaul 各类熟练度升满。 | <code>/trait comaxall</code> |
| <code>/trait bows</code> | 玩家 | 查看本人弓的 Combat Overhaul 专长进度。 | <code>/trait bows</code> |
| <code>/trait bows base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弓专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait bows base 1</code> |
| <code>/trait bows increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弓专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait bows increment 1</code> |
| <code>/trait bows level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弓专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait bows level 1</code> |
| <code>/trait bows max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弓专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait bows max 10</code> |
| <code>/trait crossbows</code> | 玩家 | 查看本人弩的 Combat Overhaul 专长进度。 | <code>/trait crossbows</code> |
| <code>/trait crossbows base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弩专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait crossbows base 1</code> |
| <code>/trait crossbows increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弩专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait crossbows increment 1</code> |
| <code>/trait crossbows level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弩专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait crossbows level 1</code> |
| <code>/trait crossbows max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置弩专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait crossbows max 10</code> |
| <code>/trait firearms</code> | 玩家 | 查看本人火器的 Combat Overhaul 专长进度。 | <code>/trait firearms</code> |
| <code>/trait firearms base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置火器专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait firearms base 1</code> |
| <code>/trait firearms increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置火器专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait firearms increment 1</code> |
| <code>/trait firearms level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置火器专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait firearms level 1</code> |
| <code>/trait firearms max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置火器专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait firearms max 10</code> |
| <code>/trait slings</code> | 玩家 | 查看本人投石索的 Combat Overhaul 专长进度。 | <code>/trait slings</code> |
| <code>/trait slings base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置投石索专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait slings base 1</code> |
| <code>/trait slings increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置投石索专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait slings increment 1</code> |
| <code>/trait slings level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置投石索专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait slings level 1</code> |
| <code>/trait slings max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置投石索专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait slings max 10</code> |
| <code>/trait onehandedswords</code> | 玩家 | 查看本人单手剑的 Combat Overhaul 专长进度。 | <code>/trait onehandedswords</code> |
| <code>/trait onehandedswords base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置单手剑专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait onehandedswords base 1</code> |
| <code>/trait onehandedswords increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置单手剑专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait onehandedswords increment 1</code> |
| <code>/trait onehandedswords level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置单手剑专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait onehandedswords level 1</code> |
| <code>/trait onehandedswords max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置单手剑专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait onehandedswords max 10</code> |
| <code>/trait twohandedswords</code> | 玩家 | 查看本人双手剑的 Combat Overhaul 专长进度。 | <code>/trait twohandedswords</code> |
| <code>/trait twohandedswords base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置双手剑专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait twohandedswords base 1</code> |
| <code>/trait twohandedswords increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置双手剑专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait twohandedswords increment 1</code> |
| <code>/trait twohandedswords level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置双手剑专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait twohandedswords level 1</code> |
| <code>/trait twohandedswords max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置双手剑专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait twohandedswords max 10</code> |
| <code>/trait cospears</code> | 玩家 | 查看本人矛的 Combat Overhaul 专长进度。 | <code>/trait cospears</code> |
| <code>/trait cospears base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置矛专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait cospears base 1</code> |
| <code>/trait cospears increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置矛专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait cospears increment 1</code> |
| <code>/trait cospears level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置矛专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait cospears level 1</code> |
| <code>/trait cospears max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置矛专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait cospears max 10</code> |
| <code>/trait javelins</code> | 玩家 | 查看本人标枪的 Combat Overhaul 专长进度。 | <code>/trait javelins</code> |
| <code>/trait javelins base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置标枪专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait javelins base 1</code> |
| <code>/trait javelins increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置标枪专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait javelins increment 1</code> |
| <code>/trait javelins level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置标枪专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait javelins level 1</code> |
| <code>/trait javelins max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置标枪专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait javelins max 10</code> |
| <code>/trait maces</code> | 玩家 | 查看本人钉锤的 Combat Overhaul 专长进度。 | <code>/trait maces</code> |
| <code>/trait maces base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置钉锤专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait maces base 1</code> |
| <code>/trait maces increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置钉锤专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait maces increment 1</code> |
| <code>/trait maces level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置钉锤专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait maces level 1</code> |
| <code>/trait maces max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置钉锤专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait maces max 10</code> |
| <code>/trait clubs</code> | 玩家 | 查看本人棍棒的 Combat Overhaul 专长进度。 | <code>/trait clubs</code> |
| <code>/trait clubs base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置棍棒专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait clubs base 1</code> |
| <code>/trait clubs increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置棍棒专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait clubs increment 1</code> |
| <code>/trait clubs level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置棍棒专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait clubs level 1</code> |
| <code>/trait clubs max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置棍棒专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait clubs max 10</code> |
| <code>/trait halberds</code> | 玩家 | 查看本人戟的 Combat Overhaul 专长进度。 | <code>/trait halberds</code> |
| <code>/trait halberds base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置戟专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait halberds base 1</code> |
| <code>/trait halberds increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置戟专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait halberds increment 1</code> |
| <code>/trait halberds level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置戟专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait halberds level 1</code> |
| <code>/trait halberds max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置戟专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait halberds max 10</code> |
| <code>/trait poleaxe</code> | 玩家 | 查看本人长柄斧的 Combat Overhaul 专长进度。 | <code>/trait poleaxe</code> |
| <code>/trait poleaxe base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长柄斧专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait poleaxe base 1</code> |
| <code>/trait poleaxe increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长柄斧专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait poleaxe increment 1</code> |
| <code>/trait poleaxe level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长柄斧专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait poleaxe level 1</code> |
| <code>/trait poleaxe max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长柄斧专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait poleaxe max 10</code> |
| <code>/trait coaxes</code> | 玩家 | 查看本人斧的 Combat Overhaul 专长进度。 | <code>/trait coaxes</code> |
| <code>/trait coaxes base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置斧专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait coaxes base 1</code> |
| <code>/trait coaxes increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置斧专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait coaxes increment 1</code> |
| <code>/trait coaxes level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置斧专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait coaxes level 1</code> |
| <code>/trait coaxes max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置斧专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait coaxes max 10</code> |
| <code>/trait quarterstaff</code> | 玩家 | 查看本人长棍的 Combat Overhaul 专长进度。 | <code>/trait quarterstaff</code> |
| <code>/trait quarterstaff base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长棍专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait quarterstaff base 1</code> |
| <code>/trait quarterstaff increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长棍专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait quarterstaff increment 1</code> |
| <code>/trait quarterstaff level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长棍专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait quarterstaff level 1</code> |
| <code>/trait quarterstaff max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置长棍专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait quarterstaff max 10</code> |
| <code>/trait steadyaim</code> | 玩家 | 查看本人稳定瞄准的 Combat Overhaul 专长进度。 | <code>/trait steadyaim</code> |
| <code>/trait steadyaim base [伤害值]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置稳定瞄准专长的每次进阶所需的基础伤害量，最小为 1。 | <code>/trait steadyaim base 1</code> |
| <code>/trait steadyaim increment [非负整数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置稳定瞄准专长的每增加一点进度后门槛增加的数值，最小为 0。 | <code>/trait steadyaim increment 1</code> |
| <code>/trait steadyaim level [点数]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置稳定瞄准专长的当前点数，范围从 0 到该专长的上限。 | <code>/trait steadyaim level 1</code> |
| <code>/trait steadyaim max [百分比]</code> | 玩家可查，修改需 controlserver | 省略数值可查询，填整数则设置稳定瞄准专长的加成上限的百分比，填 10 表示最高加成 10%。 | <code>/trait steadyaim max 10</code> |
| <code>/trait sleepbuff</code> | 玩家 | 查看当前睡眠增益。 | <code>/trait sleepbuff</code> |
| <code>/trait decay</code> | 玩家 | 查看当前技能衰减状态。 | <code>/trait decay</code> |
| <code>/trait all</code> | 玩家 | 查看本人全部特质进度。 | <code>/trait all</code> |
| <code>/trait soundvolume [音量]</code> | controlserver | 查询或设置升级提示音量，范围 0–1。 | <code>/trait soundvolume 0.5</code> |
| <code>/trait testsound [音量]</code> | controlserver | 按指定音量试听升级提示音。 | <code>/trait testsound 0.5</code> |
| <code>/trait swimming</code> | 玩家 | 查看本人的游泳进度。 | <code>/trait swimming</code> |
| <code>/trait swimminglevel [等级]</code> | controlserver | 查询或设置本人的游泳等级。 | <code>/trait swimminglevel 2</code> |
| <code>/trait tempresist</code> | 玩家 | 查看本人的时空抗性进度。 | <code>/trait tempresist</code> |
| <code>/trait temprecharge</code> | 玩家 | 查看本人的时空恢复进度。 | <code>/trait temprecharge</code> |
| <code>/trait tempstability [数值]</code> | controlserver | 查询或设置测试用时空稳定度，范围 0–1。 | <code>/trait tempstability 0.5</code> |
| <code>/trait tempresistlevel [等级]</code> | controlserver | 查询或设置本人的时空抗性等级。 | <code>/trait tempresistlevel 2</code> |
| <code>/trait temprechargelevel [等级]</code> | controlserver | 查询或设置本人的时空恢复等级。 | <code>/trait temprechargelevel 2</code> |
| <code>/trait setplayer &lt;玩家名&gt; &lt;特质&gt; &lt;等级&gt; [工具名]</code> | controlserver | 调整在线或离线玩家的指定特质等级。离线时使用完整姓名。 | <code>/trait setplayer Ari mining 2</code> |

[配方与游戏内手册](/reference/recipes/seraphleveling)

[返回模组清单](/mods/)
<!-- generated:end -->
