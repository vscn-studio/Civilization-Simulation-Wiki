<!-- generated:start -->
# 机械蝗虫组装：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>被控制的青铜蝗虫 · locust</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 烙铁<br><code>game:solderingiron</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 B | 蝗虫灯<br><code>craftablelocusts:parts-lamp</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:wrench-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：25 |
| 投入 D | 蝗虫肢体<br><code>craftablelocusts:parts-limbs</code> | 3 | 未声明附加限制 |
| 投入 E | 蝗虫内部零件<br><code>craftablelocusts:parts-guts</code> | 4 | 未声明附加限制 |
| 投入 F | 蝗虫头<br><code>craftablelocusts:parts-head</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 被控制的青铜蝗虫<br><code>game:creature-locust-bronze-hacked</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABC
DED
_F_
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 时空齿轮<br><code>game:gear-temporal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 破损的蝗虫<br><code>craftablelocusts:parts-corpse</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 被控制的青铜蝗虫<br><code>game:creature-locust-bronze-hacked</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 所需特性：tinkerer；网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ABC,DED,_F_",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:solderingiron",
        "isTool": true,
        "toolDurabilityCost": 20
      },
      "B": {
        "type": "item",
        "code": "craftablelocusts:parts-lamp"
      },
      "C": {
        "type": "item",
        "code": "game:wrench-*",
        "isTool": true,
        "toolDurabilityCost": 25
      },
      "D": {
        "type": "item",
        "code": "craftablelocusts:parts-limbs",
        "quantity": 3
      },
      "E": {
        "type": "item",
        "code": "craftablelocusts:parts-guts",
        "quantity": 4
      },
      "F": {
        "type": "item",
        "code": "craftablelocusts:parts-head"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "game:creature-locust-bronze-hacked"
    }
  },
  {
    "ingredientPattern": "A,B",
    "requiresTrait": "tinkerer",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:gear-temporal"
      },
      "B": {
        "type": "item",
        "code": "craftablelocusts:parts-corpse"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:creature-locust-bronze-hacked"
    }
  }
]
```

</details>

</details>

<details><summary>蝗虫肢体、蝗虫内部零件、蝗虫灯、蝗虫头、破损的蝗虫 · locustparts</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 蝗虫内部零件<br><code>craftablelocusts:parts-guts</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蝗虫肢体<br><code>craftablelocusts:parts-limbs</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 破损的蝗虫<br><code>craftablelocusts:parts-corpse</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蝗虫内部零件<br><code>craftablelocusts:parts-guts</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 时空齿轮<br><code>game:gear-temporal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 玻璃<br><code>game:glass-plain</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 蝗虫内部零件<br><code>craftablelocusts:parts-guts</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蝗虫灯<br><code>craftablelocusts:parts-lamp</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
C
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:chisel-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 B | 破损的蝗虫<br><code>craftablelocusts:parts-corpse</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蝗虫头<br><code>craftablelocusts:parts-head</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 时空齿轮<br><code>game:gear-temporal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 玻璃<br><code>game:glass-plain</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 金属零件<br><code>game:metal-parts</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 铁扳手<br><code>game:wrench-iron</code> | 未声明；按配方类型判定 | 工具；耐久消耗：50 |
| 投入 E | 金属废料<br><code>game:metal-scraps</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 破损的蝗虫<br><code>craftablelocusts:parts-corpse</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 所需特性：tinkerer；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AB_
_CD
_E_
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "craftablelocusts:parts-guts"
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "item",
      "code": "craftablelocusts:parts-limbs",
      "quantity": 2
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "craftablelocusts:parts-corpse"
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "item",
      "code": "craftablelocusts:parts-guts",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B,C",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:gear-temporal"
      },
      "B": {
        "type": "block",
        "code": "game:glass-plain"
      },
      "C": {
        "type": "item",
        "code": "craftablelocusts:parts-guts"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "item",
      "code": "craftablelocusts:parts-lamp"
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:chisel-*",
        "isTool": true,
        "toolDurabilityCost": 20
      },
      "B": {
        "type": "item",
        "code": "craftablelocusts:parts-corpse"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "craftablelocusts:parts-head",
      "quantity": 2
    }
  },
  {
    "ingredientPattern": "AB_,_CD,_E_",
    "requiresTrait": "tinkerer",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:gear-temporal"
      },
      "B": {
        "type": "block",
        "code": "game:glass-plain"
      },
      "C": {
        "type": "block",
        "code": "game:metal-parts"
      },
      "D": {
        "type": "item",
        "code": "game:wrench-iron",
        "isTool": true,
        "toolDurabilityCost": 50
      },
      "E": {
        "type": "block",
        "code": "game:metal-scraps"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "craftablelocusts:parts-corpse"
    }
  }
]
```

</details>

</details>
<!-- generated:end -->
