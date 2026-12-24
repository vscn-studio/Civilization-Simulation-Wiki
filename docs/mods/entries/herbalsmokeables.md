<!-- generated:start -->
# 草药熏香

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Herbal Infusions - Smokeables |
| 模组 ID | <code>herbalsmokeables</code> |
| 模组版本 | 1.1.2 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0、原版生存 1.22.0、[草药浸饮](/mods/entries/herbalinfusions) 1.48.1 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

在手册中查熏香和烟斗。咳嗽时悬停右上角烟斗图标查看剩余游戏分钟数和饥饿速度变化。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [herbalsmokeables.json](/reference/configs/08a45a52d92c) | 服务端 | 调整保湿盒用水条件，在有水和无水时分别检查。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/herbalsmokeables/config/smokeables.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/herbalsmokeables/config/smokeables.json</code> | 定义烟草、烟斗、香类和咀嚼物品的效果与使用参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>ashtrayHolds</code> | 烟灰缸可容纳的物品数量。 |
| <code>bonePipe</code> | 骨制烟斗的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>bonePipe.draws</code> | 包内值为 6。 |
| <code>bonePipe.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>bonePipe.idleMinutes</code> | 包内值为 15。 |
| <code>bonePipe.strength</code> | 包内值为 0.85。 |
| <code>chewHours</code> | 咀嚼类物品的效果持续时间。 |
| <code>chewHunger</code> | 咀嚼类物品的饥饿相关参数。 |
| <code>chewStrength</code> | 咀嚼类物品的效果强度。 |
| <code>cigar</code> | 雪茄的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>cigar.draws</code> | 包内值为 12。 |
| <code>cigar.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>cigar.idleMinutes</code> | 包内值为 30。 |
| <code>cigar.strength</code> | 包内值为 0.8。 |
| <code>cigarette</code> | 香烟的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>cigarette.draws</code> | 包内值为 4。 |
| <code>cigarette.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>cigarette.idleMinutes</code> | 包内值为 10。 |
| <code>cigarette.strength</code> | 包内值为 0.6。 |
| <code>clayPipe</code> | 陶制烟斗的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>clayPipe.draws</code> | 包内值为 8。 |
| <code>clayPipe.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>clayPipe.idleMinutes</code> | 包内值为 20。 |
| <code>clayPipe.strength</code> | 包内值为 0.7。 |
| <code>extraPerLevel</code> | 随技能等级增加的额外效果参数。 |
| <code>fineCigarPerLevel</code> | 随技能等级增加的优质雪茄产出参数。 |
| <code>honeyCureHours</code> | 蜂蜜处理相关的持续时间参数。 |
| <code>humidorDaysPerLitre</code> | 雪茄盒陈化时间与液量的换算参数。 |
| <code>incenseHoursPerLeaf</code> | 每片叶子对应的香类效果持续时间。 |
| <code>incenseHoursPerStick</code> | 每支香对应的效果持续时间。 |
| <code>incenseMaxLeaf</code> | 香类配方允许的叶片数量上限。 |
| <code>incenseRadius</code> | 香类物品效果的影响半径。 |
| <code>incenseStrength</code> | 香类物品效果的强度。 |
| <code>longPipe</code> | 长烟斗的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>longPipe.draws</code> | 包内值为 10。 |
| <code>longPipe.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>longPipe.idleMinutes</code> | 包内值为 25。 |
| <code>longPipe.strength</code> | 包内值为 0.65。 |
| <code>pairBonus</code> | 成对使用物品时的加成参数。 |
| <code>pipe</code> | 烟斗的抽吸次数、每次持续时间和闲置时间参数。 |
| <code>pipe.draws</code> | 包内值为 6。 |
| <code>pipe.hoursPerDraw</code> | 包内值为 0.5。 |
| <code>pipe.idleMinutes</code> | 包内值为 15。 |
| <code>pipe.strength</code> | 包内值为 0.7。 |
| <code>rollXp</code> | 卷制物品提供的基础经验参数。 |
| <code>secondHandRadius</code> | 相关效果的作用半径。 |
| <code>secondHandStrength</code> | 相关效果的强度。 |
| <code>spiritCureStrength</code> | 烈酒处理相关的强度参数。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[配方与游戏内手册](/reference/recipes/herbalsmokeables)

[返回模组清单](/mods/)
<!-- generated:end -->
