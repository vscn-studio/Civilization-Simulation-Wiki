<!-- generated:start -->
# 冰块利用：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>冰川冰（不融化） · glacierice</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 冰锯子<br><code>icesaw</code> | 未声明；按配方类型判定 | 工具 |
| 投入 P | 蓝冰<br><code>game:ice-glacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 冰川冰（不融化）<br><code>game:glacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SP
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 压实冰川冰（不融化）<br><code>game:packedglacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 冰川冰（不融化）<br><code>game:glacierice</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
P
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "SP",
    "width": 1,
    "height": 2,
    "recipeGroup": 1,
    "shapeless": false,
    "ingredients": {
      "S": {
        "type": "item",
        "code": "icesaw",
        "isTool": true
      },
      "P": {
        "type": "block",
        "code": "game:ice-glacier"
      }
    },
    "output": {
      "type": "block",
      "code": "game:glacierice"
    }
  },
  {
    "ingredientPattern": "P",
    "width": 1,
    "height": 1,
    "recipeGroup": 2,
    "ingredients": {
      "P": {
        "type": "block",
        "code": "game:packedglacierice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:glacierice",
      "quantity": 2
    }
  }
]
```

</details>

</details>

<details><summary>蓝冰 · ice-glacier</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 L | 湖冰<br><code>game:lakeice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蓝冰<br><code>game:ice-glacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
LL
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 致密蓝冰<br><code>game:ice-packedglacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蓝冰<br><code>game:ice-glacier</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
P
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 冰锯子<br><code>icesaw</code> | 未声明；按配方类型判定 | 工具 |
| 投入 P | 冰川冰（不融化）<br><code>game:glacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 蓝冰<br><code>game:ice-glacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SP
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "LL",
    "width": 2,
    "height": 1,
    "shapeless": false,
    "recipeGroup": 1,
    "ingredients": {
      "L": {
        "type": "block",
        "code": "game:lakeice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:ice-glacier"
    }
  },
  {
    "ingredientPattern": "P",
    "width": 1,
    "height": 1,
    "recipeGroup": 2,
    "ingredients": {
      "P": {
        "type": "block",
        "code": "game:ice-packedglacier"
      }
    },
    "output": {
      "type": "block",
      "code": "game:ice-glacier",
      "quantity": 2
    }
  },
  {
    "ingredientPattern": "SP",
    "width": 1,
    "height": 2,
    "recipeGroup": 1,
    "shapeless": false,
    "ingredients": {
      "S": {
        "type": "item",
        "code": "icesaw",
        "isTool": true
      },
      "P": {
        "type": "block",
        "code": "game:glacierice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:ice-glacier"
    }
  }
]
```

</details>

</details>

<details><summary>致密蓝冰 · ice-packedglacier</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 G | 蓝冰<br><code>game:ice-glacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 致密蓝冰<br><code>game:ice-packedglacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
GG
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 冰锯子<br><code>icesaw</code> | 未声明；按配方类型判定 | 工具 |
| 投入 P | 压实冰川冰（不融化）<br><code>game:packedglacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 致密蓝冰<br><code>game:ice-packedglacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SP
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "GG",
    "width": 2,
    "height": 1,
    "shapeless": false,
    "ingredients": {
      "G": {
        "type": "block",
        "code": "game:ice-glacier"
      }
    },
    "output": {
      "type": "block",
      "code": "game:ice-packedglacier"
    }
  },
  {
    "ingredientPattern": "SP",
    "width": 1,
    "height": 2,
    "recipeGroup": 1,
    "shapeless": false,
    "ingredients": {
      "S": {
        "type": "item",
        "code": "icesaw",
        "isTool": true
      },
      "P": {
        "type": "block",
        "code": "game:packedglacierice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:ice-packedglacier"
    }
  }
]
```

</details>

</details>

<details><summary>冰锯子 · icesaw</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 冰锯片<br><code>icesawblade</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 冰锯子<br><code>icesaw</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
S
B
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "S,B",
  "width": 1,
  "height": 2,
  "ingredients": {
    "S": {
      "type": "item",
      "code": "game:stick"
    },
    "B": {
      "type": "item",
      "code": "icesawblade"
    }
  },
  "output": {
    "type": "item",
    "code": "icesaw",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>冰锯片 · icesawblade</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 锤<br><code>tool-hammer</code> | 未声明；按配方类型判定 | 工具 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 投入 I | 致密蓝冰<br><code>game:ice-packedglacier</code> | 4 | 未声明附加限制 |
| 产物 | 冰锯片<br><code>icesawblade</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_H_
_C_
_I_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "_H_,_C_,_I_",
  "width": 3,
  "height": 3,
  "ingredients": {
    "H": {
      "type": "item",
      "tags": [
        "tool-hammer"
      ],
      "isTool": true
    },
    "C": {
      "type": "item",
      "tags": [
        "tool-chisel"
      ],
      "isTool": true
    },
    "I": {
      "type": "block",
      "code": "game:ice-packedglacier",
      "quantity": 4
    }
  },
  "output": {
    "type": "item",
    "code": "icesawblade",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>湖冰 · lakeice</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 蓝冰<br><code>game:ice-glacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 湖冰<br><code>game:lakeice</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
P
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 冰川冰（不融化）<br><code>game:glacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 湖冰<br><code>game:lakeice</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
P
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "P",
    "width": 1,
    "height": 1,
    "ingredients": {
      "P": {
        "type": "block",
        "code": "game:ice-glacier"
      }
    },
    "output": {
      "type": "block",
      "code": "game:lakeice",
      "quantity": 2
    }
  },
  {
    "ingredientPattern": "P",
    "width": 1,
    "height": 1,
    "ingredients": {
      "P": {
        "type": "block",
        "code": "game:glacierice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:lakeice",
      "quantity": 2
    }
  }
]
```

</details>

</details>

<details><summary>压实冰川冰（不融化） · packedglacierice</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 冰锯子<br><code>icesaw</code> | 未声明；按配方类型判定 | 工具 |
| 投入 P | 致密蓝冰<br><code>game:ice-packedglacier</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 压实冰川冰（不融化）<br><code>game:packedglacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
SP
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 G | 冰川冰（不融化）<br><code>game:glacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 压实冰川冰（不融化）<br><code>game:packedglacierice</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
GG
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "SP",
    "width": 1,
    "height": 2,
    "recipeGroup": 1,
    "shapeless": false,
    "ingredients": {
      "S": {
        "type": "item",
        "code": "icesaw",
        "isTool": true
      },
      "P": {
        "type": "block",
        "code": "game:ice-packedglacier"
      }
    },
    "output": {
      "type": "block",
      "code": "game:packedglacierice"
    }
  },
  {
    "ingredientPattern": "GG",
    "width": 2,
    "height": 1,
    "recipeGroup": 2,
    "shapeless": false,
    "ingredients": {
      "G": {
        "type": "block",
        "code": "game:glacierice"
      }
    },
    "output": {
      "type": "block",
      "code": "game:packedglacierice"
    }
  }
]
```

</details>

</details>
<!-- generated:end -->
