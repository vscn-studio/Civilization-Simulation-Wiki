<!-- generated:start -->
# 地形生成

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Terra Prety |
| 模组 ID | <code>terraprety</code> |
| 模组版本 | 7.11.2-pre.1 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

用相同种子建立对照世界，比较海岸、地形起伏和通行路线。调整生成参数后在新生成的区域观察。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [TerraPrety.json](/reference/configs/b7fbc8a6262f) | 服务端 | 先调 noiseScale 或 heightMapNoiseScale 中的一项，用相同种子建立新世界比较地貌，已有区块保留已生成地形。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/adjustLandformSmoothing &lt;半径&gt;</code> | controlserver | 调整地貌平滑半径及关联的地图边距，别名 /als。 | <code>/adjustLandformSmoothing 8</code><br>别名 <code>/als 8</code> |
| <code>/terrapretycoastmap</code> | controlserver，游戏内玩家 | 查看当前位置的海岸图信息。 | <code>/terrapretycoastmap</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
