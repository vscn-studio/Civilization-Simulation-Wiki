<!-- generated:start -->
# 麻醉箭：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>麻醉提取液、变体材料（按代码匹配） · tranquilizer</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 变体材料（按代码匹配）<br><code>game:mushroom-*-normal</code> | 1 | 允许变体：['flyagaric', 'deathcap', 'earthball', 'elfinsaddle', 'jackolantern', 'devilbolete', 'laughingjim', 'foolsconecap', 'sickener'] |
| 投入 2 | 水<br><code>game:waterportion</code> | 2 升 | 未声明附加限制 |
| 产物 | 麻醉提取液<br><code>tranqarrows:tranqextractportion</code> | 2 升 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：48。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 变体材料（按代码匹配）<br><code>game:arrow-*</code> | 1 | 允许变体：['crude', 'flint', 'obsidian', 'bone', 'copper', 'tinbronze', 'bismuthbronze', 'blackbronze', 'gold', 'silver', 'iron', 'meteoriciron', 'steel'] |
| 投入 2 | 麻醉提取液<br><code>tranqarrows:tranqextractportion</code> | 0.5 升 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>tranqarrows:arrow-tranq-{material}</code> | 1 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "tranqextract",
    "sealHours": 48,
    "ingredients": [
      {
        "type": "block",
        "code": "game:mushroom-*-normal",
        "name": "mushroom",
        "quantity": 1,
        "allowedVariants": [
          "flyagaric",
          "deathcap",
          "earthball",
          "elfinsaddle",
          "jackolantern",
          "devilbolete",
          "laughingjim",
          "foolsconecap",
          "sickener"
        ]
      },
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 2
      }
    ],
    "output": {
      "type": "item",
      "code": "tranqarrows:tranqextractportion",
      "litres": 2
    }
  },
  {
    "code": "tranqarrows",
    "ingredients": [
      {
        "type": "item",
        "code": "game:arrow-*",
        "name": "material",
        "quantity": 1,
        "allowedVariants": [
          "crude",
          "flint",
          "obsidian",
          "bone",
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
      {
        "type": "item",
        "code": "tranqarrows:tranqextractportion",
        "litres": 0.5,
        "consumeLitres": 0.5
      }
    ],
    "output": {
      "type": "item",
      "code": "tranqarrows:arrow-tranq-{material}",
      "stackSize": 1
    }
  }
]
```

</details>

</details>
<!-- generated:end -->
