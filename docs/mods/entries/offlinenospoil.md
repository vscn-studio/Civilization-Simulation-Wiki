<!-- generated:start -->
# 离线防腐

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Offline No Spoil |
| 模组 ID | <code>offlinenospoil</code> |
| 模组版本 | 1.6.1-pre.5 |
| 玩法分类 | 农业、饮食与卫生 |

## 使用教程 {#guide}

将一份易腐食物放入受保护的背包或容器，记录剩余保鲜时间并下线。重新登录后检查提示，容器是否受保护取决于领地和访问规则。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [offlinenospoil.json](/reference/configs/2111ccd2afc7) | 服务端 | 分别设置 ProtectPlayerInventory、ProtectPlacedContainers 和领地条件。保存后用 /offlinenospoil reload，再用一份易腐食物验证。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/offlinenospoil reload</code> | controlserver | 重读离线保鲜策略。 | <code>/offlinenospoil reload</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
