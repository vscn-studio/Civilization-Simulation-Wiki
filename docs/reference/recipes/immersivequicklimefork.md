<!-- generated:start -->
# 生石灰煅烧：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：沉浸式石灰烧制：燧石窑


燧石窑

一次煅烧大批燧石。

先在地上放一把 [handbook://item-drygrass] 干草，搭出 [handbook://block-firepit-construct1] 篝火的底座。趁还没添木柴，手持任意一种石块右击干草，将其压平，做成 [handbook://block-immersivequicklime-flintbed] 燧石床。

手持 [handbook://item-flint] 燧石右击燧石床即可装料。每张燧石床至少要放入 2 块燧石才能开窑烧制。

用不燃材料在一张或多张燧石床四周砌墙，再用不燃方块封顶，顶部装上 [handbook://block-immersivequicklime-domedgrate-off] 穹顶炉箅作为通风口。往炉箅里加入燃料后点火。每窑只能用一种燃料，不能混用。

烧制完成后，窑内会留下 [handbook://block-immersivequicklime-calcinedflintpile-1] 煅烧燧石堆。

## 手册 2：沉浸式石灰烧制：石灰窑


石灰窑

在密封的地窑中煅烧含石灰的岩石，制成生石灰。

建一座不超过 5×5×1 格的地窑。窑底要坚实，窑底和四壁都要用不燃材料砌成。在窑内填满石灰岩、白垩岩等原料。部分大理石也可使用，具体种类见模组的石灰原料配置。

用不燃方块封顶，装上 [handbook://block-immersivequicklime-domedgrate-off] 穹顶炉箅作为通风口。手持可用的燃料右击炉箅装入燃料，再点燃炉箅开始烧制。每窑只能用一种燃料，点火前必须把窑封严。

烧制完成后，原料会变成 [handbook://block-immersivequicklime-quicklimepile-1] 生石灰堆。剩下未能参与烧制的原料会单独退回，不会损失。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>穹顶炉箅 · domedgrate</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 耐火砖<br><code>game:burnedbrick-fire</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 穹顶炉箅<br><code>immersivequicklime:domedgrate-off</code> | 1 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
B B
B B
BBB
```

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredientPattern": "B B,B B,BBB",
  "ingredients": {
    "B": {
      "type": "item",
      "code": "game:burnedbrick-fire"
    }
  },
  "width": 3,
  "height": 3,
  "output": {
    "type": "block",
    "code": "immersivequicklime:domedgrate-off",
    "quantity": 1
  }
}
```

</details>

</details>
<!-- generated:end -->
