<!-- generated:start -->
# 玩家搬运

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Carried |
| 模组 ID | <code>carried</code> |
| 模组版本 | 2.4.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 |
| 玩法分类 | 交通、地图与搬运 |

## 使用教程 {#guide}

按模组提供的玩家搬运交互抱起或放下其他玩家。先在安全、平坦的位置和同意参与的队友测试，确认双方可以正常移动和脱离搬运状态。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/carried/config/carryanimations/bridal.json 等 4 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carryanimations/bridal.json</code> | 定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。 |
| <code>assets/carried/config/carryanimations/buddy.json</code> | 定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。 |
| <code>assets/carried/config/carryanimations/firefighter.json</code> | 定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。 |
| <code>assets/carried/config/carryanimations/piggyback.json</code> | 定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].keyframes[].elements</code> | 此帧中需要调整姿态的骨骼部件。 |
| <code>[].keyframes[].elements.Head</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.Head.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.Head.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.Head.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmL</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.LowerArmL.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmL.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmL.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmR</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.LowerArmR.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmR.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerArmR.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootL</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.LowerFootL.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootL.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootL.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootR</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.LowerFootR.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootR.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerFootR.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerTorso</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.LowerTorso.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerTorso.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.LowerTorso.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.Neck</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.Neck.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.Neck.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.Neck.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmL</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperArmL.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmL.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmL.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmR</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperArmR.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmR.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperArmR.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootL</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperFootL.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootL.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootL.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootR</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperFootR.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootR.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperFootR.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperTorso</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperTorso.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperTorso.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperTorso.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].frame</code> | 关键姿态所在的动画帧序号。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].onActivityStopped</code> | 动作停止后使用的过渡方式。 |
| <code>[].onAnimationEnd</code> | 动画到达末帧后的播放方式。 |
| <code>[].quantityframes</code> | 该动作片段包含的动画帧数。 |

</details>

<details><summary>assets/carried/config/carryanimations/handhold.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carryanimations/handhold.json</code> | 定义玩家搬运动作的动画代码、关键帧、骨骼姿态和结束方式。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].keyframes[].elements</code> | 此帧中需要调整姿态的骨骼部件。 |
| <code>[].keyframes[].elements.UpperTorso</code> | 此骨骼部件在该关键帧中的姿态参数。 |
| <code>[].keyframes[].elements.UpperTorso.rotationX</code> | 绕 X 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperTorso.rotationY</code> | 绕 Y 轴旋转的角度。 |
| <code>[].keyframes[].elements.UpperTorso.rotationZ</code> | 绕 Z 轴旋转的角度。 |
| <code>[].keyframes[].frame</code> | 关键姿态所在的动画帧序号。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].onActivityStopped</code> | 动作停止后使用的过渡方式。 |
| <code>[].onAnimationEnd</code> | 动画到达末帧后的播放方式。 |
| <code>[].quantityframes</code> | 该动作片段包含的动画帧数。 |

</details>

<details><summary>assets/carried/config/carrytypes/bridal.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carrytypes/bridal.json</code> | 定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].anchorForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].carriedAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carriedIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierWalkAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].eyeForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeHeight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeLeft</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].sideBySide</code> | 搬运时两名玩家是否并排站位。 |
| <code>[].sizeProfiles</code> | 按被搬运玩家体型调整座位、锚点和姿势的配置组。 |
| <code>[].sizeProfiles[].poses</code> | 该体型比例下搬运者与被搬运者的骨骼姿势覆盖。 |
| <code>[].sizeProfiles[].poses.carried</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.Head</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.Neck</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperTorso</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.Head</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].sizeRatio</code> | 该组姿势适用的体型比例。 |
| <code>[].sizeProfiles[].values</code> | 该体型比例下的位置、视点和摆动参数。 |
| <code>[].sizeProfiles[].values.anchorforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeheight</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeleft</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.swaypivot</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].swayPivot</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |

</details>

<details><summary>assets/carried/config/carrytypes/buddy.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carrytypes/buddy.json</code> | 定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].carriedAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carriedIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierWalkAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].eyeForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeHeight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeLeft</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].sideBySide</code> | 搬运时两名玩家是否并排站位。 |
| <code>[].sizeProfiles</code> | 按被搬运玩家体型调整座位、锚点和姿势的配置组。 |
| <code>[].sizeProfiles[].poses</code> | 该体型比例下搬运者与被搬运者的骨骼姿势覆盖。 |
| <code>[].sizeProfiles[].poses.carried</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].sizeRatio</code> | 该组姿势适用的体型比例。 |
| <code>[].sizeProfiles[].values</code> | 该体型比例下的位置、视点和摆动参数。 |
| <code>[].sizeProfiles[].values.anchorforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeheight</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeleft</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.swaypivot</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |

</details>

<details><summary>assets/carried/config/carrytypes/firefighter.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carrytypes/firefighter.json</code> | 定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].anchorForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].carriedAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carriedIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierWalkAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].eyeForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeHeight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeLeft</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].sideBySide</code> | 搬运时两名玩家是否并排站位。 |
| <code>[].sizeProfiles</code> | 按被搬运玩家体型调整座位、锚点和姿势的配置组。 |
| <code>[].sizeProfiles[].poses</code> | 该体型比例下搬运者与被搬运者的骨骼姿势覆盖。 |
| <code>[].sizeProfiles[].poses.carried</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerTorso</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperTorso</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].sizeRatio</code> | 该组姿势适用的体型比例。 |
| <code>[].sizeProfiles[].values</code> | 该体型比例下的位置、视点和摆动参数。 |
| <code>[].sizeProfiles[].values.anchorforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeheight</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeleft</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.swaypivot</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].swayPivot</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |

</details>

<details><summary>assets/carried/config/carrytypes/handhold.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carrytypes/handhold.json</code> | 定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].carriedAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carriedIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierWalkAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].handHold</code> | 此姿势使用牵手站位。 |
| <code>[].seatForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].sideBySide</code> | 搬运时两名玩家是否并排站位。 |
| <code>[].sizeProfiles</code> | 按被搬运玩家体型调整座位、锚点和姿势的配置组。 |
| <code>[].sizeProfiles[].poses</code> | 该体型比例下搬运者与被搬运者的骨骼姿势覆盖。 |
| <code>[].sizeProfiles[].poses.carried</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].sizeRatio</code> | 该组姿势适用的体型比例。 |
| <code>[].sizeProfiles[].values</code> | 该体型比例下的位置、视点和摆动参数。 |
| <code>[].sizeProfiles[].values.anchorforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeheight</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeleft</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.swaypivot</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |

</details>

<details><summary>assets/carried/config/carrytypes/piggyback.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/carried/config/carrytypes/piggyback.json</code> | 定义一种玩家搬运姿势使用的动画、位置偏移、视点和体型适配参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].anchorForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].anchorUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].carriedAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carriedIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierIdleAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].carrierWalkAnim</code> | 该搬运姿势对应的行走或静止动画代码。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].eyeForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeHeight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].eyeLeft</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatForward</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatRight</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].seatUp</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |
| <code>[].sideBySide</code> | 搬运时两名玩家是否并排站位。 |
| <code>[].sizeProfiles</code> | 按被搬运玩家体型调整座位、锚点和姿势的配置组。 |
| <code>[].sizeProfiles[].poses</code> | 该体型比例下搬运者与被搬运者的骨骼姿势覆盖。 |
| <code>[].sizeProfiles[].poses.carried</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.Head</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.LowerFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperFootR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carried.UpperTorso</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.Head</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.LowerArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmL</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperArmR</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].poses.carrier.UpperTorso</code> | 此骨骼部件的姿势变换参数。 |
| <code>[].sizeProfiles[].sizeRatio</code> | 该组姿势适用的体型比例。 |
| <code>[].sizeProfiles[].values</code> | 该体型比例下的位置、视点和摆动参数。 |
| <code>[].sizeProfiles[].values.anchorforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.anchorup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeheight</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.eyeleft</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatforward</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatright</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.seatup</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].sizeProfiles[].values.swaypivot</code> | 此体型比例下搬运位置或视点参数的覆盖值。 |
| <code>[].swayPivot</code> | 搬运姿势中玩家座位、锚点或视点相对模型的偏移。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
