<!-- generated:start -->
# 鸟群与迁徙

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Flocks |
| 模组 ID | <code>flocks</code> |
| 模组版本 | 0.22.3 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.7 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

清晨和傍晚在开阔地观察乌鸦，在湖岸寻找水鸟。乌鸦会袭扰农田，本实例启用作物袭扰，稻草人保护半径为 15 格。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [flocks-server.json](/reference/configs/883bed44ffc5) | 服务端 | 在同一湖岸检查常驻雁群数量，另用稻草人测试护田范围。 |
| [flocks.json](/reference/configs/88153a288edd) | 客户端 | 调节鸟群鸣叫音量，在同一迁徙季节比较。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/flocks/config/flocks-species/crane.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/crane.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>autumnEnd</code> | 秋季活动窗口在年度周期中的终点。 |
| <code>autumnStart</code> | 秋季活动窗口在年度周期中的起点。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>springEnd</code> | 春季活动窗口在年度周期中的终点。 |
| <code>springStart</code> | 春季活动窗口在年度周期中的起点。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |

</details>

<details><summary>assets/flocks/config/flocks-species/crow.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/crow.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>arriveInFlocks</code> | 决定是否以群体方式抵达并落地。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>habitat</code> | 该鸟类使用的栖息环境类别。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |
| <code>yearRound</code> | 全年都可活动，不受迁徙季节窗口限制。 |

</details>

<details><summary>assets/flocks/config/flocks-species/eagle.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/eagle.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>arriveInFlocks</code> | 决定是否以群体方式抵达并落地。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>habitat</code> | 该鸟类使用的栖息环境类别。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |

</details>

<details><summary>assets/flocks/config/flocks-species/goose.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/goose.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>autumnEnd</code> | 秋季活动窗口在年度周期中的终点。 |
| <code>autumnStart</code> | 秋季活动窗口在年度周期中的起点。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>springEnd</code> | 春季活动窗口在年度周期中的终点。 |
| <code>springStart</code> | 春季活动窗口在年度周期中的起点。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |

</details>

<details><summary>assets/flocks/config/flocks-species/gull.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/gull.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>arriveInFlocks</code> | 决定是否以群体方式抵达并落地。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>habitat</code> | 该鸟类使用的栖息环境类别。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>minLakeSize</code> | 生成地点所需的最小湖泊尺度。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>warinessFactor</code> | 影响鸟类受惊距离或警觉程度的倍率。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |
| <code>yearRound</code> | 全年都可活动，不受迁徙季节窗口限制。 |

</details>

<details><summary>assets/flocks/config/flocks-species/heron.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/heron.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>arriveInFlocks</code> | 决定是否以群体方式抵达并落地。 |
| <code>autumnEnd</code> | 秋季活动窗口在年度周期中的终点。 |
| <code>autumnStart</code> | 秋季活动窗口在年度周期中的起点。 |
| <code>autumnWeight</code> | 秋季迁徙活动的生成权重。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>habitat</code> | 该鸟类使用的栖息环境类别。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>minLakeSize</code> | 生成地点所需的最小湖泊尺度。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>springEnd</code> | 春季活动窗口在年度周期中的终点。 |
| <code>springStart</code> | 春季活动窗口在年度周期中的起点。 |
| <code>springWeight</code> | 春季迁徙活动的生成权重。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |

</details>

<details><summary>assets/flocks/config/flocks-species/mallard.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/mallard.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>autumnEnd</code> | 秋季活动窗口在年度周期中的终点。 |
| <code>autumnStart</code> | 秋季活动窗口在年度周期中的起点。 |
| <code>autumnWeight</code> | 秋季迁徙活动的生成权重。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>hours</code> | 一天中允许活动的小时范围。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>minLakeSize</code> | 生成地点所需的最小湖泊尺度。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>springEnd</code> | 春季活动窗口在年度周期中的终点。 |
| <code>springStart</code> | 春季活动窗口在年度周期中的起点。 |
| <code>springWeight</code> | 春季迁徙活动的生成权重。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |

</details>

<details><summary>assets/flocks/config/flocks-species/owl.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/flocks/config/flocks-species/owl.json</code> | 定义一种鸟类的鸟群飞行、季节活动、鸣叫和落地参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>altitudeMax</code> | 飞行高度范围的上限。 |
| <code>altitudeMin</code> | 飞行高度范围的下限。 |
| <code>arriveInFlocks</code> | 决定是否以群体方式抵达并落地。 |
| <code>blendSeconds</code> | 飞行动画阶段之间的混合时间。 |
| <code>callGapMax</code> | 连续鸣叫间隔时间的上限。 |
| <code>callGapMin</code> | 连续鸣叫间隔时间的下限。 |
| <code>callSound</code> | 鸟群鸣叫使用的声音资源。 |
| <code>callVariants</code> | 鸣叫可选声音变体的数量。 |
| <code>code</code> | 供游戏匹配的资源代码。 |
| <code>countMax</code> | 每群个体数量的上限。 |
| <code>countMin</code> | 每群个体数量的下限。 |
| <code>flapBeatsMax</code> | 振翅阶段拍数的上限。 |
| <code>flapBeatsMin</code> | 振翅阶段拍数的下限。 |
| <code>flapSeconds</code> | 一次振翅阶段的持续时间。 |
| <code>habitat</code> | 该鸟类使用的栖息环境类别。 |
| <code>landedEntity</code> | 鸟群落地后生成的实体代码。 |
| <code>landingMax</code> | 落地鸟群个体数量的上限。 |
| <code>landingMin</code> | 落地鸟群个体数量的下限。 |
| <code>loose</code> | 采用较松散的鸟群队形。 |
| <code>maxFlocksPerDay</code> | 每日生成鸟群的数量上限。 |
| <code>name</code> | 此项定义的名称。 |
| <code>shapes[].flap</code> | 飞行动画中振翅阶段使用的动画名称。 |
| <code>shapes[].name</code> | 此项定义的名称。 |
| <code>shapes[].shape</code> | 引用的模型。 |
| <code>shapes[].soar</code> | 飞行动画中滑翔阶段使用的动画名称。 |
| <code>sizeFromEntity</code> | 使用指定实体的模型尺寸确定鸟群体型。 |
| <code>soarLoopsMax</code> | 滑翔阶段循环次数的上限。 |
| <code>soarLoopsMin</code> | 滑翔阶段循环次数的下限。 |
| <code>soarSeconds</code> | 一次滑翔阶段的持续时间。 |
| <code>speedMax</code> | 飞行速度随机范围的上限。 |
| <code>speedMin</code> | 飞行速度随机范围的下限。 |
| <code>wingspan</code> | 鸟群飞行队形使用的翼展尺度。 |
| <code>yearRound</code> | 全年都可活动，不受迁徙季节窗口限制。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/flocks)

[返回模组清单](/mods/)
<!-- generated:end -->
