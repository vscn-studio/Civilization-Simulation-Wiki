<!-- generated:start -->
# 阿基米德螺旋提水：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：阿基米德螺旋泵指南


阿基米德螺旋泵

用机械动力把水抽到高处。

螺旋泵由多个方块竖直组装而成。它从底部进水口抽水，在顶部出水口生成一个水源方块。只要结构完整、动力充足且进水口浸在水中，水源就会一直存在。停转、结构受损或进水口离水时，这个水源方块就会消失。

组装方法

从下往上搭建。先在底部放一个端盖作为进水口，往上叠放直管段，最后在顶部再放一个端盖作为出水口。底部和顶部各需一个端盖，中间只能放直管段。进水口可以先装在干处，等有水后才能抽水。右键点击任一部件即可查看整台泵的运行状态。顶部和底部都能接入机械动力。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>阿基米德螺旋泵端盖（进水口） · waterarchimedesscrew-ported</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 变体材料（按代码匹配）<br><code>game:hammer-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:shears-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 X | 铅板<br><code>game:metalplate-lead</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 铅管段<br><code>archimedes_screw:chutesection-lead</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 阿基米德螺旋泵端盖（进水口）<br><code>archimedes_screw:water-archimedesscrew-ported-north</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
H_
X_
CS
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "H_,X_,CS",
  "ingredients": {
    "H": {
      "type": "item",
      "code": "game:hammer-*",
      "isTool": true,
      "toolDurabilityCost": 20
    },
    "S": {
      "type": "item",
      "code": "game:shears-*",
      "isTool": true,
      "toolDurabilityCost": 20
    },
    "X": {
      "type": "item",
      "code": "game:metalplate-lead"
    },
    "C": {
      "type": "item",
      "code": "archimedes_screw:chutesection-lead"
    }
  },
  "width": 2,
  "height": 3,
  "output": {
    "type": "block",
    "code": "archimedes_screw:water-archimedesscrew-ported-north",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>阿基米德螺旋泵直管段 · waterarchimedesscrew-straight</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 H | 变体材料（按代码匹配）<br><code>game:hammer-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 S | 变体材料（按代码匹配）<br><code>game:shears-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：20 |
| 投入 X | 铅板<br><code>game:metalplate-lead</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 铅管段<br><code>archimedes_screw:chutesection-lead</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 阿基米德螺旋泵直管段<br><code>archimedes_screw:water-archimedesscrew-straight</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
HS
X_
C_
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "HS,X_,C_",
  "ingredients": {
    "H": {
      "type": "item",
      "code": "game:hammer-*",
      "isTool": true,
      "toolDurabilityCost": 20
    },
    "S": {
      "type": "item",
      "code": "game:shears-*",
      "isTool": true,
      "toolDurabilityCost": 20
    },
    "X": {
      "type": "item",
      "code": "game:metalplate-lead"
    },
    "C": {
      "type": "item",
      "code": "archimedes_screw:chutesection-lead"
    }
  },
  "width": 2,
  "height": 3,
  "output": {
    "type": "block",
    "code": "archimedes_screw:water-archimedesscrew-straight",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>铅管段 · chutesection-lead</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 铅管段<br><code>archimedes_screw:chutesection-lead</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-lead"
  },
  "pattern": [
    [
      "#####",
      "#___#",
      "#___#",
      "#___#",
      "#####"
    ],
    [
      "#####",
      "#___#",
      "#___#",
      "#___#",
      "#####"
    ]
  ],
  "name": "chutesection",
  "output": {
    "type": "item",
    "code": "archimedes_screw:chutesection-lead"
  },
  "code": "chutesection-lead"
}
```

</details>

</details>
<!-- generated:end -->
