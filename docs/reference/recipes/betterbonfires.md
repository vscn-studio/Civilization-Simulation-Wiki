<!-- generated:start -->
# 更好的篝火：配方与手册

[返回资料库](/reference/) · [食物检索](/guide/food-catalogue)

配方显示安装包原始条件，`*` 和 `{变量}` 需要代入允许的变体；未声明 enabled 不等于最终启用。数量未声明时以游戏配方类型的默认规则为准。

## 手册 1：更好的篝火


“今晚谁守火？”

“最后一个来拿烤肉的。”

天黑之前，先点一堆火

game:drygrass  [handbook://item-drygrass] 干草 × 1   +   game:stick  [handbook://item-stick] 木棍 × 4

手持干草，对准干燥平地按 shift + rightmouse。换上木棍，按 rightmouse 添四次，或按 ctrl + rightmouse 一次放齐。

betterbonfires:bonfire-twigs-cold  荒径枝火    game:torch-basic-lit-up  [handbook://block-torch-basic-lit-up] 火把

拿点燃的火把对准篝火，按住 rightmouse 约 3 秒。长灶两端也能点火。生火器可能要试几次。

烤肉的香味藏不住

game:redmeat-raw  [handbook://item-redmeat-raw] 生红肉   →   betterbonfires:bonfire-roast-cold   →   game:redmeat-cooked  [handbook://item-redmeat-cooked] 熟红肉

炉床搭好后，手持燃料或生肉也能开窗。

rightmouse 开关窗口。

shift + rightmouse 添一份燃料或放一块肉。

ctrl + rightmouse 批量放入。拿起新燃料点击燃料格即可直接交换。

整组肉升温慢，急着吃就先烤一两块。熟肉逐块叠在右格，随时可以拿走。长灶的烤串上能同时看见生肉和熟肉，最多显示 5 块红肉。

长桌旁，又多了几张嘴

铺好干草，空手按 rightmouse，点选炉床图标。面向想要的方向放入第一件燃料，长灶会在你面前横向展开。

game:firewood  [handbook://item-firewood] 劈柴   game:charcoal  [handbook://item-charcoal] 木炭   game:peatbrick  [handbook://block-peatbrick] 泥炭砖

betterbonfires:bonfire-tripod-cold  三足架锅　1 × 1　燃料 4 · 木棍 6

betterbonfires:bonfire-hearth-cold  双锅营火　3 × 1　燃料 6 · 木棍 7

betterbonfires:bonfire-mess-cold  长灶与烤串　3 × 1　燃料 8 · 木棍 10

betterbonfires:bonfire-kiln-cold  泥炭合灶　3 × 3　燃料 12 · 木棍 14

betterbonfires:bonfire-beacon-cold  斜搭大火堆　3 × 3　燃料 12

把干草铺在九格正中。选「斜搭大火堆」，手持 12 块劈柴按 ctrl + rightmouse，四个炉位都能直烤。想挂四口锅就选「泥炭合灶」。

一锅给朋友，一锅留给明天

game:claypot-red-fired  [handbook://block-claypot-red-fired] 空陶锅   +   game:redmeat-raw   +   game:redmeat-raw   →    [handbook://handbook-mealrecipe-meatystew] 炖肉

先清空双锅营火的炉位。手持 7 根木棍搭架。

ctrl + shift + rightmouse 搭架。

拿陶锅按两次 rightmouse，第二口锅会挂到空位。

空手按 rightmouse 打开窗口，每行一口锅。将两块肉分放在同一行的两个食材格里。锅盖跳起来，是锅里热了。等锅盖揭开、看见炖肉，就能从右格取走整锅。

手持碗或陶罐，对准煮好的锅按 rightmouse 盛取。把装着饭菜的锅放回空锅位即可加热。

陶锅的原料格可以用水桶加水或取水。把坩埚放到空炉位，再把矿粒放入同一行的原料格。装有 Cook UI 时，先放入食材，再将鼠标停在陶锅或食材格上查看配方。

把火留久一点

betterbonfires:stonefirepit-cold  围石篝火   game:stone-granite  [handbook://item-stone-granite] 散石 × 12

选「围石篝火」，用劈柴按四次 rightmouse。趁原版火堆没点燃，手持 12 块同种散石按 shift + rightmouse。每份新燃料能多烧 30%。

其他炉床用同种散石按 rightmouse 逐块围起，按 ctrl + rightmouse 批量添加。围得越满，柴烧得越久，围满可延长 20%。取下石头，效果随之减少。

围火取暖

双锅营火和长灶供暖增强 15%，泥炭合灶增强 30%，斜搭大火堆增强 50%。两种围石围满后，炉温和普通物品升温加快 25%，坩埚升温加快 50%。燃料最高温度不变。

靠近火堆能取暖，踩进明火会烫伤。火焰熄灭后的两个游戏小时内，添柴就能复燃。

火烧采石

game:ore-bituminouscoal   game:woodbucket   game:crackedrock-granite

把火堆搭在岩壁旁或岩顶下。干草、木板、原木、煤和碳粉都能当燃料。看火焰的填充量就知道整堆燃料还剩多少，绿色箭头表示烹饪进度，箭头内显示原料或成品温度。鼠标移到对应行查看配方，移到围石格查看增益。

瞄准岩石查看岩面温度，等它提示可泼水。

手持水桶按 ctrl + rightmouse。冷水多些更有效。岩石可能开裂，也可能碎落。没裂就重新加热再试。页岩容易裂，玄武岩需要更高温度。火堆下方的石头不受热。

用洒水壶对准热岩，按住 rightmouse 约 1.5 秒。直接浇炉床会灭火。

灶底也有收获

装有 SLSS 时，每烧完一份燃料，灰烬格会多一份火堆灰烬。最多存 64 份，记得来收。凑齐三份，加五升水封桶一天，就有了草木灰碱液。

Better Bonfires · HansJack

围石篝火模型 © KitamuraEri（喜多村樱璃Eri）
<!-- generated:end -->
