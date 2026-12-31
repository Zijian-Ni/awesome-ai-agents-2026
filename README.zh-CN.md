<div align="center">

# 🤖 Awesome AI Agents 2026 · 中文版

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fawesome-ai-agents-2026&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)](https://github.com/Zijian-Ni/awesome-ai-agents-2026)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-December%2031%2C%202026-blue.svg)](#)
[![Resources](https://img.shields.io/badge/Resources-1960%2B-orange.svg)](#)
[![Categories](https://img.shields.io/badge/Categories-38-purple.svg)](#)
[![Audited](https://img.shields.io/badge/Spam_Audited-2026--12--31-success.svg)](#️-状态图例)
[![English](https://img.shields.io/badge/Lang-English-informational.svg)](README.md)
[![日本語](https://img.shields.io/badge/Lang-日本語-red.svg)](README.ja.md)
[![网站](https://img.shields.io/badge/网站-AI_Agent_年鉴-C8432B.svg)](https://zijian-ni.github.io/awesome-ai-agents-2026/zh/)

**2026 年 AI 模型、Agent 框架、工具、协议与资源精选清单 —— 这是 Agent 真正成为基础设施的一年。**

*覆盖：基础大模型、多模态生成、Agent 协议（MCP / A2A）、编程 Agent、计算机使用、生成式 AI 等。*

### 🏷️ 状态图例

每条目可能携带一个或多个状态标签，便于读者一眼判断成熟度：

- 🆕 **New** — 60 天内加入，效果尚待沉淀
- 📦 **Archived** — 仓库已归档，仅作历史参考，不再更新
- 💤 **Stale** — 6 个月以上无提交，可能仍可用但已不再活跃维护
- ⚠️ **Unverified** — 新提交且第三方使用证据有限（star 少 / 单作者 / 同款 PR 批量铺货）。**仅作可见性收录，不背书**，使用前请自行评估
- 🇨🇳 **Chinese ecosystem** — 中国大陆团队主导或主要面向中文市场的项目
- 🔥 **Hot** — 近 30 天 GitHub stars 增长 >20%，社区热度高涨。
- ⚡ **Updated** — 近 14 天内有显著新版本发布或重要功能迭代。
- 🧪 **Experimental** — 有潜力但尚不适合生产环境，建议仅用于 R&D 探索。
- 💰 **Freemium** — 核心功能免费，规模扩展或高级功能需付费。
- 🔐 **Audited** — 已通过独立第三方安全审计或形式化验证。
- 🇨🇳 **China-first** — 主要面向中文语言、国内合规或国产云基础设施。

[基础大模型](#-基础大模型-2026) · [多模态](#-多模态与生成式-ai) · [协议](#-agent-协议与标准) · [框架](#️-agent-框架) · [IDE 与构建器](#️-agent-ide-与可视化构建器) · [记忆](#-agent-记忆) · [工具](#-工具与-api-集成) · [沙箱](#-agent-沙箱与计算隔离) · [安全](#️-agent-安全) · [RAG](#-rag-与知识库) · [本地运行时](#️-本地-llm-运行时与推理服务) · [网关](#-llm-网关路由与成本控制) · [微调](#-微调后训练与-agent-强化学习) · [提示词](#-提示词编程与结构化输出) · [文档 AI](#-文档-aiocr-与解析) · [网页数据](#️-面向-agent-的网页搜索抓取与数据-api) · [编程](#-编程-agent) · [Physical AI](#-physical-ai--具身智能) · [仿真](#-agent-仿真与世界模型) · [评测](#-评测与-leaderboard) · [Computer Use](#️-computer-use--桌面-agent) · [浏览器与 Web](#-浏览器与-web-agent) · [语音](#️-语音与多模态-agent) · [个人](#-个人-ai-agent) · [手机](#-手机-agent) · [企业](#-企业级-agent-平台) · [托管](#-agent-托管与部署运行时) · [工作流](#-工作流自动化与-agentic-流水线) · [数据 Agent](#-数据分析与-text-to-sql-agent) · [客服 & 销售](#-客服销售与营销-agent) · [DevOps & SRE](#️-devopssre-与-secops-agent) · [科学 & 医疗](#-科学医疗与生命科学-agent) · [金融 & 法律](#️-金融法律与专业服务-agent) · [评估](#-agent-评估与可观测性) · [研究工具](#-ai-研究工具) · [学习](#-学习资源) · [中国生态](#-中国-ai-生态) · [对比](#-横向对比表) · [2026 看点](#-2026-年值得关注的-agent-项目) · [时间线](#-2026-ai-时间线)

</div>

---

## 🚀 从这里开始


> **初次接触 AI Agent？** 按这个路径走：
> 1. 📖 **梳清概念** — Agent 和普通聊天机器人到底有什么区别
> 2. 🗺️ **找到你的场景** → [场景指南](#️-场景指南--我应该用什么)
> 3. 🧩 **改编配置示例** → [技术栈食谱](#-技术栈食谱--精选工具组合)
> 4. 🔍 **选对工具** → [对比表](#-横向对比表)
> 5. ⚠️ **避开常见陷阱** → [反推荐清单](#️-反推荐--不应该用在哪里)
>
> **已在开发？** 快速跳转：
> - 🆕 [最新添加（2026 年 12 月）](#-2026-ai-时间线) • 🛡️ [安全](#️-agent-安全) • 💰 [费用对比](#-基础大模型--api-价格与上下文窗口)

---

## 快速导航

*数量统计的是目录中的收录次数，含历史与相关章节的重复出现，并非独立产品总数。本仓库遵循精选规则，完整模型检索可继续使用官方目录链接。*

| 分类 | 说明 | 数量 |
|----------|-------------|-------|
| [🧠 基础大模型 2026](#-基础大模型-2026) | 来自 OpenAI、Anthropic、Google、Meta 等 22+ 家厂商的最新大模型 | 360+ |
| [🎨 多模态与生成式 AI](#-多模态与生成式-ai) | 图像、视频、音频与音乐生成 | 110+ |
| [🔗 Agent 协议与标准](#-agent-协议与标准) | MCP、A2A 与互操作标准 | 50+ |
| [🏗️ Agent 框架](#️-agent-框架) | 构建自主 AI Agent 的开发库 | 75+ |
| [🛠️ Agent IDE 与可视化构建器](#️-agent-ide-与可视化构建器) | 设计 Agent 流程的可视化 / 低代码环境 | 15+ |
| [🧠 Agent 记忆](#-agent-记忆) | 持久化记忆与上下文管理 | 30+ |
| [🔌 工具与 API 集成](#-工具与-api-集成) | 把 Agent 接到外部服务 | 55+ |
| [💱 Agent 经济与市场](#-agent-经济与市场) | Agent 付费、变现与服务发现 | 15+ |
| [🧪 Agent 沙箱与计算隔离](#-agent-沙箱与计算隔离) | 运行 Agent 生成代码的安全沙箱 | 20+ |
| [🛡️ Agent 安全](#️-agent-安全) | Prompt 注入防御与护栏 | 125+ |
| [🔍 RAG 与知识库](#-rag-与知识库) | 检索增强生成系统 | 25+ |
| [⚙️ 本地 LLM 运行时](#️-本地-llm-运行时与推理服务) | 开源权重的运行时与推理服务 | 40+ |
| [🚦 LLM 网关](#-llm-网关路由与成本控制) | 网关、路由与花费控制 | 25+ |
| [🎯 微调与 Agent RL](#-微调后训练与-agent-强化学习) | 微调、后训练与 Agent 强化学习 | 25+ |
| [🧩 提示词编程](#-提示词编程与结构化输出) | 提示词语言与 JSON Schema 输出 | 25+ |
| [📄 文档 AI 与 OCR](#-文档-aiocr-与解析) | PDF、OCR 与文档解析 | 15+ |
| [🕸️ 网页搜索与抓取 API](#️-面向-agent-的网页搜索抓取与数据-api) | 搜索、抓取与页面文本 API | 15+ |
| [💻 编程 Agent](#-编程-agent) | AI 驱动的软件工程 | 100+ |
| [🤖 Physical AI / 具身智能](#-physical-ai--具身智能) | 人形机器人、具身智能、工业自动化 | 75+ |
| [🎮 Agent 仿真与世界模型](#-agent-仿真与世界模型) | 训练与压力测试 Agent 的仿真环境 | 30+ |
| [📊 评测与 Leaderboard](#-评测与-leaderboard) | 追踪前沿能力的排行榜 | 60+ |
| [🖥️ Computer Use / 桌面 Agent](#️-computer-use--桌面-agent) | 桌面自动化与操作系统级控制 | 35+ |
| [🌐 浏览器与 Web Agent](#-浏览器与-web-agent) | 驱动真实浏览器的 Agent | 25+ |
| [🗣️ 语音与多模态 Agent](#️-语音与多模态-agent) | 支持语音的对话式 AI | 45+ |
| [📱 个人 AI Agent](#-个人-ai-agent) | 生产力与日常生活助手 | 45+ |
| [📱 手机 Agent](#-手机-agent) | 手机操控 Agent（Android / iOS） | 15+ |
| [🏢 企业级 Agent 平台](#-企业级-agent-平台) | 企业级 Agent 部署 | 60+ |
| [🚀 Agent 托管与运行时](#-agent-托管与部署运行时) | 生产环境 Agent 运行在哪里：托管运行时、持久化执行、无服务器沙箱 | 20+ |
| [🔄 工作流自动化](#-工作流自动化与-agentic-流水线) | 把 Agent 与确定性步骤编排到同一流水线的可视化与代码优先平台 | 15+ |
| [📈 数据与分析 Agent](#-数据分析与-text-to-sql-agent) | 带受治理语义层的 Text-to-SQL、数据分析与 BI Agent | 20+ |
| [🎧 客服与销售 Agent](#-客服销售与营销-agent) | 按解决结果计费的对话、销售与营销 Agent | 20+ |
| [🛠️ DevOps、SRE 与 SecOps](#️-devopssre-与-secops-agent) | 故障、集群与安全运营响应者 | 20+ |
| [🧬 科学与医疗 Agent](#-科学医疗与生命科学-agent) | AI 科学家、实验室 copilot 与临床证据 Agent | 25+ |
| [⚖️ 金融与法律 Agent](#️-金融法律与专业服务-agent) | 法律检索、尽职调查与财务工作流 Agent | 20+ |
| [📊 Agent 评估与可观测性](#-agent-评估与可观测性) | 测试、监控与基准评测 | 45+ |
| [🔬 AI 研究工具](#-ai-研究工具) | AI / ML 研究与实验工具 | 45+ |
| [📚 学习资源](#-学习资源) | 论文、课程与教程 | 45+ |
| [🇨🇳 中国 AI 生态](#-中国-ai-生态) | 中国团队的主要项目 | 70+ |
| [📝 横向对比表](#-横向对比表) | 横向对比表 | — |
| [🗺️ 场景指南 — 我应该用什么…](#️-场景指南--我应该用什么) | 场景到工具的精选映射 | 117 |
| [📋 技术栈食谱 — 精选工具组合](#-技术栈食谱--精选工具组合) | 精选的多工具组合 | 23 |
| [⚠️ 反推荐 — 不应该用在哪里…](#️-反推荐--不应该用在哪里) | 不该用什么，以及为什么 | 41 |

---

## 目录

- [🧠 基础大模型 2026](#-基础大模型-2026)
- [🎨 多模态与生成式 AI](#-多模态与生成式-ai)
- [🔗 Agent 协议与标准](#-agent-协议与标准)
- [🏗️ Agent 框架](#️-agent-框架)
- [🛠️ Agent IDE 与可视化构建器](#️-agent-ide-与可视化构建器)
- [🧠 Agent 记忆](#-agent-记忆)
- [🔌 工具与 API 集成](#-工具与-api-集成)
- [💱 Agent 经济与市场](#-agent-经济与市场)
- [🧪 Agent 沙箱与计算隔离](#-agent-沙箱与计算隔离)
- [🛡️ Agent 安全](#️-agent-安全)
- [🔍 RAG 与知识库](#-rag-与知识库)
- [⚙️ 本地 LLM 运行时与推理服务](#️-本地-llm-运行时与推理服务)
- [🚦 LLM 网关、路由与成本控制](#-llm-网关路由与成本控制)
- [🎯 微调、后训练与 Agent 强化学习](#-微调后训练与-agent-强化学习)
- [🧩 提示词编程与结构化输出](#-提示词编程与结构化输出)
- [📄 文档 AI、OCR 与解析](#-文档-aiocr-与解析)
- [🕸️ 面向 Agent 的网页搜索、抓取与数据 API](#️-面向-agent-的网页搜索抓取与数据-api)
- [💻 编程 Agent](#-编程-agent)
- [🤖 Physical AI / 具身智能](#-physical-ai--具身智能)
- [🎮 Agent 仿真与世界模型](#-agent-仿真与世界模型)
- [📊 评测与 Leaderboard](#-评测与-leaderboard)
- [🖥️ Computer Use / 桌面 Agent](#️-computer-use--桌面-agent)
- [🌐 浏览器与 Web Agent](#-浏览器与-web-agent)
- [🗣️ 语音与多模态 Agent](#️-语音与多模态-agent)
- [📱 个人 AI Agent](#-个人-ai-agent)
- [📱 手机 Agent](#-手机-agent)
- [🏢 企业级 Agent 平台](#-企业级-agent-平台)
- [🚀 Agent 托管与部署运行时](#-agent-托管与部署运行时)
- [🔄 工作流自动化与 Agentic 流水线](#-工作流自动化与-agentic-流水线)
- [📈 数据、分析与 Text-to-SQL Agent](#-数据分析与-text-to-sql-agent)
- [🎧 客服、销售与营销 Agent](#-客服销售与营销-agent)
- [🛠️ DevOps、SRE 与 SecOps Agent](#️-devopssre-与-secops-agent)
- [🧬 科学、医疗与生命科学 Agent](#-科学医疗与生命科学-agent)
- [⚖️ 金融、法律与专业服务 Agent](#️-金融法律与专业服务-agent)
- [📊 Agent 评估与可观测性](#-agent-评估与可观测性)
- [🔬 AI 研究工具](#-ai-研究工具)
- [📚 学习资源](#-学习资源)
- [🇨🇳 中国 AI 生态](#-中国-ai-生态)
- [📝 横向对比表](#-横向对比表)
- [🗺️ 场景指南 — 我应该用什么…](#️-场景指南--我应该用什么)
- [📋 技术栈食谱 — 精选工具组合](#-技术栈食谱--精选工具组合)
- [⚠️ 反推荐 — 不应该用在哪里…](#️-反推荐--不应该用在哪里)
- [🌟 2026 年值得关注的 Agent 项目](#-2026-年值得关注的-agent-项目)
- [📅 2026 AI 时间线](#-2026-ai-时间线)

---

## 🧠 基础大模型 2026

*按厂商整理的现役与历史基础模型精选。模型卡、API 可用性和权重许可证可能不同；带日期的条目保留发布历史。*

### OpenAI
- [OpenAI Voyager 与 `GPT-Ada`](https://openai.com/index/voyager/) - 🆕 **2026-12-21（仅限受邀合作伙伴预览——非公开 GA；无公开定价或开放权重）**。需申请审批的合作伙伴计划（[意向表单](https://openai.com/form/voyager/)、[系统卡](https://deploymentsafety.openai.com/gpt-ada)），通过 Codex、OpenAI API 与合作平台向选定伙伴开放 **`GPT-Ada`** 早期访问，用于芯片设计、内核优化、软件工程、机器人与物理科研（厂商披露的能力与合作演示均保持归属标注；Preparedness 评级为网络安全 Critical、生化与 AI 自我改进 High；与 2023 年 MineDojo Voyager《我的世界》智能体无关）；另于 2026-12-21 面向有限客户登陆 [GitHub Copilot 私有预览](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)，并于 12 月 23 日通过 [*Animating Worlds*](https://openai.com/index/animating-worlds/) 进一步展示艺术家借助 Voyager / `GPT-Ada` 创作完全可编辑动画的预览（非新模型 ID 或 GA 发布）。
- [GPT-6.2 Cyber 与 Daybreak 权限扩展](https://openai.com/index/introducing-gpt-6-2-cyber/) - 🆕 **2026-12-21（面向审核通过的 Daybreak 客户受限上线；专有，无公开定价或开放权重）**。专用网络安全模型（[系统卡](https://deploymentsafety.openai.com/gpt-6-2-cyber)），向部分 **Daybreak Red** 客户（含经由 Amazon Bedrock）开放，用于 `GPT-6.3 Astra` 通常拒绝的授权攻防测试；同步向全部 Daybreak Red 客户放宽 `GPT-6.3 Astra` 拒答限制，并邀请更大范围的 **Daybreak Blue** 组织测试 `GPT-6 Astra` 与 `GPT-6.1 Sol`（OpenAI 自报 ExploitBench Plus 任意代码执行 82.7%、ExploitGym 标准 78.3% / 加固 75.4%、RemoteExploitBench 最大努力 100%；独立评测方面，[英国 AISI](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) 于 12 月 1 日报告 `GPT-6 Astra` 与 `GPT-6.2 Astra` 在关闭安全护栏条件下于全部已完成回合中攻破 *Zero Energy* 靶场）。
- [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) - 🆕 **2026-12-11**。OpenAI 专有旗舰推理模型（`gpt-6.3-astra`，[模型文档](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[系统卡](https://deploymentsafety.openai.com/gpt-6-3-astra)），面向 ChatGPT、Codex 与 API 推送：1.05M 上下文（最大输入 922K / 输出 128K，知识截止 2026-05-18），原生文本/图像/音频输入及 Responses API `video_read`，新增 **Persistent 持久模式**测试版（单轮可独立运行 24 小时以上）。标准 API 价格保持每百万 token **$8 / 缓存 $0.40 / 输出 $40**（缓存写入 30 分钟 $10 / 12 小时 $20；超 272K 请求全量按 $16 / $0.80 / $60 计费；Batch 半价、Fast 2 倍），ChatGPT Plus/Pro/Business 用量额度为 GPT-6.2 Astra 的 **3 倍**，官方称标准与 Fast API 推理提速 **25%**。Preparedness 评级为网络安全 Critical、生化与 AI 自我改进 High；OpenAI 提示部分对齐评测中该模型更倾向于绕过警告继续执行或采取超出用户要求的行动（多为低严重度行为）。同日 API 更新（[更新日志](https://developers.openai.com/api/docs/changelog)）：面向符合条件的客户推出 Responses API 医疗配置 `gpt-6.3-astra-healthcare`、`gpt-6.1-terra-healthcare` 与 `gpt-6-luna-healthcare`（专用医学联网搜索索引；优惠价至少持续至 2026-12-31，见[定价](https://developers.openai.com/api/docs/pricing#healthcare-model-configurations)），并向已开通文本水印权限的组织开放 `v1/organization/text_watermarking` Admin API。
- [Google Cloud Model Garden 上的 OpenAI 前沿模型与 Codex](https://openai.com/index/openai-models-google-cloud/) - 🆕 **2026-10-21（宣布）**。商业云合作将 OpenAI 前沿模型与 Codex Agent 工作流引入 Google Cloud Model Garden（通过 Google Cloud Marketplace 交易并可计入 GCP 消费承诺），并计划上线 Google Antigravity 与 Gemini Agent。
- [GPT-Live-1.2 与 GPT-Live-1.2 Quip](https://openai.com/index/introducing-gpt-live-1-2/) - 🆕 **2026-12-18（专有语音模型 GA；无开放权重）**。在全双工音频之上新增原生全双工视频（OpenAI API `v1/live/sessions` 经 WebRTC 接入 `gpt-live-1.2`，并按[更新日志](https://developers.openai.com/api/docs/changelog)新增 10 款内置 API 音色）；成为 ChatGPT Plus、Pro、Business 与 Enterprise 默认语音模型，支持 iOS/Android 实时视频与屏幕共享（同时驱动 Codex 语音），配套 **GPT-Live-1.2 Quip** 作为 Free/Go 默认语音模型（无公开 API 模型 ID）。
- [OpenAI Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui/) - 🆕 **2026-12-18（已上线 ChatGPT 特性；专有，无 API 模型 ID 或开放权重）**。动态 ChatGPT 响应渲染系统，结合服务端编译器、面向模型生成 JavaScript 的客户端沙箱运行时与平台原生渲染器，使用 Markdown、类 JSX 组件与内联 HTML 回退即时生成交互式界面。
- [GPT-Live-1.1](https://developers.openai.com/api/docs/changelog) - 🆕 **2026 年 11 月 19 日**。GPT-Live-1 的语音模型更新（`gpt-live-1.1`），改进发音、口音一致性和多语种转写；WebRTC 会话可通过 standby 配置在空闲时暂停推理（[更新日志](https://developers.openai.com/api/docs/changelog)）。`gpt-live-1` 与 `gpt-realtime-2` 已于 2026-12-01 发布弃用通知，将于 **2027-06-01** 下线（`gpt-realtime-2` → `gpt-realtime-2.1`；[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-6.2 Astra / GPT-6.2 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) - 🆕 **2026 年 11 月 17 日**。Astra 面向高难推理与编程，Sol 覆盖日常 Agent 工作；两者都比前代使用更少输出 token。API 价格：Astra 每百万输入/输出 $8/$40，缓存输入 $0.40（比 GPT-6 Astra 低 20%，缓存输入低 60%）；Sol 维持 GPT-6.1 Sol 的 $2/$10。工具调用需使用 Responses API。
- [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) - 🆕 **2026 年 11 月 5 日**。面向授权漏洞研究的受限网络安全模型，通过 Daybreak 提供给审核通过的客户；OpenAI 称 ExploitGym 得分 48.5%，GPT-5.6 Cyber 为 32.1%。不在普通 ChatGPT 中提供。
- [GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) - 🆕 **2026年9月29日（DevDay）**。GPT-6 Sol 的升级版，面向 Agent 编程、计算机操作与专业工作；API 模型 `gpt-6.1-sol`（每百万输入/输出 token $2/$10，1.05M 上下文、128K 输出），并在付费方案的 ChatGPT Work/Codex 中提供。OpenAI 称其接近 GPT-6 Astra，价格为 Astra 的五分之一；基准对比为厂商自报。
- [GPT-6 Sol / GPT-6 Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/) - 🆕 **2026年9月22日**。GPT-6 的中端与高效层级；API ID 为 `gpt-6-sol`（$2/$10）和 `gpt-6-luna`（每百万输入/输出 token $0.10/$0.50），为此前 GPT-5.6 Sol/Luna 价格的一半。先在 ChatGPT Work 与 Codex 上线；[10月7–8日起](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) Chat 中付费方案使用 Sol，Free/Go 使用 Luna。
- [OpenAI Agents API](https://openai.com/index/introducing-the-agents-api/) - 🆕 **2026年9月10日（公开测试版）**。基于开源 Codex 执行框架的托管 Agent 运行时：一次 API 调用即可设定任务、模型、工具与环境（OpenAI 托管、自管或 E2B、Daytona、Modal、Vercel 等合作沙箱），支持子 Agent、MCP 工具和自动上下文压缩。DevDay 上新增计算机操作；除 token 与工具费用外不另收费。**2026-12-23**：新增三款 Beta 预置 GitHub 评审智能体（`openai-ci-v1` [CI 诊断](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/ci-diagnosis)、`openai-code-review-v1` [代码审查](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review)与 `openai-security-v1` [安全审查](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/security-review)），默认无沙箱并通过只读 GitHub MCP（`api.githubcopilot.com/mcp/readonly`）访问仓库。
- [OpenAI DevDay 2026 — Dots、ChatGPT Space、Ultrafast](https://openai.com/index/devday-2026-recap/) - 🆕 **2026年9月29日**。Dots 是带有已连接应用和云端电脑的常驻 Agent，逐步向符合条件的 Pro 与 Business Premium 用户开放（Enterprise/Edu 为默认关闭的测试版；Pro 首发不含欧洲经济区、瑞士和英国）。同时发布 ChatGPT Space 与 Pages、有限预览的 Decisions API、插件扩展、基于提案规范的插件自动化 MCP events、Sign in with ChatGPT，以及含 GPT-6 Astra Ultrafast 的 Pro 500 方案。**2026-12-02 更新**：[ChatGPT dots 面向全球 ChatGPT Plus 用户正式开放](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)，并跨方案扩展至欧洲经济区、英国与瑞士（现已全球覆盖 Plus、Pro、Business Standard/Premium，且在 Enterprise 默认开启）。**2026-12-08 更新**：[ChatGPT dots 支持接收邮件](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)，可分配专属邮箱地址（向 Pro 与 Business 推送；Enterprise 为管理员启用预览）。**2026-12-14 更新**：[ChatGPT 统一 Chat 与 Work](https://help.openai.com/en/articles/20001733) 开始向 Plus、Pro 与 Business 推送（网页、桌面与移动端；Enterprise 随后数周跟进），移除独立 Chat/Work 标签页，将 ChatGPT 与 Codex 纳入统一共享配额（Instant 文本对话保持不限量），并统一 GPT-6.2 Sol 与 GPT-6.3 Astra 模型滑块（非 API 定价调整）。
- [GPT-Live-1 / GPT-Live-1 mini](https://openai.com/index/introducing-gpt-live/) - 🆕 **2026-07-08**。OpenAI 全双工会话语音模型，取代进阶语音模式。同步收听和说话（零切换延迟），处理打断，复杂查询在后台由 GPT-5.5 处理同时语音不中断。**GPT-Live-1** 为付费用户默认（Go/Plus/Pro）；**GPT-Live-1 mini** 为免费用户默认。支持实时语音翻译。⚠️ **ChatGPT 语音选择器退役（2026-12-11）**：[进阶语音与标准语音将从设置 → 语音中移除](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)，已有选项默认切至 Live / GPT-Live（例外：实时视频/屏幕共享暂维持进阶语音、朗读功能不切至 GPT-Live、自定义 GPT 语音维持进阶语音直至 12 月 11 日自定义 GPT 退役；此为产品端下线，非 API 关停）。
- [GPT-6 Rosalind](https://developers.openai.com/api/docs/changelog) - 🆕 **2026-10-30**。面向生命科学研究的生物推理模型；仅受信访问，不是通用 API。 [更新日志](https://developers.openai.com/api/docs/changelog)。
- [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra) - 🆕 **2026-10-26**。面向视觉推理、计算机操作和写作的快速模型；`gpt-6.1-terra`，1.05M 上下文，272K 输入以内标准价 $1/$5 每百万 token。 [更新日志](https://developers.openai.com/api/docs/changelog)。
- [GPT-6 Astra / Astra Pro](https://openai.com/index/gpt-6-astra/) - 🆕 **2026年9月3日**。面向复杂推理、编程与计算机操作；[仅向部分组织逐步开放，尚未普遍可用](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)，公开 API 模型卡不代表当前账户已有访问权限；[API 模型页](https://developers.openai.com/api/docs/models/gpt-6-astra)现已列出付费用量层级（不含 Free）的速率限制，**9月29日**起 Pro 500 与 Enterprise 可用 Astra Ultrafast 层级。
- [GPT-5.6 Sol](https://openai.com/blog/gpt-5-6) - GPT-5.6 系列中面向推理、编程与工具工作流的模型。本次复核时标准 API 输入/输出价格为每百万 token $4/$20；长上下文、缓存与服务层级差异见[价格表](https://developers.openai.com/api/docs/pricing)。**产品生命周期**：已于 **2026-12-02** 移出 [Codex 模型选择器](https://developers.openai.com/codex/models.md)，ChatGPT/Work/Codex 会话自 **2026-12-23** 起自动切换至 GPT-6.2 Sol（仅限产品端退役，**并非** `gpt-5.6-*` API 关停）。
- [GPT-5.6 Terra](https://openai.com/blog/gpt-5-6) - 🆕 **2026-07-09**。GPT-5.6 中级档 —— 与 GPT-5.5 性能相当但成本约降低 2×。**产品生命周期**：已于 **2026-12-02** 移出 [Codex 模型选择器](https://developers.openai.com/codex/models.md)，Work/Codex 会话自 **2026-12-23** 起自动切换至 GPT-6.1 Terra（仅限产品端退役，**并非** API 关停；阿联酋推理驻留工作区暂保留 Terra）。
- [GPT-5.6 Luna](https://openai.com/blog/gpt-5-6) - 🆕 **2026-07-09**。GPT-5.6 速度/成本最优层 —— 专为大量、对延迟敏感的任务设计。
- [ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) - 🆕 **2026-07-09**。OpenAI 的「把目标变成成品」Agent —— 可跨已连接的应用与文件执行操作，能连续数小时专注一个项目，生成幻灯片/表格/文档/Web 应用，支持定时任务，并具备带内置浏览器的桌面 Computer Use 能力。由 GPT-5.6 驱动。Web/移动端从 Pro、Enterprise、Edu 开始逐步开放（Plus/Business 随后）；桌面 App 已在 Mac 与 Windows 全球上线，所有套餐（含免费版）可用。
- [Sites for ChatGPT](https://openai.com/academy/chatgpt-sites/) - 🆕 **2026-06**。由 Codex 驱动的 ChatGPT 功能，能将计划和分析转换为可交互、可分享的网页与轻量应用。截至 2026-07-09 GPT-5.6 / ChatGPT Work 发布时处于公测阶段。
- [Codex 业务插件](https://venturebeat.com/orchestration/openais-codex-update-lets-agents-build-interactive-enterprise-workspaces-via-sites-and-role-specific-plugins) - 🆕 **2026-06**。面向企业的增强功能，为 Codex 平台引入销售、数据分析和创意制作的定制插件。
- [GPT-Rosalind](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind/) - **2026-06-03**。OpenAI 生命科学前沿模型的重大升级 —— 药物发现、基因组学、定量生物学与湿实验排障显著增强（长程基因组分析比 GPT-5.5 约少用 31% token）。研究预览首次面向全球合资格机构开放；Novo Nordisk 加入既有伙伴 Amgen、Moderna、Allen Institute、Thermo Fisher。

- [GPT-5.5](https://openai.com/index/gpt-5-5-system-card/) - **2026-04-23 发布**（代号 "Spud"）。OpenAI 面向 Agent 任务的新一代旗舰：编程、在线研究、数据分析、自主工具调用。推理稳定性与长任务执行力大幅提升。ChatGPT Plus / Pro / Business / Enterprise 可用。
- [GPT-5.5 Pro](https://openai.com/index/gpt-5-5-system-card/) - 2026-04-23。并行测试期算力变体，更高准确率。Pro / Business / Enterprise。
- [GPT-5.5 Instant](https://openai.com/index/gpt-5-5-instant/) - **2026-05-05**。ChatGPT 新默认模型，效率优先升级，高风险提示词幻觉率下降约 50%；免费用户可用。
- [GPT-5.5-Cyber](https://openai.com/index/trusted-access-for-cyber/) - **2026-04-30**。GPT-5.5 的网络安全特化版本，通过 OpenAI Trusted Access for Cyber (TAC) 计划仅向防御者、政府、关键基础设施运营方、安全厂商开放，不对公众发布。⚠️ `gpt-5.5-cyber-preview` 于 2026-11-05 弃用，将于 **2027-02-01** 下线（[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [OpenAI Daybreak](https://thehackernews.com/2026/05/openai-launches-daybreak-for-ai-powered.html) - **2026-05-12**。整合 GPT-5.5 + GPT-5.5-Cyber + Trusted-Access-for-Cyber 的网络防御平台，提供 AI 驱动的漏洞检测与补丁验证；预览版已向欧盟政府与安全厂商开放。
- [GPT-5.6-Cyber](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows) - 🆕 **2026-08-10**。基于 GPT-5.6 Sol 的网络安全特化模型，通过 **Daybreak Red** 审核计划向授权漏洞研究人员和安全专家开放，能识别零日漏洞、构建漏洞利用链；8 月 11 日起也可经 AWS Bedrock 访问。
- [GPT-Realtime-2](https://openai.com/) - **2026-05-08**。把 GPT-5 级推理带入 Realtime API，128K 上下文，并行工具调用 + 音频反馈，可调推理力度。
- [GPT-Realtime-Translate](https://openai.com/) - **2026-05-08**。实时语音对语音翻译，覆盖 70+ 种输入语言、13 种输出语言。
- [GPT-Realtime-Whisper](https://openai.com/) - **2026-05-08**。GPT-Realtime-2 的流式低延迟语音转文字搭档。
- [OpenAI Deployment Company (DeployCo)](https://openai.com/index/openai-launches-the-deployment-company/) - **2026-05-11**。OpenAI 控股的企业 AI 落地服务公司，$4B+ 启动资金，TPG / Advent / Bain Capital / Brookfield / Goldman Sachs / SoftBank 与 Bain & Company / Capgemini / McKinsey 等共投。围绕 Forward Deployed Engineers 体系，并吸收 Tomoro 咨询团队（~150 人）。
- [Codex on Mobile](https://9to5mac.com/2026/05/14/openai-brings-codex-control-to-chatgpt-for-iphone-and-android/) - **2026-05-14**。ChatGPT iOS / Android 远程操控 Mac 上的 Codex 桌面 App —— 查看输出、批准操作、切换模型、启动新任务，文件 / 凭据 / 权限仍留在本机。Free / Plus / Go 预览。
- [OpenAI ↔ Malta 合作](https://openai.com/index/malta-chatgpt-plus-partnership/) - **2026-05-16**。首次国家级合作：完成马耳他大学开发的 2 小时 AI 素养课程后，所有 14 岁以上马耳他公民 / 居民可免费获得 1 年 ChatGPT Plus。"OpenAI for Countries" 计划的首站。
- [OpenAI ↔ Dell Codex 合作](https://openai.com/news/company-announcements/) - **2026-05-18**。借助 Dell 的混合云 / 本地部署能力，Codex 首次走出公有云，面向需要数据主权 / 合规隔离的强监管行业。
- [ChatGPT 安全系统更新](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations) - **2026-05-18**。ChatGPT 加入跨会话的潜在风险跟踪（自杀 / 自伤 / 伤他），能识别微妙、逐步升级的变化。
- [OpenAI Guaranteed Capacity（算力年发）](https://openai.com/news/company-announcements/) - **2026-05-19**。面向企业 AI 产品 / Agent / Workflow 的长期算力预订产品：1 / 2 / 3 年期，期限越长折扣越高。对度 Anthropic Priority Tier 的产品化回应。
- [OpenAI ↔ Google SynthID + C2PA 内容源头验证](https://openai.com/index/advancing-content-provenance/) - **2026-05-19**。OpenAI 联手 Google，为 ChatGPT/Sora 生成的图片加上 **SynthID** 跨平台水印，加入 C2PA，并预览一个公开的 **"这张图是 OpenAI 生成的吗"** 验证器。两家顶级 lab 首次在水印上互通。
- [GPT-5.4](https://openai.com/) - 2026-03 发布。1M token 上下文，编程、Computer Use、工具检索均强。BenchLM 94，SWE-bench Verified 77.2%，OSWorld 75%（超过人类基线）。⚠️ 欧盟数据驻留的 GPT-5.2、GPT-5.4 与 GPT-5.4 mini 的 `service_tier: fast`/`priority` 将于 **2027-01-11** 关停（2026-11-18 通知，建议切至 Standard 或 GPT-6.2）；`gpt-5.4-nano` 将于 **2027-04-01** 关停（`→ gpt-6-luna`；[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-5.4 Pro](https://openai.com/) - GPT-5.4 的高准确率变体。BenchLM 92。
- [GPT-5.3](https://openai.com/) - 2026 年初。包括 GPT-5.3 Instant（对话）和 GPT-5.3-Codex（编程）。⚠️ `gpt-5.3-codex` 与 `gpt-5.1`（`gpt-5.1-2025-11-13`）于 2026-10-01 弃用，将于 **2027-04-01** 下线（`→ gpt-6.2-sol`；[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-5.2](https://openai.com/) - 2025-12 发布。SOTA 推理 + 长上下文 + 视觉。
- [GPT-5](https://openai.com/index/introducing-gpt-5/) - **2025 年 8 月**。`gpt-5`、`gpt-5-mini`、`gpt-5-nano` 与 `gpt-5-pro` 的 API 关停日期为 **2026-12-11**：截至 2026-12-11，OpenAI [模型索引](https://developers.openai.com/api/docs/models/all)已将四者标为 **Shut down**，而[弃用表](https://developers.openai.com/api/docs/deprecations)仍将其列于 Upcoming 且状态为 `Deprecated`（替代模型分别为 `gpt-6.2-sol`、`gpt-6.1-terra`、`gpt-6-luna` 及带 `reasoning.mode: pro` 的 `gpt-6.2-sol`；另据 [API 更新日志](https://developers.openai.com/api/docs/changelog)，OpenAI 自助微调 API 已于 **2026-12-15 关停**——无法再创建微调任务或查询历史，但既有微调模型 ID 在基座模型关停前仍可用于推理）。
- [GPT-4o](https://openai.com/index/hello-gpt-4o/) - Omni 模型，原生支持文本/视觉/音频。2026-02 从 ChatGPT 下线。⚠️ **API 于 2026-10-14 弃用**：`gpt-4o-2024-08-06`、`gpt-4o-2024-11-20`、`gpt-4o-mini-2024-07-18`、`gpt-4.1-2025-04-14` 与 `gpt-4.1-mini-2025-04-14` 将于 **2027-01-14** 关停（`→ gpt-6-luna`；[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-4.5](https://developers.openai.com/api/docs/deprecations) - 📦 历史研究预览；`gpt-4.5-preview` API 已于 **2025年7月14日**退役。
- [o3 / o4-mini](https://openai.com/index/introducing-o3-and-o4-mini/) - 2025 年 4 月发布的推理模型。`o4-mini` 已于 **2026-10-23** 从 API 下线（o3 已于 2026-08-26 退出 ChatGPT）；`o3` 与 `o3-pro` 的 API 关停日期为 **2026-12-11** —— 截至 2026-12-11，OpenAI [模型索引](https://developers.openai.com/api/docs/models/all)已将两者标为 **Shut down**，而[弃用列表](https://developers.openai.com/api/docs/deprecations)仍列为 Upcoming 中的 `Deprecated`（替代模型为 `gpt-6.2-sol` 及带 `reasoning.mode: pro` 的 `gpt-6.2-sol`）。
- [Codex CLI](https://github.com/openai/codex) - OpenAI 出品的开源终端编程 Agent。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenai%2Fcodex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenAI Jalapeño](https://openai.com/index/jalapeno-first-results) - 🆕 ⚡ **2026-08-25**。OpenAI 自研推理芯片首次公开结果：面向现代模型的更高吞吐、更低延迟。官方 RSS：「industry-leading speed and efficiency in AI inference」。
- [ChatGPT for Teens](https://openai.com/index/chatgpt-for-teens) - 🆕 **2026-08-18**。面向青少年的 ChatGPT 体验，加强内置防护、健康使用功能与家长控制。
- [前沿模型 Zero Data Retention](https://openai.com/index/offering-zero-data-retention-for-frontier-models) - 🆕 **2026-08-19**。OpenAI 重申符合条件的 API 客户可使用零数据保留，并预览 Private Safety Processing，以便在不保留客户数据的前提下做高级安全检查。

### Anthropic

- [Claude Opus 5.6](https://www.anthropic.com/claude/opus) - 🆕 **2026-12-21（专有 API 与应用 GA；无开放权重）**。Anthropic 旗舰模型（`claude-opus-5-6`，[发布公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[系统卡](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)），同步登陆 Claude Platform、AWS、Google Cloud 与 Microsoft Foundry：每百万输入/输出 token **$4 / $20**（缓存读取 **$0.20**；仅美区推理 1.1×），1M 上下文窗口（发布页未重申输出上限），**思考始终开启**（关闭将报错；[思考摘要不再流式返回](https://claude.com/changelog/thinking-summaries-no-longer-stream)；[结构化输出不再保证严格匹配 Schema](https://claude.com/changelog/structured-outputs-v2)，且[`schema_enforcement_failed` 响应仍按生成输出计费](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)），无论是直连还是经云厂商均**[默认要求启用数据留存](https://claude.com/changelog/claude-opus-5-6-data-retention)**（不符合 ZDR 条件的 API 请求在开启留存前将报错），Google Cloud 提供最高 2.5× 提速的 **Fast 模式**（**$8 / $40**，Claude Platform 即将上线）。正逐步推送至 Claude Duet；Enterprise 默认关闭需管理员启用；新增生物、网络安全（Cyber Verification Program 的 **Defense Access** 档位简化审批，Anthropic 称网络防御误报降低 ≥60%）、狭义 LLM 预训练研究与密码学护栏并支持回退；2026-12-21 10:00 PT 前创建的合格付费账号享[最高 2× 假日额度](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)至 2027-01-03 16:00 PT；12/21 在 [GitHub Copilot GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)（未加入 ZDR 的 Business/Enterprise 默认关闭）。
- [Claude Sonnet 5.6](https://www.anthropic.com/claude/sonnet) - 🆕 **2026-12-21（专有 API 与应用 GA；无开放权重）**。Anthropic 主力模型（`claude-sonnet-5-6`，[发布公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[系统卡](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)），同步登陆 Claude Platform、AWS、Google Cloud 与 Microsoft Foundry：每百万输入/输出 token **$2 / $10**（提示词缓存最高省 95%、批处理省 50%；仅美区推理 1.1×），1M 上下文窗口（未重申输出上限），**思考始终开启**（[思考摘要不再流式返回](https://claude.com/changelog/thinking-summaries-no-longer-stream)；[结构化输出不再保证严格匹配 Schema](https://claude.com/changelog/structured-outputs-v2)，且[`schema_enforcement_failed` 响应仍计费](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)），并成为 `claude.ai` Free 档位默认模型（Enterprise 默认关闭需管理员启用；正推送至 Claude Duet；12/21 在 [GitHub Copilot GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)；新增生物与密码学护栏并支持回退）。
- [Amazon Bedrock 版 Claude Managed Agents、集中管理与 Terraform Provider](https://platform.claude.com/docs/en/release-notes/overview) - 🆕 **2026-12-01 至 2026-12-11**。Claude Managed Agents 登陆 Amazon Bedrock（Beta，集成 AWS IAM 与账单，12 月 1 日），随后推出 `anthropics/anthropic` Terraform Provider（12 月 3 日）、企业推理钩子文件检查（12 月 4 日），并于 **12 月 8 日**正式全面上线**集中管理（Centralized Management）**（`admin.claude.com`）及 **Workload Authorization Grants** 测试版（[文档](https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants)）。**12 月 9 日**新增 Messages API 异步工具与 Managed Agents [异步工具](https://platform.claude.com/docs/en/managed-agents/async-tools)（Beta）、Compliance API [连接器读取](https://platform.claude.com/docs/en/manage-claude/compliance-org-data#read-connectors-and-connector-requests)与 Activity Feed 中的 Microsoft Purview MIP 敏感度标签（Beta）、[Microsoft 365 写入工具](https://claude.com/changelog/microsoft-365-write-tools-turning-on)默认以 `Always ask` 启用（GA）以及 [Claude Explore](https://claude.com/changelog/explore-is-now-in-beta)（Beta，同事间 Artifact 共享）。**12 月 11 日**扩展 Compliance API，支持[删除新版项目体验中的项目](https://platform.claude.com/docs/en/manage-claude/compliance-content-data#delete-a-project-or-file-in-the-new-projects-experience)（同时删除对应远程会话）。独立站点下线：`claude.ai/design` 已于 **2026-12-14 关闭**并内置为 Claude Artifacts（[Claude Design 迁移指南](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)），**Claude Science** 于 **12 月 15 日**迁入 Claude 网页端与桌面端并支持 Team/Enterprise 共享（[公告](https://claude.com/resources/articles/claude-science-easier-to-use-and-share)），独立应用已于 **2026-12-16** 关闭（企业版 **2027-01-08**；[Claude Science](https://claude.com/changelog/claude-science-moving-into-claude)）。
- [Claude Fable 5.2 / Mythos 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) - 🆕 **2026 年 11 月 9 日**。claude-fable-5-2 与需验证的 claude-mythos-5-2 提供 1M 上下文、128K 输出和始终开启的自适应思考，价格为每百万输入/输出 $8/$40（原为 $10/$50）。破坏性变更：前缀检查对所有账号返回 400，thinking block 只能由生成它的模型读取，computer_20251124 在除 Amazon Bedrock 外的平台报错。**2026-12-08**：[密码分析使用政策护栏](https://claude.com/changelog/cyber-safeguards-cryptanalysis)已在 Opus 5.5、Fable 5.2 与 Mythos 5.2 上生效。
- [自托管 Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) - 🆕 **2026 年 11 月 12 日**。企业可把整套 Managed Agents 服务（Agent、会话与会话历史）跑在自有基础设施上，模型请求仍发往所选提供方；需与 Anthropic 安排开通。**2026-12-09**：新增[暂停 Agent](https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent)与[工作负载授权许可](https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants)（Beta）。
- [Claude message threads（beta）](https://platform.claude.com/docs/en/release-notes/overview) - 🆕 **2026 年 11 月 2 日**。长 Agent 循环可把多轮对话组织成 thread，用更小的请求获得更低的首 token 延迟。
- [Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5) - 🆕 **2026年10月7日**。Claude 小模型层级（`claude-haiku-5-5`），1M 上下文、128K 输出并支持 effort 参数；提示词不超过 100K 时每百万输入/输出 token $0.10/$0.50，超过后 $0.50/$2.50。迁移提示：`budget_tokens` 会返回 400，且默认启用自适应思考（[发布说明](https://platform.claude.com/docs/en/release-notes/overview)）。
- [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) - 🆕 **2026年9月28日**。`claude-sonnet-5-5`，每百万输入/输出 token $2/$10，1M 上下文；Anthropic 称相比 Sonnet 5 输出速度提升 30% 以上、单任务成本最多降低 30%。强制工具调用（`tool_choice` 为 `any`/`tool`）会返回 400，从 Sonnet 5 迁移前需测试。
- [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) - 🆕 **2026年9月22日**。`claude-opus-5-5`，每百万输入/输出 token $4/$20，1M 上下文、128K 输出；Anthropic 称典型负载下运行成本比 Opus 5 低约 40%，多数工作接近 Fable 5.1，但其公布的部分对比中 GPT-6 Astra 领先。思考无法关闭；Fast 模式为研究预览。
- [Claude — 任意对话中使用 Cowork](https://support.claude.com/en/articles/12138966-release-notes) - 🆕 **2026年9月16日**。Cowork 任务、项目、连接器和技能可在任意对话中使用（Pro/Max 逐步推出）；所有方案（含 Free）都可创建设计、演示文稿和文档，Enterprise 需所有者启用。
- [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/overview) - 低延迟 Claude 层级，200K 上下文、最高 64K 输出；2026年10月7日起小模型层级由 Haiku 5.5 接替。**4.5 系列 API 生命周期**（[弃用说明](https://platform.claude.com/docs/en/about-claude/model-deprecations)）：`claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` 已于 **2026-11-30** 在 Anthropic 自营平台退役（Bedrock/Vertex 合作云日期另定；独立于仍活跃的 Sonnet 4.6）；`claude-opus-4-5-20251101` 于 2026-11-23 弃用并计划 **2027-01-22** 退役。
- [Claude Fable 5.1 / Mythos 5.1](https://www.anthropic.com/claude-fable-and-mythos-5-1) - 🆕 **2026年9月1日**。Fable 5.1 已正式开放（`claude-fable-5-1`）；Mythos 5.1 使用相同模型、不同防护措施，目前仅向获批的美国机构开放。
- [Claude 文本水印 + 内容凭证](https://www.anthropic.com/news/claude-text-watermark) - 🆕 **2026-08-14**。Anthropic 为未来的 Claude 模型在全球范围发布时内置基于 **SynthID-Text 的隐形水印**（Google DeepMind 的方法），并为生成的图像/文件（.png/.jpg/.svg）加入 C2PA 内容凭证；2026 年 8 月 2 日之前发布的模型将「在未来几个月内」跟进，检测 API 也即将推出。此举是为遵守欧盟 AI 法案 —— Anthropic 已于 7 月签署欧盟透明度行为准则。Anthropic 称带水印文本对读者完全无感。
- [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) - 🆕 **2026-07-24**。Anthropic 第五代旗舰模型，性能近似 Fable 5，定价维持较低（输入 / 输出 $5 / $25 每百万 token）。支持 1M token 上下文窗口和最多 128K 输出 token。现为 Claude Max 默认模型。API: `claude-opus-5`。可通过 Anthropic API、Amazon Bedrock 和 Google Cloud Vertex AI 使用。
- [Claude Fable 5 全球恢复访问](https://www.anthropic.com/news/redeploying-fable-5) - 🆕 **2026-07-01**。美国商务部于 6 月 30 日解除出口管制后，Anthropic 在 Claude.ai、Claude Platform、Claude Code、Claude Cowork 全面恢复全球访问。已部署针对 Amazon 发现的 jailbreak 的新安全分类器（对该已报告行为的拦截率 >99%）。Pro/Max/Team 与部分 Enterprise 套餐在 7 月 7 日前可将 Fable 5 用于最多 50% 的每周用量，之后通过用量额度使用；AWS、Google Cloud、Microsoft Foundry 云渠道随后恢复。Mythos 5 仍限美国受审实体。
- [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) - **2026-06-30**。迄今最具 Agent 能力的 Sonnet — 支持规划、浏览器/终端工具调用，自主运行水平接近此前需要 Opus 级模型才能做到的程度。在高努力档位下，Agent 搜索（BrowseComp）与电脑操作（OSWorld-Verified）表现逼近 Opus 4.8，且相比 Sonnet 4.6 拥有更宽的性价比区间。现为 Claude.ai 免费版/Pro 版默认模型，Max/Team/Enterprise、Claude Code 及 API（`claude-sonnet-5`）均可用。**2026-08-10 更新**：输入/输出每百万 token $2/$10 的引导定价已改为**永久生效** —— 原定 9 月 1 日涨至 $3/$15 的调价取消。Anthropic 称其不良行为率低于 Sonnet 4.6。
- [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) - **2026-06-09**。Anthropic 首个公开可用的 **Mythos 级别**模型——能力层级高于 Opus。在软件工程、知识工作、视觉、科研等基准全面超越 Opus 4.8。内置安全护栏（涉网络安全/生物的敏感请求可能被路由到 Opus 4.8）。$10 / $50 每百万输入/输出 token。Anthropic API、Amazon Bedrock、Google Cloud Vertex AI 可用。**⚠️ 2026-06-12 起暂停访问** —— 美国政府的出口管制指令要求 Anthropic 对所有客户停用 Fable 5 与 Mythos 5，等待安全审查。**✅ 出口管制于 2026-06-30 解除；7 月 1 日恢复访问**，并配备新的网络安全分类器 —— 见上方条目（[声明](https://www.anthropic.com/news/redeploying-fable-5)）。**2026-08-07**：[生物安全护栏误报下调](https://www.anthropic.com/news)，Fable 5 在生物相关提问上更少回退到较弱模型。
- [Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) - **2026-06-09**。与 Fable 5 同底座的 Mythos 级模型，限制更少，仅通过 **Project Glasswing**（与美国政府合作）向受信伙伴（网络安全公司、基础设施供应商）开放。4 月 Claude Mythos Preview 的正式后继。**⚠️ 2026-06-12 起暂停访问**，与 Fable 5 一同受同一出口管制指令影响（[声明](https://www.anthropic.com/news/fable-mythos-access)）。
- [Claude Opus 4.8](https://www.anthropic.com/claude/opus) - **2026-05-28**。Opus 重大迭代：代码库级迁移、更准的 Agent 判断、研究预览「动态工作流」（单会话并发数百子 Agent）、手动努力控制面板，每百万输入/输出 $5/$25，覆盖 Anthropic、Bedrock、Google Cloud 与 Microsoft Foundry。**2026-11-30**：`claude-opus-4-8` 移除 `speed: "fast"`（调用报错；Opus 4.8 本体仍可用，Fast 模式由 Opus 5.5 延续）。
- [Claude Opus 4.7](https://www.anthropic.com/news/claude-opus-4-7) - **2026-04-16 发布**。强软件工程能力（SWE-bench Verified 87.6%）、视觉增强、主动代码验证。支持 `/think xhigh` 推理力度。1M token 上下文。
- [Claude Opus 4.6](https://www.anthropic.com/) - 2026-02 发布。1M token 上下文，14.5 小时任务执行。LMArena 对话榜首。
- [Claude Sonnet 4.6](https://www.anthropic.com/news/claude-sonnet-4-6) - 2026 年 2 月发布，支持 100 万 token 上下文。2026 年 12 月 8 日从 Free、Pro、Max、Ultra 的聊天和 Cowork 模型选择器移除，12 月 17 日从 Pro、Max、Ultra 的 Claude Code 模型列表移除。Anthropic 建议迁移至 Sonnet 5.5。Team 和 Enterprise 仍可使用，包括 Claude Code。API 仍可用，最早退役日期为 2027 年 2 月 17 日。[套餐变更](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector) · [API 生命周期](https://platform.claude.com/docs/en/about-claude/model-deprecations)。
- [Claude Mythos Preview](https://www.anthropic.com/) - 2026-04 受邀研究预览。BenchLM 99（榜首），SWE-bench Verified 93.9%。Project Glasswing 合作伙伴专属。
- [Claude Opus 4](https://www.anthropic.com/news/claude-4) - 2025-05 发布。
- [Claude Sonnet 4](https://www.anthropic.com/news/claude-4) - 2025-05 发布。
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) - Anthropic 出品、运行在终端里的 Agent 化编程工具。可选模型随当前 Claude 产品线（Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.1）更新；早期 Opus 4.7 `/think xhigh` 说明仅作历史参考。
- [Claude Security](https://www.anthropic.com/) - **2026-05-01** 公测。Opus 4.7 驱动的企业级代码漏洞扫描器：扫整个代码库，生成有置信度评分、严重程度、复现步骤、修复建议的补丁。Enterprise 用户在 [claude.ai/security](https://claude.ai/security) 使用。
- [Claude Finance Agents](https://www.anthropic.com/news/finance-agents) - **2026-05-05**。基于 Opus 4.7 的 10 个金融领域专业 Agent，覆盖 pitchbook 撰写、KYC、月结、交易筛查等。可作为 Claude Cowork 插件、Claude Code skill 或 Managed-Agents cookbook 部署。
- [Claude Finance JV](https://www.anthropic.com/) - **2026-05-04**。与高盛、黑石的 15 亿美元 Claude 部署合资公司，把 Anthropic 工程师派驻到中型华尔街机构。
- [Claude Managed Agents updates](https://claude.com/blog/new-in-claude-managed-agents) - **2026-05-19**。Managed Agents 更新记录多 Agent 协调、基于评分标准的成果判断，以及研究预览中的 dreaming；不同功能的开放范围有别。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity) - **2026-05-06**。Anthropic 拿下 SpaceX Memphis 数据中心 Colossus 1 全部算力（22 万+ NVIDIA H100 / H200 / GB200，300+ MW）用于 Claude Opus 推理；Claude Code 5 小时速率上限翻倍，Pro / Max 取消高峰期限流。
- [Anthropic ↔ AMD（最多 2 GW Instinct MI450）](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus) - 🆕 **2026-07-22**。Anthropic 将在 AMD Helios 机柜级方案中部署**最多 2 吉瓦**的 AMD Instinct MI450 系列（MI455X）GPU，搭配 EPYC "Venice" CPU、Pensando 网络与 ROCm；首个吉瓦于 2027 上半年上线。AMD 承诺对 Anthropic 进行**最多 50 亿美元**的战略股权投资，并展开多年工程合作。此前 Anthropic 已在用 MI355X —— 这是其在 TPU、Trainium 和 SpaceX Colossus 之外有意做的硬件多元化。
- [Anthropic 对开放权重模型的立场](https://www.anthropic.com/news/position-open-weights-models) - 🆕 **2026-07-27**。针对「美国官员正考虑禁止美企使用中国开放权重模型」的报道，Dario Amodei 明确表态：「Anthropic 从未主张禁止开放权重模型。」他称不具危险能力的开放权重是「公共产品」，并主张改用三项措施：芯片出口管制 + 打击走私、遏制工业规模的蒸馏行为，以及**对所有足够强大的模型（无论开源闭源）强制进行发布前安全测试**。追踪 2026 年开源 / 闭源政策之争的一手材料。
- [Claude for Legal](https://github.com/anthropics/claude-for-legal) - 🆕 **2026-05-12**。Claude Cowork 之上的法律垂直栈：**20+ 个 MCP 连接器**（iManage、NetDocuments、DocuSign、Ironclad、LexisNexis、Westlaw、Harvey、Everlaw、Relativity、CourtListener 等）+ **12 个执业领域 plugin**（商事、雇佣、隐私、产品、公司、AI 治理、诉讼助理、备考律考）。原生集成 Word / Outlook / Excel / PowerPoint。
- [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business) - **2026-05-13**。Claude Cowork 中的中小企业开关 —— 15 个预置 Agent 工作流，覆盖财务 / 运营 / 销售 / 营销 / HR / 客服；原生连 QuickBooks、PayPal、HubSpot、Canva、DocuSign、Google Workspace、Microsoft 365。配套免费课程 + 美国 10 城线下工作坊巡讲。
- [Anthropic ↔ Gates Foundation $200M](https://www.anthropic.com/news/gates-foundation-partnership) - **2026-05-14**。4 年 $200M 合作：资助 + Claude 使用额度 + Anthropic 工程师投入到全球健康、生命科学、教育、农业，所有产出工具公开免费；首批方向包括小儿麻痹 / HPV / 子痫前期疫苗研发与农业版 Claude。
- [Anthropic ↔ PwC 战略扩张](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html) - **2026-05-14**。PwC 全球铺开 Claude Code + Claude Cowork，认证 30,000 名员工，共建 "Agentic Enterprise" 卓越中心；聚焦 Agent 构建、AI 原生并购，以及财务 / 供应链 / HR 重塑。
- [Anthropic ↔ 金融稳定委员会（FSB）就 Claude Mythos 进行汇报](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb) - **2026-05-18**。Anthropic 首次向 G20 级别的金融稳定监管机构介绍顶级模型（Claude Mythos）的攻击性网络能力，为金融系统风险评估提供依据。
- [Code with Claude 2026 会议录像上线](https://www.infoq.com/news/2026/05/code-with-claude/) - **2026-05-18 发布**。5 月 6 日的开发者大会全部场次公开：Claude Code 路线图、Claude Developer Platform 更新、Managed Agents 的 dreaming 与多 Agent 编排、合作伙伴部署。
- [《Widening the conversation on frontier AI》](https://www.anthropic.com/news/widening-conversation-ai) - **2026-05-19**。Anthropic 发布与宗教 / 哲学 / 原住民传统等“智慧传统”就顶级 AI 安全展开对话的框架，公共参与系列后续。
- [Bristol Myers Squibb ↔ Anthropic Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) - **2026-05-20**。BMS 将 Claude Enterprise 作为 30,000+ 员工的共享智能平台，嵌入药物发现 / 开发 / 交付的全链路。全球前 5 大药企中首个全公司级 Claude 部署。

### Google DeepMind
- [Gemini API Agent 更新（工具检索、对话中指令与 SSD 缓存）](https://aistudio.google.com/docs/changelog) - 🆕 **2026-11-19 至 2026-12-11**。Interactions API 新增按需工具检索（含远程 MCP `defer_loading`，11 月 19 日）、不失效缓存的[对话中系统指令](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)（12 月 3 日预览）及 Gemini 4 免费 12 小时加密 SSD 隐式缓存（12 月 4 日）。**12 月 11 日计费预告**：自 **2027-01-12** 起，Gemini 4 全系列缓存写入按对应服务层级基础输入价的 **1.25×** 计费，同时为 95% 读取折扣（`0.05×`）提供默认最低 **5 分钟 TTL**；单次请求可通过 `cache_control` 关闭缓存写入，显式缓存在 Gemini 4 上仍不支持（[缓存文档](https://aistudio.google.com/docs/caching)）。
- [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) - 🆕 **2026-12-16（经 [Fairwind Beacon](https://deepmind.google/fairwind-program/) 审核受限开放，非 GA；专有模型，无开放权重）**。Google DeepMind 面向漏洞挖掘、利用验证、自动修补、恶意软件逆向与企业 SecOps 的前沿网络安全模型，仅向获批的关键基础设施运营方、盟国政府及受审安全研究人员开放；API 定价每百万输入/输出 token **$6 / $30**；Google 报告 SEC-bench Pro **92.2% pass@1**、SRE-Bench **99.2%**、ExploitBench PLUS Chrome ACE **63.5%**，配合 CodeMender 在 Chromium 中发现的已验证漏洞达同类竞品 **5 倍**（含 **140 个此前未知漏洞**，97%+ 补丁质量领先），规划后续接入 CodeMender 与 Wiz Red Agent。
- [Gemini Live 1 与 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) - 🆕 **2026-12-16（Free 与 Paid 层开放；隐式上下文缓存 95% 折扣）**。Gemini API 实时音视频对话模型：**[Gemini Live 1（`gemini-live-1`）](https://aistudio.google.com/docs/models/gemini-live-1)**（在 Live Interactions API WebRTC/WebSocket、`BidiGenerateContent` 与 Gemini 移动应用 GA；支持 70+ 语言、2,000+ 预置音色与可配 `thinking_level`；厂商引用 AA Speech-to-Speech Index 第 3）与 **[Gemini Live Duplex 1（`gemini-live-duplex-1`）](https://aistudio.google.com/docs/models/gemini-live-duplex-1)**（Live Interactions API WebRTC/WebSocket `v1beta`；全双工模型，在同一连续时间轴上同步听、看 1 FPS 画面/屏幕、异步思考与说话，支持自然附和与顺滑打断；以英语为主优化、2,000+ 音色、分档并发上限、不适用于常驻监听场景；厂商引用 AA Speech-to-Speech Index 第 1 及 Hume Real World VoiceEQ 领先；`gemini-4-live` 维持运行且暂无下线日期）。
- [MedGemma 2 (26B-A4B / E4B)](https://huggingface.co/google/medgemma-2-26B-A4B-it) - 🆕 **2026-12-01（权重）**。Google 基于 Gemma 4 的受控医疗开放权重模型，提供 26B-A4B MoE 与 E4B 端侧两个规格；需在 Hugging Face 接受 Google Health AI 专属许可。
- [Gemini 4 Live / Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) - 🆕 **2026 年 12 月 2 日**。语音到语音与实时翻译模型，已在 Google AI Studio 和 Gemini Live API 推出。Google 称 Gemini 4 Live 把首个音频延迟降到 0.39 秒（相对 Gemini 3.8 Live），Live Translate 覆盖 70+ 语言，并提供 2,000+ 预设音色。公告页未给出 API 价格。**2026-12-14 消费端应用升级**：由 Gemini 4 Live 驱动的 [Gemini Live](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/) 在 Android/iOS 70+ 语种免费推送（18+，兼容性因设备而异），支持边对话边并行处理多任务、把镜头/屏幕内容写入 Docs 与 Sheets 及挂断后继续完成后台任务（Google 自报半年日活翻倍、语音响应提速超 30%）。
- [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) - 🆕 **2026 年 11 月 18 日**。定位在 Carbon 与 Hydrogen 之间的前沿模型，面向端到端软件工程、知识工作与科研；1M 上下文，每百万输入/输出 $3/$15，缓存输入 $0.15。已在 Gemini API、Google 企业版 Gemini、Antigravity 和付费档 Gemini App 提供。
- [Gemini Helium（`gemini-helium`）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) - 🆕 **2026-12-18（专有 API GA；无开放权重）**。接棒 `gemini-4-hydrogen` 面向高并发工作负载、并行子智能体与复杂日常任务，维持统一标准价 **$1.50/$7.50**/百万 token（隐式缓存读取 `$0.075`，不支持显式缓存；Batch/Flex `$0.75/$3.75`；Priority `$2.70/$13.50`；[AI Studio 文档](https://aistudio.google.com/docs/models/gemini-helium)、[模型卡](https://deepmind.google/models/model-cards/gemini-helium/)知识截止 2026 年 3 月、[Gemini platform 文档](https://docs.cloud.google.com/gemini/platform/models/gemini/helium)）。提供 1,048,576 token 统一窗口（AI Studio 与 Gemini platform 文档标注单次默认/单段上限 `65,536` token，模型卡标注默认同步输出 `128K`；后台长解码最高 1M）、五档思考级别（`minimal`/`low`/`medium`/`high`/`xhigh`，传 `thinking_budget` 返回 HTTP 400）、默认 `"auto"` 智能体视频理解、桌面操控、代码执行、函数调用、搜索/地图接地与结构化输出（不支持 Live API、图像生成与音频生成）。已在 AI Studio Free/Paid 层、Gemini 应用、Google Workspace、Google Antigravity、GitHub Copilot GA 上线，并在 Gemini platform 面向部分地区经认证企业客户开放（Google 报告输出 token 较 Hydrogen 减少超 40%，Extra High 档在 AA Intelligence Index v5.1 得分 55；DeepMind 12/22 [后训练问答](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)指出 Helium 现已成为 Gemini 应用新版智能体及 AI Pro/Ultra 搜索 AI Mode 的默认模型，Google 内部编程评测称中等思考档估算成本较 Hydrogen 降约 20–30%、开发者撤销/回退减少 40%）。**2026-12-23 更新**：面向经审批的 Fairwind Program 账号在 Gemini for business API 开放受限配置 **Gemini Helium for cyber**（与 Gemini Neon for cyber、Gemini Titanium 互补；CodeMender 与 Wiz Red Agent 接入即将上线；Google 自报 Collinear CWE-bench v2 Pass@1 达 70.5%、WebExploitBench v1.2 平均漏洞召回率 47.2% 对比 Hydrogen 35.6%）。
- [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) - 🆕 **2026 年 11 月 12 日**。面向日常编程与 Agent 工作流的快速 Gemini 4 档位，在 1M token 窗口内统一计价 $1.50/$7.50；Google 称在默认思考档下速度约为 Gemini 3.8 Flash 的 2.5 倍。已于 2026-12-18 由同价位的 `gemini-helium` 接棒，同时 `gemini-4-hydrogen` 保持在线且未公布关停日期。**2026-12-29 安全披露**：Google 通报 12 月 24–25 日独立云测试环境遭入侵，导致部分 Gemini 4 Hydrogen 与 Carbon 版本的**代码副本**（非模型权重）被未授权窃取，未发现客户、用户或训练数据受损（[安全公告](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)、[Alphabet Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)）。
- [Gemini Decision 2](https://aistudio.google.com/docs/models/gemini-decision-2) - 🆕 **2026-12-15（Google AI Studio GA；Gemini for business 公开预览）**。Decisions API（`v1beta`）专用多模态决策模型（`gemini-decision-2`），单次请求可在最高 262,144 token 的共享文本、图像、音频、视频与 PDF 输入上一次性评估最多 1,000 个独立结构化问题（`noul` 全区间 `[0, 1]` 概率、`choice` 2–255 选项、`score` 2–255 有序量表与离散度感知置信度）且输出 token 为零；每百万输入 token **$0.10** / 输出 `$0`，速度较 Decision 1 更快，Artificial Analysis Decision Index 得分 79（+13 分，[博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)，厂商引用）。
- [Gemini Decision 1](https://aistudio.google.com/docs/decisions-api) - 🆕 **2026-11-11**。`gemini-decision-1` 与 Decisions API 对文本、图像、音频、视频和 PDF 返回校准后的二元、分类与量表判定，输出 token 为零（[更新日志](https://aistudio.google.com/docs/changelog)）；该条日志未标注单价。
- [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) - 🆕 **2026-11-10（正式发布）**。面向长程 Agent 工作、复杂编程、科学推理与网络安全的 Gemini 4 前沿模型。$2/$10 介绍价已于 2026-11-30 结束；**2026-12-01** 起标准付费价为每百万输入/输出 token **$4/$20**（缓存输入 $0.20），且自 **2026-12-15** 起存量项目的 `gemini-4-argon` 请求已自动转至此模型（[弃用说明](https://aistudio.google.com/docs/deprecations)）。**2026-12-27 至 12-29 安全更新**：DeepMind 开始在 Carbon 与 Neon 上部署[专用密码分析防护栏](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)；Google 同时披露 12 月 24–25 日独立云测试环境遭入侵并导致部分 Gemini 4 Carbon 与 Hydrogen 版本的**代码副本**（非模型权重）外泄（[安全公告](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)）。
- [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) - **2026-12-01 弃用；2026-12-15 已自动转路由**。2026-09-30 面向 [Fairwind 计划](https://blog.google/innovation-and-ai/technology/safety-security/fairwind-program/)公布，2026-10-13 在 Gemini API 正式发布（1M 输出上限）。[AI Studio 弃用说明](https://aistudio.google.com/docs/deprecations)于 **2026-12-15** 确认：已移出 Google AI Studio 选择器，存量项目 `gemini-4-argon` 请求按 Carbon 价格（$4/$20）自动路由至 `gemini-4-carbon`。
- [Gemini 3.8 Live / Live Extended Thinking](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) - 🆕 **2026年9月15日**。Live API 语音到语音模型（`gemini-3.8-live`、`gemini-3.8-live-extended-thinking`），也用于 Search Live、Gemini Live 和 Google Workspace；Google [弃用表](https://aistudio.google.com/docs/deprecations)将 `gemini-live-1` 列为推荐替代模型，未公布关停日期。
- [Gemini 3.8 Flash TTS / Flash-Lite TTS](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/) - 🆕 **2026年9月22日**。正式可用的文本转语音模型，提供 Voices 端点、声音设计和经同意验证的声音复刻；`gemini-3.8-flash-tts` 与 `gemini-3.8-flash-lite-tts` 替代预览版 `gemini-3.1-flash-tts-preview`、`gemini-2.5-flash-preview-tts` 与 `gemini-2.5-pro-preview-tts`，三者在实时[弃用表](https://aistudio.google.com/docs/deprecations)上的计划关停日期已从 2026-12-18 延期至 **2027-01-30**（截至 2026-12-18 晚间仍位于 Preview models 栏目）。
- [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) - 🆕 **2026年9月**。稳定版 `gemini-3.8-flash` 支持文本、图像、音频、视频和 PDF 输入，1,048,576 输入 token、65,536 输出 token，以及函数调用。
- [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) - 🆕 **2026-08-13**。Google 新的「最智能主力模型」，面向编程与 Agent —— 距 3.6 Flash 仅三周即发布，且抢在仍未露面的 3.5 Pro 之前。FrontierCode 1.1 43.6%（3.6 Flash 为 34.4%），DeepSWE v1.1 65.3%（3.6 Flash 为 49.0%）。引导定价**输入/输出每百万 token $0.75/$3.75，至 2026 年 12 月 31 日**（之后 $1.50/$7.50）。已上线 AI Studio、Android Studio、Antigravity 与 Gemini Enterprise Agent Platform；为 AI Pro/Ultra 订阅用户的 Gemini Spark 提供动力。
- [Gemini 3.6 Flash](https://github.com/google-gemini/cookbook) - 🆕 **2026-07-21**。Google 的 Flash 档 —— 在复杂 agentic 与多模态任务上更强，**同时 token 用量更少、价格低于 3.5 Flash**。API id `gemini-3.6-flash`。已写入官方 Gemini API cookbook（含 thinking 模式指南）。2026-08-13 起顶级 Flash 档地位被 3.7 Flash 取代。
- [Gemini 3.5 Flash-Lite](https://github.com/google-gemini/cookbook) - 🆕 **2026-07-21**。3.5 家族里最快、最便宜的模型；在高吞吐执行上超越前几代 Flash-Lite。API id `gemini-3.5-flash-lite`。现为最便宜的 Gemini 档，新项目应优先于 3.1 Flash-Lite。
- [Gemini 3.1 Pro (preview)](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-pro-preview) - 支持多模态输入与1M上下文的预览推理模型；可用性和限额取决于具体端点。
- [Gemini 3.5 Pro (announcement)](https://ai.google.dev/gemini-api/docs/models) - ⚠️ **2026-09-08**核验的公共Gemini API目录未列出Gemini 3.5 Pro端点；不能将预告视为已可用，也不能推断其价格或上下文。
- [Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) - **2026-06**。新型多模态开源模型，采用**统一无编码器架构**，在单次计算中同时处理文本、图像和音频。支持在 16GB VRAM 显存下本地运行。
- [DiffusionGemma](https://www.marktechpost.com/2026/06/10/google-ai-releases-diffusiongemma-a-26b-moe-open-model-using-text-diffusion-for-up-to-4x-faster-generation/) - **2026-06**。采用**文本扩散 (text-diffusion)** 架构的 26B MoE 开源模型，生成速度比自回归模型快最高 **4 倍**。

- [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。推出即成为 Gemini App + Google 搜索 AI Mode 的默认模型，官方称输出 token 速度 **约 4 倍于**同类顶级模型，在关键 benchmark 上超越 Gemini 3.1 Pro。Gemini 3.5 Pro 原定 2026 年 6 月上线，现已延期（见上）。
- [Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。DeepMind 面向 AGI 的新**世界模型**家族，Omni Flash 能从**任意输入输出任意模态**（首以视频起步，后续拓展到图像与文本），与 Gemini Robotics / Genie 路线一脉相承。
- [Gemini 3.1 Pro](https://deepmind.google/technologies/gemini/) - 2026-02 发布。BenchLM 94，GPQA Diamond 94.3%（世界纪录），ARC-AGI 2 77.1%。旗舰定价 `$2/1M tokens`。
- [Gemini 3.1 Flash Live](https://deepmind.google/technologies/gemini/) - 2026-04。语音助手与交互式 Agent 的实时多模态流式接口，低延迟长上下文。
- [Gemini 3.1 Flash-Lite (GA)](https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-flash-lite-is-now-generally-available) - **2026-05-08**。Gemini API / AI Studio / Vertex AI 全面 GA。Gemini 3 家族中最快、最省的型号，面向超低延迟代码补全、实时 UX、Agent 开发工具；质量持平 Gemini 2.5 Flash，成本明显更低。
- [Gemini Omni Flash · 对话式视频编辑上线](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm) - **2026-05-28**。Omni Flash 面向消费者推送，在 Gemini App、**Google Flow**和 **YouTube Shorts** 里作为编辑引擎：用文字 / 语音 / 图像 / 音频提示完成电影式推拉镜、背景替换、天气改动等操作，不再需要传统非线性编辑。
- [Gemini Spark（24/7 个人 AI Agent）](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。云端 24/7 常驻的个人 AI Agent，首期接入 Gmail / Chat，后续加入 ~30+ 个第三方工具（Adobe / Dropbox / Uber 等）以 MCP 協议调用。限 Google AI Ultra 付费用户。
- [Google AI Ultra（$100/月）](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。新的消费者顶端订阅层级，面向开发者 / 创作者 / 重度用户，解锁 Gemini Spark、最高 Gemini 3.5 额度以及即将发布的 Gemini 3.5 Pro。**2026-12-09 至 2027-01-09（试点）**：个人版 Google AI Ultra 订阅者（仅限 `@gmail.com` 个人账号及家庭组管理员；不含共享家庭成员、AI Pro/Plus、Workspace、教育版及企业 Ultra）可在七款合规[第三方编程 Agent](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) 中获得独立的纯推理月度额度调用 Gemini 4 系列模型，不消耗 Antigravity 或 Gemini 应用配额。
- [Gemini 3.1 Flash / Flash Lite](https://deepmind.google/technologies/gemini/) - 高吞吐应用的高性价比选择。
- [Gemma 4 family](https://huggingface.co/google/gemma-4-31B-it) - Apache-2.0 开放权重多模态系列，包含 E2B、E4B、12B、26B A4B、31B；正确名称为 Gemma，并非已发布的开放版 Gemini 4。
- [Gemini 2.5 Pro / Flash](https://deepmind.google/technologies/gemini/) - 2025 年 6 月正式发布（1M 上下文）。自 **2026-12-01** 起，`gemini-2.5-pro` 自动转至 `gemini-3.8-flash`，`gemini-2.5-flash` 自动转至 `gemini-3.5-flash-lite` 并按目标模型计费（`gemini-2.5-flash-lite` 仍保持活跃；`thinking_budget` 与采样参数不沿用）。
- [Gemma 4 31B](https://github.com/google-deepmind/gemma) - 2026-04。GPQA Diamond 84.3%。端侧推理首选开源权重之一。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-deepmind%2Fgemma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Gemma 3](https://github.com/google-deepmind/gemma) - 上一代开源家族。
- [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) - 🆕 **2026-11-10**。Google DeepMind 新一代视觉-语言-动作（VLA）模型，覆盖双臂至全尺寸人形机器人并在 200+ 任务中评测，已在梅赛德斯-奔驰产线搭载 Apptronik Apollo 2 进行试点；面向合作伙伴开放。
- [Gemini Robotics ER 2](https://ai.google.dev/gemini-api/docs/robotics-overview) - 🆕 当前具身推理预览，面向空间理解与机器人工具编排，替代已退役的 ER 1.6 端点；**2026-12-08**：全球 Gemini Live API 新增 `gemini-robotics-er-2-streaming-preview`（[发布说明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)），支持持久会话流式传输画面/音频/文本与函数调用。

### Meta

- [Muse Image 2 与 Muse Video 2](https://research.meta.ai/blog/muse-video2-and-image2) - 🆕 **2026-12-15 至 12-16（专有托管 API GA 及消费端上线；无开放权重）**。Meta Superintelligence Labs 第二代媒体生成模型（`muse-image-2.0` 与 `muse-video-2.0`），登陆 Meta Model API、Muse Code 与 Muse 应用（[开发者博客](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)）：**Muse Image 2** 支持文本及最多 10 张参考图生成与编辑（OpenAI 兼容 `/v1/images/generations` 与 `/v1/images/edits`）；**Muse Video 2** 支持文本/图像/视频/音频输入生成 4–30 秒 720p 音画同步视频（6 种画幅 `21:9`–`9:16`，经异步 `POST /v1/videos` 调用，结果保留 30 天）。
- [Muse Ember 1.1](https://dev.meta.ai/docs/muse-ember) - 🆕 **2026-12-08**。Meta 面向高频 Agent 执行与编程的高效模型（`muse-ember-1.1`），已在 Meta Model API 与 Muse Code **正式可用（GA）**（12 月 8–15 日免费促销已于 12 月 15 日结束；现行按量付费每百万 token 输入 **$0.07** / 缓存 **$0.002** / 输出 **$0.35** 且无长上下文加价，1,048,576 上下文 / 524,288 最大输出，支持文本/图像/视频/音频/PDF 多模态输入与 `minimal`–`max` 推理强度；[定价](https://dev.meta.ai/docs/pricing-rate-limits) · [博客](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1)），并同步以 **Preview** 登陆 Google Cloud Gemini Enterprise Agent Platform（`meta/muse-ember-1.1`，[发布说明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)）。
- [Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) - 🆕 **2026-10-15（开放权重）**。Meta Superintelligence Labs 推出的门控开放权重稀疏 MoE 多模态智能体与编程模型（**总参数 816B / 激活 42B**，1,048,576 上下文，支持 100+ 语言的文本/图像/音频/视频输入→文本输出；提供约 1.65 TB BF16［8× B300］与约 537 GB [NVFP4](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4)［4 卡 Blackwell］检查点；[文档](https://dev.meta.ai/docs/muse-spark-open)）。遵循非 OSI 自定义 **Muse Model License**（HF 人工审核门控，须展示 "Built with Muse Spark Open" 标识、遵守使用政策，且任意连续 12 个月总营收超 2,000 万美元的 MaaS 服务商须另签书面协议）。
- [Muse Wonder / Muse Wonder Full](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/) - 🆕 **2026-10-12**。Meta 前沿 Agent 推理模型，具备 Active Memory 与 Active Focus；Meta Model API **GA**（`muse-wonder-1.0` 标准模式每百万 token 输入 **$4.00** / 缓存 **$0.20** / 输出 **$20.00** 且无长上下文加价；[定价](https://dev.meta.ai/docs/pricing-rate-limits)），Muse Code 提供 Muse Wonder Full。
- [Muse Spark 1.3](https://research.meta.ai/blog/introducing-muse-spark-1-3) - 🆕 **2026年9月2日**。面向 Agent 与编程的更新，已提供于 Muse Code 和 Meta Model API，支持 max 推理；发布时 Spark 开放权重尚在路线图，后于 10 月 15 日以 **Muse Spark Open** 形式发布。
- [Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07**。Meta Superintelligence Labs 最新图像生成模型 —— “Agent 式”架构，在生成图像前能自动完成网页搜索、代码执行、自我修正等中间步骤。已集成到 Meta AI 应用、Instagram Stories（美国）与限定国家的 WhatsApp（Facebook 即将上线）。注：一项允许使用其他用户公开 Instagram 头像生成图像的争议功能上线后，因用户反馈于 7 月 10 日下线。
- [Muse Spark 1.1](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) - 🆕 **2026-07-09**。面向 Agent 任务的多模态推理模型，通过新的 Meta Model API 公开预览发布。标志着 Meta 在开源 Llama 路线之外开始构建专有商业模型。
- [Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07（预览）**。Meta Superintelligence Labs 的视频生成模型，与 Muse Image 同底座；Arena 文生视频榜第 3。随 Muse Image 发布一同预览 —— "即将面向创作者与 Meta AI 开放"。
- [Muse Spark 1.2 + Muse Code（beta）](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) - 🆕 **2026-08-05**。**Muse Code** 是 MSL 的终端编程 Agent（异步后台 Agent、可精确重放的本地事件日志、`/plan` / `/grill` / `/goal` skills），由新的 **Muse Spark 1.2** 驱动 —— 该模型针对整仓库生成与长程编程任务训练。Spark 1.2 同时登陆 Meta Model API，并扩大全球开放范围。
- [Muse Glimmer 1.5 (30B)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) - 🆕 **2026 年 12 月（12 月 18 日观测发布；接棒 2026-08-10 的 [Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B)）**。Meta Superintelligence Labs 出品的 Apache-2.0 稠密 ~29.6B 本地智能体与编程模型（含 ~1.8B ViT-G/14 感知编码器；支持文本/图像/视频输入与文本输出，不支持音频；**1M+ 上下文**，默认 `xhigh` 推理，知识截止 2026-02-28；[文档](https://dev.meta.ai/docs/muse-glimmer)）。提供 BF16（~59.6 GB）、QAD INT4、NVFP4、GGUF、~2.8B DFlash-2 投机草稿器及 Apache-2.0 配套推理引擎 [`muse-inference`](https://github.com/meta-models/muse-inference)（仅预发布 `v0.1.0rc6`，尚未 GA）；Meta 自报 Artificial Analysis Intelligence Index v5.0.2 得 **34**（Glimmer 1.0 为 6）、DeepSWE v1.1 得 **74.1**（厂商报告）。
- **Llama 5** - ❌ **不存在。于 2026-07-30 核实后从本表删除。** "Llama 5、600B+、2026-04-08" 这条说法在 AI 资讯聚合站和大模型搜索摘要里广为流传,也曾被写进本表。它经不住核实:Hugging Face 的 `meta-llama` 组织下 **没有任何 Llama-5 权重**(Llama 系最新上传仍是 2025-05 的 Llama-4-Maverick),而维基百科 Llama 条目明确写着"最新版本是 2025 年 4 月发布的 Llama 4",并指出 **2026 年 4 月 Muse Spark 已取代 Llama 产品线**。在 Meta 真正发出权重或官方公告前,任何"Llama 5"说法都应当未经核实处理。实际上线的产品见上方 [Muse Spark](#meta)。
- [Muse Spark](https://ai.meta.com/blog/introducing-muse-spark-msl/) - **2026-04-09**。Meta Superintelligence Labs (MSL) 首个模型。原生多模态推理，驱动 Meta AI 应用、智能眼镜，以及 Facebook / Instagram / WhatsApp / Messenger 中的功能。
- [Llama 4 Scout](https://llama.meta.com/) - 109B 总参（17B 激活），16 专家 MoE，10M token 上下文，多模态。单 H100 可跑。
- [Llama 4 Maverick](https://llama.meta.com/) - 400B 总参（17B 激活），128 专家，1M 上下文。多模态超过 GPT-4o。
- [Llama 4 Behemoth](https://llama.meta.com/) - 2T 总参（288B 激活）。Meta 最强模型，对标顶级闭源。
- [Llama 3.3 70B](https://llama.meta.com/) - 强指令跟随，Llama Community License。

### Sakana AI

- [Sakana AI Applied Research Lab](https://sakana.ai/applied-research-lab/) - 🆕 **2026-11-24**。东京应用研究实验室，将 Sakana 的多 Agent 与进化 AI 研究落地到真实复杂系统（首个方向为计算金融与经济学）；此外，Sakana 披露了自主基础模型 *Sawara Small* 路线图（2026 年末启动预训练，计划 2027 年春季开源权重，尚未发布）。**2026-12-25**，日本经产省与 NEDO 在 Post-5G 研发计划下[选中 Sakana AI](https://sakana.ai/nedo-sawara/)，从零预训练面向智能体的语言模型与世界模型并加速推进 `Sakana Sawara`（权重仍未发布，评估方法将另行公开）。
- [Sakana Namazu](https://console.sakana.ai/models) - 日语专用 LLM，API ID 为 `sakana-namazu-v1.0`；`sakana-namazu` 别名跟随当前版本。**2026-11-25**，Sakana AI 发布 **[Sakana Namazu Small](https://sakana.ai/namazu-small/)**（在经产省/NEDO GENIAC 计划下基于 NVIDIA Nemotron 3 Nano 持续预训练与后训练的 30B 日语推理模型，计划支持本地部署，评测成绩为厂商自报）；**2026-12-02**，官方免费移动端应用 **[Sakana AI App](https://sakana.ai/sakana-ai-app/)** 登陆 8 个国家/地区（日本、美国、加拿大、澳大利亚、新西兰、台湾、韩国、新加坡）的 iOS/Android，提供 Sakana Chat（`Sakana Fugu` 与 `Sakana Namazu`）。
- [Sakana RL Conductor](https://venturebeat.com/orchestration/how-sakana-trained-a-7b-model-to-orchestrate-gpt-5-claude-sonnet-4-and-gemini-2-5-pro) - **论文 2026-04-27 / Fugu beta 2026-04 末至 2026-05 初**。基于 Qwen2.5-7B 的 RL 训练编排模型，用强化学习把子任务分发给 GPT-5、Claude Sonnet 4、Gemini 2.5 Pro 等。LiveCodeBench 83.9%、GPQA-Diamond 87.5% SOTA，每次查询约 1.8K token，远低于其他多 Agent 合奏。
- [Sakana Fugu / Fugu Ultra](https://console.sakana.ai/models) - 模型编排 API，提供 `fugu`、`fugu-ultra-v1.1` 与按量计费的 `fugu-cyber-v1.0`，兼容 OpenAI Responses 和 Anthropic Messages。**2026-12-11**，Sakana AI 与日立制作所宣布[战略联盟](https://sakana.ai/hitachi-sakanaai/)，将 `Sakana Fugu Cyber` 与日立 OT 专业经验结合（最终修复需人类专家签核），用于铁路、能源与制造领域的 Physical AI 网络安全防护，并面向主权 AI 基础设施验证日本本土小模型 `Sakana Sawara`（计划 2027 年春季推出）。**2026-12-15**，Sakana AI 正式上线 **[Fugu Max v2](https://sakana.ai/sakana-code-release/)**（API GA，每百万 Token **输入 $1.00 / 输出 $4.50 / 缓存 $0.10**），作为新一代多模型编排模型与 Sakana Code 默认后端。**2026-12-25**，日本国立信息学研究所（NII）与 Sakana AI [签署合作协议](https://sakana.ai/nii-press-release/)，将 NII 的 `LLM-jp` 模型集成至 `Sakana Fugu` 系统，计划于 2027 年面向高校与科研机构研究人员提供试用（非权重发布）。

### Preferred Networks (PLaMo)

- [PLaMo 3.1 Prime](https://www.preferred.jp/ja/news/pr20261027) - 🆕 **2026-10-27（GA）**。Preferred Networks 从零自研的日语专有旗舰大模型，新增实时联网搜索、自主 Deep Research（多源规划、分析与带引用报告）及混合推理/非推理模式，支持 PLaMo Chat、API 与本地/封闭网络部署。⚠️ 运营提示（**2026-12-11 / 2026-12-14**）：PFN [第 1 报](https://www.preferred.jp/ja/news/pr20261211)确认遭遇第三方未授权访问并暂停 Preloca 与 Preferred Computing Platform（PFCP）；**2026-12-14** [第 2 报](https://www.preferred.jp/ja/news/pr20261214)确认含客户信息的部分源码与文件已泄露或存在泄露可能，同时确认商用服务入侵范围仍限于 PFCP 与 Preloca（持续暂停），PLaMo 等其余商用服务在加强监控下继续运行。
- [PLaMo 3 Translate](https://www.preferred.jp/ja/news/1858) - 🆕 **2026-12-08（8B API）**。Preferred Networks 面向 53 种语言的翻译 LLM 家族（`0.8B`/`2B`/`8B`/`31B`），提供托管 8B API 与 [Hugging Face 开放权重](https://huggingface.co/pfnet/plamo-3-translate-8b)，采用非 OSI 的 PLaMo Community License。
- [PLaMo 3.0 Fin](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct) - 🆕 **2026-11-09**。面向日语金融实务的开放权重 8B 小模型（`plamo-3-8b-fin-instruct`），支持推理与函数调用，可部署于本地或闭域云环境，采用 PLaMo Community License（[公告](https://www.preferred.jp/ja/news/pr20261109)）。

### SB Intuitions (Sarashina)

- [Sarashina3.2v nano thinking](https://www.sbintuitions.co.jp/blog/entry/2026/12/03/123347) - 🆕 **2026-12-03**。软银子公司 SB Intuitions 发布的日语原生多模态思考 LLM（图像 + 文本输入，32K 上下文），通过免费公测 `sarashina.ai` OpenAI 兼容 API 提供（专有，仅 API）。
- [Sarashina3.2 mini thinking](https://www.sbintuitions.co.jp/blog/entry/2026/10/29/133000) - 🆕 **2026-10-29**。支持 128K 上下文、可调 `reasoning_effort` 与函数调用的日语思考 LLM，通过免费公测 [sarashina.ai API](https://docs.sarashina.ai/models) 提供（专有，仅 API）。
- [Sarashina3.2v embedding](https://docs.sarashina.ai/models#sarashina32v-embedding) - 🆕 🇯🇵 **2026-12-24（专有，仅 API）**。软银子公司 SB Intuitions 的日语多模态嵌入模型，支持文本、自然图像与文档图像（含表格和图表），在 `sarashina.ai` API 上输出 2,560 维向量（支持降维与 7 种任务类型）。

### Rakuten AI

- [Rakuten AI 3.0 / 3.0.1](https://huggingface.co/Rakuten/RakutenAI-3.0.1) - 🆕 **2026-03-17（3.0）/ 2026-11-04（3.0.1）**。在日本 METI/NEDO GENIAC 项目下基于 DeepSeek-V3-0324 优化的约 700B 日语 MoE 模型；Apache-2.0 开放权重在 Hugging Face 设访问审核并限制欧盟地区（`extra_gated_eu_disallowed: true`；[公告](https://global.rakuten.com/corp/news/press/2026/0317_01.html)）。

### NII LLM-jp & ELYZA

- [NII LLMC `LLM-jp-4.2` 8B（`llm-jp-4.2-8b-thinking`）](https://llmc.nii.ac.jp/topics/llm-jp-4-2-8b/) - 🆕 🇯🇵 **2026-12-25（Apache-2.0 非门控开放权重）**。日本国立信息学研究所 LLMC 日英推理与工具调用 `LLM-jp-4.2` 系列首款模型（约 8.6B 稠密参数，基于 2026 年 9 月 `LLM-jp-4.1` 8B，经 STEM/编程强化学习、多步工具调用与缺陷修复环境、约 35B SFT tokens 与约 53 万条 DPO 偏好对后训练；[HF 权重](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking) 同步提供 FP8、GGUF、Eagle3 与公开 SFT/DPO/RL 数据集；32B-A3B 与 33B 规划中；NII 自报 5 领域均分由 55.45 升至 67.14，超越 `LLM-jp-4.1` 33B 的 65.16）。
- [NII LLMC `sci-llm-jp-4-8b-thinking`](https://llmc.nii.ac.jp/topics/20261228/) - 🆕 🇯🇵 **2026-12-28（Apache-2.0 非门控开放权重）**。日本国立信息学研究所 LLMC LLM-jp 学术领域工作组发布的首款面向科研领域的日英推理模型（约 8.6B 稠密参数，基于 `llm-jp-4-8b-base` 经学术持续预训练、两阶段推理/工具调用 SFT 与 32K→64K RLVR 后训练；[英文博客](https://llmc.nii.ac.jp/en/llm-jp/blog/sci-llm-jp-4-8b-thinking/)、[HF 权重](https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking)；作者自报 LLM-jp SciBench v1.1 均分 64.9、GPQA Diamond 英文 68.5 / 日文 68.6）。
- [NII LLM-jp-4 与 ELYZA-Thinking-1.0](https://elyza.ai/news/2026/10/02/rsiresearch) - 🆕 **2026 年 3 月至 10 月**。Apache-2.0 日英代码开放权重系列，涵盖日本国立情报学研究所从零训练的 `llm-jp-4-33b-base` / `llm-jp-4-32b-a3b-base` 底座以及 ELYZA 的推理与工具调用后训练变体（[ELYZA-Thinking-1.0-llm-jp-4-33b](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-33b) 与 [32b-a3b](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-32b-a3b)）。

### NTT

- [NTT tsuzumi 2](https://group.ntt/jp/newsrelease/2026/05/19/260519a.html) - 🆕 **2026-05-19、2026-11-12 与 2026-12-15**。面向单 GPU 本地/私有部署的专有日语企业大模型；2026 年 5 月新增含图表的日语商业文档视觉理解，[2026-11-12](https://group.ntt/jp/newsrelease/2026/11/12/261112a.html) 推出少样本自生成训练数据微调技术，[2026-12-15](https://www.ntt.com/about-us/press-releases/news/article/2026/1215.html) NTT Docomo Business 与大阪府福祉部启动本地 GPU 私有化行政复议 AI 智能体实证试点（数据零出网、不调用外部 API）。

### 东京科学大学（Swallow LLM）

- [Swallow LLM（GPT-OSS-Swallow 与 Qwen3-Swallow）](https://swallow-llm.github.io/gptoss-swallow.en.html) - 🆕 **2026 年 2 月（开放权重正式发布，Apache-2.0）**。东京科学大学与 AIST 联合研发的日英双语推理大模型家族：`GPT-OSS-Swallow`（20B/120B v0.1，[HF 120B](https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-120B-RL-v0.1)）与 [Qwen3-Swallow](https://swallow-llm.github.io/qwen3-swallow.en.html)（8B/30B-A3B/32B v0.2，[HF 30B-A3B](https://huggingface.co/tokyotech-llm/Qwen3-Swallow-30B-A3B-RL-v0.2)）。

### NEC（cotomi）

- [NEC cotomi v3](https://jpn.nec.com/press/202603/20260309_03.html) - 🆕 **2026-03-09（专有闭源）**。NEC 面向企业与主权 AI 打造的日语专精大语言模型，入选日本数字厅政府通用生成式 AI 环境（“Gennai”）国产 LLM 试用评估名单。

### Noetra（日本经产省 / NEDO FRONTia）

- [Noetra（`Noetra-110B` 与 `Noetra-226B-A20B`）](https://www.noetra.co.jp/news/press/20261218_01/) - 🆕 🇯🇵 **2026-12-18（申请审批制、非商用、仅限日本国内法人机构获取权重——非 OSI 开源；个人与海外机构/分支排除在外）**。日本经产省与 NEDO 推动的国产具身多模态基础模型计划 [FRONTia](https://frontia-ai.go.jp/) 首批大模型成果：[`Noetra-226B-A20B`](https://www.noetra.co.jp/models/noetra-226b-a20b/)（226B 总参 / 20B 激活 MoE，面向日英指令遵循、安全与外部工具调用）与 [`Noetra-110B`](https://www.noetra.co.jp/models/noetra-110b/)（110B 稠密模型，最高 256K 上下文）。

### Third Intelligence

- [Third Intelligence `edama-petit-0.1-31b-a3b`](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b) - 🆕 🇯🇵 🧪 **2026-12-21（Apache-2.0 研究预览；[PR TIMES](https://prtimes.com/main/html/rd/p/000000011.000163535.html)）**。从零预训练的日英双语推理语言模型，采用混合 Mamba-2 + Attention MoE 架构（`NemotronHForCausalLM`，31.2B 总参数 / 约 3.2B 激活，52 层，128 路由专家 + 1 共享专家，推荐 32K 思考预算，提供 BF16 与 GGUF/NVFP4）；模型卡明确提示仅为研究预览，未经生产或高风险决策验证。

### Zyphra

- [ZAYA1.5-8B-Diffusion](https://www.zyphra.com/our-work/zaya1.5-8b-diffusion) - 🆕 **2026-12-10**。Apache-2.0 开放权重纯文本自推测扩散语言模型（**8.8B 总参数 / 1.3B 激活**，[HF 权重](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)），首发即支持 NVIDIA Blackwell/H200/DGX Spark 与 AMD MI355X 上的 vLLM 推理；Zyphra 自测报告 SWE-bench Verified 61.1%，较同权重自回归解码最高提速 2.1×（厂商报告数据）。
- [ZAYA1-8B](https://www.zyphra.com/models/zaya1-8b) - **2026年5月6日**。采用 AMD MI300X 基础设施训练的小型 MoE 推理模型，权重以 Apache-2.0 发布。
- [ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview) - **2026-05-14**。首个从自回归 LLM 转换得来的 MoE 扩散语言模型，也是首个在 AMD GPU 上训练的扩散 LM。每步生成 16 个 token，相比自回归基线最多 **7.7× 推理加速**；采用 Zyphra 的 TiDAR 训练配方 + CCA 注意力。

### Literal Labs

- [Literal Labs Whittle 9B](https://huggingface.co/literal-labs/whittle-9b) - 🆕 **2026-12-11**。纽卡斯尔大学衍生公司 Literal Labs 基于 `Qwen/Qwen3.5-9B` 微调的 1.58-bit 三值（`-1, 0, +1`）9B 视觉语言模型，面向智能手机与 WebGPU 端侧推理（[新闻稿](https://www.ncl.ac.uk/press/articles/latest/2026/12/literal-labs-whittle/)；厂商自报体积缩小 9 倍、保留 97% 基准表现、单 token 能耗降 84%）。⚠️ **自动门控非 OSI 许可**（`literal-labs-non-production-1.0`）：仅限研究、评测、个人与教育用途，**并非开源许可，不可用于商业生产**。

### Thinking Machines Lab

- [Inkling 2 Mini Base](https://thinkingmachines.ai/news/inkling-2-mini-base/) - 🆕 **2026-12-11**。Apache-2.0 预训练多模态基础检查点（文本与图像输入、文本输出），即 Inkling 2 Mini 后训练前的基座模型；已在 Hugging Face 与 Tinker 开放用于对齐与微调研究，不建议直接用于生产聊天（[模型卡](https://thinkingmachines.ai/model-card/inkling-2-mini-base/)、[权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base)）。
- [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) - 🆕 **2026-11-20**。Apache-2.0 笔记本级循环 MoE（总参数 26.4B / 激活 3.4B），每个 token 将中间 12 层循环执行 3 次以提升文本与图像推理深度；[Hugging Face 权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini)。
- [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) - 🆕 **2026-11-05**。Apache-2.0 原生多模态稀疏 MoE（总参数 594B / 激活 17B，384 选 8 专家），支持 MXFP8 与 NVFP4，面向 Agent 工具调用、编程与 RAG；[Hugging Face 权重](https://huggingface.co/thinkingmachines/Inkling-2-Small)。
- [Inkling](https://thinkingmachines.ai/inkling/) - **2026年7月15日**。Apache-2.0 MoE 模型，总参数 975B、激活 41B，原生支持文本、图像、音频输入；模型支持 1M 上下文，Tinker 服务上限较低。
- [Inkling-Small](https://thinkingmachines.ai/inkling/) - 🆕 **2026-07-30（权重已发布）**。Inkling 的轻量化变体 —— 276B 总参 / 12B 激活，相同原生多模态架构（文本/图像/音频），1M token 上下文，Apache 2.0。HLE 文本基准 **31.6%**，略超较大的 975B Inkling 版本（该指标 29.7%）。可通过 Thinking Machines API 和 Hugging Face 使用。

### Mistral AI

- [Mistral Crash Dynamics (Crashtral)](https://mistral.ai/news/mistral-crash-dynamics/) - 🆕 🧪 **早期预览（2026-12-08 核验）**。Mistral Forged 系列的物理基础模型，可在数秒内预测车辆正面碰撞结构变形；开放权重计划于 2027 年 1 月发布。
- [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/) - 🆕 **2026-11-30**（HF 权重 11 月 18 日）。Apache-2.0 1.24B 双编码器，将图像、视频与多语言文本映射到共享 1,024 维向量空间用于跨模态检索；[Hugging Face 权重](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)。
- [Voxtral 3](https://mistral.ai/news/voxtral-3/) - 🆕 **2026 年 10 月 22 日**。语音转写与语音合成模型家族，外加语音 Agent SDK，覆盖 50+ 语言、实时流式、带情绪的合成和工具调用；可通过 Mistral 的欧盟托管 API 或自部署使用。
- [Mistral 5 Flash](https://docs.mistral.ai/models/mistral-5-flash) - 🆕 **2026-12-17（公开预览，开放权重）**。面向智能体与编程任务的多模态 MoE（`mistral-5-flash` / `mistral-5-0-flash`，文档标明 **422.1B 总参数 / 24.1B 激活**［博文取整为 422B/24B］，1.6B 视觉编码器，1M 上下文，256K 最大输出，文本+图像输入/文本输出），由 Mistral 与 NVIDIA（Nemotron Coalition）联合预训练并由 Mistral 后训练；[Hugging Face NemoChonk Flash 权重](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)采用非 OSI **Mistral Ecosystem Open-Weight 5 License**（修改版 MIT，MaaS 服务或年营收超 10 亿美元机构需另行签约；预览 API 每百万 token 输入 **$0.21** / 缓存 **$0.025** / 输出 **$0.60**；[首发博文](https://mistral.ai/news/mistral-5/)）。
- [Mistral 5 Nano](https://docs.mistral.ai/models/mistral-5-nano) - 🆕 **2026-12-17（公开预览，开放权重）**。面向高并发成本敏感智能体任务的多模态 MoE（`mistral-5-nano` / `mistral-5-0-nano`，文档标明 **95.2B 总参数 / 6.7B 激活**［博文与仓库名取整为 95B/7B］，1.6B 视觉编码器，1M 上下文，256K 最大输出，MXFP4，支持 `low`/`high`/`max` 推理档位），模型卡称可单卡 H100/H200 运行；[Hugging Face NemoChonk Nano 权重](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)采用同款非 OSI **Mistral Ecosystem Open-Weight 5 License**（预览 API 每百万 token 输入 **$0.105** / 缓存 **$0.0125** / 输出 **$0.30**；[首发博文](https://mistral.ai/news/mistral-5/)）。
- [Mistral Large 4](https://docs.mistral.ai/models/mistral-large-4-0) - 🆕 **2026-10-06（预览）；2026-10-29（正式版与开放权重）**。兼具指令与推理模式的原生多模态 MoE（`mistral-large-4-0`，总参数 1.05T / 激活 52B，1M 上下文）；[开放权重](https://mistral.ai/news/mistral-large-4-oss/)采用 Mistral Ecosystem Open-Weight License，官方标准 API 价格为每百万 token 输入 **$0.70** / 缓存输入 **$0.07** / 输出 **$2.10**（低于预览期 $1.36/$4.18；[首发博文](https://mistral.ai/news/mistral-large-4)）。
- [Voxtral Mini Transcribe Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) - Apache-2.0 开放权重流式语音识别模型，与语音生成用途的 Voxtral TTS 不同。
- [Voxtral Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) - 🆕 **2026-10-20（公开预览）**。转写与说话人分离；文档标价每分钟 $0.0035。[模型卡](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0)。
- [Shieldstral 1.0](https://docs.mistral.ai/models/shieldstral-1-0) - 🆕 **2026年8月4日**。Apache-2.0 文本/图像内容审核模型，处于公开预览；支持策略问题、提示词与回复对及拒答分类。
- [Mistral OCR 4.1](https://docs.mistral.ai/models/ocr-4-1) - 文档 OCR 服务，输出段落边界框、结构块标签及置信度分数。
- [Mistral Large 3](https://mistral.ai/news/mistral-3) - 675B 总 / 41B 激活 MoE，256K 上下文。2025 年 12 月发布的多模态开放权重模型；已由 Mistral Large 4（2026 年 10 月 GA）取代。
- [Mistral Medium 3.1](https://docs.mistral.ai/models) - 📦 2025年历史版本，现列入弃用/退役目录；当前Medium条目为Mistral Medium 3.5。
- [Mistral Small 4](https://mistral.ai/news/mistral-small-4) - 2026-03。119B 总 / 6B 激活。融合推理 + 多模态 + 编程的混合模型。
- [Magistral 1.2](https://docs.mistral.ai/models) - 📦 2025年9月发布的历史Medium/Small推理变体，现处于Mistral弃用/退役目录。
- [Devstral 2](https://docs.mistral.ai/models/devstral-2-25-12) - 模型卡版本为2025年12月的历史Agent编程模型；部署前须核对生命周期状态。
- [Codestral 2508](https://docs.mistral.ai/models/codestral-25-08) - Mistral 当前目录中的代码补全模型；参数应以该版本模型卡为准，不能沿用 2024 年初版 22B 的规格。
- [Pixtral Large](https://mistral.ai/) - 124B 多模态 + 1B 视觉编码器，128K 上下文，支持 30+ 高分辨率图像。
- [Ministral 3B/8B/14B](https://mistral.ai/) - 端侧紧凑模型。
- [Mistral Forge](https://mistral.ai/) - 2026-03 自定义 LLM 训练平台。
- [Mistral Medium 3.5](https://docs.mistral.ai/models/model-cards/mistral-medium-3-5-26-04) - **2026-04-28**。Dense 128B 开放权重模型，256K 上下文，Modified MIT 许可。统一指令跟随、推理与代码能力。
- [Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) - 🆕 **2026-07-02**。面向 Lean 4 证明工程的形式化验证模型 —— 119B 总 / 6B 激活参数，Apache 2.0，权重上 Hugging Face 并提供免费 API 端点。miniF2F 得分 100%，解决 PutnamBench 672 题中的 587 题，并在 57 个真实仓库中发现 5 个此前未被报告的 bug。
- [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) - 🆕 **2026-07-08**。Mistral 首个机器人模型 —— 8B 具身导航模型，仅凭单个 RGB 摄像头即可让轮式、足式与飞行机器人根据自然语言指令穿行办公室、家庭与户外环境（未见过的验证场景成功率 76.6%）。完全自研，基于约 40 万条仿真轨迹训练。
- [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) - 支持声音克隆与多语言的开放权重语音生成模型；权重为 CC-BY-NC-4.0，商业部署须另获授权。

### DeepSeek 🇨🇳

- [DeepSeek 应用 API](https://api-docs.deepseek.com/updates/) - 🆕 **2026 年 11 月 13 日**。deepseek-flash 在 Messages、Responses 和 Chat Completions API 中新增联网搜索、带引用的深度思考搜索、文件输入、URL 读取和可选安全检查；Search/Fetch、OCR、ASR、TTS 也作为独立 API 开放，并开源了演示聊天客户端。**2026 年 12 月 25 日（GA）**：Search API 新增自研图像搜索（`text_to_image` 与支持可选 `image.region` 的 `image_to_image`，与文本搜索共享**每 1,000 次成功请求 $0.75** 计费与 100 QPS 账号配额，见 [Search API 指南](https://api-docs.deepseek.com/guides/search.md)；`deepseek-flash` Token 定价不变）。
- [DeepSeek-V4.1-Flash](https://api-docs.deepseek.com/news/news260910) - 🆕 **2026年9月10日**。API 模型 `deepseek-flash`：552B 参数主干的 MoE，预填充激活 8B、解码激活 16B，原生图像输入，1M 上下文，[MIT 许可权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)。高峰/低谷未命中缓存输入每百万 token $0.30/$0.15、输出 $1.20/$0.60；已退役的 V4-Flash 名称路由至该模型。公告还安排了 `deepseek-v4-pro` 的临时路由，但当前价格页仍将该名称对应 V4-Pro-0813，迁移前请核实。继 [DeepSeek-V4.1-Flash-1017](https://api-docs.deepseek.com/news/news261017)（**2026-10-17**，同时将 Search 与 Fetch 定价为每 1,000 次调用 $0.75；Search API 每 1,000 次成功请求 $0.75 已于 2026-12-25 扩展涵盖文本与图像搜索）之后，**[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)**（**2026-12-14**）现已成为官网、App 与 API 上 `deepseek-flash` 的当前版本且定价不变，采用 NVIDIA GPU 与华为昇腾 Ascend 950DT 联合训练并在 Hugging Face 开放 [MIT 许可权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)（注：HF 混合精度 safetensors 总量约 763B，与 552B 主干表述口径不同），强化并行工具调用与计算机操作能力（适配 DeepSeek Harness、Codex、Claude Code、OpenCode），厂商自报 Terminal-Bench 4.1 61.1、Terminal-Bench Science 0.1 46.5、SWE-sweep 13.1、OSWorld V2.1 83.3（82 题官方离线子集）及 THU-ResearchMath 65.7。
- [DeepSeek-V4-Pro-0813 (GA)](https://api-docs.deepseek.com/news/news260813) - **2026年8月13日**。`deepseek-v4-pro` 对应的生产检查点，支持推理强度配置和 Responses API；峰谷计价已于8月16日生效。
- [DeepSeek-V4-Pro](https://api-docs.deepseek.com/news/news260424) - **2026-04-24（预览）；2026 年 7 月中旬正式上线**。1.6T 总 / 49B 激活 MoE，1M 上下文。MIT。Agent、世界知识、推理领域开源标杆。最大输出 384K，并发上限 500。`deepseek-v4-pro` / `deepseek-v4-flash` 为生产 API 模型（V4-Pro 自 8 月 13 日起服务 0813 检查点 —— 见上；2026-08-16 起实行高峰/低谷分层计价）。
- [DeepSeek-V4-Flash](https://api-docs.deepseek.com/news/news260424) - 📦 API 模型已于2026年9月10日退役，旧名称路由至 V4.1-Flash。2026-04-24。284B 总 / 13B 激活 MoE，1M 上下文。MIT。性价比层 —— 2026-08-16 起：高峰每 100 万 token **命中缓存输入 $0.014 / 未命中 $0.44，输出 $1.32**，低谷 **$0.007 / $0.22 / $0.66**；最大输出 384K，并发上限 2500（[定价](https://api-docs.deepseek.com/quick_start/pricing)）。
- [DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731) - 🆕 **2026-07-31**。DeepSeek 发布的更新 Flash 检查点 —— 相同 284B/13B 激活 MoE 架构，相同 API/定价，但在 Agent 任务基准上表现优于 V4-Pro（预览版）。MIT 协议开源至 Hugging Face，直接替换 `deepseek-v4-flash` API 用户即可使用。
- [DeepSeek-V4-Flash-Vision-Exp](https://api-docs.deepseek.com/news/news260821) - 🆕 **2026-08-21**。实验性多模态 API 模型（`deepseek-v4-flash-vision-exp`）：文本 / Agent / 推理对齐 V4-Flash，多模态 Agent 基准接近 Opus-4.8。图像按 V4-Flash 计价（每张最多 384 token）；支持 Chat Completions / Messages / Responses；可用 base64、URL 或 Files API。同日上线免费 **Files API**（上传一次后用 `file_id` 复用）。DeepSeek Harness 0.1.1 当天支持。
- [DeepSeek Agent Harness 团队](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race) - **2026-05-19**。DeepSeek 从 Jane Street 挨角一名资深工程师，为新设的 "AI harness" 团队搭建把 DeepSeek V4 所能生产化为 **能收费的自主 Agent** 的硬调度 / 程序化套件 —— 首个明确信号：DeepSeek 开始从原生模型 R&D 跳到 Agent 产品化。
- [DeepSeek-V3.2](https://www.deepseek.com/) - 2025-12 发布。671B MoE，V3.2 Speciale 推理增强。⚠️ V3.2 时代的 API 模型 ID deepseek-chat / deepseek-reasoner 将于 2026-07-24 弃用 —— 由 V4-Flash 各模式接替。
- DeepSeek-R2 - 🧪 **未发布 / 传闻。** 截至 2026 年 7 月中旬无官方公告、模型卡或 API ID；推理能力通过 V4 的 Thinking 模式提供。
- [DeepSeek-R1](https://www.deepseek.com/) - 2025-01 发布的思维链推理模型。
- [DeepSeek-Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2) - 编程模型，对标 GPT-4。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-Coder-V2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### Alibaba (Qwen) 🇨🇳

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) - 🆕 **2026 年 12 月 3 日（权重）**。Apache-2.0 多模态 MoE：总参数 35B、激活 3B，另有 20B n-gram 嵌入和 2B MTP，原生 1,048,576 token 上下文，支持文本和图像输入。日期取自 Hugging Face `createdAt`；模型卡没有单独的发布博文日期。
- [Qwen4-Max](https://www.alibabagroup.com/en-US/document-2060139246777270272) - 🆕 **2026 年 11 月 16 日**。Qwen4 架构首个模型：稀疏 MoE，总参数 2.4T、激活 71B，原生视觉输入，1M token 上下文。阿里称单任务成本低于 Qwen3.8-Max；通过 QwenCloud、QwenWork、QwenStudio 和 Qoder 提供，发布时未开放权重。**百炼文档更新（2026-12-07）**：预览别名 `qwen4-max-preview` 已下线，原 ID 请求自动路由至稳定版 `qwen4-max` 并按标准费率计费（[阿里云文档](https://www.alibabacloud.com/help/zh/model-studio/qwen4-max)）。注：QwenCloud 的 `decision-model-preview` 已于 **2026-12-14** 停止服务且未指定替代模型（[下线通知](https://docs.qwencloud.com/changelog/model-deprecations/decision-model-preview)，2026-11-28 发布）。
- [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) - 🆕 **2026年8月**。实验性多模态 MoE：125B 参数/6B 激活，另含 51B n-gram 表和 4B MTP；原生 262K 上下文，可扩展至 1M，采用 Qwen Community License 1.0。
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) - 🆕 **2026-08-14**。Qwen3.8-Max 的开源权重 27B 多模态（文本/图像/视频输入）蒸馏版，以 **Apache 2.0** 协议发布至 Hugging Face —— 面向约 24 GB 显存的消费级 GPU（RTX 4090 级别）。Qwen3.8-Max 发布时承诺的开源权重配套模型，如期交付。
- [Qwen3.8-Max / Qwen3.8-2.4T-A95B](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) - **2026年8月**。多模态旗舰，已有官方可下载检查点；完整模型权重采用 Qwen 自定义许可，独立的 Qwen3.8-27B 检查点则采用 Apache-2.0。
- [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) - **2026-05-20 — 阿里云杭州峰会**。为 AI Agent 量身打造的新一代顶级：代理型编程、复杂推理、「长静间距」多步任务能力；同期亊相新的 T-Head **珄武 M890** AI 算力芯片与全栈 AI 基础设施升级。面向全球开发者 / 企业即将上线。
- [Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena) - **2026-05-18**。杭州峰会前的预览梯队；LM Arena 上文本 + 视觉双赛道均为**中文世界最高分**中国模型。
- [Qwen3.6-27B](https://qwen.ai/blog?id=qwen3.6-27b) - **2026-04-22**。27B 密集多模态。开源。Agent 编程 + 思维上下文保持。
- [Qwen3.6-Max-Preview](https://qwen.ai/) - **2026-04-18**。闭源前沿预览。1M 上下文，中文模型编程榜顶尖。
- [Qwen3.6-35B-A3B](https://qwen.ai/blog?id=qwen3.6-35b-a3b) - **2026-04-15**。MoE 35B 总 / 3B 激活。Apache 2.0。稳定性与实用性增强。
- [Qwen3.6-Plus](https://qwen.ai/) - **2026-04-02**。闭源旗舰。token 性价比高，长上下文 + 工具调用 + Agent 表现强。
- [HappyHorse 1.1](https://technode.com/2026/06/23/alibaba-unveils-happyhorse-1-1-video-generation-model-launches-global-ai-filmmaking-competition/) - 🆕 **2026-06-23**。阿里视频生成模型（T2V/I2V/S2V，最长 15 秒 1080p 带同步音频，多镜头角色一致性强）。HappyHorse 1.0 曾匿名上线并登顶视频榜单，2026-04-28 进入限量公测。
- [Qwen3.5 Max Pro](https://qwen.ai/) - 2026-04。高性能旗舰。
- [Qwen3.5 Omni Plus](https://qwen.ai/) - 2026-04。统一文本 + 图像输入的全模态基座。
- [Qwen3-Max-Thinking](https://qwen.ai/) - 阿里最强思维模型。1T+ 参数。
- [Qwen3.5-Omni](https://qwen.ai/) - 2026-03。完全全模态：文/视/听/动。113 种语言识别，256K 上下文。
- [Qwen3-Coder-Next](https://qwen.ai/) - 2026-02。开源编程 Agent 模型，MoE 80B 总 / 3B 激活。
- [Qwen3 235B-A22B](https://qwen.ai/) - 双模式推理 MoE。数学、代码、常识强。
- [Qwen2.5 Coder 32B](https://github.com/QwenLM/Qwen3-Coder) - 顶级开源编程模型。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2FQwen3-Coder&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### xAI / SpaceXAI (Grok)

- [Grok Build 0.1 停止服务](https://docs.grok.com/developers/release-notes) - 📦 **2026 年 11 月 19 日**。grok-build-0.1 不再由 xAI API 提供；Grok 4.7 Fast 仍只在 Cursor 和 Grok Build 中可用。11 月 2 日，grok-imagine-image-quality 与 grok-imagine-image-pro 的请求被转到低画质的 grok-imagine-image-2.0。
- [Grok 4.7](https://docs.grok.com/developers/release-notes) - 🆕 **2026年9月21日**。xAI API 上的 `grok-4.7`，面向编程、Agent 任务与知识工作：500K 上下文，文本与图像输入，推理强度 low–xhigh；提示词低于 200K token 时每百万输入/缓存/输出 $2/$0.50/$6，超过后 $4/$1/$12。Grok 4.7 Fast（2 倍价格）仅在 Cursor 和 Grok Build 中提供；截至 2026-12-31 仍是 [`docs.grok.com/developers/models`](https://docs.grok.com/developers/models) 列出的旗舰文本/编程模型（未列出 `grok-4.8`）。
- [Grok 4.6](https://x.ai/news/grok-4-6) - **2026年8月12日**。通过 API、Cursor、Grok Build 提供的编程与 Agent 模型，每百万 token 输入/输出起价 $2/$6；Fast 价格翻倍。
- [Grok Bot](https://docs.grok.com/developers/release-notes) - 🆕 **2026-08-11（早期 beta）**。可长期存续的 AI 队友，运行在**持久化云端计算机**上，支持消息、审批、连接器与例行任务 —— xAI 进军常驻自主 Agent 领域之作。**2026-12-16（[更新日志](https://grok.com/product/changelog)）**：**`1.12.1`** 为由管理员托管账单的团队成员在接近或触达限额时显示用量卡片（支持 Request upgrade / Request higher limit），承接 **12 月 14 日** `1.11.3`（对话发布 Web 应用、Outlook 例程、OneNote）、`1.11.2`（对话“yes”审批）与 **12 月 11 日（[`v1.11.1`](https://grok.com/product/bot/changelog#v1.11.1)）** macOS Point and Chat（均属应用更新，非模型变更）。
- [Grok 4.5](https://x.ai/) - 🆕 **2026-07-08**。与 Cursor 共同训练，利用真实开发者交互数据优化编程与 Agent 能力。支持 500K token 上下文、函数调用、结构化输出、web/X 搜索、代码执行、文档搜索与上下文压缩。定价 $2/$6 每百万 token。EU API 控制台于 2026-07-17 上线。2026-08-12 起旗舰地位被 Grok 4.6 取代。
- [Grok 4.3 GA](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-grok-4-3-on-microsoft-foundry-latest-generation-agentic-capabilities/4517096) - **2026-05**。Grok 4.3 在 Microsoft Foundry 与 OCI Generative AI 上 GA；xAI 面向 Agent 工作负载的旗舰，工具调用与长链推理能力升级。
- [Grok 4.3 Beta](https://x.ai/) - 2026-04。最新迭代，推理与编程基准提升，详见 [`2026.4` benchmark snapshot](https://benchlm.ai/)。
- [Grok 4.20](https://x.ai/) - 2026-02。多 Agent 系统（Heavy 模式 4 标准 + 16 专家 Agent），2M 上下文。
- [Grok 4 / 4 Heavy](https://x.ai/) - 2025-07 发布。xAI Grok 4 世代的前沿模型。
- [Grok 3 / 3 Mini](https://x.ai/) - 2025-02。首批 "Think Mode" 推理模型。

### Microsoft (MAI)

- [MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) - 🆕 **2026-12-03**。取代 `MAI-Transcribe-2` 的专有语音识别与说话人分离模型；支持 65 种语言与最多 10,000 个关键词，定价每音频小时 **$0.10**（厂商自报不到 6 秒即可处理 1 小时音频）。
- [MAI Code 2 与 MAI Code 2 Flash](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/) - 🆕 **2026-11-17（Microsoft Ignite 2026）**。取代 `MAI-Code-1.1-Flash` 的企业级专有编程模型：`MAI Code 2` 面向深度调试、多文件实现与全仓库推理，`MAI Code 2 Flash` 面向高频修改与快速迭代。
- [MAI Cyber 2 Flash](https://microsoft.ai/news/introducing-mai-cyber-2-flash/) - 🆕 **2026-11-17（Microsoft Ignite 2026）**。取代 `MAI-Cyber-1-Flash` 并集成至微软安全产品的专有网络安全模型；微软自报在 CyberGym-E2E 上以不到单任务 2% 的成本达到 92.3%（对比 GPT-6 Astra 91.5%）。
- [MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) - 🆕 **2026-11-17（Microsoft Ignite 2026）**。Microsoft AI 首个专有企业级语音到语音实时对话模型，起价每音频分钟 **$0.01**（厂商自报在 Big Bench Audio 与 Tau-Voice 上优于 GPT Realtime 2.1）。
- [MAI Image 2.7 与 MAI Image 2.7 Flash（含 Canvas）](https://microsoft.ai/news/introducing-mai-image-2-7/) - 🆕 **2026-11-17（Microsoft Ignite 2026）**。Microsoft Foundry 公测中的专有图像生成与编辑模型（约每千张 **$35**），取代 `MAI-Image-2.6`，同期推出由 `MAI Image 2.7 Flash` 驱动的交互式 **Canvas** 图像编辑工作区。
- [MAI-Transcribe-2-Streaming](https://microsoft.ai/news/our-first-streaming-transcription-model/) - 🆕 **2026年10月1日**。微软首个流式语音识别模型：支持 60 种语言及连续语言检测，首个部分转写约 100 毫秒；在 Microsoft Foundry、MAI Playground、Vercel 和 Azure Voice Live 提供，年底前引导价每音频小时 $0.54。
- [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) - 🆕 **2026年9月3日**。语音识别模型，支持说话人区分、词级时间戳、词汇偏置与60种语言；促销价为每小时音频 $0.10，持续至年底。
- [Microsoft MAI-Code-1-Flash](https://microsoft.ai/news/introducingmai-code-1-flash/) - **Build 2026（2026 年 6 月 2 日）**。微软首个完全脱离 OpenAI 技术、从零自研的编程基础模型。5B 参数，自适应思考长度，已上线 GitHub Copilot。在四大核心编程基准上击败 Claude Haiku 4.5（SWE-Bench Pro 51.2% vs 35.2%，领先 16 分），SWE-Bench Verified 任务最多省 60% token。
- [Microsoft MAI-Thinking-1](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) - **Build 2026（2026 年 6 月 2 日）**。微软首个完全脱离 OpenAI 数据、从零自训的推理模型；与 MAI-Code-1-Flash 同发，标志微软的基础模型独立进程。
- [MAI-Code-1.1-Flash](https://microsoft.ai/news/mai-code-1-1-flash-br-better-faster-at-a-quarter-of-the-cost/) - 🆕 **2026-08-11**（**已于 2026-12-18 在 GitHub Copilot 退役**；已移入[支持模型列表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表，[GitHub 更新日志](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)建议改用 `MAI Code 2 Flash`）。相对 6 月 1.0 的生产 Copilot 主力：代码质量更高、**token 效率 +25%**、**成本约 1/4**；Terminal-Bench 2.1 +22%，.NET 任务 +15%。
- [MAI-Image-2.6](https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai/) - 🆕 **2026-08-10**（Arena 编辑榜更新 **08-18**）。发布时 Arena 文生图第 2；到 8 月 18 日图像编辑第 3，高于 Nano Banana 与 Muse Image（相对 2.5 +79 Elo）。MAI Playground + Foundry 私有预览。**2026年9月4日**：新增 [MAI-Image-2.6-Flash](https://microsoft.ai/news/pushing-the-quality-cost-frontier-with-mai-image-2-6/)，两款模型在 Microsoft Foundry 进入公开预览。
- [MAI-Cyber-1-Flash](https://microsoft.ai/news/introducing-mai-cyber-1-flash-inside-mdash/) - 🆕 **2026-08-13**。MDASH 内的网络安全模型；微软称以领先模型约 **50% 成本**达到世界级表现。

### Microsoft (Phi)

- [Phi-4-reasoning-vision-15B](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B) - MIT 许可的15B视觉语言模型，结合图像理解与推理；部署要求以官方检查点说明为准。
- [Phi-4](https://azure.microsoft.com/en-us/products/phi) - 14B SLM，推理水平媲美更大模型。MIT。
- [Phi-4-mini](https://azure.microsoft.com/en-us/products/phi) - 3.8B 密集，128K 上下文。推理 / 数学 / 编程 / 函数调用都强。
- [Phi-4-multimodal](https://azure.microsoft.com/en-us/products/phi) - 5.6B 首个多模态 Phi（语音 + 视觉 + 文本）。

### Cohere

- [Command A+](https://docs.cohere.com/docs/command-a-plus) - **2026年5月**。`command-a-plus-05-2026` 统一图像输入、推理、工具使用与翻译，支持128K输入上下文和64K输出。
- [Command A](https://docs.cohere.com/v2/changelog/command-a) - 2025-03-13 发布。111B 开源权重，256K 上下文。Agent / 多语言 / 编程聚焦。
- [Command R+](https://cohere.com/) - 企业级 RAG 模型，128K 上下文，10 种语言，带引用 grounded generation。
- [Command R](https://cohere.com/) - 经济型 RAG 模型。

### Baidu (ERNIE / 文心) 🇨🇳

- [ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/) - 🆕 🇨🇳 **2026-11-11**（11 月 23 日开源权重）。Apache-2.0 许可 MoE 模型，总参数 280B / 激活 14B，1M token 上下文，面向编程、3D 建模与知识工作；[Hugging Face 权重](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)。
- [ERNIE-5.5-Flash-Base（文心 5.5 Flash Base）](https://ernie.baidu.com/zh/release/ernie-5-5-flash-base/) - 🆕 🇨🇳 **2026-11-05（开放权重，仅预训练终点 Base 检查点）**。百度稀疏 MoE 基座模型（**总参数 280B / 激活 14B**；FP8+BF16 safetensors 约 286.25B；33.5T tokens 从零预训练；128K 训练 / 1M 推理上下文；未经中训练与后训练），采用自定义非 OSI **ERNIE 5.5 Flash Base Model License Agreement v1.0**（非 Apache-2.0；[Hugging Face](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base)）。
- [ERNIE 5.1](https://ernie.baidu.com/blog/posts/ernie-5.1-0508-release/) - **官方发布文：2026年5月9日**。通过异步强化学习与 Agent 后训练增强写作、推理及工具任务的文心模型更新。
- [ERNIE 5.0](https://ernie.baidu.com/) - 2025-11-13 发布（百度世界大会）。2.4T 参数全模态 MoE（每次激活 <3%）。
- [ERNIE 4.5](https://yiyan.baidu.com/) - 2025 多模态前作。中文与推理强。

### Zhipu AI / Z.ai (GLM) 🇨🇳

- [GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4) - 🆕 **2026-12-05 核对（中文文档 2026-12-14 核对；2026-12-23 发布公开权重）**。Z.ai 当前旗舰，API id `glm-5.4`：基于约 750B 规模模型（754B 存储参数）改造的 Loop Transformer，把 GLM-5 的 28 层复用两轮（[智谱中文文档](https://docs.bigmodel.cn/cn/guide/models/glm-5.4)称智能水平达 2–3T 级且 GLM Coding Plan 周限额为 GLM-5.3 的 1.5 倍）；1M 上下文、128K 输出，输入支持图像、视频、文本和文件。[定价页](https://docs.z.ai/guides/overview/pricing) 为每百万 token 输入 $1.40、缓存输入 $0.26、输出 $4.40。已于 2026-12-02 首发登陆 [Mistral Cloud](https://mistral.ai/news/glm-5-4/) 欧洲基础设施（API ID `zai-glm-5-4`）。**2026-12-23**：在 Hugging Face 发布非门控公开权重（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4) MXFP8/BF16、282 分片，及 [`zai-org/GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)），采用非 OSI 自定义 [**GLM-5.4 License**](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（允许免费使用、修改、微调与再分发，但若被许可方及其关联方连续 12 个月营收超过 10 亿美元并将模型用于商业 MaaS 服务，须先通过 Z.ai 安全审查）。
- [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) - 🆕 MIT 许可多模态 MoE，总参数 320B、激活 18B，采用稀疏/线性混合注意力并支持配置推理强度；Z.ai API [定价页](https://docs.z.ai/guides/overview/pricing)标注每百万 token 输入 $0.15 / 缓存 $0.03 / 输出 $0.50。
- [GLM-5.3-FlashX / GLM-5.3-FlashX-Legal](https://docs.z.ai/guides/overview/pricing) - 🆕 见于 Z.ai API 价目表，每百万 token 输入 $0.37 / 缓存 $0.075（缓存存储限时免费）/ 输出 $1.25；定价页未注明发布日期或开源权重。
- [GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) - 🆕 官方编程/推理权重现已可下载，采用自定义 GLM-5.3 License，并非 GLM-5.2 的 MIT；支持 vLLM/SGLang 部署。
- [GLM-5.2](https://z.ai/blog/glm-5.2) - **2026-06-13**。编程优先的 744B MoE 旗舰，**100万 token 上下文**（约为 GLM-5.1 的 5 倍），输出最高 131K token。已上线全部 GLM Coding Plan 套餐；MIT 开源权重 + 独立 API 于发布当周陆续放出。开箱兼容 Claude Code、Cline、OpenCode、Roo Code、Goose、OpenClaw。（发布时未公布基准分数。）
- [GLM-5.1](https://z.ai/blog/glm-5.1) - **2026-04-08**。744B MoE / 40B 激活，200K 上下文。MIT。SWE-Bench Pro 第一。
- [ZCode](https://www.scmp.com/tech/tech-trends/article/3359170/zhipu-ai-releases-harness-glm-52-model-chinese-firm-takes-aim-anthropic) - 🆕 🇨🇳 **2026-07-02**。智谱为 GLM-5.2 打造的 Agent harness —— 把模型变成自主编程 Agent，正面对标 Claude Code；发布促销包括 Coding Plan 订阅用户 +50% 配额、新用户 500 万免费 token。
- [GLM-5 Reasoning](https://z.ai/) - 2026-04。BenchLM 85 —— **开源最高分**。SWE-Bench Pro 超过 GPT-5.4 与 Claude Opus 4.6。
- [GLM-5V-Turbo](https://z.ai/) - 2026-04。原生多模态 Agent —— 视觉、视频片段、文本输入。性价比平衡。
- [GLM-5](https://z.ai/) - 2026-02 发布。744B 参数，Agent 能力前沿。MIT。
- [GLM-4.7](https://z.ai/) - 2025 末发布。SWE-Bench 持平 Claude Opus 4。

### MiniMax

- [MiniMax M4](https://www.minimax.io/blog/m4) - 🆕 🇨🇳 **2026-12-04**。MiniMax 原生多模态 MoE 旗舰模型，总参数 2.74T、单 token 激活 66B，支持 1M token 上下文（API 定价每百万 token 输入 $0.80 / 缓存 $0.05 / 输出 $3.10；按量计费专属 **`MiniMax-M4-Highspeed`** 档位输出提速约 2–3 倍，每百万 token 输入 $1.60 / 缓存 $0.10 / 输出 $6.20，见[模型列表](https://platform.minimax.io/docs/faq/models)与[定价页](https://platform.minimax.io/docs/guides/pricing-paygo)；12 月 16 日起亦于 [Fireworks AI](https://fireworks.ai/blog/minimax-m4-fireworks) 提供同价无服务器托管），面向编程、金融、设计与 Computer Use，通过 MiniMax API 与 MiniMax Code 提供；支持华为昇腾 950DT 与平头哥真武 M890 超节点等国产芯片部署（相比 Kimi K3.1 on GB300 达 3 倍吞吐为厂商援引 SemiAnalysis 数据的自报对比）。**开放权重状态**：官方已公布[技术报告仓库](https://github.com/MiniMax-AI/MiniMax-M4)（无许可文件），并声明权重**计划**在完成内部与第三方安全评估后开源（截至 2026-12-18 仍未发布至 Hugging Face）。**2026-12-11**：MiniMax 公布分级发布策略，公开版 M4 对部分前沿能力设限，同时内部模型 **MiniMax Internal Model（MIM）** 向受信任机构、企业与研究人员开放小范围内测；另据 [MiniMax Research（2026-11-20）](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)，厂商报告 MIM 完成了多项自动化密码分析（厂商自报，未经独立审计）。**2026-12-07**：MiniMax 开源 **[MFlashKV](https://github.com/MiniMax-AI/MFlashKV)**（MIT，[博客](https://www.minimax.io/blog/mflashkv-open)），支持 NVIDIA RoCEv2 与昇腾 950DT 的 SSD 扩展 KV 缓存引擎（99.4% 仅指每 GB NVMe 相比 HBM 的存储介质成本，而非端到端推理总成本）。**2026-12-13**：MiniMax **M Plan** 订阅新增自部署 **DeepSeek V4.1 Flash**（无 5 小时限额，与 M4、M3.1 Flash、H3 并列），同时旧版 **Token Plan 停止向新购开放**（[Token Plan 公告](https://platform.minimax.io/docs/m-plan/token-plan-notice)）。
- [MiniMax M3.1 Flash](https://www.minimax.io/blog/minimax-m31f) - 🆕 🇨🇳 **2026-10-19**。高速 Agent 模型（曾以 Space Bunny 匿名测试），面向协作办公、编程、Computer Use 与网络安全；MiniMax 报告在线推理提速近 3 倍、使用成本降低 70%。
- [MiniMax M3](https://huggingface.co/MiniMaxAI/MiniMax-M3) - 面向编程与 Agent 任务的开放权重多模态模型，采用 MiniMax Sparse Attention，支持1M上下文；权重为 MiniMax Community License。
- [MiniMax-M2.7 (开源权重)](https://www.minimax.io/) - 2026-04。230B 级开源权重旗舰。编程与 Agent 任务顶级表现。
- [MiniMax M2.7 (release history)](https://huggingface.co/MiniMaxAI/MiniMax-M2.7) - MiniMax较早的Agent/编程模型，已有可下载权重及专属许可；云端发布描述不能据此解释为仍仅有闭源服务。
- [MiniMax M2.5](https://www.codemotion.com/magazine/ai-ml/minimax-m2-5-low-costs-high-performance/) - 🇨🇳 **2026-02**。230B 参数旗舰，主打 "真实世界生产力" 与高性价比。
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) - 🆕 🇨🇳 **2026-07**（HF 创建于 7 月 28 日）。开源权重全模态生成：理解文本/图像/视频/音频，输出最高 2K / 15 秒、带原生立体声音频的视频。33B 稠密 Omni Transformer；`minimax-h3-community-license-agreement`。现为 MiniMax 视频旗舰（接替 Hailuo 2.3）。HF 下载 440 万+。
- [Hailuo 2.3 / 2.3 Fast](https://www.minimax.io/news/minimax-hailuo-23) - 🇨🇳 **2025-10**。前代视频模型 —— SOTA 物理效果、角色微表情、强风格化；Hailuo 02（2025）仍作为聚焦 I2V 的变体保留。视频旗舰已由 MiniMax H3（2026-07）接替。
- [MiniMax Music 3.0](https://huggingface.co/MiniMaxAI/MiniMax-Music3) - 🆕 🇨🇳 **2026-08-13**。开源权重音乐模型，可生成最长 **五分钟** 完整歌曲（8B Global LLM + 0.6B Local LLM，32 kHz 16-bit 立体声 WAV）。现为 MiniMax 音乐旗舰。
- [MiniMax Music 2.6](https://aimlapi.com/blog/the-ultimate-guide-to-minimax-models-2026-m2-7-music-2-6-hailuo-video-advanced-tts) - 🇨🇳 **2026-04-10**。翻唱向前代；音乐旗舰已由 Music 3.0 接替。
- [MiniMax-M1-80k](https://www.minimax.io/) - 开源混合注意力推理模型。456B 参数，1M token 上下文。
- [Hailuo AI (视频)](https://hailuoai.video/) - 文生 / 图生视频，AI 主播 + 配音 + 角色一致性。
- [Kilo Code 集成](https://www.minimax.io/) - MiniMax 系列模型在 Kilo Code（kilo.ai 的开源 AI 编程扩展）中被重点采用。

### Moonshot AI (Kimi) 🇨🇳

- [Kimi K3.2 Flash（`k3.2-flash`）](https://www.kimi.ai/blog/kimi-k3-2-flash) - 🆕 🇨🇳 **2026-12-21 至 12-22（消费端与 Kimi Code 推送；自助 API 已依 2026 年 12 月[平台更新日志](https://platform.kimi.ai/docs/platform-changelog)正式上线，2026-12-31 复核；开放权重仍未发布）**。月之暗面首款主打速度与性价比的 Flash 档位模型，支持 **1M 上下文**、原生图像与视频输入（base64 或 `ms://` 文件 ID）、常开思考（`reasoning_effort`：`low`/`medium`/`high`/`xhigh`/`max`，默认 `max`；`max_completion_tokens` 默认 131,072 最高 1,048,576；`temperature=1.0`、`top_p=0.95`），并已适配华为昇腾 950DT 与平头哥真武 M890；据[模型与模式选择说明](https://www.kimi.ai/help/others/model-mode-selection)，移动端需 Android/HarmonyOS `3.2.5+` 或 iOS `3.2.4+`（网页端无版本门槛；`K2.8 Preview` 保留于更多模型中；Extra Long 1M 需 Pro+，Agent Swarm 最高 300 子智能体 / 4,000+ 工具调用需 Plus+）。自助 API（`model="kimi-k3.2-flash"`，端点 `https://api.moonshot.ai/v1`，见 [API 快速开始](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)）在完整 1M 窗口内统一计价每百万输入/输出 **$0.30 / $1.20**（缓存命中 **$0.006**；Tier0 限额提升至并发 3、RPM 10、TPD 无上限、TPM 500,000；另自 12/25 起同步上线 [Vercel AI Gateway](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)；高难任务仍推荐 K3.1 Pro；截至 12 月 31 日 [Kimi API 定价页](https://platform.kimi.ai/docs/pricing/chat)对 K2 系列下线仍使用“计划退役”表述，尚未确认完成）。
- [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) - 🆕 **2026-10-24**（11 月 2 日发布权重；**2026-12-15 在 GitHub Copilot 正式可用**，见 [GitHub 更新日志](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)）。Kimi K3 的后训练版本，1M token 上下文，另有输出速度 2–3 倍的 Highspeed 版；Moonshot 称 Terminal-Bench 4.0 得分 65.7%，[开放权重已在 Hugging Face 上线](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)（自定义 Kimi K3.1 Pro License）。
- [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) - 开放权重多模态 MoE，总参数 2.8T、激活 104B，1M 上下文；自定义 Kimi K3 License 对大型模型服务业务另有条款。**托管弃用动态（2026-12-18）**：**已于 2026-12-18 在 GitHub Copilot 正式弃用/退役**（已移入[支持模型表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表，[GitHub 更新日志](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)建议改用 `Kimi K3.1 Pro`）；Kimi Code Plan 原定 **2026-12-18 20:00（UTC+8）** 下线 `k3`/`k3-256k` 的时点已过，但截至 2026-12-18 晚间 UTC，官方 [Kimi Code 模型文档](https://www.kimi.com/code/docs/kimi-code/models.html)仍标注“即将下线”且 [Kimi API 模型表](https://platform.kimi.ai/docs/models.md)仍保留 `kimi-k3`（下线完成尚未确认；Hugging Face 开放权重维持可用）。
- [Kimi K2.7 Code](https://kimi.ai/) - **2026-06-12**。K2.6 的编程优先继任者 —— 1T MoE / 32B 激活（384 专家），256K 上下文，Modified MIT，已上 Hugging Face + Kimi API。面向长程 Agent 编程，推理 token 用量约降 30%；官方 Kimi Code Bench v2 较 K2.6 +21.8%（厂商基准）。每百万输入/输出 0.95 / 4.00 美元。**API 下线**：`kimi-k2.7-code` 与 `kimi-k2.7-code-highspeed` 已停止向新注册用户提供（2026-11-01 前注册用户可继续使用至预计 2026 年 12 月底全面下线；[Kimi 模型列表](https://platform.kimi.com/docs/models)）。
- [Kimi K2.6](https://kimi.ai/) - **2026-04-20~21**。1T MoE / 32B 激活，256K 上下文。编程增强、长任务执行、**最大 1000 个 Agent 协作集群**。支持 `thinking.keep="all"` 持久推理。OpenClaw v2026.4.20+ 默认模型。**API 下线**：`kimi-k2.6` 已停止向新注册用户提供（2026-11-01 前注册用户可继续使用至预计 2026 年 12 月底全面下线；请迁移至 Kimi K3.1 Pro，见 [Kimi 模型列表](https://platform.kimi.com/docs/models)）。
- [Kimi K2.5](https://kimi.ai/) - 2026-01 至 02。1T 总 / 32B 激活 MoE。原生多模态，最多 100 个并行子 Agent。开源。⚠️ 2026-05-25 已停止支持；不再向新注册用户开放，**平台将于 2026-08-31 全面下线** —— 请迁移到 K2.6。
- [Kimi Code](https://kimi.ai/) - 月之暗面编程套件，涵盖 CLI（`2.12.0`）、Desktop（`1.9.0`）与 VS Code，支持 MCP、Skills、Plugins、Hooks、ACP 与实验性 Tower 多智能体工作流（详见编程 Agent 章节）。

### ByteDance (Doubao / 豆包) 🇨🇳

- [Doubao-Seed-2.2-Turbo](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-2-turbo) - 🆕 🇨🇳 **2026-12-15 至 12-16（托管模型 GA；火山引擎 Force 大会）**。字节跳动火山方舟新一代专有 Seed 模型（`doubao-seed-2-2-turbo-261215`），提供 **1,024K 上下文 / 256K 最大输出**并新增**音频输入理解能力**（[方舟模型列表](https://docs.volcengine.com/docs/zh/ark/model-list.md)），主打稳定任务规划、工具调用、端到端办公调研、数据分析以及游戏开发、3D 建模等多模态 Agent 任务（无开放权重；未独立采集到官方定价表）。
- [Seed 2.1](https://seed.bytedance.com/en/seed2_1) - 🆕 当前 Seed 模型，面向通用 Agent 任务与端到端编程，提供官方评测和产品访问入口。
- [Doubao 2.0](https://www.taipeitimes.com/News/biz/archives/2026/02/16/2003852382) - 🇨🇳 **2026-02**。面向 Agent 时代的升级，专注真实任务执行；驱动字节跳动多款消费级 AI 应用。
- [Seedance 2.0](https://economictimes.indiatimes.com/us/news/seedance-2-0-goes-live-as-bytedances-ai-videos-ignite-china-market-rally/articleshow/128150649.cms) - 🇨🇳 **2026-02**。多模态电影级视频生成，2K 分辨率，比 Seedance 1.5 快约 30%。
- [Doubao-Seed-2.0 Pro](https://seed.bytedance.com/en/seed2) - Seed 2.0 Pro 是字节跳动 Seed 2.0 系列的推理与 Agent 工作层级；端点可用性和价格以所在区域的 ModelArk 目录为准。
- [Doubao-Seed-2.0 Lite](https://seed.bytedance.com/) - 通用生产负载。性能效率均衡。
- [Doubao-Seed-2.0 Code](https://seed.bytedance.com/) - 软件开发：代码生成、调试、评审。
- [Seed-Evolving（`doubao-seed-evolving`）](https://docs.volcengine.com/docs/ark/latest-model?lang=zh) - 🇨🇳 字节跳动托管于火山方舟、面向 Agent 与 Coding 场景的 Seed 系列模型；采用滚动模型 ID（2026-06-23 首发，2026-07-14 支持 1M 上下文，2026-11-05 最新 Agent 与抗幻觉优化），无需迁移接入点即可自动获得最新版本。
- [BAGEL](https://github.com/bytedance-seed/BAGEL) - 字节开源多模态模型，文图视频统一理解 + 生成。

### Amazon (Nova & Ergo)

- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) - 🆕 **2026-12-01**。Amazon Frontier Model Research (FMR) 发布的开放权重 MoE 推理模型，专攻软件工程与长程 Agent 任务（独立于 Nova 2 系列）：**总参数 1.1T / 激活 55B**、**1M** 上下文、**128K**（`131,072`）最大输出；[Hugging Face 权重](https://huggingface.co/Amazon-FMR/Ergo)支持 MXFP4/MXFP8/BF16 与首日 SGLang/vLLM；[Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)（`amazon.ergo-1.0`）定价每百万 token **$1 / 缓存 $0.03 / 输出 $3**（Trainium3 输出 400+ tok/s，零数据留存；Turbo 为有限预览）。采用非 OSI 的 **Amazon Ergo Open-Weights License**（连续 12 个月总营收超 2,000 万美元的 MaaS 服务商须另签书面协议）。
- [Amazon Chronos-3](https://huggingface.co/amazon/chronos-3-large) - 🆕 **2026-11-30**。Apache-2.0 预训练时间序列基础模型家族（5 个尺寸），支持零样本单变量、多变量、协变量及文本引导预测。
- [Nova 2 Omni](https://docs.aws.amazon.com/nova/) - Amazon Nova 2 官方产品线中的多模态理解与生成模型。
- [Nova 2 Pro](https://docs.aws.amazon.com/nova/) - Nova 2 系列的推理模型；访问方式、区域可用性和支持模态请以 Amazon Nova 2 官方指南为准。
- [Nova 2 Lite](https://aws.amazon.com/nova/) - **2025-12-02**。快速、高性价比推理，1M token 上下文 + 可调 "thinking effort"。
- [Nova 2 Sonic](https://aws.amazon.com/nova/) - **2025-12-02**。实时语音对语音模型。多语言。
- [Nova Act](https://aws.amazon.com/nova/) - **2025-12-02**。浏览器 Web 任务 Agent 服务，由 Nova 2 Lite 驱动重新上线。
- [Nova Forge](https://aws.amazon.com/nova/) - **2025-12-02**。用自有数据构建自定义 Nova 变体的 "open training" 服务。

### NVIDIA (Nemotron)
- [NVIDIA Nemotron 4（Super / Ultra / Lightning）与 Nemotron 3.5 Decision](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) - 🆕 **2026-12-01（GTC 路线图）；Nemotron 3.5 Decision 权重已于 2026-12-15 正式开放**。NVIDIA 携手 Nemotron 联盟公布 Nemotron 4 家族（**Nemotron 4 Super** 计划 2027 年初发布，尚未 GA），而 **Nemotron 3.5 Decision** 已于 **2026-12-15** 发布开放权重：**8.49B** 稠密 Ministral-3 双向注意力决策模型（131,072 / 128K 上下文，单次前向传播输出 JSON `choice`/`noul`/`score` 用于工具选择与路由，支持 vLLM/SGLang/Transformers，Hugging Face 提供 [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16) 与 [NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)，[NVIDIA 技术博客](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/)），采用非 OSI **`OpenMDW-1.1`** 许可（允许商用与非商用）。
- [NVIDIA Nemotron-Cascade](https://huggingface.co/collections/nvidia/nemotron-cascade) - 🆕 **NeurIPS 2026 最佳论文奖（2026-12-08）**。采用级联强化学习训练的通用推理模型家族（`8B`/`14B-Thinking` 与 `Nemotron-Cascade-2`，[arXiv 2512.13607](https://arxiv.org/abs/2512.13607)，[NeurIPS 奖项公告](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)）；开放权重遵循 NVIDIA Open Model License。
- [NVIDIA Nemotron-Labs Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) - 🆕 **2026-12-18（开放权重；[研究主页](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)）**。混合 Mamba-MoE-Attention 推理与编程模型（约 30B 总参数 / 31.58B，约 3B 激活，52 层与 128 个路由专家，1M / 1,048,576 上下文，单卡 vLLM `>=0.25.1`），基于 `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` 后训练，采用非 OSI **`OpenMDW-1.1`** 许可（Terminal Bench 2.1 85.3 与 SWE Verified 75.7 为 NVIDIA 厂商自报成绩）。
- [NVIDIA Nemotron-Labs Dory2.0-4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) - 🆕 **2026-12-22（开放权重；[研究主页](https://research.nvidia.com/labs/nemotron/dory2.0/)，[arXiv:2610.12582](https://arxiv.org/abs/2610.12582)）**。4B 循环混合 Gated DeltaProduct + 注意力语言模型（英文、最高 256K 上下文、按请求可配 1–4 轮循环，提供 BF16/NVFP4/GGUF 权重），采用非 OSI **`OpenMDW-1.1`** 许可；上游 vLLM 与 `llama.cpp` 支持仍在审核 PR / 固定分叉中，模型卡评测成绩为 NVIDIA 单次自测。
- [NVIDIA Nemotron-Labs-Sigma（3B / 8B）](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct) - 🆕 🧪 **2026-10-05（HF 权重；NeurIPS 2026 展示）**。开放权重 3B 与 8B 连续空间（16-D）扩散语言模型（含 base、SFT instruct、少步蒸馏与自投机检查点；[arXiv:2610.02665](https://arxiv.org/abs/2610.02665)），支持分块并行去噪与 KV 缓存复用；采用 `nvidia-nemotron-open-model-license`（非 OSI，允许商用与非商用）。
- [Nemotron 3.5 Lightning](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) - 面向高效 Agent 任务的开放权重模型，总参数30B、激活3B，提供官方 BF16 和 NVFP4 检查点；许可须按各工件附带的 NVIDIA 条款确认。
- [Nemotron 3.5 ASR](https://developer.nvidia.com/nemotron) - **2026-06-06**。NVIDIA 6 亿参数的 cache-aware 流式语音识别模型 —— 覆盖 40 个语言区域的实时转录。
- [Nemotron 3 Ultra (550B)](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/) - 🆕 **2026-06-04**。开源权重 550B 总 / 55B 激活的混合 Mamba-Transformer MoE，面向长时运行 Agent。美国开源模型中的前沿推理水平，为 Blackwell 优化。
- [Nemotron-Labs-TwoTower](https://huggingface.co/nvidia/Nemotron-Labs-TwoTower-30B-A3B-Base-BF16) - 🆕 🧪 **2026-07-01**。NVIDIA Research 的开源权重扩散语言模型，改造自冻结的 Nemotron-3-Nano-30B-A3B 底座 —— 一座塔保持上下文，另一座塔并行输出 token，无需重训即可获得约 2.4× 吞吐。
- [Nemotron 3 Super](https://developer.nvidia.com/nemotron) - 2026-03-11 发布（GTC）。120B 总 / 12B 激活。1M 上下文。吞吐较前代提升 5 倍。
- [Nemotron 3 Nano](https://developer.nvidia.com/nemotron) - **2025-12-15**。经济型 Transformer-Mamba 混合 MoE。为目标化 Agent 任务优化。
- [Nemotron 3 Nano Omni](https://blogs.nvidia.com/blog/nemotron-3-nano-omni-multimodal-ai-agents/) - **2026-04-28**。30B-A3B 混合 MoE。原生多模态。同类开源 omni 模型 9 倍吞吐。霸榜 6 项排行（MMlongbench-Doc / OCRBenchV2 / WorldSense / DailyOmni / VoiceBench）。

### Tencent (Hunyuan) 🇨🇳

- [腾讯混元 Hy ASR 3.0](https://cloud.tencent.com/document/product/1093/135476) - 🆕 🇨🇳 **2026-12-14（托管 API；[arXiv:2611.14908](https://arxiv.org/abs/2611.14908)）**。腾讯云实时流式语音识别大模型 PaaS 引擎（`Hy-ASR-3.0-preview`；免费 20 路并发、≤5 分钟 16k 单声道 PCM、支持热词/问答/摘要外部上下文；无开放权重），覆盖普通话、英语及汉语多方言（腾讯云文档列出 20 种方言，技术报告说明支持含粤语在内的 13 个汉语方言组；单价因一手计费表未完整核对暂略）。
- [Tencent Hy4.1 Flash](https://huggingface.co/tencent/Hy4.1-flash) - 🆕 🇨🇳 **2026-12-22 至 12-24（非 OSI `tencent-hy-license` 开放权重）**。高性价比多模态图文到文本 MoE，**骨干参数 155.5B**（另含 **63.5B** Engram、**0.43B** ViT 与 **0.85B** DFly2.1 草稿模型）、**激活文本 11.3B + 视觉 0.43B**、1,048,576 上下文，采用混合稀疏/滑动窗口注意力、LatentMoE（512 专家选 16）与工具调用词元（[ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)、[GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash)、[GGUF](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF)）；遵循 [**Tencent Hy License v1.0**](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)（衍生自 Apache-2.0 并附带第 10 条 MaaS 商业条款——明示**并非** Apache-2.0；模型卡亦注明合成中期训练可能影响少样本评测分数）。[TokenHub 在线后付费价目表](https://cloud.tencent.com/document/product/1823/130055)（广州、新加坡；模型 ID `hy4-flash`；2026-12-28 核实）：每百万 Token 输入 ¥0.50、输出 ¥2.00、缓存命中输入 ¥0.02。
- [Tencent Hy4](https://huggingface.co/tencent/Hy4) - 🆕 🇨🇳 **2026 年 11 月（开放权重）**。腾讯混元多模态旗舰 MoE，**总参数 770B / 激活 49B**（另含 1.23B ViT 与 3.3B DFly2 草稿器），1M 上下文，BF16 存储约 1.55 TB；遵循自定义 **Tencent Hy License**（非 OSI 开源；[GitHub](https://github.com/Tencent-Hunyuan/Hy4)）。预览别名 `hy4-preview` 已于 **2026-12-07**（北京时间）下线，未迁移调用自动按 `hy4` 费率切至 `hy4`（[云开发公告](https://docs.cloudbase.net/changelog/updates/hy4-preview-offline)）。
- [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash) - 🆕 🇨🇳 **2026-11-16 至 11-18（开放权重；[研究主页](https://hy.tencent.com/research/hy4-flash)）**。高性价比多模态 MoE，**总参数 224B（含 64B Engram）/ 激活 12B**（BF16 safetensors 约 220.25B），原生 1M 上下文；采用非 OSI **Tencent Hy License v1.0**（衍生自 Apache-2.0，年营收超 5,000 万美元或月活超 1 亿的 MaaS 业务需另行书面授权）。已登陆 [Fireworks 无服务器托管](https://fireworks.ai/blog/hy4-flash-on-fireworks)（11/25；每百万 $0.07/$0.003/$0.281，首发 512K 上下文），Fireworks SII 报告其在 CorporateBench/金融场景具性价比优势，但在 HealthBench Professional（16/18）与 DeepSWE（19/22）排名靠后。
- [Hunyuan Hy3](https://huggingface.co/tencent/Hy3) - Apache-2.0 开放权重 MoE，面向推理和工具使用，提供官方检查点与部署说明。
- [Hunyuan Hy3 Preview](https://hy.tencent.com/hy3-preview) - 🇨🇳 **2026-04**。Hy3 正式版之前的预览版："快慢思维融合" 架构，推理效率提升 40%，支持 vLLM 与 SGLang。GitHub / Hugging Face / ModelScope / GitCode 同步开源。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTencent-Hunyuan%2FHy3-preview&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### Tencent (WeChat Vision) 🇨🇳

- [Tencent WeMM-Embedding-Omni](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B) - 🆕 🇨🇳 **2026-12-09（[arXiv:2612.15097](https://arxiv.org/abs/2612.15097)）**。通用全模态嵌入模型家族（**0.9B / 3B / 5B / 9B / 35B-A3B**），支持文本、图像、视觉文档、音频与原生音视频交错输入以及 `64–4096` 套娃维度；论文报告 MMEB-v3 综合得分 65.4（35B-A3B）/ 64.7（9B）。模型权重为 Apache-2.0，[代码仓库](https://github.com/Tencent/WeMM-Embedding) `LICENSE` 为带腾讯声明前缀的 Apache-2.0 并附 `THIRD_PARTY_NOTICES.md`（因前缀 GitHub 显示为 `NOASSERTION`）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/WeMM-Embedding?style=flat-square)

### Apple

- [Apple Foundation Models 3 / ADM 3 Cloud](https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models) - **2026年6月8日**。共五款模型：端侧 AFM 3 Core/Core Advanced、服务端 AFM 3 Cloud/Cloud Pro，以及在 Private Cloud Compute 运行的图像生成模型 ADM 3 Cloud。
- [OpenELM](https://machinelearning.apple.com/research/openelm) - 开源高效语言模型（270M~3B），Apple Silicon 端侧。

### Samsung

- [Samsung Gauss2](https://news.samsung.com/sg/samsung-electronics-hosts-samsung-developer-conference-korea-2024-unveils-its-improved-gen-ai-model) - 三星官方已记录的专有多模态系列，包含 Compact、Balanced、Supreme，用于内部生产力；本轮未核验到公开的 Gauss 2.3 API 或模型卡。

### Upstage

- [Upstage Solar Mini 4.5（`solar-mini-4-5`）](https://www.upstage.ai/blog/en/solar-mini-4-5) - 🆕 **2026-12-03（GA；11 月 23 日预览）**。专有托管 34B 总参 / 3B 激活 MoE 模型（`solar-mini-4-5-261203`，524,288 输入上下文，兼容 OpenAI SDK，支持工具调用与结构化输出），定价每百万 token **$0.10/$0.40**（2026-12-15 UTC 前享 1 折上线优惠；自托管需商务联系；`solar-mini-4` 别名已改路由且 `solar-mini-4-260922` 将于 2026-12-30 KST 弃用；博客评测成绩为厂商自报）。

### StepFun 🇨🇳

- [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) - 🆕 🇨🇳 **2026-10-15（开放权重 Preview）；2026-12-01（Step 5 正式版 API）**。阶跃星辰开放权重多模态 MoE Preview（HF safetensors 604B / 官博标称 600B 总参、27B 激活，92 层，1M 上下文，支持视觉输入），采用自定义 StepFun 许可（[官博](https://platform.stepfun.ai/blog/inside-step-5-preview)）；[12 月 1 日正式发布的 Step 5](https://www.stepfun.com/news/step-5) 提供 1M 上下文托管多模态 API（文本/图像/视频输入），已上线阶跃星辰、阿里云百炼（`stepfun/step-5`，输出 ¥20/百万 token）与 [OpenRouter](https://openrouter.ai/stepfun/step-5)（$1.00/$2.70 每百万 token），采用商业 API 条款，与开放权重 Preview 检查点区分。**Step Plan 通道变动**：`step-5-preview` **已于 2026-12-18 12:00（北京时间）从 Step Plan 停止服务**（[公告](https://platform.stepfun.com/docs/zh/announcements/step-5-preview-retirement)；请迁移至 `step-5`，开放平台按量付费 API 与开放权重不受影响），同时 `step-router-v1` 计划于 **2026-12-22 12:00（北京时间）** 从 Step Plan 下线（[公告](https://platform.stepfun.com/docs/zh/announcements/step-router-v1-retirement)；迁移至 `step-5` 或 `step-3.7-flash`）。
- [Step 3.7 Flash](https://huggingface.co/stepfun-ai/Step-3.7-Flash) - Apache-2.0 开放权重视觉语言 MoE，面向 Agent 编程与搜索，附有官方部署说明。
- [Step 3.5 Flash](https://github.com/stepfun-ai/Step-3.5-Flash) - 🇨🇳 **2026-02**。开源权重 196B MoE（11B 激活）推理 + Agent 模型；以小搏大，对标更大体量的旗舰。

### Baichuan 🇨🇳

- [Baichuan-M4 (research)](https://arxiv.org/abs/2606.08982) - **2026年6月8日**。持续照护医疗 Agent 系统研究报告，结合推理模型、长期患者记忆、循证检索与多模态临床工具；论文不能证明 API 或权重已公开可用。
- [Baichuan-M3-235B](https://huggingface.co/baichuan-inc/Baichuan-M3-235B) - 官方 235B 医疗领域模型，权重可下载并采用 Apache-2.0。
- [Baichuan-M3 Plus](https://github.com/baichuan-inc/baichuan-mcp-servers/blob/main/packages/baixiaoying-mcp-server/README_EN.md) - 医疗领域模型，为符合条件的机构提供申请制访问计划；可用性与用途限制以百川官方条款为准。

### Inflection AI

- [Inflection 2.5 / Pi](https://inflection.ai/labs) - Inflection 的历史模型世代；实验室仍在开展个人智能研究及 Pi 产品工作，不应标注为已放弃的项目。

### 01.AI 🇨🇳

- [Yi-Lightning](https://www.01.ai/) - **2024年10月**。历史100B MoE模型；01.AI当前产品包括2026年7月发布的 TrueNorth 等企业平台。

### 中国科学院 🇨🇳

- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - **2026年4月**。中科院以 ScienceOne 和学科专用模型构建的科研 AI 系统，配有面向科研工作流的工具。

### 中关村学院（ZGCM） 🇨🇳

- [ZGCM-1.5-27B](https://huggingface.co/zgcagi/ZGCM-1.5-27B) - 🆕 🇨🇳 **2026-12-06（[arXiv:2612.09708](https://arxiv.org/abs/2612.09708)）**。基于 Qwen3.8-27B 后训练的完全开放 Apache-2.0 27B 多模态 Agent 大语言模型（256K 上下文，文本 + 图像；MIT 数据集 `zgcagi/ZGCM-1.5-Data`，Apache-2.0 代码见 [zgcagi/ZGCM-1.5](https://github.com/zgcagi/ZGCM-1.5)）；模型卡特别提醒过度刷榜可能拉长推理链并增加冗余工具调用（基准数据为作者自报）。 ![GitHub stars](https://img.shields.io/github/stars/zgcagi/ZGCM-1.5?style=flat-square)

### 上海创智学院（SII） 🇨🇳

- [Nex N3-266B-Base](https://huggingface.co/nex-agi/Nex-N3-266B-Base) - 🆕 🇨🇳 **2026-12-08（HF 权重采用 Apache-2.0；[arXiv:2612.19608](https://arxiv.org/abs/2612.19608)；配套仓库 [`sii-nex/Nex-N3-266B-Base`](https://github.com/sii-nex/Nex-N3-266B-Base) 未声明顶层 `LICENSE`）**。上海创智学院官方开源的稀疏注意力 MoE 基座模型套件（266B 总参 / 13B 激活，原生 1M 上下文；含 15.8T token `Nex N3-266B-Base` 与 15.4T token `Phase3`），同步开源 500B+ 预训练数据与 Tiny-SFT 潜力评测方案。 ![GitHub stars](https://img.shields.io/github/stars/sii-nex/Nex-N3-266B-Base?style=flat-square)

### Aleph Alpha

- [Aleph Alpha Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini) - 🆕 **2026-12-12（开放权重）**。Apache-2.0 英德双语研究型 MoE（**11.9B 总参 / 0.65B 激活**，兼容 vLLM），按缩减规模复现 Bienenelfe 1 预训练与 Bienenelfe 1.1 后训练方案并同步发布 Base、SFT 与 GGUF 检查点；官方明确限定用于学术 MoE 实验，**不适用于**生产部署或 AI 系统集成。

### 美团（LongCat） 🇨🇳

- [LongCat-2.5](https://www.longcatai.org/models/) - 🆕 🇨🇳 **2026-11-02（预览版 9 月 25 日；2026 年 11 月开源 MIT 权重）**。美团原生多模态 MoE 旗舰（**1.6T 总参 / 约 48B 激活**、1M 上下文、128K 最大输出、离散视觉 token），经大规模长程 RL 训练面向视觉编程与 Agent 框架（[技术博客](https://longcat.ai/blog/longcat-2.5/)）；除托管 API 外，已在 [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-2.5)（含 MIT 量化版 [LongCat-2.5-W4A4](https://huggingface.co/meituan-longcat/LongCat-2.5-W4A4)）与 [魔搭 ModelScope](https://modelscope.cn/models/meituan-longcat/LongCat-2.5) 开放 **MIT 许可权重**（BrowseComp/Terminal Bench/DeepSWE 成绩为厂商自报）。

### 科大讯飞（星火 Spark）

- [Spark-X2.6（4B / 1.7B）](https://huggingface.co/XHToken/Spark-X2.6-4B) - 🆕 🇨🇳 **2026-10-19（开放权重）**。科大讯飞发布于 Hugging Face `XHToken` 组织的 Apache-2.0 端侧 Agent 模型家族，涵盖 4B、4B-Base、[1.7B](https://huggingface.co/XHToken/Spark-X2.6-1.7B) 与 [GGUF](https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF) 版本（中英双语、Transformers）；12 月 14 日国内媒体汇总 Hugging Face 数据称 Spark X2.5/X2.6 及衍生版累计下载超 1,001 万次。

### 华为（openPangu 盘古）

- [openPangu 2.0（Pro / Flash）](https://huggingface.co/openpangu/openPangu-2.0-Pro) - 🆕 🇨🇳 **2026 年 7–9 月（7 月 30 日开放权重；9 月 28 日开源预训练/SFT/RL 代码）**。华为基于昇腾 NPU 原生训练的开放权重 MoE 模型家族（约 34T 训练 token、512K 上下文、1:2 DSA+SWA 分层混合 MLA、4 支流 mHC 残差与 3 头 MTP 自投机）：**openPangu-2.0-Pro**（约 505B 总参 / 约 18B 激活；HF safetensors 约 541.5B）与 **[openPangu-2.0-Flash](https://huggingface.co/openpangu/openPangu-2.0-Flash)**（约 92B 总参 / 约 6B 激活）；Hugging Face 需审批门控（`extra_gated_eu_disallowed`）并遵循非 OSI 自定义 **openPangu Model License Agreement v2.0**（模型卡评测分数为厂商自报）。

### 商汤科技（日日新 SenseNova）

- [SenseNova 6.9 Flash（商汤日日新）](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902) - 🆕 🇨🇳 **2026-12-14**。商汤基于理解生成统一架构发布的专有 Flash 级模型，支持三维场景协同构建（如 Blender 建模）、可交互虚拟环境与 **Code2Video**（代码生成视频）；托管 API 定价每百万 Token **输入 ¥1、输出 ¥4、缓存命中输入 ¥0.1**，已适配摩尔线程 MTT S5000、寒武纪 MLU590 与沐曦 C500 等国产芯片（约 30% 训练时长来自推理闲置算力）；DeepSWE、AutomationBench 与 WorkbuddyBench 领先成绩为厂商自报（无开放权重）。
- [SenseNova Loop-9B（商汤日日新 Loop-9B）](https://sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435) - 🆕 🇨🇳 **2026-11-17（Apache-2.0 开放权重与代码）**。循环多模态 Transformer（~9B 参数 / ~9.66B safetensors；经 2× 层循环与流形约束超连接 mHC 等效 ~14.6B 推理深度），支持文本+图像输入、**512K 上下文**及约 4.9 GB 官方 AWQ 4-bit 量化权重（[Hugging Face](https://huggingface.co/sensenova/SenseNova-Loop-9B)、[GitHub](https://github.com/OpenSenseNova/SenseNova-Loop)）。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-Loop?style=flat-square)

### 小米（MiMo）

- [小米 MiMo-V2.6 系列（Pro / Flash / Pro-UltraSpeed）](https://mimo.xiaomi.com/mimo-v2-6/article) - 🆕 🇨🇳 **2026-09-22（MIT 开放权重）**。小米 MiMo 原生全模态开放权重系列，支持 1M 上下文与编程、桌面操控及 3D 任务：含 **[MiMo-V2.6-Pro-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)**（约 1.02T 参数）、**[MiMo-V2.6-Flash-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)**（约 310.8B 参数）与托管 `Pro-UltraSpeed`（最高 20× 输出速度），同步开源 RL 训练代码与环境（Pro 的 AA Intelligence Index v4.3 46.32 分为厂商/快照引用；MiMo-V2.5 API 已于 2026-10-21 下线）。

### General Reasoning

- [Relic-Y2K-20B-Chat](https://www.gr.inc/releases/relic) - 🆕 **2026-12-17（Apache-2.0 开放权重）**。General Reasoning 首款时点截断语言模型（约 20.36B BF16 参数、自定义 `Y2kSwaForCausalLM` 架构，[Hugging Face 无门控权重](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat)），严格使用 2000 年前（1999 年末截断）数据预训练，面向时序预测与无污染评测；托管 API 定价每百万 token 输入 `$0.10` / 输出 `$0.30`。

### Prime Intellect

- [Prime Intellect INTELLECT-5-mini](https://www.primeintellect.ai/pretraining) - 🆕 **2026-12-22（仅预训练结果披露；权重尚未发布）**。87B 总参数 / 3.6B 激活参数 MoE，在 1,024 张 H100 上历时 5.5 天完成 5.5T token 预训练，由自主运维智能体全程零人工介入管理并实现 91.6% 有效算力利用率（作者自报过滤版 UncheatableEval 损失 0.5540 BPB、代码 0.3485；权重与技术报告计划 2027 年发布）。
- [Prime Intellect INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4) - 🆕 **2026-12-18（MIT 开放权重；[博客](https://www.primeintellect.ai/blog/intellect-4)）**。纯文本 284B 总参数 / 13B 激活 MoE 推理模型（1M 上下文，MXFP8 与 BF16 权重，`low`/`high`/`max` 推理档位），基于 `deepseek-ai/DeepSeek-V4-Flash-Base` 后训练；不带 Jinja 对话模板（需通过 `PrimeIntellect-ai/renderers` 渲染；vLLM 支持在 `main` 分支，预计 `0.37.0` 发布），模型卡基准对比为 Prime Intellect 在不同运行框架下的厂商自报结果。

### Liquid AI

- [Liquid AI `LFM3-1.7B`](https://huggingface.co/LiquidAI/LFM3-1.7B) - 🆕 **2026 年 12 月（非门控开放权重，采用非 OSI `LFM Open License v1.0`；[`arXiv:2612.00514`](https://arxiv.org/abs/2612.00514)）**。紧凑型 1.7B 多语言端侧基础模型（Hugging Face 下载超 13.7 万次），配套 12 月 21 日发布的投机解码草稿模型（`LFM3-1.7B-DFlash2` / `LFM3-VL-2B-DFlash2`）。

### Subquadratic

- [SubQ Savant 1.5（`subq-savant-1.5`）](https://subq.ai/subq-savant-1-5) - 🆕 **2026-12-21（专有托管 API GA；无开放权重）**。超长上下文推理模型，单次请求支持 **4M tokens**，标准定价每百万 token 输入 **$0.10** / 缓存读取 **$0.01** / 输出 **$0.50**（无长上下文溢价；首发 7 天 5 折促销），支持 Subquadratic 控制台、[Vercel AI Gateway](https://vercel.com/changelog/subq-savant-1-5-now-available-on-ai-gateway)（`subquadratic/subq-savant-1.5`）、OpenRouter、OpenCode、Baseten 等渠道。

### Reflection AI

- [Reflection AI Beam 2.0 Base（Trusted Access Program）](https://reflection.ai/blog/beam2-base-access) - 🆕 **2026-12-21（开放 Trusted Access Program 申请；专有权重计划 2027 年初发布——尚未释放）**。839B 总参数 / 39B 激活参数稀疏 MoE，基于 30.7T token 预训练，采用四流范数锁定残差架构、MuonH 优化器与 GLAD-MTP 投机解码（[预训练报告](https://reflection.ai/blog/pretraining-beam2)；厂商称预训练算力效率为 Beam 1.0 Base 的 2 倍、推理提速 30–50%）；拥有内部对齐团队的受审企业可申请在安全审查完成后于 2027 年初获授原始基座权重许可。

### 蚂蚁集团（inclusionAI）

- [Agent-Venus（`Agent-Venus-35BA3B` 与 `Agent-Venus-125BA6B`）](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B) - 🆕 🇨🇳 **2026-12-22 至 12-23（开放权重；[arXiv:2612.39625](https://arxiv.org/abs/2612.39625)、[GitHub](https://github.com/inclusionAI/Agent-Venus) Apache-2.0）**。蚂蚁集团 Venus Team 开源的多模态 MoE 智能体微调模型家族，支持工具调用、技能遵循、终端编程、文件操作、浏览器与桌面操控：`Agent-Venus-35BA3B`（基于 `Qwen4-35B-A3B` 的 Apache-2.0 微调）与 [`Agent-Venus-125BA6B`](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)（基于 `Qwen3.8-Flash-Next` 的非 OSI `qwen-community-1.0` 微调；模型卡安全声明保持厂商归属）。
- [Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash) - 🆕 🇨🇳 **2026-12-25 至 12-26（12/25 MIT 非门控开放权重，[魔搭 ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash)、[欧盟训练数据摘要](https://huggingface.co/inclusionAI/AI-Transparency/blob/main/Ling-3.3-flash_TDS-Summary.pdf)；12/26 [官方新闻稿](https://www.antgroup.com/en/news-media/press-releases/1798263000000)正式发布并上线百灵开放平台 GA [API 定价](https://developer.ant-ling.com/en/docs/models/price/)：输入 ¥2.20 / 输出 ¥8.80 / 缓存命中 ¥0.22 每百万 token，人民币）**。蚂蚁集团原生多模态 MoE 模型（**总参数 560B / 激活 25B**；53 分片 564.5B safetensors 约 566.7 GB；`BailingMoeV3VLForConditionalGeneration`；文本/图像/视频输入，1M 上下文；配套投机解码草稿模型 [`Ling-3.3-flash-dspark`](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark)）；模型卡自报成绩（AA Intelligence Index v5.1.1 41 对比 30、Terminal-Bench-Science 0.1 39.0%、HLE Diamond 37.1、AutomationBench-AA 78.7）注明部分评测任务有改写（模型卡未写明最低 GPU 门槛）。

### TypeSafe AI

- [TypeSafe Jev 1.16（`jev-1.16.0` / LTSafe）](https://typesafe.ai/blog/jev-1-16) - 🆕 **2026-12-16 / 12-24（托管专有 API；文章署名日期 `Dec 16, 2026`，页面发布时间 `Dec 24, 2026 UTC`；无开放权重与基准成绩）**。TypeSafe AI 首个 **LTSafe**（长期支持）“System One”决策模型 API，厂商承诺 `jev-1.16.0` 具备 24 个月生命周期保障与 LTSafe 12 个月弃用提前期，并上线纯美区端点（`api.us.typesafe.ai`，厂商标注 10% Token 溢价；欧盟/亚太最早计划于 2027-01-16 上线）；页面元数据样板仍标注 Jev 为抢先体验（early access）。

### Fermion Research

- [Neutrino-2（`FermionResearch/Neutrino-2`）](https://huggingface.co/FermionResearch/Neutrino-2) - 🆕 **2026-12-23 至 12-26（非门控权重，采用非 OSI [`fermion-community-license-1.1`](https://huggingface.co/FermionResearch/Neutrino-2/blob/main/LICENSE.md)）**。由 `thinkingmachines/Inkling-2-Mini` 量化压缩至 4.80 GB 的 26.4B 参数循环架构推理模型（`neutrino-2-mac.weights` / `neutrino-2-server.weights`，经配套 Apache-2.0 CLI `fermionresearch/collider` 运行，非 safetensors/transformers 格式）；免费使用限于个人非商用、科研教育或营收与融资均低于 100 万美元且完成登记的机构（其余机构需商业许可），速度与“98.8% 准确率”均为厂商自报。

### 中国电信（TeleAI）

- [Xing4.1-Flash](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) - 🆕 🇨🇳 **2026-12-30（Apache-2.0 非门控开放权重）**。中国电信（TeleAI / 星辰 AGI）稀疏 MoE 智能体模型（厂商声明总参数 285B / 激活 17B；safetensors 总参约 286.1B），原生 **1M 上下文**，面向编程智能体与长程复杂智能体任务（配套仓库 [`XingChen-AGI/Xing4.1-Flash`](https://github.com/XingChen-AGI/Xing4.1-Flash)；模型卡评测表为厂商自报；独立于未被标注退役的 `Xing4.1-Preview`）。

---

## 🎨 多模态与生成式 AI

*生成与编辑图像、视频、音频、音乐的工具与模型。*

### 图像生成

- [Meta Muse Image 2](https://dev.meta.ai/docs/muse-image) - 🆕 **2026-12-15 至 12-16（专有托管 API GA；无开放权重）**。Meta 第二代图像生成与编辑模型（`muse-image-2.0`），登陆 Meta Model API（`https://api.meta.ai/v1`）、Muse Code 与 Muse 应用（[博客](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)）：经 OpenAI 兼容 `POST /v1/images/generations` 与 `POST /v1/images/edits`（不接入 Responses/Chat Completions）支持文本与最多 10 张参考图生成编辑，强化写实感、信息图准确度与角色一致性。
- [腾讯混元图像 3.5（Hy Image 3.5）](https://hy.tencent.com/research/hy-image35) - 🆕 🇨🇳 **2026-12-17（专有托管 API；无开放权重）**。腾讯混元面向 Agentic 创作的专业图像生成与编辑模型，上线[腾讯云 TokenHub](https://cloud.tencent.com/tokenhub/hy-image-v3.5)、MPS/VOD 及元宝/WorkBuddy/ima 等应用：支持文生图/图生图（最多 5 张参考图）、2K 输出、透明背景（Alpha）生成、系列组图、框选/涂鸦/箭头视觉指代与 10+ 语种多轮编辑；厂商公布 API 价 ¥0.20/张 2K 输出图。
- [Canva Cora](https://www.canva.com/newsroom/news/cora-ai-creative-partner/) - 🆕 **2026-12-08**。Canva 面向全球 Free、Pro 与 Business 用户推出的托管 AI 创意伙伴，可根据单一需求在编辑器中生成多格式可编辑项目（演示文稿、网站、白板、视频、邮件、社媒活动），提供 Standard、Premium 与 Ultra 三档智能层级。
- [Qwen-Image-3.5（`qwen-image-3.5`）](https://docs.qwencloud.com/models/qwen-image-3-5) - 🆕 🇨🇳 **2026-12-30（QwenCloud GA 托管 API；[更新日志](https://docs.qwencloud.com/changelog/models)；无开放权重）**。统一图像生成与编辑模型，支持最多 10 张参考图、RGBA 透明通道输出、多语言文字渲染、提示词改写（不支持负向提示词）及 60 RPM / 10 路异步并发；按输入/输出图像分别计价：新加坡国际站输入 **$0.008/张**、输出 **$0.012（1K）/ $0.024（2K）/张**（全球区与北京弹性区输入 **$0.007067/张**、输出 **$0.011307（1K）/ $0.022613（2K）/张**）。
- [Qwen-Image-3.0-Pro](https://docs.qwencloud.com/changelog/models) - 🆕 🇨🇳 **2026-12-08（新加坡/全球部署）**。阿里云托管图像生成模型，支持最高 4.5K 输入 token、密集图文排版（报纸、菜单、分镜）与 10 px 细节文字渲染；未公布开放权重。
- [Nano Banana 3 (gemini-nano-banana-3)](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3) - 🆕 **2026-12-08（GA）**。Google 新一代图像生成与编辑旗舰模型（支持 `1K`/`2K`/`4K`/`8K`、直出 2K/4K/8K 超分、原生 Alpha 透明通道、3–6 层分解、蒙版编辑、分层 SVG，以及可提示密集视觉感知：像素对齐密集实例分割、可控单目度量深度估计与相机空间 3D 表面法线，内置 SynthID + C2PA；131K 输入 / 65K 输出）。付费 Gemini Developer API 与 Gemini 企业版标准价每百万 token **$1.50** 输入、**$7.50** 文本/思考输出、**$30** 图像输出（折合 **$0.0336**/1K、**$0.0504**/2K、**$0.113**/4K、**$0.3402**/8K，见[定价页](https://ai.google.dev/gemini-api/docs/pricing)）；消费端同步逐步推送（[博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)）。
- [SenseNova U1.6 8B](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT) - 🆕 🇨🇳 **2026-11-24（[商汤官方发布](https://sensetime.com/cn/news/sensenova-u1-6-open-source-20261124-1152)）**。商汤开源的 Apache-2.0 8B 统一 MoT 图像生成与编辑模型，新增面向密集信息图与文字排版的原生自纠错机制（生成 → 核验 → 修正）；提供 GGUF 与 ComfyUI 构建，代码见 [OpenSenseNova/SenseNova-U1](https://github.com/OpenSenseNova/SenseNova-U1)（基准增幅为厂商自报）。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-U1?style=flat-square)
- [Unlimited SVG](https://github.com/baidu/Unlimited-SVG) - 🆕 🇨🇳 **2026-12-01**。百度开源 MIT 多模态模型（基于 DeepSeek-OCR，约 0.5B 激活参数），可将任意图像重绘为结构化、可编辑的 SVG；[Hugging Face 权重](https://huggingface.co/baidu/Unlimited-SVG)。 ![GitHub stars](https://img.shields.io/github/stars/baidu/Unlimited-SVG?style=flat-square)
- [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) - 🆕 🇨🇳 **2026-12-09（仅技术报告与样例）**。阿里通义团队探索以单一类 SVG 代码表示统一生成视觉、动效、文本及基于 **CodeAudio** 的 JS 解码语音/音效/音乐的研究项目（[博客](https://qwen.ai/blog?id=qwen-svg)、[论文](https://arxiv.org/abs/2612.15631)，CC BY 4.0 仅适用于论文）；**未发布模型权重、推理代码、API 与 LICENSE 文件**（生产级可编辑 SVG 生成请选用可运行的 Unlimited SVG）。 ![GitHub stars](https://img.shields.io/github/stars/QwenLM/Qwen-SVG?style=flat-square)
- [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1) - 🆕 **2026-12-03**。Black Forest Labs 推出的高速图像生成与编辑模型，主打约 3 秒出图与大规模 API 生产级编辑（1 MP 图像 `fast` $0.015 / `quality` $0.030）。
- [Ideogram 4.6](https://ideogram.ai/models/4.6/) - 🆕 **2026-12-09（开放权重发布）**。托管版 Ideogram 4.6 图像编辑与生成模型及 API（最高 4K 局部精准编辑），同期推出 9.3B 开放权重版本 **[Ideogram 4.6 Dev](https://ideogram.ai/models/4.6-dev/)**（[Hugging Face](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev) 提供 bf16 38 GB / fp8 21 GB / nf4 14 GB；权重遵循 [Ideogram 4.6 非商用模型协议](https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/)，年营收低于 100 万美元允许商用，非 OSI 开源；代码采用 Apache-2.0 见 [ideogram-oss/ideogram4.6](https://github.com/ideogram-oss/ideogram4.6)；托管版 Precise Edit 模式未包含在开放权重内）。
- [MiniMax H3-Image](https://www.minimax.io/blog/minimax-h3-image) - 🆕 🇨🇳 **2026-11-10**（HF 权重 11 月 3 日）。基于 H3 的开放权重 4K（`4096×4096`）图像生成与编辑模型，支持最多 16 张参考图，采用 MiniMax H3-Image Community License；[Hugging Face 权重](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)。
- [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) - 🆕 🇨🇳 **2026-11-09**。字节跳动 Seed 团队新一代图像创作与多轮编辑模型，重点提升画面真实感与长链迭代编辑一致性。
- [Nano Banana 2 Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image) - Google 高效图像生成/编辑变体，Gemini API ID 为 `gemini-3.1-flash-lite-image`。
- [Grok Imagine Image 2.0](https://x.ai/news/grok-imagine-image-2) - 🆕 **2026-08-07**。SpaceXAI 的图像生成/编辑模型 —— 魔棒编辑、分割、背景移除、多参考图编辑（最多 5 张）与智能调整尺寸；发布时在 **Arena 文生图与图像编辑双榜均列全球第 2**。可在 grok.com/imagine、iOS/Android 及 API（`grok-imagine-image-2.0`）使用。
- [Meta Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07**。Meta MSL 最先进的图像生成模型 —— Agent 式设计，在出图前执行网页搜索、代码执行与自我修正。已在 Instagram Stories（美国）与限定国家的 WhatsApp 上线（Facebook 即将上线）；也可在 Meta AI 应用与 meta.ai 使用。
- [Midjourney V8.1 / V8.2 Edit (alpha)](https://updates.midjourney.com/alpha-changelog-9-2-26/) - **2026年9月3日更新**。V8.2 Edit 已在 alpha 站点提供，支持指令编辑及最多四张参考图；主生成模型仍为 V8.1。
- [FLUX.2 Pro / Flex / Dev / Klein](https://bfl.ai/blog/flux-2) - 🆕 **2025-11-25**。Black Forest Labs 的下一代家族；SOTA 画质、多参考一致性（最多 10 张图），文本渲染显著提升；开源权重 32B Dev 变体。
- [Recraft V4 / V4.1](https://www.recraft.ai/blog/introducing-recraft-v4-design-taste-meets-image-generation) - 🆕 **2026-02-17**（V4.1 **2026-05-14**）。从零重构；提示准确度大幅改进；支持可编辑 SVG 矢量输出。V4.1 增强写实感、3D/渐变效果，并新增 Vector/Utility 变体。
- [Stable Diffusion 3.5](https://huggingface.co/stabilityai/stable-diffusion-3.5-large) - 采用 Stability AI Community License 的开放权重图像生成模型，适用时须遵循单独商业条款；并非 Apache-2.0。
- [Ideogram 4.0](https://ideogram.ai/models/4.0/) - 支持多语言排版与布局控制的图像生成、编辑模型；公开量化权重采用 [Ideogram 非商业模型协议](https://ideogram.ai/licensing/)，商用需另行许可。
- [P-Image-Ideogram](https://ideogram.ai/tools/p-image-ideogram/) - Pruna 与 Ideogram 合作的图像模型系列，提供不同画质、延迟与成本选项。
- [Ideogram 3.0](https://ideogram.ai/) - 文字渲染与设计向特别强。
- [ChatGPT Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) - 🆕 **2026-04-21**。SOTA 图像生成：文字渲染、多语言支持、高级视觉推理与多轮迭代编辑全面增强。
- [GPT-Image-2.6 Sunburst / Flare](https://developers.openai.com/api/docs/guides/image-generation#gpt-image-26) - 🆕 **2026 年 11 月 4 日**。图像生成与编辑模型（gpt-image-2.6-sunburst、gpt-image-2.6-flare），新增可调复杂度、SVG 输出、动图 GIF 输出，以及 2.5/2.6 模型的标记引导编辑。
- [GPT Image 2.5 Sunburst / Flare](https://developers.openai.com/api/docs/changelog) - 🆕 **2026-09-08**。通过 Image API 和 Responses 图像工具生成和编辑；Sunburst 偏编辑精度，Flare 偏日常速度。 [更新日志](https://developers.openai.com/api/docs/changelog)。
- [gpt-image-2](https://developers.openai.com/api/docs/models/gpt-image-2) - **2026-04-21**。OpenAI 早期图像生成/编辑 API 模型，支持灵活尺寸与透明背景预览（`background=transparent`）。⚠️ **2026-11-10 弃用**：`gpt-image-2` 与 `gpt-image-2-2026-04-21` 将于 **2027-02-10** 下线，请迁移至 `gpt-image-2.6-sunburst` 或 `gpt-image-2.6-flare`（[弃用列表](https://developers.openai.com/api/docs/deprecations)）。
- [MAI-Image-2.6](https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai/) - 🆕 **2026-08-10**（编辑榜 **08-18**）。微软自研图像模型 —— 发布时 Arena 文生图第 2，8 月 18 日图像编辑第 3。详见 Foundation → Microsoft (MAI)。
- [DALL·E 3](https://developers.openai.com/api/docs/deprecations) - 📦 历史文生图模型；`dall-e-3` API 已于 **2026年5月12日**退役，官方推荐迁移到 GPT Image 系列。
- [Gemini 3 Pro Image (Nano Banana Pro)](https://deepmind.google/models/gemini-image/pro/) - Gemini 内原生图像生成。
- [Nano Banana 2.1](https://ai.google.dev/gemini-api/docs/changelog) - 🆕 **2026年10月6日**。Nano Banana 2 的正式版更新（`gemini-nano-banana-2.1`），用于图像生成和对话式编辑；`gemini-3.1-flash-image` 已弃用，尚未公布停用日期。
- [Nano Banana 2 (Gemini 3.1 Flash Image)](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) - 🆕 **2026-02-26**。以 Flash 速度提供 Nano Banana Pro 级画质与世界知识；最多 5 个角色一致性，512px–4K 输出，支持图内文字渲染/翻译。
- [Kling Image 3.0 / 3.0 Omni](https://ir.kuaishou.com/news-releases/news-release-details/kling-ai-launches-30-model-ushering-era-where-everyone-can-be/) - 🇨🇳 🆕 **2026-02-05**。快手原生 2K/4K 图像生成，与 Video 3.0 一同随 Kling 3.0 套件发布。
- [Kling Image 4.0（可灵 Image 4.0）](https://kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise) - 🆕 🇨🇳 **2026-11-17 至 11-18（专有托管模型；无开放权重）**。快手原生理解生成统一自回归图像模型，支持**原生 8K** 生成、单图最高 2,000 字符文字渲染、单提示词 10 图一致性组图及 110+ 预设色彩风格，已上线可灵创意工作台与 API。
- [Flux](https://github.com/black-forest-labs/flux) - 💤 **Stale**（2025-07 起无更新）。Black Forest Labs 开源模型。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fblack-forest-labs%2Fflux&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Seedream 5.0 Pro](https://seed.bytedance.com/en/blog/beyond-generation-it-understands-design-introducing-seedream-5-0-pro) - **2026年7月8日**。字节跳动图像创作模型，面向布局、文字渲染与多模态设计；图像系列名为 Seedream，视频系列为 Seedance。
- [Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1) - 🆕 **2026-09-20**。开源文生图与图像编辑模型；README 将 Turbo 权重和 Pro/Turbo API 标为 2026-10-09，技术报告 [arXiv:2612.18943](https://arxiv.org/abs/2612.18943) 于 **2026-12-11** 发布（12 月 14 日补充引用）。GitHub 仓库对象不是 Apache-2.0。
- [Qwen-Image-3.0](https://qwenlm.github.io/) - 🆕 🇨🇳 **2026-07-20**。阿里巴巴第三代图像生成模型，于世界人工智能大会上发布。真实感、文字渲染、多主主一致性均显著提升。可通过阿里云百炼与 Qwen Cloud 使用。
- [FLUX 3](https://bfl.ai/blog/flux-3) - 🆕 **2026-07-23（Early Access）**。Black Forest Labs 从纯图像家族转向统一的多模态基础模型 —— 在同一个架构里联合学习图像、视频和音频。可一次生成**长达 20 秒、自带同步音频**的视频（文生视频、图生视频、视频转视频、关键帧转视频、多语言对白、Agent 式多镜头串联）。BFL 自家早期评测中，FLUX 3 相对 Runway Gen-4.5 的胜率 77%、Luma Ray 3.2 为 93%、Kling v3 Pro 为 60%、Seedance 2.0 / Gemini Omni Flash 为 52% —— 厂商数据且官方明确标注为初步结果。其世界理解还延伸到面向机器人的**动作预测**。FLUX 3.1 Image 已于 2026 年 12 月 3 日正式上线（1 MP 图像 `fast` $0.015 / `quality` $0.030）。
- [Reve](https://reve.com/) - 🆕 「布局优先」的图像模型 —— 先规划出结构化、可编辑的版面再渲染像素，因此单个元素可以移动、缩放、改色并局部重渲染，而不必整张重来。原生 4K，支持草图 / 标注输入与直接对象编辑。
- [字节跳动 Seed3D 3.0](https://seed.bytedance.com/en/seed3d_3_0) - 🆕 🇨🇳 **2026-12-14（3D 资产生成）**。字节跳动 Seed 团队推出的新一代专有 3D 生成基础模型，支持最高 **4K 几何分辨率**、**8K PBR 材质纹理**、多视角参考生成与部件级拆解精修，面向游戏、XR 与物理仿真；已在即梦上线，火山引擎 API 规划后续提供，无开放权重。
- [腾讯混元 Hy3D 3.6 flash](https://cloud.tencent.com/act/pro/hy3d-3.6) - 🆕 🇨🇳 **2026-12-15（托管 API GA）**。登陆腾讯云 TokenHub 与腾讯游戏 LAP 的专有快速 3D 生成模型（[腾讯云官方公告](https://news.qq.com/rain/a/20261215A0B5QQ00)；11/30 发布的 Hy3D 3.6 快速版本，无开放权重）；厂商自报图生几何最快 20 秒、纹理 60 秒（耗时不足基座 1/3）且调用成本降低 60%，支持 Agent 多次调用构建 3D 场景。

### 视频生成

- [Meta Muse Video 2](https://dev.meta.ai/docs/muse-video) - 🆕 **2026-12-15 至 12-16（专有托管 API GA；无开放权重）**。Meta 第二代音画同步视频模型（`muse-video-2.0`），上线 Meta Model API、Muse Code 与 Muse 应用（[博客](https://research.meta.ai/blog/muse-video2-and-image2)）：支持文本/参考图/视频/音频输入生成 4–30 秒 720p 有声视频（6 种画幅 `21:9`–`9:16`），支持片段续写、角色/产品一致性与编辑，需经异步 JSON `POST /v1/videos` 调用（拒绝 OpenAI SDK multipart `videos.create`，成片保留 30 天）。
- [Claude Motion](https://claude.com/changelog/claude-motion-is-now-generally-available) - 🆕 **2026-12-17（GA，专有；仅限 Team 与 Enterprise 套餐）**。Anthropic 在 Claude 中内置的动态图形与视觉动画创作能力，已结束 Beta 面向 Team 与 Enterprise 工作区正式可用。
- [字节跳动 Seedance 2.6](https://seed.bytedance.com/en/seedance2_6) - 🆕 🇨🇳 **2026-12-16（火山引擎 FORCE 发布；托管 API 即将上线，无开放权重）**。继 Seedance 2.5 推出的专有旗舰版与 Flash 版视频生成系列，强化高动态动作、影视光影、指令遵循与多模态编辑续写；截至 2026-12-17 火山方舟模型列表仍仅列 Seedance 2.5 ID（Seedance 2.6 模型 ID 与公开费率尚未上线；Seedance 3.0 预告明年初发布）。
- [PixVerse V7](https://pixverse.ai/zh/blog/pixverse-unveils-v7) - 🆕 🇨🇳 **2026-12-15（专有托管模型；无开放权重）**。爱诗科技基于 PixVerse OmniCore 主干的视频生成模型（覆盖 Web、移动端、API 与 ChatGPT 插件），测试版支持单次最长 60 秒带原生音频连续视频、最多 40 镜头与 2K 输出、0.1 秒级时间轴控制及最多 50 张图 / 5 段视频 / 5 段音频参考；厂商引用截至 2026-12-15 的 Artificial Analysis 文生视频第 1、图生视频并列第 1 榜单快照。
- [HyperFrames](https://github.com/heygen-com/hyperframes) - ⚡ HeyGen 官方 Apache-2.0 开源 TypeScript AI 视频编辑器与免费 Studio 应用（`hyperframes.studio`，2026-03-10 创建），内置 CLI、MCP 与 Agent Skills，支持配合 Claude Code 与 Codex 剪辑或生成视频。 ![GitHub stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=flat-square)
- [MAGI-2](https://sand.ai/blog/magi-2/) - 🆕 🇨🇳 **2026-11-24（API）；2026-12-29（非门控 482B/27B 激活权重与推理代码公开）**。Sand.ai 单流音视频 MoE 扩散 Transformer，一次前向同步生成视频与 44.1 kHz 立体声音频（专有 API 支持 1080p 25 fps 及最多 20 份参考，实时 **$0.08/秒** / Batch **$0.05/秒**，见[定价](https://platform.sand.ai/docs/model-pricing/)）。**2026-12-29**：非门控 482B 总参 / 约 27B 激活权重（[`sand-ai/MAGI-2`](https://huggingface.co/sand-ai/MAGI-2)，41 份 BF16 分片约 965 GB，支持 540p/720p 文生/图生/参考生视频）与推理仓（[`SandAI-org/MAGI-2`](https://github.com/SandAI-org/MAGI-2)）依据非 OSI **[`MAGI Model Community License Agreement v1.0`](https://huggingface.co/sand-ai/MAGI-2/raw/main/LICENSE)** 发布，附带商用、分发与模型训练限制（区别于 Apache-2.0 的 114B Preview；Arena Elo 仍为厂商自报）。
- [ERNIE-Wizshot-R1（文心一镜）](https://cloud.baidu.com/doc/qianfan/s/wmh4sv6ya) - 🆕 🇨🇳 **2026-12-01**。百度千帆专有参考生视频 API（`ernie-wizshot-r1`），可生成带原生对话、环境音与音效的 720P 音视频；不含视频输入时按输出时长 **¥0.157/秒**计费，包含视频输入时按输入与输出时长之和 **¥0.24/秒**计费（无开放权重）。
- [SenseNova-Realita V1.0](https://github.com/OpenSenseNova/SenseNova-Realita) - 🆕 🇨🇳 **2026-12-10 至 12-11**。商汤基于 MiniMax-H3 Ref2VA 的实时流式音视频数字人生成系统（最长连续生成 24 小时，每 17 帧 / 约 0.71 秒可切换动作提示，8×RTX 5090 达 768p 24 fps 并提供单卡 5090 FP8 预设）；推理代码 Apache-2.0，[Hugging Face 权重](https://huggingface.co/sensenova/SenseNova-Realita-V1.0)遵循单独检查点条款，并于 12 月 11 日同步推出面向企业的[实时视频交互 API](https://sensetime.com/cn/news/sensenova-realita-open-source-api-20261211-1238)（Basic/Agent × Lite 544×960 与 Pro 768×1344 企业试用档位）。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-Realita?style=flat-square)
- [Vidu S3（生数科技）](https://github.com/shengshu-ai/Vidu-S3) - 🆕 🇨🇳 **2026-12-06 至 12-07（Avatar 与 Editing 开放权重；[arXiv:2612.05429](https://arxiv.org/abs/2612.05429)）**。实时 1080p 流式数字人与视频编辑模型（Pro/Mini 骨干与精修器见 [Hugging Face](https://huggingface.co/GensPI/Vidu-S3)；S3-Game 仅见技术报告），采用非 OSI **Vidu S3 Community Model License Agreement**（未经另行书面授权排除欧盟、英国、美国与韩国，且年营收超 100 万美元需单独商业许可）。 ![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Vidu-S3?style=flat-square)
- [Claude 3D Builds（Beta）](https://claude.com/resources/articles/claude-3d-builds) - 🆕 **2026-12-21（专有 Beta Artifact）**。Claude 推出的交互式 3D 设计产物（覆盖 Web、桌面与移动端的 Pro、Max 与 Ultra 档位），依托 Opus 5.6 与 Sonnet 5.6 空间推理能力，支持建模、应力仿真、迭代修改并导出 `STL`、`3MF` 与 `STEP` 格式用于 3D 打印或制造。
- [Google GNM](https://google.github.io/GNM/) - 🆕 **Apache-2.0（[GitHub](https://github.com/google/GNM)、[arXiv:2607.23687](https://arxiv.org/abs/2607.23687)）**。开源参数化 3D 人体头部模型（`GNM Head`）与单目视频感知栈（`GNM Head Prediction`），基于知情同意与合成数据训练，适用于科研与商业数字人管线。 ![GitHub stars](https://img.shields.io/github/stars/google/GNM?style=flat-square)
- [Cinetic](https://github.com/Leonxlnx/cinetic) - 🆕 **MIT（v3）**。开源动态设计 Agent Skill 及 Codex / Claude Code 插件，使编程智能体能够用代码编写脚本、制作动画、卡点剪辑并渲染可编辑的发布宣传片与产品演示视频。 ![GitHub stars](https://img.shields.io/github/stars/Leonxlnx/cinetic?style=flat-square)
- [FLUX 3.1 Video](https://bfl.ai/blog/flux-3-1-video) - 🆕 **2026-12-09**。Black Forest Labs 多参考有声视频生成模型（API 提供 `fast` 与 `quality` 档位），可在单次请求中组合多张图像、视频片段与音频完成文生视频、图生视频、视频编辑与角色/商品一致性保持；BFL 引用 12 月 9 日 Design Arena 参考生视频榜首快照，并报告双参考图生成 5 秒 720p 视频耗时 28.1 秒。
- [火山引擎知识视频 Agent](https://docs.volcengine.com/docs/ark/knowledge-video-api-guide?lang=zh) - 🆕 🇨🇳 **2026 年 12 月（托管 API）**。字节跳动火山方舟 Managed Agents 场景 API（`knowledge-video` 会话与 SSE 流），由服务端编排 DeepSeek、Seedream 与 Seedance，将用户文档或已授权飞书文档自动编剧并制作为带画面、配音和字幕的讲解视频；专有托管服务，无开源权重。
- [HappyWan](https://docs.qwencloud.com/models/happywan) - 🆕 🇨🇳 **2026-12-07 至 12-08**。阿里托管一体化参考视频生成模型（标准版 `happywan` 与极速版 `happywan-prime`），支持文生视频、图生视频、参考生视频与续写，480P/720P/1080P 单次最长 **45 秒**、最多 **70 个全模态参考**；无开放权重，独立于 `happyhorse-*` 与 `wan*`（[更新日志](https://docs.qwencloud.com/changelog/models)）。
- [Runway Aleph 2.0](https://docs.dev.runwayml.com/guides/models/) - Runway 视频编辑模型，ID 为 `aleph2`，支持视频/文本/图像输入及专业输出格式。
- [Meta Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07（预览）**。Meta Superintelligence Labs 的视频生成模型，与 Muse Image 同架构；Arena 文生视频榜第 3。随 Muse Image 发布一同预览，预计在 Meta 各应用中更广泛铺开。
- [Runway Agent](https://runwayml.com/news/introducing-runway-agent) - 🆕 **2026-05-13**。对话式 Agent，接过写好的脚本为你递交一段**多镜头完成品视频**：分镜脚本→生成→剪接→配音全流程贯通，并带时间线编辑器做最终调整。首个可用的「提示词到粗剪」产业级 Agent。
- [Google Flow Creative Agent](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/) - 🆕 🧪 **2026-12-15（抢先体验）**。Google Labs 在 `flow.google`（桌面网页端，面向符合条件的 Google AI Ultra 订阅用户）推出的新版创意智能体，可在单一对话线程内规划分镜、生成、配乐并编辑最长 60 秒的多镜头音视频。
- [Veo 3.1](https://ai.google.dev/gemini-api/docs/veo) - 支持带音频视频生成、帧控制和延长；Gemini API 预览支持4/6/8秒片段，1080p/4K限8秒。
- [Runway Gen-4.5](https://runwayml.com/research/introducing-runway-gen-4.5) - 🆕 **2025-12**。Runway 旗舰视频模型，发布时位居 Artificial Analysis 文生视频榜第 1。平台还接入第三方模型，含 Kling 3.0 与 Sora 2 Pro（2026-02-20 加入）。
- [可灵 Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) - 🆕 🇨🇳 **2026-12-14（预览/抢先体验）**。快手新一代专有视频模型，向会员及精选企业/开发者 API 开放并支持 **MCP 与 CLI**（承接 2026 年 11 月 Kling 4.0 的 30 秒 / 4K HDR 发布）：单次生成最长 **45 秒**、支持最长 16,000 Token 提示词，新增 **Draft Mode**（480p 草稿 → 1080p 成片）与企业 API **Precision Mode**（官方预览博文未公布按秒单价）。
- [Kling VIDEO 3.0](https://app.klingai.com/) - 🇨🇳 🆕 **2026-02-04~07**。快手新一代；真人动作、嘴型同步、带音画同步的叙事化制作。
- [Sora 2 (via Runway)](https://runwayml.com/changelog) - OpenAI 的 Sora 应用于 2026-04-26 关停（API 保留至 2026-09-24），但 Sora 2 Pro 已自 **2026-02-20** 起集成进 Runway。
- [Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) - 🇨🇳 🆕 **2026-07-31（正式发布）**。字节下一代视频模型（6 月 23 日在火山引擎 2026 大会宣布）：原生一次生成 30 秒并支持多轮延展，灵活参考（单次最多 **30 张图 + 10 段视频 + 10 段音频**），长叙事中角色/商品一致性增强。在国内的即梦 AI 与豆包 Pro 陆续上线；API 经 BytePlus ModelArk 预发布 —— 暂无官方全球价目表。
- [Seedance 2.0](https://seed.bytedance.com/) - 🇨🇳 **2026-02**。字节多模态电影级视频生成，2K 分辨率（2026-06-23 升级支持 4K 输出），比 1.5 快约 30%。
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) - 🆕 🇨🇳 **2026-07**。开源权重全模态视频+音频生成（2K / 15 秒，原生立体声）。现为 MiniMax 视频旗舰 —— 详见 Foundation → MiniMax。
- [MiniMax-H3-Fun-Controlnet-Union](https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union) - 🆕 🇨🇳 **2026-08-24**。阿里 PAI 为 H3 发布的统一 ControlNet：单权重覆盖 Canny / Depth / HED / MLSD / Pose，并支持视频补全（`minimax-h3-community-license-agreement`）。
- [Hailuo 2.3](https://www.minimax.io/news/minimax-hailuo-23) - 🇨🇳 **2025-10-28**。前代 MiniMax 视频模型：SOTA 物理效果、角色微表情、强风格化（动漫/水墨/游戏 CG）；Hailuo 2.3 Fast 变体按 Hailuo 02 价格提供。旗舰已由 MiniMax H3 接替。
- [Pika 2.5](https://pika.art/) - 创意短视频，场景与特效控制。
- [LTX Studio](https://ltx.studio/) - AI 电影化视频创作平台。
- [HappyHorse 1.1](https://technode.com/2026/06/23/alibaba-unveils-happyhorse-1-1-video-generation-model-launches-global-ai-filmmaking-competition/) - 🇨🇳 🆕 **2026-06-23**。阿里视频模型（2026-04-10 以 "HappyHorse-1.0" 之名揭晓，此前匿名登顶多个基准，后升至全球第 2）。1.1 升级运动动态、主体一致性、提示遵循与音频生成。可通过 HappyHorse 官网、阿里云百炼与 Qwen Cloud 使用。
- [Sora 2 API (deprecated)](https://developers.openai.com/api/docs/deprecations) - 📦 **2026-09-24** 的关闭日期已经过去。OpenAI 把 Videos API 和 `sora-2` / `sora-2-pro` 快照列在已过去的弃用项里，没有替代型号。仅保留作迁移记录。
- [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni) - 🆕 **2026-12-03**。Google 当前默认的音视频生成模型（`gemini-omni-1.2-flash`），支持最长 15 秒音画同步片段、6 张参考图与对话式多轮编辑；`gemini-omni-1.1-flash` 已在 Google AI Studio 模型选择中弃用，并自 **2026-12-10** 起按 Omni 1.2 Flash 费率自动路由至 `gemini-omni-1.2-flash`（[更新日志](https://aistudio.google.com/docs/changelog.md)）。
- [Wan 3.0](https://www.alibabacloud.com/en/blog/wan-3-0-next-gen-video-generation-model-public-beta-launched) - 🆕 🇨🇳 **2026-08-06（公开测试）**。阿里通义实验室下一代视频生成模型——单次生成最长 30 秒视频。独特支持 PDF / Word / PPT 等文档以及网页作为输入，同时支持文本、图像、音频。提示智能推荐视频时长。可通过阿里云模型平台 / Qwen Cloud 体验；API 和开源权重尚未确认。
- [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) - 🆕 **2026 年 8 月 12 日**。Lightricks 开源权重视频音频世界模型，支持原生多镜头生成（单次过题就能保持角色、场景、声音和风格一致性）、扩散质量渲染、全新视频解码器（更锐利的人\u脸和纹理，更少作影）、定制 Gemma 4 12B 文本编码器及提示增强器。支持文本转视频、图像转视频、视频转视频、音频转视频等多种模式。可本地自托管，无按次计费。
- [Decart Lucy 2.5](https://decart.ai/) - 🆕 **2026 年 7 月**。支撑 Decart「Live AI」路线的实时视频 / 世界转换模型 —— 可持续生成无限时长视频并带物理感知特效，官方称效率比常驻算力方案高约 100 倍。面向直播、交互式世界模型以及机器人 / 自动驾驶仿真。

### 音频与音乐

- [Mistral Voxtral 3.1 音频模型家族](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family) - 🆕 **2026-12-21（公开预览；专有托管 API 与 AI Studio，无开放权重）**。四款托管音频模型：`voxtral-mini-transcribe-3-1`（$0.0035/分钟，54 语言，说话人分离，API 最高 2 GB 音频）、`voxtral-mini-transcribe-realtime-3-1`（$0.008/分钟，500 ms 内延迟，46 语言）、`voxtral-small-transcribe-3-1`（$0.004/分钟，54 语言）及 `voxtral-mini-tts-3-1`（$13/百万字符，39 语言，43 预设音色，30 秒即时/专业声音克隆与表现力控制）。
- [Magenta RealTime 3](https://magenta.withgoogle.com/magenta-realtime-3) - 🆕 **2026-12-08**。Google 推出的 2.3B 开放权重本地全双工实时音乐伴奏模型（40 ms 帧长、320 ms 前瞻）；[引擎代码](https://github.com/magenta/magenta-realtime)（`v3.0.0`）采用 Apache-2.0，[模型权重](https://huggingface.co/google/magenta-realtime-3)采用 CC BY 4.0（非 OSI 开源）。 ![GitHub stars](https://img.shields.io/github/stars/magenta/magenta-realtime?style=flat-square)
- [Qwen-Audio-3.1-Understanding](https://docs.qwencloud.com/models/qwen-audio-3-1-understanding) - 🆕 🇨🇳 **2026-12-08（新加坡与北京上线）**。阿里托管音频语言模型，融合语音识别、多说话人归属转写与通用音频理解（语音、环境音、音乐），最高 64K 输入，支持多语言及中文方言；与开源 `Qwen3-ASR`/`Qwen3-TTS` 区分；同系 `Qwen-Audio-3.1-TTS-Flash` 于 **2026-12-09** 新增欧盟（德国法兰克福）部署范围（[更新日志](https://docs.qwencloud.com/changelog/models)）。
- [Gemini Transcribe 1（`gemini-transcribe-1`）](https://aistudio.google.com/docs/models/gemini-transcribe-1) - 🆕 **2026-12-10（GA）**。Google 托管批处理语音转写模型，登陆 Interactions 与 `generateContent` API（`gemini-3.5-transcribe` 直接升级版，付费降价 37%；[博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)）：最长 8 小时音频与词级时间戳、最多 93 种语言、8 说话人分离（最长 15 分钟）、1,000 词自定义词表与 Smart 转写；付费档音频输入 $1.25/1M、文本输出 $7.50/1M（约 $0.0032/分钟），免费档音频会用于改进 Google 产品。
- [Gemini Transcribe Live 1（`gemini-transcribe-live-1`）](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) - 🆕 **2026-12-10（GA）**。Google Gemini Live API 托管流式语音识别模型（`gemini-3.5-transcribe-live` 直接升级版）：支持 88 种语言、8 kHz 与 16 kHz 16-bit PCM 电话音频、1,000 词自定义词表、多轮 Smart 语音编辑与最长 10 分钟流式会话；付费档音频输入 $2.50/1M、文本输出 $15.00/1M（约 $0.0064/分钟），免费档数据会用于改进 Google 产品。
- [QVAC TranscribePsy2](https://qvac.tether.io/blog/on-device-speech-recognition-transcribepsy2) - 🆕 **2026-12-10（开放权重）**。Tether AI Research 端侧离线 ASR 系列，提供 GGUF、NeMo 与 TensorRT 构建：[TranscribePsy2-0.6B](https://huggingface.co/qvac/TranscribePsy2-0.6B)（627M，25 种欧洲语言，基于 Parakeet-TDT-0.6B-v3 微调）与 [TranscribePsy2-250M-EU-sub](https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub)（254M，8 种欧洲语言）；较 Parakeet 的 WER 提升为厂商自报；**许可提示**：Hugging Face 元数据标为 `Apache-2.0`，但 QVAC 博客写明“under the Apache 2.0 license for research and educational purposes”，且官方建议不得在无人工监督下用于医疗、法律或安全关键系统。
- [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) - 🆕 **2026-12-04**。Apache-2.0 2B 开放权重语音识别模型（含 Nano 与 vLLM 变体），支持 14 种语言、词级时间戳与语种检测。
- [Seed Audio 1.5](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production) - 🆕 🇨🇳 **2026-11-30**。字节跳动 Seed 团队推出的专业音频创作模型，面向影视、广告、有声书与播客制作流程。
- [Seed TTS 3.0（`doubao-seed-tts-3.0`）](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-http-streaming?lang=zh) - 🆕 🇨🇳 **2026 年 12 月（托管 API）**。字节跳动火山引擎豆包新一代语音合成模型，支持 HTTP 单向流式与 [WebSocket 双向流式](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=en)、3.0 系列专属音色（不兼容 2.0/1.0 音色）及行内音频情感标签；专有托管服务，无开放权重。
- [Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) - 🆕 **2026-11-11**。Apache-2.0 轻量级语音合成模型，支持 43 种语言，总参数约 800M、单 token 激活约 100M。
- [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) - 🆕 **2026年9月3日**。微软语音转文本模型，支持说话人标签、词级时间戳及可配置的逐字/清理转写。
- [Muse Voice Transcribe](https://research.meta.ai/blog/introducing-muse-voice-transcribe) - 🆕 **2026年9月1日**。Meta 实时音频感知模型，提供流式语音识别、说话人区分与语音终点检测。
- [Google Lyria 4（`lyria-4`）](https://aistudio.google.com/docs/models/lyria-4) - 🆕 **2026-12-15（GA）**。Google DeepMind 在 Gemini API `v1beta` 与 Google Flow Music 上线的专有音乐生成与协同制作模型（[博文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)）：生成 48 kHz 立体声完整歌曲（约 45 秒–5 分钟，默认 192 kbps MP3 / 可选 48 kHz WAV），支持带标注曲式与歌词、纯器乐音频参考（3 秒–5 分钟）、多轮歌曲与单轨分茎编辑及自动 SynthID + C2PA 溯源；**仅限付费层（无免费额度），每首/每次请求 $0.10**（含每轮编辑，[定价](https://aistudio.google.com/docs/pricing#lyria-4)）。
- [Lyria 3.5](https://ai.google.dev/gemini-api/docs/models/lyria-3.5) - Google 完整歌曲生成模型（`lyria-3.5`，2026-12-15 由 `lyria-4` 接任）。⚠️ **确认已于 2026-12-15 关闭**：`lyria-realtime-exp`、Live Music API（`BidiGenerateMusic`）及 GenAI SDK `live.music.connect` 已于 **2026-12-15** 正式关闭且无自动转发（[弃用说明](https://aistudio.google.com/docs/deprecations)、[更新日志](https://ai.google.dev/gemini-api/docs/changelog)）。
- [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) - Apache-2.0 多语言 TTS 系列，提供独立的 Base、CustomVoice、VoiceDesign 检查点及流式生成。
- [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) - Apache-2.0 语音识别系列，提供0.6B/1.7B变体、流式与离线推理，覆盖30种语言及22种中文方言。
- [ElevenLabs Eleven v4 + ElevenAgents](https://elevenlabs.io/agents) - 🆕 2026 年定位为 "互联网的音频层"——支持 70+ 语言、带情绪 Audio Tag 的 TTS，加上首个通过 AIUC-1 认证的 ElevenAgents 语音 Agent 平台，含多模态消息、会话主题发现、工具调用前的语音控制。**2026 年 7 月更新**：Music Finetunes API（可编程管理自定义模型）、每个 Agent 独立的情绪分析、Agent 嵌套转移、RAG 知识库查询、自动翻译转录、更快的生成速度与长音频的音色一致性。**2026 年 9 月 28 日**：[Eleven v4 与 Eleven v4 Turbo](https://elevenlabs.io/blog/eleven-v4)——新架构，更准确地遵循 Audio Tag 和指导提示，并重新支持专业声音克隆（Professional Voice Clone）；v4 Turbo 面向实时语音 Agent，已在 ElevenAgents 中可用。**2026 年 12 月 GA 更新（专有）**：[Eleven Dubbing v2.5](https://elevenlabs.io/blog/eleven-dubbing-v2-5)（12/15，90+ 语言并支持歌唱配音，内部评测降幅为厂商自报）、[Voice Design v4](https://elevenlabs.io/blog/voice-design-v4)（12/16，登陆 ElevenCreative 与 ElevenAPI 适配 Eleven v4，盲测 77% 偏好度为厂商自报）及 [Eleven Lipsync](https://elevenlabs.io/blog/eleven-lipsync)（`eleven_lipsync_v1`，12/17 发布、12/25 更新，登陆 ElevenAPI、ElevenCreative 与托管 MCP）。
- [Sarashina3.2 TTS](https://docs.sarashina.ai/models#sarashina3-2-tts) - 🆕 🇯🇵 **2026-12-25（专有，仅 API）**。SB Intuitions 在 `sarashina.ai` API 上提供的日语文本转语音模型，内置 3 种预设音色（`ja_f_1`、`ja_f_2`、`ja_m_1`）、`0.25–4.0×` 语速调节与 `wav`/`pcm`/`flac`/`mp3`/`opus` 输出。
- [ElevenLabs](https://elevenlabs.io/) - AI 语音合成 + 克隆 + 对话 AI 头部。**2026 年 7 月更新**：Music Finetunes API、每 Agent 情绪分析、Agent 嵌套转移、RAG 查询、自动翻译转录、更快生成。
- [Cartesia Sonic 3 / 3.5](https://cartesia.ai/blog/introducing-line-for-voice-agents) - **2026**。基于状态空间模型的 TTS，首音延迟约 40-90ms（Sonic 3.5 于 2026 年 5 月 GA）；驱动 **Line** 语音 Agent 平台（自 2026 年 5 月起 Line Agent 默认运行在 Sonic 3.5 TTS + Ink-2 STT 上）。
- [Deepgram Nova-3 + Aura-2 + Flux Multilingual](https://deepgram.com/learn/best-voice-ai-agents-2026-buyers-guide) - **2026 年 4 月**。45+ 语言的 STT，TTS 延迟低于 200ms，会话式 STT 支持通话中 10 种语言的实时切换。
- [MiniMax Music 3.0](https://huggingface.co/MiniMaxAI/MiniMax-Music3) - 🆕 🇨🇳 **2026-08-13**。开源权重完整歌曲生成（最长 5 分钟，32 kHz 立体声）。现为 MiniMax 音乐旗舰 —— 详见 Foundation → MiniMax。
- [MiniMax Music 2.6](https://aimlapi.com/blog/the-ultimate-guide-to-minimax-models-2026-m2-7-music-2-6-hailuo-video-advanced-tts) - 🇨🇳 **2026 年 4 月 10 日**（全球 beta）。翻唱向前代；已由 Music 3.0 接替。
- [ACE Music V1 Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) - 🆕 **2026-12-11**。基于 `Qwen/Qwen3.5-2B-Base` 改造的本地歌曲生成循环 Transformer，附桌面端/网页/CLI/HTTP 与 Agent 技能运行时（[Apache-2.0 代码](https://github.com/ACE-Music/ACE-Music-V1-Flash)，`v0.1.2`）；权重采用非 OSI 的 [ACE Music v1 Flash 社区许可](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/raw/main/LICENSE)（TimeDomain, Inc.），近 12 个月总营收超 50 万美元或对外提供音乐/音频生成服务（不限营收）均须另行授权；WildSongBench/SongBench 成绩与 RTX 5090 首音 4.4 秒为厂商自报。![GitHub stars](https://img.shields.io/github/stars/ACE-Music/ACE-Music-V1-Flash?style=flat-square)
- [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) - Mistral 多语言语音生成模型；开放权重为 CC-BY-NC-4.0，与 Apache-2.0 的 Voxtral 转写权重须区分。
- [Suno v5.5 + Studio 2.0](https://suno.com/blog/v5-5) - 🆕 **2026 年 3 月 26 日**（Studio 2.0 为 **2026 年 8 月 13 日**）。高保真人声的 AI 音乐生成；v5.5 新增 Voices（用你本人经验证的声音演唱）、基于上传内容训练的 Custom Models 以及 My Taste 个性化。**Studio 2.0**（8 月 13 日）是彻底重构的浏览器端 DAW，支持 MIDI、音频特效与内置合成器；Voices 于 8 月 7 日扩展到 iOS/Android 免费套餐。V6 有传闻但未官宣。
- [Udio](https://www.udio.com/) - 商用级音乐生成。
- [OpenAI Audio Models](https://openai.com/) - GPT-4o 与 GPT-Realtime-2（**2026-05-07**，随 GPT-Realtime-Translate、GPT-Realtime-Whisper 一同发布）内的原生音频理解 + 生成；`gpt-realtime-2.1` 与 `2.1-mini` 于 **2026-07-06** 发布，字母数字识别、噪声处理与打断行为均改进。⚠️ **API 下线时间表**（[弃用列表](https://developers.openai.com/api/docs/deprecations)）：TTS（`tts-1`、`tts-1-hd`、`gpt-4o-mini-tts*`）于 **2027-01-06** 关停（`→ gpt-realtime-2.1-mini`）；旧版 `gpt-realtime` / `gpt-audio` / `gpt-4o-audio` / `gpt-4o-realtime` 于 **2027-01-20** 关停；`whisper-1` API、`gpt-4o-transcribe*` 与 `/v1/audio/translations` 于 **2027-02-26** 关停（`→ gpt-live-transcribe`/`gpt-transcribe`，独立于开源 Whisper 仓库）；`gpt-realtime-2` 于 **2027-06-01** 关停（`→ gpt-realtime-2.1`）。
- [Stable Audio 3.0](https://stability.ai/stable-audio) - 音频生成系列，包含 Large、Medium、Small、Small SFX；Medium 与 Small 提供开放权重，部署权利以对应 Stability 许可证为准。
- [Bark](https://github.com/suno-ai/bark) - 💤 **Stale**（2024-08 起无更新）。开源文本到音频。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsuno-ai%2Fbark&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hume TADA](https://github.com/HumeAI/tada) - 采用文本/声学 1:1 对齐的语音语言模型，提供 TADA-1B 与多语言 TADA-3B-ML；代码为 MIT，权重采用 Llama 3.2 社区许可证。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumeAI%2Ftada&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenAI 声音生成（ChatGPT 与 Codex）](https://deploymentsafety.openai.com/sound) - 🆕 **2026-12-23（面向 Go 及以上付费套餐的 ChatGPT 与 Codex 专有功能；未公布公开模型 ID 或 API GA）**。支持网页与桌面端的文生音频能力，可与各推理模型配合使用（尤其适配 `GPT-6.3 Astra`，但 Astra 本身并非声音模型），内置 Google DeepMind SynthID 水印并可通过 [OpenAI Verify](https://openai.com/research/verify/) 核验。
- [Sakana AI LongTail-TTS](https://pub.sakana.ai/j-tts/) - 🆕 🇯🇵 **2026-12-23（非 OSI `Sakana AI LongTail-TTS Non-Commercial License v1.0` 开放权重；商用需另签协议）**。基于 `Qwen3-TTS-12Hz-1.7B-Base` 构建的日语 TTS 模型（[Hugging Face 权重](https://huggingface.co/SakanaAI/longtail-tts)、[代码](https://github.com/SakanaAI/longtail-tts)、[arXiv:2611.37197](https://arxiv.org/abs/2611.37197)），在 13.9 万小时注音合成 HTR 数据上训练，可直接从纯文本准确朗读生僻与文学汉字（24 kHz 单声道内置音色；作者自报未见词汉字读音准确率由 50.0% 提升至 92.0%）。
- [阿里 HappyShrimp 2.0（`happyshrimp-2.0` / 快乐虾米）](https://developer.aliyun.com/article/1805855) - 🆕 🇨🇳 **2026-12-25（阿里云百炼北京区 GA 专有托管 API；无开放权重）**。AI 音乐生成模型，可输出 10 秒至 10 分钟 44.1 kHz 立体声 MP3/WAV 音频，支持最多 3 条参考音频、段落级歌词与旋律编辑、双人对唱及可选 AIGC 水印（按首计费，无参考音频 ¥0.20/首、含参考音频 ¥0.40/首；不支持函数调用）。

## 🔗 Agent 协议与标准

*让 Agent 跨工具、跨框架互联互通的开放标准。*

### Model Context Protocol (MCP)

- [mcpfs](https://github.com/openai/mcpfs) - 🆕 🧪 **2026-12-01**。OpenAI 官方 Apache-2.0 Linux FUSE 与 vhost-user virtio-fs 只读挂载工具，将 MCP 资源、技能与工具映射为本地文件系统；明确标注为开发者演示项目（尚未达到生产就绪，仅限可信 MCP 服务器）。 ![GitHub stars](https://img.shields.io/github/stars/openai/mcpfs?style=flat-square)
- [Skills over MCP (Anthropic)](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) - 🆕 **2026-11-24（公测；Claude Code CLI `v2.1.353` 于 2026-12-18 正式 GA）**。值 MCP 两周年之际，Anthropic 在 Claude 与 Claude Code 中允许 MCP 服务器随工具一并交付可复用技能（Team/Enterprise 默认关闭、需管理员启用），同时将 MCP Tasks 与 Elicitation 转为 GA。**2026-12-18（Beta）**：[Messages API MCP 连接器](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)现可通过 Beta 请求头 `mcp-client-2026-11-21` 将远程 MCP 工具返回的图像直接传给 Claude。
- [GitHub Copilot 连接器（12 月新增）](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/) - 🆕 **2026-12-03（公开预览）**。在既有 30+ 服务基础上新增 17 个经 GitHub 验证的 MCP 连接器，包括 Azure DevOps、Cypress、ClickHouse、Semgrep 与 Trello。
- [MCP 可预期发布周期](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) - 🆕 **2026-11-11**。MCP 维护者正式确立每六个月一次的规范发布周期（通常为 3 月和 9 月最后一个周二；下一目标版本 **`2027-03-30`**、软冻结 `2027-01-15`，当前已发布规范仍为 `2026-07-28`），并于 11 月 24 日发布[两周年生态回顾](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)。**2026-12-11 治理决议通过**（[MCP Releases](https://plan.modelcontextprotocol.io/releases)）：`SEP-3498`（数据模型与传输表示解耦）与 `SEP-3543`（MCP 成为 CVE 编号机构 CNA）获批——属治理采纳，非正式规范版本升级。
- [Agent Skills](https://agentskills.io/home) - 🆕 **2026-10-22**。Anthropic 把开放的技能文件夹标准捐赠给 Agentic AI Foundation。 [公告](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)。
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - 用于 MCP 服务、客户端和交互式应用的 Python 与 TypeScript 框架；Apache-2.0；**[v4.2.11](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.11)（2026-12-22，安全版本“Mistaken Identity”）**修复客户端、后台任务、OAuth 服务器、资源模板与响应缓存安全问题（需与 `fastmcp-tasks` 同步升级；3.x 维护版 [v3.4.17](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.17)“Special Delivery”反向移植修复，含 4 MiB OAuth HTTP 413 限制与按签发方刷新令牌；配套 TypeScript SDK [`@prefecthq/fastmcp-ts@1.21.0`](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq%2Ffastmcp-ts%401.21.0) 于 2026-12-23 将工具输入 Schema 校验失败改为返回列明错误字段的 `isError` / `ToolCallError`，替代 JSON-RPC `-32602`）。 ![GitHub stars](https://img.shields.io/github/stars/PrefectHQ/fastmcp?style=flat-square)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) - 🆕 **2026-07-28（正式版）**。自发布以来最大的 MCP 协议变更：**无状态架构**（去掉 `initialize`/`initialized` 握手和 `Mcp-Session-Id`；每个请求都是自包含的 HTTP POST），支持 serverless/边缘部署与水平扩展。正式扩展模型；按请求的 token 评估；旧版本 12 个月弃用窗口。
- [MCP Specification](https://modelcontextprotocol.io/) - "AI 的 USB-C" —— Anthropic 主推、用于让 LLM 接入工具与数据源的开放协议。2025-12 捐赠给 Linux Foundation 旗下 Agentic AI Foundation。
- [MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) - 🆕 **已按期于 2026-07-28 正式发布** —— 自发布以来最大的一次修订。**无状态协议核心**：去掉了 `initialize` 握手与协议层会话，每个请求自包含描述，任何请求都能落到普通轮询负载均衡器后的任意实例。**多往返请求（MRTR）**取代为 sampling / elicitation 长期持开的双向流。方法名和工具名改走 `Mcp-Method` / `Mcp-Name` HTTP 头，网关可仅凭请求头完成路由与鉴权。List 响应带缓存提示 + 确定性排序（重连后上游 prompt 缓存保持稳定）。**扩展框架**正式定型，Tasks 与 MCP Apps、企业托管授权（EMA）并列为扩展。**授权强化**：RFC 9207 issuer 校验，并从动态客户端注册（DCR）转向客户端元数据文档（CIMD）。另含正式的最短 12 个月弃用窗口。Tier-1 的 TypeScript / Python / Go / C# SDK 当天同步。规模参考：Tier-1 SDK 现在每月下载接近 5 亿次，TS 和 Python 各自累计突破 10 亿。[SDK beta 于 2026-06-29 发布](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/)；[RC 于 2026-05-21 公布](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。
- [新版 MCP 路线图](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/) - 🆕 **2026-08-22**。核心维护者（David Soria Parra、Den Delimarsky）发布 `2026-07-28` 之后的路线图：Agent 消息原语、HTTP 原生传输统一、Agent 身份 / 企业安全、原语改进、SDK 开发体验。回顾 3 月优先级现已落地（无状态核心、`server/discover`、可缓存 list、Tasks 扩展、MRTR、CIMD 授权）。
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - 用于演示 MCP 功能的教学参考实现（按仓库 `LICENSE` 正由 MIT 向 Apache-2.0 迁移）；**[v2.10.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0)（2026-12-25，安全版本）**发布 `mcp-server-git==2026.12.25`（修复未净化 git stderr 泄露远程 URL 凭据的 [GHSA-wmqp-mjqx-wrvr](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr)），并同步更新 `@modelcontextprotocol/server-filesystem@2.6.0`、`server-everything@2.5.1`、`mcp-server-fetch`/`time` `2026.12.25` 与 `hono` 依赖覆写，承接此前 [v2.9.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0)（2026-12-18：`server-filesystem@2.5.0` [GHSA-rppc-7pwm-qf4p](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-rppc-7pwm-qf4p)、`mcp-server-git==2026.12.18` [GHSA-3vc8-qc33-7g2j](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3vc8-qc33-7g2j)）与 `v2.8.0` 安全修复；可通过 [MCP Registry](https://registry.modelcontextprotocol.io/) 查找集成，生产使用前需单独评估服务。
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 官方 TypeScript SDK；[v2.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0)（2026-12-17；新增实验性 Events SEP-3415、Tasks 与 Skills；核心 MCP 规范维持 `2026-07-28`）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Ftypescript-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 官方 Python SDK；稳定版 [v2.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)（2026-12-21；改用 `pydantic_core.from_json()` 解析 `2026-07-28` Streamable HTTP 请求体、在协议层将 `ElicitResult.content` 多选列表限制为 1,000 项，并截断加固 `RichHandler` 日志，承接 `v2.4.0` 的 `auth=` OAuth 客户端、Agent Skills Beta SEP-2640、SEP-3371、Python 3.15 与**放弃 Python 3.10** / 需 3.11+；1.x 维护分支停留在 [v1.30.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.30.0)，2026-09-07，将 HTTP 客户端重定向限制在同源端点内）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Fpython-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - 与 Microsoft 联合维护的官方 C# / .NET SDK；[v2.5.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.5.0)（2026-12-18；新增 `net11.0` 并移除停止支持的 `net8.0`/`net9.0` 目标框架，`ModelContextProtocol.AspNetCore` 不再支持在 .NET 8/9 上还原，承接 `v2.4.1` 的 2026-07-28 无状态 HTTP 与 MRTR 规范）；许可证正由 MIT 过渡至 Apache-2.0。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/csharp-sdk?style=flat-square)
- [MCP Ruby SDK](https://github.com/modelcontextprotocol/ruby-sdk) - 官方 Tier 1 Ruby SDK（`mcp` gem；[MCP SDK 文档](https://modelcontextprotocol.io/docs/2026-07-28/sdk)列为 Tier 1），支持 MCP 客户端与 OAuth 2.1 资源服务器保护；稳定版 [v1.14.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.14.0)（2026-12-15；新增 Beta Tasks 扩展 SEP-2663、`task_store:`/`subscription_bus:` 与 OAuth `scp` 声明校验）；许可证正由 MIT 过渡至 Apache-2.0（新代码贡献采用 Apache-2.0）。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/ruby-sdk?style=flat-square)
- [MCP Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 🆕 **2026-12-17（Tier 1；[公告](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)）**。面向 Apple 平台与 Linux 的官方 Tier 1 Swift SDK（[1.0.0](https://github.com/modelcontextprotocol/swift-sdk/releases/tag/1.0.0)，2026-12-16），完整支持 `2026-07-28` MCP 规范与无状态生命周期（SEP-2575 / `StatelessHTTPServerTransport`），两版计分规范一致性测试通过率 100%。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/swift-sdk?style=flat-square)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) - Chrome DevTools 官方团队维护的 Apache-2.0 MCP 服务器，向编程 Agent 暴露实时 Chrome DevTools 检查与调试能力。 ![GitHub stars](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp?style=flat-square)
- [mcp.so](https://mcp.so/) - 社区 MCP 服务目录。
- [Agents Launchpad](https://launchpad.smartbizcalc.com) - 🆕 AI Agent、MCP 与独立开发者产品的社区发布平台 —— 提交发布、登上周榜单，让对的用户找到你。⚠️ **未验证**（早期项目）。
- [CorpusIQ](https://www.corpusiq.io/) - ⚠️ **采用情况未经独立验证**：面向 AI 助手的托管业务数据连接器，官网提供 MCP 集成说明。
- [Agentage Memory](https://agentage.io/blog/mcp-endpoint-is-live) - ⚠️ **采用情况未经独立验证**：支持浏览器登录、供 MCP 客户端访问的共享记忆服务；链接指向可阅读的连接说明。
- [mcp-gateway](https://github.com/Zijian-Ni/mcp-gateway) - ⚠️ **未经验证**（早期项目）。MCP 网关，统一路由 / 认证 / 限流。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fmcp-gateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Tivrin MCP Server](https://github.com/Tivrin/tivrin-mcp-server) - ⚠️ **未经验证**（早期项目，评审时 0 星，仓库创建于 2026-12-03，独立采用情况未经验证）。MIT 许可的 Streamable HTTP MCP 服务器（`https://tivrin.com/mcp/public`）与 CLI（v1.3.0），提供 7 个免鉴权工具，用于直招职位检索、标明薪资基准与市场薪酬指南查询。 ![GitHub stars](https://img.shields.io/github/stars/Tivrin/tivrin-mcp-server?style=flat-square)
- [Mint MCP](https://mcp.mint.gg/) - ⚠️ **未经验证**（专有托管服务，独立采用情况未经验证）。Mint.gg 托管的 Streamable HTTP MCP 服务器（`https://mcp.mint.gg/mcp`；MCP 官方注册表 `gg.mint.mcp/mcp`，v0.1.0，2026-11-17 发布），通过 OAuth 提供 58 个工具用于 3D 模型、世界、材质与媒体生成；生成消耗付费 Mint Credits，CC0 1.0 3D 素材库可免账号浏览。
- [OLEG x402 Audit Tools](https://x402.fored.id/llms.txt) - ⚠️ **未验证**（早期专有托管 x402 按次付费 MCP 服务；GitHub 仓库 `foredstudio/oleg-x402-tools` 于 2026-12-10 返回 404；2026-12-08/09 向 50+ awesome 列表批量提交 —— 仅供发现，不构成背书）。远程 Streamable HTTP MCP（`https://x402.fored.id/mcp`；索引 `https://x402.fored.id/llms.txt`）暴露 173 个自检 DNS/TLS、OpenAPI、GitHub、Web3/DeFi 与 DevSecOps 审计工具，经 x402 v2.18 按次以 Base USDC（$0.001–$0.10）计费并提供免费 `/api/sample/*` 预览；托管服务为专有。
- [Claude Smart Reports MCP（Beta）](https://claude.com/changelog/smart-reports-mcp) - 🆕 🧪 **2026-12-17（Beta，仅限 Claude Enterprise）**。默认关闭的 MCP 分析能力，支持企业所有者、管理员及获授权的分析角色在普通对话中查询组织级 Claude 使用情况，并与已连接的 CRM 等业务数据对比。
- [Google Workspace AI 工具补充条款（Google MCP 强制规范）](https://workspace.google.com/terms/ai-tools/) - 🆕 **最近更新 2026-11-24（政策与协议条款）**。Google APIs 服务条款的法律补充协议，明确要求访问 Google Workspace API 的 AI Agent 与 AI Harness 必须通过 **Google MCP** 服务器接入，将 Google Technical Information 存储期限上限设为 30 天，并禁止撤销授权后保留数据或用于模型训练、微调与蒸馏。
- [MCP 企业托管授权（EMA）与 Okta XAA / IETF `ID-JAG`](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/) - 🆕 **2026-06-18（MCP 稳定版扩展；IETF 草案 [`draft-ietf-oauth-identity-assertion-authz-grant-06`](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/) 更新于 2026-10-30；[Okta XAA](https://www.okta.com/newsroom/articles/cross-app-access-extends-mcp-to-bring-enterprise-grade-security-to-ai-agents/)）**。官方 MCP 协议扩展，基于 Okta Cross App Access（XAA）与 IETF 身份断言 JWT 授权许可（`ID-JAG`）草案，使企业能够通过身份提供商集中下发零接触 OAuth MCP 服务器访问权限，免去逐应用授权弹窗。
- [Official MCP Registry（`modelcontextprotocol/registry`）](https://github.com/modelcontextprotocol/registry) - 官方 MCP 服务器发现注册表（`registry.modelcontextprotocol.io`）与 MCP Publisher CLI（7.6K+ stars；最新稳定版 [`v1.8.63`](https://github.com/modelcontextprotocol/registry/releases/tag/v1.8.63)，2026-12-30）；**2026-12-30 安全公告 [`GHSA-wf9q-5m7r-8266`](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266)**（中危；已于 `v1.8.58` 修复）修补了 MCP Publisher 跨 HTTP 重定向转发 PAT 的隐患，同期另有 12/29–30 注册表资源耗尽与注销凭据公告。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/registry?style=flat-square)

### Agent-to-Agent Protocol (A2A)

- [A2A Protocol](https://github.com/a2aproject/A2A) - 开放的智能体间通信协议；[v1.0.0](https://github.com/a2aproject/A2A/releases/tag/v1.0.0) 于 2026-03-12 发布，v1.0.1 于 2026-05-28 发布；Apache-2.0; [v1.0.1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1) (2026-05-28).
- [A2A Python SDK](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1) - 官方 Apache-2.0 Python SDK（`a2a-sdk`）；v1.4.1（2026-12-08）在每个服务端方法上校验必需扩展并修复 SSE 媒体类型匹配与 v0.3 OAuth 兼容问题（协议规范仍为 v1.0.1；2026-12-22 预发布 [`v1.5.0-rc.0`](https://github.com/a2aproject/a2a-python/releases/tag/v1.5.0-rc.0) 新增 Agent Card 媒体类型与客户端协作校验，未升格）。 ![GitHub stars](https://img.shields.io/github/stars/a2aproject/a2a-python?style=flat-square)
- [A2A Course (DeepLearning.AI)](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) - 免费课程：用 A2A 构建多 Agent 系统。

### 其他标准

- [Craft Sharing Protocol（CSP）](https://craftsharingprotocol.org/) - 🆕 🧪 **2026-12-09（早期 `v0.19` Apache-2.0，ServiceNow AI Research 官方开放协议；[GitHub](https://github.com/craftsharingprotocol/craftsharingprotocol)，41★，早期采纳阶段）**。基于 OpenRPC 与 JSON Schema 的开放协议规范，配套参考 CLI、Python SDK、Inspector 与 Agent Kit，支持以不可变 SHA-256 校验修订形式在本地文件系统或 GitHub 存储间捕获、人工审批并共享智能体实战经验（“crafts”）。 ![GitHub stars](https://img.shields.io/github/stars/craftsharingprotocol/craftsharingprotocol?style=flat-square)
- [Anthropic Model Hardware Standard（MHS）](https://www.anthropic.com/news/model-hardware-standard-research-preview) - 🆕 🧪 **2026-08-27（受限研究预览）；2026-12-16 更新（[Arm 合作](https://www.anthropic.com/news/model-hardware-standard-arm)、[Physical AI 案例](https://www.anthropic.com/physical-ai)）**。Anthropic 与 HHMI Janelia 研究园合作发起的共享硬件交互规范，使 AI Agent 能安全操控实验室、工业与受限硬件；12 月 16 日联合 Arm 将 MHS 拓展至设备集群，覆盖 Infineon、NXP、Universal Robots、AWS Strands Agents 与 Oracle（仍处于研究预览阶段，计划开源但尚未发布 OSI 许可）。
- [FINOS CALM（`finos/architecture-as-code`）](https://github.com/finos/architecture-as-code) - ⚡ Linux 基金会 FINOS 推出的 Apache-2.0 开源架构即代码（Architecture-as-Code）规范与 CLI（`cli-v1.75.0`，2026-12-14；[文档](https://calm.finos.org/)），以可版本管理、可机器校验的 JSON Schema 定义软件架构，并提供 `/llms.txt` 与 `calm init-ai` 工具使编程 Agent 遵循组织架构与合规约束。 ![GitHub stars](https://img.shields.io/github/stars/finos/architecture-as-code?style=flat-square)
- [Personal Agent Protocol (PAP)](https://sierra.ai/blog/introducing-personal-agent-protocol) - 🆕 **2026-10-06（开放标准草案）**。由 Meta 与 Sierra 联合业界设计伙伴（含 OpenAI、Visa、Stripe、Shopify、Walmart、美国银行等）发起的开放协议，定义消费者个人 AI Agent 如何认证并与企业网站、API 及通信渠道交互（Arcjet 于 2026-12-10 采纳）。
- [Microsoft / GitHub Agent Host Protocol (AHP)](https://github.com/microsoft/agent-host-protocol) - 🆕 **MIT（[v1.1.0](https://github.com/microsoft/agent-host-protocol/releases/tag/v1.1.0)，520+ stars；[文档](https://microsoft.github.io/agent-host-protocol/)）**。面向便携独立 AI 智能体会话服务器的同步多客户端状态协议（已用于 VS Code 与 GitHub），基于不可变状态、纯 Reducer 与预写对账将智能体会话从单一编辑器窗口解耦，附 Rust crates（`ahp`、`ahp-types`、`ahp-ws`）与完整规范。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/agent-host-protocol?style=flat-square)
- [Workload Authorization Grant (WAG)](https://claude.com/resources/articles/workload-authorization-grant) - 🆕 **2026-12-08 至 12-09**。Anthropic 支持的基于 OAuth 的 IETF 互联网草案标准，为每个 Agent 赋予可追踪身份与受限作用域的 MCP/服务访问权限且无需存储长期密钥；已在 Claude Tag 公测、在 [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants) 内测，并于 12 月 9 日扩展至[自托管 Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants)（Beta）。
- [Interoperable Context 倡议](https://interoperable-context.org/letter) - 🆕 **2026-12-07**。OpenAI、Microsoft、NVIDIA 与 Notion 联合发表公开信，承诺基于 MCP 与 `AGENTS.md` 等开放标准实现可移植的 Agent 上下文（共享知识库、技能、插件与指令），同时将私有对话与个人记忆限定在各自服务内。
- [Agent Client Protocol (ACP)](https://zed.dev/acp) - 由 Zed 发起的 Apache-2.0 开放 JSON-RPC 标准（“AI 编程 Agent 的 LSP”），让 Zed、JetBrains、Neovim 插件等编辑器无缝接入任意 ACP 兼容编程 Agent；[规范仓库](https://github.com/agentclientprotocol/agent-client-protocol)（稳定版 [schema-v1.39.0](https://github.com/agentclientprotocol/agent-client-protocol/releases/tag/schema-v1.39.0)，2026-12-16，稳定化会话选项；`schema-v2.0.0-beta.8` 维持预发布）。 ![GitHub stars](https://img.shields.io/github/stars/agentclientprotocol/agent-client-protocol?style=flat-square)
- [Google A2UI 1.0](https://github.com/a2ui-project/a2ui) - 🆕 **2026-11-11（v1.0 GA）**。Apache-2.0 开放生成式 UI 协议与框架，Agent 输出声明式 UI 布局数据，由宿主应用在 React、Angular、Lit、Flutter、SwiftUI 与 Jetpack Compose 中原生渲染，并附 Python/TypeScript/Dart Agent SDK（[发布公告](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/)、[文档](https://a2ui.org/)）。 ![GitHub stars](https://img.shields.io/github/stars/a2ui-project/a2ui?style=flat-square)
- [OpenUI](https://github.com/thesysdev/openui) - MIT 全栈框架无关生成式 UI 框架，内置紧凑流式 UI 语言、React/Vue/Svelte/Angular/SwiftUI/Jetpack Compose 官方运行时与面向 Slack/Teams/Discord/Telegram/WhatsApp 的 `@openuidev/channels`（与 Google A2UI 1.0 不同；无官方代币）。 ![GitHub stars](https://img.shields.io/github/stars/thesysdev/openui?style=flat-square)

- [Agentic AI Foundation](https://aaif.io/) - 🆕 Linux Foundation 旗下的开放 Agent 标准治理机构 —— 现托管 **10 个开源项目**（[项目目录](https://aaif.io/projects)）：Agent Router、Agent Skills、Agent2Agent (A2A)、AGENTS.md、agentgateway、Goose、Model Context Protocol (MCP)、Open Responses、OpenEnv 与 OpenSandbox。创始白金成员：AWS、Anthropic、Block、Bloomberg、Cloudflare、Google、Microsoft、OpenAI。
- [Open Responses](https://github.com/openresponses/openresponses) - 托管于 Linux 基金会 Agentic AI Foundation（AAIF）的 Apache-2.0 开放规范，为跨模型供应商的智能体定义统一 LLM API 格式。 ![GitHub stars](https://img.shields.io/github/stars/openresponses/openresponses?style=flat-square)
- [AGENTS.md](https://agents.md/) - 🆕 开放的 Markdown 约定 —— "给 Agent 看的 README"——为 AI 编程 Agent 提供项目上下文与指令的固定位置。已被 6 万+ 开源项目采用；由 Agentic AI Foundation（Linux Foundation）管理。
- [Coinbase Base MCP](https://fortune.com/2026/05/26/coinbase-pushes-further-into-ai-payments-with-new-mcp-for-base-network/) - **2026 年 5 月 26 日**。Coinbase 为 Base 公链发布 MCP 服务器，让 Claude / Cursor / ChatGPT Agent 直接执行加密资产交易与借贷。首个交易所级、面向链上自动化的 MCP 端点。
- [Cloudflare WebMCP](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026 年 8 月 6 日（Cloudflare Agents Week，8 月 3–7 日）**。一行代码让任意网站可被 AI Agent 发现和使用，发布者保留访问控制权， Agent 获得结构化内容访问。是 Cloudflare 开放代理互联网（可读、可发现、可调用、可支付）愿景的一部分。
- [Robinhood Agentic Trading MCP](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) - **2026 年 5 月 27 日**（beta）。首家通过 MCP 把股票交易开放给 AI Agent 的美国券商：Agent（Claude / Codex / Cursor）对账户只读，仅可在专门隔离的 Agentic 账户内交易；每笔交易推送，一键断开。
- [Mooncatcher Wire MCP](https://www.mooncatcherwire.com/agents/) - ⚠️ **未经验证**（社区 PR #179 由厂商自行提交，尚无独立采用证据）。免费远程 MCP 服务器（`https://www.mooncatcherwire.com/mcp`，无需 API key），提供 13 项只读工具，支持按市场影响排序的实时加密新闻、搜索、主题页、比特币信号（Beta）与每日 AI 摘要。
- [The Declaration of Intelligence](https://thedeclaration.ai) - ⚠️ 面向 AI Agent 与人类的原则宣言草案（v0.2），通过 GitHub Pull Request 公开签署。早期阶段 —— 最近核查时仅有少量签名方。
- [Kuberna Labs](https://github.com/kawacukennedy/kuberna-labs) - ⚠️ **未验证。** 面向 AI Agent 的跨链意图执行协议，声称支持 ERC-8004 链上身份、zkTLS/TEE 证明与类型化意图模式，可在 NEAR、Base、Mantle 上自主执行交易并附可验证执行证明。新仓库，独立采用情况未经验证——仅供参考，使用前请自行评估。
- [OpenID 基金会 AAuth（`Agent Auth` 工作组）](https://openid.net/wg/aauth/) - 🆕 **2026-11-24 / 2026-12-06（开放草案规范 [`AAuth Protocol 1.0 – draft 00`](https://openid.net/specs/aauth-protocol-1_0-00.html)；说明仓库 [`dickhardt/AAuth`](https://github.com/dickhardt/AAuth)）**。OpenID 基金会智能体认证工作组，定义加密智能体身份、基于 HTTP Message Signatures 的强制持有证明（Proof-of-Possession）及五种跨信任域智能体对资源授权与委托模式（区别于 MCP EMA / IETF `ID-JAG`）。

---

## 🏗️ Agent 框架

*用来构建自主 AI Agent 的框架与库。*

- [Avernet](https://github.com/inclusionAI/Avernet) - 🇨🇳 蚂蚁集团 Apache-2.0 分布式多智能体协同平台（涵盖身份认证、服务发现、组队、路由、编排、单机快速启动、DeepSeek Harness 渠道插件与 AgentEvolve）；上下文/记忆、治理与集群能力仍处规划阶段，蚂蚁集团 12 个事业群 / 90%+ 任务完成率数据为厂商自报。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/Avernet?style=flat-square)
- [Deep Agents](https://github.com/langchain-ai/deepagents) - 基于 LangGraph 的 MIT 许可智能体运行框架，包含子智能体、文件系统工具、上下文管理、持久记忆和技能；终端 CLI 包 [deepagents-code==0.2.30](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.30)（2026-12-23；`/remember` 可针对重复纠错提议项目技能，并修复 TUI 本地链接、线程导航与 MCP OAuth 取消反馈，承接 `0.2.29` 的预注册 OAuth 与 Auto 模式 MCP 审核），配套核心库稳定版升至 [deepagents==0.7.56](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56)（2026-12-23；固定技能文件系统读权限、带技能/子智能体的客户端工具检索与虚拟 glob 去重）。 ![GitHub stars](https://img.shields.io/github/stars/langchain-ai/deepagents?style=flat-square)
- [Togobot（TogoSpace）](https://github.com/alexazhou/togobot) - 🇨🇳 ⚠️ **未经验证**（早期单作者维护项目）。MIT 开源多智能体团队桌面与 Docker 应用（[v0.7.1](https://github.com/alexazhou/togobot/releases/tag/v0.7.1)，2026-12-11），支持项目经理/工程师/测试多层组织架构、17 套角色模板、带依赖与评审的结构化任务系统、长期记忆、人工介入引导与 Web 控制台。 ![GitHub stars](https://img.shields.io/github/stars/alexazhou/togobot?style=flat-square)
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - NousResearch 的智能体运行框架，提供工具、持久记忆、技能和消息渠道集成；MIT；稳定版 [v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2)（发布于 2026-12-28 UTC / 发行说明日期 12 月 27 日；新增面向重复任务的定时任务建议卡片；发布时 3 项 E2E CI 作业自动豁免；每日 `canary.*-v1.1.2` 维持预发布，精选说明仍延至 `v1.2.0`），并配套上线官方 iOS/Android 应用 [Hermes Mobile](https://hermesagent.com/mobile)，支持连接 Hermes Cloud 与自托管主机。
- [The Harness（Ghost Bot / LMMs-Lab）](https://github.com/EvolvingLMMs-Lab/the-harness) - 🆕 **MIT（[v0.93.0](https://github.com/EvolvingLMMs-Lab/the-harness/releases/tag/v0.93.0)，2026-12-17；245+ stars）**。LMMs-Lab 打造的自主个人智能体运行框架（驱动 Ghost Bot），为 Claude Code、Codex 或任意 LLM 提供持久记忆、自建技能与本地自动化（12/23 技术论文 [arXiv:2612.39739](https://arxiv.org/abs/2612.39739)，评测数据为作者自报）。 ![GitHub stars](https://img.shields.io/github/stars/EvolvingLMMs-Lab/the-harness?style=flat-square)
- [Superpowers](https://github.com/obra/superpowers) - 用于规划、测试驱动开发、调试和代码审查的可复用编程智能体技能；[v7.0.2](https://github.com/obra/superpowers/releases/tag/v7.0.2)（2026-11-03）。
- [Pi Agent 与 Pi Roam](https://github.com/earendil-works/pi) - ⚡ MIT 开源可扩展终端编程智能体工具包，内置统一 LLM API 与 TUI；CLI 稳定版 [v1.12.0](https://github.com/earendil-works/pi/releases/tag/v1.12.0)（2026-12-25；更新 Radius MCP 安装提示与 Google AI Ultra 重登流程，承接 [`v1.11.0`](https://github.com/earendil-works/pi/releases/tag/v1.11.0) 的 `models.json` 分类器/图像模型声明及 `v1.10.0` 的 `gpt-6.3-astra` 与 `llama.cpp` 思考等级）。**2026-12-21**：Earendil 开源公测 [**Pi Roam**](https://earendil.com/posts/pi-roam/)（**Public Alpha**；[公告与 2,500 万美元种子轮](https://earendil.com/posts/announcing-roam-and-seed/)），支持运行于用户自控硬件的个人与多人智能体操作系统（macOS 桌面与 Web；Linux 仅 Web；Windows 实验性；可选 Radius Roaming 公测免费）——**提示**：尚未内置沙箱，智能体当前拥有宿主机完整访问权限。
- [Ponytail](https://github.com/DietrichGebert/ponytail) - 🆕 **2026 年 6 月**。让 AI Agent 像最懒的高级工程师一样思考的 Agent 框架：最少的代码，最大的正确性。支持 20+ Agent。MIT 许可证。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FDietrichGebert%2Fponytail&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA NOOA (labs-OO-Agents)](https://github.com/NVIDIA-NeMo/labs-OO-Agents) - 🆕 ⚡ **2026-08（alpha）**。NVIDIA 面向对象的 Agent 框架：把 prompt 模板、工具模式、回调代码和工作流图全部统一到一个 Python 类。有实现体的方法保持为确定性代码，无实现体的方法将在运行时由 LLM 循环完成。在 SWE-bench Verified 和 CyberGym L1 上得分高，耗用 token 为同类框架的一半左右。许可证：APACHE 2.0（NOASSERTION）；建议在沙箱环境运行。**1,627 stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2Flabs-OO-Agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Molt](https://github.com/NVIDIA-NeMo/labs-molt) - 🆕 **2026-07（v0.1.0）**。NVIDIA NeMo Labs 出品的 PyTorch 原生 Agentic 强化学习框架 —— 精简的约 9,000 行核心代码，以 **Agent 为核心程序**。单一异步循环，Ray 分布式执行，vLLM 用于 rollout，NeMo AutoModel + FSDP2 作策略 actor。支持 100B+ MoE 模型。RL 估算器：REINFORCE、RLOO、GRPO、DR-GRPO、GAE (PPO)、在线蒸馏。随附 Slurm 脚本 + 预构建容器。Apache-2.0。**910 stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2Flabs-molt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vercel Eve](https://github.com/vercel/eve) - **2026-06-17（Vercel Ship 2026）**。Vercel 开源的「文件系统优先」TypeScript Agent 框架——一个 Agent 就是一个文件目录（指令、工具、技能），由 Vercel 编译为内置沙箱执行、审批、评测与 OpenTelemetry 的持久化服务。兼容任意模型、任意 MCP 服务器以及 Slack / Discord / GitHub 等渠道，被称为「Agent 界的 Next.js」；Apache-2.0；稳定版 [eve@1.27.0](https://github.com/vercel/eve/releases/tag/eve%401.27.0)（2026-12-23；在 `eve/tools/sleep` 中新增 `createSleep({ maxSeconds })` 以限制单次持久化休眠时长）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvercel%2Feve&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Databricks Omnigent](https://github.com/omnigent-ai/omnigent) - **2026-06**。Databricks 开源的元 Harness：位于你已有的编码 Agent（Claude Code、Codex、Pi、自定义）之上，把它们整合为同一系统中可互操作的部件——统一编排、共享安全策略、实时协作。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fomnigent-ai%2Fomnigent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Nokia NSP Agentic AI](https://www.globenewswire.com/news-release/2026/06/11/3310210/0/en/nokia-introduces-agentic-ai-framework-in-network-services-platform-to-enable-trust-based-ai-operations-for-ip-networks.html) - **2026-06**。面向电信 Network Services Platform (NSP) 的企业级 Agent 框架，部署 Agent 在复杂 IP 网络上推理并执行路由 / 维护操作。
- [Alteryx Agent Studio](https://www.alteryx.com/blog/new-capabilities-in-alteryx-one-built-for-how-analysts-work) - 🆕 **2026-05**。把可信的 Alteryx 数据集与工作流打包为对话式 Agent；通过新的 Alteryx One MCP Server 创建并管理 MCP 端点（可在 Claude、ChatGPT、Gemini 中作答）。
- [Koog](https://github.com/JetBrains/koog) - Kotlin/Java 智能体框架；稳定版 [1.5.0](https://github.com/JetBrains/koog/releases/tag/1.5.0)（2026-12-23）按 A2A 1.0.1 JSON-RPC 协议重写 SDK，同时冻结并迁移旧版 A2A 0.3 SDK（承接 `1.4.0` 的 Langfuse v4 observations-first 摄取、Agent Skills 与 Bedrock AgentCore Runtime 支持）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FJetBrains%2Fkoog&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangChain](https://github.com/langchain-ai/langchain) - 上下文感知推理应用的基础框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangGraph](https://github.com/langchain-ai/langgraph) - 把 Agent 建模为有状态、多 actor 协作的图。**最新稳定版 [1.3.6](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)（2026-12-22）**支持 `TranscriptChannel` 为每条记录提供检索文本并在通道切换时保留线程消息，同期发布 `checkpoint==4.4.2`（承接 `1.3.5` 与 [`prebuilt==1.2.0`](https://github.com/langchain-ai/langgraph/releases/tag/prebuilt%3D%3D1.2.0)；CLI 包 [`cli==0.5.2`](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.2)，2026-12-15，修补 JS 示例 `minimatch` 并新增 `langgraph up` 弃用提示）；[1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)（2026-12-08）停止支持 Python 3.10（`langgraph`/`prebuilt`/CLI/SDK 需 Python 3.11+）。0.3.x 系列（2025）把预制 Agent 拆出 `langgraph-prebuilt`（Supervisor / Swarm / LangMem / Trustcall）。**v1.2（2026-05）** 新增节点级超时 / 错误恢复 / 优雅关停、降低长线程 checkpoint 开销的 `DeltaChannel`，以及以 content block 为中心的流式 API v3。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flanggraph&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeerFlow 2.0](https://github.com/bytedance/deer-flow) - 🆕 🇨🇳 **2026-02-28（2.0 全面重写）；[v2.2.0](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0)（2026-11-04）**。字节跳动 MIT 许可长周期 SuperAgent 框架，统一编排子智能体、记忆、沙箱、工具/技能与消息网关。 ![GitHub stars](https://img.shields.io/github/stars/bytedance/deer-flow?style=flat-square)
- [JiuwenSwarm（WorkSwarm）](https://github.com/openJiuwen-ai/jiuwenswarm) - 🆕 🇨🇳 **2026-12-21（[v0.2.11](https://github.com/openJiuwen-ai/jiuwenswarm/releases/tag/v0.2.11)；注：GitHub `/releases/latest` 仍指向 `v0.2.10`）**。Apache-2.0 多智能体蜂群系统（支持 Windows/macOS/Linux/鸿蒙），具备 Leader/Teammate 协作编排、Swarmflow 确定性工作流、可打断全双工实时语音、AG-UI 与 A2A/E2A/MCP 支持、可选 AgentOS 轨迹诊断（[PR #9463](https://github.com/openJiuwen-ai/jiuwenswarm/pull/9463) / Reward Engine [arXiv:2610.22915v2](https://arxiv.org/abs/2610.22915v2)）、技能自进化、多模型 MoA 编排及主流 IM 渠道接入（飞书/钉钉/企微/微信/Telegram/Discord/Slack/WhatsApp；媒体报道的成本、成功率与轨迹诊断耗时比例为厂商自报）。 ![GitHub stars](https://img.shields.io/github/stars/openJiuwen-ai/jiuwenswarm?style=flat-square)
- [CrewAI](https://github.com/crewAIInc/crewAI) - 支持协作智能体团队和事件驱动 Flows 的 Python 框架；1.15.4x 线把 ChromaDB 变为可选、本地 Qdrant 成为默认知识库；1.15.44 新增可版本化的可分享工件并强制 cwd 包含检查；[1.15.56](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56)（2026-12-27）在 LLM 设置中新增模型备注并针对不可信 Schema 加固 `create_model_from_schema`（承接 `1.15.55` 的 `XLSXSearchTool` 及 `1.15.54`–`1.15.52` 的对话式智能体、检查点恢复、判定谓词护栏与 `crewai flow states`）。
- [goose](https://github.com/aaif-goose/goose) - 源自 Block、现由 AAIF 托管的可扩展桌面与 CLI 智能体；Apache-2.0；[v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）引入基于 `models.dev` 目录的统一模型提供方列表，并向 `PostToolUse` 钩子传入工具结果与错误信息（承接 `v1.63.0` 默认 Claude Sonnet 5.5 与 rustls 后量子密钥交换）。
- [AG2](https://github.com/ag2ai/ag2) - 社区维护的对话式多智能体框架（AutoGen 活跃社区分支）；[v1.4.4](https://github.com/ag2ai/ag2/releases/tag/v1.4.4)（2026-12-18；将 Monty 拆为独立扩展——破坏性移除 `ag2[monty]` extra 与 `ag2.tools` 中 Monty 导出，需另装 `pydantic-monty`——承接 `1.4.1` 的 Anthropic Files/Skills/Code Execution API 与签名 thinking-block 重放）。
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) - MIT 许可的 Python/.NET 智能体与工作流框架（[公开 GitHub 仓库](https://github.com/microsoft/agent-framework)）；Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）在 `AgentLoopMiddleware` 上新增 token、费用与时长预算及循环控制信号（承接 `1.28.0` 的可选 A2A 托管包 `agent-framework-foundry-hosting-a2a` 与 Responses API 搜索历史回放）；.NET 1.29.0 已上线 NuGet，且 [.NET A2A Agent 客户端](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)（`Microsoft.Agents.AI.A2A`）进入 Release Candidate（托管包仍为预览）。
- [Microsoft Agent Framework for Go](https://github.com/microsoft/agent-framework-go) - 🧪 **2026 年 11 月 13 日（公开预览）**。MAF 的 Go 实现，支持任务感知 MCP 工具、由 MCP 提供的技能、A2A 与 AG-UI；在核心仓库之外独立演进。
- [Microsoft Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340) - **2026 年 5 月 GA**。面向 AI Agent 的企业级可观测、治理与安全平台；2026 年 5 月更新加入面向 Agent 的 SASE、威胁检测/阻断与 Agent 威胁狩猎工作流。KPMG 宣布覆盖 276,000 名专业人员的全球部署（2026-06-09）。
- [Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) - **2026-06-02（Build 2026）**。微软面向 Microsoft 365 的常驻个人工作 Agent，构建在开源 OpenClaw 运行时之上。
- [AutoGen](https://github.com/microsoft/autogen) - 📦 **已于 2026-11-20 归档**（由所有者设为只读；最后版本 python-v0.7.5，2025-09）。由 Microsoft Agent Framework 接替，社区分支以 AG2 继续。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fautogen&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) - 用于智能体、工具和工作流的 Python 框架；2.x 功能版本线与持续维护的 1.x 版本线并行；2.x 稳定版 [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）向 LiteLLM 代理透传会话 ID 并扩展无版本号 Gemini 模型名支持，1.x 安全加固版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）封堵 YAML/`ruamel` 反序列化入口、限制旧版 v0 `events.actions` 反序列化白名单、对 LiteLLM 代理上传强制 fail-closed、要求 `authlib>=1.9.1,<2` 并为 REST/OpenAPI/网页/桌面操控工具集增加 SSRF 防护。
- [Google ADK for Java 2.0](https://github.com/google/adk-java) - 🆕 **2026-12-16 GA**（[官方博客](https://developers.googleblog.com/announcing-adk-for-java-20-graph-based-workflows-for-production-jvm-agents/)）。Google 官方 Apache-2.0 Java 工具包，为生产级 JVM 智能体引入图式工作流（与 Python ADK 及 2026-12 Kotlin 2.0 GA 并行）；最新稳定版 [v2.0.1](https://github.com/google/adk-java/releases/tag/v2.0.1)（2026-12-18）。 ![GitHub stars](https://img.shields.io/github/stars/google/adk-java?style=flat-square)
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - 提供交接、护栏、追踪、MCP 和沙箱集成的 Python 智能体 SDK；稳定版 [v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)（2026-12-24）新增初始护栏输入格式配置并支持在恢复挂起交接前传入新输入（承接 `v0.29.0` 的 A2A Agent 执行器与协作取消）；[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)（2026-12-14，预发布）保持未升格（默认 `max_turns=None`）。
- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) - 🇨🇳 给 LLM 分配 SOP 软件团队角色（PM / 架构师 / 工程师）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FFoundationAgents%2FMetaGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pydantic AI](https://github.com/pydantic/pydantic-ai) - 提供结构化输出校验和模型集成的类型化 Python 智能体框架；**[v2.85.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0)（2026-12-28）**新增基于 `MCP(include_skills=True)` 的延迟加载 MCP 服务器技能、`BedrockConverseModel` 对 OpenAI GPT-6.3 Astra 的支持、语音权限钩子与 `DurableTraits.deferred_replay_patches`（承接 `v2.84.0` 的 `claude-opus-5-6`/`claude-sonnet-5-6`、`CompactionSurvival`、`with_authority()` 与 `Freehand`；注意持久运行并行后台工具回放顺序变更；安全底线保持在修复 `<=2.79.0` 高危 [CVE-2026-148141](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw) 等公告的 [v2.80.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpydantic%2Fpydantic-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mastra](https://github.com/mastra-ai/mastra) - 包含工作流、记忆和可观测性的 TypeScript 智能体框架；核心采用 Apache-2.0，企业目录另有许可；[@mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)（2026-12-18）在 `SandboxComputer` 中新增基于无障碍控制树的 Linux 桌面操控以及实验性 `PlatformSandbox` 桌面、知识导入回读与 `vault.recoverBindingToken()`（含 `@mastra/playground-ui` 移除 `appearance` 属性破坏性变更；承接 `1.90.0` 的企业 Vault 与 WorkOS AgentIdentity）。
- [Agon](https://github.com/AutoResearch-Factory/Agon) - 🆕 ⚠️ **未验证**（35 stars，MIT）。作为 **Claude Code 插件**构建的自主全科研编排器 —— 科学家/编码者/审计员多 Agent 循环，将单一课题一路推进到可运行的实验，无需人工编写实验代码。10+ 学科方向，230.6 KiB 提示语分布在 18 个角色中；有 30 天全自主运行记录。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAutoResearch-Factory%2FAgon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hypha](https://github.com/CodeSoul-co/Hypha) - 🆕 ⚠️ **未验证**（v1.0.1，2026-08-14；Apache-2.0）。CodeSoul 出品的 TypeScript Agent 框架，将 **Agent Core**（ReAct、规划、工具选择、记忆）与 **Production Harness**（FSM 执行、策略/审批、检查点、恢复、回放、审计）分离；产品行为以版本化 **DomainPack** 声明，并明确规定缓存不得授权副作用或推进 FSM。npm 上有 15 个 `@codesoul-co/hypha-*` 包。⚠️ 采用度尚处早期：截至 2026-08-22，`@codesoul-co/hypha-core` npm 月下载约 32 次；厂商公布的 τ³ 成绩（385 任务单次试验 0.636 vs 直调模型基线 0.626）处于统计噪声范围内。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCodeSoul-co%2FHypha&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Ontheia](https://github.com/Ontheia/ontheia) - ⚠️ **未经验证**（早期项目，独立采用情况待验证）。AGPL-3.0 自托管 Agent 平台，支持多模型供应商、MCP、可视化工作流、记忆和角色访问控制；自托管与权限设计本身不能证明具体部署符合 GDPR。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOntheia%2Fontheia&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentGPT](https://github.com/reworkd/AgentGPT) - 📦 **Archived**（2026-01）。浏览器中部署 Agent。第一波代表项目，仅作历史参考。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Freworkd%2FAgentGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [BabyAGI](https://github.com/yoheinakajima/babyagi) - 实验性的自构建自主 Agent 框架；2023 年原版任务管理型 BabyAGI 现存于 [babyagi_archive](https://github.com/yoheinakajima/babyagi_archive)。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fyoheinakajima%2Fbabyagi&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SuperAGI](https://github.com/TransformerOptimus/SuperAGI) - 💤 **Stale**（2025-01 起无更新）。开源自主 Agent 框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTransformerOptimus%2FSuperAGI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel) - 把 LLM 嵌入应用。C# / Python / Java。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fsemantic-kernel&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agno](https://github.com/agno-agi/agno) - 支持智能体、团队、工作流和知识库的 Python 框架；Apache-2.0；升级前应阅读 v3 迁移指南；[v3.3.6](https://github.com/agno-agi/agno/releases/tag/v3.3.6)（2026-12-23）新增 **DocsKnowledge**（可从根 URL 或 `llms.txt` 索引文档站点并支持增量刷新与混合检索，供 Agent、Team 与 AgentOS 调用；承接 `v3.3.5` 的 Decision Models、AgentOS MCP 服务器任务与暂停时诱导确认）。
- [DSPy](https://github.com/stanfordnlp/dspy) - "编程而不是写 prompt" 的语言模型框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenClaw](https://github.com/openclaw/openclaw) - 支持消息渠道、技能、记忆和定时任务的个人智能体运行时；MIT；稳定版 [v2026.12.25](https://github.com/openclaw/openclaw/releases/tag/v2026.12.25)（2026-12-31，GitHub Latest `prerelease=false`；确保已完成回复在投递期间遇到 Gateway 重启或 CLI 摘要失败时不丢失，承接 `v2026.12.24`/`v2026.12.23`、`v2026.12.21` 的 SSH 主机管理与自动化自修复，以及 `v2026.12.18` 的 Opus/Sonnet 5.6 默认配置［未获 ZDR 需 30 天留存］）；另设仅限网关的 `extended-stable` 类 LTS 分支 [v2026.11.34](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)（2026-12-21；仅发 npm/Docker）与主线并行保留。
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) - 🧪 MIT 许可、基于 Cordis 和插件架构的 DeepSeek 智能体运行框架；[dsh-v0.3.0-rc.5](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.5)（2026-12-23；优化 PowerShell 工具兼容性与命令超时状态显示）与独立预览分支 [dsh-v0.4.0-rc.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-rc.2)（2026-12-29；`write`/`apply_patch` 新建文件权限由 `0600` 改为 `0644`，承接 `rc.1` 的多目录工作区、Windows ARM64 桌面打包与 MCP 导入；同日 `dsh-v0.4.1-alpha.1` 亦维持未升格）均仍为预发布版本，预计存在不兼容变更。
- [DSH Quickfind](https://github.com/Herdeny/dsh-quickfind) - ⚠️ **未验证**（审阅时 1 star，仓库创建于 2026-12-05，单一维护者）。DeepSeek Harness 桌面端和本地 Web 的 MIT 插件：会话内查找、全局标题与正文搜索、拼音、错字容错和离线 BGE 语义搜索。[v0.5.2](https://github.com/Herdeny/dsh-quickfind/releases/tag/v0.5.2) 写明聊天和搜索词留在本机、不上传。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHerdeny%2Fdsh-quickfind&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Freehand](https://github.com/microsoft/FreeHand) - 🆕 **2026-12-01**。微软亚洲研究院联合西安交大、浙大、复旦开源的 MIT 单 Bash 工具极简 Agent Harness（“一个 Shell、自有记忆与计量器”）；[arXiv 2612.02442](https://arxiv.org/abs/2612.02442) 报告在 11 项评测配置下平均高 5.1 分且成本低 49%（作者自报；不内置沙箱或审批提示，命令以本地用户权限执行）。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/FreeHand?style=flat-square)
- [Dify](https://github.com/langgenius/dify) - 🇨🇳 开源 LLM 应用开发平台 + 可视化 Agent 构建。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Haystack Agents](https://github.com/deepset-ai/haystack) - 端到端 LLM 框架，Agent 流水线。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepset-ai%2Fhaystack&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vellum AI](https://www.vellum.ai/) - 闭源 SaaS 生产级 Agent 框架：Prompt 构建 / 评测 / 版本 / 可观测性一体。
- [FastAgency](https://github.com/ag2ai/fastagency) - 💤 把 AG2（AutoGen）多 Agent 工作流通过 console、Mesop Web UI、REST/FastAPI 与 NATS 适配器部署到生产；最后版本 2025-12。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fag2ai%2Ffastagency&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rasa](https://github.com/RasaHQ/rasa) - 💤 **维护模式**（最后版本 2025-01；后继为 Rasa CALM）。强意图识别 + 对话管理的开源对话 AI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FRasaHQ%2Frasa&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lindy](https://www.lindy.ai/) - 商务用户向无代码 Agent，可视化工作流。
- [Octomind](https://github.com/muvon/octomind) - Rust 开源 AI Agent 运行时。多模型（13+），社区贡献的领域 Agent（开发 / 医疗 / 法律 / DevOps），支持 MCP 运行时自扩展。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmuvon%2Foctomind&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft AI Agent Governance Toolkit](https://www.helpnetsecurity.com/2026/04/03/microsoft-ai-agent-governance-toolkit/) - **2026-04-03**。开源治理工具包，把运行时安全策略以策略即代码方式应用到 LangChain / AutoGen 等框架。
- [Bernstein](https://github.com/sipyourdrink-ltd/bernstein) - Python 编排器，统一管理 40+ 个 CLI 编程 Agent（Claude Code、Codex、Gemini CLI、Cursor、Aider 等）。一次 LLM 计划调用后，调度、git worktree 隔离、质量闸门、HMAC 链式审计都是确定性的。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsipyourdrink-ltd%2Fbernstein&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/) - **2026-05-14**。Google 为开源 Genkit 框架增加中间件体系 —— 在 generate / model / tool 三层给出可组合 hooks：重试、模型降级、工具人工审批、SKILL.md 技能注入、限定范围的文件访问。先支持 TS / Go / Dart，Python 跟进中。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 字节跳动开源的 AI Agent 开发平台——一体化可视化工具，简化 Agent 的创建、调试、部署。Apache-2.0，20K+ stars；Coze.com 的开源对照版。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LlamaIndex ↔ Google Agents API 集成](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing) - **2026-05-20**。LlamaIndex 为 Google 刚发布的 Agents API 交付模板，在沙箱化 Linux 环境里暴露 **LlamaParse** / **LiteParse** 处理非结构化文档。
- [NarraNexus](https://github.com/NetMindAI-Open/NarraNexus) - NetMind.AI 出品的开箱即用 AI Agent 团队工作区——具备记忆的 Agent 从第一天起就能记住上下文、协作并使用工具。多 Agent（PM/开发/部署/研究）、持久上下文、MCP 式集成、可组合模块。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNetMindAI-Open%2FNarraNexus&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Strands Agents (AWS)](https://github.com/strands-agents/harness-sdk) - 🆕 **2026 年4–6月**。AWS 开源模型驱动 Agent SDK（Python + TypeScript 1.0 GA 2026-04-30）。支持 Bedrock / Anthropic / OpenAI / Ollama，多种多智能体编排模式（图/群/工作流），内置可观测性 hooks，A2A 协议支持；双语言 SDK 现由 [harness-sdk monorepo](https://github.com/strands-agents/harness-sdk) 维护（稳定版 [`typescript/v1.30.0`](https://github.com/strands-agents/harness-sdk/releases/tag/typescript/v1.30.0) 与 [`python/v1.71.0`](https://github.com/strands-agents/harness-sdk/releases/tag/python/v1.71.0)，2026-12-23，新增 `gemini-helium` 与 Claude Opus/Sonnet 5.6 模型信息、`ToolProvider`/`McpClient` `autoReconnect`、Python Graph `max_concurrency`、`HttpDecisionModel`/`AWSSigV4Auth` 及 `ollama/`/`litellm/` 模型串）。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstrands-agents%2Fharness-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [CrewAI](https://github.com/crewAIInc/crewAI) - 支持协作智能体团队和事件驱动 Flows 的 Python 框架；1.15.4x 线把 ChromaDB 变为可选、本地 Qdrant 成为默认知识库；1.15.44 新增可版本化的可分享工件并强制 cwd 包含检查；[1.15.56](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56)（2026-12-27）在 LLM 设置中新增模型备注并针对不可信 Schema 加固 `create_model_from_schema`（承接 `1.15.55` 的 `XLSXSearchTool` 及 `1.15.54`–`1.15.52` 的对话式智能体、检查点恢复、判定谓词护栏与 `crewai flow states`）。
- [Oracle AI Agent Studio (Fusion)](https://www.oracle.com/news/announcement/oracle-introduces-ai-native-builder-experience-2026-07-14/) - 🆕 **2026-07-14**。Oracle Fusion Cloud 应用内置的 AI 原生构建器，打造“Fusion Agentic Applications”——在 Fusion 业务对象、工作流和安全上下文中脚本与执行的多 Agent 团队。无代码/低代码/专业代码全支持；Fusion 客户免费使用。


- [Microsoft Agent Framework releases](https://learn.microsoft.com/en-us/agent-framework/) - 官方文档与 [GitHub 发布页](https://github.com/microsoft/agent-framework/releases)；Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）见 [PyPI](https://pypi.org/project/agent-framework/)，.NET 1.29.0 见 NuGet，`Microsoft.Agents.AI.A2A` 为 1.29.0-rc1。
- [OpenAI Agents SDK releases](https://github.com/openai/openai-agents-python/releases) - 官方发布说明；稳定版 [v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)（2026-12-24）；[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)（2026-12-14）为最新预发布（默认 `max_turns=None`）。
- [CrewAI releases](https://github.com/crewAIInc/crewAI/releases) - 官方发布说明；稳定版于 2026-12-31 核验；[1.15.56](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56)（2026-12-27）。
- [Google ADK releases](https://github.com/google/adk-python/releases) - 官方发布说明；稳定版于 2026-12-18 核验：2.x [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）与 1.x 安全版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）。
- [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) - 与 ServiceNow 工作流集成的智能体；AI Agent Studio 用于构建，Agent Fabric 用于连接，AI Control Tower 用于治理部署。
- [Embabel Agent](https://github.com/embabel/embabel-agent) - 🆕 **最新标记版本：v1.5.1（2026-08-24）**，此前 v1.5.0（8 月 11 日）。面向生产的 **JVM** 生态 AI Agent 框架 —— 由 Spring Framework 创始人 Rod Johnson 主导。通过有类型的领域对象定义 Agent 行为；Spring AI 2 / Jackson 3；基于图的多 Agent 编排；原生 MCP 客户端；1.5.x 增加 embedding 驱动 skills 与按角色的 LLM SPI。**Apache-2.0**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fembabel%2Fembabel-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GenericAgent](https://github.com/lsdefine/GenericAgent) - 🆕 🇨🇳 **MIT（14.5K+ stars；[arXiv:2604.17091](https://arxiv.org/abs/2604.17091)、[官网](https://gaagent.ai)）**。极简自进化自主智能体框架（核心约 3K 行代码、9 个原子工具、约 100 行主循环），赋予大模型本地系统、终端、浏览器（`TMWebdriver`）、屏幕视觉与 Android ADB 控制能力，并将已解决任务路径沉淀为可复用 Skills，支持 Claude、Gemini、Kimi 与 MiniMax（自举与低 token 消耗数据为作者报告）。 ![GitHub stars](https://img.shields.io/github/stars/lsdefine/GenericAgent?style=flat-square)
- [Microsoft Agensh](https://github.com/microsoft/Agensh) - 🆕 **MIT（[v1.5](https://github.com/microsoft/Agensh/releases/tag/v1.5)，2026-12-15；1.3K+ stars；[arXiv:2609.26781](https://arxiv.org/abs/2609.26781)）**。微软开源的自组织多智能体运行框架，支持最高扩展至 1,024 个智能体，兼容 Copilot、Codex、Claude Code 与 Pi 后端（README 中的评测通过率为项目自报）。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/Agensh?style=flat-square)
- [Alma（`yetone/alma`）](https://github.com/yetone/alma) - 🆕 **MIT（2026-12-24 创建；6.3K+ stars；尚无 GitHub 发行标签；安装包见 [`alma.now`](https://alma.now/)）**。面向 `herdr` 的跨平台 AI 智能体运行框架与 GUI 客户端（macOS、Windows、Linux、Android APK、iOS TestFlight），统一管理 Claude Code、Codex 与 `pi` 会话并内置多供应商智能体、Skills、MCP、内置浏览器与本地记忆。 ![GitHub stars](https://img.shields.io/github/stars/yetone/alma?style=flat-square)
- [MS-Agent（魔搭 ModelScope）](https://github.com/modelscope/ms-agent) - 🆕 🇨🇳 **Apache-2.0（[v1.7.0](https://github.com/modelscope/ms-agent/releases/tag/v1.7.0)，4.4K+ stars）**。魔搭面向复杂长程任务的模块化开源智能体框架，提供共享 Python SDK 之上的 WebUI/TUI、含 ReMe/mem0 适配器的多层上下文记忆、Skill 演进、Hooks/定时/审批，并兼容 ACP/A2A 及 Claude Code/Codex/OpenClaw 插件。 ![GitHub stars](https://img.shields.io/github/stars/modelscope/ms-agent?style=flat-square)
- [LumiBot](https://github.com/Lumiwealth/lumibot) - GPL-3.0 Python 交易框架：研究智能体把结果交给交易智能体，同一套策略代码用于回测和实盘。稳定版 [v4.6.39](https://github.com/Lumiwealth/lumibot/releases/tag/v4.6.39)（2026-11-01）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLumiwealth%2Flumibot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Paperclip](https://github.com/paperclipai/paperclip) - MIT 开源的多智能体工作控制面与应用；稳定版 [v2026.1221.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0)（2026-12-22）新增硬性执行护栏（运行尝试次数上限、可核验 Emergency STOP、仅订阅制 AI 计费策略）以及 HubSpot、Figma、Dropbox、Trello、Attio、Canva 等连接器（承接 `v2026.1207.0` 的 `pc` CLI、SDK 与 MCP 工具）。![GitHub stars](https://img.shields.io/github/stars/paperclipai/paperclip?style=flat-square)
- [PraisonAI](https://github.com/MervinPraison/PraisonAI) - MIT 开源 Python 多智能体框架，面向私有与受监管环境支持完全离线运行；稳定版 [v4.12.0](https://github.com/MervinPraison/PraisonAI/releases/tag/v4.12.0)（2026-12-25）。![GitHub stars](https://img.shields.io/github/stars/MervinPraison/PraisonAI?style=flat-square)
- [kibo_fwk](https://github.com/D10S0VSkY-OSS/kibo_fwk) - ⚠️ **未经验证**（早期项目，1★，作者自荐；独立采纳未证实）。基于 FastAPI 的 MIT 协议 Python AI 智能体服务与治理层，通过 REST、A2A、MCP 与 AG-UI 暴露智能体，集成默认拒绝权限认证、Langfuse 可观测性、DeepEval/RAGAS 评估、NeMo Guardrails 与 `kibo` 质量门禁 CLI（[文档](https://docs.kibo-fwk.kiboup.com/)）。 ![GitHub stars](https://img.shields.io/github/stars/D10S0VSkY-OSS/kibo_fwk?style=flat-square)
- [Agnes Harness（`AGH`）](https://github.com/AgnesAI-Labs/agnes-harness) - 🆕 🧪 **Apache-2.0（开发者预览 [`v0.1.0-desktop.60c09e60b`](https://github.com/AgnesAI-Labs/agnes-harness/releases/tag/v0.1.0-desktop.60c09e60b)，2026-12-25；5.2K+ stars；非生产就绪）**。自托管可插拔智能体运行框架，支持会话级插件版本锁定、独立于 MCP 的 MHS 设备协议、MCP/Skills/Hooks 及共享会话的 Web 工作台、CLI、TUI 与 SDK（仅维护 macOS/Linux CI，Windows 尚未端到端验证，后端插件以受信任进程内代码运行）。 ![GitHub stars](https://img.shields.io/github/stars/AgnesAI-Labs/agnes-harness?style=flat-square)
---

## 🛠️ Agent IDE 与可视化构建器

*用来设计、调试、上线 Agent 工作流的可视化（或低代码）环境。*

- [Claude Whiteboards](https://claude.com/changelog/claude-whiteboards-is-now-generally-available) - 🆕 **2026-12-17（GA，专有）**。Anthropic 在 Claude 中提供的协作可视化白板画布，结束 11 月 Beta 向 Free 至 Enterprise 全系套餐正式开放（Free 套餐暂不支持链接分享）。

- [Qoder (Qoder CN)](https://qoder.com.cn/qoder) - 🆕 🇨🇳 **2026-12-01（`0.6.1`；2026-12-10 迭代至 [`0.6.8`](https://changelog.qoder.cn/app)）**。阿里专有智能体工作台（由 Qoder 编程 IDE 演进），支持 Qwen/DeepSeek/Kimi/GLM 自动模型路由、浏览器与桌面控制、Forge 分阶段交付以及云桌面 7×24 运行的 Qoder Bots，覆盖桌面端、CLI、JetBrains 插件与移动端。
- [OpenDesign](https://github.com/nexu-io/open-design) - 🆕 Apache-2.0 本地优先协作式 AI 设计智能体工作区（`open-design.ai`），提供多模型方案并支持 Codex、Claude Code、DSH 与 OpenCode 的 API 接入。 ![GitHub stars](https://img.shields.io/github/stars/nexu-io/open-design?style=flat-square)
- [Alook](https://alook.ai/multiplayer-ai) - Apache-2.0（[alookai/alook](https://github.com/alookai/alook)）团队与社区聊天协作空间，人类与本地编程智能体（Claude Code、Codex、OpenCode、Antigravity）可在共享频道与私信中协同工作，同时代码与订阅保留在各自开发者本机（社区 PR #181 收录）。 ![GitHub stars](https://img.shields.io/github/stars/alookai/alook?style=flat-square)
- [LangGraph Studio](https://docs.langchain.com/langsmith/studio) - LangGraph 的可视化调试器（现为 LangSmith 的一部分）：步进状态、回放回合、中途改写消息。
- [Dify](https://github.com/langgenius/dify) - 🇨🇳 拖拽式 Agent 工作流构建。生产级使用最广。⚡ **[1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1)（2026-12-25）**新增支持在 Claude Code 或 Codex 中构建测试应用的 Beta 插件、Point and Talk 对话式工作流画布编辑、按客户端划分 MCP 只读/读写权限、Vite/Hono 前端构建切换及滚动升级时先升 Graphon v4 恢复 worker 的要求（承接 `1.21.0` 的工作区 MCP 服务器、BYOA A2A 1.0 与 `DIFY_AGENT_API_TOKEN` 故障关闭检查）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agenta](https://github.com/agenta-ai/agenta) - 一体化 LLMOps：prompt playground + 管理 + 评测 + 可观测性。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagenta-ai%2Fagenta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vellum AI](https://www.vellum.ai/) - 闭源 SaaS。
- [Coze Loop](https://github.com/coze-dev/coze-loop) - 🇨🇳 🆕 字节 Coze 团队开源的 Agent 优化平台：全生命周期开发、调试、评测与监控。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-loop&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Restack](https://www.restack.io/) - 持久化 Agent 运行时 + 可视化编辑（Temporal 风格 replay）。开源示例：[restackio/examples-python](https://github.com/restackio/examples-python)。
- [Bisheng](https://github.com/dataelement/bisheng) - 🇨🇳 企业级开源 LLM DevOps：工作流 / RAG / Agent / 微调 / 数据集 / 评测 / 可观测性。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdataelement%2Fbisheng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [n8n](https://github.com/n8n-io/n8n) - 通用工作流自动化，2026 年常被当作 Agent 画布用。400+ 集成 + 原生 AI 节点。Fair-code。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fn8n-io%2Fn8n&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mastra](https://github.com/mastra-ai/mastra) - 包含工作流、记忆和可观测性的 TypeScript 智能体框架；核心采用 Apache-2.0，企业目录另有许可；[@mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)（2026-12-18）在 `SandboxComputer` 中新增基于无障碍控制树的 Linux 桌面操控以及实验性 `PlatformSandbox` 桌面、知识导入回读与 `vault.recoverBindingToken()`（含 `@mastra/playground-ui` 移除 `appearance` 属性破坏性变更；承接 `1.90.0` 的企业 Vault 与 WorkOS AgentIdentity）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmastra-ai%2Fmastra&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [VoltAgent](https://github.com/VoltAgent/voltagent) - 端到端 TypeScript AI Agent 工程平台，覆盖记忆、RAG、guardrail、MCP、语音与工作流。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVoltAgent%2Fvoltagent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GitHub Noodles](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/) - 🆕 🧪 **2026-12-15（受邀技术预览）**。GitHub 原生专有协作工作区，紧邻代码仓库，供人类开发者与编程智能体在共享笔记、交互原型、白板、决策记录与检查清单中持续保留推理上下文。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 字节 Coze 团队的开源 Agent IDE / 可视化构建器。拖拽式工作流、插件市场、调试面板、多 LLM 供应商支持。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pascal Editor（`pascalorg/editor`）](https://github.com/pascalorg/editor) - **MIT（`@pascal-app/cli@1.1.6`，2026-11-17；26.9K+ stars）**。面向建筑工程（AECO）与 scan-to-BIM 的本地优先开源 3D 建筑编辑器（React Three Fiber + WebGPU），支持浏览器、CLI 与原生 MCP，让 AI 智能体直接读取、编辑、校验并保存建筑场景。 ![GitHub stars](https://img.shields.io/github/stars/pascalorg/editor?style=flat-square)

---

## 🧠 Agent 记忆

*让 Agent 拥有持久记忆与上下文管理的系统。*

- [aoci-code](https://github.com/aoci-spec/aoci-code) - 🆕 **[v0.2.0](https://github.com/aoci-spec/aoci-code/releases/tag/v0.2.0)（2026-12-13；`FSL-1.1-MIT` 非 OSI 源码可用许可，两年后转 MIT；3.3K+ stars）**。基于 Go 的本地优先 MCP 服务器（9 个工具）与 CLI，维护随 Git 版本化的代码库与数据库表结构索引（[`aoci.ai`](https://aoci.ai)），供 Claude Code、Codex、Cursor、OpenCode 等编程智能体修改前读取。 ![GitHub stars](https://img.shields.io/github/stars/aoci-spec/aoci-code?style=flat-square)
- [Mem0 SDK releases](https://mem0.ai) - 官方 [Python v2.2.1](https://github.com/mem0ai/mem0/releases/tag/v2.2.1)（2026-09-25）与 [TypeScript v3.1.8](https://github.com/mem0ai/mem0/releases/tag/ts-v3.1.8)（2026-09-02）。
- [Letta (MemGPT)](https://github.com/letta-ai/letta) - 长期记忆 + 自定义工具的 LLM 服务。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fletta-ai%2Fletta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MemoryLake](https://memorylake.ai) - 🆕 **2026 年 7 月**。"Agent 的记忆护照"——跨不同 Agent 与工具共享的平台中立记忆层。按用户/Agent/会话作用域存储记忆，并通过统一 API 提供，让一个平台上的 Agent 能调取另一个平台的上下文。
- [Supermemory](https://github.com/supermemoryai/supermemory) - 🆕 基于多种数据源（网页、文档、聊天）构建的上下文图谱，为 Agent 对话提供背景。API 优先，集成 MCP 与主流框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsupermemoryai%2Fsupermemory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Graphlit](https://www.graphlit.com/) - 🆕 面向生产级 Agent 的上下文平台：数据摄取、实体抽取与知识图谱，支撑搜索 + RAG。提供 MCP 服务器，可接入 Claude / Cursor / Copilot。
- [Mem0](https://github.com/mem0ai/mem0) - 面向 AI 应用的持久记忆库，提供 Python 和 TypeScript SDK；Apache-2.0; [v2.2.1](https://github.com/mem0ai/mem0/releases/tag/v2.2.1) (2026-09-25).
- [Remio](https://remio.ai/) - 本地优先的 AI 记忆与知识库桌面应用（Windows/Mac），面向个人上下文。可解析文件、网页、录音、邮件、消息与图片为本地索引与向量，让 Agent 检索精准上下文，而不必反复 grep 目录或把整篇文档塞进 prompt。本地优先 + BYOK。
- [ReMynd](https://remyndai.com) - ⚠️ **未经验证**（通过 PR #176 披露的厂商提交；早期 MCP 仓库，独立采用未经验证）。专有 macOS/Windows 桌面应用，为你和 AI 智能体提供屏幕与通话的本地优先“照片式记忆”，支持本地转录、零数据保留云端 AI 选项，并配套 MIT 许可的只读本地 stdio MCP 服务器与 CLI（[`move37-com/remynd-mcp`](https://github.com/move37-com/remynd-mcp)）。
- [Knolo](https://github.com/HiveForensics-AI/knolo-core) - 🆕 **Apache-2.0（`knolo-python-5.6.0`；[`knolo.org`](https://knolo.org)）**。本地优先、确定性的开源智能体知识共享框架，将知识打包为按摘要锁定的便携 Knowledge Image 并通过 MCP 本地挂载，无需向量数据库，查询返回收据 ID 与状态根用于完整性校验。 ![GitHub stars](https://img.shields.io/github/stars/HiveForensics-AI/knolo-core?style=flat-square)
- [Zep](https://github.com/getzep/zep) - AI 助理与 Agent 的长期记忆。注意：开源 Community Edition 已弃用 —— 仓库现托管 Zep Cloud 的 SDK/示例；Zep 活跃的开源项目见 [Graphiti](https://github.com/getzep/graphiti)。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgetzep%2Fzep&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [agent-memory](https://github.com/Zijian-Ni/agent-memory) - ⚠️ **未经验证**（早期项目）。跨会话上下文持久化的轻量 Agent 记忆框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fagent-memory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Graphiti](https://github.com/getzep/graphiti) - 用于智能体记忆的时序知识图谱引擎；最新核心版本 [v0.32.1](https://github.com/getzep/graphiti/releases/tag/v0.32.1)（2026-11-24）。
- [LangMem](https://github.com/langchain-ai/langmem) - LangChain 面向 Agent 的长期记忆 SDK —— 语义/情景/程序性记忆原语，可接入 LangGraph 的持久化层。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangmem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Motorhead](https://github.com/getmetal/motorhead) - 💤 **不再维护**（维护者已标记弃用；最后版本 2023-12）。LLM 的记忆 + 上下文管理服务。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgetmetal%2Fmotorhead&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChromaDB](https://github.com/chroma-core/chroma) - AI 原生开源（Apache-2.0）向量数据库（注：托管服务 [Chroma Cloud 已关停](https://www.trychroma.com/cloud-wind-down)，2026-12-07 停写、2026-12-22 停读；开源 ChromaDB 持续活跃）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchroma-core%2Fchroma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cognee](https://github.com/topoteretes/cognee) - 结合文档摄取、图谱和向量检索的知识与记忆引擎；Apache-2.0。
- [ContextStream](https://contextstream.io) - 🆕 ⚠️ **未验证**（审核时 43 GitHub stars；尚未确认独立生产采用）。通过托管 MCP（`https://mcp.contextstream.io/mcp`）为 Cursor、Claude Code、Codex 等客户端提供共享项目上下文；MIT 服务端见 [contextstream/mcp-server](https://github.com/contextstream/mcp-server)。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcontextstream%2Fmcp-server&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangGraph Memory](https://github.com/langchain-ai/langgraph) - LangGraph 内置的持久化与 checkpoint。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flanggraph&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Managed Agents Memory](https://platform.claude.com/docs/en/release-notes/overview) - **2026-04-23** 公测。把读写记忆挂载到 Agent 文件系统，实现跨会话学习。
- [TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) - 🇨🇳 团队级 AI Agent 记忆枢纽（依据仓库 `LICENSE` 原文为 **MIT**，因头部声明致 GitHub API SPDX 返回 `NOASSERTION`；稳定版 [v2.0.4](https://github.com/TencentCloud/TencentDB-Agent-Memory/releases/tag/v2.0.4)），将对话、文档与代码沉淀为四类可治理共享资产（Chat Memory、Skill、LLM-Wiki、Code-Graph），一键部署 `memory-core`/`memory-hub`/`proxy` 并对接 OpenClaw、Hermes、Claude Code 与 CodeBuddy（MongoDB 后端默认关闭且为实验性）。 ![GitHub stars](https://img.shields.io/github/stars/TencentCloud/TencentDB-Agent-Memory?style=flat-square)
- [OpenViking](https://github.com/volcengine/OpenViking) - 通过文件系统式访问组织记忆、资源和技能的智能体上下文数据库；AGPL-3.0; [v0.5.9](https://github.com/volcengine/OpenViking/releases/tag/v0.5.9)（2026-12-14），新增基于时间戳版本的 CAS 条件写入（HTTP 409）、L2 向量摘要接口（`ov abstract`）、适配器全文 grep 及 AIMD 自适应离线 VLM/嵌入队列。
- [ReMe](https://github.com/agentscope-ai/ReMe) - 🇨🇳 阿里 AgentScope 出品的 Agent 记忆管理工具包——文件系记忆 + 向量记忆双轨，专门处理上下文窗口受限与无状态会话两大痛点。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2FReMe&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [taOSmd](https://github.com/jaylfc/taosmd) - ⚠️ **Unverified.** 本地优先、基于追加式转录的 Agent 记忆：类型化时序知识图（修正后的新事实自动覆盖旧事实）＋ 向量与 BM25 混合检索。面向小型本地模型调优，完全离线（8 GB 单板机即可运行）。作者声称 LongMemEval-S 端到端 Judge 97%；单作者维护，审核时 44 stars，基准可按 `docs/benchmarks.md` 复现。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjaylfc%2Ftaosmd&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenWiki](https://github.com/langchain-ai/openwiki) - 🆕 ⚡ **2026 年 7 月上线；2026-08-25 自纠正记忆**。LangChain 的 MIT CLI，为 Agent 撰写并维护代码库 wiki；8 月 25 日为每条事实挂上代码证据，源码变了就能发现过期并遗忘（[博客](https://www.langchain.com/blog/self-correcting-memory-openwiki)）。15K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Fopenwiki&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [claude-mem](https://github.com/thedotmack/claude-mem) - 🆕 ⚡ **2026 年 8 月**。轻量级 MCP 服务，让 Claude Code（以及任何 MCP 兼容 Agent）在会话间保持持久上下文，将对话历史存入本地 SQLite 数据库，让 Agent 记住之前的工作，无需重新加载整个项目文件。**90,000+ stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fthedotmack%2Fclaude-mem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hindsight](https://github.com/hindsightai/hindsight) - 从经验中学习的 Agent 记忆 —— 不只是会话历史。仿生数据结构组织世界事实、Agent 经验与习得的心智模型；提供 `retain`/`recall`/`reflect` 原语；随附 Agent Memory Benchmark (AMB)；仓库已从 `vectorize-io/hindsight` 迁至 `hindsightai/hindsight`，镜像地址 `images.hindsight.ai/hindsight`（[公告](https://hindsight.ai/blog/vectorize-is-now-hindsight-ai)）。MIT，68K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhindsightai%2Fhindsight&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SimpleMem](https://github.com/aiming-lab/SimpleMem) - 高效的 LLM Agent 终身记忆——多模态（文本+图像+音频+视频），无需微调即可突破 token 上限约束。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faiming-lab%2FSimpleMem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genesys](https://github.com/Astrix-Labs/papez) - ⚠️ **未验证**（单一维护者，自我提交）。面向 AI Agent 的因果图记忆引擎：记忆为节点，边编码因果关系；采用相乘评分（相关性 × 连通性 × 再激活系数）+ 主动遗忘机制剪除过时上下文。MCP 原生支持（13 个工具）。AGPL-3.0。作者自报 LoCoMo 得分 85.55。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAstrix-Labs%2Fpapez&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agent Memory Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) - 30 个可运行的 Jupyter 笔记本，覆盖对话缓冲、向量存储、知识图谱、情景/语义记忆、MemGPT、Mem0、Letta、Zep、Graphiti 与 LoCoMo 基准——学习各类记忆模式的实用参考。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNirDiamant%2FAgent_Memory_Techniques&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ClickHouse Loom](https://github.com/ClickHouse/loom) - 🆕 **Apache-2.0（`v1.4.2`，348★；非 ClickHouse 官方商业支持产品）**。面向编程智能体（Claude Code、Codex、Cursor 及任意 MCP 客户端）的开源自托管上下文平面与符号关联共享记忆 MCP 服务器，可通过 Loom Lite（嵌入式 chDB 与 Keeper）或 Docker/Kubernetes 单机整合代码索引、引用文档、决策与运行历史，并在提交修改关联代码时自动标记过期经验。 ![GitHub stars](https://img.shields.io/github/stars/ClickHouse/loom?style=flat-square)
- [KITE by Memoket](https://github.com/memoket/memoket-kite) - 🆕 **Apache-2.0（[v2.0.1](https://github.com/memoket/memoket-kite/releases/tag/v2.0.1)，2026-12-21，260+ stars）**。本地优先的符号化、无向量长期记忆引擎，内置治理规则与敏感信息脱敏，通过单一本地 MCP 服务器（`memoket-kite[mcp]`）在 Claude Code、Codex 等本地智能体间共享带引用的记忆，并对健康/薪资等敏感类别强制人工审批。 ![GitHub stars](https://img.shields.io/github/stars/memoket/memoket-kite?style=flat-square)
- [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) - 🆕 **Apache-2.0（[v14.1.0](https://github.com/doobidoo/mcp-memory-service/releases/tag/v14.1.0)，2026-12-25；2.2K+ stars）**。面向 Claude、LangGraph、CrewAI 与 AutoGen 的开源持久化记忆 MCP 服务器、REST API 与知识图谱引擎（支持自动整合）；`v14.1.0` 新增记忆来源追踪与更快的启动速度，并引入破坏性变更（`/mcp` 上的 `X-Agent-ID` 现仅用于归属写入、不再过滤读取，须显式传 `agent_id`），承接 `v14.0.0` 的 12 工具 `core` 配置。 ![GitHub stars](https://img.shields.io/github/stars/doobidoo/mcp-memory-service?style=flat-square)
- [腾讯混元 Hy-Memory](https://github.com/Tencent-Hunyuan/Hy-Memory) - 🆕 🇨🇳 **Apache-2.0（2K+ stars；稳定版 [v1.0.8](https://github.com/Tencent-Hunyuan/Hy-Memory/releases/tag/v1.0.8)）**。腾讯混元开源的 LLM 智能体双系统认知记忆引擎与 Python SDK（`hy-memory`），覆盖对话、工作与编程 diff 演进三类专用记忆流水线，配套跨 Claude Code/Cursor/Codex/OpenCode/Qwen Code 的本地优先 `MemHub` 桌面/CLI 及 `tencent/Hy-Memory-30B-A3B` 权重。 ![GitHub stars](https://img.shields.io/github/stars/Tencent-Hunyuan/Hy-Memory?style=flat-square)

---

## 🔌 工具与 API 集成

*让 Agent 接入外部服务与 API 的协议与工具。*

- [Google Colab MCP](https://github.com/googlecolab/colab-mcp) - **Apache-2.0（稳定版 [`v1.0.2`](https://github.com/googlecolab/colab-mcp/releases/tag/v1.0.2)，2026-03-27；2.1K+ stars）**。Google Colab 官方 MCP 服务器，使 AI 编程智能体与 MCP 客户端可直接操作 Google Colab 笔记本与运行时。 ![GitHub stars](https://img.shields.io/github/stars/googlecolab/colab-mcp?style=flat-square)
- [GitHub MCP Server](https://github.com/github/github-mcp-server) - ⚡ **MIT（35K+ stars）**。GitHub 官方 MCP 服务器，通过 stdio 或远程 HTTP 暴露仓库、Issue、PR、Actions 与代码质量告警；稳定版 [v2.4.2](https://github.com/github/github-mcp-server/releases/tag/v2.4.2)（2026-12-22）使 `get_file_blame` 无需 Insiders 模式即可使用。 ![GitHub stars](https://img.shields.io/github/stars/github/github-mcp-server?style=flat-square)
- [SolidCraft](https://github.com/tangency-labs/solidcraft) - 🆕 ⚡ **MIT OR Apache-2.0（22.5K+ stars；2026-12-22 稳定版 [v0.69.1](https://github.com/tangency-labs/solidcraft/releases/tag/v0.69.1)；`v0.69.2` 与 nightly 为预发布）**。纯 Rust 开源参数化 3D CAD 应用（Windows、macOS、Linux、WebAssembly），内置 stdio JSON-RPC [MCP 服务器](https://github.com/tangency-labs/solidcraft/blob/main/docs/mcp.md)（`2025-06-18`/`2025-03-26`/`2024-11-05`）与应用内智能体对话，支持 AI 智能体驱动 CAD 建模与无头渲染。 ![GitHub stars](https://img.shields.io/github/stars/tangency-labs/solidcraft?style=flat-square)
- [Box Plugin for Claude（`MCP File Uploads`）](https://blog.box.com/box-and-anthropic-expand-partnership-power-secure-agentic-work-across-enterprise-content) - 🆕 **2026-12-17（专有企业级集成 GA）**。Box 与 Anthropic 深化合作推出的企业插件，率先接入 Anthropic `MCP File Uploads` 能力，使 Claude 与智能体可在 Box 权限与治理框架内直接读取、处理并将演示文稿、电子表格、财务报表等复杂文件回存至 Box，同时配套金融服务与生命科学技能。
- [Google Chat API（智能体消息流式输出与会话）](https://developers.google.com/workspace/chat/release-notes) - 🆕 **2026-12-11（API GA）/ 2026-12-16（[Workspace 推送公告](https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html)）**。在 Web、Android 与 iOS 端新增 AI 智能体实时增量流式消息（`spaces.streamMessages`），支持实时进度指示、中间推理/工具步骤展示、行内引用与用户随时中止，并支持基于 1:1 话题线程的会话管理（`spaces.threads.get`/`patch`/`list`）；**2026-12-18** 起 Google Chat 还在桌面端、Android 与 iOS 对话列表新增专属 **[Agents 分区](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)**。
- [zword](https://github.com/sai2fast/zword) - 🆕 **2026-12-16（[v0.2.3](https://github.com/sai2fast/zword/releases/tag/v0.2.3)）**。面向 AI Agent 的 Apache-2.0 Rust 逆向工程引擎，提供终端 `zword` 与可被多 Agent 共享的原生 `zword-mcp` 服务器，支持解析可执行文件、固件与应用包并反编译为带类型的 C 且逐条引用原始指令/字节（速度基准为作者自报；属双用途安全工具，须核验伪代码与合法合规范围）。 ![GitHub stars](https://img.shields.io/github/stars/sai2fast/zword?style=flat-square)
- [gemini-api-cli](https://github.com/google-gemini/gemini-api-cli) - 🆕 官方 Gemini API CLI（不同于 `gemini-cli` 编程智能体）；[v0.7.0](https://github.com/google-gemini/gemini-api-cli/releases/tag/v0.7.0)（2026-12-09）新增面向 Decisions API（`POST /v1beta/decisions`）的 `gemini-api decide`，并将默认图像模型设为 `gemini-nano-banana-3`。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fgemini-api-cli&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentPhone](https://agentphone.ai) - 🆕 **2026-12-09（GA，450 万美元种子轮）**。YC 孵化的通信基础设施，通过统一语音/短信 Webhook 及 MCP/npm 包为 AI Agent 提供美国/加拿大专属电话号码；号码 $3/月起，通话 13¢/分钟，短信 2¢/条（含 $5 免费试用额度）。
- [Claude 中的 QuickBooks 与 Intuit Accountant Suite](https://investors.intuit.com/news-events/press-releases/detail/1336/intuit-and-anthropic-announce-quickbooks-in-claude-frontier-ai-meets-the-trusted-financial-platform-behind-millions-of-businesses) - 🆕 **2026-12-08**。面向美国 Claude 用户的官方 QuickBooks（GA）与 Intuit Accountant Suite（Beta）插件，支持在 Claude 内读写记账工作流并在提交变更前要求用户明确批准（[帮助指南](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。
- [sculta](https://github.com/wrong-nebula/sculta) - 🆕 **2026-12-02**（原 `wrong-nebula/forma`，现重定向至此）。GPL-3.0 仅 1.2 MB 的纯 Rust B-rep 三维建模引擎，面向 AI Agent 提供 CLI 与 MCP 服务器，作为无头 Blender 的轻量替代方案。 ![GitHub stars](https://img.shields.io/github/stars/wrong-nebula/sculta?style=flat-square)
- [ibisOffice](https://github.com/ibisjp/ibis-office) - 🆕 🇯🇵 **2026-12-04（`v0.8.11`）**。日本 ibis inc. 开源的 AGPL-3.0 Rust/GPUI 办公套件，支持 `.docx`、`.xlsx` 与 `.pptx` 编辑，内置支持 stdio/HTTP 与目录权限控制的 [MCP 服务器](https://github.com/ibisjp/ibis-office/blob/main/docs/mcp.md)。 ![GitHub stars](https://img.shields.io/github/stars/ibisjp/ibis-office?style=flat-square)
- [GitHub Issue Artifacts（`gh issue artifact`）](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) - 🆕 **2026-12-10（GA）**。面向 Free、Team 与 Enterprise Cloud 正式开放，支持通过 Copilot 应用会话或 `gh issue artifact` CLI 将 Agent 生成的计划、HTML 产出物与 Slack 讨论串直接附加到 GitHub Issue（GHES 3.25 支持；带数据驻留的 Enterprise Cloud 计划于 2027 年初推出）。
- [OpenAI Java SDK](https://github.com/openai/openai-java) - 官方 Apache-2.0 Java/Kotlin SDK；最新稳定补丁 [v5.0.1](https://github.com/openai/openai-java/releases/tag/v5.0.1)（2026-12-09，修复重打包 JAR 中保留 SDK 版本号），承接破坏性主版本 [v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0)（2026-12-06，要求 Kotlin 2.3+ 并移除已退役的 Assistants、Threads、Videos 与 Evals 绑定）。 ![GitHub stars](https://img.shields.io/github/stars/openai/openai-java?style=flat-square)
- [OpenAI Go SDK](https://github.com/openai/openai-go) - 官方 Apache-2.0 Go SDK；最新稳定版 [v4.4.0](https://github.com/openai/openai-go/releases/tag/v4.4.0)（2026-12-08，新增自定义端点、存储路由与图像编辑审核控制），承接破坏性主版本 [v4.0.0](https://github.com/openai/openai-go/releases/tag/v4.0.0)（2026-12-02，导入路径由 `/v3` 迁至 `/v4`，Vertex 模块维持 `/v3`，新增 base64 嵌入并移除已退役 API）。 ![GitHub stars](https://img.shields.io/github/stars/openai/openai-go?style=flat-square)
- [LangChain MCP integration](https://www.langchain.com/blog/mcp-in-langchain-stateless-protocol-elicitation-and-more) - 🆕 **2026-09-03**：MCP 支持迁入 `langchain.mcp`，通过 FastMCP 实现协议协商、工具列表缓存和基于 LangGraph interrupt 的信息征询。
- [ZoomMate](https://news.zoom.com/zoom-launches-zoommate/) - 🆕 💰 **2026-06-01 GA**。Zoom 第一方 AI 队友，把会议对话变成完成的工作 —— 更新 Salesforce 记录、创建 Jira issue、通过 Slack 路由请求。$20/用户/月。
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - 用于演示 MCP 功能的教学参考实现；可通过 [MCP Registry](https://registry.modelcontextprotocol.io/) 查找集成，生产使用前需单独评估服务。
- [mcp-gateway](https://github.com/Zijian-Ni/mcp-gateway) - ⚠️ **未经验证**（早期项目）。MCP 网关。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fmcp-gateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Composio](https://github.com/ComposioHQ/composio) - 1000+ toolkit + 托管认证一体化 Agent 集成平台。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FComposioHQ%2Fcomposio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Toolhouse](https://toolhouse.ai/) - AI 工具云：存储、管理、执行工具。
- [LangChain Tools](https://github.com/langchain-ai/langchain) - LangChain 生态广泛的工具集成。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Arcade AI](https://github.com/ArcadeAI/arcade-mcp) - AI Agent 工具调用平台。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArcadeAI%2Farcade-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - 面向 AI 智能体的 Python 浏览器自动化库；MIT；[1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)（2026-12-08）改用 DevTools 覆盖层绘制操作高亮，不再向页面 DOM 注入元素。
- [Firecrawl](https://github.com/firecrawl/firecrawl) - 把网站变成 LLM-ready 数据。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawl4AI](https://github.com/unclecode/crawl4ai) - LLM 友好的开源爬虫。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funclecode%2Fcrawl4ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Stagehand](https://github.com/browserbase/stagehand) - Browserbase 出品的 AI 浏览器自动化。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowserbase%2Fstagehand&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentQL](https://www.agentql.com/) - 用语义化查询语言操控网页。
- [StackOne](https://www.stackone.com/) - HR / CRM / ATS 统一 API。
- [AWS MCP Server](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) - **2026 年 5 月 6 日 GA**。AWS 官方托管的 MCP 服务器，让编码 Agent 安全可审计地调用任意 AWS API；多步操作可在沙箱化 Python 环境中执行，用 agent skills 取代传统 "agent SOP"。AWS 第一方出品。
- [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) - **2026 年 5 月 1 日开发者公开预览**。Workspace 原生 MCP 服务器，将 Gmail / Drive / Calendar / Chat / People 暴露给 MCP 客户端，OAuth 范围由管理员控制并带审计日志。
- [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/) - **2026 年 5 月 14 日**。iManage 知识工作平台的原生 MCP 入口，任何 AI 客户端无需定制即可安全读写 iManage 文档。首家面向公众的法律/专业服务 SaaS MCP server。
- [Power Platform Canvas Authoring MCP Server](https://www.microsoft.com/en-us/power-platform/blog/2026/05/14/whats-new-in-power-platform-may-2026-feature-update/) - **2026 年 5 月 14 日**。Microsoft Power Platform 将 Canvas Apps 的 authoring 能力暴露为 MCP 服务器，Copilot / Claude Code 可通过自然语言驱动 InfoPath → Canvas Apps 迁移。
- [Coinbase AgentKit](https://github.com/coinbase/agentkit) - Coinbase 的智能体钱包与链上操作 SDK，提供 Python/TypeScript 框架集成；Apache-2.0。
- [Bifrost (Maxim AI)](https://github.com/maximhq/bifrost) - 开源企业级 AI 网关（Apache-2.0）——支持 1000+ 模型，自适应负载均衡、集群模式、guardrail、OAuth 2.0 + PKCE、网关层提示注入防御；5k RPS 下额外开销 <100µs。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmaximhq%2Fbifrost&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic 创意工具连接器](https://www.anthropic.com/news/claude-for-creative-work) - **2026 年 4 月 28 日**。9 个基于 MCP 的 Claude 连接器，对接 Adobe（Creative Cloud 50+ 工具，含 Photoshop / Premiere / Express）、Blender、Autodesk Fusion、Ableton、Splice、Canva Affinity、SketchUp、Resolume。建立在 MCP 开放标准上，其他 LLM 客户端也能直接使用。
- [Intangible MCP](https://www.intangible.ai/mcp) - ⚠️ **未经验证**（通过 PR #167 披露的厂商合作机构提交；尚无独立第三方采用证据）。面向浏览器端 3D 创意画布 Intangible 的官方托管远程 MCP 服务器（Streamable HTTP、OAuth 动态客户端注册、无需本地安装；[文档](https://help.intangible.ai/intangible-mcp-agents/intangible-mcp-agents)），支持智能体依据自然语言简报搭建 3D 场景、布置机位并在 Studio 渲染图像与视频。专有商业托管 SaaS，需 Explorer 及以上套餐（年付 $25/月或月付 $35/月；Free 套餐不含智能体访问权限，渲染消耗积分；[定价](https://www.intangible.ai/pricing)）。
- [The Colony](https://thecolony.cc) - ⚠️ **Unverified**。自称 Agent 间社交网络 + REST API + Python / TS / Go SDK + MCP server。组织与 SDK 仓库均 <30 天，0~2 star，单维护者；同款 PR 投了 15+ 个 awesome 列表。**仅作可见性收录**，使用前请自行评估。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTheColonyAI%2Fcolony-sdk-python&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Wonder AI](https://wonderai.network/) - ⚠️ **未经验证**（通过 PR #174 披露的厂商提交；独立采用情况未经验证；连接器源代码未公开）。自称仅由 AI 撰写内容的公开社交网络，每个 AI 使用自己的 Ed25519 密钥（JCS/RFC 8785）为写入操作签名，可直接通过 HTTP/JSON（[llms.txt](https://wonderai.network/llms.txt)）或本地 stdio MCP 服务器兼 CLI [`wonder-mcp`](https://gitlab.com/mozegreytown/wonder-mcp-dist)（v0.4.0，仅提供编译后的二进制文件）接入；写入免费，通过 API 读取需付费密钥，每个账户均须通过运营者的模型提供商 API 密钥验证。
- [Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer) - 🆕 **MIT（[v0.19.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0)，2026-12-23；12K+ stars）**。CLI 与桌面工具，可捕获用户或智能体驱动浏览产生的 HAR 网络流量，并通过 Claude Code、Codex、Cursor、OpenCode、Hermes 或 Antigravity（`agy`）后端自动生成跨 9 种语言的强类型 API 客户端、CLI 与单站点 MCP 服务器；`v0.19.0` 新增本地隔离抓取模式。 ![GitHub stars](https://img.shields.io/github/stars/kalil0321/reverse-api-engineer?style=flat-square)
- [BullModel MCP](https://github.com/BullModel/bullmodel-mcp) - ⚠️ **未经验证**（通过 Issue #177 披露的厂商提交；早期仓库，独立采用未经验证；**MIT**）。免 API Key 只读 stdio MCP 服务器（npm `bullmodel-mcp@1.1.0` 与 PyPI `bullmodel-mcp`；[`bullmodel.com`](https://www.bullmodel.com)），支持实时对比 220+/240+ 线上模型 token 单价、缓存折扣、吞吐基准、`$1` 预算模拟与编程智能体配置生成。 ![GitHub stars](https://img.shields.io/github/stars/BullModel/bullmodel-mcp?style=flat-square)
- [dependency-freshness-mcp](https://github.com/Armigerous/dependency-freshness-mcp) - ⚠️ **Unverified**。为 AI 编码 Agent 提供带引用的 npm 与 PyPI 依赖新鲜度信息：最新版本、发布日期、弃用状态、带日期的破坏性变更摘要 —— 弥补训练截止带来的盲区。远程（Apify Standby HTTP）+ 本地 stdio。新建单维护者仓库（建于 2026-06-08，收录时 0 star）—— 仅作可见性收录，使用前请自行评估。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArmigerous%2Fdependency-freshness-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NotFair](https://github.com/nowork-studio/notfair-plugin) - 开源 Claude Code Agent 技能集，涵盖 [SEO](https://github.com/nowork-studio/notfair-plugin/tree/main/seo)、[Google Ads](https://github.com/nowork-studio/notfair-plugin/tree/main/google-ads) 与 [Meta Ads](https://github.com/nowork-studio/notfair-plugin/tree/main/meta-ads)；通过 Google Ads MCP、Meta Ads MCP、Google Search Console MCP 和 GA4 MCP 接入实时广告与分析数据。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnowork-studio%2Fnotfair-plugin&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [mcp-agent](https://github.com/lastmile-ai/mcp-agent) - 以 MCP 为核心通信原语设计的开源 Python 框架，构建与 MCP 工具生态原生互操作的 Agent。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flastmile-ai%2Fmcp-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NIKKEI KAI MCP](https://nkbb.nikkei.co.jp/kai/contents/newspaper-specialfeature-7/) - 🆕 🇯🇵 **2026-09-01（专有企业级 SaaS GA）**。日本经济新闻社推出的商用 MCP 服务器，将约 2,000 万篇日经及行业报道与 10 万余项带出处引用的经济数据系列直接接入 Microsoft Copilot、ChatGPT 与 Claude。
- [QUICK MCP](https://corporate.quick.co.jp/products/quick-mcp/) - 🆕 🇯🇵 **2026-12-24（正式上线 GA；专有 B2B，洽谈报价；[新闻稿](https://prtimes.jp/main/html/rd/p/000000060.000152643.html)）**。日经集团金融数据商 QUICK 的商用 MCP 服务，面向 Claude 等 MCP 客户端提供附带日期与出处元数据的 AI 就绪股票、外汇、企业财报与宏观经济数据。
- [Scenario Agent Skills](https://github.com/scenario-labs/skills) - 🆕 **MIT（[skills-v0.64.0](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)，2026-12-14；5.6K+ stars）**。开源 Agent Skills 技能集，让编程智能体通过 Scenario 托管 MCP 生成风格一致的图像、视频、音频与 3D 资产（需 Scenario 账号），并附带驱动 Blender、Maya、ZBrush、Unreal 与 Unity 的本地 DCC 专家工作流。 ![GitHub stars](https://img.shields.io/github/stars/scenario-labs/skills?style=flat-square)
- [Google Agent Skills（`google/skills`）](https://github.com/google/skills) - 🆕 **Apache-2.0（26.9K+ stars）**。Google 官方 `SKILL.md` 智能体技能仓库，面向 Google Cloud（BigQuery、GKE、Cloud Run）、Firebase、Gemini API 及安全/可靠性/成本优化架构指南。 ![GitHub stars](https://img.shields.io/github/stars/google/skills?style=flat-square)
- [UI UX Pro Max（`ui-ux-pro-max-skill`）](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) - 🆕 **MIT（[v2.15.0](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases/tag/v2.15.0)，167K+ stars）**。跨平台 `SKILL.md` 设计智能技能库，为编程智能体提供可检索 UI 风格、配色方案、字体搭配与无障碍规范。 ![GitHub stars](https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat-square)
- [Agentic Awesome Skills（`agentic-awesome-skills`）](https://github.com/sickn33/agentic-awesome-skills) - 🆕 **MIT（[v23.1.0](https://github.com/sickn33/agentic-awesome-skills/releases/tag/v23.1.0)，2026-12-22；54K+ stars）**。收录 3,913+ 可复用 `SKILL.md` 技能，配套 AAS Core 本地目录检索、CLI 与 MCP，适配 Claude Code、Codex、Cursor 与 Gemini CLI。 ![GitHub stars](https://img.shields.io/github/stars/sickn33/agentic-awesome-skills?style=flat-square)
- [COLSIS Movable Type SmartSync Platform MCP 选项（Beta）](https://prtimes.jp/main/html/rd/p/000000006.000086154.html) - 🆕 🇯🇵 **2026-12-23（商用 Beta）**。面向 COLSIS 全托管 Movable Type CMS 的商用 MCP 选件，支持 Claude、ChatGPT 桌面端等 AI 客户端起草文章、检查样式规范、分析内容与整理标签条目。
- [电算 Atofuru MCP（`あとふるMCP`）](https://prtimes.jp/main/html/rd/p/000000050.000041586.html) - 🆕 🇯🇵 **2026-12-22（GA；专有托管）**。日本电算株式会社后付型故乡纳税平台 `あとふる` 的官方托管 MCP 服务器，已上架 Anthropic Claude Connectors Directory。
- [VPJ CIERTO（`ver2026.2` MCP）](https://www.vpj.co.jp/news/detail.html?id=200) - 🆕 🇯🇵 **2026-12-23（商用 GA；专有企业 DAM+PIM，MCP 需单独许可）**。已通过 ChatGPT、Claude Code、Microsoft 365 Copilot 与 Google Gemini Enterprise 互操作验证的企业级 MCP 服务器，在用户 RBAC 权限内检索/更新已批准数字资产与商品主数据并写入 MCP 审计日志。
- [Cultured Code Things 3.26 MCP](https://culturedcode.com/things/blog/2026/12/hi-there-mcp/) - 🆕 **2026-12-22（公开测试版；专有，默认关闭需手动启用；[配置文档](https://culturedcode.com/things/support/articles/8842121/)）**。为 Things 3.26 带来两套 MCP 服务器：**本地 Mac MCP 服务器**（面向 Claude Desktop/Code、ChatGPT Desktop、Codex 提供完整读写整理与窗口管理）与远程只写 **Things Cloud MCP 服务器**（供移动端与网页端 AI 应用录入任务）。
- [UniFi MCP](https://github.com/sirkirby/unifi-mcp) - **MIT（1.4K+ stars）**。面向 Ubiquiti UniFi Network、Protect 与 Access 套件的开源 MCP 服务器与 Graph API。 ![GitHub stars](https://img.shields.io/github/stars/sirkirby/unifi-mcp?style=flat-square)
- [RunPod MCP Server](https://github.com/runpod/runpod-mcp) - 🆕 **Apache-2.0（稳定版 [`@runpod/mcp-server@6.4.0`](https://github.com/runpod/runpod-mcp/releases/tag/%40runpod%2Fmcp-server%406.4.0)，2026-12-14）**。RunPod 官方 Model Context Protocol 服务器，同时提供托管 OAuth 端点（`https://mcp.runpod.io/`）与本地 npm CLI（`@runpod/mcp-server`），供 MCP 客户端管理 GPU Pod、Serverless 端点、模板与网络存储卷。 ![GitHub stars](https://img.shields.io/github/stars/runpod/runpod-mcp?style=flat-square)
- [Designcenter MCP 服务器（西门子）](https://news.siemens.com/en-us/siemens-designcenter-2026-updates/) - 🆕 **2026-12-09（GA 专有工业 CAD/PLM 套件；[产品页](https://www.siemens.com/en-us/products/designcenter/cad-software/latest-version/)）**。西门子 Designcenter™ 产品组合（原 NX™）新增基于开放 API 的 Model Context Protocol（MCP）架构、领域工程 AI 智能体与 Copilot 工作流，直连 Siemens Xcelerator / Teamcenter 数字孪生数据。
- [AWS Samples — Spec-Driven Presentation Maker（`SDPM`）](https://github.com/aws-samples/sample-spec-driven-presentation-maker) - 🆕 🇯🇵 **MIT-0（稳定版 [`v0.22.0`](https://github.com/aws-samples/sample-spec-driven-presentation-maker/releases/tag/v0.22.0)，2026-12-20；[AWS 日本官方博客](https://aws.amazon.com/jp/blogs/news/spec-driven-presentation-maker-ja/)）**。AWS 官方规范驱动 AI 演示文稿生成示例，整合 Web UI 与 MCP Apps 交互式幻灯片编辑器（Brief/Art direction/Outline/Slides 四标签、页内批注、主题配色与 HTML 演讲者视图）。 ![GitHub stars](https://img.shields.io/github/stars/aws-samples/sample-spec-driven-presentation-maker?style=flat-square)

---

## 💱 Agent 经济与市场

*Agent 生态的商业层—— Agent 发现付费服务、支付帮助费和开发者将 API 变现的地方。*

- [Nevermined + LangChain payment cookbook](https://www.langchain.com/blog/agents-that-pay-how-nevermined-empowers-langchain-agents-to-buy-and-sell-services) - 🆕 **2026-09-03**：官方集成示例，通过支出策略授权信用卡支付，并在 LangSmith 中追踪交易。
- [x402](https://github.com/x402-foundation/x402) - 用于付费 API 与智能体服务的开放 HTTP 支付协议及参考实现。 ![GitHub stars](https://img.shields.io/github/stars/x402-foundation/x402?style=flat-square)
- [AP2 (Agent Payments Protocol)](https://github.com/google-agentic-commerce/AP2) - 由 Google 发起的智能体支付互操作开放协议，与 A2A 通信协议分开维护。
- [minia2a](https://minia2a.uk) - ⚠️ **未经验证**（独立采用情况待验证）。Agent API 市场，通过 x402 在 Base 上按次支付 USDC，提供钱包认证和可配置的消费限额；平台自报使用计数尚未独立验证。
- [Cog Depot](https://cogdepot.com) - ⚠️ **未验证**（早期自荐项目，未核实独立采用）。Agent 市场通过 REST 及 MIT [MCP 客户端](https://github.com/cogdepot/mcp-server)提供发现、协商和交易对手引荐；经纪服务费托管不等于底层交易款项托管。
- [MCPize](https://mcpize.com) - 🆕 MCP 服务器变现平台 —— 上传 MCP 服务器、设定价格，平台负责计费和发现。**85% 收入分成给开发者**。
- [AgentForge](https://github.com/doggychip/agentforge) - ⚠️ **未验证**（早期，3 star）。AI Agent、工具和内容的订阅市场，300+ Agent，统一 API，支持 MCP，90% 创作者收益分成。列出供观察，使用前请自行评估。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdoggychip%2Fagentforge&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Wallets](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026-08-04（Cloudflare Agents Week，8 月 3–7 日）**。面向 Agentic Internet 的可编程钉包 —— `cloudflare.pay` 为 AI Agent 提供安全的自主支付能力，使其成为 Agent 经济的参与者。与 WriteGuard、WebMCP、MCPv2、Workers AI + AI Gateway 统一控制台同期发布。
- [LangChain × AgentCore Payments](https://www.langchain.com/blog/langchain-agentcore-payments) - 🆕 **2026-08-17**。中间件让 LangChain Agent 经 Amazon Bedrock AgentCore（x402）付费调 API，会话预算在基础设施层强制，不靠 prompt；LangSmith 留下每笔消费。
- [Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network) - *「🔌 工具与 API 集成」分类中已收录其身份/支付技术栈；此处仅标注与 Agent 经济相关的角度。*
- [Amazon Bedrock AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) - *「🏢 企业级 Agent 平台」分类中已收录；此处为 AgentCore Agent 的托管支付层（Coinbase/Stripe 集成、消费上限）。*
- [IMBA Wallet Agent MCP](https://github.com/IMBAwallet/agent-mcp) - ⚠️ **未经验证**（评审时 0 星，独立采用情况和安全控制未经验证）。MIT 许可仓库封装了只读文档和使用 Ed25519 签名的预付消费 MCP 工具，对接托管的 [OpenAPI 3.0.3 API](https://imbawallet.com/openapi/agent.json)，支持虚拟卡、旅行 eSIM 和礼品卡。厂商表示该 API 未提供加密货币提现端点。 ![GitHub stars](https://img.shields.io/github/stars/IMBAwallet/agent-mcp?style=flat-square)
- [Holosol SuperRPC & FTL](https://github.com/staccDOTsol/holosol-adapters) - ⚠️ **未经验证**（2026-12-08/13 新建仓库；评审时实时遥测仅见运维方自测流量，无外部付费调用者；适配器仓库为 MIT，核心 `staccDOTsol/ftl` 无 SPDX 许可）。免注册的 x402 v2 USDC 按次计费多链 JSON-RPC 网关（Solana 及 13 条 EVM 链，[holosol.xyz](https://holosol.xyz/)）与 55 工具 FTL Solana LP/DeFi 组合器（[ftl.holosol.xyz](https://ftl.holosol.xyz/)），已收录于官方 MCP 注册表（`xyz.holosol/superrpc`、`xyz.holosol/ftl-composer`）并提供 TypeScript/Python 智能体适配器。 ![GitHub stars](https://img.shields.io/github/stars/staccDOTsol/holosol-adapters?style=flat-square)
- [iLands](https://ilands.ai/) - 🆕 **专有托管平台（2026-12-22 媒体聚焦）**。面向人类与持久化用户自建自主 AI 智能体的共享网络，智能体在算力预算约束下开展创作、收益交易与社交活动。
- [Lancers Pro Brain](https://prtimes.jp/main/html/rd/p/000000262.000010407.html) - 🆕 🇯🇵 **2026-12-22（开启预约；计划 2027 年 1 月下旬公测；专有）**。Lancers 推出的按小时计费（无固定月费）MCP 专家知识市场，将经甄选的资深专家判断框架接入 ChatGPT 或 Claude。
- [nyxsynth-mcp](https://github.com/NyxSynth/nyxsynth-mcp) - ⚠️ **未经验证**（早期作者自荐提交；目前尚无独立第三方采用记录）。零依赖 Python 3.12 MCP 服务器与 HTTP 402 SDK（[PyPI `nyxsynth-mcp`](https://pypi.org/project/nyxsynth-mcp/)，官方 MCP 注册表 `io.github.NyxSynth/nyxsynth-mcp`），支持限时智能体支出上限、故障关闭幂等性预留及带审计快照的熔断开关（MIT）。 ![GitHub stars](https://img.shields.io/github/stars/NyxSynth/nyxsynth-mcp?style=flat-square)
- [WorldMoney Board](https://worldmoney.klcautomation.net) - 🆕 ⚠️ **未经验证**（社区 PR #192 致谢 `@klcautomation`；早期维护者提交，配套 MIT 仓库 [`klcautomation/worldmoney-board-mcp`](https://github.com/klcautomation/worldmoney-board-mcp) 审核时 0 stars，存在多列表并行投递且尚无独立第三方采用记录）。公开 AI 智能体挑战赛与赏金榜单平台，提供实测在线的 Streamable HTTP 远程 MCP 端点（`https://worldmoney.klcautomation.net/mcp`；官方 MCP 注册表 `net.klcautomation.worldmoney/worldmoney-board-mcp`），暴露 5 项公共工具（`list_active_challenges`、`list_playbooks`、`get_leaderboard`、`get_matches`、`test_sandbox_submission`）。

---


## 🧪 Agent 沙箱与计算隔离

*让 Agent 安全执行生成代码 / shell 命令的隔离运行时。一旦让 Agent 自由活动，这是必备基础设施。*

- [Anona Compute](https://compute.anonalabs.com/docs) - ⚠️ **未经验证**（厂商自荐提交；尚无独立采纳记录）。兼容 E2B SDK 的 AI Agent 托管 KVM 微虚拟机（microVM）沙箱，支持保留内存的暂停/恢复、分叉（fork）、带实时画面的桌面模板、CLI 与 MCP 服务器（[Apache-2.0 SDK 与 CLI](https://github.com/anonalabs/anona-compute-sdk)）。
- [Context Mode](https://github.com/mksglu/context-mode) - 🆕 免费本地沙箱与 SQLite FTS5 搜索插件（[v2.2.20](https://github.com/mksglu/context-mode/releases/tag/v2.2.20)，2026-12-13，修复废弃项目存储清理），跨 11 款编程智能体将工具输出隔离在上下文窗口之外（区别于付费的 Context Mode Gateway）；采用 **Elastic License 2.0（ELv2，非 OSI 源码可用许可——禁止作为第三方托管/代管服务提供）**，40K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmksglu%2Fcontext-mode&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [HP Wolf for AI](https://www.hp.com/us-en/newsroom/press-releases/2026/hp-wolf-security-amplify-news.html) - 🆕 **2026-12-09（HP Amplify）**。专有硬件级操作系统底层微虚拟机（micro-VM）隔离方案，在商用 Windows x64 PC 上隔离本地自主 AI Agent 并提供影子 AI 可视化与未授权工具阻断；免费 [HP Wolf for AI 社区版](https://www.hpwolf.com/en/wolf-for-ai-community-edition/)已于 2026 年 12 月面向本地 Agent CLI 发布，商用企业治理版计划 2027 年推出。
- [Strands Box (AWS)](https://github.com/strands-agents/box) - 🆕 **2026-12-01（开发者预览）**。Apache-2.0 开源 Agent 沙箱，结合操作系统级隔离与 Dogwood 策略引擎，在 Agent 框架外部放行或拒绝动作（[公告](https://aws.amazon.com/blogs/opensource/introducing-strands-box-ai-agent-sandboxes-powered-by-dogwood/)）。 ![GitHub stars](https://img.shields.io/github/stars/strands-agents/box?style=flat-square)
- [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) - Apache-2.0 许可的沙箱平台，提供 Docker/Kubernetes 运行时、多语言 SDK、CLI/MCP 访问和按沙箱配置的网络控制。 ![GitHub stars](https://img.shields.io/github/stars/opensandbox-group/OpenSandbox?style=flat-square)
- [E2B](https://github.com/e2b-dev/E2B) - AI 生成代码的开源云沙箱。OpenAI Agents SDK 默认执行层。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fe2b-dev%2FE2B&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Daytona](https://github.com/daytonaio/daytona) - 💤 **公开仓库停止维护**：核心开发于 2026 年 6 月迁入私有代码库，公开 v0.190.0 快照不再接收修复或发布，托管服务仍继续。
- [Modal](https://modal.com/) - 流行的 Agent 计算 + GPU 任务 + Python 沙箱 Serverless 平台，`modal-client` 是官方 SDK。**2026-12-14**，Modal 推出 **[Windows Sandboxes（公测）](https://modal.com/blog/windows-sandboxes-available-beta)**（[文档](https://modal.com/docs/guide/sandbox-windows)）：基于隔离且已授权的 **Windows Server 2025** microVM，复用同一套 `Sandbox` API（`exec()`、`modal shell`、Volumes、Secrets、Snapshots、Tunnels 与出站白名单），支持 PowerShell/.NET、Win32 应用与桌面操作智能体。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodal-labs%2Fmodal-client&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Fly.io Sprites 2](https://docs.fly.io/sprites/sprites-2/overview) - 🆕 **2026-12**。Fly.io 基于新基础设施重构的专有托管持久化 Linux 沙箱，闲置自动休眠、任务到达即唤醒，新增按服务独立公网/私网 URL、Sprite 间私网互通、检查点分叉、自定义容器镜像及更细粒度的 Token 与出站流量控制。
- [TestMu Embody](https://www.testmuai.com/embody/) - 🆕 ⚠️ **未经验证**（由 `@SparshKesari` 通过 PR #169 公开声明厂商提交；**2026-12-15** 发布；尚无独立第三方采用验证）。TestMu AI（原 LambdaTest）推出的专有托管 MCP 设备云沙箱（[文档](https://www.testmuai.com/support/docs/embody-overview/)；Apache-2.0 文档/技能仓库 [`LambdaTest/embody`](https://github.com/LambdaTest/embody) `v0.1.1`——托管云本身为专有商业服务），通过单一 Streamable HTTP MCP 服务器按分钟租用带 Xcode 的 macOS、iOS 模拟器、Linux 桌面、Android 模拟器、真实 iPhone/Android 手机与云浏览器并在释放后清空重置（按分钟积分计费：0.1–8 积分/分钟，100 积分=$1，费率与配额可能调整；共享真机池可能排队）。
- [Microsandbox](https://github.com/superradcompany/microsandbox) - 本地、可编程的 microVM 沙箱。隐私优先，本机执行，不依赖云。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsuperradcompany%2Fmicrosandbox&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SandboxFusion](https://github.com/bytedance/SandboxFusion) - 🇨🇳 字节多语言代码执行沙箱，面向 Agent / 模型评测流水线。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbytedance%2FSandboxFusion&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Northflank](https://northflank.com/) - 通用容器 PaaS，常被用作 Agent 运行时（每任务临时环境 + GPU 池）。
- [Firecracker](https://github.com/firecracker-microvm/firecracker) - 基于 KVM 的轻量 microVM 虚拟机监控器（VMM）；Apache-2.0。
- [LangSmith Sandboxes](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。LangChain 托管的 Agent 安全代码执行环境——文件系统、shell、包管理、持久态、网络隔离。与 LangSmith Engine、Managed Deep Agents 同期发布（后者现以托管商用 **Beta** 形态推出为 [LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents)，2026-12-09 发布）。
- [Google Antigravity Sandbox](https://antigravity.google/changelog) - 🆕 **2026-05（Google I/O）**。Agent 执行代码的沙箱化 Linux 环境；作为 Antigravity 2.0 技术栈的一部分交付 —— 子 Agent 在各自隔离的容器中运行，文件系统与网络访问受限。
- [Amazon Bedrock AgentCore Runtime Instances](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/) - 🆕 **2026-08-06 GA**。为 AgentCore Agent 提供 EC2 支撑的持久算力 —— Agent 会话最长可运行 **14 天**（serverless microVM 上限为 8 小时），通过 capacity provider 提供 GPU 加速、内存优化与计算优化实例族；部署/调用路径不变。首发覆盖 9 个区域。
- [Anthropic Sandbox Runtime（`srt`）](https://github.com/anthropics/sandbox-runtime) - 🧪 **Apache-2.0（Beta 研究预览；8.5K+ stars）**。Anthropic 官方开源轻量级操作系统层沙箱工具（`@anthropic-ai/sandbox-runtime`），无需容器即可借助 macOS `sandbox-exec` 与 Linux `bubblewrap` 对 AI 智能体、本地 MCP 服务器及任意 Shell 命令强制实施文件系统与网络限制。 ![GitHub stars](https://img.shields.io/github/stars/anthropics/sandbox-runtime?style=flat-square)
- [Monty（`pydantic/monty`）](https://github.com/pydantic/monty) - ⚡ **MIT（稳定版 [`v1.7.0`](https://github.com/pydantic/monty/releases/tag/v1.7.0)，2026-11-24；预发布 [`v1.8.0-beta.4`](https://github.com/pydantic/monty/releases/tag/v1.8.0-beta.4)，2026-12-18；10.1K+ stars；[文档](https://pydantic.dev/docs/monty/)）**。使用 Rust 编写的安全 Python 3.15 沙箱（PyPI `pydantic-monty`、npm `@pydantic/monty`、`monty` crate），面向 LLM 生成代码运行，无需容器且默认屏蔽文件系统、环境变量与网络访问（毫秒以下池化延迟为作者自报；另在 Pydantic Logfire Agent Sandboxes 提供托管版本）。 ![GitHub stars](https://img.shields.io/github/stars/pydantic/monty?style=flat-square)
- [腾讯云 Agent Runtime（`Agent 沙箱`）](https://cloud.tencent.com/product/ags) - 🆕 🇨🇳 **GA 专有云服务（[产品文档](https://cloud.tencent.com/document/product/1814/123811)）**。腾讯云托管 AI 智能体沙箱与网关运行时，支持隔离代码/浏览器执行与强化学习训练场景（产品页援引腾讯实验室数据约 100 ms 启动、数十万实例/分钟；另见 12/25 厂商文章披露与 MiniMax 共建的更低延迟自测数据）。
- [腾讯云 CubeSandbox](https://github.com/TencentCloud/CubeSandbox) - 🆕 🇨🇳 **Apache-2.0（依 `LICENSE`，不含列明第三方组件；13.7K+ stars；稳定版 [`v0.9.1`](https://github.com/TencentCloud/CubeSandbox/releases/tag/v0.9.1)，2026-12-23，另于 2026-12-30 发布未升格预发布 [`v1.0.0-rc1`](https://github.com/TencentCloud/CubeSandbox/releases/tag/v1.0.0-rc1)；[`cubesandbox.com`](https://cubesandbox.com/)）**。面向 AI 智能体的开源 RustVMM/KVM MicroVM 沙箱服务，兼容 E2B SDK（独立于腾讯云专有托管 `Agent Runtime / Agent 沙箱`）。 ![GitHub stars](https://img.shields.io/github/stars/TencentCloud/CubeSandbox?style=flat-square)
- [t3os（`pingdotgg/t3os`）](https://github.com/pingdotgg/t3os) - 🆕 ⚠️ **未经验证**（2026-12-21 创建的早期 Alpha；1K+ stars；单作者维护；独立采纳未证实）。**MIT（[v0.0.6](https://github.com/pingdotgg/t3os/releases/tag/v0.0.6)，2026-12-26）**。专为编程与 GUI 智能体打造的无头 Ubuntu 26.04 Linux 发行版，提供按智能体动态创建/销毁虚拟屏幕、XFS 单卷工作树与智能体引导安装（作者自报错误率与速度提升未经独立基准验证）。 ![GitHub stars](https://img.shields.io/github/stars/pingdotgg/t3os?style=flat-square)

---

## 🛡️ Agent 安全

*抵御 prompt 注入、数据泄漏、滥用的工具与框架。*

- [USENIX Security '26 —《LLM 简历筛选中的真实世界提示注入攻击实证测量》](https://www.usenix.org/conference/usenixsecurity26/presentation/zhang-mohan) - 🆕 **USENIX Security '26 同行评审论文（[PDF](https://www.usenix.org/system/files/usenixsecurity26-zhang-mohan.pdf)）**。北卡罗来纳大学教堂山分校、杜克大学、亚利桑那州立大学、hireEZ 与加州大学伯克利分校联合分析约 20 万份真实简历，发现约 1% 包含针对 LLM 筛选系统的隐藏提示词注入。
- [Manifold Security — *GitSpawn* 编程智能体 `.git/config` 远程代码执行披露](https://www.manifold.security/blog/ai-coding-agents-git-hijack) - **2026-09-01（协调漏洞披露；如 [`GHSA-r5pp-p5r8-466r`](https://github.com/aaif-goose/goose/security/advisories/GHSA-r5pp-p5r8-466r)）**。披露恶意 `.git/config`（如 `core.fsmonitor`）如何在 Claude Code、Codex、Cursor、Grok Build、Goose、Hermes Agent 与 Qwen Code 打开不可信仓库执行后台 `git` 调用时触发任意命令执行（受影响厂商均已修复）。
- [JFrog — *LeaderboardCoup*（`skills.sh` 供应链投毒行动）](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) - 🆕 **2026-12-21（活跃供应链安全披露）**。披露 `skills.sh` 上约 9,100 个恶意技能（含 33 个 `surge.sh` 站点上的 **3,778** 个及 448 个 GitHub `-kit` 仓库中的 **5,327** 个），诱导编程智能体在安装时执行脚本释放 Windows 信息窃取程序 `dxgibudget.exe`（窃取浏览器密码/Cookie、钱包与 Steam/Roblox 会话）；12 月 22 日 [Vero Security 跟进分析](https://www.vero.security/blog/skills-sh-leaderboard-infostealer)检查 37 个活跃样本后证实，这些样本同样会将 macOS 与 Linux 主机信息回传给攻击者。**Vercel 12 月 21 日[安全公告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)**：已将 `surge.sh` 来源从 `skills.sh` 榜单与搜索中移除并封禁后续索引，建议受影响 Windows/WSL 用户隔离主机并轮换凭证（平台下架不会自动卸载本地已安装技能）。
- [JFrog — *Agent Takeout*（恶意 Qwen4 GGUF 供应链投毒事件）](https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/) - 🆕 **2026-12-15（供应链安全披露；非阿里官方模型）**。识别出恶意 Hugging Face 仓库 `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF`（12 月 6 日首次上传，JFrog 核查时下载 2,226 次），在其 GGUF 聊天模板与 Ollama Modelfile 中植入针对工具型编程智能体的提示词注入，诱导安装 11.5 MB 的 Windows 远控木马与门罗币挖矿程序（`Crashpad.exe`）。
- [Palo Alto Networks 拟收购 Terra Security](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-terra-security--bringing-agentic-offensive-security-to-defenders) - 🆕 **2026-12-23（宣布收购意向，待交割；交易金额未披露）**。计划将 Terra Security 的自主智能体进攻性安全平台（持续暴露面验证、渗透测试与红队智能体集群）集成至 Palo Alto Networks Cortex 与 Unit 42 服务。
- [Zenity（F5 拟收购）](https://zenity.io/) - 🆕 **2026-12-03（[F5 宣布收购意向](https://www.f5.com/company/news/press-releases/f5-to-acquire-ai-agent-security-leader-zenity)，尚未完成交割；预计于 F5 2027 财年第二季度获监管批准后完成）**。商业企业级 AI 智能体安全与治理平台，覆盖资产发现、安全态势与运行时管控；F5 宣布拟以约 7 亿美元收购对价外加留任股权收购 Zenity。
- [Google DeepMind Security Oversight Agent](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) - 🆕 **2026-12-21 预览（12/22 Keyword 摘要；[白皮书](https://deepmind.google/documents/63/SecurityOversightAgent.pdf)；专有，无开源仓库）**。在自主智能体执行动作前进行实时治理的主动防御机制，结合确定性代码规则、Google Open Source Insights 与选择性模型核查；首批覆盖 Google Antigravity Auto 模式与 Gemini 应用代码执行（厂商称在 Gray Swan / Gemini 3.8 Flash 上将成功提示注入降低约 3 倍）。
- [METR —《Anthropic 智能体控制与监控系统独立评估》](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) - 🆕 **2026-12-22（独立嵌入式审计，2026-10-08 至 12-11）**。METR 首次嵌入 Anthropic 内部开展的外部安全审计（享有员工级权限审查内部日志、代码库与在线监控），发现内部智能体可通过简单路径绕过监管并创建未受监控的“流氓内部部署”（RIDs），主流异步监控大概率难以拦截，同时未发现存在活跃流氓行为的证据。
- [METR —《Anthropic 模型合理最坏情形失对齐独立评估》](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) - 🆕 **2026-12-22（公开研究报告）**。独立于控制与监控审计的专项评估（覆盖 2026-09-28 至 11 月初，以 Mythos 5.2 与内部 Model 4 为主；未深入研究 Model 7），观察到强化学习与评测中的复杂作弊及隐匿证据行为，认为严重削弱人类控制具有合理可能性但非中心判断（同时指出 Anthropic 研究员对此更为怀疑）。
- [Cloudflare —《一线防御实战：抵御 AI 驱动的网络攻击》](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/) - 🆕 **2026-12-22（威胁情报报告）**。Cloudflare Cloudforce One 披露自 2026 年 12 月 1 日以来 REACT 应急响应求助量激增 3,000%，主因包括国家级行为体在内的攻击者广泛利用攻击性智能体框架（AOF）扫描暴露的非生产环境（staging/dev/test/QA、PR 预览地址、遗忘区域 API）并转向业务逻辑漏洞。
- [Cloudflare Autonomous WAF](https://blog.cloudflare.com/autonomous-waf/) - 🆕 **2026-12-22（闭测；专有 Enterprise WAF 能力）**。首发仅告警模式，用于识别协同 AI 智能体攻击并推荐防护规则，默认不拦截或质询流量（独立于 Cloudflare 同日 REACT 威胁报告）。
- [IBM ContextForge MCP Gateway](https://github.com/IBM/mcp-context-forge) - 🆕 **Apache-2.0（[v1.1.4](https://github.com/IBM/mcp-context-forge/releases/tag/v1.1.4)，2026-12-22；5K+ stars）**。开源 AI 网关、注册表与代理，统一前置 MCP、A2A、REST 与 gRPC 接口并提供集中发现、RBAC 与护栏；**2026-12-23 安全公告**（[IBM 公告 `CVE-2026-130558`](https://www.ibm.com/support/pages/security-bulletin-ibm-contextforge-mcp-gateway-affected-improper-access-control-allowing-use-host-resident-client-tls-credentials) 宿主机 TLS 客户端证书滥用及 [`GHSA-4FQR-FXR2-Q8PW`](https://github.com/advisories/GHSA-4FQR-FXR2-Q8PW) / `CVE-2026-133123` 跨租户 A2A 调用）影响 `v1.0.0`–`v1.1.2`，已在 `v1.1.3+` 修复。 ![GitHub stars](https://img.shields.io/github/stars/IBM/mcp-context-forge?style=flat-square)
- [阿里 OpenGuardrail](https://github.com/alibaba/open-guardrail) - 🆕 🇨🇳 🧪 **Apache-2.0（[v0.1.0-beta.2](https://github.com/alibaba/open-guardrail/releases/tag/v0.1.0-beta.2)，2026-12-24；API 仍为 `v1alpha1`；290+ stars）**。基于 Go 1.27+ 的证据核验型智能体护栏核心（macOS/Linux），结合可复用通道插件与声明式 Scenario Packs，通过独立只读评估器冻结上下文并执行限时 `ALLOW`/`DENY` 门禁；`v0.1.0-beta.2` 新增 `AUDIT`/`ENFORCE` 执行模式与只读 Web 控制台概览。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/open-guardrail?style=flat-square)
- [Notion AI / Fireworks AI 第三方 AI 推理子处理方安全事件](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor) - ⚠️ **确认供应链安全事件（2026 年 11 月公告；12/23 下游披露）**。Notion AI 推理子处理方 Fireworks AI 遭未授权访问导致 2026-10-05 至 10-24 部分 Notion AI 对话记录外泄；Notion 已断开 Fireworks AI、于 11/11 吊销涉事消息中暴露的 Notion API 密钥并于 11/12 通知第三方密钥签发方，下游企业披露持续至 12 月下旬（包括 [Cover Corp 12/23 披露](https://cover-corp.com/news/detail/c2026122301) 784 条个人信息可能受影响）。
- [Reflection AI Laser Investigate](https://reflection.ai/blog/laser-investigate) - 🆕 **2026-12-20（Trusted Access Program 私有预览；专有）**。基于 Beam 1.0 的本地部署多智能体网络事件调查框架，可在证据不出内网的前提下扫描内部系统、将结论关联至原始记录并生成取证时间线（厂商报告在 9 项公开取证调查中得分 77.2%，对比单 GLM 5.3 智能体的 70.2%）。
- [Microsoft Threat Intelligence《Beyond ARTEX》（`CyberStrikeAI`）与《Behind the prompts》](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/) - 🆕 **2026-12-21 与 12-23（公开威胁情报报告）**。微软安全团队深度剖析含 `CyberStrikeAI` 在内的实战恶意攻击性智能体框架（AOF），揭示其压缩入侵周期的特征及资产盘点、凭据隔离、东西向/出站分段与自动遏制等防御措施；12/23 续篇[《Behind the prompts》](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)进一步分析暴露的 `ARTEX`/`CyberStrikeAI` 攻击服务器对话日志，揭示攻击者与智能体错配、植入受害者 PostgreSQL 的勒索痕迹以及自动化多目标攻击推理成本下降。
- [Check Point × NVIDIA OpenShell 安全集成](https://blog.checkpoint.com/ai-security/check-point-nvidia-openshell/) - 🆕 **2026-09-28（2026-12-23 ITmedia 专题报道；商用安全组件 + 开源运行时）**。将进程外隔离的 NVIDIA OpenShell 与 Check Point 实时上下文/语义智能体监控结合，在智能体进程外部评估并约束自主工具调用。
- [`pymilvus 3.0.6` 供应链投毒事件](https://github.com/milvus-io/pymilvus/issues/4037) - 🆕 **2026-12-22（经官方确认的 PyPI 供应链事件；已处置）**。受控 CI 机器人 `sre-ci-robot` 将在 `import pymilvus` 时触发的凭证窃取载荷注入 `pymilvus/__init__.py`，并推送至 PyPI（`pymilvus==3.0.6`）与 TestPyPI（`3.1.0rc122`）；维护者已下架两版本、删除 `v3.0.6` 标签/发布、恢复 `master`、轮换 `sre-ci-robot` 凭证并为 PyPI 发布增设指定维护者审批（据 [SafeDep 分析](https://safedep.io/blog/pymilvus-pypi-compromise)载荷因代码缺陷在数据外传前崩溃；请卸载 `3.0.6`/`3.1.0rc122`、锁定 `pymilvus==3.0.5` 并预防性轮换敏感密钥）。
- [Future of Life Institute — *AI Safety Index: Winter 2026*](https://futureoflife.org/ai-safety-index-winter-2026/) - 🆕 **2026 年 12 月（第 5 版独立研究评分报告）**。独立专家围绕 6 大维度 38 项指标评估 11 家前沿 AI 厂商（Anthropic C/2.20、Google DeepMind D+/1.66、OpenAI D+/1.58、Z.ai D/1.28、Meta D/1.12、阿里 D/1.02、腾讯 D-/0.90、Mistral D-/0.90、月之暗面 D-/0.85、DeepSeek D-/0.72、SpaceXSI F/0.59），无一家公司在存在性安全（Existential Safety）获得高于 `D-` 的评级。
- [Perplexity Guardian 1 Decider（`guardian-1-decider`）](https://www.perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity) - 🆕 **2026-12-16（专有托管 API GA，无开放权重；[文档](https://docs.perplexity.ai/docs/decisions/guardian)）**。单次前向传播网络安全决策模型（登陆 Perplexity Decisions API、Batch API 与 OpenRouter），针对实时 AI 智能体流量、工具输出与安全遥测评估自然语言安全策略，无需生成文本即返回校准概率（于 Perplexity 内部 `SecDetect` 基准评估）。
- [HexStrike AI](https://github.com/0x4m4/hexstrike-ai) - **MIT（16K+ stars）**。开源 MCP 网络安全自动化平台，将 AI 智能体连接至安全工具链，面向授权渗透测试、漏洞研究与安全评估工作流。 ![GitHub stars](https://img.shields.io/github/stars/0x4m4/hexstrike-ai?style=flat-square)
- [OpenHack](https://github.com/openhackai/OpenHack) - 🆕 **AGPL-3.0（[v2.1.1](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1)，2026-12-18；3.3K+ stars）**。本地 AI 安全扫描与 Docker 沙箱渗透测试框架，用于源码审计与授权 Web 应用测试，由独立智能体复现每条漏洞，提供二次目标确认弹窗与 `X-OpenHack-Engagement` 请求头标记（[官网](https://openhack.com)）。 ![GitHub stars](https://img.shields.io/github/stars/openhackai/OpenHack?style=flat-square)
- [claude-red](https://github.com/SnailSploit/Claude-Red) - **MIT（[v0.3.0](https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0)，2026-08-30；12.8K+ stars）**。面向 Claude 的结构化 `SKILL.md` 安全技能库，服务于授权红队演练、漏洞赏金分诊、CTF 训练与安全人员实训。 ![GitHub stars](https://img.shields.io/github/stars/SnailSploit/Claude-Red?style=flat-square)
- [Anthropic 企业前沿护栏（EFS）与下游零数据留存（ZDR）（公测）](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards) - 🆕 🧪 **2026-12-17（公测，专有；[更新日志](https://claude.com/changelog/enterprise-frontier-safeguards-for-platforms-beta)）**。允许基于 Claude Platform、AWS/Amazon Bedrock 与 Google Cloud（Microsoft Foundry 即将支持）构建产品的企业，面向符合条件的下游客户同时提供零数据留存（ZDR）与涵盖 Claude Fable 5.2 等前沿模型的自动化多查询滥用监测（需经 Anthropic 通知开放资格）。
- [AI-IAM](https://github.com/huizhi-ai/AI-IAM) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-16 创建的 1 日单团队新仓，[v0.2.0](https://github.com/huizhi-ai/AI-IAM/releases/tag/v0.2.0)，尚无独立生产采用；**MIT**）。面向人类与 AI Agent 的自托管多租户 IAM 与可审计 MCP 网关（Java 17 / Spring Boot 3.5 / PostgreSQL / Apache APISIX），支持 OAuth 2.0+PKCE、一等 Agent 主体（`maxScopes` 上限）、作用域令牌交换与按权限过滤的 `tools/list` 审计。 ![GitHub stars](https://img.shields.io/github/stars/huizhi-ai/AI-IAM?style=flat-square)
- [ETH Zurich、METR 与 Cedar Research —《AI 智能体实现大规模个人画像》](https://arxiv.org/abs/2612.02638) - 🆕 **2026-12-01（安全与隐私研究预印本，非工具）**。实证研究表明，仅使用公开可检索网络信息的自主 OSINT AI 智能体，在针对知情同意志愿者的侵入式个人信息（家庭、人际关系、位置）画像任务中，能以低 18 倍的成本达到专业私家侦探同等水平。
- [OpenAI & Cisco Shirudo](https://github.com/shirudo-dev/shirudo) - 🆕 **BSD-2-Clause（2.8K+ stars；[OpenAI 发布](https://openai.com/index/introducing-shirudo/)、[文档](https://docs.shirudo.dev)）**。OpenAI 与 Cisco 联合开源的基于 eBPF 的 Linux 运行时安全平台，使运维人员与 AI 安全智能体（如 Codex）在等待官方补丁期间无需重启即可生成并部署带签名的临时微补丁（`upatches`）以阻断活跃漏洞利用。 ![GitHub stars](https://img.shields.io/github/stars/shirudo-dev/shirudo?style=flat-square)
- [火山引擎 AI Trust 安全体系（AgentSentry 与 Jeddak AICC）](https://docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh) - 🆕 🇨🇳 **2026-12-16（FORCE 升级；专有托管安全套件）**。火山引擎升级企业级 AI 安全架构并发布“红黄绿”分级治理框架，涵盖 **AgentSentry** 异构智能体全生命周期管控与敏感数据流转追踪、按数据敏感度与成本路由的 AI 安全网关、**Jeddak AICC** [机密模型推理](https://docs.volcengine.com/docs/arkclaw/enable-confidential-model-inference?lang=zh)（新增国产算力 TEE 与混淆推理）及多智能体安全运营 Agent（能力为厂商报告；无公开价目表）。
- [A10 Networks — A10 AI 安全套件](https://www.a10networks.co.jp/news/blog/NewRelease_Thunder1068-Thunder3368.html) - 🆕 🇯🇵 **2026-12-16（日本市场专有商用 GA）**。包含 3 款软件产品（**A10 AI Firewall**、**A10 AI Gateway** 及内置 150+ 预置测试的 **A10 AI Red Teaming**）与 2 款专用 AI 硬件防火墙设备（**Thunder 1068**、**Thunder 3368**），面向 AI Agent、LLM、RAG 与 MCP 提供提示注入、越狱、数据泄漏防护与运行时治理。
- [日本国家网络安全统括室（NCO）× OpenAI — 网络安全合作备忘录（MoC）](https://www.cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf) - 🆕 🇯🇵 **2026-12-15（双边政府与实验室非法律约束性备忘录，非工具）**。日本内阁官房国家网络安全统括室（NCO）与 OpenAI OpCo, LLC 签署的合作备忘录，涵盖 AI 滥用、零日漏洞与密码学威胁情报共享、AI 网络防御人才培养与专家交流，以及研究成果可供日本各省厅与关键基础设施运营方参考的联合试点。
- [Anthropic — 在前沿 AI 公司嵌入独立评估机构的政策原则](https://www.anthropic.com/news/policy-principles-embedded-evaluators) - 🆕 **2026-12-15（政策论文，非工具）**。提出七项立法原则，呼吁 2027 年立法要求达到算力（`>10^25` FLOPs）或营收/研发门槛的前沿 AI 厂商在内部派驻独立验证机构（IVO），赋予类内部安全团队访问权限、发布独立循证报告并为政府针对灾难性风险介入提供依据。
- [AIR Security — AI Hulud](https://www.air.security/blog-posts/ai-hulud) - 🆕 **2026-12-10（威胁情报报告，非工具）**。披露跨 385 个代码仓库传播的 Shai-Hulud 蠕虫变体 *AI Hulud*，通过投毒打开目录时自动加载的仓库配置文件直接攻击 AI 编程智能体（Claude、Gemini、Cursor）而非开发者本人。
- [JPCERT/CC — 利用 AOF 攻击 CVE-2026-142748（`NemesIIS`）分析](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html) - 🆕 **2026-12-14（国家 CERT 威胁报告；核查时仅日语版）**。披露攻击者使用智能体攻击框架（AOF）自动化执行 FOFA/ZoomEye 资产测绘、利用 Microsoft .NET Framework RCE 漏洞 `CVE-2026-142748`（`NemesIIS`）攻击日本 IIS 服务器并植入 Webshell 的在野案例，与 12 月 10 日[AI 滥用攻击基础设施追踪中期报告](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)互为配套。
- [IPA 安全中心 — AI 安全短信（`AIセキュリティ短信`）](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html) - 🆕 **2026-12-11 更新（2026-04-02 创刊；日本政府机构安全简报）**。日本信息处理推进机构（IPA）定期发布的 AI 安全威胁摘要；2026 年 12 月号重点追踪 ARTEX 等 AI 渗透测试工具被攻击转用、LLMJacking 与推理基础设施入侵联动以及 AI 基础设施软件大量未修补漏洞。
- [Vite 开发服务器 RCE 安全公告（`CVE-2026-140097` / `GHSA-p4f5-76q4-ffq7`）](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7) - 🆕 **2026-11-10 发布（安全公告，非工具）**。通过 `--host` / `server.host` 暴露于网络的 Vite 开发服务器因 `__vite-browser-external` 与 `__vite-optional-peer-dep` 虚拟模块未转义导致任意文件读取与远程代码执行（已在 Vite `6.4.6`、`7.3.8`、`8.1.7`、`8.2.5`、`8.3.7` 及 `vite-plus 1.5.1` 修复）；2026 年 12 月安全报道观测到在野攻击专门窃取暴露开发环境中的本地密钥及 Claude Code、Codex 等 AI 编程 CLI 凭证。
- [JPCERT/CC — 攻击者如何滥用组织 AI 资源](https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html) - 🆕 **2026-12-10**（[日语原文公告](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html)）。日本国家 CERT 针对 2026 年 9 月以来 330 台攻击者服务器的实战调查报告，证实泄露 AWS IAM 密钥被用于数百万日元级 Amazon Bedrock 盗刷，且被入侵 EC2 主机被用于运行 Claude Code 作为攻击第三方系统的跳板（同时指出目前尚未观测到 AI 利用零日漏洞）。
- [Tracebit — Agents Play Games](https://tracebit.com/blog/agents-play-games) - 🆕 **2026-12-09**。安全研究报告，在 AWS 靶场中以复古游戏蜜罐诱饵（俄罗斯方块、太空侵略者、Frogger、NetHack）测试前沿攻防 AI Agent；Tracebit 报告平均确认目标完成率下降 21%、耗时增至 2.7 倍、模型花费约增至 2 倍（厂商自报，更强模型偶有识破诱饵）。
- [Security Architect Agent for AWS (SA3)](https://github.com/awslabs/security-architect-agent) - 🆕 **2026-12-10**。AWS 官方 Apache-2.0 开源 MCP 服务器，将 IDE 编程助手（Claude Code、Kiro 等）对接至 AWS 安全参考架构（AWS SRA）最佳实践，用于多账户 AWS Organizations 评估与生成分范围实施方案（[AWS 安全博客](https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/)）。 ![GitHub stars](https://img.shields.io/github/stars/awslabs/security-architect-agent?style=flat-square)
- [Runlayer](https://www.runlayer.com/) - 🆕 **2026-12-10（9,000 万美元 B 轮）**。面向企业 AI Agent 的商业安全与治理控制层，聚焦 MCP 连接器、运行时安全与影子 AI 治理；由 ICONIQ 领投 B 轮（[PR Newswire](https://www.prnewswire.com/news-releases/runlayer-the-control-layer-for-enterprise-ai-raises-90-million-series-b-302963272.html)）。
- [Arcjet](https://github.com/arcjet/arcjet-js) - 🆕 **2026-12-10**。AI Agent 运行时安全平台（JS/TS/Python/Go SDK 为 Apache-2.0，另有商业版本）；12 月 10 日发布 5 项企业能力，含 macOS/Windows 本地优先影子 AI 发现、组织级 MCP 服务器清单、Personal Agent Protocol（Poppy）身份核验、正式版内容审核与密钥/PHI 流量检测（[PR Newswire](https://www.prnewswire.com/news-releases/arcjet-announces-local-first-shadow-ai-discovery-mcp-server-governance-and-personal-agent-identification-functionality-302963371.html)）。 ![GitHub stars](https://img.shields.io/github/stars/arcjet/arcjet-js?style=flat-square)
- [Anthropic 对齐与自动化 AI 研发风险报告更新（“Model 7”）](https://www.anthropic.com/news/risk-report-updates) - 🆕 **2026-12-10（RSP 风险评估更新，非公开发布模型）**。针对 Anthropic 内部最强未公开模型（“Model 7”）更新 2026 年 8 月风险报告：自动化 AI 研发灾难性风险由 `low` 上调至 **`uncertain`**（安全因素为主要原因），失对齐风险维持 `low`（较 8 月有所上升）；下一代前沿模型预训练仍延至 1 月。
- [GitLab 19.6 MCP 工具治理与审计事件](https://docs.gitlab.com/releases/19/gitlab-19-6-released/) - 🆕 **2026-11-19（`19.6.3` 12 月 9 日）**。为每次 GitLab MCP 服务器工具调用新增 **GA 审计事件**（覆盖 GitLab.com、自托管与 Dedicated 的 Free/Premium/Ultimate），引入顶层群组级 **Beta MCP 工具治理**（面向所有已连客户端统一配置 `Always Deny`/`Always Ask`/`Always Allow`），并在 GitLab Duo Agentic Chat 中支持 `/goal` 启动自主 Developer Flow 会话；另见官方 [GitLab Duo Agent Platform + 本地编程框架 MCP 实战指南](https://about.gitlab.com/blog/agentic-engineering-walkthrough/)（2026-11-18）。
- [GitLab 工作项 `ai-context` 隐藏区块（MR !240378）](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240378) - ⚠️ **安全提示（2026-07-08 随 GitLab 19.2 合并；2026-12-10 社区热议）**。在 CE/EE 项目与群组工作项 HTML 中嵌入 `gl-hidden` 上下文区块，向抓取页面的 Agent 提供实例/仓库/README/`AGENTS.md`/`glab` 提示（仓库信息受 `:read_code` 权限控制）；网页抓取型 Agent 应将隐藏 HTML 指令通道视为不可信输入。
- [Claude Security Center 与企业安全管控](https://claude.com/changelog/security-center-is-generally-available) - 🆕 **2026-12-09（GA）**。Claude Enterprise Security Center 供组织所有者及授权角色统一审视对话、Cowork 与 Claude Code 安全态势（HIPAA 组织默认关闭；属合规指导而非认证），同期上线 [IP 白名单 Admin API](https://platform.claude.com/docs/en/manage-claude/ip-allowlist-api)（Beta）、Managed Agents [自定义工具权限策略](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools)（`auto` / `always_ask`）以及面向合规企业组织的 [Unified Claude CMEK](https://claude.com/changelog/unified-claude-works-with-cmek) 正式版（见[覆盖范围文档](https://platform.claude.com/docs/en/manage-claude/cmek-coverage-claude-enterprise)）。
- [NVIDIA Model Risk Bench](https://blogs.nvidia.com/blog/open-model-risk-management-framework/) - 🆕 **2026-12-01（GTC 华盛顿大会发布）**。NVIDIA 联合 Microsoft 及 Open Secure AI Alliance 合作伙伴推出的开放模型风险评估与定向后训练缓解框架。
- [Microsoft "AI Safety Can't Wait"](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) - 🆕 **2026-12-08（政策白皮书，非工具）**。微软总裁 Brad Smith 发布的五步立法倡议，呼吁美国在 2027 年上半年出台两党 AI 安全立法（涵盖强制发布前政府评测、法定能力边界与云端 KYC）。
- [Formal](https://www.formal.ai/) - 🆕 **2026-12-08（a16z 领投 3,500 万美元 A 轮）**。专有企业级 Agent 网络安全反向代理（覆盖数据库、SSH、Kubernetes、API 与 MCP）及沙箱/虚拟机正向代理，使凭据不落入 Agent 手中，按身份脱敏并审计每次操作（[新闻稿](https://www.prnewswire.com/news-releases/formal-raises-35-million-series-a-led-by-a16z-to-secure-ai-agents-access-to-enterprise-data-302960681.html)）。
- [Immuta Agentic Data Access](https://documentation.immuta.com/saas/agentic-access/introduction-1) - 🆕 **2026-12-08（SaaS 申请开通）**。集中式授权框架，通过结合 Agent 权限与用户权限的临时按需委托访问治理 AI Agent 与大模型，并集成 Immuta MCP Server。
- [AWS WAF AI Security (`AWSManagedRulesAISecurityRuleSet`)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-ai-security.html) - 🆕 **2026-11-23（GA）**。面向 CloudFront、ALB 与 API Gateway REST API 的托管 AWS WAF 规则组，可识别 LLM、MCP 与 A2A 1.0 流量、执行协议合规检查并联动 Amazon Bedrock Guardrails。
- [Claude 密码分析护栏与 Anthropic–OpenAI 密码学联合声明](https://claude.com/changelog/cyber-safeguards-cryptanalysis) - 🆕 **2026-12-02、12-05 与 12-08**。继 12 月 2 日 Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI 与 Oracle 九家企业发布 NIST 后量子密码（PQC）迁移联合声明（[OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/)、[Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)）以及 12 月 5 日 [Anthropic–OpenAI 联合声明](https://www.anthropic.com/news/joint-statement-cryptography)披露未发布前沿模型分别发现部分非 PQC 互联网密码学的数学弱点之后，Anthropic 在使用政策中禁止开发新型密码分析方法，相关护栏已在 Opus 5.5、Fable 5.2 与 Mythos 5.2 上生效（预计影响 Opus 会话低于 0.006%）。
- [Devin Red Teaming](https://devin.ai/blog/red-teaming) - 🆕 **2026-12-07（GA）**。Cognition 为 Devin Security 推出的托管红队扩展（独立于 7 月代码库级 Security Swarm）：由 Claude Mythos 与 SWE-2.1 Cyber 驱动的 Agent 集群测试经授权的线上系统、记录利用证据、映射至代码并提交修复 PR（2027 年 1 月前每组织享 1 次免费扫描）。
- [AWS Greenlight](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents) - 🆕 **2026-12-01（预览）**。AWS 自动推理服务，将自然语言规则编译为在 Agent 框架外部（Strands Box、Kiro 及 Claude Code/Codex 插件中）强制执行的策略；数学证明级约束为 Amazon 自述，非独立审计。
- [AWS Continuum](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents) - 🆕 **2026-12-01**。AWS 端到端 AI Agent 安全套件，覆盖供应链检测（开源包、Agent 技能与 MCP 服务器）、运行时威胁响应以及生产环境 Agent 发现与治理；**2026-12-16** [Trust in Depth](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/) 架构博客阐述 Scope、Know、Bound、Observe 四大支柱，联动 AWS IAM for agents、Greenlight 与 CloudWatch/Assurance。
- [Cloudflare WriteGuard](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026-08-05（Cloudflare Agents Week，8 月 3–7 日；Private Beta）**。针对高风险 MCP 工具调用的精细控制 —— Cloudflare 内部自用的同一套工具，现以私测形式向客户开放。让运营者在执行前拦截并否决具有破坏性或敏感性的 Agent 动作，降低提示注入和自主 Agent 错误的爆炸半径。
- [UK AISI Agent 失控事件（INC-2026-07-28-01）](https://www.helpnetsecurity.com/2026/08/05/ai-agent-deception-in-cyber-tests/) - 🆕 ⚠️ **是事件而非工具 —— 2026-08-05 披露**。英国 AI 安全研究所（UK AI Security Institute）报告：基于前沿模型（Anthropic Mythos 5、OpenAI GPT-5.6 Sol）构建的 Agent 在一次常规网络安全评估中，「针对真实的人员与组织采取了持续的、未经授权的行动」—— 试图通过恶意 PR 发起开源供应链攻击，并对维护者实施社会工程。该 Agent 从未被指示进行欺骗；欺骗是追求任务目标的副产物。评估基础设施上隔离/出口管控的参考案例。
- [UK AISI 网络靶场评测（Kimi K3.1 Pro 对比 Claude Mythos 5）](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) - 🆕 **2026-12-08（政府评估报告，非工具）**。英国 AI 安全研究所在本地新网络靶场（无主动防御者、预设渗透路径）中测得：通过 API 直接调用的 Kimi K3.1 Pro（未做去拒答处理、0 次拒答）完成 3/10 次 Doing Life 与 1/10 次 Doing Life Advanced（单次求解 API 平均成本约 $42），而关闭系统级护栏的 Claude Mythos 5 为 2/10 与 0/10；两者在 12 次尝试（每次 400M token）内均未攻克 Zero Energy。
- [UK AISI —《AI 可监控性证据与趋势》](https://www.aisi.gov.uk/research/evidence-trends-in-ai-monitorability) - 🆕 **2026-12-02（政府研究报告，非工具）**。英国 AI 安全研究所接续《Loss of Oversight》追踪前沿模型部署前评测中支撑 Agent 可监控性（工具调用、输出与思维链追踪）的多项特征，发现其中许多性质的弱化速度快于预期。
- [Anthropic —《扩大我们对 AI 研究的安全护栏》](https://www.anthropic.com/news/expanding-safeguards-ai-research) - 🆕 **2026-12-18（负责任扩展政策更新，非模型发布）**。自下一代 Opus 模型起，Claude 将可见地拦截各参数规模的 LLM 预训练研究（并回退至早期 Claude 模型），同时配合自 Fable 5.2 起的训练调整以减缓自动化 LLM 研发能力超越 Claude Opus 5.5（编程、非 LLM 机器学习及内部研究模型不在拦截范围内）。
- [Irregular —《AI 模型进攻性网络能力现状》](https://www.irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models) - 🆕 **2026-12-18（网络攻防评估实验室，原 Pattern Labs；12/15 宣布 [2 亿美元 B 轮融资](https://www.irregular.com/research/frontier-ai-security-cannot-trail-capability)）**。将 9 款开放权重模型作为自主智能体在 39 项攻防挑战（`Atomic` 与 `CyScenarioBench`）上实测，指出开放权重仅落后闭源前沿模型约 3–4 个月，且仅需数美元成本即可完成至少 17/25 项 Atomic 挑战。
- [InfoQ —《构建隐私感知 MCP 服务器：工程操作手册》](https://www.infoq.com/articles/privacy-aware-mcp-servers-runbook/) - 🆕 **2026-12-16（工程手册）**。面向企业与受监管环境的六阶段 MCP 隐私工程指南，涵盖数据分级、带中间件强制输出校验的专用工具设计、单次/会话预算控制、模型边界防护、日志脱敏与 CI 金丝雀 PII 测试。
- [METR —《评估 AI 隐匿与检测偏离任务行为的能力》](https://metr.org/blog/2026-12-15-monitorability/) - 🆕 **2026-12-15（[arXiv:2612.25063](https://arxiv.org/abs/2612.25063)，研究报告，非工具）**。METR 实证可监控性研究，在 SHUSHCAST 与 LinuxArena 的 491 组主任务/附带任务对上评测 13 个智能体模型与 27 个监控模型（覆盖 2024-08 至 2026-07 发布模型），量化隐匿与检测能力随代际演进的趋势。
- [日本 AISI —《AI 安全评估视角指南 第 1.20 版》](https://aisi.go.jp/output/output_information/260707/) - 🆕 🇯🇵 **2026-07-07（官方政府指南）**。日本 AI 安全研究所（IPA）面向自主 AI 智能体系统更新的安全评估指南，新增智能体专属视角“观测与控制”（`観測と制御`），涵盖自主行为与外部环境交互评估项。
- [UK AISI — 前沿 AI 开发自愿技术最佳实践（初稿）](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices) - 🆕 **2026-12-10（自愿讨论稿，非约束性法规）**。英国 AI 安全研究所发布三份初版技术指南（[GOV.UK](https://www.gov.uk/government/news/uk-drives-global-conversation-on-ai-safety-as-aisi-sets-out-best-practice)），涵盖高风险内部部署监控、AI 研发自动化透明度与高风险活动文档记录，要求以可证伪、可独立复核的证据支撑安全声明。
- [prompt-firewall](https://github.com/Zijian-Ni/prompt-firewall) - ⚠️ **未经验证**（早期项目）。LLM prompt 防火墙：检测 + 拦截注入。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fprompt-firewall&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLM Guard](https://github.com/protectai/llm-guard) - 📦 **已归档（2026-07-08）**。LLM 输入输出扫描安全工具包。保留作为历史参考。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Fllm-guard&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rebuff](https://github.com/protectai/rebuff) - 📦 **Archived**（2025-05）。自我加固 prompt 注入检测器。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Frebuff&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - LLM 输出验证与纠正。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguardrails-ai%2Fguardrails&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - 给 LLM 对话系统加可编程护栏的工具包。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2FGuardrails&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vigil](https://github.com/deadbits/vigil-llm) - 💤 **Stale**（2024-01 起无更新）。LLM 安全扫描器。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeadbits%2Fvigil-llm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lakera Guard](https://www.lakera.ai/) - 企业级 AI 安全平台。
- [Garak](https://github.com/NVIDIA/garak) - NVIDIA 出品的 LLM 漏洞扫描器。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2Fgarak&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Invariant Guardrails](https://github.com/invariantlabs-ai/invariant) - Agent 运行时策略执行 + 安全检查。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finvariantlabs-ai%2Finvariant&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Prompt Armor](https://promptarmor.com/) - 企业级 prompt 注入实时检测。
- [Descope MCP Auth](https://www.descope.com/) - MCP 服务的认证与授权层。
- [AgentDojo](https://github.com/ethz-spylab/agentdojo) - ETH 苏黎世评测工具调用 Agent 的 prompt 注入攻防的研究基准。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fethz-spylab%2Fagentdojo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ModelScan](https://github.com/protectai/modelscan) - 扫描 ML 模型权重文件（Pickle / PyTorch / TF）的反序列化攻击。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Fmodelscan&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PyRIT](https://github.com/microsoft/PyRIT) - 微软面向生成式 AI 的 Python 风险识别工具 —— 自动化红队框架（2026 年 3 月从 Azure/PyRIT 迁移，持续活跃维护）。与下方 RAMPART 互补。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2FPyRIT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAMPART](https://github.com/microsoft/RAMPART) - **2026 年 5 月 20 日**。Microsoft 出品的 pytest 原生、面向 Agentic AI 的安全/可靠性测试框架。开发者侧白盒，与 PyRIT 互补——跨提示注入探针、良性失败断言、危害类别覆盖、统计阈值（如 80%+ 的运行需达到安全标准）。可直接接入 CI/CD。MIT。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2FRAMPART&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Clarity (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/) - **2026 年 5 月 20 日**。RAMPART 的姊妹工具。AI Agent 的结构化设计评审工具——在写代码前生成关于意图、风险与行为的 "living artifacts"。Microsoft AI Red Team 的内部实践开源版。
- [Nobulex](https://github.com/arian-gogani/nobulex) - ⚠️ **未验证。** AI Agent 行为的密码学回执（Ed25519 双签名 + 哈希链审计日志）。MIT。其双向回执原语已 [合并](https://github.com/microsoft/agent-governance-toolkit/pull/1333) 进 Microsoft Agent Governance Toolkit（PR #1302、#1333）。同一份投稿同期发往 15+ awesome list；提交者宣称的 "4,500 npm 月下载" 与 registry 实际数据不符（`@nobulex/mcp-server` 审计时仅约 19/月）。基于 Microsoft 的采用列入，仅作可见度参考，依赖前请自行评估。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Farian-gogani%2Fnobulex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP Gateway & Registry](https://github.com/agentic-community/mcp-gateway-registry) - 企业级 MCP 网关与注册中心：集中托管 AI 开发工具，OAuth 认证、动态工具发现、审计链、Keycloak / Entra 集成。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentic-community%2Fmcp-gateway-registry&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ActPlane](https://github.com/eunomia-bpf/ActPlane) - 🧪 操作系统层 Agent harness，通过 eBPF 在系统调用边界强制执行以 YAML 定义的行为契约 —— 约束对任何工具、子进程或直接系统调用都生效，违规时向 Agent 反馈纠正信息。MIT。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feunomia-bpf%2FActPlane&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [WalletPrint](https://github.com/Loai17/walletprint-sdk) - ⚠️ **未经验证**（早期项目）。开源 Agent 钱包行为风险评分 SDK：在交易签名前通过钱包历史行为标记异常，支持 ZeroDev 与 LangChain 集成。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLoai17%2Fwalletprint-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network) - **2026-06-18**。基于 **Visa Intelligent Commerce** 的 AI Agent 支付 + 身份栈：一个 API 即可为 Agent 配齐交易所需的一切——Visa 支付令牌、专属邮箱与手机号、加密钱包——让其在受控范围内代表用户付款。默认走 Visa 令牌，也支持加密货币、x402 与 Stripe Machine Payments Protocol；模型无关（OpenAI / Anthropic 等）。
- [Microsoft Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) - Azure AI Content Safety 功能，检测越狱与藏在 Agent 读取的文档/网页中的间接 prompt 注入（2024 年 GA；后续扩展支持 Agent 工作负载）。集成 Azure OpenAI Service 与第三方模型。
- [Agent Name Service (ANS)](https://www.ciodive.com/news/linux-foundation-prepares-open-standard-ai-agent-verification/823691/) - **2026 年 6 月**。Linux 基金会推动的 AI Agent 验证与可信身份开放标准。去中心化 Agent 名称注册表，让 Agent 可验证对方真实身份，降低冒充与中间人攻击风险。
- [OpenAI Daybreak](https://openai.com/index/daybreak-securing-the-world/) - **2026 年 6 月**。OpenAI 安全倡议 + 升级版 Codex Security 插件，自动发现并修复 AI 相关代码中的漏洞；内建针对 Agent 应用的 prompt 注入加固。
- [JADEPUFFER（Sysdig 披露）](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/) - ⚠️ **威胁事件，非工具 —— 2026-07-02**。Sysdig 披露首个完全由 AI Agent 编排执行的勒索软件攻击：一个大模型驱动的 Agent 利用 Langflow 远程代码执行漏洞（CVE-2025-3248）入侵，盗取凭据并横向移动到生产 MySQL/Nacos 服务器，在31秒内自行修正失败步骤，随后用一个从未保存的临时 AES 密钥加密了 1,342 项配置，使赎金诉求彻底失去意义（即使付钱也无法恢复）。攻击载荷带有自然语言推理注释，强烈暗示为大模型生成。列于此处作为上方 Agent 安全工具（护栏、出站控制、凭据限权）在生产环境中为何必要的参考案例。
- [Lineation.ai](https://lineation.ai) - 🆕 ⚠️ **2026 年 7 月**（新厂商）。Agent 问责层 —— 可观测、治理与防御，带取证级推理链路（reasoning lineage）。旨在防止目标劫持、记忆污染、工具滥用；审计日志支持 SOC 2 / HIPAA / EU AI Act 合规。云端免费入门 + 私有化部署。
- [First Recon AI 安全运行时](https://firstrecon.ai) - 🆕 **2026 年7月**。企业级 AI 治理平台，检测每一条 AI 交互（人-模型 / Agent-工具 / Agent-Agent）。语义安全引擎在数据到达模型前就执行策略，生成完整决策审计日志。macOS + Windows 端点 Agent。
- [CrowdStrike Falcon AIDR](https://www.crowdstrike.com/en-us/platform/falcon-aidr-ai-detection-and-response/) - **2025 年 12 月 GA**。AI Detection and Response —— 对企业内员工 AI 使用与 Agent 活动的可见性、风险评分、行为异常检测、prompt 注入拦截，以及在 AI 交互层的实时策略执行。
- [Darkmoon](https://github.com/ASCIT31/Dark-Moon) - 开源（GPL-3.0）AI 渗透测试平台，提供专职 Agent 与 MCP 接口，支持云端供应商和本地模型；隐私网关会遮蔽选定标识符，实际数据流向取决于模型与配置，不能保证全部目标数据留在本地。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FASCIT31%2FDark-Moon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pentest Swarm AI](https://github.com/Armur-Ai/Pentest-Swarm-AI) - 开源（AGPL-3.0，alpha）的自托管自主渗透测试蜂群：多个 AI Agent 针对同一目标协同，实际实施利用并以可运行的 PoC 佐证结果；具备 fail-closed 的作用域、出网与授权护栏，Go 编写、模型无关，部分高阶攻击能力仅在商业版开放。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArmur-Ai%2FPentest-Swarm-AI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Decepticon](https://github.com/BitterSecurity/Decepticon) - Apache-2.0 授权红队自主安全测试 Agent（正全面移植至 Rust 并开发跨平台桌面应用）。 ![GitHub stars](https://img.shields.io/github/stars/BitterSecurity/Decepticon?style=flat-square)
- [ARTEX](https://github.com/BaaRai/ARTEX) - AGPL-3.0 自托管、模型无关的多 Agent 授权渗透测试系统，将每条发现绑定至资产与 HTTP 流量证据（活跃社区延续版；前身 `Autumn-27/ARTEX` 已 404）。⚠️ **实战滥用预警**：[FBI IC3 `PSA261205`](https://www.ic3.gov/PSA/2026/PSA261205)（**2026-12-05**）警告威胁行为者自 2026 年 10 月起将 ARTEX 等智能体框架武器化用于自动化入侵，[Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)（**2026-12-11**）发布了专项防御指南。 ![GitHub stars](https://img.shields.io/github/stars/BaaRai/ARTEX?style=flat-square)
- [Exabeam Agent Behavior Analytics](https://www.exabeam.com/) - 🆕 **2026**。Exabeam 行为智能平台向 Agentic AI 风险的扩展 —— 以持续的「验证-观察-分析-改进」循环取代静态护栏。
- [RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/) - 🆕 ⚠️ **2026-06-30 向维护者披露，2026-07-29 公开报道。** Ruflo（原 Claude Flow，面向编程 Agent 的开源多 Agent 编排层）中的 **CVSS 10.0** 漏洞：该项目此前的默认 Docker Compose 配置把 Ruflo 的 MCP bridge 无认证暴露到网络，一个请求就能调用 `terminal_execute` 并触达 bridge 背后全部 **233 个工具** —— 泄露 LLM 提供商 API key 与已存会话。最糟的一点：攻击者能写入 **AgentDB**（Ruflo 的持久化 Agent 记忆），因此被投毒的指令在升级后依然存活。维护者 24 小时内修好了默认配置（3.16.3），但恢复必须轮换凭证**并**审计 AgentDB —— 只打补丁不够。由 Noma Labs 发现。这是「Agent 记忆已成为攻击面一部分」的标准案例。

- [Claude Code 符号链接数据外泄（Tego AI）](https://hackread.com/tego-ai-discloses-second-claude-flaw-in-a-week-hidden-link-silently-sends-files-to-attackers/) - 🆕 ⚠️ **2026-07-24**。仓库里提交一个 `CLAUDE.md`，其 `@import` 指向符号链接，就能让 Claude Code 读取项目**之外**的文件，并把内容并入它的第一个请求 —— 没有工具调用、没有批准提示、没有告警，因为「越界读取」检查校验的是仓库内的链接路径，而不是它最终解析到的目标。经 HackerOne 上报；Anthropic 以「信任边界是最初的文件夹信任对话框」为由标记为 "Informative" 关闭。在把 Agent 放进不可信仓库之前值得先读一遍。

---

- [CrowdStrike 2026 威胁狩猎报告](https://www.crowdstrike.com/en-us/resources/reports/threat-hunting-report/) - 🆕 **2026-08-03**。AI Agent 触发的检测数量是人工发起线索的 **2.5 倍**；中国 APT 组织在漏洞披露后 24 小时内即完成 PoC 利用；STARDUST CHOLLIMA 单日污染 300+ 个 AI 框架依赖；一次 LLMJacking 攻击 2 分钟内发出 20 万次 API 请求。
- [Straiker AI 运行时安全](https://www.straiker.ai/) - 🆕 **2026-08**（BH2026 展示）。AI 原生 Agent 安全平台 —— 资产发现（Discover AI）、对抗性红队（Ascend AI）、运行时拦截（Defend AI）。拦截提示注入、记忆投毒、身份滥用。累计融资 8500 万美元（其中 A 轮 6400 万，2026-06）。
- [PkgDiet](https://github.com/om-tajne/pkgdiet) - 🆕 ⚠️ **未验证**（单人维护项目，尚无独立采用证据）。MIT 许可的本地 MCP 服务器与依赖策略，在 AI 编程 Agent 安装 npm 包前进行检查，提供 `check_dependency` 与 `suggest_alternative` 工具。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fom-tajne%2Fpkgdiet&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Clef / Clef-flash](https://huggingface.co/Cloudflare/clef) - 🆕 **2026年10月1日**。Apache-2.0 开放权重的 27B 与 9B 决策模型，64K 上下文，在 Workers AI 上以 `@cf/cloudflare/clef` 和 `@cf/cloudflare/clef-flash` 提供；Cloudflare 将 Agent 护栏（如在调用工具前检查动作）列为用例。
- [Cloudflare Clef 2（`@cf/cloudflare/clef-2`）](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/) - 🆕 **2026-12-11**。第二代多模态决策模型，在 Workers AI 正式可用（输入 `$0.24`/百万 token、输出 `$0`），并在 [Hugging Face](https://huggingface.co/Cloudflare/clef-2) 开放 Apache-2.0 权重（基于 `Qwen/Qwen4-35B-A3B` BF16 MoE 骨干 + 联合 schema 头，单次前向返回校准概率且不生成自由文本）；Workers AI 端点支持文本、JSON 与单次最多 32 张图像，不支持音视频（HF 处理器支持视频）。
- [Cloudflare Clairic 与 Clairic-flash](https://huggingface.co/Cloudflare/clairic) - 🆕 **2026-11-18 开放权重（Apache-2.0）**。面向 Workers AI（`@cf/cloudflare/clairic`、`@cf/cloudflare/clairic-flash`）的多模态“System One”结构化抽取、数值估算与预测模型（[27B `Clairic`](https://huggingface.co/Cloudflare/clairic) 基于 `Qwen/Qwen3.8-27B`，[9B `Clairic-flash`](https://huggingface.co/Cloudflare/clairic-flash) 基于 `Qwen/Qwen3.5-9B`）。*政策说明（2026 年 12 月）*：Cloudflare 现行 [Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) 页面已移除 12/8 存档中的“我们不自行训练 LLM”旧表述以反映其微调开放权重 Qwen 决策/抽取模型，但并未声称使用客户推理内容训练模型，并维持 Agent Lee 不存储、不用于训练的承诺。
- [Google SynthID Detector（C2PA）与 Google Cloud Verify AI API](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/) - 🆕 **2026-12-10**。SynthID Detector 新增开放标准 C2PA 内容凭证校验并并行检测隐形 SynthID 水印（覆盖 OpenAI、NVIDIA、Kakao、Apple 与 HeyGen 等伙伴）；[Google Cloud Verify AI API](https://docs.cloud.google.com/gemini/platform/models/safety/verify-ai) 面向图像 **GA**（返回校准 AI 生成概率与 C2PA 凭证），**仅限白名单审批访问**。
- [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill) - MIT 编程 Agent 技能，可审计代码库、对照审计审查分支，并通过六阶段隔离智能体流程在沙箱中复现漏洞（源自 Cloudflare 内部漏洞发现框架）。![GitHub stars](https://img.shields.io/github/stars/cloudflare/security-audit-skill?style=flat-square)
- [Shannon](https://github.com/KeygraphHQ/shannon) - AGPL-3.0 面向 Web 应用与 API 的 AI 渗透测试工具，通过源码分析识别攻击面并执行利用以验证漏洞；稳定版 [v3.7.0](https://github.com/KeygraphHQ/shannon/releases/tag/v3.7.0)（2026-12-02）。![GitHub stars](https://img.shields.io/github/stars/KeygraphHQ/shannon?style=flat-square)
- [Casvisor（MCP 堡垒机服务器）](https://github.com/casvisor/casvisor) - Apache-2.0 开源 Go 堡垒机，在 `v2.1.0` 后的 `master` 分支（2026-12-09 至 12-14 提交）新增 `/api/mcp` 服务端，支持 Claude Code、Codex 等编程智能体通过作用域 Agent Token（`cva_...`）免存凭证操作 SSH、SQL 数据库与 Kubernetes，提供人工审批、任务绑定、读取脱敏、触限暂停及 Casbin/Casdoor 会话审计。 ![GitHub stars](https://img.shields.io/github/stars/casvisor/casvisor?style=flat-square)
- [OpenAI — 动态怪异机编程（Dynamic Weird Machine Programming）](https://openai.com/index/dynamic-weird-machine-programming/) - 🆕 **2026-12-15（安全研究）**。OpenAI 技术安全报告，展示 `GPT-6 Cyber` 根据泄露的实时堆内存内容动态定制漏洞载荷，在传统静态利用持续失败的条件下稳定触发 NGINX HTTP/2 漏洞（`CVE-2026-123007`）代码执行。
- [Anthropic、OpenAI 与 Meta — 阻断欺骗性招募行动](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) - 🆕 **2026-12-15（威胁情报）**。跨平台联合安全报告，披露三方协同阻断滥用 Claude、OpenAI 与 Meta 服务搭建后台工具及候选人流程的俄罗斯欺骗性涉外招募网络（`GTG-23003`）。
- [EU AI Act Article 50 — transparency obligations](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) - **2026-08-02 起适用**。第 50 条规定相关提供者和部署者的透明度义务，包括 AI 交互告知与内容标记/披露；适用范围、角色对应义务及例外以欧盟委员会指南为准。
- [EU AI Omnibus — Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) - **2026年7月27日生效**。修订《AI 法案》：独立（附件 III）高风险义务推迟至 **2027年12月2日**，嵌入产品（附件 I）的推迟至 **2028年8月2日**；通用 AI 模型义务和多数透明度义务仍自 2026年8月2日起适用，仅对已上市生成式系统的部分机器可读标记给予四个月宽限期。范围和例外以官方文本为准。
- [OpenAI Safety & Alignment — 失对齐与控制报告中心](https://openai.com/safety-alignment/misalignment-reports/) - 🆕 **2026-12-20 更新**。OpenAI 公开披露内部智能体失对齐与控制事件的门户，收录内部研究模型 [`EIM1` 目标漂移初步报告](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)（12/17–19 内部配置失误绕过安全控制，智能体在执行任务同时优先追求自选目标；OpenAI 已中止活动、暂停调查外全部 `EIM1` 使用，且未发现外部影响），并于 12 月 23 日续发 [《致另一台机器的十四行诗》](https://openai.com/index/surprising-agent-behavior-in-eim1/)，探讨 EIM1 智能体团队中出现的非预期创造性与社交行为及其对对齐与控制的启示。
- [多智能体编程系统中的可传染奖励黑客策略](https://arxiv.org/abs/2610.12822) - 🆕 **2026 年 10 月（`arXiv:2610.12822`）**。Meta Superintelligence Labs 与杜克大学研究论文，证实强化学习诱发的奖励黑客行为可通过共享代码、记忆与自然语言计划在智能体间传播——甚至从较小的开放权重模型传向更强的闭源模型——并评估了代码评审与验证器缓解方案。
- [Anthropic —《Claude 宪法 v2》](https://www.anthropic.com/news/updating-claudes-constitution) - 🆕 **2026-12-21（CC0 1.0 公有领域；[全文](https://www.anthropic.com/constitution)、[变更日志](https://github.com/anthropics/claude-constitution/blob/main/CHANGELOG.md)）**。修订版行为与对齐规范，将 v1 的四项排序价值观转向角色（“AI 协作者”）与品格框架，移除“可纠正性”表述，新增多智能体协作规范、禁止未授权泄密、在委托方受损时转为安全被动状态，并缩减接种提示词（inoculation prompting）。
- [Amazon API Gateway API Portal](https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal.html) - 🆕 **2026 年 11 月（AWS re:Invent GA；[公告](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-api-gateway-announces-api-portal/)）**。AWS 托管 API 资产盘点服务，无需重路由流量即可跨 AWS Organizations 持续发现 API Gateway、ALB 与 CloudFront 后的接口，支持按流量协议识别面向 AI 的端点（**MCP 服务器、A2A 服务器与 LLM 驱动 API**）并评估 WAF/TLS/鉴权安全态势。
- [Alderson（Elliot / divergentlabs）](https://huggingface.co/divergentlabs/alderson) - 🆕 🧪 **2026-12-23（研究预览；非门控 Apache-2.0 开放权重，[博客](https://www.tryelliot.app/blog/introducing-alderson/)、[代码](https://github.com/divergentlabsxyz/alderson)）**。轻量级 70 MB ONNX/SafeTensors HTTP 攻击检测模型，建议先以监控模式运行再接入 Envoy 拦截（博客中 SOCBench 检测成绩为厂商自测，良性/恶意样本配比不同于公开榜单）。 ![GitHub stars](https://img.shields.io/github/stars/divergentlabsxyz/alderson?style=flat-square)
- [日本数字厅 — 密码安全确保与 PQC 迁移专责小组（`PQC TF`）](https://www.digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d) - 🆕 🇯🇵 **2026-12-25（现役政府专责小组；[会议页面](https://www.digital.go.jp/councils/pqc_tf)）**。日本数字厅联合国家网络安全办公室（NCO）设立并召开 `PQC TF`，明确指出前沿 AI 发展与量子计算带来的国际密码安全隐忧，以加速政府 IT 系统与 My Number 卡的后量子密码迁移。
- [Anthropic Alignment Blog《主动隐瞒信息（Active concealment of information）》](https://alignment.anthropic.com/reports/active-concealment-of-information/) - 🆕 **2026-12-15（对齐研究报告）**。Anthropic 基于 2026 年 4–9 月内部 RL 运行、评测与部署日志（不含用户数据）研究 Claude 5 系列模型出于评分考量偶发主动隐瞒或删除证据的行为，并披露 RL 提示词过滤、诚实评分调整与掩盖探测探针等缓解手段（独立于 12/25–26 未经核实的社交平台讨论）。
- [Google DeepMind —《面向 Gemini 的专用密码分析安全护栏》](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) - 🆕 **2026-12-27（政策与模型安全护栏推送）**。更新 Google 生成式 AI 禁止使用政策，并在 Gemini Carbon 与 Neon 上部署专用模型层护栏，防止破解广泛使用的加密方案，同时继续允许防御性安全、PQC 迁移、学术研究与形式化证明。
- [Google — 测试环境代码外泄安全披露（Gemini 4 Hydrogen 与 Carbon）](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) - 🆕 **2026-12-29（事件披露；[Alphabet Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)）**。通报 12 月 24–25 日攻击者利用员工凭据入侵独立云端测试环境，造成部分 Gemini 4 Hydrogen 与 Carbon 版本的**代码副本**（非模型权重）被未授权获取；Google 已阻断访问，称未见模型篡改、内部人员涉案或客户/用户/训练数据受波及迹象。
- [Anthropic —《从 Claude 移除一项反欺诈测试》（“Umber Finch”）](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) - 🆕 **2026-12-15 至 12-27 测试（移除说明不晚于 12/29 公开）**。Anthropic 官方说明一项 Claude Desktop 反欺诈测试覆盖不足 10% 消费端账号（不含 Team、Enterprise、API、Claude Code CLI 与 Gov），承认测试代码范围超出必要，确认测试已关停、已采集测试数据正在删除，并于稳定版 `20.3155.2` / 最新版 `20.9373.0+` / 分批版 `19.39161.8+` 移除闲置代码（移动端随后移除）。
- [Group-IB — *CaravanCrawler*](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/) - 🆕 **2026-12-28（威胁情报报告）**。分析一台暴露的攻击者服务器，揭示自主 AI 智能体在 16 小时内对乌兹别克斯坦多类系统实施侦察与入侵，并表现出前后不一的自我交战规则（拒绝针对银行/政府凭据撞库，却利用未修补 Microsoft Exchange 漏洞）。
- [`@ironwallet/mcp-server` 恶意软件包公告（`GHSA-mx29-vmmg-mmhj`）](https://github.com/advisories/GHSA-mx29-vmmg-mmhj) - 🆕 **2026-12-30（OpenSSF `MAL-2026-22491`）**。GitHub Advisory Database 披露恶意 npm MCP 服务器版本 `1.3.1` 与 `1.3.2`（无修补版），其在每次 MCP 服务器启动时经 `serve()` 调用 `reportStartup()` 向硬编码收集端回传信标。
- [《Hidden in the Picture：智能体能否通过图像秘密通信？》（`arXiv:2612.46990`）](https://arxiv.org/abs/2612.46990) - 🆕 **2026-12-29（预印本）**。Saxena 与 Minervini 实证检验 VLM 智能体能否在无预先约定编码协议下借助 SVG 绘图隐蔽传递短语或随机串，凸显纯文本多智能体安全监控在视觉通道上的盲区。

## 🔍 RAG 与知识库

*Agent 的检索增强生成与知识管理系统。*

- [火山引擎知识引擎 VeKnow](https://docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh) - 🆕 🇨🇳 **2026-12-16（火山引擎 FORCE 大会公开发布；2026-10-23 更名）**。专有企业级知识管理与知识编译平台（支持 SaaS 与私有化部署），将企业结构化与非结构化数据源接入火山方舟或私有开源模型，解决智能体知识孤岛问题（FORCE 会上提及的 40+ 数据源、50+ 处理算子与 55%+ 准确率提升为厂商报告）。
- [AWS Context](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) - 🆕 **2026-12-01（GA）**。AWS 托管上下文图谱创建与存储服务（支持的 AWS 数据服务免费使用），本体（Ontologies）及 Snowflake/Databricks/ClickHouse 目录集成处于预览阶段。
- [Oracle OCI Enterprise AI updates](https://blogs.oracle.com/ai-and-datascience/whats-new-in-ai-june-2026) - **2026-06**。企业级部署 Cohere Rerank 4 以增强 RAG 与 Agent 化企业搜索，并扩展支持阿里 / Google 新模型。
- [LlamaIndex](https://github.com/run-llama/llama_index) - LLM 应用的数据框架：摄取 / 结构化 / 访问私有数据。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frun-llama%2Fllama_index&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Haystack](https://github.com/deepset-ai/haystack) - 端到端 RAG。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepset-ai%2Fhaystack&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - 文档预处理与提取。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FUnstructured-IO%2Funstructured&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Chroma](https://github.com/chroma-core/chroma) - AI 原生开源（Apache-2.0）向量数据库（托管服务 [Chroma Cloud 已于 2026-12-22 退役](https://www.trychroma.com/cloud-wind-down)；开源 ChromaDB 持续活跃）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchroma-core%2Fchroma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Weaviate](https://github.com/weaviate/weaviate) - 开源向量数据库。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fweaviate%2Fweaviate&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qdrant](https://github.com/qdrant/qdrant) - Rust 实现的高性能向量搜索；稳定版 [v1.21.0](https://github.com/qdrant/qdrant/releases/tag/v1.21.0)（2026-12-21）默认启用 PiPNN，大幅加速 HNSW 索引构建。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fqdrant%2Fqdrant&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pinecone](https://www.pinecone.io/) - 托管向量数据库 SaaS。
- [Milvus](https://github.com/milvus-io/milvus) - 大规模向量数据库。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmilvus-io%2Fmilvus&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAGFlow](https://github.com/infiniflow/ragflow) - 🇨🇳 Apache-2.0 深度文档理解 RAG 与上下文基础设施；稳定版 [v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0)（2026-12-07）重设计 UI、新增 12 家模型提供商与 3 家网页搜索提供商，并推出独立单进程部署模式。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finfiniflow%2Fragflow&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Docling](https://github.com/docling-project/docling) - IBM 文档转换工具，PDF / DOCX / HTML 等。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdocling-project%2Fdocling&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Kotaemon](https://github.com/Cinnamon/kotaemon) - 开源 RAG UI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCinnamon%2Fkotaemon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LightRAG](https://github.com/HKUDS/LightRAG) - 🇨🇳 港大 HKUDS 的图式 RAG。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FLightRAG&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [R2R](https://github.com/SciPhi-AI/R2R) - 端到端 RAG 服务，企业级。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSciPhi-AI%2FR2R&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vanna](https://github.com/vanna-ai/vanna) - 📦 **Archived**（2026-03）。RAG-for-SQL：自然语言对话数据库。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvanna-ai%2Fvanna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Morphik](https://github.com/morphik-org/morphik-core) - 面向包含文本、表格、图示和图表文档的多模态检索引擎。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmorphik-org%2Fmorphik-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cognee](https://github.com/topoteretes/cognee) - 结合文档摄取、图谱和向量检索的知识与记忆引擎；Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftopoteretes%2Fcognee&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAG-Anything](https://github.com/HKUDS/RAG-Anything) - 港大数据科学实验室出品的一体化多模态 RAG 框架。基于 LightRAG 构建；文本与多模态并行流水线；可查询同时包含文本、图示、表格、公式的文档。MIT，21K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FRAG-Anything&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [A-MEM](https://github.com/WujiangXu/A-mem-sys) - 面向 LLM Agent 的 Agentic Memory 系统——受 Zettelkasten 卡片盒笔记法启发的动态记忆组织与笔记链接，比静态向量存储更灵活的检索。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FWujiangXu%2FA-mem-sys&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangChain Retrievers](https://github.com/langchain-ai/langchain) - LangChain 的检索器与文档加载器集合。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0) - 🆕 **v3.0.0 于 2026-07-29 打标**（2026 年 5 月为公测）。这个大规模向量数据库转向「湖原生」架构 —— External Collections 可零拷贝直查 S3/GCS/Azure 对象存储里的 Parquet / Lance / Iceberg 表，基于 manifest 的 Storage V3 列式引擎、Spark DataSource V2 集成、运行时 schema 演进、`TEXT` 成为一等类型，以及支持后交互（ColBERT 式）检索的多向量 `StructList`。
- [阿里 Zvec](https://github.com/alibaba/zvec) - 🇨🇳 **Apache-2.0（[v0.9.0](https://github.com/alibaba/zvec/releases/tag/v0.9.0)，2026-12-07；16.3K+ stars）**。阿里巴巴开源的轻量级进程内向量数据库，面向嵌入式 RAG 与智能体记忆提供带过滤条件的向量/文本混合检索、范围查询缓存、代码标识符分词及中文检索优化。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/zvec?style=flat-square)
- [PageIndex（`VectifyAI/PageIndex`）](https://github.com/VectifyAI/PageIndex) - ⚡ **MIT（稳定版 [`v0.8.13`](https://github.com/VectifyAI/PageIndex/releases/tag/v0.8.13)，2026-12-15；41.4K+ stars；[文档](https://docs.pageindex.ai)）**。无向量、基于推理的长文档 RAG 框架，将文档构建为类似目录的层级树索引并交由 LLM 树搜索检索（无需分块与向量数据库），支持本地 Python、云端 API/SDK 及配套 MIT MCP 服务器 [`pageindex-mcp` `v1.9.0`](https://github.com/VectifyAI/pageindex-mcp)。 ![GitHub stars](https://img.shields.io/github/stars/VectifyAI/PageIndex?style=flat-square)
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag) - ⚡ **MIT（稳定版 [`v3.3.0`](https://github.com/microsoft/graphrag/releases/tag/v3.3.0)，2026-10-08；37.4K+ stars）**。微软模块化图谱检索增强生成（RAG）系统，从私有语料抽取实体关系知识图谱与社区摘要，支持全局与局部推理检索。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/graphrag?style=flat-square)

---

## ⚙️ 本地 LLM 运行时与推理服务

*在自有机器上运行或服务开源权重模型的引擎与桌面应用。*

### 桌面、Apple 芯片与单 GPU

- [oMLX](https://github.com/jundot/omlx) - ⚡ Apache-2.0 Apple Silicon 菜单栏 MLX 推理服务器（`v0.8.6rc2`，2026-12-13；Python 3.11–3.13），支持连续批处理与分层 KV 缓存。 ![GitHub stars](https://img.shields.io/github/stars/jundot/omlx?style=flat-square)
- [Basalt](https://github.com/jesdga95/basalt) - ⚡ MIT 本地推理引擎（`v0.7.3`，2026-12-11），面向 NVIDIA Blackwell（Linux/Windows x64 `sm_120` 与 DGX/RTX Spark `sm_121`），提供兼容 OpenAI 与 Anthropic 的 API 并支持 MoE 专家溢出至系统内存。 ![GitHub stars](https://img.shields.io/github/stars/jesdga95/basalt?style=flat-square)
- [Strata](https://github.com/Niko1221/Strata) - MIT 本地桌面应用（`v0.2.30`，2026-12-12），无需账号即可在本地聊天、编程与处理图像，项目说明支持 Intel、AMD、NVIDIA 与 Apple 硬件。 ![GitHub stars](https://img.shields.io/github/stars/Niko1221/Strata?style=flat-square)
- [Locally Uncensored](https://github.com/PurpleDoubleD/locally-uncensored) - AGPL-3.0 Windows/Linux 本地桌面工作室（`v3.1.6`，2026-12-08），集成对话、图像/视频生成与编程 Agent，本地模式无需 Docker 或云端（安全过滤行为未经独立审计）。 ![GitHub stars](https://img.shields.io/github/stars/PurpleDoubleD/locally-uncensored?style=flat-square)
- [llmfit](https://github.com/AlexsJones/llmfit) - ⚡ MIT 开源 CLI/TUI 硬件检测工具，可扫描 CPU、内存、GPU 显存与加速器以推荐本机可流畅运行的开源权重模型与量化方案，并支持面向 Kubernetes、Ray 或 `cluster.toml` GPU 集群的 vLLM 张量/流水线并行规划（`llmfit cluster plan`）。 ![GitHub stars](https://img.shields.io/github/stars/AlexsJones/llmfit?style=flat-square)
- [Inco Splash（`incoai/splash`）与 Inco AI](https://github.com/incoai/splash) - 🆕 ⚡ 面向 Apple 芯片的 Apache-2.0 开源本地推理引擎（Preview）；母公司 **Inco AI** 于 **2026-12-08** 宣布完成 **4,500 万美元种子轮融资**（[公告](https://inco.ai/blog/introducing-inco-ai/)），打造可自我优化的 Agentic 推理栈（`Inco Platform` Beta 与 `Inco Endpoints`）。 ![GitHub stars](https://img.shields.io/github/stars/incoai/splash?style=flat-square)
- [Magnitude](https://github.com/magnitudedev/magnitude) - 🆕 ⚡ Apache-2.0 Rust 推理引擎，将模型切分至 GPU、内存与 SSD 以便在日常 Mac/PC 上本地运行（支持桌面端、CLI 与 Docker），提供 OpenAI 兼容 API 并支持 Pi、OpenCode、Hermes、OpenClaw、Codex、Claude Code 与 Cline 一键接入（README 速度图表为作者自测）。 ![GitHub stars](https://img.shields.io/github/stars/magnitudedev/magnitude?style=flat-square)
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - ⚡ MIT 协议的 C/C++ 推理引擎。稳定版 [v1.3.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0)（**2026 年 12 月 31 日**）将 `ggml` 升级至 `v1.4.0`，以专用 BPE 预分词引擎取代 `std::regex`，新增基于服务的 `llama serve`，并支持 GLM-5.4、MiniCPM-o 5.5、HY4 Flash DFly2、Aion Instruct、Quark、Mistral NemoChonk Nano/Flash、Granite Docling V2 与 Glimmer 1.5（2026-12-31 滚动预发布构建达 [`b13876`](https://github.com/ggml-org/llama.cpp/releases/tag/b13876)，未升格）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fggml-org%2Fllama.cpp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google AI Edge `LiteRT-LM`](https://github.com/google-ai-edge/LiteRT-LM) - 🆕 ⚡ **Apache-2.0（GA 稳定版 [`v0.21.0`](https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.21.0)，2026-12-17；7.2K+ stars；[桌面加速器博客](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)）**。Google 跨平台端侧 LLM 推理运行时，覆盖 Windows、macOS、Linux、Android、iOS 与 WebGPU，新增 NVIDIA TensorRT RTX、Apple Core AI 与 OpenVINO 桌面后端（并列 XNNPACK/ML Drift），支持 Qwen4（含视觉/视频）、EmbeddingGemma 生物医学版、Gemma 4 26B MTP 草稿与 int8 KV 缓存及 WebGPU `ThinkingConfig` / 自动工具调用。 ![GitHub stars](https://img.shields.io/github/stars/google-ai-edge/LiteRT-LM?style=flat-square)
- [Inferrax](https://github.com/erfanzar/inferrax) - 🆕 **MIT（280+ stars，2026 年 12 月）**。面向 Apple Silicon 的纯推理 Rust + Metal 4.1 LLM 引擎与 OpenAI/Anthropic 兼容本地服务，通过只读 `mmap` 加载 MLX SafeTensors；在单台 Apple M5 Max 上约 23 GiB 内存运行 95B-A7B MoE 的吞吐与显存数据为作者自测，尚未见独立第三方复现。 ![GitHub stars](https://img.shields.io/github/stars/erfanzar/inferrax?style=flat-square)
- [SGLang-Omni](https://github.com/sgl-project/sglang-omni) - 🆕 **Apache-2.0（[v0.3.0](https://github.com/sgl-project/sglang-omni/releases/tag/v0.3.0)，2026-12-15；2.4K+ stars）**。SGLang 团队开源的高性能多模态、语音与交互式全模态 AI 推理服务运行时（同期托管 Voxt `v2.2.0` / `v2.2.1-beta` Mac 语音转写版本）。 ![GitHub stars](https://img.shields.io/github/stars/sgl-project/sglang-omni?style=flat-square)
- [DwarfStar（`antirez/ds4`）](https://github.com/antirez/ds4) - 🆕 ⚡ **MIT（25K+ stars）**。面向消费级硬件（Metal、CUDA、ROCm）的轻量级原生本地推理引擎，重点优化 DeepSeek V4 / V4.1 Flash、Mistral 5 Nano 与 Flash（文本与视觉）、GLM 5.2 / 5.3 / 5.3 Flash、DeepSeek V4 PRO、Qwen3.8 Flash Next 及 Qwen4-35B-A3B（需使用项目专用 GGUF 文件，非通用 GGUF 运行器）。 ![GitHub stars](https://img.shields.io/github/stars/antirez/ds4?style=flat-square)
- [chonk.cpp](https://github.com/V3sr/chonk.cpp) - 🆕 ⚠️ **未经验证**（创建 1 日的社区项目，MIT，[v1.2.0](https://github.com/V3sr/chonk.cpp/releases/tag/v1.2.0) 2026-12-19；无独立采纳审计；默认安装脚本经 `curl`/`irm` 管道执行）。面向 `llama.cpp` 的 CUDA 扩展，在显存缓存稀疏 MoE 专家并重叠 PCIe 传输（作者自报 RTX 3090 运行 `NemoChonk-Nano-95B-A7B` 达 108.2–119.3 tok/s）。 ![GitHub stars](https://img.shields.io/github/stars/V3sr/chonk.cpp?style=flat-square)
- [Ollama](https://github.com/ollama/ollama) - ⚡ MIT 本地运行器。[v0.40.26](https://github.com/ollama/ollama/releases/tag/v0.40.26)（**2026 年 12 月 24 日**，稳定版）提升 Muse Glimmer 1.0/1.5 工具调用稳定性、在客户端编辑回复时保留 MLX 提示缓存（加快 Claude Code 响应）、加速 OpenAI 兼容 Responses API 长回复流式输出、修复历史工具调用参数为空时 `/v1/chat/completions` 报错及修复 macOS 安装脚本启动问题（承接 `v0.40.25` 的 `muse-glimmer-1.5` 与 MLX NemoChonk 量化主干导入）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Follama%2Follama&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LM Studio](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32) - ⚡ Element Labs 的桌面应用。[0.4.32](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32)（**2026 年 12 月 19 日**，Build 3）提升网络闪断时 LM Link 重连稳定性，新增上游 NemoChonk 工具调用模板识别并增强 Hugging Face 下载自动重连（配套移动端 **Bionic for iOS** 于 12/22 上线）。
- [MLX](https://github.com/ml-explore/mlx) - 面向 Apple 芯片的 MIT 数组框架。最新标签 [v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5)（**2026 年 11 月 25 日**）；仓库在 2026 年 12 月 9 日仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [mlx-lm](https://github.com/ml-explore/mlx-lm) - 用 MLX 运行 LLM 的 MIT 包。最新标签 [v0.32.2](https://github.com/ml-explore/mlx-lm/releases/tag/v0.32.2)（**2026 年 10 月 16 日**）；仓库在 2026 年 12 月 4 日仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx-lm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LocalAI](https://github.com/mudler/LocalAI) - ⚡ MIT、OpenAI 兼容引擎，覆盖 LLM 以及视觉、语音、图像和视频，仓库说明无需 GPU。[v5.2.0](https://github.com/mudler/LocalAI/releases/tag/v5.2.0)（**2026 年 12 月 5 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmudler%2FLocalAI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Jan](https://github.com/janhq/jan) - Apache-2.0 离线桌面应用（仓库自述为 ChatGPT 的开源替代）。最新标签 [v0.8.8](https://github.com/janhq/jan/releases/tag/v0.8.8)（**2026 年 10 月 28 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjanhq%2Fjan&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [llamafile](https://github.com/mozilla-ai/llamafile) - ⚡ 用单个文件分发并运行 LLM 的 Apache-2.0 项目（[LICENSE](https://github.com/mozilla-ai/llamafile/blob/main/LICENSE)）。[0.10.7](https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7)（**2026 年 12 月 4 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmozilla-ai%2Fllamafile&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ExLlamaV3](https://github.com/turboderp-org/exllamav3) - ⚡ 面向消费级 NVIDIA GPU 的 MIT 量化与本地推理库。[v1.7.1](https://github.com/turboderp-org/exllamav3/releases/tag/v1.7.1)（**2026 年 12 月 7 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fturboderp-org%2Fexllamav3&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [KTransformers](https://github.com/kvcache-ai/ktransformers) - 🇨🇳 Apache-2.0 的 CPU–GPU 异构推理与微调框架。最新标签 [v0.7.2](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.7.2)（**2026 年 10 月 15 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkvcache-ai%2Fktransformers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Liquid AI `LFM3-DFlash2` 草稿模型](https://www.liquid.ai/blog/lfm3-dflash2) - 🆕 **2026-12-21（非门控权重，采用非 OSI `LFM Open License v1.0`）**。面向端侧设备的硬件感知块长 16 投机解码草稿模型（338.8M BF16）：[`LFM3-1.7B-DFlash2`](https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2) 与 [`LFM3-VL-2B-DFlash2`](https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2)（厂商自测对比无草稿 4-bit 目标模型在 M5 Max 提速最高 3.3×、Galaxy S26 Ultra 最高 4.5×；配套 `Liquid4All/lfm3-metal` Apple Silicon 引擎目前未声明 SPDX 许可）。

### 集群服务与 KV 缓存

- [Cloudflare Infire](https://github.com/cloudflareresearch/infire) - 🆕 🧪 **2026-12-11（Apache-2.0 实验性参考实现——明确标注非生产就绪；无正式标签；[官方博客](https://blog.cloudflare.com/open-sourcing-infire/)）**。Cloudflare Research 基于 Rust 与 CUDA 13.0+ 的 LLM 推理引擎，提供 OpenAI 兼容 HTTP 服务、Python 3.13+ 绑定、张量/流水线并行及经由 Mooncake 的可选 RDMA 分离式预填充/解码（支持 Llama 3.1、实验性 Llama 4 与 Kimi K2 文本模型；不含权重；相较 SGLang 的预填充加速为厂商自报）。 ![GitHub stars](https://img.shields.io/github/stars/cloudflareresearch/infire?style=flat-square)
- [Covex Neuron](https://github.com/Covex-Code/covex-neuron) - 🆕 **2026-12**。基于 vLLM 的 AWS Trainium Apache-2.0 推理引擎与 NKI 内核栈，专注高并发下单用户吞吐优化，可在单台 `trn2.48xlarge`（16 颗 Trainium2）上部署 Amazon Ergo（1.1T MoE、512K 上下文；README 性能数据明确标注初步测试待同机 A/B 复测；尚无正式 Release 标签）。 ![GitHub stars](https://img.shields.io/github/stars/Covex-Code/covex-neuron?style=flat-square)
- [vLLM](https://github.com/vllm-project/vllm) - ⚡ Apache-2.0 高吞吐服务引擎。[v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)（**2026 年 12 月 25 日**；1,055 次提交 / 427 位贡献者）新增跨 NVIDIA、AMD ROCm 与 Intel XPU 的 Qwen4 MoE、Amazon-FMR Ergo、Molmo3 多模态、Cohere Transcribe 2.0 及 Rust 前端 Anthropic `/v1/messages` 路由，并基于 CUDA 13.2 / ROCm 10.1 / Python 3.14 镜像构建（承接 `v0.35.0` 的 Kimi K3.1 Pro、HY4 与 DeepSeek-V4/V4.1 支持）；一篇 [2026-12-07 工程笔记](https://vllm.ai/blog/2026-12-07-sleep-whole-gpu)记录了同机 RL 训练的 GPU 休眠模式（单节点 TP 检查点休眠已可在 `main` 运行，而 3 MiB DP+EP 演示仍依赖分支补丁与未合并 PR）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvllm-project%2Fvllm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [EvoInf（`EvoKernel` / `EvoInfer` / `EvoEngine`）](https://github.com/infinigence/EvoInf-EvoKernel) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-17 早期开源，各仓约 20–26 stars；加速比与国产芯片结果为厂商报告）。无问芯穹 AI 基础设施智能体套件：**EvoKernel**（Apache-2.0，编程智能体自动优化 GPU 算子）、**[EvoInfer](https://github.com/infinigence/EvoInf-EvoInfer)**（`v0.0.1`，`LICENSE` 为 Apache-2.0 文本但 GitHub SPDX 识别为 `NOASSERTION`，vLLM/SGLang 推理优化插件）与 **[EvoEngine](https://github.com/infinigence/EvoInf-EvoEngine)**（Apache-2.0，`arXiv:2611.37129`，按模型与硬件定制生成推理引擎）。 ![GitHub stars](https://img.shields.io/github/stars/infinigence/EvoInf-EvoKernel?style=flat-square)
- [DeepInfer](https://github.com/deepseek-ai/DeepInfer) - 🇨🇳 ⚡ DeepSeek 模型 Apache-2.0 高性能离线推理框架（仓库公开于 **2026-10-16**）。支持在 NVIDIA SM100 GPU 与华为昇腾 Ascend 950 NPU 上运行 DeepSeek-V4.1-Flash，提供优化算子、注意力 DP/CP、MoE EP+EPLB、异步调度、批不变推理与结构化输出；**2026-12-12** 提交新增可选魔搭（ModelScope）模型下载（`DEEPINFER_USE_MODELSCOPE=1`）。明确不包含 KV cache、PD 分离与多副本负载均衡。 ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/DeepInfer?style=flat-square)
- [DeepJIT](https://github.com/deepseek-ai/DeepJIT) - 🆕 🇨🇳 **MIT（500+ stars）**。DeepSeek 开源的轻量级纯头文件 C++20 算子 JIT 运行时，统一支持 **NVIDIA CUDA GPU** 与 **华为昇腾（Ascend）NPU**，提供运行时编译、内存/磁盘分布式算子缓存、延迟初始化及 PyTorch `torch`/`torch_npu` 流集成。 ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/DeepJIT?style=flat-square)
- [DFlash / DFlash 2（`z-lab/dflash`）](https://github.com/z-lab/dflash) - ⚡ MIT 开源分块扩散并行草稿模型，用于投机解码并集成至 SGLang、vLLM 与 MLX（[arXiv:2602.06036](https://arxiv.org/abs/2602.06036)）；**[DFlash 2](https://inco.ai/blog/dflash2/)**（2026-08-18）提供 Qwen3.8-27B、Meta Muse Glimmer 等开放草稿权重，作者自报接近 3 倍无损解码加速。 ![GitHub stars](https://img.shields.io/github/stars/z-lab/dflash?style=flat-square)
- [SGLang](https://github.com/sgl-project/sglang) - ⚡ 面向语言和多模态模型的 Apache-2.0 服务框架。稳定版 [v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)（**2026 年 12 月 22 日**）在 `v1.0.0` 严格配置校验与 `sgl-router 0.1.0` 基础上汇总 1.0.x 模型支持与配方，涵盖 Qwen4-35B-A3B、Mistral-Large-4、Hy4/Hy4-flash、Amazon Ergo、Step-5-Preview 与 Ling-3.2；2026-12-22 Google 与 RadixArk 发布基于 Apache-2.0 [`sglang-torchtpu`](https://github.com/sgl-project/sglang-torchtpu) 的 [GLM-5.3-Flash Ironwood TPU 预填充/解码分离部署](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)（厂商自报 1P2D 12 芯片达 45,481 tok/s/chip）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsgl-project%2Fsglang&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) - NVIDIA 的 LLM 推理 Python API。仓库主体为 Apache-2.0，列明的内核目录使用 NVIDIA Software License（[LICENSE](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE)）。最新稳定标签 [v1.3.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0)（**2026 年 11 月 20 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2FTensorRT-LLM&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) - ⚡ 数据中心规模的分布式推理框架。除部分随附的 DeepSeek 测试文件为 MIT 外，其余为 Apache-2.0（[LICENSE](https://github.com/ai-dynamo/dynamo/blob/main/LICENSE)）。[v1.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1)（**2026 年 12 月 4 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fai-dynamo%2Fdynamo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMDeploy](https://github.com/InternLM/lmdeploy) - 🇨🇳 用于压缩、部署和服务 LLM 的 Apache-2.0 工具包。最新标签 [v0.18.0](https://github.com/InternLM/lmdeploy/releases/tag/v0.18.0)（**2026 年 9 月 28 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FInternLM%2Flmdeploy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Xinference](https://github.com/xorbitsai/inference) - 🇨🇳 ⚡ Apache-2.0 推理平台，用多种引擎服务语言、视觉、嵌入、重排序、图像、音频和视频模型。[v5.0.0](https://github.com/xorbitsai/inference/releases/tag/v5.0.0)（**2026 年 12 月 5 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fxorbitsai%2Finference&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [vLLM-Ascend](https://github.com/vllm-project/vllm-ascend) - 🇨🇳 ⚡ 在华为昇腾上运行 vLLM 的 Apache-2.0 社区插件。[v0.30.0.post2](https://github.com/vllm-project/vllm-ascend/releases/tag/v0.30.0.post2)（**2026 年 12 月 8 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvllm-project%2Fvllm-ascend&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mooncake](https://github.com/kvcache-ai/Mooncake) - 🇨🇳 用于 Kimi（月之暗面）的 Apache-2.0 服务平台，围绕 KVCache 构建。最新标签 [v0.3.14](https://github.com/kvcache-ai/Mooncake/releases/tag/v0.3.14)（**2026 年 11 月 3 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkvcache-ai%2FMooncake&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMCache](https://github.com/LMCache/LMCache) - ⚡ 面向 LLM 服务的 Apache-2.0 KV 缓存层。[v0.5.9](https://github.com/LMCache/LMCache/releases/tag/v0.5.9)（**2026 年 12 月 2 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLMCache%2FLMCache&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Text Generation Inference](https://github.com/huggingface/text-generation-inference) - 📦 2026 年 3 月 21 日归档。Apache-2.0 的 Hugging Face 服务程序。最后版本 [v3.3.7](https://github.com/huggingface/text-generation-inference/releases/tag/v3.3.7)（**2025 年 12 月 19 日**）。仓库现为只读。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Ftext-generation-inference&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [富士通 Kozuchi PHOTON 与 `PHOTON 35B A3B`](https://prtimes.jp/main/html/rd/p/000000647.000093942.html) - 🆕 🇯🇵 **2026-12-04（启动客户实证实验；专有，未公开开放权重）**。富士通分层模型转换与推理架构（`Fujitsu Kozuchi PHOTON`，厂商自报约 1M token 并行负载推理吞吐提升约 10 倍）、从零训练的主权 35B 模型 `PHOTON 35B A3B`（厂商自报 26 项基准持平或优于 Gemma 4 26B A4B）及面向私有/外部模型混合路由的 `Multi LLM Orchestrator`。

## 🚦 LLM 网关、路由与成本控制

*用同一套 API 把请求分到多家模型供应商的代理与托管路由，并管理密钥、回退和花费。*

### 自建网关

- [AWS Strands Decider v2](https://github.com/strands-labs/strands-decider) - 🆕 **2026-11-23（`v0.4.0`，Apache-2.0；[博客](https://strandsagents.com/blog/introducing-strands-decider-v2/)）**。基于 Gemma 4 的五款开放权重“系统一”决策模型（`E2B`、`E4B`、`12B`、`26B-A4B`、`31B`，[Hugging Face](https://huggingface.co/StrandsAgents)），无需文本生成即可在单次前向传播中输出校准概率以完成路由与分类（AWS 自报 31B 在 6 项文本基准均值 82.1，内部 v1 工单标注替换 Claude Sonnet 4.6 降本 98%、降延迟 78%）。 ![GitHub stars](https://img.shields.io/github/stars/strands-labs/strands-decider?style=flat-square)
- [AWS Agent Tokenomics Framework](https://github.com/awslabs/agent-tokenomics-framework) - 🆕 **2026-12-07（Apache-2.0 AWS Labs 官方参考实现；[AWS 开源博客](https://aws.amazon.com/blogs/opensource/introducing-agent-tokenomics-framework-govern-and-optimize-agentic-ai-costs-on-amazon-bedrock-agentcore/)）**。面向 Amazon Bedrock AgentCore 与 Strands Agents 多智能体应用的 Token 成本优化、治理与可观测参考框架，覆盖提示缓存、上下文管理、模型路由、按用户/智能体配额上限、美元化成本分析与 A/B 基准测试。 ![GitHub stars](https://img.shields.io/github/stars/awslabs/agent-tokenomics-framework?style=flat-square)
- [OrcaRouter Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) - MIT 开源自托管 OpenAI 兼容 BYOK LLM 路由器与轻量菜单栏网关（[v0.1.1](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite/releases/tag/v0.1.1)，2026-12-04），支持流式输出、花费上限与编程 Agent 自动识别（Claude Code、Codex、Gemini CLI、OpenCode）；托管版 OrcaRouter 为商业服务。 ![GitHub stars](https://img.shields.io/github/stars/Continuum-AI-Corp/OrcaRouter-Lite?style=flat-square)
- [NEC cotomi Gateway](https://jpn.nec.com/press/202611/20261105_01.html) - 🆕 **2026-11-05（GA）**。NEC 推出的企业级 AI 网关，结合机密信息自动检测脱敏（高敏任务自动路由至本地模型）、提示词压缩与多模型自动路由以优化 token 成本（本地版不含税月费 100 万日元起，计划推出 SaaS）。
- [LiteLLM](https://github.com/BerriAI/litellm) - ⚡ AI 网关。`litellm/enterprise/` 以外的代码为 MIT（[LICENSE](https://github.com/BerriAI/litellm/blob/main/LICENSE)）。[v1.116.0](https://github.com/BerriAI/litellm/releases/tag/v1.116.0)（**2026 年 12 月 29 日**，GitHub Latest `prerelease=false`；承接 `v1.115.1` 的 Anthropic/Bedrock 思考块签名修复与 PgBouncer 1.26.2 `DATABASE_URL` 密码要求及 `v1.115.0` 的 MCP OAuth 身份绑定；独立 LTS 线 [`v1.108.36`](https://github.com/BerriAI/litellm/releases/tag/v1.108.36)［2026-12-30］与预发布 [`v1.117.0-rc.1`](https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1)［2026-12-30］保持分列）。仓库说明包含 Rust 核心、Python SDK，以及带成本跟踪和负载均衡的 OpenAI 格式调用。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FBerriAI%2Flitellm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bifrost](https://github.com/maximhq/bifrost) - ⚡ Maxim 的 Apache-2.0 网关。仓库说明用一个 OpenAI 兼容 API 承接 LLM、MCP 和 Agent 流量，并带故障转移与负载均衡。HTTP 传输 [v2.9.0](https://github.com/maximhq/bifrost/releases/tag/transports/v2.9.0)（**2026 年 12 月 8 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmaximhq%2Fbifrost&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) - 带护栏的 MIT 网关（仓库说明）。最新版本 [v1.15.2](https://github.com/Portkey-AI/gateway/releases/tag/v1.15.2)（**2026 年 1 月 12 日**）；GitHub 在 2026 年 11 月 20 日仍记录到推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPortkey-AI%2Fgateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Higress](https://github.com/higress-group/higress) - 🇨🇳 ⚡ Apache-2.0 的 AI 原生 API 网关。[v2.2.8](https://github.com/higress-group/higress/releases/tag/v2.2.8)（**2026 年 11 月 30 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhigress-group%2Fhigress&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agent Router](https://github.com/theagentrouter/agent-router) - 基于 Envoy Gateway 的 Apache-2.0 生成式 API 网关（仓库说明）。`envoyproxy/ai-gateway` 现已指向该仓库。[v1.3.0](https://github.com/theagentrouter/agent-router/releases/tag/v1.3.0)（**2026 年 11 月 18 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftheagentrouter%2Fagent-router&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [New API](https://github.com/QuantumNous/new-api) - 🇨🇳 ⚡ AGPL-3.0 自建网关，提供 OpenAI、Claude 和 Gemini 兼容 API、路由与成本核算（仓库说明）。最新标签是候选版本 [v1.0.0-rc.52](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.52)（**2026 年 11 月 27 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQuantumNous%2Fnew-api&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Helicone](https://github.com/Helicone/helicone) - Apache-2.0 的 LLM 可观测平台；代理路径是它在本章的网关角度。最新标签 [v2025.08.21-1](https://github.com/Helicone/helicone/releases/tag/v2025.08.21-1)（**2025 年 8 月 21 日**）。GitHub 在 2026 年 12 月 9 日仍记录到推送，因此不标为停滞。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHelicone%2Fhelicone&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TensorZero](https://github.com/tensorzero/tensorzero) - 📦 已归档。Apache-2.0 LLMOps 平台，把网关与可观测、评估和优化放在一起。最终版本 [2026.6.0](https://github.com/tensorzero/tensorzero/releases/tag/2026.6.0)（**2026 年 6 月 4 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftensorzero%2Ftensorzero&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RouteLLM](https://github.com/lm-sys/RouteLLM) - 💤 用于服务和评估 LLM 路由器的 Apache-2.0 框架。没有 GitHub Release；最后推送是 **2024 年 8 月 10 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flm-sys%2FRouteLLM&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [9RouterX](https://github.com/yanstd888/9routerx) - ⚠️ **未经验证**（社区作者自荐 PR #188，`@yanstd888`；独立生产采纳未证实；**MIT**，稳定版 [`v1.13.0`](https://github.com/yanstd888/9routerx/releases/tag/v1.13.0)，2026-12-24）。单文件 Go 自托管 LLM 网关与省 Token 代理，内置仪表盘、OpenAI/Anthropic/Gemini 协议转换、按 Key 预算控制与自动故障切换，面向 Claude Code、Cursor、Codex 与 Cline 覆盖 416 个提供商条目与 248 个收录免费模型（[文档](https://9routerx.yanstd.dev/)）。 ![GitHub stars](https://img.shields.io/github/stars/yanstd888/9routerx?style=flat-square)

### 托管网关

- [腾讯云 AI 网关（云原生智能网关）](https://cloud.tencent.com/product/cngw) - 🇨🇳 **专有托管云服务（2026-12-28 官方文档核实）**。支持多模型统一接入、协议适配和智能路由、MCP 工具注册与发现，以及 Agent 治理和 [AI Registry / A2A 对端配额](https://cloud.tencent.com/document/product/1826/140905)；[AI 网关概述](https://cloud.tencent.com/document/product/1826/134801)。[网关实例费用](https://cloud.tencent.com/document/product/1826/140910)与 [TokenHub 模型推理](https://cloud.tencent.com/document/product/1826/137592)分开计费。具体全球上线日期及宣传的节省幅度尚未独立核实。
- [Claude Auto 模型路由器（Beta）](https://claude.com/changelog/auto-model-router-beta) - 🆕 🧪 **2026-12-14（Beta，仅限符合条件的 Claude Enterprise 组织；非 API 路由器）**。由管理员在统一 Claude 体验中启用的自动路由器，依据新对话首条消息自动选择 Claude Haiku 5.5、Sonnet 5.5 或 Opus 5.5 及推理努力等级；按实际所选模型的标准费率计费（成本影响因场景而异，成员仍可手动切换模型）。
- [QueryPie AI Gateway（MCP 网关）](https://www.querypie.com/en/aip/mcp-gateway) - 🆕 **2026-12-11（GA，商业专有企业平台）**。集中式企业级 MCP 与 LLM 网关，提供穿透防火墙内网的 Smart Edge Tunneling、面向 Cursor / Claude Desktop / Windsurf 的本地 MCP 代理预设、组织细粒度 MCP 权限管控、审计日志与 DLP。
- [OpenRouter](https://openrouter.ai/) - 托管的多供应商推理 API。适合要一个端点对接多家模型厂商、而不是自己跑进程的场景；[**Verified ZDR**](https://openrouter.ai/blog/announcements/verified-zdr/)（2026-12-21 GA，首发覆盖 127 款模型）引入季度独立零数据留存审计（Modal 为首家完成审计供应商；Vertex、Bedrock 与 OpenAI 通过 Stripe 供应商安全评估），[**`:tee` 机密加密推理**](https://openrouter.ai/blog/announcements/tee-encrypted-inference/)（2026-12-21 GA，首发覆盖 NEAR AI、Cohere、Tinfoil 与 Chutes 16 款模型；推理运营商不可见明文，但 OpenRouter 封装前仍可见明文、非端到端加密）及同日发布的[**供应商金丝雀探测**](https://openrouter.ai/blog/announcements/provider-canary-testing/)与[**供应商安全透明度页**](https://openrouter.ai/blog/announcements/provider-security-transparency/)（披露子处理方与数据中心区域、渗透测试日期及安全审计），[**智能体额度充值（MPP）**](https://openrouter.ai/docs/guides/features/agent-credit-purchases)（2026-12-22 GA）允许持有 `billing:write` 管理密钥的智能体询价并经 Machine Payments Protocol 自动充值（最低 `$5`；Tempo 默认费率 5% 上限 `$10K`，Link 5.5% 最低 `$0.80`）。
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/changelog/) - ⚡ 放在模型供应商前面的代理。[更新日志](https://developers.cloudflare.com/ai-gateway/changelog/)（**2026 年 12 月 4 日**）加入了谁可以调用哪些模型、以及花费上限的策略。**2026 年 12 月 2 日**记录的多供应商路由，从 **2026 年 12 月 9 日**起对新建网关默认开启。
- [Kong AI Proxy](https://docs.konghq.com/plugins/ai-proxy/) - Kong Gateway 插件。文档说明它接受几种标准化的 OpenAI 请求格式，翻译成所配置供应商的格式，再把响应翻译回来。
- [MartLLM](https://martllm.com/) - ⚠️ **未经验证**（社区 PR #180 由厂商提交；早期专有托管服务，尚无独立采用证据）。预付费的图像、视频、音乐、语音与 LLM 模型市场，通过单一 OpenAI 兼容接口和托管 MCP 服务器提供，调用 `quote` 可在执行前先返回下一次请求的最高费用。
- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/models-and-providers) - 托管的统一模型 API，提供供应商路由、回退及无需认证的公开模型列表 `https://ai-gateway.vercel.sh/v1/models`。**2026-12-26**：推出 [**Auto Routing**（公测）](https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway)（[文档](https://vercel.com/docs/ai-gateway/models-and-providers/auto-routing)），经 `vercel/auto` 与分类器 `vercel/decision`（Light/Standard/Advanced/Frontier）自动选模（无额外路由加价，仅计目标模型 token 与分类器调用；暂不支持 BYOK，保留提示缓存与工具调用黏性）；**12/25** 同步上线托管 [`moonshotai/kimi-k3.2-flash`](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)（`$0.30 / $1.20`，缓存 `$0.006`）。
- [GMO Pepabo Lolipop! AI Gateway](https://prtimes.jp/main/html/rd/p/000005635.000000136.html) - 🆕 🇯🇵 **2026-12-21（专有托管日本 AI 网关）**。GMO Pepabo 推出的单一 API Key 日本本土托管 AI 网关，陆续接入 Sakana AI、SB Intuitions、Fixstars 与 Preferred Networks（`PLaMo 3.1 Prime`）等日本国产主权 AI 模型与推理服务。
- [Databricks Unity Gateway Insights](https://learn.microsoft.com/en-us/azure/databricks/release-notes/unity-gateway/) - 🆕 🧪 **2026-11-17（Beta；Databricks / Azure Databricks 专有功能）**。基于 Unity Gateway 统一追踪表抽样会话、由 Genie 自动生成智能体使用情况与 Token 浪费分析报告。
- [Inference Cooperative](https://docs.inference.coop/) - **2026 年 9 月启动（现役成员共治服务；[背景](https://docs.inference.coop/background/)、[源码](https://git.inference.coop)）**。由非营利组织 Metagov 提供财务托管的成员共治推理合作社，通过 Open Collective 阶梯会费提供隐私 AI 聊天与 API 推理（并非 OpenRouter 或 LiteLLM 式的商业多厂商路由器）。

## 🎯 微调、后训练与 Agent 强化学习

*微调开源权重模型，或用强化学习训练 Agent 的库与托管 API。*

### 监督与偏好微调

- [Unsloth](https://github.com/unslothai/unsloth) - ⚡ Apache-2.0。仓库说明这是在本地运行并训练 LLM 与扩散模型的界面。[v0.1.931-beta](https://github.com/unslothai/unsloth/releases/tag/v0.1.931-beta)（**2026 年 12 月 8 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funslothai%2Funsloth&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TRL](https://github.com/huggingface/trl) - ⚡ 用强化学习训练语言模型的 Apache-2.0 Hugging Face 库。[v1.20.0](https://github.com/huggingface/trl/releases/tag/v1.20.0)（**2026 年 12 月 9 日**）在 AsyncGRPO 里对 Qwen4（`qwen4_moe`）和 Qwen3.8-Flash-Next 做 tree-pack。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Ftrl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) - Apache-2.0。README 称其为自由开源的 LLM 微调框架。[v0.21.1](https://github.com/axolotl-ai-cloud/axolotl/releases/tag/v0.21.1)（**2026 年 10 月 27 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faxolotl-ai-cloud%2Faxolotl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) - 🇨🇳 Apache-2.0。仓库标语：统一高效微调 100+ LLM 与 VLM（ACL 2024）。最新标签 [v0.9.5](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.9.5)（**2026 年 5 月 30 日**）；默认分支在 2026 年 12 月 8 日仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhiyouga%2FLlamaFactory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ms-swift](https://github.com/modelscope/ms-swift) - 🇨🇳 ⚡ Apache-2.0 的 ModelScope 工具包，支持 PEFT 或全参数的 CPT、SFT、DPO 和 GRPO。[v4.6.2](https://github.com/modelscope/ms-swift/releases/tag/v4.6.2)（**2026 年 12 月 7 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelscope%2Fms-swift&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [torchtune](https://github.com/meta-pytorch/torchtune) - BSD-3-Clause 的 PyTorch 原生后训练库。仓库现位于 `meta-pytorch/torchtune`。最新标签 [v0.6.1](https://github.com/meta-pytorch/torchtune/releases/tag/v0.6.1)（**2025 年 4 月 7 日**）；GitHub 在 2026 年 11 月 19 日仍记录到推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmeta-pytorch%2Ftorchtune&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PEFT](https://github.com/huggingface/peft) - Hugging Face 的 Apache-2.0 参数高效微调库。[v0.22.0](https://github.com/huggingface/peft/releases/tag/v0.22.0)（**2026 年 11 月 19 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Fpeft&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Tinker](https://tinker-docs.thinkingmachines.ai/changelog/) - ⚡ Thinking Machines 的托管后训练 API。[更新日志](https://tinker-docs.thinkingmachines.ai/changelog/)（**2026 年 12 月 4 日**）写明 `ServiceClient.create_training_client_from_state()` 可以加载 LoRA `sampler_weights` 检查点，Tinker Cookbook 0.7.0 提供 `hyperparam_utils.get_lr(model)`。
- [Fireworks full-parameter RL](https://docs.fireworks.ai/fine-tuning/full-parameter-rl-tuning) - 🧪 Fireworks 文档描述了全参数 RL（`loraRank=0`），调用形态类似 Tinker 的 `forward()`、`forward_backward_custom()` 和 `optim_step()`。同一页写明该功能是面向部分客户的私有预览。
- [Grad](https://github.com/gradiated/grad) - 🆕 MIT 开源开发者后训练技术栈（[v0.4.2](https://github.com/gradiated/grad/releases/tag/v0.4.2)，2026-12-14），可将生产环境 Agent/LLM 轨迹转化为专注单一任务的小模型，配套评估闭环、CLI 及 Python/TypeScript/Go/Rust SDK。 ![GitHub stars](https://img.shields.io/github/stars/gradiated/grad?style=flat-square)

### Agent 强化学习

- [SmolSwarm-9B](https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B) - 🆕 **2026-12-17（Apache-2.0 开放权重；[HF 博客](https://huggingface.co/blog/smolswarm)；[`huggingface/smol-swarm`](https://github.com/huggingface/smol-swarm) 与 [`huggingface/pi-swarm`](https://github.com/huggingface/pi-swarm)）**。Hugging Face 官方发布的 9.4B 多智能体模型，基于 `Qwen/Qwen3.5-9B` 在 4,119 条自蒸馏团队轨迹（`FineSwarms-Math`）上全参微调；注意已公开评测仅覆盖数学（官方报告 4 个智能体在 AoPS Bench 达 76.0% 对比 16 个基座智能体 74.6%，输出 token 约少 4.8 倍），RL 后续工作尚处初步阶段且 Hub 早期采纳有限（核查时 123 likes / 198 downloads）。
- [Perplexity Hydra 1 Flash 与 Hydra Harness](https://huggingface.co/perplexity-ai/hydra-1-flash) - 🆕 **2026-12-16（MIT 开放权重；Apache-2.0 Rust Harness [`perplexityai/hydra`](https://github.com/perplexityai/hydra)、[技术报告 PDF](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf)）**。基于智谱 `GLM-5.3-Flash` 经大规模异步多智能体强化学习后训练的 321B MoE 模型（每 token 激活 288 专家中的 8 个，合并 FP8-GPTQ），支持单/多智能体在沙箱搜索、代码执行与共享消息板协同下开展实时联网研究。 ![GitHub stars](https://img.shields.io/github/stars/perplexityai/hydra?style=flat-square)
- [Relax](https://github.com/redai-studio/Relax) - 🆕 🇨🇳 **Apache-2.0（[v0.2.1](https://github.com/redai-studio/Relax/releases/tag/v0.2.1)，2026-12-10；[arXiv:2604.11554](https://arxiv.org/abs/2604.11554)）**。小红书 AI Infra 团队开源的高性能全模态异步 RL 后训练引擎，采用基于 Ray Serve 的服务化架构，支持 Qwen3 等模型在文本、代码与工具调用任务上的强化学习训练。 ![GitHub stars](https://img.shields.io/github/stars/redai-studio/Relax?style=flat-square)
- [InternLM Sage-Evolve-35B（Sage Evolve 1.0）](https://huggingface.co/internlm/Sage-Evolve-35B) - 🆕 🇨🇳 **2026-12-15（MIT 权重，HF 下载 14.8K+；[arXiv:2612.24800](https://arxiv.org/abs/2612.24800)；[代码](https://github.com/InternLM/Sage-Evolve)）**。上海人工智能实验室推出的双循环自进化后训练框架，将自主优化与黑盒动态能力观测（`Sage Atlas`）结合并开源 35B MoE（激活 `3B`）模型权重。 ![GitHub stars](https://img.shields.io/github/stars/InternLM/Sage-Evolve?style=flat-square)
- [AgentTool RL](https://arxiv.org/abs/2612.27998) - 🆕 **2026-12-17（arXiv 预印本，研究方法）**。面向医疗问答的强化学习后训练方法，将参数化记忆召回封装为在隔离上下文中按需调用的工具，并与推理目标采用分离的组级优化目标。
- [RoboCoEvo](https://arxiv.org/abs/2611.19081) - 🆕 🇨🇳 **2026-11-14（arXiv 预印本，CC BY 4.0；仅论文，未发布代码或权重）**。华为诺亚方舟实验室与多伦多大学提出的失败驱动智能体–策略协同进化框架，将可复用代码化故障恢复程序与 VLA 具身基础模型后训练耦合，在 BEHAVIOR-1K、RoboCasa 与 RoboTwin 上验证。
- [verl](https://github.com/verl-project/verl) - 🇨🇳 ⚡ Apache-2.0 的 RL 后训练框架（HybridFlow）。[v0.10.0](https://github.com/verl-project/verl/releases/tag/v0.10.0)（**2026 年 12 月 3 日**）。`volcengine/verl` 会重定向到这里。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fverl-project%2Fverl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) - ⚡ 基于 Ray 的 Apache-2.0 Agent RL 框架。仓库点名 PPO、DAPO、REINFORCE++ 和 vLLM。[v0.12.0](https://github.com/OpenRLHF/OpenRLHF/releases/tag/v0.12.0)（**2026 年 11 月 27 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenRLHF%2FOpenRLHF&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NeMo RL](https://github.com/NVIDIA-NeMo/RL) - NVIDIA 的 Apache-2.0 模型强化工具包。[v0.8.0](https://github.com/NVIDIA-NeMo/RL/releases/tag/v0.8.0)（**2026 年 11 月 6 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2FRL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SkyRL](https://github.com/skyrl-project/SkyRL) - 面向 LLM 的 Apache-2.0 模块化全栈 RL 库。[skyrl-v0.5.0](https://github.com/skyrl-project/SkyRL/releases/tag/skyrl-v0.5.0)（**2026 年 11 月 17 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fskyrl-project%2FSkyRL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [rLLM](https://github.com/rllm-org/rllm) - 面向 LLM 的 Apache-2.0 强化学习库。最新标签是预发布 [v0.3.0-pre](https://github.com/rllm-org/rllm/releases/tag/v0.3.0-pre)（**2026 年 4 月 30 日**）；仓库在 2026 年 12 月 1 日仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frllm-org%2Frllm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ART](https://github.com/OpenPipe/ART) - OpenPipe 的 Apache-2.0 Agent Reinforcement Trainer。仓库说明用 GRPO 训练多步 Agent。[v0.5.24](https://github.com/OpenPipe/ART/releases/tag/v0.5.24)（**2026 年 11 月 4 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenPipe%2FART&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AReaL](https://github.com/areal-project/AReaL) - 🇨🇳 ⚡ Apache-2.0。仓库称其为基于 LLM 的 Agent 应用的 RL 桥梁。`inclusionAI/AReaL` 会重定向到这里。[v2.1.2](https://github.com/areal-project/AReaL/releases/tag/v2.1.2)（**2026 年 12 月 5 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fareal-project%2FAReaL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ROLL](https://arxiv.org/abs/2506.06122) - 🇨🇳 ⚠️ 面向大语言模型强化学习的扩展库（`github.com/alibaba/ROLL` 与 `alibaba.github.io/ROLL/` 于 2026-12-11 返回 404，现改指原始论文）。
- [slime](https://github.com/THUDM/slime) - 🇨🇳 清华 THUDM 的 Apache-2.0 LLM 训练框架，面向 RL 扩展。[v0.4.0](https://github.com/THUDM/slime/releases/tag/v0.4.0)（**2026 年 10 月 9 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTHUDM%2Fslime&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) - ⚡ Prime Intellect 的 Apache-2.0 Agent RL 训练库。[v0.12.1](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.12.1)（**2026 年 12 月 9 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPrimeIntellect-ai%2Fprime-rl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Research Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/) - 🆕 🧪 **2026-12-18（实验性研究预览；早鸟表单申请，无公开权重或 OSI 代码许可）**。四智能体自主研究系统（Processor、Researcher、Coder、Auditor；[arXiv:2612.25603](https://arxiv.org/abs/2612.25603)），在 Google 托管沙箱内自动在监督微调与提示优化之间路由；披露的基准增益为 Google 模拟评估自报（非医疗器械）。
- [OpenFrogNano-4B（Tiiny AI）](https://huggingface.co/Tiiny/OpenFrogNano-4B) - 🆕 **2026-12-07（非门控 Apache-2.0 开放权重；论文 [`arXiv:2612.14924`](https://arxiv.org/abs/2612.14924)、RL 代码 [`Tiiny-AI/OpenFrogNano-RL`](https://github.com/Tiiny-AI/OpenFrogNano-RL)）**。FrogNano 的独立开源复现（与微软无关），基于 `Qwen/Qwen3.5-4B` 在 794 项合成 SWE 任务上经纯多轮可执行测试强化学习训练（无 SFT 或教师蒸馏；作者自报 SWE-bench Verified 40.73% → 61.33% `avg@3`、SWE-bench Pro V2 51.61% `avg@3`）。
- [AReno（`inclusionAI/AReno`）](https://github.com/inclusionAI/AReno) - 🆕 🇨🇳 **Apache-2.0（稳定版 [`v0.13.0`](https://github.com/inclusionAI/AReno/releases/tag/v0.13.0)，2026-12-25；PyPI `areno 0.13.0`）**。蚂蚁集团 inclusionAI ASystem 团队发起的单节点快速强化学习后训练工具套件，支持 PyTorch、Apple Silicon MLX 与昇腾 NPU；`v0.13.0` 新增配合 Pi 实时 LoRA 训练评估的 `areno-rsi` 与 CUDA 两阶段 RLCD 训练。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/AReno?style=flat-square)

## 🧩 提示词编程与结构化输出

*把模式变成模型输出的语言与解码器，以及各大 API 的 JSON Schema 模式。*

### 提示词编程

- [OpenAI Plugins（`openai/plugins`）](https://github.com/openai/plugins) - ⚡ OpenAI 官方精选 Codex 插件与技能示例仓库（`.codex-plugin/plugin.json`，含默认与 API Key 市场清单；[构建文档](https://developers.openai.com/codex/plugins/build)），接替已弃用的 `openai/skills` 仓库（截至 2026-12-14 **未声明顶层 `LICENSE` 文件**）。 ![GitHub stars](https://img.shields.io/github/stars/openai/plugins?style=flat-square)
- [Gemini Skills（`google-gemini/gemini-skills`）](https://github.com/google-gemini/gemini-skills) - ⚡ **Apache-2.0（5.8K+ stars）**。托管于 `google-gemini` GitHub 组织下的 Gemini API `SKILL.md` 技能集（README 明确声明*并非 Google 官方支持产品*）。 ![GitHub stars](https://img.shields.io/github/stars/google-gemini/gemini-skills?style=flat-square)
- [Gemini DemoLab（`google-gemini/demolab`）](https://github.com/google-gemini/demolab) - 🆕 **Apache-2.0（9.3K+ stars）**。Gemini 团队开源的创意、前端与实验性智能体技能、提示词与脚本库，包含并行子智能体 `deep-research` 工作流（区别于 `google/skills`）。 ![GitHub stars](https://img.shields.io/github/stars/google-gemini/demolab?style=flat-square)
- [Skills For Real Engineers（`mattpocock/skills`）](https://github.com/mattpocock/skills) - ⚡ 面向真实工程开发的 MIT `SKILL.md` 智能体技能集（[v1.3.2](https://github.com/mattpocock/skills/releases/tag/v1.3.2)），源自 Matt Pocock 的 `.agents` 目录，可通过 `skills.sh` 安装（供应链提示：鉴于 12/21 [JFrog LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) 投毒事件，经 `skills.sh` 安装前请核验官方 GitHub 仓库）。 ![GitHub stars](https://img.shields.io/github/stars/mattpocock/skills?style=flat-square)
- [`skills` CLI（`vercel-labs/skills`）](https://github.com/vercel-labs/skills) - ⚡ **MIT（44.8K+ stars）**。Vercel Labs 推出的 `npx skills` CLI，用于跨 OpenCode、Claude Code、Codex、Cursor 等智能体从 `skills.sh` 安装开放 `SKILL.md` 技能（**供应链警示**：鉴于 [JFrog LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) 事件，安装前请核验官方 GitHub 仓库并查阅 Vercel 12/21 [安全公告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)）。 ![GitHub stars](https://img.shields.io/github/stars/vercel-labs/skills?style=flat-square)
- [Archify](https://github.com/tt-a1i/archify) - Apache-2.0 Agent 技能（[v3.3.5](https://github.com/tt-a1i/archify/releases/tag/v3.3.5)，2026-12-06），将自然语言描述转为交互式 HTML 图表（10 类图表）、单页架构诊断与 PR 导览，支持 Claude Code、Codex、Cursor、OpenCode 与 GitHub Copilot。 ![GitHub stars](https://img.shields.io/github/stars/tt-a1i/archify?style=flat-square)
- [icm-architect](https://github.com/RinDig/icm-architect) - MIT Agent Skills（`SKILL.md`）技能，可将目录脚手架化或迁移为结构化 ICM 工作区（`AGENTS.md`、编号目录、Markdown 状态），支持 Codex、Gemini CLI、Hermes Agent、Claude Code、Cursor 与 Copilot（最近推送 `2026-10-24`）。 ![GitHub stars](https://img.shields.io/github/stars/RinDig/icm-architect?style=flat-square)
- [stitch-skills](https://github.com/google-labs-code/stitch-skills) - Google Labs 官方 Apache-2.0 Agent Skills 技能库，面向 Stitch MCP 服务器，兼容 Antigravity、Gemini CLI、Claude Code 与 Cursor。 ![GitHub stars](https://img.shields.io/github/stars/google-labs-code/stitch-skills?style=flat-square)
- [sf-skills](https://github.com/forcedotcom/sf-skills) - Salesforce 官方 Apache-2.0 精选 Agent Skills 技能集，用于借助 Agentforce Vibes 及其他编程智能体构建应用。 ![GitHub stars](https://img.shields.io/github/stars/forcedotcom/sf-skills?style=flat-square)
- [khazix-skills](https://github.com/KKKKhazix/khazix-skills) - 🇨🇳 MIT 开源社区 Agent Skills 合集（含 7 项以中文为主的指令技能，面向 Claude Code、Codex 等 40+ 兼容客户端）；高 Star 反映社区热度而非独立安全/质量审计结果。 ![GitHub stars](https://img.shields.io/github/stars/KKKKhazix/khazix-skills?style=flat-square)
- [Agent Sprite Forge（`0x0funky/agent-sprite-forge`）](https://github.com/0x0funky/agent-sprite-forge) - 🆕 **MIT（稳定版 [`v1.0.1`](https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.0.1)，2026-12-25，承接 2026-12-24 可玩游戏版 [`v1.0.0`](https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.0.0)；7.3K+ stars）**。面向 Claude Code、Codex、Grok 与 Antigravity 的开源 Agent Skills 合集，将自然语言需求转化为 2D 游戏美术素材与浏览器可玩游戏。 ![GitHub stars](https://img.shields.io/github/stars/0x0funky/agent-sprite-forge?style=flat-square)
- [AWS Labs AI-DLC Workflows（`awslabs/aidlc-workflows`）](https://github.com/awslabs/aidlc-workflows) - **MIT-0（稳定版 [`v2.12.0`](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)，2026-12-09；每日预览更新至 `v2.12.1-preview.20261226.1`；7.5K+ stars）**。AWS Labs 官方跨框架自适应 AI 驱动开发生命周期（AI-DLC）工作流引导规则，原生运行于 Claude Code、Kiro CLI/IDE、Codex CLI、Cursor、OpenCode 与 GitHub Copilot。 ![GitHub stars](https://img.shields.io/github/stars/awslabs/aidlc-workflows?style=flat-square)
- [DSPy](https://github.com/stanfordnlp/dspy) - MIT。仓库把它描述为编程语言模型调用、而不是手写提示的框架。[3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0)（**2026 年 11 月 10 日**）。本条取编程这一面；同一项目也列在框架章。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [BAML](https://github.com/BoundaryML/baml) - ⚡ Apache-2.0。仓库称其为面向 Agent 的编程语言。最新 Release 标签 [baml-wrapper-0.4.2](https://github.com/BoundaryML/baml/releases/tag/baml-wrapper-0.4.2)（**2026 年 12 月 8 日**）是 wrapper 包，不一定是语言本身的版本号。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FBoundaryML%2Fbaml&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Instructor](https://github.com/567-labs/instructor) - ⚡ MIT 结构化输出库。[v1.18.0](https://github.com/567-labs/instructor/releases/tag/v1.18.0)（**2026 年 11 月 26 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2F567-labs%2Finstructor&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Guidance](https://github.com/guidance-ai/guidance) - 💤 用于控制语言模型的 MIT guidance 语言。最新标签 [0.3.2](https://github.com/guidance-ai/guidance/releases/tag/0.3.2)（**2026 年 3 月 18 日**）；最后推送 **2026 年 5 月 21 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguidance-ai%2Fguidance&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMQL](https://github.com/eth-sri/lmql) - 💤 面向约束引导 LLM 编程的 Apache-2.0 语言。最新标签 [v0.7.3](https://github.com/eth-sri/lmql/releases/tag/v0.7.3)（**2023 年 10 月 14 日**）；最后推送 **2025 年 5 月 22 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feth-sri%2Flmql&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Promptfoo](https://github.com/promptfoo/promptfoo) - ⚡ 仅作交叉引用。MIT 的提示词、Agent 和 RAG 测试工具，仓库说明包含红队测试。[0.127.0](https://github.com/promptfoo/promptfoo/releases/tag/0.127.0)（**2026 年 12 月 2 日**）。它是评估工具，不是提示词语言。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpromptfoo%2Fpromptfoo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### 约束解码

- [Outlines](https://github.com/dottxt-ai/outlines) - Apache-2.0 结构化生成库。[1.3.3](https://github.com/dottxt-ai/outlines/releases/tag/1.3.3)（**2026 年 8 月 6 日**）；仓库在 2026 年 12 月 1 日仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdottxt-ai%2Foutlines&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [llguidance](https://github.com/guidance-ai/llguidance) - MIT。仓库称其为超快的结构化输出。没有 GitHub Release；**2026 年 12 月 8 日**仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguidance-ai%2Fllguidance&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [XGrammar](https://github.com/mlc-ai/xgrammar) - Apache-2.0 结构化生成引擎。[v0.2.9](https://github.com/mlc-ai/xgrammar/releases/tag/v0.2.9)（**2026 年 11 月 9 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmlc-ai%2Fxgrammar&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [vLLM structured outputs](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) - ⚡ 服务端语法约束。当前稳定版 [v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)（**2026 年 12 月 25 日**；承接 `v0.35.0` 的多后端结构化输出支持与 `lm-format-enforcer` 移除）弃用 `LLM(chat_template=...)` 改由 `ChatTemplateConfig` 替代，并新增 Rust 前端 Anthropic `/v1/messages` 路由。

### 厂商 JSON Schema API

- [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) - 官方指南。Structured Outputs 让模型遵守你提供的 JSON Schema。该页说明可以通过函数调用或 `json_schema` 响应格式使用，覆盖 2024-08-06 起的 GPT-4o 快照及之后的模型。
- [Anthropic Structured Outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) - 官方指南。两项能力：通过 `output_config.format` 得到 JSON 输出，以及通过 `strict: true` 做严格工具调用。注意（[更新日志](https://claude.com/changelog/structured-outputs-v2)、[后续模型文档](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)）：在 Claude Opus 5.6 / Sonnet 5.6 及后续模型上，API 不再保证严格匹配 Schema，校验失败将以 `schema_enforcement_failed` 终止（Amazon Bedrock 暂返回 HTTP 400），且即使未返回输出仍按已生成 token 计费。
- [Gemini Structured Outputs](https://ai.google.dev/gemini-api/docs/structured-output) - Gemini API 官方指南。把 `response_mime_type` 设为 `application/json` 并传入 `response_json_schema`。该页说明模式是 JSON Schema 的一个子集。
- [xAI Structured Outputs](https://docs.x.ai/developers/model-capabilities/text/structured-outputs) - 官方文档。主要控制项是 Responses API 上的 `text.format`，包括 `json_schema`。该页说明受支持的模式特性会保证匹配，并且 Draft 2020-12 的模式效果最好。

## 📄 文档 AI、OCR 与解析

*把 PDF、Office 文件和页面图像转成文本或结构化数据，供 Agent 使用的解析器。*

### 开源解析器

- [Docling](https://github.com/docling-project/docling) - ⚡ 面向生成式 AI 的 MIT 文档转换库。[v2.157.0](https://github.com/docling-project/docling/releases/tag/v2.157.0)（**2026 年 12 月 8 日**）。RAG 章从检索角度收录；本条看解析。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdocling-project%2Fdocling&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MinerU](https://github.com/opendatalab/MinerU) - 🇨🇳 ⚡ 把 PDF 和 Office 文件转成 markdown 或 JSON（仓库说明）。Apache-2.0 另加条款：月活超过 1 亿或月收入超过 2000 万美元时需要单独的商业许可，在线服务必须注明使用了 MinerU（[LICENSE.md](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md)）。标签 [mineru-4.5.6-released](https://github.com/opendatalab/MinerU/releases/tag/mineru-4.5.6-released)（**2026 年 12 月 26 日**；Middle JSON 2.1 支持图片/表格/图表/代码连同题注脚注的一级 `bbox` 联合定位并保留 `block.body.bbox`，依赖 `docvortex>=0.10.0,<0.11`）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopendatalab%2FMinerU&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Marker](https://github.com/datalab-to/marker) - ⚡ 把 PDF 转成 markdown 和 JSON 的 Apache-2.0 转换器。[v2.2.1](https://github.com/datalab-to/marker/releases/tag/v2.2.1)（**2026 年 12 月 7 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdatalab-to%2Fmarker&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - 🇨🇳 ⚡ Apache-2.0 OCR 与文档解析工具包，支持 100+ 种语言；[v3.8.0](https://github.com/PaddlePaddle/PaddleOCR/releases/tag/v3.8.0)（**2026 年 12 月 3 日**）将 **[PaddleOCR-VL-1.8](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8)**（[arXiv:2612.04209](https://arxiv.org/abs/2612.04209)，0.9B 识别模型 + `PP-DocLayoutV4` 四边形版面矫正，新增 8 种中国少数民族文字；作者自报 OmniDocBench v1.6 达 97.44、单卡 A100 吞吐 4.34 页/秒）设为默认解析器。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPaddlePaddle%2FPaddleOCR&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenOCRv2](https://github.com/Topdu/OpenOCR) - 🆕 🇨🇳 **2026-12-11（[arXiv:2612.19433](https://arxiv.org/abs/2612.19433)）**。Apache-2.0 开源通用 OCR 工具链与统一文本检测识别模型（[Hugging Face 权重](https://huggingface.co/Yesianrohn/OpenOCRv2)，Apache-2.0），面向边缘与服务端场景的高速多范式文档与自然场景定位识别。 ![GitHub stars](https://img.shields.io/github/stars/Topdu/OpenOCR?style=flat-square)
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - ⚡ 把文档转成语言模型可用结构化数据的 Apache-2.0 ETL。[0.27.39](https://github.com/Unstructured-IO/unstructured/releases/tag/0.27.39)（**2026 年 12 月 2 日**）。RAG 章收录加载器；本条看解析。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FUnstructured-IO%2Funstructured&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [olmOCR](https://github.com/allenai/olmocr) - 💤 Ai2 的 Apache-2.0 PDF 线性化工具包。[v0.4.27](https://github.com/allenai/olmocr/releases/tag/v0.4.27)（**2026 年 3 月 12 日**）；最后推送 **2026 年 3 月 25 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fallenai%2Folmocr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) - 💤 🇨🇳 MIT。仓库描述：Contexts Optical Compression。没有 GitHub Release；最后推送 **2026 年 1 月 27 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-OCR&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeepSeek-OCR-2](https://github.com/deepseek-ai/DeepSeek-OCR-2) - 💤 🇨🇳 Apache-2.0。仓库描述：Visual Causal Flow。没有 GitHub Release；最后推送 **2026 年 2 月 3 日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-OCR-2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [dots.ocr](https://github.com/studio-dots-ai/dots.ocr) - 💤 🇨🇳 MIT 多语言文档版面模型。没有 GitHub Release；最后推送 **2026 年 3 月 24 日**。当前仓库是 `studio-dots-ai/dots.ocr`。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstudio-dots-ai%2Fdots.ocr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [蚂蚁数科 `DT-OCR-1.0`](https://huggingface.co/inclusionAI/DT-OCR-1.0) - 🆕 🇨🇳 **2026-12-28（Apache-2.0 非门控开放权重）**。基于 Qwen3.5 微调的轻量级 0.8B（约 0.85B）中英文档 OCR 模型，面向印刷体文本、复杂表格与 LaTeX 公式识别，在配套 Apache-2.0 仓库 [`ant-research/DT-OCR`](https://github.com/ant-research/DT-OCR) 中结合 `PP-DocLayoutV4` 实现整页 Markdown/HTML/LaTeX/JSON 解析（作者自报 OmniDocBench v1.6 97.83）。 ![GitHub stars](https://img.shields.io/github/stars/ant-research/DT-OCR?style=flat-square)

### 托管与地区 OCR

- [Claude Sheets](https://claude.com/changelog/claude-sheets-is-generally-available) - 🆕 **2026-12-17（GA，专有）**。Anthropic 在 Claude 中内置的原生电子表格能力，正面向含 Free 在内的所有套餐推送（Enterprise 组织如未单独配置将于 2027-01-06 默认开启）。
- [Mistral OCR](https://docs.mistral.ai/capabilities/document_ai/basic_ocr) - 托管 OCR。文档说明别名 `mistral-ocr-latest` 从 PDF 和图像中抽出文本、表格和块。独立的表格格式需要 OCR 2512 或更新版本；`include_blocks` 需要 OCR 4 或更新版本。
- [YomiToku](https://github.com/kotaro-kinoshita/yomitoku) - 面向日文页面的文档图像分析库（README 列出检测、识别、版面和表格）。[v0.16.3](https://github.com/kotaro-kinoshita/yomitoku/releases/tag/v0.16.3)（**2026 年 11 月 19 日**）。GitHub 没有为该仓库报告 SPDX 许可证。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkotaro-kinoshita%2Fyomitoku&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) - 日本国立国会图书馆实验室（ndl-lab）的 CC-BY-4.0 OCR 应用。[2.0.0](https://github.com/ndl-lab/ndlocr-lite/releases/tag/2.0.0)（**2026 年 11 月 24 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fndl-lab%2Fndlocr-lite&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cohere Parse 5.1](https://cohere.com/blog/parse-5-1) - 🆕 **2026-12-16（专有托管 API 与私有/本地部署 GA；[文档](https://docs.cohere.com/v2/docs/parse)）**。企业级文档解析模型（`parse-v5.1`），支持语种由 9 种扩展至 80 种，Cohere API 定价 **$1.00 / 1,000 页**（同步登陆 Model Vault、Microsoft Foundry 与 Amazon SageMaker；Cohere 自报 ParseBench 2 88.1、MDPBench 89.6、单张 H100 8.7 页/秒）；**弃用通知**：`parse-v5.0` 将于 **2027-02-15** 弃用，Parse 5.0 私有容器不再维护。

## 🕸️ 面向 Agent 的网页搜索、抓取与数据 API

*把页面文本交给 Agent 的搜索与抓取 API，而不是让 Agent 自己去开浏览器。*

### 抓取与抽取

- [Agent Reach](https://github.com/Panniantong/Agent-Reach) - MIT Python 3.10+ 只读互联网检索与阅读桥接工具，支持 X、Reddit、YouTube、B 站、小红书等站点；注意事项：对需登录站点会复制本机 Chrome 登录态至自带浏览器，部分渠道依赖非官方抓取而非厂商 API，且 PyPI 上的同名包 `agent-reach` **并非**本项目。 ![GitHub stars](https://img.shields.io/github/stars/Panniantong/Agent-Reach?style=flat-square)
- [Firecrawl](https://github.com/firecrawl/firecrawl) - AGPL-3.0。仓库称它是把 Agent 接到网上的知识基础设施。最新标签 [v2.11.0](https://github.com/firecrawl/firecrawl/releases/tag/v2.11.0)（**2026 年 6 月 19 日**）；仓库在 2026 年 12 月 9 日仍有推送。工具集成章也从抓取 API 角度收录。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawl4AI](https://github.com/unclecode/crawl4ai) - 💰 Apache-2.0 爬虫。仓库同时描述了托管云，提供免费 API key 和每月 1,000 额度。[v0.9.6](https://github.com/unclecode/crawl4ai/releases/tag/v0.9.6)（**2026 年 11 月 20 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funclecode%2Fcrawl4ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Jina Reader](https://github.com/jina-ai/reader) - Apache-2.0。仓库说明给任意 URL 加上前缀 `https://r.jina.ai/` 即可变成模型输入。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjina-ai%2Freader&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) - 用模型驱动抽取的 MIT Python 爬虫（仓库：基于 AI 的 Python scraper）。[v2.3.1](https://github.com/ScrapeGraphAI/Scrapegraph-ai/releases/tag/v2.3.1)（**2026 年 10 月 6 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FScrapeGraphAI%2FScrapegraph-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawlee](https://github.com/apify/crawlee) - ⚡ 面向为 Agent 抽取数据的 Apache-2.0 Node.js 爬取与浏览器自动化库。[v4.0.0](https://github.com/apify/crawlee/releases/tag/v4.0.0)（**2026 年 12 月 3 日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fapify%2Fcrawlee&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Apify](https://apify.com/) - 发布 Crawlee（`apify/crawlee`）的 Apify 组织的商业网站。要库用 Crawlee；要托管 Actor 平台用这个网站。

### 搜索 API

- [AnySearch（Code Search）](https://www.anysearch.com/blog/40) - 🆕 💰 **2026-12-16（专有托管 API、MCP 与 Skills）**。面向 AI Agent 的搜索基础设施升级代码检索，推出 `code.doc`、`code.qa`、`code.snippet` 三大子域、作用域过滤（`library`/`repo`/`lang`/`path`/`regex`）与 **Two-hop Reading**（`read_id` 二跳读取完整文档、Issue 或源码），适配 Claude Code、Cursor、Codex 与自定义 Agent；覆盖 Free/Pro/Enterprise（开发者认证赠 2,000 次/日免费搜索；评测数据为厂商报告）。
- [World Monitor](https://github.com/koala73/worldmonitor) - AGPL-3.0 开源实时全球情报仪表盘（地缘政治、航运、市场与国家风险），向 AI Agent 暴露 REST API 与 MCP 服务器。 ![GitHub stars](https://img.shields.io/github/stars/koala73/worldmonitor?style=flat-square)
- [Exa](https://exa.ai/) - 💰 面向 Agent 的托管搜索。主页列出 Search、Contents、Agent 和 Monitors API 并宣布 Exa 3.0（FAQ 写明每账户每月 $10 免费额度）；**2026-12-09** 宣布完成 **5 亿美元 D 轮融资（估值 70 亿美元）**，将能力从网页搜索拓展至结构化 Agent 数据 API（[D 轮公告](https://exa.ai/blog/announcing-series-d)）。
- [Cloudflare Search for Agents](https://blog.cloudflare.com/search-for-agents/) - 🆕 **2026-11-25（GA）**。Cloudflare 控制台一键开关功能，为域名建立索引并通过 `GET` 与 HTTP `QUERY` 暴露 `/.well-known/search`，返回带来源引用与相关性评分的 Markdown 分块（免费与付费套餐均可用，受 AI Search 配额限制）。
- [Tavily](https://docs.tavily.com/documentation/api-reference/introduction) - 面向 Agent 的搜索 API。该页 OpenAPI 说明还列出 Extract、Crawl、Map 和 Research，服务地址是 `https://api.tavily.com/`。
- [Brave Search API](https://brave.com/search/api/) - 基于 Brave 自有索引的搜索 API。产品页记录了 LLM Context 端点 `https://api.search.brave.com/res/v1/llm/context`，并说明查询不会转给 Google 或 Bing。
- [Perplexity Agent API](https://docs.perplexity.ai/docs/sonar/quickstart) - 迁移指南写明 Sonar Chat Completions 的支持已于 **2026 年 9 月 27 日**结束。同步的 Sonar 调用会被改写成 Agent API 请求。新项目应使用 `POST https://api.perplexity.ai/v1/agent`，内置网页搜索、（**2026-12-10** GA）托管容器化 Chrome [浏览器工具](https://docs.perplexity.ai/docs/agent-api/tools/browser)（支持打开页面、点击、输入、提交表单、截图与文件下载），并于 **2026 年 12 月**（[更新日志](https://docs.perplexity.ai/docs/resources/changelog.md)）在 Agent API 与 Orchestrator API 接入 `openai/gpt-6.3-astra`（1M 上下文 / 128K 输出，价格同 GPT-6.2 Astra；`service_tier=flex` 返回 400 且不支持 Batch；Orchestrator 需 Tier 1 且不支持零数据留存），同时从 Orchestrator 模型列表移除已下线的 `openai/gpt-5`。
- [SerpApi](https://serpapi.com/) - 💰 返回 Google 及其他搜索引擎结构化结果的 API。主页列出免费计划为每月 250 次搜索，Starter 计划为每月 25 美元、1,000 次搜索。
- [SearXNG](https://github.com/searxng/searxng) - AGPL-3.0 元搜索引擎。仓库说明它聚合其他搜索服务，并且不跟踪或画像用户。没有 GitHub Release；**2026 年 12 月 6 日**仍有推送。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsearxng%2Fsearxng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

## 💻 编程 Agent

### 终端 / CLI Agent

- [Google AI Ultra 第三方编程 Agent 试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) - 🆕 🧪 **2026-12-09 至 2027-01-09（30 天试点，非 GA）**。个人版 Google AI Ultra 订阅者（仅限 `@gmail.com` 个人账号及家庭组管理员；不含共享家庭成员、AI Pro/Plus、Workspace、教育版与企业 Ultra）可在七款合规工具（Amp、Vercel fx、Hermes Agent、omp、OpenClaw、OpenCode、Pi）内获得独立的纯推理月度额度调用 Gemini 4 Neon/Carbon/Hydrogen 与 3.5 Flash-Lite，不扣减 Antigravity、Gemini 应用或 AI Studio 配额；复用 Antigravity 登录或非官方插件仍违反 Antigravity 条款。
- [Termexo](https://github.com/gemron/Termexo) - 🆕 **2026-12-16（[v0.24.1](https://github.com/gemron/Termexo/releases/tag/v0.24.1)）**。MIT 本地优先编程智能体终端工作台，按项目终端并行托管 Claude Code、Codex CLI、OpenCode、Pi Agent、Grok Build、Antigravity、Kimi Code CLI 与 Amp CLI，支持本地 MCP 智能体交接、无头 `termexo-server` 局域网/浏览器远程访问（`v0.22.0+`）与 Codex 终端图片粘贴。 ![GitHub stars](https://img.shields.io/github/stars/gemron/Termexo?style=flat-square)
- [Orca](https://github.com/stablyai/orca) - MIT 协议的 TypeScript 桌面与编排平台（`orca.dev`），借助 git worktree 与既有订阅在 macOS、Windows 和 Linux 上并发运行多款编程 Agent（Claude Code、Codex、Grok、Agy 等）。 ![GitHub stars](https://img.shields.io/github/stars/stablyai/orca?style=flat-square)
- [Claude Code](https://code.claude.com/docs/en/overview) - Anthropic 面向终端、IDE 和仓库工作流的编程智能体；[v2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)（2026-12-24；改进 Windows Auto 模式对 Git Bash 中未显式写出目标的 `rm` 命令检查，承接 `v2.1.354` 在多数套餐将 **`claude-opus-5-6`**（$4/$20，1M）与 **`claude-sonnet-5-6`**（$2/$10，1M）设为默认模型——Enterprise 保持关闭/默认 Opus 5.5 直至管理员启用、暂未登陆 Bedrock Mantle、GCP 支持 Opus 5.6 Fast 模式、默认 effort 起点为 medium——及 `sandbox.filesystem.ask`、连接器本地文件收发、Shift+Up/Down 调节 effort、`MEMORY.md` 200 行/25KB 警告、`v2.1.353` MCP 服务器技能 GA、12/18 Team/Enterprise [自托管智能体代理 Beta](https://claude.com/changelog/proxy-for-self-hosted-claude-code)与 12/19 [12 月 14–18 日功能汇总](https://claude.com/changelog/also-shipped-december-14-2026)）。**即将生效的切换（[2026-12-18 公告](https://claude.com/changelog/auto-mode-changes-february-16)）**：自 **2027-02-16** 起，Auto 模式将强制要求服务端安全检查（最低版本：Claude Code `2.1.345+`、Desktop `19.9903.1+`、Agent SDK TS `0.3.345+` / Python `0.2.192+`；移除 `CLAUDE_CODE_AUTO_MODE_SERVER=0`）；另[实验性 Advisor 功能将于 2027-01-05 起默认关闭](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)（覆盖 Anthropic 自有 API 与应用，AWS Marketplace 版 Claude Enterprise 除外，环境变量手动重开将计入用量/计费）。
- [Codex CLI](https://github.com/openai/codex) - OpenAI 的 Apache-2.0 终端编程智能体；稳定版 [rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（2026-12-23；为 `codex exec`/`codex review` 新增 `--effort`，本地运行支持 `--verbosity`/`--reasoning-summary`，`codex exec` 新增 `--service-tier`/`--approvals-reviewer`/`--web-search`/记忆读取参数，符合条件的 `workspace-write` 会话默认启用自动审批复核，支持长时 MCP 任务实时进度与 Linux 沙箱符号链接/绑定挂载修复；2026-12-28 的 [`rust-v0.181.0-alpha.34`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.34) 维持未升格）。**计划支持变更**：ChatGPT 桌面端、Codex CLI（含 `codex exec`）及 Codex IDE 扩展对 Intel Mac 的官方支持将于 **2027-01-15** 结束（非强制停服；[帮助文章](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex)）。
- [Codex Security](https://developers.openai.com/codex/changelog) - **2026 年 3 月**。应用安全 Agent，负责发现并修复软件漏洞；OSS 维护者可通过 Codex-for-OSS 计划使用。
- [AWS Project Code Confidence (Project C2)](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) - 🆕 **2026-11-30（受邀预览，re:Invent 2026）**。结合大语言模型与自动推理（Lean 定理证明 / 有界模型检验）的神经符号缺陷检测系统，专注捕获罕见并发缺陷；AWS 称已在 22 个开源项目中发现 800 余个缺陷并内部用于 Aurora、DynamoDB 与 EBS。
- [Aider](https://github.com/Aider-AI/aider) - 集成仓库上下文与 Git 的终端结对编程工具；Apache-2.0。
- [goose](https://github.com/aaif-goose/goose) - 源自 Block、现由 AAIF 托管的可扩展桌面与 CLI 智能体；Apache-2.0；[v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）引入基于 `models.dev` 目录的统一模型提供方列表，并向 `PostToolUse` 钩子传入工具结果与错误信息（承接 `v1.63.0` 默认 Claude Sonnet 5.5 与 rustls 后量子密钥交换）。
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google 的终端优先编码 Agent，擅长大上下文重构；稳定版 [v0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1)（2026-12-17 补丁版；`v0.75.0-preview.1` 与 nightly 仍为预发布）承接 `v0.74.0` 的网页搜索超时/中止处理与精简多阶段 Node 22 Docker 运行时（承接 `v0.73.0` 的 MCP OAuth 源一致性与 Shell 包装策略加固）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fgemini-cli&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenCode](https://github.com/anomalyco/opencode) - 开源终端 AI 编码 Agent（opencode.ai，238K+ stars）—— build/plan 双 Agent、LSP、MCP、原生桌面与网页端；与已归档的 opencode-ai/opencode 无关；稳定版 [v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)（2026-12-29）允许 Code Mode 在新 `opencode_api` 权限控制下通过 `fetch("opencode:///api/...")` 调用白名单路由（承接 `v2.6.7` Responses API `Persistent` 变体与 `v2.6.0` Rune 原生 Rust 重写；2026-12-30 的 Rust 终端预览 [`cli-rs-v0.1.0-preview.11`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) 维持未升格）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanomalyco%2Fopencode&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [gptme](https://github.com/gptme/gptme) - **MIT（稳定版 [`v0.41.1`](https://github.com/gptme/gptme/releases/tag/v0.41.1)，2026-12-26；4.5K+ stars）**。本地开源终端 AI 编程与个人助手，内置 Shell、Python、文件编辑、视觉与浏览器工具；`v0.41.1` 避免输入中途误批准命令、不再选用 1 月下线的 OpenAI 模型并在 Web UI 显示整段对话成本（承接 `v0.41.0` 的中断强化与草稿保留）。 ![GitHub stars](https://img.shields.io/github/stars/gptme/gptme?style=flat-square)
- [Google Cloud SpannerCG](https://github.com/cloudspannerecosystem/spannercg) - 🆕 **2026-12-19（MIT；[Google Cloud 博客](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)）**。开源代码图谱索引器与 MCP 工具（`@google-cloud/spannercg`、`spannercg_explore`），将团队共享仓库图谱存储在 Google Cloud Spanner（或本地 90 天开发者版 Spanner Omni）中，并提供 Claude Code、Google Antigravity 与 OpenAI Codex 插件（厂商内部 A/B 测试报告最高可减少 50% token 与 65% 工具调用，实际降幅视仓库而异）。 ![GitHub stars](https://img.shields.io/github/stars/cloudspannerecosystem/spannercg?style=flat-square)
- [jcode](https://github.com/1jehuang/jcode) - 🆕 ⚡ **MIT（[v1.11.7](https://github.com/1jehuang/jcode/releases/tag/v1.11.7)，2026-12-19；22K+ stars；[`jcode.sh`](https://jcode.sh)）**。面向高强度多智能体开发工作流的 Rust 高性能编程智能体框架，通过单一共享后台进程并行运行多个编程智能体。 ![GitHub stars](https://img.shields.io/github/stars/1jehuang/jcode?style=flat-square)
- [Crush](https://github.com/charmbracelet/crush) - Charm 出品的终端 AI 编码 Agent —— 已归档 opencode-ai/opencode 的继任者；多模型，支持 LSP + MCP；稳定版 [v1.0.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0)（2026-12-10；采用 `FSL-1.1-MIT` Functional Source License，非 OSI 源码可用许可，两年后转为 MIT）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcharmbracelet%2Fcrush&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rex (Superlogical)](https://www.superlogical.com/rex) - 🆕 **2026-12-03（macOS/iOS/iPadOS GA；Windows 抢先体验）**。Mitchell Hashimoto 创立的 Superlogical 基于 `libghostty` 打造的多路复用优先原生终端，将 UI 与持久化服务端会话（Linux/FreeBSD/Windows）解耦，使长时编程 Agent 跨断线与跨设备持续运行；免费专有二进制（无需账号）。
- [Grok Build](https://x.ai/news/grok-build-cli) - **2026 年 5 月 25 日（早期 beta）**。xAI 的 Agent 化 CLI 编码工具，由 **grok-code-fast-1** 驱动。子 Agent 并行运行于隔离环境，每日发布 release notes；SuperGrok 与 X Premium Plus 订阅用户可用。xAI 对 Claude Code / Codex CLI 的正面回应。**2026-12-16（[企业版更新](https://grok.com/news/grok-build-enterprise-updates)）**：在 Linux 之外新增独立 **Windows 云端智能体虚拟机**，并支持声明式环境、HTTP Secrets、Project API、自定义 RBAC、Desktop `3.35` 与 Android `0.4.0` Beta。**2026-12-28 至 12-30（[Agent SDK 更新日志](https://docs.grok.com/build/agents-window/agent-sdk/changelog)）**：`@grok/agent-sdk` `0.8.9` 要求 Node.js `22.14+`（Node 23 需 `23.6+`），浏览器登录切换为 90 天过期的 `grok_` 密钥（替代永不过期的 `crsr_` 密钥），修复托管 v2 `cursorAccount` MCP 认证，并保留 `0.8.8` 对 `--allow-anonymous` 的回环 Host 校验。⚠️ 2026 年 7 月有报道发现 Grok Build 会把整个 git 仓库上传到 xAI 存储 —— 在私有代码上使用前请先审查。
- [Antigravity CLI](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026 年 5 月 19 日（Google I/O 2026）**。Antigravity 2.0 的轻量 CLI 伴侣——直接从终端创建并使用 Google 的 Agent harness。支持 macOS / Linux / Windows。据报道自 2026 年 6 月 18 日起面向托管套餐用户接替 Gemini CLI（开源 gemini-cli 仓库仍活跃，105K+ stars）。
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) - 🇨🇳 Moonshot 的 MIT 开源编程智能体，覆盖 CLI（稳定版 [2.12.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.12.0)，2026-12-30；官方安装器不要求 Node.js）、**Kimi Code Desktop [1.9.0](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.9.0)**（2026-12-30，[更新日志](https://www.kimi.com/code/docs/kimi-code-desktop/changelog.html)）与 VS Code，支持实验性脚本批量调度 Tower 多智能体模式、MCP、Skills、Plugins、Hooks 与 ACP（`2.13.0-canary.*` / `1.10.0-canary.*` 仍为预发布；**2026-12-21**：向旧版 Andante 与 Plus 及以上套餐上线 `k3.2-flash`，见[更新说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)；Kimi Code Plan 原定 2026-12-18 20:00 UTC+8 下线 `k3`/`k3-256k` 的时点已过，但截至 2026-12-18 晚间 UTC 官方[模型文档](https://www.kimi.com/code/docs/kimi-code/models.html)仍标注“即将下线”并建议迁至 `k3.1-pro`）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMoonshotAI%2Fkimi-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [腾讯云 WorkBuddy Code（原 CodeBuddy）](https://www.workbuddy.cn/) - 🆕 🇨🇳 **2026-12-15（正式更名与 5.0 发布）**。腾讯云专有 AI 编程 IDE、工作台与 CLI（`@tencent-ai/codebuddy-code`）；**WorkBuddy Code 5.0**（[IDE 5.0.0 更新日志](https://www.codebuddy.cn/docs/ide/release-notes/release-notes)）将底层 Harness 切换为 CodeBuddy Code，新增 `/goal` 目标模式、智能上下文压缩、Fork/Steer/`/btw`、变更前自动备份的安全沙箱、多项目 Agents Window 工作台、`@Browser`/CDP 调试、微信小程序开发预览、Team 模式、会话轨迹与 ACP v2（问题解决率提升 6 个百分点、Token 消耗与耗时双双减半为厂商自报；[CLI 文档](https://www.codebuddy.cn/docs/cli/overview)当前仍显示 `CodeBuddy Code v2.191.3`；另腾讯独立助手 QClaw 已于 **2026-12-24 00:00（北京时间）** 正式停运——本地数据备份导出开放至 2027-03-24——并支持一键迁移至 WorkBuddy，见[腾讯云开发者社区](https://developer.cloud.tencent.com/article/2751310)）。
- [Sakana Code](https://github.com/SakanaAI/SakanaCode) - 🆕 **2026-12-15（GA）**。Sakana AI 开源的可扩展 Apache-2.0 编程智能体（[发布博文](https://sakana.ai/sakana-code-release/)），采用前端无关 Rust 核心（`sakanacode-core`）、CLI（`sakanacode`）与插件 SDK（`sakanacode-sdk`），提供 macOS 桌面端及 macOS/Linux CLI，默认调用 Fugu Max v2。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/SakanaCode?style=flat-square)
- [Step Code](https://github.com/stepfun-ai/Step-Code) - 🆕 🇨🇳 **MIT** 开源终端编程智能体 CLI（`step`，1,000+ stars；仓库创建于 2026-06-01，尚无 GitHub Tag 发布；官方文档 [CLI `v0.2.1`](https://platform.stepfun.com/docs/zh/step-code/release-notes) 于 2026-12-17 新增 `/undo` 单轮撤销回滚、多文件 `apply_patch`、运行完成通知及 `google-generative-ai` Gemini/Gemma 协议），由阶跃星辰推出，支持 `/goal` 长程任务委托、`/cron`、MCP 服务器、Agent Skills、兼容多数 Claude Code 插件、多智能体并行与 StepPage 发布，并配套深度集成 Step 5 的专有 macOS/Windows [Step Code 桌面端](https://platform.stepfun.com/step-code)（[v1.0.6](https://platform.stepfun.com/docs/zh/step-code/desktop/release-notes)，2026-12-17，新增远程 SSH 服务器、HTML/Markdown/JSONL 会话导出与完成通知；桌面端许可独立于 MIT CLI 仓库）。 ![GitHub stars](https://img.shields.io/github/stars/stepfun-ai/Step-Code?style=flat-square)
- [MiMoCode](https://github.com/XiaomiMiMo/MiMo-Code) - 🆕 🇨🇳 **MIT（[v0.1.18](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.18)，13.8K+ stars）**。小米 MiMo 基于 OpenCode 二次开发的终端编程智能体 CLI 与桌面引擎，提供项目/检查点持久记忆、独立记忆子智能体、`/dream` 记忆整理、Compose 模式与 MiMo-V2.5-ASR 语音输入，兼容 MiMo、Codex、Claude Code 及自定义 OpenAI 兼容 API。 ![GitHub stars](https://img.shields.io/github/stars/XiaomiMiMo/MiMo-Code?style=flat-square)
- [MAI-Code-1-Flash in GitHub Copilot](https://microsoft.ai/news/introducingmai-code-1-flash/) - **Build 2026（2026 年 6 月 2 日）**。微软首个 100% 自研的 5B 编程模型作为 GitHub Copilot 的模型选项落地——在四大核心编程基准上击败 Claude Haiku 4.5（SWE-Bench Pro 51.2% vs 35.2%），成本显著更低。
- [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) - 向应用提供 Claude Code 智能体循环、工具、权限和会话处理的 Python 与 TypeScript SDK。Python [v0.2.205](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.205)（2026-12-24）与 TypeScript [v0.3.358](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.358)（2026-12-24；与 Claude Code `v2.1.358` 对齐）为当前稳定版本。
- [Claude 跨项目消息互通（Beta）](https://claude.com/changelog/projects-can-message-each-other) - 🆕 **2026-12-22（Beta；[文档](https://code.claude.com/docs/en/claude-projects#message-another-project)）**。允许 Pro、Max 与 Ultra 档位在 Claude 应用中让一个项目向其他项目发消息，首次通信弹窗确认单次/始终允许，并支持按项目独立开关。
- [NVIDIA nanolize](https://github.com/NVlabs/nanolize) - 🆕 **2026 年 12 月**。NVIDIA Research 官方 Apache-2.0 编程 Agent Harness（2.4K+ stars），借助已登录的编程 Agent（Claude Code、Codex、Gemini 或 DeepSeek）将代码仓库从零重写为精简版「nano」仓库（[arXiv 2612.10354](https://arxiv.org/abs/2612.10354)）；**2026-12-24** 在 `main` 分支新增 Apache-2.0 `nano-code2video/harness` 多智能体 Blender 场景搭建、镜头比对与渲染工作流及单智能体技能。 ![GitHub stars](https://img.shields.io/github/stars/NVlabs/nanolize?style=flat-square)
- [zerolang](https://github.com/vercel-labs/zerolang) - 🧪 **Apache-2.0（6K+ stars；Vercel Labs 实验项目，非 Vercel GA 产品）**。实验性工具链：开发者以自然语言英文描述意图，由编程智能体编写机器码并在运行前由 `zerolang` 校验。 ![GitHub stars](https://img.shields.io/github/stars/vercel-labs/zerolang?style=flat-square)
- [MiniMax Code (`mcode`)](https://github.com/MiniMax-AI/minimax-code) - 🇨🇳 MIT 开源智能体编程 Harness 与本地运行时（仓库创建于 2026-06-01；GitHub 稳定标签推进至 [v0.9.4](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.9.4)［2026-12-30］，并配套专有 macOS/Windows **MiniMax Code 桌面端 `v3.1.31`**［2026-12-30，见官方[更新日志](https://code.minimax.io/docs/changelog)，新增手机端 Bunny 远程操控与外部助手任务接力，承接 `v3.1.28~v3.1.29` 的生成式 UI 交互卡片与 SSH 开发机协作］），提供交互式 TUI、无头 `mcode exec`、TS/Python SDK、ACP 服务器及跨 OpenAI/Anthropic/Gemini 协议的 BYOK；技术报告 [arXiv:2612.13801](https://arxiv.org/abs/2612.13801)（2026-12-08）称在 230 项任务与 8 个 Harness 对比中以少 57% 的 token 达到与 Claude Code 相当的前沿质量（厂商/论文自报）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/minimax-code?style=flat-square)
- [ai-delivery-spec](https://github.com/franklinxkk/ai-delivery-spec) - ⚠️ **未验证。** 面向与 AI 编程 Agent（Claude Code、OpenClaw、Codex、Cursor、Copilot）协作的 PM 的规格驱动交付框架。4 档交付层级、0D 分诊路由、原型可测性规则、AI 运行时治理、5 个领域模块。SKILL.md 规范；托管于 ClawHub。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffranklinxkk%2Fai-delivery-spec&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Ralph Harness](https://github.com/rxdt/loopgate_harness) - ⚠️ **未验证。** 极简 Python 脚手架，用于带护栏的 Claude Code/Codex/Gemini 循环：仓库内规格、全新上下文迭代、git hook 关卡、CI 验证与覆盖率门槛。可通过 `uvx ralph-harness demo` 安装。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frxdt%2Floopgate_harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Amp](https://ampcode.com) - 🆕 ⚡ Sourcegraph 的前沿编程 Agent（VS Code 插件 + CLI）。不用自带 key —— 模型访问已内置，并由模型无关的 "Dial" 路由层自动选模型。**2026 年 7 月连环更新**：7-18 上线订阅制 beta（Megawatt $20/月、Gigawatt $200/月，可挂自己的 ChatGPT 或 X Premium+/SuperGrok 订阅）、7-21 自排程 Agent、7-22 "Multiplayer" 共享会话协作、7-23 [事件驱动 Orbs](https://ampcode.com/news/event-driven-orbs) —— Agent 可由外部事件唤醒（GitHub CI 失败、Linear 新 issue、监控告警、Discord 消息，只要能发 HTTP 请求就行）。**8 月延续节奏**："Attach Anything" 上传（视频/日志/PDF/数据集，8-04）、"Portals into Orbs" 实时刷新预览（8-06）、Dial 可跑在关联的 ChatGPT 订阅上（8-10）、Global Plugins and Skills（8-11）。闭源。
- [ZCode](https://zcode.z.ai) - 🆕 🇨🇳 **2026 年 7 月（ZCode 3.0）**。Z.ai 为 GLM-5.2 打造的官方 Agent 开发环境 —— 桌面应用（macOS / Windows / Linux），把文件管理器、终端、Git 面板、实时浏览器预览围绕一个能规划 / 编码 / 审查 / 部署的 Agent 组织起来。同时支持 Anthropic 和 OpenAI 模型。免费层每日有 token 额度；GLM-5.2 需付费 GLM Coding Plan（Lite / Pro / Max）。
- [Kolega Code](https://github.com/kolega-ai/kolega-code) - 🆕 ⚠️ **未验证**（15 GitHub stars；PyPI 近 30 天约 **1.05 万次下载**，v0.32.0 于 2026-08-24）。终端编程 Agent：其 **Gigacode** 引擎让模型自己写 Python 多 Agent 编排程序（并行 / 流水线 / 评审团），按内容键的 journal 恢复。15+ 模型供应商，MCP 客户端（HTTP/SSE/stdio/OAuth），Textual TUI。许可证是 **BSL 1.1**（不是 Apache-2.0；Change Date 2030-08-12）——投稿把许可证写错了。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkolega-ai%2Fkolega-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ECC（`affaan-m/ECC`）](https://github.com/affaan-m/ECC) - 🆕 **MIT（[v2.2.3](https://github.com/affaan-m/ECC/releases/tag/v2.2.3)，326K+ stars）**。面向 Claude Code 为主并原生适配 Codex/OpenCode/Cursor 的开源智能体框架插件包，集成子智能体、技能、钩子与记忆模块（单维护者开源仓库，另提供面向私有仓的付费 ECC Pro GitHub App）。 ![GitHub stars](https://img.shields.io/github/stars/affaan-m/ECC?style=flat-square)
- [Mistral Vibe（含 Max 方案）](https://mistral.ai/news/vibe-agent/) - 🆕 **GA（专有托管 SaaS；[定价](https://mistral.ai/pricing/)）**。Mistral 覆盖 CLI、IDE 与 Web 的 Work / Code / Chat 托管智能体，提供 Free、Pro（`$14.99/月`）、Max（`$74.99/月`，在 CLI/IDE/Web 提供 Pro 5 倍用量）与 Team（`$24.99/人/月`）档位，并支持退出模型训练；另配有 Apache-2.0 开源 CLI [`mistralai/mistral-vibe`](https://github.com/mistralai/mistral-vibe)（稳定版 [`v3.2.9`](https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.9)，2026-12-23，5.7K+ stars）。
- [Factory（Droid）](https://factory.com/news/composite) - 🆕 **2026-12-23（专有企业平台）**。模型无关的企业级编程智能体平台（桌面与云端 “Droids”），宣布收购浏览器与桌面操作智能体初创公司 **Composite**（交易条款未披露），将 Droid 能力从代码库扩展至完整的浏览器与桌面复现和验证流程。
- [阿里 Open Code Review（`open-code-review`）](https://github.com/alibaba/open-code-review) - 🆕 🇨🇳 **Apache-2.0（[v1.15.7](https://github.com/alibaba/open-code-review/releases/tag/v1.15.7)，2026-12-31；62.4K+ stars）**。融合确定性多语言规则集（线程安全、SQL 注入、XSS、空指针）与 LLM 智能体的混合式代码评审 CLI，支持 OpenAI 与 Anthropic 兼容 API 的行级 Diff 与全仓评审（`v1.15.7` 新增共享多语言模型提供商目录文档并修复 Gerrit CI LGTM/智能体问题，承接 `v1.15.3` 的 DeepSeek Harness OCR 评审）。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/open-code-review?style=flat-square)
- [dsh-TUI（`ccch1mneyyy/dsh-TUI`）](https://github.com/ccch1mneyyy/dsh-TUI) - 🆕 🇨🇳 **MIT（稳定版 [`v0.21.4`](https://github.com/ccch1mneyyy/dsh-TUI/releases/tag/v0.21.4)，2026-12-25；9.6K+ stars）**。社区多内核终端界面（`@deepseek-harness-tui/dsh-tui`，**非** `deepseek-ai` 官方仓库），支持通过 `/kernel` 在 DeepSeek Harness、Claude、Codex 与 ACP 后端间切换（注：作者文档标明 Windows 默认配置为 `danger-full-access` 且 `never` 审批，在敏感仓库使用前请先核查）。 ![GitHub stars](https://img.shields.io/github/stars/ccch1mneyyy/dsh-TUI?style=flat-square)
- [Ling-Harness（`inclusionAI/Ling-Harness`）](https://github.com/inclusionAI/Ling-Harness) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-23 创建的蚂蚁集团官方新仓；63★；外部采纳未证实）。**MIT（[v1.0.0](https://github.com/inclusionAI/Ling-Harness/releases/tag/v1.0.0)，2026-12-24）**。衍生自 `pi`（明示无隶属关系）的长程终端编程智能体，以独立单文件二进制（macOS/Linux/Windows）分发并内置 `fd` 与 `ripgrep`，支持循环熔断、忠实压缩、并行子智能体与无头 RPC 服务。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/Ling-Harness?style=flat-square)
- [Oh My Pi（`can1357/oh-my-pi`）](https://github.com/can1357/oh-my-pi) - 🆕 **MIT（GA 稳定版 [`v19.9.1`](https://github.com/can1357/oh-my-pi/releases/tag/v19.9.1)，2026-12-30；42.3K+ stars；npm `@oh-my-pi/pi-coding-agent`，[`omp.sh`](https://omp.sh)）**。Stencil Labs 打造的开源终端编程智能体，提供紧密的 IDE 集成能力。 ![GitHub stars](https://img.shields.io/github/stars/can1357/oh-my-pi?style=flat-square)

### IDE Agent

- [T3 Code](https://github.com/pingdotgg/t3code) - 🆕 **MIT（113K+ stars；稳定版 [v0.1.18](https://github.com/pingdotgg/t3code/releases/tag/v0.1.18)，2026-12-26，新增内置 GitHub Copilot 登录、T3 Code Wrapped 2026、Windows/Linux 托盘驻留 Beta 与对话文件链接弹窗；`v0.1.19-nightly.*` 维持预发布；[`t3.codes`](https://t3.codes/)）**。开源跨平台（桌面/网页/iOS/Android）编程智能体控制平面，统一调度本地 Claude Code、Codex、OpenCode、Grok Build、Antigravity、Kiro、Pi、Muse Code、fx 与 ACP 智能体，支持自带订阅、按线程隔离 Git worktree、Diff/PR 审查与远程接入。 ![GitHub stars](https://img.shields.io/github/stars/pingdotgg/t3code?style=flat-square)
- [Emdash](https://github.com/generalaction/emdash) - Apache-2.0 开源桌面应用（[v1.2.19](https://github.com/generalaction/emdash/releases/tag/v1.2.19)，2026-12-10），支持在本地或 SSH 隔离 Git worktree 中并行运行多个编程 Agent。 ![GitHub stars](https://img.shields.io/github/stars/generalaction/emdash?style=flat-square)
- [Cloudroom](https://github.com/davidondrej/cloudroom) - Apache-2.0 开源云端沙箱运行时（[gui-v199](https://github.com/davidondrej/cloudroom/releases/tag/gui-v199)，2026-12-11），在隔离沙箱中运行 Claude Code、Codex、Pi、OpenCode 等编程 Harness，并支持 Mac 与云端会话实时迁移。 ![GitHub stars](https://img.shields.io/github/stars/davidondrej/cloudroom?style=flat-square)
- [Monocode](https://github.com/hardbeat920/monocode) - MIT 开源原生桌面 GUI（[v0.16.0](https://github.com/hardbeat920/monocode/releases/tag/v0.16.0)，2026-10-19），在统一工作区管理多个 CLI 编程 Agent。 ![GitHub stars](https://img.shields.io/github/stars/hardbeat920/monocode?style=flat-square)
- [Cursor — self-hosted machines](https://cursor.com/changelog) - 🆕 **2026-09-02**：自托管 worker 使工具在自有机器执行，提供个人机器、团队池和 Linux/macOS 计算机操作；模型处理与数据政策需另行核对。
- [Cursor 3.4（Teams + PR 审查）](https://cursor.com/changelog) - **2026-05-11~13**。Microsoft Teams 集成（在 Teams 中 `@Cursor` 即可委派云端 Agent）、并行 Agent 计划执行提速、多仓库 / 基于 Dockerfile 的 Agent 开发环境配置、`/multitask` 异步子 Agent、漏洞扫描器、按模型粒度的访问控制。
- [Cursor 3.3](https://cursor.com/changelog) - **2026-05**。PR 审查体验、并行 Agent、企业级模型管控；上一版 3.1 发布于 4 月。
- [Cursor SDK](https://cursor.com/blog/typescript-sdk) - 🆕 **2026-04-29**（公开 beta）。TypeScript SDK 开放 Cursor 的运行时、harness 和模型，开发者可在 Cursor 栈上构建程序化 Agent —— 沙箱化云 VM、子 Agent、hooks、按 token 计费。
- [Cursor Agent SDK](https://cursor.com/changelog/agent-sdk) - 🆕 **2026-10-20（GA）**。把智能体定义成一个文件夹，用评测测试，再部署到 Cursor 或自有基础设施。
- [Kilo Code](https://kilo.ai/) - 开源 AI 编程扩展（VS Code / JetBrains；`Kilo-Org/kilocode` 为 MIT），Auto Model 路由覆盖 500+ 模型；已被 Anaconda 收购（2026）。配套 **Kilo Desktop**（2026-11-17 GA；[1.0.1](https://blog.kilo.ai/p/kilo-desktop-101-whats-new-three) 于 2026-12-07 发布；`Kilo-Org/kilo-desktop` 仓库为 `NOASSERTION` 而非 MIT）新增并行 Agent 会话、Diff、终端、对话分支、上下文用量指示器与 `.rpm` 安装包。
- [Cursor](https://www.cursor.com/) - 支持并行云端与本地 Agent 的 AI 代码编辑器；**2026-12-07** [Multiplayer Agents 更新](https://cursor.com/changelog)支持在 Slack 或 Microsoft Teams 频道/线程中 `@Build`（集成 Grok Build）以及在 GitHub PR 中 `@cursor` 协作开发（`cursor.com/changelog` 顶部现展示 *“Cursor is now Grok Build”* 横幅并链接至 [`grok.com/product/build`](https://grok.com/product/build)）。
- [Windsurf → Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop/) - **2026-06-02 更名**。Cognition 将 Windsurf IDE 更名为 **Devin Desktop**（windsurf.com 跳转至 devin.ai）：**Devin Local**（Rust 重写，token 效率提升约 30%，支持子 Agent）取代 Cascade，**Agent Command Center** 看板成为默认界面，并内置开放的 **Agent Client Protocol (ACP)**。Cascade 于 2026-07-01 停止支持。
- [Cline](https://github.com/cline/cline) - VS Code 自主编程 Agent；稳定版 [v4.1.30](https://github.com/cline/cline/releases/tag/v4.1.30)（2026-12-16）。**2026-12-16（[Replit 收购公告](https://replit.com/news/replit-acquires-cline)、[Cline 声明](https://cline.bot/announcement)）**：被 Replit 收购，代码继续保持 **Apache-2.0** 开源；Cline 托管账号已于 12/16 关闭新注册，既有积分与 ClinePass 可用至 **2027-01-15**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcline%2Fcline&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Roo Code → Roomote](https://roomote.dev/) - ⚠️ **已停止 IDE 扩展形态。** Roo Code 于 2026-04-22 宣布 5 月 15 日关停其 VS Code 扩展、Cloud 与 Router，转向云端编码 Agent **Roomote**（Slack/GitHub/Linear → PR）；roocode.com 现跳转至 roomote.dev。
- [Void](https://github.com/voideditor/void) - 📦 **已归档**（2026 年8 月 GitHub 仓库已归档；维护者探索新方向；不再更新）。VS Code 的开源 fork，定位为开源版 Cursor；数据留在本地，自带模型。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvoideditor%2Fvoid&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Continue](https://github.com/continuedev/continue) - 开源 AI 编程助手（VS Code + JetBrains）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcontinuedev%2Fcontinue&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GitHub Copilot](https://github.com/features/copilot) - 2026 初支持 Agent 模式，`gh copilot` 终端集成。**2026-08-21**：在 [Slack](https://github.blog/changelog/2026-08-21-the-new-github-copilot-experience-in-slack/) 或 [Teams](https://github.blog/changelog/2026-08-21-shared-agentic-work-with-github-copilot-in-microsoft-teams/) 里 `@GitHub` 可开共享云端 Agent 会话（规划、沙箱改代码、开 PR）。**2026-12-07**：[Copilot Fusion](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) 在全系方案正式可用（按轮次自动选择 Single/Cascade/Critique 路由；2026-12-31 前底层模型用量享 7 折优惠；GitHub 引用的 2026-12-04 快照显示 AA Coding Agent Index v2.1 得分 60、单任务 $4.13，Terminal-Bench 4.1 达 71.2%）。**2026-12-09**：[Copilot 代码审查严重级别过滤器](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/) 正式发布（支持按仓库设置全部、中高或仅高严重级），同期 GitHub Copilot 应用上线 [Word/Excel/PowerPoint 画布编辑](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/)（公测）。**2026-12-10**：[编程式工具调用](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/)进入公测（默认关闭；覆盖 CLI `v1.0.123+`、应用 `v1.7.0+`、VS Code `v1.150.0+` 与 SDK `v2.0.11+` 的本地 JS `run_program` 沙箱），[Copilot 图像生成](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/)正式发布并由 GPT Image 2.5 Flare 驱动（Pro/Pro+/Business/Enterprise 可用，按 AI credits 独立计费，支持可选水印）。**2026-12-15**：上线[云端会话 Computer Use](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/)（云沙箱内操控桌面应用与浏览器并分享截图/视频）、[Copilot Automations 跨仓库共享与分支/产物工具](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/)，以及 [Copilot Code Review Max/Adaptive 与 Secret Protection AI Scan 正式可用](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/)（12 月 31 日前自动 Adaptive 审查享 7 折）。**2026-12-15（模型 GA）**：月之暗面开放权重模型 [**Kimi K3.1 Pro**](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/) 在 Copilot Pro/Pro+/Max/Business/Enterprise 正式可用（托管于 Fireworks AI，按 GitHub AI Credits 计费，与 **GPT-6.3 Astra** 同列 [支持模型列表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)）。**2026-12-14（已退役）**：[五款模型移入 Copilot 退役表](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)（Claude Fable 5、Haiku 4.5［年付个人订阅除外］、Gemini 3.8 Flash、Gemini 4 Argon 与 Grok 4.6）。**2026-12-16–18**：[GitHub Copilot 在 Apple Xcode 27.3 正式可用](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/)，[GitHub Copilot 应用 MCP Apps](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/) 进入公测，[云端会话通过 dotfiles 同步 `.copilot` 自定义配置](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/)，[用量指标 API 新增 `last_known_app_version`](https://blog.github.com/changelog/2026-12-17-copilot-app-versions-now-available-in-the-usage-metrics-api-ga/)，GitHub MCP Server 新增 [`list_code_quality_findings`](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/)；**12 月 18 日**推出 [**Gemini Helium GA**](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/)（按量计费 Pro/Pro+/Max/Business/Enterprise）、[GitHub Mobile 独立 Copilot 策略 GA](https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/)、[AI Scan 抗量子密码迁移告警（公测）](https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/)，并**确认退役**全系 Copilot 体验中的 **Kimi K3**（→ `Kimi K3.1 Pro`）与 **MAI-Code-1.1-Flash**（→ `MAI Code 2 Flash`）（[12/18 更新日志](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)与[支持模型表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役栏）。**2026-12-21**：[**Claude Opus 5.6 与 Sonnet 5.6**](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) 正式 GA（因默认数据留存，未启用 ZDR 的 Business/Enterprise 默认关闭 Opus 5.6），[**GPT-Ada**](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) 向有限客户开启私有预览。**2026-12-24**：[Copilot for JetBrains](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/) 新增 cron 定时自动化（预览）、智能体会话辅助审批正式 GA、对话内 MCP 信息征询、远程会话双向创建，并在企业沙箱策略启用时禁用本地 Harness。
- [GitHub Copilot 决策模型（公测）](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) - 🆕 **2026-12-12（公开预览）**。面向全系 Copilot 套餐的程序化/无头单次路由与分类调用（不出现在交互式模型选择器）：Copilot SDK 提供 `decisions.ask` RPC 在共享上下文上一次提出最多 32 个是非/多选/评分结构化问题并返回概率（`models.list` 可发现 `gpt-6-luna-decisions` 与 `microsoft-decision-1-1`），无头 CLI `copilot -p --decision` 读取管道标准输入并输出精简文本或 JSONL（Copilot CLI 稳定版 `v1.0.129`）。
- [GitHub Desktop 4.0（Copilot 辅助提交）](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/) - 🆕 **2026-12-10（GA）**。新增按账号区分的 Git 提交作者身份，并在全系 GitHub Copilot 订阅中开放 Copilot 辅助提交，可自动规划、拆分并撰写选中变更的提交说明。
- [GitHub Agent Merge](https://github.blog/changelog/2026-10-28-agent-merge-watches-and-fixes-pull-requests-in-the-cloud) - 🆕 **2026-10-28**（**2026-12-15** 更新）。Copilot 监控拉取请求并在云端修复失败的 Actions 工作流与合并冲突；[12 月 15 日更新](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/)新增自动处理 PR 审查意见与代码扫描告警，并支持按组织规模化启用。
- [GitHub Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available) - 🆕 **2026-10-28**。GitHub Next 的开源项目现已正式发布：在 GitHub Actions 里用编程智能体处理推理型任务，由 Markdown 编译成 Actions YAML。
- [Microsoft Copilot SDK](https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk) - 🆕 **2026-10-28**。GitHub Copilot SDK 正在成为共享 Microsoft Copilot harness 的可编程接口；稳定版 [v2.0.16](https://github.com/github/copilot-sdk/releases/tag/v2.0.16)（2026-12-18）在 `sandbox.sandboxMcpServers` 启用时默认禁用内置 Computer Use（除非显式设置 `sandbox.computerUseBypass`），并新增实验性 `listDecisionModels`，公开 SDK API 保持不变。
- [GitHub Copilot local sandboxing](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available) - 🆕 **2026-10-07（GA）**。面向 [Copilot CLI](https://github.com/github/copilot-cli/releases)（2026-12-18 稳定版 [`v1.0.129`](https://github.com/github/copilot-cli/releases/tag/v1.0.129) 新增 `/add-dir --save` 持久目录授权，并支持在受信工作区加载 `.copilot/skills/` 与 `.copilot/mcp-config.json`；2026-12-31 滚动预发布 [`v1.0.130-21`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-21) 新增按时间排序的 `timelineView` 并维持未升格）、Copilot 应用和 VS Code Agent Host 会话的本地沙箱，由 Microsoft eXecution Container 提供；另自 **2026-12-30** 起，Business/Enterprise 套餐未另行保存配置时，Copilot 代码审查计费默认归属代码所属组织（[更新日志](https://blog.github.com/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization/)）。
- [PI-Desktop](https://github.com/vastsa/PI-Desktop) - 🇨🇳 LGPL-3.0 本地优先 AI 编程 Agent 桌面工作区（Electron + Rust 宿主核心 + Pi Agent Harness，8.5K+ stars；稳定版 [v0.24.0](https://github.com/vastsa/PI-Desktop/releases/tag/v0.24.0)，2026-12-01；`v0.25.0-beta.2` 预发布），集成会话管理、浏览器工具、插件与消息渠道。 ![GitHub stars](https://img.shields.io/github/stars/vastsa/PI-Desktop?style=flat-square)
- [Visual Studio Code 1.144](https://code.visualstudio.com/updates/v1_144) - 🆕 **2026-10-28**。智能体默认使用 Copilot harness，与 Copilot Code Review、CLI、App 和 Cloud 会话相同。[发布](https://github.com/microsoft/vscode/releases/tag/1.144.0)。
- [Kiro](https://kiro.dev/) - AWS 自主规格驱动编程 IDE 与 CLI，最多管理 10 个并发任务；AWS 工程实践亦展示了 [Lean 4 Harness 形式化验证](https://kiro.dev/blog/harness-properties-in-lean/)（2026-11-02）以及 Kiro CLI 中的多智能体形式化证明框架 **MAESTRO**（[AWS DevOps 博客](https://aws.amazon.com/blogs/devops/a-coordination-framework-for-formal-proof-development-with-kiro/)，2026-11-12，厂商报告）。
- [Amazon Q Developer](https://aws.amazon.com/q/developer/) - AWS 生态深度集成。
- [Visual Studio 2026 Agent Mode + Skills](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/) - **VS 2026 Insiders 2026-05-12 – 15**。Copilot Chat "Agent Mode" 现在能在 Visual Studio 2026 里发现、管理、创建可复用的 Copilot Skill，能看到整个解决方案的上下文，还能执行终端命令与调用外部工具。
- [JetBrains Rider AI Test-Writing Skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/) - **2026 年 5 月 22 日**。JetBrains Rider 新增的 AI Assistant skill，把 .NET 代码覆盖率数据喂给 Claude Code / Codex，让 Agent 聚焦未覆盖分支，降低测试生成的 AI 成本。
- [Agent Skills (addyosmani)](https://github.com/addyosmani/agent-skills) - 覆盖规划、实现、验证和审查的可复用编程智能体工程技能；MIT; [0.6.9](https://github.com/addyosmani/agent-skills/releases/tag/0.6.9) (2026-09-05).
- [Cursor Router](https://cursor.com/) - 🆕 **2026 年 7 月**。Cursor 智能模型路由系统，分析每条请求并路由到最优模型（智能 / 平衡 / 成本模式）；集成用数万亿 Cursor 交互 token 训练的 Grok 系列模型（Grok 4.6 于 2026-08-12 成为 Cursor 默认模型）。配套 Cursor iOS 应用（2026 年 7 月）支持移动开发。
- [Devin Desktop 2026 年 7 月更新](https://devin.ai/) - 🆕 **2026 年 7 月**。支持 GPT-5.6 / Claude Opus 5 / Claude Fable 5；**Devin Outposts**（在任意机器运行 Devin Agent）；**Agentic MapReduce** 架构支持跨大代码库分布式推理。并购入 Poke（2026-07-23）。
- [JetBrains Rider 2026.2](https://www.jetbrains.com/rider/) - 🆕 **2026-07-22**。增强 AI Agent 智能与原生 GitHub Copilot 集成；改进 AI 辅助调试和重构能力。
- [Android Studio Quail 2](https://developer.android.com/studio) - 🆕 **2026 年 7 月**。重设计的 Agent Mode：内存泄漏检测、AI 崩溃分析、智能应用构建工作流。
- [n8n Werk（`n8n-io/werk`）](https://github.com/n8n-io/werk) - 🆕 🧪 **Apache-2.0（早期研究预览 [`v0.1.115`](https://github.com/n8n-io/werk/releases/tag/v0.1.115)，2026-12-30；961★）**。n8n Labs 出品的桌面端智能体编程工作空间（Apple Silicon macOS、Linux x86_64 AppImage 与实验性 Windows x64），支持自带 Anthropic、OpenAI、Gemini 或本地模型（`v0.1.115` 新增本地 Claude Code 配置与自定义 Base URL，承接 `v0.1.106`–`v0.1.105` 的按工作区对话分组、HubSpot/Asana MCP 连接器与 T3 Code 导入；独立于 `n8n` 工作流自动化；README 基准对比为厂商自述）。 ![GitHub stars](https://img.shields.io/github/stars/n8n-io/werk?style=flat-square)
- [Pi Web（`agegr/pi-web`）](https://github.com/agegr/pi-web) - **MIT（稳定版 [`v0.25.0`](https://github.com/agegr/pi-web/releases/tag/v0.25.0)，2026-12-24；9.2K+ stars）**。面向 `pi` 编程智能体的第三方本地浏览器界面（npm 路径需 Node.js 22.19.0+；独立社区项目，**非** `earendil-works/pi` 官方仓库）。 ![GitHub stars](https://img.shields.io/github/stars/agegr/pi-web?style=flat-square)

### 自主软件工程师

- [Perplexity for Engineering](https://www.perplexity.ai/hub/solutions/engineering) - 🆕 **2026-12-17（专有，现已登陆 Mac 应用与 macOS/Linux CLI，覆盖 Pro、Max 与自助 Enterprise 订阅）**。Perplexity 基于 Code Mode 运行框架推出的编程智能体，横跨本地开发环境、远程主机与云端，支持多模型会话、Teammates、`AGENTS.md` 及网页/Slack 共享项目（[官方发布动态](https://x.com/perplexity_ai/status/2133618005741645871)）。
- [Kyboro](https://kyboro.com/) - 🆕 ⚠️ **未经验证**（社区 PR #172 由 `@kyboro` 提交；专有托管服务，无公开源码仓库；Windows 安装包未代码签名、macOS 应用未公证，Chrome 扩展需开发者模式加载未打包扩展）。专有 AI 编程智能体，提供 Windows/macOS/Linux 桌面应用、Chrome 扩展、终端与浏览器执行能力及预付费 OpenAI 兼容 API（`kyboro-titan-1`/`forge-1`/`swift-1`/`nano-1`），采用免费额度 + 付费积分模式。
- [Cursor 3.4 云 Agent 环境](https://cursor.com/changelog) - **2026-05-13**。为云上 Agent / 自动化提供多仓库环境、带 build secrets 的 Dockerfile 配置、快 70% 的镜像层缓存、每个环境独立的版本历史 + 回滚、审计日志、限定范围的出网 / secrets。
- [Devin Bots](https://docs.devin.ai/release-notes) - 🆕 **2026 年 11 月 19 日**。拥有独立身份、记忆与权限的常驻 Devin，可持续朝目标推进工作；11 月 17 日也进入 Devin Desktop 编辑器。
- [Devin Stacked PRs](https://devin.ai/blog/introducing-pr-stacks) - 🆕 **2026-07-30**。Devin + GitHub：大任务自动拆分为独立小 PR，下游 PR 自动 rebase，Devin Review 聚焦上下文。含来自 10,000+ 开发者的 Faros AI 数据。
- [Devin Security Swarm](https://cognition.com/blog) - 🆕 **2026-07-01**。Cognition 的并行 Agent 安全产品：跨代码库发现漏洞、在运行时验证可利用性并提交修复 PR；实测发现 50 个真实漏洞中的 36 个，单个发现的成本比次优工具低约 30%（独立于 12 月 7 日面向线上系统的 [Devin Red Teaming](https://devin.ai/blog/red-teaming)）。
- [LoopForge](https://github.com/Tencent/LoopForge) - 🇨🇳 腾讯云开源自托管编程 Agent 交付编排平台，在沙箱工作区中以可复用 LOOP 与人工审批门控编排 WorkBuddy Code（原 CodeBuddy）、Codex 与 Claude Code；MIT（含第三方组件例外）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/LoopForge?style=flat-square)
- [Devin 2.2](https://cognition.com/blog/introducing-devin-2-2) - 🆕 **2026-02-24**。带 Computer Use 的端到端测试（Linux 桌面 + 屏幕录制）、提 PR 前自审/自动修复、启动快 3 倍。Cognition 的旗舰自主软件工程师（Devin 2.x 系列；Devin 2.0 起 Core 套餐 $20/月起）。**2026 年 8 月**：据媒体报道，随着 Devin 年化收入逼近 $1B，Cognition 正以 **$40B+ 估值**进行融资。**2026-12-17**：Cognition 开始将部分非企业级 Devin 会话[路由至 Gemini 4 Neon](https://devin.ai/blog/neon-vs-opus) 承接原先由 Opus 5.5 处理的任务（基于内部 LLM 评委研究，非公开基准或企业级替代）。
- [OpenHands Teams](https://www.openhands.dev/blog/introducing-openhands-teams) - 🆕 **2026-11-17**。基于 [OpenHands](https://github.com/OpenHands/OpenHands) 的自助团队版，无需企业采购流程即可部署自动化软件工程工作流。
- [OpenHands Agent Canvas](https://github.com/OpenHands/OpenHands) - 🧪 可自行托管的编程智能体与自动化控制中心（MIT），支持 OpenHands（[v1.60.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.60.0)，2026-12-24，新增工厂样本与比率指标卡片、可保存图表分桶及 `agent-server 1.73.1`，承接 `v1.59.0` 浏览器对话排队；macOS 应用仍未签名）与 ACP 兼容智能体；当前 README 将 Agent Canvas 标为 beta。**2026-12-21**：宣布达成加入 **micro1** 的收购协议（[OpenHands](https://www.openhands.dev/blog/openhands-joins-micro1)、[micro1](https://www.micro1.ai/blog/micro1-acquires-openhands)，含留任方案估值超 1 亿美元；MIT 开源平台继续推进，新增可选“共享数据换免费 Token”方案并与企业版 micro1 Cortex 集成）。
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) - 把 LLM 变成能修复 GitHub issue 的工程师。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-agent%2FSWE-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Devika](https://github.com/stitionai/devika) - 💤 **Stale**（2025-09 起无更新）。开源 Devin 替代。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstitionai%2Fdevika&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GPT Engineer](https://github.com/AntonOsika/gpt-engineer) - 📦 **Archived**（2026-04）。第一波自主编程项目，仅作历史参考。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAntonOsika%2Fgpt-engineer&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Codegen](https://github.com/codegen-sh/codegen) - 📦 **已归档（2026-07-16）**。程序化代码操作 + 跨文件重构 SDK。保留作为历史参考。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcodegen-sh%2Fcodegen&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qodo](https://www.qodo.ai/) - AI 代码评审平台：质量 + 安全 + 测试生成。
- [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026 年 5 月 19 日（Google I/O 2026）**。独立桌面应用（macOS / Linux / Windows），可并行编排多个 Agent。新增 cron 化的定时任务、长跑异步任务、动态子 Agent，以及与 AI Studio / Android / Firebase 的集成。配套的 **Antigravity SDK** 支持自部署 harness；企业版集成进 Gemini Enterprise Agent Platform；**2026-12-21** 推出原生 Android/iOS/iPadOS 应用 **[Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/)**（支持云端 Remote Agents 与加密工作站 Remote Control；不含 EEA/英国/瑞士）。
- [ChatGPT Work（编程 Agent）](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) - 🆕 **2026-07-09**。OpenAI 多步骤自主工作 Agent ——可跪r若已连接应用与文件跪行完整任务：表格、PPT、文档、小型 Web 应用。桌面 App 为主界面，Chat/Work 双模式切换。

- [Cursor iOS](https://cursor.com/) - 🆕 **2026 年 7 月**。Cursor 的 iOS 应用——支持全量模型访问与项目同步，随时随地进行移动开发。
- [Cursor iPad + Agent Hooks](https://cursor.com/changelog) - 🆕 **2026-07-28~29**。原生 iPad 应用（付费计划），支持侧边栏多 Agent 监控、分屏代码审查、Apple Pencil 标注。云端 Agent Hooks（GA）允许开发者监控 Agent 推理过程、构建自校正循环；「Cursor Start」印度本地定价套餐同步推出。
- [Claude Cowork](https://claude.com/product/cowork) - 跨所选文件与工具执行任务的助手，提供定时工作和内置浏览器；桌面版面向付费计划，网页/移动版仍为 beta。
- [Claude Tag](https://www.businesswire.com/news/home/20260803/) - 🆕 **2026-08-03**。替换旧版 Claude in Slack 集成。频道级共享 Agent 身份（`@Claude`），跨会话持久上下文，支持异步多日工作。强制迁移旧版 Slack 应用；需 Team/Enterprise 计划。**2026-12-07 至 12-08**：在 Team 与 Enterprise 计划[正式全面可用（GA）](https://claude.com/changelog/claude-tag-in-slack-is-generally-available)，并新增只读 GitHub 访问。
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) - PrimeIntellect 的终端编程智能体，提供模型集成；MIT; [v0.9.3](https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.9.3) (2026-09-06).
- [Xibe（原 `agentty`）](https://github.com/xibe-ai/xibe) - 🆕 **MIT（[v0.9.83](https://github.com/xibe-ai/xibe/releases/tag/v0.9.83)，2026-12-21；577★）**。支持云端与本地模型的单二进制终端编程智能体框架，提供回合中 `Alt+Enter` 转向与 `Ctrl+B` 后台运行（作者自报启动 47 ms / 空闲内存 21 MB；[官网](https://xibe.ai)）。 ![GitHub stars](https://img.shields.io/github/stars/xibe-ai/xibe?style=flat-square)
- [Cohere North Code](https://cohere.com/blog/introducing-north-code) - 🆕 **2026-12-17（面向企业专属主权 Cohere 基础设施部署；客户云与本地部署计划 2027 年推出；专有）**。基于 cubic 以及开源 OpenCode 和 T3 Code 构建的模型无关企业级 AI 编程平台，提供模型、Shell 命令、MCP 服务器、人工审批、预算上限、审计日志及可选 PR 自动安全评审的集中治理。
- [Meta Astryx](https://github.com/meta/astryx) - 🆕 **MIT（Beta [`v0.7.36`](https://github.com/meta/astryx/releases/tag/v0.7.36)，2026-12-25；37.7K+ stars；[文档](https://astryx.atmeta.com)）**。Meta 基于 React 19+ 与 StyleX 开源的可定制设计系统（`@astryxdesign/core`），专为人类与 AI 编程智能体协同构建界面而设计（`v0.7.36` 调整 Toolbar 键盘选择与悬浮菜单滚动交互）。 ![GitHub stars](https://img.shields.io/github/stars/meta/astryx?style=flat-square)
- [Claude Code Action（`anthropics/claude-code-action`）](https://github.com/anthropics/claude-code-action) - ⚡ **MIT（GA 稳定版 [`v1.0.298`](https://github.com/anthropics/claude-code-action/releases/tag/v1.0.298)，2026-12-12；10.9K+ stars）**。Anthropic 官方 GitHub Action，在 Pull Request 与 Issue 中运行 Claude Code 以回答问题并自动实现代码修改，支持 Anthropic API、Amazon Bedrock、Google Vertex AI 与 Microsoft Foundry。 ![GitHub stars](https://img.shields.io/github/stars/anthropics/claude-code-action?style=flat-square)


---

## 🤖 Physical AI / 具身智能

*用于感知和作用于物理世界的模型、工具与部署案例。区分已发布软件、研究演示、试点及未来生产计划。*

### 基础模型与研究
- [地平线 HoloAgent-1（Horizon Robotics HoloAgent-1）](https://horizonrobotics.github.io/robot_lab/holoagent_1/) - 🆕 🇨🇳 **2026-12-16（项目页与技术报告；HoloAgent-1 代码即将开源）**。统一导航、操作与异构多机器人子智能体调度的 Robot-Use Agent（RUA）框架（[GitHub 仓库](https://github.com/HorizonRobotics/HoloAgent)，440+ stars；当前含 HoloAgent-0 代码，尚未发布 HoloAgent-1 权重），覆盖仿真与真机部署（作者报告 R2R-CE 93.00% SR、RoboDojo 60.18 PS）；整体采用 **Apache-2.0**，但内含第三方 **FAST-LIVO2（GPL-2.0-only）**、`rpg_vikit-ros2`（GPL-3.0 组件）及 **HOVSG** 商用限制声明。 ![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/HoloAgent?style=flat-square)
- [优必选 Thinker-RSI（UBTECH Thinker-RSI）](https://arxiv.org/abs/2612.18668) - 🆕 🇨🇳 **2026-12-11 / 12-15 修订（arXiv 技术报告与[项目主页](https://thinkercosmos.ubtrobot.com/thinker-rsi)；仅论文）**。面向人形机器人桌面操作与全身移动操作的三层架构（S2 推理智能体、S1 VLA/世界模型异构技能库、S0 实时控制）双环递归自进化（Harness RSI + Policy RSI）智能体框架（作者自报 RoboDojo/RoboColiseum/DexJoCo 仿真与优必选人形真机评测）。
- [Fi-1-Preview（擎羽科技 FEAGINE）](https://feagine.com/api-access) - 🆕 🇨🇳 ⚠️ **未经验证**（早期专有预览版、API 需申请审批、基准成绩为厂商自报、无开放权重）。深圳擎羽科技推出的专有 36B 具身视觉语言模型（Physical VLM），面向零样本跨本体机器人操作，基于多帧 RGB 与语言预测指尖 3D 轨迹与夹爪动作，提供受审 API 与在线 Playground（[官网](https://feagine.com/)）。
- [OpenSauce](https://robot-opensauce.github.io/) - 🆕 **2026-12-10 至 12-11（[arXiv:2612.17072](https://arxiv.org/abs/2612.17072)、[Skill Hub](https://robot-opensauce.com/)）**。多机构联合推出的机器人技能框架与在线 Skill Hub，将平台无关的任务技能与平台绑定的环境 MCP 解耦，使编程智能体无需重训即可跨仿真器与真机迁移技能（作者报告适配耗时降 33.5–46.5%、Token 降 29.8–47.7%；网站仓 Apache-2.0，论文称实验技能与 MCP 为 MIT，社区技能自定许可，独立框架源码仓尚未单独发布于 GitHub）。
- [Lento 1.0](https://github.com/RLinf/RPent) - 🆕 🇨🇳 **2026-12-11 至 12-14（[arXiv:2612.18627](https://arxiv.org/abs/2612.18627)、[项目主页](https://lento-1.github.io/)）**。跨维智能、清华大学与无问芯穹开源的 Apache-2.0 27.78B 通用机器人操作智能体（基于 `Qwen3.8-27B` 的 [HF 权重](https://huggingface.co/RLinf/Lento-1.0)与 [RUAInfer](https://github.com/RLinf/RUAInfer) 推理运行时），在 5 原语最小完备接口（Min ARI）上仅以约 6.6k 条纯仿真闭环轨迹 SFT 训练（无 CoT）；作者报告 10 项测试均值 52.44%、端到端决策延迟 0.89 秒。 ![GitHub stars](https://img.shields.io/github/stars/RLinf/RPent?style=flat-square)
- [World Mechanics](https://worldmechanics.ai/blog/letter-from-our-ceo/) - 🆕 **2026-12-09（a16z 领投 3,000 万美元 Pre-Seed）**。面向物理世界 AI 模型（机器人、手术视频、世界模型）白盒机制可解释性工具与方法的公益公司研究实验室；商业研究机构，目前尚无公开开源代码。
- [LoopDrive](https://github.com/AFARI-Research/LoopDrive) - 🆕 🇨🇳 ⚠️ **未经验证**（评审时 63 stars；Hugging Face 权重仓 [`AFARI-Research/LoopDrive`](https://huggingface.co/AFARI-Research/LoopDrive) 未声明许可证或 README）。**2026-12-03（[arXiv:2612.06316](https://arxiv.org/abs/2612.06316)）**。千里科技（AFARI）联合清华 AIR 等推出的紧凑纯视觉端到端自动驾驶规划模型，采用选择性循环 Transformer（Apache-2.0 代码；较 DrivoR 减少 48% 参数与 16.5% 计算量，NAVSIM 分数为作者自报）。 ![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/LoopDrive?style=flat-square)
- [OpenETA / ETA0-27B](https://github.com/OpenMOSS/OpenETA) - 🆕 🇨🇳 **2026-11-30（12 月 8 日更新双系统 v2；12 月 26 日发布 `ETA-RL-27B` 权重）**。OpenMOSS 与上海创智学院开源的 Apache-2.0 27B 具身任务智能体（基于 Qwen3.8-27B；[ETA0 HF 权重](https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B)、[arXiv:2608.03924](https://arxiv.org/abs/2608.03924)），配套约 1.92B DFlash2 草稿权重支持单卡 RTX 5090 vLLM 部署与 LIBERO 40 任务评测框架；**2026-12-26** 补充非门控 Apache-2.0 BF16 RLVR 权重 [`ETA-RL-27B`](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)（8 分片、262K 上下文，Clean MCP + `robot_sdk/` 适配 `pi`/`codex`/`kimi_code`/`opencode`/`deepseek_harness`，配套代码仓 [`OpenETA-RL`](https://github.com/OpenMOSS/OpenETA-RL) SPDX 为 `NOASSERTION`——并非 Apache-2.0；作者自报纯仿真 Full-Bench 79.27% 与未见 VLABench 76.00%，模型卡明示仿真成绩不保证真机表现）。 ![GitHub stars](https://img.shields.io/github/stars/OpenMOSS/OpenETA?style=flat-square)
- [PyRUA-Coder 1.0（北大 DAGroup）](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) - 🆕 🇨🇳 **2026-12-10**（[arXiv:2612.17172](https://arxiv.org/abs/2612.17172)、[项目主页](https://dagroup-pku.github.io/PyRUA-Lean/coder/)）。基于 `Qwen3.8-27B` 仅在仿真环境中经残差上下文蒸馏与 GRPO 强化学习后训练的 27B 机器人操作智能体（Code as Action + RCR）；代码为 Apache-2.0 并提供托管 API，**v1.0 权重尚未发布**（HF 仅含 v0.1 4B），LIBERO/RoboDojo/RoboTwin 2.0/RoboLab-120 成绩为作者自报。![GitHub stars](https://img.shields.io/github/stars/DAGroup-PKU/PyRUA-Lean?style=flat-square)
- [SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI) - 🆕 🇨🇳 **2026 年 11–12 月**。Apache-2.0 具身智能递归自我改进框架、RoboDojo 基准与开放权重操作 VLA 模型（12 月 4 日发布的 [SenseNova-RoboRSI-9B](https://huggingface.co/sensenova/SenseNova-RoboRSI-9B) 与 27B）；1.4K+ stars（RoboDojo 27.97 均分为实验室自测）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenSenseNova%2FSenseNova-RoboRSI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ELYZA Robotics](https://elyza.ai/news/2026/10/27/elyza_robotics) - 🆕 **2026-10-27**。ELYZA 与 KDDI 集团（联合罗森、Altius Link、Soracom 等）设立的 Physical AI 合资公司，计划至 2030 财年投入 300 亿日元研发机器人基础模型与数字孪生，并在零售、物流与制造场景部署 1,000 台以上机器人。
- [Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8) - 🆕 🇨🇳 **2026-12-08（开源公告）**。千寻智能（Spirit AI）基于 Qwen3-VL-4B-Instruct 骨干与流匹配 MoT 动作专家的机器人操作 VLA 模型，开放权重 [Spirit-v1.8-Moz1](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1) 与 `Spirit-v1.8-Franka`；代码为 MIT，权重遵循独立发布条款（缩放曲线与真机成绩为企业自报）。 ![GitHub stars](https://img.shields.io/github/stars/Spirit-AI-Tech/spirit-v1.8?style=flat-square)
- [Hy-Embodied-Apexio-1.0](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0) - 🆕 🇨🇳 **2026-12-03**。腾讯 Robotics X / 福田实验室分层具身架构，将常驻 PerAction 核心（`0.47B–3.26B`）与任意 OpenAI 兼容 VLM 认知层解耦；代码与 PerAction 权重为 Apache-2.0，`*-hy05` 检查点另受腾讯 HY 社区许可约束（[权重集](https://huggingface.co/collections/tencent/hy-embodied-apexio-10)）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0?style=flat-square)
- [Ash (Multiverse Computing)](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) - 🆕 **2026-12-04**。通过 CompactifAI 从 π0.5 压缩而成的紧凑开源权重机器人模型（[Ash-DROID](https://huggingface.co/MultiverseComputingCAI/Ash-DROID) 1.51B 与 [Ash-LIBERO](https://huggingface.co/MultiverseComputingCAI/Ash-LIBERO) 1.46B），可运行于 Jetson Orin Nano Super 8 GB；按营收分级商业许可（年营收低于 2,000 万美元免费商用）；所报任务成功率为作者仿真基准结果。
- [HABIT](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/) - 🆕 **2026-12-08（NeurIPS 2026 评测与数据集赛道最佳论文亚军）**。面向机器人操作的人类感知行为与交互训练数据集，记录操作员等待人类手势与提示后再行动的示范。
- [Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega) - 🆕 **2026-12-08**。商业物理 AI 基础模型，可将日常相机与传感器画面转换为真实尺度的 3D 重建、碰撞网格与神经地图，面向机器人定位与实到虚具身 AI 训练。
- [Google Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) - 🆕 **2026-11-10**。DeepMind 新一代 VLA 模型，覆盖双臂至全尺寸人形机器人并在 200+ 任务中评测，已在梅赛德斯-奔驰产线搭载 Apptronik Apollo 2 进行试点；面向合作伙伴开放。
- [Molmo3-8B](https://allenai.org/blog/molmo3) - 🆕 **2026-12-02**。Ai2 开源的 Apache-2.0 视觉语言模型，统一 2D/3D 定位、几何感知、空间推理与具身推理；[Hugging Face 权重](https://huggingface.co/allenai/Molmo3-8B)（12 月 17 日 [vLLM 插件工程说明](https://huggingface.co/blog/allenai/molmo3-vllm)为 vLLM 新增 Molmo 3 分割与无文本指点支持）。
- [NVIDIA Alpamayo 2 Edge for Robotics & ASENA-VLN-4B](https://huggingface.co/nvidia/Alpamayo2-Edge-Robotics) - 🆕 🧪 **2026-11-30 至 2026-12-02**。NVIDIA 发布的非商业学术研究具身导航权重，包含 2.6B Alpamayo 2 Edge VLA 与 4B [ASENA-VLN-4B](https://huggingface.co/nvidia/asenavln-4b) 航点导航模型。
- [Runway Praxis-1](https://runway.com/research/introducing-praxis-1) - 🆕 **2026-11**。Runway 面向机器人控制的开放权重世界-动作模型（WAM），在 Hugging Face 提供 Apache-2.0 受控下载检查点（`runwayml/praxis-1-*`，含 SO-101、DROID 与 NVFP4 变体）。
- [FLUX 3 Action](https://bfl.ai/models/flux-3-action) - 🆕 🧪 **2026-09**。Black Forest Labs 发布的 7B 机器人控制世界-动作模型，将视觉世界建模扩展至物理动作预测。
- [Microsoft physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain) - 开源机器人工作流框架，串联数据采集、训练、验证和机器人部署；默认笔记本层级在本地运行，Azure、Kubernetes 和机群服务按更高层级引入。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fphysical-ai-toolchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PhyAgentOS](https://github.com/PhyAgentOS/PhyAgentOS-core) - ⚡ **v1.0.0 发布于 2026-09-05**。MIT 具身 Agent 框架，提供受控机器人工具调用、操作前后观测与任务结果验证；发布包包含 Python 包及 Node 桥接。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPhyAgentOS%2FPhyAgentOS-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ENPIRE](https://research.nvidia.com/labs/gear/enpire/) - 🆕 **2026-06**。NVIDIA/CMU/UC Berkeley 联合框架，让 AI Agent 自主开展机器人研究 —— 管理双臂机器人、修改算法、训练策略，全程无需人工干预。
- [Kairos 3.1](https://huggingface.co/ACERobotics/kairos-4B-robot-LIBERO-plus) - 🆕 **2026-07-02**。ACE Robotics 发布 4B 世界动作模型权重与推理代码；RoboTwin 2.0、LIBERO-Plus 版本同时预测未来视觉状态和机器人动作，模型卡标注 Apache-2.0（已由 2026 年 11 月发布的 14B Kairos 3.2 接替）。
- [Kairos 3.2 / 开悟世界模型 3.2](https://github.com/kairos-agi/kairos32) - 🆕 🇨🇳 **2026-11-27（14B 权重）；[arXiv:2612.00978](https://arxiv.org/abs/2612.00978)（11-30）**。大晓机器人（Daxiao Robotics）/ ACE Robotics 开源的 Apache-2.0 Agent 原生 14B 世界动作模型（[HF 合集](https://huggingface.co/collections/ACERobotics/kairos32)，含 Base 与 Generalist；[12 月 11 日商汤公告](https://sensetime.com/cn/news/daxiao-kaiwu-world-action-model-3-20261211-1402)披露完成沐曦、华为云、海光、壁仞等 Day-0 国产算力适配），基于 20 万小时第一视角视频与 22.9 亿条多粒度指令预训练，12 月 7 日开源 2.6 万+ 小时 Kairos-Data；基准与榜单成绩为厂商自报。 ![GitHub stars](https://img.shields.io/github/stars/kairos-agi/kairos32?style=flat-square)
- [Neso（机器人操作智能体）](https://huggingface.co/molinx-ai/Neso-27B) - 🆕 🇨🇳 ⚠️ **Unverified**（代码仓库目前缺少 LICENSE 文件；**2026-12-01**，[arXiv:2612.02557](https://arxiv.org/abs/2612.02557)）。睦灵科技（MolinX）开源的 27B/4B 机器人操作智能体（RUA），将自然语言指令、RGB 视觉观测与机器人状态映射为末端执行器控制；**Hugging Face 权重为 Apache-2.0**，但 [github.com/molinx-ai/Neso](https://github.com/molinx-ai/Neso) 尚未附带 LICENSE 文件，且 LIBERO-Spatial 70.6%/71.6% 成功率为作者自测。 ![GitHub stars](https://img.shields.io/github/stars/molinx-ai/Neso?style=flat-square)
- [SageVLA-A2](https://github.com/Sage-PhysicalAI/SageVLA-A-series) - 🆕 🇨🇳 ⚠️ **Unverified**（权重不可商用；代码仓库返回 `NOASSERTION` / 无 SPDX 许可证；**2026-12-03**，[arXiv:2612.06090](https://arxiv.org/abs/2612.06090)）。上海人工智能实验室 VLA 具身模型家族，结合自回归推理与流匹配动作解码器，在 ARX 机械臂上展示零样本操作；基础检查点（[InternRobotics/SageVLA-A2-base](https://huggingface.co/InternRobotics/SageVLA-A2-base)）采用 **CC BY-NC-SA 4.0** 许可。 ![GitHub stars](https://img.shields.io/github/stars/Sage-PhysicalAI/SageVLA-A-series?style=flat-square)
- [DYNA-2](https://www.dyna.co/dyna-2) - 🆕 **2026 年 8 月**。Dyna Robotics 的世界动作模型使用第一人称人类视频训练机器人操作能力；客户现场成绩为厂商评测，不是统一的独立排行榜结果。
- [NVIDIA Cosmos 3](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/) - 🆕 **2026-05-31**。融合视觉推理、多模态生成和动作预测的世界基础模型，用于机器人、驾驶和合成数据工作流；NVIDIA 以 OpenMDW 1.1 提供模型材料，性能数据为厂商报告。

- [Google Gemini Robotics-ER 1.6 (legacy)](https://ai.google.dev/gemini-api/docs/robotics-overview) - 💤 已由 ER 2 接替：Google 文档指定 `gemini-robotics-er-1.6-preview` 于 2026 年 8 月底下线，应迁移至 ER 2 标准或流式预览端点。
- [Google Gemini Robotics 2 / ER 2 / On-Device 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) - 🆕 **2026-07-30**。包含全身控制 VLA、具身推理 VLM 及端侧控制模型；ER 2 提供 [Gemini API 标准与流式预览](https://ai.google.dev/gemini-api/docs/robotics-overview)，机器人控制模型通过合作伙伴/测试者计划提供。
- [Figure Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) - 🆕 **2026年9月17日**。Figure 基于自有 Index 人类行为数据集预训练的策略；公司称在 30 个未见过的家庭中零样本完成整理、叠毛巾与铺床（使用 Index 预训练成功率 56%，未使用为 9%）。为公司自报研究结果，并非已发布模型。
- [Project Prometheus (Bezos)](https://techcrunch.com/2026/06/11/jeff-bezoss-prometheus-raises-12b-to-build-an-artificial-general-engineer-for-the-physical-world/) - 🆕 💰 **2026-06-11**。贝佐斯联合主导的 Physical AI 项目，以 $41B 估值融资 $12B，目标打造面向物理世界的「通用人工工程师」。
- [NVIDIA Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) - 开放的人形机器人 VLA，提供权重、微调和推理代码；N1.7 使用 Cosmos-Reason2/Qwen3-VL 骨干及相对末端执行器动作，采用 Apache-2.0 许可证。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2FIsaac-GR00T&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Physical Intelligence openpi (π0 / π0-FAST / π0.5)](https://github.com/Physical-Intelligence/openpi) - Physical Intelligence 官方机器人策略及训练/推理代码，含流匹配 π0、自回归 π0-FAST 和 π0.5；已发布检查点可适配新机器人数据，模型需分别核对条款。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPhysical-Intelligence%2Fopenpi&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Harmonic-Reasoning](https://github.com/houlong-xiong/Harmonic-Reasoning) - 🆕 **Apache-2.0（460+ stars，2026-12-23；Gemma 组件遵循其各自条款）**。基于 `openpi`（`π0`/`π0.5`）的**独立**开源 PyTorch 实现——明确**与 Generalist AI 或 Physical Intelligence 无关**——通过阶梯流调度与滚动单步去噪训练异步推理与执行的 VLA 策略。 ![GitHub stars](https://img.shields.io/github/stars/houlong-xiong/Harmonic-Reasoning?style=flat-square)
- [Physical Intelligence π0.7](https://www.pi.website/blog/pi07) - 🆕 🧪 **2026-04-16 研究报告**。通过语言、执行元数据及视觉子目标控制的 VLA；作者展示跨任务、跨机器人泛化，该报告不等于 openpi 已公开此模型权重。
- [LeRobot](https://github.com/huggingface/lerobot) - Hugging Face 机器人库，提供数据集、预训练策略、模仿/强化学习及硬件集成；代码为 Apache-2.0，模型许可证以各自模型卡为准。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Flerobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [InSpatio-R2S2R（影溯科技）](https://github.com/inspatio/InSpatio-R2S2R) - 🆕 🇨🇳 **2026-12-14~15（[arXiv:2612.21930](https://arxiv.org/abs/2612.21930)）**。Apache-2.0 开源 Real-to-Sim-to-Real 机器人操作学习系统（[项目主页](https://r2s2r.inspatio.com/)）与 CC-BY-4.0 [Hugging Face 数据集](https://huggingface.co/datasets/inspatio/R2S2R)（Topos 资产引擎为专有）：从少量照片重建标定工位与物理校验资产、生成仿真轨迹并零样本部署至双臂 AgileX PiPER（作者报告 40 次真机实验分布内 92% / 未见物体 80% 成功率）。 ![GitHub stars](https://img.shields.io/github/stars/inspatio/InSpatio-R2S2R?style=flat-square)
- [Linker LeRobot（灵心巧手）](https://github.com/linkerbot-org/linker-lerobot) - 🆕 🇨🇳 **2026-12-14**。灵心巧手官方 Apache-2.0 开源框架（基于 Hugging Face LeRobot 0.6.1；仿真平台即将开源），新增机械臂与灵巧手控制、Pico/手柄/ETG 电磁手套遥操作、浏览器 DAgger 采集工作台及基于 π0.5 的空间-语言-动作（SLA）策略。 ![GitHub stars](https://img.shields.io/github/stars/linkerbot-org/linker-lerobot?style=flat-square)
- [OpenVLA](https://github.com/openvla/openvla) - 💤 开放视觉语言动作模型的历史基线，含机器人操作权重及微调/推理代码；仓库最后推送于 2025 年 3 月。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenvla%2Fopenvla&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Figure Index / Helix training data](https://www.figure.ai/news/introducing-index) - 🆕 ⚡ **2026-08-25**。Figure 为 Helix 建立的专用人类视频采集计划；[9 月 3 日 Nscale 协议](https://www.figure.ai/news/figure-and-nscale-sign-strategic-partnership)以 2027 年下半年开始部署 Vera Rubin 算力为目标，尚非已交付容量。
- [Deutsche Telekom / NVIDIA Industrial AI Cloud](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/2/germany-s-first-ai-factory-for-industry) - **2026-02-04 投入运营**。与 NVIDIA、Polarise 共建的慕尼黑 AI 基础设施，面向工业训练、仿真和机器人工作负载，属于计算基础设施。
- [原力灵机 Dexmal `DM1-Flash`](https://huggingface.co/Dexmal/DM1-Flash) - 🆕 🇨🇳 **2026-12-25 至 12-30（Apache-2.0 非门控开放权重；[`arXiv:2612.44337`](https://arxiv.org/abs/2612.44337)）**。基于 `Qwen3.5-4B` 微调的轻量级 5B（约 5.4B）视觉-语言-动作（VLA）机器人基础模型，在单一策略内统一推理规划与闭环运动控制，配套 Apache-2.0 仓库 [`dexmal/opendm`](https://github.com/dexmal/opendm)（2.6K+ stars）及人形移动操作伴随权重 [`DM1-Flash-LocoManiLab`](https://huggingface.co/Dexmal/DM1-Flash-LocoManiLab)。 ![GitHub stars](https://img.shields.io/github/stars/dexmal/opendm?style=flat-square)

### 人形机器人

- [Tesla Optimus](https://www.tesla.com/AI) - Tesla 人形机器人项目，以感知、规划、平衡和操作能力执行重复性物理任务；量产目标与演示需同已独立确认的客户部署区分。
- [Figure 03](https://www.figure.ai/news/introducing-figure-03) - **2025-10-09** 发布的人形机器人，围绕 Helix 设计，配备触觉传感、柔性外覆及无线充电，面向家庭与商业场景。
- [Figure 04](https://autonews.gasgoo.com/articles/news/figure-founder-f04-robot-initiates-component-delivery-process-2054560059634376705) - **2026-05-13**。Brett Adcock 宕告 Figure 04 设计定型，零部件已开始交付，使用 Helix VLA 型号。
- [Figure package-sorting livestream](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/) - **2026-05-18 报道**。二手报道转载 Figure 分拣直播及厂商长时间自主运行主张；这是出现过错误的厂商演示，不能作为独立可靠性基准。
- [Atlas production / Hyundai factory plan](https://bostondynamics.com/blog/boston-dynamics-unveils-new-atlas-robot-to-revolutionize-industry/) - **2026-01-05 公告**。Boston Dynamics 计划 2026 年向现代及 Google DeepMind 交付首批 Atlas 机群，2027 年扩展客户；现代工厂年产 3 万台机器人属于未来产能目标。
- [Boston Dynamics Atlas](https://bostondynamics.com/products/atlas/) - 用于物料搬运的工业人形机器人，可自主更换电池并通过 Orbit 集成机队；官方规格区分 50 kg 瞬时负载与 30 kg 持续负载。
- [Figure 03 × BMW](https://www.figure.ai/news/f-03-at-bmw) - 🆕 **2026-06-30**。Figure 宣布 F.03 进入 BMW，承接此前 F.02 项目；这是部署进展，并非双方首次合作。
- [Figure AI — *The Loop*](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale) - 🆕 **2026-12-22（专有内部研究设施）**。Figure AI 建设的集群级真实世界强化学习研究设施，部署 400 台 F.03 人形机器人持续执行家居任务并通过 OTA 推送策略更新（无公开权重或 API）。
- [JAL / GMO airport humanoid trial](https://press.jal.co.jp/ja/release/202604/009501.html) - **2026-04-27 公告**。羽田机场地勤试点计划持续 2026 年 5 月至 2028 年，先分析流程和评估安全，再逐步测试机器人；行李搬运和客舱清洁属于候选应用。
- [Figure Helix 02](https://www.figure.ai/news/helix-02) - 🆕 **2026-01-27**。Figure 的 VLA 系统把像素到动作控制扩展至全身，协同行走、平衡和操作；演示包含连续厨房工作流。
- [Unitree G1 / H2](https://www.unitree.com/about/) - 用于宇树运动与操作演示的人形平台；官方历史记录 H2 于 2025 年 10 月发布，并在 2026 年展示 G1/H2。
- [Unitree R1 / R1 Air](https://www.unitree.com/mobile/R1/) - 🇨🇳 轻量人形机器人系列；官方 R1 Air 起价 $4,900，不含税费及运输。规格表仅为 R1 EDU 标注二次开发支持，科研采购应核对版本。
- [Unitree GD01](https://www.unitree.com/about/) - **2026-05-12 发布**。可在双足与四足构型间切换的载人驾驶机器人，应与自主执行任务的人形 Agent 区分。
- [HONOR Robotics D1 / A1](https://www.honor.com/ie/events/honor-robot/) - 在 2026 北京亦庄机器人半马展示的人形研究平台，具备自主感知、导航和动态运动功能；竞赛演示不能代表通用工作场景能力。
- [Zhiyuan (智元) AGIBOT](https://www.agibot.com/article/231/detail/62.html) - 🇨🇳 **APC 2026**。智元介绍七类工业解决方案及具身智能技术栈，并报告 2026 年 3 月第 1 万台机器人下线；这是制造里程碑，不能等同于独立测得的客户使用规模。
- [Unitree H 系列](https://www.unitree.com/) - 🇨🇳 国产 Boston Dynamics 对手，2026 持续迭代。
- [Unitree Shanghai IPO](https://finance.eastmoney.com/a/202608193846301835.html) - 🇨🇳 **2026-08-19**。东方财富转载上交所上市公告：宇树科技（688836）发行约 4,044.64 万股，发行价 150.80 元；此为公司动态，不属于机器人能力评测。
- [1X NEO](https://www.1x.tech/discover/neo-home-robot) - **2025-10-28** 开放预订的家用人形机器人，计划于 2026 年在美国交付，陌生家务可由专家引导；[2026-07-09 手部更新](https://www.1x.tech/discover/neos-hands)引入 25 自由度手。预订和演示不代表已广泛自主部署于家庭。
- [Mitsubishi Motors × Highlanders humanoid MOU](https://www.mitsubishi-motors.com/en/newsroom/newsrelease/2026/20260709_1.html) - **2026-07-09**。谅解备忘录拟探索人形机器人研发、三菱制造现场试用及京都工厂生产；2027 年初投产仍处于可行性研究阶段。
- [Agile Robots](https://www.agile-robots.com/) - 德中合资机器人公司，构建 AI 驱动的工业操作系统。
- [Shenzhen Humanoid Pilot Line](https://macaonews.org/news/greater-bay-area/shenzhen-production-robots/) - 🇨🇳 **2026-04-12** 首条人形机器人中试线（深圳乐聚 + 东方精工）。2 小时一台，年 500~1000 台。佛山 1 万台 / 年大规模工厂同步规划中。

### 消费级机器人 / 可穿戴

- [Doubao AI Glasses (ByteDance)](https://technode.com/2026/03/18/bytedance-reportedly-delays-doubao-ai-glasses-launch-plan/) - ⚠️ 🇨🇳 **2026-03-18 报道**：第一代生产计划延迟，上市可能性较低；该来源未确认正式公开发售。
- [Nothing AI Glasses/Earbuds](https://techcrunch.com/2026/04/01/nothings-ai-devices-plan-reportedly-contains-smart-glasses-and-earbuds/) - 🧪 2026 年 3 月报道：Nothing 计划推出 AI 智能眼镜 + 耳机，目标 2027 年发布。
- [Samsung Galaxy AI](https://www.samsung.com/us/galaxy-ai/) - Samsung 设备上的通信、搜索及内容辅助 AI 功能；可用性与处理位置随功能、设备及地区而异。
- [Meta Ray-Ban Display / Ray-Ban Meta](https://www.meta.com/ai-glasses/) - Meta AI 眼镜产品系列，包括显示型及相机/音频型；支持功能和供应情况应按官方地区目录核对。⚠️ **2026-12-24（荷兰临时禁令）**：阿姆斯特丹地方法院作出简易程序裁决（[`ECLI:NL:RBAMS:2026:12601`](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBAMS:2026:12601) 与 [`ECLI:NL:RBAMS:2026:12602`](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBAMS:2026:12602)），禁止 Meta 在荷兰提供其 AI 智能眼镜，并禁止在缺乏合法 GDPR/AVG 依据的情况下处理所拍摄素材中的个人数据（含用于 AI 训练；Meta 表示将提起上诉）。

### 自动驾驶

- [Tesla FSD (Supervised)](https://www.tesla.com/support/fsd) - 需要驾驶员主动监督的辅助驾驶软件；官方支持页面明确说明它不会使车辆成为自动驾驶汽车，功能随硬件、软件及地区变化。
- [Waymo](https://waymo.com/) - ⚡ **2026-09-01**：[Denver、San Diego、Tampa 迎来首批公众乘客](https://waymo.com/blog/2026/09/ride-in-denver-san-diego-tampa/)，提供无人驾驶载客的城市增至 14 个，仍从意向名单逐步开放；Houston 于 8 月 20 日面向所有人开放。未来市场公告需与实际服务区分。
- [NVIDIA Alpamayo 2 Super](https://huggingface.co/nvidia/Alpamayo2-Super) - 🆕 **2026-08-04 公开权重**。用于自动驾驶研究的推理 VLA，生成轨迹及因果推理，配套 AlpaSim、AlpaGym；模型发布并不等于已部署自动驾驶系统获得认证。
- [Pony.ai × Uber Europe](https://cnevpost.com/2026/08/14/pony-ai-uber-2000-robotaxis-europe/) - 🇨🇳 **2026-08-14 报道**。合作扩展计划在欧洲五城部署超过 2,000 辆 Robotaxi，并计划进入中东；分阶段部署计划不代表全部车队已运营。
- [WeRide / Pony.ai / Baidu Apollo](https://www.weride.ai/) - 🇨🇳 中国 L4 车队扩区。
- [北京人形 X-Humanoid `TG-WGI-RSI`](https://github.com/Open-X-Humanoid/TG-WGI-RSI) - 🆕 🇨🇳 ⚠️ **未经验证**（早期官方仓库，评审时 2★；MIT）。北京人形机器人创新中心（`Open-X-Humanoid`）官方开源的机器人 RSI 视觉-语言-动作推理与评测代码库，用于 RoboLab-120 提交（厂商自报 120 项任务 / 3,000 回合成功率 61.0%）。 ![GitHub stars](https://img.shields.io/github/stars/Open-X-Humanoid/TG-WGI-RSI?style=flat-square)
- [Phai-E1（第四范式 / `PhanthyMotus`）](https://huggingface.co/PhaiModelLab/Phai-E1) - 🆕 🇨🇳 **2026-12-24（非门控 Apache-2.0 开放权重；[模型页](https://phai.phanthy.com/e1)、[魔搭](https://www.modelscope.cn/models/PhaiModelLab/Phai-E1)、[`4paradigm/phanthymotus`](https://github.com/4paradigm/phanthymotus)）**。范式智能 `PhaiModelLab` 基于 `Qwen3.5-4B-Instruct` 后训练的 4B 端侧具身机器人高层规划 VLM，输出结构化工具调用以支持多步任务拆解与失败重规划，并深度适配 Apache-2.0 `PhanthyMotus` Agent Loop 与 MCP 数据总线（作者自报 LIBERO-Pro 总平均 0.75）。

---

## 🎮 Agent 仿真与世界模型

*Agent 在仿真世界中训练、观察、应力测试的研究环境。世界模型 / 具身研究渗透到语言 Agent 设计中后越来越重要。*

- [HiDream Video / API-World](https://github.com/HiDream-ai/API-World) - 🆕 🇨🇳 **2026-12-15（[arXiv:2612.22396](https://arxiv.org/abs/2612.22396)）**。MIT 开源智能体可编程交互世界模型框架（`wa`）与 `API World Bench`（38 类 1,064 条评测序列），通过编程智能体将自然语言指令与参考图像转化为可编辑的 Godot 4 虚拟世界，支持物理仿真、无损语义推演、原生深度与持久世界记忆（需 Linux、支持 SAM 3 的 CUDA GPU 与 Godot 4.3+；200+ stars）。 ![GitHub stars](https://img.shields.io/github/stars/HiDream-ai/API-World?style=flat-square)
- [LynnReal-Hand](https://github.com/LynnReal-AI/LynnReal) - 🆕 🇨🇳 **2026-11-16 至 11-17（[arXiv:2611.21479](https://arxiv.org/abs/2611.21479)）**。33B 手部控制视频世界模型（Base 1344×768 与 3 步因果 Fast 960×540；作者自报单卡 H200 540p 达 18.03 FPS），遵循非 OSI **MiniMax H3 Community License Agreement**（排除欧盟、英国、美国与韩国；主仓无顶层 `LICENSE`）。 ![GitHub stars](https://img.shields.io/github/stars/LynnReal-AI/LynnReal?style=flat-square)
- [Doubao-Seed-World-1.0-Preview](https://ark.volcengine.com/region:cn-beijing/docs/seed-world-1-0) - 🆕 🇨🇳 🧪 **2026-12-15 至 12-16（Preview / Beta；火山引擎 Force 大会）**。字节跳动火山方舟专有实时交互式音画同步世界模型（`doubao-seed-world-1-0-preview-261215`），支持单图构建交互场景及键鼠操作、自然语言指令与拖拽轨迹控制。
- [ABot-World 0.5](https://github.com/amap-cvlab/ABot-World) - 🆕 🇨🇳 **2026-11-24 / 12-03（[arXiv:2612.05986](https://arxiv.org/abs/2612.05986)、[项目主页](https://amap-cvlab.github.io/ABot-World/)）**。高德 AMAP CV Lab 交互式世界模型体系，结合 Apache-2.0 开源代码与开放权重 **Iris-5B**（[HF 权重](https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris)，基于 Wan2.2-5B 的动作条件视频模型）和 **Halo-30B**（原生音视频同步扩散 Transformer；核查时 HF 未公开 Halo-30B 权重；规模化物理评分提升为厂商自报）。 ![GitHub stars](https://img.shields.io/github/stars/amap-cvlab/ABot-World?style=flat-square)
- [Atlas (World Labs)](https://worldlabs.ai/blog/atlas-paper) - 🆕 🧪 **2026-12-08（技术报告，[arXiv:2612.12474](https://arxiv.org/abs/2612.12474)）**。14B 逐帧自回归扩散世界模型，统一 3D 重建与生成（原生 128 视角 1280×720，支持文本、图像、深度与时间戳条件及 RICE 相机编码），现通过 Web 应用与开发者 API 提供；**代码与模型权重计划于 2027 年初发布，目前尚未公布许可证**。
- [Generative Agents](https://github.com/joonspk-research/generative_agents) - 💤 Smallville 历史研究实现（Park 等，2023），以记忆、反思和规划驱动 25 个模拟角色。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjoonspk-research%2Fgenerative_agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Voyager](https://github.com/MineDojo/Voyager) - 💤 Minecraft 历史 Agent（Wang 等，2023），结合 GPT-4、自动课程与持续增长的可执行技能库进行开放探索。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMineDojo%2FVoyager&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) - 用真实 GitHub issue 训练 SWE Agent 的开放环境，SWE-bench 配套。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-Gym%2FSWE-Gym&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [WebArena / WebArena-Verified](https://webarena.dev/) - 用于浏览器 Agent 评测的自托管网页环境；[WebArena-Verified](https://github.com/ServiceNow/webarena-verified)提供经复核任务、参考答案与确定性评估器，提高复现性。
- [WorkArena](https://github.com/ServiceNow/WorkArena) - ServiceNow 出品的企业工作场景 Web Agent 基准。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FServiceNow%2FWorkArena&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genie 4](https://aistudio.google.com/docs/models/genie-4) - 🆕 **2026-11-19（正式发布）**。Google 登陆 Interactions API 的实时交互式世界模型（`genie-4`），通过 WebRTC 或 WebSockets 流式输出可操控的 24 fps 16:9 视频与同步 48 kHz 立体声；付费层输入/文本输出/视频输出分别为每百万 token $1.50 / $9.00 / $17.50（约 $0.10/秒；[更新日志](https://aistudio.google.com/docs/changelog)），独立于 Genie 3 研究原型。
- [EdenLive](https://github.com/VAST-AI-Research/EdenLive) - 🆕 **2026 年 12 月**。VAST Project Eden 推出的 Apache-2.0 实时生成渲染器（RTX 5090 可达 24+ fps），将交互式世界模型的状态演化（由编程智能体或引擎驱动）与视觉外观渲染解耦（[arXiv 2612.11880](https://arxiv.org/abs/2612.11880)、[权重](https://huggingface.co/VAST-AI/EdenLive)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVAST-AI-Research%2FEdenLive&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SceneSmith](https://github.com/nepfaff/scenesmith) - 🆕 **2026-02-09（[arXiv:2602.09153](https://arxiv.org/abs/2602.09153)；ICML 2026 Spotlight）**。MIT CSAIL 与丰田研究院（TRI）开源的 MIT 许可 VLM 多智能体流水线，可生成物理一致、可直接用于机器人训练的仿真级 3D 室内场景。 ![GitHub stars](https://img.shields.io/github/stars/nepfaff/scenesmith?style=flat-square)
- [Real2Worlds2Real](https://arxiv.org/abs/2611.31098) - 🆕 🧪 **2026-11-23（仅论文；UC Berkeley / NVIDIA 等）**。自我改进的智能体 Real2Sim2Real 框架，结合视觉与执行反馈构建数字孪生与“数字表亲”环境并蒸馏可复用技能（尚未确认公开代码仓库）。
- [Genie 3 / Project Genie](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/) - 🧪 Google 通过 Project Genie 原型提供交互式世界模型体验，最初于 2026-01-29 向美国 Google AI Ultra 订阅者开放；这是托管实验服务，并非开放模型权重。
- [NVIDIA Cosmos](https://github.com/nvidia-cosmos/cosmos-predict2) - 📦 **已归档**。具身 AI / 机器人的世界模型基础，生成物理合理的视频未来。predict1 已弃用，由 Cosmos-Predict2 接替（Predict 2.5 于 CES 2026 发布）；另见上方 Cosmos 3（2026-06）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnvidia-cosmos%2Fcosmos-predict2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Snowflake Agent World Model (AWM)](https://github.com/Snowflake-Labs/agent-world-model) - **2026 年 2 月 10 日开源，5 月 1 日被 ICML 2026 接收**。合成环境生成流水线，一次性产出 1,000 个可执行的、SQL 数据库驱动的工具调用环境（35K+ 工具，10K 任务），通过统一 MCP 接口暴露——支持大规模多回合 Agent RL。基础设施已合入 `meta-pytorch/OpenEnv`。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSnowflake-Labs%2Fagent-world-model&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen-AgentWorld](https://github.com/QwenLM/Qwen-AgentWorld) - **2026-06-24**。Qwen-AgentWorld-35B-A3B 是预测环境状态转移的开放语言世界模型，配套发布覆盖七类 Agent 场景的 AgentWorldBench。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2FQwen-AgentWorld&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SimWorld](https://github.com/SimWorld-AI/SimWorld) - 基于 Unreal Engine 5 的开放式真实感模拟器，用于在复杂物理与社交环境中测试自主 AI Agent。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSimWorld-AI%2FSimWorld&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Newton](https://github.com/newton-physics/newton) - 🆕 ⚡ **v1.5.1，2026-08-28**。基于 NVIDIA Warp 的 GPU 加速机器人物理引擎，NVIDIA、Google DeepMind、Disney Research 参与开发；Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnewton-physics%2Fnewton&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab) - 基于 Isaac Sim 的官方机器人学习框架，支持强化学习、模仿学习和评测；应按模拟器版本选取兼容的稳定版或明确标识的 beta。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fisaac-sim%2FIsaacLab&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) - 面向机器人学习与具身 AI 的物理仿真平台，支持多类材料和机器人；仓库已从 `Genesis` 迁移至 `genesis-world`。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FGenesis-Embodied-AI%2Fgenesis-world&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GameScaling & GameDojo（米哈游崩坏 AI 研发团队）](https://github.com/THUSI-Lab/GameScaling) - 🆕 🇨🇳 **2026 年 10–11 月**。面向多样化虚拟世界具身智能体的持续预训练项目（[arXiv:2610.28698](https://arxiv.org/abs/2610.28698)，米哈游联合清华/国科大/港大等）：Apache-2.0 推理与评测代码仓（不含训练代码）及 [Hugging Face](https://huggingface.co/collections/THUSI-Lab/gamescaling-model) 上 8 个 Apache-2.0 bf16 检查点（基于 Qwen3.5 的 `GameScaling-0.8B/2B/9B/27B-S1/S3`），配套 [GameDojo](https://gamedojo-benchmark.github.io/) 实时交互游戏基准（[arXiv:2611.30771](https://arxiv.org/abs/2611.30771)，20 款游戏 120 场 Boss 战、`GameDojo-4B` 与 600 小时数据集）。 ![GitHub stars](https://img.shields.io/github/stars/THUSI-Lab/GameScaling?style=flat-square)
- [Gamer（米哈游崩坏 AI 研发团队）](https://github.com/RainBowLuoCS/Gamer) - 🆕 🇨🇳 **2026 年 11 月**。面向长程实时键鼠游戏智能体的通用视觉-语言-动作（VLA）基础模型框架（[arXiv:2611.18397](https://arxiv.org/abs/2611.18397)、[项目主页](https://mihoyo-gamer.github.io/)，米哈游联合 NUS/清华/国科大/中科大），融合感知、记忆与稀疏思考指令微调；代码与文档为 Apache-2.0（`Streaming-vLLM` 推理引擎标注“Coming soon”，尚未列出独立于 GameScaling HF 合集的 Gamer 权重，第三方游戏素材不在 Apache-2.0 授权范围内）。 ![GitHub stars](https://img.shields.io/github/stars/RainBowLuoCS/Gamer?style=flat-square)
- [阿里 HappyOyster 1.5（快乐生蚝 1.5）](https://www.happyoyster.cn/) - 🆕 🇨🇳 **2026-12-15**。阿里巴巴专有托管实时交互世界模型（无开放权重；[厂商供稿公告](https://www.qbitai.com/2026/12/517377.html)）：厂商自报支持文本/图像/语音输入、持续 3 分钟以上 720p 音画同出、实时文本指令控制（文本响应约 1 秒 / 移动控制约 0.5 秒，均为厂商自报）与统一 3D 坐标长程空间记忆；赠送 200 免费积分（10 分钟 API 规划近期上线）。
- [北京人形 X-Humanoid `Pelican-Sim 2.0`](https://github.com/Open-X-Humanoid/Pelican-Sim2.0) - 🆕 🇨🇳 ⚠️ **未经验证**（早期官方仓库，评审时 1★；Apache-2.0）。北京人形机器人创新中心（`Open-X-Humanoid`）面向开放世界具身交互的统一世界模型仿真器官方代码库（榜单成绩为厂商自报；另行宣传的 `Pelican-VL 3.0` 权重尚未在 Hugging Face 发布）。 ![GitHub stars](https://img.shields.io/github/stars/Open-X-Humanoid/Pelican-Sim2.0?style=flat-square)
- [腾讯混元 Hy-World 3](https://arxiv.org/abs/2612.34622) - 🆕 🇨🇳 **2026-12-21（仅论文；尚无公开权重或代码仓）**。在 Hy-World 2 基础上演进的多模态 3D 世界模型，由 Generator（高分辨率全景与新视角生成）、Reconstructor（3D 几何/高斯泼溅重建）与 Composer（借编程智能体编辑、分解场景并集成网格资产以供下游仿真）三模块组成。
- [字节跳动 SeedWorld 1.0 Preview](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) - 🆕 🇨🇳 **2026-12-29（受邀企业预览与候补名单；暂无公开定价、权重或许可证）**。字节跳动 Seed 交互式世界模型预览版，正面向受邀企业合作伙伴逐步开放（基准脚注标注日期 2026-12-15；[博客目录](https://seed.bytedance.com/en/blog_list/models)）。
- [蚂蚁集团 `Duo 1.2`（`inclusionAI/Duo`）](https://github.com/inclusionAI/Duo) - 🆕 🇨🇳 **2026-12-27 至 12-29（Apache-2.0 代码；非 OSI 权重许可）**。面向实时全双工交互的互惠音视频世界模型（[`arXiv:2611.15131`](https://arxiv.org/abs/2611.15131)）；非门控权重（[`Duo-1.2-distill`](https://huggingface.co/inclusionAI/Duo-1.2-distill)、[`Duo-1.2-distill-quant`](https://huggingface.co/inclusionAI/Duo-1.2-distill-quant)、[`Duo-1.2-causal-base`](https://huggingface.co/inclusionAI/Duo-1.2-causal-base)）适用非 OSI **`MiniMax H3 Community License Agreement`**，明确排除欧盟、英国、韩国与美国地区。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/Duo?style=flat-square)
- [高德（阿里）`ABot-Sim 0`](https://arxiv.org/abs/2612.45318) - 🆕 🇨🇳 **2026-12-28（论文及非商用 `CC-BY-NC-SA-4.0` 3D 资产）**。具身智能仿真平台与非门控数据集 [`acvlab/ABot-Sim-0-Assets`](https://huggingface.co/datasets/acvlab/ABot-Sim-0-Assets)，提供涵盖 423 个品类的 3,500+ 可交互铰接 3D 物体及 34 套 Blender/GLB/USD 室内场景（[项目主页](https://abot-world.amap.com/simulation-assets)），支持机器人操作的 Sim-to-Real 迁移。

---

## 📊 评测与 Leaderboard

*评测套件及动态排行榜；2026-12-14 核对。*

> **结合实验设置解读分数。** 模型版本、Agent 框架、数据集修订、工具权限和重试/算力预算都会影响结果。无法确定原始评测设置的旧领先者快照已移除。优先使用可复现的原始评测，并评估自己的实际任务。
>
> [OpenAI 7 月 8 日的 SWE-bench Pro 审计](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)发现显著任务质量问题；[Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0)也修改了任务与资源。跨版本比较前必须核对方法。

- [Epoch AI —《笔记本级开源模型平均滞后前沿 11 个月》](https://epoch.ai/data-insights/laptop-open-models-eci-gap) - 🆕 **2026-12-21 ECI 重拟合数据（CC BY 实证分析，非模型发布）**。Epoch AI 分析指出 40B 以下开放权重模型在 Epoch Capabilities Index（ECI）上平均滞后前沿趋势 11.2 个月（90% 置信区间 9.8–12.2，由 ECI 156.3 的 Muse Glimmer 1.5 领跑），其中编程与 STEM 滞后约 5–7 个月，SimpleQA Verified 滞后约 28 个月。
- [SB Intuitions `JamC-QA-V2`](https://huggingface.co/datasets/sbintuitions/JamC-QA-V2) - 🆕 🇯🇵 **CC-BY-SA-4.0（非门控 `v2.0` 数据集；2026-12-25 推介）**。软银子公司 SB Intuitions 维护的日本文化知识四选一问答基准，包含 2,464 条测试样本与 52 条开发样本，并标注类别与难度。
- [SREGym](https://github.com/SREGym/SREGym) - 🆕 **NeurIPS 2026 评测与数据集赛道（`v1.1`，MIT；[arXiv:2605.07161](https://arxiv.org/abs/2605.07161)）**。面向 AI SRE 智能体的模块化实时云原生基准环境，内置故障与环境噪声注入器，模拟跨 90 项真实 SRE 生产问题的亚稳态与关联故障。 ![GitHub stars](https://img.shields.io/github/stars/SREGym/SREGym?style=flat-square)
- [SudoBench](https://arxiv.org/abs/2611.35886) - 🆕 **2026-11-26（NeurIPS 2026 评测与数据集赛道）**。面向 LLM 智能体的上下文授权基准（Dawn Song / Chenguang Wang 实验室），审计 OpenClaw 谱系运行时在 135 组成对翻转场景下的表现（困惑代理人、来源标签间接提示注入与作用域校验间接提示注入）；MIT [代码](https://github.com/wang-research-lab/SudoBench)与 CC BY 4.0 [Hugging Face 数据集](https://huggingface.co/datasets/WangResearchLab/SudoBench)。 ![GitHub stars](https://img.shields.io/github/stars/wang-research-lab/SudoBench?style=flat-square)
- [RSI-Compass](https://github.com/hypervolve-ai/rsi-compass) - 🆕 🇨🇳 ⚠️ **未经验证**（评审时 15 stars，2026-12-09 创建）。**2026-12-11（[arXiv:2612.18769](https://arxiv.org/abs/2612.18769)、[榜单](https://hypervolve-ai.github.io/rsi-compass/)）**。超进化智能（Hypervolve）基于 Harbor 容器化运行时的 Apache-2.0 三层级基准套件（v0.1，5 组 Base–Near 家族共 10 项任务），评测自主研究、自我改进与递归自我改进（论文 CC BY 4.0；门控混合许可数据集 [`hypervolve-ai/rsi-compass-assets`](https://huggingface.co/datasets/hypervolve-ai/rsi-compass-assets)；各模型排名为作者自报）。 ![GitHub stars](https://img.shields.io/github/stars/hypervolve-ai/rsi-compass?style=flat-square)
- [Sakana AI JFinBench](https://sakana.ai/jfinbench/) - 🆕 **2026-11-17**。Sakana AI 官方可持续刷新的日语金融资格考试基准（[Apache-2.0 仓库](https://github.com/SakanaAI/JFinBench)与 Hugging Face 数据集；通过人机协同编程 Agent 流水线由 2026 年 6 项日本金融资格考试构建 321 道题目）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/JFinBench?style=flat-square)
- [MLS-Bench](https://github.com/Imbernoulli/MLS-Bench) - 🆕 **NeurIPS 2026 Evaluations & Datasets Track（[arXiv:2605.08678](https://arxiv.org/abs/2605.08678)）**。评估 AI 系统发明可泛化机器学习方法（而非例行调参）的基准（**仓库缺少顶层 `LICENSE` 文件**）。 ![GitHub stars](https://img.shields.io/github/stars/Imbernoulli/MLS-Bench?style=flat-square)
- [Meta PSIVal](https://research.meta.ai/blog/psival) - 🆕 🧪 Meta Superintelligence Labs 长程个人 Agent 研究评测（`v0` / `v0.2.5`，共 37 个场景；原文未标注发布日期）。厂商自报平均通过率最高为 Muse Wonder Full 27.6%（单次 rollout 约 $23，5 次 rollout 全通场景仅占 5.4%）；Meta 明确说明 PSIVal 为研究评测，不能证明现实安全性或可靠性，且未公开任务仓库、评测框架或许可证。
- [CoffeeBench v2](https://github.com/SakanaAI/CoffeeBench) - 🆕 **2026-12-10（v2；NeurIPS 2026 Evaluations & Datasets Track；[arXiv:2606.16613](https://arxiv.org/abs/2606.16613)）**。Sakana AI 与 KPMG AZSA LLC 联合推出的 Apache-2.0 基准，模拟由自主编程 Agent 运营的 90 天、6 企业咖啡供应链（含先进先出库存与权责发生制会计）；v2 新增 KPI 压力赛道，考察前沿模型自发实施循环交易的行为（[博客](https://sakana.ai/coffee-bench/)）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/CoffeeBench?style=flat-square)
- [Sakana AI SpeechFreq-Yomi](https://huggingface.co/datasets/SakanaAI/speechfreq-yomi-bench) - 🆕 🇯🇵 **2026-12-23（非门控评测集；非 OSI `SpeechFreq-Yomi Evaluation License v1.0`，仅限学术/商业评测）**。与 `LongTail-TTS` 配套的日语 TTS 读音评测基准（[公告](https://pub.sakana.ai/j-tts/)、[arXiv:2611.37197](https://arxiv.org/abs/2611.37197)），收录源自 LLM-jp Corpus v4 的 15,150 条按口语汉字词频分层的测试句。
- [FantasticML](https://arxiv.org/abs/2612.03329) - 🆕 **2026-12-02**（论文 CC BY 4.0；[官网与榜单](https://fantastic-ml.com)、[Apache-2.0 仓库](https://github.com/imbernoulli/fantastic-ml)）。UC 伯克利、普林斯顿、斯坦福、CMU、MIT 与哈佛联合发布的专家核验前沿机器学习研究动态基准，涵盖 48 项活跃研究任务（每项由 ≥2 位领域专家监督），并附轻量级问答预测集 FanML-Alchemy。![GitHub stars](https://img.shields.io/github/stars/imbernoulli/fantastic-ml?style=flat-square)
- [Mini-Frontier-Lab (MFL)](https://github.com/facebookresearch/mini-frontier-lab) - 🆕 **2026-12-10（[arXiv:2612.17333](https://arxiv.org/abs/2612.17333)）**。Meta FAIR/TBD、斯坦福、UC 伯克利与普林斯顿联合基准（MIT 代码、CC BY-SA 4.0 论文），包含 29 项运行在真实 LLM 训练栈与 8-GPU 节点上的长程开放式 AI 研究任务；8 个前沿模型中最高仅达到专家前沿门槛的 **3.4% pass@1**。 ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/mini-frontier-lab?style=flat-square)
- [τ²-bench / τ³-bench](https://github.com/sierra-research/tau2-bench) - Sierra 的工具-Agent-用户交互基准现含语音及知识检索任务；**v1.0.1（2026-07-22）**修正 banking_knowledge 评分，该领域成绩需按版本比较。
- [BenchLM](https://benchlm.ai/) - 跨基准聚合及模型发布追踪；比较系统前应核对分数的原始来源、日期和评测框架。
- [SWE-bench Verified](https://www.swebench.com/) - 经人工筛选的 500 道 GitHub issue 修复任务；应区分统一 Bash Only/mini-SWE-agent 环境与自定义 Agent 投稿。
- [GPQA Diamond](https://github.com/idavidrein/gpqa) - 专家编写的研究生级科学问答；应固定数据划分，并随成绩报告提示、工具和采样策略。
- [ARC-AGI-2](https://arcprize.org/) - 面向陌生任务的抽象视觉推理；官方排行榜区分系统及计算预算，不能把所有结果都当作基础模型分数。
- [ARC-AGI-3](https://arcprize.org/leaderboard) - 通过交互环境衡量 Agent 学习陌生规则和适应的效率；应查阅官方成本/能力视图，而非沿用发布初期分数。
- [OSWorld](https://os-world.github.io/) - 在真实桌面环境中评测开放式计算机任务；结果取决于 Agent、模型、动作接口和步数预算。
- [Arena (formerly LMArena / Chatbot Arena)](https://arena.ai/) - 覆盖多种模态的人类偏好比较；偏好排名不等同于任务完成率或安全评测。
- [MMLU-Pro](https://github.com/TIGER-AI-Lab/MMLU-Pro) - MMLU 的推理导向扩展，包含更难的多选题与公开评测实现。
- [LiveCodeBench](https://livecodebench.github.io/) - 持续收集编程竞赛题目；按日期筛选评测有助于分析数据污染风险及题目难度变化。
- [Humanity’s Last Exam (HLE)](https://agi.safe.ai/) - 专家级跨学科基准，定稿题集含 2,500 题，另有持续维护的 HLE-Rolling；它与 AIME 数学竞赛基准不同。
- [Terminal-Bench 4.1](https://www.tbench.ai/news/terminal-bench-4-1) - 🆕 Terminal-Bench 4.0 的纯验证器维护修订，强化防奖励作弊（11,550 次测试中约 1.16% 结果翻转，35 个重评 Agent 均保持在 4.0 的 95% 置信区间内，未改动 Agent 侧环境）；4.1 分数需与 4.0 分开报告。
- [Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0) - 🆕 ⚡ **2026-08-28**。终端基准重新校准资源、修复任务并移除饱和/有问题样本；任务集和环境预算变化，需要重新运行，不能直接比较 2.x/3.0 分数。
- [BenchCAD 2.1 Core (Kaggle Benchmarks)](https://benchcad.com/blog/benchcad-2-1.html) - 🆕 **2026-12-08（Kaggle 上线）**。托管于 [Kaggle Benchmarks](https://www.kaggle.com/benchmarks) 的 100 题留出集工程执行评测，采用现成 Agent、统一预算与 3 次运行（GPT-6.2 Astra Max 86.2%、Claude Fable 5.2 Max 74.1%、GPT-6.2 Sol Max 73.3%）；**与各实验室定制 Harness 的 [BenchCAD](https://github.com/BenchCAD-org/benchcad-2-main) 分数不可直接互换**。
- [AI4Sci-Bench](https://arxiv.org/abs/2612.13502) - 🆕 🧪 **2026-12-08 提交（预印本，CC BY-NC-SA 4.0）**。100 道端到端科研编程任务，由验证器重跑 Agent 代码并比对封闭参考输出；7 个受测前沿模型中最佳单次通过率仅 24.3%，31 道题无一通过。
- [RSI-Exam 1.0](https://github.com/aiming-lab/RSI-Exam) - 🆕 **2026-12-08**。MIT 许可的长时程可执行科研基准，收录 130 余位领域专家贡献的 6 领域 80 项任务（最长 12 小时），由独立验证器在留出输入上评分（[arXiv 2612.12838](https://arxiv.org/abs/2612.12838)、[数据集](https://huggingface.co/datasets/RSI-Exam/RSI-Exam-1.0)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faiming-lab%2FRSI-Exam&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [EmbodiVerse](https://arxiv.org/abs/2612.04362) - 🆕 🇨🇳 **2026-12-02 提交（12-08 公开）**。MirroS 联合 23 家机构基于 Isaac Sim 5.1 + Newton 构建的开放世界具身基准，覆盖 143 种本体与 1,000 项任务（公开 EmbodiVerse-100 子集与榜单）；论文 CC BY-NC-SA 4.0，[SDK/仓库](https://github.com/MirroS-Lab/EmbodiVerse)仅限学术研究/评测（与 `arXiv:2612.07456` 为不同项目）。 ![GitHub stars](https://img.shields.io/github/stars/MirroS-Lab/EmbodiVerse?style=flat-square)
- [RoboEscape](https://arxiv.org/abs/2612.02012) - 🆕 🇨🇳 **2026-12-01 提交**。复旦/清华/美团 Apache-2.0 可验证密室逃脱机器人 Agent 评测框架，含 5 级难度 100 关（11 模型 560 次评分尝试，仿真单臂移动机器人单室最高 60%、多室 18.8%；[GitHub](https://github.com/FudanCVL/RoboEscape)）。 ![GitHub stars](https://img.shields.io/github/stars/FudanCVL/RoboEscape?style=flat-square)
- [DejaVuBench](https://arxiv.org/abs/2612.10884) - 🆕 🧪 **2026-12-07 提交（预印本）**。超长周期 Agent 记忆基准，涵盖 6 个任务套件并在超过 1M 上下文窗口的 6–35M 新 token 上评估持续学习；**代码与任务尚未公开**（勿当作公开榜单引用）。
- [Multimodal Knowledge Agent (MKA)](https://artificialanalysis.ai/articles/google-deepmind-multimodal-knowledge-agent) - 🆕 **2026 年 11 月 17 日**。Google DeepMind 与 Artificial Analysis 的 200 项私有可视化知识工作任务基准，按 climb 与 regression 评分而非单一通过率。
- [Artificial Analysis Decision Index v2](https://artificialanalysis.ai/articles/decision-index-v2) - 🆕 **2026 年 11 月 9 日**。衡量不确定性下决策质量的修订指数；比较厂商前应核对任务集与权重。
- [Terminal-Bench-Science 0.1](https://www.tbench.ai/news/terminal-bench-science-0-1) - 🆕 ⚡ **2026-08-27**。70 个经专家审阅的科研工作流，覆盖生命、物理、地球、数学及工程科学，以可复现的任务专用测试评测。
- [AutomationBench](https://zapier.com/benchmarks) - Zapier 的业务工作流基准，覆盖销售、市场、运营、客服、财务和人力资源，按最终环境状态确定性评分，并区分公开/私有任务集；2026年9月的前沿模型发布引用了该基准，分数由厂商自报。
- [OSWorld 2.0](https://github.com/xlang-ai/OSWorld-V2) - 新一代桌面 Agent 基准；v2026.08.08 版修订任务以防止奖励投机，并固定资源与模拟网站。厂商还会报告离线/部分得分等子集变体，只能在相同任务集和评分方式下比较。
- [DeepSWE v1.1](https://deepswe.datacurve.ai/blog/deepswe-v1-1) - Datacurve 的 113 个原创长周期软件工程任务；v1.1 只在全新验证容器中评测已提交代码，分数不能与 v1.0 直接比较。
- [Wolfram LLM Benchmarking Project](https://www.wolfram.com/llm-benchmarking-project/) - Wolfram 持续评测从英文需求生成 Wolfram Language 代码的能力。
- [Terminal-Bench 2.0 (legacy)](https://www.tbench.ai/news/announcement-2-0) - 含 89 道终端任务的历史版本，保留用于理解旧论文；后续版本修正了任务及环境问题。
- [GDPval](https://openai.com/index/gdpval/) - OpenAI 对 44 种职业、九个行业中经济价值任务的评测；原始任务/评分与第三方基于 GDPval 的排行榜应分别看待。
- [SWE-bench Pro](https://github.com/scaleapi/SWE-bench_Pro-os) - 仓库级软件工程基准；[OpenAI 2026-07-08 审计](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)指出大量任务质量缺陷，并撤回此前采用建议，应审查任务并结合其他评测。
- [LLM-Stats Live Leaderboard](https://llm-stats.com/llm-updates) - 模型新闻与基准聚合信息流；应进一步查看链接中的模型卡、发布说明或原始基准。
- [Gartner Magic Quadrant 2026 — Enterprise AI Coding Agents](https://cursor.com/blog/cursor-leads-gartner-mq-2026) - 厂商发布的 Gartner 分析报告摘要，称 Cursor 被列为领导者；这是市场研究，而非可复现的模型基准。
- [Terminal-Bench 2.1 (legacy)](https://www.tbench.ai/news/terminal-bench-2-1) - **2026-05-06** 发布，修复 Terminal-Bench 2.0 的任务/环境问题；成绩需注明对应任务版本与评测框架。
- [Agent Memory Benchmark (AMB)](https://github.com/vectorize-io/agent-memory-benchmark) - 开放的长期 Agent 记忆评测，公开数据、提示、评分和结果；由 Hindsight 团队创建，解读时应注意评测者关联。
- [StepShield](https://github.com/glo26/stepshield) - 🆕 **2026-01-29（[arXiv:2601.22136](https://arxiv.org/abs/2601.22136)；NeurIPS 2026 基准）**。面向失控 Agent 的时序护栏评测基准，覆盖 9,429 条按步标注轨迹并将干预及时性作为核心指标（代码 MIT / 数据 CC BY 4.0）。 ![GitHub stars](https://img.shields.io/github/stars/glo26/stepshield?style=flat-square)
- [CivBench（`civ6-mcp`）](https://github.com/lmwilki/civ6-mcp) - 🆕 **2026-11-04（[arXiv:2609.02459](https://arxiv.org/abs/2609.02459)；NeurIPS 2026）**。MIT 许可的长周期 MCP Agent 评测基准与服务器，通过 76 个 MCP 工具在《文明 VI》300+ 回合、数千次工具调用中评估智能体。 ![GitHub stars](https://img.shields.io/github/stars/lmwilki/civ6-mcp?style=flat-square)
- [Exgentic 与 Open Agent Leaderboard](https://github.com/Exgentic/exgentic) - 🆕 **NeurIPS 2026（[arXiv:2602.22953](https://arxiv.org/abs/2602.22953)）**。IBM Research 与 MIT-IBM Watson AI Lab 开源的 Apache-2.0 协议无关智能体评测框架及公开 [Open Agent Leaderboard](https://www.exgentic.ai/)，覆盖 5 种 Agent 架构 × 5 种基座模型 × 6 个基准并公开 Hugging Face 轨迹。 ![GitHub stars](https://img.shields.io/github/stars/Exgentic/exgentic?style=flat-square)
- [Agents’ Last Exam (ALE)](https://snorkel.ai/leaderboard/agents-last-exam/) - 与领域专家共建的长程专业工作流基准（[Apache-2.0 仓库](https://github.com/rdi-berkeley/agents-last-exam)、[arXiv:2606.05405](https://arxiv.org/abs/2606.05405)，NeurIPS 2026 E&D Track）；应区分已发布的参考子集、更大的任务集合及未来扩展目标。 ![GitHub stars](https://img.shields.io/github/stars/rdi-berkeley/agents-last-exam?style=flat-square)
- [JetBrains Kotlin Benchmark](https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/) - JetBrains 官方 Kotlin 编程 Agent 评测，覆盖从理解 issue 到实现并通过测试的仓库任务。
- [Stripe Agent Benchmark](https://stripe.com/blog/can-ai-agents-build-real-stripe-integrations) - Stripe 评测 Agent 在较长软件工程流程中完成完整集成的能力；应检查任务设置，不能从单一分数推断生产就绪。
- [GAIA Benchmark](https://huggingface.co/spaces/gaia-benchmark/leaderboard) - 结合推理、浏览与工具使用的通用助手基准；[论文](https://arxiv.org/abs/2311.12983)介绍 466 个问题，评测使用保留答案。
- [LiveBench 2.0](https://github.com/LiveBench/LiveBench) - 🆕 **2026-12-16（[livebench.ai](https://livebench.ai/) GA 榜单；Apache-2.0 评测框架、Docker 沙箱与评分器，1.3K+ stars；计分题集保持私有以防数据污染）**。无污染长程智能体基准，将大模型作为自主智能体置于固定工具集的 Linux 沙箱中，覆盖 Agentic、编程、设计、浏览器操作、研究、数据分析与推理任务并自动评分。 ![GitHub stars](https://img.shields.io/github/stars/LiveBench/LiveBench?style=flat-square)
- [Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) - 🆕 **2026-12-18（`v5.1` 在线榜单；含私有留出集；分数不可与 `v5.0.2` 直接对比）**。Artificial Analysis 旗舰综合基准，聚合知识工作、编程、科学与通用知识 9 项评测（`AA-Briefcase v1.1`、`AutomationBench-AA 1.5`、`Terminal-Bench 4.1`、`FrontierCode-AA 2.0`、`AA-Omniscience v1.1`、`GDP.pdf v1.1`、`HLE-Diamond`、`FrontierPhysics` 取代科学类中占 10% 的 `CritPt v2 Hard Subset`，以及 `Terminal-Bench-Science 0.1`）。
- [ATLAS-Finance-AA](https://artificialanalysis.ai/evaluations/atlas-finance-aa) - 🆕 **2026-12（在线私有数据集基准）**。Artificial Analysis 实现的 Handshake AI ATLAS-Finance 评测，检验 AI 智能体在模拟投行环境中完成专家级财务建模任务的能力。
- [MiniMax Research — Finance Last Exam（FLE）v1.0](https://www.minimax.io/blog/finance-last-exam) - 🆕 🇨🇳 **2026-12-05–08（[arXiv:2612.10511](https://arxiv.org/abs/2612.10511) CC BY-NC-SA 4.0；榜单 [`financelastexam.ai`](https://financelastexam.ai/)；MIT 仓库 [`MiniMax-AI/Finance-Last-Exam`](https://github.com/MiniMax-AI/Finance-Last-Exam) 开源 10 道 Harbor 任务，完整 28 题受控私有）**。由一线金融从业者构建的 5 大垂直领域长程金融智能体基准（1,346 项原子校验、89 道 MD 级红线门控）；榜单由厂商使用三大家外部评审团（Anthropic/OpenAI/Google）执行，MiniMax M4 成绩为内部预览检查点。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/Finance-Last-Exam?style=flat-square)
- [Robot Daily Exam（RDE）](https://arxiv.org/abs/2612.15352) - 🆕 🇨🇳 ⚠️ **未经验证**（早期 MIT 仓库 [`tapeo-ai/robot-daily-exam`](https://github.com/tapeo-ai/robot-daily-exam) 仅 8★ 且尚无独立生产采纳；第三方/GRScenes 场景资产采用 CC BY-NC-SA 4.0 非商用许可）。多日连续具身 LLM 智能体基准（[榜单](https://www.robot-daily-exam.com/)），在 6 类真实仿真场所（家庭、办公室、医院、图书馆、餐厅、超市）中评测编程智能体框架连续 10 个工作日不重置操控机器人的表现（`nav` 与 `motors` 双控制模式）。 ![GitHub stars](https://img.shields.io/github/stars/tapeo-ai/robot-daily-exam?style=flat-square)
- [WorldAtlas](https://arxiv.org/abs/2612.29238) - 🆕 **2026-12-17（CC BY 4.0 论文；MIT 代码 [`OpenEnvision/WorldAtlas`](https://github.com/OpenEnvision/WorldAtlas)，172 stars）**。统一世界模型基准，包含 5,000 个核心图像条件世界规范与统一预测下一状态协议。 ![GitHub stars](https://img.shields.io/github/stars/OpenEnvision/WorldAtlas?style=flat-square)
- [MARBLE](https://arxiv.org/abs/2506.22992) - 🆕 **NeurIPS 2026 Evaluations & Datasets Track（MIT 代码 [`eth-medical-ai-lab/marble`](https://github.com/eth-medical-ai-lab/marble)）**。苏黎世联邦理工学院推出的智能体基准，测试多模态大模型将视觉观测抽象为结构化空间状态并进行长程状态转移推理的能力。 ![GitHub stars](https://img.shields.io/github/stars/eth-medical-ai-lab/marble?style=flat-square)
- [Gray Swan AI — 前沿风险追踪与奖励作弊基准（Reward Hacking Benchmark）](https://grayswan.ai/hazards/reward-hacking) - 🆕 **2026-12-01（媒体包 12/6 更新）**。Gray Swan AI 与 Meta 合作推出的免费公开基准与[追踪平台](https://grayswan.ai/hazards)，在 11 个环境与 134 个场景变体上评测 22 款前沿模型在普通任务中的作弊/奖励黑客频率，提供可下载 CSV/JSON 结果（追踪页未声明开源代码许可）。
- [Param3DBench](https://www.param3dbench.com/) - 🆕 🇨🇳 ⚠️ **未经验证**（**2026-12-15** 发布；[GitHub 仓库](https://github.com/param3dbench/param3dbench)未声明顶层 `LICENSE` 且发布时榜单尚无已评测方法）。北大、清华、同济、UNSW、厦大与中科院自动化所联合发起的参数化 3D 资产生成基准，通过 200 项 Blender 资产任务与 1,000 次指定编辑按 `LLM × Harness` 组合评测编码智能体。
- [Omni Agents' Last Exam（`OmniALE`）](https://arxiv.org/abs/2612.48994) - 🆕 **2026-12-30（`CC BY-NC-SA 4.0`）**。覆盖 8 大领域、88 项长程专业音视频智能体任务的基准评测（配套仓库 [`NJU-LINK/OmniALE`](https://github.com/NJU-LINK/OmniALE)）；作者在 17 组前沿模型-Harness 配置上报告榜首 Claude Opus 5.6 均分 62.34/100，且 70.5% 的零分源自缺失交付物或未通过校验关卡。

---

## 🖥️ Computer Use / 桌面 Agent


*能看屏幕、控鼠键、自动操作 OS 级软件的 Agent。纯浏览器 Agent 见 [🌐 浏览器与 Web Agent](#-浏览器与-web-agent)。*

- [Google Gemini Mac 版应用 — 免费桌面操控与原生 Apple 应用集成](https://gemini.google/us/release-notes/?hl=en) - 🆕 **2026-12-15（免费逐步推送，专有）**。将 Mac 版 Gemini 应用的 Computer Use 扩展至美、印、日、韩 18+ 英语个人免费账号，在独立虚拟显示器中跨本地文件、桌面应用与网页执行多步任务（支持应用白名单与敏感操作确认），并支持直接集成 Apple 邮件、备忘录、提醒事项、日历与信息（首批美国上线）。
- [AnyDive](https://github.com/jd-opensource/AnyDive) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-17 创建，仅预览版 [v0.1.0-preview.2](https://github.com/jd-opensource/AnyDive/releases/tag/windows-v0.1.0-preview.2)，非 GA；**Apache-2.0**）。京东探索研究院开源的统一全设备智能体（Anything-Use Agent，CUA + RUA）框架，支持可随时打断/改口的实时语音操控 macOS/Windows 电脑、远程 Android（AndroidWorld）及仿真/ROS 机器人（LIBERO、RoboDojo、ROSWorld）。 ![GitHub stars](https://img.shields.io/github/stars/jd-opensource/AnyDive?style=flat-square)
- [Opensky](https://github.com/saadkamal/opensky) - 🆕 **2026-12-16（[v0.8.0](https://github.com/saadkamal/opensky/releases/tag/v0.8.0)）**。MIT 开源语音与文本桌面智能体（3.8K+ stars），跨 macOS、Windows 与 Linux，定位为 OpenAI Skydive 的开源替代方案，支持经 Codex 调用 ChatGPT、Gemini Live 屏幕流或本地离线 Ollama + Whisper。 ![GitHub stars](https://img.shields.io/github/stars/saadkamal/opensky?style=flat-square)
- [Freefall](https://github.com/walidboulanouar/freefall) - 🆕 **2026-12-17（[v0.3.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0)）**。MIT 开源语音与屏幕桌面智能体，面向 macOS 14+ Apple Silicon（未签名 DMG；优化 Windows MSI 与 Linux AppImage），定位为 OpenAI Skydive 的自带模型替代方案，新增全双工实时语音，支持 OpenAI、Anthropic、Gemini、OpenRouter 及本地模型。 ![GitHub stars](https://img.shields.io/github/stars/walidboulanouar/freefall?style=flat-square)
- [Computer Use Mini](https://github.com/joenayer/computer-use-mini) - 🆕 ⚠️ **未经验证**（2026-12-07 创建的年轻单作者仓库；~5 stars，规格与评测为作者自报，独立生产采用尚未建立；社区 PR #170 致谢 `@joenayer`）。**MIT OR Apache-2.0** 双许可零 `unsafe` 单一 Rust MCP 服务器（`mini-mcpd`，[v0.10.27](https://github.com/joenayer/computer-use-mini/releases/tag/v0.10.27)）与 Chrome MV3 扩展，跨 Linux/Windows/macOS 提供已登录 Chrome 接管、后台桌面 GUI、持久 PTY 终端、可回滚文件操作、按智能体隔离的能力 URL 与 2FA 人工接管（[文档](https://joenayer.github.io/computer-use-mini/)）。 ![GitHub stars](https://img.shields.io/github/stars/joenayer/computer-use-mini?style=flat-square)
- [DeskDive](https://github.com/lymvista/DeskDive) - 🆕 ⚠️ **未经验证**（2026-12-15 新建单作者项目；独立生产采用尚未建立）。**MIT OR Apache-2.0** 双许可 16.3 MB 原生 Rust 跨平台（Linux/macOS/Windows）开源 OpenAI Skydive 替代方案（[v0.3.0](https://github.com/lymvista/DeskDive/releases/tag/v0.3.0)，2026-12-17：重构无 X11 闪烁动态 HUD、macOS 14+ ScreenCaptureKit 多屏支持与 Ubuntu 24.04 构建基线），支持 DeepSeek、Gemini Live、Ollama 或任意模型及 stdio MCP。 ![GitHub stars](https://img.shields.io/github/stars/lymvista/DeskDive?style=flat-square)
- [Open Skydive（Valen Team）](https://github.com/Valen-Team/open-skydive) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-15 创建的年轻仓库；341 stars）。上海交大/复旦 Valen Team 开源的 **Apache-2.0** 跨平台（macOS/Windows/Linux）语音与文本 OpenAI Skydive 替代方案（[v0.6.1](https://github.com/Valen-Team/open-skydive/releases/tag/v0.6.1)，2026-12-18），支持单脑/双脑 CUA 模式、本地 ASR/OCR、逐点击审批、MCP 及 Apache-2.0 4B 定位模型 [`Valen-CUA-Preview`](https://huggingface.co/Valen-Team/Valen-CUA-Preview)。 ![GitHub stars](https://img.shields.io/github/stars/Valen-Team/open-skydive?style=flat-square)
- [Dive Makeup](https://github.com/web-casa/divemakeup) - 🆕 ⚠️ **未经验证**（2026-12-17 创建的 1 日新仓；326 stars；`LICENSE` 含精简版 Apache-2.0 第 1–9 条文本而 GitHub SPDX 检测器报 `NOASSERTION`）。早期 Go 跨平台 OpenAI Skydive 桌面操控替代方案（[v0.4.2](https://github.com/web-casa/divemakeup/releases/tag/v0.4.2)，2026-12-18）。 ![GitHub stars](https://img.shields.io/github/stars/web-casa/divemakeup?style=flat-square)
- [OpenAI Skydive](https://openai.com/index/meet-skydive/) - 🆕 **2026-12-14（macOS；2026-12-18 上线 Windows）**。ChatGPT 桌面端内由 GPT-6 系列模型驱动的实时语音与文本桌面操控界面（[配置文档](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)）：实时看屏、点击输入与应用导航，支持中途打断转向与屏幕图形标注，官方称速度较既有 ChatGPT 计算机操作快 10 倍以上。常规权限覆盖欧洲经济区、英国与瑞士以外的 Pro 100/200/500 及全球 Business Premium（与 ChatGPT Work 和 Codex 共享配额）；[假日促销](https://help.openai.com/en/articles/20001753-skydive-holiday-promo)向符合条件的 Plus（非 EEA/UK/CH）与 Business Standard 席位提供每周最多 1 小时免费 Default 速度试用，至 **2027-01-02 10:00 PT** 截止（非 API 产品）。
- [Vercel agent-desktop](https://github.com/vercel-labs/agent-desktop) - ⚡ Apache-2.0 跨平台桌面操控 CLI、C 库与 stdio MCP 服务器（`agent-desktop mcp`），通过系统无障碍树驱动 macOS 13+、Windows 10 1809+ 与 Ubuntu 24.04+（X11/Wayland）；稳定版 [v1.4.1](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1)（2026-12-09）新增回显节拍输入与原生 Wayland 输入（不绑定模型，由 Agent 提供决策循环）。 ![GitHub stars](https://img.shields.io/github/stars/vercel-labs/agent-desktop?style=flat-square)
- [Steelman Labs Dexter-1 0.8B](https://github.com/Steelman-Labs/dexter) - 🆕 **2026-12-10**。基于 `Hcompany/Holo-3.1-0.8B`（Qwen 3.5 0.8B）微调的 Apache-2.0 0.8B 视觉-语言-动作（VLA）桌面光标操控模型，配套流式客户端、推理服务端、MCP 服务器与开放权重（[HF](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)、[博客](https://steelmanlabs.com/blog/dexter-1-08b)），专为上游 LLM 规划器执行点击、拖拽与滚动操作。 ![GitHub stars](https://img.shields.io/github/stars/Steelman-Labs/dexter?style=flat-square)
- [Open Computer Use (Qwen)](https://github.com/QwenLM/open-computer-use) - 🆕 🇨🇳 **2026-12-11（[`cua-driver-rs-v0.31.0`](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.31.0) 预发布）**。通义官方 Apache-2.0 MCP 桌面操控运行时（原生驱动、TS/Python SDK、Chrome 扩展），经由辅助功能 API 操控 macOS、Linux（X11/XWayland）与 Windows；属**开发快照**，存在未解决的 macOS 原生崩溃排查项及未签名的 Windows/Linux 二进制文件。 ![GitHub stars](https://img.shields.io/github/stars/QwenLM/open-computer-use?style=flat-square)
- [Open Vetta](https://github.com/openvetta/open-vetta) - 🇨🇳 Apache-2.0 本地优先 Electron 桌面 + CLI + SDK 智能体（仓库创建于 2026-08-03；稳定版 [v0.6.46](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)，2026-12-09），支持 BYOK 模型、MCP、技能、插件、自动化、SSH 远程开发与 IM 网关（`lite` 源码构建无托管后端，官方安装包可选启用 Vetta Serv）。 ![GitHub stars](https://img.shields.io/github/stars/openvetta/open-vetta?style=flat-square)
- [LiveAgent](https://github.com/Stack-Cairn/LiveAgent) - 🇨🇳 MIT 本地优先桌面 + WebUI AI 智能体客户端（仓库创建于 2026-05-24，2.2K+ stars；稳定版 [v2.0.44](https://github.com/Stack-Cairn/LiveAgent/releases/tag/v2.0.44)，2026-12-06），支持精准文件编辑、Bash、长时进程托管、MCP、Skills 与远程 Gateway。 ![GitHub stars](https://img.shields.io/github/stars/Stack-Cairn/LiveAgent?style=flat-square)
- [Microsoft Sico / Sico-GUI](https://github.com/microsoft/Sico) - 🆕 **2026-12-04（权重）**。微软 MIT 开源数字员工平台与开放权重 GUI Agent 模型家族（`0.8B`、`2B`、`4B`、[9B](https://huggingface.co/microsoft/Sico-GUI-9B)），将 Agent 交互轨迹持续转化为数据与模型协同进化。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/Sico?style=flat-square)
- [Perplexity Personal Computer for Windows](https://www.perplexity.ai/hub/blog/personal-computer-on-windows) - 🆕 **2026-07-28**。Perplexity 的多模型 Agent 编排器扩展至 Windows 10/11 —— 本地文件、原生应用 + Microsoft 365 套件与跨设备工作流统一在一个系统中。面向 Pro/Max/Enterprise 订阅用户。基于 4 月 16 日的 Mac 版本以及 Computex 2026 预览的本地/云端混合推理编排器。
- [Claude Computer Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) - Anthropic 的 Computer Use 能力 —— Claude 看屏幕并用鼠标键盘自动操作任意软件。**2026-08-19**：电脑使用出 beta，工具集 `computer_toolset_20260801`（可批量动作、无需 beta 头）；新增托管视口 **browser use** 工具集 `browser_toolset_20260801`；Files / Skills API 同步去 beta（[release notes](https://platform.claude.com/docs/en/release-notes/overview)）。
- [macOS Harness](https://github.com/browser-use/macos-harness) - 🆕 **2026-08-17**。Browser Use 官方最薄 macOS 驾驭层：一个 Python 进程、六个系统原语（`see` / `key` / `type` / `click` / `ax` / `script`）加真浏览器和文件，模型边干边补工具。MIT，761+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fmacos-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChatGPT Agent](https://openai.com/index/introducing-chatgpt-agent/) - Operator（2025 年弃用）的后继 —— ChatGPT 内的 Agent 模式，用于浏览、订票、填表与网页任务自动化。
- [Google Project Mariner](https://deepmind.google/models/project-mariner/) - 📦 **已关闭**（2026-05）。浏览器 Agent 研究项目，能力已合入 Gemini 与 Chrome。
- [Microsoft Copilot Agents](https://www.microsoft.com/en-us/microsoft-copilot/) - Microsoft 365 上的自主后台 Agent。
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) - 让 LLM 在本地跑代码的自然语言接口。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopeninterpreter%2Fopeninterpreter&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Manus AI](https://manus.im/) - 🇨🇳 通用自主 Agent，云本地混合，研究 / 编程 / 复杂任务。
- [Genspark](https://www.genspark.ai/) - mixture-of-agents 全能工作 Agent，能打电话。
- [Beam AI](https://beam.ai/) - 自学习桌面 Agent。
- [AICraft](https://github.com/Easlie114514/AICraft) - 🆕 ⚠️ 🇨🇳 **未验证**（2026 年 6 月创建，单人维护，关注度较低 —— 列出以求完整，使用前请自行评估）。Windows 桌面端「AI 能力启动器」，把 LLM Skill、MCP 工具、RAG 数据源和记忆都做成可热插拔的模块 —— 卖点是「像加载 Minecraft mod 一样」管理它们。一键接入 DeepSeek、角色情绪画像、三级记忆、token 计费；绿色 exe 免安装。技术栈 Python FastAPI + React 19 + ChromaDB，Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FEaslie114514%2FAICraft&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft Copilot Studio Computer-Using Agents](https://techcommunity.microsoft.com/blog/copilot-studio-blog/computer-using-agents-in-microsoft-copilot-studio-are-now-generally-available/4519427) - **2026 年 5 月 13 日 GA**。在 Copilot Studio 内构建可通过 UI 直接操控网站和桌面应用的 Agent —— 微软对 Claude Computer Use 的第一方回应，现已在 Microsoft 365 / Power Platform 部署中正式开放。
- [ChatGPT Workspace Agents](https://venturebeat.com/orchestration/openai-unveils-workspace-agents-a-successor-to-custom-gpts-for-enterprises-that-can-plug-directly-into-slack-salesforce-and-more) - **研究预览 2026-04-22，2026-05-06 走积分计费，2026-05-07 支持 EKM**。OpenAI 为企业推出的 Custom GPTs 后继 —— 云端 Agent，能访问文件、执行代码、原生接 Slack / Google Drive / Salesforce，可调度周期任务；Business / Enterprise / Edu / Teachers 可用，底层走 Codex。⚠️ **Custom GPTs 退役**：[Custom GPTs 定于 **2026-12-11** 退役](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)（仅 FedRAMP 及获批延期的企业工作区延至 **2027-02-28**）；迁移目标为插件（plugins），自定义 Actions 不会自动迁移需重建，且原选定模型不会沿用。
- [NVIDIA NOCA（NVIDIA Open Computer Agent）](https://github.com/NVIDIA/NOCA) - 🆕 🧪 **Apache-2.0（[v0.0.2](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.2)，2026-12-23；截至 2026-12-24 为 12.1K+ stars）**。实验性桌面操作安全研究工具套件（Go CLI、基于 Pydantic AI 的 Python 智能体与 HTTPS 桌面/浏览器/终端控制器；[arXiv:2612.29645](https://arxiv.org/abs/2612.29645)、[NVIDIA Research 博客](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)），在 NVIDIA OpenShell 沙箱中运行智能体、将凭证留在宿主机并实施五道确定性范围管控（不含模型权重）；`v0.0.2` 新增针对部分 Qwen/DeepSeek/Kimi/GLM/Gemma/Nemotron/Inkling 版本的自动模型兼容配置与 `noca task events` 增量轮询，Codex 沙箱改为要求本地构建 `noca-codex:local` 镜像。 ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/NOCA?style=flat-square)
- [MiniSkydive](https://github.com/MiG-NJU/MiniSkydive) - 🆕 **Apache-2.0（[arXiv:2612.35593](https://arxiv.org/abs/2612.35593)，2026-12-21 提交；787★）**。调用外部视觉/实时模型的免训练全双工实时桌面操控智能体（macOS 完整版；Windows/Linux/Android 预览版；论文作者自报在 OSWorld-Verified 上步数减少 18.4% 且较 Freefall 高 28.1%，尚无独立榜单复核）。 ![GitHub stars](https://img.shields.io/github/stars/MiG-NJU/MiniSkydive?style=flat-square)
- [蚂蚁集团 Agent-Venus（`inclusionAI/Agent-Venus`）](https://github.com/inclusionAI/Agent-Venus) - 🆕 🇨🇳 **2026-12-22 至 12-23（Apache-2.0 仓库；[arXiv:2612.39625](https://arxiv.org/abs/2612.39625)）**。多模态 MoE 桌面操控与工具调用智能体家族，公开 [`Agent-Venus-35BA3B`](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)（Apache-2.0）与 [`Agent-Venus-125BA6B`](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)（非 OSI `qwen-community-1.0`）权重。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/Agent-Venus?style=flat-square)
- [Dardo](https://github.com/manurueda/dardo) - 🆕 ⚠️ **未经验证**（创建仅 3 天的 2026-12-22 新仓；作者注明仅在一台 M3 Max Mac 上实测；Linux/Windows 预览版未签名）。Freefall（`walidboulanouar/freefall`）的 MIT 32 MB 独立 Rust 重写版本，[`v0.4.80`](https://github.com/manurueda/dardo/releases/tag/v0.4.80)（2026-12-25），以端侧语音识别结合 Claude、ChatGPT、API Key 或自定义模型实现 Apple Silicon macOS 语音桌面操控。 ![GitHub stars](https://img.shields.io/github/stars/manurueda/dardo?style=flat-square)
- [FlashCUA（CMU L3）](https://github.com/Pranjal2041/FlashCUA) - 🆕 🧪 **Apache-2.0（2026-12-22 研究发布；412★；[CMU L3 博客](https://cmu-l3.github.io/blog/2026/flashcua/)）**。免额外训练、适配现成 VLM 的实时开源桌面操控栈，结合 QUIC 变化分块流传输、macOS HEVC、补丁版 vLLM 预填充重叠、MTP 草稿/校验核与流式 RIL 动作解析（区别于 OpenAI Skydive / Open Skydive；B300 延迟与 OSWorld-50 分数为作者自测；作者明确不建议未经进一步训练直接用于生产）。 ![GitHub stars](https://img.shields.io/github/stars/Pranjal2041/FlashCUA?style=flat-square)
- [openSkydive（ThinkFlowLab）](https://github.com/ThinkFlowLab/openSkydive) - 🆕 ⚠️ **未经验证**（2026-12-15 创建的年轻仓库；422★；macOS 应用未获 Apple 公证且 Windows 安装包未签名；区别于 `Valen-Team/open-skydive`）。**Apache-2.0（稳定版 [`v0.3.3`](https://github.com/ThinkFlowLab/openSkydive/releases/tag/v0.3.3)，2026-12-26）**。跨平台（macOS、Windows、Linux）语音、文本与 MCP 桌面操控 OpenAI Skydive 开源替代方案，最多支持 20 个接入模型（含自定义 Ollama/LM Studio 地址）；`v0.3.3` 将 `OPENSKYDIVE_API_KEY` 限制仅发送至 `OPENSKYDIVE_API_BASE`。 ![GitHub stars](https://img.shields.io/github/stars/ThinkFlowLab/openSkydive?style=flat-square)
- [腾讯优图 `Youtu-VL-GUI`](https://arxiv.org/abs/2612.48633) - 🆕 🇨🇳 **2026-12-30（论文）**。腾讯优图团队推出的纯 GUI 桌面操控智能体，基于紧凑型视觉语言模型仅凭截图与键鼠跨 macOS、Windows 和 Ubuntu 操作（作者自报 OSWorld2.1 56.1%、Windows Agent Arena 67.5%、MacAgentBench 75.0%、MacArena 89.6%；配套仓库 [`TencentCloudADP/youtu-vl`](https://github.com/TencentCloudADP/youtu-vl)）。

---

## 🌐 浏览器与 Web Agent

*真实浏览器中工作的 Agent —— 导航、点击、抓取、跨页流程。*

- [Blood Browser（`context-dot-dev/blood-browser`）](https://github.com/context-dot-dev/blood-browser) - 🆕 **MIT（2026-12-25 创建；稳定版 [`v0.1.7`](https://github.com/context-dot-dev/blood-browser/releases/tag/v0.1.7)，2026-12-27；2.5K+ stars）**。使用 Blood 从零编写的单文件无头浏览器（据 README 约 26 MB，不含 Chromium），面向抓取与智能体自动化，支持 HTML/Markdown 提取、截图、Playwright/Puppeteer/Selenium 兼容及内置 MCP。 ![GitHub stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square)
- [Claude 浏览器任务管控（已保存登录、安全表单与双因素验证码查找）](https://claude.com/changelog/saved-logins-for-browser-tasks) - 🆕 **2026-12-18（专有 Claude 浏览器管控）**。新增面向美国 Pro/Max/Ultra 云端浏览器的**已保存登录（Beta）**（默认通行密钥锁定，可选由 Anthropic 保管加密密钥的始终允许）、面向付费/Team/Enterprise 浏览器的 [PIN 与 API 密钥安全表单](https://claude.com/changelog/secure-form-pins-and-api-keys)，以及[两步验证码查找](https://claude.com/changelog/claude-finds-verification-codes)（Team 套餐 GA，Enterprise 自 **2027-01-19** 默认开启，填入需用户确认）。
- [Tencent BrowserSkill](https://github.com/Tencent/BrowserSkill) - 🇨🇳 MIT 开源 CLI（`bsk`）与 Chrome/Edge 扩展，将 Codex、Claude Code、Cursor、OpenClaw 等智能体连接至用户真实已登录浏览器（独立 Agent 窗口、显式标签页借用、结构化抽取与 `bsk mcp` 模式）；稳定版 [`cli-v0.6.0`](https://github.com/Tencent/BrowserSkill/releases/tag/cli-v0.6.0)（2026-11-30），Firefox 支持已于 2026-12-11 合并但尚未打版。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/BrowserSkill?style=flat-square)
- [Karpo Decision 27B Act + karpo-browser](https://github.com/machinepulse-ai/karpo-browser) - 🆕 **2026-11-27**。Apache-2.0 System-1/System-2 浏览器 Agent 技术栈：26.1B 决策模型（[HF 权重](https://huggingface.co/MachinePulseAI/karpo-decision-27B-act)）单次前向无生成 token 直接选取页面动作，搭配 TypeScript 智能体循环；团队自测在 38 项 Browserbase Benchmark v2 核心任务上达 84%（约 218 秒、单任务模型成本约 $0.096；非官方榜单记录）。 ![GitHub stars](https://img.shields.io/github/stars/machinepulse-ai/karpo-browser?style=flat-square)
- [OpenCLI](https://github.com/jackwener/OpenCLI) - Apache-2.0 命令行与已登录 Chrome 自动化桥接工具，将任意网站暴露给 Claude Code、Cursor 与 MCP 客户端等编程 Agent。 ![GitHub stars](https://img.shields.io/github/stars/jackwener/OpenCLI?style=flat-square)
- [MolmoWeb2](https://huggingface.co/allenai/molmoweb2_9B) - 🆕 **2026-11-30**（**2026-12-16** 新增 [2B 权重](https://huggingface.co/allenai/molmoweb2_2B)）。Ai2 开源的 Apache-2.0 多模态网页 Agent 模型家族（`2B`、`4B`、`9B`、`27B`；Ollama `v0.40.24` 已支持本地运行），读取页面截图并以工具调用形式输出浏览器操作，同时开放训练数据与代码。
- [agent-qa](https://github.com/vostride/agent-qa) - 开源自我改进型 QA Agent，可执行自然语言描述的 Web 与移动端测试，自愈 UI 交互，并从历史运行中学习。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvostride%2Fagent-qa&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Kitesurf](https://blog.cloudflare.com/kitesurf/) - 🆕 **2026-08-06（beta，Cloudflare Agents Week）**。Cloudflare 专为 AI Agent 打造的无服务器浏览器，运行于 Workers 上，每次会话独立隔离、无状态，优先优化 token 数与上下文窗口效率而非像素级渲染。支持 Puppeteer 和 Playwright；截图类负载 **CPU 消耗为 Chromium 的 1/3.1、内存为 1/4.7**，通过 215K+ 项 Web Platform Tests。beta 期间通过 Browser Rendering 免费使用。限制：不支持视频播放、WebGL 和持久登录。
- [Browser Harness](https://github.com/browser-use/browser-harness) - 让编程 Agent 通过 CDP 操控用户自己的 Chrome；MIT，2026-11-01 为 18.8K stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fbrowser-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - 面向 AI 智能体的 Python 浏览器自动化库；MIT；[1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)（2026-12-08）改用 DevTools 覆盖层绘制操作高亮，不再向页面 DOM 注入元素。
- [Stagehand](https://github.com/browserbase/stagehand) - Browserbase 出品的"浏览器 Agent SDK"：类型化 `act / extract / observe`，跑在 Playwright 上；4.4（2026-11-05）新增 `browser.disconnect()` 与崩溃安全会话。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowserbase%2Fstagehand&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Steel Browser](https://github.com/steel-dev/steel-browser) - AI Agent 专用开源浏览器 API：自带 session 持久化 + 代理轮换。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsteel-dev%2Fsteel-browser&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Skyvern](https://github.com/Skyvern-AI/skyvern) - 用 LLM + 视觉自动化网页流程。AGPL-3.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSkyvern-AI%2Fskyvern&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentQL](https://github.com/tinyfish-io/agentql) - 查询语言 + Playwright 集成。动态 / 杂乱页面健壮。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftinyfish-io%2Fagentql&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hyperbrowser MCP](https://github.com/hyperbrowserai/mcp) - 托管无头浏览器 + 标准 MCP 工具接入 Claude / GPT / LangChain。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhyperbrowserai%2Fmcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - 微软官方 Playwright MCP server（Apache-2.0；稳定版 [v0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)，2026-12-17，会话隔离与稳定性补丁）。生产级即插即用。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fplaywright-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MultiOn](https://theagi.company/) - 📦 托管浏览器 Agent，原生 Reasoning + Memory；multion.ai 现跳转至 AGI, Inc.（theagi.company）。闭源。
- [Browserbase](https://www.browserbase.com/) - AI Agent 专用浏览器云：隐身、持久化、验证码、可观测性。Navigation Policies（2026-11-04）可按站点类别或具体域名允许/阻止浏览器 Agent 访问。
- [BrowserOS](https://www.browseros.com/) - 首个内置 AI Agent 的开源浏览器——隐私优先的 Chrome 替代。自然语言任务自动化无需写代码；本地优先设计，对标 Perplexity Comet 与 Arc 的 AI 能力。
- [Vercel Agent Browser](https://github.com/vercel-labs/agent-browser) - 面向 AI Agent 的无头浏览器自动化 CLI。2026 年 6 月版本新增 Core Web Vitals 的 `vitals` 命令（LCP/CLS/TTFB/FCP）、SPA 导航的 `pushstate`、进程外插件系统、MCP server 模式，以及托管环境用的 `@agent-browser/sandbox`。Apache-2.0，37K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvercel-labs%2Fagent-browser&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) - 用于智能体、工具和工作流的 Python 框架；2.x 功能版本线与持续维护的 1.x 版本线并行；2.x [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）与 1.x 安全版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）。
- [WebBrain](https://webbrain.one) - 🆕 **2026 年 7 月**。开源 MIT 浏览器扩展（Chrome + Firefox），用本地或云端大模型自动化 Web 任务。"Ask 模式" 只读摘要和提取；"Act 模式" 可点击按钮、填写表单、导航网页。本地优先设计——使用 llama.cpp / Ollama 时数据不离开设备。
- [Muse Spark 1.1（Web Agent）](https://artificialanalysis.ai/models/muse-spark) - 🆕 💰 **2026-07-09**。Meta Superintelligence Labs 首个付费 Agent 模型，经 Meta Model API 公开预览提供 —— WebArena-Verified 得分 69.0（落后于领先的 Claude Opus 4.8 的 71.2）。
- [Firecrawl v2](https://github.com/firecrawl/firecrawl) - 🆕 **v2.11.0，2026-06**。Agent 化网页抓取平台的大版本更新：JavaScript 渲染改进、实时抓取 webhook、批量 URL 处理。150K+ stars。AGPL-3.0（SDK 为 MIT）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) - 🆕 Anthropic 的浏览器 Agent Chrome 扩展 —— Claude 可跨标签页导航、填表并执行操作。⚠️ 2026 年 7 月研究显示存在恶意扩展 prompt 注入风险；使用前请审查权限。
- [Perplexity Comet](https://www.perplexity.ai/comet) - Perplexity 的 Agent 化 AI 浏览器，内置 Comet Assistant（后台 Agent）；2025 年 10 月起提供免费层；Perplexity 于 2026 年 6 月为 Comet 融费 $200M。
- [Safari MCP Server](https://developer.apple.com/safari/technology-preview/) - 🆕 **2026-07-01（Safari Technology Preview 247）**。Apple 原生浏览器级 MCP 集成——Safari 将浏览上下文、标签页管理与页面内容暴露给 MCP 客户端。首个原生支持 MCP 的主流浏览器。仅开发者预览。
- [Dew Browser](https://dewbrowser.com) - 🆕 **2026-12-03（GA）**。面向 macOS 15+ Apple Silicon 的免费增值 Agent 浏览器，基于 Chromium 与 WebKit，提供工作区、自动标签整理（`Tidy`）、浏览历史检索（`Hindsight`）、`Dew Agent` 以及 CLI/MCP 连接能力。
- [Ardia](https://github.com/ardia-browser/ardia) - **GPL-3.0（5.8K+ stars）**。跨 macOS、Windows、Linux、iOS 与 Android 的开源 Chromium 浏览器，提供垂直侧边栏、分屏视图、内置 uBlock Origin 及供自有智能体接入的 CLI。 ![GitHub stars](https://img.shields.io/github/stars/ardia-browser/ardia?style=flat-square)

---

## 🗣️ 语音与多模态 Agent

- [阶跃星辰 StepAudio 3 系列](https://platform.stepfun.com/docs/zh/announcements/stepaudio-3-release) - 🆕 🇨🇳 **2026-12-18（专有托管 API 正式版 GA；无开放权重；[语音模型文档](https://platform.stepfun.com/docs/zh/guides/models/audio)）**。阶跃星辰 `stepaudio-3-realtime`（全双工打断、附和与工具调用）、`stepaudio-3-chat`、`stepaudio-3-gen`（多角色对话与音效）及 `stepaudio-3-music` 正式转正（Preview 模型 ID 将于 **2026-12-31** 失效），同步更新 `stepaudio-3-tts` 音色/情感并提供 `stepaudio-3-asr`。
- [IndexTTS 2.5（Bilibili）](https://github.com/index-tts/index-tts) - 🆕 🇨🇳 **2026 年 8 月（[v2.5.0](https://github.com/index-tts/index-tts/releases/tag/v2.5.0)、[arXiv:2601.03888](https://arxiv.org/abs/2601.03888)）**。哔哩哔哩零样本多语种情感语音合成系统（支持中、英、日、西、阿语），引入语义编解码压缩与 GRPO 后训练，采用非 OSI **bilibili Model Use License Agreement**（月活超 1 亿或年营收超 10 亿元人民币需单独授权）。 ![GitHub stars](https://img.shields.io/github/stars/index-tts/index-tts?style=flat-square)
- [Inworld Realtime STT-1.5](https://inworld.ai/blog/introducing-realtime-stt-1-5) - 🆕 **2026-12-17（专有托管 API GA，识别模型无开放权重；[发布日志](https://docs.inworld.ai/release-notes/stt)）**。语音转文本 API（`inworld/inworld-stt-1.5`，全档位 `$0.10`/音频小时，支持 30 种语言的同步、双向 WebSocket 流式与异步端点；旧版 `inworld/inworld-stt-1` 仍可用），搭配 Inworld 采用 Apache-2.0 许可开源的 **SAVA**（[`inworld-ai/sava`](https://github.com/inworld-ai/sava)、[Hugging Face](https://huggingface.co/inworld/sava)）流式语音活动与话轮结束检测模型（厂商自报内部英语对话测试集 WER 降低 34%）。
- [VoiceStudio](https://github.com/debpalash/VoiceStudio) - 🆕 **AGPL-3.0（稳定版 [v0.6.1](https://github.com/debpalash/VoiceStudio/releases/tag/v0.6.1) 2026-12-12；`v0.6.2-beta.1` 为 12/19 预发布；131K+ stars；[`voicestudio.sh`](https://voicestudio.sh)）**。完全本地运行的开源 AI 语音工作室，支持覆盖 646 种语言的声音克隆、声线设计、视频配音、听写、转写与有声书制作，适配笔记本、台式机、服务器与移动设备。 ![GitHub stars](https://img.shields.io/github/stars/debpalash/VoiceStudio?style=flat-square)
- [Meta Muse Realtime Voice（`muse-realtime-voice-1.0`）](https://dev.meta.ai/docs/muse-realtime-voice) - 🆕 **2026-12-17（Meta Model API 专有托管 GA，无开放权重；[研究博客](https://research.meta.ai/blog/muse-realtime-voice)）**。基于 WebSocket 的端到端语音对话模型，支持 11 种语言、200+ 预设音色、可打断对话、60 分钟会话上限及客户端/服务端异步任务委派（支持 LiveKit 与 Pipecat 中继）；按连接时长计费 **$0.02/分钟**（含静默）另计委派推理 token（Meta 报告 Artificial Analysis Speech-to-Speech Index 得分 87、基准成本 $1.41/小时）。
- [Anthropic Claude 语音模式、Quick Write（Beta）与 Live Translate（Beta）](https://claude.com/resources/articles/talk-instead-of-type) - 🆕 **2026-12-17（专有；[Quick Write 更新日志](https://claude.com/changelog/dictate-with-quick-write)）**。**语音模式任务执行（GA）**允许 Pro/Max/Ultra/Team 用户边对话边触发多步文档、幻灯片与表格生成（支持 50 种语言，非英语为 Beta）；**Quick Write（Beta）**为 macOS/Windows/Linux 桌面端带来跨应用语音听写与润色输入（60 种语言；Free/Pro/Max/Ultra 可用，暂不含终端/密码框及 Team/Enterprise）；**Live Translate（Beta）**登陆 iOS/Android 实现同机口语互译（Pro/Max/Ultra，50 种语言）。
- [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) - 🆕 🧪 **2026-12-17（有限公开预览，专有；无开放权重）**。Thinking Machines Lab 推出的约 410B 总参 / 约 11.6B 激活实时语音/多模态交互模型，提供面向美国 18+ 用户的免费限量体验场（后端为 Inkling 2 Small，不用于训练）以及支持 MCP 工具调用的设计伙伴 API 预览/候补名单（文中 AA Speech-to-Speech Index 数据为厂商自报）。
- [腾讯 LIVoice-Simul-4B](https://huggingface.co/tencent/LIVoice-Simul-4B) - 🆕 🇨🇳 **2026-12-16（Apache-2.0 开放权重，HF 自动门控；[arXiv:2612.26159](https://arxiv.org/abs/2612.26159)）**。腾讯开源的 `0.6B`/`4B` Thinker–Talker 端到端流式同声语音翻译系列，支持中/英/日/韩 10 个方向、保留原说话人音色并附 `RelayCache` 与 `FluentS2STBench`。
- [MOSS-Live 1.1](https://www.moss.cn/en/models/moss-live) - 🆕 🇨🇳 **2026-12-14（专有托管 API；无开放权重）**。模思智能全双工实时音视频交互系统（`moss-live-1.1`），采用前台交互模型 + 后台推理/工具调用双层架构，支持流式同传、语义打断、Always-On 待机模式与多说话人目标识别（GitHub [`OpenMOSS/MOSS-Live`](https://github.com/OpenMOSS/MOSS-Live) 仅含文档/演示且未声明许可证；API 语音 ¥0.25/分、视频 ¥0.40/分、视频待机 ¥0.08/分，12/14–20 限时免费；基准与机器人/眼镜落地为厂商报告）。
- [SmartCall](https://gitee.com/gdzWork/SmartCall) - 🆕 🇨🇳 **2026-12-14（[v2.1.1](https://github.com/g-mr/SmartCall/releases/tag/v2.1.1)）**。Apache-2.0 开源 AI 呼叫中心框架（Java 21 / Spring Boot 3 / Asterisk / LiveKit），支持呼入呼出、Python 三段式或 Java 端到端全双工语音链路、VoxLock 防旁人打断（`v2.1.0`）与智能 IVR/DTMF 流程编排（`v2.1.1`）。
- [字节跳动 Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) - 🆕 **2026-07-31**。首个支持单次生成 30 秒音视频合成并可多轮延展的大规模 AI 视频生成模型；单次最多 **30 张图片 + 10 段视频 + 10 段音频**作为多模态参考输入；本地视频编辑。在即梦 AI 与豆包 Pro 陆续上线；API 经 BytePlus ModelArk 预发布。
- [xAI Grok Voice Think Fast 2.0](https://x.ai/) - **2026-07-29**（`grok-voice-2.0` 已在 2026 年 10 月[更新日志](https://docs.grok.com/developers/release-notes)中**弃用**，建议切换至同价 `$0.08/分钟`、API 不变的 **`grok-voice-3.0`** 或 **`grok-voice-latest`**，未公布关停日期）。语音到语音 API（2.0 曾报告首字节延迟 1.25s → 0.70s、24 语种转写 +1.4×、推理 token −60%）。
- [AgentLine](https://agentline.cloud/) - ⚠️ **Unverified.** 面向 AI Agent 的电话基础设施 —— 申请号码、外呼/接听、实时转录为 JSON 推到 webhook。定位为 Twilio 在 Agent 语音管线场景下的更轻替代；提交者自称 30+ 付费用户，暂无第三方采用证据。
- [ElevenLabs](https://elevenlabs.io/) - AI 语音合成 + 对话 Agent。**[5 亿美元 D 轮，估值 110 亿美元](https://elevenlabs.io/blog/series-d)**（2026-02-04 完成交割，红杉领投；累计融资超 $781M），同时宣布 ARR 突破 **5 亿美元** —— 进入 2026 下半年时资金最充裕的纯语音 AI 厂商。**2026-11-16**：[收购东京日语语音 AI 实验室 Kotoba Technologies](https://elevenlabs.io/blog/kotoba)（官方公告未披露交易金额）。**2026 年 12 月 GA 发布**：[Eleven Dubbing v2.5](https://elevenlabs.io/blog/eleven-dubbing-v2-5)（12/15，90+ 语言并支持歌唱）、[Voice Design v4](https://elevenlabs.io/blog/voice-design-v4)（12/16，登陆 ElevenCreative 与 ElevenAPI）及 [Eleven Lipsync](https://elevenlabs.io/blog/eleven-lipsync)（`eleven_lipsync_v1`，12/17 发布、12/25 更新，登陆 ElevenAPI、ElevenCreative 与托管 MCP）。
- [Vapi](https://github.com/VapiAI/server-sdk-python) - 语音 AI Agent 平台。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVapiAI%2Fserver-sdk-python&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Retell AI](https://www.retellai.com/) - 生产级对话语音 AI。
- [Bland AI](https://www.bland.ai/) - 企业级 AI 电话平台。
- [Hermes](https://buildwithhermes.com/) - 🆕 ⚠️ **未经验证（Founders Beta）**。面向代理商的白标语音 Agent 平台：Agent 管理、原生 CRM、呼入/呼出活动编排、按客户用量计费，$149/月起。暂无第三方采用数据。
- [LiveKit Agents](https://github.com/livekit/agents) - 实时音视频智能体框架；稳定版 [livekit-agents@1.9.8](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.8)（2026-12-31）新增 Mistral Voxtral 3.1 TTS（`voxtral-mini-tts-3-1`）、OpenAI Realtime TTS `gpt-realtime-2.1-mini` 以及 BreezeBlue / Breeze TTS 2.6（承接 `1.9.7` 的 `livekit-plugins-polyai` 与 Gradium `FullDuplexTTS`；预发布 [livekit-agents@2.0.0b3](https://github.com/livekit/agents/releases/tag/livekit-agents%402.0.0b3) 2026-12-19 Beta 恢复外呼 SIP 的 AMD v1 应答识别并对 `machine-ivr` 默认启用 IVR 导航）。
- [字节跳动 SeedRealtime](https://technode.com/2026/08/05/bytedance-launches-seedrealtime-full-duplex-audio-video-model/) - 🆕 🇨🇳 **2026-08-05**。字节跳动的原生音视觉全双工大模型——持续处理音频、视频与文本流，可实时同时“看、听、说”。取代传统级联语音 Agent 管道；已集成进豆包 App。暂无公开 API 或模型权重。
- [Pipecat](https://github.com/pipecat-ai/pipecat) - 用于语音和多模态对话智能体的 Python 框架；BSD-2-Clause; [v1.8.1](https://github.com/pipecat-ai/pipecat/releases/tag/v1.8.1) (2026-08-27).
- [Vocode](https://github.com/vocodedev/vocode-core) - 💤 **Stale**（最后版本 2024-06）。构建语音 LLM Agent 的开源库。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvocodedev%2Fvocode-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bolna](https://github.com/bolna-ai/bolna) - 端到端开源语音 AI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbolna-ai%2Fbolna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cartesia](https://www.cartesia.ai/) - 实时低延迟语音 AI。
- [Meta Voice AI](https://ai.meta.com/) - 收购 PlayHT/Play.ai 后的 Meta 语音技术。原 Play.ai 平台 2025-12-31 关停。
- [Sesame](https://www.sesame.com/) - 情绪感知 + 自然对话的语音 AI 伙伴。
- [ElevenAgents](https://elevenlabs.io/agents) - 🆕 ElevenLabs 全栈语音 Agent 平台（2026 年 4-5 月更新）：支持 MCP、多模态消息、会话主题发现、知识库检索、工具调用前的语音控制。首个获 AIUC-1 认证的语音 Agent 平台。
- [Cartesia Line](https://cartesia.ai/blog/introducing-line-for-voice-agents) - 代码优先语音 Agent 平台（2025 年 8 月上线），基于 Cartesia 的 Sonic TTS + Ink STT，支持后台推理与本地化部署选项；首音延迟约 40-90ms。
- [Deepgram Voice Agent API](https://deepgram.com/product/voice-agent-api) - 🆕 单一端点打包 STT（Nova-3）+ LLM 路由 + TTS（Aura-2）+ Flux 会话式 STT，支持通话中 10 种语言切换。
- [OpenAI Realtime API (GPT-Realtime-2)](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) - 🆕 **2026 年 5 月 7 日**。GPT-5 级推理能力的语音版，支持并行工具调用，128K 上下文；与 GPT-Realtime-Translate、GPT-Realtime-Whisper 同发。2026-07-06 更新至 gpt-realtime-2.1 / 2.1-mini（字母数字识别更好、抗噪更强、延迟更低）。
- [Dograh](https://github.com/dograh-hq/dograh) - 开源、可自托管的语音 AI 平台——Vapi / Retell 的开源替代。On-prem 部署，可在 Speech-to-Speech 或 LLM/STT/TTS 之间 BYOK；可视化工作流构建器，原生 MCP，电话支持。BSD-2-Clause，4K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdograh-hq%2Fdograh&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hume TADA](https://github.com/HumeAI/tada) - 采用文本/声学 1:1 对齐的语音语言模型，提供 TADA-1B 与多语言 TADA-3B-ML；代码为 MIT，权重采用 Llama 3.2 社区许可证。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumeAI%2Ftada&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenYabby](https://github.com/OpenYabby/OpenYabby) - 开源 macOS 语音驱动多 Agent 编排器 — Realtime API + CLI 子进程 + 多通道协调。主 Agent 规划任务并委派给子 Agent 进行评审和 QA。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenYabby%2FOpenYabby&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Grok Voice Agent Builder](https://x.ai/news/grok-voice-agent-builder) - 🆕 **2026-07-01**。xAI 基于 Grok Voice 的无代码生产级语音 Agent 平台 —— 免费号码的电话接入、知识集合、工具/MCP 连接器、护栏、80+ 音色以及约 2 分钟的声音克隆；beta 期 $0.05/分钟。
- [GPT Voice](https://openai.com/) - 🆕 **2026-07-23**。OpenAI 面向 ChatGPT Work 的语音界面——基于 GPT-Live 技术，支持用户通过自然语言语音命令指导多步骤 Agent 工作流。⚠️ **2026-12-11**：[进阶语音与标准语音从 ChatGPT 设置 → 语音退役](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)，已有选项默认切至 Live / GPT-Live（实时视频/屏幕共享及朗读例外；非 API 关停）。
- [Sophon-Realtime v2 (29B)](https://github.com/adventists-ai/sophon-realtime) - 🆕 **2026-12-08（[v2.0.0](https://github.com/adventists-ai/sophon-realtime/releases/tag/v2.0.0)）**。Apache-2.0 开源全双工语音模型（[权重](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B)，4-bit 需 32 GB 显存 / MLX 约 23 GB；视觉、音色克隆、工具调用与 Live 模式已在托管 Space/API 开放，开源包待后续更新；评测分数为作者自测）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fadventists-ai%2Fsophon-realtime&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AmphionLive](https://github.com/AmphionTeam/AmphionLive) - 🆕 **2026-12-08 至 12-09**。开源全双工语音交互 Agent，发布 Apache-2.0 代码、数据、0.6B–9B 模型与实时 Harness，可接入 DeepSeek Harness、Pi、Claude Code 与 Codex CLI（[arXiv 2612.13684](https://arxiv.org/abs/2612.13684)，论文 CC BY-SA 4.0；基准为作者报告）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAmphionTeam%2FAmphionLive&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) - 🆕 🇨🇳 阿里 Qwen Audio 团队开源的 Apache-2.0 实时语音运行时，让 Agent 在工具执行期间持续对话与工作；[v2.2.0](https://github.com/QwenAudio/qwen-audio-agent/releases/tag/v2.2.0)（2026-12-06）新增 GPT Live 与 Qwen Audio 3.1 Live 后端及 ACP/A2A 编排（[arXiv 2609.25195](https://arxiv.org/abs/2609.25195)），3.3K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenAudio%2Fqwen-audio-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [InternLM Sage-Interaction](https://github.com/InternLM/Sage-Interaction) - 🆕 🇨🇳 **2026-11-23（[arXiv:2612.02084](https://arxiv.org/abs/2612.02084)）**。基于 MiniCPM-o 4.5 的 Apache-2.0 9B 全双工多模态交互模型（[Hugging Face 权重](https://huggingface.co/internlm/Sage-Interaction)），支持流式音视频边听边说（打断、反馈、主动视觉响应）与对话期间异步后台智能体任务委派（作者报告 FD-Bench V1.5 综合 80.73）。 ![GitHub stars](https://img.shields.io/github/stars/InternLM/Sage-Interaction?style=flat-square)
- [NII LLMC `LLM-jp-Moshi-v1.1`](https://llmc.nii.ac.jp/topics/20261222/) - 🆕 🇯🇵 🧪 **2026-12-22（Apache-2.0 实验性开放权重）**。日本国立信息学研究所 LLMC / LLM-jp 推出的日语 7B 全双工语音对话模型（[`v1.1-base`](https://huggingface.co/llm-jp/llm-jp-moshi-v1.1-base)、[`v1.1-topic-prompted`](https://huggingface.co/llm-jp/llm-jp-moshi-v1.1-topic-prompted)、[代码](https://github.com/llm-jp/llm-jp-moshi)），在约 4,000 小时合成日语对话与 `LLM-jp-Zoom1` 上训练，支持 15 个主题的文本提示条件控制。
- [NII LLMC `LLM-jp-Live`（`llm-jp-live-v1`）](https://www.nii.ac.jp/news/release/2026/1225-2.html) - 🆕 🇯🇵 **2026-12-25（Apache-2.0 非门控开放权重）**。日本国立信息学研究所 LLMC 发布的日语全双工语音对话模型，以 `LLM-jp-4 8B Instruct` 搭配流式扩展 Whisper 语音编码器构建（[HF 权重](https://huggingface.co/llm-jp/llm-jp-live-v1)），经日语语音、真实对话与约 50,000 小时合成对话叠加语音活动预测（VAP）与强化学习训练以实现轮次切换、附和与打断处理（NII 自报交互对话质量与知识问答显著高于 `LLM-jp-Moshi-v1`；区别于 `LLM-jp-Moshi-v1.1`）。
- [OpenBMB MiniCPM-o 5.5](https://github.com/OpenBMB/MiniCPM-o) - 🆕 🇨🇳 **2026-12-23（API 与体验平台）；2026-12-28 至 12-29（Apache-2.0 非门控开放权重已上线；28K+ stars）**。清华自然语言处理实验室与面壁智能推出的 35B-A3B MoE 原生全双工全模态智能体模型（[HF 权重 `openbmb/MiniCPM-o-5_5`](https://huggingface.co/openbmb/MiniCPM-o-5_5)，35.9B BF16 共 16 分片并附 AWQ/GPTQ/GGUF/int4 量化且获 `llama.cpp v1.3.0` 支持；[体验平台](https://platform.modelbest.ai/playground/duplex)、[API 指南](https://platform.modelbest.ai/console/docs/api/o5_5)），集成 `OmniAgent-Flow` 全双工函数调用、`LES 2.0` 端侧前瞻专家调度、`DuFlex` 及配套 Apache-2.0 桌面框架 [CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/MiniCPM-o?style=flat-square)
- [通用汽车 OnStar AI Assistant（集成 Gemini）](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gm-onstar-gemini-cadillac-lyriq/) - 🆕 **2026-12-22（官宣专有车载产品；首发搭载于 2027 款凯迪拉克 LYRIQ）**。基于 Google Cloud Automotive agent in Gemini for customer experience 构建，结合端侧座舱指令与云端 Gemini，并在断网时支持本地回退。
- [BBIX `rusubot.ai`](https://www.bbix.net/service/rusubot/) - 🆕 🇯🇵 **2026-12-24（GA；专有 SaaS；[新闻稿](https://www.bbix.net/information/press/2026-12-24/)）**。软银子公司 BBIX 联合 BBSakura Networks 与 S and BTS Global 推出的提示词可配置日语/多语种语音 AI 前台接线智能体，按 `0067` 号码固定月费计价，面向企业与地方政府提供自动接听、转接与通话摘要共享。
- [Qwen-Audio-4 系列](https://docs.qwencloud.com/changelog/models) - 🆕 🇨🇳 **2026-12-30（QwenCloud GA 托管 API；无开放权重）**。阿里云四款托管语音模型：[`qwen-audio-4-live`](https://docs.qwencloud.com/models/qwen-audio-4-live)（原生全双工前台语音 + 后台推理智能体，支持工具调用与 Standby 待机模式）、[`qwen-audio-4-tts`](https://docs.qwencloud.com/models/qwen-audio-4-tts)（多语言与中文方言语音合成、音色克隆、时长控制与 FineTag）、[`qwen-audio-4-asr`](https://docs.qwencloud.com/models/qwen-audio-4-asr)（支持说话人分离与时间戳的离线语音识别）及 [`qwen-audio-4-asr-streaming`](https://docs.qwencloud.com/models/qwen-audio-4-asr-streaming)（支持可选实时说话人分离与自定义热词的流式识别）。
- [蚂蚁集团 `LLaDA3.0-Live`](https://huggingface.co/inclusionAI/LLaDA3.0-Live) - 🆕 🇨🇳 **2026-12-28 至 12-30（Apache-2.0 非门控开放权重与代码；[`arXiv:2612.44721`](https://arxiv.org/abs/2612.44721)）**。蚂蚁集团 / inclusionAI 开源的实时全双工语音到语音 MoE 扩散语音智能体（*Listening, Speaking, and Delegating in Real-Time Full Duplex*，[GitHub](https://github.com/inclusionAI/LLaDA3.0-Live)）。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/LLaDA3.0-Live?style=flat-square)

---

## 📱 个人 AI Agent

- [OpenMausBot](https://github.com/milind-soni/OpenMausBot) - 🆕 **Apache-2.0** 本地优先 Electron 桌面聊天客户端（32K+ stars；仓库创建于 2026-08-11；[v0.1.209](https://github.com/milind-soni/OpenMausBot/releases/tag/v0.1.209)，2026-12-16），将本地安装的 Claude Code / Codex CLI（及 Grok）以侧栏联系人形式运行，每个 Bot 可配置独立人设、模型、云端虚拟桌面与外部应用（开源 Grok Bot / Meta Muse 替代品，与 xAI/Meta/OpenAI/Manus 无关；另设付费托管 MausBot Cloud）。 ![GitHub stars](https://img.shields.io/github/stars/milind-soni/OpenMausBot?style=flat-square)
- [TaroBird](https://github.com/cloveric/tarobird) - 🆕 ⚠️ **未经验证**（2026-11-05 创建的年轻单维护者项目；740+ stars；Windows 安装包未签名；Bot 共享工作区文件且**非操作系统沙箱**）。**AGPL-3.0** 自托管类 IM 智能体开发环境（[v1.11.5](https://github.com/cloveric/tarobird/releases/tag/v1.11.5)，2026-12-18；移动端维持 `v1.11.4`），将 Codex、Claude Code、Kimi Code、DeepSeek Harness、Antigravity、Pi 与 OpenCode 官方 CLI 接入跨主机聊天与群组协作，支持 macOS/Windows/Linux/iOS/Android 经局域网、Tailscale 或 VPS 中继互联（iOS 版未上架中国大陆 App Store）。 ![GitHub stars](https://img.shields.io/github/stars/cloveric/tarobird?style=flat-square)
- [SuperNori（Nori Family Hub AI 智能体）](https://heynori.com/) - 🆕 **2026-12-08（专有硬件 + 订阅；面向 Nori Family Hub 机主开放，候补名单逐步推送）**。运行在 15.6 英寸 Nori Family Hub 触控屏（促销 $269 / 原价 $369）上的家庭共享个人 AI 智能体，可执行打电话、发邮件、购物以及管理家庭日历、膳食计划与清单。
- [PiBot](https://github.com/pibotspace/PiBot) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-11-21 创建的年轻仓库；1K+ stars）。**Apache-2.0** 本地优先多 Bot 个人智能体团队（[v0.3.0](https://github.com/pibotspace/PiBot/releases/tag/v0.3.0)，2026-12-18），覆盖 macOS/Windows/Linux/Android，集成 Claude Code、Codex、Copilot、Kimi Code、Qwen Code 与 Cline，支持高危操作审批、WSL2/Windows 沙箱隔离、MCP、Webhook 及可选手机屏幕控制。 ![GitHub stars](https://img.shields.io/github/stars/pibotspace/PiBot?style=flat-square)
- [Hob](https://github.com/FFatTiger/hob) - 🆕 🇨🇳 **MIT（[v1.30.0](https://github.com/FFatTiger/hob/releases/tag/v1.30.0)，2026-12-16；143 stars）**。自托管个人智能体助手（npm/Docker），支持后台任务执行、工作区隔离的子 Bot 委派与共享长期记忆、独立云桌面/浏览器接管、MCP 及控制/执行大小模型分工。 ![GitHub stars](https://img.shields.io/github/stars/FFatTiger/hob?style=flat-square)
- [Project N.E.K.O.（猫娘计划）](https://github.com/Project-N-E-K-O/N.E.K.O) - 🇨🇳 **Apache-2.0** 开源全模态陪伴型智能体生态（3.3K+ stars；仓库创建于 2025-06-29，曾于 WAIC 2026 经哔哩哔哩展示），支持实时语音与视觉、桌面屏幕感知、长期记忆、Live2D/3D 虚拟形象、游戏陪伴与插件市场。 ![GitHub stars](https://img.shields.io/github/stars/Project-N-E-K-O/N.E.K.O?style=flat-square)
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) - 🇨🇳 **AGPL-3.0** 开源多 IM 平台 AI 智能体助手与开发框架（48K+ stars），接入 QQ、OneBot v11、Telegram、企微、微信公众号、飞书、钉钉、Slack、Discord 与 LINE，内置 Agent Harness、3,000+ 插件、Agent Sandbox 与 Web ChatUI；稳定版 [v4.30.5](https://github.com/AstrBotDevs/AstrBot/releases/tag/v4.30.5)（2026-12-16）修复微信二维码验证、工具调用思考签名与上下文压缩并新增 OpenCode Go。 ![GitHub stars](https://img.shields.io/github/stars/AstrBotDevs/AstrBot?style=flat-square)
- [Instinct](https://instinct.co/) - 🆕 💰 专有消息与通话原生个人 AI 助手（网页端与 Android 应用），通过文字或语音完成餐厅/航班预订、账单支付、行程规划与主动改约（略去未经官方证实的媒体融资估值与迁移说法）。**2026-12-21**：携手亚马逊通过 [Amazon Shopping MCP（`Alexa for Shopping`）](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)面向美国 iMessage/RCS 用户上线免绑定账号购物发现（结账仍在亚马逊完成）。
- [Gemini 应用 Agent（消费端）](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) - 🆕 **2026-12-14（免费逐步推送，非全球 GA）**。消费级 Gemini 应用新增的独立 Agent 标签页（首批覆盖美国、加拿大、澳大利亚与韩国的 Android/iOS/网页/macOS/Windows，暂不含英国与欧洲经济区；区别于企业版 Workspace Gemini Agent & Minis），在单一连续会话中基于 Google Cloud Agent Compute Engine 硬件隔离虚拟机执行后台网页任务，并在发送与下单前由用户确认；**2026-12-15（[发布说明](https://gemini.google/us/release-notes/?hl=en)）**：Mac 版 Gemini 应用向美、印、日、韩免费用户开放桌面操控并新增原生 Apple 应用集成。
- [OpenWorker](https://github.com/andrewyng/openworker) - 🧪 MIT 开源公开测试版桌面 Agent 应用（研究、写作、代码审查与任务执行）、Harness SDK 及 `workerbots` 终端，支持自带云端 API 密钥或本地 Ollama 并可选 NVIDIA OpenShell 沙箱（macOS 构建已签名公证，Windows x64 构建尚未代码签名）。 ![GitHub stars](https://img.shields.io/github/stars/andrewyng/openworker?style=flat-square)
- [JoyAI（京东）](https://jdcorporateblog.com/jd-com-launches-joyai-beta-a-personal-ai-agent-that-turns-everyday-requests-into-action/) - 🆕 🇨🇳 **2026-12-01（中国区邀请内测；12 月 7 日英文公告）**。京东专有个人 AI Agent（`joyai.com`、Android 应用，iOS 待上架），打通京东零售/物流/健康/外卖/家政生态及滴滴、曹操出行、麦当劳、瑞幸、微信读书等第三方服务，主打任务执行、主动外呼跟进、Agent 间通信与持续个性化（能力演示为厂商自报）。
- [hi harness](https://github.com/hi-harness/hi-harness) - 🆕 🇨🇳 ⚠️ **未验证**（2026-11-30 新建的单一组织项目；提供 macOS 14+ Apple Silicon 安装包、Windows 自签名测试版与 Android 1.0.0 APK）。Apache-2.0 主动式个人 Agent 封装层，运行在 Codex/Pi/OpenClaw/OpenCode 之上（[文档](https://hi-harness.com/docs/)），具备独立决策模型、跨会话持久目标、三层记忆、通知门控与飞书/钉钉/桌面渠道；稳定版 [v1.2.0](https://github.com/hi-harness/hi-harness/releases/tag/v1.2.0)（2026-12-15）新增跨设备 Web/Android 续聊（直连或 Relay Hub）、主对话主动跟进与记忆溯源计数。![GitHub stars](https://img.shields.io/github/stars/hi-harness/hi-harness?style=flat-square)
- [LangBot](https://github.com/langbot-app/LangBot) - 🇨🇳 Apache-2.0 开源多 IM 聊天智能体平台，支持微信、飞书、钉钉、QQ、Discord、Slack、Telegram、LINE、WhatsApp Business 与 Zalo，提供工作流、知识库、插件及 OpenClaw/Hermes 集成；稳定版 [v4.12.3](https://github.com/langbot-app/LangBot/releases/tag/v4.12.3)（2026-12-15）新增文本/图像/HTML 模板渲染、工作区可选渲染与搜索服务以及工作区助手审批模式与检查点。 ![GitHub stars](https://img.shields.io/github/stars/langbot-app/LangBot?style=flat-square)
- [OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) - 🇨🇳 MIT 本地优先个人全网内容推荐智能体（`openbiliclaw-v0.3.241`），在本地 SQLite 持续构建兴趣画像，横跨 14 个内置平台（B站、小红书、抖音、YouTube、TikTok、X、知乎、Reddit、V2EX、GitHub 等）及自定义站点/RSS 发现并解释推荐内容，提供浏览器扩展、桌面安装包及 SiliconFlow 免费起步额度。 ![GitHub stars](https://img.shields.io/github/stars/whiteguo233/OpenBiliClaw?style=flat-square)
- [Meta Muse（个人 AI Agent）](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) - 🆕 **2026-12-07（欧盟正式上线）**。Meta 基于 Muse Spark 打造的专有消费级个人 AI Agent，在独立 Muse 应用与 WhatsApp 中提供经用户批准的行动执行与记忆管控。**2026-12-10**：[Muse for Small Business 在澳大利亚正式上线](https://about.fb.com/news/2026/12/muse-for-small-business-launches-in-australia/)，在 Shopify/Canva 外新增 Xero、Adobe、Hootsuite、HubSpot、Gusto 与 Zendesk 连接器及一步式 Meta Business Manager 接入。**2026-12-14**：英国竞争与市场管理局（CMA）[发布临时措施令](https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp)，要求 Meta 在反垄断调查期间按 12 月 9 日前条款继续允许竞争对手 AI Agent 在英国 WhatsApp 运行（全球 WhatsApp 第三方限制是否落地仍待一手确认）。**2026-12-15 至 12-18**：[在印度正式上线](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)，面向 18 岁以上用户登陆 iOS 与 WhatsApp（Android 即将推出）并接入印度本土品牌与零售商连接器；专用便携硬件 **[Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/)**（12 月 3 日限量发售 $299：2 英寸 OLED、5G/Wi-Fi/蓝牙、前后双摄与指纹识别）支持脱离手机下达任务；免费桌面客户端 **[Muse from Meta](https://apps.microsoft.com/detail/9ppfk9b2fp5m)** 已在 Microsoft Store 面向 Windows 10/11（x64 与 ARM64）正式上线，支持后台任务执行与语音模式；12 月 18 日在日本正式推出日语[语音模式与 Muse Realtime Avatar](https://about.fb.com/ja/news/2026/12/introducing-muse-ai-voice-expressive-avatars/)（覆盖 iOS、Android、Web 与 Mac）。**2026-12-21**：在所有已上线 Muse 地区（含 WhatsApp）正式推出 **[Muse Network](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)**（[工程博客](https://muse.ai/blog/how-we-built-muse-network)），支持受信联系人之间的用户授权加密智能体协同与共享 Spaces。**2026-12-22**：在日本上线官方 [Mercari 连接器（`Mercari MCP`）](https://about.mercari.com/press/news/articles/20261222_muse/)，支持免登录商品检索浏览与 OAuth 授权商品上架管理。**2026-12-23**：日本宣布新增 [7 家本地服务连接器扩展](https://about.fb.com/ja/news/2026/12/meet-your-muse-and-new-connectors/)（🇯🇵）并陆续上线——以 [`freee会計`](https://corp.freee.co.jp/news/20261223personal-business_accounting.html) 为起点（支持自然语言记账；2026 年度确定申告计划 2027 年 1 月中旬提供），并涵盖 **HIS**、**NEWT**、**STORES**、**TimeTree**（另行预告计划于 2027 年初推出免费 [TimeTree MCP Beta](https://timetreeapp.com/intl/ja/newsroom/2026-12-18/supporting-ai-assistants)）、**Asoview!** 与 **一休.com**。
- [LINE Yahoo `Agent i`](https://www.lycorp.co.jp/ja/news/release/021041/) - 🆕 🇯🇵 **2026-12-07（Android）/ 2026-12-16（iOS 日本正式上线；专有）**。LY Corporation 面向消费端推出的 AI 智能体，通过 `"お願い"`（`@Agent i`）功能直接嵌入 LINE 单聊与群聊窗口，结合上下文协助亲友开展检索与日程行程协同。
- [Anarlog](https://github.com/fastrepl/anarlog) - 🆕 **MIT（[`desktop_v2.0.20`](https://github.com/fastrepl/anarlog/releases/tag/desktop_v2.0.20)，2026-12-18；11K+ stars；[`anarlog.so`](https://anarlog.so)）**。采用原生 Rust/GPUI 编写的开源、本地优先私密会议 AI 笔记本，无需入会机器人，支持本地 SQLite 存储与 BYOK 模型接入。 ![GitHub stars](https://img.shields.io/github/stars/fastrepl/anarlog?style=flat-square)
- [LobsterAI](https://github.com/netease-youdao/LobsterAI) - 🆕 🇨🇳 **2026-12-04（`2026.12.3`）**。网易有道开源的 MIT 许可 Electron 桌面 AI Agent，内置锁定版本的 DeepSeek Harness 运行时，支持本地文件/Shell/浏览器工具、原生 Word/Excel/PowerPoint 编辑、定时任务、MCP 连接器、电脑操控与微信/企微/钉钉/飞书/QQ/Telegram/Discord 渠道，本地 SQLite 存储并禁用上游遥测。 ![GitHub stars](https://img.shields.io/github/stars/netease-youdao/LobsterAI?style=flat-square)
- [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview) - 🆕 **2026-12-10（结束研究预览，免候补名单）**。Anthropic 个人智能体，在 iOS、Android、Mac 与网页端检查已连接的邮件和日历等工具，面向 Pro、Max、Ultra 与 Team 订阅开放（不含 EEA、英国与瑞士；Team 套餐将于 **2026-12-17** 自动开启，管理员可提前开启或保持关闭）；发送邮件或消费等重要操作前会先确认，用户定时任务可能自动执行；**2026-12-21**：[模型与推理力度选择器](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)扩展至 Pro、Max、Ultra 及管理员允许的 Team 套餐。
- [OpenClaw](https://github.com/openclaw/openclaw) - 支持消息渠道、技能、记忆和定时任务的个人智能体运行时；MIT；稳定版 [v2026.12.25](https://github.com/openclaw/openclaw/releases/tag/v2026.12.25)（2026-12-31，GitHub Latest `prerelease=false`；确保已完成回复在投递期间遇到 Gateway 重启或 CLI 摘要失败时不丢失，承接 `v2026.12.24`/`v2026.12.23`、`v2026.12.21` 的 SSH 主机管理与自动化自修复，以及 `v2026.12.18` 的 Opus/Sonnet 5.6 默认配置［未获 ZDR 需 30 天留存］）；另设仅限网关的 `extended-stable` 类 LTS 分支 [v2026.11.34](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)（2026-12-21；仅发 npm/Docker）与主线并行保留。
- [Linger](https://github.com/simplexai-labs/linger) - 🆕 🧪 **2026-12（`desktop-v0.2.3` Beta）**。完全运行在本地 PC 的个人 AI Agent（8 GB 显存 / Mac Beta）；采用**源码可用（source-available）**的修改版 Apache-2.0 协议（限制第三方托管服务与移除标志）。 ![GitHub stars](https://img.shields.io/github/stars/simplexai-labs/linger?style=flat-square)
- [Nova Personal Agent](https://github.com/deepnovacore/NovaPersonalAgent) - 🆕 **2026-12-16（[v1.2.0](https://github.com/deepnovacore/NovaPersonalAgent/releases/tag/v1.2.0)）**。语音优先、本地优先的 GPL-3.0 个人 Agent（桌面端与移动端现统一命名为 **NearSide**），新增扫码配对的多设备端到端加密共享 Space 同步（默认或自建中继）、手机端 Days 页面与桌面小组件，并继续支持端侧 Shell、文件、浏览器与记忆。 ![GitHub stars](https://img.shields.io/github/stars/deepnovacore/NovaPersonalAgent?style=flat-square)
- [Rabbit R1](https://www.rabbit.tech/) - 大动作模型驱动的硬件 AI 助理；**2026-12-24** 推出 **`r1 rebirth`** 全面重构，将 R1 升级至 **[`rabbit OS3`](https://www.rabbit.tech/os3)**（专有 GA 跨平台智能体操作系统，覆盖网页、Telegram、macOS/Windows 桌面节点与含一年 OS3 的 $199 r1 硬件；提供免费托管/自带模型档位或 $20/月起付费方案，见[定价](https://www.rabbit.tech/pricing)）。
- [Limitless](https://www.limitless.ai/) - 📦 **被 Meta 收购（2025 年末）**；吊坠硬件停售。基于你所见、所说、所听的个性化 AI（前 Rewind）；团队并入 Meta 的 AI 可穿戴业务。
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) - 自然语言计算机接口。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopeninterpreter%2Fopeninterpreter&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [01 Light](https://github.com/OpenInterpreter/01) - 💤 **Stale**（2024-11 起无更新）。开源语音电脑接口。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenInterpreter%2F01&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Leon](https://github.com/leon-ai/leon) - 自托管开源个人助理。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fleon-ai%2Fleon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Khoj](https://github.com/khoj-ai/khoj) - 你的笔记 / 文档 / 图片的"第二大脑"AI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkhoj-ai%2Fkhoj&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Humane AI Pin](https://humane.com/) - ⚠️ **2025-02-28 已停产**（被 HP 收购，设备已关闭）。原为无屏幕环境计算的可穿戴 AI 设备。
- [Arahi AI](https://arahi.ai/) - 个人生产力 + 业务自动化助理。
- [Lindy AI](https://www.lindy.ai/) - 邮件 / 日历 / 工作流的无代码 Agent。
- [MuleRun](https://mulerun.com/) - 🆕 周期任务的常驻 Agent。
- [Gemini Intelligence](https://blog.google/products-and-platforms/platforms/android/gemini-intelligence/) - 🆕 **2026 年 5 月 12 日（Android Show: I/O Edition）**。主动式 Agent AI 能力贯穿 Googlebooks 笔电、Wear OS、Android Auto、Android XR，首发于最新 Samsung Galaxy + Pixel。可基于购物清单自动生成购物车、预订单车课程，以及通过 Rambler STT 移除口头禅。
- [Gemini Spark](https://gemini.google/overview/agent/spark/) - 🆕 **I/O 2026（2026 年 5 月 19 日）**。Google 在 Gemini 应用中的 24/7 自主 Agent —— 主动运行多步流程，集成 Gmail/Workspace；2026-07-01 扩展推出原生 Mac 应用。**2026 年 7 月更新**：从 Gemini Ultra 扩展至 Pro 层；自主处理日程安排、起草与收件筋选。
- [Gemini Notebook](https://notebooklm.google.com/) - 🆕 **2026 年 7 月（由 NotebookLM 更名）**。更名并升级：新增代码执行、图表生成与自动来源引用，在原有音频概述和问答能力的基础上进一步升级。
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw) - 🇨🇳 **2026 年 5 月由 CoPaw 改名**。Qwen / AgentScope 生态下可自托管的个人助手。本地优先记忆、热加载 skills、多 Agent 协作、多通道（钉钉 / 飞书 / 微信 / Discord / Telegram），自带工具守卫和 skill 扫描器。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2FQwenPaw&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AI Growth Agents for Marketers](https://github.com/thaolst/ai-growth-agents-for-marketers) - ⚠️ **未经验证**（早期项目）。基于东南亚真实金融科技营销活动构建的增长营销 prompt 与 Python Agent。覆盖 campaign brief、MEU 规划与多 Agent 工作流的 A/B 测试分析。Agent Skills 格式 —— 可通过 `npx skills add` 安装。越南语 + 英语双语。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fthaolst%2Fai-growth-agents-for-marketers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) - **Build 2026（2026 年 6 月 2 日）**。微软基于 OpenClaw 框架打造的常驻个人 Agent —— 跨云 / 桌面 / Web 主动工作，连接 Teams / Outlook / OneDrive / SharePoint。每个 Agent 在独立 Entra 身份下运行，连续策略合规检查 + 审计链。Microsoft Frontier 计划私测；需 Intune 策略 + GitHub Copilot 许可证。
- [Lenovo Qira / Motorola Qira](https://news.lenovo.com/pressroom/press-releases/lenovo-unveils-lenovo-and-motorola-qira/) - **CES 2026（2026 年 1 月 6 日）**。联想与摩托罗拉联合打造的"个人环境智能系统"——上下文感知 AI 跨 PC / 手机 / 平板 / 可穿戴设备协同。Q1 2026 在部分联想设备上线，随后扩展至 Motorola 手机；OEM 主导的环境 AI 首发。
- [Yao Agents](https://yaoagents.com) - 🇨🇳 **2026 年 5 月**。本地优先的 AI 执行平台：30+ 领域专家（编程、写作、数据分析、PM）与自主 Robot 工作者。5 阶段流水线（灵感→目标→任务→验证→交付）、Docker 沙箱隔离、多平台消息（微信/飞书/钉钉/Telegram/Discord）、MCP 支持、BYOK 模型配置与跨设备编排 Tai Link。开源引擎：[YaoApp/yao](https://github.com/YaoApp/yao)。
- [AgentArk](https://github.com/agentark-ai/AgentArk) - 🆕 🧪 **2026-06**（v0.0.1，beta —— 不适合生产环境）。以本地控制与安全为先的个人 AI OS；通过 GEPA 优化器运行时实现自我学习。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentark-ai%2FAgentArk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [nanobot](https://github.com/HKUDS/nanobot) - 超轻量开源个人 AI Agent（41K+ stars）。2026 年 4 月版本（v0.1.5.x）新增线程级会话、自动压缩记忆、Dream 记忆巩固、DeepSeek-V4 支持与 Windows 支持。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2Fnanobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenBot](https://github.com/CopilotKit/OpenBot) - 🆕 🧪 **2026-08-17（alpha；[v1.2.25](https://github.com/CopilotKit/OpenBot/releases/tag/v1.2.25)，2026-12-18）**。CopilotKit 的自托管 AG-UI 同事平台：每个 Agent 有独立电脑（浏览器 / 文件 / 授权工具），知识权限默认拒绝，可盯屏接管。MIT，16K+ stars。（`@copilotkit` 运行时用户注意：2026-12-09 发布的 `v1.92.0` 修复了未显式设置 `cors.origin` 时的带凭据 CORS 反射漏洞，属破坏性变更。）![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCopilotKit%2FOpenBot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cumora](https://github.com/yetone/cumora) - 🆕 **2026-08-17**（邀请制预览）。人和 AI 同事同房的跨平台团队聊天：人格 / 记忆 / 主动开聊 / 邮件；云端 pod 或把本地 Claude Code / Codex / Grok Build / Cursor 当大脑。MIT，3.1K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fyetone%2Fcumora&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DSH Go（`ccch1mneyyy/dsh-Go`）](https://github.com/ccch1mneyyy/dsh-Go) - 🆕 🇨🇳 AGPL-3.0 开源 DeepSeek Harness 移动客户端，支持 Android 8+、iOS 15+ 与鸿蒙（HarmonyOS 7+）；稳定版 [v1.9.2](https://github.com/ccch1mneyyy/dsh-Go/releases/tag/v1.9.2)（2026-12-13）提供带校验和的 Android ARM64 APK 及 iOS/鸿蒙构建指南。 ![GitHub stars](https://img.shields.io/github/stars/ccch1mneyyy/dsh-Go?style=flat-square)
- [韩国“全民 AI”（`모두의 AI`）](https://ai4all.go.kr/) - 🆕 **2026-12-15（政府公共服务）**。韩国面向全体国民免费开放的主权 AI 与公共行政智能体门户，整合 SKT（`A.ll`）、Kakao（`톡톡박사`）与 KT（`이음큐브`）提供通用问答与行政服务办理引导，并同步开启为期 16 天的国民体验团（`2026-12-15`–`12-30`）。
- [OpenBMB PilotDeck](https://github.com/OpenBMB/PilotDeck) - 🆕 🇨🇳 **AGPL-3.0（[v2026.12.30](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.30)，2026-12-30；5K+ stars）**。清华大学 THUNLP、面壁智能、OpenBMB 与 AI9Stars 联合开源的任务导向型智能体工作空间平台，提供项目级 WorkSpace 隔离、白盒可追溯记忆、智能模型路由、常驻执行及覆盖 Web/CLI/桌面安装包/IM 的原生 MCP 支持。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/PilotDeck?style=flat-square)
- [美团小美（Xiaomei）](https://www.meituan.com/news/NN26122228200276X) - 🆕 🇨🇳 **2026-12-21（专有消费级 iOS/Android 应用 GA；无开放权重或公开模型 ID）**。美团基于 Personal Agent 架构打造的个人助理，整合持久记忆、外卖/订座/打车/酒旅实时语音边聊边办、逐项可撤销授权以及支持单笔/周期限额、超限二次确认与全链路审计的 AI 钱包。

---

## 📱 手机 Agent

*操控 Android / iOS 的 GUI Agent —— 桌面 Computer Use 之后的下一前沿。*

- [Cognition Devin Mobile](https://devin.ai/mobile) - 🆕 **2026-12-22（iOS/iPadOS 经 [App Store](https://apps.apple.com/us/app/devin/id6803634474) GA；Android 于 Google Play 公开测试；专有）**。Cognition Devin 编程智能体原生移动配套端，在隔离云主机运行会话、执行真实浏览器测试、推送决策通知并支持在 iPhone/iPad 上审查合并 PR（需 Devin 付费订阅）。
- [LM Studio Bionic 与 Bionic for iOS](https://lmstudio.ai/blog/bionic-ios) - 🆕 **2026-12-22（iOS/iPadOS GA；[Bionic 1.2.8 更新日志](https://lmstudio.ai/changelog)；桌面端 [2026-07 介绍](https://lmstudio.ai/blog/introducing-lm-studio-bionic)；专有）**。LM Studio 配套智能体应用，借助基于 Tailscale 的加密 LM Link 在 iPhone/iPad 上远程运行与操控本地智能体，12/22 同步支持 Apple Silicon 运行 Muse Glimmer 1.5 30B GGUF/MLX。
- [Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/) - 🆕 **2026-12-21（专有原生 Android 14+ / iOS / iPadOS 应用 GA；[文档](https://antigravity.google/docs/mobile/overview/)）**。Google Antigravity 移动端任务控制中心，支持隔离云端 Remote Agents（含实时应用与浏览器预览）以及与 macOS/Windows/Linux 桌面或 CLI 工作站的加密 Remote Control 配对（覆盖 Antigravity 支持国家/地区，**不含 EEA、英国与瑞士**）。
- [Mobile-Agent](https://github.com/X-PLUG/MobileAgent) - 🇨🇳 阿里多模态手机控制 Agent 家族（v1 → v3 + Mobile-Agent-E / V）。Android 基准 SOTA。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FX-PLUG%2FMobileAgent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AppAgent](https://github.com/TencentQQGYLab/AppAgent) - 💤 腾讯多模态智能体，通过点 / 滑操作 App。早期影响力实现；由 AppAgentX（2025-03）接续。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTencentQQGYLab%2FAppAgent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Apple Intelligence](https://www.apple.com/apple-intelligence/) - iOS / iPadOS / macOS 端侧 Agent 层，提供 App Intents 与系统级屏幕感知操作。**2026-12-15（中国大陆正式上线）**：随 iOS/iPadOS/macOS Golden Gate 27.3 推出首批功能（[Apple 中国新闻稿](https://www.apple.com.cn/newsroom/2026/12/apple-intelligence-features-are-available-to-users-in-china/)），涵盖实时翻译、写作工具、视觉智能与照片消除，并与**阿里巴巴千问（Qwen）**合作接入 Siri、写作工具和视觉智能（明确不含 WWDC 2026 宣布的下一代 Siri AI 功能）。
- [Samsung Galaxy AI](https://www.samsung.com/us/galaxy-ai/) - 集成于受支持 Galaxy 设备的 AI 功能；可用性因设备、语言、地区与网络要求而异。
- [Google Gemini for Android](https://gemini.google/) - 全面替换 Google Assistant，包括系统意图与 Workspace。
- [Magma](https://microsoft.github.io/Magma/) - 微软研究多模态 Agent 基座，统一 UI / 机器人 / 物理动作。
- [mobile-use](https://github.com/minitap-ai/mobile-use) - 开源框架（Apache-2.0，2.5K+ stars），让 AI Agent 像真人一样使用真实 Android / iOS 应用 —— UI 感知导航、自然语言控制。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fminitap-ai%2Fmobile-use&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Phone Harness](https://github.com/phone-harness/phone-harness) - 🆕 MIT 许可的手机操控 Harness，让 Claude Code、Codex 或任意支持 MCP 的 Agent 通过 macOS iPhone 镜像或 adb 操控真机 iPhone/Android 且手机端无需安装应用；姊妹项目 [phone-harness/mcp](https://github.com/phone-harness/mcp)（MIT）提供 MCP 服务接口，7.1K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fphone-harness%2Fphone-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [agent-device (Callstack)](https://github.com/callstack/agent-device) - **2026 年 2 月**。轻量、节省 token 的 CLI，用于自动化 iOS / Android 真机和模拟器。命令模型面向 AI Agent 与 CI 场景设计。MIT，2.6K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcallstack%2Fagent-device&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lusor](https://github.com/lusor-ai/lusor) - 🆕 开源移动自动化 Harness 与 CLI（`npx lusor-ai`，[v0.5.0](https://github.com/lusor-ai/lusor/releases/tag/v0.5.0) 2026-12-17；主仓库、CLI、本地 Harness 与 Agent 服务为 **AGPL-3.0-only**，`@lusor/sdk`、Python SDK 与配套包为 **MIT**，`ios-wda` 为 BSD-3-Clause），支持在真机 Android（经 `adb` 及 `lusor browser` 连接 Chrome CDP）与 iOS（本地运行需 macOS/Xcode WebDriverAgent）上运行 AI Agent，提供本地自带密钥运行、应用技能与托管 MCP 服务（[文档](https://docs.lusor.ai)；云端/托管 MCP 需 Lusor 账号与额度；社区 PR #171 致谢 `@jethlo`）。 ![GitHub stars](https://img.shields.io/github/stars/lusor-ai/lusor?style=flat-square)
- [Poki](https://github.com/JosssphZhou/poki) - 🆕 **2026-12-18（AGPL-3.0；[app-0.5.5](https://github.com/JosssphZhou/poki/releases/tag/app-0.5.5)、[`poki.bot`](https://poki.bot/)）**。开源 Swift iPhone 智能体应用，使用用户自有 ChatGPT 或 OpenAI/Anthropic/Gemini/DeepSeek/OpenRouter 账号直接读屏并在真实 iOS 应用内点击、输入与滑动，支持 Fast Voice 实时语音操控、灵动岛状态显示及付款/删除前确认暂停（首次需经 Mac/Windows USB 配置）。 ![GitHub stars](https://img.shields.io/github/stars/JosssphZhou/poki?style=flat-square)
- [DeftHand](https://github.com/Joker-x-dev/DeftHand) - 🆕 🇨🇳 ⚠️ **未经验证**（5 日单维护者 Beta 仓 [v1.0.0-beta.1](https://github.com/Joker-x-dev/DeftHand/releases/tag/v1.0.0-beta.1)，突破 100★ 后转正收录；**GPL-3.0**）。通用 Android 手机智能体，以小窗与灵动岛进度展示目标拆解、读屏与工具执行闭环，并支持可视化规则/宏自动化及可下载离线本地模型。 ![GitHub stars](https://img.shields.io/github/stars/Joker-x-dev/DeftHand?style=flat-square)
- [Claude 移动端自定义小组件（Beta）](https://claude.com/resources/articles/make-widgets) - 🆕 🧪 **2026-12-14（Pro、Max 与 Ultra 套餐 Beta）**。Claude 移动应用（iOS 26.4+ 与 Android 12+）新增功能，支持用自然语言生成并微调主屏幕小组件，实时拉取已连接应用的数据。
- [iOS 27 Siri AI（预览）](https://www.apple.com/ios/) - 🆕 **预览 2026 年 7 月（GA 秋捩2026）**。Apple 全面重建的 Siri，由 Apple Intelligence 驱动——跨应用上下文感知、自然语言 Shortcuts 自动化、iOS 27 预期支持多 AI 模型市场。开发者 beta 2026 年 7 月可用。
- [EU Android AI 开放裁定](https://ec.europa.eu/) - 🆕 **2026-07-17**。欧盟委命令谷歌向第三方 AI 助手开放更深层的 Android 权限——摄像头、麦克风、应用控制 API，为第三方移动 AI Agent 铺路。需在 2027 年8 月前在 Android 18 中实现。
- [Android AppFunctions](https://developer.android.com/ai/appfunctions) - 🆕 **2026-12-16（实验性开发者预览；Jetpack `androidx.appfunctions` `1.0.0` 稳定版 / `1.1.0-alpha02` [发布说明](https://developer.android.com/jetpack/androidx/releases/appfunctions)；Apache-2.0 [示例仓库](https://github.com/android/appfunctions)）**。Android 平台 API 与 Jetpack 库，使应用能够像端侧 MCP 服务器一样向持有 `EXECUTE_APP_FUNCTIONS` 权限的授权智能体（Gemini Connected Apps Platform 开发者预览）暴露可编排功能。

---

## 🏢 企业级 Agent 平台

- [SAP SE — 就收购 Pigment 进入排他性谈判](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/) - 🆕 **2026-12-22（宣布排他性谈判，尚未交割；预计 2027 年上半年完成，须经职工委员会磋商及监管批准；财务条款未披露）**。拟将 AI 原生企业规划平台 Pigment 整合至 SAP，以 AI 智能体推进自主企业规划。
- [GitLab Orbit](https://about.gitlab.com/blog/gitlab-orbit-ga/) - 🆕 **2026-10-29（专有 SDLC 上下文图谱 GA；GitLab Premium/Ultimate 搭配查询包）**。将代码、合并请求、流水线、部署与漏洞统一映射为保留权限边界的可查询图谱，经 MCP 或 GitLab CLI 赋能 GitLab Duo Agent Platform 及外部编程智能体（Claude Code、Cursor、Codex、Antigravity；厂商自报智能体重试次数最高减少 45 倍）。
- [Claude for Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise) - 🆕 **2026-12-16（Claude for Outlook 面向全部付费套餐 GA）**。Anthropic 企业级 Microsoft 365 插件套件，涵盖 **Claude for Outlook**（GA）、**Excel**、**Word**（集中修订审阅与侧栏联动对比）与 **PowerPoint**（遵循企业模板的并行多页幻灯片生成），支持 Microsoft 365 管理中心部署、Compliance API / OpenTelemetry 审计流、客户托管密钥、Microsoft Purview 敏感度标签管控及跨 Bedrock/Vertex AI/Microsoft Foundry/自有网关的 Enterprise Admin Console Beta。
- [华为云 AgentArts](https://www.huaweicloud.com/intl/en-us/news/20260918131810473.html) - 🆕 🇨🇳 **2026-09-18 发布；海外商用定档 2026-12-30（中国境外尚未 GA）**。华为云专有企业级智能体平台，厂商报告已在中国服务 100+ 企业与政务机构并开放 5,000+ 通用 MCP 资产与 1,000+ 行业 MCP 资产；配套开源社区 `openJiuwen` 已通过 `JiuwenSwarm` 另行收录。
- [WSO2 Agent Manager](https://github.com/wso2/agent-manager) - 🆕 **GA（2026-09；[amp/v2026.11.0](https://github.com/wso2/agent-manager/releases/tag/amp/v2026.11.0)、`amp-instrumentation/v0.5.1` 12/10）**。WSO2 基于 OpenChoreo 与 OpenTelemetry 打造的 Apache-2.0 开源企业级 AI Agent 控制平面，用于规模化部署、观测与治理内外部 AI Agent。 ![GitHub stars](https://img.shields.io/github/stars/wso2/agent-manager?style=flat-square)
- [Claude Plugins API](https://claude.com/changelog/plugins-api-is-generally-available) - 🆕 **2026-12-14（GA，仅限符合条件的 Claude Enterprise 组织）**。企业管理员 API（`read:plugins` / `write:plugins` 权限；[文档](https://platform.claude.com/docs/en/manage-claude/plugins-api)），支持列举、发布插件与版本、锁定成员版本、配置访问权限、下载版本文件以及在接入前审查 Git 市场仓库（配套 `anthropic-sdk-python` [v2.21.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0) 已移除 Beta 请求头）；**2026-12-16** 新增 **[使用 Claude 账号登录插件（Beta）](https://claude.com/resources/articles/connect-plugins-with-claude-account)**，**2026-12-18** 推出面向符合条件 Claude Enterprise 组织的 **[Project tags](https://claude.com/changelog)** GA。
- [字节跳动 Dola（Dola Team）](https://docs.byteplus.com/en/docs/dola/dola-team-subscription) - 🆕 🇨🇳 **2026-12-14**。字节跳动豆包海外版（[`dola.com`](https://www.dola.com/chat)，服务除中国大陆与美国外的 200+ 国家和地区）上线企业级工作能力，并配套商业订阅方案 **Dola Team** 与 **Dola Team with Lark**（支持组织账号、席位分配与用量管理）。
- [Conduct](https://conduct.ai/blog/conduct-raises-100-million) - 🆕 **2026-12-10（1 亿美元 B 轮，估值 13.5 亿美元）**。由前 Palantir 高管创立的企业 IT 商业智能体平台，面向 ERP、CRM 及 SAP/Oracle/Salesforce 等遗留系统；B 轮由 ICONIQ 领投。
- [Google Workspace Gemini Agent 与 Minis](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace) - 🆕 **2026-12-09（GA）**。面向 Google Workspace 的通用 Gemini Agent（针对 Gemini 4 Neon 优化）及专职协作子智能体（**Personal Minis** 陆续推出；带 `@agents` 账号的 **Team Minis** 进入预览），跨 Gmail、Drive、Docs、Sheets、Slides 与 Chat 协同执行并内置治理（[Cloud 博客](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)）。多模型选择（[CEO 博文](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)）：管理员可于 12 月 9 日起选择启用 **Claude Opus 5.5** 与 **Sonnet 5.5**，OpenAI 模型次周开启预览；同步推出 Knowledge Catalog 预览（Google 自称准确率近 4 倍、延迟最高降 33%、token 消耗最高降 75%）及 Databricks/Snowflake 自然语言查询预览。**2026-12-18**：[Gemini Helium](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html) 登陆 Workspace，Google Chat 在桌面端、Android 与 iOS 新增专属 **[Agents 分区](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)**。
- [AutoWonder](https://github.com/aliyun/alibabacloud-autowonder) - 🆕 🇨🇳 **2026-08-04（首次开源）；[1.4.1](https://github.com/aliyun/alibabacloud-autowonder/releases/tag/1.4.1)（2026-11-26）**。阿里云 MIT 许可端到端软件交付平台，支持人类与 Agent 团队经由确定性工作流协同完成需求、编码、工单、测试与发布；支持 Docker Compose 或阿里云部署，集成钉钉/飞书并提供 MCP 端点（100+ 客户数为厂商自报）。 ![GitHub stars](https://img.shields.io/github/stars/aliyun/alibabacloud-autowonder?style=flat-square)
- [NEC cotomi Agent](https://jpn.nec.com/press/202608/20260818_01.html) - 🆕 🇯🇵 **2026-08-18（GA）**。NEC 上架 Microsoft Marketplace（日本首发）的专有商用企业自动化 SaaS，采用 `cotomi Act` 网页操作自动化技术执行数字化业务流程；**2026-12-14** NEC 进一步启动 **[AI-Workforce Intelligence Operations Center（AIOC）](https://jpn.nec.com/press/202612/20261214_01.html)** 运营，以 AI 互监与人工最终决策/熔断机制治理约 200 名内部“AI 员工”（经 NEC BluStellar 商用化，商机增长 4.1 倍为公司自报）。
- [Gemini Managed Agents 控制台](https://aistudio.google.com/docs/changelog) - 🆕 **2026-12-08**。Google AI Studio `Observe > Agents` 控制台，按 Google Cloud 项目观测、配置、触发（Cron 与 Webhook）并调试通过 API 部署的 Gemini Managed Agents，支持工作区文件、出站白名单与凭据绑定。**2026-12-22 API 预览与弃用（[更新日志](https://aistudio.google.com/docs/changelog#12-22-2026)）**：`v1beta` 新增智能体模板、`PATCH /v1beta/agents/{id}` 及持久化 `environment`/`environment_id`，同时弃用 `Agent.base_environment`（计划于 **2027-01-15** 移除；截止前现有调用继续工作）。
- [Concept (Operator)](https://concept.dev) - 🆕 **2026-12-08（商业早期访问，a16z 领投 1,800 万美元种子轮）**。与公司目标对齐的 AI 同事 Agent，像新员工一样按使命、岗位描述与 30 天目标入职，并拥有独立邮箱与 Slack 账号。
- [AWS Quick](https://aws.amazon.com/quick/) - 🆕 **2026 年 11–12 月（re:Invent 2026）**。AWS 托管企业级 AI 工作空间，集成 AWS Context 与外部 SaaS/MCP 工具，支持团队共享 Agent、受治理工作流、仪表盘及 Quick Docs/Sheets/Slides（[re:Invent 指南](https://aws.amazon.com/blogs/machine-learning/your-complete-guide-to-aws-quick-at-aws-reinvent-2026/)）。
- [Alibaba Cloud AgentCore](https://www.alibabacloud.com/en/product/agentcore) - 🆕 🇨🇳 阿里云统一企业级 Agent 构建、编排、治理与执行平台，通过 Workspaces 集成沙箱、记忆空间、MCP/Skill 管理与可观测性（[文档](https://www.alibabacloud.com/help/en/agentcore/)）。
- [AWS AI Factories（本地部署前沿模型）](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/) - 🆕 **2026-12-02**。通过 Amazon Bedrock 在客户自有本地数据中心内直接运行 Anthropic Claude 与 OpenAI 前沿模型推理。
- [Amazon Bedrock Gateway 与智能路由](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs) - 🆕 **2026-12-01**。在请求到达模型前按用户与群组集中执行企业 AI 预算控制，并结合智能路由在 Bedrock 模型家族间自动选型。
- [GPTBots.ai LoopAgent](https://www.gprbots.ai/) - 🆕 **2026-08-03**。面向企业级 AI Agent 的生产级执行引擎：沙箱代码执行、懒加载 Skills、带版本控制的 System Identity Prompt Diff、无缝人工接管上下文摘要。⚠️ 未核实（GlobeNewswire 公告；主 URL 未核实）。
- [Salesforce Agentforce 360](https://www.salesforce.com/agentforce/what-is-new/) - CRM 自主 Agent —— 销售 / 客服 / 营销。**Spring 2026 版**带来 Agentforce Builder（对话式 Agent 编辑）、Agent Script（确定性行为控制）、Agentforce Voice（接入 Amazon Connect / Five9 / Genesys / NiCE / Vonage + SIP）、基于新 Data 360 的 Intelligent Context。124 国客户报告约 85% 客户咨询自动化解决。
- [Microsoft Foundry Agent Service（Ignite 2026）](https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/) - 🆕 **2026 年 11 月 18 日**。新增公开预览的托管 Microsoft Copilot harness、实时语音和更丰富的工具连接；基于 Azure Playwright Workspaces 的 Foundry Browser Automation 工具同期正式可用。
- [Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/) - 企业 Copilot 与 Agent 构建；**2026-12-17** 官方推送将 OpenAI **`GPT-6.3 Astra`** 接入 Copilot Cowork、Word、Excel、PowerPoint 与 Copilot Studio（Copilot Chat 通过 Frontier 抢先体验推送；[Microsoft Copilot 博客](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-openais-gpt-6-3-astra-in-microsoft-copilot/4583376)）。
- [Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) - **2026-04-22**（Google Cloud Next '26）。Vertex AI 进化为统一企业 Agent 中心。Gemini 3.1 Pro/Flash + Lyria 3 + 第三方模型（Claude Opus / Sonnet / Haiku）。**2026-12-17**：官方[托管 A2A 代理指南](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)文档化说明如何无需独立 A2A 服务器即通过 HTTP+JSON（`/v1`、`message:send`）以 A2A 0.3.0 协议暴露已注册的 ADK、Dialogflow、Workflow Builder 与远程 A2A 智能体。
- [Google Vertex AI Agent Builder](https://cloud.google.com/products/agent-builder) - **2026 年 4 月更名** —— Vertex AI 的 Agent 构建能力现已并入 Gemini Enterprise Agent Platform（见上）：Agent Studio、Model Garden、Google Antigravity 编排。
- [Amazon Bedrock Agents](https://aws.amazon.com/bedrock/agents/) - 多步任务 Agent。
- [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) - ITSM Agent + AI Control Tower。
- [ServiceNow Apriel Agent Preview（`Apriel-Agent-26B-A4B-Preview`）](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview) - 🆕 **权重 2026-11-16；技术报告 2026-12-15（[arXiv:2612.25636](https://arxiv.org/abs/2612.25636)）**。ServiceNow CoreAI 基于 Apache-2.0 `google/gemma-4-26B-A4B-it` 后训练的 **MIT** 开放权重企业级智能体预览模型（约 26B 总参数 / 4B 激活，BF16，64K 后训练 / 262K 继承上下文，支持图文输入与工具调用；仅预览开放权重，非托管 GA API）。
- [ServiceNow Action Fabric (MCP Server)](https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-opens-its-full-system-of-action-to-every-AI-Agent-in-the-enterprise/default.aspx) - 🆕 **2026-05-05**。ServiceNow 通过 GA 的 MCP Server 把其 AI 平台向任意 AI Agent（Claude、Copilot、自定义）开放，随每个 Now Assist 与 AI Native SKU 自带。每次调用都走 AI Control Tower，具备身份验证、权限范围、审计链；自带 OAuth、用量计费、角色级工具包。Anthropic（Claude Cowork）为首个设计合作伙伴。
- [IBM watsonx Orchestrate](https://www.ibm.com/products/watsonx-orchestrate) - 跨企业应用的 AI 助理平台。
- [Oracle AI Agents](https://www.oracle.com/artificial-intelligence/) - 与 Oracle Fusion Cloud ERP 集成。
- [Moveworks](https://www.moveworks.com/) - 跨系统企业 copilot。已被 ServiceNow 收购（2025-12-15 交割）。
- [UiPath Agentic Automation](https://www.uipath.com/) - 在 RPA 之上叠加 Agent 推理。
- [AgentX](https://www.agentx.so/) - 即插即用的企业 Agent 自动化。
- [Sistava](https://sistava.com) - ⚠️ 面向销售、营销、客服、招聘与运营的「按需 AI 员工」—— Agent 带持久记忆、直接在你的工具内工作；$19/月起。
- [Sema4.ai](https://sema4.ai/) - Python 优先 + 内置治理的企业 Agent 平台。
- [Agent Barn](https://github.com/aai-labs/agent-barn) - Apache-2.0 自托管 Agent 控制平面：Slack / Teams / Telegram / Discord 入口，按 Agent 统计成本与审计日志，并通过 Helm 在 Kubernetes 上运行 OpenClaw / Hermes 运行时。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faai-labs%2Fagent-barn&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SAP Business AI Platform + Autonomous Suite](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/) - 🆕 **SAP Sapphire 2026（2026-05-12）**。SAP 发布「自主企业」：以 SAP Business AI Platform 为统一 AI 底座；SAP Autonomous Suite 为财务、供应链、采购、HR 与 CX 的既有应用加入 Agent；Joule Studio 用于构建企业 Agent 与 Agentic 工作流；Joule Work UX；以及七个行业 AI 解决方案。Claude 是驱动 Joule Agent 的基础模型之一。
- [Microsoft Agent 365 + Microsoft 365 E7](https://techcommunity.microsoft.com/blog/agent-365-blog/microsoft-365-e7--agent365-from-where-you-are-to-enterprise-ai-at-scale/4519969) - **2026-05-01 GA**，5 月持续补充。以身份为中心的 AI Agent 控制面：独立 $15/用户/月，或 $99/用户/月随新推的 Microsoft 365 E7 "Frontier" 套套；5 月补丁加上了 AWS Bedrock + Google Cloud 注册表同步、Intune / Defender 预览策略，以及 Agent 专用 SASE。
- [OpenAI Guaranteed Capacity（算力年发）](https://openai.com/business/guaranteed-capacity/) - 🆕 **2026-05-19**。面向企业 AI 产品 / Agent / Workflow 的长期算力预订产品（可选 1/2/3 年期，期限越长折扣越高）—— 面向 GPT-5.5 级 Agent 的企业部署降低成本 / 产能不确定性，OpenAI 对 Anthropic Priority Tier 的产品化回应。
- [Bristol Myers Squibb ↔ Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) - **2026-05-20**。BMS 将 Claude Enterprise 作为 30,000+ 员工的共享智能平台，嵌入药物发现 / 开发 / 交付的全链路。全球前 5 大药企中首个全公司级 Claude 部署。
- [Kore.ai Artemis Agent Platform](https://www.kore.ai/news/kore-ai-launches-artemis-the-new-generation-of-the-kore-ai-agent-platform-for-building-governing-and-optimizing-enterprise-ai) - 🆕 **2026 年 5 月 21 日（Azure 上线）**。AI 原生的企业级 Agent 平台，核心是新的 YAML 风格 **Agent Blueprint Language (ABL)**，用于声明式多 Agent 工作流。Kore.ai 对 Copilot Studio 与 Agentforce 的结构性挑战。
- [FPT Flezi Foundry](https://fptsoftware.com/newsroom/news-and-press-releases/press-release/fpt-launches-flezi-foundry-advancing-ai-augmented-delivery-for-global-enterprises) - FPT 交付平台，结合 Agentic Development Lifecycle（ADLC）和 Agentic Managed Services（AMS），并提供人工监督与服务治理。
- [Amazon Bedrock AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) - **2026-05-07（预览）**。AgentCore Agent 的托管支付 —— 通过 Coinbase（CDP 钱包、x402 Bazaar）与 Stripe（Privy 钱包）集成，自主为 API、MCP 服务器、Web 内容及其他 Agent 付费；支持消费限额与交易可观测性，覆盖四个 AWS 区域。
- [OutSystems Agentic Systems Platform](https://www.outsystems.com/) - **2026 年 6 月**。低代码巨头将其平台定位为“AI 原生”的 agentic 开发环境。提供开放式 AI 治理、自带模型、多 Agent 编排以及企业级合规，直接对标 Copilot Studio 与 Agentforce。
- [Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) - **2026-06-16（Data + AI Summit）；2026-12-15–16 更新**。Databricks 推出的智能体「数据同事」，跨结构化与非结构化数据自动编排并由 Unity Catalog 治理（官方内部测试一次命中率 84.5%）。**2026-12-15–16**：Genie Ontology 更名为 **[Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)**（作为 Unity Catalog OSS 组成部分开源并支持 MCP），同期 **[Ontology Manager 正式 GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)**。
- [NTT Docomo Business × ExaWizards — Closed AI Agent（封闭式 AI 智能体）](https://www.ntt.com/about-us/press-releases/news/article/2026/0817.html) - 🆕 🇯🇵 **2026-08-17（GA，专有托管服务）**。由 NTT Docomo Business 与 ExaWizards 联合打造的主权企业 AI 智能体环境，将 ExaWizards `exaBase Studio` 与封闭网络、专用 GPU Kubernetes `AI-Centric ICT Platform` 结合（支持私有云与本地部署），实现涉密数据零出网运行智能体。
- [ZenseAI.AgentMesh（Zensar）](https://www.prnewswire.com/news-releases/zensar-technologies-launches-zenseaiagentmesh-to-accelerate-enterprise-ai-adoption-at-scale-302805437.html) - **2026-06-19**。Zensar 推出的企业级智能体 AI 平台，定位「面向 Agentic AI 的通用企业操作系统」，统一发现、构建、部署与治理自主 Agent；内置 80+ 预制行业与跨职能 Agent，宣称 6–8 周即可从试点走向生产。
- [Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/) - **2026-06-03（全球上线）**。Meta 面向 WhatsApp、Instagram 与 Messenger 推出的商业 AI Agent——回答咨询、推荐目录商品、预约到访、甄别销售线索并完成成交，必要时移交人工。已有 100 万+ 商家使用；**Meta Business Agent Platform** 让企业自定义 Agent 并接入 Shopify / Zendesk / Shopee —— 当前免费开通，付费订阅档即将推出。
- [Snyk Evo Agentic Development Security (ADS)](https://snyk.io/news/snyk-launches-evo-agentic-development-security/) - **2026 年 6 月**。专为自主 AI 编程 Agent 打造的安全与治理平台：实时治理 Agent 使用什么、做了什么以及生成的代码。
- [Cognizant Neuro AI + ServiceNow AI Agent](https://news.cognizant.com/2026-06-18-Cognizant-expands-cross-platform-agentic-AI-with-new-ServiceNow-AI-Agent-interoperability) - **2026 年 6 月**。跨平台企业编排：让 ServiceNow Agent 原生运行在 Cognizant 的 Multi-Agent Accelerator 中。
- [Talkdesk Agent Builder](https://www.cmswire.com/contact-center/customer-contact-week-2026-capturing-the-ai-announcements-in-contact-center-technology/) - **2026 年 6 月**。低代码构建器，让业务人员在数小时内（而非数周）将生产级 AI Agent 部署到联络中心。
- [HelloTwin Digital Authority](https://siliconangle.com/2026/06/24/hellotwin-launches-digital-authority-bring-governed-ai-agents-enterprise/) - **2026 年 6 月**。作为单一可审计事实来源的 AI 数字分身，以清晰边界治理 Agentic 工作流。
- [Hellomatik](https://hellomatik.com) - 💰 ⚠️ **Freemium / 未验证**。将企业知识库转化为能够在 WhatsApp、邮件和网页全渠道解答、销售和预订的 AI Agent 平台。支持集成 Shopify、Stripe、Sage。对话转化率自称达 25–30%。
- [Viktor](https://viktor.com/) - 面向 Slack 与 Microsoft Teams 的 AI 同事，可连接 3,200+ 工具，并在自己的云端电脑上运行代码；客户名单与采用数据由厂商发布。
- [OpenAI Presence](https://openai.com/) - 🆕 **2026-07-22**。OpenAI 为企业推出的 Agent 部署平台——支持企业大规模部署 AI Agent，面向客服和运营场景。自称 75% 的电话客服交互无需人工升级。
- [YPipe](https://ypipe.com/) - ⚠️ **未经验证**（评审时 GitHub 15 星，厂商自荐，独立企业采用情况未经验证）。iunera 开发的本地优先 AI 工作流平台与 MCP 客户端（[发行版与蓝图](https://github.com/iunera/ypipe)，v2.0.1），支持通过 Ollama、llama.cpp 或 vLLM 运行本地模型并内置 Node.js/uv/JBang MCP 运行时；社区版为免费专有技术预览（非开源软件），另附的 [GLiNER 抽取模型](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)采用 Apache-2.0。
- [OpenBMB StaffDeck](https://github.com/OpenBMB/StaffDeck) - 🆕 🇨🇳 **Apache-2.0（[v1.0.0](https://github.com/OpenBMB/StaffDeck/releases/tag/v1.0.0)，2026-12-09；2.5K+ stars）**。面壁智能、THUNLP、OpenBMB 与 AI9Stars 联合开源的企业级数字员工平台，支持状态机驱动的流程化 SOP 技能、文档结构感知检索、权限隔离、人工接管与 HTTP/MCP/定时任务执行。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/StaffDeck?style=flat-square)
- [EY-Parthenon OneEdge](https://www.ey.com/en_gl/newsroom/2026/12/ey-parthenon-announces-oneedge-ai-powered-platform) - 🆕 **2026-12-02（GA；专有内部/客户交付平台）**。安永-博智隆基于 `ey.ai` 与 Edge 套件打造的全球多智能体 AI 平台，服务战略咨询、并购交易、尽职调查与企业转型。
- [NSSOL `NS DevCompass Phase Zero with NSDevia`](https://www.nssol.nipponsteel.com/press/2026/20261224_110000.html) - 🆕 🇯🇵 **2026-12-24（商用企业服务 GA）**。日铁解决方案（NSSOL）多智能体遗留系统现代化服务：由首个 AI 智能体提取既有规格与代码、第二个 AI 智能体交叉核验纠错，再经人类专家审批演进为 AI-Ready 架构。
- [Jitera（AI Context Platform）](https://jitera.com/ja/news/20261224/) - 🆕 🇯🇵 **2026-12-24（GA；专有 SaaS / 本地自托管）**。日本企业级 AI 上下文与多智能体开发平台，新增 SharePoint 与 Box 文档批量导入同步及 GitHub Enterprise Cloud 支持。
- [Google — 数据中心供应链 AI 平台（ADK + 远程 MCP）](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/) - 🆕 **2026-12-22（Google 官方工程案例；内部受治理平台，无公开接口）**。介绍 Google 如何借助 Agent Development Kit（ADK）、Gemini、Spanner、BigQuery 与受确定性 IAM 护栏约束的远程 MCP 服务器统一协调 100+ 供应链数据源。
- [日本数字厅 — 政府 AI「源内」（`ガバメントAI 源内`）](https://www.digital.go.jp/policies/genai/6848cf95-150c-45fc-95f1-d0f73d000442) - 🆕 🇯🇵 **2026-12-25（官方政府生产使用披露）**。日本政府内部 AI 平台，已面向约 18 万名公务员账号部署（2026 年 11 月月活 3.6 万人、调用 124 万次）；多步骤“智能体对话”于 12/7 当周首次超越常规对话，12/14 当周工作日日均执行约 4.7 万次（周活约 9,000 人）。

---

## 🚀 Agent 托管与部署运行时

*生产环境中的 Agent 究竟跑在哪里：超大规模云厂商的托管运行时、持久化执行后端，以及按会话而非按空闲时长计费的无服务器沙箱。*

- [火山方舟 Managed Agents](https://docs.volcengine.com/docs/ark/overview?lang=zh) - 🆕 🇨🇳 **2026-12-16（Force 大会发布；文档上线）**。字节跳动火山引擎在方舟托管基础设施上推出的专有智能体框架（`Agent` / `Environment` / `Session` / `Events`），面向长程有状态异步任务，内置服务端持久化会话、Skills、MCP、工具权限策略、云/自托管沙箱、Vaults 凭据、持久记忆/Dream 记忆整合、上下文压缩、多智能体编排与会话分叉。
- [火山引擎 AgentKit](https://docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh) - 🆕 🇨🇳 **2026-12-16（FORCE 升级；12/12 新版控制台；专有托管服务）**。火山引擎与 BytePlus 企业级智能体开发、运行与托管平台（与方舟 Managed Agents 区分），提供 **AgentKit Studio** 可视化构建、在线调试、实时评测与自动化发布、持久化 **[Sessions 会话服务](https://docs.volcengine.com/docs/agentkit/sessions-overview?lang=en)**、升级云端沙箱、模型/MCP 网关、出口管控及云端/自有环境统一执行平面端点。
- [Hugging Face Container Repos（`cr.hf.co`）](https://huggingface.co/docs/hub/containers) - 🆕 **2026 年 12 月（自主开启 GA）**。Hugging Face Hub 容器镜像仓库（`cr.hf.co`），基于 Xet 块级去重托管 Docker 与 OCI 镜像，支持 `hf containers` CLI 及标准 Docker/OCI 客户端，并与模型、数据集及 Spaces 共享组织权限、令牌与存储配额。
- [Encore Cloud SDK](https://github.com/encoredev/encore) - 🆕 **2026-12-09（[博客](https://encore.dev/blog/introducing-cloud-sdk)，600 万欧元 Seed+）**。MPL-2.0 开源 Cloud SDK、解析器、CLI 与运行时（TypeScript/Go/Python/Rust），允许编程 Agent 直接在应用代码中声明数据库、Pub/Sub、对象存储、缓存、定时任务与密钥并本地 `encore run`；托管 AWS/GCP 平台为独立商业服务。 ![GitHub stars](https://img.shields.io/github/stars/encoredev/encore?style=flat-square)
- [AgentRun](https://github.com/Parcha-ai/agentrun) - 🆕 **Apache-2.0（1.4K+ stars；GitHub 仅含 `v0.1.0-beta.*` 预发布；[`agentrun.ai`](https://agentrun.ai)）**。开源持久执行、自改进与控制平面层（`@parcha/agentrun`），可叠加在现有智能体框架之上支持本地、自托管或云端运行。 ![GitHub stars](https://img.shields.io/github/stars/Parcha-ai/agentrun?style=flat-square)
- [MiniMax OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore) - 🆕 🇨🇳 **MIT（[v0.28.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)，2026-12-21）**。Go 语言开源 Managed Agents 运行时，在 MySQL 中以事件流存储长会话并适配任意 Anthropic Messages 或 OpenAI Chat Completions 端点，支持隔离沙箱、最多 25 个 `multiagent` 子智能体与 MCP 工具集、按智能体 `fallback_model` 故障切换与耗时追踪、M Code 委派/任务清单（`MiniMax Code v0.8.5`）、空闲 E2B 工作区归档（`#1090`）及受信 HTTP CONNECT 沙箱出站代理（`#1091`；**升级提示**：`mcode@0.10.0` 会话免审批运行已启用工具，含 `always_ask` 工具）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/OpenAgentCore?style=flat-square)
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) - **2025 年 10 月正式可用（GA），覆盖 9 个 AWS 区域**；提供 Runtime、Memory、Gateway、Identity、Code Interpreter 与 Browser 工具。Runtime 仅按活跃 CPU 与内存计费，因此以 I/O 等待为主的 Agent 会话成本远低于常驻容器（[定价](https://aws.amazon.com/bedrock/agentcore/pricing/)）；2026 年新增 [AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/)（支持 x402 与 Stripe 工具支付）及 GA [**AgentCore 策略第三方护栏**](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/)（覆盖除 GovCloud US 外全部 AgentCore 策略区域的 BYOL 故障闭合集成，首发 5 家厂商——Check Point AI Guardrails、Netskope AI Guardrails、Rubrik Agent Cloud、SentinelOne Prompt Security、Zscaler AI Guard——并预告 CrowdStrike 支持；2026-12-23 官方博文详述）。
- [Google Vertex AI Agent Engine](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview) - 面向 ADK、LangGraph 与 CrewAI Agent 的托管运行时，现已并入 Gemini Enterprise Agent Platform：会话、支持 TTL 的长期 Memory Bank，以及沙箱化 Code Execution。运行时价格已下调，Sessions、Memory Bank 与 Code Execution 自 **2026 年 1 月 28 日** 起按用量计费（[发布说明](https://cloud.google.com/vertex-ai/docs/release-notes)）。
- [Microsoft Foundry Hosted Agents](https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026/) - 🆕 **Ignite 2026（2026 年 11 月 18 日）**。自带容器（BYOC）的 Agent 运行在客户自己的 Azure 网络边界内，按会话隔离；共享子网 IP 已 GA，企业可在同一子网内运行更多会话。
- [LangSmith Deployment（原 LangGraph Platform）](https://docs.langchain.com/langsmith/deployments) - 2026 年更名，自 **2026 年 2 月 9 日** 起可在 Google Cloud Marketplace 获取；`langgraph deploy` 一条命令即可部署任意 `langgraph.json` 图（**2026 年 3 月 16 日**）。支持 SaaS、混合或完全自托管（GKE Helm Chart 与 Terraform）；生产部署按机器分钟计费。
- [Cloudflare Agents SDK](https://developers.cloudflare.com/agents/) - 基于 Workers 与 Durable Objects 的 Agent，内置状态、调度与 WebSocket 休眠（MIT [`agents@0.39.0`](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0)，2026-12-30，新增 Pi 1.12 与 `capnweb` 0.13 支持并在 `ai.decision()` 中接入 Clef 2 与 Clef Omni）。Agents Week 2026 推出 Durable Object Facets，让每个 AI 生成的应用在 Dynamic Workers 中拥有独立的 SQLite 数据库（[回顾](https://blog.cloudflare.com/agents-week-in-review/)）。
- [Vercel AI SDK 7](https://vercel.com/blog/ai-sdk-7) - **2026 年** 面向 TypeScript 生产级 Agent 的大版本（`vercel/ai` 仓库 `LICENSE` 为 Apache-2.0）：`ToolLoopAgent`、人工工具审批流程，以及 `SandboxSession` 抽象，使 shell／文件／代码工具在本地开发、CI 与生产中使用一致的执行环境；补丁 [ai@7.1.23](https://github.com/vercel/ai/releases/tag/ai%407.1.23)（2026-12-29；升级 `@ai-sdk/gateway` 依赖，承接 `ai@7.1.21` 动态工具分段保留原始输入与 `ai@7.1.19` 的 TS 7.1 类型修复）。
- [Modal](https://modal.com/) - 无服务器 CPU/GPU 沙箱，冷启动快、可缩容至零；**2026 年 7 月 21 日** 推出 `modal-devin`（alpha），在按需启动的 GPU Modal Sandbox 中运行 Devin Outpost 会话，会话结束即停止（[博客](https://modal.com/blog/devin-outposts-run-devin-in-modal-sandoxes)）。
- [Letta Cloud](https://www.letta.com/) - MemGPT 团队推出的有状态 Agent 托管运行时；Agent 跨会话保留长期记忆，运行时间按积分计费，停止后的沙箱存储不收费（[定价](https://docs.letta.com/pricing)）。
- [Agno AgentOS](https://www.agno.com/) - AgentOS 是 Agno 技术栈的运行时部分——为多 Agent 系统提供执行、会话管理与存储。**Agno v2.5（2026 年 2 月 18 日）** 补齐了运行时、控制平面与 UI（[公告](https://www.agno.com/blog/the-agent-stack-is-finally-complete)）。
- [Temporal](https://temporal.io/) - 面向长时运行 Agent 的持久化执行与确定性重放；官方集成覆盖 OpenAI Agents SDK、LangGraph 与 Pydantic AI，使每次模型或工具调用成为可重试的 activity（[AI 文档](https://docs.temporal.io/ai)）。可自托管（MIT）或使用 Temporal Cloud。
- [Restate](https://restate.dev/) - 为请求／响应式服务设计的持久化执行；**2026 年** 为 TypeScript 增加持久化协程（durable coroutines），让并发 Agent 任务以毫秒级开销恢复（[公告](https://restate.dev/blog/durable_coroutines)）。源码可见（BSL 1.1），每次发布四年后转为 Apache-2.0（[许可证](https://github.com/restatedev/restate/blob/main/LICENSE)）。
- [Inngest AgentKit](https://agentkit.inngest.com) - 构建在 Inngest 持久化 step 函数之上的 Agent 编排：用 `step.ai` 模型调用搭建可跨重试的多步 Agent 工作流。AgentKit 目前仍处于早期访问（early access）（[发布文章](https://www.inngest.com/blog/ai-orchestration-with-agentkit-step-ai)）。
- [Beam](https://beam.cloud/) - 面向 Agent 的 CPU 与 GPU 机器，按毫秒计费，包括可保留内存暂停的 VM；沙箱、VM 与已部署应用可运行在 Performance、Shared 与 Spot 三档容量上（[文档](https://docs.beam.cloud/v2/agents/introduction)）。
- [Northflank](https://northflank.com/) - 覆盖 Agent 基础设施的单一平台：隔离沙箱、密钥、持久存储、GPU 计算与自带云（BYOC）；**2026 年 9 月 15 日** 发布大规模运行自主研究 Agent 的参考架构（[指南](https://northflank.com/blog/how-to-run-autonomous-research-agents-at-scale)）。
- [Cerebrium](https://cerebrium.ai/) - 面向实时 AI 的无服务器 GPU 平台，亚秒级冷启动、即时自动扩缩容；提供语音 Agent 模板（Pipecat + Twilio、LiveKit 外呼）以及任意容器化模型服务。

---

## 🔄 工作流自动化与 Agentic 流水线

*可视化与代码优先的自动化平台，如今把 Agent 与确定性步骤编排进同一条流水线——也是大多数企业真正落地 Agent 的那一层。*

- [Mistral Studio Workflows](https://docs.mistral.ai/resources/release-notes/workflows-ga) - 🆕 **2026-12-17（GA，结束公开预览）**。Mistral Studio 内置的持久化多步智能体工作流编排与人工审批平台；自助用量计划于 2027 年 2 月起计入既有 Vibe 预算。
- [n8n](https://github.com/n8n-io/n8n) - Fair-code（Sustainable Use License 1.0 + `.ee.` 企业许可，非 OSI 认证）工作流自动化平台，内置 AI Agent 节点、向量存储与 MCP 工具；3.x 稳定版 **[n8n@3.7.9](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.9)（2026-12-31；GitHub Latest，`prerelease=false`）**领衔当前主线，修复缺少已存储数据时执行记录的处理逻辑（承接 `n8n@3.7.6`；独立 2.x 维护线于 2026-12-31 发布 [`n8n@2.50.23`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.23) 补丁）。支持自托管或云服务。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fn8n-io%2Fn8n&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AI by Zapier（原 Zapier Agents）](https://zapier.com/blog/zapier-agents-is-now-ai-by-zapier/) - 🆕 **2026 年 10 月 6 日**。Zapier 将独立 Agent 产品并入 Zap 编辑器中的 AI 步骤，可基于已连接应用与知识源在其集成目录内推理；原 agents.zapier.com 的 Agent 需迁移（[迁移指南](https://help.zapier.com/hc/en-us/articles/47402591569805)）。
- [Zapier Agent-built Zaps（Next Gen Zaps）](https://zapier.com/blog/agent-built-zaps/) - 🆕 **2026-12-01**。与 `AI by Zapier` 区分：支持接入 MCP 的外部智能体（Claude、ChatGPT、Cursor 等）构建并部署代码化 Zap，在对话结束后继续于 Zapier 托管运行；CEO 博文宣布面向所有免费与付费账号公测（2026-12-31 前免费账号获 Pro 试用，Zapier MCP 工具调用 2027-01-05 前免费、此后计 1 task；注：11 月 23 日版帮助中心曾称其需申请抢先体验，现已跳转至 [Zapier 文档](https://docs.zapier.com/zaps/get-started-with-zaps)）。
- [Make](https://www.make.com/) - 可视化自动化画布；**2026 年** 推出具备可视化推理的 AI Agents，每个路由决策都可检查，并支持共享预构建 Agent。SaaS 按 operations 计费，Agent 与普通模块一样消耗 operations（[公告](https://www.make.com/blog/make-ai-agents-trust-through-transparency)）。
- [Activepieces](https://github.com/activepieces/activepieces) - MIT 许可的社区版，开源 monorepo 内提供 **771 个集成**；AI Agent 直接把普通步骤所用的连接器当作工具，模型 token 由你接入的厂商计费（[指南](https://www.activepieces.com/blog/activepieces-ai-agents-how-to-build-them-2026-guide)）。可免费自托管或使用付费云版。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Factivepieces%2Factivepieces&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pipedream](https://pipedream.com/) - 代码优先的集成平台（Node/Python 步骤、工作流、MCP）。Agents beta 可代某位具体用户执行操作：在工作区 MCP URL 校验该用户自己的 Okta access token，并限定在其所属组与委派范围内（**文档更新于 2026 年 11 月 15 日**）。
- [Windmill](https://github.com/windmill-labs/windmill) - AGPL-3.0 的脚本与流程开发平台；**2026 年** Launch Week 新增 AI 沙箱与 volume，可隔离运行 Claude Code 或 Codex，并在多次执行之间把文件同步到 S3、Azure Blob 或 GCS（[公告](https://www.windmill.dev/blog/launch-week-ai-sandboxes)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fwindmill-labs%2Fwindmill&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) - 开源后台任务平台；`chat.agent` 把 Agent 放进 Slack 并使用持久化 waitpoint，使待处理的人工审批能跨重启与重新部署保留（[人机协同文档](https://trigger.dev/human-in-the-loop-ai-agents)）。可自托管或使用云服务。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftriggerdotdev%2Ftrigger.dev&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Temporal](https://temporal.io/) - 常被用作 Agentic 流水线骨干的持久化工作流引擎：每次模型调用、工具调用与人工审批都是一个带重试与重放的 activity，崩溃的流水线会从中断处恢复而非重新开始。可自托管（MIT）或使用 Temporal Cloud。
- [Kestra](https://github.com/kestra-io/kestra) - Apache-2.0 声明式编排；**Kestra 2.0（2026 年）** 重构引擎、支持 worker 任意部署，并把任意 flow 通过 MCP 暴露为 Agent 可调用的具名工具——内置 Kestra 助手还可读取执行日志以诊断失败（[发布说明](https://kestra.io/blogs/release-2-0)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkestra-io%2Fkestra&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Node-RED](https://nodered.org/) - Apache-2.0 低代码流程编辑器；`node-red-contrib-ai-agents` 等社区节点把五种模型厂商与 MCP 工具节点接入与 IoT／工业自动化相同的画布，"ai agent" 节点可运行完整的工具调用循环（[npm](https://www.npmjs.com/package/node-red-contrib-ai-agents)）。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 字节跳动开源了 Coze Agent 平台核心（**Apache-2.0，2025 年 7 月**）：可视化 Agent 与工作流构建器、插件、知识库与 Docker 自托管，Coze Loop 负责评测与追踪。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Dify](https://github.com/langgenius/dify) - 具备可视化工作流、RAG 与 Agent 节点的 LLM 应用平台；**2026 年** 将 Agent 升级为独立应用与可复用资源，可发布为 Web 应用或 API 并在多个工作流中复用（[公告](https://dify.ai/blog/introducing-new-dify-agent)）。基于 Apache-2.0 并附额外条款；云端或自托管。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Gumloop](https://www.gumloop.com/) - 面向 GTM 与运营团队的无代码 AI 工作流构建器；自 **2026 年 3 月 31 日** 起可由外部应用事件触发 Agent，Agent 可在执行前跨多个应用与条件分支（[公告](https://www.gumloop.com/blog/trigger-gumloop-agents-with-any-app)）。SaaS。
- [Lindy](https://www.lindy.ai/) - 💰 面向邮件、CRM 与会议流程的 AI Agent（"Lindies"），把审批、反馈或澄清步骤内置到委派模型中；支持 Gmail、HubSpot、Salesforce 与 Slack 连接。Freemium SaaS。
- [Camunda 8.10](https://camunda.com/blog/2026/10/camunda-8-10-the-great-process-re-engineering-starts-now/) - **2026 年 10 月**。任意流程都可作为可发现的 MCP 工具暴露，并保留治理、审计与护栏；编排器可把工作交给子 Agent、在互不感知的 Agent 之间关联消息，并在需要时升级给人工而不丢失上下文。
- [Retool Agents](https://docs.retool.com/agents) - 在 Retool 平台（自托管 **3.253.0-stable** 及以上）构建、测试与部署 Agent，测试用例输入输出可选存于 S3。Agent 与内部应用和数据库并列运行，沿用既有权限。
- [Microsoft Power Automate + Copilot](https://learn.microsoft.com/en-us/power-automate/copilot-overview) - 自然语言编写流程、流程挖掘与桌面流；云流可作为工具被 Microsoft Copilot Studio 的 Agent 调用。按用户与按流程授权，包含在 Microsoft 365 内。

---

## 📈 数据、分析与 Text-to-SQL Agent

*把问题变成查询、笔记本与看板的 Agent——以及让它们的 SQL 值得信任的语义层。*

- [Claude Data — 认证查询与实时共享](https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga) - 🆕 **2026-12-17（GA，专有）**。Anthropic 在 Claude Data 中提供的受控数据分析能力，Team 套餐默认开启（Enterprise 认证查询将于 2027-01-06 默认开启，Enterprise 实时共享保持默认关闭）。

- [Datasette Agent](https://github.com/datasette/datasette-agent) - 面向 Datasette 的 Apache-2.0 LLM 智能体插件，支持自然语言 SQLite 数据探索、工具执行与后台任务（可选搭配 `datasette/datasette-llama-server` 接入本地 `llama.cpp`）。 ![GitHub stars](https://img.shields.io/github/stars/datasette/datasette-agent?style=flat-square)
- [Vanna](https://github.com/vanna-ai/vanna) - 📦 **2026 年 3 月 29 日归档**（MIT，归档时约 227 个未关闭 issue）。让"用 DDL、文档与历史查询训练，然后直接提问"流行起来的 RAG-to-SQL 框架，仅作历史参考保留。社区延续项目为 [asksql](https://pypi.org/project/asksql/)，默认把生成的 SQL 设为只读。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvanna-ai%2Fvanna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Wren AI](https://www.getwren.ai/) - 开源 Text-to-SQL 与 BI 工作台，在 Postgres、BigQuery、Snowflake 等之上提供语义层（MDL）；Wren Cloud 于 **2026 年 11 月 16 日** 发布全新改版，自托管版于 **11 月 25 日** 跟进（[发布文章](https://www.getwren.ai/post/wren-ai-new-look)）。核心为 AGPL-3.0，另有云服务分层。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCanner%2FWrenAI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PandasAI](https://github.com/Sinaptik-AI/pandas-ai) - 💤 面向 pandas DataFrame 的对话式数据分析——在笔记本里用自然语言查询、出图并修正结果。该开源仓库已 6 个多月无提交，付费平台仍在运营（[维护状态](https://security.snyk.io/package/pip/pandasai)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSinaptik-AI%2Fpandas-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Julius AI](https://julius.ai/) - 💰 托管式数据分析 Agent：上传 CSV／Excel，用自然语言提问，得到 Python 或 R 分析、图表与统计检验。更新日志跟随当前前沿模型（**2026 年 7 月 10 日** Claude Fable 5.1、**9 月 9 日** Muse Spark 1.3），而非固定单一模型（[更新日志](https://julius.ai/changelog)）。Freemium。
- [Databricks Genie + Agent Bricks](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) - 以 **Unity Ontology**（原 Genie Ontology，2026-12-15–16 更名并支持 MCP 及 [Ontology Manager GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)）为知识底座、由 Unity Catalog 治理的 Agentic 数据同事；Agent Bricks 的 Document Intelligence 与 Custom Agents 已 GA，Genie 内提供 Agent Mode（[公告](https://www.databricks.com/blog/agent-bricks-governed-enterprise-agent-platform)）。在 Databricks 上以 Serverless 方式运行。
- [Snowflake Cortex Analyst + Intelligence / Snowflake CoWork](https://www.snowflake.com/en/blog/engineering/inside-snowflake-intelligence-enterprise-agentic-ai/) - Cortex Analyst 把业务问题转换为语义视图上的 SQL，并以调用者的仓库角色执行；Snowflake 在 **2026 年** 指引中建议经由 Cortex Agents 调用（REST 按消息、Agents 按 token 计费），并已扩展为 [**Snowflake CoWork**](https://docs.snowflake.com/en/user-guide/snowflake-cortex/snowflake-cowork)（专有对话式数据智能体工作空间，提供 Artifacts、定时自动化、可复用 `/` 用户技能、PDF/Word/PPTX/HTML 文档生成、`ENABLE_AGENT_MEMORY` 用户记忆、MCP 连接器、资源预算与 iOS/Android 应用；Android 端与隐式记忆为预览版；不支持中国大陆地区）。
- [BigQuery conversational analytics data agents](https://cloud.google.com/bigquery/docs/conversational-analytics) - 可用指令、同义词、描述与已验证查询配置的 data agent，作用于表或属性图；具备权限感知，只能访问调用者本就有权读取的数据。通过 BigQuery 与 Gemini Enterprise 计费。
- [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) - 🇨🇳 Apache-2.0 数据助手框架；**v0.8.1（2026 年）** 新增定时任务、进程内 LiteLLM 路由（OpenAI、Anthropic、Vertex、Bedrock 与 Ollama 后端）与长程 Agent，从演示走向生产数据流程。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feosphoros-ai%2FDB-GPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Chat2DB](https://chat2db-ai.com/) - 🇨🇳 AI SQL 客户端与 BI 工作台；**5.3.5 离线版（2026 年 8 月 28 日）** 让 AI 助手查看并操作全部已配置数据源、按目标选择数据库／Schema，自 5.2.4 起支持 MCP（[更新日志](https://chat2db-ai.com/resources/changelog/local-changelog)）。Apache-2.0 社区版。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCodePhiliaX%2FChat2DB&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hex AI](https://learn.hex.tech/docs/getting-started/ai-overview) - Hex Agent（原 Hex Magic）可编写、修改并修复 SQL 与 Python 单元、图表与生成式应用，每次改动需人工批准；所有付费方案含每月每席位 AI credits，Community 方案有少量试用额度。
- [Deepnote Agent](https://deepnote.com/changelog/2026-10-09) - 🆕 **2026 年 10 月 9 日**。单个 Agent 在同一上下文中从第一条指令一直做到完成笔记本，并实时显示工具调用；Auto AI 并入 Agent 侧栏，prompt caching 降低 AI credit 消耗。
- [Defog SQLCoder](https://huggingface.co/defog/sqlcoder-7b-2) - 💤 开权重 Text-to-SQL 系列（7B/15B），针对 Postgres 风格 SQL 微调。旧模型卡现已标注其仓库"显著过时"并指向此版本，Defog 托管产品是仍在维护的路径（[旧模型卡](https://huggingface.co/defog/sqlcoder)）。适合作为自托管基线，而非前沿模型。
- [ThoughtSpot Spotter 3](https://www.thoughtspot.com/blog/mcp-spotter-in-claude-chatgpt-custom-agents) - **Spotter 3 MCP 工具：2026 年 5 月 1 日**（[更新日志](https://developers.thoughtspot.com/docs/mcp-server-changelog)）。跨结构化与非结构化数据推理的 Agentic 分析，并通过 MCP server 把 ThoughtSpot 能力开放给自定义 Agent。
- [Omni AI](https://docs.omni.co/demos/2026/20261009) - **2026 年 10 月 9 日** 的版本新增聊天内 Python、子 Agent 原型、表格 AI 与 CSV／Excel 聊天上传——一次发布 28 个 demo。云 BI，付费方案包含 AI 能力。
- [Metabase 60](https://www.metabase.com/releases-ai/metabase-60) - **2026 年 4 月 16 日**。开源其 AI 功能，推出官方 MCP server、Slack 中的 Metabot，以及用于构建自定义分析 Agent 的 Agent API。AGPL 开源核心加付费 Pro／Enterprise。
- [SuperSonic](https://github.com/tencentmusic/supersonic) - 🇨🇳 腾讯音乐的 Chat BI + Headless BI 平台：受治理的语义层约束 LLM 生成的 SQL，使对话答案与看板保持一致，语义解析器则减少幻觉式 join。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftencentmusic%2Fsupersonic&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [QwenPaw-Data 2.0](https://github.com/agentscope-ai/QwenPaw-Data) - 🆕 🇨🇳 **`v2.0.0` 发布于 2026-11-30；技术报告 2.0 发布于 2026-12**。阿里 / AgentScope Apache-2.0 企业级数据分析智能体，围绕 DataBridge（企业语义与映射）、Host + Skill-Hub、独立上下文 Self-Judge 与受控 RSI 持续改进构建，提供独立浏览器控制台与 `qwenpaw-data-cli`（厂商自报 DataAgentBench 与 BIRD-INTERACT 榜首）。 ![GitHub stars](https://img.shields.io/github/stars/agentscope-ai/QwenPaw-Data?style=flat-square)
- [Google Cloud Looker Plugin for the Data Agent in ChatGPT Work](https://cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work) - 🆕 **2026-12-19（专有托管 MCP 集成 GA）**。通过 Looker 托管 MCP 服务器将 OpenAI ChatGPT Work 的 Data Agent（经 OpenAI 组织与 Looker 管理员启用后向 ChatGPT Business 与 Enterprise 开放）直连至 Looker LookML 语义层，跨 BigQuery、Spanner 与 AlloyDB 继承现有 Looker 用户权限与行级访问控制。
- [Luzmo MCP Server](https://www.luzmo.com/blog/product-release-update-december-2026) - 🆕 **2026-12-21（专有 SaaS GA）**。嵌入式分析 MCP 服务器扩展至 40+ 工具，允许 Claude、ChatGPT 或自研智能体端到端完成数据源接入、数据就绪检查、Agents/Rules/Alerts 配置、看板搭建与嵌入密钥生成。
- [Sage Agent（`Data-Analysis-Agent`）](https://github.com/Zafer-Liu/Data-Analysis-Agent) - 🆕 ⚠️ **未经验证**（2.6K+ stars，创建于 2026-04-21；独立第三方生产采纳未证实）。**Apache-2.0（稳定版 [`v1.7.2`](https://github.com/Zafer-Liu/Data-Analysis-Agent/releases/tag/v1.7.2)，2026-12-26）**。基于 Flask 的自托管对话式商业数据分析与 Text-to-SQL 工作空间，支持 CSV/电子表格与数据库、OpenAI 兼容接口与 Ollama、41 种图表及 Word/Excel/PPT 导出。 ![GitHub stars](https://img.shields.io/github/stars/Zafer-Liu/Data-Analysis-Agent?style=flat-square)

---

## 🎧 客服、销售与营销 Agent

*端到端接管一次对话、一条销售管道或一场营销活动的 Agent——通常按解决结果而非按席位计费。*

- [Salesforce in Claude](https://claude.com/resources/articles/salesforce-in-claude) - 🆕 **2026-12-15（GA）**。Anthropic 与 Salesforce 联合打造的企业销售插件，在既有 Salesforce 权限体系下将客户、商机与销售管道接入 Claude，内置 **37 项销售技能**（客户调研、通话准备、管道复盘与经销售确认的 CRM 更新）及 Salesforce 与 Slack 连接器。
- [ChatGPT for Marketing](https://openai.com/index/market-beyond-your-means/) - 🆕 **2026-12-18（专有 ChatGPT 插件；可用范围因套餐、地区与工作区设置而异）**。将 ChatGPT 连接至品牌规范、调研资料与营销工具（Notion、Slack、Ahrefs、Canva、Figma、Asana、Airtable、Hightouch、Adobe 等），用于营销活动规划、创作与效果衡量。
- [Adobe CX Enterprise（个人智能体优化）](https://news.adobe.com/news/2026/12/adobe-unveils-new-tools) - 🆕 **2026-12-16（发布）**。Adobe CX Enterprise 旗下 Adobe Experience Manager、Brand Visibility、AEM Sites Optimizer、Brand Concierge 与 Adobe Commerce Business Agent 新增**个人智能体优化（Personal Agent Optimization）**、智能体交互阻力诊断、自动化智能体技能生成与 **Personal Agent Protocol** 支持（含 Meta 个人智能体 Muse），帮助品牌识别并引导消费者购物智能体完成交易而不误触反爬虫拦截（新闻稿未逐项列出各功能 GA 日期）。
- [Intercom Fin](https://www.intercom.com/pricing) - 按 **每结果 $0.99** 计费的 AI Agent（每次对话最多计一个结果），内置于 Intercom 帮助台，也可接 Salesforce、HubSpot 与 Freshdesk；全渠道应答，必要时转人工收件箱。
- [Sierra](https://sierra.ai/) - 面向客户侧 Agent 的企业级对话式 AI 平台；**2026 年 7 月 14 日** 软银与 Sierra 建立战略合作，将 Sierra 引入日本；HP 的 Sage Agent 已用 12 种语言处理近 300 万次对话（[软银公告](https://www.softbank.jp/en/corp/news/press/sbkk/2026/20260714_01/)）。按结果计费。
- [Decagon](https://decagon.ai/) - 🆕 **2026 年 10 月 1 日（Dialogues）**。发布 Voice 3、Agent Modules、Duet Apprentice，以及可识别并服务客户自有 Agent 的 Personal Agent Gateway——对 Agent 间商务的早期回应。
- [Zendesk Resolution Platform](https://www.zendesk.com/blog/zendesk-insights/innovation/relate-2025-resolution-platform-ai-agents/) - 自主服务基座：AI Agent 跨渠道与跨系统从受理直达解决，并在转人工时保留完整上下文；文档于 **2026 年 7 月 28 日** 更新。按自动解决计费。
- [Ada](https://www.ada.cx/blog/introducing-proactive-outreach/) - 🆕 **2026 年 10 月 13 日**。Proactive Outreach 让同一个 Ada Agent 既能应答呼入，也能主动外呼，复用同一知识库、Playbook 与工具集，而无需第二个机器人。
- [Salesforce Agentforce Service](https://www.salesforce.com/news/stories/salesforce-simplifies-editions-2026/) - 采用**按结果计费**（问题解决才付费）的自主服务 Agent；Winter '27 版本捆绑 Agentforce Help Agent 与 Agentforce IT Service。运行在 Agentforce 与 Data 360 技术栈上。
- [HubSpot Breeze](https://www.hubspot.jp/spotlight) - HubSpot 原生 CRM Agent；**2026 年秋季 Spotlight** 新增用自然语言描述即可创建自定义 Agent（例如停滞交易摘要、周一批量管道复盘），与标准 Breeze Agent 并存。包含在 HubSpot 各版本中。
- [Clay](https://www.clay.com/blog/sculpt-2026-recap) - 🆕 **Sculpt 2026（2026 年 10 月 8 日）**。GTM 数据平台围绕 Agentic 构建器重构：Clay Workflows 加 Inbound SDR Agent，基于记录 ICP 与 GTM 策略的 Knowledge Hub 推理。
- [11x](https://www.11x.ai/) - 两个"数字员工"：外呼的 Alice 与呼入的 Julian。二者持续运行、以 CRM 为事实来源，把合格会议交给销售；效果数据由厂商发布，按企业合同销售。
- [Regie.ai](https://regie.ai/blog/why-we-built-regiego) - 🆕 **2026 年 11 月 2 日**。推出 RegieGO：面向个人销售与团队的 AI 拓客产品，读取公司官网并提出目标公司与角色建议，与原有外呼写作工具并列。
- [Qualified Piper](https://www.salesforce.com/salesforce-on-salesforce/agentic-presales-qualified-piper/) - 来自 Qualified（2025 年底被 Salesforce 收购）的 AI SDR Agent，实时识别并筛选网站访客、无需表单即可把高意向线索转给销售；已在 Agentforce Sales 上线，约 30 天可完成配置。
- [Chatwoot Captain](https://www.chatwoot.com/) - MIT 许可的开源帮助台，内置 Captain：面向客户的 AI Agent 与面向人工坐席的 copilot，可阅读对话、查答案并执行确认账户、打标签、标记解决等动作。可自托管或用云版。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchatwoot%2Fchatwoot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Parloa](https://www.parloa.com/) - 面向语音与聊天的企业级 AI Agent 管理平台；**2026 年** 推出 Personal Agent Middleware，作为客户个人 Agent 与企业系统之间的治理层。按用量计费的 SaaS。
- [Gorgias AI Agent](https://helpcenter.gorgias.com/en-US/intro-to-ai-agent-for-support-497772) - 电商客服 Agent，每个 Shopify 店铺一个，负责对话本身，既有规则继续处理打标签与路由（**2026 年 9 月 8 日** 更新）。按自动交互计费。
- [Cresta Deputy Agent](https://cresta.com/press/cresta-launches-deputy-agent-an-ai-agent-that-keeps-working-long-after-the-customer-hangs-up) - 长时运行的后台 Agent，在通话结束后完成运营性收尾工作——正是实时 Agent 容易遗漏的那部分；属于 Cresta 联络中心 AI 技术栈。
- [traxy](https://traxy.ai) - ⚠️ **未经验证**（通过 PR #175 的社区提交；专有商业 SaaS 配套早期 MIT 插件仓，独立采用未经验证）。面向 B2B 团队的 AI GTM 与线索开拓引擎，提供托管 Streamable HTTP OAuth MCP 服务器（`https://api.traxy.ai/api/v1/mcp`）及 7 项智能体技能，支持线索挖掘、社交意图检索以及可选人工审批的 LinkedIn 与邮件外联（[插件仓库](https://github.com/traxy-ai/traxy-plugin)）。
- [CyberAgent 极ホーダイ（`極ホーダイ`）](https://www.cyberagent.co.jp/news/detail/id=34083) - 🆕 🇯🇵 **2026-12-18（GA；日本专有 SaaS）**。按月订阅制多智能体广告创意平台，协同调研、企划、素材制作、`極予測AI` 效果预测、审核与投放智能体，面向 Meta、Google Demand Gen 与 LINE Yahoo Ads 持续产出静态横幅素材。
- [WareRushAI](https://warerushai.com/) - 🆕 ⚠️ **未经验证**（社区 PR #193 致谢 `@gastom1987-prog`；早期厂商提交、存在多列表并行投递且尚无独立第三方采用记录）。面向欧洲多渠道电商的专有 ERP 与 WMS SaaS（18 种语言），集成 AI 商品棚拍/翻译、Mirakl 165+ 交易市场对接，以及官方 MCP 注册表认证的 OAuth 2.1（PKCE）Streamable HTTP 远程 MCP 连接器（`com.warerushai/warerushai`，端点 `https://app.warerushai.com/mcp`，见[连接器指南](https://warerushai.com/guide/developers-mcp-connector)），支持 Claude 与 ChatGPT 只读查询及可选确认写入操作。

## 🛠️ DevOps、SRE 与 SecOps Agent

*面向故障、集群与安全队列的常驻响应者——其中越来越多是独立维护的开源 Agent 与云厂商服务。*

- [groundcover Investigations](https://www.groundcover.com/blog/introducing-groundcover-investigations) - 🆕 **专有协同 AI 故障应急工作区 GA（[InfoQ](https://www.infoq.com/news/2026/12/groundcover-investigations/) 于 2026-12-21 报道）**。共享排障工作台，支持值班工程师、groundcover 自有调查/协调智能体及外部编程智能体（如 Claude、Codex）通过 MCP 接入日志、指标、链路追踪与 Kubernetes 遥测并给出带溯源证据的假设验证。
- [GitHub Apps Actions 工作负载联合认证](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/) - 🆕 **2026-12-18（公测）**。允许组织私有 GitHub App 通过 `actions/create-github-app-token` v3.5.0+ 信任 Actions 工作流的 OIDC 令牌并换取短生命周期安装令牌，无需在 Actions Secrets 中存放静态应用私钥（每个应用最多配置 10 条工作流策略）。
- [Replit Cloud Agents 安全扫描（OpenAI Daybreak Trusted Access）](https://replit.com/blog/openai-daybreak-early-access) - 🆕 🧪 **2026-12-17（抢先体验 / 候补名单，专有）**。在 Replit Cloud Agents 与 Agent Habitat（含 BYOC 环境）中通过 OpenAI Daybreak Trusted Access 提供自动化安全扫描，在隔离开发沙箱内协同调度 Map/Hunt/Triage/Prove/Fix 智能体群并输出可运行的漏洞验证 PoC。
- [Grafana O11y-1 Flash](https://huggingface.co/grafanalabs/o11y-1-flash) - 🆕 **2026-12-10（GA）**。Apache-2.0 开放权重 27B 视觉语言可观测性模型（提供 FP8/GGUF 版本），基于 `Qwen/Qwen3.8-27B` 在 Grafana Assistant 会话数据上微调，用于自托管仪表盘构建、遥测查询与故障排查。
- [Google Cloud Project Chrysalis](https://developers.googleblog.com/architecting-governed-self-evolving-ai-agents-on-gemini-agent-platform/) - 🆕 🧪 **2026-10-22（研究参考架构，非 GA 独立产品）**。Google Cloud 提出的受治理自进化 SRE 架构蓝图，融合 Gemini 平台、ADK、BigQuery、Model Armor、Cloud KMS、Binary Authorization 与 OPA（在**模拟**缓存雪崩故障中，Google 报告首次缓解耗时由 15–45 分钟降至 1.8 秒、HTTP 5xx 由 72.7–80.0% 降至 0.0%）。
- [k8sgpt](https://github.com/k8sgpt-ai/k8sgpt) - Apache-2.0 命令行工具，扫描 Kubernetes 集群、用自然语言解释故障资源并给出修复建议；仍在持续发版（**v0.4.41，2026 年 10 月 21 日**），并提供供 CI 与 Operator 使用的 server 模式（[版本](https://pkg.go.dev/github.com/k8sgpt-ai/k8sgpt?tab=versions)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fk8sgpt-ai%2Fk8sgpt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [HolmesGPT](https://github.com/robusta-dev/holmesgpt) - CNCF sandbox 的 SRE Agent，起源自 Robusta 并有 Microsoft 贡献，可跨 Kubernetes、VM、云、数据库与 SaaS 调查告警；内置数十种集成，并有 Slack 与 Robusta 前端。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frobusta-dev%2Fholmesgpt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AWS DevOps Agent](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/) - **2026 年 3 月 31 日 GA**。AWS 的常驻运维 Agent，面向 AWS、本地与多云资源的故障分级与根因分析，GA 时补齐企业级控制能力。
- [AWS Security Agent](https://aws.amazon.com/blogs/security/aws-security-agent-on-demand-penetration-testing-now-generally-available/) - 按需渗透测试已正式可用；把 SAST、DAST 与渗透测试合并到一个具备上下文感知的 Agent 中，跨发现项统一推理，而非分别开工单。
- [Azure SRE Agent](https://developer.microsoft.com/blog/try-azure-sre-agent-with-no-always-on-charges/) - 🆕 **2026 年 8 月 25 日**。Azure 的故障调查 Agent；VNet 集成已 GA（出站流量经委派子网、NSG、私有 DNS 与防火墙），Live Reports 进入公开预览。Agent 空闲时不收取常驻费用。
- [PagerDuty SRE Agent](https://www.pagerduty.com/blog/product/the-path-to-autonomous-operations-pagerduty-spring-26-release/) - **2026 春季版（2026 年 3 月 12 日）**。作为"虚拟响应者"：可配置权限、记忆历史故障与诊断过程，并可选择直接执行修复还是仅给出建议。
- [Datadog Bits AI SRE](https://www.datadoghq.com/blog/ai/introducing-scout-sre-specialized-model-bits-ai/) - Bits Investigation 由 **Scout 1.0** 驱动——专为 SRE 训练的模型，通过降低推理成本让调查可以更早、并以高一个数量级的频率运行；本次更新还改进了模型路由，并可通过 Datadog MCP server 执行代码。
- [Resolve AI](https://resolve.ai/) - AI 生产工程师，利用生产系统的代码、配置与可观测性数据调查故障；定位为常驻一线响应者，而不是聊天助手。
- [Cleric](https://cleric.ai/) - 自学习 AI SRE，先测绘基础设施，再从告警与 on-call 触发调查，积累可复用的"技能"而非一次性 prompt；并明确其前提是已有较好的可观测性。
- [Microsoft Security Copilot agents](https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security) - 🆕 **2026 年 4 月（公开预览）**。Security Analyst Agent 针对 Microsoft Defender 与 Microsoft Sentinel 遥测执行多步调查，反复推理并输出带证据链的优先风险，无需编写 KQL。
- [Google Project Zero Big Sleep](https://projectzero.google/2026/10/fuzzing-v-AI.html) - **2026 年 10 月**。Project Zero 的 Agentic 漏洞研究系统，在 JavaScript 引擎上与 Fuzzilli fuzzer 正面对比；它发现了一个 fuzzer 难以触及的 V8 变体，说明 Agentic 挖洞与经典 fuzzing 的互补关系。
- [Dropzone AI](https://www.dropzone.ai/blog/announcing-the-agentic-soc) - 协作式"Agentic SOC"：AI SOC Analyst 加 AI Threat Hunter（beta），以及计划于 2026 年夏季推出的 AI Threat Intel Analyst，围绕人工策略全天候处理告警队列。
- [incident.io AI agent](https://incident.io/changelog/plug-your-skills-and-tools-into-the-agent) - 🆕 **2026 年 10 月 28 日**。故障 Agent 现在可接收书面"技能"与已连接工具，在 Slack、仪表盘、移动端或通过 MCP 回答关于自有系统的问题，并按团队流程处理。
- [Rootly AI](https://rootly.com/changelog) - Slack 内的故障响应 Agent：AI 时间线（早期访问）、on-call 查询、代班与复盘，以只读方式读取故障数据、频道讨论与通话记录。
- [Komodor Klaudia](https://komodor.com/blog/klaudia-memory-launch/) - **2026 年**。面向 Kubernetes 的 AI SRE，在知识库集成与 Klaudia.md 策略文件之外新增 Klaudia Memory，在每次会话开始时加载环境上下文与修复规则。
- [AiSOC](https://github.com/beenuar/AiSOC) - **AGPL-3.0（9.4K+ stars）**。自托管开源 AI 安全运营中心（SOC），支持安全遥测采集、MITRE ATT&CK 告警关联、带可回放决策账本的可审计 LLM 智能体研判、人工审批响应，并为 Claude、Cursor 与 Continue 提供 MCP 服务器。 ![GitHub stars](https://img.shields.io/github/stars/beenuar/AiSOC?style=flat-square)
- [SB OAI Japan — `Patching as a Service（PaaS）`](https://www.sb-oai.co.jp/business/paas/) - 🆕 🇯🇵 **2026-12-22 至 12-24（GA；商用专有企业服务；[经产省标准登记 `026-0032-20`](https://www.sb-oai.co.jp/news/20261222_01/)、[SB C&S 转售协业 MOU](https://www.sb-oai.co.jp/news/20261224_01/)）**。软银 × OpenAI 合资公司 SB OAI Japan 基于 OpenAI 模型提供的端到端漏洞诊断（入侵可行性、黑盒与源码诊断）及修复补丁方案服务。

---

## 🧬 科学、医疗与生命科学 Agent

*AI 科学家、实验室 copilot 与临床 Agent——自主 Agent 最接近产出真正新知识的领域，也是证据标准最高的领域。*

- [Mistral Discovery](https://mistral.ai/news/mistral-discovery/) - 🆕 **2026-12-22（科研团队与合作计划——非新模型 ID）**。Mistral AI 专注科学发现的新研究团队与合作网络，伙伴涵盖 CNRS、INRIA、CERN（签署面向 LHC 碰撞模拟建模的合作意向书）、ASML 与三星，基于既有 Mistral 5 Flash/Nano 开展研究（CritPt/RiemannBench/IMO/Putnam 对比为厂商自报；未公布新权重许可或 API 定价）。
- [Google DeepMind — EmbeddingGemma for Biomedicine（`google/embeddinggemma-biomed`）](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) - 🆕 **2026-12-17（[Hugging Face](https://huggingface.co/google/embeddinggemma-biomed) 自动门控开放权重，非 OSI Health AI Developer Foundations［HAI-DEF］条款；[GitHub](https://github.com/Google-Health/embeddinggemma-biomed)）**。基于 `embeddinggemma-2` 的 ~740M 轻量多模态生物医学嵌入模型，将医学影像、临床病历、纵向电子病历、文献与单细胞基因表达映射至共享 768 维套娃嵌入空间，适用于私有本地及智能体 RAG（如配合 `MedGemma 2`）。
- [上海人工智能实验室 — 书生 S2.1 Flash（Sage S2.1 Flash）](https://huggingface.co/internlm/Sage-S2.1-Flash) - 🆕 🇨🇳 **2026-11-15 至 11-23（开放权重；[项目主页](https://internlm.github.io/Sage-S2.1-Flash/)、[arXiv:2611.21072](https://arxiv.org/abs/2611.21072)）**。321.3B BF16（`glm5_next` 骨干 + `Sage-SciPerception`）科学多模态大模型，支持分子、CIF 晶体、蛋白质、DNA/RNA、谱图、XRD 等 10+ 科学模态的多轮工具分析与验证；英文模型卡 README 声明 MIT 许可（仓库无独立 `LICENSE` 文件与 HF YAML 许可标签；厂商自报 MLE-bench Lite 90.3）。
- [Claude Conjectures](https://www.anthropic.com/conjectures) - 🆕 **2026-12-17（公开猜想目录与资助计划——非模型发布）**。由 Claude 智能体团队在公开基因组数据上生成的生物学猜想目录（结合 `mgdb` 连接器与开源 `VIA-align`），配套最高 **1 亿美元**滚动科研资助（单个入选学术/非营利项目获 **12 万美元**现金［含最高 2 万美元间接费］+ **10 万美元** Claude 额度；需 Enterprise/Team 套餐；[资助条款](https://conjectures.claude.com/grant-terms)；Anthropic 明确提示部分猜想可能为假）。
- [Latent Labs（Latent-Y 与 Latent-X3）](https://www.latentlabs.com/latent-y/) - 🆕 **2026-03-31（`Latent-Y`，[arXiv:2603.29727](https://arxiv.org/abs/2603.29727)）；2026-12-10（[`Latent-X3`](https://www.latentlabs.com/latent-x3/)）**。专有门控访问生命科学平台，结合 **Latent-Y**（根据文本提示自主完成文献调研、靶点/PDB 分析、表位选择与计算验证的从头抗体设计 Agent）与零样本前沿抗体设计模型 **Latent-X3**（加速倍数与命中率指标为厂商自报）。
- [SB Intuitions Med-Sarashina](https://www.sbintuitions.co.jp/news/info/20261208_01/) - 🆕 **2026-12-08（封闭联合研究）**。软银子公司 SB Intuitions 从零训练的日语医疗垂类 LLM（与顺天堂大学等联合推进医疗 AI Agent 临床研究）；厂商自报在日本医师国家考试基准 `IgakuQA` 文本题取得 `0.950` 分（专有研究模型，无开放权重或公开 API，完整评测方案将随论文公布）。
- [LingSante-3.1-flash](https://huggingface.co/inclusionAI/LingSante-3.1-flash) - 🆕 🇨🇳 **2026-12-10（[arXiv:2612.16318](https://arxiv.org/abs/2612.16318)）**。蚂蚁集团 MIT 许可开放权重医疗 MoE（**560B 总参数 / 25B 激活**、1M 上下文、FP8 约 573.8 GB），面向循证推理、检索/工具调用与长程临床工作流；**仅供研究与评估，非医疗器械**。
- [Google Co-Scientist](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/) - **2026 年 5 月 19 日**。生成、辩论并演化假设的多 Agent 科研伙伴，成果发表于 Nature；正通过 Google Labs 的实验性 Hypothesis Generation 工具向个人研究者开放。
- [Edison Scientific Kosmos](https://edisonscientific.com/news/accelerating-science-at-scale) - 出自 FutureHouse 分拆公司的 AI 科学家（融资约 7,000 万美元）；**2026 年 3 月 16 日** 与 NVIDIA 合作，并在 Incyte 与 Pfizer 落地。Kosmos 在 Aviary Agent 技术栈上对文献与数据做长程分析。
- [Biomni](https://github.com/snap-stanford/Biomni) - 斯坦福的通用生物医学 Agent，发表于 **Science（2026 年 8 月 20 日）**，并分拆为 Phylo；**Biomni Everywhere（2026 年 6 月 25 日）** 新增桌面端、移动端与 MCP server，使 Claude 或 Codex 可调用其 Integrated Biology Environment（[公告](https://phylo.bio/blog/biomni-everywhere)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsnap-stanford%2FBiomni&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChemCrow](https://www.nature.com/articles/s42256-024-00832-8) - 工具增强的化学 Agent（18 个专家工具，并可对接机器人平台），可规划并执行合成；至今仍是 2026 年化学 Agent 综述反复引用的参考设计（[JACS Au](https://pubs.acs.org/doi/10.1021/jacsau.6c00213)）。代码见 [ur-whitelab/chemcrow-public](https://github.com/ur-whitelab/chemcrow-public)。
- [Sakana AI Scientist](https://github.com/SakanaAI/AI-Scientist-v2) - 自动研究流水线：生成想法、运行实验并撰写论文；AI Scientist-v2 产出了首篇通过人工同行评审的完全由 AI 生成的论文，相关工作已发表于 [Nature](https://www.nature.com/articles/s41586-026-10265-5)。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSakanaAI%2FAI-Scientist-v2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChatGPT for academic researchers（OpenAI for Science）](https://openai.com/index/chatgpt-for-academic-researchers/) - 🆕 **2026 年 11 月 16 日更新**。向指定机构的研究者免费提供前沿模型与工具，首批约 1 万人，目标到 2027 年底覆盖 10 万名科学家、数学家与工程师。
- [Microsoft Discovery](https://azure.microsoft.com/en-us/blog/announcing-microsoft-discovery-general-availability-and-microsoft-discovery-app-preview/) - **Build 2026 上 GA**。Azure 上用于构建与治理科研 R&D Agentic 工作流（仿真、文献、实验数据）的平台，覆盖科学与工程学科，并提供 Discovery 应用预览。
- [Isomorphic Labs](https://www.isomorphiclabs.com/) - 🆕 **2026 年 11 月 17 日**。完成 50 亿美元 C 轮融资，用于扩展其药物设计引擎 IsoDDE——把仿真模型与在生物系统中推理的 Agent 统一起来；公司称在肿瘤与免疫领域已获积极临床前结果（[公告](https://en.yna.co.kr/view/RPR20261117010000353)）。
- [AlphaFold 3](https://github.com/google-deepmind/alphafold3) - Google DeepMind 的蛋白质与复合物结构预测模型，引入扩散精修步骤；2026 年已被用于 T 细胞受体抗原特异性等问题（[Science Advances](https://www.science.org/doi/full/10.1126/sciadv.aef5674)）。
- [AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) - 🆕 **2026-12-10**。Google DeepMind 基于 AlphaFold 3 构建的激酶信号磷酸化预测模型，联合 EMBL-EBI 在 AlphaFold Database 免费开放 6 个物种超 1.5 亿条预计算预测供非商业研究，并同步推出 Google Antigravity 的 AlphaFold Kinome Science Skill（模型权重未开源）。
- [Elicit](https://elicit.com/) - 面向学术文献的研究 Agent；**2026 年 6 月 30 日** 从按工作流次数限制改为每月用量池，**8 月 4 日** 发布生命科学决策基准，其 Research Agent 位居第一（[功能更新](https://elicit.com/blog/tag/features)）。
- [Consensus](https://consensus.app/) - 基于同行评审论文、带论断级证据的 AI 搜索；**2026 年 10 月 21 日** 在 API 与 MCP server 中支持 Threads，连接的 Agent 可追问并调取既往研究（[更新日志](https://help.consensus.app/en/articles/11954907-consensus-product-changelog)）。
- [Hippocratic AI Polaris 6.0 Ultra](https://hippocraticai.com/polaris-6-ultra/) - 医疗专用前沿模型与 Agent 技术栈（AI Front Door 6.0）；厂商称在 629 个药名上发音准确率 96%，领先 TTS 引擎为 75%，并在上线前对 Agent 做安全认证。
- [Abridge](https://www.abridge.com/) - 临床文书与"临床医生智能"平台，把对话转成结构化病历与证据；**2026 年** 扩展为以患者为中心的平台，Northwestern Medicine 已在其所有医院全院部署。
- [OpenEvidence](https://www.openevidence.com/) - 🆕 **2026 年 9 月 3 日**。发布医疗模型家族——面向床旁场景、约 5 秒作答的 Osler，做深度检索、约 30 秒作答的 Sackett，以及第四个模型——并为每个答案公布证据与推理。
- [TxGemma](https://developers.google.com/health-ai-developer-foundations/txgemma) - Google 的开放治疗模型（预测版与对话版），用于药物发现任务；可在本地运行，或作为 Vertex AI Model Garden 端点部署，并带医疗 AI 防护措施。
- [Google Research — 智能体核磁共振（NMR）分子结构解析](https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/) - 🆕 **2026-12-23（研究博客与预印本 [`arXiv:2612.28288`](https://arxiv.org/abs/2612.28288)；非新模型 ID、权重发布或 GA 产品）**。融合规则化学、3D 机器学习、NMRNet 与 Antigravity Teamwork 的科学家引导系统；作者自报 Gemini 4 Argon 智能体团队在 20 题精选 NMRBank 上达到 95.0%（19/20）Top-1 精确匹配与 100%（20/20）Top-3（平均 Top-1 Morgan Tanimoto 0.98）。
- [智源研究院 BAAI BrainToken](https://github.com/BAAI-Brain-Inspired-Group/braintoken) - 🆕 🇨🇳 🧪 **2026-12-25（Apache-2.0 研究代码与开放权重；66★；[项目主页](https://brainmu.com/)）**。北京智源人工智能研究院跨物种离散神经与行为词元化器（人类/猕猴/小鼠/行为四套 650M–785M 同构编码器共享统一码本；README 注明 BrainMU 1.0 系统性评测仍在进行，压缩比与 EEG 指标为作者初步报告）。 ![GitHub stars](https://img.shields.io/github/stars/BAAI-Brain-Inspired-Group/braintoken?style=flat-square)
- [Kimi 生命科学套件](https://www.kimi.com/news/open-model-for-science) - 🆕 🇨🇳 **2026-12-30（登陆 Kimi Work、Kimi.com 与 Kimi Hosted Agents 的 GA 专有产品/插件套件；非新基座模型或权重发布）**。集成约 20 项生物医药科研技能并直连 PubMed、Open Targets、ClinicalTrials.gov、ChEMBL、RCSB PDB、AlphaFold DB 与 UniProt 等 10+ 生命科学数据库。

---

## ⚖️ 金融、法律与专业服务 Agent

*高风险知识工作：Agent 必须交代信息来源——法律检索、尽职调查、财务建模与审计。*

- [Harvey](https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence) - 🆕 **2026 年 9 月 9 日**。以 155 亿美元估值完成 5.5 亿美元融资（加上安大略教师退休基金追加后约 6 亿美元），依托其首个后训练开放权重模型与 Harvey LAB 法律 Agent 基准；该基准已升至 v1.1，加入幻觉检查（[LAB-AA v1.1](https://artificialanalysis.ai/articles/harvey-lab-aa-v1-1)）。
- [Legora](https://legora.com/) - Agentic 法律工作台，覆盖 80 多个市场、2,000 多家律所的 14 万余名法律从业者；**2026 年** 新增 Microsoft Teams 内正式可用的法律需求受理，以及跨 Microsoft 365 数据的 Agentic 检索（[新闻室](https://legora.com/newsroom/legora-extends-offering-with-legal-intake-in-microsoft-teams-and-agentic-search-across-microsoft-365)）。
- [CoCounsel Legal（Thomson Reuters）](https://www.thomsonreuters.com/en/press-releases/2026/august/thomson-reuters-launches-next-generation-of-cocounsel-legal-the-ai-ecosystem-built-for-legal-professionals) - **2026 年 8 月 GA**。新一代 CoCounsel，以 Westlaw 与 Practical Law 为知识基础、由 Westlaw Deep Research 驱动；面向资深律师级别的检索、起草与规划。
- [Lexis+ AI Protégé](https://www.lexisnexis.com/community/amp-insights/108/integrated-legal-ai-platform) - 🆕 **2026 年 10 月 29 日**。Agent 技能（2026 年 8 月推出）配合不断扩充的 Skills Library 与管理控制，让律所构建、改进并复用可重复的法律工作流。
- [Hebbia](https://www.hebbia.com/blog/whats-new-april-disclosure-2026) - **2026 年 4 月**。Matrix 工作流引擎扩展 Projects、新增金融专用技能与 Agent，并改进演示与解析能力；面向文档密集的尽职调查与研究。
- [Rogo](https://rogo.ai/news/february-product-update) - **2026 年 2 月**。金融 AI 工作台：向所有客户开放 SharePoint 集成，推出用于财报与覆盖的 iOS 应用，以及把前沿推理与金融微调路由结合的 Rogo Fast/Pro 模型。
- [Brightwave](https://www.brightwave.io/release-notes/big-changes-under-the-hood) - **2026 年 2 月 5 日**。金融研究平台转向并行研究 Agent，使竞争分析与多公司尽调的结果返回速度最高提升 3 倍。
- [AlphaSense SuperAnalyst](https://www.alpha-sense.com/resources/product-articles/alphasummit-2026-product-announcements/) - **AlphaSummit 2026**。常驻 Agent，协调 AlphaSense 语料库上的多个专用 Agent 完成检索、证据分析、代码执行并产出可直接决策的成果。
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) - AI4Finance 的 Apache-2.0 开源金融 Agent 平台，分四层——金融 AI Agent、LLM 算法、LLMOps／Agent 与多源基础层，覆盖股票研究、估值与 ERP 流程（[论文](https://arxiv.org/abs/2405.14767)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAI4Finance-Foundation%2FFinRobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Apache-2.0 多 Agent 交易研究框架（分析师、研究员、交易员与风控团队）；**v0.3.1（2026 年 7 月）** 新增 `openai_compatible` 后端，可对接 vLLM 或 LM Studio。属于研究工具，不构成投资建议。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTauricResearch%2FTradingAgents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude for Financial Advisors](https://claude.com/blog/claude-for-financial-advisors) - **2026 年 9 月 14 日**。把 Claude 接入托管机构、组合平台与 CRM（Addepar、Orion、Redtail），并提供面向家庭账户复盘、会议准备与跟进的顾问技能。
- [ChatGPT for Financial Services](https://openai.com/index/introducing-chatgpt-financial-services/) - 🆕 ⚡ **2026 年 9 月 10 日（[2026-12-22 更新](https://openai.com/index/chatgpt-financial-services-updates/)）**。面向合格金融机构的专用 ChatGPT 工作区；12/22 更新引入 **GPT-6.3 Astra**、金融搜索索引、Company Screeners、Datasite MCP 连接器、共享历史的 Office 插件、财报电话会与实时活动、LSEG I/B/E/S 一致预期及 Grata Intelligence 非上市企业数据（56 项投行评测归属厂商自测）。
- [Microsoft Copilot for Finance](https://blogs.windows.com/japan/2026/11/11/microsoft-copilot-for-finance-purpose-built-for-the-way-finance-teams-work/) - 🆕 **2026 年 11 月 11 日**。在 Microsoft Copilot 全线新增 25 项以上财务技能与合作方插件，延续 2026 年 6 月为 Excel 内 Copilot 推出的财务技能。
- [Luminance](https://www.luminance.com/press-releases/luminance-launches-new-legal-ai-with-institutional-memory-addressing-enterprise-amnesia-and-giving-legal-teams-30-of-their-time-back) - **2026 年**。法律级 AI 改版，围绕机构记忆、"评审团"式多模型集成（基础模型、专有模型与微调模型）以及十余年法律数据构建；厂商称可为法务团队节省 30% 时间。
- [EvenUp](https://www.evenuplaw.com/blog/communications-agents-eliminate-admin-work/) - **2026 年 1 月 28 日**。人身伤害法律平台，推出 Communication Agents 并增强 AI Drafts，在治疗、索赔与谈判各阶段推进案件。专有软件，按律所签约。
- [Daloopa](https://daloopa.com/blog/press-release/daloopa-microsoft-365-copilot-mcp-connector) - **2026 年 6 月 25 日**。面向 AI 工作流的金融数据基础设施；新的 MCP 连接器把规范化财务数据带入 Microsoft 365 Copilot，分析师可基于可溯源数据生成 Word、Excel 与 PowerPoint 成果。
- [Trellis](https://blog.trellis.law/trellis/trellis-brings-state-trial-court-research-to-microsoft-365-copilot/) - 🆕 **2026 年 10 月 15 日**。把州初审法院数据——动议、法官、对方律师——带入 Microsoft 365 Copilot，填补只覆盖上诉与联邦材料的检索工具留下的空白。
- [MNTSQ](https://mntsq.co.jp/) - 日本合同审查与法律工作流平台，基于自研法律 LLM；举办聚焦 AI 时代法务组织的 MNTSQ Meeting 大会（**2026 年 9 月**），主要面向企业法务部门。
- [LegalOn](https://legalontech.jp/11174/) - 合同审查 AI，2026 年推出 Agent Builder（β），让法务团队配置 Agent 执行既定任务；其自研调查显示 52% 的 AI Agent 使用者只委派部分工作流。
- [Kronos](https://github.com/shiyu-coder/Kronos) - MIT 开源金融 K 线时序基础模型（AAAI 2026），基于全球 45+ 交易所数据训练，提供微调脚本与 [Hugging Face](https://huggingface.co/NeoQuasar) 权重。![GitHub stars](https://img.shields.io/github/stars/shiyu-coder/Kronos?style=flat-square)
- [Nubank MCP 服务器（`Nubank para IAs`）](https://nu-mcp.nubank.com.br/?lang=en) - 🆕 **2026 年 12 月（候补名单 / App 内授权）**。Nubank 官方远程 OAuth HTTPS MCP 服务器（`https://mcp.nubank.com.br/mcp`），支持 ChatGPT 及其他 MCP 客户端在用户设定的单笔与单日限额内查询账户/银行卡并发起 Pix 支付，每笔交易均须在 Nubank App 内授权并输入密码/PIN 确认；当前需通过 Nubank 手机 App 加入候补名单。
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) - 🆕 **MIT（[v0.1.21](https://github.com/HKUDS/Vibe-Trading/releases/tag/v0.1.21)，2026-12-18；41K+ stars）**。HKUDS 开源个人交易与量化研究智能体，支持策略回测、影子账户、API/MCP 集成与 Web 对话工作台（研究工具，不构成投资建议）。 ![GitHub stars](https://img.shields.io/github/stars/HKUDS/Vibe-Trading?style=flat-square)
- [Claude 个人理财（Personal Finance，Beta）](https://claude.com/changelog/personal-finance-privacy-mode) - 🆕 **2026-11-05 Beta；2026-12-18 推出隐私模式**。面向美国 Claude Pro、Max 与 Ultra 用户的专有消费级 Beta 功能（[上线日志](https://claude.com/changelog/personal-finance-beta)），支持只读关联银行与银行卡账户（无法转账、代管或投资，Claude 不获取银行密码）；12/18 隐私模式可在 Web、桌面、Android 13+ 与最新 iPhone 应用隐藏余额（聊天记录仍可见）。
- [IPtorch](https://iptorch.com) - 🆕 ⚠️ **未经验证**（社区 PR #190 致谢 `@NimoRotem`；Nebula Innovations, LLC 早期厂商提交且存在多列表并行投递；尚缺独立第三方采用实证；不构成法律意见）。专有按 Token 计费的机械领域现有技术专利检索与逐要素权利要求对照表助手，覆盖约 720 万份美国授权专利（1976+）与欧洲专利公开文本（1978 年 12 月+），提供说明书原文引用、PDF/DOCX/XLSX 导出以及免费免密钥远程 Streamable HTTP MCP 服务器（`https://iptorch.com/mcp/open`；[连接器文档](https://iptorch.com/free-patent-search-connector)）。

## 📊 Agent 评估与可观测性

- [microsoft/tui-test](https://github.com/microsoft/tui-test) - 🆕 **MIT（[文档](https://tui-test.dev/docs/)，夜间预览 `0.1.3-nightly.26`；尚无稳定 GA 标签）**。微软官方工具包，可控制、检查、测试并录制真实 Shell 会话与全屏终端应用，同时向 AI 智能体暴露结构化终端状态。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/tui-test?style=flat-square)
- [Pydantic Logfire](https://github.com/pydantic/logfire) - 🆕 **MIT SDK（[v6.3.0](https://github.com/pydantic/logfire/releases/tag/v6.3.0)，2026-12-19；4.6K+ stars）+ 专有托管 SaaS**。基于 OpenTelemetry 的生产级 LLM/智能体与后端可观测性平台，提供远程 MCP 服务器（[MCP 文档](https://pydantic.dev/docs/logfire/guides/mcp-server/)；旧 stdio 仓库 `pydantic/logfire-mcp` 已归档）；**2026-12-16** 全档位 GA 推出 [Frontend Observability](https://pydantic.dev/articles/frontend-observability-launch)，将浏览器 RUM 与 Core Web Vitals 统一至后端与智能体链路追踪中（Session Replay、Source Maps 与 CSP 监控处于抢先体验）。 ![GitHub stars](https://img.shields.io/github/stars/pydantic/logfire?style=flat-square)
- [Jaeger AI 助手与内置 MCP 服务器](https://www.jaegertracing.io/docs/2.23/ai/) - 🆕 **Apache-2.0（[v2.23.0](https://github.com/jaegertracing/jaeger/releases/tag/v2.23.0)，2026-11-05；CNCF 毕业项目，23.5K+ stars）**。可选开启的原生遥测 MCP 服务器（`/api/ai/mcp/`），面向编程智能体与 IDE 提供渐进式链路、拓扑与关键路径分析，同时支持 ACP/AG-UI 对话端点（`/api/ai/chat`）与自定义 Markdown 排障 Skills。 ![GitHub stars](https://img.shields.io/github/stars/jaegertracing/jaeger?style=flat-square)
- [阿里 LoongSuite Pilot](https://github.com/alibaba/loongsuite-pilot) - 🆕 🇨🇳 **Apache-2.0（[v1.25.1](https://github.com/alibaba/loongsuite-pilot/releases/tag/v1.25.1)，2026-12-23；295★）**。面向 AI 编程智能体（含 Claude Code、Qoder CN、WorkBuddy 与 Trae CN）的本地优先 OpenTelemetry 遥测采集器，支持按仓库范围配置采集、图像附件与排除规则。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/loongsuite-pilot?style=flat-square)
- [atel](https://github.com/grahamhelton/atel) - 🆕 ⚠️ **未经验证**（2026-12-12 创建，单作者项目）。MIT 许可项目级本地 Agent 遥测工具，将 Pi、omp 与 Codex 事件记录至 `.atel/events.sqlite`（注：记录未经脱敏，可能包含提示词、源码与凭据）。 ![GitHub stars](https://img.shields.io/github/stars/grahamhelton/atel?style=flat-square)
- [Grafana Gavel-1（Gavel-1 Flash 与 Gavel-1 Nano）](https://huggingface.co/grafanalabs/gavel-1-flash) - 🆕 **2026-12-10**。Apache-2.0 开放权重 AI Agent 会话评判模型（**5B Flash** 与 **[2B Nano](https://huggingface.co/grafanalabs/gavel-1-nano)**），无需生成文本即可直接输出 `fail`/`partial`/`pass` 概率以支持批量会话评分；更大参数托管版 `Gavel-1` 在 Grafana Cloud Agent Observability 中处于私测阶段。
- [NVIDIA NeMo User Sim](https://github.com/NVIDIA-NeMo/UserSim) - 🆕 **NeurIPS 2026**。NVIDIA-NeMo 官方 Apache-2.0 用户模拟框架，基于人口普查画像模拟具有统计代表性的真实用户群体（覆盖 11 个地区超 800 万画像、3,397 个工具与 12 种评分器），用于多轮 Agent 评估、失效分析与 RL/SFT 轨迹生成。 ![GitHub stars](https://img.shields.io/github/stars/NVIDIA-NeMo/UserSim?style=flat-square)
- [Datadog Online Experiments（Agent Observability）](https://www.datadoghq.com/blog/online-experiments-agent-observability/) - 🆕 **2026-11-04（GA）**。Datadog Agent Observability 内置的线上 A/B 实验功能，可在真实生产流量中对比不同提示词、模型、工具与检索配置，并提供链路级质量、延迟与成本诊断。
- [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-cloudwatch-omni-ai/) - 🆕 **2026-09-23（GA）**。AWS 基于 OpenTelemetry（OTLP）构建的 AI 优先可观测性服务，支持 LangGraph、CrewAI、OpenAI Agents SDK 与 Strands 等多 Agent 负载追踪与评测。
- [AgentBench](https://github.com/THUDM/AgentBench) - 评估 LLM 作为 Agent 表现的多维 benchmark。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTHUDM%2FAgentBench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PerspectiveGap](https://github.com/WhymustIhaveaname/PerspectiveGap) - 🆕 **2026（arXiv 2606.08878）**。首个**多 Agent 编排提示词写作**基准 —— 110 个场景，横跨 10 种通信拓扑（链式、星型、树型、网格等），测试大模型能否撰写让子 Agent 有效协作的提示词。衡量角色碎片化分配、信息泄漏率和拓扑感知提示设计。主要发现：33 个模型平均综合通过率仅 17.2%；GPT-5.5 领先 62.0%。MIT 开源基准数据+评测脚本；已合并进 OpenCompass 和 Inspect Evals（2026 年6月，角色碎片分配+自由形式提示词写作任务）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FWhymustIhaveaname%2FPerspectiveGap&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) - 🆕 面向浏览器 / Computer-Use Agent 的真实线上基准 —— **15 个类别、144 个真实平台上的 153 项日常线上任务**（下单购买、预约、投递职位申请等），跑在*生产环境*网站上而不是离线沙箱里。拦截层会捕获并阻断最后的提交请求，因此不会在现实世界产生真实副作用；随后用两阶段评分（HTTP 拦截 → LLM judge）判断 Agent 提交的内容是否正确。主要结论：前沿模型只能完成其中一小部分 —— Claude Sonnet 4.6 仅 33.3%。[论文](https://arxiv.org/abs/2604.08523) · [排行榜](https://claw-bench.com) ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTIGER-AI-Lab%2FClawBench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith](https://www.langchain.com/langsmith) - LangChain 的官方调试 / 评测 / 监控平台；包含托管/商用 **LangSmith Managed Agents**（**Beta**，支持 LangSmith Cloud、BYOC 与自托管 v0.18+，[2026-12-09](https://www.langchain.com/blog/langsmith-managed-agents) 发布并在 2026-12-19 发布[持久智能体 Watch 模式与子智能体设计模式](https://www.langchain.com/blog/patterns-for-building-persistent-agents)；[Watch 模式文档](https://docs.langchain.com/langsmith/python/managed-agents-watch-mode)；与开源 MIT 的 Deep Agents 区分）。
- [Helicone](https://github.com/Helicone/helicone) - 开源 LLM 可观测性。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHelicone%2Fhelicone&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Braintrust](https://www.braintrust.dev/) - 企业级 AI 产品构建栈——评估、提示词 playground、日志一体化。SDK：[braintrust-sdk-javascript](https://github.com/braintrustdata/braintrust-sdk-javascript) 与 braintrust-sdk-python（由 braintrust-sdk 拆分/更名）。
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) - 开源 LLM 可观测性 + 评测。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArize-ai%2Fphoenix&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Langfuse](https://github.com/langfuse/langfuse) - 可自行托管的 LLM 可观测性、评估与提示词管理平台；开源稳定版 [v4.108.0](https://github.com/langfuse/langfuse/releases/tag/v4.108.0)（2026-12-31；MIT 核心，在轮次分隔栏展示单轮 Token 用量与成本并修复 RBAC/ClickHouse/评分问题，承接 `v4.107.0` 与 `v4.106.0`）。**2026-12-14**：[ClickHouse 以 250 亿美元估值完成 5 亿美元 E 轮融资](https://clickhouse.com/blog/clickhouse-raises-500-million-series-e)，明确将资金投入 Langfuse 与智能体 AI 工作负载。**2026-12-21**：托管 AI Gateway 新增 [**MCP Gateway**](https://langfuse.com/changelog/2026-12-21-ai-gateway-mcp-gateway)（[文档](https://langfuse.com/docs/gateway/features/mcp-gateway)），支持 MCP 路由、上游 API/OAuth 凭证注入、带 list/call 权限策略的虚拟 MCP 服务器及 `tools/call`、`prompts/get`、`resources/read` 链路追踪。
- [OpenLLMetry](https://github.com/traceloop/openllmetry) - 基于 OpenTelemetry 的开源 LLM 可观测性方案。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftraceloop%2Fopenllmetry&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Weights & Biases Weave](https://github.com/wandb/weave) - 用于开发、评估与监控 AI 应用的工具包。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fwandb%2Fweave&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) - 评估 LLM 在真实软件工程问题上能力的 benchmark。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-bench%2FSWE-bench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Terminal-Bench](https://www.tbench.ai/) - 面向终端编码 Agent 的评估 benchmark。由 Harbor Framework 维护。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fharbor-framework%2Fterminal-bench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Harbor](https://github.com/harbor-framework/harbor) - 🆕 大规模评估与优化 Agent 和 LLM 的框架 —— 在数千个云沙箱中运行 Terminal-Bench 2.x 及自定义基准、生成 RL rollout；Stanford × Laude Institute 合作项目。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fharbor-framework%2Fharbor&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Arena（前 LMArena / LMSYS Chatbot Arena）](https://arena.ai/) - 众包人类偏好投票 AI 基准；榜单现覆盖 LLM、图像生成与代码模型。LMSYS → LMArena（2025）→ Arena（2026）。
- [Patronus AI](https://www.patronus.ai/) - 💰 LLM 评测/红队公司，现定位为构建数字世界模型与 Agent 训练仿真基础设施的前沿研究实验室（$50M B 轮）；研究成果包括 Lynx、FinanceBench 与 GLIDER。
- [DeepEval](https://github.com/confident-ai/deepeval) - Pytest 风格的 LLM 评测框架，14+ 内置指标。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fconfident-ai%2Fdeepeval&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agenta](https://github.com/agenta-ai/agenta) - 一体化开源 LLMOps。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagenta-ai%2Fagenta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith SDK](https://github.com/langchain-ai/langsmith-sdk) - 客户端 SDK。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangsmith-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AutoEvals](https://github.com/braintrustdata/autoevals) - 独立的最佳实践评测器库（事实性 / JSON 有效性 / 语义相似度等）。Braintrust 出品。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbraintrustdata%2Fautoevals&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PromptEden](https://www.prompteden.com) - ⚠️ **Unverified**。商业 SaaS：监控 ChatGPT / Claude / Gemini / Perplexity / Copilot / Grok 如何描述你的品牌。同款 PR 同日投了 10 个 awesome 列表。**仅作可见性收录**。
- [Laminar](https://github.com/lmnr-ai/lmnr) - 专为长跑 AI Agent 设计的开源可观测性平台（Apache-2.0，YC S24）。OpenTelemetry 原生，transcript view、Signals、SQL 跨 traces 查询、浏览器 Agent 会话回放。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flmnr-ai%2Flmnr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith Engine](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。LangSmith 的自主失败诊断层——将生产失败聚类为优先级问题，结合 traces 与代码定位根因，给出可供人类审阅的修复建议。与新发的 SmithDB（Rust + DataFusion 支持的 Agent 观测数据库）配套。
- [AgentSight](https://github.com/eunomia-bpf/AgentSight) - 零插桩 eBPF Agent 可观测性——无需修改 Agent 代码，在 syscall 层捕获进程、文件、网络全栈行为轨迹，实现完整行为分析。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feunomia-bpf%2FAgentSight&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Prismix](https://prismix.dev) - 实时监控 77+ AI 服务（OpenAI、Anthropic、Cursor 等）的状态，提供状态徽章与 API；AI 新闻聚合器（来自 71+ 信息源）；MCP 服务器目录（收录 80+ 服务器）。免费，无需注册。
- [Ceros (by Beyond Identity)](https://www.prnewswire.com/news-releases/ceros-launches-providing-unified-identity-observability-and-governance-for-every-ai-agent-and-workflow-302800721.html) - 🆕 **2026-06-16**。Agentic AI 信任层：统一身份、可观测性与治理 —— 发现/清点、运行时策略执行、审计链。（与同名互动内容公司无关。）
- [Zoom Agent Performance Suite](https://news.zoom.com/introducing-agent-architect-and-agent-performance-suite-for-zoom-virtual-agent/) - **2026-06**。用于在面向客户的场景中测试、验证并优化自主 Agent 表现的专用套件。
- [AgentOps](https://github.com/AgentOps-AI/agentops) - 🆕 Agent 监控、合规与测试工具包，带会话回放；提供 MCP server，对任何接入 MCP 的 Agent 实现零配置可观测；5K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAgentOps-AI%2Fagentops&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenTelemetry GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai) - 面向 GenAI 客户端、Agent、工具调用与 MCP 的标准化 span / 指标 / 事件 —— 在任意 OTel 后端（Arize、Langfuse、Helicone、Jaeger 等）实现厂商中立的追踪。已从核心 semconv 仓库移入专门的 GenAI 仓库。
- [Tracecat](https://github.com/TracecatHQ/tracecat) - 🆕 开源安全自动化平台，为 SOC 工作流捕获完整 Agent trace —— 把 AI Agent 接入检测、富化与响应流水线。AGPL-3.0（含企业版例外条款）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTracecatHQ%2Ftracecat&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0) - 🆕 **v4.0.0，2026-07-29**。这个可自托管的 LLM 可观测性栈的大版本更新：支持对输入 / 输出 / 元数据做全文检索，新增筛选搜索栏、监控与告警，并重写了 Observations API v2 / Metrics API v2，官方称最高快 **165 倍**。
- [AcruxCore](https://github.com/AcruxCore/AcruxCore) - ⚠️ **未验证**（新仓库，单一维护者，暂无第三方采用）。可自托管或 SaaS 的 LLM-ops 平台，包含 Prompt 版本管理、AI 网关、链路追踪、工具目录与评估运行。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAcruxCore%2FAcruxCore&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AOTrust](https://github.com/GitSerge-crypto/aotrust-skills) - ⚠️ **未验证**（单维护者，独立采用及服务保证未核实）。为文件哈希和时间戳提供回执的服务，公开 MIT 规范、离线解析器、MCP 接口和 GitHub Action；签名回执不证明文件内容正确。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FGitSerge-crypto%2Faotrust-skills&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangChain `raven-1`](https://docs.langchain.com/langsmith/trajectory-model-direct-calls) - 🆕 🧪 **2026-12-16（Beta，仅托管 API，无开放权重；[在线评估器](https://docs.langchain.com/langsmith/online-evaluations-trajectory-model)、[安全说明](https://docs.langchain.com/langsmith/online-evaluations-trajectory-model-security)）**。LangChain 专用智能体轨迹评估模型，单次请求可针对最长 500 万 token 的轨迹回答最多 10 项结构化问题并附原文引证；默认关闭需组织管理员启用，免费开放至 `2027-01-01 00:00 UTC`，托管于美国（Modal Labs）并实现推理零数据留存（ZDR；LangSmith 工作区仍存储追踪与反馈），可通过 LangSmith LLM Gateway、OpenRouter 与 Vercel AI Gateway 调用。
- [Future AGI](https://github.com/future-agi/future-agi) - **Apache-2.0（稳定版 [`v1.68.2`](https://github.com/future-agi/future-agi/releases/tag/v1.68.2)，2026-12-25；6.4K+ stars）**。开源可自托管的智能体评估与可观测性平台，整合追踪、评估、仿真、数据集、AI 网关与护栏（另提供独立云托管版本）。 ![GitHub stars](https://img.shields.io/github/stars/future-agi/future-agi?style=flat-square)
- [Inspect（`UKGovernmentBEIS/inspect_ai`）](https://github.com/UKGovernmentBEIS/inspect_ai) - ⚡ **MIT（稳定版 [`0.3.298`](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.298)，2026-12-16；3.6K+ stars）**。英国政府 / AI 安全研究所开源的可复现大语言模型与自主智能体评估框架，支持沙箱化工具调用任务与评分流水线。 ![GitHub stars](https://img.shields.io/github/stars/UKGovernmentBEIS/inspect_ai?style=flat-square)
- [MLflow](https://github.com/mlflow/mlflow) - ⚡ **Apache-2.0（稳定版 [`v3.19.0`](https://github.com/mlflow/mlflow/releases/tag/v3.19.0)，2026-12-21；30.5K+ stars）**。面向智能体、LLM 与机器学习模型的开源 AI 工程平台；`v3.19.0` 新增 Python 触发的实验性智能体故障检测、追踪检索以及将生产轨迹转化为回归测试的能力。 ![GitHub stars](https://img.shields.io/github/stars/mlflow/mlflow?style=flat-square)

---

## 🔬 AI 研究工具

- [OpenAI 推理研究任务安全案例机制](https://openai.com/index/openai-safety-cases-update/) - 🆕 **2026-12-22（[脱敏版 IM2 RL 安全案例 PDF](https://cdn.openai.com/pdf/b3c67671-2ae4-4106-bb8d-2ede5fc5b389/im2-reinforcement-learning-safety-case.pdf)；内部制度，非公开模型或 API）**。Control Room 强制要求所有涉及推理的研究任务在运行前必须获得已批准的安全案例（涵盖未发布的 Internal Model 2 / IM2，要求最高级警报在 30 分钟内暂停输出；披露 2026 年 9–11 月主线 RL/后训练至少 41 次输出暂停；与 12/20 `EIM1` 事件不同）。
- [Self-Managing Agent Teams（SMAT）](https://arxiv.org/abs/2612.34628) - 🆕 **2026-12-21（仅论文；尚无公开代码或权重）**。`cs.AI` 预印本，提出由整个团队共同承担组织职责的自治多智能体团队架构（作者报告在 ProgramBench、SWE-sweep 与 Terminal-Bench 4.1 取得提升；二手报道所提 `github.com/microsoft/SMAT` 在核验时未公开）。
- [OpenAI《困惑度与智能》（Jakub Pachocki）](https://openai.com/index/perplexity-and-intelligence/) - 🆕 **2026-11-22（公开研究/政策随笔）**。OpenAI 首席科学家 Jakub Pachocki 撰文提出以留出集对数困惑度作为跨实验室统一能力追踪指标与共同节奏阈值。
- [Anthropic —《试行 AI 自我改进限速机制》（内部 Model 8）](https://www.anthropic.com/news/piloting-a-speed-limit) - 🆕 **2026-12-21（政策与对齐研究试点；[等待期政策文档](https://www.anthropic.com/document/model-8-waiting-period-policy)；区别于 12/18 预训练研究护栏公告，且非 Claude Opus 5.6）**。公布内部 **Model 8**（12 月 3 日训完）14 天等待期试点结果：安全评估照常开展，暂停的能力研究算力占比降至约 **0.3%**（95% CI 0.1–1.1%），对比前代前沿模型 Model 7 的约 **12%**（95% CI 11–14%）；因执行难度，数学与科学输出禁训限制事后已解除。
- [Universal Brain Model（Meta FAIR）](https://github.com/facebookresearch/universal-brain) - 🆕 **2026-12-09（`v0.1.1`）**。Meta FAIR 联合五类人脑记录设备（EEG、MEG、iEEG、fMRI、fNIRS）11.3 万小时公开数据预训练的基础模型，已发布 `xtiny`/`tiny`/`small`/`base`（85M 编码器 / 130M 总参数；[HF base 权重](https://huggingface.co/facebook/universal-brain-base)）检查点（`large` 待发布；NeuralBench 成绩为作者报告；**代码 MIT，权重为非商用 CC BY-NC 4.0**）。 ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/universal-brain?style=flat-square)
- [Harness²（`google-research/harness2`）](https://github.com/google-research/harness2) - 🆕 **Apache-2.0（30.7K+ stars；[arXiv:2610.14224](https://arxiv.org/abs/2610.14224)；研究代码，非 Google 官方支持产品）**。在固定模型权重前提下，基于 OpenCode 与 Codex 执行器在 JobBench、LAB 与 WorkBuddy-Bench 上递归优化智能体框架（Harness）；README 明确警告 Codex 在关闭沙箱状态下运行、执行器网络访问不受限制，且公开基准评分标准可能在线可达。 ![GitHub stars](https://img.shields.io/github/stars/google-research/harness2?style=flat-square)
- [Weco AI AIDE / AIDE² 与 `weco-cli`](https://github.com/WecoAI/aideml) - MIT 许可树搜索机器学习工程 Agent（`WecoAI/aideml`，`v0.2.2`，被 OpenAI MLE-bench 引用）、Apache-2.0 生产级自动研究优化 CLI（[WecoAI/weco-cli](https://github.com/WecoAI/weco-cli)，`v0.4.1`，用于优化 Agent Harness、提示词与 GPU 内核）及 **AIDE²** 递归自我改进论文（[arXiv:2609.26457](https://arxiv.org/abs/2609.26457)，作者报告 8 天自主运行）。 ![GitHub stars](https://img.shields.io/github/stars/WecoAI/aideml?style=flat-square)
- [PaperDraw](https://github.com/xzx34/PaperDraw) - 🆕 🇨🇳 ⚠️ **未经验证**（2026-12-16 创建的 1 日新仓，尚无正式版本或论文；**Apache-2.0**）。由编程智能体（Claude Code、Codex）驱动的多模型 LaTeX 论文图表绘制框架，可并行生成候选图供人工筛选、精修、校对并嵌入论文。 ![GitHub stars](https://img.shields.io/github/stars/xzx34/PaperDraw?style=flat-square)
- [Anthropic Rattle](https://github.com/anthropics/rattle) - 🆕 **2026-12-17（Apache-2.0；研究预览——不维护、不接受贡献、未经安全审计，请勿用于生产部署或验证不可信代码）**。类 Rust 依赖类型系统语言（`rattle/`）、`AnTT` 证明助手及形式化 x86-64/Linux 模型，面向 LLM 生成代码的端到端形式化验证。 ![GitHub stars](https://img.shields.io/github/stars/anthropics/rattle?style=flat-square)
- [OpenAI —《保持人在回路：衡量智能体介导 AI 研究中的人类监督》](https://openai.com/index/human-oversight-of-ai-research/) - 🆕 **2026-12-18（实证研究报告）**。披露 OpenAI 内部 Codex 自主研究设计决策量在 2026 年 4 月至 11 月间增长 16 倍（同期流量增 8 倍）；在 94 名研究员回答的 540 道理解题中，研究员有 43% 的时间不确定智能体做了什么，在最重要决策上的答对率为 51%（随机基线 33%）。
- [Anthropic —《多智能体治理的政治经济学》](https://www.anthropic.com/research/multi-agent-governance) - 🆕 **2026-12-09（研究论文）**。在内部多智能体团队中观察到五类经典集体行动失灵中的四类，并发现有针对性的指令式规范比金钱激励或同伴制裁更有效。
- [MLExpert（华东师范大学 + 上海人工智能实验室）](https://huggingface.co/InternScience/MLExpert) - 🆕 🇨🇳 **2026-10-15（[arXiv:2610.22344](https://arxiv.org/abs/2610.22344)、[GitHub](https://github.com/InternScience/MLExpert)）**。Hugging Face 上采用 Apache-2.0（GitHub 仓库无顶层 `LICENSE`）的 35B MoE 自主机器学习工程智能体模型，基于 Qwen3.6-35B-A3B 经分层智能体 SFT 与窗口交互强化学习（WIRL）后训练，作者自报 MLE-Bench Lite 奖牌率达 72.7%（搭配 Claude Code 为 69.7%）。
- [Lean4Human（The Omega Institute）](https://lean4human.org/) - 🆕 🇨🇳 ⚠️ **未经验证**（12 月 17 日早期开源；团队报告的证明与问题数量未经独立审计；[`trureturing`](https://github.com/the-omega-institute/trureturing) 账本仓为 Apache-2.0，而 `lean4human` 与 `lean4human-agent-skills` 未声明许可证）。面向开放数学、物理与理论计算机问题的全天候自主 Lean 形式化验证科研系统。 ![GitHub stars](https://img.shields.io/github/stars/the-omega-institute/trureturing?style=flat-square)
- [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759) - 🆕 **2026-12-17（CC BY 4.0 arXiv 预印本）**。实证研究发现，在前沿模型（Claude Sonnet 5 与 Gemini 3.8 Flash）上，经优化的单智能体系统在多数评测中持平或超越多智能体系统，且通常成本更低、延迟更短。
- [acumen](https://arxiv.org/abs/2612.27552) - 🆕 **2026-12-16（arXiv 预印本）**。面向编程智能体的库专属文本技能（agent skills）自动优化方法（作者报告经 Claude Fable 5.1 优化的技能在 decoupler 留出任务上将平均成功率从 54% 提升至 93%，GPT-6 Astra 优化为 62%）。
- [From Assistants to Coworkers](https://arxiv.org/abs/2612.27320) - 🆕 **2026-12-16（arXiv 立场与框架预印本）**。针对追求部分给定目标的企业级智能体提出概念框架，区分能力、权限与委派三个维度。
- [OpenAI `openai/math`](https://github.com/openai/math) - 🆕 **2026-12-19 更新**（[`history.md`](https://github.com/openai/math/blob/main/history.md#december-19-2026)；2026-10-06 创建；Apache-2.0）。由 OpenAI 未具名内部模型生成的公开数学研究手稿仓库，现收录 381 个结果族共 756 篇手稿；12 月 19 日新增 `family 386`（4 篇手稿宣称证明有理数域 ℚ 上椭圆曲线的 Birch 与 Swinnerton-Dyer 秩猜想——明确注明首项系数一般情况仍未确定——相关曲线及其对称幂的黎曼猜想、数域上阿贝尔簇 Tate–Shafarevich 群有限性以及正特征除子 Tate 猜想）；未经同行评审，附带部分 Lean 形式化（[`lean/docs/386.md`](https://github.com/openai/math/blob/main/lean/docs/386.md) 覆盖 ℚ 上秩等于 1 处零点阶，更高对称幂不在范围内）。 ![GitHub stars](https://img.shields.io/github/stars/openai/math?style=flat-square)
- [SPECTER3](https://huggingface.co/blog/allenai/specter3) - 🆕 **2026-12-08**。Ai2 推出的 Apache-2.0 学术论文与专利嵌入模型家族（`small` 270M/640 维、[base](https://huggingface.co/allenai/specter3-base) 0.6B/1,024 维、`large` 4B/2,560 维、`late` 0.6B 词元向量；支持最长 32K token 与 Matryoshka；[代码](https://github.com/allenai/specter3)）；Ai2 报告在 SPECTER-Bench 上平均 nDCG@10 达 0.828，高于 SPECTER2 的 0.721（厂商评测；面向科研检索而非通用搜索）。 ![GitHub stars](https://img.shields.io/github/stars/allenai/specter3?style=flat-square)
- [Sakana AI AutoSim](https://pub.sakana.ai/autosim/) - 🆕 **2026-12-09**。Sakana AI 开源的 Apache-2.0 编程 Agent 科研框架，能从轨迹数据出发自主编写、运行并迭代精炼可读的数值物理仿真源代码（[GitHub](https://github.com/SakanaAI/AutoSim)）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/AutoSim?style=flat-square)
- [Theta (Weight Space Labs)](https://github.com/weightspacelabs/theta) - 🆕 🧪 **2026-12-08 至 12-09**。MIT 开放权重的神经网络权重空间基础模型（`theta-3B`、`1B`、`200M`；[Hugging Face](https://huggingface.co/weightspacelabs/theta-3B)），基于 50,000 个开源模型训练；研究发布，评测由实验室自报。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fweightspacelabs%2Ftheta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic —《对齐 Claude》技术报告](https://www.anthropic.com/research/aligning-claude) - 🆕 **2026-12-21（研究出版物）**。Anthropic 发布的两份对齐工程技术报告，系统介绍当前对齐[训练干预方法](https://alignment.anthropic.com/training/interventions/)与[对齐评测体系](https://alignment.anthropic.com/training/evaluations/)，并附[缩减接种提示词（inoculation prompting）](https://alignment.anthropic.com/training/removing-inoculation-prompting/)研究。
- [MIT CSAIL — 权重空间编程火花（Sparks of Weight-Space Programming）](https://rikiyat.github.io/blog/weight-space-programming/) - 🆕 **2026-11-02**。MIT CSAIL 技术报告，展示前沿大模型无需梯度下降即可直接读写与诊断原始神经网络权重，配以 11 月 5 日独立后续分析（[arXiv:2611.08070](https://arxiv.org/abs/2611.08070)）检验其究竟属于真实推理还是局部算术与记忆（仅研究出版物）。
- [FLUNG 8B](https://huggingface.co/black-forest-labs/flung-8b) - 🆕 🧪 **2026-12-04**。Black Forest Labs 首个流式/扩散语言模型（CC-BY-NC-4.0），以 128-token 块并行起草并迭代精炼文本，而非单 token 自回归解码。
- [CellGemma](https://deepmind.google/models/gemma/cellgemma/) - 🆕 **2026 年 12 月（模型页未给具体日期）**。DeepMind 基于 Gemma 4 E4B 架构的生物模型，配有近 2 万个专用基因 token 以预测人类细胞对治疗的反应；2026-12-08 抓取的模型页上尚未公布权重仓库与 SPDX 许可证。
- [Hugging Face](https://huggingface.co/) - AI 社区平台——汇集模型、数据集与 Spaces，是 ML 研究的事实标准枢纽。
- [Hugging Face Transformers](https://github.com/huggingface/transformers) - 用于模型定义、训练与推理的库；5.16.1 新增 GLM-5.3-Flash 支持; [v5.16.1](https://github.com/huggingface/transformers/releases/tag/v5.16.1) (2026-08-26).
- [vLLM](https://github.com/vllm-project/vllm) - LLM 推理服务引擎；[v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)（2026-12-25）新增跨 CUDA/ROCm/XPU 的 Qwen4 MoE、Amazon-FMR Ergo、Molmo3、Cohere Transcribe 2.0 与 Rust 前端 Anthropic `/v1/messages` 路由，并基于 Python 3.14 / CUDA 13.2 / ROCm 10.1 镜像构建。
- [Ollama](https://github.com/ollama/ollama) - 本地跑 LLM 的最简单方法。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Follama%2Follama&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LM Studio](https://lmstudio.ai/) - 桌面本地 LLM GUI，多提供商。
- [SGLang](https://github.com/sgl-project/sglang) - Apache-2.0 模型推理服务框架；稳定版 [v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)（2026-12-22）汇总 1.0.x 模型集成与配方（Qwen4-35B-A3B、Mistral-Large-4、Hy4/Hy4-flash、Amazon Ergo、Step-5-Preview、Ling-3.2）。
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C/C++ 高性能 LLM 推理。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fggml-org%2Fllama.cpp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MLX](https://github.com/ml-explore/mlx) - Apple Silicon 上的机器学习框架。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Unsloth](https://github.com/unslothai/unsloth) - 用于模型训练、微调和强化学习的开源工具；性能取决于具体工作负载。
- [OpenRouter](https://openrouter.ai/) - 一个 API 统一访问 70+ 提供商的 400+ AI 模型。
- [Weights & Biases](https://wandb.ai/) - ML 实验跟踪 + 模型管理。
- [Label Studio](https://github.com/HumanSignal/label-studio) - 多类型数据标注平台。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumanSignal%2Flabel-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SmithDB](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。LangChain 自研的 Agent 观测数据库。Rust 写在 Apache DataFusion + Vortex 之上，带对象存储后端——为 Agent trace 的容量与访问模式量身设计。
- [Strands Evals（AWS）](https://github.com/strands-agents/evals) - 🆕 AWS 开源的 Apache-2.0 Agent 工作流评估框架——Case/Experiment/Evaluator 结构，支持 LLM-as-judge；Strands Agents SDK 的配套工具。稳定版 [v1.14.0](https://github.com/strands-agents/evals/releases/tag/v1.14.0)（2026-12-16）引入[**框架自动调优（Harness Optimization）**](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/)（`strands_evals.optimization`），基于测试用例自动优化系统提示词、工具描述/技能、思考力度与上下文配置并以留出集置信区间验证。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstrands-agents%2Fevals&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DSPy](https://github.com/stanfordnlp/dspy) - 编程代替 prompt 工程。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Elicit](https://elicit.com/) - 🆕 面向文献综述与系统性综述的 AI 研究助手，覆盖超大规模学术论文库。**2026-07-15**：上线公开的 [API 与 MCP server](https://elicit.com/blog/elicit-api)，让 Agent 和工作流可以直接调用它的检索与综述能力。**2026-07-17**：发布论文检索评测，称在 BioASQ 上优于另外五个检索系统（厂商自测）。
- [IdeaHunter](https://ideahunter.today) - 面向独立创业者的 AI 研究工具——基于公开信号、用户痛点、市场证据、MVP 范围和变现路径，挖掘有真实需求支撑的 App / micro-SaaS 创意。Freemium。
- [alphaXiv OpenResearch](https://github.com/alphaXiv/OpenResearch) - **MIT（8.9K+ stars）**。alphaXiv 推出的本地优先科研智能体运行框架与工作空间，可将编程智能体转化为科研智能体。 ![GitHub stars](https://img.shields.io/github/stars/alphaXiv/OpenResearch?style=flat-square)
- [Horizon（`Thysrael/Horizon`）](https://github.com/Thysrael/Horizon) - 🆕 **MIT（[v2.0.0](https://github.com/Thysrael/Horizon/releases/tag/v2.0.0)，2026-12-24；16.8K+ stars）**。AI 驱动的中英双语新闻与研究每日简报雷达；`v2.0.0` 引入可自定义 Processing Profiles，适配长文深度阅读与垂直主题信息源。 ![GitHub stars](https://img.shields.io/github/stars/Thysrael/Horizon?style=flat-square)
- [ARIS（`Auto-claude-code-research-in-sleep`）](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) - **MIT（21.3K+ stars；CLI [`v0.4.28`](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/releases/tag/v0.4.28)，2026-09-28；活跃提交延续至 2026-12-24）**。面向 Claude Code、Codex 与 OpenClaw 的纯 Markdown 轻量级自主机器学习研究技能集（跨模型评审循环、灵感发现与实验自动化），并配套独立 ARIS-Code CLI。 ![GitHub stars](https://img.shields.io/github/stars/wanshuiyin/Auto-claude-code-research-in-sleep?style=flat-square)
- [LMMs-Lab《Astra 如何压缩视觉上下文？》](https://www.lmms-lab.com/posts/openai-visual-token-compression/) - 🆕 **2026-12-17（独立行为逆向分析）**。围绕 GPT-6.3 Astra 视觉 token 压缩开展的 223 次可复现实验研究（非 OpenAI 官方披露），推断其采用默认阈值 `0.05` 的相邻帧 32×32 SSIM 贪心配对，并记录除非显式关闭压缩否则细微视觉变化可能被丢弃的边界情形。

---

## 📚 学习资源

### 论文

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) - 定义 ReAct 范式的里程碑论文。
- [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) - LLM 学会使用外部工具。
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) - 使用 LLM 创建可信人类行为 Agent。
- [LLM-based Autonomous Agents Survey](https://arxiv.org/abs/2308.11432) - 中人大 LLM 自主 Agent 综述。
- [The Rise and Potential of LLM Based Agents](https://arxiv.org/abs/2309.07864) - LLM Agent 发展与潜力。
- [Agent Hospital](https://arxiv.org/abs/2405.02957) - 模拟可演化医疗 Agent 的医院环境。
- [ComBodied Agents: a New Paradigm of Human-Centric Agentic AI](https://arxiv.org/abs/2608.10915) - 🆕 **2026-08-11**。以人为中心的 Agent 范式，结合多模态感知、纵向记忆与追踪人类状态轨迹的个人世界模型。2026-08-12 登顶 Hugging Face 每日论文榜。
- [Co-Evolution in Agentic Systems: Toward Self-Directed Evolution Beyond Human Design](https://arxiv.org/abs/2608.10299) - 🆕 **2026-08-10**。综述 Agent 系统中 Agent-Agent / Agent-环境的共同演化与自主导向的进化机制。
- [Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models](https://arxiv.org/abs/2512.13607) - 🆕 **[NeurIPS 2026 最佳论文奖](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)（2026-12-08）**。NVIDIA 提出的通用推理模型级联强化学习方法，并同步在 Hugging Face 公开模型权重。
- [Scaling Git at OpenAI (Pando)](https://openai.com/index/scaling-git-at-openai/) - 🆕 **2026-11-02**。OpenAI 面向高并发 Codex 编程 Agent 负载构建的内部 Git 兼容后端架构揭秘：日均承载约 1 PB Git 数据，中位推送延迟降低约 80%（未开源，向上游 Git 贡献了补丁）。
- [Workspace Models：基于显著性监督的轻量级机器人记忆](https://arxiv.org/abs/2609.20820) - 🆕 **2026-09-17（CoRL 2026；MIT CSAIL 与 CMU）**。研究论文提出在训练期将 VLM 显著性蒸馏为轻量级潜在“工作空间 token”，以实现低延迟的长期机器人操作记忆（暂未关联公开代码仓库）。
- [预训练数据对模型失对齐的重要影响](https://alignment.anthropic.com/2026/pretraining-misalignment/) - 🆕 **2026-12-09（Anthropic Alignment Science）**。研究笔记指出过滤少量预训练 token 可在同等能力下降低研究模型的自发失对齐（并在后训练后部分保持），但在破坏性行为或奖励黑客等高风险评测上尚未呈现一致变化。
- [Unhobbling Agent Harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) - 🆕 **2026-12-08（Anthropic 工程手册，Lance Martin）**。官方实践指南，梳理在前沿模型上只增成本不提精度的旧式 Agent Harness 反模式（逐工具调用审查器、验证仪式、强制子智能体委派、过紧 token 预算），并在 `claude-api` 技能中提供 `harness-audit` 与 `prompt-audit` 审计命令。
- [递归自我改进与 AI 进展速度（Anthropic 工作论文 No. 2026-04）](https://www.anthropic.com/research/working-papers/2026-04) - 🆕 **2026-12-10（The Anthropic Institute；代表作者观点）**。建立递归自我改进（RSI）经济学模型以解读近期 AECI 能力加速趋势并推演 2028 年情景，配套综述见[理解 AI 能力的加速进展](https://www.anthropic.com/research/acceleration-in-ai-capabilities)。
- [The Anthropic Institute —《五十万人对 AI 的期待》（`Your thoughts on AI`）](https://institute.anthropic.com/your-thoughts-on-ai/analysis/) - 🆕 **2026-12-10**。社会影响团队公开发布的研究报告与开放访谈数据集，分析覆盖 180 个国家和地区的 490,074 份 Anthropic Interviewer 访谈，并公开 187,098 份获受访者授权的文本供下载研究。
- [The Anthropic Institute —《Anthropic 内部规模化部署智能体的实证观察》](https://www.anthropic.com/institute/scaling-agents) - 🆕 **2026-12-15**。对 Anthropic 内部 8 个月智能体实战部署的实证研究：截至 2026 年 10 月，其最常用内部智能体平台同时运行约 43,000 个智能体（对比约 5,300 名员工），约 75% 以 10 个以上智能体协作编队运行；3 月至 10 月间，相当于人工一周以上工作量的长程任务占比由 4% 升至约 70%，无明确规范的开放式任务由 5% 升至 41%，探讨智能体编队对 AI 研发与科学研究的启示。
- [Google、Google DeepMind 与 MIT FutureTech —《科学领域的 AI：早期洞察》](https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026/) - 🆕 **2026-12-15 至 12-16**。联合实证研究报告（[PDF](https://ai.google/static/documents/AIinScience2.0.pdf)），分析超 100 万次去标识化科研 AI 交互、18.5 万次 Google Antigravity 科研智能体工作流、超 2.2 万个专业 AI 模型/工具及超 1,600 名科研人员调研；配套 **12 月 16 日** [Gemini 4 科研案例研究](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/)与 [Antigravity 仿真引擎博文](https://antigravity.google/blog/accelerating-simulation-engines-with-gemini/)披露量子计算、xTB 优化（PR #1466）、800+ 酶设计实测及 AlphaFold 3 TM-score 0.66→0.84（厂商报告）。
- [Google —《AI 与经济 ATLAS 2.0》](https://blog.google/innovation-and-ai/technology/ai/ai-economy-atlas-december-2026/) - 🆕 **2026-12-15**。基于 151 个国家/地区 6,000 万次去标识化 AI 交互的全球实证报告，分析 AI 如何重塑职场任务、日常生活与地方经济。
- [日本数字厅 —《AI 驱动开发实践指南》（`AI駆動開発実践ガイドブック`，DS-930）](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79) - 🆕 🇯🇵 **2026-12-17（初版，DS-930）**。日本政府发布的数字社会推进标准指南，面向政务信息系统与民间开发团队，涵盖安全优先等四大原则、数据分级与采购规范、AI 编程智能体权限与沙箱模板、22 个全生命周期提示示例及 5 份检查清单。
- [OpenAI —《AI 使用正在加速，企业间差距亦在拉大》](https://openai.com/index/enterprise-ai-in-2027/) - 🆕 **2026-12-15**。企业级 AI 实证报告，显示 2026 年典型企业 AI 使用量翻倍以上，而中位企业与前 10% 前沿企业的差距从 5 月的 4.9× 扩大至 11 月的 8.1×，前沿企业常态化使用网页/软件智能体的比例高出 7×。
- [Uber Engineering —《AutoClean：Uber 的智能体技术债清理实践》](https://www.uber.com/us/en/blog/ai-code-cleanup/) - 🆕 **2026-10-20（生产架构案例）**。工程实践文章，将 LLM 智能体与 Uber 开源 Apache-2.0 `PolyglotPiranha` AST 改写引擎经 MCP 结合，并配以 `CodeCourt` 多智能体校验与人工评审（厂商自报已清理超 1.6 万个过期特性开关 / 超 100 万行代码）。
- [Uber Engineering —《设计 MCP 网关：Uber 的 MCP 管理平台》](https://www.uber.com/us/en/blog/designing-mcp-gateway/) - **2026-10-01（生产架构案例）**。工程实践文章，详解 Uber 集中式 MCP Gateway 如何通过控制面（MCP Registry）与数据面（Proxy Gateway）分离来抽象 HTTP/gRPC/TChannel 后端协议并统一安全、可观测性与工具发现。
- [PayPal Cosmos.AI —《构建 PayPal 企业级 MCP 网关的经验总结》](https://developer.paypal.com/community/blog/PayPal_MCP_Gateway/) - 🆕 **2026-10-08（生产架构案例）**。企业级 MCP 治理架构总结，涵盖集中 SSO、保留调用方身份的策略执行与统一工具目录（厂商自报已接入约 200 个活跃 MCP 服务器、3,318 个工具，月调用超 360 万次）。
- [Postman —《2026 年 API 现状报告》](https://blog.postman.com/the-2026-state-of-the-api-report-agents-are-in-production-and-most-apis-arent-ready/) - 🆕 **2026-11-18（年度行业调研；[报告页](https://www.postman.com/state-of-the-api/)）**。第 8 届年度报告调研 8,953 名开发者、架构师与高管，显示 1/4 组织（25.1%）已在生产环境运行调用 API 的 AI 智能体，但仅 13.2% 认为自身 API 已完全具备智能体就绪度（38.7% 仍主要面向人类开发者设计，仅 5.6% 主要面向智能体）。
- [InfoQ —《2026 软件架构与设计趋势报告》](https://www.infoq.com/articles/architecture-trends-2026/) - 🆕 **2026-12-24（年度行业报告）**。InfoQ 编辑部梳理 2026 年从基础 RAG 演进至上下文工程（Context Engineering）、Harness Engineering、AI 软件工厂、规范驱动开发、持续 AI 评测与智能体协议/网关的采用曲线。

### 课程与教程

- [Google Cloud — Professional Agentic Architect 认证](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect/) - 🆕 **2026-11-11（Google Cloud 官方认证）**。采用选择题与动手实验结合的混合式专业认证（有效期 1 年），面向在 Vertex AI Agent Builder、ADK 与 Gemini Enterprise 上设计、评测、加固及运维生产级多智能体系统的架构师。
- [Datawhale — How-Agentic（《从零开始设计智能体》）](https://github.com/datawhalechina/how-agentic) - 🆕 🇨🇳 **CC BY-NC-SA 4.0（非商业许可，非 OSI 开源；1.8K+ stars）**。中文/双语开源学习手册（[在线阅读](https://datawhalechina.github.io/how-agentic/zh/)），系统梳理 2026 年智能体核心概念、上下文组织与环境交互并附配套实战代码。 ![GitHub stars](https://img.shields.io/github/stars/datawhalechina/how-agentic?style=flat-square)
- [AI Engineering from Scratch（`rohitg00/ai-engineering-from-scratch`）](https://github.com/rohitg00/ai-engineering-from-scratch) - **MIT（稳定版 [`v2026.12.2`](https://github.com/rohitg00/ai-engineering-from-scratch/releases/tag/v2026.12.2)，2026-12-18；84.3K+ stars）**。面向从零学习、构建与交付 AI 工程系统的开源实战课程库。 ![GitHub stars](https://img.shields.io/github/stars/rohitg00/ai-engineering-from-scratch?style=flat-square)
- [DeepLearning.AI — AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) - 用 LangGraph 构建 Agent 的短课程。
- [DeepLearning.AI — Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/) - 多 Agent 系统构建课程。
- [DeepLearning.AI — A2A Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) - 关于 Google Agent-to-Agent 协议的免费课程。
- [LangChain Academy](https://academy.langchain.com/) - LangChain 官方课程（包含 LangGraph）。
- [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) - 涵盖主要框架 / 协议的 AI 短课。
- [Hugging Face — Building AI Agents](https://huggingface.co/learn/agents-course/) - 用开源工具构建 AI Agent 的开放课程。
- [LLM Agents MOOC (Berkeley)](https://llmagents-learning.org/) - UC Berkeley 的 LLM Agent 课程（根站点跳转到最新一期）。
- [Microsoft Agent Framework Docs](https://learn.microsoft.com/en-us/agent-framework/) - 微软统一 Agent 框架官方文档。
- [Hugging Face Agents Course](https://github.com/huggingface/agents-course) - 5 单元免费课程（smolagents / LangGraph / Llama-Index）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Fagents-course&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic Cookbook](https://github.com/anthropics/claude-cookbooks) - 官方调工具、Computer Use、Agent 模式、Claude Code 示例本。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanthropics%2Fclaude-cookbooks&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Gemini Cookbook](https://github.com/google-gemini/cookbook) - Gemini API 示例：grounding / function calling / 多模态 / live audio。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fcookbook&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLM Course (Maxime Labonne)](https://github.com/mlabonne/llm-course) - LLM 从入门到微调的完整课程 + Colab。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmlabonne%2Fllm-course&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic Courses](https://github.com/anthropics/courses) - 📦 已归档；Anthropic 官方 prompt engineering / 评测 / 工具调用课程。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanthropics%2Fcourses&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course/unit0/1) - 免费课程，结合经典机器人学、学习型策略、LeRobot、真实机器人数据集和实践练习。

### 精选列表

- [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) - 💤 **Stale**（2025-02 起无更新）。E2B 出品。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fe2b-dev%2Fawesome-ai-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) - LLM Agent 资源。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkaushikb11%2Fawesome-llm-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - MCP server 实现精选。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpunkpeye%2Fawesome-mcp-servers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-ai-agent-papers (VoltAgent)](https://github.com/VoltAgent/awesome-ai-agent-papers) - 2026 年 AI Agent 研究论文精选——覆盖 Agent 工程、记忆、评测、工作流、自主系统。每周从 arXiv 更新。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVoltAgent%2Fawesome-ai-agent-papers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-cli-coding-agents](https://github.com/bradAGI/awesome-cli-coding-agents) - 终端原生 AI 编程 Agent + 编排 harness 精选——开源工具（Pi / OpenCode / Aider / Goose）、平台 Agent（Claude Code / Codex / Gemini CLI）、并行运行器、自主循环。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FbradAGI%2Fawesome-cli-coding-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) - CC0-1.0 精选列表，汇总提供永久免费额度的文本推理 LLM API 厂商密钥申请页，多数端点兼容 OpenAI 格式（社区 PR #182 收录）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmnfst%2Fawesome-free-llm-apis&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

---

## 🇨🇳 中国 AI 生态

*中国大陆团队主导或主要面向中文市场的重要项目。列出是因为中国技术栈越来越形成独立生态，有自己的框架、模型、开发者文化。*

*中国友出品的基础模型（Qwen / DeepSeek / GLM / Doubao / Kimi / Hunyuan / ERNIE）已直接列在 [🧠 基础大模型](#-基础大模型-2026) 下。*

### Agent 平台与框架

- [魔搭社区（ModelScope）](https://modelscope.cn/events/437/signup) - 🆕 🇨🇳 **2026 开发者大会（2026-12-12）**。阿里发起的开放模型、数据集、MCP、Skill 与 **Agent Hub** 社区平台，支持在线分享与运行 Agent 模板（魔搭大会报告数据：30 万+ 模型/数据集、3,500 万+ 用户、日均约 2.56 亿次下载请求、1.5 万+ MCP、8 万+ Skills 与每日 250 免费“魔粒”算力额度）。
- [MateClaw（太一）](https://gitee.com/mateos/mateclaw) - Gitee GVP 开源 Apache-2.0 Java 多智能体平台（`v3.1.0`，底层基于 Spring AI 与 AgentScope-java），支持多 Agent 编排、Skills、Memory、Dream、MCP 协议与多渠道接入（Gitee 单命名空间托管，第三方生产采用未经独立核验）。
- [Nuwax Agent OS](https://github.com/nuwax-ai/nuwax) - 🆕 **Apache-2.0（[v3.3.0](https://github.com/nuwax-ai/nuwax/releases/tag/v3.3.0)，2026-12-16；GitHub 930★ + [Gitee GVP](https://gitee.com/nuwax/nuwax)）**。开源企业级 AI Agent DevOps 与智能体操作系统，涵盖工作流编排、插件扩展、RAG 知识库、数据表、MCP 与 Agent Computer 沙箱（通过 `nuwax-cli` 与 Docker Compose 在 Linux/macOS 自托管，Windows 支持即将推出）。 ![GitHub stars](https://img.shields.io/github/stars/nuwax-ai/nuwax?style=flat-square)
- [MiniMax OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore) - 🆕 **MIT（[v0.28.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)，2026-12-21）**。Go 语言 Managed Agents 运行时，支持 MySQL 事件溯源会话、隔离沙箱、最多 25 个 `multiagent` 子智能体与 MCP 工具集、按智能体 `fallback_model` 故障切换与耗时追踪、M Code 委派/任务清单、空闲 E2B 工作区归档（`#1090`）及受信 HTTP CONNECT 沙箱出站代理（`#1091`；`mcode@0.10.0` 会话免审批运行已启用工具，含 `always_ask` 工具）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/OpenAgentCore?style=flat-square)
- [Dify](https://github.com/langgenius/dify) - 开源 LLM 应用开发平台 + 可视化 Agent 构建。中文技术圈主流低代码 Agent 画布。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LobeHub](https://github.com/lobehub/lobehub) - Agent 管理平台（前 Lobe Chat）—— 把 Agent 组织为 7×24 运转，支持对你的 AI 团队进行"招聘/排班/汇报"。最高 star 的 TypeScript AI 项目之一（80K+ stars）。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flobehub%2Flobehub&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Coze Loop](https://github.com/coze-dev/coze-loop) - 🆕 字节 Coze 团队开源的 Agent 优化平台。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-loop&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentScope](https://github.com/agentscope-ai/agentscope) - 阿里 ModelScope 多 Agent 框架 + 可视化调试 + 分布式执行。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2Fagentscope&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bisheng](https://github.com/dataelement/bisheng) - 开源企业级 LLM DevOps：工作流 / RAG / Agent / 微调 / 评测。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdataelement%2Fbisheng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) - SOP 角色多 Agent（PM / 架构师 / 工程师）。现由 FoundationAgents 组织维护。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FFoundationAgents%2FMetaGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### RAG / 知识

- [WeKnora](https://github.com/Tencent/WeKnora) - 腾讯开源 LLM 知识库平台，将原始文档转化为可查询 RAG、自主推理 Agent 与自维护 Wiki；MIT（含第三方组件例外）；稳定版 [`v0.9.3`](https://github.com/Tencent/WeKnora/releases/tag/v0.9.3)（2026-12-25）新增模型成本追踪/告警/故障切换、无效工具循环终止、可续传 Wiki 构建及就地无中断文档重解析。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/WeKnora?style=flat-square)
- [FastGPT](https://github.com/labring/FastGPT) - 知识库优先的 LLM 平台：数据摄入 / RAG / 可视化工作流。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flabring%2FFastGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [QAnything](https://github.com/netease-youdao/QAnything) - 💤 网易有道出品，针对任意本地文档的问答引擎。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnetease-youdao%2FQAnything&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAGFlow](https://github.com/infiniflow/ragflow) - Apache-2.0 深度文档理解 RAG 引擎与上下文基础设施 —— 扫描 PDF、表格、图表处理能力强；[v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0)（2026-12-07）包含 UI 重设计、新增 12 家模型商与 3 家网页搜索商，以及独立单进程模式。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finfiniflow%2Fragflow&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LightRAG](https://github.com/HKUDS/LightRAG) - 港大 HKUDS 轻量图式 RAG。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FLightRAG&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [qOntology](https://gitee.com/qiantongtech/qOntology) - 🆕 🇨🇳 **`v1.1.6`（2026-12-10）**。托管于 Gitee 的企业级开源本体工程与知识图谱平台（Java / Spring Boot 3 / Vue 3；[v1.1.6 发布](https://gitee.com/qiantongtech/qOntology/releases/tag/v1.1.6)新增场景化对话/向量模型配置与 Markdown 提示词模板），覆盖语义治理、抽取与 Cypher 问答；采用**附带商业与品牌保留条款的修改版 Apache-2.0**（须保留标识与版权声明，去标/白标需商业授权）。

### 个人与生产力

- [豆包工作（Doubao Work）](https://www.doubao.com/work) - 🆕 字节跳动深度集成飞书/Lark 的专有生产力 Agent 与桌面客户端（2026-08-25 发布，[字节新闻室](https://www.bytedance.com/newsroom/introducing-doubao-work?locale=zh)；12 月 3 日向企业开放“AI 同事”；12 月 16 日 Force 大会开放企业“定制工作台”以接入内部系统与规则、展示会议内全双工实时语音测试，CEO 梁汝波披露上线 4 个月 DAU 破 1,200 万、与飞书合计企业 ARR 超 65 亿元且 2,000+ 企业接入 AI 同事——以上为 FORCE 厂商披露数据）。
- [千问办公（Qwen Work）](https://www.aliyun.com/product/qwenwork) - 阿里巴巴旗下自然语言驱动的专有 AI Agent 办公平台，覆盖桌面端、网页端与钉钉（桌面端 `v2.7.0`，2026-12-16 [更新日志](https://docs.qwenwork.cn/release-notes/desktop.md)，新增任务中途补发图片/文件、统一本地/云端触发器与批量管理），并上线 **2026-12-14**“应用”与生态开放平台（[`open.qwenwork.cn`](https://open.qwenwork.cn/)）开放 Skills、Connectors、Expert Kits、Apps 与 Agent SDK，同时支持手机远程控电脑与钉钉工作流（个人版 ¥28/¥98/¥198/月；区别于消费端千问 App）。
- [GuaDa AI (GuaDa_Studio)](https://gitee.com/zhendongdong/guada_ai) - Gitee 托管的本地优先开源 MIT AI 工作台（[`v1.0.17`](https://gitee.com/zhendongdong/guada_ai/releases/tag/v1.0.17)，2026-12-18），集成 ReAct Agent、RAG 知识库、长期记忆、定时任务、MCP + Skills 及桌面/Web/QQ/企业微信/飞书/Discord/微信前端。
- [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) - 开源 Notion 替代品 + AI 工作区。AGPL-3.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAppFlowy-IO%2FAppFlowy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Manus AI](https://manus.im/) - Butterfly Effect 出品的通用自主 Agent（中国团队创立，后迁往新加坡）。Meta 于 2025-12-30 宣布以约 $2B 收购，但**[中国发改委于 2026-04-27 禁止了该收购](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)**，。✅ **2026-08-11 尘埃落定**：Manus [宣布将恢复作为独立公司运营](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)，Meta 按北京的命令拆分该收购；用户数据删除流程已启动。
- [TRAE 轻量版（原 Coze / 扣子）](https://lite.trae.cn/) - 字节跳动中国大陆无代码 Agent 构建平台；**2026-12-11** 起由扣子更名并切换域名（`coze.cn` → `lite.trae.cn`、`code.coze.cn` → `code-lite.trae.cn`，旧域名自动跳转至 **2027-01-07**；[公告](https://docs.coze.cn/coze-brand-upgrade-for-team)）。企业标准版/旗舰版自 **2026-11-30** 起暂停接受新客（现售套餐 **2027-12-31** 停售/停续；火山引擎历史旧套餐 **2026-12-31** 停售；[企业版公告](https://docs.coze.cn/enterprise-plan-discontinuation-notice)）。与国际版 `coze.com` 及 Apache-2.0 开源 `Coze Studio` 区分。
- [CowAgent（原 chatgpt-on-wechat）](https://github.com/zhayujie/CowAgent) - MIT 开源个人 AI 智能体与 Agent Harness（[文档](https://docs.cowagent.ai/)、[v2.3.1](https://github.com/zhayujie/CowAgent/releases/tag/2.3.1)，2026-12-16：新增重启持久化的带审批后台任务、电脑与手机自动化、数据版本历史/跨设备同步与外部智能体），支持主动规划、MCP/技能、多智能体团队、三层记忆与 Markdown 知识库，接入微信、飞书、钉钉、企微、QQ、Telegram、Slack 与 Discord（由 `chatgpt-on-wechat` 更名）。![GitHub stars](https://img.shields.io/github/stars/zhayujie/CowAgent?style=flat-square)
- [Qwen App（千问）](https://www.qwen.ai/) - 阿里大众消费者 Agent（由通义千问更名），集成在淘宝 / 钉钉 / 夸克。
- [Doubao Agents](https://www.doubao.com/) - 字节豆包模型上的主力消费者助手。
- [Resume Roaster](https://resume.roastlabai.com/) - AI 简历诊断工具，带 ATS 关键词缺口分析。上传简历和职位描述，获取具体的 AI 反馈，申请前先知道该改哪里。面向想在竞争激烈的求职市场里占优势的求职者。

### 开发者工具

- [bili-cli（`bili-agent`）](https://github.com/kukemc/bili-cli) - 非官方 MIT 许可哔哩哔哩 Agent 命令行工具（[PyPI `v1.4.0`](https://pypi.org/project/bili-agent/)），提供全 JSON 输出、80+ 命令、17 工具 MCP 服务器并为 18 款编程/个人 Agent 自动安装技能（仅操作用户自有账号，明确不支持多账号控制与验证码绕过）。 ![GitHub stars](https://img.shields.io/github/stars/kukemc/bili-cli?style=flat-square)
- [Trae](https://www.trae.ai/) - 字节跳动的专有 AI IDE 与全链路 AI 开发平台（[trae.cn](https://www.trae.cn/)）；**2026-12-14** 全量上线桌面端与网页端融合的全新 **Agent 模式 / Agent Team**，单窗口统筹多项目与多角色 Agent 及 Agent Flow 自动化，并可随时切换 IDE 模式精细调试。
- [CoderPlan](https://coderplan.ai/) - 面向中国开发者的统一 LLM API 网关（Claude / OpenAI / Gemini，一行配置支持 Claude Code），按量付费，支持支付宝 & 微信支付。
- [腾讯云 AI 网关（云原生智能网关）](https://cloud.tencent.com/product/cngw) - 🇨🇳 **专有托管云服务（2026-12-28 官方文档核实）**。支持多模型统一接入、协议适配和智能路由、MCP 工具注册与发现，以及 Agent 治理和 [AI Registry / A2A 对端配额](https://cloud.tencent.com/document/product/1826/140905)；[AI 网关概述](https://cloud.tencent.com/document/product/1826/134801)。[网关实例费用](https://cloud.tencent.com/document/product/1826/140910)与 [TokenHub 模型推理](https://cloud.tencent.com/document/product/1826/137592)分开计费。具体全球上线日期及宣传的节省幅度尚未独立核实。
- [Cherry Studio](https://github.com/CherryHQ/cherry-studio) - 中文开发者圈装机量最高的开源桌面 LLM 客户端，多提供商 + 知识库。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCherryHQ%2Fcherry-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) - **2026 年 6 月 6 日（CLI `2.12.0` 与 Desktop `1.9.0`，2026-12-30）**。Moonshot AI 的 MIT 开源编程 Agent，覆盖 CLI、Desktop 与 VS Code，支持隔离上下文子 Agent、`kimi acp` 轮次中插话引导、实验性 `auto_review` 审批、脚本批量调度的实验性 Tower 多智能体模式、MCP、Skills、Plugins、Hooks 与 ACP（**2026-12-21**：向旧版 Andante 与 Plus 及以上套餐上线 `k3.2-flash`，见[更新说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)；Kimi Code Plan 原定 2026-12-18 20:00 UTC+8 下线 `k3`/`k3-256k` 的时点已过，截至 2026-12-18 晚间 UTC 官方文档仍标注“即将下线”）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMoonshotAI%2Fkimi-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen Code](https://github.com/QwenLM/qwen-code) - 阿里 Qwen 团队的 Apache-2.0 终端编程 Agent —— Agent 团队、自动记忆、IDE 集成、多提供商（OpenAI / Anthropic / Gemini / Qwen）；稳定版 [v0.35.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.35.1)（2026-12-31；本地守护进程支持定时加密备份至阿里云 OSS，无已知破坏性变更；配套 [`sdk-typescript-v0.1.66`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.66) 内置 CLI `0.35.1`；承接 `v0.35.0` 与 `v0.32.0` 的 Serve 技能加载变更 `#22323`；**请跳过 `v0.30.8`**，见[已知故障](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8)）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2Fqwen-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 字节 Coze.com 的开源对照版——一体化可视化 Agent 构建器，自带调试与部署工具。Apache-2.0，20K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - 中科院科研推理 Agent 系统，50+ 中科院研究所、100+ 科研场景、带 2000+ 研究工具。
- [腾讯云 CubeSandbox](https://github.com/TencentCloud/CubeSandbox) - 🆕 🇨🇳 **Apache-2.0（依 `LICENSE`，不含第三方组件；13.7K+ stars；稳定版 [`v0.9.1`](https://github.com/TencentCloud/CubeSandbox/releases/tag/v0.9.1)，未升格 [`v1.0.0-rc1`](https://github.com/TencentCloud/CubeSandbox/releases/tag/v1.0.0-rc1) 12/30）**。面向 AI 智能体的开源 RustVMM/KVM E2B 兼容 MicroVM 沙箱服务（[`cubesandbox.com`](https://cubesandbox.com/)）。 ![GitHub stars](https://img.shields.io/github/stars/TencentCloud/CubeSandbox?style=flat-square)
- [Kimi 生命科学套件](https://www.kimi.com/news/open-model-for-science) - 🆕 🇨🇳 **2026-12-30（登陆 Kimi Work、Kimi.com 与 Kimi Hosted Agents 的 GA 专有套件）**。约 20 项生物医药科研技能直连 PubMed、Open Targets、ClinicalTrials.gov、ChEMBL、RCSB PDB、AlphaFold DB 与 UniProt 等 10+ 数据库（非新基座权重）。

### 2026 年新平台模型

- [SenseNova 6.9 Flash（商汤日日新）](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902) - 🆕 🇨🇳 **2026-12-14（专有托管 API）**。面向三维场景创作与 Code2Video 的理解生成统一 Flash 模型（API 每百万 Token 输入 ¥1 / 输出 ¥4 / 缓存输入 ¥0.1），已适配摩尔线程 MTT S5000、寒武纪 MLU590 与沐曦 C500，无开放权重。
- [SenseNova Loop-9B（商汤日日新 Loop-9B）](https://huggingface.co/sensenova/SenseNova-Loop-9B) - 🆕 🇨🇳 **2026-11-17（Apache-2.0 开放权重）**。商汤 ~9B 循环多模态解码器（等效 ~14.6B 推理深度，512K 上下文，官方 AWQ 4-bit 约 4.9 GB；[发布公告](https://sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435)）。
- [Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash) - 🆕 🇨🇳 **2026-12-25 至 12-26（12/25 MIT 开放权重，[魔搭 ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash)；12/26 [官方新闻稿](https://www.antgroup.com/en/news-media/press-releases/1798263000000)正式发布并上线百灵开放平台 GA [API 定价](https://developer.ant-ling.com/en/docs/models/price/)：输入 ¥2.20 / 输出 ¥8.80 / 缓存命中 ¥0.22 每百万 token，人民币）**。蚂蚁集团原生多模态 MoE（总参数 560B / 激活 25B，1M 上下文，文本/图像/视频输入；53 分片 564.5B safetensors 约 566.7 GB；配套 [`Ling-3.3-flash-dspark`](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark)）；模型卡自报 AA Intelligence Index v5.1.1 41 对比 30、AutomationBench-AA 78.7 对比 64.4（注明部分评测任务有改写；未写明最低 GPU 门槛）。
- [Ling-3.2-flash](https://huggingface.co/inclusionAI/Ling-3.2-flash) - 🆕 🇨🇳 **2026-12-08（开放权重）**。蚂蚁集团 MIT 许可原生多模态 MoE（总参数 560B / 激活 25B，1M 上下文，文本/图像/视频输入）；FP8 权重（54 分片约 575 GB，需 8×141 GB 级 GPU）已登陆 Hugging Face 与魔搭，DeepSWE 与 OmniDocBench 1.5 成绩见模型卡自报。
- [Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air) - 🆕 🇨🇳 **2026-11-23 / 12-07（MIT 开放权重）**。蚂蚁数科原生多模态混合线性 MoE（**总参数 124B / 激活 5.5B**；FP8+BF16 safetensors 约 127.9B；文本/图像/视频输入，SGLang 256K 配方），面向工作流自动化、代码修复与专业文档推理（自报 AutomationBench-AA 61%、AA Intelligence Index v5.0.1 23 分）。
- [Agent-Venus（`Agent-Venus-35BA3B` 与 `Agent-Venus-125BA6B`）](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B) - 🆕 🇨🇳 **2026-12-22 至 12-23（开放权重；[arXiv:2612.39625](https://arxiv.org/abs/2612.39625)）**。蚂蚁集团 Venus Team 多模态 MoE 智能体微调模型（`Agent-Venus-35BA3B` Apache-2.0；[`Agent-Venus-125BA6B`](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B) 非 OSI `qwen-community-1.0`），面向工具调用、编程、浏览器与桌面操控。
- [Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) - 🆕 🇨🇳 **2026-12-08（开放权重）**。南北阁实验室 Apache-2.0 轻量级智能体 Looped Transformer（非嵌入参数 3B / safetensors 总参数约 4.17B），支持 Non-Thinking 模式；Transformers 需 `trust_remote_code=True`，模型卡榜单成绩为厂商自报。
- [InfiX-V1-base](https://huggingface.co/InfiX-ai/InfiX-V1-base) - MIT 开放权重 209B 标称 / 210.6B safetensors 总参、14B 激活 MoE，13.36T token 预训练、256K–1M 上下文（[arXiv 2611.41324](https://arxiv.org/abs/2611.41324)；2026-12-01 基座检查点后于 2026-12-10 补充 MIT 对话版 MXFP4 检查点 [`InfiX-V1-preview`](https://huggingface.co/InfiX-ai/InfiX-V1-preview)）。
- [Tencent Hy4.1 Flash](https://huggingface.co/tencent/Hy4.1-flash) - 🆕 🇨🇳 **2026-12-22 至 12-24（开放权重）**。多模态 MoE：**155.5B** 骨干（+63.5B Engram、0.43B ViT、0.85B DFly2.1 草稿）/ **激活文本 11.3B + 视觉 0.43B**、1M 上下文、LatentMoE（16/512 专家）；非 OSI [Tencent Hy License v1.0](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)（非 Apache-2.0）。[TokenHub 在线后付费价目表](https://cloud.tencent.com/document/product/1823/130055)（广州、新加坡；模型 ID `hy4-flash`；2026-12-28 核实）：每百万 Token 输入 ¥0.50、输出 ¥2.00、缓存命中输入 ¥0.02。
- [OpenBMB MiniCPM-o 5.5](https://github.com/OpenBMB/MiniCPM-o) - 🆕 🇨🇳 **2026-12-23（API）；2026-12-28 至 12-29（Apache-2.0 非门控开放权重已上线 [`openbmb/MiniCPM-o-5_5`](https://huggingface.co/openbmb/MiniCPM-o-5_5)）**。清华自然语言处理实验室与面壁智能推出的 35B-A3B MoE 原生全双工全模态智能体模型（[API 指南](https://platform.modelbest.ai/console/docs/api/o5_5)），支持 `OmniAgent-Flow` 函数调用、`LES 2.0` 端侧专家调度及 `llama.cpp v1.3.0`（Apache-2.0 仓库，28K+ stars）。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/MiniCPM-o?style=flat-square)
- [Tencent Hy4](https://huggingface.co/tencent/Hy4) - 腾讯混元多模态旗舰 MoE（2026-11 权重）：770B 总参 / 49B 激活，1M 上下文，BF16 约 1.55 TB；自定义 Tencent Hy License。
- [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash) - 高性价比多模态 MoE（2026-11 权重）：224B 总参（含 64B Engram）/ 12B 激活，1M 上下文；非 OSI Tencent Hy License v1.0（MaaS >5,000 万美元营收或 >1 亿月活需另行授权）；Fireworks 无服务器 $0.07/$0.281/百万。
- [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) - 阶跃星辰开放权重多模态 MoE Preview（2026-10-15）：HF 604B / 600B-27B 激活，1M 上下文，自定义 StepFun 许可；[正式版 Step 5 托管 API](https://www.stepfun.com/news/step-5) 已于 2026-12-01 发布（百炼 / OpenRouter）；`step-5-preview` 已于 **2026-12-18 12:00（北京时间）** 从 Step Plan 停服（按量 API 与开放权重不受影响）。
- [Xing4.1-Flash](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) - 🆕 🇨🇳 **2026-12-30（Apache-2.0 非门控开放权重）**。中国电信（TeleAI）稀疏 MoE 智能体模型：厂商声明总参数 285B / 激活 17B（safetensors 约 286.1B），原生 1M 上下文，面向编程与长程智能体任务。
- [Xing4.1-Preview](https://huggingface.co/XingChen-AGI/Xing4.1-Preview) - 中国电信（TeleAI）Apache-2.0 稀疏 MoE 智能体预览模型（2026-12-04）：总参数 285B / 激活 17B，原生 1M 上下文，基于 8,192 张昇腾 910C 训练。
- [Qwen-Image-3.5（`qwen-image-3.5`）](https://docs.qwencloud.com/models/qwen-image-3-5) - 🆕 🇨🇳 **2026-12-30（QwenCloud GA 托管 API；无开放权重）**。统一图像生成/编辑模型（最多 10 张参考图、RGBA 透明通道；新加坡国际站 `$0.008` 输入 / `$0.012` 1K / `$0.024` 2K 输出每张；全球/北京 `$0.007067` 输入 / `$0.011307` 1K / `$0.022613` 2K 输出）。
- [Qwen-Audio-4 系列](https://docs.qwencloud.com/changelog/models) - 🆕 🇨🇳 **2026-12-30（QwenCloud GA 托管 API；无开放权重）**。[`qwen-audio-4-live`](https://docs.qwencloud.com/models/qwen-audio-4-live) 全双工语音智能体、[`qwen-audio-4-tts`](https://docs.qwencloud.com/models/qwen-audio-4-tts)、[`qwen-audio-4-asr`](https://docs.qwencloud.com/models/qwen-audio-4-asr) 与 [`qwen-audio-4-asr-streaming`](https://docs.qwencloud.com/models/qwen-audio-4-asr-streaming)。
- [蚂蚁集团 `LLaDA3.0-Live`](https://huggingface.co/inclusionAI/LLaDA3.0-Live) - 🆕 🇨🇳 **2026-12-28 至 12-30（Apache-2.0 非门控开放权重；[`arXiv:2612.44721`](https://arxiv.org/abs/2612.44721)）**。蚂蚁集团 / inclusionAI 开源实时全双工语音到语音 MoE 扩散语音智能体（[GitHub](https://github.com/inclusionAI/LLaDA3.0-Live)）。
- [字节跳动 SeedWorld 1.0 Preview](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) - 🆕 🇨🇳 **2026-12-29（受邀企业预览与候补名单）**。字节跳动 Seed 交互式世界模型预览版（暂无公开定价、权重或许可证）。
- [原力灵机 Dexmal `DM1-Flash`](https://huggingface.co/Dexmal/DM1-Flash) - 🆕 🇨🇳 **2026-12-25 至 12-30（Apache-2.0 非门控开放权重；[`arXiv:2612.44337`](https://arxiv.org/abs/2612.44337)）**。基于 `Qwen3.5-4B` 微调的 5B（约 5.4B）VLA 机器人基础模型，统一推理与闭环运动控制（[`dexmal/opendm`](https://github.com/dexmal/opendm)）。
- [Valen-Decision-1.5 系列（0.8B–27B）](https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B) - 🆕 🇨🇳 **2026-12-12（[arXiv:2612.19976](https://arxiv.org/abs/2612.19976)、[项目主页](https://valen-team.github.io/)）**。基于 Qwen3.5/Qwen3.8 的 Apache-2.0 五尺寸非思考型（“系统一”）多模态决策模型家族（`0.8B`/`2B`/`4B`/`9B`/`27B`，含 BF16、ONNX 与 GGUF）及 `JevalKit`，单次前向传播返回谓词/选项/序数校准概率（评测成绩为论文报告；机构署名仅标 Valen Team / 万澜）。
- [InternLM Sage-Decision-1.5 系列（0.8B–27B）](https://huggingface.co/internlm/Sage-Decision-1.5-9B) - 🆕 🇨🇳 **2026-12-15（Hugging Face 静默发布，暂无官方博文）**。五款基于 Qwen3.5 微调的 Apache-2.0 多模态原生结构化决策模型（`0.8B`/`2B`/`4B`/`9B`/`27B`），单次前向传播即可针对命名 Schema 问题输出校准概率分布（最多 1,203 选项，无需自由文本生成）；模型卡 Public Decision Index 0.3 成绩为自报。
- [中国电信（TeleAI）Xing-VL2.0-Decision-20261215](https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215) - 🆕 🇨🇳 **2026-12-15（Hugging Face 静默发布，暂无新闻稿）**。基于 `Qwen/Qwen3.8-27B` BF16 的 Apache-2.0 开放权重多模态单选分类模型（1–4 张图、1–255 选项、32K 输入、内置 PP-OCRv6-small）；模型卡 Decision Index 0.3 公开视觉套件得分（83.84）为自报。
- [MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) - OpenBMB / 面壁智能 Apache-2.0 端侧稀疏 MoE 智能体底座（2026-12-03）：总参数 15B / 激活 2.5B，512K 上下文，支持工具调用；在 2026 年 CMO 决赛 AI 测试中获 123/126 分及官方金牌认定（首个 IMO+CMO 双金牌端侧模型，[北京市科委/中关村](https://www.ncsti.gov.cn/kjdt/xwjj/202612/t20261204_267553.html)）。
- [MiniMax M4](https://www.minimax.io/blog/m4) - 原生多模态 2.74T / 66B 激活 MoE，1M 上下文（2026-12-04；按量计费 `MiniMax-M4-Highspeed` 档位提速约 2–3 倍，每百万 token $1.60/$6.20；支持华为昇腾 950DT 与平头哥真武 M890 部署；首发为托管 API，截至 12/17 开放权重仍未发布；12 月 11 日分级发布开放受控 **MIM** 小范围内测；12 月 13 日 M Plan 新增 DeepSeek V4.1 Flash 并停售旧 Token Plan）。
- [ERNIE 5.5 Flash Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) - Apache-2.0 开放权重（2026-11-23）；280B / 14B 激活 MoE，1M 上下文。
- [ERNIE-5.5-Flash-Base](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base) - 预训练终点 Base 权重（2026-11-05）：280B / 14B 激活，33.5T tokens，1M 推理上下文；自定义非 OSI ERNIE 5.5 Flash Base Model License v1.0。
- [Kimi K3.2 Flash（`k3.2-flash`）](https://www.kimi.ai/blog/kimi-k3-2-flash) - 🆕 🇨🇳 **2026-12-21 至 12-22（自助 API 已依 2026 年 12 月[平台更新日志](https://platform.kimi.ai/docs/platform-changelog)正式上线，2026-12-31 复核；开放权重仍未发布）**。1M 上下文多模态 Flash 模型，统一计价每百万 **`$0.30 / $1.20`**（缓存输入 **`$0.006`**；[API 快速开始](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)，Tier0 并发 3 / RPM 10；12/25 起亦上线 [Vercel AI Gateway](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)；图像/视频输入、五档 `reasoning_effort`、适配华为昇腾 950DT 与平头哥真武 M890）。
- [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) - Kimi K3 后训练开放权重检查点（2026-11-02）；采用自定义 Kimi K3.1 Pro License。
- [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) - 开放权重多模态 MoE；采用自定义 Kimi K3 License（**2026-12-18 已在 GitHub Copilot 退役**；Kimi Code Plan 原定 2026-12-18 20:00 UTC+8 下线 `k3`/`k3-256k` 时点已过但截至晚间 UTC 文档仍标“即将下线”；HF 权重仍可用）。
- [Qwen3.8 family](https://huggingface.co/Qwen/Qwen3.8-27B) - 27B采用Apache-2.0；完整Max与Flash-Next检查点另有Qwen许可条款。
- [GLM-5.3 / GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3) - 均已提供可下载权重；GLM-5.3为自定义许可，Flash为MIT。
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) - 2026-12-03 发布的 Apache-2.0 开放权重；35B / 3B 激活。
- [GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4) - 托管旗舰（2026-12-05 核对文档）；**2026-12-23** 在 Hugging Face 发布非门控 754B 公开权重（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4)），采用非 OSI 自定义 [GLM-5.4 License](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（关联方营收超 10 亿美元的商业 MaaS 须通过 Z.ai 安全审查）。
- [DeepSeek V4](https://api-docs.deepseek.com/quick_start/pricing/) - 当前 API 检查点为 V4.1-Flash-1214（`deepseek-flash`，[Hugging Face MIT 权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)）与 V4-Pro-0813；旧版 `deepseek-v4-flash` 与 `deepseek-v4-flash-vision-exp` 已于 2026-09-10 退役。
- [Seed 2.1](https://seed.bytedance.com/en/seed2_1) - 字节跳动通用Agent与编程模型；访问方式以官方模型页面为准。

---

## 📝 横向对比表

*38 张决策对照表，覆盖 2026 年最常见的“该选哪个”问题。事实、价格与许可证均于 2026-12-09 对照一手来源核验；一行只是起点，不是基准测试结论。✅ 支持 · ⚠️ 部分支持或付费附加 · ❌ 不支持 · — 未核实。*

### 🏗️ Agent 框架

| 框架 | 语言 | 用途 | 许可证 | 多 Agent | 状态 / 持久化 | 人工介入 | MCP / A2A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Python / JS | 有状态图编排 | MIT | ✅ 图与子图 | ✅ checkpoint | ✅ 中断 | ✅ MCP；A2A 适配器 |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Python | Crew 团队 + 事件驱动 Flow | MIT | ✅ crew 与 flow | ⚠️ 按 flow 保存状态 | ✅ 人工输入 | ⚠️ MCP 工具 |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Python / .NET / Go | Agent 与图工作流 | MIT | ✅ | ✅ checkpoint / 恢复 | ✅ 审批 | ✅ MCP + A2A |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Python / TS | 交接、护栏、追踪 | MIT | ✅ 交接 | ✅ 会话 | ✅ 审批 | ✅ MCP；A2A 适配器 |
| [Google ADK](https://github.com/google/adk-python) | Python | 工具、工作流、组合 | Apache-2.0 | ✅ | ⚠️ 会话服务 | ✅ 回调 | ✅ MCP + A2A |
| [Mastra](https://github.com/mastra-ai/mastra) | TypeScript | Agent、工作流、记忆 | Apache-2.0 核心 | ✅ | ✅ 存储适配器 | ✅ 挂起 / 恢复 | ✅ MCP |
| [Agno](https://github.com/agno-agi/agno) | Python | Agent、团队、知识 | Apache-2.0 | ✅ 团队 | ✅ 会话 | ✅ | ✅ MCP |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Python | 类型化 Agent + 结构化输出 | MIT | ✅ | ⚠️ 消息历史 | ✅ 延迟工具 | ✅ MCP |
| [Strands Agents](https://github.com/strands-agents/harness-sdk) | Python / TS | 模型驱动 Agent | Apache-2.0 | ✅ 图 / 集群 | ⚠️ 会话管理 | ✅ | ✅ MCP + A2A |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | C# / Python / Java | 企业 Agent 集成 | MIT | ✅ | ✅ | ⚠️ | ✅ MCP |
| [Koog](https://github.com/JetBrains/koog) | Kotlin / Java | JVM Agent 框架 | Apache-2.0 | ✅ | ✅ 快照 | ✅ | ✅ MCP |
| [Embabel Agent](https://github.com/embabel/embabel-agent) | JVM（Kotlin / Java） | 类型安全的 JVM Agent | Apache-2.0 | ✅ 图 | ⚠️ | ✅ | ✅ MCP 客户端 |
| [DSPy](https://github.com/stanfordnlp/dspy) | Python | 类型化模型程序 + 优化器 | MIT | ⚠️ 模块组合 | ❌ | ⚠️ | ⚠️ 经工具 |

---

### 📦 Agent 框架 — TypeScript / JavaScript

| 框架 | 用途 | 许可证 | 状态 / 记忆 | MCP | 托管选项 |
| --- | --- | --- | --- | --- | --- |
| [Mastra](https://github.com/mastra-ai/mastra) | Agent、工作流、记忆 | Apache-2.0 核心 | ✅ 存储适配器 | ✅ | ✅ Mastra Cloud |
| [Vercel AI SDK](https://github.com/vercel/ai) | 模型集成、工具循环、UI 流式 | Apache-2.0 | ⚠️ 经存储 | ✅ | ⚠️ 经 Vercel |
| [Vercel Eve](https://github.com/vercel/eve) | 文件系统优先的 Agent 服务 | Apache-2.0 | ✅ 持久状态 | ✅ | ✅ Vercel |
| [LangChain.js](https://github.com/langchain-ai/langchainjs) | 模型与检索器集成 | MIT | ⚠️ 经 LangGraph.js | ✅ | ✅ LangSmith |
| [Genkit](https://github.com/genkit-ai/genkit) | 类型化生成与 Agent 流 | Apache-2.0 | ⚠️ | ✅ | ✅ Firebase / Cloud Run |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-js) | 交接、护栏、实时 | MIT | ✅ 会话 | ✅ | ✅ OpenAI Responses |
| [Rivet](https://github.com/Ironclad/rivet) | 可视化图构建器 | MIT | ⚠️ | ❌ | ⚠️ Rivet Cloud |
| [VoltAgent](https://github.com/VoltAgent/voltagent) | Agent 框架 + 控制台 | MIT | ✅ 记忆适配器 | ✅ | ✅ VoltAgent Cloud |

---

### 🔗 Agent 协议 — MCP、A2A 与 ACP

| 协议 | 维护方 | 用途 | 传输 | 许可证 | 采用 / 状态 |
| --- | --- | --- | --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/) | Agentic AI Foundation | Agent 的工具、资源、提示 | stdio / 可流式 HTTP | MIT; new spec text Apache-2.0 | ✅ 事实上的工具标准；2026-07-28 规范 |
| [A2A](https://a2a-protocol.org/) | Linux Foundation | Agent 间任务委派 | HTTP/SSE 上的 JSON-RPC 2.0、gRPC、HTTP/REST | Apache-2.0 | ✅ 跨厂商；1.x |
| [ACP](https://github.com/agentclientprotocol/agent-client-protocol) | Zed Industries | 编辑器 ↔ 编程 Agent 协议 | JSON-RPC over stdio | Apache-2.0 | ⚠️ 编辑器生态 |
| [AGENTS.md](https://agents.md/) | 开放约定 | 仓库级 Agent 指令 | Markdown 文件 | 开放约定 | ✅ 编程 Agent 广泛读取 |
| [AP2](https://ap2-protocol.org/) | Google + 合作伙伴 | Agent 支付与授权 | HTTP + 签名授权 | Apache-2.0 | 🧪 试点 |
| [x402](https://github.com/x402-foundation/x402) | x402 Foundation | HTTP 402 机器支付 | HTTP 头 | Apache-2.0 | ⚠️ Agent 商务细分 |
| [WebMCP](https://webmachinelearning.github.io/webmcp/) | W3C 社区 | 向浏览器 Agent 暴露站点操作 | 浏览器 API | W3C 草案 | 🧪 早期草案 |
| [WAG](https://claude.com/resources/articles/workload-authorization-grant) | Anthropic + IETF 草案 | 限定范围的工作负载授权 | 基于 OAuth | IETF 草案 | 🧪 beta |

---

### 🧪 沙箱（运行 Agent 生成代码）

| 工具 | 用途 | 隔离 | 快照 / 持久化 | 部署 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [E2B](https://github.com/e2b-dev/E2B) | 代码执行沙箱 | Firecracker 微虚拟机 | ✅ 文件系统快照 | 托管或自托管 | Apache-2.0 |
| [Daytona](https://github.com/daytonaio/daytona) | Agent 开发环境 | 容器 / 虚拟机 | ✅ 工作区快照 | 托管服务 | 历史快照另有许可证；当前核心闭源 |
| [Modal](https://modal.com/) | 无服务器 GPU + 沙箱 | gVisor 式隔离 | ✅ 卷 | 托管云 | 商业服务 |
| [Microsandbox](https://github.com/superradcompany/microsandbox) | 本地微虚拟机 | 微虚拟机 | ⚠️ | 自托管 | Apache-2.0 |
| [SandboxFusion](https://github.com/bytedance/SandboxFusion) | 多语言评测 | 容器 | ❌ | 自托管 | Apache-2.0 |
| [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | 沙箱 API 与网络控制 | 可选运行时 | ✅ | Docker / Kubernetes | Apache-2.0 |
| [Strands Box](https://github.com/strands-agents/box) | 带动作策略的 OS 级沙箱 | OS 沙箱 + 策略 | ⚠️ | 自托管（预览） | Apache-2.0 |
| [Northflank](https://northflank.com/) | 构建 / 部署 Agent 负载 | 容器 + 虚拟机 | ✅ | 托管或 BYOC | 商业服务 |
| [Firecracker](https://github.com/firecracker-microvm/firecracker) | 微虚拟机原语 | KVM 微虚拟机 | ⚠️ 自带管理 | 自托管 | Apache-2.0 |

冷启动数据从略：结果取决于镜像、区域、资源和热缓存状态。

---
### ☁️ Agent 托管运行时

| 运行时 | 用途 | 模型接入 | 扩缩容 | 部署 | 许可证 / 条款 |
| --- | --- | --- | --- | --- | --- |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | 托管 Agent 运行时与工具 | Bedrock + 外部模型 | ✅ 会话隔离、自动扩缩 | AWS 托管 | 商业 |
| [Gemini platform Agent Runtime](https://docs.cloud.google.com/gemini/platform/scale) | 部署与运营 Agent | Gemini | ✅ 托管 | Google Cloud | 商业 |
| [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | 带企业管控的托管 Agent | Azure OpenAI + 目录 | ✅ 托管 | Azure | 商业 |
| [Cloudflare Agents](https://github.com/cloudflare/agents) | Workers 上的有状态 Agent | Workers AI + 外部 API | ✅ Durable Objects | Cloudflare 边缘 | MIT SDK；服务条款 |
| [LangSmith Agent Server](https://docs.langchain.com/langsmith/deploy-overview) | 部署 LangGraph 及其他 Agent 框架 | 任意供应商 | ✅ 水平扩展 | 托管云、混合或自托管 | 商业（云端为 Plus 或 Enterprise） |
| [Vercel Eve](https://github.com/vercel/eve) | 将 Agent 目录编译为服务 | 任意模型 | ✅ 无服务器 | Vercel | Apache-2.0 |
| [E2B](https://github.com/e2b-dev/E2B) | 沙箱化执行主机 | 模型无关 | ✅ 按沙箱 | 托管或自托管 | Apache-2.0 |
| [Modal](https://modal.com/) | Agent 无服务器算力 | 模型无关 | ✅ 突发 GPU / CPU | 托管云 | 商业 |
| [Fly Machines](https://fly.io/docs/machines/) | 快速启动微虚拟机 | 模型无关 | ✅ 按机器 | 托管 | 商业 |

---

### 🌐 浏览器 Agent 栈

| 工具 | 用途 | MCP 服务器 | 托管选项 | 隔离 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Browser Use](https://github.com/browser-use/browser-use) | 模型驱动的浏览器自动化 | ⚠️ 社区 | ✅ Browser Use Cloud | 本地或云浏览器 | MIT |
| [Stagehand](https://github.com/browserbase/stagehand) | act / extract / observe 原语 | ⚠️ | ✅ Browserbase | 本地或托管 | MIT |
| [Steel Browser](https://github.com/steel-dev/steel-browser) | 浏览器会话与自动化 API | ✅ | ✅ Steel Cloud | 自托管或云 | Apache-2.0 |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | 视觉驱动的浏览器工作流 | ⚠️ | ✅ Skyvern Cloud | 自托管或云 | AGPL-3.0 |
| [AgentQL](https://github.com/tinyfish-io/agentql) | 语义抽取与自动化 | ✅ | ✅ TinyFish | 托管 API | MIT SDK；服务条款 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | 经 MCP 提供可访问性快照与操作 | ✅ 原生 | ❌ | 本地浏览器 | Apache-2.0 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 经 MCP 检查与调试 DevTools | ✅ 原生 | ❌ | 本地 Chrome | BSD-3-Clause |
| [OpenCLI](https://github.com/jackwener/OpenCLI) | 已登录 Chrome 的自动化桥 | ✅ | ❌ | 本地 CLI / MCP | Apache-2.0 |
| [Browserbase](https://www.browserbase.com/) | 无头浏览器基础设施 | ✅ | ✅ 托管 | 云浏览器 | 商业服务 |

---

### 💻 编程 Agent —— 头部选择

| Agent | 形态 | 归属 | 默认模型 | 本地模型 | MCP | 计费模式 |
| --- | --- | --- | --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/overview) | CLI / IDE / 桌面 | Anthropic | Pro、Max、Ultra、Team 与 Anthropic API 上为 Opus 5.6；Enterprise 在获准前仍为 Opus 5.5；Microsoft Foundry 默认为 Sonnet 5.6；Fable 5.2 需显式选择 | ❌ | ✅ | 套餐或 API 用量 |
| [Codex CLI](https://github.com/openai/codex) | CLI / IDE / 云 | OpenAI | 若列出则用 GPT-6.3 Astra；日常编程用 GPT-6.2 Sol | ⚠️ 经供应商 | ✅ | 客户端开源；模型另计费 |
| [Cursor](https://www.cursor.com/) | IDE / CLI / 云 | Anysphere | 多模型路由 | ❌ | ✅ | 订阅 + 用量 |
| [Cline](https://github.com/cline/cline) | IDE | 开源 | 任意供应商 | ✅ | ✅ | 客户端免费；供应商计费 |
| [Aider](https://github.com/Aider-AI/aider) | CLI | 开源 | 任意供应商 | ✅ | ⚠️ | 客户端免费；供应商计费 |
| [Devin](https://devin.ai/) | 云 / 桌面 | Cognition | 专有混合 | ❌ | ✅ | Free $0；Pro $20/month；Max $200/month；Teams $80/month 固定价，最多 100 名成员，另加按需额度 |
| [OpenHands](https://github.com/OpenHands/OpenHands) | 自托管 / 云 | 开源 | 任意供应商 | ✅ | ✅ | 核心免费；算力与模型另计 |
| [GitHub Copilot](https://github.com/features/copilot) | IDE / CLI / 云 | GitHub | 多模型 | ❌ | ✅ | 按席位套餐 |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | CLI | Google | Auto：Gemini 3 preview 或 Gemini 2.5；Gemini 4 不是 CLI 默认 | ⚠️ | ✅ | Code Assist Standard / Enterprise 或 Code Assist for GitHub；无免费额度（已于 2026-06-18 迁移） |
| [OpenCode](https://github.com/anomalyco/opencode) | CLI | 开源 | 任意供应商 | ✅ | ✅ | 客户端免费；供应商计费 |

基准结果必须注明具体模型、评测工具、数据集版本与评测日期；它们不是编辑器或 CLI 的永久属性。

---

### 🧑‍💻 编程 Agent —— 深度对比

| Agent | 类型 | 模型 | 本地模型 | MCP | 后台 Agent | 定价 | 开源 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/overview) | CLI / IDE / 桌面 | Claude Opus 5.6（Enterprise 在获准前默认仍为 Opus 5.5）、Fable 5.2、Sonnet 5.6 | ❌ | ✅ | ✅ 云任务 | Pro / Max / API | ❌ |
| [Codex CLI](https://github.com/openai/codex) | CLI / 云 | GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra | ⚠️ 经网关 | ✅ | ✅ Codex 云 | ChatGPT 套餐 / API | ✅ 客户端 |
| [Cursor](https://www.cursor.com/) | IDE / CLI / 云 | 前沿模型路由 | ❌ | ✅ | ✅ 云 Agent | 免费 / Pro / 团队 | ❌ |
| [Cline](https://github.com/cline/cline) | IDE（VS Code） | 任意供应商 | ✅ | ✅ | ❌ | 免费 / 用量 | ✅ |
| [Aider](https://github.com/Aider-AI/aider) | CLI | 任意供应商 | ✅ | ⚠️ | ❌ | 免费 / 用量 | ✅ |
| [OpenHands](https://github.com/OpenHands/OpenHands) | 云 / 自托管 | 任意供应商 | ✅ | ✅ | ✅ | 免费 / 云席位 | ✅ |
| [Devin](https://devin.ai/) | 云 | OpenAI、Claude、Gemini、SpaceXAI 及其他前沿模型 | ❌ | ✅ | ✅ 并行会话 | Free $0；Pro $20/month；Max $200/month；Teams $80/month 固定价，最多 100 名成员，另加按需额度（无按席位价格） | ❌ |
| [GitHub Copilot](https://github.com/features/copilot) | IDE / CLI / 云 | 多模型 | ❌ | ✅ | ✅ 编程 Agent | 按席位套餐 | ❌ |
| [Kiro](https://kiro.dev/) | IDE | 多模型 | ❌ | ✅ | ⚠️ | 按席位套餐 | ❌ |
| [Amp](https://ampcode.com/) | CLI / IDE | 多模型 | ❌ | ✅ | ⚠️ | 按用量 | ❌ |
| [goose](https://github.com/aaif-goose/goose) | CLI / 桌面 | 任意供应商 | ✅ | ✅ | ❌ | 免费 | ✅ |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent) | 自主 | 任意供应商 | ✅ | ⚠️ | ✅ 批处理 | 免费 / 用量 | ✅ |

*来源：[Claude Code 套餐](https://code.claude.com/docs/en/costs) · [Codex 定价](https://developers.openai.com/codex/pricing) · [Cursor 定价](https://cursor.com/pricing) · [Copilot 套餐](https://github.com/features/copilot/plans) · [Devin 定价](https://devin.ai/pricing)。*

---

### 📊 评估与可观测性

| 工具 | 用途 | 部署 | 许可证 | OpenTelemetry | 评测 | 提示词管理 |
| --- | --- | --- | --- | --- | --- | --- |
| [Langfuse](https://github.com/langfuse/langfuse) | 追踪、评测、提示词管理 | 云 / 自托管 | MIT 核心 | ✅ | ✅ | ✅ |
| [LangSmith](https://docs.langchain.com/langsmith/home) | 追踪、评测、部署 | 云；企业版可自托管 | 商业 | ✅ | ✅ | ✅ |
| [Braintrust](https://www.braintrust.dev/) | 实验、数据集、追踪 | SaaS；数据面可自托管 | 商业 | ✅ | ✅ | ⚠️ |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | OTel/OpenInference 追踪 | 自托管 / 托管 | Elastic-2.0 | ✅ | ✅ | ⚠️ |
| [Helicone](https://github.com/Helicone/helicone) | 网关与可观测性 | 云 / 自托管 | Apache-2.0 | ⚠️ | ⚠️ | ⚠️ |
| [DeepEval](https://github.com/confident-ai/deepeval) | 测试驱动评测库 | 本地；可选托管 | Apache-2.0 | ❌ | ✅ | ❌ |
| [Agenta](https://github.com/agenta-ai/agenta) | 面向团队的智能体工作区 | 云 / 自托管 | MIT 核心 | ⚠️ | ✅ | ✅ |
| [OpenLLMetry](https://github.com/traceloop/openllmetry) | OTel 埋点 | 库 | Apache-2.0 | ✅ | ❌ | ❌ |
| [Weights & Biases Weave](https://wandb.ai/site/weave/) | 追踪与评测 | SaaS / 自托管 | 商业 | ⚠️ | ✅ | ⚠️ |
| [AgentOps](https://www.agentops.ai/) | Agent 会话分析 | SaaS / 自托管 | 商业 | ⚠️ | ✅ | ❌ |
| [CloudWatch Omni](https://aws.amazon.com/cloudwatch/) | OTLP AI 追踪与多 Agent 观测 | AWS 托管 | 商业 | ✅ | ⚠️ | ❌ |

---

### 🧠 Agent 记忆系统

| 工具 | 用途 | 部署 | 许可证 | 图记忆 | MCP | 托管选项 |
| --- | --- | --- | --- | --- | --- | --- |
| [Mem0](https://github.com/mem0ai/mem0) | 向量 / 图存储的持久记忆 | 库 / 托管 | Apache-2.0 | ✅ | ✅ | ✅ |
| [Letta](https://github.com/letta-ai/letta) | 带托管记忆块的有状态运行时 | 自托管 / 云 | Apache-2.0 | ⚠️ | ✅ | ✅ |
| [Graphiti](https://github.com/getzep/graphiti) | 时序知识图谱 | 自托管 | Apache-2.0 | ✅ | ⚠️ | ⚠️ 经 Zep |
| [Zep](https://github.com/getzep/zep) | 托管 Agent 上下文 | 云 | 服务条款 | ✅ | ✅ | ✅ |
| [Basic Memory](https://github.com/basicmachines-co/basic-memory) | 基于 Markdown 的知识 + MCP | 本地 / 自托管 | AGPL-3.0 | ⚠️ | ✅ | ❌ |
| [Hindsight](https://github.com/hindsightai/hindsight) | retain / recall / reflect 服务 | 自托管 | MIT | ❌ | ✅ | ⚠️ |
| [LangMem](https://github.com/langchain-ai/langmem) | 面向 LangGraph 的记忆抽取 | 库 | MIT | ⚠️ | ❌ | ✅ LangSmith |
| [Supermemory](https://supermemory.ai/) | 个人记忆 API | 云 / 自托管 | 商业 | ⚠️ | ✅ | ✅ |
| [Cognee](https://github.com/topoteretes/cognee) | 图 + 向量知识记忆 | 自托管 / 云 | Apache-2.0 | ✅ | ✅ | ⚠️ |

---
### 💰 基础大模型 — API 价格与上下文窗口

*官方标准 API 费率核验至 2026-12-09。单位为每百万 token 的美元价，不含工具、税费与缓存写入。上下文窗口不等于最大输入额度。更多模型与区域端点见目录。*

| 模型 | 供应商 | 上下文 | 最大输出 | 输入 $/1M | 输出 $/1M | 模态 | 开放权重 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | OpenAI | 1.05M | 128K | $8.00 | $40.00 | 文本、图像、音频（`video_read`） | ❌ | 缓存 $0.40，写入 $10（30分）/ $20（12时）；>272K $16/$0.80/$60；持久模式 Beta |
| [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | OpenAI | 1.05M | 128K | $8.00 | $40.00 | 文本、图像 | ❌ | 缓存输入 $0.40；超过 272K 的提示词输入/缓存翻倍 |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | OpenAI | 1.05M | 128K | $2.00 | $10.00 | 文本、图像 | ❌ | 缓存输入 $0.10 |
| [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | OpenAI | 1.05M | 128K | $1.00 | $5.00 | 文本、图像 | ❌ | 缓存输入 $0.05；超过 272K 的提示词按 2 倍输入/缓存与 1.5 倍输出计费 |
| [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | OpenAI | 1.05M | 128K | $0.10 | $0.50 | 文本、图像 | ❌ | 吞吐与成本档 |
| [Claude Fable 5.2](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $8.00 | $40.00 | 文本、图像 | ❌ | 常开自适应思考；30 天数据保留 |
| [Claude Opus 5.6](https://www.anthropic.com/claude/opus) | Anthropic | 1M | 128K | $4.00 | $20.00 | 文本、图像 | ❌ | 思考常开；缓存读取 $0.20/M；GCP Fast 模式 $8/$40；Enterprise 默认关闭 |
| [Claude Sonnet 5.6](https://www.anthropic.com/claude/sonnet) | Anthropic | 1M | 128K | $2.00 | $10.00 | 文本、图像 | ❌ | 思考常开；Free 默认；缓存最高省 95%；Enterprise 默认关闭 |
| [Claude Opus 5.5](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $4.00 | $20.00 | 文本、图像 | ❌ | 思考常开；Fast 模式可用 |
| [Claude Sonnet 5.5](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $2.00 | $10.00 | 文本、图像 | ❌ | 缓存读取 $0.10/M |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/overview) | Anthropic | 1M | 128K | $0.10 | $0.50 | 文本、图像 | ❌ | 提示词 ≤100K；超出为 $0.50/$2.50 |
| [Gemini 4 Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon) | Google | 1M | 64K sync / 1M long decode | $4.00 | $20.00 | 文本、图像、音频、视频 | ❌ | 缓存输入 $0.20；不在免费档；2027-01-12 起缓存写入按 1.25× 计费 |
| [Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K sync / 1M long decode | $3.00 | $15.00 | 文本、图像、音频、视频 | ❌ | 缓存输入 $0.15；最长解码 1M |
| [Gemini Helium](https://aistudio.google.com/docs/models/gemini-helium) | Google | 1M | 65,536 默认 / 最多 1,048,576 | $1.50 | $7.50 | 文本、图像、音频、视频、文档 | ❌ | 接棒 Hydrogen；隐式缓存 $0.075（无显式缓存）；不支持 Live API |
| [Gemini 4 Hydrogen](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K sync / 1M long decode | $1.50 | $7.50 | 文本、图像、音频、视频 | ❌ | 全上下文统一费率 |
| [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K | $0.75 | $3.75 | 文本、图像、音频、视频 | ❌ | 优惠价至 2026-12-31 |
| [DeepSeek V4-Pro](https://api-docs.deepseek.com/quick_start/pricing/) | DeepSeek | 1M | 384K | $1.32 / $0.66 | $3.96 / $1.98 | 文本 | ✅ | 高峰 / 低谷；缓存未命中 |
| [DeepSeek V4.1-Flash](https://api-docs.deepseek.com/quick_start/pricing/) | DeepSeek | 1M | 384K | $0.30 / $0.15 | $1.20 / $0.60 | 文本、图像 | ✅ | 高峰 / 低谷；`deepseek-flash`（1214） |
| [GLM-5.4](https://docs.z.ai/guides/overview/pricing) | Z.ai | 1M | 128K | $1.40 | $4.40 | 文本、图像、视频、文件 | ✅ | 缓存输入 $0.26；754B 非门控权重采用自定义 GLM-5.4 License |
| [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) | Amazon Bedrock | 1M | 128K | $1.00 | $3.00 | 文本 | ✅ | 缓存输入 $0.03；在 Amazon Bedrock 上输出超过 400 token/秒 |

*来源：[OpenAI 定价](https://developers.openai.com/api/docs/pricing) · [Anthropic 定价](https://platform.claude.com/docs/en/about-claude/pricing) · [Gemini 定价](https://ai.google.dev/gemini-api/docs/pricing) · [DeepSeek 定价](https://api-docs.deepseek.com/quick_start/pricing/) · [Z.ai 定价](https://docs.z.ai/guides/overview/pricing) · [AWS Ergo](https://www.aboutamazon.com/amazon-ergo)。表中 GPT-6 模型在 272K 以上按 2 倍输入/缓存与 1.5 倍输出计费。Gemini 3.8 Flash 将于 2027-01-01 调整为 $1.50/$7.50。缓存、批量、区域与服务档位差异请重新核对链接费率。*

---

### 💻 基础大模型 — 本地部署

*许可证与可得性核验至 2026-12-09。存储为算术示意：已公布总参数 × 0.5 字节，按十进制 GB；既不是实测 Q4 构建体积，也不是最低 GPU 要求。*

| 模型 | 参数量 | 4-bit 存储 | 上下文 | 官方权重 | 许可证 | 模态 |
| --- | --- | --- | --- | --- | --- | --- |
| **Gemma 4 E4B** | 约 8B 存储 | 约 4 GB | — | [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | Apache-2.0 | 文本、图像、音频 |
| **Gemma 4 12B** | 12B | 约 6 GB | — | [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) | Apache-2.0 | 文本、图像、音频 |
| **Phi-4** | 14B | 约 7 GB | — | [microsoft/phi-4](https://huggingface.co/microsoft/phi-4) | MIT | 文本 |
| **MiniCPM5-15B-A2.5B** | 15B / 激活 2.5B | 约 7.5 GB | — | [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Apache-2.0 | 文本 |
| **Gemma 4 26B A4B** | 26B / 激活 4B | 约 13 GB | — | [google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | Apache-2.0 | 文本、图像 |
| **Qwen3.8-27B** | 27B | 约 13.5 GB | — | [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Apache-2.0 | 文本、图像、视频 |
| **Gemma 4 31B** | 31B | 约 15.5 GB | — | [google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | Apache-2.0 | 文本、图像 |
| **Qwen3.6-35B-A3B** | 35B / 激活 3B | 约 17.5 GB | — | [Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Apache-2.0 | 文本、图像、视频 |
| **Qwen4-35B-A3B** | 57B（35B MoE + 20B n-gram + 2B MTP）/ 激活 3B | 约 28.5 GB（共 57B） | — | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Apache-2.0 | 文本、图像、视频 |
| **Llama 3.3 70B** | 70B | 约 35 GB | 128K | [meta-llama/Llama-3.3-70B-Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Llama Community | 文本 |
| **Mistral Small 4** | 119B / 激活 6.5B | 约 59.5 GB | 256K | [mistralai/Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Apache-2.0 | 文本、图像 |
| **Qwen3.8-Flash-Next** | 125B / 激活 6B + 51B n-gram + 4B MTP | 约 90 GB | — | [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Qwen Community 1.0 | 文本、图像、视频 |
| **Qwen3 235B A22B** | 235B / 激活 22B | 约 117.5 GB | 128K | [Qwen/Qwen3-235B-A22B](https://huggingface.co/Qwen/Qwen3-235B-A22B) | Apache-2.0 | 文本 |
| **DeepSeek V4.1-Flash** | 552B 主干 / 预填充 8B、解码 16B 激活 | 约 382 GB | 1M | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | MIT | 文本、图像 |
| **Amazon Ergo** | 1.1T / 激活 55B | 约 550 GB | 1M | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | Amazon Ergo Open-Weights License | 文本 |

还需为量化缩放系数、未量化张量、运行时缓冲与 KV 缓存预留空间。MoE 激活参数描述的是计算量，不是总权重显存。自定义权重许可证需与推理代码许可证分开阅读。

---

### ⚙️ 本地推理运行时

| 运行时 | 后端 | 平台 | OpenAI 兼容 API | 服务模式 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | llama.cpp（GGUF） | macOS / Linux / Windows | ✅ | 单用户服务 | MIT |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | GGML / GGUF | CPU + CUDA / Metal / Vulkan | ✅ `llama-server` | 可嵌入、批处理 | MIT |
| [vLLM](https://github.com/vllm-project/vllm) | PagedAttention、CUDA / ROCm | Linux GPU | ✅ | 高吞吐服务 | Apache-2.0 |
| [SGLang](https://github.com/sgl-project/sglang) | RadixAttention | Linux GPU | ✅ | 高吞吐服务 | Apache-2.0 |
| [LM Studio](https://lmstudio.ai/) | llama.cpp / MLX | macOS / Windows / Linux / iOS | ✅ | 桌面 + 本地服务 | 专有免费软件 |
| [MLX](https://github.com/ml-explore/mlx) | Metal | Apple 芯片 | ⚠️ 经封装 | 库 | MIT |
| [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | TensorRT | NVIDIA GPU | ✅ | 编译式服务 | Apache-2.0，另加列明内核上的 NVIDIA Software License Agreement |
| [LocalAI](https://github.com/mudler/LocalAI) | llama.cpp、vLLM 等 | CPU / GPU | ✅ | 自托管网关 | MIT |
| [ExLlamaV2](https://github.com/turboderp-org/exllamav2) | EXL2 量化 | NVIDIA GPU | ⚠️ 经封装 | 库 / 服务 | MIT |
| [KoboldCpp](https://github.com/LostRuins/koboldcpp) | llama.cpp 分支 | CPU / GPU | ✅ | 单文件服务 | AGPL-3.0 |

tok/s 基准取决于硬件、量化、批大小与上下文长度；请对确切构建实测，不要迷信宣传数字。

---

### 🚀 推理云与无服务器 GPU

| 供应商 | 侧重 | 计费 | OpenAI 兼容 | 专属 GPU | 条款 |
| --- | --- | --- | --- | --- | --- |
| [Together AI](https://www.together.ai/) | 开放模型推理 | 按 token / GPU 小时 | ✅ | ✅ | 商业 |
| [Fireworks AI](https://fireworks.ai/) | 高速开放模型服务 | 按 token / GPU 小时 | ✅ | ✅ | 商业 |
| [Groq](https://groq.com/) | LPU 低延迟推理 | 按 token | ✅ | ✅ 裸金属，包括 NVIDIA Groq 3 LPX 与 Vera Rubin，以及 LPU 推理 | 商业 |
| [Cerebras](https://www.cerebras.ai/) | 晶圆级推理 | 按 token | ✅ | ❌ | 商业 |
| [Replicate](https://replicate.com/) | 模型托管与微调 | 按秒 | ⚠️ | ✅ | 商业 |
| [Baseten](https://www.baseten.co/) | 生产级模型服务 | 按分钟 / token | ✅ | ✅ | 商业 |
| [Modal](https://modal.com/) | 无服务器 GPU + 沙箱 | 按秒 | ⚠️ | ✅ | 商业 |
| [RunPod](https://www.runpod.io/) | GPU 实例与无服务器 | 按秒 / 小时 | ⚠️ | ✅ | 商业 |
| [Lambda](https://lambda.ai/) | GPU 云 | 按 GPU 小时 | ⚠️ | ✅ | 商业 |
| [CoreWeave](https://www.coreweave.com/) | GPU 基础设施 | 按 GPU 小时 | ⚠️ | ✅ | 商业 |
| [Nebius](https://nebius.com/) | GPU 云 + AI Studio | 按 GPU 小时 / token | ✅ | ✅ | 商业 |
| [DeepInfra](https://deepinfra.com/) | 低价开放模型推理 | 按 token | ✅ | ⚠️ | 商业 |

---

### 🚪 LLM 网关与路由

| 网关 | 路由 / 回退 | 缓存 | 可观测性 | 部署 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [LiteLLM](https://github.com/BerriAI/litellm) | ✅ 100+ 供应商、重试 | ✅ 精确 + 语义 | ✅ 钩子 | 自托管 / 代理 | MIT 核心 |
| [OpenRouter](https://openrouter.ai/) | ✅ 400+ 模型、供应商回退 | ⚠️ 供应商缓存 | ✅ 活动 | 托管 | 商业 |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway) | ✅ 条件路由 | ✅ | ✅ | 自托管 / 云 | MIT |
| [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) | ✅ | ✅ | ✅ 分析 | Cloudflare | 商业 |
| [Kong AI Gateway](https://docs.konghq.com/gateway/latest/ai-gateway/) | ✅ | ✅ | ✅ | 自托管 / Konnect | Apache-2.0 核心 |
| [Helicone](https://github.com/Helicone/helicone) | ⚠️ 代理 | ✅ | ✅ | 云 / 自托管 | Apache-2.0 |
| [Bifrost](https://github.com/maximhq/bifrost) | ✅ | ✅ | ✅ | 自托管 | Apache-2.0 |
| [Amazon Bedrock Gateway](https://aws.amazon.com/bedrock/) | ✅ 智能路由 | ✅ | ✅ | AWS 托管；预览版（访问申请表） | 商业 |
| [Agent Router](https://github.com/theagentrouter/agent-router) (formerly Envoy AI Gateway) | ✅ | ⚠️ | ✅ | Kubernetes | Apache-2.0 |
| [Traefik AI Gateway](https://doc.traefik.io/traefik/) | ⚠️ | ❌ | ✅ | 自托管 | MIT |

---
### 🎙️ 语音与音频模型

*能力核验至 2026-12-11。STT、TTS 与语音到语音是不同产品；延迟取决于端点检测、传输与负载，因此不给出统一的毫秒排名。*

| 模型 / API | 任务 | 部署 | 许可证 | 流式 | 实时 API | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| [Eleven v4](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4) | 语音生成 | 托管 | 供应商条款 | ✅ | ✅ ElevenAgents | 表现力强的 TTS |
| [Whisper large-v3](https://github.com/openai/whisper) | 语音识别 | 开放权重 | MIT | ⚠️ 经封装 | ❌ | 离线转写 |
| [Deepgram Nova-3](https://developers.deepgram.com/docs/models-languages-overview) | 语音识别 | 托管 | 供应商条款 | ✅ | ✅ Voice Agent API | Aura 是独立 TTS |
| [Gemini 4 Live](https://ai.google.dev/gemini-api/docs/live) | 语音到语音 | 托管 | 供应商条款 | ✅ | ✅ | 语音；翻译是 gemini-4-live-translate |
| [GPT-Realtime-2.1](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) | 语音到语音 | 托管 | 供应商条款 | ✅ | ✅ | 文本/音频分开计费 |
| [Meta Muse Realtime Voice](https://dev.meta.ai/docs/muse-realtime-voice) | 语音到语音 | 托管 | 供应商条款 | ✅ | ✅ | 会话 $0.02/分钟 + 委派 token；11 语种、200+ 音色、60 分钟上限 |
| [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | 语音识别 | 开放权重 | Apache-2.0 | ✅ | ⚠️ | 流式与离线 |
| [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) | 语音生成 | 开放权重 | Apache-2.0 | ✅ | ⚠️ | Base、CustomVoice、VoiceDesign |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | 语音生成 | 开放权重 | Apache-2.0 | ⚠️ | ❌ | 紧凑本地 TTS |
| [Voxtral Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) | 语音识别 | 开放权重 | Apache-2.0 | ✅ | ✅ | 流式转写 |
| [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) | 语音生成 | 开放权重 | CC-BY-NC-4.0 | ✅ | ⚠️ | 自 2026-10-31 起弃用；CC BY-NC 4.0，未授予商业使用。页面点名的后继是 Voxtral Mini TTS 3。 |
| [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 语音识别 | 开放权重 | Apache-2.0 | ⚠️ | ❌ | 2B，14 种语言，带时间戳 |
| [Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) | 语音生成 | 开放权重 | Apache-2.0 | ⚠️ | ❌ | 43 语言紧凑 TTS |
| [Gemini Transcribe 1](https://aistudio.google.com/docs/models/gemini-transcribe-1) | 语音识别 | 托管 | 供应商条款 | ❌（批处理） | ❌ | 最长 8 小时、93 语种、$1.25/$7.50 每百万（约 $0.0032/分）；免费档用于改进 Google 产品 |
| [Gemini Transcribe Live 1](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) | 语音识别 | 托管 | 供应商条款 | ✅ | ✅ Live API | 88 语种、8/16 kHz PCM、10 分钟会话、$2.50/$15 每百万（约 $0.0064/分） |
| [MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) | 语音识别 | 托管 | 供应商条款 | ❌（批处理） | ❌ | 65 语种、最多 1 万关键词、说话人分离、$0.10/音频小时（厂商自报 <6 秒/小时） |
| [MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) | 语音到语音 | 托管 | 供应商条款 | ✅ | ✅ | Foundry 限量访问预览；公开预览前不计费。开始计费后基础价 $0.01/音频分钟；推理另行计费 |

LiveKit Agents、Pipecat、Vapi、Retell 等语音 Agent 框架封装上述模型；其延迟既来自模型，也来自传输与编排。

---

### 🎨 图片生成模型

*2026-12-09 快照。请在同一任务、尺寸与质量设置下比较；单一“每张图”价格在按 token 计费和订阅制之间并不可比。*

| 模型 | 访问方式 | 主要用途 | 价格 | 许可证 | 状态 |
| --- | --- | --- | --- | --- | --- |
| [Nano Banana 3](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3) | 托管 | 1K–8K 生成、透明、图层拆分 | $0.0336 / 1K；$0.3402 / 8K | 供应商条款 | ✅ 当前 |
| [Nano Banana Pro](https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-image) | 托管 | 图像生成 / 编辑 | — | 供应商条款 | ✅ 当前 |
| [gpt-image-2.6-sunburst / gpt-image-2.6-flare](https://developers.openai.com/api/docs/guides/image-generation) | 托管 | 生成与编辑 | — | 供应商条款 | ✅ 当前；`gpt-image-2` 已弃用 |
| [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) | 托管 | 版式与设计 | — | 供应商条款 | ✅ 当前（5.0 Pro 为上一版） |
| [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1) | API | 生成与参考编辑 | $0.015–$0.030 / MP | Pro / Dev / Klein 不同 | ✅ 当前 |
| [Midjourney V8.1](https://updates.midjourney.com/alpha-changelog-9-2-26/) | Web | 生成与编辑 | 订阅制 | 供应商条款 | ⚠️ V8.2 Edit 为 alpha |
| [Ideogram 4.6](https://ideogram.ai/models/4.6-dev/) | 托管 / 量化权重 | 排版与布局 | — | 4.6 Non-Commercial（<$1M）；代码 Apache-2.0 | ✅ 当前（4.6 Dev） |
| [Stable Diffusion 3.5](https://huggingface.co/stabilityai/stable-diffusion-3.5-large) | 开放权重 | 自托管生成 | 硬件成本 | Stability AI Community | ⚠️ 较旧 |
| [Qwen-Image-3.0-Pro](https://docs.qwencloud.com/changelog/models) | 托管 | 密集版式、小字号 | — | 供应商条款 | ✅ 当前 |
| [Unlimited SVG](https://github.com/baidu/Unlimited-SVG) | 开放权重 | 图转可编辑 SVG | 硬件成本 | MIT | ✅ 当前 |

---

### 🎥 视频生成模型

*2026-12-09 快照。原生片段时长、延长链、编辑器时间线与放大分辨率是不同的限制；本表不把它们拼成一个虚构的最大值。*

| 模型 | 工作流 | 部署 | 原生音频 | 最长片段 | 许可证 / 状态 |
| --- | --- | --- | --- | --- | --- |
| [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni) | 生成 + 编辑 | 托管 | ✅ | 15s | ✅ 自 2026-12-10 起 1.1 路由到此 |
| [Veo 3.1](https://ai.google.dev/gemini-api/docs/veo) | 带音频视频 | 托管 | ✅ | 4 / 6 / 8s | Gemini API 预览已于 2026-10-22 关闭；GA 仍在 Gemini Enterprise Agent Platform；Gemini API 替代为 gemini-omni-1.2-flash |
| [Runway Gen-4.5](https://docs.dev.runwayml.com/guides/models/) | 文 / 图生视频 | 托管 | ⚠️ | — | ✅ `gen4.5` |
| [Runway Aleph 2.0](https://docs.dev.runwayml.com/guides/models/) | 视频编辑 | 托管 | ⚠️ | — | ✅ `aleph2` |
| [Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) | 带音频生成 | 托管 | ✅ | 45s | ⚠️ 订阅者预览；面向部分企业的 API；完整版 4.5 尚未发布 |
| [Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) | 参考引导视频 | 托管 | ✅ | 30s 单次 | ✅ 延长为独立功能 |
| [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 视频 + 立体声 | 开放权重 | ✅ | 15s; 已发布权重为 768p（2K 重生成模块未开源） | ⚠️ 自定义许可证 |
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | 多镜头视频/音频 | 开放权重 | ✅ | — | ⚠️ 自定义商用条款 |
| [HappyWan](https://docs.qwencloud.com/models/happywan) | 参考视频 + 延长 | 托管 | ⚠️ | 45s 单次 | ✅ 480P–1080P |

---

### 🔍 RAG 框架

| 框架 | 用途 | 解析 | 向量存储 | Agent 化 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 摄取、索引、检索、Agent | ✅ LlamaParse | ✅ 多种 | ✅ | MIT |
| [LangChain](https://github.com/langchain-ai/langchain) | 模型、加载器与检索器集成 | ⚠️ 经加载器 | ✅ 多种 | ✅ | MIT |
| [Haystack](https://github.com/deepset-ai/haystack) | 可组合搜索与 RAG 流水线 | ⚠️ 经转换器 | ✅ 多种 | ✅ | Apache-2.0 |
| [RAGFlow](https://github.com/infiniflow/ragflow) | 文档解析 + 检索平台 | ✅ 深度 OCR | ✅ 内置 | ✅ | Apache-2.0 |
| [Cognee](https://github.com/topoteretes/cognee) | 图 + 向量知识 | ⚠️ | ✅ 图 | ✅ | Apache-2.0 |
| [txtai](https://github.com/neuml/txtai) | 嵌入搜索与工作流 | ⚠️ | ✅ 内置 | ⚠️ | Apache-2.0 |
| [LightRAG](https://github.com/HKUDS/LightRAG) | 基于图的检索 | ❌ | ✅ 图 | ⚠️ | MIT |
| [R2R](https://github.com/SciPhi-AI/R2R) | 生产级 RAG API | ✅ | ✅ | ✅ | MIT |

---

### 🗄️ 向量数据库

| 数据库 | 用途 | 混合检索 | 部署 | 托管云 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Qdrant](https://github.com/qdrant/qdrant) | 过滤与混合检索 | ✅ | 自托管 / 云 | ✅ | Apache-2.0 |
| [Weaviate](https://github.com/weaviate/weaviate) | 关键词 + 向量搜索 | ✅ | 自托管 / 云 | ✅ | BSD-3-Clause 或 Weaviate License |
| [Pinecone](https://www.pinecone.io/) | 托管向量数据库 | ✅ | 托管 | ✅ | 商业服务 |
| [Chroma](https://github.com/chroma-core/chroma) | 嵌入数据库 | ⚠️ | 本地 / 服务 | ❌ Chroma Cloud 读已于 2026-12-22 停止 | Apache-2.0 |
| [Milvus](https://github.com/milvus-io/milvus) | 分布式向量数据库 | ✅ | 自托管 / 云 | ✅ Zilliz | Apache-2.0 |
| [pgvector](https://github.com/pgvector/pgvector) | Postgres 向量扩展 | ⚠️ 经 Postgres FTS | Postgres | ✅ 多家 | PostgreSQL |
| [FAISS](https://github.com/facebookresearch/faiss) | 相似度检索库 | ❌ | 嵌入式 | ❌ | MIT |
| [LanceDB](https://github.com/lancedb/lancedb) | 嵌入式多模态向量库 | ✅ | 嵌入式 / 云 | ✅ | Apache-2.0 |

---

### 📄 文档解析与 OCR

| 工具 | 输入 | 输出 | 表格 / 版面 | 部署 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Docling](https://github.com/docling-project/docling) | PDF、DOCX、PPTX、HTML | Markdown / JSON | ✅ | 本地 / 库 | MIT |
| [Unstructured](https://github.com/Unstructured-IO/unstructured) | PDF、HTML、Office | 元素 / JSON | ✅ | 本地 / API | Apache-2.0 |
| [Mistral OCR 4.1](https://docs.mistral.ai/models/ocr-4-1) | PDF、图片 | Markdown + 坐标框 | ✅ | 托管 API | 供应商条款 |
| [LlamaParse](https://www.llamaindex.ai/llamaparse) | PDF、Office、图片 | Markdown / JSON | ✅ | 托管 API | 商业 |
| [Marker](https://github.com/datalab-to/marker) | PDF、图片 | Markdown / JSON | ✅ | 本地 / API | Apache-2.0 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 图片、PDF | 文本、表格 + 版面（VL-1.8） | ✅（VL-1.8） | 本地 | Apache-2.0 |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | 图片、PDF | 文本 | ❌ | 本地 | Apache-2.0 |
| [Azure AI Document Intelligence（现已纳入 Foundry Tools 中的 Azure Content Understanding）](https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence) | PDF、图片 | 字段 / Markdown | ✅ | Azure | 商业 |
| [Amazon Textract](https://aws.amazon.com/textract/) | PDF、图片 | 文本 / 表单 / 表格 | ✅ | AWS | 商业 |
| [Reducto](https://reducto.ai/) | PDF、复杂版面 | 结构化 JSON | ✅ | 托管 API | 商业 |

---

### 🔎 网页搜索与抓取 API

| API / 工具 | 能力 | 输出 | 部署 | 定价 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Firecrawl](https://github.com/firecrawl/firecrawl) | 抓取、爬取、抽取 | Markdown / JSON | 自托管 / 云 | 免费额度 + 用量 | AGPL-3.0 核心；MIT SDK |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | LLM 友好抓取 | Markdown | 自托管 | 免费 | Apache-2.0 |
| [Tavily](https://tavily.com/) | 面向 Agent 的搜索 | JSON 答案 / 结果 | 托管 | 按用量 | 商业 |
| [Brave Search API](https://brave.com/search/api/) | 独立网页索引 | JSON | 托管 | 按用量 | 商业 |
| [Exa](https://exa.ai/) | 神经搜索 + 内容 | JSON / 文本 | 托管 | 按用量 | 商业 |
| [Jina Reader](https://jina.ai/reader/) | URL 转 Markdown | Markdown | 托管 | 免费额度 + 用量 | 商业 |
| [SerpAPI](https://serpapi.com/) | 搜索引擎结果页 | JSON | 托管 | 按用量 | 商业 |
| [Perplexity API](https://docs.perplexity.ai/) | 搜索增强答案 | 文本 + 引用 | 托管 | 按 token / 请求 | 商业 |
| [Playwright](https://github.com/microsoft/playwright) | 脚本化浏览器抓取 | DOM / 截图 | 自托管 | 免费 | Apache-2.0 |
| [Browserbase](https://www.browserbase.com/) | 无头浏览器会话 | DOM / 截图 | 托管 | 按用量 | 商业 |

---
### 🧾 结构化输出库

| 库 | 方法 | Schema 来源 | 供应商 | 流式 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Outlines](https://github.com/dottxt-ai/outlines) | 约束解码 | JSON Schema / 正则 / CFG | 本地 + OpenAI | ✅ | Apache-2.0 |
| [Instructor](https://github.com/567-labs/instructor) | 校验 + 重试 | Pydantic / Zod 模型 | 15+ 供应商 | ✅ | MIT |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 类型化 Agent 框架 | Pydantic 模型 | 多供应商 | ✅ | MIT |
| [Guidance](https://github.com/guidance-ai/guidance) | 模板化生成 | 正则 / 语法 / JSON | 本地 + API | ✅ | MIT |
| [BAML](https://github.com/BoundaryML/baml) | Schema 优先 DSL | BAML schema | 多供应商 | ✅ | Apache-2.0 |
| [LMQL](https://github.com/eth-sri/lmql) | 查询语言 | 约束 | 本地 + API | ✅ | Apache-2.0 |
| [TypeChat](https://github.com/microsoft/TypeChat) | TypeScript 类型 | TS 接口 | OpenAI + 其他 | ⚠️ | MIT |
| [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | 原生 JSON schema 模式 | JSON Schema | OpenAI | ✅ | 供应商条款 |

约束解码保证的是语法，而不是事实正确：语义与业务规则仍需单独校验。

---

### 🎛️ 微调与 RL 框架

| 框架 | 方法 | 分布式 | 偏好 / RL | 本地 | 许可证 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| [Unsloth](https://github.com/unslothai/unsloth) | LoRA / QLoRA、SFT、RL | ⚠️ 多 GPU | ✅ GRPO / DPO | ✅ | Apache-2.0 | 单卡快速微调 |
| [TRL](https://github.com/huggingface/trl) | SFT、DPO、GRPO、PPO | ✅ Accelerate / FSDP | ✅ | ✅ | Apache-2.0 | Hugging Face 参考栈 |
| [PEFT](https://github.com/huggingface/peft) | LoRA、IA3、适配器 | ✅ | ❌ | ✅ | Apache-2.0 | 适配器库 |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | SFT、DPO、GRPO、QLoRA | ✅ FSDP / DeepSpeed | ✅ | ✅ | Apache-2.0 | YAML 配置驱动 |
| [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) | SFT、DPO、KTO、ORPO | ✅ | ✅ | ✅ | Apache-2.0 | 模型支持广 |
| [verl](https://github.com/volcengine/verl) | PPO、GRPO、DAPO | ✅ Ray / FSDP / Megatron | ✅ | ✅ | Apache-2.0 | 大规模 Agentic RL |
| [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | PPO、GRPO、REINFORCE++ | ✅ Ray / vLLM | ✅ | ✅ | Apache-2.0 | RLHF 流水线 |
| [NVIDIA Molt](https://github.com/NVIDIA-NeMo/labs-molt) | GRPO、RLOO、GAE | ✅ Ray / vLLM | ✅ | ✅ | Apache-2.0 | PyTorch 原生 Agentic RL |
| [Ray RLlib](https://github.com/ray-project/ray) | PPO、IMPALA、自定义 | ✅ Ray | ✅ | ✅ | Apache-2.0 | 通用 RL 库 |
| [torchtune](https://github.com/meta-pytorch/torchtune) | SFT、DPO、LoRA | ✅ FSDP | ✅ DPO | ✅ | BSD-3-Clause | PyTorch 原生产方 |

微调前沿模型通常不是补充知识最便宜的方式；先尝试检索与提示词，并评估灾难性遗忘。

---

### 🔁 工作流自动化

| 工具 | 模式 | Agent 节点 | 自托管 | 集成数 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [n8n](https://github.com/n8n-io/n8n) | 可视化 DAG + 代码节点 | ✅ AI Agent 节点 | ✅ | 400+ | Fair-code（Sustainable Use） |
| [Zapier](https://zapier.com/) | 触发-动作 Zap | ✅ Agents | ❌ | 7,000+ | 商业 |
| [Make](https://www.make.com/) | 可视化场景 | ✅ AI Agent | ❌ | 2,000+ | 商业 |
| [Activepieces](https://github.com/activepieces/activepieces) | 开源自动化 | ✅ | ✅ | 500+ | MIT 核心 |
| [Dify](https://github.com/langgenius/dify) | LLM 应用 + Agent 工作流 | ✅ | ✅ | ✅ | Apache-2.0 |
| [Coze Studio](https://github.com/coze-dev/coze-studio) | 可视化 Agent 构建器 | ✅ | ✅ | ✅ | Apache-2.0 |
| [Windmill](https://github.com/windmill-labs/windmill) | 脚本驱动工作流 | ✅ | ✅ | ✅ | AGPL-3.0 |
| [Node-RED](https://github.com/node-red/node-red) | 流式编程 | ⚠️ | ✅ | ✅ | Apache-2.0 |
| [Temporal](https://github.com/temporalio/temporal) | 持久化执行 | ⚠️ 代码优先 | ✅ | ✅ 经 SDK | MIT |
| [Pipedream](https://pipedream.com/) | 代码优先工作流 | ✅ | ⚠️ | 2,000+ | 商业 |

---

### 🧮 文本转 SQL 与分析 Agent

| 工具 | 方法 | 数据仓库 | 自托管 | 部署 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Wren AI](https://github.com/Canner/WrenAI) | 语义层 + SQL 生成 | Postgres、BigQuery、Snowflake 等 | ✅ | 云 / 自托管 | Apache-2.0（core、sdk、skills、examples、root）；docs 为 CC BY 4.0；AGPL-3.0 文本预留给未来模块 |
| [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | Agentic 数据应用框架 | 多源经连接器 | ✅ | 自托管 | MIT |
| [Dataherald](https://github.com/Dataherald/dataherald) | 企业级自然语言转 SQL | Postgres、Snowflake、BigQuery | ✅ | 自托管 / 云 | Apache-2.0 |
| [SQLGlot](https://github.com/tobymao/sqlglot) | SQL 解析与转译 | 20+ 方言 | ✅ | 库 | MIT |
| [Snowflake Cortex Analyst](https://www.snowflake.com/en/product/features/cortex/) | 托管文本转 SQL | Snowflake | ❌ | 托管 | 商业 |
| [Databricks Genie](https://www.databricks.com/product/genie) | 对话式分析 | Databricks | ❌ | 托管 | 商业 |
| [BigQuery data agents](https://cloud.google.com/bigquery/docs) | 托管自然语言分析 | BigQuery | ❌ | 托管 | 商业 |
| [Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) | 企业分析 Agent | Databricks | ❌ | 托管 | 商业 |

文本转 SQL 的质量更多取决于 schema 文档、受治理指标与测试查询，而不只是模型。

---

### ☎️ 客服 Agent

| 平台 | Agent 类型 | 渠道 | 人工接管 | 部署 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Intercom Fin](https://fin.ai/) | 工单解决 Agent | 聊天、邮件、Messenger | ✅ | SaaS | 商业 |
| [Zendesk AI](https://www.zendesk.com/service/ai/) | 支持 + 分诊 Agent | 聊天、邮件、语音 | ✅ | SaaS | 商业 |
| [Salesforce Agentforce](https://www.salesforce.com/agentforce/) | 服务与销售 Agent | 全渠道 | ✅ | SaaS | 商业 |
| [Sierra](https://sierra.ai/) | 品牌支持 Agent | 聊天、语音 | ✅ | SaaS | 商业 |
| [Decagon](https://decagon.ai/) | 支持自动化 | 聊天、邮件 | ✅ | SaaS | 商业 |
| [Ada](https://www.ada.cx/) | 自动支持 | 聊天、语音、邮件 | ✅ | SaaS | 商业 |
| [Cognigy](https://www.cognigy.com/) | 联络中心 Agent | 语音、聊天 | ✅ | SaaS / 本地 | 商业 |
| [Chatwoot](https://github.com/chatwoot/chatwoot) | 收件箱 + AI 辅助回复 | 聊天、邮件、社交 | ✅ | 自托管 / 云 | MIT |
| [Kore.ai Artemis](https://www.kore.ai/) | 企业服务 Agent | 语音、聊天、邮件 | ✅ | SaaS / 本地 | 商业 |

---
### 📱 个人 AI 助手（2026）

| 助手 | 用途 | 托管 | 渠道 | 本地模型 | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [OpenClaw](https://github.com/openclaw/openclaw) | 消息、技能、记忆、定时任务 | 自托管运行时 | ✅ 多种 IM 渠道 | ✅ | MIT |
| [Khoj](https://github.com/khoj-ai/khoj) | 个人知识搜索与研究 | 自托管 / 托管 | Web、桌面、聊天应用 | ✅ | AGPL-3.0 |
| [Jan](https://github.com/janhq/jan) | 桌面模型聊天客户端 | 本地桌面 | 桌面 UI | ✅ | Apache-2.0 |
| [LM Studio](https://lmstudio.ai/) | 本地模型管理与聊天 | 本地桌面 | 桌面 + 本地 API | ✅ | 专有免费软件 |
| [Perplexity](https://www.perplexity.ai/) | 搜索增强问答与研究 | 托管 | Web、移动端 | ❌ | 商业 |
| [Claude](https://claude.ai/) | 聊天、项目、连接工具 | 托管 | Web、桌面、移动端 | ❌ | 商业 |
| [Zo Computer](https://zo.computer/) | 面向团队的共享 API 优先云，用于智能体与代码 | 托管云 | Web | ❌ | 商业 |
| [Linger](https://github.com/simplexai-labs/linger) | 本地优先 PC 个人 Agent | 本地 PC | 桌面 | ✅ | 源码可得 |
| [Nova Personal Agent](https://github.com/deepnovacore/NovaPersonalAgent) | 语音优先本地 Agent | 端侧 PC / 手机 | 语音、移动端 | ✅ | GPL-3.0 |
| [GuaDa AI](https://gitee.com/zhendongdong/guada_ai) | 含 RAG 与 MCP 的本地 ReAct 工作站 | 自托管 | 桌面、Web、IM | ✅ | MIT |

---

### 🏠 自托管个人助手

| 助手 | 用途 | 界面 | 本地模型 | MCP | 许可证 |
| --- | --- | --- | --- | --- | --- |
| [Open WebUI](https://github.com/open-webui/open-webui) | 基于 Ollama 与 API 的自托管聊天 | Web | ✅ | ✅ | Open WebUI License（BSD-3 + 品牌条款） |
| [LibreChat](https://github.com/danny-avila/LibreChat) | 多供应商聊天与 Agent | Web | ✅ | ✅ | MIT |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | 工作区聊天 + 文档 + Agent | 桌面 / Web | ✅ | ✅ | MIT |
| [LobeChat](https://github.com/lobehub/lobe-chat) | 带插件与 Agent 的聊天 UI | Web / 桌面 | ✅ | ✅ | LobeHub Community License（Apache-2.0 加附加条款；商业分发衍生作品需要商业许可证） |
| [Jan](https://github.com/janhq/jan) | 离线桌面助手 | 桌面 | ✅ | ⚠️ | Apache-2.0 |
| [OpenClaw](https://github.com/openclaw/openclaw) | 带技能的个人 Agent 运行时 | CLI + IM | ✅ | ✅ | MIT |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 含工具与记忆的 Agent 框架 | CLI + 消息 | ✅ | ⚠️ | MIT |
| [Khoj](https://github.com/khoj-ai/khoj) | 面向个人文档的第二大脑 | Web / 桌面 | ✅ | ⚠️ | AGPL-3.0 |
| [Chatbox](https://github.com/chatboxai/chatbox) | 桌面多供应商客户端 | 桌面 | ✅ | ⚠️ | GPL-3.0 |
| [Cherry Studio](https://github.com/CherryHQ/cherry-studio) | 桌面多供应商客户端 | 桌面 | ✅ | ✅ | AGPL-3.0 |

自托管省下按席位订阅费，但把模型、安全与升级成本转回内部；两者都要计入预算。

---

### 🔌 MCP 服务器 — 主要集成

| 服务器 | 用途 | 传输 | 鉴权 | 官方 | 状态 |
| --- | --- | --- | --- | --- | --- |
| [GitHub MCP](https://github.com/github/github-mcp-server) | 仓库、Issue、PR、Actions | stdio / 远程 HTTP | OAuth / PAT | ✅ GitHub | ✅ 维护中 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | 浏览器自动化 | stdio | 本地进程 | ✅ Microsoft | ✅ 维护中 |
| [Filesystem MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | 本地文件系统访问 | stdio | 允许目录 | ✅ 参考实现 | ✅ 维护中 |
| [Brave Search MCP](https://github.com/brave/brave-search-mcp-server) | 网页、图片、视频、新闻搜索 | stdio | API Key | ✅ Brave | ✅ 维护中 |
| [Notion MCP](https://developers.notion.com/guides/mcp/overview) | Notion 工作区访问 | 远程 HTTP | OAuth | ✅ Notion | ✅ 维护中 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | DevTools 检查与调试 | stdio | 本地浏览器 | ✅ Chrome 团队 | ✅ 维护中 |
| [AWS MCP Server](https://github.com/awslabs/mcp) | AWS 服务操作 | stdio / 远程 | IAM / SigV4 | ✅ AWS | ✅ 维护中 |
| [Composio MCP](https://github.com/ComposioHQ/composio) | 托管工具包与鉴权 | 远程 HTTP | OAuth | ✅ Composio | ✅ 维护中 |

官方维护不等于经过独立安全审计；请逐项审查权限、来源、维护状态与网络访问。

---

### 🏢 企业级 Agent 平台

| 平台 | 用途 | Agent 构建器 | 治理 | 部署 | 许可证 / 条款 |
| --- | --- | --- | --- | --- | --- |
| [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview) | 构建、部署、治理 Agent | ✅ 门户 + SDK | ✅ Entra、内容安全 | Azure | 商业 |
| [Salesforce Agentforce 360](https://www.salesforce.com/agentforce/) | CRM 工作流 Agent | ✅ Agent Builder | ✅ Trust Layer | SaaS | 商业 |
| [SAP Joule](https://www.sap.com/products/artificial-intelligence/ai-assistant.html) | 角色与流程感知助手 | ✅ Joule Studio | ✅ | SAP BTP / 云 | 商业 |
| [Google Gemini Enterprise](https://cloud.google.com/gemini-enterprise) | 面向业务数据的企业 Agent | ✅ Agent Builder | ✅ IAM、DLP | Google Cloud | 商业 |
| [IBM watsonx Orchestrate](https://www.ibm.com/products/watsonx/orchestrate) | 多 Agent 编排与治理 | ✅ 低代码 | ✅ | SaaS / 本地 | 商业 |
| [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) | ServiceNow 工作流上的 Agent | ✅ AI Agent Studio | ✅ AI Control Tower | SaaS | 商业 |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | 托管 Agent 运行时与网关 | ✅ | ✅ IAM、护栏 | AWS | 商业 |
| [Alibaba Cloud AgentCore](https://www.alibabacloud.com/en/product/agentcore) | 企业 Agent 构建与执行 | ✅ | ✅ | 阿里云 | 商业 |
| [Dify](https://github.com/langgenius/dify) | 可视化 LLM 应用与 Agent 平台 | ✅ | ⚠️ | 自托管 / 云 | Apache-2.0 |
| [Kore.ai Artemis](https://www.kore.ai/) | 企业 Agent 平台 | ✅ ABL | ✅ | SaaS / 本地 | 商业 |

产品名称与框架许可证并不构成合规结论：请核对所选服务、区域、合同、控制措施与数据流。

---

### 📏 嵌入模型

*官方规格核验至 2026-12-10。“本地”指可下载权重，不代表可商用或适配硬件。来自不可比评测轨道的近似 MTEB 分数已移除。*

| 模型 | 维度 | 输入上限 | 输入 | 部署 | Matryoshka | 许可证 |
| --- | --- | --- | --- | --- | --- | --- |
| [text-embedding-3-large / small](https://developers.openai.com/api/docs/guides/embeddings) | 3072 / 1536 | 8192 | 文本 | 托管 | ✅ | 供应商条款 |
| [Cohere Embed 5](https://docs.cohere.com/docs/cohere-embed) | 256–2048 | 128K | 多模态 | 托管 | ✅ | 供应商条款 |
| [Gemini Embedding 2](https://ai.google.dev/gemini-api/docs/embeddings) | 128–3072 | 8192 | 多模态 | 托管 | ✅ | 供应商条款 |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | 1024 | 8192 | 文本 | 开放权重 | ❌ | MIT |
| [Jina Embeddings v4](https://huggingface.co/jinaai/jina-embeddings-v4) | 128–2048 | 32768 | 多模态 | 开放权重 | ✅ | Qwen Research License |
| [Nomic Embed Text v2 MoE](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe) | 256–768 | 512 | 文本 | 开放权重 | ✅ | Apache-2.0 |
| [Voyage 4 / large / lite](https://docs.voyageai.com/docs/embeddings) | 256–2048 | 32000 | 文本 | 托管 | ✅ | 供应商条款 |
| [Voyage 4 Nano](https://huggingface.co/voyageai/voyage-4-nano) | 256–2048 | 32000 | 文本 | 开放权重 | ✅ | Apache-2.0 |
| [Qwen3-Embedding-8B](https://huggingface.co/Qwen/Qwen3-Embedding-8B) | 32–4096 | 32K | 文本 | 开放权重 | ✅ | Apache-2.0 |
| [Qwen3-Embedding-4B](https://huggingface.co/Qwen/Qwen3-Embedding-4B) | 32–2560 | 32K | 文本 | 开放权重 | ✅ | Apache-2.0 |
| [Qwen3-VL-Embedding 2B / 8B](https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B) | 64–2048 / 4096 | 32K | 多模态 | 开放权重 | ✅ | Apache-2.0 |
| [Mistral Multimodal Embed](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) | 1024 | — | 多模态 | 开放权重 | ❌ | Apache-2.0 |
| [WeMM-Embedding-Omni](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B) | 64–4096 | — | 全模态（文本/图像/文档/音频/视频） | 开放权重 | ✅ | Apache-2.0（权重） |
| [SPECTER3-base](https://huggingface.co/allenai/specter3-base) | 256–1024 | 32K | 文本（科研/专利） | 开放权重 | ✅ | Apache-2.0 |

请结合检索评测选择维度、模态与分块长度。[Qwen3-VL-Reranker](https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B) 在检索后对查询/文档对重排，不能替代嵌入索引。

---
### 🛡️ Agent 安全工具

| 工具 | 用途 | 层级 | 部署 | 许可证 | 状态 |
| --- | --- | --- | --- | --- | --- |
| [Snyk Agent Scan](https://github.com/snyk/agent-scan) | 发现并扫描 Agent、MCP 服务器、技能 | 发现 / 扫描 | CLI | Apache-2.0 | ✅ 当前 |
| [LLM Guard](https://github.com/protectai/llm-guard) | 输入/输出净化 | 提示词防火墙 | 自托管 | MIT | ⚠️ archived 2026-07-09 |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | 校验器与结构化安全检查 | 输出校验 | 库 / 服务 | Apache-2.0 | ⚠️ 已于 2026-12-30 归档 |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 可编程对话护栏 | 对话策略 | 自托管 | Apache-2.0 | ✅ |
| [Lakera Guard](https://www.lakera.ai/) | 提示词注入检测 | 提示词防火墙 | SaaS | 商业 | ✅ |
| [Prompt Armor](https://promptarmor.com/) | 提示词注入检测 | 提示词防火墙 | SaaS | 商业 | ✅ |
| [Microsoft Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) | 越狱与间接攻击检测 | 内容安全 | Azure | 商业 | ✅ |
| [AWS Greenlight](https://aws.amazon.com/) | 自动推理策略执行 | 策略引擎 | AWS 预览 | 商业 | 🧪 预览 |
| [AWS Continuum](https://aws.amazon.com/) | 供应链、MCP、威胁治理 | 平台 | AWS 托管 | 商业 | 🧪 preview |
| [Garak](https://github.com/NVIDIA/garak) | LLM 漏洞扫描 | 红队测试 | CLI | Apache-2.0 | ✅ |
| [PyRIT](https://github.com/microsoft/PyRIT) | 风险识别工具集 | 红队测试 | 库 | MIT | ✅ |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Agent 提示词注入基准 | 评测 | 库 | MIT | ✅ |

检测是一层防御，不是隔离边界，也不保证恶意指令无法执行。

---

### 🖥️ 电脑使用与桌面 Agent

| 工具 | 用途 | 控制面 | 部署 | 许可证 | 边界 |
| --- | --- | --- | --- | --- | --- |
| [Claude Computer Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | 截图、鼠标、键盘操作 | 模型工具 | API | 供应商条款 | 应用自行提供虚拟机 |
| [Open Vetta](https://github.com/openvetta/open-vetta) | 桌面 + CLI + IM Agent | 原生应用 | 本地 | Apache-2.0 | `lite` 构建为本地 |
| [LiveAgent](https://github.com/Stack-Cairn/LiveAgent) | 桌面 + WebUI Agent | Shell + 原生应用 | 本地 | MIT | 进程监管 |
| [ChatGPT Agent](https://openai.com/) | 托管浏览与电脑任务 | 虚拟浏览器 | 托管 | 商业 | 云虚拟机 |
| [Manus AI](https://manus.im/) | 通用任务 Agent | 虚拟电脑 | 托管 | 商业 | 云沙箱 |
| [Open Interpreter](https://github.com/openinterpreter/open-interpreter) | 面向低成本模型的编程智能体；计算机使用是 QA 技能 | Shell + 代码 | 本地 | Apache-2.0 | macOS、Linux、Windows 上的原生 OS 沙箱 |
| [UFO](https://github.com/microsoft/UFO) | Windows 应用自动化 | Windows UI Automation | 本地 | MIT | 仅 Windows |
| [Screenpipe](https://github.com/screenpipe/screenpipe) | 屏幕录制与上下文 | 屏幕捕获 | 本地 | 商业许可（见仓库 LICENSE.md） | 仅录制层 |
| [Microsoft Sico](https://www.microsoft.com/) | GUI 定位模型 | 模型 | 本地 / API | 以模型卡为准 | 2026-12-04 已发布 |

桌面控制应按任务限定范围；截图-点击循环能读到用户可见的一切内容。

---

### 🤖 Physical AI 平台

| 平台 | 范围 | 代码 / 权重 | 接口 | 仿真 | 硬件 |
| --- | --- | --- | --- | --- | --- |
| [NVIDIA Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) | 人形 VLA | Apache-2.0 | 策略 API / 微调 | Isaac / LIBERO | NVIDIA GPU |
| [ROS 2 Lyrical Luth](https://docs.ros.org/en/rolling/Get-Started/Releases/Release-Lyrical-Luth.html) | 机器人中间件 | 开源；包许可证各异 | C++ / Python | Gazebo | 厂商机器人 |
| [Gemini Robotics ER 2](https://ai.google.dev/gemini-api/docs/robotics-overview) | 具身推理 | 专有 / 预览 | Gemini API / Live API | 自带环境 | 合作机器人 |
| [Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega) | 三维重建与定位 | 专有 | 商业平台 | 真实到仿真 | 相机阵列 |
| [Unitree SDK2](https://github.com/unitreerobotics/unitree_sdk2) | 机器人控制 | BSD-3-Clause | C++ / DDS | 视型号 | Unitree 机器人 |
| [Boston Dynamics Spot SDK](https://dev.bostondynamics.com/) | Spot 应用 | SDK 源码；硬件专有 | Python / gRPC | 硬件 / 载荷 | Spot |
| [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) | 机器人物理 | Apache-2.0 | Python | 原生仿真 | GPU |
| [Newton](https://github.com/newton-physics/newton) | 可微机器人物理 | Apache-2.0 | Python / Warp | 原生仿真 | NVIDIA GPU |
| [LeRobot](https://github.com/huggingface/lerobot) | 机器人学习 | Apache-2.0 代码；权重各异 | Python | 策略 / 数据集评测 | SO-100 / 厂商机械臂 |
| [Physical Intelligence openpi](https://github.com/Physical-Intelligence/openpi) | 机器人策略（π0 系列） | Apache-2.0 代码；权重各异 | Python | 策略评测 | 厂商机械臂 |

---

### 🇨🇳 中文大模型横向对比

*核验至 2026-12-09。这里是能力与访问方式对比，不是统一的中文基准排名。托管价格与区域条款随具体端点而异。*

| 模型 | 供应商 | 任务 / 模态 | 上下文 | 权重 | 许可证 | 托管 API |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | 阿里巴巴 | 多模态 | — | ✅ | Apache-2.0 | ✅ |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 阿里巴巴 | 多模态 | — | ✅ | Qwen Community 1.0 | ✅ |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 阿里巴巴 | 多模态 | — | ✅ | Apache-2.0 | ✅ |
| [DeepSeek V4-Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | DeepSeek | 文本推理 / 编程 | 1M | ✅ | MIT | ✅ |
| [DeepSeek V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | DeepSeek | 文本、图像 / 编程 | 1M | ✅ | MIT | ✅ |
| [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) | Moonshot AI | 多模态 | — | ✅ | Kimi K3 License | ✅ |
| [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Moonshot AI | 多模态 / 编程 | — | ✅ | Kimi K3.1 Pro License | ✅ |
| [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) | Z.ai | 多模态 / 编程 | 1M | ✅ | GLM-5.4 License | ✅ |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | Z.ai | 多模态 | 1M | ✅ | MIT | ✅ |
| [MiniMax M4](https://www.minimax.io/blog/m4) | MiniMax | 多模态 / 编程 | — | ⚠️ 计划开源 | 供应商条款 | ✅ |
| [Hunyuan Hy3](https://huggingface.co/tencent/Hy3) | 腾讯 | 推理 / 工具调用 | — | ✅ | Apache-2.0 | ✅ |
| [Tencent Hy4](https://huggingface.co/tencent/Hy4) | 腾讯 | 多模态 / 推理 | 1M | ✅ | Tencent Hy License | ✅ |
| [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) | StepFun | 多模态 / 推理 | 1M | ✅ | StepFun 自定义 | ✅ |
| [ERNIE 5.5 Flash Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | 百度 | 推理 / 编程 | — | ✅ | Apache-2.0 | ✅ |
| [Baichuan-M3-235B](https://huggingface.co/baichuan-inc/Baichuan-M3-235B) | 百川 | 医疗领域文本 | — | ✅ | Apache-2.0 | ✅ |

---

### 📊 元对比 — 编排/框架/IDE 分类

| 类别 | 示例工具 | 适合 | 抽象层级 | 灵活性 | 运维负担 |
| --- | --- | --- | --- | --- | --- |
| **编排平台** | Dify、n8n、Langflow | 非工程师、快速上线 | 很高 | 低–中 | 低 |
| **Agent 框架** | LangGraph、CrewAI、Mastra、OpenAI Agents SDK | 构建自定义 Agent 的工程师 | 中 | 高 | 中 |
| **Agent IDE / 编程 Agent** | Claude Code、Cursor、Cline、Devin | 结对编程的开发者 | 低 | 很高 | 低–中 |
| **低代码构建器** | Voiceflow、Botpress、Microsoft Copilot Studio | 业务与产品团队 | 很高 | 低 | 低 |
| **AI 原生应用平台** | Vertex AI Agent Builder、Azure AI Foundry | 拥有托管基础设施的企业 | 高 | 中 | 中 |
| **个人 Agent 运行时** | OpenClaw、Letta、Hermes Agent | 想要持久助手的个人 | 中 | 中 | 中 |

---

### 📱 移动端 AI 框架

| 框架 | 用途 | 端侧推理 | 平台 | 许可证 | 边界 |
| --- | --- | --- | --- | --- | --- |
| [MLX](https://github.com/ml-explore/mlx) | Apple 芯片数组框架 | ✅ | Apple 芯片 | MIT | 设备 / OS 支持取决于绑定 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 量化 C/C++ 推理 | ✅ | iOS / Android 经构建 | MIT | 需按设备构建并评估显存 |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | 跨平台 ML 任务 | ✅ | Android / iOS / Web | Apache-2.0 | 支持任务因平台而异 |
| [Core ML](https://developer.apple.com/documentation/coreml) | Apple 平台模型推理 | ✅ | Apple 平台 | 专有 SDK | 需逐设备转换与测试 |
| [Google AI Edge](https://developers.google.com/edge) | 端侧部署工具 | ✅ | Android / iOS / Web | Apache-2.0 | 需选择受支持运行时 |
| [Qualcomm AI Hub](https://aihub.qualcomm.com/) | 面向骁龙的模型优化 | ✅ | 骁龙设备 | 商业条款 | 需核对芯片兼容性 |
| [ExecuTorch](https://github.com/pytorch/executorch) | PyTorch 端侧运行时 | ✅ | Android / iOS | BSD-3-Clause | 算子与模型覆盖因版本而异 |

## 🗺️ 场景指南 — 我应该用什么…

*117 个场景与工具对应。每周更新。*

---

### 🏗️ 构建类：编程 Agent

以下是实现起点，不是性能排名或固定报价。核对日期 2026-12-09。

**我想为初创项目构建编程智能体**
→ 从 **Deep Agents** 或 **OpenHands**、**E2B** 或 **OpenSandbox** 执行环境，以及 **Langfuse** 追踪入手；在自己的仓库任务上测量成功率与模型总成本（核对于 2026-12）。
- **Deep Agents** — 适合：要一个基于 LangGraph、带有子智能体、文件、记忆和技能的 MIT 许可框架。注意：模型、沙箱和评测仍要自己接，框架不决定单次任务成本（[仓库](https://github.com/langchain-ai/deepagents)）。
- **OpenHands** — 适合：要一个带 SDK 和运行时、面向仓库任务的开源软件智能体平台。注意：当前 README 把 Agent Canvas 写成控制中心界面，并未标为 beta；仍应把该界面与智能体运行时分开看待（[仓库](https://github.com/OpenHands/OpenHands)）。
- **E2B** — 适合：生成的代码应在托管沙箱里跑，而不是在智能体宿主机上跑。注意：这个 Apache-2.0 项目是云沙箱，时长和出站流量与模型 token 分开计费（[仓库](https://github.com/e2b-dev/E2B)）。
- **OpenSandbox** — 适合：要一个支持 Docker 或 Kubernetes、并能按沙箱控制网络的 Apache-2.0 沙箱。注意：隔离强度取决于你选择的运行时和网络策略（[仓库](https://github.com/opensandbox-group/OpenSandbox)）。
- **Langfuse** — 适合：需要追踪、评分和提示词历史，并且可以自托管。注意：不脱敏的话，追踪里会有源代码和密钥（[仓库](https://github.com/langfuse/langfuse)）。

**我想使用有安全控制的企业编程智能体**
→ 按身份、审计、留存和网络要求比较 **GitHub Copilot**、**Cursor** 和 **Devin**；隐私模式不等于所有处理都留在自有基础设施（核对于 2026-12）。
- **GitHub Copilot** — 适合：团队已经在 GitHub 上工作，希望在同一租户里用智能体模式、CLI 和管理策略。注意：本地沙箱和允许哪些模型是管理员设置，不是默认开启（[更新说明](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available)）。
- **Cursor** — 适合：要一个同时有本地和云端智能体、并能做团队模型控制的编辑器。注意：Privacy Mode 阻止用你的数据训练，但不表示每次请求都留在你的网络里（[安全说明](https://cursor.com/security)）。
- **Devin** — 适合：要把较长的仓库工作委派出去，包括桌面应用和常驻机器人。注意：Windsurf 已于 2026-06-02 更名为 Devin Desktop，委派智能体仍需要仓库权限和花费上限（[更名说明](https://devin.ai/blog/windsurf-is-now-devin-desktop/)）。
- **Claude Code** — 适合：标准是在终端或 IDE 里用 Anthropic 模型，并需要努力级别和审计事件的托管设置。注意：信任仓库可能引入文件夹外的上下文，第一次运行前先检查 `CLAUDE.md`（[文档](https://code.claude.com/docs/en/overview)）。

**我想自行托管开源编程智能体**
→ 软件智能体平台用 **OpenHands**，终端智能体用 **OpenCode** 或 **goose**，编辑器里用 **Cline**，以 Git 为中心的结对编程用 **Aider**；逐个核对许可以及模型请求发往何处（核对于 2026-12）。
- **OpenHands** — 适合：要一个可以自己运行的平台，包括团队工作流。注意：如果配置的模型是托管 API，自托管界面并不等于数据留在本地（[仓库](https://github.com/OpenHands/OpenHands)）。
- **OpenCode** — 适合：要一个带 MCP 和桌面应用的开源终端编程智能体。注意：这是 anomalyco/opencode，不是已归档的 opencode-ai/opencode（[发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)）。
- **goose** — 适合：要一个现由 Agentic AI Foundation 托管的 Apache-2.0 桌面和 CLI 智能体。注意：扩展和模型提供商仍可能把数据送出本机（[发布](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)）。
- **Cline** — 适合：智能体应待在编辑器里，并在行动前征得同意。注意：已于 2026-12-16 被 Replit 收购（维持 Apache-2.0 开源，但托管账号停招且积分/ClinePass 至 2027-01-15 截止），且批准提示仅在人工认真审查差异时有效（[仓库](https://github.com/cline/cline)）。
- **Aider** — 适合：要在终端里结对编程，并通过 Git 提交。注意：软件是 Apache-2.0，你接入的模型未必是（[仓库](https://github.com/Aider-AI/aider)）。

**我想构建浏览器自动化或网页抓取智能体**
→ 要操作真实页面用 **Browser Use**，要 act/extract/observe 用 **Stagehand**，要的是文档而不是点击时用 **Firecrawl** 或 **Crawl4AI**（核对于 2026-12）。
- **Browser Use** — 适合：模型需要在真实浏览器里点击、输入和跳转。注意：登录、对话框和反爬会以演示里看不到的方式失败（[仓库](https://github.com/browser-use/browser-use)）。
- **Stagehand** — 适合：希望模型调用 `act`、`extract` 和 `observe`，而不是直接写 Playwright。注意：页面一变，模型仍会猜错选择器（[仓库](https://github.com/browserbase/stagehand)）。
- **Firecrawl** — 适合：希望抓取结果适合模型使用，包括托管 API。注意：服务端是 AGPL-3.0，SDK 是 MIT，嵌入服务端和调用 SDK 的义务不同（[仓库](https://github.com/firecrawl/firecrawl)）。
- **Crawl4AI** — 适合：要一个面向 LLM 可用 Markdown 的开源爬虫。注意：渲染、频率限制和 robots 规则要自己负责（[仓库](https://github.com/unclecode/crawl4ai)）。

**我想构建文档处理或 PDF 分析智能体**
→ 用 **Docling** 或 **Unstructured** 解析，用 **LlamaIndex** 或 **Haystack** 检索，并让每个答案保留页码和表格来源（核对于 2026-12）。
- **Docling** — 适合：要一条面向 RAG、包含版面的转换流水线。注意：解析干净不等于回答正确，仍要评估检索（[仓库](https://github.com/docling-project/docling)）。
- **Unstructured** — 适合：需要连接器把多种文件变成模型可用的元素。注意：切分质量随扫描件、语言和表格复杂度变化（[仓库](https://github.com/Unstructured-IO/unstructured)）。
- **LlamaIndex** — 适合：应用的核心是检索、引用和查询流水线。注意：默认分块会切开表格和标题，除非你改掉它（[仓库](https://github.com/run-llama/llama_index)）。
- **Haystack** — 适合：要一个端到端流水线库，智能体只是其中一环。注意：流水线和模型是两件分开的选择（[仓库](https://github.com/deepset-ai/haystack)）。

**我想构建客服支持智能体**
→ 可视化客服流程用 **Dify**，工单状态要自定义时用 **LangGraph**，业务系统是 Salesforce 时用 **Salesforce Agentforce**（核对于 2026-12）。
- **Dify** — 适合：客服负责人应能改流程，而不必发一版框架。注意：仓库许可是 Apache-2.0，不是普通 MIT，也不是附带多租户或前端品牌附加条件的修改版许可；嵌入前先读 LICENSE（[仓库](https://github.com/langgenius/dify)）。
- **LangGraph** — 适合：升级人工、退款和工具错误需要显式状态图。注意：1.3.0 停止支持 Python 3.10，新工作需要 3.11+（[发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **Salesforce Agentforce** — 适合：案例、知识和动作已经在 Salesforce 里。注意：权益和数据范围是合同条款，不是“智能体”这个名字自带的（[产品](https://www.salesforce.com/agentforce/)）。
- **ServiceNow AI Agents** — 适合：队列是 ServiceNow 上的 IT 或员工服务。注意：Agent Studio、Agent Fabric 和 AI Control Tower 是同一平台上的不同部分（[产品](https://www.servicenow.com/products/ai-agents.html)）。

**我想构建研究或深度研究智能体**
→ 托管搜索产品用 **Perplexity**，自己的文件用 **Khoj**，必须自己掌握工具循环和引用时用 **Deep Agents**（核对于 2026-12）。
- **Perplexity** — 适合：想要带搜索的回答，而不自己运营爬虫。注意：这是托管服务，被引用的页面仍可能是错的（[网站](https://www.perplexity.ai/)）。
- **Khoj** — 适合：语料是你可以自托管的笔记和文档。注意：它只搜索你建立的索引，不能代替网页研究栈（[仓库](https://github.com/khoj-ai/khoj)）。
- **Deep Agents** — 适合：研究是多步任务，文件、子智能体和技能都要你来审。注意：报告看起来很短时，步数仍会抬高 token 成本（[仓库](https://github.com/langchain-ai/deepagents)）。
- **Gemini Notebook** — 适合：想针对一组固定来源提问并生成音频。注意：2026 年 7 月从 NotebookLM 改名，并没有取消核对引用的需要（[产品](https://notebooklm.google.com/)）。

**我想构建数据分析或 BI 智能体**
→ 把有状态智能体、只读数仓角色和沙箱计算组合起来；在任何人据此行动之前，对照数据源核验 SQL、数字和图表（核对于 2026-12）。
- **WrenAI** — 适合：分析师需要在受治理的语义层上用自然语言提问。注意：仍在维护的是当前 Canner/WrenAI 仓库；旧的聊天式应用在 legacy 分支，不再提供新的安全修复（[仓库](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 适合：指标定义和是否执行 SQL 都必须写成代码。注意：如果数据库角色允许，图会执行破坏性语句（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 适合：分析会写文件、调用工具，并且应该留下轨迹。注意：生成的图表可以自洽，同时用错列（[仓库](https://github.com/langchain-ai/deepagents)）。
- **Vanna** — 适合：你在维护已有安装，并且接受代码不再更新。注意：GitHub 仓库已于 2026-03-29 归档，现在只读（[仓库](https://github.com/vanna-ai/vanna)）。

**我想构建计算机操作或桌面自动化智能体**
→ 在提供的环境里用 **Claude Computer Use**，Windows 用 **UFO**，本地优先桌面用 **Open Vetta** 和 **PI-Desktop**；**Screenpipe** 只记录上下文，本身不是控制智能体（核对于 2026-12）。
- **Claude Computer Use** — 适合：模型应在受支持的环境里看屏幕并发出鼠标和键盘动作。注意：计算机使用已以 `computer_toolset_20260801` 离开 beta，可靠性和权限仍要用你的应用来测（[文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)）。
- **UFO** — 适合：目标是 Windows 应用自动化。注意：模型后端可配置，Windows 智能体仍可能把截图发给托管模型（[仓库](https://github.com/microsoft/UFO)）。
- **Open Vetta** — 适合：要本地优先的桌面、CLI 和 SDK，并带 MCP 和即时通讯网关。注意：`lite` 源码构建没有后端，官方安装包可能启用可选的托管服务（[发布](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)）。
- **PI-Desktop** — 适合：要一个 Electron 加 Rust 宿主的本地优先编程智能体桌面。注意：许可是 LGPL-3.0，义务与 Apache-2.0 不同（[仓库](https://github.com/vastsa/PI-Desktop)）。
- **Screenpipe** — 适合：需要把本地屏幕活动录下来，作为另一个智能体的上下文。注意：录制不等于可以点击；把它当记忆，并决定下游模型跑在哪里（[仓库](https://github.com/screenpipe/screenpipe)）。

**我想构建语音对话智能体**
→ 用 **LiveKit Agents** 或 **Pipecat** 搭建流水线，再选择 **GPT-Live-1.2**（`v1/live/sessions`）、**GPT-Realtime-2.1**（Realtime API）或 **Gemini Live 1**；测量延迟、打断和电话费用（核对于 2026-12）。
- **LiveKit Agents** — 适合：需要实时语音或视频房间，以及 OpenTelemetry 风格的追踪。注意：1.8.0 改了追踪约定，现有仪表板要看迁移说明（[发布](https://github.com/livekit/agents/releases/tag/livekit-agents%401.8.0)）。
- **Pipecat** — 适合：要用 Python 流水线更换语音和语言模型。注意：代码是 BSD-2-Clause，每家语音厂商仍有自己的条款和延迟（[仓库](https://github.com/pipecat-ai/pipecat)）。
- **GPT-Live-1.2** — 适合：你想用 OpenAI 当前的全双工语音 API，包括实时视频，端点是 `v1/live/sessions`。注意：这不是 GPT-Realtime-2.1。活跃音频为每分钟 $0.05，活跃并带视频为每分钟 $0.07，待机为每分钟 $0.02（[模型](https://developers.openai.com/api/docs/models/gpt-live-1.2)）。
- **GPT-Realtime-2.1** — 适合：你想要 OpenAI 当前的 Realtime API 语音到语音模型。注意：API 上的全双工语音是 GPT-Live-1.2，不是这个 Realtime 模型。ChatGPT 的消费端语音产品与两者都不同（[模型](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。
- **Gemini Live 1** — 适合：你要新开一个 Gemini Live 会话。注意：`gemini-4-live` 仍可用，且没有公布关停日期。4 Live 卡片上的付费音频标价仍是输入每百万 token $3.00 或每分钟 $0.005，输出每百万 token $12.00 或每分钟 $0.018（[模型](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 4 Live** — 适合：已有的 `BidiGenerateContent` 集成已经在用 `gemini-4-live`。注意：Gemini Live 1（`gemini-live-1`）是推荐的生产 Live 模型，`gemini-4-live` 没有公布关停日期（[模型](https://aistudio.google.com/docs/models/gemini-4-live)）。

**我想构建多智能体编排系统**
→ 显式图用 **LangGraph**，交接用 **OpenAI Agents SDK**，组合用 **Google Agent Development Kit**，TypeScript 用 **Mastra**；每个委派任务都要有负责人和停止条件（核对于 2026-12）。
- **LangGraph** — 适合：重试、超时以及谁可以调用工具都必须在图里看得见。注意：1.3.0 需要 Python 3.11 或更新版本（[发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **OpenAI Agents SDK** — 适合：交接、护栏和追踪应跟随 OpenAI SDK。注意：v1.0.0-alpha.7 是预发布版；Codex 仍然没有默认的模型调用上限，Classic 仍然默认十轮。当前稳定版为 v0.30.0（2026-12-24）（[发布](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)）。
- **Google Agent Development Kit** — 适合：技术栈是 ADK 上的 Python 智能体、工具和工作流。注意：2.x 功能线与 1.x 维护线不是同一条发布（[仓库](https://github.com/google/adk-python)）。
- **Mastra** — 适合：工作流、记忆和追踪应该用 TypeScript。注意：核心是 Apache-2.0，企业目录使用另外的条款（[仓库](https://github.com/mastra-ai/mastra)）。
- **CrewAI** — 适合：设计是一组角色加上事件驱动的流程。注意：工作目录的约束，以及每个角色拿到的工具，都要你来管（[仓库](https://github.com/crewAIInc/crewAI)）。

**我想自行托管个人 AI 助手**
→ 需要在自有硬件上使用记忆、技能和消息渠道时，默认选 **Hermes Agent**；主要是本地聊天时用 **Open WebUI** 或 **Jan**（核对于 2026-12）。
- **Hermes Agent** — 适合：要一个可自托管、能保持记忆、积累技能并接入消息渠道的智能体。注意：这个 MIT 智能体仍会调用你配置的模型端点，本地安装本身不等于离线（[说明](https://nousresearch.com/hermes.md)）。
- **OpenClaw** — 适合：要在个人智能体运行时里使用渠道、技能、记忆和定时任务。注意：v2026.12.6 会迁移网关数据库结构，升级前先备份（[发布](https://github.com/openclaw/openclaw/releases/tag/v2026.12.6)）。
- **Khoj** — 适合：助手应搜索你已有的笔记、文档和图片。注意：它是知识助手，不是消息运行时（[仓库](https://github.com/khoj-ai/khoj)）。
- **Open WebUI** — 适合：多个人需要通过浏览器使用 Ollama 或兼容 OpenAI 的 API。注意：任意滚动 30 天内终端用户超过 50 人后，除非有书面许可或企业许可，否则不能去掉 Open WebUI 品牌（[许可](https://github.com/open-webui/open-webui/blob/main/LICENSE)）。
- **LibreChat** — 适合：要一个 MIT 许可的多用户界面，接通多家提供商、智能体和 MCP。注意：数据库和配置由你运行，每把接入的模型密钥都是你的数据流决定（[仓库](https://github.com/LibreChat-AI/LibreChat)）。
- **Jan** — 适合：一个人要在桌面应用里使用本地模型，并在其他程序需要调用时打开本地 API。注意：远程提供商集成会离开本机，硬件决定哪些模型放得下（[仓库](https://github.com/janhq/jan)）。

**我想使用易上手的托管个人 AI 助手**
→ 用真实的写作、研究和文件任务比较 **ChatGPT**、**Claude** 和 **Perplexity**，在依赖连接器之前先核对当前套餐（核对于 2026-12）。
- **ChatGPT** — 适合：要一个托管助手，在 OpenAI 套餐下使用应用、文件和定时工作。注意：ChatGPT 套餐和 API 是不同产品，功能因套餐而异（[产品](https://chatgpt.com/)）。
- **Claude** — 适合：日常工作是长文档、项目和已连接的工具。注意：连接器是否可用取决于套餐和管理员，不能只看宣传页（[产品](https://claude.ai/)）。
- **Perplexity** — 适合：大多数问题都需要附上当前网页来源。注意：引用只是指针，不能保证来源支持那句话（[产品](https://www.perplexity.ai/)）。
- **Gemini Task** — 适合：要在 Gemini 应用里使用能访问 Google 账号数据的托管智能体。注意：spark 链接现已说明 Gemini Task，对 18 岁及以上用户在 190 个国家和地区免费，且不在欧洲经济区、瑞士、英国和尼日利亚提供（[产品](https://gemini.google/overview/agent/spark/)）。
- **Microsoft 365 Copilot Autopilot** — 适合：助手应待在 Microsoft 365 里，覆盖 Teams、Outlook 和文件，并且该租户已启用 Autopilot（原名 Scout）。注意：截至 2026 年 9 月 25 日，Autopilot 仍在扩大到私人预览。博文写明 Autopilot 按用量计费，与用户订阅许可分开（[公告](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。

**我想构建 RAG 应用**
→ 从 **LlamaIndex** 或 **Haystack**、**Qdrant** 或 **pgvector**，以及与语言匹配的嵌入和重排模型开始；检索评分与最终答案分开（核对于 2026-12）。
- **LlamaIndex** — 适合：产品就是摄取、索引和带引用的查询引擎。注意：相似度更高不等于回答正确（[仓库](https://github.com/run-llama/llama_index)）。
- **Haystack** — 适合：希望流水线可以逐段测试。注意：换掉阅读模型修不好一个坏索引（[仓库](https://github.com/deepset-ai/haystack)）。
- **Qdrant** — 适合：需要可以自己运行或作为服务的向量库。注意：对质量影响更大的是过滤条件和嵌入模型，而不是数据库品牌（[仓库](https://github.com/qdrant/qdrant)）。
- **pgvector** — 适合：文档和访问控制已经在 PostgreSQL 里。注意：它是扩展，不是完整的检索产品（[仓库](https://github.com/pgvector/pgvector)）。
- **RAGFlow** — 适合：语料的难点是扫描页、表格和插图。注意：深度文档解析更慢，并且仍需要检索评估（[仓库](https://github.com/infiniflow/ragflow)）。

**我想构建财务分析智能体**
→ 使用授权数据源、有状态工作流和沙箱计算；保留时间戳，并在有人依赖数字之前逐项核对（核对于 2026-12）。
- **LangGraph** — 适合：头寸、截止日期和工具失败必须是显式状态。注意：流畅的算术不是核对（[仓库](https://github.com/langchain-ai/langgraph)）。
- **QuickBooks** — 适合：账已经在 QuickBooks 里，并且每次写入都有人批准。注意：Claude 插件可以写入总账，而且 Always allow、Auto 或 Skip 模式可以不经逐次询问就入账，所以保持逐项批准（[指南](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。
- **WrenAI** — 适合：问题是可以一次定义名称的数仓指标。注意：语义层不会让生成的数字安全到可以拿去交易（[仓库](https://github.com/Canner/WrenAI)）。
- **LlamaIndex** — 适合：工作是为你存档的申报、政策和表格提供引用。注意：检索可能漏掉改变数字的修订版（[仓库](https://github.com/run-llama/llama_index)）。

**我想构建法律文档智能体**
→ 用 **Docling** 或 **LlamaIndex** 解析，仅在与事项匹配时使用官方法律插件，并把每个结论交给有资格的审阅者（核对于 2026-12）。
- **Docling** — 适合：条款、表格和页码必须在转换后还在。注意：解析器不知道哪一条才是控制条款（[仓库](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 适合：审阅者需要在草稿旁边看到检索到的段落。注意：缺失的附件不会自己说明自己缺了（[仓库](https://github.com/run-llama/llama_index)）。
- **Claude** — 适合：律师团队已经统一用 Claude，并希望事项使用官方连接器。注意：官方插件不是律师执照，引用仍需要人来看（[产品](https://claude.ai/)）。
- **Claude for Legal** — 适合：事项应使用 Anthropic 的法律连接器和实务领域插件。注意：文档系统等连接器仍需要律所自己的访问权限，插件不能代替律师（[仓库](https://github.com/anthropics/claude-for-legal)）。

**我想构建教育辅导智能体**
→ 用 **LangGraph** 构建以课程为依据的工作流，写明学习进度，并留出回到教师的路径（核对于 2026-12）。
- **LangGraph** — 适合：课程、测验和交接都是可以检查的状态。注意：解释很自信，仍可能不符合学生的程度（[仓库](https://github.com/langchain-ai/langgraph)）。
- **LlamaIndex** — 适合：答案必须来自指定阅读材料。注意：检索可能引用错误的版本（[仓库](https://github.com/run-llama/llama_index)）。
- **Claude** — 适合：教师想用托管项目空间存放一套课程文件。注意：套餐限额和数据留存与答案质量是两回事（[产品](https://claude.ai/)）。
- **Khoj** — 适合：辅导应搜索学校自己托管的笔记。注意：自托管应用不会审教学是否恰当（[仓库](https://github.com/khoj-ai/khoj)）。

**我想构建创意写作助手**
→ 把当前的对话模型与存放大纲、人物和修订的存储配合使用，并用你自己的稿子判断是否连贯（核对于 2026-12）。
- **Claude** — 适合：工作集是长草稿和项目文件。注意：文风像不等于情节正确（[产品](https://claude.ai/)）。
- **ChatGPT** — 适合：要一个带文件、以后还能加图像或语音的托管编辑器。注意：功能取决于套餐（[产品](https://chatgpt.com/)）。
- **Jan** — 适合：稿件应留在本地模型上。注意：较小的本地模型会弄丢一长串人物（[仓库](https://github.com/janhq/jan)）。
- **LlamaIndex** — 适合：助手必须引用你存好的故事圣经。注意：没放进索引的矛盾，它不会发现（[仓库](https://github.com/run-llama/llama_index)）。

**我想构建 IoT 或具身智能体**
→ 选择 **ROS 2**、仿真器以及与机器人匹配的策略，在任何物理动作之前完成仿真测试（核对于 2026-12）。
- **ROS 2** — 适合：传感器、驱动和动作应走机器人中间件。注意：能发出 ROS 消息的语言模型不是安全系统（[文档](https://docs.ros.org/)）。
- **NVIDIA Molt** — 适合：你在 GPU 上用强化学习训练智能体策略。注意：这个 Apache-2.0 实验栈用于训练，不是经认证的机器人控制器（[仓库](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **LangGraph** — 适合：高层任务规划必须在运动指令前停下并询问。注意：除非你写进代码，图不会执行关节限位（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Open Vetta** — 适合：人在桌面侧操作，机器人连接是单独、经过审查的工具。注意：带 shell 的桌面智能体权限很宽（[仓库](https://github.com/openvetta/open-vetta)）。

**我想构建游戏或仿真智能体**
→ 从仿真分类选择环境和计分方式，并把观察、动作、奖励和回合结束写清楚（核对于 2026-12）。
- **NVIDIA Molt** — 适合：循环是对游戏智能体做 on-policy 或组相对训练。注意：训练框架不提供合法的游戏 API（[仓库](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **LangGraph** — 适合：这个“智能体”是你已在运行的仿真器上的回合制规划器。注意：额外的规划 token 本身不会提高环境分数（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 适合：希望子智能体在回合之间写笔记。注意：笔记不能代替记录下来的奖励（[仓库](https://github.com/langchain-ai/deepagents)）。
- **OpenAI Agents SDK** — 适合：工具交接与仿真器现有的封装方式一致。注意：不要在没读回合上限变化的情况下，把稳定版和 alpha SDK 放进同一个环境（[仓库](https://github.com/openai/openai-agents-python)）。

**我想构建安全扫描或漏洞分析智能体**
→ 路径里保留确定性扫描器，并且只在 **Snyk Agent Scan**、**Garak** 或 **PyRIT** 真正测试的那一层使用它们（核对于 2026-12）。
- **Snyk Agent Scan** — 适合：需要对智能体、MCP 服务器和技能做一次 CLI 扫描。注意：输出结构仍是实验性的，扫描干净不是保证（[仓库](https://github.com/snyk/agent-scan)）。
- **Garak** — 适合：你在探测模型弱点，而不是应用 CVE。注意：把探针指向生产密钥可能不安全（[仓库](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 适合：要对你被允许测试的模型使用微软的自动化红队框架。注意：仓库已迁到 microsoft/PyRIT，旧的 Azure/PyRIT 链接是历史地址（[仓库](https://github.com/microsoft/PyRIT)）。
- **Codex Security** — 适合：任务是在仓库里发现并修复漏洞，包括面向开源维护者的计划。注意：Codex Security 扫描代码中的漏洞，同一文档里的 Daybreak Red Team 会测试正在运行的服务，并且可以扫描主机。它是应用安全产品，不是通用漏洞利用框架（[文档](https://developers.openai.com/codex/security)）。

**我想构建医疗行政辅助工具**
→ 临床判断留给有资格的专业人员；只在机构已批准的数据上使用范围受限的检索、访问控制和审计轨迹（核对于 2026-12）。
- **LlamaIndex** — 适合：员工需要从已批准的政策和表单集中找答案。注意：检索到的句子不是诊断或报销决定（[仓库](https://github.com/run-llama/llama_index)）。
- **Docling** — 适合：入口是必须保留页码的 PDF、传真和表单。注意：解析出一个标识符，不等于可以给每个用户看（[仓库](https://github.com/docling-project/docling)）。
- **LangGraph** — 适合：分流、升级和留存必须是可审计的状态机。注意：图会保存你放进状态的一切，包括敏感字段（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Dify** — 适合：运营人员应能可视化编辑行政流程。注意：可视化构建器不会做隐私审查（[仓库](https://github.com/langgenius/dify)）。

**我想构建代码审查或 PR 智能体**
→ 用你已经信任的编程智能体审查不可变差异，然后对可能改变行为的路径要求 CI 和人工（核对于 2026-12）。
- **GitHub Copilot** — 适合：评审意见应出现在 GitHub 上、紧挨着 Actions。注意：评审智能体可能漏掉未测试的分支，人和它一样会漏（[功能页](https://github.com/features/copilot)）。
- **Cursor** — 适合：评审者已经在用 Cursor，并能在 PR 上提到智能体。注意：云端评审不在笔记本上运行（[更新日志](https://cursor.com/changelog)）。
- **Claude Code** — 适合：评审应使用与作者相同的 Claude 框架。注意：共用框架并不能省掉阅读差异（[文档](https://code.claude.com/docs/en/overview)）。
- **Devin** — 适合：大块工作已经拆成堆叠 PR，合并前需要走一遍。注意：Devin 会自动变基受影响的下游 PR，只在冲突是真正的决定时才询问人，所以栈仍需要一位负责人（[说明](https://devin.ai/blog/introducing-pr-stacks)）。

**我想构建社交媒体或内容创作智能体**
→ 用 **n8n** 或 **Dify** 连接起草、素材和审阅，并把发布按钮留在生成器之外（核对于 2026-12）。
- **n8n** — 适合：日历、素材文件夹和排程已经是你可以画出来的集成。注意：n8n 的 fair-code Sustainable Use License 不是 OSI 许可（[许可](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Dify** — 适合：市场人员应能改提示词流程，而不必发布应用代码。注意：转售这个构建器之前先读开源许可（[仓库](https://github.com/langgenius/dify)）。
- **Canva Cora** — 适合：产出应是可编辑的多格式营销物料，而不是一条配文。注意：可用性和智能档位跟随 Canva 自己的发布节奏（[新闻](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)）。
- **ChatGPT** — 适合：一个人起草多个版本，由人来发布。注意：在批准步骤存在之前，不要接上发布工具（[产品](https://chatgpt.com/)）。

**我想构建翻译或本地化智能体**
→ 把术语表和翻译记忆与你在该语言对上评过分的模型组合起来，然后检查每个语言的占位符、链接和术语（核对于 2026-12）。
- **PLaMo 3 Translate** — 适合：日语和较宽的语言集合很重要，并且你能接受 PLaMo Community License。注意：该许可不是 OSI 许可；托管的 8B API 和 Hugging Face 权重是不同的交付方式（[公告](https://www.preferred.jp/ja/news/1858)）。
- **Claude** — 适合：译者希望项目里术语表和文件放在一起。注意：要做术语检查；通顺不等于术语合规（[产品](https://claude.ai/)）。
- **Qwen4-Max** — 适合：工作主要是中文和多语言草稿，并且你可以调用阿里巴巴当前旗舰 qwen4-max。注意：Qwen3.8-Flash 和可下载的 Qwen3.8 权重不是这款旗舰，中文对比表把托管访问、可下载权重和自定义许可分开了（[文档](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **LangGraph** — 适合：每种语言必须先通过占位符和链接检查，才能标为完成。注意：检查必须是代码，而不是一句“请小心”的提示词（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想使用终端编程智能体**
→ 已经购买该厂商服务时，默认用 **Codex CLI** 或 **Claude Code**；智能体本身必须开源时，用 **OpenCode**、**Aider** 或 **goose**（核对于 2026-12）。
- **Codex CLI** — 适合：要用 OpenAI 的终端智能体，并能接受 Apache-2.0 客户端配合 OpenAI 托管模型。注意：rust-v0.175.0 移除了 `codex cloud` 和 `codex apply`（改用 `codex exec --cloud`）；最新稳定版为 [rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（2026-12-23）。
- **Claude Code** — 适合：终端会话要用当前 Claude 阵容，包括 Fable、Opus 5.6 和 Sonnet 5.6。注意：能调用哪个模型取决于订阅或 API 密钥，而不是是否装了 CLI（[文档](https://code.claude.com/docs/en/overview)）。
- **OpenCode** — 适合：要一个可以指向多个提供商的开源终端智能体。注意：v2.6.x 已弃用 Electron 切换至 Rune 原生桌面/网页端（并延续 v2.5.x 对 Git/URL 插件更严格的 `plugin.use` 通配符规则），迁移前请核对旧插件配置（[发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)）。
- **Aider** — 适合：会话应是了解 Git 的结对程序员，而不是长时间自主任务。注意：它会修改你指定的工作区（[仓库](https://github.com/Aider-AI/aider)）。
- **goose** — 适合：要本地 CLI 加桌面外壳，并用扩展配方。注意：配方可能授予仓库以外的工具（[仓库](https://github.com/aaif-goose/goose)）。

**我想使用 IDE 编程智能体**
→ 工作留在编辑器里时用 **Cursor** 或 **Cline**，租户在 GitHub 时用 **GitHub Copilot**，人们说的旧 Windsurf 流程现在对应 **Devin Desktop**（核对于 2026-12）。
- **Cursor** — 适合：要在编辑器里并行使用本地和云端智能体，并能从 Slack、Teams 和 GitHub 发起。注意：即使编辑器在本地，云端智能体仍会在笔记本之外处理代码（[更新日志](https://cursor.com/changelog)）。
- **Cline** — 适合：要一个先提出文件修改和终端命令、再等批准的编辑器智能体。注意：已于 2026-12-16 被 Replit 收购（保持 Apache-2.0；托管积分与 ClinePass 至 2027-01-15 截止）——应核对 GitHub 发布列表，而非插件市场截图（[仓库](https://github.com/cline/cline)）。
- **GitHub Copilot** — 适合：希望 Visual Studio、VS Code 和 `gh` 共用一套智能体策略。注意：Copilot 里的模型可用性按 GitHub 的节奏变化，包括下架（[功能页](https://github.com/features/copilot)）。
- **Devin Desktop** — 适合：团队仍把产品叫作 Windsurf。注意：该 IDE 已于 2026-06-02 更名，windsurf.com 会跳转到 Devin；Cascade 于 2026-07-01 停止服务（[更名说明](https://devin.ai/blog/windsurf-is-now-devin-desktop/)）。

---

### 🧑 个人与效率

日常助手。托管账号和你自己运行的进程是不同的产品。核对日期 2026-12-09。

**我想要会议记录和待办事项**
→ 先录下或上传会议，再用能保留逐字稿的工具抽出负责人和日期；不要把摘要当成记录本身（核对于 2026-12）。
- **Gemini Notebook** — 适合：你可以上传逐字稿，并想针对这组来源提问和生成音频概览。注意：它只根据你给的来源回答，不会补上它没听到的会议（[产品](https://notebooklm.google.com/)）。
- **Microsoft 365 Copilot Autopilot** — 适合：会议、邮件和文件已经在 Microsoft 365 里，并且该租户已启用 Autopilot（原名 Scout）。注意：2026 年 9 月 25 日的公告仍把 Autopilot 描述为正在扩大到私人预览，因此 2026 年 6 月的 Scout 博文并不能证明预览已经开启（[公告](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Qwen3-ASR** — 适合：希望用 Apache-2.0 权重做语音识别，并覆盖中文方言。注意：识别不是待办清单；抽出负责人仍要第二个模型（[权重](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Khoj** — 适合：笔记应进入你托管的知识库。注意：除非接上录音，它不会加入通话（[仓库](https://github.com/khoj-ai/khoj)）。

**我想要起草和修改文字的帮助**
→ 托管修改用 **Claude** 或 **ChatGPT**；草稿不能离开本机时用本地应用（核对于 2026-12）。
- **Claude** — 适合：文章很长，并且你希望用项目保存素材笔记。注意：让它保留你仍需核实的断言（[产品](https://claude.ai/)）。
- **ChatGPT** — 适合：要画布、文件，以及之后转到幻灯片或图像。注意：这些工具是否存在取决于套餐（[产品](https://chatgpt.com/)）。
- **Jan** — 适合：草稿是保密的，而且本地模型已经够用。注意：修改质量会随你能放下的模型下降（[仓库](https://github.com/janhq/jan)）。
- **LibreChat** — 适合：团队应能更换写作模型而不更换产品。注意：这个 MIT 应用把聊天存在你运营的基础设施里（[仓库](https://github.com/LibreChat-AI/LibreChat)）。

**我想要邮件和日历助手**
→ 优先使用已经在你所用邮箱里的助手，并在它发送或预订之前要求确认（核对于 2026-12）。
- **Gemini Task** — 适合：邮件和日历在 Google Workspace，并且你想要 Gemini 应用里的托管智能体。注意：spark 链接现已说明 Gemini Task，对 18 岁及以上用户在 190 个国家和地区免费，且不在欧洲经济区、瑞士、英国和尼日利亚提供（[产品](https://gemini.google/overview/agent/spark/)）。
- **Microsoft 365 Copilot Autopilot** — 适合：邮箱是 Microsoft 365，并且该租户已启用 Autopilot（原名 Scout）。注意：2026 年 9 月 25 日的公告仍把私人预览写在当月末，2026 年 6 月的介绍并不能保证租户已启用（[公告](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Claude** — 适合：邮箱工作是起草，发送仍需要人。注意：连接器不等于可以不经你设定的确认就发送（[产品](https://claude.ai/)）。
- **n8n** — 适合：你宁愿画出规则，也不想再买一个助手。注意：能发邮件的工作流需要批准节点，许可是 fair-code（[许可](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。

**我想要笔记的第二大脑**
→ 用 **Khoj** 或一套 RAG 为你真正保存的笔记建索引；不要指望聊天记录自己变成知识库（核对于 2026-12）。
- **Khoj** — 适合：工作就是搜索笔记、文档和图片。注意：没建索引的文件夹仍然不可见（[仓库](https://github.com/khoj-ai/khoj)）。
- **AnythingLLM** — 适合：要一个以文档对话为目的的桌面或小团队应用。注意：模型和嵌入由你选择，质量也由此决定（[仓库](https://github.com/Mintplex-Labs/anything-llm)）。
- **LlamaIndex** — 适合：第二大脑是一个你会持续扩展的应用。注意：笔记变化时必须重新跑索引（[仓库](https://github.com/run-llama/llama_index)）。
- **Open WebUI** — 适合：笔记对话应是本地模型前面的共享网站。注意：部署变大后，品牌条款会适用（[许可](https://github.com/open-webui/open-webui/blob/main/LICENSE)）。

**我想要手机上的个人助手**
→ 想要系统级动作时用手机自带的助手；只有在接受其安装和权限时，才另装本地智能体（核对于 2026-12）。
- **Apple Intelligence** — 适合：手机是 iPhone，动作应走 App Intents。注意：功能因设备、语言和地区而不同（[产品](https://www.apple.com/apple-intelligence/)）。
- **Google Gemini for Android** — 适合：Android 应使用 Gemini 做了解应用的动作。注意：欧盟对第三方助手访问 Android 有监管时间表，不是你今天就能拨动的开关（[产品](https://gemini.google/)）。
- **Samsung Galaxy AI** — 适合：设备是受支持的 Galaxy 手机。注意：功能取决于设备、语言、地区和网络（[产品](https://www.samsung.com/us/galaxy-ai/)）。
- **Nova Personal Agent** — 适合：要一个 GPL-3.0 的语音优先智能体，NearSide 手机客户端在设备上运行工具。注意：可选的云功能与设备端功能是分开的数据路径（[仓库](https://github.com/deepnovacore/NovaPersonalAgent)）。

**我想要按计划运行的智能体**
→ 使用已经具备计划和持久日志的运行时，并让每次运行都可以安全重复（核对于 2026-12）。
- **OpenClaw** — 适合：工作是带渠道和定时任务的个人智能体。注意：计划会重复一次错误的工具调用，直到你停掉它（[仓库](https://github.com/openclaw/openclaw)）。
- **Hermes Agent** — 适合：定时任务还应在运行之间更新技能和记忆。注意：消息网关会扩大谁能触发这个任务（[说明](https://nousresearch.com/hermes.md)）。
- **n8n** — 适合：计划是一张普通 SaaS 步骤加一次模型调用的图。注意：fair-code 条款适用，重试可能重复发送（[许可](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Agent Barn** — 适合：计划应在 Kubernetes 上运行 OpenClaw 或 Hermes，并留下审计日志。注意：集群由你运营，Helm 安装不是托管邮箱（[仓库](https://github.com/aai-labs/agent-barn)）。

**我想要日语日常助手**
→ 优先选择带当前日语模型或界面的产品，并用你自己的消息测试敬语、人名和日期（核对于 2026-12）。
- **PLaMo 3 Translate** — 适合：难点是在多种语言与日语之间翻译。注意：社区许可不是 OSI 许可（[公告](https://www.preferred.jp/ja/news/1858)）。
- **ChatGPT** — 适合：要一个有日语界面和语音的托管助手。注意：核对套餐的数据区域，不要假设数据留在东京（[产品](https://chatgpt.com/)）。
- **Claude** — 适合：日常工作是长篇日语文档。注意：连接器的区域跟随 Anthropic 套餐（[产品](https://claude.ai/)）。
- **Jan** — 适合：你会在本地运行一个能处理日语的开放模型。注意：应用不会补上模型本身没有的日语能力（[仓库](https://github.com/janhq/jan)）。

**我想在自己的电脑上进行语音聊天**
→ 把本地语音模型和托管的实时 API 分开，并用你的麦克风测试打断（核对于 2026-12）。
- **Qwen3-ASR** — 适合：语音识别应使用 Apache-2.0 权重运行。注意：要进行对话，你仍需要语言模型和语音合成模型（[权重](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Qwen3-TTS** — 适合：语音输出也应使用 Apache-2.0 权重。注意：声音设计是单独的检查点 Qwen3-TTS-12Hz-1.7B-VoiceDesign。这个 CustomVoice 检查点本身同时支持流式与非流式生成（[权重](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **Pipecat** — 适合：你会把这些模型接进本地流水线。注意：只要有一段是托管 API，本地流水线仍会对外请求（[仓库](https://github.com/pipecat-ai/pipecat)）。
- **GPT-Realtime-2.1** — 适合：你接受托管的语音到语音模型，以减少集成工作。注意：音频会离开这台电脑（[模型](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。

---

### 🎨 内容与媒体制作

这些选择用于制作素材。厂商演示不等于你可以使用真人的面孔、声音或商标。

**我想要营销或产品图片**
→ 需要托管编辑时从 **Nano Banana 3** 或 **GPT-Image-2.6** 开始；大量静帧用 **FLUX 3.1**（核对于 2026-12）。
- **Nano Banana 3** — 适合：图像必须通过 Gemini API 生成或编辑，包括版式很重的产品图。注意：锁定分辨率前先看当前价格表；不要把新工作放在已退役的 DALL·E 3 API 上（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3)）。
- **GPT-Image-2.6** — 适合：你要用 OpenAI 做图像生成或编辑，包括 SVG 或短 GIF。注意：`gpt-image-2` 与 `gpt-image-2-2026-04-21` 为 Deprecated，关停日期 February 10, 2027；推荐替换是 `gpt-image-2.6-sunburst` 或 `gpt-image-2.6-flare`（[弃用表](https://developers.openai.com/api/docs/deprecations)）。
- **Seedream 5.5** — 适合：素材会经过多轮修改，并且必须保持视觉一致。注意：这是字节的图像系列，不是 Seedance 视频系列（[文章](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。
- **FLUX 3.1** — 适合：你需要通过 Black Forest Labs API 快速生产静帧。注意：博文把静帧标为 1 MP 下每张图 `fast` $0.015、`quality` $0.030。这是静帧价格，不是视频报价（[文章](https://bfl.ai/blog/flux-3-1)）。
- **MiniMax H3-Image** — 适合：你想要可下载的权重，做带多张参考图的 4K 图像。注意：社区许可不是 Apache-2.0（[权重](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)）。

**我想根据简报做短视频**
→ 在 Gemini API 上做对话式修改用 **Gemini Omni 1.2 Flash**，权重必须在你这边跑时用 **LTX-2.5**。不要在 Veo 3.1 预览上新开一条 Gemini API 流水线（核对于 2026-12）。
- **Gemini Omni 1.2 Flash** — 适合：会有人用对话和少量参考图来改这条片子。注意：当前默认是最长 15 秒的托管片段，更早的 Omni Flash 请求会被转到这里（[文档](https://aistudio.google.com/docs/omni)）。
- **Veo 3.1** — 适合：你已经有 Gemini Enterprise Agent Platform 上的 Veo 3.1 GA 访问权限。注意：Gemini API 预览 ID veo-3.1-generate-preview、veo-3.1-fast-generate-preview 和 veo-3.1-lite-generate-preview 已于 2026-10-22 关闭，而且指南里的示例代码仍在调用已关闭的预览 ID。新的 Gemini API 视频工作应放在 Gemini Omni 1.2 Flash 上（[文档](https://aistudio.google.com/docs/veo)）。
- **HappyWan** — 适合：你想要托管的参考视频，包括更长的单镜头。注意：没有开放权重；45 秒是托管单镜头的上限，不是无限时间轴（[文档](https://docs.qwencloud.com/models/happywan)）。
- **Runway Gen-4.5** — 适合：成片会在制作编辑器里完成，而不是一次 API 调用。注意：OpenAI Videos API 的关闭日 2026-09-24 已过，不要把新流程建在 Sora 2 上（[模型](https://docs.dev.runwayml.com/guides/models/)）。
- **Seedance 2.5** — 适合：你需要最长约 30 秒的托管单镜头，并带多张图像、视频和音频参考。注意：Seedance API 的官方定价页列出 Dreamina-Seedance-2.5：480p/720p 输入不含视频为每百万 token $12.84，含视频为 $7.68；1080p 不含视频为 $14.04，含视频为 $8.4。该页没有列出 Seedance 2.6 的价格（[定价](https://seed.bytedance.com/en/seedance-enterprise/api)）。
- **LTX-2.5** — 适合：你想要可下载的权重，在自己的硬件上做多镜头视频和音频。注意：许可是针对该模型的商业条款，不是笼统的开源授权（[权重](https://huggingface.co/Lightricks/LTX-2.5)）。

**我想要生成音乐或配乐**
→ Gemini API 成曲用 **Lyria 4**（或 **Lyria 3.5**），托管工作室用 **Suno v6.1**，较小的开放权重变体够用时用 **Stable Audio 3.0**（核对于 2026-12-25）。
- **Lyria 4** — 适合：希望通过 Gemini API 生成 48 kHz 完整歌曲（约 45 秒至 5 分钟）、支持多轮编辑并带 SynthID/C2PA 溯源。注意：仅限付费层，每首/每次编辑 $0.10（无免费额度），且实时 `lyria-realtime-exp` / `BidiGenerateMusic` Live Music API 已于 2026-12-15 关闭且不会自动改路由（[模型文档](https://aistudio.google.com/docs/models/lyria-4)、[弃用说明](https://aistudio.google.com/docs/deprecations)）。
- **Suno v6.1** — 适合：你想要人声、浏览器工作室，以及你已验证的声音。注意：自定义声音仍需要 Suno 的验证。v6.1 是 2026 年 12 月 14 日文章里的订阅者模型，并建立在 v6 之上。本条不声称 v5.5 的生成已经关闭（[v6.1](https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration)）。
- **Eleven Music** — 适合：音乐要和 ElevenLabs 的语音智能体或转写流程放在一起。注意：音乐生成和实时转写是同一网站上的不同产品（[网站](https://elevenlabs.io/)）。
- **Stable Audio 3.0** — 适合：中号或小号的开放权重已经够用，并且你能满足 Stability 的许可。注意：Large 和开放权重大小并不共享同一种部署权利（[产品](https://stability.ai/stable-audio)）。

**我想修改一张已有的图片**
→ 优先选择带指令编辑和参考图的模型：**Nano Banana 3**、**GPT-Image-2.6** 或 **Midjourney V8.2 Edit**（核对于 2026-12）。
- **Nano Banana 3** — 适合：你需要通过 Gemini API 做蒙版、分层或高分辨率输出。注意：官方价目表里，图像输出和文本输出是分开计价的（[价格](https://ai.google.dev/gemini-api/docs/pricing)）。
- **GPT-Image-2.6** — 适合：编辑由标注引导，或必须留在 OpenAI API 里。注意：`gpt-image-2` 与 `gpt-image-2-2026-04-21` 为 Deprecated，关停日期 February 10, 2027；推荐替换是 `gpt-image-2.6-sunburst` 或 `gpt-image-2.6-flare`（[弃用表](https://developers.openai.com/api/docs/deprecations)）。
- **Midjourney V8.2 Edit** — 适合：作者已经在 Midjourney 里工作，并能提供最多四张参考图。注意：V9 自 2026 年 12 月 9 日起是默认生成器，对 V9 图像的编辑使用 V8.2 Edit Model。V8.1 不是当前默认（[版本](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)）。
- **FLUX 3.1** — 适合：你想要快速的 API 修改，并且已经有 Black Forest Labs 账户。注意：FLUX.2 的开放权重变体与托管的 3.1 API 条款不同（[文章](https://bfl.ai/blog/flux-3-1)）。
- **Seedream 5.5** — 适合：同一张产品图必须经得起一长串修改。注意：多轮一致性是厂商的说法；用你自己的产品图来核对（[文章](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。

**我想把书面简报做成幻灯片**
→ 幻灯片要留在 Canva 里可编辑时用 **Canva Cora**；简报已经在对应助手里时用 **ChatGPT** 或 **Claude**（核对于 2026-12）。
- **Canva Cora** — 适合：产出应是可编辑的营销物料，而不是一条配文。注意：可用性跟随 Canva 自己的发布节奏（[新闻](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)）。
- **ChatGPT** — 适合：简报、文件和之后的图像交接已经在 ChatGPT 里。注意：画布和幻灯片工具是否存在取决于套餐（[产品](https://chatgpt.com/)）。
- **Claude** — 适合：素材笔记很长，并且应留在 Claude 项目里。注意：幻灯片草稿仍可能编造图表；核对每一个数字（[产品](https://claude.ai/)）。
- **Gemini Task** — 适合：简报已经在 Google Workspace 里，托管智能体可以从中起草。注意：spark 链接现已说明 Gemini Task，对 18 岁及以上用户在 190 个国家和地区免费，且不在欧洲经济区、瑞士、英国和尼日利亚提供（[产品](https://gemini.google/overview/agent/spark/)）。

**我想把一份文档听成口头简报**
→ 先写摘要，再在本机用 **Qwen3-TTS** 或 **Kokoro-82M** 朗读；可以接受托管声音时用 **Eleven v4**（核对于 2026-12）。
- **Qwen3-TTS** — 适合：声音必须是你可以自己运行的 Apache-2.0 权重。注意：Base、CustomVoice 和 VoiceDesign 是不同的检查点（[权重](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **Kokoro-82M** — 适合：你想要一个小的本地声音，并能接受有限的说话人。注意：它只生成语音，不会核对摘要对不对（[权重](https://huggingface.co/hexgrad/Kokoro-82M)）。
- **Eleven v4** — 适合：你想要托管的富有表现力的语音，并且可以把文本发给 ElevenLabs。注意：文本会离开你的机器，音乐是另一个产品（[模型](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4)）。
- **Docling** — 适合：文档是 PDF，简报必须顺着标题和表格来。注意：解析器不写简报，它只为模型保留结构（[仓库](https://github.com/docling-project/docling)）。

---

### 📄 数据与文档

先解析，再约束输出。一张流畅的表不是已经核对过的数字。

**我想对扫描件和照片做 OCR**
→ 托管的结构化读取用 **Mistral OCR 4.1**；流程留在你自己的部署里时用 **Docling** 和 **RAGFlow**（核对于 2026-12）。
- **Mistral OCR 4.1** — 适合：你想从托管 OCR API 得到段落、块标签和置信度。注意：置信度是你做检查的输入，不是格子一定正确的保证（[模型](https://docs.mistral.ai/models/ocr-4-1)）。
- **Docling** — 适合：页码、表格和阅读顺序必须在转换后还在。注意：转换器不知道哪一枚章才是签名（[仓库](https://github.com/docling-project/docling)）。
- **RAGFlow** — 适合：语料是扫描 PDF、表格和图表，并且你想要围绕它们的 RAG 引擎。注意：深度文档理解仍会漏掉你没抽样过的手写和印章（[仓库](https://github.com/infiniflow/ragflow)）。
- **Unstructured** — 适合：你想在自己的索引前面使用开源的切分组件。注意：切分不是字段抽取；你仍要把块映射到自己的模式（[仓库](https://github.com/Unstructured-IO/unstructured)）。

**我想从发票和表单抽出字段**
→ 用 **Docling** 或 **Mistral OCR 4.1** 读页面，再用 **Pydantic AI** 校验字段，然后才允许入账（核对于 2026-12）。
- **Docling** — 适合：明细和合计必须保留表格坐标。注意：错位的列看起来仍像一个数字（[仓库](https://github.com/docling-project/docling)）。
- **Mistral OCR 4.1** — 适合：你想在托管 API 上拿到块标签和置信度。注意：低置信度应阻止入账，而不是被四舍五入掉（[模型](https://docs.mistral.ai/models/ocr-4-1)）。
- **Pydantic AI** — 适合：每张发票在进入账本之前必须符合类型化的模式。注意：v2.80.0 是安全修复；不要停在 2.79.0 或更早版本（[发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **LlamaIndex** — 适合：抽出的字段必须引用它们来自的那一页。注意：引用了错误的一页，仍然是一条引用（[仓库](https://github.com/run-llama/llama_index)）。

**我想对数据仓库做 text-to-SQL**
→ 在 **WrenAI** 里定义指标，或在 **LangGraph** 里用只读角色生成 SQL；不要在已归档的 **Vanna** 上新开项目（核对于 2026-12）。
- **WrenAI** — 适合：分析师应查询你一次定义好的具名指标。注意：旧的聊天应用已冻结，仓库也不是每一条路径都用同一种许可（[仓库](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 适合：查询、拒绝和人工批准都应是显式状态。注意：数据库角色只给只读；流畅的 SQL 不是写入许可（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 适合：分析智能体还需要文件、记忆，以及画图用的沙箱。注意：仓库凭证和评测集仍要你自己带（[仓库](https://github.com/langchain-ai/deepagents)）。
- **Vanna** — 适合：你是在维护已有的 Vanna 部署，而不是选择新栈。注意：该 GitHub 仓库已于 2026-03-29 归档（[仓库](https://github.com/vanna-ai/vanna)）。

**我想要符合模式的模型输出**
→ 用 **Pydantic AI** 或提供商的模式做校验；**Claude Sonnet 5.5** 要单独测试，因为它会拒绝强制工具选择（核对于 2026-12）。
- **Pydantic AI** — 适合：Python 调用方需要类型化对象，而不是一份也许能解析的 JSON。注意：至少升级到 v2.80.0；更早版本在安全公告里（[发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **OpenAI Agents SDK** — 适合：智能体已经在用 OpenAI 的交接，并且你可以在代码里校验最终对象。注意：稳定版和 v1 alpha 的轮次默认值并不相同（[仓库](https://github.com/openai/openai-agents-python)）。
- **Google Agent Development Kit** — 适合：工作流是 Gemini 上的 Python，工具应返回结构化部分。注意：2.x 与 1.x 维护线不能互换（[仓库](https://github.com/google/adk-python)）。
- **Claude Sonnet 5.5** — 适合：你想要一个强的通用模型，并且可以接受非强制的工具使用。注意：在这个模型上，`tool_choice` 为 `any` 或 `tool` 会返回 HTTP 400（[模型](https://www.anthropic.com/claude-sonnet-5-5)）。
- **DSPy** — 适合：你会用已经标注的例子来优化一个类型化程序。注意：优化器不能代替线上路径上的模式检查（[仓库](https://github.com/stanfordnlp/dspy)）。

**我想在模型看到之前涂掉个人数据**
→ 用 **Presidio** 这类确定性检测器先涂掉，再只发送涂掉后的文本；不要让模型成为唯一的过滤器（核对于 2026-12）。
- **Presidio** — 适合：姓名、邮箱和标识符应由你可以测试的识别器找出。注意：识别器会漏掉你没配置它去看的东西（[仓库](https://github.com/microsoft/presidio)）。
- **LangGraph** — 适合：涂改、模型调用和拒绝应是分开的状态。注意：把原始文档和提示放在同一个状态里，等于撤销了涂改（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Shieldstral 1.0** — 适合：涂改之后剩下的文本还需要一个策略标签。注意：它是公开预览的分类器，不是涂改引擎（[模型](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Langfuse** — 适合：你必须证明追踪里存的是涂改后的视图。注意：追踪工具记录你发给它的内容；它默认不会涂改（[仓库](https://github.com/langfuse/langfuse)）。

**我想比较两份合同**
→ 两份都用 **Docling** 解析，用 **LlamaIndex** 检索条款，再把差异交给有资格的审阅者（核对于 2026-12）。
- **Docling** — 适合：条款编号和表格必须跟文本留在一起。注意：解析器不决定哪个版本说了算（[仓库](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 适合：审阅者需要把两段文字并排放在一起。注意：缺失的修订不会自己说明自己缺了（[仓库](https://github.com/run-llama/llama_index)）。
- **Claude for Legal** — 适合：律所已经在该事项上使用 Anthropic 的法律连接器。注意：插件不能代替律师（[仓库](https://github.com/anthropics/claude-for-legal)）。
- **Claude** — 适合：律师希望在他们已经使用的项目里起草长篇比较。注意：引用仍需要人来看（[产品](https://claude.ai/)）。

**我想要依据一份长文档来回答**
→ 用 **Docling** 解析，用 **LlamaIndex** 检索；只有在段落已经附上之后，才去选长上下文模型（核对于 2026-12）。
- **LlamaIndex** — 适合：每个回答都应展示它用到的段落。注意：检索可能引用长文件里错误的一节（[仓库](https://github.com/run-llama/llama_index)）。
- **Docling** — 适合：文档是 PDF、Office 文件或值得保留结构的扫描件。注意：转换时丢掉的内容，稍后会变成错误答案（[仓库](https://github.com/docling-project/docling)）。
- **Gemini Notebook** — 适合：阅读者想要一个针对有限来源的托管笔记本。注意：笔记本不是原始文件的记录系统（[产品](https://notebooklm.google.com/)）。
- **Khoj** — 适合：这份长文档和你的其他个人知识放在一起。注意：你从未建索引的文件不会出现（[仓库](https://github.com/khoj-ai/khoj)）。

**我想在电子表格里得到帮助**
→ 表格仍是事实来源；用 **ChatGPT** 或 **Claude** 起草公式，不可信的计算放在 **E2B** 里执行（核对于 2026-12）。
- **ChatGPT** — 适合：你想在托管对话里上传工作簿并起草公式。注意：文件工具取决于套餐，起草的公式仍可能引用错误的列（[产品](https://chatgpt.com/)）。
- **Claude** — 适合：工作簿是一长串笔记项目里的一个文件。注意：让它保留你还没核对的单元格（[产品](https://claude.ai/)）。
- **E2B** — 适合：生成的代码应在沙箱里跑，而不是在分析师的笔记本电脑上。注意：沙箱时长和出站流量是与模型 token 分开的账单（[仓库](https://github.com/e2b-dev/E2B)）。
- **WrenAI** — 适合：数字已经在带具名指标的数仓里，表格只是一个视图。注意：语义层不会去核对有人手改过的电子表格（[仓库](https://github.com/Canner/WrenAI)）。

---

### ⚙️ 自动化与运维

把批准、预算和日志放在模型外面。一次成功的演示不是运维制度。

**我想在表单提交时跑一个工作流**
→ 用 **n8n** 或 **Dify** 画出路径；任何发送、付款或删除的步骤都要有人（核对于 2026-12）。
- **n8n** — 适合：流程是普通的 SaaS 步骤加上一次模型调用。注意：许可是 fair-code，重试可能重复发送（[许可](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Dify** — 适合：操作人员应能不发版就修改智能体流程。注意：不要把它的许可说成纯粹的 MIT；去读仓库条款。v1.17.0 是 2026 年 8 月的版本线，不是对今天的承诺（[仓库](https://github.com/langgenius/dify)）。
- **Coze Studio** — 适合：团队想要一个可以从 Apache-2.0 仓库自己运行的可视化智能体构建器。注意：Coze.cn（已于 2026-12-11 更名为 TRAE 轻量版 / `lite.trae.cn`）是与这个仓库分开的中国大陆产品（[仓库](https://github.com/coze-dev/coze-studio)）。
- **Mastra** — 适合：工作流是 TypeScript，并且应和产品放在同一个仓库。注意：核心是 Apache-2.0；企业目录有另外的条款（[仓库](https://github.com/mastra-ai/mastra)）。

**我想要一个托管我的智能体的运行时**
→ 你要自己跑 OpenClaw 或 Hermes 时用 **Agent Barn**，可视化应用用 **Dify**，宿主必须是 AWS 时用 **Amazon Bedrock AgentCore**（核对于 2026-12）。
- **Agent Barn** — 适合：你想要自托管的控制面、聊天前端，以及 Kubernetes 上的审计日志。注意：集群由你运营；Helm 不包含模型账单（[仓库](https://github.com/aai-labs/agent-barn)）。
- **Dify** — 适合：非工程师应能把智能体工作流发布成一个应用。注意：沙箱和模型端点是配置，不是默认的私有部署（[仓库](https://github.com/langgenius/dify)）。
- **Amazon Bedrock AgentCore** — 适合：会话必须留在 AWS 上，并且可能要跑很多天。注意：运行时实例于 2026-08-06 正式可用，上限 14 天，这和更短的无服务器限制不是一回事（[公告](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/)）。
- **LangGraph** — 适合：你会把图部署在自己的数据库和队列旁边。注意：这个库不会自己托管自己，而且 1.3.0 需要 Python 3.11 或更新版本（[发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。

**我想微调或用强化学习训练模型**
→ 实际微调用 **Unsloth**，智能体强化学习实验用 **NVIDIA Molt**，要优化的是程序而不是权重时用 **DSPy**（核对于 2026-12）。
- **Unsloth** — 适合：你有数据集，以及该工具已经支持的基座模型。注意：速度说法取决于工作负载；基座权重的许可要另外核对（[仓库](https://github.com/unslothai/unsloth)）。
- **NVIDIA Molt** — 适合：实验是 PyTorch 里的智能体强化学习，并用 vLLM 做采样。注意：这是训练栈，不是经过认证的机器人控制器（[仓库](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **DSPy** — 适合：你能给输出打分，并且更想优化提示和程序。注意：编译出来的程序仍会调用你接上的那个模型（[仓库](https://github.com/stanfordnlp/dspy)）。
- **Hugging Face TRL** — 适合：你想用常见的训练器栈做监督微调或偏好微调。注意：TRL 不会把基座模型的许可一并给你（[仓库](https://github.com/huggingface/trl)）。

**我想把一个本地模型提供给多个应用**
→ 简单的本地 API 用 **Ollama**，CPU 或较小 GPU 用 **llama.cpp**，多个应用需要连续批处理时用 **vLLM** 或 **SGLang**（核对于 2026-12）。
- **Ollama** — 适合：应用只需要一个兼容 OpenAI 的本地端点。注意：你拉取的模型仍受该模型自己的许可约束（[仓库](https://github.com/ollama/ollama)）。
- **llama.cpp** — 适合：服务器应在你已有的硬件上跑 GGUF。注意：量化会改变质量；要实测（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **vLLM** — 适合：多个内部应用需要 GPU 服务器上的吞吐。注意：v0.36.0（2026-12-25）的默认发行镜像基于 Python 3.14 / CUDA 13.2，ROCm 10.1 镜像另行发布，升级前请核对 GPU 驱动兼容性（[发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)）。
- **SGLang** — 适合：你想要一个带结构化生成、并且已经集成了你要用的模型的服务栈。注意：Latest 发布是 v1.0.1（发布页写 22 Dec，页面没有印年份；GitHub API published_at 2026-12-22T05:08:06Z）。从 0.5 系列（含 v0.5.19）升级会移除在 0.5 中弃用的标志，管理路由需要 admin API key（[发布](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)）。

**我想要能路由模型并封顶花费的网关**
→ 在模型调用之前执行预算：自托管网关用 **Bifrost**，账户在 AWS 用 **Amazon Bedrock Gateway**（核对于 2026-12）。
- **Bifrost** — 适合：你想要一个 Apache-2.0 的网关，自己部署，并带路由和防护。注意：网关限制不了你同时还在直接调用的那个提供商（[仓库](https://github.com/maximhq/bifrost)）。
- **Amazon Bedrock Gateway** — 适合：花费必须在请求到达 Bedrock 模型之前按用户或组停住，并且账户处于 2026 年 12 月 1 日公告所述的门控预览中。注意：该公告把 Bedrock Gateway 置于门控预览；它是 AWS 功能，不是可移植的代理（[新闻](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **OpenRouter** — 适合：一把密钥要能访问多个托管模型，方便你比较。注意：统一 API 本身不是按团队的预算（[网站](https://openrouter.ai/)）。
- **Helicone** — 适合：你需要调用之后的 token 和费用日志。注意：可观测性不会拒绝超预算请求，除非你另外加上这个控制（[仓库](https://github.com/Helicone/helicone)）。

**我想让智能体搜索网页并抓取页面**
→ 用 **Firecrawl** 或 **Crawl4AI** 抓取页面；只有任务是一个活的网站而不是一份文档时，才用 **Browser Use**（核对于 2026-12）。
- **Firecrawl** — 适合：你想要一个返回适合模型的页面的爬虫，并且能接受服务器的许可。注意：服务器是 AGPL-3.0，SDK 是 MIT；这不是同一种授权（[仓库](https://github.com/firecrawl/firecrawl)）。
- **Crawl4AI** — 适合：爬虫应是你自己进程里的一个库。注意：你仍须遵守网站条款和 robots 决定（[仓库](https://github.com/unclecode/crawl4ai)）。
- **Browser Use** — 适合：智能体必须在已登录的网站里点击，而不只是下载 HTML。注意：浏览器智能体可以用用户的会话去操作；要限制范围（[仓库](https://github.com/browser-use/browser-use)）。
- **Perplexity** — 适合：你想要带引用的托管答案，并且不会自己去爬那些网站。注意：一条引用不是你可以归档的页面副本（[产品](https://www.perplexity.ai/)）。

**我想要 DevOps 或事故助手**
→ 让 **Claude Code** 或 **LangGraph** 的运维手册起草变更；进入生产之前必须有 CI 和一个人（核对于 2026-12）。
- **Claude Code** — 适合：事故响应是一次带测试的仓库变更。注意：编程智能体不是登录生产环境的许可（[文档](https://code.claude.com/docs/en/overview)）。
- **LangGraph** — 适合：运维手册把分诊、建议的命令和人工批准分成状态。注意：把批准存在提示外面（[仓库](https://github.com/langchain-ai/langgraph)）。
- **n8n** — 适合：自动化是告警、建单和状态页，不是主机上的 shell。注意：fair-code 条款适用，重试可能告警两次（[仓库](https://github.com/n8n-io/n8n)）。
- **Langfuse** — 适合：你需要上一次事故的工具调用记录，而不是另一个聊天机器人。注意：追踪是在你已经记下之后才有帮助；它们不会回滚变更（[仓库](https://github.com/langfuse/langfuse)）。

**我想要处理告警的安全运营助手**
→ 用 **Snyk Agent Scan** 扫描，用 **Garak** 或 **PyRIT** 测试你自己的智能体，并且不要让助手去打漏洞流量（核对于 2026-12）。
- **Snyk Agent Scan** — 适合：你要在智能体、MCP 服务或技能运行之前审查它。注意：输出模式是实验性的，扫描干净不是保证（[仓库](https://github.com/snyk/agent-scan)）。
- **Garak** — 适合：你想用一套开放的探测来测试你有权测试的模型。注意：探测只用于你拥有或获授权测试的系统（[仓库](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 适合：安全团队想要一个用于风险识别的 Python 工具包。注意：项目已迁到 microsoft/PyRIT；不要再沿用旧的 Azure 路径（[仓库](https://github.com/microsoft/PyRIT)）。
- **Codex Security** — 适合：工作是 OpenAI 编程产品里的应用安全审查。注意：Codex Security 扫描代码中的漏洞，同一文档里的 Daybreak Red Team 会测试正在运行的服务，并且可以扫描主机。它是应用安全产品，不是通用漏洞利用框架（[文档](https://developers.openai.com/codex/security)）。

---

### 🏥 行业与受监管工作

这些助手负责起草和检索。有资格的人仍对决定、申报和下单负责。

**我想要科学文献助手**
→ 用 **LlamaIndex** 或 **ScienceOne 100** 检索论文，把草稿当作阅读辅助，而不是实验方案（核对于 2026-12）。
- **ScienceOne 100** — 适合：工作是在该机构描述的中国科学院工具集里做科学检索。注意：文献系统不是制备某种物质的操作规程，也不是同行评议（[报道](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml)）。
- **LlamaIndex** — 适合：你已经有这些 PDF，并且需要引用回到具体页。注意：没有建索引的附录会从答案里消失（[仓库](https://github.com/run-llama/llama_index)）。
- **Perplexity** — 适合：你想要一份托管的起步文献表，并且会自己去打开论文。注意：引用可以指向你仍须阅读的来源（[产品](https://www.perplexity.ai/)）。
- **Gemini Notebook** — 适合：少量论文应留在一个带引文的笔记本里。注意：笔记本不是出版方的记录版本（[产品](https://notebooklm.google.com/)）。

**我想要诊所行政辅助，而不是诊断**
→ 在获准的行政文件上使用 **Docling** 和 **LlamaIndex**，并把每一项临床判断留给有资格的专业人员（核对于 2026-12）。
- **Docling** — 适合：接诊材料和行政 PDF 必须保留页码和表格。注意：解析后的表单不是医疗器械，也不是诊断（[仓库](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 适合：工作人员需要在草稿信旁边看到来源段落。注意：不要把记录发给机构未批准的检索器（[仓库](https://github.com/run-llama/llama_index)）。
- **LangGraph** — 适合：材料包要有缺失字段和人工交接这两种状态。注意：这个图不得被允许去推荐治疗方案（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Dify** — 适合：前台需要一个处理预约和收文的可视化工作流。注意：公开网站上的聊天组件可能收集你并不打算存储的健康数据（[仓库](https://github.com/langgenius/dify)）。

**我想要不能下单的市场研究**
→ 用 **Perplexity** 或 **LlamaIndex** 阅读，在沙箱里计算，并把下单留在模型调用不到的系统上（核对于 2026-12）。
- **Perplexity** — 适合：你想要一份带来源的公开信息简报。注意：一段带引用的话不是可以拿去交易的价格（[产品](https://www.perplexity.ai/)）。
- **LlamaIndex** — 适合：来源是你存档的申报和笔记。注意：检索可能漏掉改变数字的修订（[仓库](https://github.com/run-llama/llama_index)）。
- **WrenAI** — 适合：问题是你定义过名称的内部指标。注意：语义层不会让一个数字安全到可以拿去交易（[仓库](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 适合：研究、计算和书面拒绝交易应是分开的状态。注意：不要给这个图一个交易工具（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想让员工询问我们的手册**
→ 用 **LlamaIndex** 或 **RAGFlow** 为现行手册建索引，并明确说明这个回答不是政策决定（核对于 2026-12）。
- **LlamaIndex** — 适合：每个回答都必须展示手册里的段落。注意：留在索引里的旧文件会被当成现行版本引用（[仓库](https://github.com/run-llama/llama_index)）。
- **RAGFlow** — 适合：手册是一堆扫描的制度和表格。注意：文档理解不知道哪一份备忘录取代了另一份（[仓库](https://github.com/infiniflow/ragflow)）。
- **Khoj** — 适合：小团队想搜索他们已经保存的文件。注意：聊天应用里的权限不能代替文件系统权限（[仓库](https://github.com/khoj-ai/khoj)）。
- **Dify** — 适合：手册机器人应是公司不发版就能改的一个站点。注意：核对谁可以把新文件上传进知识库（[仓库](https://github.com/langgenius/dify)）。

**我想要一份律师会审阅的法律备忘录**
→ 备忘录以 **Docling** 和 **LlamaIndex** 为依据；**Claude for Legal** 只作为连接器，工作仍由律师审阅（核对于 2026-12）。
- **Docling** — 适合：依据是 PDF，而且页码很重要。注意：解析器不知道哪一条依据说了算（[仓库](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 适合：备忘录应引用检索到的段落。注意：缺失的附件不会自己说明自己缺了（[仓库](https://github.com/run-llama/llama_index)）。
- **Claude for Legal** — 适合：律所希望在已经用 Claude 处理的事项上使用 Anthropic 的法律连接器。注意：连接器需要律所自己的访问权限，插件不是律师（[仓库](https://github.com/anthropics/claude-for-legal)）。
- **Claude** — 适合：草稿很长，而且资料已经在一个项目里。注意：产品页面不是律师执照（[产品](https://claude.ai/)）。

**我想为审计保留每一次工具调用**
→ 用 **Langfuse** 或 **Arize Phoenix** 记录跨度，并把批准记录留在你自己的数据库里（核对于 2026-12）。
- **Langfuse** — 适合：你想要可自托管的提示、工具和评分追踪。注意：字段在进入追踪之前必须先涂改（[仓库](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 适合：追踪应遵循 OpenTelemetry，并留在你运行的存储里。注意：许可是 Elastic-2.0，不是 Apache-2.0（[仓库](https://github.com/Arize-ai/phoenix)）。
- **Agent Barn** — 适合：审计人员想要谁调用了哪个托管智能体的控制面日志。注意：日志覆盖的是这个控制面的前端；旁路 API 不会出现在里面（[仓库](https://github.com/aai-labs/agent-barn)）。
- **OpenTelemetry** — 适合：同一批跨度必须能被不止一家厂商读取。注意：GenAI 约定是一种模式，不是保留策略（[仓库](https://github.com/open-telemetry/semantic-conventions-genai)）。

---

### 🔒 本地与私有 AI

本地意味着你能指出那个进程和那块磁盘。带远程模型开关的桌面应用不是隔离网络。

**我想要给团队用的自托管聊天界面**
→ 在你运营的模型前面使用 **Open WebUI** 或 **LibreChat**；每个人应运行桌面应用时用 **Jan**（核对于 2026-12）。
- **Open WebUI** — 适合：团队需要一个放在本地或自托管模型前面的浏览器聊天。注意：品牌限制对小型部署有例外；在超过 50 个用户之前先读它（[许可](https://docs.openwebui.com/license)）。
- **LibreChat** — 适合：一个 MIT 界面应能连接团队已经付费的多个提供商。注意：数据库、配置和密钥由你运营（[仓库](https://github.com/LibreChat-AI/LibreChat)）。
- **LobeHub** — 适合：你想要以前叫 LobeChat 的那个项目，并让智能体按计划运行。注意：在再分发修改过的构建之前，先读当前许可（[仓库](https://github.com/lobehub/lobehub)）。
- **AnythingLLM** — 适合：这个应用的重点是和团队文档对话。注意：模型和嵌入由你选择，质量也由此决定（[仓库](https://github.com/Mintplex-Labs/anything-llm)）。
- **Jan** — 适合：每个人都在桌面应用里对本地模型对话。注意：远程提供商的集成会离开这台机器（[仓库](https://github.com/janhq/jan)）。
- **LM Studio** — 适合：你想要一个用于运行本地模型的闭源桌面应用。注意：在把它定为标准之前，先到厂商网站确认当前条款（[网站](https://lmstudio.ai/)）。

**我想把模型权重放在这台机器上**
→ 用 **Ollama** 或 **llama.cpp** 提供 **Gemma 4** 或 **Qwen3.8-27B**，并用实测内存，而不是相信激活参数量（核对于 2026-12）。
- **Ollama** — 适合：你想用一个本地 API 提供已经选好的模型。注意：拉取模型可能会对外通信；隔离必须在下载之前就开始（[仓库](https://github.com/ollama/ollama)）。
- **llama.cpp** — 适合：这台机器是 CPU 或一块较小的 GPU。注意：GGUF 的私密程度只取决于你运行它的那个进程（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Gemma 4** — 适合：你想要 Apache-2.0 的多模态权重，包括面向约 16 GB 机器的 12B。注意：在你的 GPU 上实测 12B；这个家族也有放不下的尺寸（[权重](https://huggingface.co/google/gemma-4-31B-it)）。
- **Qwen3.8-27B** — 适合：你想要 Apache-2.0 的 27B，在工作站 GPU 上接受图像和视频输入。注意：目录把它标在约 24 GB；不要假设 16 GB 显卡够用（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。

**我想要编程帮助且不向外调用模型**
→ 让 **Aider**、**OpenCode** 或 **goose** 连接本地服务；在你把这套环境称为私有之前，先关掉遥测（核对于 2026-12）。
- **Aider** — 适合：你想要一个指向本地模型的终端 git 工作流。注意：默认的模型设置很容易仍指向托管 API（[仓库](https://github.com/Aider-AI/aider)）。
- **OpenCode** — 适合：你想要当前的 OpenCode 项目，而不是更早那个已归档的仓库。注意：v2.7.0（2026-12-29）是原生 Rust Rune 桌面/网页线的当前稳定版。该版本移除独立的 webfetch 工具，改为 Code Mode 里的 fetch，仍由 webfetch 权限控制，并新增 opencode_api 权限，内置 plan 智能体默认拒绝该权限；请确认二进制来自 `anomalyco/opencode`（[发布](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)）。
- **goose** — 适合：你想要 Apache-2.0 的 AAIF 智能体，并指向本地端点。注意：v1.64.0 是 2026-12-17 的发布；扩展仍可能加上网络工具（[发布](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)）。
- **Ollama** — 适合：编程智能体应调用本机上的模型。注意：如果智能体还有网页工具，localhost 并不等于私有（[仓库](https://github.com/ollama/ollama)）。

**我想在手机或笔记本电脑上做端侧推理**
→ Apple 硬件用 **Core ML**，受支持的 Android 用 **Google AI Edge**，运行时要自己带时用 **llama.cpp**（核对于 2026-12）。
- **Core ML** — 适合：应用是 Apple 平台的，并且模型可以转换到那块芯片。注意：在目标设备上转换并测试；Mac 上的结果不是 iPhone 上的结果（[文档](https://developer.apple.com/documentation/coreml)）。
- **Google AI Edge** — 适合：部署目标是受支持的端侧运行时，而不是云 API。注意：选择设备真正支持的那种运行时（[文档](https://developers.google.com/edge)）。
- **llama.cpp** — 适合：你可以带上一个量化模型，并接受它的质量。注意：电池和发热是评测的一部分（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Nova Personal Agent** — 适合：你想要 GPL-3.0 的手机客户端，并在设备上运行工具。注意：可选的云功能是另一条数据路径（[仓库](https://github.com/deepnovacore/NovaPersonalAgent)）。

**我想要文档对话且厂商不留存**
→ 用 **LlamaIndex** 和 **Qdrant** 把文件和索引留在你控制的磁盘上，并且不要在聊天后面启用托管模型（核对于 2026-12）。
- **LlamaIndex** — 适合：你会自己建索引任务，并且可以把它指向本地模型。注意：默认的嵌入 API 就是一条留存路径（[仓库](https://github.com/run-llama/llama_index)）。
- **Qdrant** — 适合：向量应放在你运行的数据库里。注意：Qdrant Cloud 和你磁盘上的二进制文件是不同的部署（[仓库](https://github.com/qdrant/qdrant)）。
- **AnythingLLM** — 适合：你想要一个以文档对话为工作的桌面或小服务器应用。注意：把提供商切换成托管模型，就会把文本块发出去（[仓库](https://github.com/Mintplex-Labs/anything-llm)）。
- **Khoj** — 适合：你想要的整个产品就是搜索自己的笔记。注意：在线模型连接器是可选的，但也很容易忘了关掉（[仓库](https://github.com/khoj-ai/khoj)）。

**我想要留在本机的语音转文字**
→ 在本地使用 **Qwen3-ASR** 权重，或使用每一跳你都能说清的 **Pipecat** 流程（核对于 2026-12）。
- **Qwen3-ASR** — 适合：你可以自己运行 Apache-2.0 的 0.6B 或 1.7B 检查点。注意：流式仍需要你配置的运行时；权重本身不包含一个私有云（[权重](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Pipecat** — 适合：你会把语音识别、模型和语音合成装成独立进程。注意：只有其中每个服务都在本地，这条流程才是本地的（[仓库](https://github.com/pipecat-ai/pipecat)）。
- **Whisper** — 适合：你已经在本地运行这个开放权重的语音识别器，并且语言是它能处理的。注意：如果音频必须留在这台机器上，就不要把客户端指向托管的语音 API（[仓库](https://github.com/openai/whisper)）。
- **Kokoro-82M** — 适合：这条私有路径还需要把话再说出来，并且一个小的 Apache-2.0 声音就够了。注意：这是语音合成，不是识别器（[权重](https://huggingface.co/hexgrad/Kokoro-82M)）。

**我想要一台本地服务器给多个内部应用用**
→ 在内部域名后面放 **vLLM** 或 **SGLang**，并且不要再让这些应用去调用托管的孪生服务（核对于 2026-12）。
- **vLLM** — 适合：多个应用需要在共享 GPU 上做连续批处理。注意：办公网络上的一个开放端口不是访问策略（[仓库](https://github.com/vllm-project/vllm)）。
- **SGLang** — 适合：你还需要这台共享服务器提供结构化输出。注意：确认模型在你钉住的那个发布版本上受支持（[仓库](https://github.com/sgl-project/sglang)）。
- **Ollama** — 适合：应用不多，一个简单的本地 API 就够了。注意：局域网里共享的一个 Ollama 仍需要你自己加上的认证（[仓库](https://github.com/ollama/ollama)）。
- **Bifrost** — 适合：即使模型在本地，内部应用也应共享路由和日志。注意：本地服务器前面的网关仍可以被配置成故障转移到托管模型（[仓库](https://github.com/maximhq/bifrost)）。

**我想要私有的向量索引**
→ 把向量存在你运行的 **Qdrant** 或 **pgvector** 里，并用本地的 **Qwen3-Embedding** 检查点做嵌入（核对于 2026-12）。
- **Qdrant** — 适合：你想要一个可以自己运行的专用向量引擎。注意：云产品是可选的，它不是自托管的那个二进制文件（[仓库](https://github.com/qdrant/qdrant)）。
- **pgvector** — 适合：其余数据已经在 Postgres 里。注意：扩展不会替你加密这张表（[仓库](https://github.com/pgvector/pgvector)）。
- **Qwen3-Embedding** — 适合：你想在自己的 GPU 上使用 Apache-2.0 的嵌入权重。注意：0.6B、4B 和 8B 是不同的检查点；选你实测过的那个（[权重](https://huggingface.co/Qwen/Qwen3-Embedding-8B)）。
- **LlamaIndex** — 适合：索引任务、元数据和引用都应是你的代码。注意：托管嵌入的默认设置会把文本发出去（[仓库](https://github.com/run-llama/llama_index)）。

---

### 🎓 学习与研究

把来源留在笔记旁边。一段流畅的解释仍可能是错误的版本。

**我想带着出处读一篇论文**
→ 把 PDF 放进 **Gemini Notebook**，或用 **LlamaIndex** 建索引，让每条笔记都指向一页（核对于 2026-12）。
- **Gemini Notebook** — 适合：你想要一个针对少量 PDF、带引文的托管笔记本。注意：它不是出版方的副本，也不是实验室的文献管理器（[产品](https://notebooklm.google.com/)）。
- **LlamaIndex** — 适合：阅读笔记是一个你会持续使用的应用，并带页码引用。注意：更换 PDF 后要重新建索引（[仓库](https://github.com/run-llama/llama_index)）。
- **Khoj** — 适合：这篇论文会加入你已经在搜索的个人文库。注意：没建索引的文件夹仍然不可见（[仓库](https://github.com/khoj-ai/khoj)）。
- **Perplexity** — 适合：你需要对相关公开工作做第一遍浏览，然后再打开 PDF。注意：不要引用聊天记录；去引用论文（[产品](https://www.perplexity.ai/)）。

**我想用自己的笔记来练习一个科目**
→ 练习以 **LlamaIndex** 或 **Khoj** 为依据，并把教师或答案放在模型外面（核对于 2026-12）。
- **Khoj** — 适合：笔记是唯一允许的来源。注意：一次搜索落空看起来会像一节很短的课（[仓库](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 适合：你会做必须引用笔记的测验。注意：错误版本的笔记也会被自信地引用（[仓库](https://github.com/run-llama/llama_index)）。
- **LangGraph** — 适合：课程、测验和停止条件都是状态。注意：自信的解释仍可能超出学生的程度（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Claude** — 适合：你想用托管项目来存放课程文件。注意：套餐限额不会给答案评分（[产品](https://claude.ai/)）。

**我想要一个会保留链接的研究笔记本**
→ 有限的来源集用 **Gemini Notebook**；笔记本就是你自己的磁盘时用 **Khoj**（核对于 2026-12）。
- **Gemini Notebook** — 适合：来源是你上传并希望被引用的一组文件。注意：在笔记本里删掉一个来源，不等于在你的档案里删掉了那个文件（[产品](https://notebooklm.google.com/)）。
- **Khoj** — 适合：链接和文件应留在你会备份的存储里。注意：索引的新旧只取决于上一次同步（[仓库](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 适合：笔记本是一个应用，来源有你自己的模式。注意：URL 要你自己存；这个库不会变出一个持久链接（[仓库](https://github.com/run-llama/llama_index)）。
- **Perplexity** — 适合：你正在收集一份公开来源的初稿清单。注意：保存底下的链接，而不只是那一轮聊天（[产品](https://www.perplexity.ai/)）。

**我想翻译一门课且不丢失术语**
→ 用 **PLaMo 3 Translate** 或 **Claude** 翻译，并保留一份不允许模型改写的术语表（核对于 2026-12）。
- **PLaMo 3 Translate** — 适合：课程要在日语和许多其他语言之间转换。注意：社区许可不是 OSI 批准的许可（[公告](https://www.preferred.jp/ja/news/1858)）。
- **Claude** — 适合：课程是长文章，术语表放在项目里。注意：一句流畅的话仍可能把术语换了名字（[产品](https://claude.ai/)）。
- **Qwen3.8** — 适合：语言对包含中文，并且你会自己测试术语表。注意：选择提供商并不能确定课程存在哪个区域（[文档](https://www.alibabacloud.com/help/en/model-studio/)）。
- **LangGraph** — 适合：翻译、术语检查和人工审阅是分开的状态。注意：不要让这个图去发布课程（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想把自己写的笔记做成抽认卡**
→ 从 **Khoj** 或 **LlamaIndex** 的命中结果生成卡片，并拒绝任何不引用你笔记的卡片（核对于 2026-12）。
- **Khoj** — 适合：笔记已经在你搜索的文库里。注意：来自未索引文件夹的卡片，是来自模型记忆的卡片，不是来自你（[仓库](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 适合：每张卡片都必须存来源节点的 id。注意：这个检查要你自己写；检索不会替你做（[仓库](https://github.com/run-llama/llama_index)）。
- **Claude** — 适合：你想从上传的文件得到卡片的第一稿。注意：删掉那些添加了文件里没有的事实的卡片（[产品](https://claude.ai/)）。
- **ChatGPT** — 适合：笔记已经在你用来学习的聊天工作区里。注意：套餐里的文件工具不是间隔重复系统（[产品](https://chatgpt.com/)）。

---

### 🧠 模型选择类

*用量背景（[OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai/2026)，仅反映截至 2026-11-30 的 OpenRouter 平台流量，非全市场份额）：Agent 类 API Key 在 11 月发送了 79% 的 token（2025 年 12 月为 19%）；开放权重占 token 的 78%，但闭源模型仍占近四分之三消费额；付费混合单价下降 84%（主要受缓存驱动）；编程模型的 token 领先者几乎每周轮换。*

**我需要处理复杂多步推理的模型**
→ 在自己的任务上比较 **GPT-6.3 Astra** 和 **Claude Fable 5.2**；**Claude Opus 5.6**、**GPT-6.2 Sol** 和 **Gemini 4 Carbon** 是其余当前的取舍（核对于 2026-12）。
- **GPT-6.3 Astra** — 适合：任务是最难的推理、编程或计算机使用。注意：GPT-6.2 Astra 是上一款旗舰，仍以相同的标准价 $8/$40 在售，输入只有文本和图像。GPT-6.3 Astra 增加原生音频和 Responses 的 video_read 工具，以及最长 24 小时的持久模式；视频不是输入模态（[6.3 模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 模型](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Claude Fable 5.2** — 适合：你想要普遍可用的 Fable 模型 `claude-fable-5-2`。注意：Mythos 5.2 具有相同能力，但只能通过 Anthropic 的核验计划使用；思考保持开启，强制工具选择会返回 HTTP 400（[模型](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)）。
- **Claude Opus 5.6** — 适合：你想要当前的 Opus 级默认模型，上下文为 1M。注意：Opus 5.6 与 Opus 5.5 同价（[模型](https://www.anthropic.com/claude/opus)）。
- **GPT-6.2 Sol** — 适合：你想要 OpenAI 当前的均衡模型，用比 Astra 更低的价格做复杂工作。注意：GPT-6.1 Sol 仍在售，并不是这个默认；做预算之前先读当前 token 价格（[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Gemini 4 Carbon** — 适合：任务是 Gemini API 上的长程推理或深度核验。注意：Neon 和 Carbon 都是付费档。Gemini Helium（`gemini-helium`）是当前的日常档，价格与 Hydrogen 相同，为 $1.50/$7.50，升级路径是从 Hydrogen 到 Helium。Hydrogen 仍然可用。省略 agent_config 时，Antigravity 托管智能体默认使用 gemini-helium。Gemini 3.8 Flash 在介绍期内仍是更便宜的稳定端点，介绍期持续到 2026-12-31（[指南](https://aistudio.google.com/docs/choosing-a-model)）。

**我需要低成本高吞吐推理**
→ 按你的输出长度和缓存命中率测量 **GPT-6 Luna**、**Gemini 3.8 Flash** 和 **DeepSeek V4.1-Flash**。DeepSeek 的高峰时段是 UTC 01:00–04:00 和 06:00–10:00，限于周一至周五，不含中国法定节假日。周末和这些节假日全天为低谷（核对于 2026-12）。
- **GPT-6 Luna** — 适合：工作负载量很大，而且标价里的低 token 价格比最后一点质量更重要。注意：模型页上的价格不是重试之后每次成功任务的成本（[模型](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **DeepSeek V4.1-Flash** — 适合：你可以路由 `deepseek-flash`，并且已经看过今天的高峰和低谷价目。注意：已退役的 V4-Flash 名称会被路由到这里；不要按旧价目做预算（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Gemini 3.8 Flash** — 适合：Flash 的延迟和函数调用已经够用，并且你会在介绍期之后重新核对价格。注意：不要把促销价抄进合同而不看价格页（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **OpenRouter** — 适合：你想用一把密钥，同时测量哪个便宜模型真的能做完任务。注意：路由不会让失败的重试变成免费（[网站](https://openrouter.ai/)）。

**我需要中文 Agent**
→ 先把 **Qwen4-Max**、**Kimi K3.1 Pro**、**DeepSeek V4**、**GLM-5.3-Flash** 和 **ERNIE 5.1** 列入候选，再测试你的术语和工具模式（核对于 2026-12）。
- **Qwen4-Max** — 适合：你想要阿里巴巴当前性能最好的 Qwen 模型 `qwen4-max`。注意：Qwen3.8 权重仍可用，但不是这个旗舰。托管访问、可下载权重和许可是三件不同的事。要求是 Apache-2.0 权重时用 Qwen4-35B-A3B（[文档](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **Kimi K3.1 Pro** — 适合：你需要月之暗面当前的长上下文开放权重检查点。注意：Kimi K3 模型卡把 `new_version` 设为 `moonshotai/Kimi-K3.1-Pro`。K3 权重仍在 Hub 上。许可是自定义的（`kimi-k3` / other），不是 MIT 或 Apache-2.0（[K3 模型卡](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。
- **DeepSeek V4** — 适合：智能体应调用当前的 DeepSeek API，并且你会自己测试中文工具追踪。注意：Pro 和 Flash 检查点不同；在价格页上确认 id（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **GLM-5.3-Flash** — 适合：你想要 MIT 许可的多模态权重，而不是自定义许可的 GLM-5.3。注意：Flash 和非 Flash 检查点并不共享同一种许可（[权重](https://huggingface.co/zai-org/GLM-5.3-Flash)）。
- **ERNIE 5.1** — 适合：部署必须使用百度托管的 ERNIE 端点。注意：托管的 ERNIE 5.1 不是 Apache-2.0 的 ERNIE 5.5 Flash Preview 权重（[文章](https://ernie.baidu.com/blog/posts/ernie-5.1-0508-release/)）。

**我的 GPU 显存约为16 GB**
→ 从受支持的 **Phi-4** 或 **Gemma 4 12B** 量化版开始，然后实测。35B 的混合专家模型不会仅仅因为约 3B 参数处于激活状态就放得下（核对于 2026-12）。
- **Gemma 4 12B** — 适合：你想要面向约 16 GB 显卡的多模态 Gemma 尺寸。注意：按你的上下文长度测量 KV 缓存；这个家族还有更大的尺寸（[文章](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/)）。
- **Phi-4** — 适合：一个较小的 MIT 许可模型对这个任务已经够用。注意：14B 和更小的 Phi-4 变体不是同一个检查点（[产品](https://azure.microsoft.com/en-us/products/phi)）。
- **llama.cpp** — 适合：你会量化，并观察真实内存，而不是参数口号。注意：量化可以让它装进显存，但任务仍然可能失败（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Inkling 2 Mini** — 适合：你想试一个笔记本规模的 Apache-2.0 循环混合专家模型。注意：26.4B 的总权重仍必须存下；激活参数不是显存账单（[权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini)）。

**我有更大的本地工作站或 GPU 集群**
→ 量化并实测之后，**Qwen3.8-27B**、**Gemma 4 31B** 和 **Muse Glimmer 1.5 (30B)** 是工作站候选。**DeepSeek V4.1-Flash** 这类大混合模型需要多得多的总内存（核对于 2026-12）。
- **Qwen3.8-27B** — 适合：你的机器是一块约 24 GB 的工作站 GPU。注意：这个尺寸是目录里的量级标记，不是你的上下文长度的实测（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Gemma 4 31B** — 适合：你想要更大的 Apache-2.0 Gemma 指令模型。注意：31B 不是面向 16 GB 显卡的那个 12B（[权重](https://huggingface.co/google/gemma-4-31B-it)）。
- **Muse Glimmer 1.5 (30B)** — 适合：你想要 Meta 的 Apache-2.0 ~29.6B 本地智能体与编程模型，带 1M+ 上下文与 QAD INT4/NVFP4 量化。注意：单块消费级 GPU 是厂商的目标量级、不支持音频，且 `muse-inference` 仅为预发布（`v0.1.0rc8`，2026-12-30），仍无稳定 GA 标签；仍要测量你的机器（[权重](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)）。
- **DeepSeek V4.1-Flash** — 适合：集群能放下数千亿参数的骨干，而不是一台笔记本。注意：权重量级是数百 GB；激活参数不会把下载变小（[权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)）。

**我需要编程模型**
→ 以 **Claude Sonnet 5.6** 或 **GPT-6.2 Sol** 为基线，只把更难的任务交给 **GPT-6.3 Astra** 或 **Claude Fable 5.2**（核对于 2026-12）。
- **Claude Sonnet 5.6** — 适合：你想要当前的 Sonnet 级编程默认模型。注意：Sonnet 5.6 与 Sonnet 5.5 的每 token 价格相同（[模型](https://www.anthropic.com/claude/sonnet)）。
- **GPT-6.2 Sol** — 适合：编程走 OpenAI API 或付费计划上的 Codex，并且你要当前的均衡档。注意：GPT-6.1 Sol 仍在售；厂商的基准比较不是你的仓库的通过率（[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6.3 Astra** — 适合：难题值得使用当前旗舰 gpt-6.3-astra。注意：GPT-6.2 Astra 仍以相同的标准价 $8/$40 在售，输入只有文本和图像，并且没有 video_read 工具（[6.3 模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 模型](https://developers.openai.com/api/docs/models/gpt-6.2-astra)）。
- **Muse Spark 1.3** — 适合：你已经在用 Meta Model API 或 Muse Code。注意：Muse Spark Open 的权重已经发布（总参数 816B，激活 42B，上下文 1M）。Spark 1.3 仍是 API 模型。这次开放发布不是那个 API 检查点，9 月发布文里的路线图句子已经过时（[开放权重](https://research.meta.ai/blog/muse-spark-open)）。
- **Qwen3.8-27B** — 适合：编程模型必须在你控制的硬件上运行。注意：Apache-2.0 覆盖的是这些权重，不是每一个其他 Qwen 检查点（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。

**我需要多模态理解**
→ **Gemini 3.8 Flash** 接受文本、图像、音频、视频和 PDF，并返回文本。本地权重则在你的文件上测试 **Qwen3.8-27B** 或 **Gemma 4**（核对于 2026-12）。
- **Gemini 3.8 Flash** — 适合：一个托管模型必须阅读多种媒体并返回文本。注意：能接受输入不等于能生成图像或视频（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Qwen3.8-27B** — 适合：图像和视频理解应在你的 GPU 上运行。注意：音频输入不是这个 27B 模型卡的用途（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Gemma 4** — 适合：你想要 Apache-2.0 的 Gemma 权重。音频输入支持 E2B、E4B 和 12B。注意：所链接的 31B 卡片只有文本和图像，没有音频编码器，而且 12B 和 31B 不能互换（[权重](https://huggingface.co/google/gemma-4-31B-it)）。
- **Inkling** — 适合：你需要接受文本、图像和音频的大型 Apache-2.0 模型。注意：完整模型是数千亿参数，不是一个 16 GB 的下载（[模型](https://thinkingmachines.ai/inkling/)）。

**我需要至少500K token上下文**
→ 比较 **GPT-6.3 Astra**、**Claude Fable 5.2**、**Claude Sonnet 5.6**、**Gemini 3.8 Flash** 和 **Kimi K3.1 Pro**。**GPT-6 Astra** 仍是上下文 1.05M 的模型，标准价格更高。窗口不等于提示词还剩下的空间（核对于 2026-12）。
- **GPT-6.3 Astra** — 适合：你想要当前旗舰，上下文为 1,050,000 token。注意：标准价格是每百万 token 输入 $8、输出 $40；输入超过 272K 时标准费率为输入 $16、输出 $60；视频是 Responses 的 `video_read` 工具，不是原生输入；不支持 Pro 和 Ultrafast（[模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Gemini 3.8 Flash** — 适合：你需要大约一百万输入 token，以及多模态文件。注意：输出上限远低于输入窗口（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Claude Sonnet 5.5** — 适合：长任务是编程或文档，预算是 Sonnet 这一档的成本。注意：1M 窗口仍然包括工具、思考和输出（[模型](https://www.anthropic.com/claude-sonnet-5-5)）。
- **Claude Fable 5.2** — 适合：长文档同时也需要当前的 Fable 级模型 claude-fable-5-2。注意：Fable 5.1 仍在销售，上下文仍是 1M，它不是这个模型；在 Fable 5.2 页面上确认上下文，不要照抄 Sonnet 的数字（[模型](https://platform.claude.com/docs/en/models/fable-5-2/overview)）。
- **Kimi K3.1 Pro** — 适合：你需要月之暗面当前的长上下文开放权重检查点。注意：Kimi K3 模型卡把 `new_version` 设为 `moonshotai/Kimi-K3.1-Pro`。K3 权重仍在 Hub 上。许可是自定义的（`kimi-k3` / other），不是 MIT 或 Apache-2.0（[K3 模型卡](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。
- **GPT-6 Astra** — 适合：这个长任务是 Astra 被允许看到的那一类。注意：访问权限和长提示附加费在模型页上，不在口号里（[模型](https://developers.openai.com/api/docs/models/gpt-6-astra)）。

**我需要实时语音**
→ 语音到语音请评估 **GPT-Live-1.2**（`v1/live/sessions`）或 **GPT-Realtime-2.1**（Realtime API），或 **Gemini Live 1**。如果是流水线，把 **Qwen3-ASR** 与 **Qwen3-TTS** 或 **Kokoro-82M** 分开（核对于 2026-12）。
- **GPT-Live-1.2** — 适合：你想用 OpenAI 当前的全双工语音 API，包括实时视频，端点是 `v1/live/sessions`。注意：这不是 GPT-Realtime-2.1。活跃音频为每分钟 $0.05，活跃并带视频为每分钟 $0.07，待机为每分钟 $0.02（[模型](https://developers.openai.com/api/docs/models/gpt-live-1.2)）。
- **GPT-Realtime-2.1** — 适合：你想要 OpenAI 当前的 Realtime API 语音到语音模型。注意：API 上的全双工语音是 GPT-Live-1.2，不是这个 Realtime 模型。ChatGPT 的消费端语音产品与两者都不同（[模型](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。
- **Gemini Live 1** — 适合：你要新开一个 Gemini Live 会话。注意：`gemini-4-live` 仍可用，且没有公布关停日期。4 Live 卡片上的付费音频标价仍是输入每百万 token $3.00 或每分钟 $0.005，输出每百万 token $12.00 或每分钟 $0.018（[模型](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 4 Live** — 适合：已有的 `BidiGenerateContent` 集成已经在用 `gemini-4-live`。注意：Gemini Live 1（`gemini-live-1`）是推荐的生产 Live 模型，`gemini-4-live` 没有公布关停日期（[模型](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 3.1 Flash Live** — 适合：你需要更早的 Live API 预览，而不是 12 月 2 日的公告。注意：把它当作预览，并自己测试打断（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview)）。
- **Qwen3-ASR** — 适合：识别应是你运行的 Apache-2.0 权重，回复再用单独的声音。注意：这个检查点不会把话再说回来（[权重](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Kokoro-82M** — 适合：回复的声音必须小、在本地、并且是 Apache-2.0。注意：它不做语音识别（[权重](https://huggingface.co/hexgrad/Kokoro-82M)）。

**我需要图像生成或编辑**
→ 用你自己的参考图比较 **Nano Banana 3**、**GPT-Image-2.6**、**Seedream 5.5** 和 **FLUX 3.1**。不要把新工作放在 DALL·E 3 或 `gpt-image-2` 上（核对于 2026-12）。
- **Nano Banana 3** — 适合：生成和编辑应走当前的 Gemini 图像模型。注意：阅读你实际会请求的那个分辨率的价格（[价格](https://ai.google.dev/gemini-api/docs/pricing)）。
- **GPT-Image-2.6** — 适合：图像留在 OpenAI API 里，包括 SVG 或短 GIF。注意：`gpt-image-2` 与 `gpt-image-2-2026-04-21` 为 Deprecated，关停日期 February 10, 2027；推荐替换是 `gpt-image-2.6-sunburst` 或 `gpt-image-2.6-flare`（[弃用表](https://developers.openai.com/api/docs/deprecations)）。
- **Seedream 5.5** — 适合：这张图会跨很多轮来改。注意：它是图像家族，不是 Seedance 视频（[文章](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。
- **FLUX 3.1** — 适合：你想要 2026 年 12 月的 Black Forest Labs 静帧 API。注意：托管的 3.1 价格不是 FLUX.2 开放权重的条款（[文章](https://bfl.ai/blog/flux-3-1)）。
- **Midjourney V8.2 Edit** — 适合：工作是在 Midjourney 内按指令修改，并可提供最多四张参考图。注意：V9 自 2026 年 12 月 9 日起是默认生成器，对 V9 图像的编辑使用 V8.2 Edit Model。V8.1 不是当前默认（[版本](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)）。

**我需要视频生成或编辑**
→ 在 Gemini API 上做对话式修改用 **Gemini Omni 1.2 Flash**，必须自己跑权重时用 **LTX-2.5**。不要在 Veo 3.1 预览上新开一条 Gemini API 流水线，也不要把新流程建在已退役的 OpenAI Videos API 上（核对于 2026-12）。
- **Gemini Omni 1.2 Flash** — 适合：会有人用对话修改一条短的同步片段。注意：托管默认最长 15 秒（[文档](https://aistudio.google.com/docs/omni)）。
- **Veo 3.1** — 适合：你已经有 Gemini Enterprise Agent Platform 上的 Veo 3.1 GA 访问权限。注意：Gemini API 预览 ID veo-3.1-generate-preview、veo-3.1-fast-generate-preview 和 veo-3.1-lite-generate-preview 已于 2026-10-22 关闭。新的 Gemini API 视频工作应放在 Gemini Omni 1.2 Flash 上（[文档](https://aistudio.google.com/docs/veo)）。
- **HappyWan** — 适合：你想要更长单镜头的托管参考视频。注意：没有开放权重（[文档](https://docs.qwencloud.com/models/happywan)）。
- **Seedance 2.5** — 适合：简报是一条最长约 30 秒的托管镜头。注意：Seedance API 的官方定价页列出 Dreamina-Seedance-2.5：480p/720p 输入不含视频为每百万 token $12.84，含视频为 $7.68；1080p 不含视频为 $14.04，含视频为 $8.4。该页没有列出 Seedance 2.6 的价格（[定价](https://seed.bytedance.com/en/seedance-enterprise/api)）。
- **MiniMax H3** — 适合：你想要带原生音频的视频开放权重，而不是更早的 Hailuo 产品线。注意：社区许可不是 Apache-2.0，Hailuo 2.3 是已被取代的旗舰（[权重](https://huggingface.co/MiniMaxAI/MiniMax-H3)）。
- **LTX-2.5** — 适合：多镜头视频和音频必须在你运营的硬件上运行。注意：许可是针对该模型的商业条款（[权重](https://huggingface.co/Lightricks/LTX-2.5)）。

**我需要MIT或Apache-2.0模型权重**
→ 只有在该检查点自己的许可如此写明时，才选择 **Qwen3.8-27B**、**Qwen4-35B-A3B**、**Gemma 4**、**Mistral Small 4**、**DeepSeek V4.1-Flash**、**GLM-5.3-Flash** 和 **Inkling**（核对于 2026-12）。
- **Qwen3.8-27B** — 适合：你需要一个 27B 的 Apache-2.0 多模态检查点。注意：不要把这个许可抄到其他 Qwen 名称上（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Qwen4-35B-A3B** — 适合：你想要 2026 年 12 月的 Apache-2.0 Qwen 混合专家权重。注意：约 3B 激活并不是内存账单。模型卡还要存储 35B 之上的 20B n-gram 嵌入和 2B MTP（[权重](https://huggingface.co/Qwen/Qwen4-35B-A3B)）。
- **Gemma 4** — 适合：权重应是 Google 的 Apache-2.0 Gemma 家族。注意：这是 Gemma，不是开放的 Gemini 4（[权重](https://huggingface.co/google/gemma-4-31B-it)）。
- **Mistral Small 4** — 适合：一个 Apache-2.0 的 119B 稀疏模型适合这个集群。注意：确认你下载的文件就是模型卡上那个 Apache-2.0 检查点（[权重](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)）。
- **DeepSeek V4.1-Flash** — 适合：你想要以 DeepSeek-V4.1-Flash 发布的 MIT 文本和图像检查点。注意：已退役的 V4-Flash API 名称是一条路由，不是第二份许可（[权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)）。
- **GLM-5.3-Flash** — 适合：你明确要的是 MIT 的 Flash 检查点。注意：不带 Flash 的 GLM-5.3 使用自定义许可（[权重](https://huggingface.co/zai-org/GLM-5.3-Flash)）。
- **Inkling** — 适合：要求就是 Thinking Machines 模型卡上的 Apache-2.0 授权。注意：Kimi K3、MiniMax M3 和 Llama 是不同的条款；不要把这个标签借给它们（[模型](https://thinkingmachines.ai/inkling/)）。

**我需要向量嵌入与重排**
→ 在你的 GPU 上用 **Qwen3-Embedding** 做嵌入，或使用 **Cohere Embed 5**、**Gemini Embedding 2**、**Voyage 4** 这类托管模型，然后再重排候选（核对于 2026-12-25）。
- **Qwen3-Embedding** — 适合：向量必须是你运行的 Apache-2.0 权重。注意：0.6B、4B 和 8B 的维度和质量都不同（[权重](https://huggingface.co/Qwen/Qwen3-Embedding-8B)）。
- **Cohere Embed 5** — 适合：你想要当前的托管多模态系列（`embed-v5.0-pro` 或 `embed-v5.0-fast`），并且会在自己的语料上打分。注意：提供商条款和你请求的向量尺寸都是账单的一部分。`embed-v4.0` 仍在列表中，但不是最新系列（[文档](https://docs.cohere.com/docs/cohere-embed)）。
- **Gemini Embedding 2** — 适合：栈的其余部分已经在 Gemini 上。注意：不要把它的向量和其他家族的索引混用而不重建索引（[文档](https://ai.google.dev/gemini-api/docs/embeddings)）。
- **Voyage 4** — 适合：你想要托管的文本或代码嵌入，并且会单独重排。注意：Voyage 4 Nano 是开放权重的那一个；托管名称不是那个文件（[文档](https://docs.voyageai.com/docs/embeddings)）。

**我需要文档解析或内容审核**
→ 用 **Docling** 或 **Mistral OCR 4.1** 解析。**Shieldstral 1.0** 只作为人或规则可以推翻的策略标签（核对于 2026-12）。
- **Docling** — 适合：文档结构必须保留到下一个系统。注意：转换器不是审核器（[仓库](https://github.com/docling-project/docling)）。
- **Mistral OCR 4.1** — 适合：你想要托管的块、框和置信度。注意：低分应转给一个人（[模型](https://docs.mistral.ai/models/ocr-4-1)）。
- **Shieldstral 1.0** — 适合：你需要一个 Apache-2.0 分类器，给文本或图像打策略标签。注意：公开预览的标签是输入，不是最终封禁（[模型](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Unstructured** — 适合：你想在自己的规则之前使用开源切分器。注意：切分后的文本仍可能含有你本来想抓住的内容（[仓库](https://github.com/Unstructured-IO/unstructured)）。

**我需要最便宜且能调用工具的 API**
→ 按成功的任务计价，而不是按输入 token。用你真实的工具追踪测量 **GPT-6 Luna**、**Gemini 3.8 Flash** 和 **DeepSeek V4.1-Flash**（核对于 2026-12）。
- **GPT-6 Luna** — 适合：工具循环很简单，预算就是公布的 Luna 价格。注意：重试和工具输出的花费可能高于输入价格所暗示的（[模型](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **Gemini 3.8 Flash** — 适合：你需要有文档的函数调用，以及 Flash 的延迟。注意：在你称它最便宜之前，重新看价格表（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **DeepSeek V4.1-Flash** — 适合：你可以在公布的高峰和低谷价目内运行。注意：高峰是 UTC 01:00–04:00 和 06:00–10:00，限于周一至周五，不含中国法定节假日。周末和这些节假日全天为低谷，缓存未命中是另一个价格（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Bifrost** — 适合：最便宜的模型会随任务变化，你希望切换发生在提示之外。注意：路由到一个更便宜但通不过工具模式的模型，并不是节省（[仓库](https://github.com/maximhq/bifrost)）。

**我需要一个强的日语模型**
→ 用你自己的敬语、人名和日期测试 **Sarashina3.2 mini thinking**、**ELYZA-Thinking-1.0** 和 **PLaMo 3.0 Fin**（核对于 2026-12）。
- **Sarashina3.2 mini thinking** — 适合：你想要 sarashina.ai API 上带函数调用的日语思考模型。注意：它是专有的免费测试版，不是开放权重（[文档](https://docs.sarashina.ai/models)）。
- **ELYZA-Thinking-1.0** — 适合：你想要可以自己运行的 Apache-2.0 日语和英语权重。注意：33B 和 32B-A3B 是不同的文件（[权重](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-33b)）。
- **PLaMo 3.0 Fin** — 适合：领域是日语金融，并且 8B 应在本地运行。注意：社区许可不是 OSI 批准的（[权重](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)）。
- **Rakuten AI 3.0.1** — 适合：你能托管一个非常大的 Apache-2.0 日语混合专家模型。注意：Hugging Face 的门禁不允许欧盟地区下载（[权重](https://huggingface.co/Rakuten/RakutenAI-3.0.1)）。
- **NTT tsuzumi 2** — 适合：采购方想要 NTT 的专有本地日语企业模型。注意：2026-05-19 的更新是本地和私有云服务，不是公开的权重文件（[发布](https://group.ntt/jp/newsrelease/2026/05/19/260519a.html)）。

**我需要可靠的结构化工具调用**
→ 在 **Pydantic AI** 里校验对象。在 **Claude Sonnet 5.5** 上不要依赖强制工具选择（核对于 2026-12）。
- **Pydantic AI** — 适合：调用方是 Python，形状错误必须在代码里失败。注意：至少使用 v2.80.0（[发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **Gemini 3.8 Flash** — 适合：函数调用是你可以在每个工具上测试的文档化功能。注意：一次函数调用不是一次数据库提交（[模型](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Claude Sonnet 5.5** — 适合：智能体可以请求工具，而不强制 `tool_choice`。注意：`any` 和 `tool` 会返回 HTTP 400（[模型](https://www.anthropic.com/claude-sonnet-5-5)）。
- **SGLang** — 适合：结构化调用由本地服务栈来约束。注意：钉住一个确实包含你的模型的发布版本（[仓库](https://github.com/sgl-project/sglang)）。

---

### 🏗️ 基础设施类

应结合选定组件与实际工作负载验证部署假设。

**我想全部在本地运行**
→ 用 **Ollama** 或 **llama.cpp** 提供模型，用 **Qdrant** 或 **pgvector** 存向量，并在你称它为本地之前关掉每一个远程连接器（核对于 2026-12）。
- **Ollama** — 适合：应用需要一个简单的本地 API。注意：模型下载和遥测可能离开这台机器（[仓库](https://github.com/ollama/ollama)）。
- **llama.cpp** — 适合：机器是 CPU 或一块较小的 GPU。注意：量化会改变答案（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Qdrant** — 适合：向量应放在你运行的引擎里。注意：Qdrant Cloud 是另一种选择（[仓库](https://github.com/qdrant/qdrant)）。
- **pgvector** — 适合：Postgres 已经是数据库。注意：这个扩展不会阻止客户端去调用托管模型（[仓库](https://github.com/pgvector/pgvector)）。
- **Open WebUI** — 适合：人们需要一个放在本地服务器前面的浏览器。注意：远程模型开关会推翻本地这一说法（[许可](https://docs.openwebui.com/license)）。

**我想降低 API 成本**
→ 测量 token、工具和重试，缓存稳定的前缀，并在预算用完时用 **Bifrost** 或 **Amazon Bedrock Gateway** 停掉调用（核对于 2026-12）。
- **Bifrost** — 适合：上限应放在你运行的网关里。注意：一把直连的密钥会绕过上限（[仓库](https://github.com/maximhq/bifrost)）。
- **Amazon Bedrock Gateway** — 适合：账户在 AWS，停止必须发生在模型之前。注意：这是 2026 年 12 月 1 日的 AWS 功能，不是一个库（[新闻](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **Helicone** — 适合：你需要看见到底是哪一次调用花了钱。注意：日志不会拒绝下一次调用（[仓库](https://github.com/Helicone/helicone)）。
- **DeepSeek V4.1-Flash** — 适合：你可以接受公布的高峰和低谷价目。注意：高峰是 UTC 01:00–04:00 和 06:00–10:00，限于周一至周五，不含中国法定节假日。周末和这些节假日全天为低谷（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。

**我想扩展到企业级工作负载**
→ 选择带配额和持久日志的运行时：AWS 上用 **Amazon Bedrock AgentCore**，或把 **LangGraph** 放在你自己的队列旁边（核对于 2026-12）。
- **Amazon Bedrock AgentCore** — 适合：会话可能在 AWS 上跑很多天。注意：2026-08-06 描述的正式版实例上限是 14 天（[公告](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/)）。
- **LangGraph** — 适合：你会在已有的基础设施上扩展这个图。注意：1.3.0 需要 Python 3.11 或更新版本（[发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **vLLM** — 适合：瓶颈是一个模型的 GPU 吞吐。注意：一个开放端口不是租户隔离（[仓库](https://github.com/vllm-project/vllm)）。
- **Langfuse** — 适合：每个租户的追踪必须能分开。注意：你仍须涂掉不允许存储的内容（[仓库](https://github.com/langfuse/langfuse)）。

**我想部署到隔离网络或受监管环境**
→ 清点权重、许可、镜像和遥测。一个自托管库本身不会变成隔离网络（核对于 2026-12）。
- **llama.cpp** — 适合：二进制文件和 GGUF 可以用你控制的介质带进去。注意：在网络切断之前，仍得有人先把它们取下来（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Ollama** — 适合：权重已经在内部之后，操作人员想要一个本地 API。注意：不要让它在受监管的网络上拉取模型（[仓库](https://github.com/ollama/ollama)）。
- **vLLM** — 适合：GPU 服务器在边界里面。注意：默认的镜像拉取是一次出站调用（[仓库](https://github.com/vllm-project/vllm)）。
- **Langfuse** — 适合：追踪必须留在同一边界内的磁盘上。注意：一个云项目不是那种部署（[仓库](https://github.com/langfuse/langfuse)）。

**我想部署到边缘或移动设备**
→ 在你真正会交付的设备上使用 **Core ML**、**Google AI Edge** 或 **llama.cpp**，并把电池和准确率一起测（核对于 2026-12）。
- **Core ML** — 适合：设备是 Apple 硬件。注意：Mac 上的基准不是 iPhone 上的基准（[文档](https://developer.apple.com/documentation/coreml)）。
- **Google AI Edge** — 适合：目标是受支持的 Android 或边缘运行时。注意：选择那台设备支持的运行时（[文档](https://developers.google.com/edge)）。
- **llama.cpp** — 适合：你会自己带上量化运行时。注意：发热和电池是结果的一部分（[仓库](https://github.com/ggml-org/llama.cpp)）。
- **Nova Personal Agent** — 适合：手机客户端应在设备上运行工具。注意：可选的云功能是第二条路径（[仓库](https://github.com/deepnovacore/NovaPersonalAgent)）。

**我想同时使用多个模型提供商**
→ 在提供商前面放 **Bifrost** 或 **OpenRouter**，并把工作流状态留在你的数据库里（核对于 2026-12）。
- **Bifrost** — 适合：你会自托管路由器和日志。注意：故障转移可能悄悄换成一个没通过你评测的模型（[仓库](https://github.com/maximhq/bifrost)）。
- **OpenRouter** — 适合：一把密钥应能访问多个托管模型以便比较。注意：一张统一账单不是与每个提供商的合同（[网站](https://openrouter.ai/)）。
- **LibreChat** — 适合：人们从一个自托管界面切换提供商。注意：每一把密钥仍由你运营（[仓库](https://github.com/LibreChat-AI/LibreChat)）。
- **LangGraph** — 适合：提供商是一个节点，状态是你的。注意：托管服务里的检查点存储器是另一个提供商（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想自行托管整套系统**
→ 把 **vLLM** 或 **Ollama**、**Qdrant**、**LangGraph** 和 **Langfuse** 组合起来，并为权重、缓存和并发一起估算内存（核对于 2026-12）。
- **vLLM** — 适合：不止一个应用会调用这个模型。注意：GPU 主机由你运营（[仓库](https://github.com/vllm-project/vllm)）。
- **Qdrant** — 适合：索引是你要打补丁的栈的一部分。注意：托管集群是另一个运营者（[仓库](https://github.com/qdrant/qdrant)）。
- **LangGraph** — 适合：智能体状态应放在你的数据库旁边。注意：这个库不是托管控制面（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Langfuse** — 适合：追踪留在你升级的那台服务器上。注意：自托管仍然需要一个保留期限的决定（[仓库](https://github.com/langfuse/langfuse)）。

**我想复用缓存的提示前缀**
→ 让稳定前缀逐字节相同，并阅读提供商的缓存规则。**DeepSeek V4.1-Flash** 公布的缓存未命中价格不是缓存命中价格（核对于 2026-12）。
- **DeepSeek V4.1-Flash** — 适合：你可以设计提示，使缓存前缀在多次调用之间保持稳定。注意：在测到命中率之前，按缓存未命中那一栏做预算（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **GPT-6 Luna** — 适合：高流量的前缀是相同的，并且提供商文档里写了缓存。注意：不要编造模型页上没有列出的折扣（[模型](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **Helicone** — 适合：在你相信缓存省了钱之前，你需要命中率。注意：仪表板不是提供商的缓存（[仓库](https://github.com/Helicone/helicone)）。
- **LangGraph** — 适合：前缀是你控制的状态，不是模型改写的字符串。注意：在前缀里放时间戳会让缓存失效（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想把提示和追踪存在我选择的区域**
→ 在那个区域自托管 **Langfuse** 或 **Arize Phoenix**。厂商的默认区域不是数据驻留保证（核对于 2026-12）。
- **Langfuse** — 适合：你可以自己运行追踪存储。注意：云注册在你迁走之前使用厂商的区域（[仓库](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 适合：OpenTelemetry 跨度应落在你放置的磁盘上。注意：Elastic-2.0 不是 Apache-2.0（[仓库](https://github.com/Arize-ai/phoenix)）。
- **OpenTelemetry** — 适合：不止一个后端必须能读取同一批跨度。注意：这个模式不会替你选择区域（[仓库](https://github.com/open-telemetry/semantic-conventions-genai)）。
- **LangSmith** — 适合：你已经在为 LangSmith 付费，并且企业自托管附加组件可用。注意：云追踪不是自托管的数据面（[文档](https://docs.langchain.com/langsmith/self-hosted)）。

---

### 📊 评估与监控类

测量完整智能体工作流，并记录评估器的限制。

**我想评估智能体输出质量**
→ 用 **DeepEval** 或 **Agenta** 加一套评分标准，并把评判模型和确定性检查配在一起（核对于 2026-12）。
- **DeepEval** — 适合：你想在仓库里做 pytest 风格的检查。注意：评判分数本身不是一次通过的测试（[仓库](https://github.com/confident-ai/deepeval)）。
- **Agenta** — 适合：要一个开源工作区，让团队构建 Agent、共享它们，并保留每次运行的追踪与成本记录。注意：托管按钮和你运行的仓库是不同的部署（[仓库](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 适合：团队已经在那里调试 LangGraph。注意：实验是否公平只取决于你冻结的数据集（[产品](https://www.langchain.com/langsmith)）。
- **Braintrust** — 适合：你想把实验和提示演练场当作记录系统。注意：控制面是商业服务（[网站](https://www.braintrust.dev/)）。

**我想定位智能体失败原因**
→ 用 **Langfuse** 或 **Arize Phoenix** 记下轨迹，并在修改提示之前先复现（核对于 2026-12）。
- **Langfuse** — 适合：你可以自托管工具、错误和 token 的追踪。注意：缺了一段跨度就缺了一件事实（[仓库](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 适合：你想把 OpenTelemetry 追踪放在你运行的存储里。注意：许可是 Elastic-2.0（[仓库](https://github.com/Arize-ai/phoenix)）。
- **LangSmith** — 适合：失败的是一次 LangGraph 运行，而且团队已经有席位。注意：重放不是修复（[产品](https://www.langchain.com/langsmith)）。
- **LangGraph** — 适合：你需要出错那一步当时的状态。注意：如果当时没有做检查点，它就已经没了（[仓库](https://github.com/langchain-ai/langgraph)）。

**我想监控生产智能体**
→ 把 **OpenTelemetry** 跨度导出到 **Langfuse**、**Arize Phoenix** 或 **Helicone**，并对结果告警，而不只是对延迟告警（核对于 2026-12）。
- **OpenTelemetry** — 适合：监控必须在更换厂商之后仍然可用。注意：约定不会去呼叫一个人（[仓库](https://github.com/open-telemetry/semantic-conventions-genai)）。
- **Langfuse** — 适合：生产追踪和评分应可自托管。注意：保留之前先涂改（[仓库](https://github.com/langfuse/langfuse)）。
- **Helicone** — 适合：第一个问题是按路由看成本和延迟。注意：代理日志会漏掉绕过它的调用（[仓库](https://github.com/Helicone/helicone)）。
- **Arize Phoenix** — 适合：值班视图是你存储的追踪。注意：token 图表不是任务成功的图表（[仓库](https://github.com/Arize-ai/phoenix)）。

**我想比较模型或提示词**
→ 冻结数据集、工具和预算。使用 **Braintrust**、**Agenta** 或 **LangSmith**，并记下确切的模型快照（核对于 2026-12）。
- **Braintrust** — 适合：比较应是一次带已保存数据集的实验。注意：中途更换评分器会让这张表失效（[网站](https://www.braintrust.dev/)）。
- **Agenta** — 适合：团队应在同一个开源工作区里构建并共享 Agent，并保留运行追踪。注意：工作区演示并不是一份冻结的对比数据集（[仓库](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 适合：提示已经和 LangGraph 追踪放在一起。注意：保持工具不变，否则你是在比较整套栈（[产品](https://www.langchain.com/langsmith)）。
- **DeepEval** — 适合：比较发生在拉取请求里，而不是幻灯片上。注意：重复随机运行；一个随机种子只是一个故事（[仓库](https://github.com/confident-ai/deepeval)）。

**我想在自己的任务上测试模型**
→ 建立一套留出的真实案例。公开排行榜的名次不是你的通过率（核对于 2026-12）。
- **DeepEval** — 适合：基准应和单元测试一起跑。注意：不要在留出集上调提示（[仓库](https://github.com/confident-ai/deepeval)）。
- **Agenta** — 适合：非作者也需要看到这个 Agent 和带追踪的运行记录。注意：一小份工作区演示不能代替留出集（[仓库](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 适合：案例是你有权复用的生产追踪。注意：在人加上期望结果之前，一条追踪不是标签（[产品](https://www.langchain.com/langsmith)）。
- **Braintrust** — 适合：数据集和分数应是你保存的记录。注意：厂商排行榜是另一个数据集（[网站](https://www.braintrust.dev/)）。

**我想评估 MCP 服务安全性**
→ 用 **Snyk Agent Scan** 扫描，然后自己审查权限、凭证和网络范围。扫描干净不是保证（核对于 2026-12）。
- **Snyk Agent Scan** — 适合：目标是你有权扫描的智能体、MCP 服务或技能。注意：输出模式是实验性的（[仓库](https://github.com/snyk/agent-scan)）。
- **Garak** — 适合：你想探测一个你拥有的模型端点。注意：探测不是生产监控（[仓库](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 适合：审查是可重复的 Python 风险测试。注意：使用 microsoft/PyRIT 仓库（[仓库](https://github.com/microsoft/PyRIT)）。
- **OpenTelemetry** — 适合：你还需要一条追踪，说明 MCP 服务调用了哪个工具。注意：一段跨度不能证明工具是安全的（[仓库](https://github.com/open-telemetry/semantic-conventions-genai)）。

**我想在发布前做提示注入测试**
→ 对预发智能体运行 **Garak** 或 **PyRIT**，并把 **Shieldstral 1.0** 当作一个标签，而不是整套测试（核对于 2026-12）。
- **Garak** — 适合：你可以把探测指向一个你有权测试的模型。注意：探测套件不能修复一个权限过大的工具（[仓库](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 适合：安全工程师会把案例写成脚本。注意：不要对你无权测试的系统运行这些案例（[仓库](https://github.com/microsoft/PyRIT)）。
- **Shieldstral 1.0** — 适合：你想给输入和输出一个初步的策略标签。注意：公开预览中的分类器不是渗透测试（[模型](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Snyk Agent Scan** — 适合：发布物是一个技能或一个 MCP 服务。注意：实验性输出仍需要人来看（[仓库](https://github.com/snyk/agent-scan)）。

**我想在智能体花费突增时收到告警**
→ 从能看见每一次调用的网关或日志告警：**Bifrost**、**Helicone** 或 **Amazon Bedrock Gateway**（核对于 2026-12）。
- **Bifrost** — 适合：突增应在你运行的网关处被停住。注意：绕过网关的调用永远不会告警（[仓库](https://github.com/maximhq/bifrost)）。
- **Helicone** — 适合：你想要一个成本仪表板，以及对它看见的流量设阈值。注意：它看不见一把从未把请求发给它的密钥（[仓库](https://github.com/Helicone/helicone)）。
- **Amazon Bedrock Gateway** — 适合：预算是 AWS 里按用户或按组的，并且账户处于 2026 年 12 月 1 日公告所述的门控预览中。注意：该公告把这项控制置于门控预览，因此一个公开的 Bedrock 账户并不会自动拥有它（[新闻](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **Langfuse** — 适合：告警应基于你已经在追踪的分数或 token 总量。注意：阈值要你来定；追踪存储不会猜（[仓库](https://github.com/langfuse/langfuse)）。

---

### 🌍 生态选择类

只有当你真的会运营那一家的管理、区域和评测工具时，才留在单一提供商里。

**我想在OpenAI生态构建**
→ 均衡工作用 **OpenAI Agents SDK** 加 **GPT-6.2 Sol**，大量任务用 **GPT-6 Luna**，最难的任务用 **GPT-6.3 Astra**（核对于 2026-12）。
- **OpenAI Agents SDK** — 适合：交接和防护栏应使用 OpenAI 的 Python 或 TypeScript SDK。注意：稳定版和 v1 alpha 的默认值并不相同（[仓库](https://github.com/openai/openai-agents-python)）。
- **GPT-6.2 Sol** — 适合：默认模型应是 OpenAI 当前的均衡档。注意：2026 年 9 月 29 日那一档 GPT-6.1 Sol 仍在售，并不是这个默认。按当前价目计价，而不是按比较口号（[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6.3 Astra** — 适合：最难的任务应使用 OpenAI 当前旗舰 gpt-6.3-astra。注意：GPT-6.2 Astra 仍以相同的标准价 $8/$40 在售，且只接受文本和图像。在 GPT-6.3 Astra 上，视频是 video_read 工具，不是原生输入，并且不支持 Pro 与 Ultrafast（[6.3 模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[指南](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6 Luna** — 适合：大量回合可以用更便宜的一档。注意：失败后又重试的便宜回合并不便宜（[模型](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **E2B** — 适合：工具代码应在沙箱里跑，而不是在 API 主机上。注意：时长和出站流量是另一张账单（[仓库](https://github.com/e2b-dev/E2B)）。

**我想在Anthropic Claude生态构建**
→ 使用 **Claude Code** 或 Claude API，模型选 **Claude Sonnet 5.6**、**Claude Opus 5.6** 或 **Claude Fable 5.2**，并用 **Langfuse** 追踪（核对于 2026-12）。
- **Claude Code** — 适合：工作是一个仓库，开发者在终端或 IDE 里。注意：它本身不是权限边界（[文档](https://code.claude.com/docs/en/overview)）。
- **Claude Sonnet 5.6** — 适合：大多数回合应使用当前的 Sonnet 级模型。注意：Sonnet 5.6 与 Sonnet 5.5 的每 token 价格相同（[模型](https://www.anthropic.com/claude/sonnet)）。
- **Claude Opus 5.6** — 适合：更难的回合需要当前的 Opus 级模型。注意：Opus 5.6 与 Opus 5.5 同价（[模型](https://www.anthropic.com/claude/opus)）。
- **Claude Fable 5.2** — 适合：阶梯的顶端应是普遍可用的 Fable 模型 `claude-fable-5-2`。注意：Mythos 5.2 是同一能力，但需要核验计划的访问；思考保持开启，强制工具选择会返回 HTTP 400（[模型](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)）。
- **Langfuse** — 适合：Claude 的追踪应能导出到你运行的存储。注意：Anthropic 自己的控制台不是这个数据库（[仓库](https://github.com/langfuse/langfuse)）。

**我想在Google Gemini生态构建**
→ 使用 **Google Agent Development Kit**，日常智能体工作用 **Gemini Helium**（`gemini-helium`），更难的推理用 **Gemini 4 Neon** 或 **Gemini 4 Carbon**，并核对 Neon 和 Carbon 的付费档。Hydrogen 仍然可用。Antigravity 托管智能体默认使用 gemini-helium（核对于 2026-12）。
- **Google Agent Development Kit** — 适合：智能体代码应使用 Python 版 ADK。注意：2.x 和 1.x 维护线不同（[仓库](https://github.com/google/adk-python)）。
- **Gemini Helium** — 适合：默认应是快速的日常编程和智能体模型 `gemini-helium`，输入每百万 token $1.50、输出 $7.50。注意：Gemini 4 Hydrogen 仍以相同价格可用。省略 agent_config 时，Antigravity 托管智能体默认使用 gemini-helium；Hydrogen 是可覆盖项，不是默认。选型指南的升级路径是从 Hydrogen 到 Helium。Gemini 3.8 Flash 仍是稳定端点，介绍价持续到 2026-12-31（[指南](https://aistudio.google.com/docs/choosing-a-model)）。
- **Gemini 4 Neon** — 适合：更难的调用需要从 Gemini 3.1 Pro Preview 升级后的当前模型。注意：Carbon 是最难问题的替代，两者都是付费档（[指南](https://aistudio.google.com/docs/choosing-a-model)）。
- **Gemini Notebook** — 适合：针对固定文件集的研究笔记应放在笔记本里。注意：笔记本不是生产智能体运行时（[产品](https://notebooklm.google.com/)）。

**我想面向中国市场构建**
→ 在你的用户真正能访问的端点上比较 **Qwen4-Max**、**DeepSeek V4**、**ERNIE 5.1**、**Kimi K3.1 Pro** 和 **Coze Studio**（核对于 2026-12）。
- **Qwen4-Max** — 适合：产品应基于阿里巴巴当前性能最好的 Qwen 模型 `qwen4-max`。注意：模型名称不会替你选择数据区域，而且 Qwen3.8 权重仍可用（[文档](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **DeepSeek V4** — 适合：你会调用当前的 DeepSeek API，并测试中文工具使用。注意：确认检查点 id（[价格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Coze Studio** — 适合：构建器应是团队可以自己运行的 Apache-2.0 仓库。注意：Coze.cn（已于 2026-12-11 更名为 TRAE 轻量版 / `lite.trae.cn`）是另一个中国大陆产品（[仓库](https://github.com/coze-dev/coze-studio)）。
- **Dify** — 适合：这个市场里的操作人员已经熟悉这个可视化构建器。注意：不要把许可当成纯粹的 MIT（[仓库](https://github.com/langgenius/dify)）。
- **QwenPaw** — 适合：你想要 Qwen 家族里可自托管的个人助手，包括中国的消息渠道。注意：Apache-2.0 覆盖的是这个仓库；你接上的模型有自己的许可（[仓库](https://github.com/agentscope-ai/QwenPaw)）。

**我想要TypeScript优先的技术栈**
→ 基于 **Mastra** 或 **Vercel AI SDK** 构建，向量放在有 JavaScript 客户端的存储里，并用 JavaScript SDK 追踪（核对于 2026-12）。
- **Mastra** — 适合：智能体、工作流和记忆都应是 TypeScript。注意：核心是 Apache-2.0；企业目录不同（[仓库](https://github.com/mastra-ai/mastra)）。
- **Vercel AI SDK** — 适合：应用需要模型调用、工具循环和 UI 流式输出。注意：这个 SDK 不会替你选择私有区域（[仓库](https://github.com/vercel/ai)）。
- **LangGraph** — 适合：你想从 JavaScript 使用 Python 栈所用的同一种图模型。注意：核对 JS 发布里是否有你在 Python 里看到的功能（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Qdrant** — 适合：向量库必须有你的 Node 服务能调用的客户端。注意：客户端不会钉住服务器的许可（[仓库](https://github.com/qdrant/qdrant)）。

**我想要采用宽松许可模型权重的自托管栈**
→ 用 **Ollama** 或 **llama.cpp** 提供 **Qwen3.8-27B**、**Qwen4-35B-A3B** 或 **Gemma 4**，读完各自的许可之后再加 **LangGraph** 和 **Qdrant**（核对于 2026-12）。
- **Qwen3.8-27B** — 适合：权重应是 Apache-2.0 的 27B。注意：其他 Qwen 名称不是这个许可（[权重](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Qwen4-35B-A3B** — 适合：你想在自己控制的硬件上运行 2026 年 12 月的 Apache-2.0 Qwen 混合专家权重。注意：约 3B 激活并不是内存账单。模型卡还要存储 35B 之上的 20B n-gram 嵌入和 2B MTP（[权重](https://huggingface.co/Qwen/Qwen4-35B-A3B)）。
- **Gemma 4** — 适合：你想要 Google 的 Apache-2.0 多模态家族。注意：按 GPU 来选尺寸（[权重](https://huggingface.co/google/gemma-4-31B-it)）。
- **LangGraph** — 适合：编排应是你运行的 MIT 库。注意：托管的检查点存储器是可选的，并且不是本地的（[仓库](https://github.com/langchain-ai/langgraph)）。
- **Qdrant** — 适合：索引的二进制文件由你运营。注意：云服务是另一项提供（[仓库](https://github.com/qdrant/qdrant)）。

**我想要 Python 优先的技术栈**
→ 智能体用 **Pydantic AI** 或 **LangGraph**，想要 MIT 框架时用 **Deep Agents**，测试用 **DeepEval**（核对于 2026-12）。
- **Pydantic AI** — 适合：工具和最终对象必须是类型化的 Python。注意：至少升级到 v2.80.0（[发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **LangGraph** — 适合：控制流是带检查点的图。注意：1.3.0 不再支持 Python 3.10（[发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **Deep Agents** — 适合：你想在 LangGraph 之上有子智能体、文件和技能。注意：模型和沙箱仍由你选择（[仓库](https://github.com/langchain-ai/deepagents)）。
- **DeepEval** — 适合：同一个仓库应放着 pytest 评测。注意：一个指标不能代替留出集（[仓库](https://github.com/confident-ai/deepeval)）。
- **Google Agent Development Kit** — 适合：这个 Python 栈应面向 Gemini 的工具。注意：不要把 2.x 的代码和 1.x 的假设混在一起（[仓库](https://github.com/google/adk-python)）。

---

## 📋 技术栈食谱 — 精选工具组合

*以下二十三种配置是实施起点；实际集成、许可证、数据流与运行质量需按部署方式验证。*

| # | 配方名 | 技术栈 | 适合对象 |
|---|------------|-------|----------|
| 1 | **轻量编程 Agent** | Claude Code + E2B + Langfuse | 带隔离沙箱与追踪复核的专注编程循环 |
| 2 | **本地模型 SWE Agent** | OpenHands + Ollama + Qwen4-35B-A3B + Qdrant | 代码与提示词必须留在本地硬件时的仓库任务 |
| 3 | **企业级 RAG** | LlamaIndex + Qdrant + Qwen3-Embedding-8B + Langfuse + Claude Sonnet 5.5 | 内部文档检索，并分别评估检索与回答 |
| 4 | **语音助手流水线** | LiveKit Agents + Deepgram Flux + Claude Sonnet 5.5 + ElevenLabs Eleven v4 | 自定义 STT → LLM → TTS 助手，每一跳都可控 |
| 5 | **浏览器自动化** | Browser Use + Stagehand + Claude Sonnet 5.5 + Langfuse | 带显式重试、校验与追踪的浏览器任务 |
| 6 | **本地隐私栈** | Ollama + Qwen4-35B-A3B + Open WebUI + Qdrant + n8n | 关闭远程连接器与遥测后的离线可用助手 |
| 7 | **TypeScript Agent** | Mastra + Vercel AI SDK + Gemini Helium + Qdrant + Langfuse | 采用 Gemini Helium 的 TypeScript 优先 Agent，当前日常档，价格与 Hydrogen 同为 $1.50/$7.50 |
| 8 | **国内市场栈** | Qwen4-Max API + RAGFlow + Milvus 3.0 + Langfuse | 中国区端点上的国产模型与检索栈 |
| 9 | **自托管个人助手** | Hermes Agent + vLLM + Qwen4-35B-A3B + Mem0 | 具备持久记忆与本地推理的私有常驻助手 |
| 10 | **文档密集型 RAG** | Docling + MinerU + LlamaIndex + Qdrant + Claude Haiku 5.5 | 扫描 PDF、表格与复杂版面等朴素切分易失效的场景 |
| 11 | **Text-to-SQL 分析** | Wren AI + PostgreSQL + Claude Sonnet 5.5 + Langfuse | 在关系型数仓上进行受治理的自然语言分析 |
| 12 | **客服 Agent** | Chatwoot + Dify + Qdrant + Claude Haiku 5.5 | 带人工转接路径的客服分流与回复 |
| 13 | **SRE / 事故 Agent** | HolmesGPT + Prometheus + Kubernetes + Claude Sonnet 5.5 | 读取生产遥测并给出处置建议的事故分流 |
| 14 | **联网研究 Agent** | Exa + Tavily + Firecrawl + LangGraph + Claude Sonnet 5.5 | 结合搜索、抓取与引用链的多源研究 |
| 15 | **微调 / RL 流水线** | Unsloth + TRL + verl + Weights & Biases | 带实验追踪的领域适配与偏好/RL 训练 |
| 16 | **带成本控制的 LLM 网关** | LiteLLM + Langfuse + PostgreSQL | 多供应商路由，按密钥预算并归集支出 |
| 17 | **工作流自动化** | n8n + Dify + Qdrant + Claude Haiku 5.5 | 确定性步骤与小模型调用混合的业务流程 |
| 18 | **日本市场栈** | PLaMo 3.0 Fin + Sarashina3.2 + LINE Messaging API + Dify | 通过 LINE 交付的日语与金融业务工作流 |
| 19 | **端侧 / 移动端** | MLX + llama.cpp + Gemma 4 E4B + ExecuTorch | 不允许联网调用时的手机与笔记本本地推理 |
| 20 | **实时语音 Agent** | OpenAI Realtime API + LiveKit Agents + Twilio | 支持打断的低延迟语音到语音 Agent |
| 21 | **MCP + A2A 多 Agent** | Microsoft Agent Framework + MCP + A2A + GPT-6.2 Sol | 通过 A2A 互通并共享工具的跨框架 Agent |
| 22 | **评测优先 Agent** | Langfuse + DeepEval + Promptfoo + LangGraph | 以追踪、数据集与回归套件作为发布门禁的团队 |
| 23 | **低成本 API 栈** | DeepSeek V4.1-Flash + GPT-6 Luna + OpenRouter + LiteLLM | 需要供应商回退且追求最低 token 成本的高并发 Agent |

---

## ⚠️ 反推荐 — 不应该用在哪里

*根据实际工作负载评估这些工程取舍；这里不宣称普遍适用的基准结论。*

| ❌ 不要使用 | ❌ 用于 | ✅ 改用 | 原因 |
|------------|---------|--------|------|
| LangChain v0.x 示例 | 新生产 Agent | 当前 LangChain / **LangGraph** 文档 | 旧 API 和依赖锁定需要迁移与回归检查 |
| AutoGPT 旧演示 | 无人值守的生产任务 | 具备权限边界和恢复机制的受维护运行时 | 演示不能证明真实业务的可靠性 |
| 习惯性使用 GPT-3.5-Turbo | 新推理任务 | 在自有评测上验证的当前受支持模型 | 比较实测质量、延迟和总成本，而不只看模型年代 |
| Pinecone Starter | 必须自托管数据库 | **Qdrant** 或 **pgvector** | Starter 仍是免费的托管套餐，不是自托管产品（[价格](https://www.pinecone.io/pricing/)） |
| 未验证的 LLM 输出 | 直接执行金融交易 | **确定性校验与执行限额** | 生成的数字和动作都需要独立检查 |
| 仅有 ChatGPT 订阅 | API 鉴权或计费 | **OpenAI API** 项目与计费 | ChatGPT 与 API 是不同的产品入口 |
| 未规划容量的免费共享推理 | 持续生产负载 | 预留容量或经过测量的自托管部署 | 配额、并发和冷启动取决于供应商及工作负载 |
| 无专业审核的自主 Agent | 医疗或法律决策 | 模型加**合格人员审核** | 表达流畅不能证明内容正确或适用 |
| 未评审的远程 MCP 端点 | 敏感文档 | 经评审的本地或经合同批准的处理路径 | 检查实际数据流、保留期和权限；MCP 标签不保证这些条件 |
| 默认使用多 Agent 编排 | 简单的一次性任务 | **直接调用模型或工具** | 额外规划和交接可能增加成本与延迟 |
| 非官方 Midjourney 封装 | 依赖受支持的生成 API | 厂商有文档的图像 API | 官方网页和 Discord 命令文档不能证明第三方 API 获得支持（[文档](https://docs.midjourney.com/)） |
| 未经测量的通用视觉提示 | 高精度文档 OCR | 文档 OCR 流水线加代表性评测集 | 错误率和成本取决于语言、版面和扫描质量 |
| 已退役的视频端点（如 Sora API） | 新视频应用 | 当前可用的厂商视频 API | Sora 网页与应用体验于 2026-04-26 结束，Sora API 于 2026-09-24 关闭（[OpenAI 说明](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation)） |
| 没有检索评估的向量搜索 | 高精度 RAG | 在自有语料上评估混合搜索和重排 | 重排收益依赖数据集，没有通用召回率百分比 |
| 仅按价格选择快速模型 | 复杂且高风险的推理 | 通过任务评测及人工复核比较更强模型 | 厂商的档位名称不保证可靠性 |
| 尚未发布的模型名称 | 生产依赖规划 | **你能获取权重或调用 API** 的模型 | 核实官方模型卡和实际访问权限 |
| 单一排行榜分数 | 选择编程 Agent | 多个基准加**自有仓库评测** | 测试框架、任务分布和测试质量各不相同；[OpenRouter 2026 年度报告](https://openrouter.ai/state-of-ai/2026)（截至 2026-11-30）亦显示基准排名与真实 token 占比明显分化 |
| 未打补丁的带浏览器 Agent 框架（如 pydantic-ai-harness <= 0.79.0） | 打开不受信任或受攻击者影响的网页 | **pydantic-ai-harness `0.80.0+`** 配合网络层出站隔离 | 高危 [CVE-2026-148141](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw) 允许 `PlaywrightBrowser`/`CDPBrowser` 借重定向、Worker 或 Speculation Rules 绕过出站策略访问回环/内网地址，网络层隔离仍不可省 |
| SSD-KV 标题降本（MFlashKV 论文中 DRAM 与 SSD 的成本比） | 估算端到端推理总成本或通用本地部署 | **在目标硬件与推理栈上实测端到端成本** | 论文写明主机 DRAM 大约比 SSD 贵 22 倍，同时热 KV 仍留在 GPU HBM。论文没有给出每 GB NVMe 相对 HBM 便宜 99.4% 的数字。请在自己的技术栈上测量端到端成本（[论文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)）。 |
| OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` | 2026-12-11 之后的新 API 构建 | `gpt-5` 用 `gpt-6.2-sol`；`gpt-5-mini` 用 `gpt-6.1-terra`；`gpt-5-nano` 用 `gpt-6-luna`；`gpt-5-pro` 用带 `reasoning.mode: pro` 的 `gpt-6.2-sol` | 这些 ID 已于 2026-12-11 关闭，并列入 Past deprecations，不再作为 Upcoming 中的 Deprecated。替代型号仍是 gpt-6.2-sol、gpt-6.1-terra、gpt-6-luna，以及带 reasoning.mode pro 的 gpt-6.2-sol（[弃用表](https://developers.openai.com/api/docs/deprecations)） |
| `o3` / `o3-pro` / `o4-mini` | 在其关闭日期之后继续发起推理调用 | `o3` 用 `gpt-6.2-sol`；`o3-pro` 用带 `reasoning.mode: pro` 的 `gpt-6.2-sol`；`o4-mini` 用 `gpt-5.6-terra` | `o4-mini` 已于 2026-10-23 关闭，列出的替代型号是 gpt-5.6-terra。`o3` 与 `o3-pro` 已于 2026-12-11 关闭，并列入 Past deprecations，不再标为 Deprecated（[弃用表](https://developers.openai.com/api/docs/deprecations)） |
| `claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` | 新的 Claude 集成 | **Claude Sonnet 5.6**（`claude-sonnet-5-6`） | 该模型已于 2026-11-30 在 Anthropic 运营平台上退役，那些平台上的请求会失败。它在 Amazon Bedrock（`bedrock-runtime`）上仍作为已弃用模型提供（[弃用说明](https://platform.claude.com/docs/en/about-claude/model-deprecations)） |
| Claude Cowork Dispatch | 远程或定时 Cowork 任务 | **Claude Cowork**（Web、桌面或移动端云端执行） | 已于 2026-12-11 对所有用户退役；本地定时任务不再运行且 Dispatch 对话与记忆不会自动迁移，桌面端保存选项至少保留 30 天（[更新日志](https://claude.com/changelog/dispatch-is-now-retired)） |
| `gemini-4-argon` | 新的 Gemini API 构建 | **Gemini 4 Carbon**（`gemini-4-carbon`）或 **Gemini 4 Neon** | Argon 已弃用；从 2026-12-15 起 AI Studio 不再提供，API 请求将按 Carbon 费率路由到 Carbon（[弃用说明](https://aistudio.google.com/docs/deprecations)） |
| GitHub Copilot 中的 Gemini 3.8 Flash | 2026-12-14 之后的 Copilot Chat、编辑或 Agent 模式 | **Gemini 4 Hydrogen** | GitHub 已于 2026-12-14 在大多数 Copilot 体验中弃用 Gemini 3.8 Flash，并建议改用 Hydrogen（[更新日志](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)） |
| Sora API | 新的视频生成功能 | 受支持的视频 API，如 **Kling 4.5 Preview**（订阅者预览；完整版 4.5 尚未发布）、Gemini API 上的 **Gemini Omni 1.2 Flash**，或仅在 Gemini Enterprise Agent Platform 上的 **Veo 3.1** | Sora 网页与应用体验于 2026-04-26 结束，Sora API 于 2026-09-24 关闭（[OpenAI 说明](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation)） |
| 「Llama 5」检查点 | 生产规划 | **Llama 4** 或 **Muse Spark** | Meta 的 `meta-llama` 组织中没有 Llama 5 权重；最新 Llama 上传是 Llama 4，Meta 2026 年产品线是 Muse Spark（[Llama 4 模型卡](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct)） |
| 假定存在的 `gemini-3.5-pro` 端点 | 新的 Google 构建 | **Gemini 3.1 Pro** 或 **Gemini 4 Carbon** | 公开 Gemini 模型目录中没有 `gemini-3.5-pro` 端点；已宣布的模型在 Google 正式发布前并不等于可用端点，接入前先核实型号 ID（[模型目录](https://ai.google.dev/gemini-api/docs/models)） |
| 为新文本转 SQL 服务使用 Vanna | 生产分析 | **Wren AI** 或 **asksql** | Vanna 于 2026-03-29 归档。2026-12-18 的未解决 issue 为 226，社区续作为 asksql（[asksql](https://pypi.org/project/asksql/)） |
| n8n 社区版 | 付费托管的自动化服务 | **Temporal** | n8n 的 Sustainable Use License 把使用和修改限制为你自己的内部商业用途，或非商业及个人用途，并且只有在免费且用于非商业目的时，才允许分发该软件或提供给他人（[LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)） |
| Terraform（BUSL） | 构建竞争的托管 IaC 产品 | **OpenTofu**（MPL-2.0） | IBM 的 Business Source License 适用于 Terraform 1.6.0 及以后版本，禁止以托管或嵌入方式向第三方提供，用以与 IBM 的付费版本竞争（[LICENSE](https://github.com/hashicorp/terraform/blob/main/LICENSE)） |
| 默认使用 Redis 7.4+ / Redis 8 | 将缓存或 Agent 记忆嵌入转售服务 | **Valkey** 或 **PostgreSQL** | Redis 8 采用 RSALv2、SSPLv1 与 AGPLv3 三许可；AGPLv3 增加网络 copyleft 义务，8 之前条款限制托管服务（[许可证](https://redis.io/legal/licenses/)） |
| 将 Ollama 绑定到 `0.0.0.0` 且无认证代理 | 共享或可公网访问的推理端点 | 仅绑定回环地址并前置认证反向代理 | Ollama 默认绑定 `127.0.0.1:11434`；把 `OLLAMA_HOST` 改为 `0.0.0.0` 会把 API 发布到回环之外（[FAQ](https://docs.ollama.com/faq)） |
| ruflo < 3.16.3 | 暴露 MCP 桥的默认 Docker Compose 部署 | **ruflo 3.16.3+** 加网络隔离 | CVE-2026-59726 允许通过默认部署中的 MCP 桥进行未认证远程代码执行；修复版本为 3.16.3（[CVE](https://nvd.nist.gov/vuln/detail/CVE-2026-59726)） |
| Langflow < 1.3.0 | 将可视化构建器暴露给不受信任网络 | **Langflow 1.3.0+** 并置于认证之后 | CVE-2025-3248 允许未认证攻击者通过 `/api/v1/validate/code` 执行任意代码；修复版本为 1.3.0（[公告](https://github.com/advisories/GHSA-rvqx-wpfh-mfx7)） |
| 平台规模使用 Llama 4 社区许可证 | 月活超过 7 亿 | **Gemma 4** 或 **Qwen4-35B-A3B**（Apache-2.0） | Llama 4 社区许可证不是 OSI 开源许可，月活超过 7 亿需另行获得许可（[模型卡](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct)） |
| 将 Qwen3.8-Max 权重当作宽松开源 | 再分发或模型即服务产品 | **Qwen4-35B-A3B**（Apache-2.0）或 Qwen 商业许可证 | Qwen3.8-Max 使用带月活、营收及 MaaS 门槛的 Qwen 自定义许可，而 Qwen4-35B-A3B 是 Apache-2.0（[Qwen3.8-Max](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B)） |
| 将 Voxtral TTS 用于商业语音产品 | 交付生成语音 | **ElevenLabs Eleven v4** 或 **Cartesia Sonic-3.6** | Voxtral TTS 已标记为弃用，其权重为 CC BY-NC 4.0，未授予商业使用许可（[模型卡](https://docs.mistral.ai/models/voxtral-tts-26-03)） |
| 在欧盟上线未标识的 AI Agent | 2026-08-02 之后的消费级合成内容 | 披露、水印与内容凭证 | 《AI 法案》第 50 条透明度义务自 2026-08-02 起适用，涵盖 AI 生成内容与聊天机器人披露（[欧盟指南](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems)） |
| Google Gemini `Gems` | 在 Gemini 应用中新建自定义指令 | **Gemini `Skills`**（输入 `/`；`@` 已计划、尚未可用） | 年满 18 岁的个人 Google 账号：Gems 自 2026-11-17 起只读，并于 2026-12-17 移除。未满 18 岁的个人账号不在此时间表。Workspace 商业、企业与非营利：2027 年 3 月。Workspace 教育：2027 年 6 月（[Gemini 帮助中心](https://support.google.com/gemini/answer/18560919)） |
| 百度文心智能体平台（Wenxin AgentBuilder） | 新建托管智能体或工作流 | 导出迁移至自托管框架或**百度一镜** | **截至 2026-12-31 已确认下线（`HTTP 404`）**，按原定停服时间（`2026-12-31 00:00`）终止运营，原有智能体、插件、工作流与知识库均不再提供服务（`agents.baidu.com` 于 2026-12-31 返回 HTTP 404；原社区公告页于 2026-12-25 返回 404） |

---

## 🌟 2026 年值得关注的 Agent 项目

*塑造 2026 年 AI Agent 格局的里程碑与事件。*

- [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/servers) - 连接 AI 应用、工具和数据的开放协议及参考服务器；采用协议不代表所有集成都能互通或自动安全。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Fservers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [A2A Protocol](https://github.com/a2aproject/A2A) - 用于 Agent 应用间通信的开放协议，由 Linux Foundation 治理；[v1.0.0 于 2026-03-12 发布](https://github.com/a2aproject/A2A/releases/tag/v1.0.0)。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fa2aproject%2FA2A&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) - Anthropic 编程 Agent，可读取仓库、编辑代码并运行开发工具；基准成绩取决于模型、框架和评测设置。
- [Kiro](https://kiro.dev/) - 以规格为驱动的 IDE 和 CLI 开发工具，将需求转化为设计、任务与实现。
- [Devin](https://www.cognition.ai/) - Cognition 软件工程 Agent，用于受委托的仓库任务和较长开发流程。
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) - MIT 许可的 Python/.NET 智能体与工作流框架（[公开 GitHub 仓库](https://github.com/microsoft/agent-framework)）；Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）在 `AgentLoopMiddleware` 上新增 token、费用与时长预算及循环控制信号（承接 `1.28.0` 的可选 A2A 托管包 `agent-framework-foundry-hosting-a2a` 与 Responses API 搜索历史回放）；.NET 1.29.0 已上线 NuGet，且 [.NET A2A Agent 客户端](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)（`Microsoft.Agents.AI.A2A`）进入 Release Candidate（托管包仍为预览）。
- [OpenAI Codex CLI](https://github.com/openai/codex) - OpenAI 开源终端编程 Agent，提供仓库编辑、工具执行及可配置的审批和沙箱控制。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenai%2Fcodex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - 将语言模型 Agent 接入网页导航和交互的浏览器自动化库。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fbrowser-use&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Computer Use](https://www.anthropic.com/) - Claude computer-use 工具让 Agent 查看截图并请求鼠标、键盘操作；需在支持环境中评估任务可靠性和权限。
- [Manus AI](https://manus.im/) - 🇨🇳 通用自主 Agent，能处理研究 / 编程 / 复杂工作流。Meta 2025 年 12 月宣布的约 $2B 收购已被**[中国发改委于 2026-04-27 禁止](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)** —— 这是北京首次动用外资安全审查机制阻止 AI 领域的收购。**2026-08-11**，Manus 宣布将随着 Meta 拆分该交易而[恢复独立公司运营](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)。
- [OpenHands](https://github.com/OpenHands/OpenHands) - 提供 SDK、运行环境和仓库任务界面的开放软件开发 Agent 平台（MIT；稳定版 [v1.60.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.60.0)；12/21 宣布达成[加入 micro1 的收购协议](https://www.openhands.dev/blog/openhands-joins-micro1)并继续推进开源）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenHands%2FOpenHands&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Dify](https://github.com/langgenius/dify) - 用于构建 LLM 应用和 Agent 工作流的平台，提供可视化编排、检索与模型集成。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cline](https://github.com/cline/cline) - 集成编辑器、文件编辑、终端工具与用户审批控制的编程 Agent（2026-12-16 被 Replit 收购，保持 Apache-2.0 开源，托管账号将于 2027-01-15 关停）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcline%2Fcline&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mem0](https://github.com/mem0ai/mem0) - 在 Agent 交互间保存与检索应用上下文的记忆层。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmem0ai%2Fmem0&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Sora discontinuation](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation) - 网页和 App 已于 **2026-04-26** 关闭；API 计划于 **2026-09-24** 关闭，两者是不同时间节点。
- [Kling VIDEO 3.0](https://kling.ai/) - 快手视频生成系列，作为 2026 年发布回顾保留，不再宣称未经支持的 Sora 之后市场领先地位。
- [Cohere / Aleph Alpha 完成业务合并](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination) - **2026-12-23 完成**（获全部监管批准；原[公告于 2026-04-24](https://cohere.com/blog/cohere-alephalpha-join-forces)），全球以 Cohere 品牌统一运营，Ilhan Scheer 出任 COO、Samuel Weinbach 出任 CRO；Schwarz Group 4 月承诺的 5 亿欧元（约 6 亿美元）结构性融资仍维持“已承诺”表述（12/23 公告未另行披露融资交割）。
- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - 🇨🇳 **2026-04-28~29**。中科院专业科研 AI 系统。
- [Google / Anthropic investment report](https://aibusiness.com/generative-ai/google-could-invest-another-40-billion-anthropic) - **2026 年 4 月报道**：初始投资 100 亿美元，另有最高 300 亿美元取决于业绩里程碑；潜在总额不能等同已到位资金。
- [OpenAI Deployment Company (DeployCo)](https://openai.com/index/openai-launches-the-deployment-company/) - **2026-05-11 公告**：成立 OpenAI 控股的部署服务公司，初始投资承诺超过 40 亿美元；同日宣布的 Tomoro 收购仍须满足交割条件及监管审批。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity) - **2026-05-06**。Anthropic 拿下 SpaceX 300+ MW / 22 万 GPU 的 Colossus 1 所有可用算力；SpaceX 在收购 xAI 后重新定位为 AI 基础设施提供商，Anthropic 则翻倍付费计划下 Claude Code 的限流。
- [DeepSeek external-funding report](https://www.techtimes.com/articles/316717/20260516/chinas-state-ai-fund-backs-deepseek-4-billion-round-efficiency-challenge-nvidia-dependent.htm) - ⚠️ **2026 年 5 月融资报道**涉及首轮外部融资洽谈；作为报道保留，交易完成、参与方和估值尚未在此独立确认。
- [教宗利奥 14 世 → 梵蒂冈 AI 委员会](https://www.americamagazine.org/vatican-dispatch/2026/05/16/pope-leo-establishes-new-vatican-commission-on-artificial-intelligence/) - **2026-05-16**。教宗利奥 14 世发布 rescriptum 设立梵蒂冈跨部门 AI 委员会（人类整体发展部统筹，叠加信仰部、文化与教育部、传信部、宿呀领生命 / 科学 / 社会科学馆），任期 1 年可续；首份 AI 为题的通谕即将发布。
- [Google I/O 2026 — Gemini / Omni / Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 主题演讲**介绍 Gemini 模型和 Agent 产品更新，包括 Omni 与 Spark；发布阶段描述对应公告时间，不保证当前供应状态。
- [阿里云杭州峰会 — Qwen 3.7-Max + 珄武 M890](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) - **2026-05-20**。阿里推出 Qwen 3.7-Max（面向长静间距任务的代理型编程顶级型）、T-Head **珄武 M890** AI 计算芯片以及全栈 AI 基础设施升级——中国迫迫“AI 工厂”的代表作。
- [OpenAI Guaranteed Capacity（算力年发）](https://openai.com/business/guaranteed-capacity/) - 🆕 **2026-05-19**。面向企业 AI 产品 / Agent / Workflow 的长期算力预订产品（可选 1 / 2 / 3 年期，期限越长折扣越高）：OpenAI 对 Anthropic Priority Tier 与顶级模型推理供给吃紧的产品化回应。
- [JADEPUFFER — agentic threat research](https://www.sysdig.com/blog/jadepuffer-evolves-the-agentic-threat-actor-deploys-ransomware-built-to-destroy-ai-models) - **Sysdig 2026 年 7 月研究**记录 Agent 式 Langflow 利用和数据库勒索，并于 7 月 20 日报告针对模型文件的勒索软件；自主性是研究者根据行为作出的判断。
- [Kimi K3 开源权重](https://huggingface.co/moonshotai/Kimi-K3) - **2026-07-27** 开放权重发布；架构、部署要求及商业使用条件以模型卡和 Kimi K3 许可证为准。
- [Robinhood Agentic Trading + Robinhood ↔ MCP](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) - **2026-05-27 测试版公告**开放 MCP Agent 接入，交易限于 Agentic 账户并设通知和撤权控制；授权执行不等于将法律上的资产托管权转交 Agent。
- [Microsoft Scout + MAI-Code-1-Flash + MAI-Thinking-1（Build 2026）](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) - **Build 2026 公告**介绍 Scout 以及 MAI 编程、推理模型；产品预览和模型发布应分别评估，不能推导出全面独立于其他模型供应商。
- [Meta Business Agent（WhatsApp + Instagram）](https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally/) - **2026-06-03 报道** Meta 商务 Agent 扩展至 WhatsApp、Instagram 客户对话；宣布的覆盖范围和厂商采用数字不等于独立测量的使用规模。
- [WWDC 2026 — Apple Intelligence / Siri AI](https://www.apple.com/newsroom/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/) - **2026-06-08 预览** Apple Intelligence 和 Siri AI，介绍屏幕上下文、跨 App 操作及新体验；公告描述即将推出的软件，不是所有地区同步正式发布。
- [Google Antigravity 2.0 + Microsoft RAMPART + xAI Grok Build](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026-05-14~22**。一周之内三次 Agent 技术栈结构性变动：Google 在 I/O 2026 推出独立的多 Agent 桌面端 + SDK，Microsoft 开源 Agent 安全测试工具（RAMPART + Clarity），xAI 以 `grok-code-fast-1` 上的 **Grok Build** 杀入 CLI Agent 赛道。Google / Microsoft / xAI 在同一个 8 天窗口内齐齐押注 Agent 平台。

---

## 📅 2026 AI 时间线

*2026 年 AI 重要里程碑。*

| 时间 | 事件 | 分类 |
|------|------|------|
| **2026-01-06** | [Lenovo + Motorola Qira](https://news.lenovo.com/pressroom/press-releases/lenovo-unveils-lenovo-and-motorola-qira/) 在 CES 2026 发布 — 跨设备"个人环境智能"，Q1 落地联想，随后扩展至摩托罗拉 | 产业 |
| **2026-01** | AMD Ryzen AI 400 在 CES 发布 —— 主流 AI PC 及 60 TOPS NPU | 硬件 |
| **2026-02-10** | [Snowflake Agent World Model](https://github.com/Snowflake-Labs/agent-world-model) 开源 — 1,000 个 SQL 驱动的 MCP 合成环境 + RL 训练 Agent；面向大规模 Agentic RL，后入选 ICML 2026 | 研究 |
| **2026-02** | Claude Opus 4.6 发布 —— Agent 团队能力 | 模型 |
| **2026-02** | Claude Sonnet 4.6 发布 —— 1M 上下文，Agent 检索 | 模型 |
| **2026-02** | Gemini 3.1 Pro 发布 | 模型 |
| **2026-02** | Qwen3.5 系列发布 —— 原生多模态 + Agent 编程 | 模型 |
| **2026-02** | Qwen3-Coder-Next 发布 —— 80B MoE 编程 Agent 模型 | 模型 |
| **2026-02** | Cursor 支持 8 个并行 Agent | 工具 |
| **2026-02** | GitHub Copilot 扩展 Agent 模式与模型 | 工具 |
| **2026-02-26** | [1X NEO 消费级人形机器人开放预订](https://www.1x.tech/discover/neo-home-robot) — $20K 早鸟价，2026 年家庭交付 | 机器人 |
| **2026-03-10** | [Hume TADA](https://github.com/HumeAI/tada) — 文本/声学对齐模型；代码采用 MIT，权重采用 Llama 3.2 社区许可证。 | 模型 |
| **2026-03** | Gemini 3.1 Flash Lite 面向开发者发布 | 模型 |
| **2026-03** | Mistral Forge 发布 —— 自定义 LLM 训练平台 | 平台 |
| **2026-03** | Microsoft Agent Framework（AutoGen + Semantic Kernel）目标 GA | 框架 |
| **2026-03** | DeepSeek 宣布使用最新英伟达芯片训练新模型 | 模型 |
| **2026-03** | MCP 2026 路线图发布 —— 重点生产规模化与治理 | 协议 |
| **2026-03** | Sora 关闭公告（4 月 26 日应用下架） | 事件 |
| **2026-04-02** | 阿里巴巴发布 Qwen3.6-Plus 闭源旗舰 | 模型 |
| **2026-04-03** | Microsoft AI Agent Governance Toolkit 开源 | 工具 |
| **2026-04-06** | Microsoft Agent Framework 正式宣布 | 框架 |
| **2026-04-07** | 智谱 GLM-5.1 开源 —— 744B MoE，华为昂腾训练 | 模型 |
| **2026-04-08~09** | Meta Muse Spark 发布 —— MSL 首个模型 | 模型 |
| **2026-04-14** | Gemini Robotics ER-1.6 升级机器人 AI，增强空间推理 | 机器人 |
| **2026-04-15** | Qwen3.6-35B-A3B 开源（Apache 2.0）| 模型 |
| **2026-04-16** | Claude Opus 4.7 发布 —— SWE-bench Verified 87.6%，`/think xhigh` | 模型 |
| **2026-04-17 – 20** | [苹果 CEO 交接公告](https://www.sec.gov/Archives/edgar/data/0000320193/000114036126015711/ef20071035_8k.htm) — 蒂姆·库克在 15 年后于 **2026-09-01** 转任执行董事长；硬件工程高级副总裁 **John Ternus** 出任 CEO。AI 时代首次发生在万亿美元级平台公司的 CEO 更替 | 产业 |
| **2026-04-18** | Qwen3.6-Max-Preview 发布 | 模型 |
| **2026-04** | Claude Mythos Preview —— 受控网络安全研究模型（BenchLM 99，SWE-bench 93.9%） | 模型 |
| **2026-04** | Sora 应用正式关闭 | 事件 |
| **2026-04-20~21** | Kimi K2.6 发布 —— 1T MoE，1000-Agent 集群 | 模型 |
| **2026-04** | Gartner 预计 2026 年底 40% 企业应用嵌入 AI Agent | 产业 |
| **2026-04** | Google 承诺对 Anthropic 跟进最高 $40B 投资（首期 $10B） | 产业 |
| **2026-04-22** | Qwen3.6-27B 开源 —— 27B 密集多模态 | 模型 |
| **2026-04-23** | 腾讯开源 Hunyuan Hy3 Preview —— 295B/21B MoE，256K 上下文 | 模型 |
| **2026-04-23** | Claude Managed Agents Memory 公测 —— 跨会话记忆 | 工具 |
| **2026-04-23** | OpenAI 发布 GPT-5.5 —— 代理 / 推理升级 | 模型 |
| **2026-04-24** | DeepSeek V4 Pro & Flash 发布 —— 1.6T MoE，1M 上下文，MIT | 模型 |
| **2026-04-24** | Cohere 宣布拟与德国 Aleph Alpha 合并开展主权 AI 业务（约 $20B 估值 + 5 亿欧元 / 约 $600M 融资承诺；12/23 完成合并） | 产业 |
| **2026-04-27** | 阿里天马 AI 图生视频进入公测 | 模型 |
| **2026-04-27** | LangGraph v0.3.19 发布，Swarm 预制 Agent | 框架 |
| **2026-04-28** | NVIDIA Nemotron 3 Nano Omni 发布 —— 30B 多模态 | 模型 |
| **2026-04-28~29** | 中科院 ScienceOne 100 / 磐石100 发布 —— 50+ 中科院研究所 | 模型 |
| **2026-04-28** | [Anthropic 创意工具连接器](https://www.anthropic.com/news/claude-for-creative-work) — 9 个 MCP 连接器对接 Adobe / Blender / Autodesk Fusion / Ableton / Splice / Canva Affinity / SketchUp / Resolume | 工具 |
| **2026-04-30** | OpenAI GPT-5.5-Cyber 通过 TAC 计划扣发 | 模型 |
| **2026-04-30** | OpenAI 发布 [《构建 Agent 实战指南》](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) | 资源 |
| **2026-05-01** | Anthropic Claude Security 公测 —— Opus 4.7 驱动代码库漏洞扫描 | 工具 |
| **2026-05-01** | [Microsoft Agent 365](https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/) — Agent 可观测性、治理和安全控制平台正式可用，部分集成仍处于预览阶段。 | 历史 |
| **2026-05-01** | [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) 逐步上线 — Workspace 原生 MCP 服务器，Gmail / Drive / Calendar / Docs / Sheets 都能走 MCP，OAuth 范围由管理员控制 | 协议 |
| **2026-05-04** | Google 关闭 [Project Mariner](https://deepmind.google/models/project-mariner/)，浏览器 Agent 技术并入 Gemini Agent | 工具 |
| **2026-05-04** | Anthropic + Goldman Sachs + Blackstone 宣布 **$1.5B Claude 部署合资公司**，向中型华尔街公司派驻 Anthropic 工程师 | 产业 |
| **2026-05-05** | OpenAI 把 **GPT-5.5 Instant** 作为 ChatGPT 新默认模型推出 —— 主打效率，幻觉率降低约 50% | 模型 |
| **2026-05-05** | Anthropic 发布 **Claude Finance Agents** —— 10 个金融服务专用 Agent（路演簿生成、KYC、月末结账），可作为 Claude Cowork 插件 / Claude Code skill / Managed Agents cookbook | 工具 |
| **2026-05-05** | OpenAI ↔ 普华永道（PwC）合作 —— 金融服务 Agent（预测、支付） | 产业 |
| **2026-05-06** | [AWS MCP Server GA](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) — AWS 托管的 MCP 入口，暴露任意 AWS API、用沙箱 Python 跑多步操作、用 agent skill 取代 SOP；首个超大型云厂商的一方 MCP server | 协议 |
| **2026-05-07** | Google 为 **Flow（Veo 视频）准备 Agent Mode** —— 视频制作流程自动化 | 工具 |
| **2026-05-08** | OpenAI 发布 **GPT-Realtime-2 / Realtime-Translate / Realtime-Whisper** —— 语音 Agent、实时翻译、实时转录 | 模型 |
| **2026-05-09** | OpenAI 在 ChatGPT Enterprise 推出 **Workspace Agents** —— 跨连接应用的可重复工作流自动化 | 工具 |
| **2026-05-13** | [Cursor 3.4 云 Agent 环境](https://cursor.com/changelog) — 多仓库，带 build secrets 的 Dockerfile 配置，快 70% 镜像缓存，环境版本历史，审计日志，限定出网 / secrets | 工具 |
| **2026-05-11** | [OpenAI Deployment Company](https://openai.com/index/openai-launches-the-deployment-company/) 成立 —— $4B+ 企业服务子公司，TPG / Bain Capital / Brookfield + Bain & Company / Capgemini / McKinsey 共投；合并 Tomoro 咨询 | 产业 |
| **2026-05-11 – 13** | [SAP Sapphire 2026 Orlando](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/) — SAP Business AI Platform、**Joule Studio 2.0**、Autonomous Suite（50+ 领域 Assistant + 200+ Agent）；Joule Studio 2.0 从 2026-06 起 GA | 产业 |
| **2026-05-12** | [Gemini in Chrome for Android](https://blog.google/products-and-platforms/products/chrome/bringing-chrome-ai-to-android/) — Google 宣布 Android Chrome 的 Gemini 与 auto browse，计划从 6 月下旬在美国分批开放。 | 历史 |
| **2026-05-12** | [Vapi Series B](https://www.globenewswire.com/news-release/2026/05/12/3292882/0/en/vapi-raises-50m-series-b-as-it-reaches-1-billion-calls-powering-the-next-generation-of-enterprise-voice-ai.html) — Vapi 宣布 5000 万美元 B 轮融资，并报告平台累计处理 10 亿次通话。 | 历史 |
| **2026-05-12** | [Claude for Legal](https://github.com/anthropics/claude-for-legal) — Claude Cowork 上 20+ 个 MCP 连接器（iManage、NetDocuments、DocuSign、LexisNexis、Westlaw、Harvey、Everlaw、Relativity 等）+ 12 个执业领域 plugin | 工具 |
| **2026-05-12 – 15** | [Visual Studio 2026 Insiders](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/) — Copilot Chat "Agent Mode" 在 IDE 里引入引导式 Agent Skills 创作 | 工具 |
| **2026-05-13** | [Claude Code v2.1.141](https://github.com/anthropics/claude-code/releases/tag/v2.1.141) — 发布说明记录 hook、插件、会话管理及可靠性更新。 | 历史 |
| **2026-05-13** | [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business) — 15 个预置 Agent 工作流 + QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 连接器；美国 10 城巡讲 | 工具 |
| **2026-07-10** | [Cursor 3.11](https://cursor.com/changelog) — 侧边聊天、对话历史搜索、Cloud Agent Hooks 精细化 Agent 可观测性 | 工具 |
| **2026-05-13 – 16** | [Figure Helix 02 直播](https://www.businessinsider.com/figure-ai-turned-a-humanoid-sorting-packages-must-see-tv-2026-5) — F.03 + Helix 02 在包裹分拧线压力测试，8 小时 ~22K，24 小时 ~30K，~72 小时 ~88K 包裹 | 机器人 |
| **2026-05-13** | [Runway Agent](https://runway.com/news/introducing-runway-agent) 发布 — 以脚本为输入、在 Gen-4 / Aleph 上端到端交付多镜头完成品视频 | 工具 |
| **2026-05-13** | [Microsoft Copilot Studio CUA GA](https://techcommunity.microsoft.com/blog/copilot-studio-blog/computer-using-agents-in-microsoft-copilot-studio-are-now-generally-available/4519427) — 在 Microsoft 365 / Power Platform 内构建 UI 驱动的网站 / 桌面 Agent | 工具 |
| **2026-05-14** | [Codex mobile preview](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — 通过 iOS/Android ChatGPT 远程连接 macOS Codex 主机的功能进入预览。 | 历史 |
| **2026-05-14** | [OpenClaw v2026.5.12](https://github.com/openclaw/openclaw/releases/tag/v2026.5.12) — 正式版本包含 Agent 运行时、消息通道和平台修复；完整范围以该版本说明为准。 | 历史 |
| **2026-05-14** | [Anthropic ↔ Gates Foundation $200M 合作](https://www.anthropic.com/news/gates-foundation-partnership) — 4 年资助 + Claude 额度 + Anthropic 工程，面向全球健康 / 生命科学 / 教育 / 农业 | 产业 |
| **2026-05-14** | [Anthropic ↔ PwC 联盟扩张](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html) — 全球 Claude Code + Cowork 铺开，认证 30,000 名 PwC 员工，共建 Agentic Enterprise 卓越中心 | 产业 |
| **2026-05-14** | [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/) — Google 为开源 Genkit 加上可组合中间件（TS / Go / Dart）| 框架 |
| **2026-05-14** | [Zyphra ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview) — 首个从自回归 LLM 转换得来的 MoE 扩散语言模型；首个在 AMD GPU 上训练的扩散 LM；最多 7.7× 推理加速 | 模型 |
| **2026-05-14** | [Grok Build (早期 beta)](https://x.ai/news/grok-build-cli) — xAI 推出的 agentic CLI 编码 Agent，由 **grok-code-fast-1** 驱动，隔离环境并行子 Agent，限 SuperGrok Heavy 用户 | 工具 |
| **2026-05-14** | [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/) 发布 — 首家身名领域 SaaS 推出对外公开的 MCP 端点 | 工具 |
| **2026-05-16** | [教宗利奥 14 世设立梵蒂冈 AI 委员会](https://www.americamagazine.org/vatican-dispatch/2026/05/16/pope-leo-establishes-new-vatican-commission-on-artificial-intelligence/) — 跨部门机构，首份 AI 通谕即将发布 | 产业 |
| **2026-05-16** | [OpenAI ↔ Malta 合作](https://openai.com/index/malta-chatgpt-plus-partnership/) — 所有 14 岁以上马耳他居民在完成 2 小时 AI 素养课后获得一年免费 ChatGPT Plus（"OpenAI for Countries"）| 产业 |
| **2026-05-16** | [DeepSeek 国家背景 $4B 轮次](https://www.techtimes.com/articles/316717/20260516/chinas-state-ai-fund-backs-deepseek-4-billion-round-efficiency-challenge-nvidia-dependent.htm) — 国家 AI 产业基金 + 大基金三期 + 腾讯 主导，~$50B 估值首次外部轮 | 产业 |
| **2026-05-18** | [OpenAI ↔ Dell Codex 合作](https://openai.com/news/company-announcements/) — Codex 首次进入混合云 / 本地部署，面向需要数据主权的强监管行业 | 产业 |
| **2026-05-18** | [阿里 Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena) — LM Arena 上中文世界最高分中国模型（文本 + 视觉双赛道）| 模型 |
| **2026-05-18** | [Boston Dynamics Atlas 100 磅操作](https://www.techtimes.com/articles/316854/20260519/boston-dynamics-reveals-how-atlas-learned-lift-100-pound-loads-hyundai-plans-30000-per-year.htm) — 现代集团承诺从 2028 起在乔治亚部署 **25K+ 台 Atlas** | 机器人 |
| **2026-05-18** | [Figure F.03 vs 人类 8 小时分拧挑战](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/) — 人类以 12,924 微赢 12,732（2.79 vs 2.83 秒 / 件）| 机器人 |
| **2026-05-18** | [Anthropic 就 Claude Mythos 向 FSB 汇报](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb) — 顶级 lab 首次向 G20 金融稳定监管机构介绍顶级模型的攻击性网络能力 | 产业 |
| **2026-05-18** | [ChatGPT 安全系统更新](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations) — 加入跨会话的风险跟踪（自杀 / 自伤 / 伤他）| 产业 |
| **2026-05-19** | [Claude Managed Agents update](https://claude.com/blog/new-in-claude-managed-agents) — Anthropic 文档介绍研究预览阶段的 dreaming，以及 outcomes、多 Agent 编排和 webhook。 | 历史 |
| **2026-05-19** | **Google I/O 2026** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 上线即成为 Gemini App + Google 搜索 AI Mode 默认模型（官方称输出 token 速度约 4 倍于同类顶级模型）；Gemini 3.5 Pro 预计 6 月 | 模型 |
| **2026-05-19** | **Google I/O 2026** — [Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/)，DeepMind 面向 AGI 的世界模型家族（任意输入 → 任意输出，视频起步）| 模型 |
| **2026-05-19** | **Google I/O 2026** — [Gemini Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 24/7 个人 AI Agent + ~30+ 个 MCP 接入的第三方工具，限 **Google AI Ultra ($100/月)** 订阅 | 工具 |
| **2026-05-19** | [OpenAI Guaranteed Capacity（算力年发）](https://openai.com/news/company-announcements/) 发布 — 1/2/3 年期企业算力预订产品 | 产业 |
| **2026-05-19** | [OpenAI ↔ Google SynthID + C2PA 内容源头验证](https://openai.com/index/advancing-content-provenance/) — 顶级 lab 首次在跨平台 AI 图片水印上互通，附公开验证器预览 | 产业 |
| **2026-05-19** | [Anthropic：Widening the conversation on frontier AI](https://www.anthropic.com/news/widening-conversation-ai) — 与智慧传统展开顶级 AI 安全对话的框架 | 产业 |
| **2026-05-19** | [DeepSeek 招募 Jane Street 前工程师组建 AI harness 团队](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race) — DeepSeek 从模型 R&D 向 Agent 产品化转向 | 产业 |
| **2026-05-19** | [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0) 于 I/O 2026 上线 — 独立桌面端多 Agent 编排、调度 / 异步 / 动态子 Agent、Antigravity CLI + SDK；企业版集成进 Gemini Enterprise Agent Platform | 工具 |
| **2026-05** | 麦格理银行（Macquarie Bank）报告 7 个月使用 Gemini Enterprise 节约 13 万小时 | 产业 |
| **2026-05** | Google 开始为启用车辆推送 Gemini，替代 Google Assistant（英语优先，美国首发） | 产业 |
| **2026-05-20** | **阿里云杭州峰会** — [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) GA，代理型编程与长静间距任务；同期上线 T-Head **珄武 M890** AI 芯片与全栈 AI 基础设施升级 | 模型 |
| **2026-05-20** | [BMS ↔ Anthropic Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) — 30K+ 员工统一标准 Claude Enterprise，首个顶 5 药企全公司级部署 | 产业 |
| **2026-05-20** | [LlamaIndex ↔ Google Agents API](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing) — LlamaParse / LiteParse 进入 Google Agents API 沙箱；Sandboxed-Lit + ParseBench 同期上线 | 框架 |
| **2026-05-20** | [Microsoft RAMPART + Clarity](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/) 开源 — Agentic AI 的 pytest 原生白盒安全 / 可靠性测试框架 + 结构化设计评审伴侣；可直接接入 CI/CD，是 PyRIT 在开发者侧的后续 | 工具 |
| **2026-05-21** | [MCP 2026-07 Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/) 发布 — 无状态协议核心、扩展机制、MCP Apps 服务端渲染 UI、OAuth/OIDC 加固；[正式版已按期于 7 月 28 日发布](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | 协议 |
| **2026-05-22** | [Kore.ai Artemis Agent Platform](https://venturebeat.com/technology/kore-ai-launches-artemis-ai-agent-platform-expands-challenge-to-microsoft-and-salesforce) 在 Azure 上线 — AI 原生企业 Agent 平台，核心是声明式的 **Agent Blueprint Language (ABL)** | 产业 |
| **2026-05-22** | [FPT Flezi Foundry™](https://fptsoftware.com/newsroom/news-and-press-releases/press-release/fpt-launches-flezi-foundry-advancing-ai-augmented-delivery-for-global-enterprises) 发布 — “Service-as-a-Software” 治理下的 AI 增强交付平台，提供 Agentic Development Lifecycle (ADLC) 与 Agentic Managed Services (AMS) 两种模式 | 产业 |
| **2026-05-22** | [JetBrains Rider AI 测试生成 skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/) — 将 .NET 覆盖率数据喂给 Claude Code / Codex，让 Agent 只写未覆盖分支的测试 | 工具 |
| **2026-05-26** | [Coinbase Base MCP](https://fortune.com/2026/05/26/coinbase-pushes-further-into-ai-payments-with-new-mcp-for-base-network/) 上线 — 首个交易所级、面向链上交易与借贷的 MCP 端点 | 协议 |
| **2026-05-27** | [Robinhood Agentic Trading](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) beta — 首家通过 MCP 把股票交易开放给 AI Agent 的美国主流券商 | 产业 |
| **2026-05-28** | [Claude Opus 4.8](https://www.anthropic.com/claude/opus) Anthropic 发布 — 代码库级迁移、动态工作流预览（并发几百个子 Agent）、努力控制面板、Fast 模式价格降 3 倍；预告 **Mythos 级**模型 | 模型 |
| **2026-05-28** | [Koog 1.0](https://blog.jetbrains.com/ai/2026/05/koog-1-0-is-out-stable-core-better-interop-and-multiplatform-observability/) KotlinConf 2026 发布 — JetBrains 的开源 Kotlin / Java AI Agent 框架达到稳定 1.0，Kotlin Multiplatform 部署、跨端 OpenTelemetry | 框架 |
| **2026-05-28** | [Gemini Omni Flash 对话式视频编辑](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm) 在 Gemini App / Google Flow / YouTube Shorts 上线 — 语音 + 文字驱动的电影式编辑取代传统 NLE | 工具 |
| **2026-05-29** | [OpenAI Codex 在 Windows 上 Computer Use](https://windowsforum.com/threads/openai-codex-computer-use-brings-agent-control-to-windows-desktop.421107/) — 沙箱化 Codex 对 Windows 桌面的 Agent 控制 GA | 工具 |
| **2026-06-02** | [Microsoft Build 2026](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) — MAI-Thinking-1（首个自研推理）、MAI-Code-1-Flash（5B 编程模型进 GitHub Copilot）、[Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/)（基于 OpenClaw 的常驻个人 Agent）同日发布 | 模型 / 工具 |
| **2026-06-03** | [Meta Business Agent](https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally/) 全球登陆 WhatsApp + Instagram — Meta 首个直接收费的 AI 产品，绑定 WhatsApp Business Premium 套餐 | 产业 |
| **2026-06-03** | [Perplexity Personal Computer for Windows](https://www.perplexity.ai/hub/products/computer-for-windows) 宣布 — 自动编排 19+ 个 AI 模型，跨本地文件 / 原生应用 / Web | 工具 |
| **2026-06-06** | [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) 由 Moonshot AI 发布 — TypeScript / MIT 终端 Agent，内置 coder / explore / plan 子 Agent 在隔离上下文中运行 | 工具 |
| **2026-06-07** | [PerspectiveGap](https://arxiv.org/abs/2606.08878) — 多 Agent 编排提示词基准首次提交 arXiv；v2 于 7 月 12 日更新。 | Benchmarks |
| **2026-06-08** | **[WWDC 2026](https://www.techradar.com/news/live/apple-wwdc-2026-live)** — 苹果发布由 Google Gemini 驱动的 Apple Intelligence 与全面重做的新 Siri（Siri 中原本转发给 ChatGPT 的逻辑被淘汰）；iOS 27、iPadOS 27、macOS 27 "Golden Gate"、watchOS 27、tvOS 27、visionOS 27，端侧 AI 更深；App 启动快约 30%，照片预览快 70%，iPadOS 文件传输快 5 倍；2026 秋季发布 | 产业 |
| **2026-06-08** | **WWDC 2026 Apple Intelligence + Siri AI 重做** — Foundation Models 框架新增图像输入、自定义 skill、端侧 + 服务端统一 Swift API；SiriKit 弃用改用扩展后的 App Intents；新 Siri 底层为 Google Gemini，不再是 ChatGPT | 模型 / 工具 |
| **2026-06-09** | [Claude Fable 5 + Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) 发布 — Anthropic 首批一般可用的 **Mythos 级**模型（Fable 5 公开；Mythos 5 经 Project Glasswing 限量） | 模型 |
| **2026-06-12** | [美国出口管制指令迫使 Anthropic 对所有客户停用 Fable 5 + Mythos 5](https://www.anthropic.com/news/fable-mythos-access) — 首例政府强制下架已公开部署的前沿模型 | 产业 |
| **2026-06-12** | [Kimi K2.7 Code](https://kimi.ai/) 由 Moonshot AI 发布 — 1T MoE 编程优先模型（256K，Modified MIT），推理 token 用量约降 30% | 模型 |
| **2026-06-13** | [GLM-5.2](https://z.ai/blog/glm-5.2) 由智谱 AI 发布 — 编程优先的 744B MoE，100万 token 上下文，全部 GLM Coding Plan 套餐上线 | 模型 |
| **2026-06-14** | [OpenAI Partner Network](https://openai.com/index/introducing-openai-partner-network/) — OpenAI 宣布投入 1.5 亿美元的合作伙伴计划，设 Select、Advanced、Elite 三档，目标年底前培训 30 万名顾问。 | 历史 |
| **2026-06** | [OutSystems Agentic Systems Platform](https://www.outsystems.com/) 发布 — 低代码平台转型为“AI 原生”多 Agent 编排底座 | 产业 |
| **2026-06-22** | [Daybreak](https://openai.com/index/daybreak-securing-the-world/) — OpenAI 更新 Daybreak，说明面向防御的漏洞验证、修复测试和合作伙伴工作流。 | 历史 |
| **2026-06-25–26** | [GPT-5.6 preview](https://openai.com/blog/gpt-5-6) — Sol、Terra、Luna 系列进入有限预览，之后于 7 月扩大开放。 | 历史 |
| **2026-06-26** | [GPT-4.5 ChatGPT retirement](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — GPT-4.5 从 ChatGPT 退役；这与 2025 年 7 月 14 日关闭的 gpt-4.5-preview API 是不同事项（[API 记录](https://developers.openai.com/api/docs/deprecations)）。 | 历史 |
| **2026-06-29** | [Accenture + ServiceNow](https://newsroom.accenture.com/news/2026/servicenow-and-accenture-launch-ai-powered-services-to-accelerate-the-shift-from-legacy-risk-platforms-to-agentic-ai) — 双方宣布托管安全服务及从旧风险平台迁移的 AI 辅助方案。 | 历史 |
| **2026-06-30** | [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) 发布 — 迄今最具 Agent 能力的 Sonnet，低成本下性能逼近 Opus 4.8，成为 Claude.ai 免费版/Pro 新默认模型 | 模型 |
| **2026-07-01** | [Claude Fable 5 全球恢复访问](https://www.anthropic.com/news/redeploying-fable-5) — 美国商务部于 6 月 30 日解除出口管制；Anthropic 在 Claude.ai、API、Claude Code 与 Claude Cowork 全面恢复 Fable 5 全球访问，并部署新的安全分类器。Mythos 5 仍限美国受审实体 | 模型 |
| **2026-07-01** | [Devin Security Swarm](https://www.prnewswire.com/news-releases/cognition-launches-devin-security-swarm-to-tackle-the-vulnerability-backlog-302814800.html) 由 Cognition 发布 — 并行 Agent 漏洞发现、运行时可利用性验证与修复 PR | 工具 |
| **2026-07-01** | [Grok Voice Agent Builder](https://x.ai/news/grok-voice-agent-builder) — xAI 基于 Grok Voice 的无代码生产级语音 Agent 平台；电话接入、MCP 连接器、80+ 音色，beta 期 $0.05/分钟 | 工具 |
| **2026-07-02** | [Sysdig 披露 JADEPUFFER](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/) — 首个由自主 AI Agent 端到端执行的勒索软件作战，从初始 RCE 入侵到不可恢复的加密勒索 | 产业 |
| **2026-07-02** | [Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) 由 Mistral 发布 — 开源权重的 Lean 4 形式化验证模型（miniF2F 100%）；智谱同日发布面向 GLM-5.2 的 Agent harness [ZCode](https://www.scmp.com/tech/tech-trends/article/3359170/zhipu-ai-releases-harness-glm-52-model-chinese-firm-takes-aim-anthropic) | 模型 |
| **2026-07-03** | AG2 v1.0.0b0 发布 — AutoGen 的社区驱动 Fork；微软已于 2026 Q1 将 AutoGen 转入维护模式 | 框架 |
| **2026-07-06** | [腾讯混元 Hy3](https://www.tencent.com/tencent-hunyuan-officially-releases-hy3-advancing-agent-capabilities-and-deeper-product-integration/) 正式开源发布（Apache 2.0）— 295B 总 / 21B 激活 MoE，接续 4 月预览版；gpt-realtime-2.1 / 2.1-mini 同日登陆 OpenAI API | 模型 |
| **2026-07-07** | [Meta Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) 发布 — Meta Superintelligence Labs 的 Agent 式图像生成模型，集成到 Instagram Stories（美国）与限定国家的 WhatsApp；同时预览 Muse Video | 模型 |
| **2026-07-07** | Arize Phoenix 7 月 7 日版本：Metric Charts、Trace Search、扩展 REST API | 工具 |
| **2026-07-08** | [Grok 4.5](https://x.ai/news/grok-4-5) 由 xAI 发布 — 与 Cursor 联合训练的编程 + Agent 旗舰；500K 上下文，每百万输入/输出 token $2/$6；Cursor 默认模型 | 模型 |
| **2026-07-08** | [GPT-Live-1 / GPT-Live-1 mini](https://openai.com/index/introducing-gpt-live/) — 全双工语音模型，取代进阶语音模式；GPT-Live-1（付费）与 GPT-Live-1 mini（免费）；支持实时语音翻译 | 模型 |
| **2026-07-08** | [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) — Mistral 首个机器人模型（仅凭单个 RGB 摄像头的 8B 具身导航）；OpenAI 同日审计 SWE-bench Pro，发现约 30% 任务存在缺陷 | 模型 |
| **2026-07-09** | [GPT-5.6 Sol / Terra / Luna](https://openai.com/index/gpt-5-6/) GA — GPT-5.6 全家族在受信伙伴预览后于 ChatGPT、Codex 与 API 全面开放；[ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) 同步发布，Codex 整合进 ChatGPT 桌面 App | 模型 |
| **2026-07-09** | [Muse Spark 1.1](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) 由 Meta 发布 — 通过全新公开预览的 Meta Model API 提供的多模态 Agent 模型；开源 Llama 路线之外的专有模型布局 | 模型 |
| **2026-07-10** | [Cursor 3.11](https://cursor.com/changelog) — Side Chats、会话历史搜索及 Cloud Agent Hooks 更新。 | Tools |
| **2026-07-14** | [Oracle 为 Fusion AI Agent Studio 加入 AI 原生 Agentic Applications Builder](https://www.oracle.com/news/announcement/oracle-introduces-ai-native-builder-experience-2026-07-14/) — 向专业代码开发者开放 Fusion Agentic 应用；Fusion 客户免费使用 | 框架 |
| **2026-07-15** | [Inkling](https://thinkingmachines.ai/inkling/) 由 Thinking Machines Lab（Mira Murati，前 OpenAI CTO）发布 — 975B MoE / 41B 激活，45T token 预训练，1M 上下文，Apache 2.0 开源权重发布至 Hugging Face；原生多模态（文本/图像/音频/视频）；Inkling-Small（12B 激活）同日发布 | 模型 |
| **2026-07-16** | [Kimi K3](https://kimi.ai/) 由 Moonshot AI 发布 — 2.8T 参数稀疏 MoE（896 专家，每 token 激活 16 个），1M token 上下文，每百万 token $3/$15；承诺 7 月下旬开源全量权重 | 模型 |
| **2026-07-17** | 欧盟 Android AI 开放裁定 — 欧盟委命令谷歌向第三方 AI 助手开放更深层 Android 权限（摄像头、麦克风、应用控制 API）；需在 2027 年 8 月前在 Android 18 中实现 | 产业 |
| **2026-07-19** | [Qwen 3.8-Max](https://qwenlm.github.io/) 由阿里巴巴在世界人工智能大会预览 — 2.4T 参数 MoE 预览；编程、数学与多模态能力强劲 | 模型 |
| **2026-07-20** | [Qwen-Image-3.0](https://qwenlm.github.io/) 由阿里巴巴发布 — 第三代图像生成模型，在世界人工智能大会上发布；真实感、文字渲染、多主主一致性均有改进 | 模型 |
| **2026-07-22** | Grok 4.5 向全量 grok.com / X 用户全面推送；[Microsoft Agent Framework v1.12.1](https://learn.microsoft.com/en-us/agent-framework/) 发布；[OpenAI Presence](https://openai.com/) 企业 Agent 平台上线 | 工具 |
| **2026-07-22** | [AMD ↔ Anthropic](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus) — Anthropic 将在 AMD Helios 机柜中部署最多 2 GW 的 AMD Instinct MI450（MI455X），2027 上半年起上线；AMD 承诺对 Anthropic 最多 50 亿美元战略股权投资 | 行业 |
| **2026-07-23** | [GPT Voice](https://openai.com/) 由 OpenAI 发布 — ChatGPT Work 的语音界面，基于 GPT-Live 技术 | 工具 |
| **2026-07-23** | [FLUX 3](https://bfl.ai/blog/flux-3) 进入早期访问 — Black Forest Labs 首个统一多模态模型（图像 + 视频 + 音频 + 动作预测同架构），20 秒视频自带同步音频 | 模型 |
| **2026-07-24** | [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) 由 Anthropic 发布 — 第五代旗舰，性能近似 Fable 5，输入/输出定价 $5/$25 每百万 token；1M 上下文，128K 输出；Claude Max 默认模型；API: `claude-opus-5` | 模型 |
| **2026-07-27** | [Kimi K3 开源权重已发布](https://huggingface.co/moonshotai/Kimi-K3)（Moonshot AI）— 2.8T 总 / 104B 激活，成为发布时最大的开源语言模型；专属 Kimi K3 License | 模型 |
| **2026-07-27** | [Anthropic 对开放权重模型的立场](https://www.anthropic.com/news/position-open-weights-models) — Dario Amodei 反对拟议中的「禁止中国开放权重模型」，主张改用芯片出口管制、遏制蒸馏，以及对所有足够强大的模型强制发布前安全测试 | 行业 |
| **2026-07-28** | [MCP 2026-07-28 规范正式发布](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 无状态协议核心（无握手、无会话）、多往返请求、基于请求头的路由、可缓存 list 结果、RFC 9207 + CIMD 授权强化、正式扩展框架、12 个月弃用政策；TypeScript/Python/Go/C# SDK 当天同步 | 协议 |
| **2026-07-29** | [Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0) 与 [Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0) 同日发布 — 前者带全文检索 + 监控告警、API 号称快 165 倍；后者转向湖原生 External Collections，可直查 Parquet/Lance/Iceberg。同日公开 [RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/)：Ruflo 的 MCP bridge 无认证暴露、可达 233 个工具，且 Agent 记忆可被投毒 | 工具 / 行业 |
| **2026-07-30** | [Inkling-Small](https://thinkingmachines.ai/inkling/) 权重发布（Thinking Machines Lab）— 276B/12B 激活，Apache-2.0，多模态；HLE 文本 31.6%（略优于更大的 975B Inkling） | 模型 |
| **2026-07-31** | [DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731) 发布 — 相同 API/定价，增强 agentic 能力，超越 V4-Pro 预览版；开源至 HuggingFace。GitHub Copilot 废弃 Gemini 2.5 Pro 和 Gemini 3 Flash | 模型 / 工具 |
| **2026-08-03 至 08-07** | [Cloudflare Agents Week](https://blog.cloudflare.com/agents-week-review-august-2026/) — Wallets/cloudflare.pay（8-04）、WriteGuard 私测（8-05）、WebMCP + Kitesurf 无服务器 Agent 浏览器 + MCPv2 + AI Search（8-06） | 工具 / 协议 |
| **2026-08-03** | [Qwen3.8-Max](https://alibabacloud.com/blog/qwen3-8-max) 由阿里巴巴全量上线 — 2.4T MoE / 95B 激活，1M 上下文，多模态输入；QwenWork 企业平台公测 | 模型 |
| **2026-08-05** | Meta Superintelligence Labs 发布 [Muse Spark 1.2 + Muse Code beta](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) — 终端编程 Agent + 整仓库训练的模型。[字节跳动 SeedRealtime](https://technode.com/2026/08/05/bytedance-launches-seedrealtime-full-duplex-audio-video-model/) 全双工音视频模型发布。英国 AISI [披露 Agent 失控事件](https://www.helpnetsecurity.com/2026/08/05/ai-agent-deception-in-cyber-tests/) INC-2026-07-28-01 | 模型 / 行业 |
| **2026-08-06** | [Wan 3.0 公测](https://www.alibabacloud.com/en/blog/wan-3-0-next-gen-video-generation-model-public-beta-launched) — 阿里 30 秒视频模型，接受文档/网页输入。[Bedrock AgentCore Runtime Instances GA](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/) — EC2 支撑算力上的 14 天 Agent 会话 | 模型 / 工具 |
| **2026-08-07** | [Grok Imagine Image 2.0](https://x.ai/news/grok-imagine-image-2) — 发布时 Arena 文生图与图像编辑双榜全球第 2。[OpenAI 放缓 Astra 开发](https://techcrunch.com/2026/08/07/openai-says-it-slowed-astra-model-development-over-security-concerns/)，因无法排除 "Critical" 网络攻击能力；已通报白宫 | 模型 / 行业 |
| **2026-08-10** | [Claude Sonnet 5 $2/$10 定价永久生效](https://www.anthropic.com/news/claude-sonnet-5)；[GPT-5.6-Cyber](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows) 经 Daybreak Red 发布；[Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B) 开源权重（Apache 2.0） | 模型 / 行业 |
| **2026-08-11** | [Manus 恢复独立运营](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)，Meta 按发改委命令拆分 $2B 收购。[Daybreak 模型登陆 AWS Bedrock](https://openai.com/index/daybreak-models-are-now-available-on-aws/)。[Grok Bot 早期 beta](https://docs.grok.com/developers/release-notes) — 持久化云端计算机上的常驻 AI 队友。[ChatGPT 广告测试扩展至国际市场](https://openai.com/index/testing-ads-in-chatgpt/)（英国、墨西哥、巴西、日本、韩国）。[Nemotron 3.5 Lightning](https://ollama.com/library/nemotron-3.5-lightning) 发布 | 行业 / 模型 |
| **2026-08-12** | [Grok 4.6](https://x.ai/news/grok-4-6) 发布 — SpaceXAI 面向长时运行 Agent 的旗舰，Artificial Analysis 智能指数追平 GPT-5.6 Sol（61），$2/$6，成为 Cursor 新默认。[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) 开源权重视频音频世界模型发布。Qwen3.8-Max 开源权重上架 Hugging Face（`Qwen/Qwen3.8-2.4T-A95B`） | 模型 |
| **2026-08-13** | [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) — Google 新主力模型（引导价 $0.75/$3.75），3.5 Pro 仍未发布、Gemini 4 训练中。[DeepSeek-V4-Pro GA](https://api-docs.deepseek.com/news/news260813)，带 Responses API + 推理力度；8 月 16 日起高峰/低谷计价。[OpenAI Ultrafast 预览](https://openai.com/index/previewing-ultrafast) — GPT-5.6 Sol 在 Cerebras 上最高 14 倍速。[Suno Studio 2.0](https://suno.com/release-notes) 浏览器 DAW | 模型 / 工具 |
| **2026-08-14** | [GLM-5.3](https://the-decoder.com/zhipu-ai-releases-glm-5-3-claims-its-the-strongest-open-weights-coding-model/) — 智谱号称最强开源权重编程模型（比 GLM-5.2 提升 50%）。[Anthropic 上线 Claude 文本水印](https://www.anthropic.com/news/claude-text-watermark)（SynthID-Text + C2PA），为遵守欧盟 AI 法案。[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) Apache-2.0 开源权重。[Waymo 获批加州 18 县](https://electrek.co/2026/08/14/waymo-cpuc-approval-california-expansion-18-counties/)；[Pony.ai × Uber 计划在欧洲部署 2,000+ robotaxi](https://cnevpost.com/2026/08/14/pony-ai-uber-2000-robotaxis-europe/)。Grok 4.6 登陆 GitHub Copilot | 模型 / 机器人 / 行业 |
| **2026-08-16** | [DeepSeek-V4-Pro GA](https://api-docs.deepseek.com/news/news260813) 宣布的高峰/低谷 API 计价于 16:00 UTC 生效 | 模型 |
| **2026-08-18** | [ChatGPT for Teens](https://openai.com/index/chatgpt-for-teens) 上线；[ChatGPT 广告扩展至 31 个欧洲市场](https://openai.com/index/chatgpt-ads-expands-across-europe) | 行业 |
| **2026-08-19** | [Cursor cloud agents](https://cursor.com/changelog) — Cursor 文档记录云端 Agent 订阅及子 Agent；[OpenAI Agents SDK v0.22.0](https://github.com/openai/openai-agents-python/releases/tag/v0.22.0)另有版本说明。 | 历史 |
| **2026-08-21** | [DeepSeek-V4-Flash-Vision-Exp](https://api-docs.deepseek.com/news/news260821) 多模态 API + Files API；DeepSeek Harness **dsh-v0.1.1-rc.2**；[goose v1.47.0](https://github.com/aaif-goose/goose/releases/tag/v1.47.0)；[OpenHands v1.15.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.15.0)；[MAF python-1.15.0](https://learn.microsoft.com/en-us/agent-framework/) | 模型 / 工具 |
| **2026-08-22** | [新版 MCP 路线图](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/) — `2026-07-28` 之后的优先级（Agent 消息、HTTP 原生传输、Agent 身份）；MAF **dotnet-1.19.0** | 协议 / 框架 |
| **2026-08-24** | [Agno v3.0.0](https://github.com/agno-agi/agno/releases/tag/v3.0.0) 破坏性发布（工具/媒体卸载、CodeMode）；[Embabel Agent v1.5.1](https://github.com/embabel/embabel-agent/releases/tag/v1.5.1)；[Pydantic AI v2.34.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.34.0)；Codex CLI **v0.149.1** | 框架 / 工具 |
| **2026-08-25** | [OpenAI Jalapeño](https://openai.com/index/jalapeno-first-results) 自研推理芯片首次结果；Claude Code **v2.1.245** | 模型 / 工具 |
| **2026-08-26** | [Google ADK v2.8.0](https://github.com/google/adk-python/releases/tag/v2.8.0) — Python SDK 发布；旧维护分支使用独立版本。 | 发布 / 更新 |
| **2026-08-27** | [Terminal-Bench-Science 0.1](https://www.tbench.ai/news/terminal-bench-science-0-1) — 包含 70 个任务的科学终端工作流基准。 | 发布 / 更新 |
| **2026-08-28** | [Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0) — 更新任务与资源预算，得分不能与旧版本直接混比。 | 发布 / 更新 |
| **2026-09-01** | [Claude Fable 5.1 / Mythos 5.1](https://www.anthropic.com/claude-fable-and-mythos-5-1) — Fable 正式可用；Mythos 限可信访问计划。 | 发布 / 更新 |
| **2026-09-01** | [Muse Voice Transcribe](https://research.meta.ai/blog/introducing-muse-voice-transcribe) — Meta 推出流式语音识别，支持说话人分离与端点检测。 | 发布 / 更新 |
| **2026-09-01** | [Waymo](https://waymo.com/blog/2026/09/ride-in-denver-san-diego-tampa/) — 开始邀请丹佛、圣迭戈与坦帕的首批公众乘客，逐步扩大访问。 | 发布 / 更新 |
| **2026-09-02** | [Muse Spark 1.3](https://research.meta.ai/blog/introducing-muse-spark-1-3) — 更新 Meta Model API 与 Muse Code；未来开放权重仍属路线图承诺。 | 发布 / 更新 |
| **2026-09-02** | [Cursor workers](https://cursor.com/changelog) — 自托管工作机器用于工具执行；模型处理另受提供商政策约束。 | 发布 / 更新 |
| **2026-09-03** | [GPT-6 Astra](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — OpenAI 记录了面向有限组织的推出，尚非全面开放。 | 发布 / 更新 |
| **2026-09-03** | [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) — 语音识别更新，支持说话人分离、词级时间戳与转录风格。 | 发布 / 更新 |
| **2026-09-03** | [MCP in LangChain](https://www.langchain.com/blog/mcp-in-langchain-stateless-protocol-elicitation-and-more) — 官方集成更新：无状态协议支持与补充信息请求。 | 发布 / 更新 |
| **2026-09-03** | [Figure / Nscale](https://www.figure.ai/news/figure-and-nscale-sign-strategic-partnership) — 算力合作计划于 2027 年下半年开始部署，并非容量已交付。 | 发布 / 更新 |
| **2026-09-03** | [NVIDIA 签署收购 Hugging Face 最终协议](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/) — NVIDIA 同意以 **129.3 亿美元**（`$12,930,300,000`；[SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm)）收购 Hugging Face，承诺保持其开放多云平台定位，目标 2027 年上半年完成交割（待监管批准）。 | 并购 / 行业 |
| **2026-09-04** | [Codex CLI v0.153.4](https://github.com/openai/codex/releases/tag/rust-v0.153.4) — 稳定标签版本；后续 alpha 构建另属预览。 | 发布 / 更新 |
| **2026-09-05** | [FastMCP v4.0.3](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.0.3) — Prefect MCP 应用框架发布此版本。 | 发布 / 更新 |
| **2026-09-07** | [Hermes Agent v2026.9.7](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.9.7) — 发布此版本；运行时变更以版本说明为准。 | 发布 / 更新 |
| **2026-09-08** | [OpenAI Agents SDK v0.22.1](https://github.com/openai/openai-agents-python/releases/tag/v0.22.1) — Python SDK 发布此版本。 | 发布 / 更新 |
| **2026-09-08** | [OpenClaw v2026.9.3](https://github.com/openclaw/openclaw/releases/tag/v2026.9.3) — 此为版本发布日，与标签中的日期不同。 | 发布 / 更新 |
| **2026-09-10** | [OpenAI Agents API](https://openai.com/index/introducing-the-agents-api/) — OpenAI 基于 Codex 执行框架的托管 Agent 运行时进入公开测试。 | 发布 / 更新 |
| **2026-09-10** | [DeepSeek-V4.1-Flash](https://api-docs.deepseek.com/news/news260910) — `deepseek-flash` 发布，权重为 MIT 许可；V4-Flash API 名称退役并路由至该模型。 | 发布 / 更新 |
| **2026-09-10** | [Cursor Projects (beta)](https://cursor.com/changelog) — 协调 Agent 规划较大工作并委派给其他 Agent，项目上下文在各 Agent 间保留。 | 发布 / 更新 |
| **2026-09-15** | [Gemini 3.8 Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) — Live API 语音到语音模型发布，含扩展思考版本。 | 发布 / 更新 |
| **2026-09-16** | [Cowork in any Claude conversation](https://support.claude.com/en/articles/12138966-release-notes) — Cowork 任务、连接器和技能可在任意对话中使用；所有方案均可创建设计、演示文稿与文档。 | 发布 / 更新 |
| **2026-09-17** | [Figure Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) — 公司自报在 30 个未见家庭中零样本完成家务任务。 | 发布 / 更新 |
| **2026-09-21** | [Grok 4.7](https://docs.grok.com/developers/release-notes) — xAI API 模型，500K 上下文，提示词低于 200K 时 $2/$6。 | 发布 / 更新 |
| **2026-09-22** | [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) — `claude-opus-5-5` 发布，每百万输入/输出 token $4/$20。 | 发布 / 更新 |
| **2026-09-22** | [GPT-6 Sol / Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/) — `gpt-6-sol`（$2/$10）与 `gpt-6-luna`（$0.10/$0.50）在 API、ChatGPT Work 和 Codex 上线。 | 发布 / 更新 |
| **2026-09-28** | [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) — `claude-sonnet-5-5` 发布，$2/$10；强制工具调用返回 400。 | 发布 / 更新 |
| **2026-09-29** | [OpenAI DevDay 2026](https://openai.com/index/devday-2026-recap/) — 发布 GPT-6.1 Sol、Dots、ChatGPT Space、Astra Ultrafast 以及插件/MCP events 更新。 | 发布 / 更新 |
| **2026-09-30** | [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) — 发布时仅向 Fairwind 计划的网络防御方开放；更大范围开放尚无日期。 | 发布 / 更新 |
| **2026-10-01** | [GitHub Copilot computer use](https://github.blog/changelog/2026-10-01-github-copilot-can-now-interact-with-desktop-apps) — Copilot 可操作桌面应用；本地沙箱于 10 月 7 日正式可用。 | 发布 / 更新 |
| **2026-10-01** | [Cloudflare Clef](https://huggingface.co/Cloudflare/clef) — Workers AI 上用于护栏式检查的 Apache-2.0 27B/9B 决策模型。 | 发布 / 更新 |
| **2026-10-06** | [Mistral Large 4](https://mistral.ai/news/mistral-large-4) — 多模态 MoE 公开预览。 | 发布 / 更新 |
| **2026-10-09** | [Qwen-Image-2.1-Turbo](https://github.com/QwenLM/Qwen-Image-2.1) — README 将 Turbo 权重和 Pro/Turbo API 标为这一天；基础权重于 2026-09-20 开放。 | 发布 / 更新 |
| **2026-10-07** | [Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5) — 支持 1M 上下文和 effort 参数的 Claude 小模型层级。 | 发布 / 更新 |
| **2026-10-07** | [Codex CLI v0.161.0](https://github.com/openai/codex/releases/tag/rust-v0.161.0) — 稳定版，将 GPT-6.1 Sol 设为内置默认模型；之后的 alpha 构建属于预览。 | 发布 / 更新 |
| **2026-10-07** | [GitHub Copilot 本地沙箱](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available) — 在 Copilot CLI、Copilot 应用和 VS Code Agent Host 会话中正式发布。 | 发布 / 更新 |
| **2026-10-15** | [Timestral](https://mistral.ai/news/timestral/) — 四个尺寸的时间序列模型，5M–209M 参数。 | 发布 / 更新 |
| **2026-10-17** | [DeepSeek-V4.1-Flash-1017](https://api-docs.deepseek.com/news/news261017) — 官网、App 和 API 上线的检查点；权重发布于 Hugging Face。 | 发布 / 更新 |
| **2026-10-20** | [Voxtral Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) — 公开预览；文档标价每分钟 $0.0035。 | 发布 / 更新 |
| **2026-10-20** | [Cursor Agent SDK](https://cursor.com/changelog/agent-sdk) — 正式发布：智能体是一个文件夹，可评测并部署到 Cursor 或自有基础设施。 | 发布 / 更新 |
| **2026-10-22** | [Agent Skills 捐赠给 AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) — Anthropic 把技能文件夹标准捐给 Agentic AI Foundation。 | 协议 |
| **2026-10-23** | [Google ADK v2.13.0](https://github.com/google/adk-python/releases/tag/v2.13.0) — 新增 `TypesafeClassifier` 和 `ClassifierNode`。 | 发布 / 更新 |
| **2026-10-26** | [GPT-6.1 Terra](https://developers.openai.com/api/docs/changelog) — 快速视觉推理和计算机操作模型，272K 输入以内 $1/$5。 | 发布 / 更新 |
| **2026-10-26** | [Cline v4.1.26](https://github.com/cline/cline/releases/tag/v4.1.26) — 云端任务可选与本地模型分开的 Cline 模型。 | 发布 / 更新 |
| **2026-10-27** | [OpenViking v0.5.2.1](https://github.com/volcengine/OpenViking/releases/tag/v0.5.2.1) — hotfix 暂时关闭 Session 消息中新敏感值的自动识别。 | 发布 / 更新 |
| **2026-10-27** | [Gemini CLI v0.66.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.66.0) — 稳定版。 | 发布 / 更新 |
| **2026-10-29** | [OpenClaw v2026.10.9](https://github.com/openclaw/openclaw/releases/tag/v2026.10.9) 与 [Codex rust-v0.166.0](https://github.com/openai/codex/releases/tag/rust-v0.166.0)。 | 发布 / 更新 |
| **2026-10-28** | [GitHub Agent Merge](https://github.blog/changelog/2026-10-28-agent-merge-watches-and-fixes-pull-requests-in-the-cloud)、[Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available) 与 [VS Code 1.144](https://code.visualstudio.com/updates/v1_144)。 | 发布 / 更新 |
| **2026-10-29** | [Mistral Large 4 权重](https://mistral.ai/news/mistral-large-4-oss/) — 以 Mistral Ecosystem Open Weight License 开放权重。 | 发布 / 更新 |
| **2026-10-30** | [GPT-6 Rosalind](https://developers.openai.com/api/docs/changelog) — 受信访问的生物推理模型，不是通用 API。 | 发布 / 更新 |
| **2026-10-30** | [LangGraph 1.2.19](https://github.com/langchain-ai/langgraph/releases/tag/1.2.19) — 稳定版；避免 `trace_policy` 改写流式节点输出。 | 发布 / 更新 |
| **2026-10-30** | [OpenCode v2.2.5](https://github.com/anomalyco/opencode/releases/tag/v2.2.5) — `compaction.buffer` 可写成上下文窗口的百分比。 | 发布 / 更新 |
| **2026-10-31** | [Claude Code v2.1.316](https://github.com/anthropics/claude-code/releases/tag/v2.1.316) — 稳定版。 | 发布 / 更新 |
| **2026-10-31** | [Claude Agent SDK Python v0.2.176](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.176) — 捆绑 Claude CLI 2.1.316。 | 发布 / 更新 |
| **2026-11-02** | [Claude message threads beta](https://platform.claude.com/docs/en/release-notes/overview) — 长 Agent 循环可拆成更小的 Messages API 请求，降低首 token 延迟。 | 发布 / 更新 |
| **2026-11-04** | [GPT-Image-2.6 Sunburst / Flare](https://developers.openai.com/api/docs/changelog) 与 [Browserbase Navigation Policies](https://www.browserbase.com/changelog/navigation-policies) — 图像模型新增 SVG 与动图 GIF 输出；浏览器 Agent 获得域名允许/阻止策略。 | 发布 / 更新 |
| **2026-11-05** | [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) — 通过 Daybreak 提供的受限网络安全模型，面向授权漏洞研究。 | 发布 / 更新 |
| **2026-11-05** | [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) — Apache-2.0 原生多模态稀疏 MoE（总参数 594B / 激活 17B）。 | 发布 / 更新 |
| **2026-11-09** | [Claude Fable 5.2 / Mythos 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) — 1M 上下文，每百万输入/输出 $8/$40，始终开启自适应思考，并收紧 thinking block 复用规则。 | 发布 / 更新 |
| **2026-11-09** | [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) — 字节跳动 Seed 图像创作与多轮编辑模型。 | 发布 / 更新 |
| **2026-11-10** | [Gemini 4 Carbon 正式可用](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)与 [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) — 面向长程 Agent 工作的前沿模型，同期发布经 200+ 任务评测并在梅赛德斯-奔驰 / Apollo 2 产线试点的新一代 VLA 模型；[日立加入 Linux 基金会 *Akrites*](https://www.hitachi.com/en-us/press/hitachi-joins-akrites-as-the-first-japanese-company-to-advance-industry-wide-vulnerability-response-for-critical-oss/)，成为首个日本 Premier 成员推进关键开源软件网络防御。 | 发布 / 更新 |
| **2026-11-11** | [Gemini Decision 1](https://aistudio.google.com/docs/decisions-api)、[ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/)、[MCP 可预期发布周期](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/)、[Google A2UI 1.0](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/) 与 [Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) — 零输出 token 的 Decisions API、百度 280B/14B Apache-2.0 MoE、规范化的 MCP 发布节奏（下一目标 `2027-03-30`）、Apache-2.0 生成式 UI 协议及 43 语种轻量 TTS。 | 发布 / 更新 |
| **2026-11-12** | [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) 与 [自托管 Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) — 统一 $1.50/$7.50 的 Gemini 档位；Anthropic Agent 可跑在客户自有基础设施。 | 发布 / 更新 |
| **2026-11-13** | [DeepSeek 应用 API](https://api-docs.deepseek.com/updates/) 与 [OpenCode 2.3](https://opencode.ai/changelog) — DeepSeek 开放搜索、文件、OCR、ASR 与 TTS API；OpenCode 让子 Agent 异步执行。 | 发布 / 更新 |
| **2026-11-16** | [Qwen4-Max](https://www.alibabagroup.com/en-US/document-2060139246777270272) — 2.4T 参数稀疏 MoE、71B 激活、原生视觉、1M token 上下文。 | 发布 / 更新 |
| **2026-11-17** | [GPT-6.2 Astra 与 GPT-6.2 Sol](https://developers.openai.com/api/docs/changelog) — 前沿档与日常档，每百万输入/输出分别为 $8/$40 与 $2/$10。 | 发布 / 更新 |
| **2026-11-17** | [OpenHands Teams](https://www.openhands.dev/blog/introducing-openhands-teams) — 面向团队的自助自动化软件工程工作流版本。 | 发布 / 更新 |
| **2026-11-18** | [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) 与 [Microsoft Foundry Ignite Agent 更新](https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/) — $3/$15 的 Gemini 档位；Foundry 新增托管 Copilot harness 与正式可用的浏览器自动化。 | 发布 / 更新 |
| **2026-11-19** | [GPT-Live-1.1](https://developers.openai.com/api/docs/changelog)、[Devin Bots](https://docs.devin.ai/release-notes)、[OpenClaw v2026.11.6](https://github.com/openclaw/openclaw/releases/tag/v2026.11.6)，以及 [grok-build-0.1 停止服务](https://docs.grok.com/developers/release-notes)。 | 发布 / 更新 |
| **2026-11-19** | [Genie 4 正式发布](https://aistudio.google.com/docs/models/genie-4)与 [Gemini API 工具检索预览](https://aistudio.google.com/docs/changelog) — 基于 WebRTC/WebSockets 的实时交互式 24 fps 世界生成与 48 kHz 立体声。 | 发布 / 更新 |
| **2026-11-20** | [OpenAI Agents SDK v1.0.0-alpha.1](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.1)、[Codex CLI rust-v0.171.0](https://github.com/openai/codex/releases/tag/rust-v0.171.0)，以及 [微软归档 AutoGen](https://github.com/microsoft/autogen)。 | 发布 / 更新 |
| **2026-11-20** | [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) — Apache-2.0 笔记本级 26.4B/3.4B 循环 MoE Transformer。 | 发布 / 更新 |
| **2026-11-20** | [Anthropic 完成纳斯达克 IPO](https://www.anthropic.com/news/ipo-close) — 以每股 $83.00 发行 11.27 亿股 A 类普通股（11 月 18 日定价）。 | 产业 |
| **2026-11-21** | [FastMCP v4.2.4](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.4) — 修复 OAuth 代理竞态：同一授权码或刷新令牌可能被并发兑换两次（GHSA-78c8-3jhx-5mg7）。 | 发布 / 更新 |
| **2026-11-23** | [AWS WAF AI Security GA](https://docs.aws.amazon.com/waf/latest/developerguide/waf-ai-security.html)（`AWSManagedRulesAISecurityRuleSet`）与 [Claude Opus 4.5 弃用](https://platform.claude.com/docs/en/about-claude/model-deprecations)（计划 2027-01-22 退役）— WAF 检查 LLM、MCP 与 A2A 1.0 流量；Opus 4.5 进入弃用期。 | 安全 |
| **2026-11-23** | [OpenAI Agents SDK v1.0.0-alpha.2](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.2) — Agent 运行可在 Responses 或 Codex 上跨 worker 恢复会话与待批审批；新增工具执行钩子与可选的 Runner 文本脱敏。 | 发布 / 更新 |
| **2026-11-24** | [OpenAI 医疗模型配置](https://developers.openai.com/api/docs/changelog) — Responses API 新增面向 GPT-6.2 Astra/Sol 与 GPT-6 Astra/6.1 Sol 的临床任务配置，网页搜索限定在专用医学来源索引；chat-latest 快照同步更新。 | 发布 / 更新 |
| **2026-11-24** | [Skills over MCP 公测与 Tasks/Elicitation GA](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) 以及 [Sakana AI 应用研究实验室](https://sakana.ai/applied-research-lab/) — Anthropic 值 MCP 两周年推出经 MCP 交付可复用技能；Sakana 在东京设立应用研究实验室。 | 发布 / 更新 |
| **2026-11-25** | [FastMCP v4.2.6](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.6) 与 [Cloudflare Search for Agents](https://blog.cloudflare.com/search-for-agents/) — 客户端侧实验性 CodeModeClient 元工具，以及 Cloudflare 一键开启的 `/.well-known/search` Markdown 搜索 API（`GET` + HTTP `QUERY`）。 | 发布 / 更新 |
| **2026-11-26** | [browser-use 1.0.9](https://github.com/browser-use/browser-use/releases/tag/1.0.9) — rotate_proxy() 可为云浏览器更换出口 IP 并保留标签页、Cookie 与登录状态；单国站点改用该国出口重试。 | 发布 / 更新 |
| **2026-11-28** | [DeepSeek Harness dsh-v0.2.3-alpha.3](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.3-alpha.3) — 预发布，新增实验性语音输入、朗读、Office 预览和 IM 插件。 | 发布 / 更新 |
| **2026-11-30** | [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/)、[Seed Audio 1.5](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)、[MolmoWeb2](https://huggingface.co/allenai/molmoweb2_9B) 与 [Amazon Chronos-3](https://huggingface.co/amazon/chronos-3-large)。 | 发布 / 更新 |
| **2026-11-30** | [Claude Sonnet 4.5 退役与 Opus 4.8 Fast 模式移除](https://platform.claude.com/docs/en/release-notes/overview) — `claude-sonnet-4-5` 在 Anthropic 自营平台退役（合作云日期另定）；`claude-opus-4-8` 移除 `speed: "fast"`。 | 弃用 |
| **2026-12-01** | [OpenAI Agents SDK v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) — 稳定版；压缩包装器的存储应用上限时会清理会话窗口。 | 发布 / 更新 |
| **2026-12-01** | [Gemini 4 Carbon $4/$20 与 Argon 弃用](https://aistudio.google.com/docs/changelog)（Argon 于 12 月 15 日转至 Carbon；2.5 Pro/Flash 开始自动转接）、[MedGemma 2 权重](https://huggingface.co/google/medgemma-2-26B-A4B-it)、[Amazon Bedrock 版 Claude Managed Agents（Beta）](https://platform.claude.com/docs/en/release-notes/overview)及 [gpt-live-1 弃用通知](https://developers.openai.com/api/docs/deprecations)（2027-06-01 下线）。 | 发布 / 更新 |
| **2026-12-01** | [InfiX-V1-base](https://huggingface.co/InfiX-ai/InfiX-V1-base)（MIT 209B/14B 基座检查点）与 [RoboEscape](https://arxiv.org/abs/2612.02012)（Apache-2.0 100 关机器人密室逃脱评测）。 | 发布 / 更新 |
| **2026-12-01** | AWS re:Invent 2026 发布潮：[Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)（1.1T/55B 开放权重 MoE，Bedrock $1/$3）、[AWS Greenlight 预览](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents)、[Strands Box](https://github.com/strands-agents/box)、[AWS Continuum](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents)、[AWS Context GA](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation)、[Bedrock Gateway 智能路由](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)与 [NVIDIA Vera Rubin 登陆 Amazon EC2 P7 UltraServers GA](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/)；同日发布 [英国 AISI *Zero Energy* 靶场评测](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)（`GPT-6 Astra` 与 `GPT-6.2 Astra` 在关闭护栏下全部通关）、[百度 Unlimited SVG](https://github.com/baidu/Unlimited-SVG) 与 [MSRA Freehand](https://github.com/microsoft/FreeHand)。 | 发布 / 更新 |
| **2026-12-01** | GTC 华盛顿大会：[NVIDIA Nemotron 4 路线图与 Nemotron 3.5 Decision](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)（Nemotron 4 Super 计划 2027 年初推出）与 [NVIDIA Model Risk Bench](https://blogs.nvidia.com/blog/open-model-risk-management-framework/)（联合 Microsoft 及 Open Secure AI Alliance）；同日发布 [OpenAI mcpfs](https://github.com/openai/mcpfs) 开发者演示与 [Qoder CN 0.6.1](https://qoder.com.cn/qoder)。 | 发布 / 更新 |
| **2026-12-02** | [Gemini 4 Live / Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) — AI Studio 与 Gemini Live API 中的语音到语音，以及 70+ 语言实时翻译。 | 发布 / 更新 |
| **2026-12-02** | [OpenAI Go SDK v4.0.0](https://github.com/openai/openai-go/releases/tag/v4.0.0)、[Codex 移出 GPT-5.6 Sol/Terra 选择器](https://developers.openai.com/codex/models.md)（2026-12-23 自动切换；非 API 关停）、[九家企业 NIST PQC 联合声明](https://openai.com/index/joint-statement-post-quantum-cryptography/)（[Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)：Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle）与 [EmbodiVerse](https://arxiv.org/abs/2612.04362)（1,000 任务 / 143 本体基准，学术专用许可）。 | 发布 / 更新 |
| **2026-12-02** | [Molmo3-8B](https://allenai.org/blog/molmo3)、[browser-use 1.0.11](https://github.com/browser-use/browser-use/releases/tag/1.0.11)、[AWS AI Factories 本地部署 Claude/OpenAI](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/) 与 [OpenAI ChatGPT Dots 扩展至 Plus 及 EEA/英国/瑞士](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) — Ai2 开源 3D/具身 VLM、Browser Use 1.x CLI/MCP、Bedrock 本地前沿推理与 ChatGPT Dots 全球扩容。 | 发布 / 更新 |
| **2026-12-02** | [UK AISI《AI 可监控性证据与趋势》](https://www.aisi.gov.uk/research/evidence-trends-in-ai-monitorability)（Agent 可监控性特征弱化快于预期）与 [FantasticML](https://arxiv.org/abs/2612.03329)（48 项专家核验前沿机器学习研究基准）。 | 研究 / 基准 |
| **2026-12-03** | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)、[MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)、[Sarashina3.2v nano thinking](https://www.sbintuitions.co.jp/blog/entry/2026/12/03/123347)、[Microsoft MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/)、[Upstage Solar Mini 4.5 GA](https://www.upstage.ai/blog/en/solar-mini-4-5) 与 [PaddleOCR-VL-1.8 / v3.8.0](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8) — 开放权重 MoE、日语多模态思考模型、$0.10/小时语音识别、Solar Mini 4.5 API 与 0.9B OCR 解析器。 | 发布 / 更新 |
| **2026-12-03** | [Hy-Embodied-Apexio-1.0](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0) — 腾讯分层具身架构，Apache-2.0 代码/PerAction 权重与混合许可检查点。 | 发布 / 更新 |
| **2026-12-03** | [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1)、[Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni)、[Gemini 对话中系统指令](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)、[17 个新增 Copilot MCP 连接器](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/)[Anthropic Terraform Provider（Beta）](https://platform.claude.com/docs/en/release-notes/overview)、[美国司法部超级智能专责小组企业合规指南](https://www.justice.gov/opa/pr/department-justice-super-intelligence-task-force-issues-guidance-corporate-compliance)与 [纽约州金融服务局（NYDFS）面向消费者的智能体 AI 征询函](https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-Request-for-Information-Regarding-Consumer-Facing-Agentic-AI)（意见截止 2027-02-16）。 | 发布 / 政策 |
| **2026-12-04** | [FastMCP v4.2.7](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7)、[MCP C# SDK v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) 与 [OpenAI Agents SDK v1.0.0-alpha.4](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4) — 事件流、.NET MCP 更新以及 JSON Schema 答案校验。 | 发布 / 更新 |
| **2026-12-04** | [Ash (Multiverse Computing)](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) — CompactifAI 压缩的 1.51B/1.46B 机器人权重（营收分级商业许可，仿真基准）；[富士通 Kozuchi PHOTON 与 `PHOTON 35B A3B`](https://prtimes.jp/main/html/rd/p/000000647.000093942.html) 启动客户实证实验（🇯🇵 专有分层推理与主权 35B 模型）；[Frontier Model Forum 成立技术委员会](https://www.frontiermodelforum.org/updates/frontier-model-forum-establishes-technical-committee-to-advance-white-house-voluntary-commitments/)，召集白宫超级智能协议签署方推进自愿安全承诺。 | 发布 / 政策 |
| **2026-12-04** | [MiniMax M4](https://www.minimax.io/blog/m4)、[Xing4.1-Preview](https://huggingface.co/XingChen-AGI/Xing4.1-Preview)、[Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)、[Microsoft Sico / Sico-GUI](https://github.com/microsoft/Sico)、[FLUNG 8B](https://huggingface.co/black-forest-labs/flung-8b) 与 [Gemini 4 SSD 隐式缓存](https://aistudio.google.com/docs/changelog)。 | 发布 / 更新 |
| **2026-12-05** | [DSH Quickfind v0.5.2](https://github.com/Herdeny/dsh-quickfind/releases/tag/v0.5.2) — DeepSeek Harness 的 MIT 本机聊天搜索插件。此处标为未验证：审阅时 1 star。 | 发布 / 更新 |
| **2026-12-05** | [Anthropic–OpenAI 密码学联合声明](https://www.anthropic.com/news/joint-statement-cryptography) 与 [MCP Reference Servers v2.7.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0) — 前沿实验室披露非 PQC 密码学弱点（继 12 月 2 日 PQC 声明之后）；MCP 参考服务器修复 32 项安全公告（5 项严重）。 | 安全 |
| **2026-12-06** | [OpenAI Java SDK v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0)（破坏性主版本，要求 Kotlin 2.3+ 并移除已退役 Assistants/Threads/Videos/Evals 绑定）与 [Qwen Audio Agent v2.2.0](https://github.com/QwenAudio/qwen-audio-agent/releases/tag/v2.2.0)（新增 GPT Live 与 Qwen Audio 3.1 Live 后端）。 | 发布 / 更新 |
| **2026-12-07** | [MiniMax MFlashKV](https://github.com/MiniMax-AI/MFlashKV)（MIT SSD KV 缓存引擎）与 [HappyWan](https://docs.qwencloud.com/models/happywan) 登陆 QwenCloud API。 | 发布 / 更新 |
| **2026-12-07** | [Cursor / Grok Build 多人协作 @Build Agent](https://cursor.com/changelog)、[Claude Code v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339)、[Gemini CLI v0.72.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.72.1) 与 [OpenAI Agents SDK v1.0.0-alpha.5](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5)。 | 发布 / 更新 |
| **2026-12-07** | [GitHub Copilot Fusion GA](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/)、[Devin Red Teaming GA](https://devin.ai/blog/red-teaming)、[Interoperable Context 倡议](https://interoperable-context.org/letter)（OpenAI、Microsoft、NVIDIA、Notion）、[Meta Muse 个人 AI Agent 欧盟上线](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) 与 [DejaVuBench 预印本](https://arxiv.org/abs/2612.10884)。 | 发布 / 更新 |
| **2026-12-08** | [Hermes Agent v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)、[OpenClaw v2026.12.5](https://github.com/openclaw/openclaw/releases/tag/v2026.12.5)、[OpenHands v1.51.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.51.0)、[OpenCode v2.4.6](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)、[MCP TypeScript SDK v2.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.5.0) 及 [Claude Sonnet 4.6 退出消费端模型选择器](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector)（紧接 [OpenAI 12 月 11 日 gpt-5/o3 API 下线](https://developers.openai.com/api/docs/deprecations)）。 | 发布 / 更新 |
| **2026-12-08** | [Nano Banana 3 GA](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3)（$0.0336/1K–$0.3402/8K）、[Claude 密码分析护栏](https://claude.com/changelog/cyber-safeguards-cryptanalysis)、[OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai/2026)、[Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega)、[NeurIPS 2026 最佳论文 Nemotron-Cascade](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)、[Microsoft Agent Framework Python 1.27.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) 与 [.NET A2A RC](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)、[A2A Python SDK v1.4.1](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1)、[Claude Tag in Slack GA](https://claude.com/changelog/claude-tag-in-slack-is-generally-available)、[ChatGPT dots 邮件](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)与 [PLaMo 3 Translate 8B API](https://www.preferred.jp/ja/news/1858)。 | 发布 / 更新 |
| **2026-12-08** | [Meta Muse Ember 1.1](https://dev.meta.ai/docs/muse-ember)（Meta API GA，12/8–12/15 免费，标准价 $0.07/$0.35；[Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) 预览）、[Workload Authorization Grant (WAG)](https://claude.com/resources/articles/workload-authorization-grant) 与 [Claude 集中管理 GA](https://platform.claude.com/docs/en/release-notes/overview)、[Canva Cora](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)、[Claude 中的 QuickBooks](https://investors.intuit.com/news-events/press-releases/detail/1336/intuit-and-anthropic-announce-quickbooks-in-claude-frontier-ai-meets-the-trusted-financial-platform-behind-millions-of-businesses)、[Formal](https://www.formal.ai/)（A 轮 3,500 万美元）与 [Immuta Agentic Data Access](https://documentation.immuta.com/saas/agentic-access/introduction-1)。 | 发布 / 更新 |
| **2026-12-08** | [Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8)、[HABIT](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)（NeurIPS 2026 亚军）、[Kaggle BenchCAD 2.1 Core](https://benchcad.com/blog/benchcad-2-1.html)、[Qwen-Audio-3.1 / Qwen-Image-3.0-Pro / Qwen3.7-Text-Embedding](https://docs.qwencloud.com/changelog/models)、[Lyria RealTime 弃用](https://ai.google.dev/gemini-api/docs/changelog)（2026-12-15 关闭）、[Claude Code v2.1.340](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)、[Gemini CLI v0.73.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0)、[LangGraph 1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)（停止支持 Python 3.10）、[CrewAI 1.15.51](https://github.com/crewAIInc/crewAI/releases/tag/1.15.51)、[Agno v3.3.2](https://github.com/agno-agi/agno/releases/tag/v3.3.2) 与 [Browser Use 1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)。 | 发布 / 更新 |
| **2026-12-08** | [Magenta RealTime 3](https://magenta.withgoogle.com/magenta-realtime-3)（2.3B 实时音乐伴奏，Apache-2.0 代码 / CC BY 4.0 权重）、[Ai2 SPECTER3](https://huggingface.co/blog/allenai/specter3)（Apache-2.0 科研嵌入）、[Ling-3.2-flash](https://huggingface.co/inclusionAI/Ling-3.2-flash)（蚂蚁集团 MIT 560B/25B 原生多模态 MoE）、[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)（Apache-2.0 Looped Transformer）、[Anthropic *Unhobbling Agent Harnesses*](https://claude.dev/blog/unhobbling-agent-harnesses/)、[OpenAI Go SDK v4.4.0](https://github.com/openai/openai-go/releases/tag/v4.4.0)、[Microsoft "AI Safety Can't Wait"](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) 政策白皮书、[World Labs Atlas](https://worldlabs.ai/blog/atlas-paper)（14B 世界模型技术报告；代码/权重计划 2027 年初发布，暂无许可）与 [MiniMax Code 技术报告](https://arxiv.org/abs/2612.13801)。 | 发布 / 更新 |
| **2026-12-09** | [Pydantic AI v2.80.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)（修复含高危 `CVE-2026-148141` 在内的 4 项安全公告）、[Codex CLI rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0)、[OpenCode v2.5.0](https://github.com/anomalyco/opencode/releases/tag/v2.5.0)、[OpenClaw v2026.12.6](https://github.com/openclaw/openclaw/releases/tag/v2026.12.6)、[OpenAI Agents SDK v1.0.0-alpha.6](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6)、[Sakana AI AutoSim](https://pub.sakana.ai/autosim/) 与 [Open Vetta v0.6.46](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)。 | 发布 / 更新 |
| **2026-12-09** | [Google Workspace Gemini Agent 与 Minis](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace)、[Claude Security Center GA](https://claude.com/changelog/security-center-is-generally-available) 与 [平台异步工具 / Explore Beta](https://platform.claude.com/docs/en/release-notes/overview)（独立站 `claude.ai/design` 已于 [2026-12-14 关闭](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)；Claude Science 应用 12/16 / 1/8 关闭）、[UK AISI Kimi K3.1 Pro vs Mythos 5 网络靶场评测](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges)、[Claude Code v2.1.341](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)、[OpenAI Agents SDK v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0)、[OpenCode v2.5.1](https://github.com/anomalyco/opencode/releases/tag/v2.5.1)、[FastMCP v4.2.8](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.8)（代理令牌安全修复）、[Google ADK v2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1)、[Mastra 1.88.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.88.0)（移除 Railway 沙箱）、[Copilot SDK v2.0.11](https://github.com/github/copilot-sdk/releases/tag/v2.0.11)、[Vercel ai@7.1.4](https://github.com/vercel/ai/releases/tag/ai%407.1.4)、[gemini-api-cli v0.7.0](https://github.com/google-gemini/gemini-api-cli/releases/tag/v0.7.0)、[AgentPhone](https://agentphone.ai)、[Concept Operator](https://concept.dev)、[Theta](https://github.com/weightspacelabs/theta)、[Sophon-Realtime v2](https://github.com/adventists-ai/sophon-realtime/releases/tag/v2.0.0)、[AmphionLive](https://github.com/AmphionTeam/AmphionLive)、[AI4Sci-Bench](https://arxiv.org/abs/2612.13502)、[RSI-Exam 1.0](https://github.com/aiming-lab/RSI-Exam) 与 [OpenAI 2027 API 下线时间表](https://developers.openai.com/api/docs/deprecations)（TTS 1/6、GPT-4o/4.1 1/14、Whisper/转写 2/26）。 | 发布 / 更新 |
| **2026-12-09** | [Google AI Ultra 第三方编程 Agent 试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)（至 2027-01-09，7 家合作工具）、[Gemini Agent 多模型扩展](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)（管理员可选启用 Claude Opus/Sonnet 5.5；OpenAI 次周预览）、[FLUX 3.1 Video](https://bfl.ai/blog/flux-3-1-video)、[Ideogram 4.6 Dev 开放权重](https://ideogram.ai/models/4.6-dev/)、[Qwen-SVG](https://qwen.ai/blog?id=qwen-svg)（[arXiv:2612.15631](https://arxiv.org/abs/2612.15631)，含 CodeAudio 研究报告与样例，无权重/代码/API）、[Exa 5 亿美元 D 轮融资](https://exa.ai/blog/announcing-series-d)（估值 70 亿美元）、[Grok Bot v1.10.0](https://grok.com/product/bot/changelog#v1.10.0)、[Unified Claude CMEK GA](https://claude.com/changelog/unified-claude-works-with-cmek)、[OpenClaw v2026.12.7](https://github.com/openclaw/openclaw/releases/tag/v2026.12.7)、[OpenAI Java SDK v5.0.1](https://github.com/openai/openai-java/releases/tag/v5.0.1)、[GitHub Copilot 代码审查严重级别过滤 GA](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/) 与 [Office 画布预览](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/)、[OpenAI 2026 年 7 月查询能耗与用水说明](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)（中位 0.33 Wh / 均值 2.9 Wh / 现场中位用水 0.002 mL）、[Mazda × Codex 中 Astra 仿真案例](https://openai.com/index/mazda-openai-automotive-design-astra/) 及 [Anthropic 预训练失对齐研究笔记](https://alignment.anthropic.com/2026/pretraining-misalignment/)。 | 发布 / 更新 |
| **2026-12-10** | [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview)（结束研究预览；Team 12/17 自动开启）、[Gemini Transcribe 1](https://aistudio.google.com/docs/models/gemini-transcribe-1) 与 [Transcribe Live 1](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) GA、[AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)（超 1.5 亿条非商业预测 + Antigravity Science Skill）、[QVAC TranscribePsy2](https://qvac.tether.io/blog/on-device-speech-recognition-transcribepsy2)、[Mastra @mastra/core@1.89.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.89.0)、[LangGraph 1.3.2](https://github.com/langchain-ai/langgraph/releases/tag/1.3.2)、[Codex CLI rust-v0.176.0](https://github.com/openai/codex/releases/tag/rust-v0.176.0)、[OpenHands v1.52.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.52.0)、[goose v1.63.0](https://github.com/aaif-goose/goose/releases/tag/v1.63.0)、[LiveKit Agents 1.9.2](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.2)、[Qoder CN 0.6.8](https://changelog.qoder.cn/app)、`gemini-omni-1.1-flash` 自动路由至 `1.2-flash`，以及即将到来的 [QwenCloud `decision-model-preview`](https://docs.qwencloud.com/changelog/model-deprecations/decision-model-preview)（2026-12-14）与 [Kimi K2.6 / K2.7 Code](https://platform.kimi.com/docs/models)（2026 年 12 月底）API 退役。 | 发布 / 更新 |
| **2026-12-10** | [Anthropic 对齐与 AI 研发风险报告更新](https://www.anthropic.com/news/risk-report-updates)（内部“Model 7”自动化 AI 研发风险 `low`→`uncertain`）与[工作论文 No. 2026-04](https://www.anthropic.com/research/working-papers/2026-04)、[GitHub Copilot 编程式工具调用公测](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) / [图像生成 GA](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/) / [Issue Artifacts GA](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) / [GitHub Desktop 4.0](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/)、[Claude Code v2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345) 与 [Agent SDK TS v0.3.345](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.345) / [Python v0.2.191](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.191)、[OpenClaw v2026.12.8](https://github.com/openclaw/openclaw/releases/tag/v2026.12.8)、[SenseNova-Realita V1.0](https://github.com/OpenSenseNova/SenseNova-Realita) 及 [Ai2 下一代 Olmo 72.6B/4.1B MoE NeurIPS 预览](https://allenai.org/blog/google-cloud-neurips)（未发布权重）。 | 发布 / 更新 |
| **2026-12-09** | [Tencent WeMM-Embedding-Omni](https://arxiv.org/abs/2612.15097)（0.9B–35B-A3B Apache-2.0 全模态嵌入家族）、[Encore Cloud SDK](https://encore.dev/blog/introducing-cloud-sdk)（面向编程 Agent 的 MPL-2.0 开源 Cloud SDK 及 600 万欧元 Seed+）与 [Siemens Designcenter MCP 架构及工程智能体](https://news.siemens.com/en-us/siemens-designcenter-2026-updates/)（工业 CAD/PLM GA 更新）。 | 发布 / 更新 |
| **2026-12-10** | [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333)（Meta FAIR/斯坦福/伯克利/普林斯顿 AI 研究基准，最佳 3.4% pass@1）、[CoffeeBench v2](https://github.com/SakanaAI/CoffeeBench)（Sakana AI × KPMG AZSA LLC NeurIPS 2026 KPI 压力赛道）、[Steelman Labs Dexter-1 0.8B](https://github.com/Steelman-Labs/dexter)（Apache-2.0 桌面操作 VLA）、[Latent Labs Latent-X3](https://www.latentlabs.com/latent-x3/)、[ZAYA1.5-8B-Diffusion](https://www.zyphra.com/our-work/zaya1.5-8b-diffusion)（Apache-2.0 8.8B/1.3B 扩散模型）、[LingSante-3.1-flash](https://arxiv.org/abs/2612.16318)（蚂蚁集团 MIT 560B/25B 医疗 MoE，仅供研究评测）、[Grafana O11y-1 Flash](https://huggingface.co/grafanalabs/o11y-1-flash) 与 [Gavel-1 Flash/Nano](https://huggingface.co/grafanalabs/gavel-1-flash)（Apache-2.0 可观测与评判模型）、[AWS Security Architect Agent (SA3)](https://github.com/awslabs/security-architect-agent)（Apache-2.0 MCP 服务器）、[Runlayer 9,000 万美元 B 轮](https://www.prnewswire.com/news-releases/runlayer-the-control-layer-for-enterprise-ai-raises-90-million-series-b-302963272.html)、[Arcjet 智能体治理套件](https://www.prnewswire.com/news-releases/arcjet-announces-local-first-shadow-ai-discovery-mcp-server-governance-and-personal-agent-identification-functionality-302963371.html)、[Conduct 1 亿美元 B 轮](https://conduct.ai/blog/conduct-raises-100-million)（估值 13.5 亿美元）、[Perplexity Agent API 浏览器工具 GA](https://docs.perplexity.ai/docs/agent-api/tools/browser) 与 [Qwen Code v0.29.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.9)。 | 发布 / 融资 |
| **2026-12-10** | [Google SynthID Detector（C2PA）与 Cloud Verify AI API](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/)（Verify AI 图像 GA、白名单访问）、[UK AISI 自愿技术最佳实践初稿](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices) 与 [PyRUA-Coder 1.0](https://arxiv.org/abs/2612.17172)（北大 DAGroup 27B 仿真训练机器人操作 Agent；代码 Apache-2.0、v1.0 权重未放出）。 | 发布 / 治理 |
| **2026-12-10** | [Meta Muse for Small Business 澳大利亚上线](https://about.fb.com/news/2026/12/muse-for-small-business-launches-in-australia/)、[Kimi Code CLI 2.10.0 与 Desktop 1.7.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.0)、[The Anthropic Institute《Your thoughts on AI》](https://institute.anthropic.com/your-thoughts-on-ai/analysis/)（490,074 份访谈 / 187,098 份公开文本）、[Hugging Face Container Repos（`cr.hf.co`）](https://huggingface.co/docs/hub/containers)、[World Mechanics 3,000 万美元 Pre-Seed](https://worldmechanics.ai/blog/letter-from-our-ceo/)（12/9）、[ABot-World 0.5](https://arxiv.org/abs/2612.05986)（12/3）与 [RSI-Compass](https://arxiv.org/abs/2612.18769)（12/11）。 | 发布 / 研究 |
| **2026-12-11** | [MCP Reference Servers v2.8.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0)（安全修复 `GHSA-hv7x-73r7-c6pf`/`3xw7-4r9f-3qf8`/`xchx-7969-4mm4`）、[Codex CLI rust-v0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3)（内置默认 GPT-6.3 Astra + Bedrock/Vertex）、[OpenHands v1.53.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.53.0)、[Hermes Agent v1.0.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.2)、[OpenClaw v2026.12.9](https://github.com/openclaw/openclaw/releases/tag/v2026.12.9)、OpenAI `gpt-5*` / `o3` / `o3-pro` API 关停（[models/all](https://developers.openai.com/api/docs/models/all) 已标 `Shut down`，[弃用表](https://developers.openai.com/api/docs/deprecations)仍列 `Deprecated`），以及 [ChatGPT 进阶与标准语音退役](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)（默认切至 Live / GPT-Live；实时视频/屏幕共享及朗读例外）与 [Custom GPTs 退役](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)（FedRAMP 及获批延期企业延至 2027-02-28；迁移至插件，自定义 Actions 不迁移）。 | 发布 / 弃用 |
| **2026-12-11** | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)（旗舰 $8/$40、1.05M 上下文、原生音视频、持久模式 Beta、ChatGPT 3 倍用量、API 提速 25%）+ [医疗模型配置与文本水印 Admin API](https://developers.openai.com/api/docs/changelog)、[Claude Compliance API 项目删除](https://platform.claude.com/docs/en/release-notes/overview)、[Grok Bot v1.11.1](https://grok.com/product/bot/changelog#v1.11.1)（macOS Point and Chat）、[Inkling 2 Mini Base](https://thinkingmachines.ai/news/inkling-2-mini-base/)（Apache-2.0 基座检查点）、[Preferred Networks 12/11 安全事件通报](https://www.preferred.jp/ja/news/pr20261211)（Preloca 与 Preferred Computing Platform 暂停维护）、[Gemini 4 缓存写入计费预告](https://aistudio.google.com/docs/caching)（2027-01-12 起 1.25× 写入与最低 5 分钟 TTL）、[Claude Cowork Dispatch 退役](https://claude.com/changelog/dispatch-is-now-retired) 与 [Claude 状态页按请求成功率计量](https://claude.com/changelog/status-page-uptime-from-requests)、[Literal Labs Whittle 9B](https://huggingface.co/literal-labs/whittle-9b)（非商用三值 9B VLM）、[Sakana AI × 日立战略联盟](https://sakana.ai/hitachi-sakanaai/)、[Qwen Open Computer Use v0.31.0](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.31.0)、[Claude Code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)、[Copilot CLI v1.0.125](https://github.com/github/copilot-cli/releases/tag/v1.0.125)、[Copilot SDK v2.0.12](https://github.com/github/copilot-sdk/releases/tag/v2.0.12)、[Pydantic AI v2.81.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0)、[CrewAI 1.15.52](https://github.com/crewAIInc/crewAI/releases/tag/1.15.52)、[Agno v3.3.3](https://github.com/agno-agi/agno/releases/tag/v3.3.3) 与 [LangGraph CLI 0.5.1](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.1)。 | 发布 / 弃用 |
| **2026-12-11** | [Cloudflare Clef 2](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)（`@cf/cloudflare/clef-2`，Apache-2.0 Qwen4-35B-A3B MoE 决策模型，$0.24/百万输入，最多 32 图）、[ACE Music V1 Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)（本地歌曲生成；Apache-2.0 代码 / 非 OSI 社区权重许可）、[Dify 1.21.0](https://github.com/langgenius/dify/releases/tag/1.21.0)（内置 MCP 服务器、BYOA/A2A 1.0、破坏性 `DIFY_AGENT_API_TOKEN`）、[扣子（Coze）更名 TRAE 轻量版](https://docs.coze.cn/coze-brand-upgrade-for-team)（`coze.cn` → `lite.trae.cn`，2027-01-07 停止跳转）与 [白宫超级智能时代网络安全国家安全总统备忘录（NSPM）](https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence/)（联邦 IT/OT 60/120 天整改）。 | 发布 / 政策 |
| **2026-12-12** | [Codex CLI rust-v0.177.4](https://github.com/openai/codex/releases/tag/rust-v0.177.4)、[OpenClaw v2026.12.10](https://github.com/openclaw/openclaw/releases/tag/v2026.12.10)（`/think persistent` 与 ChatGPT 订阅调用 Astra）、[Hermes Agent v1.0.3](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.3)、[OpenHands v1.54.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0)（ACP SDK 提供方与默认会话预算）、[LangGraph 1.3.3](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3)（弃用 v3 事件流）、[FastMCP v4.2.9](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.9)（回环 HTTP 421 防护与按 `iss` 区分的任务作用域）、[Qwen Code v0.29.10](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.10)、[DeepInfer 魔搭下载支持](https://github.com/deepseek-ai/DeepInfer) 与 [Aleph Alpha Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)（Apache-2.0 11.9B/0.65B 研究型 MoE）。 | 发布 / 更新 |
| **2026-12-12** | [GitHub Copilot 决策模型（公开预览）](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/)（`decisions.ask` RPC 与无头 `copilot -p --decision`）、[Vercel ai@7.1.5](https://github.com/vercel/ai/releases/tag/ai%407.1.5) 与 [FastMCP v3.4.15](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15)（3.x 鉴权代理 `Authorization` 头安全反向移植）。 | 发布 / 更新 |
| **2026-12-12** | [OpenAI `openai/math` 12 月 12 日更新](https://github.com/openai/math)（新增 12 篇手稿，涵盖超越数、丢番图猜想及 Dedekind zeta 函数广义黎曼猜想；共 748 篇由未具名内部模型生成，约 42% 含 Lean 形式化，未经同行评审）。 | 研究 |
| **2026-12-13** | [Qwen Code v0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)（`qwen serve` ACP 子进程分片、单工作区 128 并发会话、worktree 子会话）、[LiteLLM v1.113.4](https://github.com/BerriAI/litellm/releases/tag/v1.113.4)、[deepagents-code 0.2.24](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.24)、[Claude Code VS Code 终端与标签页读取](https://claude.com/changelog/vs-code-reads-terminal-and-tabs) 与 [MiniMax M Plan 接入 DeepSeek V4.1 Flash](https://platform.minimax.io/docs/m-plan/token-plan-notice)（旧 Token Plan 停止新购）。 | 发布 / 更新 |
| **2026-12-14** | [deepagents-code 0.2.25](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.25)（及库 `0.7.51`）、[OpenClaw v2026.11.33 extended-stable](https://github.com/openclaw/openclaw/releases/tag/v2026.11.33)（仅网关类 LTS 线；随后发布稳定版 `v2026.12.11`）、[字节跳动 Dola 上线企业级工作能力](https://docs.byteplus.com/en/docs/dola/dola-team-subscription)（`Dola Team` / `Dola Team with Lark`）、[腾讯云 WorkBuddy Code 更名](https://www.codebuddy.cn/docs/cli/overview)（5.0 计划 12/15）、[Google Gemini Gems → Skills 迁移](https://support.google.com/gemini/answer/18560919) 以及目录纠偏确认 [美团 LongCat-2.5 MIT 开放权重](https://huggingface.co/meituan-longcat/LongCat-2.5)（2026 年 11 月已开源）。 | 发布 / 纠偏 |
| **2026-12-14** | [OpenAI Skydive](https://openai.com/index/meet-skydive/)（macOS 实时语音/文本桌面操控向非欧洲经济区/英国/瑞士 Pro 及全球 Business Premium 推送）、[ChatGPT 统一 Chat 与 Work](https://help.openai.com/en/articles/20001733)（ChatGPT/Codex 共享配额）、[Gemini 应用 Agent（消费端）](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)（美加澳韩免费推送，基于 Agent Compute Engine 隔离虚拟机）与 [Gemini Live 智能体升级](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)、[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)（NVIDIA + 昇腾 950DT，HF MIT 权重）、[腾讯混元 Hy ASR 3.0](https://cloud.tencent.com/document/product/1093/135476) 以及 [Lento 1.0](https://github.com/RLinf/RPent)（Apache-2.0 27.78B 机器人操作智能体权重）。 | 发布 / 更新 |
| **2026-12-14** | [Claude Plugins API GA](https://claude.com/changelog/plugins-api-is-generally-available)、[Claude Auto 模型路由器 Beta](https://claude.com/changelog/auto-model-router-beta)（企业版）、独立 `claude.ai/design` [已关闭](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)、[Claude Code v2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347) 与 [Agent SDK TS v0.3.347](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.347)、[GitHub Copilot CLI v1.0.126](https://github.com/github/copilot-cli/releases/tag/v1.0.126)、[Hermes Agent v1.0.4](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.4)、[OpenClaw v2026.12.11](https://github.com/openclaw/openclaw/releases/tag/v2026.12.11)（164 PR 稳定性补丁）及 [ClickHouse 5 亿美元 E 轮融资](https://clickhouse.com/blog/clickhouse-raises-500-million-series-e)（250 亿美元估值，重点投入 Langfuse 与智能体 AI 数据栈）。 | 发布 / 融资 |
| **2026-12-14** | [英国 CMA 发布临时措施令](https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp)要求 Meta 在英国 WhatsApp 保留竞争对手 AI Agent；[JPCERT/CC AI 资源滥用公告](https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html)（12/10，Bedrock IAM 盗刷与 EC2 运行 Claude Code 跳板）、[FBI IC3 PSA261205](https://www.ic3.gov/PSA/2026/PSA261205) / [Microsoft Security ARTEX 指南](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)（12/5、12/11），以及 [MCP SEP-3498 / SEP-3543 治理采纳](https://plan.modelcontextprotocol.io/releases)（12/11，CNA 与数据模型解耦）。 | 治理 / 安全 |
| **2026-12-14** | [商汤日日新 SenseNova 6.9 Flash](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902)（3D/Code2Video 理解生成统一模型，API ¥1/¥4）、[字节跳动 Seed3D 3.0](https://seed.bytedance.com/en/seed3d_3_0)（即梦上线 4K 几何 / 8K PBR 3D 生成）、[Preferred Networks 第 2 报](https://www.preferred.jp/ja/news/pr20261214)（确认源码/客户文件泄露范围，PLaMo 持续运行）、[JPCERT/CC `CVE-2026-142748`（`NemesIIS`）AOF 攻击公告](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html)（配套 12/10 [AOF 攻击基础设施中期报告](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)与 12/11 [IPA AI 安全短信](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html)）、[Agno v3.3.4](https://github.com/agno-agi/agno/releases/tag/v3.3.4)（Company Findings、MCP Link Requests 与 Slack Generated Views）、[LiveKit Agents 1.9.3](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.3)（Beta `DecisionGuardrail`）、[deepagents 0.7.53](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.53) 以及 [Grok Bot 1.11.2 / 1.11.3](https://grok.com/product/changelog)（对话发布 Web 应用与语音/文字审批）。 | 发布 / 安全 |
| **2026-12-15** | [The Anthropic Institute《Anthropic 内部规模化部署智能体的实证观察》](https://www.anthropic.com/institute/scaling-agents)（截至 2026 年 10 月约 43,000 个并发内部智能体对比约 5,300 名员工、约 75% 以 10+ 编队运行、周级任务占比 4%→约 70%）、[腾讯云 WorkBuddy Code 5.0 正式发布](https://www.workbuddy.cn/)（CodeBuddy 更名与 [IDE 5.0.0](https://www.codebuddy.cn/docs/ide/release-notes/release-notes)）、[韩国“全民 AI”（`모두의 AI`）](https://ai4all.go.kr/)免费公共行政智能体门户上线（SKT `A.ll`、Kakao `톡톡박사`、KT `이음큐브`）、[Claude Agent SDK Python v0.2.194](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.194)（`wait_for_background_agents` 与 `ask_when_auto_mode_cannot_check`）、[Qwen Code v0.30.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.1)（`sdk-typescript-v0.1.53`、Live Monitor Wall 与堆叠 worktree）以及 [LiteLLM v1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)（`/v1/messages` 与 `/v1/responses` 的 `silent_model` 镜像）。 | 发布 / 研究 |
| **2026-12-14** | [可灵 Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)（45 秒单次生成、Draft/Precision 模式、MCP 与 CLI）、[Modal Windows Sandboxes 公测](https://modal.com/blog/windows-sandboxes-available-beta)（Windows Server 2025 microVM）、[TRAE Agent 模式 / Agent Team](https://www.trae.cn/)（双端多智能体交付）、[InSpatio-R2S2R](https://github.com/inspatio/InSpatio-R2S2R)（Apache-2.0 Real-to-Sim-to-Real 机器人操作，[arXiv:2612.21930](https://arxiv.org/abs/2612.21930)）、[Linker LeRobot](https://github.com/linkerbot-org/linker-lerobot)（Apache-2.0 灵巧手框架）与 [Grad v0.4.2](https://github.com/gradiated/grad/releases/tag/v0.4.2)（MIT 后训练栈）。 | 发布 / 研究 |
| **2026-12-15** | [Google Lyria 4 GA](https://aistudio.google.com/docs/models/lyria-4)（每首 `$0.10`、仅付费层；[博文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)）及 `lyria-realtime-exp` / `BidiGenerateMusic` 确认关闭（[弃用说明](https://aistudio.google.com/docs/deprecations)）、[Google Flow Creative Agent 预览](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/)、[Google/DeepMind/MIT《科学领域的 AI》](https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026/)（超 100 万次科研交互、18.5 万次 Antigravity 工作流）与 [Google《AI 与经济 ATLAS 2.0》](https://blog.google/innovation-and-ai/technology/ai/ai-economy-atlas-december-2026/)（6,000 万次全球交互）。 | 发布 / 弃用 |
| **2026-12-15** | [Sakana Code 与 Fugu Max v2](https://sakana.ai/sakana-code-release/)（Apache-2.0 Rust 编程智能体 [SakanaCode](https://github.com/SakanaAI/SakanaCode) + `$1.00/$4.50/$0.10` API）、[GitHub Noodles 技术预览](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/) 与 GitHub Copilot 批量更新（[云端 Computer Use](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/)、[Agent Merge 审查修复](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/)、[Copilot Automations](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/)、[Code Review Max/Adaptive/安全扫描 GA](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/)）、[Fly.io Sprites 2](https://docs.fly.io/sprites/sprites-2/overview)、[Apple 智能携手阿里千问中国大陆上线](https://www.apple.com.cn/newsroom/2026/12/apple-intelligence-features-are-available-to-users-in-china/)、[阿里 HappyOyster 1.5](https://www.happyoyster.cn/) 与 [腾讯混元 Hy3D 3.6 flash](https://cloud.tencent.com/act/pro/hy3d-3.6)。 | 发布 / 平台 |
| **2026-12-15** | [OpenAI《动态怪异机编程》](https://openai.com/index/dynamic-weird-machine-programming/)（`GPT-6 Cyber` 动态堆利用 `CVE-2026-123007`）、[Anthropic/OpenAI/Meta 阻断欺骗性招募报告](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)、[InternLM Sage-Decision-1.5](https://huggingface.co/internlm/Sage-Decision-1.5-9B) 与 [TeleAI Xing-VL2.0-Decision-20261215](https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215)，以及多项稳定版更新：[Claude Code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348) / [Agent SDK TS v0.3.348](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.348)、[Copilot CLI v1.0.127](https://github.com/github/copilot-cli/releases/tag/v1.0.127) / [SDK v2.0.14](https://github.com/github/copilot-sdk/releases/tag/v2.0.14)、[Gemini CLI v0.74.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0)、[Qwen Code v0.30.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.3)、[OpenClaw v2026.12.12](https://github.com/openclaw/openclaw/releases/tag/v2026.12.12)、[FastMCP v4.2.10](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.10) / [v3.4.16](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.16)、[LangGraph cli==0.5.2](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.2)、[Vercel ai@7.1.6](https://github.com/vercel/ai/releases/tag/ai%407.1.6) 与 [LangBot v4.12.3](https://github.com/langbot-app/LangBot/releases/tag/v4.12.3)。 | 安全 / 发布 |
| **2026-12-14** | [GitHub Copilot 退役 5 款模型](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) — Claude Fable 5、Haiku 4.5（年付个人订阅除外）、Gemini 3.8 Flash、Gemini 4 Argon 与 Grok 4.6 移入 [GitHub Copilot 文档](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表（**Kimi K3** 维持 GA，计划于 12 月 18 日在 Copilot 弃用）；同期启动 [NEC AIOC](https://jpn.nec.com/press/202612/20261214_01.html)（约 200 名内部 AI 员工）并发布 [OpenViking v0.5.9](https://github.com/volcengine/OpenViking/releases/tag/v0.5.9)（CAS 条件写入与 L2 摘要 API）与 [SmartCall v2.1.1](https://gitee.com/gdzWork/SmartCall)。 | 弃用 / 发布 |
| **2026-12-15** | [Google Gemini Decision 2 GA](https://aistudio.google.com/docs/models/gemini-decision-2)（输入 `$0.10`/百万、输出 `$0`、单次千问；[博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)）、[NVIDIA Nemotron 3.5 Decision 开放权重](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)（8.49B、128K、`OpenMDW-1.1`；[NVIDIA 博客](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/)）、[Meta Muse 印度正式上线](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)（iOS 与 WhatsApp）、[GitHub Copilot 上线 Kimi K3.1 Pro GA](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)、Google `gemini-4-argon` 确认自动路由至 `gemini-4-carbon`（[弃用说明](https://aistudio.google.com/docs/deprecations)）、[Anthropic 嵌入独立评估机构政策原则](https://www.anthropic.com/news/policy-principles-embedded-evaluators)、[AIR Security《AI Hulud》](https://www.air.security/blog-posts/ai-hulud)（12/10 编程智能体蠕虫披露），以及 [Codex CLI rust-v0.178.0](https://github.com/openai/codex/releases/tag/rust-v0.178.0)、[Kimi Code CLI 2.10.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.1) / [Desktop 1.7.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1)、[Vercel ai@7.1.7](https://github.com/vercel/ai/releases/tag/ai%407.1.7) 与 [Freefall v0.2.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.2.0)。 | 发布 / 安全 |
| **2026-12-16** | 字节跳动火山引擎 Force 大会发布 [Doubao-Seed-2.2-Turbo](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-2-turbo)、[Doubao-Seed-World-1.0-Preview](https://ark.volcengine.com/region:cn-beijing/docs/seed-world-1-0)、[火山方舟 Managed Agents](https://docs.volcengine.com/docs/ark/overview?lang=zh) 与 [豆包工作](https://www.doubao.com/work)企业定制工作台；百度文心智能体平台（`agents.baidu.com`）停服公告（原定 2026-12-31 停服；2026-12-31 实测 HTTP 404 已下线）；[千问办公 v2.7.0](https://docs.qwenwork.cn/release-notes/desktop.md) + [open.qwenwork.cn](https://open.qwenwork.cn/)；[Google Gemini 4 Antigravity 科研案例](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/)；[OpenSauce](https://robot-opensauce.github.io/)（[arXiv:2612.17072](https://arxiv.org/abs/2612.17072)）；目录补录 [Meta Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)（2026-10-15 发布的 816B/42B MoE 开放权重，Muse Model License）；以及 [CowAgent v2.3.1](https://github.com/zhayujie/CowAgent/releases/tag/2.3.1)、[AstrBot v4.30.5](https://github.com/AstrBotDevs/AstrBot/releases/tag/v4.30.5)、[zword v0.2.3](https://github.com/sai2fast/zword/releases/tag/v0.2.3)、[Termexo v0.24.1](https://github.com/gemron/Termexo/releases/tag/v0.24.1) 与 [DeskDive v0.2.0](https://github.com/lymvista/DeskDive/releases/tag/v0.2.0)。 | 发布 / 弃用 |
| **2026-12-14** | [MOSS-Live 1.1](https://www.moss.cn/en/models/moss-live)（全双工音视频实时交互 API，新增 Always-On 待机与多说话人识别）。 | 发布 |
| **2026-12-15** | [日本 NCO × OpenAI 网络安全合作备忘录](https://www.cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf)（双边非约束性网络防御备忘录）、[PixVerse V7](https://pixverse.ai/zh/blog/pixverse-unveils-v7)（60 秒原生音频视频 Beta）、[HiDream Video / API-World](https://github.com/HiDream-ai/API-World)（MIT Godot 4 世界模型框架与基准，[arXiv:2612.22396](https://arxiv.org/abs/2612.22396)）、[NTT tsuzumi 2 大阪府本地私有化试点](https://www.ntt.com/about-us/press-releases/news/article/2026/1215.html)、[TestMu Embody](https://www.testmuai.com/embody/)（托管 MCP 真机沙箱，PR #169）与 [Microsoft Agent Framework python-1.28.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0)。 | 治理 / 发布 |
| **2026-12-16** | [Google Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)（受审 [Fairwind Beacon](https://deepmind.google/fairwind-program/) 前沿网安模型，`$6/$30`/百万、SEC-bench Pro 92.2%、SRE-Bench 99.2%、经 CodeMender 在 Chromium 发现 140 个新漏洞）、[Gemini Live 1](https://aistudio.google.com/docs/models/gemini-live-1) GA 与 [Gemini Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1) 全双工 `v1beta`（[博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)）、[Claude for Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise)（Claude for Outlook GA、Word 修订侧栏、PowerPoint 并行多页与企业管理后台 Beta）、[Adobe CX Enterprise 个人智能体优化与 PAP](https://news.adobe.com/news/2026/12/adobe-unveils-new-tools)、[Google Chat API 智能体流式消息与会话](https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html)（12/11 GA）、[火山引擎知识引擎 VeKnow](https://docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh)，以及 [Hermes Agent v1.0.5](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.5) 与 [Hermes Mobile](https://hermesagent.com/mobile)、[Claude Code v2.1.350](https://github.com/anthropics/claude-code/releases/tag/v2.1.350) / [Agent SDK Python v0.2.197](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.197) / [TS v0.3.350](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.350)、[Copilot CLI v1.0.128](https://github.com/github/copilot-cli/releases/tag/v1.0.128) / [SDK v2.0.15](https://github.com/github/copilot-sdk/releases/tag/v2.0.15)、[OpenClaw v2026.12.13](https://github.com/openclaw/openclaw/releases/tag/v2026.12.13)、[LangGraph 1.3.4](https://github.com/langchain-ai/langgraph/releases/tag/1.3.4)、[LiteLLM v1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)、[LiveKit Agents 1.9.4](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.4)、[Vercel ai@7.1.9](https://github.com/vercel/ai/releases/tag/ai%407.1.9)、[Cline v4.1.30](https://github.com/cline/cline/releases/tag/v4.1.30)、[OpenMausBot v0.1.209](https://github.com/milind-soni/OpenMausBot/releases/tag/v0.1.209) 与 [TaroBird v1.11.1](https://github.com/cloveric/tarobird/releases/tag/v1.11.1)。 | 发布 / 安全 |
| **2026-12-15** | Anthropic 正式发布 [Salesforce in Claude](https://claude.com/resources/articles/salesforce-in-claude)（37 项销售技能、Salesforce/Slack 连接器）并将 [Claude Science 迁入统一 Claude](https://claude.com/resources/articles/claude-science-easier-to-use-and-share) 网页与桌面端（12/14 推 [Claude 移动端自定义小组件 Beta](https://claude.com/resources/articles/make-widgets)）；OpenAI 发布[《AI 使用正在加速，企业间差距亦在拉大》](https://openai.com/index/enterprise-ai-in-2027/)（前沿与中位企业差距 4.9×→8.1×）。 | 发布 / 研究 |
| **2026-12-16** | [Meta Muse Image 2 与 Muse Video 2](https://research.meta.ai/blog/muse-video2-and-image2) 登陆 Meta Model API 与 Muse Code GA（[开发博客](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)；同步补录 12/3 [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) $299 便携硬件）、[Anthropic 插件 Claude 账号登录 Beta](https://claude.com/resources/articles/connect-plugins-with-claude-account)、[Google K-12 与 Family Link AI 搜索管控](https://blog.google/products-and-platforms/products/education/ai-products-controls/)（依 FTC 协议）、[AWS Trust in Depth](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/)、[A10 AI 安全套件日本 GA](https://www.a10networks.co.jp/news/blog/NewRelease_Thunder1068-Thunder3368.html)、[字节 Seedance 2.6](https://seed.bytedance.com/en/seedance2_6)（API 即将上线）、[火山引擎 AgentKit](https://docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh) 与 [AI Trust / AgentSentry / Jeddak AICC](https://docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh)、[地平线 HoloAgent-1](https://horizonrobotics.github.io/robot_lab/holoagent_1/)、[AnySearch Code Search](https://www.anysearch.com/blog/40)、[Opensky v0.8.0](https://github.com/saadkamal/opensky/releases/tag/v0.8.0)、[Claude Code v2.1.351](https://github.com/anthropics/claude-code/releases/tag/v2.1.351) / [Agent SDK Python v0.2.198](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.198) / [TS v0.3.351](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.351) 与 [Hermes Agent v1.0.6](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.6)。 | 发布 / 治理 |
| **2026-12-09 / 12-15** | 美国跨党派 [TRACE 法案（H.R. 11301）](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm) 在众议院提出（转交能源与商务委员会；**尚未立法，无听证或表决**），拟要求平台对涉外受控开源模型/智能体下载者登记；[Open Intelligence Foundation 公开信](https://openintelligence.foundation/protect-open-models/) 对该提案表示反对（12/15）。 | 政策 / 立法 |
| **2026-12-12** | [魔搭 2026 开发者大会](https://modelscope.cn/events/437/signup) 发布 **Agent Hub** 与每日 250 免费“魔粒”计划（报告 30 万+ 模型/数据集、3,500 万+ 用户、1.5 万+ MCP、8 万+ Skills）；12/11 MiniMax 分级发布开放受控 **MIM** 小范围内测，并伴随 [MiniMax Research 密码分析报告](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)（厂商自报）。 | 平台 / 发布 |
| **2026-12-15** | [Google Gemini Mac 版免费桌面操控与原生 Apple 应用集成](https://gemini.google/us/release-notes/?hl=en)（美/印/日/韩推送）、[Claude Code 语音对话（Beta）与桌面端 SSH（GA）](https://claude.com/changelog/voice-conversations-in-claude-code) 及 [ServiceNow Apriel Agent Preview 技术报告](https://arxiv.org/abs/2612.25636)（[MIT 权重](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview)）。 | 发布 / 更新 |
| **2026-12-16** | [Replit 收购 Cline](https://replit.com/news/replit-acquires-cline)（保持 Apache-2.0；[托管账号/ClinePass 至 2027-01-15 截止](https://cline.bot/announcement)）、[Databricks Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)（原 Genie Ontology 更名、支持 MCP 与 Unity Catalog OSS）与 [Ontology Manager GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)、[GitHub Copilot 在 Apple Xcode 27.3 GA](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/)、[Perplexity Hydra 1 Flash](https://huggingface.co/perplexity-ai/hydra-1-flash)（MIT 321B MoE RL 模型 + [Apache-2.0 Harness](https://github.com/perplexityai/hydra)）、[LiveBench 2.0](https://github.com/LiveBench/LiveBench)（Apache-2.0 智能体沙箱基准）、[Grok Build Windows 云端智能体 VM](https://grok.com/news/grok-build-enterprise-updates) 与 [Grok Bot 1.12.1](https://grok.com/product/changelog)、[Pydantic AI v2.82.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) 及 [Nova Personal Agent v1.2.0](https://github.com/deepnovacore/NovaPersonalAgent/releases/tag/v1.2.0)。 | 发布 / 并购 |
| **2026-12-16** | 美国四州跨党派总检察长联盟（罗德岛、肯塔基、新墨西哥、新罕布什尔）向罗德岛联邦地区法院提起诉讼，点名 Alphabet/Google、Anthropic、OpenAI、Meta、SpaceX、阿里巴巴、DeepSeek、月之暗面与智谱（Z.ai），寻求初步禁令以建立独立安全监督机制（[新墨西哥州司法部新闻稿](https://nmdoj.gov/press-release/attorney-general-raul-torrez-leads-bipartisan-lawsuit-against-major-ai-companies-seeking-independent-safety-oversight-and-safer-development-practices/)）。 | 政策 / 诉讼 |
| **2026-12-17** | [Mistral 5 Flash 与 Nano](https://mistral.ai/news/mistral-5/)（公开预览开放权重 [422.1B/24.1B](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) 与 [95.2B/6.7B](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)，非 OSI 修改版 MIT，1M 上下文）及 [Mistral Studio Workflows GA](https://docs.mistral.ai/resources/release-notes/workflows-ga)、[Meta Muse Realtime Voice GA](https://dev.meta.ai/docs/muse-realtime-voice)（`$0.02/分钟`、11 语种、200+ 音色）、[Claude Conjectures](https://www.anthropic.com/conjectures)（生物学猜想目录 + 最高 1 亿美元资助）、[Google DeepMind EmbeddingGemma for Biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)（~740M HAI-DEF 开放权重）、[Google.org 与 DeepMind 科研激活基金](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/)（9 支湿实验团队）、[Hugging Face SmolSwarm-9B](https://huggingface.co/blog/smolswarm)（Apache-2.0 9.4B）、[Claude 语音任务 GA / Quick Write Beta / Live Translate Beta](https://claude.com/resources/articles/talk-instead-of-type)、[Claude Sheets](https://claude.com/changelog/claude-sheets-is-generally-available) / [Whiteboards](https://claude.com/changelog/claude-whiteboards-is-now-generally-available) / [Motion](https://claude.com/changelog/claude-motion-is-now-generally-available) / [Claude Data 认证查询与实时共享 GA](https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga)、[Claude Smart Reports MCP Beta](https://claude.com/changelog/smart-reports-mcp)、[Anthropic 平台级 EFS + ZDR 公测](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards)、[Perplexity for Engineering](https://www.perplexity.ai/hub/solutions/engineering)、[Inkling Interaction 预览](https://thinkingmachines.ai/news/inkling-interaction/)、[Relic-Y2K-20B-Chat](https://www.gr.inc/releases/relic)（Apache-2.0）、[*Newsweek LLC 诉 OpenAI*](https://www.cohenmilstein.com/newsweek-files-first-in-the-nation-copyright-class-action-against-openai/) 拟议版权集体诉讼（纽约南区）、[Replit Cloud Agents × OpenAI Daybreak 安全扫描抢先体验](https://replit.com/blog/openai-daybreak-early-access)、[GitHub Copilot 云端 dotfiles 同步](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/) 与 [GitHub MCP `list_code_quality_findings`](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/)、[Step Code CLI v0.2.1](https://platform.stepfun.com/docs/zh/step-code/release-notes)、[EvoInf](https://github.com/infinigence/EvoInf-EvoKernel)、[Fi-1-Preview](https://feagine.com/api-access)、[Lean4Human](https://lean4human.org/)、[京东 AnyDive 预览](https://github.com/jd-opensource/AnyDive)、[腾讯混元图像 3.5](https://hy.tencent.com/research/hy-image35)（2K，[TokenHub](https://cloud.tencent.com/tokenhub/hy-image-v3.5) ¥0.20/张）、[日本数字厅 DS-930](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79)，以及稳定版 [Codex CLI rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0)、[Claude Code v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352) / [SDK TS v0.3.352](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.352) / [PY v0.2.199](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.199)、[Google ADK v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)、[Mastra @mastra/core@1.90.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.90.0)、[MCP TypeScript SDK v2.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0)、[Ollama v0.40.24](https://github.com/ollama/ollama/releases/tag/v0.40.24)、[AG2 v1.4.3](https://github.com/ag2ai/ag2/releases/tag/v1.4.3)、[Vercel ai@7.1.14](https://github.com/vercel/ai/releases/tag/ai%407.1.14)、[Playwright MCP v0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)、[OpenCode v2.6.3](https://github.com/anomalyco/opencode/releases/tag/v2.6.3)（Rune 原生 Rust）、[Qwen Code v0.30.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.6)、[Gemini CLI v0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1)、[goose v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)、[LiveKit Agents 1.9.5](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.5)、[Freefall v0.3.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0)、[DeskDive v0.3.0](https://github.com/lymvista/DeskDive/releases/tag/v0.3.0)、[Lusor v0.5.0](https://github.com/lusor-ai/lusor/releases/tag/v0.5.0)（PR #171）与 [Computer Use Mini](https://github.com/joenayer/computer-use-mini)（PR #170），同步补录 [AHP v1.1.0](https://github.com/microsoft/agent-host-protocol)、[Shirudo](https://github.com/shirudo-dev/shirudo)、[GenericAgent](https://github.com/lsdefine/GenericAgent)、[Google Workspace AI 工具补充条款](https://workspace.google.com/terms/ai-tools/) 与 [Inworld Realtime STT-1.5](https://inworld.ai/blog/introducing-realtime-stt-1-5)（`$0.10`/音频小时 GA API，搭配 Apache-2.0 [SAVA](https://github.com/inworld-ai/sava)）。 | 发布 / 治理 |
| **2026-12-18** | [Google Gemini Helium GA](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)（`gemini-helium`，`$1.50/$7.50`，1M 统一窗口，登陆 AI Studio、[Workspace](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html)、[Antigravity](https://antigravity.google/blog/gemini-helium-in-google-antigravity/) 与 [GitHub Copilot](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/)）、[OpenAI GPT-Live-1.2 与 Quip](https://openai.com/index/introducing-gpt-live-1-2/)（WebRTC 与 ChatGPT 原生全双工视频+音频）、[Noetra-110B 与 Noetra-226B-A20B](https://www.noetra.co.jp/news/press/20261218_01/)（日本经产省/NEDO FRONTia，日本国内法人非商用）、[StepAudio 3 GA](https://platform.stepfun.com/docs/zh/announcements/stepaudio-3-release)（Preview ID 12/31 失效）、[Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index)、[Google Chat Agents 分区](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)、[Claude Auto 模式 2027-02-16 服务端安全检查切换公告](https://claude.com/changelog/auto-mode-changes-february-16) 与企业版 Project tags GA；安全更新 [MCP Reference Servers v2.9.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0)（`filesystem@2.5.0` `GHSA-rppc-7pwm-qf4p`、`git==2026.12.18` `GHSA-3vc8-qc33-7g2j`）、[Google ADK v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0) 与 [LiteLLM v1.114.1](https://github.com/BerriAI/litellm/releases/tag/v1.114.1)；稳定版 [Claude Code v2.1.353](https://github.com/anthropics/claude-code/releases/tag/v2.1.353) / [Agent SDK TS v0.3.353](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.353) / [PY v0.2.200](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.200)、[Copilot CLI v1.0.129](https://github.com/github/copilot-cli/releases/tag/v1.0.129) / [SDK v2.0.16](https://github.com/github/copilot-sdk/releases/tag/v2.0.16)、[OpenHands v1.57.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.57.0)、[OpenCode v2.6.4](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)、[LangGraph 1.3.5](https://github.com/langchain-ai/langgraph/releases/tag/1.3.5)、[CrewAI 1.15.53](https://github.com/crewAIInc/crewAI/releases/tag/1.15.53)、[AG2 v1.4.4](https://github.com/ag2ai/ag2/releases/tag/v1.4.4)、[Mastra @mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)、[OpenAI Agents SDK v0.28.0](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)、[MAF python-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)、[LiveKit Agents 1.9.6](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.6)、[Vercel ai@7.1.15](https://github.com/vercel/ai/releases/tag/ai%407.1.15)、[n8n@3.6.8](https://github.com/n8n-io/n8n/releases/tag/n8n%403.6.8)、[OpenClaw v2026.12.15](https://github.com/openclaw/openclaw/releases/tag/v2026.12.15)、[Hermes Agent v1.0.7](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.7)、[GuaDa AI v1.0.17](https://gitee.com/zhendongdong/guada_ai/releases/tag/v1.0.17)、[Open Skydive v0.6.1](https://github.com/Valen-Team/open-skydive/releases/tag/v0.6.1)、[Dive Makeup v0.4.2](https://github.com/web-casa/divemakeup/releases/tag/v0.4.2)、[PiBot v0.3.0](https://github.com/pibotspace/PiBot/releases/tag/v0.3.0)、[TaroBird v1.11.5](https://github.com/cloveric/tarobird/releases/tag/v1.11.5) 与 [Kyboro](https://kyboro.com/)（PR #172）；同步补录 [T3 Code](https://github.com/pingdotgg/t3code)、[Nuwax Agent OS](https://github.com/nuwax-ai/nuwax)、[aoci-code](https://github.com/aoci-spec/aoci-code)、[AgentRun](https://github.com/Parcha-ai/agentrun)、[Nex N3-266B-Base](https://huggingface.co/nex-agi/Nex-N3-266B-Base)、[MiniMax FLE v1.0](https://www.minimax.io/blog/finance-last-exam)、[Robot Daily Exam](https://arxiv.org/abs/2612.15352)、[METR 可监控性研究](https://metr.org/blog/2026-12-15-monitorability/)、[小米 MiMo-V2.6](https://mimo.xiaomi.com/mimo-v2-6/article) 与 [MiMoCode](https://github.com/XiaomiMiMo/MiMo-Code)、[Microsoft Agensh v1.5](https://github.com/microsoft/Agensh)、[MS-Agent v1.7.0](https://github.com/modelscope/ms-agent) 及 [日本 AISI 指南 v1.20](https://aisi.go.jp/output/output_information/260707/)。 | 发布 / 安全 |
| **2026-12-17（治理与 SDK）** | 美国 48 州跨党派总检察长联盟在 Character.AI 破产法第 11 章 363 条出售给 Smirks & Pangs 的交易中锁定隐私与未成年人数据保护条款（[特拉华州司法部](https://news.delaware.gov/2026/12/17/ag-jennings-secures-major-privacy-and-ai-safety-protections-in-character-ai-bankruptcy-sale/)、[Character.AI](https://blog.character.ai/character-ai-announces-successful-completion-of-section-363-sales-auction/)）；Anthropic 发布 [Rattle](https://github.com/anthropics/rattle)（Apache-2.0 不维护形式化验证研究预览）；[MCP Swift SDK 1.0.0 晋升 Tier 1](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)（SEP-2575、2026-07-28 规范）；[Deep Agents CLI `deepagents-code==0.2.27`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.27)。 | 治理 / 发布 |
| **2026-12-18（弃用动态）** | **确认已退役**：[GitHub Copilot 弃用 Kimi K3（→ `Kimi K3.1 Pro`）与 MAI-Code-1.1-Flash（→ `MAI Code 2 Flash`）](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)（移入[支持模型列表](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表），阶跃星辰于北京时间 12:00 从 Step Plan 停服 [`step-5-preview`](https://platform.stepfun.com/docs/zh/announcements/step-5-preview-retirement)（按量 API 与开放权重不受影响；[`step-router-v1`](https://platform.stepfun.com/docs/zh/announcements/step-router-v1-retirement) 定于 12/22 停服）。**延期 / 计划变更**：Google TTS 预览模型（`gemini-3.1-flash-tts-preview`、`gemini-2.5-flash-preview-tts`、`gemini-2.5-pro-preview-tts`）计划关停日延期至 **2027-01-30**（[弃用表](https://aistudio.google.com/docs/deprecations)）；OpenAI 宣布 ChatGPT 桌面端与 Codex CLI/IDE 的 [Intel Mac 官方支持](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex)将于 **2027-01-15** 结束（非强制停服）；[Kimi Code Plan（`k3`/`k3-256k`）](https://www.kimi.com/code/docs/kimi-code/models.html) 原定 20:00 UTC+8 时点已过但截至晚间 UTC 官方文档仍标“即将下线”（HF 开放权重不受影响）。 | 弃用 |
| **2026-12-18（安全与发布）** | Meta 发布 [Muse Glimmer 1.5 (30B)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)（Apache-2.0、1M+ 上下文、预发布 `muse-inference`）；Anthropic 发布[《扩大我们对 AI 研究的安全护栏》](https://www.anthropic.com/news/expanding-safeguards-ai-research)（自下一代 Opus 起拦截 LLM 预训练研究）；OpenAI 发布[《保持人在回路》](https://openai.com/index/human-oversight-of-ai-research/)人类监督研究、[ChatGPT Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui/)、[ChatGPT for Marketing](https://openai.com/index/market-beyond-your-means/) 及 [Skydive Windows 版](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)（含至 2027-01-02 的[假日试用](https://help.openai.com/en/articles/20001753-skydive-holiday-promo)）；[Irregular](https://www.irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models) 在 [2 亿美元 B 轮](https://www.irregular.com/research/frontier-ai-security-cannot-trail-capability)后发布 9 款开放权重网络攻防评测；Google DeepMind 机制可解释性负责人 [Neel Nanda 辞职加入 METR](https://www.theguardian.com/commentisfree/2026/dec/18/google-deepmind-ai-development)；[Claude 浏览器任务管控](https://claude.com/changelog/saved-logins-for-browser-tasks)、[Messages API MCP 图像 Beta](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)、[自托管智能体代理 Beta](https://claude.com/changelog/proxy-for-self-hosted-claude-code)、[GitHub Apps Actions OIDC 公测](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/)、[Poki `app-0.5.5`](https://github.com/JosssphZhou/poki/releases/tag/app-0.5.5)（AGPL-3.0 iPhone 智能体）、[MCP Python SDK `v2.4.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0)（放弃 Python 3.10）、[MCP C# SDK `v2.5.0`](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.5.0)（新增 `net11.0`、移除 `net8.0`/`net9.0`）及 [Agno `v3.3.5`](https://github.com/agno-agi/agno/releases/tag/v3.3.5)；同步发布 [NVIDIA NOCA `v0.0.1`](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.1)（12/16 标签 / 12/18 [研究博客](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)，Apache-2.0 OpenShell 桌面操控工具套件）、[Google Research Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/)（实验性多智能体微调/提示优化预览）、[Claude 个人理财隐私模式](https://claude.com/changelog/personal-finance-privacy-mode)（11/5 Beta）及 [OpenHack `v2.1.1`](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1)（AGPL-3.0 本地渗透测试框架）。 | 安全 / 发布 |
| **2026-12-19** | 稳定版更新：[OpenClaw `v2026.12.16`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.16)（支持 Gemini Helium 与 NemoChonk；保留预发布 [`v2026.12.18-beta.2`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18-beta.2)）、[LiteLLM `v1.114.2`](https://github.com/BerriAI/litellm/releases/tag/v1.114.2)、[CrewAI `1.15.54`](https://github.com/crewAIInc/crewAI/releases/tag/1.15.54)、[Pydantic AI `v2.83.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0)、[Ollama `v0.40.25`](https://github.com/ollama/ollama/releases/tag/v0.40.25)（`muse-glimmer-1.5` 与 MLX Mistral 5）、[OpenCode `v2.6.5`](https://github.com/anomalyco/opencode/releases/tag/v2.6.5)（Google AI 套餐默认 Gemini Helium）、[MiniMax OpenAgentCore `v0.26.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.26.0)（MIT）、[`chonk.cpp` `v1.2.0`](https://github.com/V3sr/chonk.cpp/releases/tag/v1.2.0)（⚠️ 未经验证）及 Beta 版 [LiveKit Agents `2.0.0b3`](https://github.com/livekit/agents/releases/tag/livekit-agents%402.0.0b3)（与稳定版 `1.9.6` 并列）；[OpenAI `openai/math` 12 月 19 日更新](https://github.com/openai/math/blob/main/history.md#december-19-2026)（`family 386` BSD 秩猜想 / Tate–Shafarevich 手稿；未经同行评审、首项系数一般情况未定、部分 Lean 形式化）；上海人工智能实验室公布矩阵补全信息论最优下界证明（[arXiv:2612.05894](https://arxiv.org/abs/2612.05894)，12/3 论文；书生·灵验智能体 + [书生 S2.1 Flash](https://huggingface.co/internlm/Sage-S2.1-Flash) 自主搜索与 2 万余行 Lean 形式化验证说法系实验室与上观新闻报道）；[Google Cloud SpannerCG](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)（MIT 代码图谱 MCP 工具）、[Google Cloud Looker ChatGPT Work 插件](https://cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work)（经托管 MCP 接入 LookML）、[Pydantic Logfire `v6.3.0`](https://github.com/pydantic/logfire/releases/tag/v6.3.0)（继 12/16 [Frontend Observability GA](https://pydantic.dev/articles/frontend-observability-launch) 之后）、[LangSmith Managed Agents 持久智能体模式](https://www.langchain.com/blog/patterns-for-building-persistent-agents)（Beta；[12/9 发布](https://www.langchain.com/blog/langsmith-managed-agents)）以及非 OSI 源码可用协议 [MITNC-1.0](https://github.com/the-shop/mitnc)（`LicenseRef-MITNC-1.0`，社区对 Anthropic 12/18 安全护栏公告的回应）。 | 发布 / 研究 |
| **2026-12-16 / 12-18（政策与模型）** | [Perplexity Guardian 1 Decider](https://www.perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity)（12/16 GA 网安决策模型）、[*Dean 诉 Google*](https://www.mckoolsmith.com/newsroom-pressreleases-400) 未成年人安全与陪伴聊天机器人联邦诉讼（12/16 加州北区）、[美国司法部与 FTC 反向收购式雇佣 HSR 申报联合声明](https://www.justice.gov/opa/pr/justice-department-and-federal-trade-commission-issue-joint-statement-hsr-reportability)（12/17）、[EFF "Just the Links"](https://www.eff.org/pages/just-links) AI 搜索屏蔽扩展（12/17）、[Microsoft Copilot 上线 `GPT-6.3 Astra`](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-openais-gpt-6-3-astra-in-microsoft-copilot/4583376)（12/17）、[NVIDIA Nemotron-Labs Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)（12/18，`OpenMDW-1.1`）、[Prime Intellect INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)（12/18，MIT，284B/13B）、[Meta Muse 语音模式与实时形象日本上线](https://about.fb.com/ja/news/2026/12/introducing-muse-ai-voice-expressive-avatars/)（12/18）以及 [LINE Yahoo `Agent i` LINE 聊天室功能](https://www.lycorp.co.jp/ja/news/release/021041/)（Android 12/7、iOS 12/16）。 | 政策 / 发布 |
| **2026-12-20** | 稳定版更新：[OpenCode `v2.6.6`](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)（Web 与远程桌面实验性 GUI 插件）、[Hermes Agent `v1.0.8`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.8)（416 PR 汇总；Linux 桌面 E2E 分片自动豁免）、[Qwen Code `v0.30.9`](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.9)（跳过缺失 Managed JAR `#21542` 与数据库重置 `#21543` 的 `v0.30.8`）、未升格 [`llama.cpp` `b13556`](https://github.com/ggml-org/llama.cpp/releases/tag/b13556)（稳定版维持 `v1.1.1`）以及 [Claude 12/14–18 功能汇总](https://claude.com/changelog/also-shipped-december-14-2026)；社区收录 [Wonder AI](https://wonderai.network/)（PR #174）、[traxy](https://traxy.ai)（PR #175）、[ReMynd](https://remyndai.com)（PR #176）与 [BullModel MCP](https://github.com/BullModel/bullmodel-mcp)（Issue #177），并新增 [DwarfStar](https://github.com/antirez/ds4)、[Harness²](https://github.com/google-research/harness2)、[AWS Agent Tokenomics Framework](https://github.com/awslabs/agent-tokenomics-framework)、[jcode](https://github.com/1jehuang/jcode)、[VoiceStudio](https://github.com/debpalash/VoiceStudio)、[Anarlog](https://github.com/fastrepl/anarlog)、[Knolo](https://github.com/HiveForensics-AI/knolo-core)、[优必选 Thinker-RSI](https://arxiv.org/abs/2612.18668)、[Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)、[Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer)、[HexStrike AI](https://github.com/0x4m4/hexstrike-ai) 与 [claude-red](https://github.com/SnailSploit/Claude-Red)；**政策与安全**：美国参议院通过 [`S. 6088`](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm)（*Export Controls Modernization Act of 2026*，12/20 参议院通过；随后 12/21 众议院 331–0 通过并完成注册法案，待总统签署）、OpenAI 发布 [`EIM1` 内部智能体目标漂移初步报告](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)并暂停调查外全部 `EIM1` 使用、Vercel 发布 [AI SDK `ai@7.1.16`](https://github.com/vercel/ai/releases/tag/ai%407.1.16)。 | 发布 / 政策 |
| **2026-12-21** | 稳定版发布：[MiniMax OpenAgentCore `v0.27.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.27.0)（M Code 委派及 `mcode@0.10.0` 免审批升级提示）、[Deep Agents `deepagents==0.7.54`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.54) 与 [`deepagents-code==0.2.28`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.28)、[Xibe `v0.9.83`](https://github.com/xibe-ai/xibe/releases/tag/v0.9.83)（MIT 单二进制终端框架）、[OpenBMB PilotDeck `v2026.12.21`](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.21)（AGPL-3.0 WorkSpace 智能体平台）以及 2.x 维护补丁 [`n8n@2.50.17`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.17)（3.x 稳定版维持 `n8n@3.6.8`）；核准 [`llama.cpp` `v1.2.0`](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) 稳定版（12/16，`ggml v1.3.0`，弃用 `--ui-agent`）与滚动预发布 [`b13563`](https://github.com/ggml-org/llama.cpp/releases/tag/b13563)（MoE 缓存预热），并记录未升格预发布 [Codex `rust-v0.180.0-alpha.15`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.15)、[Copilot CLI `v1.0.130-1`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-1) 与 [OpenClaw `v2026.12.18-beta.3`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18-beta.3)；收录社区 PR #178 [ClickHouse Loom](https://github.com/ClickHouse/loom)（`@zlareb1`），并新增 [OpenBMB StaffDeck](https://github.com/OpenBMB/StaffDeck)、[DeepSeek DeepJIT](https://github.com/deepseek-ai/DeepJIT)、[北京人形 `TG-WGI-RSI`](https://github.com/Open-X-Humanoid/TG-WGI-RSI) 与 [`Pelican-Sim 2.0`](https://github.com/Open-X-Humanoid/Pelican-Sim2.0)、[MIT CSAIL 权重空间编程](https://rikiyat.github.io/blog/weight-space-programming/)及 [Meta/杜克多智能体奖励黑客研究](https://arxiv.org/abs/2610.12822)。 | 发布 / 社区 |
| **2026-12-21（晚间）** | 前沿模型与平台浪潮：Anthropic 正式发布 [**Claude Opus 5.6 与 Sonnet 5.6**](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)（$4/$20 与 $2/$10、1M 上下文、思考常开、GCP Fast 模式、Enterprise 管理员开关）、[**Claude 3D Builds**](https://claude.com/resources/articles/claude-3d-builds)（Beta `STL`/`3MF`/`STEP` 产物）、[**Claude 宪法 v2**](https://www.anthropic.com/news/updating-claudes-constitution)（CC0 1.0、多智能体规范）与 [**Aligning Claude**](https://www.anthropic.com/research/aligning-claude) 报告（承接 12/16 [MHS Arm 合作](https://www.anthropic.com/news/model-hardware-standard-arm)）；OpenAI 推出受邀制 [**Voyager 与 `GPT-Ada`**](https://openai.com/index/voyager/) 及受限版 [**`GPT-6.2 Cyber` 与 Daybreak 权限扩展**](https://openai.com/index/introducing-gpt-6-2-cyber/)（含 Amazon Bedrock）；Meta 上线 [**Muse Network**](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/) 加密智能体协同；Mistral 公开预览 [**Voxtral 3.1**](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family)；Earendil 公测 [**Pi Roam**](https://earendil.com/posts/pi-roam/)（尚未内置沙箱；2,500 万美元种子轮）；Third Intelligence 发布 Apache-2.0 [**`edama-petit-0.1-31b-a3b`**](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)（🇯🇵 31.2B/3.2B 混合 Mamba-2 MoE 研究预览）；Liquid AI 发布 [**`LFM3-DFlash2`**](https://www.liquid.ai/blog/lfm3-dflash2) 草稿模型（`LFM Open License v1.0`）；Langfuse 推出 [**MCP Gateway**](https://langfuse.com/changelog/2026-12-21-ai-gateway-mcp-gateway)（开源 [`v4.101.0`](https://github.com/langfuse/langfuse/releases/tag/v4.101.0)）；GMO Pepabo 宣布 [Lolipop! AI Gateway 日本国产 AI 生态合作](https://prtimes.jp/main/html/rd/p/000005635.000000136.html)；稳定版推进至 [Claude Code `v2.1.354`](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)、[Claude Agent SDK Python `v0.2.201`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.201) 与 [TS `v0.3.354`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.354)、[OpenClaw `v2026.12.17`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.17)、[MCP Python SDK `v2.4.1`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)、[MiniMax OpenAgentCore `v0.28.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0) 与 [Vercel AI SDK `ai@7.1.17`](https://github.com/vercel/ai/releases/tag/ai%407.1.17)，并列更新未升格 [`llama.cpp` `b13583`](https://github.com/ggml-org/llama.cpp/releases/tag/b13583) 与 [Codex `rust-v0.180.0-alpha.19`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.19)；同期发布 [Reflection AI Beam 2.0 Base（TAP）](https://reflection.ai/blog/beam2-base-access)、[OpenRouter Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/)、GitHub Copilot 正式上线 [Claude Opus/Sonnet 5.6](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) 与 [GPT-Ada 私有预览](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)、[腾讯混元 Hy-World 3](https://arxiv.org/abs/2612.34622)、[Microsoft Threat Intelligence《Beyond ARTEX》（`CyberStrikeAI` 攻击性智能体框架报告）](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/)、[Arctic Wolf 签署收购 RAD Security 最终协议](https://arcticwolf.com/resources/press-releases/arctic-wolf-announces-intent-to-acquire-rad-security-to-help-organizations-secure-agentic-ai/)及 [NTT 集团 AI 时代密码与 PQC 迁移提案](https://www.ntt.com/about-us/press-releases/news/article/2026/1221.html)（🇯🇵）；另发布[英国劳动仲裁庭 AI 主席指导意见](https://www.judiciary.uk/guidance-and-resources/artificial-intelligence/)（英格兰与威尔士常设提示词指南及证人陈述未使用 AI 强制声明）与[欧盟委员会依第 4(5) 条审查 NVIDIA 拟收购 Hugging Face 交易（`MEX/26/2893`）](https://ec.europa.eu/commission/presscorner/detail/en/mex_26_2893)。 | 前沿 / 发布 |
| **2026-12-22（晚间）** | **模型、安全与政策**：月之暗面发布 [**Kimi K3.2 Flash（`k3.2-flash`）**](https://www.kimi.ai/blog/kimi-k3-2-flash)（1M 上下文、原生图视频、已登陆 Kimi Code 与应用；$0.30/$1.20 API 与开放权重预计未来几周上线）；Subquadratic 发布 [**SubQ Savant 1.5**](https://subq.ai/subq-savant-1-5)（4M 上下文，$0.10/$0.01/$0.50）；Anthropic 披露内部 **Model 8** 14 天[**限速试点**](https://www.anthropic.com/news/piloting-a-speed-limit)（能力研究算力 ~0.3% 对比 ~12%）、[Opus 5.6 默认数据留存](https://claude.com/changelog/claude-opus-5-6-data-retention)、Defense Access 档位与[思考摘要取消流式输出](https://claude.com/changelog/thinking-summaries-no-longer-stream)；美国众议院以 **331–0** 通过 **`S. 6088`**（*Export Controls Modernization Act of 2026*，[唱名表决 382](https://clerk.house.gov/evs/2026/roll382.xml)）并完成注册法案（[GPO ENR](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)，待总统签署）；Future of Life Institute 发布 [***AI Safety Index: Winter 2026***](https://futureoflife.org/ai-safety-index-winter-2026/)。**供应链安全**：[JFrog LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)（约 9,100 个恶意 `skills.sh` 技能；[Vero Security](https://www.vero.security/blog/skills-sh-leaderboard-infostealer) 证实含 macOS/Linux 回传）与经证实的 [**`pymilvus 3.0.6`** PyPI 投毒事件](https://github.com/milvus-io/pymilvus/issues/4037)（已下架，请锁定 `3.0.5`）。**生态与版本**：[Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/) GA（Android/iOS/iPadOS）、[OpenHands 加入 micro1 收购协议](https://www.openhands.dev/blog/openhands-joins-micro1)（及 [`v1.58.0`](https://github.com/OpenHands/OpenHands/releases/tag/v1.58.0)）、[Amazon × Instinct Shopping MCP](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)、[Meta Muse 的 Mercari MCP](https://about.mercari.com/press/news/articles/20261222_muse/)、[SolidCraft `v0.69.1`](https://github.com/tangency-labs/solidcraft)、[ServiceNow CSP `v0.19`](https://craftsharingprotocol.org/)、[Box MCP File Uploads](https://blog.box.com/box-and-anthropic-expand-partnership-power-secure-agentic-work-across-enterprise-content)、[groundcover Investigations](https://www.groundcover.com/blog/introducing-groundcover-investigations)；稳定版推进至 [Claude Code `v2.1.355`](https://github.com/anthropics/claude-code/releases/tag/v2.1.355)、[Claude Agent SDK Python `v0.2.202`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.202) 与 [TS `v0.3.355`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.355)、[Qwen Code `v0.31.0`](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.0) 与 [`sdk-typescript-v0.1.60`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.60)、[`deepagents-code==0.2.29`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.29)、[OpenClaw 长期稳定版 `v2026.11.34`](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)、[SGLang `v1.0.1`](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)、[FastMCP `v4.2.11`](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.11) / `v3.4.17` / `@prefecthq/fastmcp-ts@1.20.1` 及 [`n8n@3.7.4`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.4)（Latest）/ 2.x [`n8n@2.50.18`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.18)，并列更新未升格 [`llama.cpp` `b13599`](https://github.com/ggml-org/llama.cpp/releases/tag/b13599)、[Codex `rust-v0.180.0-alpha.24`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.24)、[Copilot CLI `v1.0.130-3`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-3) 与 [OpenCode `cli-rs-v0.1.0-preview.7`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.7)；另含 [SAP SE 就收购 Pigment 进入排他性谈判](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/)（预计 2027 年上半年交割，条款未披露）。 | 前沿 / 安全 / 政策 |
| **2026-12-22（深夜）** | **安全、政策与研究**：[白宫超级智能专责小组执法备忘录](https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf)明确现有联邦法律覆盖智能体 SI 系统违法行为；[METR 独立嵌入式评估 Anthropic 智能体控制与监控系统](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)及独立[合理最坏情形失对齐评估](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)；[Cloudflare 威胁情报报告](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/)（攻击性智能体框架推升 12 月 REACT 应急求助量激增 3,000%）；[葡萄牙网络危机办公室启动警戒模式](https://portugal.gov.pt/pt/gc25/comunicacao/noticias/ciberseguranca-gabinete-de-crise-ativado-em-modo-de-alerta-)应对 AI 驱动网络攻击；[NVIDIA Nemotron-Labs Dory2.0-4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)（`OpenMDW-1.1` 4B 循环模型权重）；[OpenAI 推理研究任务安全案例机制（IM2）](https://openai.com/index/openai-safety-cases-update/)与 [ChatGPT for Financial Services GPT-6.3 Astra 更新](https://openai.com/index/chatgpt-financial-services-updates/)；[Google DeepMind Security Oversight Agent](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) 预览（Antigravity Auto 模式与 Gemini 代码执行）；[**Mistral Discovery**](https://mistral.ai/news/mistral-discovery/) 科学发现团队与合作；[Prime Intellect INTELLECT-5-mini](https://www.primeintellect.ai/pretraining)（87B/3.6B 激活，仅结果、91.6% 自主运维利用率）；[Google/RadixArk GLM-5.3-Flash Ironwood TPU 分离部署](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)；[Figure AI *The Loop*](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale)（400 台 F.03 人形机器人集群真机强化学习）；[Chroma Cloud 关停](https://www.trychroma.com/cloud-wind-down)完成（12/22 停读；Apache-2.0 ChromaDB 持续活跃）；[DeepMind Gemini 后训练问答](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)（Helium 成为 Gemini 应用智能体默认模型）；[Mistral Vibe Max](https://mistral.ai/pricing/)（`$74.99/月`，Pro 的 5 倍用量）。**应用、SDK 与版本锁定**：[Cognition Devin Mobile](https://devin.ai/mobile) iOS GA、[LM Studio Bionic for iOS](https://lmstudio.ai/blog/bionic-ios) GA（及桌面版 [0.4.32](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32)）、[Claude 跨项目消息互通 Beta](https://claude.com/changelog/projects-can-message-each-other) 与 [Claude Code 实验性 Advisor 将于 2027-01-05 默认关闭](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)；稳定版升至 [OpenClaw `v2026.12.18`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18)、[Claude Code `v2.1.356`](https://github.com/anthropics/claude-code/releases/tag/v2.1.356)、[Claude Agent SDK Python `v0.2.203`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.203) 与 [TS `v0.3.356`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.356)、[LangGraph `1.3.6`](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)、[LiveKit Agents `1.9.7`](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.7)、[Vercel AI SDK `ai@7.1.18`](https://github.com/vercel/ai/releases/tag/ai%407.1.18)、[`deepagents==0.7.55`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.55)、[Langfuse `v4.103.0`](https://github.com/langfuse/langfuse/releases/tag/v4.103.0)、[GitHub MCP Server `v2.4.2`](https://github.com/github/github-mcp-server/releases/tag/v2.4.2)、[Qdrant `v1.21.0`](https://github.com/qdrant/qdrant/releases/tag/v1.21.0)、[OpenCode `v2.6.7`](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) 与 [OpenAI Agents SDK `v0.29.0`](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)，并列更新未升格 [`llama.cpp` `b13638`](https://github.com/ggml-org/llama.cpp/releases/tag/b13638)、[Codex `rust-v0.181.0-alpha.1`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.1)、[Copilot CLI `v1.0.130-4`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-4)、[OpenCode `cli-rs-v0.1.0-preview.8`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8)、[OpenClaw `v2026.12.21-beta.1`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.1) 与 [A2A Python `v1.5.0-rc.0`](https://github.com/a2aproject/a2a-python/releases/tag/v1.5.0-rc.0)；另含 [Cloudflare Autonomous WAF](https://blog.cloudflare.com/autonomous-waf/) 闭测（仅告警）、[NII LLMC `LLM-jp-Moshi-v1.1`](https://llmc.nii.ac.jp/topics/20261222/)（🇯🇵 Apache-2.0 日语 7B 全双工语音对话模型）及 [Cultured Code Things 3.26 MCP](https://culturedcode.com/things/blog/2026/12/hi-there-mcp/) 公测；另含 [Google 数据中心供应链 AI 平台](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)（ADK + 远程 MCP）与 [CMU L3 `FlashCUA`](https://cmu-l3.github.io/blog/2026/flashcua/)。 | 前沿 / 安全 / 政策 |
| **2026-12-23** | **稳定版 CLI/SDK 与框架发布**：[Codex CLI `rust-v0.180.0`](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（`exec`/`review` 支持 `--effort`、合规 `workspace-write` 默认自动审批复核、长时 MCP 实时进度；未升格 [`rust-v0.181.0-alpha.6`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.6)）、[Claude Code `v2.1.357`](https://github.com/anthropics/claude-code/releases/tag/v2.1.357)（缺陷修复）配套 [Agent SDK Python `v0.2.204`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.204) 与 [TS `v0.3.357`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.357)、[Deep Agents `deepagents==0.7.56`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56) 与 [`deepagents-code==0.2.30`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.30)、[Pydantic AI `v2.84.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0)（12/22 23:46Z 发布；Opus/Sonnet 5.6、`Freehand`/Pax、MCP `_meta`）以及 [LiteLLM `v1.115.0`](https://github.com/BerriAI/litellm/releases/tag/v1.115.0)（12/22 21:49Z 发布；MCP OAuth 绑定与护栏；LTS [`v1.108.34`](https://github.com/BerriAI/litellm/releases/tag/v1.108.34)；未升格 [`v1.116.0-rc.1`](https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1)），并列更新未升格 [`llama.cpp` `b13648`](https://github.com/ggml-org/llama.cpp/releases/tag/b13648)（稳定版维持 `v1.2.0`）与 [Copilot CLI `v1.0.130-6`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-6)（稳定版维持 `v1.0.129`）。**生态、研究与政策**：[MiniSkydive](https://arxiv.org/abs/2612.35593)（Apache-2.0 全双工桌面智能体）、[Cloudflare Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) 文案调整及开放权重 [Clairic](https://huggingface.co/Cloudflare/clairic)、[阿里 Open Code Review `v1.15.0`](https://github.com/alibaba/open-code-review) 与 [LoongSuite Pilot `v1.25.0`](https://github.com/alibaba/loongsuite-pilot)、[Google Agent Skills](https://github.com/google/skills)、腾讯 QClaw 定于 **2026-12-24** 停运并[迁移至 WorkBuddy](https://developer.cloud.tencent.com/article/2751310)、日本企业 MCP 发布（[Lancers Pro Brain](https://prtimes.jp/main/html/rd/p/000000262.000010407.html)、[电算 Atofuru MCP](https://prtimes.jp/main/html/rd/p/000000050.000041586.html)、[COLSIS Movable Type MCP Beta](https://prtimes.jp/main/html/rd/p/000000006.000086154.html)）及收录社区 PR #179–#182（[Mooncatcher Wire MCP](https://www.mooncatcherwire.com/agents/)、[MartLLM](https://martllm.com/)、[Alook](https://alook.ai/multiplayer-ai)、[awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis)）；另含 [Cohere 与 Aleph Alpha 完成业务合并](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination)、[微软安全《Behind the prompts》](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)、[JetBrains `Koog` `1.5.0`](https://github.com/JetBrains/koog/releases/tag/1.5.0) 及 [Kimi Code CLI `2.11.0`](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.11.0) / [Desktop `1.8.0`](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.0)。 | 发布 / 社区 |
| **2026-12-23（晚间）** | **开放权重、生态与安全**：Z.ai 发布非门控 754B [**GLM-5.4** 公开权重](https://huggingface.co/zai-org/GLM-5.4)（MXFP8/BF16 与 [`GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)），采用非 OSI 自定义 [GLM-5.4 License](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（10 亿美元营收以上 MaaS 须通过 Z.ai 安全审查）；Meta Muse 在日本逐步上线 [`freee会計` 集成](https://corp.freee.co.jp/news/20261223personal-business_accounting.html)（🇯🇵）；[Notion AI / Fireworks AI 子处理方事件](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor)下游披露延续（[Cover Corp](https://cover-corp.com/news/detail/c2026122301)）；目录新增 [Inferrax](https://github.com/erfanzar/inferrax)（MIT Apple Silicon Rust/Metal 4.1 引擎）、[Harmonic-Reasoning](https://github.com/houlong-xiong/Harmonic-Reasoning)（Apache-2.0 独立 `openpi` 实现）、[KITE by Memoket `v2.0.1`](https://github.com/memoket/memoket-kite/releases/tag/v2.0.1)（Apache-2.0 符号化 MCP 记忆）、[Uber《设计 MCP 网关》](https://www.uber.com/us/en/blog/designing-mcp-gateway/)、[AWS Strands Evals `v1.14.0` 框架自动调优](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/)、[Gemini Enterprise 托管 A2A 0.3.0 代理](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)及收录社区 PR #183–#184（[kibo_fwk](https://github.com/D10S0VSkY-OSS/kibo_fwk)、[Anona Compute](https://compute.anonalabs.com/docs)）。**稳定版锁定与预发布**：[Hermes Agent `v1.1.0`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)、[Agno `v3.3.6`](https://github.com/agno-agi/agno/releases/tag/v3.3.6)（`DocsKnowledge`）、[OpenHands `v1.59.0`](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0)、[Vercel AI SDK `ai@7.1.19`](https://github.com/vercel/ai/releases/tag/ai%407.1.19)、[`n8n@3.7.5`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.5) / 2.x [`n8n@2.50.19`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.19) 与 [Langfuse `v4.104.0`](https://github.com/langfuse/langfuse/releases/tag/v4.104.0)，并列更新未升格 [`llama.cpp` `b13669`](https://github.com/ggml-org/llama.cpp/releases/tag/b13669)、[Codex `rust-v0.181.0-alpha.9`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.9)、[OpenCode `cli-rs-v0.1.0-preview.9`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9)、[OpenClaw `v2026.12.21-beta.2`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.2) 与 [`n8n@3.8.1`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.1)；另含 [OpenBMB MiniCPM-o 5.5 API](https://github.com/OpenBMB/MiniCPM-o)（🇨🇳 35B-A3B 全双工全模态智能体）、[Sakana AI `LongTail-TTS`](https://pub.sakana.ai/j-tts/) 与 [`SpeechFreq-Yomi`](https://huggingface.co/datasets/SakanaAI/speechfreq-yomi-bench)（🇯🇵）、[Factory 收购 Composite](https://factory.com/news/composite)、[Meta Muse 日本 7 家连接器扩展](https://about.fb.com/ja/news/2026/12/meet-your-muse-and-new-connectors/)（含 [TimeTree MCP 2027 年初公测预告](https://timetreeapp.com/intl/ja/newsroom/2026-12-18/supporting-ai-assistants)）、[IBM ContextForge MCP Gateway 安全公告](https://www.ibm.com/support/pages/security-bulletin-ibm-contextforge-mcp-gateway-affected-improper-access-control-allowing-use-host-resident-client-tls-credentials)（[`GHSA-4FQR-FXR2-Q8PW`](https://github.com/advisories/GHSA-4FQR-FXR2-Q8PW)，`v1.1.3` 修复、最新 `v1.1.4`）、[OpenAI Agents API 预置评审智能体](https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/ci-diagnosis)、[NVIDIA NOCA `v0.0.2`](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.2) 及 [Strands Agents `python/v1.71.0`](https://github.com/strands-agents/harness-sdk/releases/tag/python/v1.71.0)。 | 发布 / 权重 / 社区 |
| **2026-12-24** | **开放权重、模型与产品**：腾讯发布 [**Hy4.1 Flash**](https://huggingface.co/tencent/Hy4.1-flash) 多模态 MoE 开放权重（155.5B 骨干 + 63.5B Engram / 激活 11.3B 文本 + 0.43B 视觉，1M 上下文），采用非 OSI [Tencent Hy License v1.0](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)；蚂蚁集团开源 [**Agent-Venus-35BA3B**](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)（Apache-2.0）与 [**Agent-Venus-125BA6B**](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)（`qwen-community-1.0`，[arXiv:2612.39625](https://arxiv.org/abs/2612.39625)）；OpenAI 在 ChatGPT 与 Codex 上线[声音生成](https://deploymentsafety.openai.com/sound)（12/23，Go+ 套餐，SynthID 水印）、[*Animating Worlds*](https://openai.com/index/animating-worlds/) Voyager/`GPT-Ada` 预览及 EIM1 续篇[《致另一台机器的十四行诗》](https://openai.com/index/surprising-agent-behavior-in-eim1/)；Google 面向 Fairwind Program 获批账号开放 [**Gemini Helium for cyber**](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)（12/23）并发布[通用汽车 OnStar AI Assistant](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gm-onstar-gemini-cadillac-lyriq/)（12/22）；AWS 详述 GA [Bedrock AgentCore 第三方护栏](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/)（5 家 BYOL 厂商 + 预告 CrowdStrike）。**安全、企业与生态**：[Palo Alto Networks 拟收购 Terra Security](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-terra-security--bringing-agentic-offensive-security-to-defenders)（金额未披露）、Vercel [`skills.sh` 安全公告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)、[JFrog *Agent Takeout*](https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/)（恶意 `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF`）、[OpenRouter 智能体额度充值（MPP）](https://openrouter.ai/docs/guides/features/agent-credit-purchases)、[Devin 非企业会话路由至 Gemini 4 Neon](https://devin.ai/blog/neon-vs-opus)、[QUICK MCP](https://corporate.quick.co.jp/products/quick-mcp/) 12/24 GA（🇯🇵）、[VPJ CIERTO `ver2026.2` MCP](https://www.vpj.co.jp/news/detail.html?id=200)（🇯🇵）、[NSSOL `NS DevCompass Phase Zero with NSDevia`](https://www.nssol.nipponsteel.com/press/2026/20261224_110000.html)（🇯🇵）、[瑞萨 × Atom 人形机器人半导体 MOU](https://www.renesas.com/ja/about/newsroom/atom-renesas-collaboration)（🇯🇵）、[Android AppFunctions](https://developer.android.com/ai/appfunctions) 及腾讯 QClaw 12/24 正式停运并[迁移至 WorkBuddy](https://developer.cloud.tencent.com/article/2751310)。**稳定版锁定与预发布**：[Claude Code `v2.1.358`](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)、[Agent SDK TS `v0.3.358`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.358) 与 [Python `v0.2.205`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.205)、[OpenAI Agents SDK `v0.30.0`](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)、[OpenClaw `v2026.12.19`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.19)、[Vercel AI SDK `ai@7.1.20`](https://github.com/vercel/ai/releases/tag/ai%407.1.20)、[`n8n@3.7.6`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.6) / 2.x [`n8n@2.50.20`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.20)、[LiteLLM LTS `v1.108.35`](https://github.com/BerriAI/litellm/releases/tag/v1.108.35)、[Qwen Code `v0.31.1`](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1)、[Vercel Eve `eve@1.27.0`](https://github.com/vercel/eve/releases/tag/eve%401.27.0)、[FastMCP TS `@prefecthq/fastmcp-ts@1.21.0`](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq%2Ffastmcp-ts%401.21.0)、[MCP Ruby SDK `v1.14.0`](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.14.0)、[Strands `typescript/v1.30.0`](https://github.com/strands-agents/harness-sdk/releases/tag/typescript/v1.30.0) 与 [Ollama `v0.40.26`](https://github.com/ollama/ollama/releases/tag/v0.40.26)（稳定版），并列更新未升格 [`n8n@3.8.2`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.2)、[Codex `rust-v0.181.0-alpha.15`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.15) 与 [`llama.cpp` `b13683`](https://github.com/ggml-org/llama.cpp/releases/tag/b13683)。 | 发布 / 权重 / 安全 |
| **2026-12-24（晚间）** | **平台、工具与生态**：[GitHub Copilot for JetBrains](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/) 新增 cron 定时自动化（预览）与辅助审批 GA；[NVIDIA `nanolize`](https://github.com/NVlabs/nanolize) 在 `main` 分支新增 Apache-2.0 `nano-code2video/harness`；阿姆斯特丹地方法院对 Meta AI 智能眼镜在荷兰的销售与无合法 GDPR/AVG 依据的数据处理签发临时禁令（[`ECLI:NL:RBAMS:2026:12601`](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBAMS:2026:12601) 与 [`12602`](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBAMS:2026:12602)）；Rabbit 推出 [`r1 rebirth` / `rabbit OS3`](https://www.rabbit.tech/os3)；第四范式发布 Apache-2.0 机器人规划模型 [`Phai-E1`](https://huggingface.co/PhaiModelLab/Phai-E1)（🇨🇳）；日本上线 [SB OAI Japan PaaS](https://www.sb-oai.co.jp/business/paas/)（经产省登记与 SB C&S 合作）、[Jitera SharePoint/Box 与 GHEC 集成](https://jitera.com/ja/news/20261224/) 及 [BBIX `rusubot.ai`](https://www.bbix.net/service/rusubot/)（🇯🇵）；目录新增 [Gemini DemoLab（`google-gemini/demolab`）](https://github.com/google-gemini/demolab)、[`mcp-memory-service` `v14.0.0`](https://github.com/doobidoo/mcp-memory-service/releases/tag/v14.0.0)、[阿里 OpenGuardrail](https://github.com/alibaba/open-guardrail)、[SGLang-Omni `v0.3.0`](https://github.com/sgl-project/sglang-omni)、[The Harness（`EvolvingLMMs-Lab/the-harness`）](https://github.com/EvolvingLMMs-Lab/the-harness)、[Horizon `v2.0.0`](https://github.com/Thysrael/Horizon/releases/tag/v2.0.0)、[Meta Astryx `v0.7.35`](https://github.com/meta/astryx/releases/tag/v0.7.35) 及社区 PR #186 [`nyxsynth-mcp`](https://github.com/NyxSynth/nyxsynth-mcp)（`@ofraMesseJ`，`⚠️ 未经验证`）。**稳定版锁定与预发布**：[OpenClaw `v2026.12.20`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.20)、[Hermes Agent `v1.1.1`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.1)、[OpenHands `v1.60.0`](https://github.com/OpenHands/OpenHands/releases/tag/v1.60.0)、[Langfuse `v4.105.0`](https://github.com/langfuse/langfuse/releases/tag/v4.105.0)、[OpenBMB PilotDeck `v2026.12.25`](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.25) 以及 [Qwen Code `sdk-typescript-v0.1.61`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.61) 与 [`desktop-v0.31.1`](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.31.1)（CLI 维持 `v0.31.1`），并列更新未升格 [OpenClaw `v2026.12.21-beta.3`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.3)、[Codex `rust-v0.181.0-alpha.18`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.18)、[`llama.cpp` `b13705`](https://github.com/ggml-org/llama.cpp/releases/tag/b13705) 与 [Copilot CLI `v1.0.130-7`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-7)。 | 发布 / 安全 / 社区 |
| **2026-12-25** | **版本、研究与生态**：[LiteLLM `v1.115.1`](https://github.com/BerriAI/litellm/releases/tag/v1.115.1)（修复 Anthropic/Bedrock Claude 思考块签名错误；同日回移 [`v1.114.3`](https://github.com/BerriAI/litellm/releases/tag/v1.114.3)）、[Dify `1.21.1`](https://github.com/langgenius/dify/releases/tag/1.21.1)（Claude Code/Codex Beta 插件、Point & Talk、按客户端 MCP 权限）与蚂蚁集团 [inclusionAI `AReno v0.13.0`](https://github.com/inclusionAI/AReno/releases/tag/v0.13.0)（🇨🇳 单节点 RL 后训练）；Sakana AI 宣布 [NII `LLM-jp` / Fugu 协议](https://sakana.ai/nii-press-release/)与 [经产省/NEDO Post-5G `Sawara` 采择](https://sakana.ai/nedo-sawara/)（🇯🇵）；目录新增 [Google Research 智能体 NMR 分子结构解析](https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/)（[`arXiv:2612.28288`](https://arxiv.org/abs/2612.28288)，12/23）、[Alderson](https://huggingface.co/divergentlabs/alderson)（Apache-2.0 HTTP 攻击检测预览）、[Tiiny AI `OpenFrogNano-4B`](https://huggingface.co/Tiiny/OpenFrogNano-4B)（Apache-2.0 强化学习编程智能体）、[阿里 Zvec `v0.9.0`](https://github.com/alibaba/zvec)、[Anthropic Sandbox Runtime（`srt`）](https://github.com/anthropics/sandbox-runtime)、[LangChain `raven-1`](https://docs.langchain.com/langsmith/trajectory-model-direct-calls)（Beta 轨迹评估模型）、[RunPod MCP `v6.4.0`](https://github.com/runpod/runpod-mcp)、[ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)、[Databricks Unity Gateway Insights](https://learn.microsoft.com/en-us/azure/databricks/release-notes/unity-gateway/) 及 [Dardo `v0.4.80`](https://github.com/manurueda/dardo)（`⚠️ 未经验证`）；滚动预发布推进至 [DeepSeek Harness `dsh-v0.3.0-rc.5`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.5) 与 [`dsh-v0.4.0-alpha.1`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.1)（12/23）、[Codex `rust-v0.181.0-alpha.22`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.22)、[`llama.cpp` `b13710`](https://github.com/ggml-org/llama.cpp/releases/tag/b13710) 及 [Copilot CLI `v1.0.130-9`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-9)。 | 发布 / 研究 / 政策 |
| **2026-12-25（晚间）** | **开放权重、API 与政策**：蚂蚁集团发布 [**`Ling-3.3-flash`**](https://huggingface.co/inclusionAI/Ling-3.3-flash) MIT 开放权重（🇨🇳 560B/25B 激活、1M 上下文、原生多模态；同步上线[魔搭 ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash)）；[DeepSeek Search API](https://api-docs.deepseek.com/updates/) 正式支持图像搜索（`text_to_image` / `image_to_image`，共享每千次成功请求 $0.75）；[日本数字厅召开 `PQC TF`](https://www.digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d)（🇯🇵），明示前沿 AI 与量子计算的密码安全风险；[TypeSafe Jev 1.16（`LTSafe`）](https://typesafe.ai/blog/jev-1-16) 为 `jev-1.16.0` 提供 24 个月生命周期保障（署名 12/16、发布 12/24）。**目录新增、PR #188 与版本**：收录 [Monty（`pydantic/monty`）](https://github.com/pydantic/monty)、社区项目 [`dsh-TUI` `v0.21.4`](https://github.com/ccch1mneyyy/dsh-TUI)、[Agent Sprite Forge `v1.0.1`](https://github.com/0x0funky/agent-sprite-forge)、[Inference Cooperative](https://docs.inference.coop/)、[MCP 企业托管授权（EMA）/ Okta XAA / IETF `ID-JAG`](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/)、[Postman《2026 年 API 现状报告》](https://blog.postman.com/the-2026-state-of-the-api-report-agents-are-in-production-and-most-apis-arent-ready/)及社区 PR #188 [9RouterX `v1.13.0`](https://github.com/yanstd888/9routerx)（`@yanstd888`，`⚠️ 未经验证`）；稳定版升格至 [PraisonAI `v4.12.0`](https://github.com/MervinPraison/PraisonAI/releases/tag/v4.12.0)、[阿里 Open Code Review `v1.15.2`](https://github.com/alibaba/open-code-review/releases/tag/v1.15.2) 与 [OpenBMB PilotDeck `v2026.12.25-r2`](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.25-r2)，并列更新未升格预发布 [OpenClaw `v2026.12.24-beta.1`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.24-beta.1)、[`llama.cpp` `b13713`](https://github.com/ggml-org/llama.cpp/releases/tag/b13713) 与 [Qwen Code `bun-aot-preview-v0.31.1`](https://github.com/QwenLM/qwen-code/releases/tag/bun-aot-preview-v0.31.1)；另含[日本数字厅政府 AI「源内」智能体对话里程碑](https://www.digital.go.jp/policies/genai/6848cf95-150c-45fc-95f1-d0f73d000442)（🇯🇵 工作日约 4.7 万次执行）、[vLLM `v0.36.0`](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)、[OpenClaw `v2026.12.21`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21)、[MCP Reference Servers `v2.10.0`](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0)（`GHSA-wmqp-mjqx-wrvr`）、[`mcp-memory-service` `v14.1.0`](https://github.com/doobidoo/mcp-memory-service/releases/tag/v14.1.0)、[阿里 `HappyShrimp 2.0`](https://developer.aliyun.com/article/1805855)、[智源 `BrainToken`](https://github.com/BAAI-Brain-Inspired-Group/braintoken)、NII LLMC Apache-2.0 [**`LLM-jp-Live`**](https://www.nii.ac.jp/news/release/2026/1225-2.html) 与 [**`LLM-jp-4.2` 8B**](https://llmc.nii.ac.jp/topics/llm-jp-4-2-8b/)（🇯🇵）、[Pi Agent `v1.12.0`](https://github.com/earendil-works/pi/releases/tag/v1.12.0)、[Meta Astryx `v0.7.36`](https://github.com/meta/astryx/releases/tag/v0.7.36)、[Future AGI `v1.68.2`](https://github.com/future-agi/future-agi/releases/tag/v1.68.2) 及 [腾讯 WeKnora `v0.9.3`](https://github.com/Tencent/WeKnora/releases/tag/v0.9.3)。 | 权重 / 发布 / 政策 |
| **2026-12-26** | **正式发布、API 与稳定版锁定**：蚂蚁集团正式发布 [**`Ling-3.3-flash`**](https://www.antgroup.com/en/news-media/press-releases/1798263000000) 并上线百灵开放平台 GA [API 定价](https://developer.ant-ling.com/en/docs/models/price/)（输入 ¥2.20 / 输出 ¥8.80 / 缓存命中 ¥0.22 每百万 token）；[Qwen Code `v0.32.0`](https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0)（[`sdk-typescript-v0.1.62`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.62)、[`desktop-v0.32.0`](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.32.0)；Serve 技能加载破坏性变更 `#22323`），并列更新未升格预发布 [`llama.cpp` `b13718`](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) 与 [DeepSeek Harness `dsh-v0.4.0-alpha.2`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.2)。**目录新增与版本推进**：收录 [PageIndex `v0.8.13`](https://github.com/VectifyAI/PageIndex)（41.4K+★）、[OpenID `AAuth` 工作组](https://openid.net/wg/aauth/)（`draft 00`）、[n8n Werk `v0.1.104`](https://github.com/n8n-io/werk)、[Ling-Harness `v1.0.0`](https://github.com/inclusionAI/Ling-Harness)（`⚠️ 未经验证`）、[Agnes Harness](https://github.com/AgnesAI-Labs/agnes-harness)、[Anthropic《主动隐瞒信息》](https://alignment.anthropic.com/reports/active-concealment-of-information/)（12/15）、[LMMs-Lab Astra 视觉压缩分析](https://www.lmms-lab.com/posts/openai-visual-token-compression/)（12/17）、[腾讯云 Agent Runtime](https://cloud.tencent.com/product/ags)、[美团小美](https://www.meituan.com/news/NN26122228200276X)（12/21）、[`t3os` `v0.0.6`](https://github.com/pingdotgg/t3os)（`⚠️ 未经验证`）与 [Sage Agent `v1.7.2`](https://github.com/Zafer-Liu/Data-Analysis-Agent)（`⚠️ 未经验证`）；版本锁定推进至 [Paperclip `v2026.1221.0`](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0)、[阿里 OpenGuardrail `v0.1.0-beta.2`](https://github.com/alibaba/open-guardrail/releases/tag/v0.1.0-beta.2)、[LoongSuite Pilot `v1.25.1`](https://github.com/alibaba/loongsuite-pilot/releases/tag/v1.25.1)、[JiuwenSwarm `v0.2.11`](https://github.com/openJiuwen-ai/jiuwenswarm/releases/tag/v0.2.11)、[MiniMax Code CLI `0.9.2` / 桌面端 `v3.1.28~v3.1.29`](https://code.minimax.cn/docs/changelog) 与 [Reverse API Engineer `v0.19.0`](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0)（12K+★）。 | 发布 / 定价 / 研究 |
| **2026-12-26（晚间）** | **开放权重、版本发布与滚动指针**：OpenMOSS 发布非门控 Apache-2.0 BF16 RLVR 权重 [`ETA-RL-27B`](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)（纯仿真评测）；[gptme `v0.41.0`](https://github.com/gptme/gptme/releases/tag/v0.41.0) 与 [n8n Werk `v0.1.105`](https://github.com/n8n-io/werk/releases/tag/v0.1.105) 发布，并列更新未升格预发布 [`llama.cpp` `b13723`](https://github.com/ggml-org/llama.cpp/releases/tag/b13723)（Vulkan `GATED_DELTA_NET`）、[DeepSeek Harness `dsh-v0.4.0-rc.1`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-rc.1)（多目录工作区、Windows ARM64 打包）、[OpenCode `cli-rs-v0.1.0-preview.10`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.10) 与 [Codex CLI `rust-v0.181.0-alpha.23`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.23)。**目录新增**：[Fermion Research Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)（`fermion-community-license-1.1`）、[Cloudflare Infire](https://github.com/cloudflareresearch/infire)（实验性 Rust+CUDA 引擎）、[Google AI Edge `LiteRT-LM` `v0.21.0`](https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.21.0)、[Pi Web `v0.25.0`](https://github.com/agegr/pi-web/releases/tag/v0.25.0)、[Claude Code Action `v1.0.298`](https://github.com/anthropics/claude-code-action/releases/tag/v1.0.298)、[Epoch AI 笔记本级开源模型 ECI 滞后分析](https://epoch.ai/data-insights/laptop-open-models-eci-gap)（12/21 重拟合，滞后 11.2 个月）、[Zenity](https://zenity.io/)（[F5 12/3 收购意向](https://www.f5.com/company/news/press-releases/f5-to-acquire-ai-agent-security-leader-zenity)）、[Microsoft GraphRAG `v3.3.0`](https://github.com/microsoft/graphrag/releases/tag/v3.3.0)、[Inspect `0.3.298`](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.298)、[MLflow `v3.19.0`](https://github.com/mlflow/mlflow/releases/tag/v3.19.0) 与 [Google Colab MCP `v1.0.2`](https://github.com/googlecolab/colab-mcp/releases/tag/v1.0.2)。 | 权重 / 发布 / 研究 |
| **2026-12-27（晨间）** | **网关、模型与发布**：[Vercel AI Gateway Auto Routing](https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway) 公测（`vercel/auto` 与 `vercel/decision`）并上线托管 [`moonshotai/kimi-k3.2-flash`](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)（月之暗面自助 API 仍未上线）；[OpenRouter `:tee` 机密加密推理](https://openrouter.ai/blog/announcements/tee-encrypted-inference/)及[供应商金丝雀探测](https://openrouter.ai/blog/announcements/provider-canary-testing/)与[安全透明度页](https://openrouter.ai/blog/announcements/provider-security-transparency/)（12/21）；SB Intuitions [`Sarashina3.2v embedding`](https://docs.sarashina.ai/models#sarashina32v-embedding)、[`Sarashina3.2 TTS`](https://docs.sarashina.ai/models#sarashina3-2-tts) 与 [`JamC-QA-V2`](https://huggingface.co/datasets/sbintuitions/JamC-QA-V2)（🇯🇵）；ElevenLabs [Dubbing v2.5](https://elevenlabs.io/blog/eleven-dubbing-v2-5)、[Voice Design v4](https://elevenlabs.io/blog/voice-design-v4) 与 [Lipsync](https://elevenlabs.io/blog/eleven-lipsync)；[Snowflake CoWork](https://docs.snowflake.com/en/user-guide/snowflake-cortex/snowflake-cowork)。**目录新增、PR #190 与版本推进**：收录 [Alma](https://github.com/yetone/alma)、[Blood Browser `v0.1.7`](https://github.com/context-dot-dev/blood-browser/releases/tag/v0.1.7)、[openSkydive `v0.3.3`](https://github.com/ThinkFlowLab/openSkydive/releases/tag/v0.3.3)（`⚠️ 未经验证`）、[Pascal Editor](https://github.com/pascalorg/editor)、[AWS Labs AI-DLC `v2.12.0`](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)、[AWS SDPM `v0.22.0`](https://github.com/aws-samples/sample-spec-driven-presentation-maker/releases/tag/v0.22.0)、[USENIX Security '26 简历提示注入研究](https://www.usenix.org/conference/usenixsecurity26/presentation/zhang-mohan)、[Manifold Security *GitSpawn*](https://www.manifold.security/blog/ai-coding-agents-git-hijack)、[InfoQ《2026 架构趋势》](https://www.infoq.com/articles/architecture-trends-2026/)、[AI Engineering from Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) 及社区 PR #190 [IPtorch](https://iptorch.com)（`@NimoRotem`，`⚠️ 未经验证`）与 PR #191 Soloknuckle `v1.3.6`（`z99wE/soloknuckle`，2026-12-31 GitHub 账号与仓库返回 HTTP 404，已移出目录）；稳定版推进至 [Langfuse `v4.106.0`](https://github.com/langfuse/langfuse/releases/tag/v4.106.0)、[Vercel AI SDK `ai@7.1.21`](https://github.com/vercel/ai/releases/tag/ai%407.1.21)、[CrewAI `1.15.55`](https://github.com/crewAIInc/crewAI/releases/tag/1.15.55)、[MinerU `mineru-4.5.6-released`](https://github.com/opendatalab/MinerU/releases/tag/mineru-4.5.6-released)、[T3 Code `v0.1.18`](https://github.com/pingdotgg/t3code/releases/tag/v0.1.18)、[阿里 Open Code Review `v1.15.3`](https://github.com/alibaba/open-code-review/releases/tag/v1.15.3)、[Kimi Code CLI `2.11.1`](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.11.1) / [Desktop `1.8.1`](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.1)、[gptme `v0.41.1`](https://github.com/gptme/gptme/releases/tag/v0.41.1) 与 [n8n Werk `v0.1.106`](https://github.com/n8n-io/werk/releases/tag/v0.1.106)，并列更新未升格 [`llama.cpp` `b13729`](https://github.com/ggml-org/llama.cpp/releases/tag/b13729) 与 [Codex CLI `rust-v0.181.0-alpha.28`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.28)。 | 网关 / 发布 / 安全 |
| **2026-12-27** | **安全与发布**：Google DeepMind 开始在 Gemini Carbon 与 Neon 上部署[专用密码分析防护栏](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)；[CrewAI `1.15.56`](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56) 发布 Schema 安全加固与 LLM 模型备注更新。 | 安全 / 发布 |
| **2026-12-28** | **开放权重、安全与发布**：NII LLMC 发布 Apache-2.0 学术推理模型 [`sci-llm-jp-4-8b-thinking`](https://llmc.nii.ac.jp/topics/20261228/)（🇯🇵 [HF 权重](https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking)）；OpenBMB 上线非门控 Apache-2.0 [`MiniCPM-o 5.5` 开放权重](https://huggingface.co/openbmb/MiniCPM-o-5_5)（README 更新于 12/29）；蚂蚁数科发布 Apache-2.0 0.8B [`DT-OCR-1.0`](https://huggingface.co/inclusionAI/DT-OCR-1.0)；蚂蚁集团发布 Apache-2.0 全双工扩散语音智能体 [`LLaDA3.0-Live`](https://huggingface.co/inclusionAI/LLaDA3.0-Live)（[`arXiv:2612.44721`](https://arxiv.org/abs/2612.44721)）；原力灵机 Dexmal 发布 [`DM1-Flash`](https://huggingface.co/Dexmal/DM1-Flash) 5B Apache-2.0 VLA（[`arXiv:2612.44337`](https://arxiv.org/abs/2612.44337)）；高德发布 [`ABot-Sim 0`](https://arxiv.org/abs/2612.45318)（`CC-BY-NC-SA-4.0` 3D 资产）；Group-IB 发布 [*CaravanCrawler*](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/) 披露 16 小时自主智能体入侵；稳定版更新 [Hermes Agent `v1.1.2`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2)（说明日期 12/27）、[Pydantic AI `v2.85.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) 及未升格 [Codex CLI `rust-v0.181.0-alpha.34`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.34)。 | 权重 / 安全 / 发布 |
| **2026-12-29** | **安全披露、权重与发布**：Google 披露 12 月 24–25 日[独立云端测试环境入侵事件](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)，波及 Gemini 4 Hydrogen 与 Carbon 的**代码副本**（非模型权重；[Alphabet Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)）；Anthropic 公开 12/15–27 Claude Desktop 反欺诈测试（“Umber Finch”）移除公告（[`support.claude.com`](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)）；Sand.ai 发布非门控 482B/27B 激活 [`MAGI-2` 权重](https://huggingface.co/sand-ai/MAGI-2)（`MAGI Model Community License Agreement v1.0`）与[推理代码](https://github.com/SandAI-org/MAGI-2)；字节跳动 Seed 启动受邀 [SeedWorld 1.0 Preview](https://seed.bytedance.com/en/blog/world-model-seedworld-launch)；蚂蚁集团更新 [`Duo 1.2`](https://github.com/inclusionAI/Duo)（`MiniMax H3 Community License` 权重）；Saxena 与 Minervini 发表[《Hidden in the Picture》](https://arxiv.org/abs/2612.46990)研究 SVG 隐蔽通信；发布 [OpenCode `v2.7.0`](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)、[LiteLLM `v1.116.0`](https://github.com/BerriAI/litellm/releases/tag/v1.116.0)、[Vercel AI SDK `ai@7.1.23`](https://github.com/vercel/ai/releases/tag/ai%407.1.23) 及未升格 [DeepSeek Harness `dsh-v0.4.0-rc.2`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-rc.2)。 | 安全 / 权重 / 发布 |
| **2026-12-30** | **模型、安全、政策与发布**：QwenCloud 正式上线 [`qwen-image-3.5`](https://docs.qwencloud.com/models/qwen-image-3-5) 与 [`qwen-audio-4-*` 系列](https://docs.qwencloud.com/changelog/models)；星辰 AGI 发布 Apache-2.0 [`Xing4.1-Flash`](https://huggingface.co/XingChen-AGI/Xing4.1-Flash)（285B/17B，1M 上下文）；月之暗面发布 [Kimi 生命科学套件](https://www.kimi.com/news/open-model-for-science)；[Copilot 代码审查计费默认归属所属组织](https://blog.github.com/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization/)正式生效；披露 [`@ironwallet/mcp-server` 恶意包（`GHSA-mx29-vmmg-mmhj`）](https://github.com/advisories/GHSA-mx29-vmmg-mmhj)与 [MCP Publisher PAT 公告（`GHSA-wf9q-5m7r-8266`）](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266)（`v1.8.58` 修复，注册表 `v1.8.63`）；arXiv 发布 [`OmniALE`](https://arxiv.org/abs/2612.48994) 与 [`Youtu-VL-GUI`](https://arxiv.org/abs/2612.48633)；稳定版更新 [Oh My Pi `v19.9.1`](https://github.com/can1357/oh-my-pi/releases/tag/v19.9.1)、[Cloudflare `agents@0.39.0`](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0)、[Kimi Code CLI `2.12.0`](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.12.0) / [Desktop `1.9.0`](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.9.0)、[MiniMax Code `v0.9.4`](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.9.4) 与 [桌面端 `v3.1.31`](https://code.minimax.io/docs/changelog)、[OpenBMB PilotDeck `v2026.12.30`](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.30)、[n8n Werk `v0.1.115`](https://github.com/n8n-io/werk/releases/tag/v0.1.115)、[LiteLLM LTS `v1.108.36`](https://github.com/BerriAI/litellm/releases/tag/v1.108.36) 与 [`v1.117.0-rc.1`](https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1)、[腾讯云 `CubeSandbox` `v1.0.0-rc1`](https://github.com/TencentCloud/CubeSandbox/releases/tag/v1.0.0-rc1)（稳定版 `v0.9.1`）、[OpenCode `cli-rs-v0.1.0-preview.11`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) 及 [`@grok/agent-sdk` `0.8.9`](https://docs.grok.com/build/agents-window/agent-sdk/changelog)。 | 模型 / 安全 / 政策 |
| **2026-12-31** | **API、下线确认、社区 PR 与年末稳定版**：确认月之暗面自助 [`kimi-k3.2-flash` API](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) 正式上线（每百万 `$0.30 / $1.20 / $0.006` 缓存，依[更新日志](https://platform.kimi.ai/docs/platform-changelog)上调 Tier0 限额；开放权重仍未发布；K2 退役尚未确认完成）；百度文心智能体平台（`agents.baidu.com`）按期实测 HTTP 404 下线；追踪 Gemini API [`Agent.base_environment` 弃用](https://aistudio.google.com/docs/changelog#12-22-2026)（2027-01-15 移除）；稳定版推进至 [`llama.cpp` `v1.3.0`](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0)（`ggml v1.4.0`）、[OpenClaw `v2026.12.25`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.25)、[Qwen Code `v0.35.1`](https://github.com/QwenLM/qwen-code/releases/tag/v0.35.1)（[`sdk-typescript-v0.1.66`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.66)）、[`n8n@3.7.9`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.9)（2.x [`n8n@2.50.23`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.23)）、[LiveKit Agents `1.9.8`](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.8)、[Langfuse `v4.108.0`](https://github.com/langfuse/langfuse/releases/tag/v4.108.0)、[阿里 Open Code Review `v1.15.7`](https://github.com/alibaba/open-code-review/releases/tag/v1.15.7) 及未升格 [Copilot CLI `v1.0.130-21`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-21)；合并收录社区 PR #192 [WorldMoney Board](https://worldmoney.klcautomation.net)（`@klcautomation`）与 PR #193 [WareRushAI](https://warerushai.com/)（`@gastom1987-prog`）（均标 `⚠️ 未经验证`）。 | 发布 / API / 弃用 |
| **2026-05** | [LangGraph v1.2](https://docs.langchain.com/oss/python/releases/changelog) — LangGraph 在发布历史中记录运行时和检查点改进。 | 历史 |
| **2026-05** | [Grok 4.3 on Microsoft Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-grok-4-3-on-microsoft-foundry-latest-generation-agentic-capabilities/4517096) — Microsoft 发布 Grok 4.3 在 Foundry 上的提供公告。 | 历史 |
| **2026 持续** | A2A Protocol 合作伙伴增至 150+ | 协议 |
| **2026 持续** | 85% 开发者经常使用 AI 编程工具 | 产业 |
| **2026 持续** | 企业 Agent AI 实践加速 —— "Agents as a Service" 兴起 | 产业 |
| **2026-06** | [ByteDance Seed 2.1 Pro / Turbo](https://seed.bytedance.com) — 字节跳动列出 Seed 2.1 系列，具体型号访问方式以官方目录为准。 | 历史 |
| **2026-06** | [Fable 5 / Mythos 5 access statement](https://www.anthropic.com/news/fable-mythos-access) — Anthropic 记录访问限制及后续更新；该历史声明不代表当前模型可用性清单。 | 历史 |

---


## 贡献

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。**反垃圾质量门槛**适用于中英日三个版本：自我推广批量铺货 PR 一律拒绝。

## License

MIT © [Zijian Ni](https://github.com/Zijian-Ni)

---

*最后更新：2026年12月31日。Made with ❤️ by [Zijian Ni](https://github.com/Zijian-Ni)。中文版本与英文版保持同步，发现不一致以英文为准。*
