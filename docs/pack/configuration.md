# 整合包配置文件操作

先在[配置教程总表](/admin/modconfig-inventory)选择模组，再点击文件名。[实例字段表](/admin/config-tables)逐项列出该文件的作用、类型和本实例当前值。核对模组版本后，按对应使用端修改。

| 在哪里改 | 何时用 | 怎样验证 |
| --- | --- | --- |
| 服务器数据目录的 `ModConfig/` | 改配方、数值、权限或服务端模拟。单人游戏使用该存档实例的数据目录。 | 按模组教程重载或重启后，用普通玩家验证玩法。 |
| 客户端数据目录的 `ModConfig/` 或模组设置窗口 | 改 HUD、按钮、声音、语言或输入。 | 保存后重新打开面板。要求重启的选项需重启客户端。 |
| 建立世界时的自定义选项 | 生成新地形或写入世界级玩法设置。模组页列出声明的类型、范围和建世限制。 | 使用相同种子建立对照世界，前往新生成的区域。 |
| 模组包的 `assets/<资源域>/config/` | 修改模组自带的资源定义。模组页按文件解释其用途。 | 制作覆盖相同资源的补丁，重启后查手册、配方或对应实体。 |
| 标有“本实例未生成”的文件 | 模组支持读取该文件，部分有界面，部分允许手动提供覆盖。 | 按该文件教程使用实际字段和结构。食物覆盖需从完整模板开始。 |

## 从修改到验证

1. 找到启动器所选实例的数据目录，备份准备修改的文件。涉及世界生成、玩家重置或改动存档规则时也备份世界。
2. 在字段表中查看**作用**和**当前值**。例如布尔值写 `true` 或 `false`，数字不加引号，数组保留方括号、引号与逗号。路径如 `/Territory/HealthBonus` 对应 `Territory` 对象里的 `HealthBonus`。
3. 按下表使修改生效。缺少热重载入口时，先关闭读取它的游戏或服务器进程，编辑保存后再启动，避免退出时回写旧值。
4. 用同一玩家、物品或地点比较修改前后的表现。如果加载日志报错，按日志中的字段名还原最近的修改。端口、设备名、玩家 UID 和令牌使用各自实例的实际值。

| 目的 | 在现有文件中改哪一项 | 如何生效和验证 |
| --- | --- | --- |
| 允许单人创建部落 | `SeraphCivilizationSimulation.json` 中将 `Tribes.AllowSoloCreation` 设为 `true` | 管理员执行 `/vsscsmod reload config`，再用 `/vsscsmod tribe solo status` 查询。 |
| 调整附近科技补记 | `vssttmod.json` 的 `BlocksPerPlayerPerTick`，范围 0～512 | 重启后走近领地内已有设施，按 N 查看记录。设为 0 只停用走近补记。 |
| 修改领地任务 | 有 `controlserver` 权限的管理员按 N 进入[任务书编辑器](/guide/technology#编辑与发布)，编辑 `vssttmod/questbook.json` 对应的任务 | 点「保存并发布」，让在线成员查看更新后的章节。手动替换文件后需重启。 |
| 设置纸图导航 | 本机输入 `.imma` 开启导航。服务端在 [immersivemapsapi-server.json](/reference/configs/2f72e7544f85) 中用 `AllowNavigation` 和 `NavigationRange` 控制开关和范围 | 服务端修改后重启。手持已绘制的地图，靠近固定航点，查看屏幕顶部的导航条。当前范围为 200 格。 |
| 关闭烤炉旁的配方提示 | 在本机 [cookui.json](/reference/configs/ca2e103c06b6) 中将 `ShowOvenPanel` 设为 `false`，保留 `AutoOpen` 为 `true` | 重启客户端，分别打开烤炉和有锅的火塘，确认烹饪助手仍会在锅旁展开。 |
| 改变游戏时间的可见性 | `vsscpmod-privacy.json` 的 `HideTime` 控制时间显示 | 管理员在游戏内执行 `/vsscpmod info reload`，用普通玩家窗口检查。 |
| 允许背箱 | `CarryOnConfig.json` 的 `CarryablesOnBack.Chest` 控制箱子可否背负 | 执行 `/carryon-reload`，用空箱试举、试背。 |
| 修改离线保鲜 | `offlinenospoil.json` 的 `PlayerInventorySpoilMultiplier` 与 `ContainerSpoilMultiplier` | 执行 `/offlinenospoil reload`，比较背包与受保护容器内相同食物的腐败进度。 |
| 调整饮水份量 | `vsslssmod.Server.json` 中 `DrinkServingL` 的单位为升，允许 0.01～1 | 重启服务端，对水源按住 Shift＋右键，从角色面板检查本次饮水。 |
| 改变性能面板的位置 | 本机输入 `.komet`，或调整 `komet-hud.json` 的 `Corner` | 在本机设置中保存，显示面板查看位置。 |

实例值、发布默认值和世界存档各有来源。生存模拟可对照[发布默认值](/admin/survival-config-full)与[实例校验表](/admin/seraph-config-semantics)。文明聚落布局和已分配玩家独立保存在世界中，重读主配置后沿用既有分配。
