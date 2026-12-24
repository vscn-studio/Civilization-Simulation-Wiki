<!-- generated:start -->
# 毒性效果

| 项目 | 内容 |
| --- | --- |
| 模组名称 | SlowTox |
| 模组 ID | <code>slowtox</code> |
| 模组版本 | 5.1.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

饮用酒类后用 `/tox` 查看醉酒状态。观察摄入、代谢与耐受的变化，再决定下一次饮用时机。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [SlowTox.json](/reference/configs/8061fc23ee20) | 服务端 | 在 Intoxication 中检查 Enabled、CommandsAllowed、IntakeRate 和 DecayRate。用 /tox 比较摄入后的状态。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/slowtox/config/traits.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/slowtox/config/traits.json</code> | 按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。 |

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
| <code>/tox</code> | 玩家 | 查看自己的醉酒状态，命令受 Intoxication.CommandsAllowed 控制。 | <code>/tox</code> |
| <code>/tox debug</code> | controlserver，游戏内玩家 | 开关本人的调试模式，调试时暂停醉酒代谢。 | <code>/tox debug</code> |
| <code>/tox set &lt;数值&gt;</code> | controlserver，游戏内玩家 | 设置本人的醉酒水平。 | <code>/tox set 1</code> |
| <code>/tox tolerance &lt;数值&gt;</code> | controlserver，游戏内玩家 | 设置本人的基础酒精耐受。 | <code>/tox tolerance 1</code> |
| <code>/tox detox &lt;数值&gt;</code> | controlserver，游戏内玩家 | 设置本人的解毒水平。 | <code>/tox detox 1</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
