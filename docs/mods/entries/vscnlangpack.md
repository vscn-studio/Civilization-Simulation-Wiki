<!-- generated:start -->
# 整合包汉化

| 项目 | 内容 |
| --- | --- |
| 模组名称 | 中文社区汉化包 |
| 模组 ID | <code>vscnlangpack</code> |
| 模组版本 | 26.12.23 |
| 声明运行端 | 客户端 |
| 声明依赖 | 未列出 |
| 玩法分类 | 界面、汉化与客户端工具 |

## 使用教程 {#guide}

选择简体中文，重启后查手册物品、爬行按键和出血设置。汉化包与更新器会互相检查并补装缺失的配套模组。

## 配置教程 {#settings}

当前版本未发现独立的实例配置文件。

更新选项与[汉化包更新器](/mods/entries/vscnlangpackupdater#settings)共用。

### 包内配置资源

路径相对于模组包。展开文件组查看用途和字段。方括号表示数组元素，星号表示按物品、实体或材料代码分别填写。改动资源补丁后重新加载游戏，并检查对应的配方、物品或世界效果。

<details><summary>assets/vscnlangpack/config/package-record.json</summary>

| 资源文件 | 作用 |
| --- | --- |
| <code>assets/vscnlangpack/config/package-record.json</code> | schemaVersion 标记结构，modId 与 packageVersion 标记汉化包，entries 记录所收录翻译。由更新器维护。 |

| 资源中的字段 | 作用 |
| --- | --- |
| <code>entries</code> | 收录的翻译登记表。 |
| <code>entries[].contributors</code> | 参与翻译的贡献者。 |
| <code>entries[].contributors[].name</code> | 此项定义的名称。 |
| <code>entries[].contributors[].role</code> | 该贡献者的职责。 |
| <code>entries[].contributors[].url</code> | 登记的项目地址。 |
| <code>entries[].isGame</code> | 该条目是否属于游戏本体。 |
| <code>entries[].modId</code> | 对应模组 ID。 |
| <code>entries[].path</code> | 译文资源路径。 |
| <code>entries[].project</code> | 翻译项目名。 |
| <code>entries[].version</code> | 相应翻译或模组版本。 |
| <code>modId</code> | 对应模组 ID。 |
| <code>packageVersion</code> | 汉化包版本。 |
| <code>schemaVersion</code> | 文件结构版本。 |

</details>

## 聊天指令 {#commands}

本站暂未收录独立指令。可在游戏内输入 `/help` 或 `.help` 核对。

[返回模组清单](/mods/)
<!-- generated:end -->
