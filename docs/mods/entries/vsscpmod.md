<!-- generated:start -->
# 文明兼容补丁

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph Civilization Patches |
| 模组 ID | <code>vsscpmod</code> |
| 模组版本 | 1.0.4 |
| 玩法分类 | 三个核心模组 |

## 使用教程 {#guide}

给成年马装马辕后可牵引宽车或窄车。搬运石板时先看所含岩石块数，重石板可用铁链捆好后双手空手牵引。具体操作见下方兼容补丁教程。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [vsscpmod-privacy.json](/reference/configs/316dfa50d60d) | 服务端 | 编辑 HideTime、HideCoordinates 等开关后由管理员在游戏中执行 /vsscpmod info reload，再用 info status 核对。 |
| [vsscpmod-quarry-carry.json](/reference/configs/66ce5124cc2e) | 服务端 | 按岩石块数设减速及停止门槛，重启服务端，再背负一块已知容量的石板测试移动。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/vsscpmod</code> | 玩家 | 查看补丁指令提示。 | <code>/vsscpmod</code> |
| <code>/vsscpmod info status</code> | controlserver，游戏内玩家 | 查看本连接的信息限制是否生效。 | <code>/vsscpmod info status</code> |
| <code>/vsscpmod info off</code> | controlserver，游戏内玩家 | 临时解除自己本次连接的信息限制。 | <code>/vsscpmod info off</code> |
| <code>/vsscpmod info on</code> | controlserver，游戏内玩家 | 恢复自己本次连接的信息限制。 | <code>/vsscpmod info on</code> |
| <code>/vsscpmod info reload</code> | controlserver，游戏内玩家 | 重载隐私配置并同步在线玩家。 | <code>/vsscpmod info reload</code> |
| <code>/vsscpmod fixstack</code> | 玩家，启用 RKN 兼容 | 清理主手物品的异常耐久属性。 | <code>/vsscpmod fixstack</code> |
| <code>/vsscpmod trunkrelease</code> | 玩家，启用树干搬运兼容 | 将手中的树干放到身旁，释放双手。 | <code>/vsscpmod trunkrelease</code> |
| <code>.vsscpmod inventory start</code> | 客户端 | 开始记录本机库存交互，最长 30 秒。 | <code>.vsscpmod inventory start</code> |
| <code>.vsscpmod inventory stop</code> | 客户端 | 提前结束本次库存交互诊断。 | <code>.vsscpmod inventory stop</code> |
| <code>/vsscpmod info</code> | controlserver，游戏内玩家 | 查看自己当前的信息限制状态。 | <code>/vsscpmod info</code> |

## 相关教程

[兼容补丁](/guide/patches) · [机制说明](/guide/patches-source) · [管理员命令](/admin/commands-full)

[配方与游戏内手册](/reference/recipes/vsscpmod)

[返回模组清单](/mods/)
<!-- generated:end -->
