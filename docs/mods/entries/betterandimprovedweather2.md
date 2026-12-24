<!-- generated:start -->
# 天气改进

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Better and Improved Weather Continued |
| 模组 ID | <code>betterandimprovedweather2</code> |
| 模组版本 | 2.0.5 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

在露天观察降水、风向和天空变化。旅行和露天作业前留意正在形成的天气，风暴到来时可先撤到有顶的休息点。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/game/config/weatherevents/01_dry_clear_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/01_dry_clear_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

<details><summary>assets/game/config/weatherevents/02_arctic_arid_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/02_arctic_arid_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/03_winter_snowfall_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/03_winter_snowfall_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/04_polar_blizzard_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/04_polar_blizzard_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/05_cool_arid_event.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/05_cool_arid_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/weatherevents/08_moderate_dry_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/06_autumn_drizzle_event.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/06_autumn_drizzle_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/weatherevents/09_moderate_everyday_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/07_cool_downpour_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/07_cool_downpour_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/10_summer_thunderstorm_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/10_summer_thunderstorm_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].lightning</code> | 闪电和雷鸣参数。 |
| <code>[].lightning.distantThunderRate</code> | 远雷发生频率。 |
| <code>[].lightning.lightningRate</code> | 闪电发生频率。 |
| <code>[].lightning.minTemperature</code> | 触发效果的最低温度。 |
| <code>[].lightning.nearThunderRate</code> | 近雷发生频率。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/11_desert_heat_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/11_desert_heat_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/12_savanna_shower_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/12_savanna_shower_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/13_tropical_monsoon_event.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/13_tropical_monsoon_event.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].lightning</code> | 闪电和雷鸣参数。 |
| <code>[].lightning.distantThunderRate</code> | 远雷发生频率。 |
| <code>[].lightning.lightningRate</code> | 闪电发生频率。 |
| <code>[].lightning.minTemperature</code> | 触发效果的最低温度。 |
| <code>[].lightning.nearThunderRate</code> | 近雷发生频率。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/14_dry_summer_thunder.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/14_dry_summer_thunder.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].lightning</code> | 闪电和雷鸣参数。 |
| <code>[].lightning.distantThunderRate</code> | 远雷发生频率。 |
| <code>[].lightning.lightningRate</code> | 闪电发生频率。 |
| <code>[].lightning.minTemperature</code> | 触发效果的最低温度。 |
| <code>[].lightning.nearThunderRate</code> | 近雷发生频率。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherevents/99_anomalies_events.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherevents/99_anomalies_events.json</code> | 定义此天气事件。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].lightning</code> | 闪电和雷鸣参数。 |
| <code>[].lightning.distantThunderRate</code> | 远雷发生频率。 |
| <code>[].lightning.lightningRate</code> | 闪电发生频率。 |
| <code>[].lightning.minTemperature</code> | 触发效果的最低温度。 |
| <code>[].lightning.nearThunderRate</code> | 近雷发生频率。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].particleSize</code> | 降水粒子尺寸。 |
| <code>[].particleSize.avg</code> | 随机值的中心值。 |
| <code>[].particleSize.var</code> | 随机值的波动幅度。 |
| <code>[].precType</code> | 选择降水种类。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].strength</code> | 风或降水的强度。 |
| <code>[].strength.avg</code> | 随机值的中心值。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/01_fair_sunshine_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/01_fair_sunshine_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/02_arctic_arid_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/02_arctic_arid_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/03_winter_snowfall_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/03_winter_snowfall_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/04_polar_blizzard_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/04_polar_blizzard_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/05_cool_arid_sky.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/05_cool_arid_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/weatherpatterns/08_moderate_dry_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/06_autumn_drizzle_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/06_autumn_drizzle_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistDensity</code> | 低空薄雾浓度。 |
| <code>[].fog.mistDensity.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistYPos</code> | 薄雾层的垂直位置。 |
| <code>[].fog.mistYPos.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistYPos.dist</code> | 抽取随机值的分布方式。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/07_cool_downpour_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/07_cool_downpour_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/09_moderate_everyday_sky.json 等 2 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/09_moderate_everyday_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/weatherpatterns/14_overcast_gloomy_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/10_summer_thunderstorm_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/10_summer_thunderstorm_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.undulatingCloudMode</code> | 启用起伏波状云。 |
| <code>[].clouds.undulatingCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/11_desert_heat_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/11_desert_heat_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/12_savanna_shower_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/12_savanna_shower_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/13_tropical_monsoon_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/13_tropical_monsoon_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.undulatingCloudMode</code> | 启用起伏波状云。 |
| <code>[].clouds.undulatingCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/15_cirrus_sunset_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/15_cirrus_sunset_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.thinCloudMode</code> | 启用薄云绘制。 |
| <code>[].clouds.thinCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/16_tropical_squall_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/16_tropical_squall_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/17_autumn_morning_mist_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/17_autumn_morning_mist_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistDensity</code> | 低空薄雾浓度。 |
| <code>[].fog.mistDensity.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistYPos</code> | 薄雾层的垂直位置。 |
| <code>[].fog.mistYPos.avg</code> | 随机值的中心值。 |
| <code>[].fog.mistYPos.dist</code> | 抽取随机值的分布方式。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/18_severe_heatwave_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/18_severe_heatwave_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/19_dry_summer_thunder_sky.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/19_dry_summer_thunder_sky.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/50_fog.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/50_fog.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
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
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/weatherpatterns/99_anomalies_patterns.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/weatherpatterns/99_anomalies_patterns.json</code> | 定义此云层、雾与降水组合。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].clouds</code> | 云层渲染参数。 |
| <code>[].clouds.baseThickness</code> | 基础云层厚度。 |
| <code>[].clouds.baseThickness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.brightness</code> | 云层或环境亮度。 |
| <code>[].clouds.brightness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.locationalThickness</code> | 云层厚度的局地差异。 |
| <code>[].clouds.opaqueness</code> | 云雾不透明度。 |
| <code>[].clouds.opaqueness.avg</code> | 随机值的中心值。 |
| <code>[].clouds.undulatingCloudMode</code> | 启用起伏波状云。 |
| <code>[].clouds.undulatingCloudMode.avg</code> | 随机值的中心值。 |
| <code>[].code</code> | 供游戏匹配的资源代码。 |
| <code>[].durationHours</code> | 天气持续的游戏小时。 |
| <code>[].durationHours.avg</code> | 随机值的中心值。 |
| <code>[].durationHours.dist</code> | 抽取随机值的分布方式。 |
| <code>[].durationHours.var</code> | 随机值的波动幅度。 |
| <code>[].fog</code> | 雾效参数。 |
| <code>[].fog.density</code> | 云雾密度。 |
| <code>[].fog.density.avg</code> | 随机值的中心值。 |
| <code>[].fog.density.var</code> | 随机值的波动幅度。 |
| <code>[].fog.fogBrightness</code> | 雾的亮度。 |
| <code>[].fog.fogBrightness.avg</code> | 随机值的中心值。 |
| <code>[].maxRain</code> | 适用的降雨上限。 |
| <code>[].maxTemp</code> | 允许出现的最高温度。 |
| <code>[].minRain</code> | 适用的降雨下限。 |
| <code>[].minTemp</code> | 允许出现的最低温度。 |
| <code>[].name</code> | 此项定义的名称。 |
| <code>[].rainRange</code> | 降雨条件的过渡范围。 |
| <code>[].sceneBrightness</code> | 天气生效时的场景亮度。 |
| <code>[].sceneBrightness.avg</code> | 随机值的中心值。 |
| <code>[].tempRange</code> | 温度条件的过渡范围。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |
| <code>[].weightFunction</code> | 随气候调整权重的函数。 |

</details>

<details><summary>assets/game/config/windpatterns/breezy_wind.json 等 6 个同结构文件</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/game/config/windpatterns/breezy_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/calm_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/gale_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/moderate_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/strong_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |
| <code>assets/game/config/windpatterns/violent_storm_wind.json</code> | 定义此风型。code 标识条目，weight 控制被选中的相对权重，durationHours 控制时长。根据该文件的 strength、clouds 或 strengthNoise 调整强度、云况或阵风。 |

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
| <code>[].strength.dist</code> | 抽取随机值的分布方式。 |
| <code>[].strength.var</code> | 随机值的波动幅度。 |
| <code>[].strengthNoise</code> | 为基础风力添加噪声。 |
| <code>[].strengthNoise.amplitudes</code> | 各层噪声的幅度。 |
| <code>[].strengthNoise.frequencies</code> | 各层噪声的频率。 |
| <code>[].weight</code> | 同条件下被选中的相对权重。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
