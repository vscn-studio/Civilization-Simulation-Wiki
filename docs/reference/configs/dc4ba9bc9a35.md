<!-- generated:start -->
# PrecisePickedUp.json

[精确拾取](/mods/entries/precisepickedup) · 共用 · `ModConfig/PrecisePickedUp.json`

ShowItemDescription 控制掉落物说明，AutoMerge 控制合并。在地上放两堆同类物品观察。

路径用 / 分隔，数组下标从 0 开始。

| 字段路径 | 类型 | 当前值 | 作用 |
| --- | --- | --- | --- |
| <code>/PickupConditions</code> | number | <code>1</code> | 拾取所需空手条件，0 要求右手为空，1 要求任一只手为空，2 不检查空手。 |
| <code>/CanAutoCollect</code> | boolean | <code>true</code> | 允许接触掉落物时自动收集。 |
| <code>/CanPlaceBlock</code> | boolean | <code>true</code> | 允许拾取交互同时兼容放置方块。 |
| <code>/ShowItemDescription</code> | boolean | <code>true</code> | 瞄准掉落物时显示物品说明。 |
| <code>/AutoMerge</code> | boolean | <code>true</code> | 允许相邻同类掉落物合并。 |
| <code>/MergeRange/X</code> | number | <code>1.5</code> | 掉落物相互合并的水平搜索范围。 |
| <code>/MergeRange/Y</code> | number | <code>0.2</code> | 掉落物相互合并的垂直搜索范围。 |
| <code>/MergeInterval</code> | number | <code>5</code> | 两次检查合并之间的间隔。 |
| <code>/RangePickup</code> | boolean | <code>true</code> | 允许拾取准星目标附近的掉落物。 |
| <code>/PickupRange/X</code> | number | <code>1.5</code> | 范围拾取的水平搜索距离。 |
| <code>/PickupRange/Y</code> | number | <code>0.2</code> | 范围拾取的垂直搜索距离。 |

[返回全部配置表](/admin/config-tables)
<!-- generated:end -->
