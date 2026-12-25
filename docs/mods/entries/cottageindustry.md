<!-- generated:start -->
# 家庭工坊

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Cottage Industry |
| 模组 ID | <code>cottageindustry</code> |
| 模组版本 | 1.4.3 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

在手册按目标产品查桶、发酵设备或蒸发设施。先备齐一份原料，按照容器显示的容量和处理条件完成一批，再扩大生产。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [cottageindustry.json](/reference/configs/9b103b93b2d1) | 两端分组 | Client.BarrelSoundVolume 调整桶音量。Server 下按 CompostBay、FermentationSilo 等设备选择要调的生产参数，在对应设施做一批验证。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/cottageindustry/config/evaporation/salt.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/cottageindustry/config/evaporation/salt.json</code> | 蒸发池配方。input 指定原液，litres 是每批用量，output 指定结晶产物。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].input</code> | 消耗的原液。 |
| <code>[].input.code</code> | 供游戏匹配的资源代码。 |
| <code>[].input.type</code> | 选择物品、方块或数据类型。 |
| <code>[].litres</code> | 每批液体用量（升）。 |
| <code>[].output</code> | 完成后产出的物品或液体。 |
| <code>[].output.code</code> | 供游戏匹配的资源代码。 |
| <code>[].output.stackSize</code> | 物品堆的件数。 |
| <code>[].output.type</code> | 选择物品、方块或数据类型。 |

</details>

<details><summary>assets/cottageindustry/config/vatrecipes/expandedfoods-vinegar.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/cottageindustry/config/vatrecipes/expandedfoods-vinegar.json</code> | 大缸密封加工配方。ingredients 指定投料，sealHours 控制密封小时数，output 指定产物。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients</code> | 每批投料及数量。 |
| <code>[].ingredients[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients[].litres</code> | 每批液体用量（升）。 |
| <code>[].ingredients[].name</code> | 此项定义的名称。 |
| <code>[].ingredients[].quantity</code> | 每批件数。 |
| <code>[].ingredients[].type</code> | 选择物品、方块或数据类型。 |
| <code>[].output</code> | 完成后产出的物品或液体。 |
| <code>[].output.code</code> | 供游戏匹配的资源代码。 |
| <code>[].output.litres</code> | 每批液体用量（升）。 |
| <code>[].output.type</code> | 选择物品、方块或数据类型。 |
| <code>[].sealHours</code> | 密封所需游戏小时。 |

</details>

<details><summary>assets/cottageindustry/config/vatrecipes/leaflitter-tannin.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/cottageindustry/config/vatrecipes/leaflitter-tannin.json</code> | 大缸密封加工配方。ingredients 指定投料，sealHours 控制密封小时数，output 指定产物。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients</code> | 每批投料及数量。 |
| <code>[].ingredients[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].ingredients[].litres</code> | 每批液体用量（升）。 |
| <code>[].ingredients[].quantity</code> | 每批件数。 |
| <code>[].ingredients[].type</code> | 选择物品、方块或数据类型。 |
| <code>[].output</code> | 完成后产出的物品或液体。 |
| <code>[].output.code</code> | 供游戏匹配的资源代码。 |
| <code>[].output.litres</code> | 每批液体用量（升）。 |
| <code>[].output.type</code> | 选择物品、方块或数据类型。 |
| <code>[].sealHours</code> | 密封所需游戏小时。 |

</details>

<details><summary>assets/cottageindustry/config/weathering.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/cottageindustry/config/weathering.json</code> | stages 定义材料在风化架上经历的各个阶段。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>stages</code> | 风化阶段和转换顺序。 |
| <code>stages[].input</code> | 消耗的原液。 |
| <code>stages[].look</code> | 风化阶段对应的外观。 |
| <code>stages[].next</code> | 转换后进入的阶段。 |
| <code>stages[].rain</code> | 阶段变化的降雨条件。 |
| <code>stages[].textures</code> | 为各面或部件指定纹理。 |
| <code>stages[].textures.all</code> | 应用全部面的纹理。 |
| <code>stages[].textures.bark</code> | 树皮纹理。 |
| <code>stages[].textures.end</code> | 端面纹理。 |
| <code>stages[].textures.fringe</code> | 边缘纹理。 |
| <code>stages[].textures.north</code> | 北面纹理。 |
| <code>stages[].textures.rope</code> | 绳索纹理。 |
| <code>stages[].textures.side</code> | 侧面纹理。 |
| <code>stages[].textures.south</code> | 南面纹理。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/amicurrentlyinmichigan</code> | 玩家 | 检查当前位置是否符合 Motley 生长条件。 | <code>/amicurrentlyinmichigan</code> |

[配方与游戏内手册](/reference/recipes/cottageindustry)

[返回模组清单](/mods/)
<!-- generated:end -->
