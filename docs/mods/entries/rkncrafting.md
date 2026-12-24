<!-- generated:start -->
# 制作系统

| 项目 | 内容 |
| --- | --- |
| 模组名称 | RKN Generic Crafting |
| 模组 ID | <code>rkncrafting</code> |
| 模组版本 | 1.4.7 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0、[资源补丁依赖库](/mods/entries/jsonpatcheslib) 1.5.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

备齐原料，拿起起始物品，按制作快捷键（默认左 Alt）进入场景内制作。根据制作面提示放入其余材料，等待动作结束再取成品。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [rkncrafting.json](/reference/configs/eabb573128de) | 服务端 | BaseCraftingTimeSeconds 控制基础制作时间，EnableBulkCrafting 允许批量制作。用同一配方计时，配套 _Comment 字段解释单位。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/rkncrafting/config/rkncrafting_animations.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/rkncrafting/config/rkncrafting_animations.json</code> | defaultAnimation 指定默认制作动作，toolCraftingAnimation 和 tagMatch 分别按工具及标签替换动作。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>defaultAnimation</code> | 普通制作默认播放的动作。 |
| <code>tagMatch</code> | 按主副手标签选动作。 |
| <code>tagMatch[].animationCode</code> | 动作的资源代码。 |
| <code>tagMatch[].offhandTags</code> | 副手物品需要的标签。 |
| <code>tagMatch[].primaryTags</code> | 主手物品需要的标签。 |
| <code>toolCraftingAnimation</code> | 使用工具时的动作映射。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/addcraft</code> | controlserver，游戏内玩家 | 用手持物品创建测试制作面。 | <code>/addcraft</code> |

[配方与游戏内手册](/reference/recipes/rkncrafting)

[返回模组清单](/mods/)
<!-- generated:end -->
