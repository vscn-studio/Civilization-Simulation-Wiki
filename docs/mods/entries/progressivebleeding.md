<!-- generated:start -->
# 渐进出血

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Progressive Bleeding |
| 模组 ID | <code>progressivebleeding</code> |
| 模组版本 | 1.7.1 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.7 |
| 玩法分类 | 身体、战斗与成长 |

## 使用教程 {#guide}

用会积累出血的武器攻击游戏生物，观察后续流血与减速。管理员可在客户端打开配置窗口调整叠层和持续时间。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [progressivebleeding.json](/reference/configs/d73f0954ca22) | 服务端 | 管理员用 .bleedconfig 打开配置。调 MaximumStacks 和 BleedDurationSeconds 后，用相同武器观察流血叠层与持续时间。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.bleedconfig</code> | 客户端，修改需 controlserver | 打开流血配置窗口，保存由服务器验证。 | <code>.bleedconfig</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
