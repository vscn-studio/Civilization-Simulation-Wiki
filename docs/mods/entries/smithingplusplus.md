<!-- generated:start -->
# 锻造改进

| 项目 | 内容 |
| --- | --- |
| 模组名称 | SmithingPlus |
| 模组 ID | <code>smithingplusplus</code> |
| 模组版本 | 1.10.7 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

在铁砧上检查可修复的金属工具和剩余耐久，按手册完成修理。服务器可以调整可回收金属碎片和修理后的耐久损失。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SmithingPlus.json](/reference/configs/b114078850cb) | 服务端 | 调整 RecoverBitsOnSplit 或 DurabilityPenaltyPerRepair。在铁砧上分别测试分割和修理的产物。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>SmithWithBits</code> | boolean | <code>true</code> | — | 允许使用金属碎块锻造 |
| <code>RecoverBitsOnSplit</code> | boolean | <code>true</code> | — | 分裂时恢复碎片 |
| <code>HelveHammerBitsRecovery</code> | boolean | <code>true</code> | — | 启用柄锤金属碎块回收 |
| <code>VoxelsPerBit</code> | float | <code>2.1</code> | {"min": 2, "max": 3} | 每个金属碎块对应的体素数量（用于平衡） |
| <code>BitsTopUp</code> | boolean | <code>true</code> | — | 允许用金属碎块补充加工件 |
| <code>EnableToolRecovery</code> | boolean | <code>true</code> | — | 工具损坏时掉落可修复的工具头 |
| <code>DurabilityPenaltyPerRepair</code> | float | <code>0.05</code> | {"min": 0, "max": 1} | 每次修复累积的最大耐久度惩罚 |
| <code>ToolRepairForgettableAttributes</code> | string | <code>quality,maxRepair,buffs</code> | — | 不会转移到修复后工具上的属性，以逗号分隔<br>（例如 enchantments、xskills:smithingquality） |
| <code>RepairableToolDurabilityMultiplier</code> | float | <code>1</code> | {"min": 0, "max": 1} | 所有可修复工具的全局耐久度倍率<br>（例如 0.9 表示耐久度降低 10%） |
| <code>BrokenToolVoxelPercent</code> | float | <code>0.8</code> | {"min": 0, "max": 1} | 工具损坏时损失的体素百分比 |
| <code>RepairableToolSelector</code> | string | <code>@.*(pickaxe&#124;shovel&#124;saw&#124;axe&#124;hoe&#124;knife&#124;hammer&#124;chisel&#124;shears&#124;sword&#124;spear&#124;bow&#124;shield&#124;sickle&#124;scythe&#124;tongs&#124;wrench&#124;solderingiron&#124;cleaver&#124;prospectingpick&#124;crossbow&#124;pistol&#124;rifle&#124;shotgun&#124;blade&#124;halberd&#124;poleaxe&#124;quarterstaff&#124;pike).*</code> | — | 用于匹配可修复工具的正则表达式 |
| <code>ToolHeadSelector</code> | string | <code>@(.*)(head&#124;blade&#124;boss&#124;barrel&#124;stirrup&#124;part)(.*)</code> | — | 用正则表达式指定工具损坏后<br>可以回收哪些工具头。 |
| <code>IngotSelector</code> | string | <code>@(.*):ingot-(.*)</code> | — | 用于匹配可锻造金属锭、确定修复材料的正则表达式。<br>仅采用自定义命名规则的金属模组需要设置。不匹配时，本模组不会影响该工具。 |
| <code>WorkItemSelector</code> | string | <code>@(.*):workitem-(.*)</code> | — | 用于匹配可锻造加工件、确定修复材料的正则表达式。<br>仅采用自定义命名规则的金属模组需要设置。不匹配时，本模组不会影响该工具。 |
| <code>DontRepairBrokenToolHeads</code> | boolean | <code>false</code> | — | 使损坏的工具头无法在铁砧上修复 |
| <code>CanRepairForlornHopeEstoc</code> | boolean | <code>true</code> | — | 允许修复绝境者刺剑 |
| <code>ShowRepairedCount</code> | boolean | <code>true</code> | — | 在提示中显示工具已修复次数 |
| <code>ShowBrokenCount</code> | boolean | <code>true</code> | — | 在提示中显示工具头已损坏次数 |
| <code>ShowRepairSmithName</code> | boolean | <code>false</code> | — | 在修复后的物品提示中显示铁匠姓名 |
| <code>HelveHammerSmithingQualityModifier</code> | float | <code>1</code> | {"min": 0.1, "max": 2} | 柄锤的锻造品质修正值 |
| <code>ArrowsDropBits</code> | boolean | <code>true</code> | — | 损坏的箭掉落一个金属碎块 |
| <code>ArrowSelector</code> | string | <code>@(.*)arrow-(.*)</code> | — | 用于匹配可回收碎块的箭的正则表达式 |
| <code>MetalCastingTweaks</code> | boolean | <code>true</code> | — | 启用金属铸造调整 |
| <code>CastToolDurabilityPenalty</code> | float | <code>0.1</code> | {"min": 0, "max": 1} | 铸造工具的耐久度惩罚 |
| <code>DynamicMoldUnits</code> | boolean | <code>false</code> | — | 模铸所需金属单位数按消耗最少的锻造配方调整 |
| <code>HammerTweaks</code> | boolean | <code>true</code> | — | 启用锤子工具模式调整 |
| <code>RotationRequiresTongs</code> | boolean | <code>false</code> | — | 旋转加工件时要求副手持钳 |
| <code>ServerOverridesClientSettings</code> | boolean | <code>false</code> | — | 客户端调整也使用服务器数值，替代玩家自己的设置 |
| <code>AnvilShowRecipeVoxels</code> | boolean | <code>true</code> | — | 在铁砧方块信息中显示配方体素数量 |
| <code>AnvilRecipeSelectionColumns</code> | int | <code>8</code> | — | 锻造配方选择窗口中物品排列的列数 |
| <code>RememberHammerToolMode</code> | boolean | <code>true</code> | — | 记住上次使用的锤子工具模式 |
| <code>ShowWorkableTemperature</code> | boolean | <code>true</code> | — | 在物品提示和方块信息中突出显示可加工温度 |
| <code>HandbookExtraInfo</code> | boolean | <code>true</code> | — | 在手册中显示锻造和金属模铸的额外信息 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/smithingplus/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/smithingplus/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

<details><summary>assets/smithingplus/config/traits.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/smithingplus/config/traits.json</code> | 按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].attributes</code> | 按属性代码给角色施加特质修正。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].type</code> | 选择物品、方块或数据类型。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/smithingplus crucible</code> | root | 给予装有熔铜的热坩埚。根别名 /sp，子命令别名 cr。 | <code>/smithingplus crucible</code><br>别名 <code>/sp cr</code> |
| <code>/smithingplus getSmithingQuality [玩家]</code> | root | 读取锻造质量属性。 | <code>/smithingplus getSmithingQuality</code><br>别名 <code>/sp getSmithingQuality</code> |
| <code>/smithingplus completeHeldWorkItem [玩家]</code> | root | 完成手持工件，别名 cmp。 | <code>/smithingplus completeHeldWorkItem</code><br>别名 <code>/sp cmp</code> |
| <code>/smithingplus setBoolAttribute &lt;键&gt; &lt;值&gt; [玩家]</code> | root | 设置手持物布尔属性，别名 setb。 | <code>/smithingplus setBoolAttribute exampleFlag true</code><br>别名 <code>/sp setb exampleFlag true</code> |
| <code>/smithingplus getMetalMaterial [玩家]</code> | root | 查看手持物的金属材质。 | <code>/smithingplus getMetalMaterial</code><br>别名 <code>/sp getMetalMaterial</code> |
| <code>/smithingplus resetMetalMaterialCache</code> | root | 刷新材质缓存与网格配方索引。 | <code>/smithingplus resetMetalMaterialCache</code><br>别名 <code>/sp resetMetalMaterialCache</code> |
| <code>/smithingplus setDurability &lt;耐久&gt; [玩家]</code> | root | 设定手持物剩余耐久，别名 dur。 | <code>/smithingplus setDurability 50</code><br>别名 <code>/sp dur 50</code> |
| <code>/smithingplus breakHeld [玩家]</code> | root | 耗尽手持物耐久，别名 brk。 | <code>/smithingplus breakHeld</code><br>别名 <code>/sp brk</code> |

[配方与游戏内手册](/reference/recipes/smithingplusplus)

[返回模组清单](/mods/)
<!-- generated:end -->
