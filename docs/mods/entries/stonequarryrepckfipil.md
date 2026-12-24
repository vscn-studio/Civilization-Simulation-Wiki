<!-- generated:start -->
# 采石工艺

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Stone Quarry |
| 模组 ID | <code>stonequarryrepckfipil</code> |
| 模组版本 | 3.6.3 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

在目标岩面布置采石楔，按工具提示敲击以分离石板。装运前查看石板内的岩石块数，较大的石板可用车辆搬走。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [stonequarry.json](/reference/configs/57798956a0c2) | 服务端 | SlabInteractionTime 调整石板交互时间，EnablePlugDurability 控制楔子耐久。用同材质楔子在一块测试岩面验证。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/stonequarry/config/rockdata.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/stonequarry/config/rockdata.json</code> | 按岩种对应原岩、裂纹岩、石料、抛光石、砖、砾石和沙的物品或方块代码。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].crackedrock</code> | 裂纹岩石方块代码。 |
| <code>[].gravel</code> | 该岩种对应的砾石。 |
| <code>[].rock</code> | 原岩方块代码。 |
| <code>[].rockpolished</code> | 抛光石方块代码。 |
| <code>[].sand</code> | 该岩种对应的沙。 |
| <code>[].stone</code> | 散石物品代码。 |
| <code>[].stonebrick</code> | 该岩种制成的石砖。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/stonequarryrepckfipil)

[返回模组清单](/mods/)
<!-- generated:end -->
