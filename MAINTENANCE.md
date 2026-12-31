# Wiki 维护

网站构建只使用已提交的 Markdown 和公开 JSON；GitHub Actions 无需游戏或模组目录。日常编辑与发布见 README。

## 本地资料更新

提取脚本使用环境变量指定本地输入，不提交真实目录或原始安装包。

| 环境变量 | 输入 |
| --- | --- |
| SERAPH_GAME_DIR | 游戏安装目录 |
| SERAPH_MODS_DIR | 整合包 Mods 目录 |
| SERAPH_MODCONFIG_DIR | 当前实例的 ModConfig 目录 |
| SERAPH_SURVIVAL_SOURCE | 生存模拟项目目录 |
| SERAPH_ACHIEVEMENTS_SOURCE | 成就项目目录，默认使用 Wiki 同级的 Seraph Achievements |

未设置生存模拟目录时，使用 Wiki 同级的 Seraph Living Survival Simulation 项目。其他输入按命令需要提供；缺失时脚本会明确退出。

| 命令 | 更新内容 |
| --- | --- |
| npm run inventory | 模组名称、ID、版本、分类与条目 |
| npm run asset-catalogue | 营养查询数据、食物校准表、配方、游戏内手册、任务书、成就与实操教程 |
| npm run source-details | 疾病、属性与身体异常说明 |
| npm run source-feature-pages | 生存配置含义、当前值与校验 |
| npm run config-inventory 或 npm run config-tables | 从安装包及 ModConfig 重建逐字段说明、当前值、配置教程总表、模组条目和指令索引 |

更换整合包后依次运行 inventory、asset-catalogue、config-tables、source-details、source-feature-pages。模组按包内 modinfo 的 ID 和版本识别。清理整页均由生成器维护的退役条目时，保留有人工正文的页面。

`scripts/progression.py` 读取科技树模组的 `config/starter.json`，并与实例的 `ModConfig/vssttmod/questbook.json` 核对。若两份任务书内容不同，生成会停止。先审阅实例任务书，确认可公开的章节并更新对应教程和测试。实操教程按已安装模组筛选。

成就以安装包内嵌的文本为准。脚本逐行核对成就项目中的章节、标识、说明和解锁条件，允许图标列不同。其余字段不一致时，选择对应发布版本的成就项目再生成。

`scripts/asset_catalogue.py` 同步更新 `docs/develop/food-calibration.md` 标记内的表格。生成后查阅 `scripts/asset-catalogue-errors.json`，在配方索引中核对未读入的资源。

逐项配置释义保存在 `scripts/field-help.json`。模组自带的字段帮助也会参与匹配，未收录的字段会使配置生成报错。实例文件归属、使用端、验证步骤与可选文件结构见 `scripts/mod_settings.py`。包内资源的逐字段释义见 `scripts/resource-field-help.json`，同结构文件共用一张表。先核对读取程序再关联文件，避免收录已卸载版本的状态。过滤私有值后只发布字段表，模组的世界参数和资源清单保存在 `scripts/pack-settings.json`。

每条指令在 `scripts/mod-commands.json` 记录语法、权限、用途和示例。按注册与处理逻辑核对服务端斜线、客户端句点、必选参数和会修改存档的操作。玩家使用教程保存在 `scripts/mod_guides.py`。网站部署直接读取生成后的页面。

generated:start/end 标记内由生成器维护，标记外的正文由人工维护。没有标记的已有页面不会被覆盖，新提取结果写入忽略的 scripts/generated/，审核后再合并。已退役的源码索引与公开来源页不会重新生成。

模组清单中的版本反映实际安装包；教程和 API 应标明适用的当前版本。更新功能时直接修订相应页面，不累计旧版本说明或提交日志。模组源码仍用于核实机制，公开网页不展示源码文件定位、安装包哈希或维护者目录。

运行 npm run check:generation 验证重复生成稳定性及人工正文保护，再执行 README 中的构建、内容和浏览器检查。公开数据保留食品数值、适用条件和模组名称，不包含提取文件、校准引用或包证据字段。

营养检索由 asset_catalogue.py 同时生成 food-catalogue.json（完整校准和条件分支）与 nutrition-catalogue.json（具体变体、烹饪选项及派配方）。后者共享食材数据，浏览器展开组合，避免重复下载大量相同成分。提取器解析 loadFromProperties、条件分支优先级、普通 JSON 补丁、手册可见性和模组依赖；代码模组运行时修改仍需游戏核对。

营养计算回归检查：npm run test:nutrition；提取器测试：python -m unittest discover -s tests -p test_nutrition.py。变更生成规则时同时运行 check:generation，确保公开数据不会恢复本机目录或来源定位。不要为凑数量生成不存在的物品或重复方向变体。
