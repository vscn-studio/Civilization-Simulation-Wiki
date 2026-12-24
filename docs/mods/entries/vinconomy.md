<!-- generated:start -->
# 经济系统

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Vinconomy |
| 模组 ID | <code>vinconomy</code> |
| 模组版本 | 6.0.3 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0、[商业交易](/mods/entries/commercially) 0.1.1 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

制作摊位或收银台，设置售卖物品、库存和价格，再让另一位玩家检查交易界面。出售易腐物时查摊位保鲜规则。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [vinconomy.json](/reference/configs/b8ed02e4fbf3) | 服务端 | FoodDecaysInShops 与 StallPerishRate 决定摊位内是否变质及其速度。用同一批食品对照摊位和普通储物箱。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vinconomy setowner &lt;玩家&gt; &lt;X&gt; &lt;Y&gt; &lt;Z&gt;</code> | gamemode | 更改指定摊位或收银台的主人。根别名 /vincon。 | <code>/vinconomy setowner Ari 10 100 10</code><br>别名 <code>/vincon setowner Ari 10 100 10</code> |
| <code>/vinconomy reimburse</code> | gamemode，游戏内玩家 | 为执行者取回旧经济数据中的产品和店铺物品。 | <code>/vinconomy reimburse</code><br>别名 <code>/vincon reimburse</code> |

[配方与游戏内手册](/reference/recipes/vinconomy)

[返回模组清单](/mods/)
<!-- generated:end -->
