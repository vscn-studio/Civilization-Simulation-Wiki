<!-- generated:start -->
# 背负搬运

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Carry On |
| 模组 ID | <code>carryon</code> |
| 模组版本 | 2.0.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0、[搬运依赖库](/mods/entries/carryonlib) 1.0.0 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

腾空双手，对准允许搬运的箱子或桶，按搬运交互提示举起。先在附近放下确认内容物，再尝试背负或装车。可在按键设置中修改快速放下键。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [CarryOnConfig.json](/reference/configs/a6f19371500e) | 服务端 | 在 Carryables 中选择允许搬运的对象，CarryablesOnBack 控制背负。保存后运行 /carryon-reload，用空箱试举。 |
| <code>CarryOnClientConfig.json</code>（本实例未生成） | 客户端 | 用 .carryon gui show 查看栏位，通过 .carryon gui set L1 hands 设定双手图标位置，调整后用 .carryon gui bg show 检查背景。 |

### CarryOnClientConfig.json

| 字段 | 默认值或计量基准 | 作用 |
| --- | --- | --- |
| <code>ConfigVersion</code> | 由模组填写 | 用来识别客户端配置版本。 |
| <code>HandsAnchor</code> | L1 | 双手栏位的锚点，可用 L1–L3、R1–R3 或 None。 |
| <code>BackAnchor</code> | R1 | 背部栏位的锚点，None 隐藏。 |
| <code>AnchorBackgroundEnabled</code> | false | 显示搬运栏位背景。 |
| <code>AnchorBackgroundColor</code> | #E4C4A6 | 背景的十六进制颜色。 |
| <code>AnchorBackgroundAlpha</code> | 0.4 | 背景不透明度，0 透明，1 不透明。 |
| <code>AnchorBorderEnabled</code> | false | 显示栏位边框。 |
| <code>AnchorBorderColor</code> | #45372D | 边框颜色。 |
| <code>AnchorBorderAlpha</code> | 0.75 | 边框不透明度。 |
| <code>IconHighlightEnabled</code> | false | 显示物品图标高亮。 |
| <code>IconHighlightColor</code> | #FFFFFF | 高亮颜色。 |
| <code>IconHighlightAlpha</code> | 0.8 | 高亮不透明度。 |
| <code>RenderAttachedBlocks</code> | true | 绘制货物上附着的方块。 |
| <code>CaptureAttachedWallSigns</code> | true | 搬起时收取附着的壁牌。 |
| <code>IconTextureMode</code> | Standalone | 选择 HUD 图标纹理，枚举值为 Standalone、Atlas、StandaloneFallback、Disabled。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/carryon/config/transformtemplates/carry-bag.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-bag.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>itemPoseGroups</code> | 物品代码到持握姿态组的映射。 |
| <code>itemPoseGroups.*</code> | 键为匹配的物品代码，值为该物品采用的持握姿态组名。 |
| <code>matchesItemCodes</code> | 应用模板的物品代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].origin</code> | 模型变换中心。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-barrel.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-barrel.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-chest-compact.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-chest-compact.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-chest.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-chest.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-crate.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-crate.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.appends[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-displaycase.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-displaycase.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].alphaTestBlend</code> | 混合绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].alphaTestOpaque</code> | 不透明绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].cullFaces</code> | 剔除背向观察者的面。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].renderPass</code> | 选择绘制阶段。 |
| <code>transformGroups.*[].cullFaces</code> | 剔除背向观察者的面。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].renderPass</code> | 选择绘制阶段。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-flowerpot.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-flowerpot.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.appends[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-planter.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-planter.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.appends[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-reedchest.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-reedchest.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-resonator.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-resonator.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].cullFaces</code> | 剔除背向观察者的面。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-storagevessel-planter.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-storagevessel-planter.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-storagevessel.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-storagevessel.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-trunk.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-trunk.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translationX</code> | 沿 X 轴的位移。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].originZ</code> | 变换中心的纵深。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/carry-vat-planter.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/carry-vat-planter.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.appends[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].scaleZ</code> | Z 轴的缩放倍率。 |
| <code>transformGroups.*.overrides[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*.overrides[].translationZ</code> | 沿 Z 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*[].rotation</code> | 绕各轴旋转的角度。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translation</code> | 相对参考点的位移。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/plants-large.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/plants-large.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].alphaTestBlend</code> | 混合绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].alphaTestOpaque</code> | 不透明绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].climateTintMap</code> | 气候着色图。 |
| <code>transformGroups.*.overrides[].cullFaces</code> | 剔除背向观察者的面。 |
| <code>transformGroups.*.overrides[].enabled</code> | 决定是否加载这条定义。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.overrides[].originY</code> | 变换中心的垂直坐标。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].seasonalTintMap</code> | 季节着色图。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

<details><summary>assets/carryon/config/transformtemplates/plants-small.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carryon/config/transformtemplates/plants-small.json</code> | 设置该类货物的搬运姿态。匹配式决定适用方块或物品，transformGroups 控制模型的位置、旋转与缩放。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>transformGroups</code> | 不同手持和背负姿态的变换。 |
| <code>transformGroups.*</code> | 按这里匹配的代码选择对应定义。 |
| <code>transformGroups.*.appends</code> | 追加到父姿态的部件变换。 |
| <code>transformGroups.*.appends[].climateTintMap</code> | 气候着色图。 |
| <code>transformGroups.*.appends[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.appends[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.appends[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.appends[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*.extends</code> | 要继承的姿态组。 |
| <code>transformGroups.*.overrides</code> | 替换父姿态的变换。 |
| <code>transformGroups.*.overrides[].alphaTestBlend</code> | 混合绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].alphaTestOpaque</code> | 不透明绘制时的透明像素阈值。 |
| <code>transformGroups.*.overrides[].climateTintMap</code> | 气候着色图。 |
| <code>transformGroups.*.overrides[].cullFaces</code> | 剔除背向观察者的面。 |
| <code>transformGroups.*.overrides[].enabled</code> | 决定是否加载这条定义。 |
| <code>transformGroups.*.overrides[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*.overrides[].item</code> | 用于绘制附件的物品。 |
| <code>transformGroups.*.overrides[].originY</code> | 变换中心的垂直坐标。 |
| <code>transformGroups.*.overrides[].rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>transformGroups.*.overrides[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*.overrides[].seasonalTintMap</code> | 季节着色图。 |
| <code>transformGroups.*.overrides[].translationY</code> | 沿 Y 轴的位移。 |
| <code>transformGroups.*[].id</code> | 供其他条目引用的标识。 |
| <code>transformGroups.*[].scale</code> | 模型尺寸倍率。 |
| <code>transformGroups.*[].translationY</code> | 沿 Y 轴的位移。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/carryon-reload</code> | controlserver | 从磁盘重读搬运规则。 | <code>/carryon-reload</code> |
| <code>/carryon-recover [半径]</code> | controlserver，游戏内玩家 | 修复损坏的附着货物。半径为 0 时处理所有已加载实体。 | <code>/carryon-recover 8</code> |
| <code>.carryon gui show</code> | 客户端 | 显示双手和背部栏位的锚点与外观。 | <code>.carryon gui show</code> |
| <code>.carryon gui reset</code> | 客户端 | 将搬运栏位及外观恢复为默认。 | <code>.carryon gui reset</code> |
| <code>.carryon gui set &lt;锚点&gt; &lt;栏位&gt;</code> | 客户端 | 把 hands（双手）或 back（背部）分配到 L1–L3、R1–R3 中的锚点，clear 清除该锚点。 | <code>.carryon gui set L1 hands</code> |
| <code>.carryon gui bg enable</code> | 客户端 | 开启栏位背景。 | <code>.carryon gui bg enable</code> |
| <code>.carryon gui bg disable</code> | 客户端 | 关闭栏位背景。 | <code>.carryon gui bg disable</code> |
| <code>.carryon gui bg show</code> | 客户端 | 查看当前 HUD 背景开关、颜色与不透明度。 | <code>.carryon gui bg show</code> |
| <code>.carryon gui bg reset</code> | 客户端 | 恢复默认的栏位背景。 | <code>.carryon gui bg reset</code> |
| <code>.carryon gui border enable</code> | 客户端 | 开启栏位边框。 | <code>.carryon gui border enable</code> |
| <code>.carryon gui border disable</code> | 客户端 | 关闭栏位边框。 | <code>.carryon gui border disable</code> |
| <code>.carryon gui border show</code> | 客户端 | 查看设置中的栏位边框。 | <code>.carryon gui border show</code> |
| <code>.carryon gui border reset</code> | 客户端 | 恢复默认的栏位边框。 | <code>.carryon gui border reset</code> |
| <code>.carryon gui highlight enable</code> | 客户端 | 开启图标高亮。 | <code>.carryon gui highlight enable</code> |
| <code>.carryon gui highlight disable</code> | 客户端 | 关闭图标高亮。 | <code>.carryon gui highlight disable</code> |
| <code>.carryon gui highlight show</code> | 客户端 | 查看设置中的图标高亮。 | <code>.carryon gui highlight show</code> |
| <code>.carryon gui highlight reset</code> | 客户端 | 恢复默认的图标高亮。 | <code>.carryon gui highlight reset</code> |
| <code>.carryon gui bg color &lt;十六进制颜色&gt;</code> | 客户端 | 设置背景色值。 | <code>.carryon gui bg color #E4C4A6</code> |
| <code>.carryon gui border color &lt;十六进制颜色&gt;</code> | 客户端 | 设置边框色值。 | <code>.carryon gui border color #E4C4A6</code> |
| <code>.carryon gui highlight color &lt;十六进制颜色&gt;</code> | 客户端 | 设置高亮色值。 | <code>.carryon gui highlight color #E4C4A6</code> |
| <code>.carryon gui bg alpha &lt;0–1&gt;</code> | 客户端 | 设置背景不透明度，0 透明，1 不透明。 | <code>.carryon gui bg alpha 0.5</code> |
| <code>.carryon gui border alpha &lt;0–1&gt;</code> | 客户端 | 设置边框不透明度，0 透明，1 不透明。 | <code>.carryon gui border alpha 0.5</code> |
| <code>.carryon gui highlight alpha &lt;0–1&gt;</code> | 客户端 | 设置高亮不透明度，0 透明，1 不透明。 | <code>.carryon gui highlight alpha 0.5</code> |
| <code>.carryon attachedRender [true&#124;false]</code> | 客户端 | 切换附着标牌渲染。 | <code>.carryon attachedRender true</code> |
| <code>.carryon attachedPickup [true&#124;false]</code> | 客户端 | 切换搬起方块时是否收取墙上标牌。 | <code>.carryon attachedPickup true</code> |
| <code>.carryon iconmode [Standalone&#124;Atlas&#124;StandaloneFallback&#124;Disabled]</code> | 客户端 | 省略参数显示当前模式，填写枚举名后保存。Standalone 使用独立纹理，Atlas 使用图集，StandaloneFallback 使用备用独立纹理，Disabled 停用。 | <code>.carryon iconmode Standalone</code> |
| <code>.packadj setid &lt;ID&gt;</code> | 客户端 | 在搬运姿态编辑器中指定当前变换 ID。 | <code>.packadj setid chest</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
