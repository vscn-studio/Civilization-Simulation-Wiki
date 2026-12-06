<!-- generated:start -->
# 双马耕犁

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Horse Plow |
| 模组 ID | <code>horseplow</code> |
| 模组版本 | 1.1.2 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

制作马犁，为两匹成年马分别戴上工作项圈。手持绳索先点一匹马，再点犁，第二匹马重复一次。就位后降下犁刀，驱动马匹直行耕地，掉头前抬刀。搬起犁需要一个空背包栏。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [horseplow.json](/reference/configs/7218dc22e2a7) | 服务端 | ForwardSpeedMultiplier 与 ReverseSpeedMultiplier 分别控制前进、后退速度。挂好两匹马后在同一块地上比较。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/horseplow/config/draftprofiles.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/horseplow/config/draftprofiles.json</code> | HitchWhitelist 指定可挂接动物，DefaultProfile 为默认牵引参数，EntityProfiles 按动物覆盖，TeamSpeedMode 决定两匹马的速度如何合并。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>DefaultProfile</code> | 未单独匹配时使用的牵引档案。 |
| <code>DefaultProfile.Enabled</code> | 是否启用此档案。 |
| <code>DefaultProfile.ForwardBlocksPerSecond</code> | 向前牵引的基础速度，格／秒。 |
| <code>DefaultProfile.Match</code> | 匹配的马匹实体代码。 |
| <code>DefaultProfile.Name</code> | 档案名称。 |
| <code>DefaultProfile.ReverseBlocksPerSecond</code> | 倒退牵引的基础速度，格／秒。 |
| <code>DefaultProfile.RopeAnchors</code> | 绳端相对模型的固定点。 |
| <code>DefaultProfile.RopeAnchors.LeftPrimary</code> | 左侧主绳端点。 |
| <code>DefaultProfile.RopeAnchors.LeftPrimary.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.RopeAnchors.LeftPrimary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.RopeAnchors.LeftPrimary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.RopeAnchors.LeftSecondary</code> | 左侧副绳端点。 |
| <code>DefaultProfile.RopeAnchors.LeftSecondary.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.RopeAnchors.LeftSecondary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.RopeAnchors.LeftSecondary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.RopeAnchors.RightPrimary</code> | 右侧主绳端点。 |
| <code>DefaultProfile.RopeAnchors.RightPrimary.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.RopeAnchors.RightPrimary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.RopeAnchors.RightPrimary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.RopeAnchors.RightSecondary</code> | 右侧副绳端点。 |
| <code>DefaultProfile.RopeAnchors.RightSecondary.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.RopeAnchors.RightSecondary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.RopeAnchors.RightSecondary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.WorkCollarTransform</code> | 项圈相对马匹的位置、旋转与大小。 |
| <code>DefaultProfile.WorkCollarTransform.RotationDegrees</code> | 项圈绕各轴旋转的角度。 |
| <code>DefaultProfile.WorkCollarTransform.RotationDegrees.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.WorkCollarTransform.RotationDegrees.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.WorkCollarTransform.RotationDegrees.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Scale</code> | 项圈显示大小倍率。 |
| <code>DefaultProfile.WorkCollarTransform.Scale.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Scale.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Scale.Z</code> | 坐标或变换的 Z 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Translation</code> | 项圈相对模型原点的位移。 |
| <code>DefaultProfile.WorkCollarTransform.Translation.X</code> | 坐标或变换的 X 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Translation.Y</code> | 坐标或变换的 Y 分量。 |
| <code>DefaultProfile.WorkCollarTransform.Translation.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles</code> | 按马种覆盖牵引档案。 |
| <code>EntityProfiles[].Enabled</code> | 是否启用此档案。 |
| <code>EntityProfiles[].ForwardBlocksPerSecond</code> | 向前牵引的基础速度，格／秒。 |
| <code>EntityProfiles[].Match</code> | 匹配的马匹实体代码。 |
| <code>EntityProfiles[].Name</code> | 档案名称。 |
| <code>EntityProfiles[].ReverseBlocksPerSecond</code> | 倒退牵引的基础速度，格／秒。 |
| <code>EntityProfiles[].RopeAnchors</code> | 绳端相对模型的固定点。 |
| <code>EntityProfiles[].RopeAnchors.LeftPrimary</code> | 左侧主绳端点。 |
| <code>EntityProfiles[].RopeAnchors.LeftPrimary.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].RopeAnchors.LeftPrimary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].RopeAnchors.LeftPrimary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].RopeAnchors.LeftSecondary</code> | 左侧副绳端点。 |
| <code>EntityProfiles[].RopeAnchors.LeftSecondary.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].RopeAnchors.LeftSecondary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].RopeAnchors.LeftSecondary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightPrimary</code> | 右侧主绳端点。 |
| <code>EntityProfiles[].RopeAnchors.RightPrimary.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightPrimary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightPrimary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightSecondary</code> | 右侧副绳端点。 |
| <code>EntityProfiles[].RopeAnchors.RightSecondary.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightSecondary.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].RopeAnchors.RightSecondary.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].WorkCollarTransform</code> | 项圈相对马匹的位置、旋转与大小。 |
| <code>EntityProfiles[].WorkCollarTransform.RotationDegrees</code> | 项圈绕各轴旋转的角度。 |
| <code>EntityProfiles[].WorkCollarTransform.RotationDegrees.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.RotationDegrees.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.RotationDegrees.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Scale</code> | 项圈显示大小倍率。 |
| <code>EntityProfiles[].WorkCollarTransform.Scale.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Scale.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Scale.Z</code> | 坐标或变换的 Z 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Translation</code> | 项圈相对模型原点的位移。 |
| <code>EntityProfiles[].WorkCollarTransform.Translation.X</code> | 坐标或变换的 X 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Translation.Y</code> | 坐标或变换的 Y 分量。 |
| <code>EntityProfiles[].WorkCollarTransform.Translation.Z</code> | 坐标或变换的 Z 分量。 |
| <code>HitchWhitelist</code> | 允许挂犁的动物实体代码或匹配式。 |
| <code>TeamSpeedMode</code> | 两马速度的合成方式，Average 取平均。 |

</details>

## 聊天指令 {#commands}

此版本未注册独立聊天指令。

[配方与游戏内手册](/reference/recipes/horseplow)

[返回模组清单](/mods/)
<!-- generated:end -->
