<!-- generated:start -->
# 制陶轮：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：陶轮使用指南


[handbooksearch://potterswheel] 陶轮

手持黏土，按住 shift 并按rightmouse选择配方。选好后，手持黏土按rightmouse即可塑形。

空手按住 shift 并按rightmouse，可从陶轮上取回黏土。

从下方接入机械动力可使塑形速度翻倍，仍需手动操作陶轮（未经测试）。

若想更贴近实际制陶过程，可将 hideMultiOutputRecipes 设为 true，仅允许每次制作一件成品的配方。默认值为 false。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>名称未汉化（见物品代码） · potterswheel</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 变体材料（按代码匹配）<br><code>game:hammer-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：15 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:polishedrockslab-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:chisel-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:rock-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>potterswheel-ns</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_S
HP
CB
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "_S,HP,CB",
  "ingredients": {
    "H": {
      "type": "item",
      "code": "game:hammer-*",
      "isTool": true,
      "toolDurabilityCost": 15
    },
    "S": {
      "type": "block",
      "code": "game:polishedrockslab-*"
    },
    "C": {
      "type": "item",
      "code": "game:chisel-*",
      "isTool": true,
      "toolDurabilityCost": 20
    },
    "P": {
      "type": "item",
      "code": "game:plank-*",
      "quantity": 2
    },
    "B": {
      "type": "block",
      "code": "game:rock-*"
    }
  },
  "width": 2,
  "height": 3,
  "output": {
    "type": "block",
    "code": "potterswheel-ns",
    "quantity": 1
  }
}
```

</details>

</details>
<!-- generated:end -->
