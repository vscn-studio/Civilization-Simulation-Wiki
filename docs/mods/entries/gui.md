<!-- generated:start -->
# 界面工具

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Gui |
| 模组 ID | <code>gui</code> |
| 模组版本 | 4.0.0 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

在客户端输入 `.ui settings` 选择界面主题。打开使用 Gui 的窗口检查显示效果，异常时用 `.ui redraw` 重绘。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [libgui.json](/reference/configs/4a187826c71d) | 客户端 | 输入 .ui settings 选择主题，保存后重新打开窗口核对。Theme 和 Custom 对应主题与自定义样式。 |

## 聊天指令 {#commands}

在聊天框输入最后一栏的示例。`/` 发往服务器，`.` 在本机执行。尖括号表示必填，方括号表示可省略，竖线表示任选其一。将示例中的 Ari、Lin、频道编号、物品和坐标换成当前世界的值。

| 指令与参数 | 权限／执行端 | 功能与使用条件 | 输入示例 |
| --- | --- | --- | --- |
| <code>.ui settings</code> | 客户端 | 打开界面主题设置。 | <code>.ui settings</code> |
| <code>.ui tree</code> | 客户端 | 检查界面控件树。 | <code>.ui tree</code> |
| <code>.ui bounds</code> | 客户端 | 切换控件边界显示。 | <code>.ui bounds</code> |
| <code>.ui paint</code> | 客户端 | 切换界面绘制调试显示。 | <code>.ui paint</code> |
| <code>.ui hud</code> | 客户端 | 切换 HUD 调试显示。 | <code>.ui hud</code> |
| <code>.ui window</code> | 客户端 | 切换窗口调试显示。 | <code>.ui window</code> |
| <code>.ui violations</code> | 客户端 | 检查布局违规提示。 | <code>.ui violations</code> |
| <code>.ui heatmap</code> | 客户端 | 切换界面绘制热力图。 | <code>.ui heatmap</code> |
| <code>.ui debugall</code> | 客户端 | 切换整套界面调试显示。 | <code>.ui debugall</code> |
| <code>.ui redraw</code> | 客户端 | 要求界面重新绘制。 | <code>.ui redraw</code> |
| <code>.ui recreate</code> | 客户端 | 重新创建窗口及控件。 | <code>.ui recreate</code> |
| <code>.ui showcase</code> | 客户端 | 打开 GUI 组件展示窗口。 | <code>.ui showcase</code> |
| <code>.ui flash [毫秒]</code> | 客户端 | 临时高亮以检查绘制。 | <code>.ui flash 500</code> |
| <code>.ui prof on</code> | 客户端 | 启动 GUI 帧时间分析。 | <code>.ui prof on</code> |
| <code>.ui prof off</code> | 客户端 | 停止 GUI 帧时间分析。 | <code>.ui prof off</code> |
| <code>.ui prof reset</code> | 客户端 | 清空 GUI 性能计数。 | <code>.ui prof reset</code> |
| <code>.ui prof dump</code> | 客户端 | 输出 GUI 帧时间分析结果。 | <code>.ui prof dump</code> |

[返回模组清单](/mods/)
<!-- generated:end -->
