<!-- generated:start -->
# 历史火器：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：弹药


选对弹丸

每把枪都有固定的弹药口径，分为步枪口径、手枪口径和大口径。 [handbook://item-gunsofhistory:roundball-rifle-lead] 圆弹下方需要加弹垫才能贴合膛线、飞得更准。 [handbook://item-gunsofhistory:minieball-rifle-lead] 米涅弹无需弹垫就能咬合膛线，飞得更远也不易减速。 [handbook://item-gunsofhistory:roundball-shotgun-lead] 大口径圆弹可用于大口径枪械、 [handbook://item-gunsofhistory:handcannon-iron] 手铳和 [handbook://item-gunsofhistory:firelance-bamboo] 火矛。

霰弹

大口径枪械发射一份 [handbook://item-gunsofhistory:shot-lead] 霰弹时，多颗小弹丸会散开，近距离威力很大，距离越远弹着点越稀疏。膛线对霰弹没有作用。

浇铸

用黏土制作模具，入窑烧好后倒入熔融金属，一次可铸出多枚弹丸。按口径选择 [handbook://block-gunsofhistory:castmold-blue-raw-roundball-rifle] 圆弹模具或 [handbook://block-gunsofhistory:castmold-blue-raw-minieball-rifle] 米涅弹模具，制作霰弹则用 [handbook://block-gunsofhistory:castmold-blue-raw-shot] 霰弹模具。弹丸的金属材质会影响伤害效果。

弹垫与填塞物

[handbook://item-gunsofhistory:patch-linen] 弹垫由亚麻布、羊皮纸或皮革裁成，再涂上油脂。垫在圆弹下方时，它能让弹丸贴紧枪膛。装入手铳或火矛时，它还能充当填塞物，防止火药燃气从弹丸旁漏出。不加弹垫也能发射，但精度会降低。

纸包弹

[handbook://item-gunsofhistory:papercartridge-paper-rifle] 纸包弹把一份火药和弹丸或霰弹包在一起，可一次装入枪管，省去逐步装填的时间。装入后只需压实并做好击发准备。

装弹板

用木板雕出 [handbook://item-gunsofhistory:shotblock-rifle-oak] 装弹板（参见 [handbook://craftinginfo-gunsmithing] 枪械制造），预先放入包好弹垫的圆弹或米涅弹，之后每枚弹丸只需一步就能装入枪管。

弹药袋

将 [handbook://item-gunsofhistory:shootingpouch] 弹药袋装备到背包栏，装填轮盘就能直接取用袋内的装填用品，省出快捷栏空间。

## 手册 2：装填与射击


装填

主手持枪，按住gunsofhistory-loadwheel打开轮盘，将光标移到想执行的步骤上，再松开gunsofhistory-loadwheel。轮盘只显示当前可执行的步骤，能用到的物品来自快捷栏、副手和已装备的弹药袋。

给前装枪装填时，先用 [handbook://item-gunsofhistory:powderhorn-horn] 火药筒或火药壶倒入火药，再放入弹垫提高精度，接着装入弹丸（参见 [handbook://craftinginfo-ammunition] 弹药）。务必把弹垫和弹丸压到位，否则射击时会炸膛。最后，根据 [handbook://craftinginfo-locks] 枪机类型做好击发准备。

[handbook://item-gunsofhistory:handcannon-iron] 手铳和火矛等武器没有自带通条，需用副手的木棍压实弹药。

忘了装到哪一步时，可选择“检查枪膛”查看膛内物品，不会改变装填状态。

压实时，进度条上会出现一段标记区。指示条经过标记区时点按primarymouse或gunsofhistory-loadwheel可加快进度。按早了或按晚了都会延长压实时间。

射击

按primarymouse射击，按住secondarymouse举枪稳住准星。手动点火的武器需要副手持点燃的 [handbook://item-gunsofhistory:slowmatch-unlit] 火绳或火把。装有 [handbook://craftinginfo-locks] 枪机的枪则要根据枪机类型做好击发准备。

使用 [handbook://item-gunsofhistory:firelance-bamboo] 火矛时，按secondarymouse发射，按primarymouse用矛尖刺击。

准星周围的圆环表示弹丸可能偏离的范围。举枪瞄准时，圆环的晃动会减小。

手枪与双持

装有手枪握把的枪可以用主手或副手持握。双持手枪时，装填轮盘分成左右两半。按primarymouse用左手的枪射击，按secondarymouse用右手的枪射击。

装填失误

弹丸后方没有火药就会哑火。装好火药和弹丸却未压实，射击时就会炸膛。装入两枚弹丸会降低初速、增大散布，还有炸膛风险。每多装一份火药，威力和炸膛风险都会上升，装到五份必定炸膛。圆弹少了弹垫会降低精度，米涅弹能自行咬合膛线，无需弹垫。装在弹丸前方的火药不起作用，只装火药则会放空枪。

选择“全部退出”会清空枪膛，只返还弹丸，其他装填物都会损失。

雨水与受潮

火绳枪机的药池敞开，淋几分钟雨就会使引药受潮，更容易哑火。多数 [handbook://craftinginfo-locks] 枪机有药池盖，可以挡雨。但武器浸入水中，膛内火药就会受潮。湿火药留在枪膛里不会变干，哑火后也一样，只能全部退出。使用湿弹垫或湿火药也会导致装填异常。

磨损与炸膛

每次射击都会磨损枪管和枪机。耐久条显示枪管的状况，各部件的状况可在物品提示中查看，从好到坏依次为崭新、良好、磨损、锈蚀、濒临损坏。枪机磨损后更容易哑火，枪管磨损后更容易炸膛。 [handbook://item-blastingpowder] 炸药威力更大，但枪管磨损速度约为平时的三倍，枪管磨损严重时还可能炸膛。炸膛会损毁枪管，其他部件也会锈蚀或濒临损坏。即使穿着护甲，射手也会受伤。损毁的枪管会在枪口处裂开，更换前无法装填或射击。在枪匠工作台上拆解枪械可以取回炸裂的枪管，再在合成栏中用凿子将其拆成金属碎粒。

## 手册 3：火药与点火


黑火药

在桶或碗中用一升水混合 [handbook://item-saltpeter] 硝石、 [handbook://item-powder-charcoal] 木炭粉和 [handbook://item-powder-sulfur] 硫磺粉，制成 [handbook://item-gunsofhistory:blackpowder-wet] 受潮的黑火药。放置约半天，晾干后即可得到 [handbook://item-gunsofhistory:blackpowder-dry] 黑火药。掉进水里或淋雨都会使它再次受潮。也可以使用 [handbook://item-blastingpowder] 炸药，威力更大、温度更高，但枪械磨损会快得多。

火药筒与火药壶

这两种容器每次都能倒出整整一份火药。装填散装火药时必须使用其中一种。主手持容器，副手拿火药，使用容器即可填充。潜行时对空使用，会倒出一份火药到副手。容器清空前不能换装另一种火药。

火绳

将 [handbook://item-saltpeter] 硝石溶于 [handbook://block-barrel] 木桶里的水，再将 [handbook://item-flaxtwine] 亚麻线放入 [handbook://item-gunsofhistory:saltpeterwaterportion] 硝石水中浸泡半天，取出晾干即可得到 [handbook://item-gunsofhistory:slowmatch-unlit] 火绳。潜行时手持火绳靠近火源点燃。只要不浸水或淋雨，火绳就能阴燃约八小时。熄灭后可以重新点燃，接着消耗剩余的燃烧时间。

底火药剂

在游戏中，将 [handbook://item-powder-cinnabar] 朱砂粉与各一升的硫酸和酒精一同烹煮，即可得到 [handbook://item-gunsofhistory:primercompound] 底火药剂。这种药剂的主要成分是雷汞，用于制作火帽和枪弹底火。

## 手册 4：枪械制造


枪械组成

一把枪由四部分组成，分别是枪托或手枪握把、扳机或扳机杆、 [handbook://craftinginfo-locks] 枪机和枪管。在 [handbook://block-gunsofhistory:gunsmithbench-north] 枪匠工作台上组装这些零件。枪管决定使用步枪口径、手枪口径还是大口径弹药。大口径枪管可以发射霰弹或圆弹。装有手枪握把的枪可以单手持握，也可以双持。

枪托与握把

手持木板，按住ctrl和shift，对着地面按secondarymouse放下木板。选择要雕刻的 [handbook://item-gunsofhistory:gunstock-rifle-oak] 步枪枪托、手枪握把或装弹板。手持刀具按secondarymouse削去木料，潜行时可一次粗削一整列。刀具的工具模式可在逐格削切和整列粗削之间切换，还可以转动工件以便下刀。枪托的木材种类会略微影响枪的重量。

金属零件

可在铁砧上用铜、黄铜、任意青铜、银、金、铁、陨铁或钢锻造枪管。扳机、扳机杆、弹簧和枪机零件（枪机底板、蛇形火绳夹、燧石夹、击锤、击砧和打火轮）也可以锻造，或用黏土模具浇铸。击砧和打火轮需要与燧石碰出火花，除非服务器允许使用任意金属，否则只能用铁、陨铁或钢锻造。把枪机零件放入合成栏即可组装枪机。

枪机的寿命取决于最不耐用的金属零件。名称和颜色取决于枪机底板，物品提示则会列出各个零件的材质。

各类枪机的击发方式和所需物品详见 [handbook://craftinginfo-locks] 枪机。

枪匠工作台

锻造枪匠虎钳，再在合成栏中配上木板和木棍制成工作台。界面左侧是零件槽。各槽放入对应零件后点击“组装”即可制成枪械。将已退弹的枪放入枪械槽，点击“拆解”即可取回零件。只有工作台能显示各零件的精确状况，还能查看整枪的属性。

刻膛线

把 [handbook://item-gunsofhistory:gunsmithtool-riflingguide-iron] 膛线导具装入工具槽，再放入滑膛枪管。点击“刻膛线”，每次指示条经过标记区时点击“拉动”。每错过一次，膛线品质就会下降。品质直接影响膛线的效果。

## 手册 5：枪机


枪机如何击发

枪机用于点燃前装枪内的火药。枪机进入待击状态、引药就绪后，扣动扳机即可击发。每次扣动扳机都会释放枪机，即使哑火也要重新待击。枪机由零件在合成栏中组装而成，详见 [handbook://craftinginfo-gunsmithing] 枪械制造。磨损的枪机更容易哑火。

火绳枪机

[handbook://item-gunsofhistory:gunlock-matchlock-iron] 火绳枪机靠 [handbook://item-gunsofhistory:slowmatch-unlit] 火绳点火。在装填轮盘中选择“夹上火绳”，装入点燃的火绳。添加引药时，枪机会同时进入待击状态。夹在枪机上的火绳燃烧时间是手持时的三倍，但淋雨或浸水会使其熄灭。

簧轮枪机

[handbook://item-gunsofhistory:gunlock-wheellock-iron] 簧轮枪机靠铁轮或钢轮旋转摩擦 [handbook://item-flint] 燧石打火。在装填轮盘中装上燧石。给药池添加引药时会同时给打火轮上弦，因此需要备好 [handbook://item-gunsofhistory:spanner-iron] 上弦扳手。药池有盖，在各类靠燧石打火的枪机中防潮性最好。

燧发枪机

[handbook://item-gunsofhistory:gunlock-flintlock-iron] 燧发枪机让 [handbook://item-flint] 燧石撞击铁制或钢制击砧，产生火花。通过装填轮盘装上燧石，再给药池添加引药，枪机会同时进入待击状态。一块燧石约可击发三十次，磨损越严重越容易哑火。

击发枪机

[handbook://item-gunsofhistory:gunlock-caplock-iron] 击发枪机需要先扳至待击位置，再通过装填轮盘装上 [handbook://item-gunsofhistory:percussioncap] 火帽。无论枪膛里有没有弹药，击锤每次落下都会引爆火帽。这种枪机击发最快，最不受天气影响，但每次击发都要消耗一枚用 [handbook://item-gunsofhistory:primercompound] 底火药剂制成的火帽。

如何选择枪机

火绳枪机最简单，但需要保持火绳燃烧且不能受潮。簧轮枪机和燧发枪机介于两者之间，各有所长。只要火帽充足，击发枪机在各种天气下都最可靠。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>硝石水、浸湿的火绳 · slowmatch</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 水<br><code>game:waterportion</code> | 5 升 | 未声明附加限制 |
| 投入 2 | 硝石<br><code>game:saltpeter</code> | 1 | 未声明附加限制 |
| 产物 | 硝石水<br><code>gunsofhistory:saltpeterwaterportion</code> | 5 升 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 硝石水<br><code>gunsofhistory:saltpeterwaterportion</code> | 1 升 | 未声明附加限制 |
| 投入 2 | 亚麻线<br><code>game:flaxtwine</code> | 1 | 未声明附加限制 |
| 产物 | 浸湿的火绳<br><code>gunsofhistory:slowmatch-wet</code> | 1 | 未声明附加限制 |

**加工条件：** 密封时间（游戏小时）：12。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "code": "saltpeterwater",
    "ingredients": [
      {
        "type": "item",
        "code": "game:waterportion",
        "litres": 5
      },
      {
        "type": "item",
        "code": "game:saltpeter",
        "quantity": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "gunsofhistory:saltpeterwaterportion",
      "litres": 5
    }
  },
  {
    "code": "slowmatch",
    "sealHours": 12,
    "ingredients": [
      {
        "type": "item",
        "code": "gunsofhistory:saltpeterwaterportion",
        "litres": 1,
        "consumeLitres": 1
      },
      {
        "type": "item",
        "code": "game:flaxtwine",
        "quantity": 1
      }
    ],
    "output": {
      "type": "item",
      "code": "gunsofhistory:slowmatch-wet",
      "stackSize": 1
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunstock</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunstock-rifle-{wood}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunstock-pistol-{wood}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredient": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood",
      "allowedVariants": [
        "birch",
        "oak",
        "maple",
        "pine",
        "acacia",
        "kapok",
        "baldcypress",
        "larch",
        "redwood",
        "ebony",
        "walnut",
        "purpleheart"
      ]
    },
    "pattern": [
      [
        "#####",
        "#####",
        "#####",
        "#####",
        "__##_",
        "__##_",
        "_###_",
        "_###_",
        "_###_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_"
      ],
      [
        "#####",
        "#####",
        "#####",
        "#####",
        "__##_",
        "__##_",
        "_###_",
        "_###_",
        "_###_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_",
        "__##_"
      ]
    ],
    "name": "Rifle stock",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunstock-rifle-{wood}"
    }
  },
  {
    "ingredient": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood",
      "allowedVariants": [
        "birch",
        "oak",
        "maple",
        "pine",
        "acacia",
        "kapok",
        "baldcypress",
        "larch",
        "redwood",
        "ebony",
        "walnut",
        "purpleheart"
      ]
    },
    "pattern": [
      [
        "##___",
        "####_",
        "_####",
        "__###",
        "___##",
        "___##",
        "___##",
        "___##",
        "___##",
        "___##"
      ],
      [
        "##___",
        "####_",
        "_####",
        "__###",
        "___##",
        "___##",
        "___##",
        "___##",
        "___##",
        "___##"
      ]
    ],
    "name": "Pistol grip",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunstock-pistol-{wood}"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · shotblock</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:shotblock-rifle-{wood}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:shotblock-pistol-{wood}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredient": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood",
      "allowedVariants": [
        "birch",
        "oak",
        "maple",
        "pine",
        "acacia",
        "kapok",
        "baldcypress",
        "larch",
        "redwood",
        "ebony",
        "walnut",
        "purpleheart"
      ]
    },
    "pattern": [
      [
        "#######",
        "#######",
        "#######",
        "#######"
      ],
      [
        "#######",
        "#_#_#_#",
        "#_#_#_#",
        "#######"
      ]
    ],
    "name": "Rifle shot block",
    "output": {
      "type": "item",
      "code": "gunsofhistory:shotblock-rifle-{wood}"
    }
  },
  {
    "ingredient": {
      "type": "item",
      "code": "game:plank-*",
      "name": "wood",
      "allowedVariants": [
        "birch",
        "oak",
        "maple",
        "pine",
        "acacia",
        "kapok",
        "baldcypress",
        "larch",
        "redwood",
        "ebony",
        "walnut",
        "purpleheart"
      ]
    },
    "pattern": [
      [
        "#########",
        "#########",
        "#########",
        "#########"
      ],
      [
        "#########",
        "#_#_#_#_#",
        "#_#_#_#_#",
        "#########"
      ]
    ],
    "name": "Pistol shot block",
    "output": {
      "type": "item",
      "code": "gunsofhistory:shotblock-pistol-{wood}"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · flaskmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-flask</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "########",
      "########",
      "########",
      "########",
      "########",
      "########",
      "########",
      "########",
      "########",
      "_#######",
      "_#######",
      "_#######"
    ],
    [
      "########",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "####___#",
      "_###___#",
      "_#_____#",
      "_#######"
    ],
    [
      "########",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "#______#",
      "####___#",
      "_###___#",
      "_#_____#",
      "_#######"
    ]
  ],
  "name": "Powder flask mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-flask"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunspringmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-gunspring</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "############_",
      "############_",
      "#############",
      "#############",
      "#############",
      "#############",
      "#############",
      "#############",
      "#############",
      "#############",
      "#############"
    ],
    [
      "############_",
      "#_##_##_##_#_",
      "#_##_##_##_##",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#__#__#__#__#",
      "#############"
    ]
  ],
  "name": "Spring mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-gunspring"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · guntrigger-levermold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-guntrigger-lever</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "#######",
      "#######",
      "#######",
      "#######",
      "####___",
      "####___",
      "####___",
      "####___",
      "####___",
      "####___",
      "####___"
    ],
    [
      "#######",
      "#_____#",
      "#_____#",
      "#_____#",
      "#__####",
      "####___",
      "#__#___",
      "#__#___",
      "#__#___",
      "#__#___",
      "#__#___",
      "####___"
    ]
  ],
  "name": "Trigger lever mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-guntrigger-lever"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · guntrigger-triggermold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-guntrigger-trigger</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "__####_",
      "__####_",
      "__#####",
      "__#####",
      "_######",
      "#######",
      "#######",
      "#######",
      "######_",
      "######_",
      "__####_",
      "__####_"
    ],
    [
      "__####_",
      "__#__#_",
      "__#__##",
      "__#___#",
      "_##___#",
      "##____#",
      "#_____#",
      "#____##",
      "#____#_",
      "###__#_",
      "__#__#_",
      "__####_"
    ]
  ],
  "name": "Trigger mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-guntrigger-trigger"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · handcannontubemold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-handcannontube</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####",
      "#####"
    ],
    [
      "#####",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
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
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#___#",
      "#####"
    ]
  ],
  "name": "Hand cannon tube mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-handcannontube"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-cockmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-cock</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "_#########",
      "_#########",
      "_#########",
      "_#########",
      "_#########",
      "_#########",
      "##########",
      "######____",
      "######____",
      "######____",
      "######____",
      "######____"
    ],
    [
      "_#########",
      "_#_______#",
      "_#_______#",
      "_#_______#",
      "_#_______#",
      "_#_______#",
      "##___#####",
      "#____#____",
      "#____#____",
      "#____#____",
      "#____#____",
      "######____"
    ]
  ],
  "name": "Cock mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-cock"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-frizzenmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-frizzen</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 配方开关：False。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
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
      "____#####",
      "____#####",
      "____#####",
      "____#####",
      "#########",
      "#########",
      "#########",
      "#########",
      "#########"
    ],
    [
      "____#####",
      "____#___#",
      "____#___#",
      "____#___#",
      "#####___#",
      "#_______#",
      "#_______#",
      "#_______#",
      "#########"
    ]
  ],
  "name": "Frizzen mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-frizzen"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-hammermold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-hammer</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "__#########",
      "__#########",
      "__#########",
      "__#########",
      "__#########",
      "__#########",
      "__#########",
      "########___",
      "########___",
      "########___",
      "########___",
      "__######___"
    ],
    [
      "__#########",
      "__#_______#",
      "__#_______#",
      "__#_______#",
      "__#_______#",
      "__#_______#",
      "__#___#####",
      "###___##___",
      "#______#___",
      "#______#___",
      "###____#___",
      "__######___"
    ]
  ],
  "name": "Hammer mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-hammer"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-platemold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-plate</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####",
      "####"
    ],
    [
      "####",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "#__#",
      "####"
    ]
  ],
  "name": "Lock plate mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-plate"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-serpentinemold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-serpentine</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "#####_____",
      "########__",
      "########__",
      "########__",
      "########__",
      "____####__",
      "____####__",
      "____####__",
      "____######",
      "____######",
      "____######",
      "____######"
    ],
    [
      "#####_____",
      "#___####__",
      "#______#__",
      "#______#__",
      "#####__#__",
      "____#__#__",
      "____#__#__",
      "____#__#__",
      "____#__###",
      "____#____#",
      "____#____#",
      "____######"
    ]
  ],
  "name": "Serpentine mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-serpentine"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-wheelmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-lockpart-wheel</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 配方开关：False。

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "enabled": false,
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
      "#######",
      "#######",
      "#######",
      "#######",
      "#######",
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
    ]
  ],
  "name": "Wheel mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-lockpart-wheel"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · minieball-pistolmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-minieball-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############"
    ],
    [
      "##############",
      "##__##__##__##",
      "##__##__##__##",
      "##__##__##__##",
      "##############",
      "##__##__##__##",
      "##__##__##__##",
      "##__##__##__##",
      "##############",
      "##__##__##__##",
      "##__##__##__##",
      "##__##__##__##",
      "##############",
      "##############"
    ]
  ],
  "name": "Pistol Minie ball mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-minieball-pistol"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · minieball-riflemold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-minieball-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########"
    ],
    [
      "##########",
      "#__#__#__#",
      "#__#__#__#",
      "#__#__#__#",
      "##########",
      "##########",
      "#__#__#__#",
      "#__#__#__#",
      "#__#__#__#",
      "##########"
    ]
  ],
  "name": "Rifle Minie ball mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-minieball-rifle"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · roundball-pistolmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-roundball-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############",
      "##############"
    ],
    [
      "##############",
      "#__#__##__#__#",
      "#__#__##__#__#",
      "##############",
      "#__#__##__#__#",
      "#__#__##__#__#",
      "##############",
      "##############",
      "#__#__##__#__#",
      "#__#__##__#__#",
      "##############",
      "#__#__##__#__#",
      "#__#__##__#__#",
      "##############"
    ]
  ],
  "name": "Pistol ball mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-roundball-pistol"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · roundball-riflemold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-roundball-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########"
    ],
    [
      "##########",
      "#__#__#__#",
      "#__#__#__#",
      "##########",
      "#__#__#__#",
      "#__#__#__#",
      "##########",
      "#__#__#__#",
      "#__#__#__#",
      "##########"
    ]
  ],
  "name": "Rifle ball mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-roundball-rifle"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · roundball-shotgunmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-roundball-shotgun</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########"
    ],
    [
      "##########",
      "#___##___#",
      "#___##___#",
      "#___##___#",
      "##########",
      "##########",
      "#___##___#",
      "#___##___#",
      "#___##___#",
      "##########"
    ]
  ],
  "name": "Large ball mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-roundball-shotgun"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · shotmold</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:castmold-{color}-raw-shot</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########",
      "##########"
    ],
    [
      "##########",
      "#_#_##_#_#",
      "##########",
      "#_#_##_#_#",
      "##########",
      "##########",
      "#_#_##_#_#",
      "##########",
      "#_#_##_#_#",
      "##########"
    ]
  ],
  "name": "Shot mold",
  "output": {
    "type": "block",
    "code": "gunsofhistory:castmold-{color}-raw-shot"
  }
}
```

</details>

</details>

<details><summary>特殊配方 · primercompound</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 1 | 名称未汉化（见物品代码）<br><code>cinnabar</code> | 未声明；按配方类型判定 | 最少数量：1；最多数量：1 |
| 投入 2 | 名称未汉化（见物品代码）<br><code>acid</code> | 未声明；按配方类型判定 | 最少数量：1；最多数量：1 |
| 投入 3 | 名称未汉化（见物品代码）<br><code>alcohol</code> | 未声明；按配方类型判定 | 最少数量：1；最多数量：1 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "code": "primercompound",
  "perishableProps": {
    "type": "None",
    "freshHours": {
      "avg": 36
    },
    "transitionHours": {
      "avg": 36
    },
    "transitionRatio": 1,
    "transitionedStack": {
      "type": "item",
      "code": "gunsofhistory:primercompound"
    }
  },
  "shape": {
    "base": "game:block/food/meal/liquid"
  },
  "ingredients": [
    {
      "code": "cinnabar",
      "validStacks": [
        {
          "type": "item",
          "code": "game:powder-cinnabar"
        }
      ],
      "minQuantity": 1,
      "maxQuantity": 1
    },
    {
      "code": "acid",
      "validStacks": [
        {
          "type": "item",
          "code": "game:acid-full-sulfuric"
        }
      ],
      "minQuantity": 1,
      "maxQuantity": 1,
      "portionSizeLitres": 1
    },
    {
      "code": "alcohol",
      "validStacks": [
        {
          "type": "item",
          "code": "game:alcoholportion"
        }
      ],
      "minQuantity": 1,
      "maxQuantity": 1,
      "portionSizeLitres": 1
    }
  ],
  "cooksInto": {
    "type": "Item",
    "code": "gunsofhistory:primercompound",
    "quantity": 4
  }
}
```

</details>

</details>

<details><summary>受潮的黑火药 · blackpowder</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 手提木桶<br><code>game:woodbucket</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 硝石<br><code>game:saltpeter</code> | 15 | 未声明附加限制 |
| 投入 C | 木炭粉<br><code>game:powder-charcoal</code> | 3 | 未声明附加限制 |
| 投入 X | 硫磺粉<br><code>game:powder-sulfur</code> | 2 | 未声明附加限制 |
| 产物 | 受潮的黑火药<br><code>gunsofhistory:blackpowder-wet</code> | 20 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
WS
CX
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:bowl-*-fired</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 硝石<br><code>game:saltpeter</code> | 15 | 未声明附加限制 |
| 投入 C | 木炭粉<br><code>game:powder-charcoal</code> | 3 | 未声明附加限制 |
| 投入 X | 硫磺粉<br><code>game:powder-sulfur</code> | 2 | 未声明附加限制 |
| 产物 | 受潮的黑火药<br><code>gunsofhistory:blackpowder-wet</code> | 20 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
WS
CX
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "WS,CX",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:woodbucket",
        "recipeAttributes": {
          "requiresContent": {
            "type": "item",
            "code": "game:waterportion"
          },
          "requiresLitres": 1
        }
      },
      "S": {
        "type": "item",
        "code": "game:saltpeter",
        "quantity": 15
      },
      "C": {
        "type": "item",
        "code": "game:powder-charcoal",
        "quantity": 3
      },
      "X": {
        "type": "item",
        "code": "game:powder-sulfur",
        "quantity": 2
      }
    },
    "width": 2,
    "height": 2,
    "shapeless": true,
    "name": "blackpowder",
    "output": {
      "type": "item",
      "code": "gunsofhistory:blackpowder-wet",
      "quantity": 20
    }
  },
  {
    "ingredientPattern": "WS,CX",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:bowl-*-fired",
        "recipeAttributes": {
          "requiresContent": {
            "type": "item",
            "code": "game:waterportion"
          },
          "requiresLitres": 1
        }
      },
      "S": {
        "type": "item",
        "code": "game:saltpeter",
        "quantity": 15
      },
      "C": {
        "type": "item",
        "code": "game:powder-charcoal",
        "quantity": 3
      },
      "X": {
        "type": "item",
        "code": "game:powder-sulfur",
        "quantity": 2
      }
    },
    "width": 2,
    "height": 2,
    "shapeless": true,
    "name": "blackpowder",
    "output": {
      "type": "item",
      "code": "gunsofhistory:blackpowder-wet",
      "quantity": 20
    }
  }
]
```

</details>

</details>

<details><summary>竹制火矛筒 · firelance</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 竹桩捆<br><code>game:bamboostakes</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 T | 亚麻线<br><code>game:flaxtwine</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 竹制火矛筒<br><code>gunsofhistory:firelance-bamboo</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BTK
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "BTK",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "game:bamboostakes"
      },
      "T": {
        "type": "item",
        "code": "game:flaxtwine"
      },
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      }
    },
    "width": 3,
    "height": 1,
    "shapeless": true,
    "name": "firelance-bamboo",
    "output": {
      "type": "item",
      "code": "gunsofhistory:firelance-bamboo"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrelburst</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-rifle-long-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 15 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-rifle-short-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 8 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-pistol-long-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 13 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-pistol-short-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 6 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-shotgun-long-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 23 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

**方案 6**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrelburst-shotgun-short-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 凿子<br><code>tool-chisel</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>game:metalbit-{metal}</code> | 11 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
BC
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-rifle-long-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-rifle-long",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 15
    }
  },
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-rifle-short-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-rifle-short",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 8
    }
  },
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-pistol-long-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-pistol-long",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 13
    }
  },
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-pistol-short-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-pistol-short",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 6
    }
  },
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-shotgun-long-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-shotgun-long",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 23
    }
  },
  {
    "ingredientPattern": "BC",
    "ingredients": {
      "B": {
        "type": "item",
        "code": "gunsofhistory:gunbarrelburst-shotgun-short-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "tags": [
          "tool-chisel"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 1,
    "shapeless": true,
    "name": "gunbarrelburst-shotgun-short",
    "output": {
      "type": "item",
      "code": "game:metalbit-{metal}",
      "stacksize": 11
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunlock</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-plate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-serpentine-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunlock-matchlock-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PS
_G
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-plate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 W | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-wheel-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-cock-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunlock-wheellock-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PWC
GG_
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-plate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-cock-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-frizzen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunlock-flintlock-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PC
FG
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-plate-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 H | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-hammer-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunlock-caplock-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PH
_G
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "PS,_G",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "gunsofhistory:lockpart-plate-*",
        "name": "metal"
      },
      "S": {
        "type": "item",
        "code": "gunsofhistory:lockpart-serpentine-*"
      },
      "G": {
        "type": "item",
        "code": "gunsofhistory:gunspring-*"
      }
    },
    "width": 2,
    "height": 2,
    "name": "matchlock",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunlock-matchlock-{metal}"
    }
  },
  {
    "ingredientPattern": "PWC,GG_",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "gunsofhistory:lockpart-plate-*",
        "name": "metal"
      },
      "W": {
        "type": "item",
        "code": "gunsofhistory:lockpart-wheel-*"
      },
      "C": {
        "type": "item",
        "code": "gunsofhistory:lockpart-cock-*"
      },
      "G": {
        "type": "item",
        "code": "gunsofhistory:gunspring-*"
      }
    },
    "width": 3,
    "height": 2,
    "name": "wheellock",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunlock-wheellock-{metal}"
    }
  },
  {
    "ingredientPattern": "PC,FG",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "gunsofhistory:lockpart-plate-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "code": "gunsofhistory:lockpart-cock-*"
      },
      "F": {
        "type": "item",
        "code": "gunsofhistory:lockpart-frizzen-*"
      },
      "G": {
        "type": "item",
        "code": "gunsofhistory:gunspring-*"
      }
    },
    "width": 2,
    "height": 2,
    "name": "flintlock",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunlock-flintlock-{metal}"
    }
  },
  {
    "ingredientPattern": "PH,_G",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "gunsofhistory:lockpart-plate-*",
        "name": "metal"
      },
      "H": {
        "type": "item",
        "code": "gunsofhistory:lockpart-hammer-*"
      },
      "G": {
        "type": "item",
        "code": "gunsofhistory:gunspring-*"
      }
    },
    "width": 2,
    "height": 2,
    "name": "caplock",
    "output": {
      "type": "item",
      "code": "gunsofhistory:gunlock-caplock-{metal}"
    }
  }
]
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · gunsmithbench</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 4 | 未声明附加限制 |
| 投入 V | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-vise-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>gunsofhistory:gunsmithbench-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PPV
S_S
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "PPV,S_S",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 4
      },
      "V": {
        "type": "item",
        "code": "gunsofhistory:gunsmithtool-vise-*"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 3,
    "height": 2,
    "name": "gunsmithbench",
    "output": {
      "type": "block",
      "code": "gunsofhistory:gunsmithbench-north"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · handcannon</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 T | 变体材料（按代码匹配）<br><code>gunsofhistory:handcannontube-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:handcannon-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
T
S
S
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "T,S,S",
    "ingredients": {
      "T": {
        "type": "item",
        "code": "gunsofhistory:handcannontube-*",
        "name": "metal"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 1,
    "height": 3,
    "name": "handcannon",
    "output": {
      "type": "item",
      "code": "gunsofhistory:handcannon-{metal}"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lancemount</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 变体材料（按代码匹配）<br><code>game:spear-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 T | 变体材料（按代码匹配）<br><code>gunsofhistory:firelance-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 亚麻线<br><code>game:flaxtwine</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>game:spear-{spear}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
STB
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 S | 变体材料（按代码匹配）<br><code>game:spear-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 T | 变体材料（按代码匹配）<br><code>gunsofhistory:firelance-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:leather-normal-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>game:spear-{spear}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
STB
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "STB",
    "ingredients": {
      "S": {
        "type": "item",
        "code": "game:spear-*",
        "name": "spear"
      },
      "T": {
        "type": "item",
        "code": "gunsofhistory:firelance-*"
      },
      "B": {
        "type": "item",
        "code": "game:flaxtwine"
      }
    },
    "width": 3,
    "height": 1,
    "shapeless": true,
    "copyAttributesFrom": "S",
    "averageDurability": false,
    "name": "lancemount-twine",
    "output": {
      "type": "item",
      "code": "game:spear-{spear}"
    }
  },
  {
    "ingredientPattern": "STB",
    "ingredients": {
      "S": {
        "type": "item",
        "code": "game:spear-*",
        "name": "spear"
      },
      "T": {
        "type": "item",
        "code": "gunsofhistory:firelance-*"
      },
      "B": {
        "type": "item",
        "code": "game:leather-normal-*"
      }
    },
    "width": 3,
    "height": 1,
    "shapeless": true,
    "copyAttributesFrom": "S",
    "averageDurability": false,
    "name": "lancemount-leather",
    "output": {
      "type": "item",
      "code": "game:spear-{spear}"
    }
  }
]
```

</details>

</details>

<details><summary>步枪纸包弹、手枪纸包弹、大口径纸包弹、步枪亚麻布包弹、手枪亚麻布包弹、大口径亚麻布包弹 · papercartridge</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-rifle-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 步枪纸包弹<br><code>gunsofhistory:papercartridge-paper-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:minieball-rifle-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 步枪纸包弹<br><code>gunsofhistory:papercartridge-paper-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-pistol-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 手枪纸包弹<br><code>gunsofhistory:papercartridge-paper-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:minieball-pistol-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 手枪纸包弹<br><code>gunsofhistory:papercartridge-paper-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-shotgun-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 大口径纸包弹<br><code>gunsofhistory:papercartridge-paper-shotgun</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 6**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:shot-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 大口径纸包弹<br><code>gunsofhistory:papercartridge-paper-shotgun</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 7**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-rifle-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 步枪亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 8**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:minieball-rifle-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 步枪亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-rifle</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 9**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-pistol-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 手枪亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 10**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:minieball-pistol-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 手枪亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-pistol</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 11**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:roundball-shotgun-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 大口径亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-shotgun</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

**方案 12**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 W | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 G | 按标签匹配<br><code>gunsofhistory-gunpowder</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>gunsofhistory:shot-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 大口径亚麻布包弹<br><code>gunsofhistory:papercartridge-linen-shotgun</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
W
G
B
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-rifle-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-roundball-rifle",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-rifle"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:minieball-rifle-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-minieball-rifle",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-rifle"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-pistol-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-roundball-pistol",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-pistol"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:minieball-pistol-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-minieball-pistol",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-pistol"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-shotgun-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-roundball-shotgun",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-shotgun"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:shot-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-paper-shot",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-paper-shotgun"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-rifle-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-roundball-rifle",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-rifle"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:minieball-rifle-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-minieball-rifle",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-rifle"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-pistol-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-roundball-pistol",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-pistol"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:minieball-pistol-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-minieball-pistol",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-pistol"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:roundball-shotgun-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-roundball-shotgun",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-shotgun"
    }
  },
  {
    "ingredientPattern": "W,G,B",
    "ingredients": {
      "W": {
        "type": "block",
        "code": "game:linen-*"
      },
      "G": {
        "type": "item",
        "tags": [
          "gunsofhistory-gunpowder"
        ]
      },
      "B": {
        "type": "item",
        "code": "gunsofhistory:shot-*"
      }
    },
    "width": 1,
    "height": 3,
    "name": "papercartridge-linen-shot",
    "output": {
      "type": "item",
      "code": "gunsofhistory:papercartridge-linen-shotgun"
    }
  }
]
```

</details>

</details>

<details><summary>亚麻布弹垫、纸弹垫、皮革弹垫 · patch</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 投入 M | 变体材料（按代码匹配）<br><code>game:linen-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 生脂肪块<br><code>game:fat</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 亚麻布弹垫<br><code>gunsofhistory:patch-linen</code> | 16 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
KMF
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 投入 M | 羊皮纸<br><code>game:paper-parchment</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 生脂肪块<br><code>game:fat</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 纸弹垫<br><code>gunsofhistory:patch-paper</code> | 16 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
KMF
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 投入 M | 变体材料（按代码匹配）<br><code>game:leather-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 生脂肪块<br><code>game:fat</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 皮革弹垫<br><code>gunsofhistory:patch-leather</code> | 16 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
KMF
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "KMF",
    "ingredients": {
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      },
      "M": {
        "type": "block",
        "code": "game:linen-*"
      },
      "F": {
        "type": "item",
        "code": "game:fat"
      }
    },
    "width": 3,
    "height": 1,
    "name": "patch-linen",
    "output": {
      "type": "item",
      "code": "gunsofhistory:patch-linen",
      "stacksize": 16
    }
  },
  {
    "ingredientPattern": "KMF",
    "ingredients": {
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      },
      "M": {
        "type": "item",
        "code": "game:paper-parchment"
      },
      "F": {
        "type": "item",
        "code": "game:fat"
      }
    },
    "width": 3,
    "height": 1,
    "name": "patch-paper",
    "output": {
      "type": "item",
      "code": "gunsofhistory:patch-paper",
      "stacksize": 16
    }
  },
  {
    "ingredientPattern": "KMF",
    "ingredients": {
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      },
      "M": {
        "type": "item",
        "code": "game:leather-*"
      },
      "F": {
        "type": "item",
        "code": "game:fat"
      }
    },
    "width": 3,
    "height": 1,
    "name": "patch-leather",
    "output": {
      "type": "item",
      "code": "gunsofhistory:patch-leather",
      "stacksize": 16
    }
  }
]
```

</details>

</details>

<details><summary>火帽 · percussioncap</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 T | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-punch-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：1 |
| 投入 P | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 允许变体：['copper', 'brass'] |
| 投入 C | 底火药剂<br><code>gunsofhistory:primercompound</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 火帽<br><code>gunsofhistory:percussioncap</code> | 16 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
T
P
C
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "T,P,C",
    "ingredients": {
      "T": {
        "type": "item",
        "code": "gunsofhistory:gunsmithtool-punch-*",
        "isTool": true,
        "toolDurabilityCost": 1
      },
      "P": {
        "type": "item",
        "code": "game:metalplate-*",
        "allowedVariants": [
          "copper",
          "brass"
        ]
      },
      "C": {
        "type": "item",
        "code": "gunsofhistory:primercompound"
      }
    },
    "width": 1,
    "height": 3,
    "name": "percussioncap",
    "output": {
      "type": "item",
      "code": "gunsofhistory:percussioncap",
      "stacksize": 16
    }
  }
]
```

</details>

</details>

<details><summary>鹿角火药筒、羊角火药筒、变体材料（按代码匹配） · powderhorn</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:antler-{antler}-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 鹿角火药筒<br><code>gunsofhistory:powderhorn-antler</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ASK
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:antler-{horn}-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 羊角火药筒<br><code>gunsofhistory:powderhorn-horn</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ASK
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 P | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 2 | 未声明附加限制 |
| 投入 L | 变体材料（按代码匹配）<br><code>game:leather-normal-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 K | 刀<br><code>tool-knife</code> | 未声明；按配方类型判定 | 工具 |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:woodflask-{wood}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
PL
SK
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ASK",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:antler-{antler}-*"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      },
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      }
    },
    "allowedVariants": {
      "antler": [
        "whitetail",
        "redbrocket",
        "marsh",
        "water",
        "caribou",
        "pudu",
        "elk",
        "taruca",
        "guemal",
        "chital",
        "pampas",
        "fallow",
        "moose"
      ]
    },
    "width": 3,
    "height": 1,
    "shapeless": true,
    "name": "powderhorn-antler",
    "output": {
      "type": "item",
      "code": "gunsofhistory:powderhorn-antler"
    }
  },
  {
    "ingredientPattern": "ASK",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:antler-{horn}-*"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      },
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      }
    },
    "allowedVariants": {
      "horn": [
        "angora",
        "ibexalp",
        "ibexnub",
        "markhor",
        "mountain",
        "muskox",
        "nubian",
        "sirohi",
        "takingold",
        "turdag",
        "valais",
        "bighorn",
        "mouflon"
      ]
    },
    "width": 3,
    "height": 1,
    "shapeless": true,
    "name": "powderhorn-horn",
    "output": {
      "type": "item",
      "code": "gunsofhistory:powderhorn-horn"
    }
  },
  {
    "ingredientPattern": "PL,SK",
    "ingredients": {
      "P": {
        "type": "item",
        "code": "game:plank-*",
        "name": "wood",
        "quantity": 2
      },
      "L": {
        "type": "item",
        "code": "game:leather-normal-*"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      },
      "K": {
        "type": "item",
        "tags": [
          "tool-knife"
        ],
        "isTool": true
      }
    },
    "width": 2,
    "height": 2,
    "shapeless": true,
    "name": "woodflask",
    "output": {
      "type": "item",
      "code": "gunsofhistory:woodflask-{wood}"
    }
  }
]
```

</details>

</details>

<details><summary>弹药袋 · shootingpouch</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 L | 变体材料（按代码匹配）<br><code>game:leather-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 T | 亚麻线<br><code>game:flaxtwine</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 S | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 弹药袋<br><code>gunsofhistory:shootingpouch</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
LTL
_S_
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "LTL,_S_",
    "ingredients": {
      "L": {
        "type": "item",
        "code": "game:leather-*"
      },
      "T": {
        "type": "item",
        "code": "game:flaxtwine"
      },
      "S": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 3,
    "height": 2,
    "name": "shootingpouch",
    "output": {
      "type": "item",
      "code": "gunsofhistory:shootingpouch"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · firelance</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:firelance-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##########",
      "##########",
      "##########"
    ]
  ],
  "name": "Fire lance tube",
  "code": "firelance-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:firelance-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-pistol-long</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-pistol-long-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##############",
      "##############"
    ],
    [
      "##############",
      "##############"
    ]
  ],
  "name": "Long pistol barrel",
  "code": "gunbarrel-pistol-long-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-pistol-long-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-pistol-short</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-pistol-short-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "######",
      "######"
    ],
    [
      "######",
      "######"
    ]
  ],
  "name": "Short pistol barrel",
  "code": "gunbarrel-pistol-short-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-pistol-short-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-rifle-long</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-rifle-long-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "################",
      "################"
    ],
    [
      "################",
      "################"
    ]
  ],
  "name": "Long rifle barrel",
  "code": "gunbarrel-rifle-long-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-rifle-long-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-rifle-short</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-rifle-short-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "########",
      "########"
    ],
    [
      "########",
      "########"
    ]
  ],
  "name": "Short rifle barrel",
  "code": "gunbarrel-rifle-short-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-rifle-short-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-shotgun-long</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-shotgun-long-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "################",
      "################",
      "################"
    ],
    [
      "################",
      "################",
      "################"
    ]
  ],
  "name": "Long shotgun barrel",
  "code": "gunbarrel-shotgun-long-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-shotgun-long-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunbarrel-shotgun-short</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunbarrel-shotgun-short-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "########",
      "########",
      "########"
    ],
    [
      "########",
      "########",
      "########"
    ]
  ],
  "name": "Short shotgun barrel",
  "code": "gunbarrel-shotgun-short-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunbarrel-shotgun-short-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunsmithtool-punch</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-punch-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_##_",
      "_##_",
      "_##_",
      "####"
    ]
  ],
  "name": "Primer punch",
  "code": "gunsmithtool-punch-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunsmithtool-punch-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunsmithtool-reloadingpress</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-reloadingpress-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "########",
      "########",
      "##____##",
      "##____##",
      "##______",
      "########"
    ],
    [
      "########",
      "########",
      "##______",
      "##______",
      "##______",
      "########"
    ]
  ],
  "name": "Reloading press",
  "code": "gunsmithtool-reloadingpress-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunsmithtool-reloadingpress-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunsmithtool-riflingguide</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-riflingguide-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "#______________#",
      "################",
      "#_____________##"
    ]
  ],
  "name": "Rifling guide",
  "code": "gunsmithtool-riflingguide-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunsmithtool-riflingguide-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunsmithtool-vise</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunsmithtool-vise-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "######",
      "######",
      "______",
      "______",
      "######",
      "######"
    ],
    [
      "##__##",
      "##__##",
      "______",
      "______",
      "##__##",
      "##__##"
    ]
  ],
  "name": "Gunsmith vise",
  "code": "gunsmithtool-vise-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunsmithtool-vise-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunspring-batch</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-{metal}</code> | 4 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "######",
      "#_____",
      "______",
      "######",
      "#_____",
      "______",
      "######",
      "#_____",
      "______",
      "######",
      "#_____"
    ]
  ],
  "name": "Springs",
  "code": "gunspring-batch-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunspring-{metal}",
    "stacksize": 4
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · gunspring</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:gunspring-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "######",
      "#_____"
    ]
  ],
  "name": "Spring",
  "code": "gunspring-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:gunspring-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · guntrigger-lever</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:guntrigger-lever-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##########",
      "#_________"
    ]
  ],
  "name": "Trigger lever",
  "code": "guntrigger-lever-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:guntrigger-lever-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · guntrigger-trigger</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:guntrigger-trigger-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "###",
      "__#",
      "__#"
    ]
  ],
  "name": "Trigger",
  "code": "guntrigger-trigger-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:guntrigger-trigger-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · handcannontube</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:handcannontube-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "############",
      "############",
      "############"
    ],
    [
      "############",
      "############",
      "############"
    ]
  ],
  "name": "Hand cannon tube",
  "code": "handcannontube-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:handcannontube-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-cock</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-cock-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_##",
      "_#_",
      "##_",
      "#__",
      "##_"
    ]
  ],
  "name": "Cock",
  "code": "lockpart-cock-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-cock-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-frizzen</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-frizzen-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "###",
      "#__",
      "#__",
      "#__",
      "#__"
    ]
  ],
  "name": "Frizzen",
  "code": "lockpart-frizzen-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-frizzen-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-hammer</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-hammer-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##",
      "_#",
      "_#",
      "_#",
      "##"
    ]
  ],
  "name": "Hammer",
  "code": "lockpart-hammer-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-hammer-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-plate</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-plate-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "########",
      "########",
      "########"
    ]
  ],
  "name": "Lock plate",
  "code": "lockpart-plate-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-plate-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-serpentine</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-serpentine-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##__",
      "_#__",
      "_##_",
      "__#_",
      "__##"
    ]
  ],
  "name": "Serpentine",
  "code": "lockpart-serpentine-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-serpentine-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · lockpart-wheel</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:lockpart-wheel-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**操作顺序：** 准备上表投入，核对所属加工设备及条件，再检查产物。此文件未提供通用工作台摆放图；锻造、陶塑或特殊加工的形状见原始定义。

<details><summary>技术说明：完整配方</summary>


```json
{
  "ingredient": {
    "type": "item",
    "code": "game:ingot-*",
    "name": "metal",
    "allowedVariants": [
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "_##_",
      "####",
      "####",
      "_##_"
    ]
  ],
  "name": "Wheel",
  "code": "lockpart-wheel-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:lockpart-wheel-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · metalflask</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:metalflask-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "lead",
      "nickel",
      "tin",
      "zinc",
      "bismuth",
      "chromium",
      "electrum",
      "platinum",
      "titanium",
      "molybdochalkos",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "__##__",
      "_####_",
      "######",
      "######",
      "######",
      "######",
      "_####_"
    ]
  ],
  "name": "Metal powder flask",
  "code": "metalflask-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:metalflask-{metal}"
  }
}
```

</details>

</details>

<details><summary>变体材料（按代码匹配） · spanner</summary>

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 产物 | 变体材料（按代码匹配）<br><code>gunsofhistory:spanner-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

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
      "brass",
      "tinbronze",
      "bismuthbronze",
      "blackbronze",
      "silver",
      "gold",
      "iron",
      "meteoriciron",
      "steel"
    ]
  },
  "pattern": [
    [
      "##________",
      "##########",
      "##_____###"
    ]
  ],
  "name": "Spanner",
  "code": "spanner-{metal}",
  "output": {
    "type": "item",
    "code": "gunsofhistory:spanner-{metal}"
  }
}
```

</details>

</details>
<!-- generated:end -->
