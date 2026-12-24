<!-- generated:start -->
# 启动器服务器桥接

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Server Bridge |
| 模组 ID | <code>serverbridge</code> |
| 模组版本 | 3.0.0 |
| 声明运行端 | 服务端 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 依赖、兼容与管理工具 |

## 使用教程 {#guide}

从 LauncherGo 的实例列表打开诊断图表，或在服务器输入 `/probe health` 查看当下的 tick 耗时、内存和世界计数。采样报告保存在实例 Logs 下。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [serverbridge.json](/reference/configs/0f8b02c49877) | 服务端 | 由 LauncherGo 管理实例连接设置。Enabled 控制监听，Port 默认 19090，QueryTimeoutMilliseconds 默认 5000。修改后在启动器检查实例健康报告。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/probe health</code> | controlserver | 查看 tick、内存和世界计数。根命令别名为 /lithosprobe。 | <code>/probe health</code><br>别名 <code>/lithosprobe health</code> |
| <code>/probe monitor [true&#124;false]</code> | controlserver | 查看或开关持续健康监测。 | <code>/probe monitor true</code><br>别名 <code>/lithosprobe monitor true</code> |
| <code>/probe profiler [秒]</code> | controlserver | 采集服务器线程调用树并写入报告。可填 1～300 秒，省略时采集 10 秒。 | <code>/probe profiler 10</code><br>别名 <code>/lithosprobe profiler 10</code> |
| <code>/probe export</code> | controlserver | 将健康报告写入 Logs，供查看器读取。 | <code>/probe export</code><br>别名 <code>/lithosprobe export</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
