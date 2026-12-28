<!--
先挑用户最常做的一件事。用项目真实内容替换 {{…}}，按文件语言改写，删除教学注释与不适用项。
首屏说清用途、当前可用版本和影响使用的限制。基本操作、必要权限和风险始终可见。
公开 GitHub 项目的 REPO_SLUG 用真实 OWNER/REPO。无发布、许可文件或公开仓库就移除对应徽章。
-->

<div align="center">

# {{PROJECT_NAME}}

**{{ONE_LINE_DESCRIPTION}}**

{{INTRO}}

[![Release](https://img.shields.io/github/v/release/{{REPO_SLUG}}?style=flat-square)](https://github.com/{{REPO_SLUG}}/releases)
[![License](https://img.shields.io/github/license/{{REPO_SLUG}}?style=flat-square)]({{LICENSE_PATH}})

[✨ 功能速查](#features) ·
[🔄 自动执行](#automatic) ·
[🖼️ 界面预览](#preview) ·
[🚀 安装接入](#quick-start) ·
[🎬 试一次](#first-use) ·
[❓ 使用帮助](#help) ·
[🗺️ 开发路线](#roadmap)

</div>

<!-- 先让用户完成一件小事。Skill 给出选中方式和原话，CLI 给出可复制命令，库给出最小调用，界面写点击路径。需要准备时直达下文条件。入口未交付就写清现状，省略试用示例。 -->

**{{FIRST_TASK}}**

<!-- 只给读者这一版首页，能否找到前提、完成操作、判断成败并求助？区分本机试用与公开发布。维护者复验另给入口。 -->

{{FIRST_ACTION}}

> {{FIRST_RESULT}}

<a id="features"></a>

## ✨ 用途与适用范围

{{SCOPE}}

**适用对象**　{{AUDIENCE}}

**范围之外**　{{NON_GOALS}}

**适用版本**　{{AVAILABLE_VERSION}}

<!-- 写清当前可用的版本或环境。若只有一个入口且首屏已说明，可省略版本行。例外版本紧跟相应任务，尚无入口的计划只放开发路线。 -->

**主动调用**　{{HOW_TO_START}}

| 任务与示例 | 结果与影响 |
| :--- | :--- |
| **{{FEATURE_1}}**<br>{{HOW_1}} | {{BENEFIT_1}} · {{IMPACT_1}} |
| **{{FEATURE_2}}**<br>{{HOW_2}} | {{BENEFIT_2}} · {{IMPACT_2}} |
| **{{FEATURE_3}}**<br>{{HOW_3}} | {{BENEFIT_3}} · {{IMPACT_3}} |

<!--
用读者习惯的动词命名。示例行可增减，简单工具可写一句话。按真实入口改称“操作方法”“调用示例”等。
HOW 给可复制的请求、命令或点击路径，BENEFIT 写可见结果，IMPACT 说明只读、写入对象、费用或另需授权的操作。自然语言请求不要编成子命令。
任务多时按本项目实际用途拆成带图标的三级标题和短表，在本节开头加分组直达链接。少量任务无需分组。窄屏时检查任务名、英文单词和命令能否读全。
-->

<a id="automatic"></a>

### 🔄 自动执行的工作

| 触发条件与自动行为 | 影响范围与限制 |
| :--- | :--- |
| **{{TRIGGER}}**<br>{{AUTO_ACTION}} | {{AUTO_LIMIT}} |

<!-- 仅写有依据的行为，区分随操作发生、明确开启后生效和独立后台运行。例：重新选择目录时清除旧结果，原文件不变。没有自动行为时一起删除本节、锚点和首屏导航项。 -->

<a id="preview"></a>

### 🖼️ 界面预览

<!--
用真实脱敏截图或动图展示任务，替代文字写关键操作与可见结果，点图能查看原件。
无界面时将本节和导航项改成“🖼️ 输出预览”，保留 #preview，图片换成真实输入输出节选。
无可展示结果时一起移除本节、锚点和导航项。未验证的原型或预期不能当作实测。
-->

**{{PREVIEW_TASK}}**

<p align="center">
  <a href="{{PREVIEW_IMAGE}}"><img src="{{PREVIEW_IMAGE}}" alt="{{PREVIEW_ALT}}" width="900"></a>
</p>

{{PREVIEW_RESULT}}

## 🧰 准备条件

<!-- 只留实际需要的条件，写明怎么确认。凭据只写取得方式、所需权限与存放位置。 -->

- **环境**　{{ENVIRONMENT}}
- **材料**　{{INPUTS}}
- **账户与权限**　{{ACCESS}}

<a id="quick-start"></a>

## 🚀 安装或接入

### ⚡ 推荐方式

{{INSTALL_ROUTE}}

在 {{SHELL}} 中进入 {{WORKDIR}}，运行以下命令。

```text
{{INSTALL_COMMAND}}
```

**确认已可用**　{{INSTALL_SUCCESS}}

<!-- 首装与更新分开。命令块标明实际语言，没有命令就改为界面路径、导入或直接打开方式。核对不同宿主的入口。 -->

<details>
<summary>📦 其他接入方式</summary>

{{ALTERNATIVES}}

</details>

<a id="first-use"></a>

## 🎬 第一次使用

<!-- 沿用首屏任务，补足复现步骤。区分“安装成功”和“任务成功”。每段只展示实际输入或输出，不把文字说明也塞进命令。 -->

### 📥 1. 准备输入

{{SAMPLE_INPUT}}

### ▶️ 2. 执行任务

```text
{{RUN_COMMAND}}
```

### ✅ 3. 检查结果

```text
{{EXPECTED_OUTPUT}}
```

{{SUCCESS}}

<!-- 若正常结果可能为空，说明如何与读取失败区分。未实测时写明仅为预期。 -->

<a id="help"></a>

## 🛠️ 日常使用与求助

### 📋 常用操作

<!-- 只补首屏没有的常用路径、进阶操作和需要直达的说明。无单独文档时删去对应行。接口、目录、技术栈按需链接。 -->

| 后续任务 | 操作或入口 |
| :--- | :--- |
| {{ACTION_1}} | {{ENTRY_1}} |
| {{ACTION_2}} | {{ENTRY_2}} |
| 查看详细说明 | [{{DOC_LABEL}}]({{DOC_URL}}) |

### ❓ 常见问题

<!-- 用实际症状提问。不能确认原因时给出区分步骤。无对外反馈入口就删去提交问题的链接，给出本地排查办法。 -->

**{{QUESTION_1}}**

{{CAUSE_1}} {{FIX_1}}

**{{QUESTION_2}}**

{{ANSWER_2}}

仍有问题？请通过 [{{SUPPORT_LABEL}}]({{SUPPORT_URL}}) 提供版本、复现步骤和脱敏后的错误信息。

<a id="roadmap"></a>

### 🗺️ 开发路线

<!-- 只留有依据的行，分开已发布、本地验证与计划。未划分里程碑时改用短文，不虚构编号或日期。没有可共享的路线图就删去链接，不为展示新建文件。 -->

{{ROADMAP_GOAL}}

| 进展 | 阶段 | 对使用者的影响 |
| :--- | :--- | :--- |
| 已交付 | {{DELIVERED_STAGE}} | {{DELIVERED_RESULT}} |
| 当前 | {{CURRENT_STAGE}} | {{CURRENT_FOCUS}} |
| 下一步 | {{NEXT_STAGE}} | {{NEXT_GOAL}} |

[查看完整路线图]({{ROADMAP_URL}})

<!-- 按需依次补充以下内容，步骤较长时链接相应手册，关键风险保留在本页。
## ⚙️ 配置与数据
## 🔄 更新与迁移
## ⏸️ 暂停、恢复与卸载
-->

## 📄 限制与许可

- **已知限制**　{{LIMITATIONS}}
- **未验证范围**　{{UNVERIFIED}}
- **许可**　{{LICENSE_STATUS}}

<!-- 有许可文件时在正文和徽章链接真实路径。无许可文件时删除许可徽章与文件链接，按已知外部条款说明或写“许可尚未确定，暂无可引用的许可证文件”。 -->
<!-- 仅公开 GitHub 仓库按需保留以下末节。核对所有命令、链接、图片与导航，移除不适用的锚点。 -->

## ⭐ Star History

![Star History](https://api.star-history.com/svg?repos={{REPO_SLUG}}&type=Date)
