<!-- generated:start -->
# 已安装 Seraph 配置实值

以下文件来自当前实例。各项发布默认值见[文明配置](/admin/civilization-config)、[生存配置](/admin/survival-config-full)和[文明补丁](/guide/patches)。

## SeraphCivilizationLoreRestrictions.json

检查 Enabled 与 OnlyWhenLoreDisabled，再调整实体、掉落与配方限制。重启后在符合条件的世界核对。

[SeraphCivilizationLoreRestrictions.json](/reference/configs/724d35c5eb79)

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/Enabled</code> | boolean | <code>true</code> | 启用本文件选中的传说内容限制。 |
| <code>/OnlyWhenLoreDisabled</code> | boolean | <code>true</code> | 世界关闭传说内容时才应用本节限制。 |
| <code>/RemoveExistingRestrictedEntities</code> | boolean | <code>true</code> | 实体加载时移除已经存在的受限生物。 |
| <code>/LivingDeadSpawns</code> | boolean | <code>true</code> | 阻止 Primitive Survival 活死人生成。 |
| <code>/GreenWillowispSpawns</code> | boolean | <code>true</code> | 阻止绿色鬼火生成。 |
| <code>/WhiteWillowispSpawns</code> | boolean | <code>true</code> | 阻止白色鬼火生成。 |
| <code>/YellowWillowispSpawns</code> | boolean | <code>true</code> | 阻止黄色鬼火生成。 |
| <code>/LivingDeadTemporalGearDrops</code> | boolean | <code>true</code> | 移除活死人的时空齿轮掉落。 |
| <code>/SkullOfTheDead</code> | boolean | <code>true</code> | 禁用 Primitive Survival 亡者头骨相关实体及物品。 |
| <code>/HandOfTheDead</code> | boolean | <code>true</code> | 禁用 Primitive Survival 亡者之手物品。 |
| <code>/BoneSoilTemporalGearDrops</code> | boolean | <code>true</code> | 移除骨土中的时空齿轮掉落。 |
| <code>/BoneSoilLoreBookDrops</code> | boolean | <code>true</code> | 移除骨土中的传说书籍掉落。 |
| <code>/BoneSoilLoreCylinderDrops</code> | boolean | <code>true</code> | 移除骨土中的传说圆筒掉落。 |
| <code>/TemporalAmuletTeleport</code> | boolean | <code>true</code> | 限制时空齿轮护符的传送功能。 |
| <code>/TemporalWinterSkip</code> | boolean | <code>true</code> | 限制通过时空功能跳过冬季。 |
| <code>/EquusRevival</code> | boolean | <code>true</code> | 限制 Equus 的复活功能。 |
| <code>/ImmersiveTemporalMaps</code> | boolean | <code>true</code> | 限制 Immersive Maps 的时空地图。 |
| <code>/TemporalTemperatureForecaster</code> | boolean | <code>true</code> | 限制时空温度预测仪。 |
| <code>/ScribeClockmakerNotebookRecipe</code> | boolean | <code>true</code> | 移除 Scribe 钟表匠笔记的合成配方。 当前包未安装 Scribe。 |
| <code>/VinconomyCatalogRecipe</code> | boolean | <code>true</code> | 移除 Vinconomy 目录的合成配方。 |
| <code>/CaravanTemporalGearSign</code> | boolean | <code>true</code> | 限制商队时空齿轮标志。 |
| <code>/ExpandedMatterTemporalMaterials</code> | boolean | <code>true</code> | 限制 Expanded Matter 的时空材料。 |
| <code>/ShipwrightLoreFigureheads</code> | boolean | <code>true</code> | 限制 Shipwright 的传说主题船首像。 |
| <code>/HeraldryDrifterPattern</code> | boolean | <code>true</code> | 限制 Heraldry 漂流者图案。 当前包未安装 Heraldry。 |
| <code>/HeraldryEidolonPattern</code> | boolean | <code>true</code> | 限制 Heraldry 幻灵图案。 当前包未安装 Heraldry。 |

## SeraphCivilizationSimulation.json

在管理员界面修改或编辑主文件，执行 /vsscsmod reload config。用 /vsscsmod tribe solo status 核对单人建部落开关。

[SeraphCivilizationSimulation.json](/reference/configs/d2628d9448f0)

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/DisableVintageCanvasArtistClass</code> | boolean | <code>true</code> | 隐藏 Vintage Canvas 画家职业。需重启游戏和服务器。 |
| <code>/ModPolicy/Enabled</code> | boolean | <code>true</code> | 登录时校验客户端上报的模组列表。 |
| <code>/ModPolicy/Mode</code> | string | <code>"Whitelist"</code> | Whitelist 为白名单，Blacklist 为黑名单。 |
| <code>/ModPolicy/IncludeServerMods</code> | boolean | <code>true</code> | 自动将服务器安装的模组加入校验规则。 |
| <code>/ModPolicy/ReportTimeoutSeconds</code> | number | <code>30</code> | 等待客户端提交模组报告的时间，范围 5–300 秒。 |
| <code>/ModPolicy/Mods/0/ModId</code> | string | <code>"hudclockpatch"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/0/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/1/ModId</code> | string | <code>"darkui2"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/1/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/2/ModId</code> | string | <code>"optitime"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/2/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/3/ModId</code> | string | <code>"ghostchunks"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/3/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/4/ModId</code> | string | <code>"vscnlangpack"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/4/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/5/ModId</code> | string | <code>"vscnlangpackupdater"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/5/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/6/ModId</code> | string | <code>"betterchinese"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/6/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/7/ModId</code> | string | <code>"visibleoresandminerals"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/7/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/8/ModId</code> | string | <code>"hudclockpatch"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/8/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/9/ModId</code> | string | <code>"extrainfo"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/9/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/10/ModId</code> | string | <code>"unbindkey"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/10/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/11/ModId</code> | string | <code>"buildwright"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/11/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/12/ModId</code> | string | <code>"vsimgui"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/12/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/13/ModId</code> | string | <code>"imblocker"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/13/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/14/ModId</code> | string | <code>"displayfps"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/14/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/15/ModId</code> | string | <code>"immersivefoliage"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/15/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/16/ModId</code> | string | <code>"gridforbeams"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/16/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/17/ModId</code> | string | <code>"drtagx"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/17/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/18/ModId</code> | string | <code>"vssmaa"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/18/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/19/ModId</code> | string | <code>"betterchinese"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/19/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/20/ModId</code> | string | <code>"sheydermod"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/20/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/ModPolicy/Mods/21/ModId</code> | string | <code>"opineuponpine"</code> | 规则匹配的模组 ID。 |
| <code>/ModPolicy/Mods/21/Version</code> | string | <code>"*"</code> | 规则匹配的版本号，* 表示任意版本。 |
| <code>/Respawn/Enabled</code> | boolean | <code>true</code> | 启用生命数、转世与回归的重生规则。 |
| <code>/Respawn/ProtectionSeconds</code> | number | <code>10</code> | 玩家重生后的保护时长，0 表示无保护。 |
| <code>/Respawn/InitialLives</code> | number | <code>-1</code> | 新玩家的初始生命次数。-1 表示无限。 |
| <code>/Respawn/NewbornMinimumLivingMembers</code> | number | <code>4</code> | 允许接收转生玩家的部落最低存活成员人数。 |
| <code>/Respawn/ReincarnationChance</code> | number | <code>1</code> | 符合条件时转生成功的概率，0–1。 |
| <code>/Respawn/HomecomingMinimumChance</code> | number | <code>0.5</code> | 达到最低部落人数时的回归概率，0–1。 |
| <code>/Respawn/HomecomingChancePerExtraLivingMember</code> | number | <code>0.1</code> | 每超过最低人数一名存活成员增加的概率，0–1。 |
| <code>/Respawn/ReincarnationLives</code> | number | <code>3</code> | 新角色转生后获得的生命次数。 |
| <code>/Respawn/ReincarnationOutsideRange</code> | number | <code>10</code> | 转生出生点离领地边界的额外距离，单位格。 |
| <code>/Sleep/Enabled</code> | boolean | <code>true</code> | 启用睡眠交互限制。 |
| <code>/Clusters/Enabled</code> | boolean | <code>true</code> | 使用聚落分配出生地点。 |
| <code>/Clusters/TotalClusters</code> | number | <code>10</code> | 自动生成的出生聚落数量。已有出生聚落保持原位置。 |
| <code>/Clusters/GlobalRadius</code> | number | <code>2000</code> | 围绕世界出生点搜索出生聚落的最大范围。 |
| <code>/Clusters/ClusterRadius</code> | number | <code>100</code> | 单个出生聚落的分配范围。 |
| <code>/Clusters/MinDistanceBetween</code> | number | <code>500</code> | 新生成出生聚落之间必须保持的最短距离。 |
| <code>/Clusters/MaxPlayersPerCluster</code> | number | <code>15</code> | 按顺序分配时单个出生聚落可容纳的玩家数。 |
| <code>/Clusters/LandValidationRadius</code> | number | <code>150</code> | 选择出生聚落中心时评估周围陆地的范围。 |
| <code>/Clusters/MinLandRatio</code> | number | <code>0.6</code> | 候选出生聚落中心周围所需的陆地比例，0–1。 |
| <code>/Clusters/AvoidOceans</code> | boolean | <code>true</code> | 出生聚落选址时避开海洋区域。 |
| <code>/Clusters/AvoidExtremeClimate</code> | boolean | <code>true</code> | 仅选取温度在指定上下限之间的出生聚落位置。 |
| <code>/Clusters/MinTemperature</code> | number | <code>-5</code> | 新出生聚落选址允许的最低温度。 |
| <code>/Clusters/MaxTemperature</code> | number | <code>35</code> | 新出生聚落选址允许的最高温度。 |
| <code>/Clusters/AssignmentMode</code> | string | <code>"Balanced"</code> | Sequential 顺序填满。Balanced 优先人数较少出生聚落。Random 随机。 |
| <code>/Clusters/ManualClusters</code> | array | <code>[]</code> | JSON 数组，每项包含整数 X、Y、Z。已有出生聚落坐标不因热重载而重新生成。 |
| <code>/Territory/BoundaryDisplayEnabled</code> | boolean | <code>true</code> | 允许客户端显示部落领地边界。 |
| <code>/Territory/ReinforcementPerLivingMember</code> | number | <code>1</code> | 每名存活成员提供的建筑加固强度。 |
| <code>/Territory/ReinforcementMaximum</code> | number | <code>20</code> | 部落建筑加固可达到的最高强度。 |
| <code>/Territory/ReinforcementRecoveryPerMemberPerMinute</code> | number | <code>0.1</code> | 每名存活成员每分钟恢复的加固强度。 |
| <code>/Territory/ReinforcementRecoveryMaximumPerMinute</code> | number | <code>0.2</code> | 所有成员合计每分钟最多恢复的加固强度。 |
| <code>/Territory/ReinforcementRecoveryDelaySeconds</code> | number | <code>600</code> | 建筑最后一次受击后，等待多久开始恢复加固。 |
| <code>/Territory/CenterCooldownMinutes</code> | number | <code>36000</code> | 两次迁移部落中心之间的最短时间。 |
| <code>/Territory/HealthBonus</code> | number | <code>0</code> | 在自家或获授权领地内增加的最大生命值。 |
| <code>/BuildingProtection/Enabled</code> | boolean | <code>true</code> | 启用建筑保护及其耐火、损坏结算。 |
| <code>/BuildingProtection/FireProtectionDamagePerSecond</code> | number | <code>0.2</code> | 建筑燃烧时每秒消耗的部落加固强度。 |
| <code>/BuildingProtection/ArrowContactSeconds</code> | number | <code>12</code> | 燃烧箭接触建筑时产生的累计受热时间。 |
| <code>/BuildingProtection/CoolingPerSecond</code> | number | <code>0.5</code> | 失去热源后每秒减少的热量。 |
| <code>/BuildingProtection/ManualFireDelayMaximumSeconds</code> | number | <code>120</code> | 加固建筑被手动点火时可获得的最大额外延迟。 |
| <code>/BuildingProtection/ManualFireStrengthForMaximum</code> | number | <code>200</code> | 达到手动点火最大延迟所需的加固强度。 |
| <code>/BuildingProtection/GrassIgnitionSeconds</code> | number | <code>2</code> | 草类建筑持续受热到起火所需时间。 |
| <code>/BuildingProtection/GrassFailureSeconds</code> | number | <code>15</code> | 草类建筑燃烧到损坏所需时间。 |
| <code>/BuildingProtection/ClothIgnitionSeconds</code> | number | <code>4</code> | 布类建筑持续受热到起火所需时间。 |
| <code>/BuildingProtection/ClothFailureSeconds</code> | number | <code>25</code> | 布类建筑燃烧到损坏所需时间。 |
| <code>/BuildingProtection/WoodIgnitionSeconds</code> | number | <code>45</code> | 普通木材建筑持续受热到起火所需时间。 |
| <code>/BuildingProtection/WoodFailureSeconds</code> | number | <code>120</code> | 普通木材建筑燃烧到损坏所需时间。 |
| <code>/BuildingProtection/TimberIgnitionSeconds</code> | number | <code>90</code> | 大木梁持续受热到起火所需时间。 |
| <code>/BuildingProtection/TimberFailureSeconds</code> | number | <code>240</code> | 大木梁燃烧到损坏所需时间。 |
| <code>/Tribes/AllowSoloCreation</code> | boolean | <code>true</code> | 允许玩家独自成立部落，已获单人资格的部落保持该资格。 |
| <code>/TribeAuthorization/Enabled</code> | boolean | <code>true</code> | 对建造和部落权益应用部落授权检查。 |
| <code>/TribeAuthorization/ConstructionEnabled</code> | boolean | <code>true</code> | 允许首领向指定玩家授予领地建造权限。 |
| <code>/TribeAuthorization/BenefitsEnabled</code> | boolean | <code>true</code> | 允许首领向指定玩家授予领地增益。 |
| <code>/TribeAuthorization/BlockUnauthorizedReinforcement</code> | boolean | <code>true</code> | 阻止未获授权的玩家加固部落领地内建筑。 |
| <code>/TribeAuthorization/BlockUnauthorizedLocks</code> | boolean | <code>true</code> | 阻止未获授权的玩家给部落领地内建筑上锁。 |
| <code>/TribeAuthorization/ReinforcementExclusionsEnabled</code> | boolean | <code>true</code> | 不对排除列表中的装饰或临时方块应用部落加固。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/0</code> | string | <code>"*:ladder*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/1</code> | string | <code>"*:crudeladder*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/2</code> | string | <code>"*:ropeladder*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/3</code> | string | <code>"*:rope-ladder*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/4</code> | string | <code>"*:scaffold*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/5</code> | string | <code>"*:torch*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/6</code> | string | <code>"*:lantern*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/7</code> | string | <code>"*:paperlantern*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/8</code> | string | <code>"*:candle*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/9</code> | string | <code>"*:oillamp*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/10</code> | string | <code>"*:carpet*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/11</code> | string | <code>"*:rug-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/12</code> | string | <code>"*:snowlayer*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/13</code> | string | <code>"*:loosestones*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/14</code> | string | <code>"*:loosestick*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/15</code> | string | <code>"*:leaflitter*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/16</code> | string | <code>"*:tallgrass*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/17</code> | string | <code>"*:flower-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/18</code> | string | <code>"*:fern-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/19</code> | string | <code>"*:mushroom-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/20</code> | string | <code>"*:crop-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/21</code> | string | <code>"*:sapling-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/22</code> | string | <code>"*:vine-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/23</code> | string | <code>"*:ivy-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/24</code> | string | <code>"*:reeds-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/ReinforcementExcludedBlocks/25</code> | string | <code>"*:cattail-*"</code> | JSON 字符串数组，填写 domain:code，支持 * 通配符。 |
| <code>/TribeAuthorization/OutsiderPlacementCooldownEnabled</code> | boolean | <code>false</code> | 限制未获授权玩家连续放置方块的频率。 |
| <code>/TribeAuthorization/OutsiderPlacementCooldownSeconds</code> | number | <code>2</code> | 未获授权玩家两次放置建筑之间的最短间隔。 |
| <code>/TribeAuthorization/OutsiderBlockQuotaEnabled</code> | boolean | <code>false</code> | 限制每名未获授权访客在同一领地放置的建筑总量。 |
| <code>/TribeAuthorization/OutsiderBlockQuota</code> | number | <code>64</code> | 每名未获授权访客可在同一领地保留的建筑上限。 |
| <code>/TribeAuthorization/ProtectCriticalAreas</code> | boolean | <code>false</code> | 禁止未获授权的玩家在部落中心附近放置建筑。 |
| <code>/TribeAuthorization/CriticalAreaRadius</code> | number | <code>5</code> | 部落中心附近禁止访客建造的半径。 |
| <code>/Roster/HeaderSvg</code> | string | <code>已隐藏地址或路径</code> | 玩家名册页面顶部显示的 SVG 横幅图像。 |

## vsscpmod-privacy.json

编辑 HideTime、HideCoordinates 等开关后由管理员在游戏中执行 /vsscpmod info reload，再用 info status 核对。

[vsscpmod-privacy.json](/reference/configs/316dfa50d60d)

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/InformationRestrictionsEnabled</code> | boolean | <code>true</code> | 总开关，启用服务端对玩家可读取信息的限制。 |
| <code>/HideTime</code> | boolean | <code>true</code> | 隐藏游戏时间。 |
| <code>/HideCoordinates</code> | boolean | <code>true</code> | 隐藏坐标显示。 |
| <code>/HideDebugInfo</code> | boolean | <code>true</code> | 隐藏受限的调试信息。 |
| <code>/BlockInformationCommands</code> | boolean | <code>true</code> | 阻止可能泄露受限信息的查询指令。 |
| <code>/HideImmersiveMapsCoordinateUi</code> | boolean | <code>true</code> | 隐藏沉浸地图显示坐标的界面。 |
| <code>/RedactCoordinateNotifications</code> | boolean | <code>true</code> | 在通知里遮盖可能泄露位置的坐标。 |

## vsslssmod.Server.json

停止服务端，保留 Format 与 ConfigVersion，编辑所需分组后重启。先 /vsslssmod check 查看自身，再由管理员 /vsslssmod probe 检查快照。

[vsslssmod.Server.json](/reference/configs/9ed44761146e)

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/EnableDrowsyMovement</code> | boolean | <code>true</code> | 控制角色因困倦合眼时是否出现一次视角偏转。 |
| <code>/EnableClinicalEffects</code> | boolean | <code>true</code> | 控制生存模式下症状、护理和临床伤害等效果是否作用于角色。 |
| <code>/EnableSymptomVisuals</code> | boolean | <code>true</code> | 开启后，在生存模式且临床效果启用时向客户端发送症状视觉反馈。 |
| <code>/WoundInfectionHazardPerSecond</code> | number | <code>5e-05</code> | 伤口感染危险率／秒 |
| <code>/RespiratoryTransmissionUnitsPerSecond</code> | number | <code>0.005</code> | 呼吸道传播单位／秒 |
| <code>/RespiratoryProtectionByCode</code> | object | <code>{}</code> | 物品呼吸防护比例表 |
| <code>/RespiratorySourcesByBlockCode</code> | object | <code>{}</code> | 方块呼吸道病原来源表 |
| <code>/BathWaterCoolingHalfLifeSeconds</code> | number | <code>5400</code> | 浴水降温半衰期（秒） |
| <code>/BathWaterThermalKillPerDegreeSecond</code> | number | <code>2e-05</code> | 浴水热灭活系数／度秒 |
| <code>/DiseaseExposure/IndirectHazardPerGameHour</code> | number | <code>0.1</code> | 间接暴露危险率／游戏小时 |
| <code>/DiseaseExposure/VectorLandingHazardPerGameHour</code> | number | <code>0.05</code> | 虫媒附着危险率／游戏小时 |
| <code>/DiseaseExposure/VectorMaturationGameHours</code> | number | <code>2</code> | 虫媒成熟时间（游戏小时） |
| <code>/DiseaseExposure/VectorInfectiousChance</code> | number | <code>0.1</code> | 虫媒带病概率参数 |
| <code>/DiseaseExposure/VectorBiteHazard</code> | number | <code>0.2</code> | 虫媒叮咬危险参数 |
| <code>/DiseaseExposure/BiteHazard</code> | number | <code>0.8</code> | 咬伤危险参数 |
| <code>/DiseaseExposure/SepsisHpPerTenGameMinutes</code> | number | <code>5</code> | 败血症每 10 游戏分钟伤害 |
| <code>/DiseaseExposure/SepsisOnsetHours</code> | number | <code>2</code> | 败血症危险条件持续时间（小时） |
| <code>/DiseaseExposure/SepsisRecoveryHours</code> | number | <code>2</code> | 败血症恢复条件持续时间（小时） |
| <code>/SurfaceWater/PondTurbidity</code> | number | <code>0.4</code> | 池塘水的基础浑浊度 |
| <code>/SurfaceWater/LakeTurbidity</code> | number | <code>0.15</code> | 湖水的基础浑浊度 |
| <code>/SurfaceWater/RiverTurbidity</code> | number | <code>0.1</code> | 河水的基础浑浊度 |
| <code>/SurfaceWater/PondShigellaPerL</code> | number | <code>50</code> | 池塘天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |
| <code>/SurfaceWater/LakeShigellaPerL</code> | number | <code>35</code> | 湖泊天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |
| <code>/SurfaceWater/RiverShigellaPerL</code> | number | <code>20</code> | 河流天然水基础微生物负荷的历史字段，保留并校验。具体病原来自实际污染源。 |
| <code>/SurfaceWater/Valid</code> | boolean | <code>true</code> | 水质参数是否通过校验，由模组计算 |
| <code>/Sanitation/DirtyGroundPerGameHour</code> | number | <code>0.01</code> | 脏污地面引起的脏污增量／游戏小时 |
| <code>/Sanitation/PollutionPerPointPerGameHour</code> | number | <code>0.001</code> | 每污染点的脏污增量／游戏小时 |
| <code>/Sanitation/DirtyWaterRisePerGameHour</code> | number | <code>0.02</code> | 脏水造成的脏污增量／游戏小时 |
| <code>/Sanitation/CleanWaterFallPerGameHour</code> | number | <code>0.5</code> | 洁净水清洁速率／游戏小时 |
| <code>/Sanitation/RainWashPerGameHour</code> | number | <code>0.1</code> | 雨水清洗速率／游戏小时 |
| <code>/Sanitation/CleanGameHours</code> | number | <code>24</code> | 清洁状态时长（游戏小时） |
| <code>/Sanitation/BathedGameHours</code> | number | <code>72</code> | 洗浴状态时长（游戏小时） |
| <code>/ThermalAdaptation/TrainingHours</code> | number | <code>168</code> | 冷热适应训练时间（小时） |
| <code>/ThermalAdaptation/DecayHalfLifeHours</code> | number | <code>72</code> | 适应衰减半衰期（小时） |
| <code>/Pain/AcuteHalfLifeHours</code> | number | <code>2</code> | 急性疼痛半衰期（小时） |
| <code>/Pain/SlowAcuteHalfLifeHours</code> | number | <code>6</code> | 慢速急性疼痛半衰期（小时） |
| <code>/Circulation/RegenerationMlPerGameHour</code> | number | <code>180</code> | 基础造血速率（毫升／游戏小时） |
| <code>/Circulation/FiltrationMlPerGameHour</code> | number | <code>72</code> | 基础过滤速率（毫升／游戏小时） |
| <code>/Circulation/LactateClearanceGPerGameHour</code> | number | <code>400</code> | 按游戏日历单独推进休息时的乳酸清除量（克／游戏小时）。角色的站立、步行与坐姿恢复使用下列现实秒半衰期。 |
| <code>/Circulation/LactateStandingHalfLifeSeconds</code> | number | <code>180</code> | 站立乳酸半衰期（现实秒） |
| <code>/Circulation/LactateWalkingHalfLifeSeconds</code> | number | <code>300</code> | 步行乳酸半衰期（现实秒） |
| <code>/Circulation/LactateSeatedHalfLifeSeconds</code> | number | <code>150</code> | 坐姿乳酸半衰期（现实秒） |
| <code>/Circulation/RenalToxicityThreshold</code> | number | <code>0.5</code> | 肾脏反应毒性阈值 |
| <code>/Circulation/RenalBasalMultiplier</code> | number | <code>1.55</code> | 肾脏反应基础倍率 |
| <code>/Circulation/RenalClearanceMultiplier</code> | number | <code>2</code> | 肾脏反应清除倍率 |
| <code>/Circulation/RenalElectrolytesMgPerExtraMl</code> | number | <code>50</code> | 兼容旧版的电解质扣除系数。当前版本的额外肾脏过滤不消耗电解质。 |
| <code>/Exertion/BurstSeconds</code> | number | <code>3</code> | 疾跑爆发时长（现实秒） |
| <code>/Exertion/BurstTransitionSeconds</code> | number | <code>1</code> | 疾跑转为快跑的过渡时间（现实秒） |
| <code>/Exertion/BurstRearmSeconds</code> | number | <code>2</code> | 疾跑爆发再次就绪的间隔（现实秒） |
| <code>/Exertion/RunningSpeedGain</code> | number | <code>0.8</code> | 快跑速度增益参数 |
| <code>/Exertion/RunningStaminaPerSecond</code> | number | <code>0.009</code> | 快跑每现实秒耐力消耗 |
| <code>/Exertion/JoggingSpeedGain</code> | number | <code>0.25</code> | 慢跑速度增益参数 |
| <code>/Exertion/RunningSlowdownStamina</code> | number | <code>0.2</code> | 快跑降速的耐力阈值 |
| <code>/Exertion/RestDelaySeconds</code> | number | <code>2</code> | 停止强动作后的体力恢复等待时间（现实秒） |
| <code>/Exertion/SeatedRecoverySeconds</code> | number | <code>25</code> | 坐姿恢复时间（现实秒） |
| <code>/Exertion/StandingRecoverySeconds</code> | number | <code>50</code> | 站立恢复时间（现实秒） |
| <code>/Exertion/WalkingRecoverySeconds</code> | number | <code>100</code> | 步行恢复时间（现实秒） |
| <code>/Exertion/UnlockStamina</code> | number | <code>0.2</code> | 解除体力锁定的耐力阈值 |
| <code>/Exertion/ExhaustedJumpCooldownSeconds</code> | number | <code>3</code> | 力竭跳跃冷却（现实秒） |
| <code>/Exertion/UnlockLactateRatio</code> | number | <code>0.6</code> | 解除锁定的乳酸比例阈值 |
| <code>/DigestionGPerGameHour</code> | number | <code>1000</code> | 消化吞吐量（克／游戏小时） |
| <code>/Digestion/WaterHalfLifeHours</code> | number | <code>0.5</code> | 胃水排空半衰期（小时） |
| <code>/Digestion/CarbohydrateHalfLifeHours</code> | number | <code>1.5</code> | 碳水排空半衰期（小时） |
| <code>/Digestion/ProteinHalfLifeHours</code> | number | <code>2</code> | 蛋白质排空半衰期（小时） |
| <code>/Digestion/FatHalfLifeHours</code> | number | <code>3</code> | 脂肪排空半衰期（小时） |
| <code>/Digestion/ResidueHalfLifeHours</code> | number | <code>3</code> | 残渣排空半衰期（小时） |
| <code>/Digestion/WaterMlPerHour</code> | number | <code>1000</code> | 水吸收速率上限（毫升／小时） |
| <code>/BasalWaterLossGPerGameHour</code> | number | <code>75</code> | 基础失水量（克／游戏小时） |
| <code>/EntericWaterLossLPerHour</code> | number | <code>0.5</code> | 肠道疾病失水参数（升／小时） |
| <code>/ClinicalDamageMultiplier</code> | number | <code>1</code> | 临床伤害倍率 |
| <code>/EnableInjuryActionEffects</code> | boolean | <code>true</code> | 伤势行动效果开关 |
| <code>/Format</code> | string | <code>"seraph.release.config"</code> | 配置格式标识 |
| <code>/ConfigVersion</code> | number | <code>1</code> | 配置格式版本 |
| <code>/SleepPressureRiseGameHours</code> | null | <code>null</code> | 睡压上升时间（显式游戏小时，非空时覆盖秒值） |
| <code>/SleepPressureRecoveryGameHours</code> | null | <code>null</code> | 睡压恢复时间（显式游戏小时，非空时覆盖秒值） |
| <code>/FatigueRiseGameHours</code> | null | <code>null</code> | 疲劳上升时间（显式游戏小时，非空时覆盖秒值） |
| <code>/FatigueSleepRecoveryGameHours</code> | null | <code>null</code> | 睡眠恢复疲劳时间（显式游戏小时，非空时覆盖秒值） |
| <code>/FatigueSeatedRecoveryGameHours</code> | null | <code>null</code> | 坐姿恢复疲劳时间（显式游戏小时，非空时覆盖秒值） |
| <code>/Mode</code> | string | <code>"survival"</code> | 运行模式 |
| <code>/PhysiologySpeed</code> | number | <code>1</code> | 调节生理模拟时间的推进速度，1 为常速。 |
| <code>/FatigueRiseSeconds</code> | number | <code>172800</code> | 疲劳上升时间（规范化游戏秒） |
| <code>/FatigueSleepRecoverySeconds</code> | number | <code>28800</code> | 睡眠恢复疲劳时间（规范化游戏秒） |
| <code>/FatigueSeatedRecoverySeconds</code> | number | <code>74805.1948051948</code> | 坐姿恢复疲劳时间（规范化游戏秒） |
| <code>/SleepPressureRiseSeconds</code> | number | <code>90000</code> | 睡压上升时间（规范化游戏秒） |
| <code>/SleepPressureRecoverySeconds</code> | number | <code>28800</code> | 睡压恢复时间（规范化游戏秒） |
| <code>/BedSleepPressureRecoveryMultiplier</code> | number | <code>2</code> | 床上睡眠的睡压恢复倍率 |
| <code>/TelemetryEnabled</code> | boolean | <code>false</code> | 开启后定期记录生理诊断采样。 |
| <code>/CheckpointSeconds</code> | number | <code>30</code> | 自动保存玩家生理状态的间隔（现实秒）。 |
| <code>/EnableMovementEffects</code> | boolean | <code>true</code> | 移动效果开关 |
| <code>/EnableWoundTracking</code> | boolean | <code>true</code> | 伤口追踪开关 |
| <code>/EnableGroundWaterDrinking</code> | boolean | <code>true</code> | 控制玩家能否对世界中的水源直接饮水。 |
| <code>/EnableMedicalActions</code> | boolean | <code>true</code> | 控制能否对角色执行止血和其他护理，需同时开启临床效果。 |
| <code>/EnableEstimatedFoodEnergy</code> | boolean | <code>false</code> | 食物能量估算开关 |
| <code>/EstimatedKJPerSaturation</code> | number | <code>8</code> | 每饱食度的估算能量（千焦） |
| <code>/DrinkServingL</code> | number | <code>0.25</code> | 单次饮水份量（升） |
| <code>/DrinkCooldownRealSeconds</code> | number | <code>3</code> | 同一角色两次饮水之间的最短间隔（现实秒）。 |
| <code>/EnableDefecation</code> | boolean | <code>true</code> | 排泄开关 |
| <code>/BowelUnitsPerSaturation</code> | number | <code>0.2</code> | 饱食度到排泄游戏单位的换算 |
| <code>/FreshWaterHazardPerL</code> | number | <code>0.02</code> | 淡水每升危险参数 |
| <code>/RainWaterHazardPerL</code> | number | <code>0.005</code> | 雨水每升危险参数 |
| <code>/FecalWaterHazardPerL</code> | number | <code>0.5</code> | 粪便污染水每升危险参数 |
| <code>/WaterPollutionHazardPerLByBlockCode</code> | object | <code>{}</code> | 方块水污染来源映射 |
| <code>/AnimalWastePathogens/ecoli</code> | number | <code>0.6</code> | 动物排泄物病原组成，此条指定 ecoli 的相对负荷。 |
| <code>/AnimalWastePathogens/salmonella</code> | number | <code>0.4</code> | 动物排泄物病原组成，此条指定 salmonella 的相对负荷。 |
| <code>/CarrionPathogens/salmonella</code> | number | <code>0.7</code> | 腐肉病原组成，此条指定 salmonella 的相对负荷。 |
| <code>/CarrionPathogens/wound-staph</code> | number | <code>0.3</code> | 腐肉病原组成，此条指定 wound-staph 的相对负荷。 |
| <code>/DefaultRelativeHumidity</code> | number | <code>0.5</code> | 默认相对湿度 |
| <code>/DefaultClothingClo</code> | number | <code>0.6</code> | 默认服装保温值（clo） |
| <code>/WindGameUnitToMps</code> | number | <code>1</code> | 风速游戏单位到米／秒换算 |
| <code>/HeatCacheToRadiantC</code> | number | <code>4</code> | 附近热源到辐射温度换算 |
| <code>/RoomHeatMaxBonusC</code> | number | <code>18</code> | 室内增温上限（摄氏度） |
| <code>/RoomHeatCelsiusPerStrength</code> | number | <code>1.8</code> | 每热源强度的室内增温（摄氏度） |
| <code>/RoomHeatHalfLifeHours</code> | number | <code>4</code> | 室内热量半衰期（小时） |
| <code>/RainGameUnitToFilmKgPerSecond</code> | number | <code>0.0001</code> | 雨量到表面水膜质量速率换算 |
| <code>/ClothingCloByCode</code> | object | <code>{}</code> | 物品保温值表（clo） |
| <code>/CsvMaximumMiB</code> | number | <code>16</code> | 遥测文件容量上限（MiB） |
<!-- generated:end -->
