<!-- generated:start -->
# 纺纱与纤维工艺

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Immersive Fibercraft |
| 模组 ID | <code>spinningwheel</code> |
| 模组版本 | 1.2.14 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 未列出 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

准备纤维，用纺锤或纺车纺成线，再在织机上进行织造。可用纤维、一次投入与耗时见纺织手册和配置表。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [spinningwheel.json](/reference/configs/bef91eca6b80) | 服务端 | FlaxInputQuantity、FlaxOutputQuantity 和 FlaxSpinTime 决定亚麻纺制批次。用一批亚麻核对耗量、时间和产出。 |

### 包内 ConfigLib 参数

以下为包内 ConfigLib 声明。该整合包未独立安装 ConfigLib。已有 ModConfig 文件的项目可按上表修改，其余资源参数可由整合包作者通过资源补丁覆盖。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>RequireClassOrTrait</code> | boolean | <code>false</code> | — | 若启用，只有允许的职业或特质玩家才能使用纺车和织布机 |
| <code>DisableTwineGridRecipes</code> | boolean | <code>true</code> | — | 启用此选项以禁用线的网格合成配方 |
| <code>ShowDropSpindleProgressMessages</code> | boolean | <code>false</code> | — | 使用手持纺锤时显示聊天消息 |
| <code>FlaxSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将亚麻纤维纺成线所需的秒数 |
| <code>CottonSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将棉花纤维纺成线所需的秒数 |
| <code>WoolFiberSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将羊毛纤维纺成线所需的秒数 |
| <code>WoolTwineSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将羊毛线纺成线所需的秒数 |
| <code>PapyrusSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将纸莎草纺成线所需的秒数 |
| <code>AlgaeSpinTime</code> | float | <code>6.5</code> | {"min": 1, "max": 30} | 将藻类纺成线所需的秒数 |
| <code>ShiftingFibersSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将变化纤维纺成线所需的秒数 |
| <code>StalkSpinTime</code> | float | <code>4</code> | {"min": 1, "max": 30} | 将茎秆纺成麻纤维所需的秒数 |
| <code>FlaxInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每次纺线所需的亚麻纤维数量 |
| <code>FlaxOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺线产出的亚麻线数量 |
| <code>FlaxTwineWeaveInputQuantity</code> | integer | <code>9</code> | {"min": 1, "max": 20} | 每次织布所需的亚麻线数量。 |
| <code>FlaxTwineWeaveOutputQuantity</code> | integer | <code>3</code> | {"min": 1, "max": 10} | 每周期产出的布料数量。 |
| <code>CottonInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每次纺线所需的棉花数量 |
| <code>CottonOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺棉产出的线数量 |
| <code>WoolFiberInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每次纺线所需的羊毛纤维数量 |
| <code>WoolFiberOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺线产出的羊毛线数量 |
| <code>WoolTwineInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每次纺线所需的羊毛线数量 |
| <code>WoolTwineOutputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 10} | 每次纺羊毛线产出的线数量 |
| <code>WoolTwineWeaveInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每织布周期所需的羊毛线数量 |
| <code>WoolTwineWeaveOutputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 10} | 每织布周期产出的羊毛布数量 |
| <code>TailorsDelightThreadWeaveInputQuantity</code> | integer | <code>9</code> | {"min": 1, "max": 20} | 每织布周期所需的线数量 |
| <code>TailorsDelightThreadWeaveOutputQuantity</code> | integer | <code>3</code> | {"min": 1, "max": 10} | 每织布周期产出的布料数量 |
| <code>PapyrusInputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 20} | 每次纺线所需的纸莎草纤维数量 |
| <code>PapyrusOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺纸莎草产出的线数量 |
| <code>AlgaeInputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 20} | 每次纺线所需的藻类纤维数量 |
| <code>AlgaeOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺藻类产出的线数量 |
| <code>ShiftingFibersInputQuantity</code> | integer | <code>6</code> | {"min": 1, "max": 20} | 每次纺线所需的变化纤维数量 |
| <code>ShiftingFibersOutputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 10} | 每次纺变化纤维产出的线数量 |
| <code>ShiftingFibersWeaveInputQuantity</code> | integer | <code>23</code> | {"min": 1, "max": 64} | 每织布周期所需的变化纤维数量 |
| <code>ShiftingFibersWeaveOutputQuantity</code> | integer | <code>3</code> | {"min": 1, "max": 10} | 每织布周期产出的魔法布数量 |
| <code>StalkInputQuantity</code> | integer | <code>1</code> | {"min": 1, "max": 20} | 每次纺线所需的茎秆数量 |
| <code>StalkOutputQuantity</code> | integer | <code>2</code> | {"min": 1, "max": 10} | 每次纺茎秆产出的麻纤维数量 |
| <code>HempfibersWeaveInputQuantity</code> | integer | <code>24</code> | {"min": 1, "max": 64} | 每织布周期所需的麻纤维数量 |
| <code>HempfibersWeaveOutputQuantity</code> | integer | <code>3</code> | {"min": 1, "max": 10} | 每织布周期产出的麻帆布数量 |
| <code>AllowedClasses</code> | stringarray | <code>["tailor"]</code> | — | 可以使用纺车和织布机的玩家职业列表 |
| <code>AllowedTraits</code> | stringarray | <code>["clothier"]</code> | — | 可以使用纺车和织布机的特质列表（例如：裁缝） |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/spinningwheel/config/configlib-patches.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/spinningwheel/config/configlib-patches.json</code> | 定义上表的设置、默认值、可选区间及应用到游戏资源的补丁。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/spinningwheel)

[返回模组清单](/mods/)
<!-- generated:end -->
