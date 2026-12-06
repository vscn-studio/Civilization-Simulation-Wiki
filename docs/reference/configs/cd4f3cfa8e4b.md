<!-- generated:start -->
# dynamicseasonaltemperature.json

[Dynamic Seasonal Temperature](/mods/entries/dynamicseasonaltemperature) · 服务端 · `ModConfig/dynamicseasonaltemperature.json`

区分赤道与极地的冷暖幅度。修改后在同一地点运行 /dst offset 和 /dst forecast 核对温差与展望。

路径用 / 分隔，数组下标从 0 开始。

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/Enabled</code> | boolean | <code>true</code> | 启用随月份和纬度变化的温差。 |
| <code>/EquatorWarmAmplitude</code> | number | <code>10</code> | 赤道地区正向温差的幅度。 |
| <code>/EquatorColdAmplitude</code> | number | <code>10</code> | 赤道地区负向温差的幅度。 |
| <code>/PoleWarmAmplitude</code> | number | <code>20</code> | 极地区域正向温差的幅度。 |
| <code>/PoleColdAmplitude</code> | number | <code>40</code> | 极地区域负向温差的幅度。 |
| <code>/PerTickStepMaxDegrees</code> | number | <code>2</code> | 单次更新允许改变的最大温度。 |
| <code>/TickLengthDays</code> | number | <code>1</code> | 两次温差更新之间的游戏日数。 |
| <code>/ReversionGain</code> | number | <code>0.35</code> | 将异常温度拉回基准的力度。 |
| <code>/HistoricallyThreshold</code> | number | <code>0.66</code> | 将当天偏差标记为历史异常所需的阈值。 |
| <code>/ForecastHistoricallyThreshold</code> | number | <code>0.33</code> | 预报中标记历史异常所需的温差阈值。 |
| <code>/RandomSeedOffset</code> | number | <code>88301</code> | 叠加到随机种子的偏移量，用于改变同世界的温差序列。 |

[返回全部配置表](/admin/config-tables)
<!-- generated:end -->
