<!-- generated:start -->
# 语音聊天

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Simple Voice Chat |
| 模组 ID | <code>simplevoicechat</code> |
| 模组版本 | 1.6.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0-pre.1 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

每次进服先收听。点击麦克风或按 Ctrl＋减号启用发言，再按住 N 说话。单引号打开频道。建议把语音和科技树的 N 改为不同按键。[语音与邀请](/guide/tools#voice)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SimpleVoiceChat.Client.json](/reference/configs/27035b1260f1) | 客户端 | 先从语音设置选择输入设备，调节 MicGain 或 OutputVolume，再用 .svc status 检查。 |
| [SimpleVoiceChat.Server.json](/reference/configs/d8efc7aaf5eb) | 服务端 | 设置 WhisperRange、TalkRange、ShoutRange 后由管理员执行 /svc reload。在两个不同距离上的客户端试音。 |

`SimpleVoiceChat.Audit.json` 为管理操作的审计记录。调整保留条数请使用服务端配置的 AuditRetention。

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.svc</code> | 客户端 | 查看本机语音设置。 | <code>.svc</code> |
| <code>.svc status</code> | 客户端 | 显示本机设备和语音状态。 | <code>.svc status</code> |
| <code>.svc volume &lt;0–200&gt;</code> | 客户端 | 调整总输出音量百分比。 | <code>.svc volume 80</code> |
| <code>.svc volumeplayer &lt;玩家&gt; &lt;0–200&gt;</code> | 客户端 | 只调整指定玩家的音量。 | <code>.svc volumeplayer Ari 80</code> |
| <code>.svc mute &lt;玩家&gt;</code> | 客户端 | 只在自己客户端静音这位玩家。 | <code>.svc mute Ari</code> |
| <code>.svc unmute &lt;玩家&gt;</code> | 客户端 | 恢复自己客户端播放该玩家的声音。 | <code>.svc unmute Ari</code> |
| <code>.svc channel</code> | 客户端 | 请求自己当前的语音频道状态。 | <code>.svc channel</code> |
| <code>.svc diag</code> | 客户端 | 读取本机语音连接诊断。 | <code>.svc diag</code> |
| <code>.svc channelinvite &lt;玩家&gt;</code> | 客户端 | 邀请指定在线玩家加入自己当前选中的频道。先在语音界面选中频道。 | <code>.svc channelinvite Ari</code> |
| <code>.svc channelleave [频道ID]</code> | 客户端 | 离开所选频道。 | <code>.svc channelleave channel-1</code> |
| <code>.svc adminmute &lt;玩家&gt;</code> | 客户端，需管理权限 | 对目标实施服务器范围的禁言。 | <code>.svc adminmute Ari</code> |
| <code>.svc adminunmute &lt;玩家&gt;</code> | 客户端，需管理权限 | 撤销该玩家的服务器禁言。 | <code>.svc adminunmute Ari</code> |
| <code>.svc forceblock &lt;玩家&gt;</code> | 客户端，需管理权限 | 对该玩家实施服务器强制屏蔽。 | <code>.svc forceblock Ari</code> |
| <code>.svc unforceblock &lt;玩家&gt;</code> | 客户端，需管理权限 | 移除该玩家的服务器强制屏蔽。 | <code>.svc unforceblock Ari</code> |
| <code>.svc adminmutes</code> | 客户端，需管理权限 | 查看服务器静音列表。 | <code>.svc adminmutes</code> |
| <code>/svc</code> | 玩家 | 查看服务器语音状态与发言距离。 | <code>/svc</code> |
| <code>/svc status</code> | 玩家 | 显示服务器语音是否启用及各模式范围。 | <code>/svc status</code> |
| <code>/svc channel</code> | 玩家 | 查看自己的频道状态。 | <code>/svc channel</code> |
| <code>/svc channelinvite &lt;频道ID&gt; &lt;玩家UID&gt;</code> | 玩家 | 向指定玩家发送指定频道的邀请，依次填写频道编号和目标 UID。 | <code>/svc channelinvite channel-1 目标玩家的UID</code> |
| <code>/svc channelleave &lt;频道ID&gt;</code> | 玩家 | 退出指定频道。 | <code>/svc channelleave channel-1</code> |
| <code>/svc reload</code> | controlserver | 从服务端配置文件重读语音规则。 | <code>/svc reload</code> |
| <code>/svc enable</code> | controlserver | 启用服务器语音。 | <code>/svc enable</code> |
| <code>/svc disable</code> | controlserver | 停用服务器语音。 | <code>/svc disable</code> |
| <code>/svc setrange &lt;whisper&#124;talk&#124;shout&gt; &lt;距离&gt;</code> | controlserver | 设定低语、交谈或喊话距离。 | <code>/svc setrange talk 12</code> |
| <code>/svc channelallow &lt;on&#124;off&gt;</code> | controlserver | 开关玩家建频道权限。 | <code>/svc channelallow on</code> |
| <code>/svc channelnamelength &lt;长度&gt;</code> | controlserver | 设定频道名长度上限，亦可用 setchannelnamelength。 | <code>/svc channelnamelength 24</code><br>别名 <code>/svc setchannelnamelength 24</code> |
| <code>/svc adminmute &lt;玩家或UID&gt;</code> | controlserver | 对目标实施服务器范围的禁言。 | <code>/svc adminmute Ari</code> |
| <code>/svc adminunmute &lt;玩家或UID&gt;</code> | controlserver | 撤销该玩家的服务器禁言。 | <code>/svc adminunmute Ari</code> |
| <code>/svc forceblock &lt;玩家或UID&gt;</code> | controlserver | 对该玩家实施服务器强制屏蔽。 | <code>/svc forceblock Ari</code> |
| <code>/svc unforceblock &lt;玩家或UID&gt;</code> | controlserver | 移除该玩家的服务器强制屏蔽。 | <code>/svc unforceblock Ari</code> |
| <code>/svc adminmutes</code> | controlserver | 列出全服管理禁言。 | <code>/svc adminmutes</code> |
| <code>/svc channels</code> | controlserver | 列出服务端频道。 | <code>/svc channels</code> |
| <code>/svc diag</code> | controlserver | 显示服务器语音连接诊断。 | <code>/svc diag</code> |
| <code>/svc audit</code> | controlserver | 列出最近最多十条管理审计记录。 | <code>/svc audit</code> |
| <code>/svc metrics</code> | controlserver | 查看服务器语音指标。 | <code>/svc metrics</code> |
| <code>/svc metrics reset</code> | controlserver | 清零语音指标计数器。 | <code>/svc metrics reset</code> |
| <code>/svc playerdiag &lt;玩家&gt;</code> | controlserver | 查看在线玩家的语音连接、编解码、频道数量、禁言状态和最近收发帧数。 | <code>/svc playerdiag Ari</code> |
| <code>/svc playerdiag &lt;分钟&gt; &lt;人数&gt;</code> | controlserver | 按分钟和最多人数采集连接状态。时长可填小数，范围为 1 秒至 10 分钟，人数为 1～100。示例采集 1 分钟，最多 2 人。 | <code>/svc playerdiag 1 2</code> |
| <code>/svc channelcreate &lt;名称&gt;</code> | controlserver，游戏内玩家 | 创建命名语音频道。 | <code>/svc channelcreate 河谷</code> |
| <code>/svc channeladd &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 将目标加入这个频道。 | <code>/svc channeladd channel-1 Ari</code> |
| <code>/svc channelremove &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 将目标从这个频道移除。 | <code>/svc channelremove channel-1 Ari</code> |
| <code>/svc channelrole &lt;频道ID&gt; &lt;玩家或UID&gt; &lt;角色&gt;</code> | controlserver，游戏内玩家 | 为指定频道的成员设角色。listenonly 仅收听，member 为成员，moderator 为频道管理。 | <code>/svc channelrole channel-1 Ari member</code> |
| <code>/svc channellock &lt;频道ID&gt;</code> | controlserver，游戏内玩家 | 锁定指定频道。 | <code>/svc channellock channel-1</code> |
| <code>/svc channelunlock &lt;频道ID&gt;</code> | controlserver，游戏内玩家 | 解除该频道的锁定。 | <code>/svc channelunlock channel-1</code> |
| <code>/svc channelmute &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 禁止该成员在指定频道发言。 | <code>/svc channelmute channel-1 Ari</code> |
| <code>/svc channelunmute &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 恢复该成员在指定频道发言。 | <code>/svc channelunmute channel-1 Ari</code> |
| <code>/svc channelban &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 禁止目标加入此频道。 | <code>/svc channelban channel-1 Ari</code> |
| <code>/svc channelunban &lt;频道ID&gt; &lt;玩家或UID&gt;</code> | controlserver，游戏内玩家 | 解除此频道对目标的封禁。 | <code>/svc channelunban channel-1 Ari</code> |
| <code>/svc tempmute &lt;玩家&gt; [秒]</code> | controlserver | 在指定秒数内禁止目标发言，省略时间为 60 秒。 | <code>/svc tempmute Ari 10</code> |
| <code>/svc deafen &lt;玩家&gt; [秒]</code> | controlserver | 在指定秒数内禁止目标听取语音，省略时间为 60 秒。 | <code>/svc deafen Ari 10</code> |
| <code>/svc playerdiag stop</code> | controlserver | 提前结束正在进行的多人语音诊断采集。 | <code>/svc playerdiag stop</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
