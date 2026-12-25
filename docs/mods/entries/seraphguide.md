<!-- generated:start -->
# 新手引导

| 项目 | 内容 |
| --- | --- |
| 模组名称 | Seraph Survival Guide |
| 模组 ID | <code>seraphguide</code> |
| 模组版本 | 1.0.6 |
| 声明运行端 | 通用 |
| 声明依赖 | 游戏本体 1.22.7、原版生存 1.22.7 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

首次命名后跟随右上角目标。按 H 打开教程，可跳步或继续。停止教程会结束本次保护。[保护规则](/guide/start#protection)

## 配置教程 {#settings}

文件名相对于实例的 `ModConfig/`。

| 文件 | 使用端 | 修改与验证 |
| --- | --- | --- |
| [seraphguide.json](/reference/configs/783ed68b6a8a) | 服务端 | 重启后用首次加入的新角色核对保护提示。 |

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/seraphguide/config/chapters.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/seraphguide/config/chapters.json</code> | 定义生存指南章节及其包含的模组、手册页和配方。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>[].Id</code> | 该条目的唯一标识。 |
| <code>[].Mods</code> | 此章节关联的模组 ID 列表。 |
| <code>[].Pages</code> | 此章节包含的手册页面代码。 |
| <code>[].Recipes</code> | 此章节包含的配方代码。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
