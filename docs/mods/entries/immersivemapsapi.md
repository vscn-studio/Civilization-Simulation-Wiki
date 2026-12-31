<!-- generated:start -->
# 纸图绘制与导航

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Immersive Maps API |
| 模组 ID | <code>immersivemapsapi</code> |
| 模组版本 | 1.0.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.7、[沉浸地图](/mods/entries/immersivemaps) 1.2.1 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

主手持空白纸图，副手持木炭笔，右键绘制。输入 `.imma` 打开快捷设置、标记列表或图册。纸图坐标和时空图由服务端限制。本实例允许挂图、拓印和导航。[绘图与挂图步骤](/guide/civilization#maps)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [immersivemapsapi-client.json](/reference/configs/347ad9ac190e) | 客户端 | 用 .imma 修改并保存，手持已绘制的纸图检查缩放和导航。服务器限制优先。 |
| [immersivemapsapi-server.json](/reference/configs/2f72e7544f85) | 服务端 | 修改后重启服务端。用普通玩家测试空白图首次绘制、添加标记、挂图和导航范围。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.imma</code> | 客户端 | 打开纸图快捷设置，可调整手持缩放、导航与墙图显示，或进入图册。服务器禁用的选项会隐藏。 | <code>.imma</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
