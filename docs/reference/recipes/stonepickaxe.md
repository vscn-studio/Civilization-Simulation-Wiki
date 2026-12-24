<!-- generated:start -->
# 石镐：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>变体材料（按代码匹配） · pickaxe-stone</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 T | 变体材料（按代码匹配）<br><code>stonepickaxe:stonepickaxehead-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>stonepickaxe:stpickaxe-{rock}</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
T	S
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "T\tS",
  "ingredients": {
    "T": {
      "type": "item",
      "code": "stonepickaxe:stonepickaxehead-*",
      "name": "rock"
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
    "code": "stonepickaxe:stpickaxe-{rock}",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · stone-pickaxehead</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>stonepickaxe:stonepickaxehead-{rock}</code> | 1 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:stone-*",
    "name": "rock",
    "allowedVariants": [
      "chert",
      "granite",
      "andesite",
      "basalt",
      "obsidian",
      "peridotite"
    ]
  },
  "pattern": [
    [
      "____##____",
      "____##____",
      "____##____",
      "____##____",
      "___####___",
      "___####___",
      "____##____",
      "____##____",
      "____##____",
      "____##____"
    ]
  ],
  "name": "Stone pickaxe head",
  "output": {
    "type": "item",
    "code": "stonepickaxe:stonepickaxehead-{rock}",
    "stacksize": 1
  }
}
```

</details>

</details>
<!-- generated:end -->
