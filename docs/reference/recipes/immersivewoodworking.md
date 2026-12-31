<!-- generated:start -->
# 木工与树皮：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>堆肥土 · compost-bark</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-compost</code> | 8 | 未声明附加限制 |
| 投入 2 | 水<br><code>game:waterportion</code> | 2 升 | 未声明附加限制 |
| 产物 | 堆肥土<br><code>game:compost</code> | 1 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：480。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "compost",
    "sealHours": 480,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-compost"
        ],
        "quantity": 8
      },
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 2,
        "consumeLitres": 2
      }
    ],
    "output": {
      "type": "item",
      "code": "game:compost",
      "stackSize": 1
    }
  }
]
```

</details>

</details>

<details><summary>强单宁 · strongtannin-bark</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin</code> | 1 | 未声明附加限制 |
| 投入 2 | 弱单宁<br><code>game:weaktanninportion</code> | 1 升 | 未声明附加限制 |
| 产物 | 强单宁<br><code>game:strongtanninportion</code> | 1 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：72。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin-dry</code> | 1 | 未声明附加限制 |
| 投入 2 | 弱单宁<br><code>game:weaktanninportion</code> | 1 升 | 未声明附加限制 |
| 产物 | 强单宁<br><code>game:strongtanninportion</code> | 1 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：48。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin-crushed</code> | 1 | 未声明附加限制 |
| 投入 2 | 弱单宁<br><code>game:weaktanninportion</code> | 2 升 | 未声明附加限制 |
| 产物 | 强单宁<br><code>game:strongtanninportion</code> | 2 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：24。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "strongtannin-green",
    "sealHours": 72,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:weaktanninportion",
        "litres": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "game:strongtanninportion",
      "litres": 1
    }
  },
  {
    "code": "strongtannin-dry",
    "sealHours": 48,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin-dry"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:weaktanninportion",
        "litres": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "game:strongtanninportion",
      "litres": 1
    }
  },
  {
    "code": "strongtannin-crushed",
    "sealHours": 24,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin-crushed"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:weaktanninportion",
        "litres": 2
      }
    ],
    "output": {
      "type": "item",
      "code": "game:strongtanninportion",
      "litres": 2
    }
  }
]
```

</details>

</details>

<details><summary>弱单宁 · weaktannin-bark</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin</code> | 1 | 未声明附加限制 |
| 投入 2 | 水<br><code>game:waterportion</code> | 1 升 | 未声明附加限制 |
| 产物 | 弱单宁<br><code>game:weaktanninportion</code> | 1 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：72。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin-dry</code> | 1 | 未声明附加限制 |
| 投入 2 | 水<br><code>game:waterportion</code> | 1 升 | 未声明附加限制 |
| 产物 | 弱单宁<br><code>game:weaktanninportion</code> | 1 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：48。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 按标签匹配<br><code>bark-tannin-crushed</code> | 1 | 未声明附加限制 |
| 投入 2 | 水<br><code>game:waterportion</code> | 2 升 | 未声明附加限制 |
| 产物 | 弱单宁<br><code>game:weaktanninportion</code> | 2 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：24。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "weaktannin-green",
    "sealHours": 72,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "game:weaktanninportion",
      "litres": 1
    }
  },
  {
    "code": "weaktannin-dry",
    "sealHours": 48,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin-dry"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "game:weaktanninportion",
      "litres": 1
    }
  },
  {
    "code": "weaktannin-crushed",
    "sealHours": 24,
    "ingredients": [
      {
        "type": "item",
        "tags": [
          "bark-tannin-crushed"
        ],
        "quantity": 1
      },
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 2
      }
    ],
    "output": {
      "type": "item",
      "code": "game:weaktanninportion",
      "litres": 2
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · perforatedpot</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>immersivewoodworking:perforatedpot-{color}-raw</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:clay-*",
    "name": "color",
    "allowedVariants": [
      "blue",
      "fire",
      "red"
    ]
  },
  "pattern": [
    [
      "#######",
      "#_#_#_#",
      "#######",
      "#_#_#_#",
      "#######",
      "#_#_#_#",
      "#######"
    ],
    [
      "#######",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#######"
    ],
    [
      "#######",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#######"
    ],
    [
      "#######",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#######"
    ],
    [
      "#######",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#_____#",
      "#######"
    ],
    [
      "_______",
      "_#####_",
      "_#___#_",
      "_#___#_",
      "_#___#_",
      "_#####_",
      "_______"
    ]
  ],
  "name": "perforatedpot",
  "output": {
    "type": "block",
    "code": "immersivewoodworking:perforatedpot-{color}-raw"
  }
}
```

</details>

</details>

<details><summary>特殊配方 · barkbrew</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>water</code> | 未声明；按配方类型判定 | 最少数量：1；最多数量：1 |
| 投入 2 | 名称未汉化（见物品代码）<br><code>medicinalbark</code> | 未声明；按配方类型判定 | 最少数量：3；最多数量：3 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "barkbrew",
    "isFood": true,
    "perishableProps": {
      "type": "None",
      "freshHours": {
        "avg": 6
      },
      "transitionHours": {
        "avg": 0.01
      },
      "transitionRatio": 1,
      "transitionedStack": {
        "type": "item",
        "code": "game:rot"
      }
    },
    "shape": {
      "base": "game:block/food/meal/liquid"
    },
    "ingredients": [
      {
        "code": "water",
        "validStacks": [
          {
            "type": "item",
            "code": "game:waterportion",
            "shapeElement": "bowl/water"
          }
        ],
        "minQuantity": 1,
        "maxQuantity": 1,
        "portionSizeLitres": 1
      },
      {
        "code": "medicinalbark",
        "validStacks": [
          {
            "type": "item",
            "code": "immersivewoodworking:bark-medicinal",
            "stackSize": 2
          }
        ],
        "minQuantity": 3,
        "maxQuantity": 3
      }
    ],
    "cooksInto": {
      "type": "Item",
      "code": "immersivewoodworking:barkbrew",
      "quantity": 25
    }
  }
]
```

</details>

</details>

<details><summary>特殊配方 · resin-tar</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>tar</code> | 未声明；按配方类型判定 | 最少数量：1；最多数量：1 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>tar</code> | 未声明；按配方类型判定 | 最少数量：2；最多数量：2 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>tar</code> | 未声明；按配方类型判定 | 最少数量：3；最多数量：3 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>tar</code> | 未声明；按配方类型判定 | 最少数量：4；最多数量：4 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "resin-tar1",
    "isFood": false,
    "perishableProps": {
      "type": "None",
      "freshHours": {
        "avg": 48
      },
      "transitionHours": {
        "avg": 48
      },
      "transitionRatio": 1,
      "transitionedStack": {
        "type": "item",
        "code": "game:resin"
      }
    },
    "shape": {
      "base": "game:block/food/meal/liquid"
    },
    "ingredients": [
      {
        "code": "tar",
        "validStacks": [
          {
            "type": "item",
            "code": "immersivewoodworking:barktar"
          }
        ],
        "minQuantity": 1,
        "maxQuantity": 1
      }
    ],
    "cooksInto": {
      "type": "Item",
      "code": "game:resin",
      "quantity": 1
    }
  },
  {
    "code": "resin-tar2",
    "isFood": false,
    "perishableProps": {
      "type": "None",
      "freshHours": {
        "avg": 48
      },
      "transitionHours": {
        "avg": 48
      },
      "transitionRatio": 1,
      "transitionedStack": {
        "type": "item",
        "code": "game:resin"
      }
    },
    "shape": {
      "base": "game:block/food/meal/liquid"
    },
    "ingredients": [
      {
        "code": "tar",
        "validStacks": [
          {
            "type": "item",
            "code": "immersivewoodworking:barktar"
          }
        ],
        "minQuantity": 2,
        "maxQuantity": 2
      }
    ],
    "cooksInto": {
      "type": "Item",
      "code": "game:resin",
      "quantity": 2
    }
  },
  {
    "code": "resin-tar3",
    "isFood": false,
    "perishableProps": {
      "type": "None",
      "freshHours": {
        "avg": 48
      },
      "transitionHours": {
        "avg": 48
      },
      "transitionRatio": 1,
      "transitionedStack": {
        "type": "item",
        "code": "game:resin"
      }
    },
    "shape": {
      "base": "game:block/food/meal/liquid"
    },
    "ingredients": [
      {
        "code": "tar",
        "validStacks": [
          {
            "type": "item",
            "code": "immersivewoodworking:barktar"
          }
        ],
        "minQuantity": 3,
        "maxQuantity": 3
      }
    ],
    "cooksInto": {
      "type": "Item",
      "code": "game:resin",
      "quantity": 3
    }
  },
  {
    "code": "resin-tar4",
    "isFood": false,
    "perishableProps": {
      "type": "None",
      "freshHours": {
        "avg": 48
      },
      "transitionHours": {
        "avg": 48
      },
      "transitionRatio": 1,
      "transitionedStack": {
        "type": "item",
        "code": "game:resin"
      }
    },
    "shape": {
      "base": "game:block/food/meal/liquid"
    },
    "ingredients": [
      {
        "code": "tar",
        "validStacks": [
          {
            "type": "item",
            "code": "immersivewoodworking:barktar"
          }
        ],
        "minQuantity": 4,
        "maxQuantity": 4
      }
    ],
    "cooksInto": {
      "type": "Item",
      "code": "game:resin",
      "quantity": 4
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · barkspud</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 T | 剥皮铲头<br><code>barkspudhead-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>barkspud-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
T
S
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "T,S",
  "ingredients": {
    "T": {
      "type": "item",
      "code": "barkspudhead-*",
      "name": "metal"
    },
    "S": {
      "type": "item",
      "code": "game:stick"
    }
  },
  "width": 1,
  "height": 2,
  "output": {
    "type": "item",
    "code": "barkspud-{metal}",
    "quantity": 1,
    "recipeAttributes": {
      "applyquenchablebuffs": true
    }
  }
}
```

</details>

</details>

<details><summary>劈柴机摆臂 · chopper_arm</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 劈柴机摆臂<br><code>chopperarm</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
HN_
_P_
PSP
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "HN_,_P_,PSP",
  "ingredients": {
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*",
      "name": "metal"
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "chopperarm",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>劈柴机驱动 · chopper_drive</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 劈柴机驱动<br><code>chopperdrive</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
HPP
CPP
SN_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "HPP,CPP,SN_",
  "ingredients": {
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "C": {
      "type": "item",
      "tags": [
        "tool-chisel"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*",
      "name": "metal"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "chopperdrive",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · chopper_frame</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 名称未汉化（见物品代码）<br><code>chopper-frame-north</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BBB
BPB
SHS
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "BBB,BPB,SHS",
  "ingredients": {
    "B": {
      "type": "block",
      "code": "game:supportbeam-*",
      "name": "beam"
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "block",
    "code": "chopper-frame-north",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · chopper_head</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 D | 劈柴机斧头半块<br><code>chopperheadhalf-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>chopperhead-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_H_
_D_
_D_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "_H_,_D_,_D_",
  "ingredients": {
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "D": {
      "type": "item",
      "code": "chopperheadhalf-*",
      "name": "metal"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "chopperhead-{metal}",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>劈柴墩 · choppingblock</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 斧头<br><code>tool-axe</code> | 未声明；按配方类型判定 | 工具 |
| 投入 L | 名称未汉化（见物品代码）<br><code>game:log-placed-oak-ud</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 劈柴墩<br><code>choppingblock</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AL
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "AL",
  "ingredients": {
    "A": {
      "type": "item",
      "tags": [
        "tool-axe"
      ],
      "isTool": true
    },
    "L": {
      "type": "block",
      "code": "game:log-placed-oak-ud"
    }
  },
  "width": 2,
  "height": 1,
  "output": {
    "type": "block",
    "code": "choppingblock",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · claycovering-heads</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 T | 变体材料（按代码匹配）<br><code>*</code> | 未声明；按配方类型判定 | 允许变体：['pitsawblade-iron', 'pitsawblade-meteoriciron', 'pitsawblade-steel', 'barkspudhead-iron', 'barkspudhead-meteoriciron', 'barkspudhead-steel', 'maulhead-iron', 'maulhead-meteoriciron', 'maulhead-steel'] |
| 投入 C | 耐火粘土<br><code>game:clay-fire</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>{tool}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
TC
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "TC",
  "ingredients": {
    "T": {
      "type": "item",
      "code": "*",
      "name": "tool",
      "allowedVariants": [
        "pitsawblade-iron",
        "pitsawblade-meteoriciron",
        "pitsawblade-steel",
        "barkspudhead-iron",
        "barkspudhead-meteoriciron",
        "barkspudhead-steel",
        "maulhead-iron",
        "maulhead-meteoriciron",
        "maulhead-steel"
      ]
    },
    "C": {
      "type": "item",
      "code": "game:clay-fire"
    }
  },
  "name": "claycovering",
  "shapeless": true,
  "copyAttributesFrom": "T",
  "width": 2,
  "height": 1,
  "output": {
    "type": "item",
    "code": "{tool}",
    "attributes": {
      "clayCovered": true
    }
  }
}
```

</details>

</details>

<details><summary>剥皮机刀盘 · debarker_disc</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 剥皮机刀盘<br><code>debarkerdisc</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SNS
_H_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "SNS,_H_",
  "ingredients": {
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 2,
  "output": {
    "type": "item",
    "code": "debarkerdisc",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>剥皮机驱动 · debarker_drive</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 剥皮机驱动<br><code>debarkerdrive</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PCP
PSP
NH_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "PCP,PSP,NH_",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "C": {
      "type": "item",
      "tags": [
        "tool-chisel"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "debarkerdrive",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>剥皮机进料机构 · debarker_feed</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 剥皮机进料机构<br><code>debarkerfeed</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SPS
NHN
P_P
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "SPS,NHN,P_P",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "debarkerfeed",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · debarker_frame</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 名称未汉化（见物品代码）<br><code>debarker-frame-north</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BNB
PHP
BSB
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "BNB,PHP,BSB",
  "ingredients": {
    "B": {
      "type": "block",
      "code": "game:supportbeam-*",
      "name": "beam"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "S": {
      "type": "item",
      "code": "game:metalplate-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "block",
    "code": "debarker-frame-north",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · debarker_knife</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 K | 剥皮机刀片<br><code>debarkerknifeblank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 产物 | 变体材料（按代码匹配）<br><code>debarkerknife-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
KHK
K_K
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "KHK,K_K",
  "ingredients": {
    "K": {
      "type": "item",
      "code": "debarkerknifeblank-*",
      "name": "metal"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    }
  },
  "width": 3,
  "height": 2,
  "output": {
    "type": "item",
    "code": "debarkerknife-{metal}",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>树皮汤药亚麻布膏药、树皮汤药芦苇膏药、树皮汤药韧皮膏药 · poultice-bark</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 L | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 树皮汤药亚麻布膏药<br><code>game:poultice-linen-bark-medicinal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B
L
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 香蒲<br><code>game:cattailtops</code> | 2 | 未声明附加限制 |
| 产物 | 树皮汤药芦苇膏药<br><code>game:poultice-reed-bark-medicinal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B
C
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 纸莎草<br><code>game:papyrustops</code> | 2 | 未声明附加限制 |
| 产物 | 树皮汤药芦苇膏药<br><code>game:poultice-reed-bark-medicinal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B
P
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 韧皮<br><code>immersivewoodworking:bark-bast</code> | 2 | 未声明附加限制 |
| 产物 | 树皮汤药韧皮膏药<br><code>game:poultice-bast-bark-medicinal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B
F
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "B,L",
    "ingredients": {
      "B": {
        "type": "block",
        "code": "game:bowl-*-fired"
      },
      "L": {
        "type": "block",
        "code": "game:linen-*"
      }
    },
    "attributes": {
      "liquidContainerProps": {
        "requiresContent": {
          "type": "item",
          "code": "immersivewoodworking:barkbrew"
        },
        "requiresLitres": 0.25
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-linen-bark-medicinal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "B,C",
    "ingredients": {
      "B": {
        "type": "block",
        "code": "game:bowl-*-fired"
      },
      "C": {
        "type": "item",
        "code": "game:cattailtops",
        "quantity": 2
      }
    },
    "attributes": {
      "liquidContainerProps": {
        "requiresContent": {
          "type": "item",
          "code": "immersivewoodworking:barkbrew"
        },
        "requiresLitres": 0.25
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-reed-bark-medicinal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "B,P",
    "ingredients": {
      "B": {
        "type": "block",
        "code": "game:bowl-*-fired"
      },
      "P": {
        "type": "item",
        "code": "game:papyrustops",
        "quantity": 2
      }
    },
    "attributes": {
      "liquidContainerProps": {
        "requiresContent": {
          "type": "item",
          "code": "immersivewoodworking:barkbrew"
        },
        "requiresLitres": 0.25
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-reed-bark-medicinal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "B,F",
    "ingredients": {
      "B": {
        "type": "block",
        "code": "game:bowl-*-fired"
      },
      "F": {
        "type": "item",
        "code": "immersivewoodworking:bark-bast",
        "quantity": 2
      }
    },
    "attributes": {
      "liquidContainerProps": {
        "requiresContent": {
          "type": "item",
          "code": "immersivewoodworking:barkbrew"
        },
        "requiresLitres": 0.25
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-bast-bark-medicinal",
      "quantity": 4
    }
  }
]
```

</details>

</details>

<details><summary>蜂蜜硫磺韧皮膏药、马尾草韧皮膏药 · poultice-bast</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 硫磺粉<br><code>game:powder-sulfur</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 韧皮<br><code>immersivewoodworking:bark-bast</code> | 2 | 未声明附加限制 |
| 产物 | 蜂蜜硫磺韧皮膏药<br><code>game:poultice-bast-honey-sulfur</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SBS	_F_
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 名称未汉化（见物品代码）<br><code>game:flower-horsetail-free</code> | 4 | 未声明附加限制 |
| 投入 F | 韧皮<br><code>immersivewoodworking:bark-bast</code> | 2 | 未声明附加限制 |
| 产物 | 马尾草韧皮膏药<br><code>game:poultice-bast-horsetail</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
H	F
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "SBS\t_F_",
    "ingredients": {
      "S": {
        "type": "item",
        "code": "game:powder-sulfur"
      },
      "B": {
        "type": "block",
        "code": "game:bowl-*-fired"
      },
      "F": {
        "type": "item",
        "code": "immersivewoodworking:bark-bast",
        "quantity": 2
      }
    },
    "attributes": {
      "liquidContainerProps": {
        "requiresContent": {
          "type": "item",
          "code": "game:honeyportion"
        },
        "requiresLitres": 0.25
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-bast-honey-sulfur",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "H\tF",
    "ingredients": {
      "H": {
        "type": "block",
        "code": "game:flower-horsetail-free",
        "quantity": 4
      },
      "F": {
        "type": "item",
        "code": "immersivewoodworking:bark-bast",
        "quantity": 2
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "game:poultice-bast-horsetail",
      "quantity": 4
    }
  }
]
```

</details>

</details>

<details><summary>绳索捆 · rope-bast</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 树皮纤维<br><code>bark-fiber</code> | 2 | 未声明附加限制 |
| 产物 | 绳索捆<br><code>game:rope</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BBB
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "BBB",
  "ingredients": {
    "B": {
      "type": "item",
      "tags": [
        "bark-fiber"
      ],
      "quantity": 2
    }
  },
  "width": 3,
  "height": 1,
  "output": {
    "type": "item",
    "code": "game:rope",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>锯木架 · sawhorse</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 R | 绳索捆<br><code>game:rope</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 锯木架<br><code>sawhorse</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SRS
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "SRS",
  "ingredients": {
    "S": {
      "type": "item",
      "code": "game:stick"
    },
    "R": {
      "type": "item",
      "code": "game:rope"
    }
  },
  "width": 3,
  "height": 1,
  "output": {
    "type": "block",
    "code": "sawhorse",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · sawmill_blade</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>game:metalbit-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:sawblade-*</code> | 未声明；按配方类型判定 | 允许变体：['copper', 'tinbronze', 'bismuthbronze', 'blackbronze', 'gold', 'silver', 'iron', 'meteoriciron', 'steel'] |
| 产物 | 变体材料（按代码匹配）<br><code>sawmillblade-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BHB
SSS
B_B
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "BHB,SSS,B_B",
  "ingredients": {
    "B": {
      "type": "item",
      "code": "game:metalbit-*"
    },
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true
    },
    "S": {
      "type": "item",
      "code": "game:sawblade-*",
      "name": "metal",
      "allowedVariants": [
        "copper",
        "tinbronze",
        "bismuthbronze",
        "blackbronze",
        "gold",
        "silver",
        "iron",
        "meteoriciron",
        "steel"
      ]
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "sawmillblade-{metal}",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>锯木机滑架 · sawmill_carriage</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 W | 锯<br><code>tool-saw</code> | 未声明；按配方类型判定 | 工具 |
| 投入 R | 绳索捆<br><code>game:rope</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 生锈齿轮<br><code>game:gear-rusty</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 锯木机滑架<br><code>sawmillcarriage</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PWP
PRP
PGP
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "PWP,PRP,PGP",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "W": {
      "type": "item",
      "tags": [
        "tool-saw"
      ],
      "isTool": true
    },
    "R": {
      "type": "item",
      "code": "game:rope"
    },
    "G": {
      "type": "item",
      "code": "game:gear-rusty"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "sawmillcarriage",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>锯木机曲轴 · sawmill_crankshaft</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 锯木机曲轴<br><code>sawmillcrankshaft</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PNP
P_P
PNP
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "PNP,P_P,PNP",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*",
      "name": "metal"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "sawmillcrankshaft",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · sawmill_frame</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具；耐久消耗：0 |
| 投入 M | 树脂<br><code>game:resin</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>sawmill-frame-north</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
HMP
BBB
PMP
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "HMP,BBB,PMP",
  "ingredients": {
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true,
      "toolDurabilityCost": 0
    },
    "M": {
      "type": "item",
      "code": "game:resin"
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "B": {
      "type": "block",
      "code": "game:supportbeam-*",
      "name": "beam"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "block",
    "code": "sawmill-frame-north",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>锯木机进给杠杆 · sawmill_levers</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 L | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 锯木机进给杠杆<br><code>sawmilllevers</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PNP
_N_
_L_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "PNP,_N_,_L_",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*",
      "name": "metal"
    },
    "L": {
      "type": "item",
      "code": "game:metalplate-*",
      "name": "plate"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "sawmilllevers",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>锯框 · sawmill_sash</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 锯框<br><code>sawmillsash</code> | 1 | 未声明附加限制 |

**加工条件：** 配方开关：False；网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
NPN
P_P
NPN
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
  "ingredientPattern": "NPN,P_P,NPN",
  "ingredients": {
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*",
      "name": "metal"
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "sawmillsash",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · maul</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 劈木斧头<br><code>maulhead-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>maul-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
H
S
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "H,S",
    "ingredients": {
      "H": {
        "type": "item",
        "code": "maulhead-*",
        "name": "metal"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "maul-{metal}",
      "quantity": 1,
      "recipeAttributes": {
        "applyquenchablebuffs": true
      }
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · pitsaw</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 框锯条<br><code>pitsawblade-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>pitsaw-{metal}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B
S
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "B,S",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "pitsawblade-*",
        "name": "metal"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "pitsaw-{metal}",
      "quantity": 1,
      "recipeAttributes": {
        "applyquenchablebuffs": true
      }
    }
  }
]
```

</details>

</details>

<details><summary>特殊配方 · aca_boiledbark</summary>

此配方采用特殊结构，尚未生成材料摘要；请展开原始定义核对，不能把缺失摘要当作无材料配方。

<details><summary>技术说明：完整配方</summary>


```json
{
  "Ingredients": [
    {
      "type": "item",
      "code": "game:waterportion",
      "quantity": 100
    },
    {
      "type": "item",
      "code": "immersivewoodworking:bark-generic",
      "quantity": 1,
      "name": "wood"
    }
  ],
  "Simmering": {
    "meltingPoint": 100,
    "meltingDuration": 200,
    "smeltedRatio": 1,
    "smeltingType": "bake",
    "smeltedStack": {
      "type": "item",
      "code": "aculinaryartillery:bark-oak-boiled"
    },
    "requiresContainer": false
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · barkspudhead</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>barkspudhead-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "copper",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "gold",
      "silver",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_______######_",
      "_############_",
      "_______######_"
    ]
  ],
  "name": "barkspudhead",
  "code": "barkspudhead-{metal}",
  "output": {
    "type": "item",
    "code": "barkspudhead-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · chopperheadhalf</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>chopperheadhalf-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "copper",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "gold",
      "silver",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "__############__",
      "__############__",
      "__############__",
      "___##########___",
      "___##########___"
    ]
  ],
  "name": "chopperheadhalf",
  "code": "chopperheadhalf-{metal}",
  "output": {
    "type": "item",
    "code": "chopperheadhalf-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · debarkerknifeblank</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>debarkerknifeblank-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "copper",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "gold",
      "silver",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_##############_",
      "_##############_",
      "__############__"
    ]
  ],
  "name": "debarkerknifeblank",
  "code": "debarkerknifeblank-{metal}",
  "output": {
    "type": "item",
    "code": "debarkerknifeblank-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · maulhead</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>maulhead-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "copper",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "gold",
      "silver",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "###_______",
      "#########_",
      "##########",
      "##########",
      "##########",
      "#########_",
      "###_______"
    ],
    [
      "__________",
      "___#####__",
      "___######_",
      "___######_",
      "___######_",
      "___#####__",
      "__________"
    ]
  ],
  "name": "maulhead",
  "code": "maulhead-{metal}",
  "output": {
    "type": "item",
    "code": "maulhead-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · pitsawblade</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>pitsawblade-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "copper",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "gold",
      "silver",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_##############_",
      "################",
      "################",
      "_#_#_#_#_#_#_#__"
    ]
  ],
  "name": "pitsawblade",
  "code": "pitsawblade-{metal}",
  "output": {
    "type": "item",
    "code": "pitsawblade-{metal}"
  }
}
```

</details>

</details>
<!-- generated:end -->
