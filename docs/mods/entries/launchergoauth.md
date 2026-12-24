<!-- generated:start -->
# 启动器认证

| 项目 | 内容 |
| --- | --- |
| 模组名称 | ServerAuth |
| 模组 ID | <code>launchergoauth</code> |
| 模组版本 | 1.1.3 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.0 |
| 玩法分类 | 依赖、兼容与管理工具 |

## 使用教程 {#guide}

加入启用认证的服务器后，首次按界面提示注册，之后用自己的账号凭据登录。服务器若配置了单点登录，可从认证窗口选择对应入口。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [serverauth.json](/reference/configs/21f6ea25708a) | 服务端 | 调整 LoginTimeoutSeconds 或 RememberSessionMinutes。Discourse 与 OAuth2 的接入信息由实例管理员填写。保存后用 /serverauth reload，再由测试账号登录。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>/register &lt;密码&gt; &lt;再次输入密码&gt;</code> | 玩家 | 按服务器认证提示设置本人的密码。 | <code>/register 换成自己的密码 换成自己的密码</code> |
| <code>/login &lt;密码&gt;</code> | 玩家 | 完成本次登录认证。 | <code>/login 换成自己的密码</code> |
| <code>/serverauth reload</code> | controlserver | 重新读取认证设置。 | <code>/serverauth reload</code> |
| <code>/serverauth admin clearpassword &lt;玩家&gt;</code> | controlserver | 清除该账号的注册密码。 | <code>/serverauth admin clearpassword Ari</code> |
| <code>/serverauth admin setpassword &lt;玩家&gt; &lt;新密码&gt;</code> | controlserver | 为指定账号设置密码。 | <code>/serverauth admin setpassword Ari 换成临时密码</code> |
| <code>/serverauth admin clearsessions</code> | controlserver | 清除已记住的认证会话。 | <code>/serverauth admin clearsessions</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
