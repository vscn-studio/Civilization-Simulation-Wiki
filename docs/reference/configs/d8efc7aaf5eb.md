<!-- generated:start -->
# SimpleVoiceChat.Server.json

[Simple Voice Chat](/mods/entries/simplevoicechat) · 服务端 · `ModConfig/SimpleVoiceChat.Server.json`

设置 WhisperRange、TalkRange、ShoutRange 后由管理员执行 /svc reload。在两个不同距离上的客户端试音。

路径用 / 分隔，数组下标从 0 开始。

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/ConfigVersion</code> | number | <code>13</code> | 文件结构的版本号，供模组识别或迁移旧设置。 |
| <code>/ServerInstanceId</code> | string | <code>已隐藏</code> | 区别服务器语音档案的实例标识。 |
| <code>/Enabled</code> | boolean | <code>true</code> | 启用该服务器的语音服务。 |
| <code>/EnableServerDeepFilterNoiseSuppression</code> | boolean | <code>false</code> | 在服务端运行 DeepFilter 降噪。 |
| <code>/DeepFilterDirectory</code> | string | <code>已隐藏</code> | DeepFilter 组件目录。 |
| <code>/DeepFilterModelPath</code> | string | <code>已隐藏</code> | 降噪模型的本机路径。 |
| <code>/DeepFilterMaxStreams</code> | number | <code>8</code> | 同时接受降噪的语音流数。 |
| <code>/AllowAdpcmFallback</code> | boolean | <code>false</code> | Opus 不可用时允许改用 ADPCM。 |
| <code>/DefaultOpusBitrateKbps</code> | number | <code>24</code> | Opus 默认编码千比特率。 |
| <code>/MaxOpusBitrateKbps</code> | number | <code>48</code> | 允许的 Opus 编码千比特率上限。 |
| <code>/EnableAdaptiveBitrate</code> | boolean | <code>true</code> | 根据网络状况自动调整码率。 |
| <code>/AllowWhisper</code> | boolean | <code>true</code> | 允许玩家低语。 |
| <code>/AllowShout</code> | boolean | <code>true</code> | 允许玩家喊话。 |
| <code>/ForceImmersive</code> | boolean | <code>false</code> | 强制采用沉浸式语音规则。 |
| <code>/MaxRange</code> | number | <code>40</code> | 邻近语音可传播的最远距离。 |
| <code>/WhisperRange</code> | number | <code>8</code> | 低语的听取距离。 |
| <code>/TalkRange</code> | number | <code>18</code> | 正常说话的听取距离。 |
| <code>/ShoutRange</code> | number | <code>35</code> | 喊话的听取距离。 |
| <code>/EnableProximityChatText</code> | boolean | <code>false</code> | 启用仅附近玩家可见的文字聊天。 |
| <code>/ProximityChatRange</code> | number | <code>18</code> | 附近文字聊天的传播距离。 |
| <code>/EnableOcclusion</code> | boolean | <code>true</code> | 允许方块遮挡影响邻近语音。 |
| <code>/EnableWeatherEffects</code> | boolean | <code>true</code> | 应用天气对语音的影响。 |
| <code>/EnableEnvironmentalVoiceEffects</code> | boolean | <code>true</code> | 应用环境语音效果。 |
| <code>/ApplyUnderwaterEffectsToChannels</code> | boolean | <code>false</code> | 频道语音同样应用水下效果。 |
| <code>/EnableDownedVoiceSilence</code> | boolean | <code>false</code> | 倒地时禁止玩家发言。 |
| <code>/EquipmentVoiceEffectRules/0/Slot</code> | number | <code>2</code> | 装备语音规则检查的穿戴槽。 |
| <code>/EquipmentVoiceEffectRules/0/ItemCodePattern</code> | string | <code>"armor-head-*"</code> | 匹配装备的物品代码样式。 |
| <code>/EquipmentVoiceEffectRules/0/Effect</code> | number | <code>0</code> | 匹配装备后施加的语音效果。 |
| <code>/EquipmentVoiceEffectRules/1/Slot</code> | number | <code>1</code> | 装备语音规则检查的穿戴槽。 |
| <code>/EquipmentVoiceEffectRules/1/ItemCodePattern</code> | string | <code>"clothes-face-*mask*"</code> | 匹配装备的物品代码样式。 |
| <code>/EquipmentVoiceEffectRules/1/Effect</code> | number | <code>1</code> | 匹配装备后施加的语音效果。 |
| <code>/EquipmentVoiceEffectRules/2/Slot</code> | number | <code>2</code> | 装备语音规则检查的穿戴槽。 |
| <code>/EquipmentVoiceEffectRules/2/ItemCodePattern</code> | string | <code>"game:combinedwearable-head"</code> | 匹配装备的物品代码样式。 |
| <code>/EquipmentVoiceEffectRules/2/Effect</code> | number | <code>0</code> | 匹配装备后施加的语音效果。 |
| <code>/EnableHudIndicators</code> | boolean | <code>true</code> | 允许客户端显示语音状态图标。 |
| <code>/MaxVoicePacketsPerSecond</code> | number | <code>60</code> | 每秒允许的语音包数。 |
| <code>/MaxVoiceBytesPerSecond</code> | number | <code>16384</code> | 每秒允许的语音字节数。 |
| <code>/MaxVoicePayloadBytes</code> | number | <code>444</code> | 一个语音包的有效负载字节上限。 |
| <code>/MaxServerEgressKbps</code> | number | <code>50000</code> | 服务端总输出带宽上限，单位为千比特每秒。 |
| <code>/MaxListenerEgressKbps</code> | number | <code>512</code> | 每个监听端的带宽上限，单位为千比特每秒。 |
| <code>/MaxDirectorEgressKbps</code> | number | <code>4096</code> | 导演监听的输出带宽上限，单位为千比特每秒。 |
| <code>/SpatialCellSize</code> | number | <code>16</code> | 划分附近听众的空间网格尺寸。 |
| <code>/MaxStreamsPerListener</code> | number | <code>8</code> | 一个听众同时接收的语音流上限。 |
| <code>/MaxProximityStreams</code> | number | <code>6</code> | 附近语音同时转发的流数上限。 |
| <code>/MaxChannelTalkers</code> | number | <code>3</code> | 一个频道内同时发言的人数上限。 |
| <code>/MaxChannelMembers</code> | number | <code>100</code> | 每个频道最多容纳的人数。 |
| <code>/MaxChannelsPerPlayer</code> | number | <code>8</code> | 每位玩家可加入的最大频道数。 |
| <code>/MaxChannels</code> | number | <code>256</code> | 服务器频道总数上限。 |
| <code>/MaxChannelNameLength</code> | number | <code>24</code> | 允许的频道名最长字符数。 |
| <code>/ChannelMemberPageSize</code> | number | <code>20</code> | 频道成员列表每页的条数。 |
| <code>/AuditRetention</code> | number | <code>500</code> | 保留最近多少条语音管理审计记录。 |
| <code>/EnableChannels</code> | boolean | <code>true</code> | 启用频道功能。 |
| <code>/AllowPlayerChannelCreation</code> | boolean | <code>true</code> | 允许普通玩家自行创建频道。 |
| <code>/EnableDirectorProximityCapture</code> | boolean | <code>false</code> | 允许导演监听附近语音。 |
| <code>/MaxDirectorListeners</code> | number | <code>1</code> | 导演监听端的总数上限。 |
| <code>/MaxDirectorStreamsPerListener</code> | number | <code>32</code> | 单个导演监听端接收的语音流上限。 |
| <code>/EnableRecorderCapture</code> | boolean | <code>false</code> | 录制端采集开关。此版本每次启动或重读配置都会将它设为 false，手动改为 true 无法启用采集。 |
| <code>/MaxRecorderListeners</code> | number | <code>1</code> | 录制监听端的数量上限。 |
| <code>/MaxRecorderEgressKbps</code> | number | <code>4096</code> | 录制输出带宽上限，单位为千比特每秒。 |
| <code>/RecorderCheckpointSeconds</code> | number | <code>5</code> | 录制检查点间隔的秒数。 |
| <code>/MaxRecorderSessionMinutes</code> | number | <code>360</code> | 单次录制时长上限，单位为分钟。 |
| <code>/MaxRecorderClockSkewMilliseconds</code> | number | <code>2000</code> | 录制端允许的时钟偏差毫秒数。 |
| <code>/MaxRecorderDownloadKbps</code> | number | <code>8192</code> | 下载录制的千比特率上限。 |
| <code>/NextChannelNumber</code> | number | <code>1</code> | 分配给下一个新频道的编号。 |
| <code>/GloballyMutedPlayerUids</code> | array | <code>已隐藏</code> | 全服禁言的玩家列表。 |
| <code>/ForceBlockedPlayerUids</code> | array | <code>已隐藏</code> | 强制屏蔽的玩家列表。 |
| <code>/PersistentChannels</code> | array | <code>已隐藏</code> | 持久频道及成员数据，使用频道管理指令维护。 |

[返回全部配置表](/admin/config-tables)
<!-- generated:end -->
