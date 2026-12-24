<!-- generated:start -->
# 季节温度

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Dynamic Seasonal Temperature |
| 模组 ID | <code>dynamicseasonaltemperature</code> |
| 模组版本 | 1.6.0 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

在自己的农田运行 `/dst offset` 查看当地当天的温度偏差，再用 `/dst forecast` 查看逐月展望，安排播种与越冬。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [dynamicseasonaltemperature.json](/reference/configs/cd4f3cfa8e4b) | 服务端 | 区分赤道与极地的冷暖幅度。修改后在同一地点运行 /dst offset 和 /dst forecast 核对温差与展望。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/dst offset</code> | 玩家 | 查看所在地今天的气温偏差。 | <code>/dst offset</code> |
| <code>/dst forecast [年份]</code> | 玩家 | 查看指定年份逐月的温度展望。 | <code>/dst forecast 1386</code> |
| <code>/dst units</code> | 玩家 | 切换温差显示的摄氏或华氏单位。 | <code>/dst units</code> |

[配方与游戏内手册](/reference/recipes/dynamicseasonaltemperature)

[返回模组清单](/mods/)
<!-- generated:end -->
