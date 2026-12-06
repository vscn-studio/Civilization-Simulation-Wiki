<!-- generated:start -->
# 烟雾与气味

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Smoke and Scent |
| 模组 ID | <code>smokescent</code> |
| 模组版本 | 2.3.2 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

在营地用篝火烟驱避受影响的动物，出门时留意携带的生肉和风向。客户端可以单独切换气味提示。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SmokeScentClientConfig.json](/reference/configs/96fa367b7b10) | 客户端 | 用 .smokescenthud icons 切换提示；另外可控制诱饵标签和聊天消息。 |
| [SmokeScentConfig.json](/reference/configs/f3b462dcb9ff) | 服务端 | RepelEnabled、MeatEnabled 分别控制烟驱避和生肉引诱。编辑后用 /smokescent reload，再在篝火旁观察。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/smokescent repel</code> | controlserver | 切换营火烟雾驱避动物。 | <code>/smokescent repel</code> |
| <code>/smokescent meat</code> | controlserver | 切换生肉气味吸引捕食者。 | <code>/smokescent meat</code> |
| <code>/smokescent tannin</code> | controlserver | 切换鞣液的气味影响。 | <code>/smokescent tannin</code> |
| <code>/smokescent carcass</code> | controlserver | 切换尸骸吸引动物。 | <code>/smokescent carcass</code> |
| <code>/smokescent trap</code> | controlserver | 切换肉类诱饵陷阱。 | <code>/smokescent trap</code> |
| <code>/smokescent smokeexposure</code> | controlserver | 切换浓烟对玩家的暴露效果。 | <code>/smokescent smokeexposure</code> |
| <code>/smokescent compost</code> | controlserver | 切换堆肥和腐败气味规则。 | <code>/smokescent compost</code> |
| <code>/smokescent rot</code> | controlserver | 切换堆肥和腐败气味规则，是 compost 的别名。 | <code>/smokescent rot</code> |
| <code>/smokescent trails</code> | controlserver | 切换玩家移动留下的气味踪迹。 | <code>/smokescent trails</code> |
| <code>/smokescent pets</code> | controlserver | 切换气味判定是否忽略驯服动物。 | <code>/smokescent pets</code> |
| <code>/smokescent preset &lt;vanillaplus&#124;immersive&#124;survival&#124;hardcore&#124;off&gt;</code> | controlserver | 应用整组预设。 | <code>/smokescent preset vanillaplus</code> |
| <code>/smokescent reload</code> | controlserver | 从配置文件重新读取烟雾与气味规则。 | <code>/smokescent reload</code> |
| <code>/smokescent save</code> | controlserver | 把当前生效的规则写回配置文件。 | <code>/smokescent save</code> |
| <code>.smokescenthud icons</code> | 客户端 | 切换气味状态图标。 | <code>.smokescenthud icons</code> |
| <code>.smokescenthud label</code> | 客户端 | 切换肉诱饵标签。 | <code>.smokescenthud label</code> |
| <code>.smokescenthud chat</code> | 客户端 | 切换肉诱饵的聊天提示。 | <code>.smokescenthud chat</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
