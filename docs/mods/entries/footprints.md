<!-- generated:start -->
# 足迹

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Footprints |
| 模组 ID | <code>footprints</code> |
| 模组版本 | 1.2.17 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

在可留下脚印的地面跟随移动的玩家或动物。若足迹不可见，先检查客户端绘制距离、透明度和服务器启用的地表材质。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [Footprints-Client.json](/reference/configs/9a90e1833644) | 客户端 | 调 FootprintOpacity 或 RenderDistance 后沿相同地面行走，比较清晰度与可见距离。 |
| [Footprints-Server.json](/reference/configs/12cb780c2ffb) | 服务端 | 用 AffectPlayer 和 AffectAnimals 分别控制玩家与动物足迹，再核对对应的保留时长。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/footprints/config/footprints/archosaur.json 等 10 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/footprints/config/footprints/archosaur.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/cats.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/dino.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/draconis.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/equus.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/fantasycreatures.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/fauna.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/medievalexpansionpatch.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/thecritterpack.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |
| <code>assets/footprints/config/footprints/vanilla.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].imageSizeHigh</code> | 高清图集的尺寸。 |
| <code>[].imageSizeLow</code> | 低清图集的尺寸。 |
| <code>[].sizeType</code> | 脚印的尺寸类型。 |
| <code>[].textureId</code> | 脚印纹理标识。 |
| <code>[].texturePathHigh</code> | 高分辨率纹理路径。 |
| <code>[].texturePathLow</code> | 低分辨率纹理路径。 |
| <code>[].uvsHigh</code> | 高清图集各脚印的取样坐标。 |
| <code>[].uvsLow</code> | 低清图集各脚印的取样坐标。 |

</details>

<details><summary>assets/footprints/config/footprints/playermodels.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/footprints/config/footprints/playermodels.json</code> | 指定该组生物的脚印。textureId 区分脚印，sizeType 选择尺寸，高低分辨率分别使用对应纹理、图像大小和 UV 坐标。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].imageSizeHigh</code> | 高清图集的尺寸。 |
| <code>[].imageSizeLow</code> | 低清图集的尺寸。 |
| <code>[].sizeType</code> | 脚印的尺寸类型。 |
| <code>[].targetModIds</code> | 适用的来源模组代码。 |
| <code>[].targetPlayerRaces</code> | 适用的玩家种族或模型。 |
| <code>[].textureId</code> | 脚印纹理标识。 |
| <code>[].texturePathHigh</code> | 高分辨率纹理路径。 |
| <code>[].texturePathLow</code> | 低分辨率纹理路径。 |
| <code>[].uvsHigh</code> | 高清图集各脚印的取样坐标。 |
| <code>[].uvsLow</code> | 低清图集各脚印的取样坐标。 |

</details>

<details><summary>assets/footprints/config/imm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/footprints/config/imm.json</code> | Configuration 声明供模组管理界面识别的配置入口。玩家选项与实际值见本页实例配置。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>Configuration</code> | 配置管理器显示的设置分组。 |
| <code>Configuration[].ConfigFile</code> | 实际读写的配置文件。 |
| <code>Configuration[].ConfigLabel</code> | 配置页签名称或翻译键。 |
| <code>Configuration[].ConfigSide</code> | 由客户端或服务端读取。 |
| <code>Configuration[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings</code> | 本组可编辑的控件。 |
| <code>Configuration[].Settings[].Description</code> | 控件帮助文字或翻译键。 |
| <code>Configuration[].Settings[].ElementType</code> | 列表元素类型。 |
| <code>Configuration[].Settings[].Label</code> | 控件的名称或翻译键。 |
| <code>Configuration[].Settings[].Map</code> | 关联到实例文件中的字段路径。 |
| <code>Configuration[].Settings[].Max</code> | 允许的最大值。 |
| <code>Configuration[].Settings[].Min</code> | 允许的最小值。 |
| <code>Configuration[].Settings[].Step</code> | 每次调整的步长。 |
| <code>Configuration[].Settings[].Type</code> | 输入值的数据类型。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
