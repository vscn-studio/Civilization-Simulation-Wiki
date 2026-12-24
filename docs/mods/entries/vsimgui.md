<!-- generated:start -->
# 图形界面库

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Dear ImGui |
| 模组 ID | <code>vsimgui</code> |
| 模组版本 | 1.2.7 |
| 声明运行端 | 通用 |
| 声明依赖 | 未列出 |
| 玩法分类 | 依赖、兼容与管理工具 |

## 使用教程 {#guide}

VS Director 的界面依赖。安装后按 F9 检查工作区能否打开，中文缺字时检查系统字体。

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [imgui.json](/reference/configs/7ba94d685c17) | 客户端 | 重启后用导演面板测试多视口显示。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vsimgui/config/defaultstyle.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vsimgui/config/defaultstyle.json</code> | 定义 VS ImGui 界面的控件间距、颜色、字体、边框和圆角等样式参数。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>AlignButtonText</code> | 界面文本的对齐位置。 |
| <code>AlignSelectableText</code> | 界面文本的对齐位置。 |
| <code>AlignSeparatorText</code> | 界面文本的对齐位置。 |
| <code>AlignWindowTitle</code> | 界面文本的对齐位置。 |
| <code>Alpha</code> | 界面整体或禁用控件的不透明度。 |
| <code>AntiAliasedFill</code> | 界面绘制抗锯齿设置。 |
| <code>AntiAliasedLines</code> | 界面绘制抗锯齿设置。 |
| <code>AntiAliasedLinesUseTex</code> | 界面绘制抗锯齿设置。 |
| <code>BorderChild</code> | 界面控件边框宽度。 |
| <code>BorderFrame</code> | 界面控件边框宽度。 |
| <code>BorderPopup</code> | 界面控件边框宽度。 |
| <code>BorderSeparatorText</code> | 界面控件边框宽度。 |
| <code>BorderTab</code> | 界面控件边框宽度。 |
| <code>BorderWindow</code> | 界面控件边框宽度。 |
| <code>CircleTessellationMaxError</code> | 曲线或圆形绘制的细分误差参数。 |
| <code>ColorBackgroundChild</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundDockingEmpty</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundFrame</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundFrameActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundFrameHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundMenuBar</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundModalWindowDim</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundNavWindowingDim</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundPopup</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundScrollbar</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTableHeader</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTableRow</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTableRowAlt</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTextSelected</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTitle</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTitleActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundTitleCollapsed</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBackgroundWindow</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBorder</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorBorderShadow</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorButton</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorButtonActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorButtonHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorButtonPosition</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorCheckMark</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorDockingPreview</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorDragDropTarget</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorHeader</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorHeaderActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorHeaderHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorNavHighlight</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorNavWindowingHighlight</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorPlotHistogram</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorPlotHistogramHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorPlotLines</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorPlotLinesHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorResizeGrip</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorResizeGripActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorResizeGripHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorScrollbarGrab</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorScrollbarGrabActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorScrollbarGrabHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorSeparator</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorSeparatorActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorSeparatorHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorSliderGrab</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorSliderGrabActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTab</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTabActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTabHovered</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTabUnfocused</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTabUnfocusedActive</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTableBorderLight</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTableBorderStrong</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorText</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>ColorTextDisabled</code> | 界面调色板中对应控件状态的颜色值。 |
| <code>CurveTessellationTol</code> | 曲线或圆形绘制的细分误差参数。 |
| <code>DisabledAlpha</code> | 界面整体或禁用控件的不透明度。 |
| <code>FontName</code> | 界面使用的字体名称或字号。 |
| <code>FontSize</code> | 界面使用的字体名称或字号。 |
| <code>HoverDelayNormal</code> | 鼠标悬停和提示显示时序设置。 |
| <code>HoverDelayShort</code> | 鼠标悬停和提示显示时序设置。 |
| <code>HoverFlagsForTooltipMouse</code> | 鼠标悬停和提示显示时序设置。 |
| <code>HoverFlagsForTooltipNav</code> | 鼠标悬停和提示显示时序设置。 |
| <code>HoverStationaryDelay</code> | 鼠标悬停和提示显示时序设置。 |
| <code>LogSliderDeadzone</code> | 对数滑块起始区间参数。 |
| <code>MouseCursorScale</code> | 鼠标光标缩放比例。 |
| <code>PaddingCell</code> | 界面区域内边距的像素值。 |
| <code>PaddingDisplaySafeArea</code> | 界面区域内边距的像素值。 |
| <code>PaddingDisplayWindow</code> | 界面区域内边距的像素值。 |
| <code>PaddingFrame</code> | 界面区域内边距的像素值。 |
| <code>PaddingSeparatorText</code> | 界面区域内边距的像素值。 |
| <code>PaddingTouchExtra</code> | 界面区域内边距的像素值。 |
| <code>PaddingWindow</code> | 界面区域内边距的像素值。 |
| <code>RoundingChild</code> | 界面控件圆角半径。 |
| <code>RoundingFrame</code> | 界面控件圆角半径。 |
| <code>RoundingGrab</code> | 界面控件圆角半径。 |
| <code>RoundingPopup</code> | 界面控件圆角半径。 |
| <code>RoundingScrollbar</code> | 界面控件圆角半径。 |
| <code>RoundingTab</code> | 界面控件圆角半径。 |
| <code>RoundingWindow</code> | 界面控件圆角半径。 |
| <code>SizeGrabMin</code> | 界面控件的尺寸参数。 |
| <code>SizeScrollbar</code> | 界面控件的尺寸参数。 |
| <code>SizeWindowMin</code> | 界面控件的尺寸参数。 |
| <code>SpacingColumnsMin</code> | 界面元素之间的间距像素值。 |
| <code>SpacingIndent</code> | 界面元素之间的间距像素值。 |
| <code>SpacingItem</code> | 界面元素之间的间距像素值。 |
| <code>SpacingItemInner</code> | 界面元素之间的间距像素值。 |
| <code>TabMinWidthForCloseButton</code> | 显示页签关闭按钮所需的最小宽度。 |
| <code>WindowMenuButtonPosition</code> | 对应界面按钮在控件中的位置。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
