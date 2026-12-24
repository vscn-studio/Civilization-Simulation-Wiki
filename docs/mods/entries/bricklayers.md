<!-- generated:start -->
# 砖瓦与陶艺

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Bricklayers |
| 模组 ID | <code>bricklayers</code> |
| 模组版本 | 3.3.4 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0、[扩展材料](/mods/entries/em) 3.8.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

按 H 搜索所需砖块、玻璃或陶器，从成品页反查黏土、颜料与烧制步骤。先完成一小批再扩建窑场。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/game/config/tradelists/trader-glass.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/tradelists/trader-glass.json</code> | 此类商人的商品与资金。money 控制资金，buying 列出商人收购的物品，selling 列出出售物及报价。 |
| <code>assets/game/config/tradelists/trader-pottery.json</code> | 此类商人的商品与资金。money 控制资金，buying 列出商人收购的物品，selling 列出出售物及报价。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>buying</code> | 向玩家收购的商品。 |
| <code>buying.list</code> | 商品及其数量、价格。 |
| <code>buying.list[].code</code> | 供游戏匹配的资源代码。 |
| <code>buying.list[].price</code> | 商品价格或取价范围。 |
| <code>buying.list[].price.avg</code> | 随机值的中心值。 |
| <code>buying.list[].price.var</code> | 随机值的波动幅度。 |
| <code>buying.list[].stacksize</code> | 物品堆的件数。 |
| <code>buying.list[].stock</code> | 可供交易的库存量。 |
| <code>buying.list[].stock.avg</code> | 随机值的中心值。 |
| <code>buying.list[].stock.var</code> | 随机值的波动幅度。 |
| <code>buying.list[].type</code> | 选择物品、方块或数据类型。 |
| <code>buying.maxItems</code> | 最多抽取的条目数。 |
| <code>money</code> | 商人的资金分布。 |
| <code>money.avg</code> | 随机值的中心值。 |
| <code>money.var</code> | 随机值的波动幅度。 |
| <code>selling</code> | 出售给玩家的商品。 |
| <code>selling.list</code> | 商品及其数量、价格。 |
| <code>selling.list[].code</code> | 供游戏匹配的资源代码。 |
| <code>selling.list[].price</code> | 商品价格或取价范围。 |
| <code>selling.list[].price.avg</code> | 随机值的中心值。 |
| <code>selling.list[].price.var</code> | 随机值的波动幅度。 |
| <code>selling.list[].stacksize</code> | 物品堆的件数。 |
| <code>selling.list[].stock</code> | 可供交易的库存量。 |
| <code>selling.list[].stock.avg</code> | 随机值的中心值。 |
| <code>selling.list[].stock.var</code> | 随机值的波动幅度。 |
| <code>selling.list[].type</code> | 选择物品、方块或数据类型。 |
| <code>selling.maxItems</code> | 最多抽取的条目数。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/bricklayers)

[返回模组清单](/mods/)
<!-- generated:end -->
