<!-- generated:start -->
# Yang 运输系统：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：YTT：连接杆


连接杆是一种用于把 [handbook://yangtransport:railtransport] 车辆连接到 [handbook://yangtransport:railtransport] 编组，或从编组中拆下车辆的工具。这个过程和给活体动物拴绳有些相似，只不过对于 [handbook://yangtransport:mechanized_transport] 机械化运输来说，粗糙的绳索被专用工具取代了。

[yangtransport:linkagepole-cupronickel]

要把车辆连接进编组，先把 [handbook://item-yangtransport:linkagepole-cupronickel] 连接杆拿在手中。你会立刻发现，附近的车辆会在手持此工具时高亮显示。

每辆车外侧的一圈细线会通过颜色表示它属于哪个编组。同一编组内的所有车辆都会使用相同颜色，因此很容易分辨独立车辆与已经连接的车辆。

对于轨距更大的车辆，你会看到车体内部以一整块颜色闪烁。这是碰撞箱指示器，用来显示你应该点击哪个区域才能让操作被识别。点击高亮区域以外的位置很可能不会生效。

明白这些显示含义后，拿着连接杆对一辆独立车辆使用 rightmouse，然后再对附近想要连接的另一辆车或另一个编组使用 rightmouse。车辆必须彼此足够接近才能连接，所以有时需要让机车倒车，把车辆拉近到能够连接的位置。

连接成功后，聊天栏会出现提示，而新连接车辆的指示颜色也会与整个编组统一。

要把车辆从编组中断开，可以使用 leftmouse。根据具体情况，这可能会把一个编组分成两个，也可能只是让选中的车辆变为独立状态。

## 手册 2：YTT：机械化运输（入门）


Yang's Transport Tycoon 欢迎你进入机械化运输时代！

机械化运输涵盖所有能够通过机械方式自行推进的车辆，往往会利用神奇的 [handbook://yangtransport:portablesteam] 便携式蒸汽机。机械化运输拥有许多驮畜无法比拟的优势，例如更高的载货量、更快的速度，以及能够组成 [handbook://yangtransport:railautomation] 自动化编组，在保持高速的同时将大量货物和乘客运往遥远地点。

开始旅程时，我们建议先制作一台 [handbook://block-yangtransport:steamengine-primitive-north] 原始蒸汽机，然后仔细阅读 [handbook://yangtransport:railtransport] 铁路运输指南。机械化运输无论建造还是维护都不便宜，但带来的收益完全值得这些成本。

-- Yang Wen Li 与 Yang's Transport Tycoon 开发团队

## 手册 3：YTT：多功能工具与诊断


多功能工具是一类用于提供详细诊断信息的物品，专门帮助理解模组中较复杂的部分。本质上，它是一种更具沉浸感的调试信息查看方式。

铁路多功能工具

[handbook://item-yangtransport:nerdtool-iron] 铁路多功能工具结合了扳手、轨距规和卡尺的用途，可以显示玩家所选择铁路轨道的相关信息。

净空模式：在此模式下，轨道会根据是否有足够空间让机车通过而改变颜色。如果净空不足，轨道会显示为红色，同时所有阻碍轨道净空的方块都会闪烁高亮。

信号模式：在此模式下，可以选择一段轨道来读取其占用状态。绿色表示区域空闲，黄色表示已被占用，红色表示被阻塞（已经被占用且没有可用出口）。工具还会高亮构成该信号区边界的所有信号，并显示指向它们的辅助线和颜色，帮助判断是否允许进入。占用该区域的编组会以洋红色高亮。

你也可以直接选择单个信号来查看其状态，而且只消耗一半的工具耐久。不过通常点击轨道更有利于理解整个占用区的状态。

## 手册 4：YTT：便携式蒸汽机


便携式蒸汽机是一类用部分功率和效率换取紧凑体积的蒸汽机，可作为其他机械装置的合成部件。在 Yang's Transport Tycoon 中，这些发动机主要用于制造 [handbook://yangtransport:railtransport] 机车，但也可以单独作为 [handbook://gamemechanicinfo-mechanicalpower] 机械动力来源。风车能够免费产生不稳定但很高的功率，而便携式蒸汽机则会消耗可燃燃料和工作流体，换来较小但固定的功率输出。

[yangtransport:steamengine-primitive-north]    [yangtransport:steamengine-simple-north]    [yangtransport:steamengine-standard-north]    [yangtransport:steamengine-advanced-north]

这些发动机无法在功率上与可再生能源竞争，但它们不依赖周围环境，这是最大的特点。因此，在地下深处或其他缺少风与流水、无法为工坊提供动力的地方，它们会成为非常有价值的能源来源。

便携式蒸汽机操作

无论是以方块形式放置，还是作为 [handbook://yangtransport:railtransport] 机车的一部分，工作方式都相同。对便携式蒸汽机使用 rightmouse 即可通过界面管理其运行。

燃料：首先需要向发动机中放入燃料。任何可燃物都可以作为燃料。对于不会向外部输出蒸汽的便携式发动机，功率输出直接取决于发动机温度，多余的热量会被浪费。因此，高燃烧温度燃料只有在温度上限更高的高级发动机上才有意义。为了获得最佳效率，应使用能够达到发动机红线温度的燃料中，燃烧时间最长的那一种。

工作液：湖中的清水是最好的工作液，但也可以使用掺杂液体（例如海水或化学溶液），代价是效率降低。易燃液体同样可以加入蒸汽机，但它们会在锅炉内部失控燃烧，消耗速度极快。如果再搭配能够燃烧到红线温度以上的燃料，就会非常危险。

点火：发动机需要火源才能点燃。最简单的方法是把火把放在副手，然后在发动机界面中选择“点燃燃料”。

目标温度：只要工作流体没有着火，就可以通过滑块设置发动机的“目标温度”。发动机温度不会继续升高到该值以上，如果当前温度已经更高，则会逐渐降低到目标值。请注意温度滑块上方的“红线指示器”——一个红色三角形，它表示发动机安全运行的最高温度。超过这个限制可能导致锅炉爆炸。

排放蒸汽与排出流体：按下“排放蒸汽”按钮，可以立刻释放压力并让发动机朝目标温度下降，这也有助于降低熄灭锅炉所需的代价。要收起发动机，必须先把内部的所有液体排空。

信息面板：发动机界面的右侧会动态提供建议、警告和发动机信息。第一次学习操作发动机时，请多留意这里。

## 手册 5：YTT：铁路自动化


随着铁路网络在规模和复杂度上不断增长，你会发现需要运营的线路数量最终会超过拥有足够技能来驾驶这些机车的炽天使人数。

自动化是通往无限扩张的道路。 [handbook://item-yangtransport:conductorlocust] 列车长蝗虫可以全天候操作机械，在密集、复杂而庞大的网络中顺利导航，而且永远不会成立工会。

因此，任何有志于成为铁路巨头的人，都应该在真正铺设轨道之前先规划好信号网络，确保铁路在运输需求增加的那一刻就有能力承受流量。事后改造老铁路可能非常昂贵。

信号与安全

[yangtransport:wagonrails_signal-ne-wood]    [yangtransport:widerails_oneway-ne-wood]    [yangtransport:widerails_chain-ne-metal]

蝗虫能否安全、高效地在你的铁路网中导航，完全取决于信号系统的质量。对于新手，建议大量使用单向信号，并建设双线铁路，以避免死锁。对于高级玩家，组合使用所有类型的信号可以让列车在避免碰撞和死锁的同时保持持续、不中断的流动。 [handbook://yangtransport:railsignals]  在此了解更多信号知识。

列车长蝗虫

并不是任何蝗虫都能胜任这项工作。你的蝗虫必须获得认证，才能操作重型设备。可以将 [handbook://item-yangtransport:conductorhat] 列车长帽与 [handbook://item-creature-locust-bronze-hacked] 被骇入的青铜蝗虫组合，制作成 [handbook://item-yangtransport:conductorlocust] 列车长蝗虫。

[yangtransport:conductorlocust]

拿到蝗虫后，可以把它放到矿车平板或机车司机座位上。然后对蝗虫使用 secondarymouse，设置需要访问的车站时刻表。只要发动机已经点火并且找到通往下一个目的地的路径，蝗虫就会立即开始驾驶。如果蝗虫卡住了，请再次检查你的信号。

这些小家伙天生聪明，总是躁动个不停。我们很多人都把它们当宠物：既能在工坊里作伴，也能在矿车轨道上当司机。

车站与时刻表

没有目的地，就不可能有时刻表！因此，你应该在路线上的关键地点放置车站标记方块。每个车站方块都有一块写着站名的牌子，这个名称会作为时刻表中的识别符。使用 shift 和 secondarymouse 可以重命名车站。

[yangtransport:wagonrails_station-ne-wood]    [yangtransport:widerails_station-ne-metal]

大型车站往往需要不止一个停靠点来满足吞吐量需求。你可以把多个车站标记改成同一个名称，它们就会成为同一车站内相互独立的站台，使多个编组可以同时并排停靠。必须确保每个站台都有信号保护，最好在进入各独立站台的分岔入口处放置连锁信号。别忘了阅读 [handbook://yangtransport:railsignals] 铁路信号相关内容。

## 手册 6：YTT：铁路运输（铁路、列车与矿车）


铁路运输指所有沿轨道移动的车辆，并进一步按照轨道“轨距”分类。无论轨距如何，所有铁路运输都遵循“编组”这一形式：多辆车厢连接在一起，由前方的机车驱动。每个编组只能有一台机车，因此编组长度取决于这台机车能否克服整个编组的总重量，而多余的功率会直接转化为更高的移动速度。

机车与车厢（车辆）

机车和车厢的区别在于各自的作用。机车单纯负责提供牵引力，没有机车牵引，编组就无法移动。车厢则为编组提供货物或乘客容量，使其能够运输物资和人员。有些车厢用途灵活，可以承担多种任务；另一些则用途固定，但能更高效地完成特定工作。

随着你使用更高级、更强力的车辆，通常可以用 [handbook://item-hammer-iron] 锤子和 [handbook://item-wrench-iron] 扳手拆解旧车辆，回收一部分制作材料。

组建编组与铺设轨道

选好适合任务的轨距后，需要用 [handbook://yangtransport:linkagepoles] 连接杆把 [handbook://yangtransport:portablesteam] 机车和车厢组成编组。然后就要进入荒野，为铁路网络勘测最佳路线并开始铺轨。上坡和急弯都会带来速度惩罚，因此应提前规划，让路线尽可能平顺缓和。

收起已经放置的车厢和机车（包括脱轨车辆）

把车厢（或机车）放到轨道上后，仍可以再次收起。先使用 [handbook://yangtransport:linkagepoles] YTT：连接杆让车厢脱离编组，然后空手对它按下 sneak 和 secondarymouse。脱轨车辆也适用同样的方法。

在收起车厢前，必须先清空其中的所有内容物。

隧道轨距（矿车）

“隧道轨距”是最小的轨距，所有轨道都能放进 1x1 的空间，因此天然适合洞穴网络、矿井和拥挤工厂等狭小区域。这种轨距在“大机器”的建造过程中被广泛用于地下，尤其是在工程后期——那时煤炭已经比维持搬运工体力所需的食物更加充足……

[yangtransport:enginecart-primitive]    [yangtransport:enginecart-simple]    [yangtransport:enginecart-standard]    [yangtransport:minecart]    [yangtransport:wagonrails-straight-ne-wood]

牵引机车（或矿车）使用这种轨距。它们体积小、速度慢，但能够拉动长长的平板货车编组，把大量资源从采集地点运送到生产中心。平板货车用途非常灵活：空车时可以坐人，也可以放置储物方块运输货物，甚至可以放置灯笼，在行驶时照亮整列编组。

标准轨（全尺寸列车）

这种轨距专为高速运输而生。这些钢铁巨兽能够把世界各处残存的村庄与聚落连接起来，让人们比以往更快、更安全地抵达目的地。

[yangtransport:sglocomotive-primitive]    [yangtransport:sglocomotive-simple]    [yangtransport:sglocomotive-standard]    [yangtransport:sgwagon_early_boxcar]    [yangtransport:sgwagon_passenger]    [yangtransport:widerails_straight-ns-metal]

通过专用车厢仍然可以运输货物，但标准轨更偏向大规模客运。金属轨道配合高级机车，可以轻易把十几名玩家原本需要数天的旅程缩短到几分钟。

信号与自动化

你可以让自动机械协助运营不断扩张的运输帝国。列车长蝗虫能够遵循时刻表，并在复杂的信号网络中自动导航。

[yangtransport:conductorlocust]    [yangtransport:widerails_chain-ne-metal]

自动化编组的效率和安全性取决于你的信号系统设计。因此，有经验的铁路工程师对任何聚落都非常有价值。想进一步了解自动化，请访问专门的 [handbook://yangtransport:railautomation] 铁路自动化页面。

## 手册 7：YTT：铁路信号


铁路信号是 [handbook://yangtransport:railautomation] 铁路自动化不可或缺的关键组成部分。它们可以把铁路网络划分为不同的闭塞区段，使自动化编组能够安全地在整个网络中寻路。

两个信号之间的一段轨道称为一个“闭塞区段”，信号会显示其两侧区段是否被占用。为了避免碰撞，自动化编组绝不会进入已经被占用的闭塞，因此一个闭塞区段（如果列车足够长，也可能是一组区段）同一时间只会被一个编组占用。

由于移动需要空闲闭塞，因此即使只是两列编组共用一条环线的基本情况，也需要三个闭塞才能正常运行。只有两个闭塞会导致彼此占住对方所需的区段而形成死锁。只有一个共享闭塞会导致碰撞，而超过三个闭塞则可以更细致地控制每个编组能够安全前进的距离。

闭塞信号

[yangtransport:wagonrails_signal-ne-wood]    [yangtransport:widerails_signal-ne-metal]

闭塞信号是最简单的信号类型，允许双向进入，并把网络划分为独立的“占用闭塞”，每个闭塞同一时间只能有一台机车占用。如果一台机车占据了当前信号与下一信号之间的轨道闭塞，所有指向该区段的信号都会变红，并在该区段清空之前禁止进入，从而确保无碰撞通行。

对于使用简单环线、处理少量编组的新手而言，闭塞信号非常好用。但随着网络越来越复杂，这类信号更容易造成死锁，因此会逐渐不再理想。

单向信号

[yangtransport:wagonrails_oneway-ne-metal]    [yangtransport:widerails_oneway-ne-metal]

单向信号是闭塞信号的单方向版本，只允许从一个方向进入。它非常适合控制大型网络中的机车流向。

任何像样的铁路网络都应该把它作为主要信号类型。避免死锁的最佳方式，是建设双线铁路，让每一条轨道只允许一个方向的交通。

连锁信号

[yangtransport:wagonrails_chain-ne-wood]    [yangtransport:widerails_chain-ne-metal]

连锁信号是单向信号的高级变体，它会根据前方闭塞的状态决定自己的状态，并把是否允许前进的判断交给更前方的区段。简单来说，只有当编组也能离开连锁信号所在闭塞时，它才会进入该闭塞。

当连锁信号显示黄灯时，自动化编组会根据自己离开连锁信号闭塞后打算经过的区段，自行判断是否拥有通行权。如果该区段已被占用，它可能会在决定停车前尝试其他路线。

因此，连锁信号非常适合防止道岔处的死锁，也能帮助多站台车站维持稳定吞吐量。

有效使用信号 （其他建议）

信号有多有效，取决于你有多会规划。

首先要记住，一个信号闭塞会从任意一个信号延伸到与它相连的所有信号。只要忘记在分岔出口放置信号，就很容易产生过大的闭塞。

多线铁路的建造成本很高，但设计非常安全。如果你对自己的铁路设计能力没有信心，就使用单向信号方案。

优秀的铁路工程师对多人聚落来说，价值可以和当地铁匠一样高。请善待他们，并在他们建议如何更好地使用连锁信号时认真听取意见。

## 配方清单

每个折叠项保留完整配方；`ingredients` 是投入，`output` 是产物，`pattern` 是网格或逐层锻造/陶塑图。

<details><summary>平板货车、原始牵引机车、简易牵引机车、牵引机车 · minecarts</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 2 | 未声明附加限制 |
| 投入 B | 铁棒<br><code>game:rod-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 2 | 未声明附加限制 |
| 投入 B | 铜棒<br><code>game:rod-copper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 平板货车<br><code>yangtransport:minecart</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-primitive-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 木质制动器<br><code>game:brake-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 原始牵引机车<br><code>yangtransport:enginecart-primitive</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_A
BC
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-simple-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 离合器<br><code>game:clutch-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 简易牵引机车<br><code>yangtransport:enginecart-simple</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_A
BC
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 传动器<br><code>game:transmission-ns</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-standard-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 牵引机车<br><code>yangtransport:enginecart-standard</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AB
_C
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ABA",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 2
      },
      "B": {
        "type": "item",
        "code": "game:rod-iron"
      }
    },
    "width": 3,
    "height": 1,
    "output": {
      "type": "item",
      "code": "yangtransport:minecart",
      "quantity": 2
    }
  },
  {
    "ingredientPattern": "ABA",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 2
      },
      "B": {
        "type": "item",
        "code": "game:rod-copper"
      }
    },
    "width": 3,
    "height": 1,
    "output": {
      "type": "item",
      "code": "yangtransport:minecart"
    }
  },
  {
    "ingredientPattern": "_A,BC",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:steamengine-primitive-north"
      },
      "B": {
        "type": "block",
        "code": "game:brake-north"
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:enginecart-primitive"
    }
  },
  {
    "ingredientPattern": "_A,BC",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:steamengine-simple-north"
      },
      "B": {
        "type": "block",
        "code": "game:clutch-north"
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:enginecart-simple"
    }
  },
  {
    "ingredientPattern": "AB,_C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:transmission-ns"
      },
      "B": {
        "type": "block",
        "code": "yangtransport:steamengine-standard-north"
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:enginecart-standard"
    }
  }
]
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · signals</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-wood</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-metal</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
A
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-wood</code> | 4 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-metal</code> | 4 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_chain-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
_A_
```

**方案 6**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_chain-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
_A_
```

**方案 7**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-wood</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 8**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-wood</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 9**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-metal</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 10**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_oneway-ne-metal</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_signal-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 11**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
A
```

**方案 12**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
A
```

**方案 13**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 4 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 14**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 4 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 15**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_chain-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
_A_
```

**方案 16**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_chain-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
_A_
```

**方案 17**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-wood</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 18**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-wood</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-wood</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 19**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-metal</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 20**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_oneway-ne-metal</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_signal-ne-metal</code> | 4 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：1。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
```

**方案 21**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 牌匾<br><code>game:plaque-fancy-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_station-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
C
```

**方案 22**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 牌匾<br><code>game:plaque-fancy-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails_station-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
C
```

**方案 23**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 牌匾<br><code>game:plaque-fancy-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_station-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
C
```

**方案 24**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 牌匾<br><code>game:plaque-fancy-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:lantern-small-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_station-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
C
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-wood",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_signal-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B,A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-metal",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_signal-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-wood",
        "quantity": 4
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_oneway-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-metal",
        "quantity": 4
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_oneway-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "AAA,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_oneway-ne-wood"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_chain-ne-wood"
    }
  },
  {
    "ingredientPattern": "AAA,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_oneway-ne-metal"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_chain-ne-metal"
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_signal-ne-wood",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_oneway-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_oneway-ne-wood",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_signal-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_signal-ne-metal",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_oneway-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:wagonrails_oneway-ne-metal",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_signal-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B,A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_signal-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B,A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_signal-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood",
        "quantity": 4
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_oneway-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal",
        "quantity": 4
      },
      "B": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_oneway-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "AAA,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_oneway-ne-wood"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_chain-ne-wood"
    }
  },
  {
    "ingredientPattern": "AAA,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_oneway-ne-metal"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_chain-ne-metal"
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_signal-ne-wood",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_oneway-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_oneway-ne-wood",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_signal-ne-wood",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_signal-ne-metal",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_oneway-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_oneway-ne-metal",
        "quantity": 4
      }
    },
    "width": 1,
    "height": 1,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_signal-ne-metal",
      "quantity": 4
    }
  },
  {
    "ingredientPattern": "A,B,C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:plaque-fancy-*"
      },
      "B": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-wood"
      },
      "C": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_station-ne-wood"
    }
  },
  {
    "ingredientPattern": "A,B,C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:plaque-fancy-*"
      },
      "B": {
        "type": "block",
        "code": "yangtransport:wagonrails-straight-ne-metal"
      },
      "C": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails_station-ne-metal"
    }
  },
  {
    "ingredientPattern": "A,B,C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:plaque-fancy-*"
      },
      "B": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      },
      "C": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_station-ne-wood"
    }
  },
  {
    "ingredientPattern": "A,B,C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:plaque-fancy-*"
      },
      "B": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      },
      "C": {
        "type": "block",
        "code": "game:lantern-small-*"
      }
    },
    "width": 1,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_station-ne-metal"
    }
  }
]
```

</details>

</details>

<details><summary>原始机车、简易机车、标准机车、高级机车、标准轨棚车、标准轨客车、标准轨货运车厢、标准轨客运车厢、标准轨冷藏棚车 · standardgaugecarts</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 木桶<br><code>game:barrel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:boatseat-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-primitive-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 变体材料（按代码匹配）<br><code>game:planks-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 E | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 产物 | 原始机车<br><code>yangtransport:sglocomotive-primitive</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABC
DDD
E_E
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 漏斗<br><code>game:hopper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:boatseat-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-simple-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 变体材料（按代码匹配）<br><code>game:planks-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 E | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 2 | 允许变体：['brass', 'tinbronze', 'bismuthbronze', 'blackbronze'] |
| 投入 F | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 投入 G | 传动器<br><code>game:transmission-ns</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 简易机车<br><code>yangtransport:sglocomotive-simple</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABC
DEE
FGF
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>game:cokeovendoor-closed-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:boatseat-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-standard-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 铁板<br><code>game:metalplate-iron</code> | 2 | 未声明附加限制 |
| 投入 E | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 投入 F | 离合器<br><code>game:clutch-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 标准机车<br><code>yangtransport:sglocomotive-standard</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABC
DDD
EFE
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>game:cokeovendoor-closed-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 钢箍<br><code>game:hoop-steel</code> | 4 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-advanced-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 重型钢支架<br><code>game:bracket-heavy-steel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 E | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 投入 F | 小型四向钢轮毂<br><code>game:hub-light4way-steel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 高级机车<br><code>yangtransport:sglocomotive-advanced</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABC
DDD
EFE
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铁板<br><code>game:metalplate-iron</code> | 2 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>game:trunk-east</code> | 2 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 产物 | 标准轨棚车<br><code>yangtransport:sgwagon_boxcar</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
AAA
C_C
```

**方案 6**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铁板<br><code>game:metalplate-iron</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:boatseat-*</code> | 6 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 产物 | 标准轨客车<br><code>yangtransport:sgwagon_passenger</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
AAA
C_C
```

**方案 7**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>game:crate</code> | 2 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:planks-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 铜棒<br><code>game:rod-copper</code> | 2 | 未声明附加限制 |
| 投入 D | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 产物 | 标准轨货运车厢<br><code>yangtransport:sgwagon_early_boxcar</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
BCB
D_D
```

**方案 8**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:planks-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:boatseat-*</code> | 4 | 未声明附加限制 |
| 投入 C | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 产物 | 标准轨客运车厢<br><code>yangtransport:sgwagon_early_passenger</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
AAA
C_C
```

**方案 9**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 钢板<br><code>game:metalplate-steel</code> | 2 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>game:trunk-east</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 重型钢支架<br><code>game:bracket-heavy-steel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 平板货车<br><code>yangtransport:minecart</code> | 2 | 未声明附加限制 |
| 投入 E | 钢棒<br><code>game:rod-steel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 标准轨冷藏棚车<br><code>yangtransport:sgwagon_fridge</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
CCC
DED
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ABC,DDD,E_E",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:barrel"
      },
      "B": {
        "type": "item",
        "code": "game:boatseat-*"
      },
      "C": {
        "type": "block",
        "code": "yangtransport:steamengine-primitive-north"
      },
      "D": {
        "type": "block",
        "code": "game:planks-*"
      },
      "E": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sglocomotive-primitive"
    }
  },
  {
    "ingredientPattern": "ABC,DEE,FGF",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:hopper"
      },
      "B": {
        "type": "item",
        "code": "game:boatseat-*"
      },
      "C": {
        "type": "block",
        "code": "yangtransport:steamengine-simple-north"
      },
      "D": {
        "type": "block",
        "code": "game:planks-*"
      },
      "E": {
        "type": "item",
        "code": "game:metalplate-*",
        "allowedVariants": [
          "brass",
          "tinbronze",
          "bismuthbronze",
          "blackbronze"
        ],
        "quantity": 2
      },
      "F": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      },
      "G": {
        "type": "block",
        "code": "game:transmission-ns"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sglocomotive-simple"
    }
  },
  {
    "ingredientPattern": "ABC,DDD,EFE",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:cokeovendoor-closed-north"
      },
      "B": {
        "type": "item",
        "code": "game:boatseat-*"
      },
      "C": {
        "type": "block",
        "code": "yangtransport:steamengine-standard-north"
      },
      "D": {
        "type": "item",
        "code": "game:metalplate-iron",
        "quantity": 2
      },
      "E": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      },
      "F": {
        "type": "block",
        "code": "game:clutch-north"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sglocomotive-standard"
    }
  },
  {
    "ingredientPattern": "ABC,DDD,EFE",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:cokeovendoor-closed-north"
      },
      "B": {
        "type": "item",
        "code": "game:hoop-steel",
        "quantity": 4
      },
      "C": {
        "type": "block",
        "code": "yangtransport:steamengine-advanced-north"
      },
      "D": {
        "type": "item",
        "code": "game:bracket-heavy-steel"
      },
      "E": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      },
      "F": {
        "type": "item",
        "code": "game:hub-light4way-steel"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sglocomotive-advanced"
    }
  },
  {
    "ingredientPattern": "ABA,AAA,C_C",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:metalplate-iron",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:trunk-east",
        "quantity": 2
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sgwagon_boxcar"
    }
  },
  {
    "ingredientPattern": "ABA,AAA,C_C",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:metalplate-iron",
        "quantity": 2
      },
      "B": {
        "type": "item",
        "code": "game:boatseat-*",
        "quantity": 6
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sgwagon_passenger"
    }
  },
  {
    "ingredientPattern": "AAA,BCB,D_D",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:crate",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:planks-*"
      },
      "C": {
        "type": "item",
        "code": "game:rod-copper",
        "quantity": 2
      },
      "D": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sgwagon_early_boxcar"
    }
  },
  {
    "ingredientPattern": "ABA,AAA,C_C",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:planks-*"
      },
      "B": {
        "type": "item",
        "code": "game:boatseat-*",
        "quantity": 4
      },
      "C": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sgwagon_early_passenger"
    }
  },
  {
    "ingredientPattern": "ABA,CCC,DED",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:metalplate-steel",
        "quantity": 2
      },
      "B": {
        "type": "block",
        "code": "game:trunk-east"
      },
      "C": {
        "type": "item",
        "code": "game:bracket-heavy-steel"
      },
      "D": {
        "type": "item",
        "code": "yangtransport:minecart",
        "quantity": 2
      },
      "E": {
        "type": "item",
        "code": "game:rod-steel"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:sgwagon_fridge"
    }
  }
]
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · standardgaugerails</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 48 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ABA
ABA
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铁棒<br><code>game:rod-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 192 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ABA
ABA
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_turn_sharp-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AA
_A
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_turn_wide-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
__A
__A
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_slope_short-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_A
AB
```

**方案 6**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_slope_long-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_AA
AAB
```

**方案 7**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_fork-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A_A
_A_
_A_
```

**方案 8**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_swerve-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A__
_A_
__A
```

**方案 9**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_swerve-ne-wood</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
__A
_A_
A__
```

**方案 10**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_turn_sharp-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AA
_A
```

**方案 11**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_turn_wide-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AAA
__A
__A
```

**方案 12**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_slope_short-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_A
AB
```

**方案 13**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_slope_long-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_AA
AAB
```

**方案 14**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_fork-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A_A
_A_
_A_
```

**方案 15**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_swerve-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A__
_A_
__A
```

**方案 16**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_straight-ns-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:widerails_swerve-ne-metal</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
__A
_A_
A__
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ABA,ABA,ABA",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:supportbeam-*"
      },
      "B": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 4
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_straight-ns-wood",
      "quantity": 48
    }
  },
  {
    "ingredientPattern": "ABA,ABA,ABA",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-iron"
      },
      "B": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 4
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_straight-ns-metal",
      "quantity": 192
    }
  },
  {
    "ingredientPattern": "AA,_A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_turn_sharp-ne-wood"
    }
  },
  {
    "ingredientPattern": "AAA,__A,__A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_turn_wide-ne-wood"
    }
  },
  {
    "ingredientPattern": "_A,AB",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      },
      "B": {
        "type": "block",
        "code": "game:supportbeam-*"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_slope_short-ne-wood"
    }
  },
  {
    "ingredientPattern": "_AA,AAB",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      },
      "B": {
        "type": "block",
        "code": "game:supportbeam-*"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_slope_long-ne-wood"
    }
  },
  {
    "ingredientPattern": "A_A,_A_,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_fork-ne-wood"
    }
  },
  {
    "ingredientPattern": "A__,_A_,__A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_swerve-ne-wood"
    }
  },
  {
    "ingredientPattern": "__A,_A_,A__",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-wood"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_swerve-ne-wood"
    }
  },
  {
    "ingredientPattern": "AA,_A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_turn_sharp-ne-metal"
    }
  },
  {
    "ingredientPattern": "AAA,__A,__A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_turn_wide-ne-metal"
    }
  },
  {
    "ingredientPattern": "_A,AB",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      },
      "B": {
        "type": "block",
        "code": "game:supportbeam-*"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_slope_short-ne-metal"
    }
  },
  {
    "ingredientPattern": "_AA,AAB",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      },
      "B": {
        "type": "block",
        "code": "game:supportbeam-*"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_slope_long-ne-metal"
    }
  },
  {
    "ingredientPattern": "A_A,_A_,_A_",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_fork-ne-metal"
    }
  },
  {
    "ingredientPattern": "A__,_A_,__A",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_swerve-ne-metal"
    }
  },
  {
    "ingredientPattern": "__A,_A_,A__",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "yangtransport:widerails_straight-ns-metal"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:widerails_swerve-ne-metal"
    }
  }
]
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · steamengines</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铜棒<br><code>game:rod-copper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 木桶<br><code>game:barrel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>game:windmillrotor-wood-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 铜板<br><code>game:metalplate-copper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-primitive-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A__
ABC
_D_
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:metalplate-*</code> | 未声明；按配方类型判定 | 允许变体：['brass', 'tinbronze', 'bismuthbronze', 'blackbronze'] |
| 投入 B | 锅炉<br><code>game:verticalboiler-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 阿基米德螺旋泵<br><code>game:archimedesscrew-straight</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 名称未汉化（见物品代码）<br><code>game:windmillrotor-wood-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-simple-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ACD
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铁棒<br><code>game:rod-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 名称未汉化（见物品代码）<br><code>game:windmillrotor-metal-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 铁板<br><code>game:metalplate-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-standard-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
_A
AB
CC
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铜棒<br><code>game:rod-copper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 钛锭<br><code>game:ingot-titanium</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>game:waterwheel-3m-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 铆接钛块<br><code>game:metalblock-new-riveted-titanium</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-advanced-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ACA
_D_
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铜棒<br><code>game:rod-copper</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 重型钢支架<br><code>game:bracket-heavy-steel</code> | 2 | 未声明附加限制 |
| 投入 C | 名称未汉化（见物品代码）<br><code>game:waterwheel-3m-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 D | 变体材料（按代码匹配）<br><code>game:wrench-*</code> | 未声明；按配方类型判定 | 工具；耐久消耗：200 |
| 投入 E | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-standard-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 F | 铆接钢块<br><code>game:metalblock-new-riveted-steel</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:steamengine-advanced-north</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ACA
DEF
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "A__,ABC,_D_",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-copper"
      },
      "B": {
        "type": "block",
        "code": "game:barrel"
      },
      "C": {
        "type": "block",
        "code": "game:windmillrotor-wood-north"
      },
      "D": {
        "type": "item",
        "code": "game:metalplate-copper"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:steamengine-primitive-north"
    }
  },
  {
    "ingredientPattern": "ABA,ACD",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:metalplate-*",
        "allowedVariants": [
          "brass",
          "tinbronze",
          "bismuthbronze",
          "blackbronze"
        ]
      },
      "B": {
        "type": "block",
        "code": "game:verticalboiler-*"
      },
      "C": {
        "type": "block",
        "code": "game:archimedesscrew-straight"
      },
      "D": {
        "type": "block",
        "code": "game:windmillrotor-wood-north"
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:steamengine-simple-north"
    }
  },
  {
    "ingredientPattern": "_A,AB,CC",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-iron"
      },
      "B": {
        "type": "block",
        "code": "game:windmillrotor-metal-north"
      },
      "C": {
        "type": "item",
        "code": "game:metalplate-iron"
      }
    },
    "width": 2,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:steamengine-standard-north"
    }
  },
  {
    "ingredientPattern": "ABA,ACA,_D_",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-copper"
      },
      "B": {
        "type": "item",
        "code": "game:ingot-titanium"
      },
      "C": {
        "type": "block",
        "code": "game:waterwheel-3m-north"
      },
      "D": {
        "type": "block",
        "code": "game:metalblock-new-riveted-titanium"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:steamengine-advanced-north"
    }
  },
  {
    "ingredientPattern": "ABA,ACA,DEF",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-copper"
      },
      "B": {
        "type": "item",
        "code": "game:bracket-heavy-steel",
        "quantity": 2
      },
      "C": {
        "type": "block",
        "code": "game:waterwheel-3m-north"
      },
      "D": {
        "type": "item",
        "code": "game:wrench-*",
        "isTool": true,
        "toolDurabilityCost": 200
      },
      "E": {
        "type": "block",
        "code": "yangtransport:steamengine-standard-north"
      },
      "F": {
        "type": "block",
        "code": "game:metalblock-new-riveted-steel"
      }
    },
    "width": 3,
    "height": 3,
    "output": {
      "type": "block",
      "code": "yangtransport:steamengine-advanced-north"
    }
  }
]
```

</details>

</details>

<details><summary>变体材料（按代码匹配）、名称未汉化（见物品代码）、列车长帽、列车长蝗虫 · tools</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:rod-*</code> | 未声明；按配方类型判定 | 允许变体：['copper', 'tinbronze', 'bismuthbronze', 'blackbronze', 'cupronickel', 'iron', 'steel', 'meteoriciron'] |
| 投入 B | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>yangtransport:linkagepole-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A_
_B
_B
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 黄铜锭<br><code>game:ingot-brass</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 木棍<br><code>game:stick</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:linkagepole-brass</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：3。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A_
_B
_B
```

**方案 3**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 布料<br><code>game:cloth-plain</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 锡铜剪刀<br><code>game:shears-tinbronze</code> | 未声明；按配方类型判定 | 工具 |
| 投入 C | 蓝色布料<br><code>game:cloth-blue</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 列车长帽<br><code>yangtransport:conductorhat</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A_
BC
```

**方案 4**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 列车长帽<br><code>yangtransport:conductorhat</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 被控制的青铜蝗虫<br><code>game:creature-locust-bronze-hacked</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 列车长蝗虫<br><code>yangtransport:conductorlocust</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：1；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
A
B
```

**方案 5**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 亚麻线<br><code>game:flaxtwine</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:wrench-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 C | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 产物 | 变体材料（按代码匹配）<br><code>yangtransport:nerdtool-{metal}</code> | 未声明；按配方类型判定 | 未声明附加限制 |

**加工条件：** 网格宽度：2；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
AB
_C
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "A_,_B,_B",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-*",
        "name": "metal",
        "allowedVariants": [
          "copper",
          "tinbronze",
          "bismuthbronze",
          "blackbronze",
          "cupronickel",
          "iron",
          "steel",
          "meteoriciron"
        ]
      },
      "B": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 2,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:linkagepole-{metal}"
    }
  },
  {
    "ingredientPattern": "A_,_B,_B",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:ingot-brass"
      },
      "B": {
        "type": "item",
        "code": "game:stick"
      }
    },
    "width": 2,
    "height": 3,
    "output": {
      "type": "item",
      "code": "yangtransport:linkagepole-brass"
    }
  },
  {
    "ingredientPattern": "A_,BC",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:cloth-plain"
      },
      "B": {
        "type": "item",
        "code": "game:shears-tinbronze",
        "isTool": true
      },
      "C": {
        "type": "item",
        "code": "game:cloth-blue"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:conductorhat"
    }
  },
  {
    "ingredientPattern": "A,B",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "yangtransport:conductorhat"
      },
      "B": {
        "type": "item",
        "code": "game:creature-locust-bronze-hacked"
      }
    },
    "width": 1,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:conductorlocust"
    }
  },
  {
    "ingredientPattern": "AB,_C",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:flaxtwine"
      },
      "B": {
        "type": "item",
        "code": "game:wrench-*",
        "name": "metal"
      },
      "C": {
        "type": "item",
        "code": "game:plank-*"
      }
    },
    "width": 2,
    "height": 2,
    "output": {
      "type": "item",
      "code": "yangtransport:nerdtool-{metal}"
    }
  }
]
```

</details>

</details>

<details><summary>名称未汉化（见物品代码） · tunnelrails</summary>

**方案 1**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 变体材料（按代码匹配）<br><code>game:supportbeam-*</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-wood</code> | 32 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ABA
```

**方案 2**

| 用途／格位符号 | 材料或产物 | 数量 | 工具与变体限制 |
| --- | --- | --- | --- |
| 投入 A | 铁棒<br><code>game:rod-iron</code> | 未声明；按配方类型判定 | 未声明附加限制 |
| 投入 B | 变体材料（按代码匹配）<br><code>game:plank-*</code> | 4 | 未声明附加限制 |
| 产物 | 名称未汉化（见物品代码）<br><code>yangtransport:wagonrails-straight-ne-metal</code> | 128 | 未声明附加限制 |

**加工条件：** 网格宽度：3；网格高度：2。

**摆放步骤：** 将上表格位符号对应的材料按下列网格放置；逗号分隔行，空白或下划线表示空位。工具按配方标注保留或消耗耐久。

```text
ABA
ABA
```

<details><summary>技术说明：完整配方</summary>


```json
[
  {
    "ingredientPattern": "ABA,ABA",
    "ingredients": {
      "A": {
        "type": "block",
        "code": "game:supportbeam-*"
      },
      "B": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 4
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails-straight-ne-wood",
      "quantity": 32
    }
  },
  {
    "ingredientPattern": "ABA,ABA",
    "ingredients": {
      "A": {
        "type": "item",
        "code": "game:rod-iron"
      },
      "B": {
        "type": "item",
        "code": "game:plank-*",
        "quantity": 4
      }
    },
    "width": 3,
    "height": 2,
    "output": {
      "type": "block",
      "code": "yangtransport:wagonrails-straight-ne-metal",
      "quantity": 128
    }
  }
]
```

</details>

</details>
<!-- generated:end -->
