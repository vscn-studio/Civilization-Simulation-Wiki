<!-- generated:start -->
# 绘画画布

| 项目 | 内容 |
| --- | --- |
| 模组名称 | VintageCanvas |
| 模组 ID | <code>vintagecanvas</code> |
| 模组版本 | 1.4.5 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 交易、社交与创作 |

## 使用教程 {#guide}

放置画布，用画具和颜料作画。想保存成图时，对准已完成的画作输入 `.vcexport`，到截图目录取出图片。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [VintageCanvasConfig.json](/reference/configs/a580ea3c23ef) | 服务端 | PaintDepletion 控制颜料消耗，PixelsPerPaintUnit 控制每单位颜料可画的像素。相同画布上比较。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vintagecanvas/config/characterclasses.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vintagecanvas/config/characterclasses.json</code> | 注册角色职业，enabled 决定是否启用，traits 指定特质，gear 指定初始装备。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].enabled</code> | 决定是否加载这条定义。 |
| <code>[].gear</code> | 职业的初始装备。 |
| <code>[].gear[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].gear[].type</code> | 选择物品、方块或数据类型。 |
| <code>[].traits</code> | 职业获得的特质代码。 |

</details>

<details><summary>assets/vintagecanvas/config/traits.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vintagecanvas/config/traits.json</code> | 按 code 注册特质，type 区分类型，attributes 给出施加到角色的属性修正。 |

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
| <code>.vcexport</code> | 客户端 | 将准星指向的画作导出到截图目录。 | <code>.vcexport</code> |

[配方与游戏内手册](/reference/recipes/vintagecanvas)

[返回模组清单](/mods/)
<!-- generated:end -->
