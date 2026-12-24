<!-- generated:start -->
# 倒地系统

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Downed |
| 模组 ID | <code>downed</code> |
| 模组版本 | 2.10.1 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

倒地时观察剩余时间和可用操作，请队友靠近并执行救助。需要管理员恢复时提供角色名，方便定位正确的玩家。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [downed.json](/reference/configs/03ccc3df745c) | 服务端 | DurationSeconds 控制倒地时长，AllowSelfRevive 控制自救。用测试角色配合 /downed make 与 /downed revive 验证。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>DurationSeconds</code> | float | <code>500</code> | {"min": 0, "max": 3600, "step": 5} | 玩家在因伤势不治前可以保持倒地的秒数。 |
| <code>DownedCooldownIngameHours</code> | float | <code>0</code> | {"min": 0, "max": 240, "step": 0.5} | 如果玩家在上次倒地后的这些游戏小时内再次倒地，则会立即死亡。0 = 无冷却。 |
| <code>DownedFloorHealth</code> | float | <code>0.1</code> | {"min": 0, "max": 1, "step": 0.05} | 玩家倒地时剩余的生命值比例（0-1）。 |
| <code>CrawlWalkSpeedMultiplier</code> | float | <code>-0.85</code> | {"min": -1, "max": 1, "step": 0.05} | 爬行时的步行速度变化。负值会使玩家减速。 |
| <code>HideMap</code> | boolean | <code>true</code> | — | 倒地时隐藏世界地图和坐标。 |
| <code>MonstersIgnoreDowned</code> | boolean | <code>true</code> | — | 敌对生物在玩家倒地时停止将其作为目标。 |
| <code>AllowSelfRevive</code> | boolean | <code>false</code> | — | 倒地的玩家可以通过对自己使用治疗物品来复活自己。 |
| <code>GiveUpHoldSeconds</code> | float | <code>5</code> | {"min": 0, "max": 30, "step": 0.5} | 必须按住放弃快捷键的秒数才能放弃。 |
| <code>GiveUpText</code> | string | <code>To give up, hold &lt;hotkey&gt;giveup&lt;/hotkey&gt;</code> | — | 显示在倒地倒计时下方的文字。支持 VTML 格式。默认使用快捷键标签，显示当前绑定的放弃求生按键。 |
| <code>PassedOutEnabled</code> | boolean | <code>false</code> | — | 流血不再立即杀死你。取而代之的是你会昏过去一段时间。 |
| <code>PassedOutChoiceSeconds</code> | float | <code>60</code> | {"min": 5, "max": 300, "step": 5} | 玩家必须说明自己是如何倒下的秒数。超时视为被世界杀死。 |
| <code>PassedOutDecisionTimeoutSeconds</code> | float | <code>15</code> | {"min": 1, "max": 120, "step": 1} | 等待另一个模组决定玩家是否死亡的秒数。 |
| <code>PassedOutFallbackDie</code> | boolean | <code>false</code> | — | 当没有模组挂接到死亡事件并及时回复时杀死玩家。关闭表示他们存活并昏过去。 |
| <code>PassedOutPvpDie</code> | boolean | <code>false</code> | — | 当另一名玩家击倒他们且没有模组挂接到死亡事件时杀死玩家。关闭表示他们昏过去。 |
| <code>PassedOutRecoverySeconds</code> | float | <code>300</code> | {"min": 0, "max": 3600, "step": 10} | 玩家自行苏醒前保持昏厥的秒数。 |
| <code>PassedOutInvulnerabilitySeconds</code> | float | <code>5</code> | {"min": 0, "max": 300, "step": 1} | 玩家从昏迷中苏醒后免受伤害的秒数（0 表示不提供保护）。 |
| <code>PassedOutMoveToShore</code> | boolean | <code>true</code> | — | 在水中或熔岩中昏迷的玩家会被移至最近的干燥地点（最远 256 格）。 |
| <code>PassedOutHealth</code> | float | <code>0.5</code> | {"min": 0, "max": 1, "step": 0.05} | 玩家在昏厥期间恢复到的最大生命值比例（0-1）。 |
| <code>PassedOutHealIntervalSeconds</code> | float | <code>5</code> | {"min": 0.5, "max": 60, "step": 0.5} | 昏厥期间每次生命值跳动的间隔秒数。 |
| <code>PassedOutMuteAudio</code> | boolean | <code>true</code> | — | 对昏厥玩家静音游戏声音和附近语音聊天，并阻止其他人听到他们。 |
| <code>PassedOutMuteChat</code> | boolean | <code>true</code> | — | 昏厥的玩家无法发送或阅读聊天。 |
| <code>PassedOutText</code> | string | <code>Everything goes dark. You should wake up in about {0}.</code> | — | 昏厥屏幕上显示的文本。支持 VTML 格式。&#123;&#123;0}} 会替换为剩余时间。 |
| <code>ExecuteHoldSeconds</code> | float | <code>5</code> | {"min": 0, "max": 30, "step": 0.5} | 必须按住处决交互的秒数才能处决倒地的玩家。 |
| <code>ExecuteRange</code> | float | <code>3</code> | {"min": 0, "max": 10, "step": 0.25} | 开始处决的最大距离（格数）。 |
| <code>ExecuteInterruptDamage</code> | float | <code>2</code> | {"min": 0, "max": 50, "step": 0.5} | 处决者累计受到多少伤害后，处决会被打断。 |
| <code>DragHoldSeconds</code> | float | <code>3</code> | {"min": 0, "max": 30, "step": 0.5} | 必须按住拖拽交互的秒数才能开始拖拽。 |
| <code>DragWalkSpeedMultiplier</code> | float | <code>-0.65</code> | {"min": -1, "max": 1, "step": 0.05} | 拖拽者的步行速度变化。负值会使其减速。 |
| <code>DragRange</code> | float | <code>3</code> | {"min": 0, "max": 10, "step": 0.25} | 开始拖拽的最大距离（格数）。 |
| <code>DragMaxDistance</code> | float | <code>6</code> | {"min": 0, "max": 20, "step": 0.5} | 正在进行的拖拽被中断前可拖行的距离（格数）。 |
| <code>StowHoldSeconds</code> | float | <code>3</code> | {"min": 0, "max": 30, "step": 0.5} | 必须按住装载交互的秒数才能将拖拽的玩家装载到动物背上。 |
| <code>StowRange</code> | float | <code>3</code> | {"min": 0, "max": 10, "step": 0.25} | 将拖拽的玩家装载到动物上的最大距离（格数）。 |
| <code>BloodTrailParticles</code> | boolean | <code>true</code> | — | 沿被拖拽玩家的路径生成血液粒子。 |
| <code>BloodTrailDecals</code> | boolean | <code>true</code> | — | 沿被拖拽玩家的路径在地面留下血液贴花。 |
| <code>BloodTrailDistance</code> | float | <code>0.3</code> | {"min": 0, "max": 3, "step": 0.05} | 血踪标记之间的间隔距离（格数）。 |
| <code>BloodTrailSpread</code> | float | <code>0.5</code> | {"min": 0, "max": 3, "step": 0.05} | 应用于血踪标记的随机散布范围（格数）。 |
| <code>BloodTrailParticleSeconds</code> | float | <code>7.6</code> | {"min": 0.1, "max": 20, "step": 0.1} | 每个血液粒子在消失前存活的秒数。 |
| <code>ExecuteBloodExplosion</code> | boolean | <code>true</code> | — | 处决完成时喷射血液粒子并在附近表面绘制血液贴花。 |
| <code>ExecuteBloodRange</code> | float | <code>5</code> | {"min": 0, "max": 16, "step": 0.5} | 处决时表面被绘制血液的球体半径（格数）。 |
| <code>ExecuteBloodRayCount</code> | integer | <code>1000</code> | {"min": 0, "max": 3000, "step": 20} | 向外投射以寻找可绘制表面的射线数量。数量越高越密集，性能消耗也越大。 |
| <code>ExecuteBloodParticleCount</code> | integer | <code>500</code> | {"min": 0, "max": 2000, "step": 10} | 处决完成时喷射的血液粒子数量。 |
| <code>BloodDecalCleanupIngameDays</code> | float | <code>45</code> | {"min": 0, "max": 360, "step": 1} | 超过此游戏天数后移除血液贴花（从放置时算起）。清理在区块加载时进行。设为0则永久保留血液。 |
| <code>LongLastingBloodDecalChance</code> | float | <code>0.1</code> | {"min": 0, "max": 1, "step": 0.01} | 血液贴花在被老化清理移除前持续两倍时间的几率（0-1）。0.1 = 10%。 |
| <code>MaxBloodDecalsPerFace</code> | integer | <code>32</code> | {"min": 0, "max": 256, "step": 1} | 单个方块面上允许的最大血液贴花数量。一旦面被填满，新的溅射会刷新已有贴花的清理计时器，而不再添加新贴花。0 = 无限制。 |
| <code>BloodDecalCleanupIntervalMinutes</code> | float | <code>15</code> | {"min": 1, "max": 120, "step": 1} | 自动清理已加载区块中血液贴花的真实时间间隔（分钟）。 |
| <code>BloodDecalRainWashHours</code> | float | <code>6</code> | {"min": 0, "max": 240, "step": 1} | 暴露在天空下的新鲜血迹需要经过多少游戏内小时的降雨才会被冲掉。持久血迹需要双倍时间，降雪不计入。血迹会在下一次清理时消失，不会随着降雨立即消失。设为 0 可禁用。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/downed/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/downed/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

<details><summary>assets/downed/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/downed/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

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
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/downed make &lt;玩家&gt;</code> | controlserver | 使目标玩家进入倒地状态。 | <code>/downed make Ari</code> |
| <code>/downed revive &lt;玩家&gt;</code> | controlserver | 将指定倒地玩家救起。 | <code>/downed revive Ari</code> |
| <code>/downed execute &lt;玩家&gt;</code> | controlserver | 结束指定倒地玩家的生命。 | <code>/downed execute Ari</code> |
| <code>/downed decals clear [半径]</code> | controlserver，游戏内玩家 | 清除周边血迹贴花，默认 8 格。 | <code>/downed decals clear 8</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
