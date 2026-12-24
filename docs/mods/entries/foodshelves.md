<!-- generated:start -->
# 食物架

| 项目 | 内容 |
| --- | --- |
| 模组名称 | FoodShelves |
| 模组 ID | <code>foodshelves</code> |
| 模组版本 | 3.1.1 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

选择与食材匹配的架子、桶架或冷藏器具，放入食物后查看其保鲜时间。冰和相应冷藏加成按服务端规则结算。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [FoodShelvesClient.json](/reference/configs/54b797e026e2) | 客户端 | 调 ShowBarrelLabel 后重新查看桶架上的标签。 |
| [FoodShelvesServer.json](/reference/configs/7e23314a1f33) | 服务端 | 用 GlobalPerishMultiplier 调整变质倍率，IceMeltRate 调冰融化速度。比较同一架子与食物的保鲜提示。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/foodshelves/config/restrictions/barrels/barrelrack.json 等 23 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/restrictions/barrels/barrelrack.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/barrels/firkinrack.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/barrels/tunrack.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/baskets/eggbasket.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/baskets/fruitbasket.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/baskets/mushroombasket.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/coolers/fruitcooler.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/coolers/meatfreezer.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/general/coolingonly.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/general/fooduniversal.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/general/holderuniversal.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/glassware/seedbins.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/other/buckethook.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/other/ceilingrack.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/other/floursack.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/other/jarstand.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/other/pumpkincase.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/barshelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/breadshelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/eggshelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/pieshelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/seedshelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |
| <code>assets/foodshelves/config/restrictions/shelves/sushishelf.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>CollectibleCodes</code> | 这种储具接受的物品代码。 |
| <code>CollectibleTypes</code> | 可收纳的物品类别。 |

</details>

<details><summary>assets/foodshelves/config/restrictions/baskets/vegetablebasket.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/restrictions/baskets/vegetablebasket.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>GroupingCodes</code> | 归入同一摆放组的物品。 |

</details>

<details><summary>assets/foodshelves/config/restrictions/general/liquidystuff.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/restrictions/general/liquidystuff.json</code> | 规定这类储具可收纳哪些物品。CollectibleTypes 按类型筛选，CollectibleCodes 按代码允许，带 BlacklistedCodes 的储具还会排除指定代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>BlacklistedCodes</code> | 排除的物品代码。 |
| <code>CollectibleCodes</code> | 这种储具接受的物品代码。 |
| <code>CollectibleTypes</code> | 可收纳的物品类别。 |

</details>

<details><summary>assets/foodshelves/config/transformations/baskets/eggbasket.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/baskets/eggbasket.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |
| <code>assets/foodshelves/config/transformations/baskets/mushroombasket.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |

</details>

<details><summary>assets/foodshelves/config/transformations/baskets/fruitbasket.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/baskets/fruitbasket.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |
| <code>*.translation</code> | 相对参考点的位移。 |
| <code>*.translation.x</code> | 向量 X 分量。 |
| <code>*.translation.y</code> | 向量 Y 分量。 |
| <code>*.translation.z</code> | 向量 Z 分量。 |

</details>

<details><summary>assets/foodshelves/config/transformations/baskets/vegetablebasket.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/baskets/vegetablebasket.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.rotation</code> | 绕各轴旋转的角度。 |
| <code>*.rotation.x</code> | 向量 X 分量。 |
| <code>*.rotation.y</code> | 向量 Y 分量。 |
| <code>*.rotation.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |
| <code>*.scaleXYZ</code> | 三个轴分别缩放的倍率。 |
| <code>*.scaleXYZ.x</code> | 向量 X 分量。 |
| <code>*.scaleXYZ.y</code> | 向量 Y 分量。 |
| <code>*.scaleXYZ.z</code> | 向量 Z 分量。 |
| <code>*.scalexyz</code> | 三个轴分别缩放的倍率。 |
| <code>*.scalexyz.x</code> | 向量 X 分量。 |
| <code>*.scalexyz.y</code> | 向量 Y 分量。 |
| <code>*.scalexyz.z</code> | 向量 Z 分量。 |
| <code>*.translation</code> | 相对参考点的位移。 |
| <code>*.translation.x</code> | 向量 X 分量。 |
| <code>*.translation.y</code> | 向量 Y 分量。 |
| <code>*.translation.z</code> | 向量 Z 分量。 |

</details>

<details><summary>assets/foodshelves/config/transformations/general/fooduniversal.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/general/fooduniversal.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |
| <code>assets/foodshelves/config/transformations/general/holderuniversal.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.rotation</code> | 绕各轴旋转的角度。 |
| <code>*.rotation.x</code> | 向量 X 分量。 |
| <code>*.rotation.y</code> | 向量 Y 分量。 |
| <code>*.rotation.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |
| <code>*.scalexyz</code> | 三个轴分别缩放的倍率。 |
| <code>*.scalexyz.x</code> | 向量 X 分量。 |
| <code>*.scalexyz.y</code> | 向量 Y 分量。 |
| <code>*.scalexyz.z</code> | 向量 Z 分量。 |
| <code>*.translation</code> | 相对参考点的位移。 |
| <code>*.translation.x</code> | 向量 X 分量。 |
| <code>*.translation.y</code> | 向量 Y 分量。 |
| <code>*.translation.z</code> | 向量 Z 分量。 |

</details>

<details><summary>assets/foodshelves/config/transformations/shelves/barshelf.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/shelves/barshelf.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.rotation</code> | 绕各轴旋转的角度。 |
| <code>*.rotation.x</code> | 向量 X 分量。 |
| <code>*.rotation.y</code> | 向量 Y 分量。 |
| <code>*.rotation.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |
| <code>*.translation</code> | 相对参考点的位移。 |
| <code>*.translation.x</code> | 向量 X 分量。 |
| <code>*.translation.y</code> | 向量 Y 分量。 |
| <code>*.translation.z</code> | 向量 Z 分量。 |

</details>

<details><summary>assets/foodshelves/config/transformations/shelves/breadshelf.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/foodshelves/config/transformations/shelves/breadshelf.json</code> | 按物品代码设置其摆在这种储具上的位置、旋转和缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>*</code> | 按这里匹配的代码选择对应定义。 |
| <code>*.origin</code> | 模型变换中心。 |
| <code>*.origin.x</code> | 向量 X 分量。 |
| <code>*.origin.y</code> | 向量 Y 分量。 |
| <code>*.origin.z</code> | 向量 Z 分量。 |
| <code>*.rotation</code> | 绕各轴旋转的角度。 |
| <code>*.rotation.x</code> | 向量 X 分量。 |
| <code>*.rotation.y</code> | 向量 Y 分量。 |
| <code>*.rotation.z</code> | 向量 Z 分量。 |
| <code>*.scale</code> | 模型尺寸倍率。 |
| <code>*.scalexyz</code> | 三个轴分别缩放的倍率。 |
| <code>*.scalexyz.x</code> | 向量 X 分量。 |
| <code>*.scalexyz.y</code> | 向量 Y 分量。 |
| <code>*.scalexyz.z</code> | 向量 Z 分量。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/foodshelves)

[返回模组清单](/mods/)
<!-- generated:end -->
