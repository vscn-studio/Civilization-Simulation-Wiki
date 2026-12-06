<!-- generated:start -->
# naturalfertilizer-server.json

[Natural Fertilizer](/mods/entries/naturalfertilizer) · 服务端 · `ModConfig/naturalfertilizer-server.json`

ForbiddenDefecationBlocks 指定排除方块。与 Genelib 同用时可调整排泄间隔，再观察相同动物。

路径用 / 分隔，数组下标从 0 开始。

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/EnableDebugLogging</code> | boolean | <code>false</code> | 启用肥料模组调试日志。 |
| <code>/ForbiddenDefecationBlocks/0</code> | string | <code>"egg"</code> | 禁止动物排泄的方块代码。 |
| <code>/ForbiddenDefecationBlocks/1</code> | string | <code>"dung"</code> | 禁止动物排泄的方块代码。 |
| <code>/ForbiddenDefecationBlocks/2</code> | string | <code>"smallpoop"</code> | 禁止动物排泄的方块代码。 |
| <code>/ForbiddenDefecationBlocks/3</code> | string | <code>"manure"</code> | 禁止动物排泄的方块代码。 |
| <code>/EnableGenelibCompat</code> | boolean | <code>true</code> | 启用 Genelib 动物兼容。 |
| <code>/GenelibSatietyThreshold</code> | number | <code>-1.2</code> | 使用遗传模组动物规则时的饱食度门槛。 |
| <code>/GenelibMinDefecationDelayHours</code> | number | <code>18</code> | 遗传模组动物两次排泄之间的最短小时数。 |
| <code>/GenelibMaxDefecationDelayHours</code> | number | <code>28</code> | 遗传模组动物两次排泄之间的最长小时数。 |

[返回全部配置表](/admin/config-tables)
<!-- generated:end -->
