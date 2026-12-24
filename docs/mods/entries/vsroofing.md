<!-- generated:start -->
# 屋顶建造

| 项目 | 内容 |
| --- | --- |
| 模组名称 | VS Roofing Mod |
| 模组 ID | <code>vsroofing</code> |
| 模组版本 | 2.1.2 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 建筑、工业与工艺 |

## 使用教程 {#guide}

先用屋架确定屋面轮廓，再按提示添加坡面和转角。屋架是否允许玩家穿过可由服务器调整。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [VSRoofingConfig.json](/reference/configs/ba2fc0bba2c2) | 服务端 | FallThroughFrames 控制屋架通行，SimpleSelectionBoxesWhileBuilding 控制建造选取框。用一块未完工屋面测试。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vsroofing reconfigure &lt;半径&gt;</code> | 玩家 | 重新计算本人周围屋顶方块的连接形状。 | <code>/vsroofing reconfigure 8</code> |

[配方与游戏内手册](/reference/recipes/vsroofing)

[返回模组清单](/mods/)
<!-- generated:end -->
