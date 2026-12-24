<!-- generated:start -->
# 乡野烹饪

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Rustic Cookery |
| 模组 ID | <code>rusticcookery</code> |
| 模组版本 | 1.2.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

将烤盘放在围石篝火或石烤炉的烹饪空间，副手持夹钳煎肉。按配方加配菜和炖液，主手空手取盘，再放入预热烤炉的烘焙空间。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [rusticcookery.json](/reference/configs/c7ad7b9cb8b1) | 服务端 | 按文件中原料或烹饪分组调整设置。用同样的肉块、炖液和配菜完成一盘，再查看成品。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/rusticcookery/config/braisingfats.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rusticcookery/config/braisingfats.json</code> | 按 code 匹配焖煮油脂，rendered 指定熬制后的对应材料。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].litres</code> | 液体原料用量（升）。 |
| <code>[].rendered</code> | 脂肪熬制后的对应材料。 |

</details>

<details><summary>assets/rusticcookery/config/braisingliquids.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rusticcookery/config/braisingliquids.json</code> | 按 code 匹配焖煮液，look 指定成品显示外观。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].look</code> | 原料对应的成品外观。 |

</details>

<details><summary>assets/rusticcookery/config/braisingmeats.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rusticcookery/config/braisingmeats.json</code> | 按 code 匹配可焖煮的肉类，meat 指定对应肉类类别。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].bowl</code> | 成品的碗体外观。 |
| <code>[].bowl.shapeElement</code> | 选取模型中的部件。 |
| <code>[].bowl.textureMapping</code> | 为模型部位选择纹理。 |
| <code>[].brownTextures</code> | 煎褐后使用的纹理。 |
| <code>[].browns</code> | 允许食材煎褐。 |
| <code>[].chunkCount</code> | 展示的食材块数。 |
| <code>[].chunkScale</code> | 食材块模型大小。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].meat</code> | 焖煮的肉类分组。 |
| <code>[].model</code> | 显示的模型。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].perMain</code> | 每份主料配多少辅料。 |
| <code>[].texture</code> | 引用的纹理。 |

</details>

<details><summary>assets/rusticcookery/config/eggsides.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rusticcookery/config/eggsides.json</code> | 登记蛋料理配菜的物品代码、模型与纹理。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].meat</code> | 焖煮的肉类分组。 |
| <code>[].shape</code> | 引用的模型。 |
| <code>[].texture</code> | 引用的纹理。 |
| <code>[].uv</code> | 纹理采样坐标。 |

</details>

<details><summary>assets/rusticcookery/config/toppings.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rusticcookery/config/toppings.json</code> | 登记装盘配料代码及其显示纹理。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].texture</code> | 引用的纹理。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/rusticcookery)

[返回模组清单](/mods/)
<!-- generated:end -->
