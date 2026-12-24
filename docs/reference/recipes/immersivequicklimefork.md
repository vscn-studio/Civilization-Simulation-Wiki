<!-- generated:start -->
# 生石灰煅烧：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：生石灰煅烧游戏内手册 1

本章节在当前可读取语言资源中没有中文正文。相关材料和加工条件可在下方中文配方摘要查询；原文保留供核对。

<details><summary>查看手册原文</summary>


Flint Pits

Convert raw flint into calcined flint in bulk.

Start by placing  [handbook://item-drygrass] dry grass on the ground to create the first stage of a  [handbook://block-firepit-construct1] firepit. Before adding any firewood, right-click that grass-stage firepit with any loose stone to flatten it into a  [handbook://block-immersivequicklime-flintbed] Flint Bed.

Right-click the flint bed with  [handbook://item-flint] flint to load it. The flint bed must hold at least 2 flint before it can be fired in a pit.

Surround the flint bed/s with non-flammable walls, then place non-flammable blocks on top as well as a  [handbook://block-immersivequicklime-domedgrate-off] Domed Grate as the vent on top. Load one fuel type into the grate, then ignite it. Mixed fuels are not allowed in a single burn.

When the firing completes, the pit output becomes  [handbook://block-immersivequicklime-calcinedflintpile-1] Calcined Flint Piles.

</details>

## 手册 2：生石灰煅烧游戏内手册 2

本章节在当前可读取语言资源中没有中文正文。相关材料和加工条件可在下方中文配方摘要查询；原文保留供核对。

<details><summary>查看手册原文</summary>


Quicklime Pits

Burn lime-bearing stone in a sealed pit to produce quicklime.

Build a pit no larger than 5x5x1 with a solid non-flammable floor and non-flammable walls. Fill the pit with lime-bearing material such as limestone, chalk, or supported marble variants from this mod's lime-producing config.

Seal the top with non-flammable blocks and place a  [handbook://block-immersivequicklime-domedgrate-off] Domed Grate as the vent. Right-click the grate with a supported fuel to load it, then ignite the grate to start the burn. Each burn accepts only one fuel type, and the pit must be fully sealed before ignition.

After the firing finishes, the source material is converted into  [handbook://block-immersivequicklime-quicklimepile-1] Quicklime Piles. Any leftover unmatched input is returned separately instead of being destroyed.

</details>

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>名称未汉化（见物品代码） · domedgrate</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 耐火砖<br><code>game:burnedbrick-fire</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>immersivequicklime:domedgrate-off</code> | 1 | 未声明附加限制 |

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
