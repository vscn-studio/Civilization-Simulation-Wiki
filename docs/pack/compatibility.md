# 兼容性与排障

## 先看能力所有权

运行 `/vsslssmod compat`，确认每项 capability 只有一个 owner。重复 owner 会造成双重饮水、重复伤口或环境计量。

## 常见排查

| 现象 | 检查 |
| --- | --- |
| 起名时看到黑色背景 | 先看底部对话框。用空格显示整句，或跳过介绍在右上角[起名](/guide/civilization#naming) |
| 新角色打不开箱子 | 看右上角是否仍有[新手保护倒计时](/guide/start#protection)，保护期内限制储物容器交互 |
| N 键同时触发两个功能 | 给[领地科技树](/guide/technology)和[语音发言](/guide/tools#voice)设置不同的按键 |
| 已建成设施没有记录科技 | 确认设施本身在领地内且玩家有建造权。组合目标需要在同一领地完成全部子项 |
| 蓝图有投影却没有自动施工 | 本包未安装 Buildwright Server。按[材料和差异提示](/guide/tools#blueprint)施工 |
| C 键全是未知 | 服务端快照未刷新、协议版本不匹配或模组未加载 |
| 食物不增加营养 | 代码未出现在校准表，查看 `UnmappedPortions` |
| 水被判定污染 | 查看水源种类、过滤阶段和 `WaterBatch` 病原/危害字段 |
| 伤口没有护理效果 | 检查治疗路由、`RequiresWound`、伤口类型和 receipt |
| 配置无法加载 | 检查 `Format=seraph.release.config`、`ConfigVersion=1` 及嵌套 Validate |

保留服务器日志中的错误文本和 capability 输出，第三方 DLL 的类型存在本身不能证明运行时一定启用。
