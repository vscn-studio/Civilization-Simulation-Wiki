<!-- generated:start -->
# 文明模拟

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph Civilization Simulation |
| 模组 ID | <code>vsscsmod</code> |
| 模组版本 | 1.0.12 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.3 |
| 玩法分类 | 三个核心模组 |

## 使用教程 {#guide}

[开场对话](/guide/civilization#naming)可用空格快进或左方向键回看。右上角起名，完成角色创建后短按 Tab 打开文明菜单。先看公告和所属聚落，再申请加入部落。交易时指向五格内有报价的玩家并按 Ctrl＋T。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SeraphCivilizationLoreRestrictions.json](/reference/configs/724d35c5eb79) | 服务端 | 检查 Enabled 与 OnlyWhenLoreDisabled，再调整实体、掉落与配方限制。重启后在符合条件的世界核对。 |
| [SeraphCivilizationSimulation.json](/reference/configs/d2628d9448f0) | 服务端 | 在管理员界面修改或编辑主文件，执行 /vsscsmod reload config。用 /vsscsmod tribe solo status 核对单人建部落开关。 |
| <code>vsscs-map-client.json</code>（本实例未生成） | 客户端 | 在地图窗口的设置中调整 IconScale、FontScale 并保存。两项默认 1，可选 0.5 至 3。 |

### vsscs-map-client.json

| 字段 | 默认值或计量基准 | 作用 |
| --- | --- | --- |
| <code>IconScale</code> | 1 | 地图图标大小倍率，范围 0.5～3。 |
| <code>FontScale</code> | 1 | 地图文字大小倍率，范围 0.5～3。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vsscsmod</code> | controlserver | 显示文明模拟的命令帮助。下列 /vsscsmod 指令均可将前缀换成 /vscncs。 | <code>/vsscsmod</code><br>别名 <code>/vscncs</code> |
| <code>/vsscsmod cluster</code> | 玩家 | 查看自己被分配到的出生聚落。 | <code>/vsscsmod cluster</code><br>别名 <code>/vscncs cluster</code> |
| <code>/vsscsmod cluster info</code> | 玩家 | 查看自己的出生聚落信息。 | <code>/vsscsmod cluster info</code><br>别名 <code>/vscncs cluster info</code> |
| <code>/vsscsmod statuscopy</code> | 玩家 | 导出本人的状态。 | <code>/vsscsmod statuscopy</code><br>别名 <code>/vscncs statuscopy</code> |
| <code>/clientlogs</code> | 玩家 | 打开本人客户端日志上传确认窗口。 | <code>/clientlogs</code> |
| <code>/vsscsmod name reset &lt;账号名、角色名或UID&gt;</code> | controlserver | 要求目标重新填写姓名。 | <code>/vsscsmod name reset Ari</code><br>别名 <code>/vscncs name reset Ari</code> |
| <code>/vsscsmod reset &lt;玩家&gt;</code> | controlserver | 重置死亡计数，离线目标下次连接时执行。 | <code>/vsscsmod reset Ari</code><br>别名 <code>/vscncs reset Ari</code> |
| <code>/vsscsmod reset start &lt;正整数&gt;</code> | controlserver | 在登录时重置，每人最多指定次数。 | <code>/vsscsmod reset start 1</code><br>别名 <code>/vscncs reset start 1</code> |
| <code>/vsscsmod reset stop</code> | controlserver | 停止登录重置。 | <code>/vsscsmod reset stop</code><br>别名 <code>/vscncs reset stop</code> |
| <code>/vsscsmod resetall</code> | controlserver | 重置所有玩家死亡计数。 | <code>/vsscsmod resetall</code><br>别名 <code>/vscncs resetall</code> |
| <code>/vsscsmod sleep on</code> | controlserver | 启用睡眠交互限制。也可将 on 写作 enable。 | <code>/vsscsmod sleep on</code><br>别名 <code>/vscncs sleep on</code> |
| <code>/vsscsmod sleep off</code> | controlserver | 关闭睡眠交互限制。也可将 off 写作 disable。 | <code>/vsscsmod sleep off</code><br>别名 <code>/vscncs sleep off</code> |
| <code>/vsscsmod sleep toggle</code> | controlserver | 反转睡眠交互限制的当前值。 | <code>/vsscsmod sleep toggle</code><br>别名 <code>/vscncs sleep toggle</code> |
| <code>/vsscsmod sleep status</code> | controlserver | 查看睡眠交互限制的当前值。 | <code>/vsscsmod sleep status</code><br>别名 <code>/vscncs sleep status</code> |
| <code>/vsscsmod tribe list</code> | controlserver | 列出当前世界已建立的部落，供查询名称或继续管理。 | <code>/vsscsmod tribe list</code><br>别名 <code>/vscncs tribe list</code> |
| <code>/vsscsmod tribe delete &lt;部落名&gt;</code> | controlserver | 删除指定部落。 | <code>/vsscsmod tribe delete 河谷</code><br>别名 <code>/vscncs tribe delete 河谷</code> |
| <code>/vsscsmod tribe solo on</code> | controlserver | 启用允许单人创建部落。也可将 on 写作 enable。 | <code>/vsscsmod tribe solo on</code><br>别名 <code>/vscncs tribe solo on</code> |
| <code>/vsscsmod tribe solo off</code> | controlserver | 关闭允许单人创建部落。也可将 off 写作 disable。 | <code>/vsscsmod tribe solo off</code><br>别名 <code>/vscncs tribe solo off</code> |
| <code>/vsscsmod tribe solo toggle</code> | controlserver | 反转允许单人创建部落的当前值。 | <code>/vsscsmod tribe solo toggle</code><br>别名 <code>/vscncs tribe solo toggle</code> |
| <code>/vsscsmod tribe solo status</code> | controlserver | 查看允许单人创建部落的当前值。 | <code>/vsscsmod tribe solo status</code><br>别名 <code>/vscncs tribe solo status</code> |
| <code>/vsscsmod territory debug info</code> | controlserver，游戏内玩家 | 读取本人领地判定及调试状态。 | <code>/vsscsmod territory debug info</code><br>别名 <code>/vscncs territory debug info</code> |
| <code>/vsscsmod territory debug home</code> | controlserver，游戏内玩家 | 模拟本人位于自家领地。 | <code>/vsscsmod territory debug home</code><br>别名 <code>/vscncs territory debug home</code> |
| <code>/vsscsmod territory debug away</code> | controlserver，游戏内玩家 | 模拟本人位于他人领地。 | <code>/vsscsmod territory debug away</code><br>别名 <code>/vscncs territory debug away</code> |
| <code>/vsscsmod territory debug none</code> | controlserver，游戏内玩家 | 模拟本人处在无领地位置。 | <code>/vsscsmod territory debug none</code><br>别名 <code>/vscncs territory debug none</code> |
| <code>/vsscsmod territory debug auto</code> | controlserver，游戏内玩家 | 取消手动模拟，恢复按位置自动判定。 | <code>/vsscsmod territory debug auto</code><br>别名 <code>/vscncs territory debug auto</code> |
| <code>/vsscsmod territory debug reset</code> | controlserver，游戏内玩家 | 重置本人的领地调试覆盖。 | <code>/vsscsmod territory debug reset</code><br>别名 <code>/vscncs territory debug reset</code> |
| <code>/vsscsmod territory debug create &lt;名称&gt;</code> | controlserver，游戏内玩家 | 创建用于调试的部落。 | <code>/vsscsmod territory debug create 河谷</code><br>别名 <code>/vscncs territory debug create 河谷</code> |
| <code>/vsscsmod territory debug cooldown</code> | controlserver，游戏内玩家 | 清除首领迁移冷却。 | <code>/vsscsmod territory debug cooldown</code><br>别名 <code>/vscncs territory debug cooldown</code> |
| <code>/vsscsmod territory debug move</code> | controlserver，游戏内玩家 | 在调试中将部落中心迁移到当前位置。 | <code>/vsscsmod territory debug move</code><br>别名 <code>/vscncs territory debug move</code> |
| <code>/vsscsmod territory debug set &lt;字段&gt; &lt;值&gt;</code> | controlserver，游戏内玩家 | 验证并调整当前 Territory 配置字段。 | <code>/vsscsmod territory debug set HealthBonus 2</code><br>别名 <code>/vscncs territory debug set HealthBonus 2</code> |
| <code>/vsscsmod cluster list</code> | controlserver | 列出当前世界的出生聚落。 | <code>/vsscsmod cluster list</code><br>别名 <code>/vscncs cluster list</code> |
| <code>/vsscsmod cluster infoall</code> | controlserver | 列出出生聚落布局和完整信息。 | <code>/vsscsmod cluster infoall</code><br>别名 <code>/vscncs cluster infoall</code> |
| <code>/vsscsmod cluster who &lt;玩家&gt;</code> | controlserver | 查询目标所属聚落。 | <code>/vsscsmod cluster who Ari</code><br>别名 <code>/vscncs cluster who Ari</code> |
| <code>/vsscsmod cluster tp &lt;编号&gt;</code> | controlserver，游戏内玩家 | 传送到指定聚落，编号从 0 开始。 | <code>/vsscsmod cluster tp 0</code><br>别名 <code>/vscncs cluster tp 0</code> |
| <code>/vsscsmod cluster assign &lt;玩家&gt; &lt;好友&gt;</code> | controlserver | 将在线玩家分配到在线好友的聚落并传送。 | <code>/vsscsmod cluster assign Ari Lin</code><br>别名 <code>/vscncs cluster assign Ari Lin</code> |
| <code>/vsscsmod cluster reset &lt;玩家&gt;</code> | controlserver | 给在线目标重新分配聚落并传送。 | <code>/vsscsmod cluster reset Ari</code><br>别名 <code>/vscncs cluster reset Ari</code> |
| <code>/vsscsmod cluster resetall</code> | controlserver | 清除原分配并重新分配在线玩家。 | <code>/vsscsmod cluster resetall</code><br>别名 <code>/vscncs cluster resetall</code> |
| <code>/vsscsmod cluster reroll</code> | controlserver | 重新生成世界的出生聚落布局。 | <code>/vsscsmod cluster reroll</code><br>别名 <code>/vscncs cluster reroll</code> |
| <code>/vsscsmod content &lt;类别&gt; list</code> | controlserver | 列出指定类别条目和编号，类别为 announcements 或 tutorials。 | <code>/vsscsmod content tutorials list</code><br>别名 <code>/vscncs content tutorials list</code> |
| <code>/vsscsmod content &lt;类别&gt; clear</code> | controlserver | 清空指定类别全部内容，类别为 announcements 或 tutorials。 | <code>/vsscsmod content tutorials clear</code><br>别名 <code>/vscncs content tutorials clear</code> |
| <code>/vsscsmod content &lt;类别&gt; add &lt;标题&gt; &#124; &lt;HTML&gt;</code> | controlserver | 竖线分隔标题和正文。公告可在标题前加 --notify 或 --silent。 | <code>/vsscsmod content tutorials add 集市 &#124; 欢迎来到河谷</code><br>别名 <code>/vscncs content tutorials add 集市 &#124; 欢迎来到河谷</code> |
| <code>/vsscsmod content &lt;类别&gt; edit &lt;ID&gt; &lt;标题&gt; &#124; &lt;HTML&gt;</code> | controlserver | 按 ID 替换标题与正文。 | <code>/vsscsmod content tutorials edit 1 集市 &#124; 欢迎来到河谷</code><br>别名 <code>/vscncs content tutorials edit 1 集市 &#124; 欢迎来到河谷</code> |
| <code>/vsscsmod content &lt;类别&gt; delete &lt;ID&gt;</code> | controlserver | 删除指定公告或教程。 | <code>/vsscsmod content tutorials delete 1</code><br>别名 <code>/vscncs content tutorials delete 1</code> |
| <code>/vsscsmod reload content [all&#124;announcements&#124;tutorials]</code> | controlserver | 重读世界公告、教程并同步。 | <code>/vsscsmod reload content tutorials</code><br>别名 <code>/vscncs reload content tutorials</code> |
| <code>/vsscsmod reload config</code> | controlserver | 重载文明主配置，保留已有聚落布局和分配。 | <code>/vsscsmod reload config</code><br>别名 <code>/vscncs reload config</code> |
| <code>/vsscsmod sleep</code> | controlserver | 查看睡眠交互限制的当前值。 | <code>/vsscsmod sleep</code><br>别名 <code>/vscncs sleep</code> |
| <code>/vsscsmod tribe solo</code> | controlserver | 查看允许单人创建部落的当前值。 | <code>/vsscsmod tribe solo</code><br>别名 <code>/vscncs tribe solo</code> |
| <code>/vsscsmod territory debug</code> | controlserver，游戏内玩家 | 读取本人当前的领地调试信息。 | <code>/vsscsmod territory debug</code><br>别名 <code>/vscncs territory debug</code> |

## 相关教程

[文明与部落](/guide/civilization) · [机制说明](/guide/civilization-source) · [管理员命令](/admin/commands-full)

[返回模组清单](/mods/)
<!-- generated:end -->
