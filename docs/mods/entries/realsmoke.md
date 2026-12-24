<!-- generated:start -->
# 真实烟雾

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Real Smoke |
| 模组 ID | <code>realsmoke</code> |
| 模组版本 | 2.0.0 |
| 声明运行端 | 未单独声明 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 世界、气候与环境 |

## 使用教程 {#guide}

点燃篝火后观察烟往何处聚集，为室内炉灶留出通风路径。管理员可用计数指令核对烟团是否仍在模拟。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [RealSmoke.json](/reference/configs/1fd21dc30972) | 服务端 | 调整服务端烟团参数，用 /realsmoke count 比较同一烟源产生的烟团数。 |
| [RealSmokeClient.json](/reference/configs/916071f4e52d) | 客户端 | 使用 .realsmoke square 或 .realsmoke round 比较粒子形状，再查看客户端配置。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/realsmoke count</code> | controlserver | 报告服务端和客户端的烟团数。 | <code>/realsmoke count</code> |
| <code>/realsmoke disable</code> | controlserver | 暂停排烟并清除现有烟团。 | <code>/realsmoke disable</code> |
| <code>/realsmoke enable</code> | controlserver | 重新启用烟雾模拟。 | <code>/realsmoke enable</code> |
| <code>/realsmoke despawn</code> | controlserver | 清除当前所有烟团。 | <code>/realsmoke despawn</code> |
| <code>/realsmoke debug [半径]</code> | controlserver | 切换烟团调试标记，默认 32 格。 | <code>/realsmoke debug 8</code> |
| <code>.realsmoke square</code> | 客户端 | 将本机烟粒子改为方形。 | <code>.realsmoke square</code> |
| <code>.realsmoke round</code> | 客户端 | 将本机烟粒子改为球形。 | <code>.realsmoke round</code> |

[配方与游戏内手册](/reference/recipes/realsmoke)

[返回模组清单](/mods/)
<!-- generated:end -->
