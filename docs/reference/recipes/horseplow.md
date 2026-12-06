<!-- generated:start -->
# 双马耕犁：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：如何使用马拉犁


准备马匹

给一匹成年马装备工作颈圈。

手持绳索，对马使用 rightmouse。

仍握着绳索的另一端时，对马拉犁使用 rightmouse。

马便会被套上犁，并固定在一个牵引位置。

用另一匹装备了工作颈圈的马，在另一侧重复上述步骤。

驾驶

两匹马都套好后，对马拉犁使用 rightmouse 即可操控它。

耕地

犁铧初始处于放下状态。站在犁旁，对其使用 shift + rightmouse 可升起或放下犁铧。犁铧放下时，向前移动即可耕作泥土。耕地速度取决于套在犁上的马匹。

卸下马匹

取下一匹马的工作颈圈，即可将它从犁上卸下并取回绳索。要手动卸下所有马匹，请空手对马拉犁使用 ctrl + rightmouse。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>马拉犁 · horseplow</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 铁板<br><code>game:metalplate-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 马拉犁<br><code>horseplow:creature-horseplow</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BNB
BBB
PNP
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "BNB,BBB,PNP",
  "ingredients": {
    "P": {
      "type": "item",
      "code": "game:metalplate-iron"
    },
    "B": {
      "type": "block",
      "code": "game:supportbeam-*"
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "horseplow:creature-horseplow",
    "quantity": 1
  }
}
```

</details>

</details>

<details><summary>挽具颈圈 · workcollar</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 皮革<br><code>game:leather-normal-plain</code> | 3 | 未声明附加限制 |
| 投入 N | 变体材料（按代码匹配）<br><code>game:metalnailsandstrips-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 挽具颈圈<br><code>horseplow:workcollar</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BBB
NBN
BBB
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "BBB,NBN,BBB",
  "ingredients": {
    "B": {
      "type": "item",
      "code": "game:leather-normal-plain",
      "quantity": 3
    },
    "N": {
      "type": "item",
      "code": "game:metalnailsandstrips-*"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "item",
    "code": "horseplow:workcollar",
    "quantity": 1
  }
}
```

</details>

</details>
<!-- generated:end -->
