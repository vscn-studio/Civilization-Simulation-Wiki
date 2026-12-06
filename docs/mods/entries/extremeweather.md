<!-- generated:start -->
# 极端天气

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Extreme Weather |
| 模组 ID | <code>extremeweather</code> |
| 模组版本 | 1.8.7 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

出发前用 `/exw status` 查看所在地点的降水与温度。暴风雪时先安排避风路线和住所，再清理入口积雪。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [extremeweather.json](/reference/configs/a438d1ee8b39) | 服务端 | DeepSnowEnabled 控制深雪，MaxSnowDepth 控制积雪深度。选择有降雪的测试位置，用 /exw status 核对天气。 |

### 世界创建与世界设置

创建世界时在自定义选项中选择下列值。表中列出安装包声明的默认值，已有世界读取自己的设置。

| 字段 | 类型 | 声明默认值 | 范围／选项 | 说明 |
| --- | --- | --- | --- | --- |
| <code>exwWeatherEvents</code> | Bool | <code>true</code> | — | 启用极端天气事件。 |
| <code>exwEventGraceDays</code> | DropDown | <code>7</code> | ["0", "1", "2", "3", "5", "7", "10", "14"] | 世界开始后暂缓事件多少天。 |
| <code>exwBlizzardEventChance</code> | DropDown | <code>1</code> | ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"] | 抽中暴雪的机会。 |
| <code>exwColdsnapEventChance</code> | DropDown | <code>3</code> | ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"] | 抽中寒潮的机会。 |
| <code>exwMonsoonEventChance</code> | DropDown | <code>1</code> | ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"] | 抽中季风的机会。 |
| <code>exwHeatwaveEventChance</code> | DropDown | <code>1</code> | ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"] | 抽中热浪的机会。 |
| <code>exwHurricaneFrequency</code> | DropDown | <code>half</code> | ["off", "half", "1", "2", "5", "10"] | 选择飓风出现的频率。 |
| <code>exwBlockDestruction</code> | Bool | <code>true</code> | — | 风暴可以破坏方块。 |
| <code>exwCropDamage</code> | Bool | <code>false</code> | — | 风暴可以损坏农作物。 |
| <code>exwPlankAging</code> | Bool | <code>true</code> | — | 天气能让木板老化。 |
| <code>exwDeepSnow</code> | Bool | <code>true</code> | — | 启用深雪。 |
| <code>exwMaxSnowDepth</code> | DropDown | <code>3</code> | ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"] | 积雪允许的最大深度。 |
| <code>exwWindShoveStrength</code> | DropDown | <code>18</code> | ["0", "2", "4", "6", "8", "10", "12", "14", "16", "18", "20", "22", "24", "26", "28", "30", "32", "34", "36", "38", "40", "42", "44", "46", "48", "50"] | 风对实体施加的推力。 |
| <code>exwMovementSlowdown</code> | Bool | <code>true</code> | — | 允许风雪降低移动速度。 |
| <code>exwWindItems</code> | Bool | <code>true</code> | — | 允许大风吹动掉落物。 |
| <code>exwAnimalStormEffects</code> | Bool | <code>true</code> | — | 使风暴影响动物。 |
| <code>exwModSounds</code> | Bool | <code>true</code> | — | 播放模组的天气音效。 |
| <code>exwModVolume</code> | DropDown | <code>100</code> | ["0", "5", "10", "15", "20", "25", "30", "35", "40", "45", "50", "55", "60", "65", "70", "75", "80", "85", "90", "95", "100"] | 天气音效的总音量。 |
| <code>exwSnowFlow</code> | Bool | <code>true</code> | — | 允许积雪流动。 |
| <code>exwSnowOnLeaves</code> | Bool | <code>true</code> | — | 允许树叶积雪。 |
| <code>exwSnowCatchUp</code> | Bool | <code>true</code> | — | 补算未加载时的积雪。 |
| <code>exwBlockDestructionWindThreshold</code> | IntRange | <code>130</code> | — | 触发方块破坏所需的风力。 |
| <code>exwHeatWaveTemp</code> | IntRange | <code>33</code> | — | 触发热浪的温度。 |
| <code>exwCanopySnowBlow</code> | Bool | <code>true</code> | — | 风能吹落树冠积雪。 |
| <code>exwAvalanches</code> | Bool | <code>true</code> | — | 允许发生雪崩。 |
| <code>exwStormSounds</code> | Bool | <code>true</code> | — | 播放风暴专用音效。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/game/config/weatherevents/supercell.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/supercell.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].lightning</code> | 闪电和雷鸣参数。 |
| <code>[].lightning.distantRate</code> | 远处雷电出现的频率。 |
| <code>[].lightning.lightningRate</code> | 闪电发生频率。 |
| <code>[].lightning.minTemperature</code> | 触发效果的最低温度。 |
| <code>[].lightning.nearRate</code> | 近处雷电出现的频率。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/torrential.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/torrential.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/drizzle.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/drizzle.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].precipitation</code> | 降水类型、强度与外观。 |
| <code>[].precipitation.baseIntensity</code> | 效果的基础强度。 |
| <code>[].precipitation.baseIntensity.avg</code> | 随机值的中心值。 |
| <code>[].precipitation.baseIntensity.var</code> | 随机值的波动幅度。 |
| <code>[].precipitation.particleSize</code> | 降水粒子尺寸。 |
| <code>[].precipitation.type</code> | 选择物品、方块或数据类型。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/duststorm.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/duststorm.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/fogbank.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/fogbank.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistDensity</code> | 低空薄雾浓度。 |
| <code>[].fog.mistDensity.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistDensity.var</code> | 随机值的波动幅度。 |
| <code>[].fog.mistYPos</code> | 薄雾层的垂直位置。 |
| <code>[].fog.mistYPos.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistYPos.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.mistYPos.var</code> | 随机值的波动幅度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

<details><summary>assets/game/config/weatherpatterns/hurricanesky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/hurricanesky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.locationalThickness.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].clouds.locationalThickness.frequencies</code> | 各层噪声的频率。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].precipitation</code> | 降水类型、强度与外观。 |
| <code>[].precipitation.baseIntensity</code> | 效果的基础强度。 |
| <code>[].precipitation.baseIntensity.avg</code> | 随机值的中心值。 |
| <code>[].precipitation.type</code> | 选择物品、方块或数据类型。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

<details><summary>assets/game/config/weatherpatterns/mackerelsky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/mackerelsky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.locationalThickness.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].clouds.locationalThickness.frequencies</code> | 各层噪声的频率。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].precipitation</code> | 降水类型、强度与外观。 |
| <code>[].precipitation.baseIntensity</code> | 效果的基础强度。 |
| <code>[].precipitation.baseIntensity.avg</code> | 随机值的中心值。 |
| <code>[].precipitation.type</code> | 选择物品、方块或数据类型。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

<details><summary>assets/game/config/weatherpatterns/squall.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/squall.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.locationalThickness.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].clouds.locationalThickness.frequencies</code> | 各层噪声的频率。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].precipitation</code> | 降水类型、强度与外观。 |
| <code>[].precipitation.baseIntensity</code> | 效果的基础强度。 |
| <code>[].precipitation.baseIntensity.avg</code> | 随机值的中心值。 |
| <code>[].precipitation.baseIntensity.var</code> | 随机值的波动幅度。 |
| <code>[].precipitation.particleSize</code> | 降水粒子尺寸。 |
| <code>[].precipitation.type</code> | 选择物品、方块或数据类型。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/sunshower.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/sunshower.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.baseThickness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.heightMul</code> | 高度倍率。 |
| <code>[].clouds.heightMul.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.locationalThickness.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].clouds.locationalThickness.frequencies</code> | 各层噪声的频率。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.opaqueness.var</code> | 随机值的波动幅度。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].description</code> | 显示给读者的说明。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.dist</code> | 抽取随机值的分布方式。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].precipitation</code> | 降水类型、强度与外观。 |
| <code>[].precipitation.baseIntensity</code> | 效果的基础强度。 |
| <code>[].precipitation.baseIntensity.avg</code> | 随机值的中心值。 |
| <code>[].precipitation.baseIntensity.var</code> | 随机值的波动幅度。 |
| <code>[].precipitation.particleSize</code> | 降水粒子尺寸。 |
| <code>[].precipitation.type</code> | 选择物品、方块或数据类型。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].sceneBrightness.var</code> | 随机值的波动幅度。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/windpatterns/hurricane.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/windpatterns/hurricane.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/zephyr.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].strengthNoise</code> | 为基础风力添加噪声。 |
| <code>[].strengthNoise.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].strengthNoise.frequencies</code> | 各层噪声的频率。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/exw status</code> | 玩家 | 查看当前降水及其温度。 | <code>/exw status</code> |
| <code>/exw list</code> | 玩家 | 列出可用天气、风与事件代码。 | <code>/exw list</code> |
| <code>/exw fixclocks</code> | controlserver | 清除天气历史，修复日历异常快进造成的积雪追算。 | <code>/exw fixclocks</code> |
| <code>/exw clearsnow [半径]</code> | controlserver，游戏内玩家 | 清除区域积雪和冰柱，默认 64 格，最大 512 格。 | <code>/exw clearsnow 8</code> |
| <code>/exwevent hurricane</code> | controlserver | 在世界中启动飓风天气事件。 | <code>/exwevent hurricane</code> |
| <code>/exwevent blizzard</code> | controlserver | 在世界中启动暴雪天气事件。 | <code>/exwevent blizzard</code> |
| <code>/exwevent monsoon</code> | controlserver | 在世界中启动季风天气事件。 | <code>/exwevent monsoon</code> |
| <code>/exwevent heatwave</code> | controlserver | 在世界中启动热浪天气事件。 | <code>/exwevent heatwave</code> |
| <code>/exwevent coldsnap</code> | controlserver | 在世界中启动寒潮天气事件。 | <code>/exwevent coldsnap</code> |
| <code>/exwevent sandstorm</code> | controlserver | 在世界中启动沙尘暴天气事件。 | <code>/exwevent sandstorm</code> |
| <code>/exwevent tornado</code> | controlserver | 在世界中启动龙卷风天气事件。 | <code>/exwevent tornado</code> |
| <code>/exwevent status</code> | controlserver | 查看当前事件。 | <code>/exwevent status</code> |
| <code>/exwevent stop</code> | controlserver | 结束正在进行的天气事件。 | <code>/exwevent stop</code> |
| <code>/exwperf report</code> | controlserver | 显示服务器自开始以来的性能统计。 | <code>/exwperf report</code> |
| <code>/exwperf window</code> | controlserver | 显示最近约十秒的性能报告。 | <code>/exwperf window</code> |
| <code>/exwperf watch</code> | controlserver | 切换是否持续输出最近时间窗的报告。 | <code>/exwperf watch</code> |
| <code>/exwperf reset</code> | controlserver | 将本端天气性能计数器清零。 | <code>/exwperf reset</code> |
| <code>.exwperf report</code> | 客户端 | 显示客户端自开始以来的性能统计。 | <code>.exwperf report</code> |
| <code>.exwperf window</code> | 客户端 | 显示最近约十秒的性能报告。 | <code>.exwperf window</code> |
| <code>.exwperf watch</code> | 客户端 | 切换是否持续输出最近时间窗的报告。 | <code>.exwperf watch</code> |
| <code>.exwperf reset</code> | 客户端 | 将本端天气性能计数器清零。 | <code>.exwperf reset</code> |
| <code>/exwsnowclutter [层级]</code> | controlserver，游戏内玩家 | 用 1–8 层覆盖目标方块，破坏积雪可恢复底层。 | <code>/exwsnowclutter 2</code> |
| <code>/exwtornado [大小] [强度]</code> | controlserver，游戏内玩家 | 在附近生成测试龙卷风。大小 0.5–5，强度 0–1。 | <code>/exwtornado 1 0.5</code> |
| <code>/exwperf</code> | controlserver | 显示本端累计的天气性能报告，等同 report。 | <code>/exwperf</code> |
| <code>.exwperf</code> | 客户端 | 显示本端累计的天气性能报告，等同 report。 | <code>.exwperf</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
