<!-- generated:start -->
# 死亡扩展

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Dead |
| 模组 ID | <code>dead</code> |
| 模组版本 | 2.11.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

重生后返回死亡地点，找到保留外观和装备的遗体。按交互提示持续搜取，成员可取物的时间受服务器锁定规则影响。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [dead.json](/reference/configs/a73888b38ecf) | 服务端 | BodyExpireDays 控制遗体保留天数，CorpseLockHours 控制锁定小时。用测试角色的遗体验证取物。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>DisableHarvesting</code> | boolean | <code>false</code> | — | 完全禁用尸体采集：无法悬挂、剥皮、肢解或采集，也不会有掉落物。 |
| <code>KeepInventoryOnDeath</code> | string | <code>None</code> | ["None", "ArmorAndClothing", "All"] | 玩家死亡后保留的内容。无：所有物品都转移到尸体上。护甲和衣物：穿戴的护甲和衣物留在玩家身上，其余转移到尸体上。全部：整个物品栏留在玩家身上，尸体生成时为空。 |
| <code>LootHoldSeconds</code> | float | <code>3</code> | {"min": 0, "max": 30, "step": 0.5} | 按住 Shift + 右键打开尸体物品栏所需的秒数。 |
| <code>LootAllHoldSeconds</code> | float | <code>6</code> | {"min": 0, "max": 60, "step": 0.5} | 按住 Ctrl + 右键一次性搜刮尸体所有物品所需的秒数。 |
| <code>BodyExpireDays</code> | float | <code>40</code> | {"min": 0, "max": 120, "step": 1} | 尸体腐烂消失所需的游戏内天数。其内容物会掉在地上，并留下骸骨残骸。设为 0 可禁用。 |
| <code>ClothingDecayFactor</code> | float | <code>0.75</code> | {"min": 0, "max": 1, "step": 0.05} | 尸体穿着的衣物在完全腐烂过程中损失的耐久比例，另外每腐烂 1% 再额外损失 1 点耐久。0.75 = 一件全新衣物在尸体腐烂消失时会降到 25% 耐久。护甲不受影响。设为 0 可禁用。 |
| <code>CorpseLockHours</code> | float | <code>0</code> | {"min": 0, "max": 240, "step": 1} | 在此游戏内小时数内，只有尸体所有者可以搜刮或拖动它。设为 0 可禁用。 |
| <code>CorpseWoundCount</code> | integer | <code>5</code> | {"min": 0, "max": 10, "step": 1} | 检视尸体时显示的最新伤口数量。设为 0 可禁用。 |
| <code>CorpseWoundLogEnabled</code> | boolean | <code>true</code> | — | 玩家死亡时是否将其伤害日志复制到尸体上。 |
| <code>CorpseWoundShowWeapon</code> | boolean | <code>true</code> | — | 是否在尸体伤口日志中显示造成伤口的武器。 |
| <code>WoundDetailTraits</code> | string | <code>pilferer, mender</code> | — | 用逗号分隔特质代码（例如 pilferer、mender）。拥有这些特质的玩家可查看每处伤口的部位、致伤武器和伤害。其他玩家只能查看伤口类型，且无法发现中毒和饥饿。留空则所有玩家都能查看完整详情。 |
| <code>ShowCorpseRace</code> | boolean | <code>true</code> | — | 查看尸体时是否显示其种族。 |
| <code>CorpseFloatAfterHours</code> | float | <code>24</code> | {"min": -1, "max": 240, "step": 1} | 尸体落入水中后，经过多少游戏内小时会因膨胀而浮到水面。设为 0 可立即浮起，设为 -1 则始终下沉。 |
| <code>DragHoldSeconds</code> | float | <code>1.5</code> | {"min": 0, "max": 30, "step": 0.5} | 在尸体上按住右键开始拖动所需的秒数。 |
| <code>DragRange</code> | float | <code>3</code> | {"min": 0.5, "max": 10, "step": 0.5} | 开始拖动尸体的最大距离（方块）。 |
| <code>DragWalkSpeedMultiplier</code> | float | <code>-0.5</code> | {"min": -1, "max": 0, "step": 0.05} | 拖动尸体时的行走速度变化。-1 = 无法移动，0 = 正常速度。 |
| <code>StowHoldSeconds</code> | float | <code>3</code> | {"min": 0, "max": 30, "step": 0.5} | 拖动尸体时，需持续瞄准动物背部槽位或载具空位才能装载尸体。此项设置瞄准所需的秒数。 |
| <code>HarvestingLootMultiplier</code> | float | <code>1</code> | {"min": 0, "max": 5, "step": 0.25} | 倍增采集尸体产出的一切：肉、内脏、筋腱、骨头、脂肪、兽皮、血液和头骨。设为 0 可完全禁用掉落。 |
| <code>HangHoldSeconds</code> | float | <code>3</code> | {"min": 0, "max": 30, "step": 0.5} | 拖动尸体时，持续瞄准剥皮钩直到尸体被挂起所需的秒数。 |
| <code>SkinHoldSeconds</code> | float | <code>4</code> | {"min": 0, "max": 30, "step": 0.5} | 手持刀具按住右键剥取悬挂尸体皮所需的秒数。 |
| <code>QuarterHoldSeconds</code> | float | <code>6</code> | {"min": 0, "max": 30, "step": 0.5} | 手持刀具或砍刀按住右键肢解地上已剥皮尸体所需的秒数。 |
| <code>HarvestHoldSeconds</code> | float | <code>8</code> | {"min": 0, "max": 30, "step": 0.5} | 手持刀具或砍刀按住右键就地采集尸体所需的秒数。不会产出兽皮、头骨或血液。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/dead/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/dead/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

<details><summary>assets/dead/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/dead/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Options</code> | 允许选择的选项。 |
| <code>Configuration[].Settings[].Options[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Options[].Value</code> | 选中后写入的值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/dead list &lt;玩家&gt;</code> | controlserver | 按时间从新到旧列出该玩家的遗体。 | <code>/dead list Ari</code> |
| <code>/dead return &lt;玩家&gt; &lt;序号&gt;</code> | controlserver | 将 list 中指定遗体的内容归还所有者。 | <code>/dead return Ari 1</code> |
| <code>/dead createcorpse &lt;玩家名或UID&gt; [位置]</code> | controlserver | 将该玩家物品移入新遗体，支持离线玩家。 | <code>/dead createcorpse Ari</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
