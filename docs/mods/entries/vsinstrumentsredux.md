<!-- generated:start -->
# 乐器

| 项目 | 内容 |
| --- | --- |
| 模组名称 | VSInstrumentsRedux |
| 模组 ID | <code>vsinstrumentsredux</code> |
| 模组版本 | 2.3.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

制作乐器，打开演奏界面选择 ABC 或 MIDI 乐曲。多人使用服务器曲库时，管理员可重新载入曲目并同步。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [VSInstrumentsRedux_Client.json](/reference/configs/1cc82b0486ab) | 客户端 | ForceAllMusicTo2D 控制是否以二维声音播放乐器音乐，可用 .vsi 2d 试听切换效果。 |
| [VSInstrumentsRedux_Server.json](/reference/configs/1c9f2d43f3ee) | 服务端 | AllowClientLocalABC 管理本地 ABC 乐曲，Enable…Recipe 分别控制乐器配方。重启后查对应乐器。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vsinstrumentsredux/config/drum-durations.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vsinstrumentsredux/config/drum-durations.json</code> | 以打击乐音符编号为键，值为该音符的声音持续时间。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>音符编号</code> | 键为打击乐音符编号，值为播放该音符的持续时间。 |

</details>

<details><summary>assets/vsinstrumentsredux/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vsinstrumentsredux/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].ParseDescriptions</code> | 是否解析字段附带的说明。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vsi reloadsongs</code> | controlserver | 重读服务端曲库并同步在线客户端。 | <code>/vsi reloadsongs</code> |
| <code>.vsi panning</code> | 客户端 | 切换本人演奏时的三维声像定位。 | <code>.vsi panning</code> |
| <code>.vsi 2d</code> | 客户端 | 切换是否把所有乐器以二维声音播放。 | <code>.vsi 2d</code> |

[配方与游戏内手册](/reference/recipes/vsinstrumentsredux)

[返回模组清单](/mods/)
<!-- generated:end -->
