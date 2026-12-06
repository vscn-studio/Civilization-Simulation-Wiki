<!-- generated:start -->
# 铸币

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Coinage |
| 模组 ID | <code>coinage</code> |
| 模组版本 | 2.5.0 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

先查制币工具和币坯配方，准备金属与符合等级的锤。选择币样后试铸一枚，确认图样，再成批制作。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [coinage.json](/reference/configs/be06b59d487f) | 服务端 | RequiredHammerToolTier 控制锤的最低等级，HammerCooldownMilliseconds 控制两锤间隔。用同一币坯测试。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/coin design list [页码]</code> | controlserver，游戏内玩家 | 列出币面设计，页码从 1 开始。 | <code>/coin design list 1</code> |
| <code>/coin design delete &lt;ID&gt;</code> | controlserver，游戏内玩家 | 按设计编号删除，先 list 核对编号。 | <code>/coin design delete 1</code> |
| <code>/coin shape list [页码]</code> | controlserver，游戏内玩家 | 列出钱币形状。 | <code>/coin shape list 1</code> |
| <code>/coin shape delete &lt;ID&gt;</code> | controlserver，游戏内玩家 | 删除指定形状。 | <code>/coin shape delete 1</code> |
| <code>/coin admin</code> | controlserver，游戏内玩家 | 打开铸币管理界面。 | <code>/coin admin</code> |

[配方与游戏内手册](/reference/recipes/coinage)

[返回模组清单](/mods/)
<!-- generated:end -->
