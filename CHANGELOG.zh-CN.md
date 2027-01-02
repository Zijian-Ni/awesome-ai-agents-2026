# 更新日志

**Awesome AI Agents** 的所有重要变更都记录于此。
格式：`YYYY-MM-DD  +Added  -Removed  ~Changed`。

### 2027-01-02 (Desk audit) — Sonnet 5.6 版本、Kimi 上下文、Dify 升级与 AWS 链接

2027-01-02 对照现行来源复核。英文、中文、日文 README 改了场景注意项、六条配方栈和对比单元格。

**~变更**

- **场景指南 — 至少 500K token 上下文。** Sonnet 选项改为 Claude Sonnet 5.6，1M 上下文，每百万输入/输出 token 与 Sonnet 5.5 同为 $2/$10（[模型](https://www.anthropic.com/claude/sonnet)）。
- **场景指南 — 表单提交后的工作流。** Dify 注意项保留 Apache-2.0 与稳定版 1.21.1（2026-12-25）。滚动升级先升级 resume workers，并最后回滚它们。Graphon 0.10.0 会写入 v4 暂停检查点，1.21.0 上的 workers 无法读取，因此在升级后的组件保存暂停之前，先排空旧消费者（[发布](https://github.com/langgenius/dify/releases/tag/1.21.1)）。
- **场景指南 — Kimi K3.1 Pro。** 两处注意项现写明 K3.1 Pro 模型卡的许可名是 `kimi-k3.1-pro`（`other`）。K3 模型卡仍是 `kimi-k3`。`new_version` 仍是 `moonshotai/Kimi-K3.1-Pro`（[K3.1 Pro 模型卡](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/README.md)、[K3 模型卡](https://huggingface.co/moonshotai/Kimi-K3/raw/main/README.md)）。
- **技术栈配方。** 企业级 RAG、语音助手流水线、浏览器自动化、Text-to-SQL、SRE / 事故 Agent、联网研究 Agent 的 Stack 单元格现为 Claude Sonnet 5.6（[模型](https://www.anthropic.com/claude/sonnet)）。
- **对比表 — 中文大模型。** Kimi K3 与 Kimi K3.1 Pro 的上下文字段为 1M（[模型列表](https://platform.kimi.ai/docs/models)、[参数参考](https://platform.kimi.ai/docs/api/models-overview)）。
- **对比表 — Agent 安全工具。** AWS Greenlight 链接为 [https://aws.amazon.com/greenlight/](https://aws.amazon.com/greenlight/)。状态仍是预览（[用户指南](https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html)）。AWS Continuum 链接为 [https://aws.amazon.com/continuum/](https://aws.amazon.com/continuum/)。状态仍是 preview。
- **对比表 — 评估与可观测性。** CloudWatch Omni 的提示词管理单元格改为部分支持。Omni Web UI 中提示词管理为否，IDE 扩展中为是（[文档](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/omni-monitor-ai-agents.html)）。评测仍是部分支持。

### 2027-01-02 (PM) — ProjectDiscovery 复盘、Plaud 事件、Arcee Neo、MOBIUS-1、GR00T 2 RoboDojo、TRELLIS.3、Xiaomi-Robotics-1/2、Meta-Infer、MCP Servers `v2.11.0`、Agnes 3.1 API 定价与晚间版本同步 (en/zh/ja)

三语目录各从 2,020 条增至 **2,045 条**，涵盖 38 个分类与年度精选（本轮 +25 条新增、基础大模型下新增 2 个厂商小节、跨 EN/ZH-CN/JA 同步更新 18 项既有条目 / 共 22 处目录位置，并新增 1 行 `2027-01-02` 时间线）。实时复核 GitHub 确认当前为 0 个开放 PR、0 个开放 Issue。

**+新增**

- **基础模型、3D 与具身智能。** 基础大模型新增 2 个厂商小节：**Arcee AI**（**Arcee Neo-Flash-Base** `arcee-ai/Neo-Flash-Base`，426B / 13.19B 激活权重，与 **Arcee Neo-Lite-Base** `arcee-ai/Neo-Lite-Base`，206B / 4.07B 激活，均为 2027-01-01 非门控非 OSI OpenMDW-1.1 预训练基座，未做指令微调）与 **vLLM Semantic Router（MOBIUS）**（**MOBIUS-1（30B）** `vllm-sr/mobius-1` 总计约 28.4B / 26.51B 语言模型，与 **MOBIUS-1 Flash** `vllm-sr/mobius-1-flash` 约 7.94B BF16，均为非门控 Apache-2.0 多模态决策模型）。多模态 AI 新增 **Microsoft TRELLIS.3**（`microsoft/TRELLIS.3`、`arXiv:2612.49085`，仅发布 MIT 形状推理代码，预训练权重尚未公开发布/待审批）；Physical AI 新增 4 项：**NVIDIA GR00T 2 RoboDojo 检查点**（`nvidia/gr00t2-robodojo`，2027-01-02 非门控非 OSI OpenMDW-1.1 权重，与 Apache-2.0 Isaac GR00T N1.7 区分）、**Native-RUA**（`WZDTHU/NativeRUA`、`arXiv:2612.28879`，Apache-2.0 代码与非门控 9B HF 权重，训练数据受限）、**Xiaomi-Robotics-1（XR-1）**（`XiaomiRobotics/Xiaomi-Robotics-1`、`arXiv:2607.15330`，Apache-2.0 代码与非门控 HF 权重）及 **Xiaomi-Robotics-2（XR-2）**（`robotics.xiaomi.com/xiaomi-robotics-2.html`，2026-12-30 官方研究页，权重/论文/API 待发，`XiaomiRobotics/Xiaomi-Robotics-2` 仅含框架骨架，并注明 Composite-Unseen 44.8% 对比 GPT-6.2-Astra 61.1%）。
- **安全事件、合规政策与漏洞公告。** 新增 **ProjectDiscovery — 2027 年 1 月 1 日内部 AI 智能体供应链事件与 Nuclei `v3.12.0`**（`projectdiscovery.io/blog/post-mortem-1-january-2027-incident`，针对在 `nuclei-templates v10.5.6` 窗口使用 `-code` 用户的 `nuclei v3.12.0` 密钥轮换版本）、**Plaud AI — AWS 云存储网络安全事件**（`security.plaud.ai/notice`，2026-12-31 披露，已修复）、**Anthropic — 协调漏洞披露（CVD）30 天时限**（`anthropic.com/research/coordinated-vulnerability-disclosure-timelines`，2027-01-01 生效：高危/严重 30 天、其他 45 天）、**Google — 生成式 AI 禁止使用政策更新（预览）**（`policies.google.com/terms/generative-ai/use-policy/update`，2027-01-05 生效）、**MCP Inspector — 内存耗尽安全公告（`GHSA-hw5f-c6cc-f6q2`）**（已于 `2.22.0` 及终版 `1.0.11` 修复；v1 已于 2027-01-01 停止维护）、**`@agent-infra/mcp-server-filesystem` — 路径穿越与未认证 HTTP 安全公告（`CVE-2026-150238` / `GHSA-gfx5-pwxj-c2j7`）**（与官方 `@modelcontextprotocol/server-filesystem` 区分；直接核查 npm `1.2.30` 压缩包确认 `startsWith()` 前缀碰撞仍未修复，并列记录 `CVE-2026-81735` / `GHSA-p68p-fq8j-3639`）及 **Diel Cloud（原 Aeon；`aeonfun/diel-cloud`）**（MIT `v0.2.0`）。
- **框架、记忆、推理引擎、编程、CUA、语音与托管。** 新增 **OpenFactory（Agently）**（`AgentlyLabs/OpenFactory`，MIT `v1.36.0`）、**Spool**（`matt-quant-heads-io/spool`，`⚠️ 未经验证`，MIT）、**Hindsight Flywheel**（`hindsightai/flywheel`，MIT，与 `hindsightai/hindsight` 区分）、**Meta-Infer（Meta-Stone / 是石科技）**（`Meta-Stone-AI/Meta-Infer`，Apache-2.0 `v1.0.0`，采用官方 Release Note 的 1.66–2.79× 对比 SGLang `v1.0.1` 厂商自报数据并剔除未核实二手媒体“近 10 倍”说法）、**Impeccable**（`pbakaus/impeccable`，Apache-2.0 标题含 beta 的 `skill-v4.13.24`）、**Bungee**（`sherwinvishesh/bungee`，Apache-2.0 `v1.0.0`）、**SkydiveLight**（`skydivelight/SkydiveLight`，`⚠️ 未经验证`，Apache-2.0）、**FunASR**（`modelscope/FunASR`，MIT 工具包 `v1.5.0`，权重另受 `MODEL_LICENSE` v1.1 约束）及 **Paddock**（`wenfengwang/paddock`，`⚠️ 未经验证`，双许可：服务端/守护进程/CLI 为 AGPL-3.0-only，SDK 为 Apache-2.0，1.0 前破坏性版本 `v0.3.3`）。

**~变更**

- **披露补全、定价、日期勘误与句法修复。** 为 **Agnes 3.1 Pro 与 Agnes 3.1 Flash** 补充经一手核实的国际站 API 定价（`wiki.agnes-ai.com/en/docs/pricing`）、`灰度上线（Limited rollout）`状态、Flash `$0` 天使用户限时免费及 Sapiens AI / Agnes AI（爱思科技）归属；为 **Anthropic — Sift** 补充受影响界面与时间段、`≥ 1.260709` 移动端升级提示及明确排除范围（API、Bedrock、Vertex AI、Foundry、Claude Code CLI、第三方模式、政府版）；在纽约 RAISE / 科州 SB26-189 条目补充已生效的 **科罗拉多州 HB26-1263**（并在 `2027-01-02` 时间线记录加州 7 项数据中心透明度法案生效）；为 **腾讯云 CubeSandbox**（沙箱与中国生态两处）补充 `<0.5.1` 的 **`CVE-2026-120699` / `GHSA-8frp-jfpv-5vhv`** 与 **`GHSA-h742-mfwr-h2j4`** 安全警示；勘误 **Uni-merge** 发布日期（`2026-12-30/31` HF 权重与 `2027-01-01` README 同步）并补记 `Uni-Merge-Qwen3.5-9B-Embodied-9in1`；为 **蚂蚁集团 `LLaDA3.0-Live`** 补充模型卡指标与 58.40% 方言控制短板；为 **SMAT** 补充 MSRA/华科/复旦归属并确认 `github.com/microsoft/SMAT` 仍为 404；在更新 **Qwen Code** 版本的同时修复 EN/ZH-CN/JA 三语中缺失括号/断句错误。
- **稳定版与预发布指针。** 推进 **MCP Reference Servers** `v2.10.0` → **`v2.11.0`**（破坏性 `server-filesystem@3.0.0`、`mcp-server-git`/`fetch` `2027.1.1` 修复 `GHSA-767g-jfjh-q6cm` 与 `GHSA-787h-3pcj-2q7j`）、**Official MCP Registry** `v1.8.69` → **`v1.8.70`**、**Qwen Code** `v0.36.0` → **`v0.36.1`** 与 `sdk-typescript-v0.1.68`、**MS-Agent（ModelScope）** `v1.7.0` → **`v1.7.1`**、**ReMe** → 破坏性 **`v0.5.0`**（`ReMeFS`）、**Nuwax Agent OS** `v3.3.0` → **`v3.4.2`**、**qOntology** `v1.1.6` → **`v1.1.8`** 与 **GuaDa AI** `v1.0.17` → **`v2.0.0`**。更新未升格预发布注记：**`llama.cpp`** `b13893` → **`b13895`**（稳定版维持 `v1.3.0`），以及 **OpenClaw** `v2027.1.1-beta.1` 配对 Mac/Linux 默认托管聊天提示（稳定版维持 `v2026.12.27`）。一手核实 QwenCloud 的 `kimi-k2.5` / `MiniMax-M2.5` 下线时间为 2027-03-01（非 2027-01-01），继续将未证实二手/传闻/非商用线索留在待核列表。

### 2027-01-01 (PM) — Agnes 3.1、Marlin、Macaron v1.1、ATIF v2.0、纽约 RAISE / 科州 SB26-189、Codex 遥测确认与晚间版本同步 (en/zh/ja)

三语目录各从 1,997 条增至 **2,020 条**，涵盖 38 个分类与年度精选（本轮 +23 条新增、基础大模型下新增 3 个厂商小节、跨 EN/ZH-CN/JA 同步更新 16 处既有条目含重复位置，并更新/新增 5 行时间线）。实时复核 GitHub 确认当前为 0 个开放 PR、0 个开放 Issue。

**+新增**

- **基础模型与 4D 生成。** 基础大模型新增 3 个厂商小节：**Agnes 3.1 Pro**（`Agnes-AI/Agnes-3.1-Pro`，非 OSI Qwen Community License 1.0）与 **Agnes 3.1 Flash**（`Agnes-AI/Agnes-3.1-Flash`，Apache-2.0），明确区分 `AgnesAI-Labs/agnes-harness` 且不采信仅见媒体的未核实定价；**Marlin-4B 与 Marlin-9B**（`SimeronAI/Marlin-4B`、`simeronAI/marlin`、`arXiv:2612.39723`，Apache-2.0 匹配 Apache-2.0 Qwen3.5 基座，`Marlin-4B-Dory` 适用 OpenMDW-1.1）；以及 QwenCloud 国际站托管的第三方模型 **MindLab Macaron v1.1 Venti Ultra 与 Venti Max**（`docs.qwencloud.com/models/macaron-v1-1-venti-ultra-by-mindlab`）。视频生成小节新增 **Meta ActionMeshV2**（`facebookresearch/ActionMeshV2`、`arXiv:2612.29558`，FAIR Noncommercial Research License v1）。
- **协议标准、框架、编程、CUA、机器人、基准与文档解析。** 新增 **ATIF v2.0**（`harbor-framework/atif`，Apache-2.0 `python-v2.0.0`）、**MCP 文件上传扩展**（`modelcontextprotocol/experimental-ext-file-uploads`，实验性 Apache-2.0）、**NVIDIA NeMo Relay**（`NVIDIA/NeMo-Relay`，Apache-2.0 `1.0.1`）、**Google Agents CLI**（`google/agents-cli`，Apache-2.0 `v1.19.0` 及未升格 `v2.0.0a2`）、**MatterBench**（`MatterBench/MatterBench`，Apache-2.0，arXiv 审稿中）、**Innata-0**（智源 BAAI，`arXiv:2611.30254`，保留 RoboCasa365 未完成闭环复现提示并归并 `Innata-0-Hand`）、**NavInOne-8B**（商汤 SenseNova，`⚠️ 未经验证`，SR 11.40）、**阿里 `page-agent`**（MIT）、**BUA Dive**（`AliSharjeell/BUADive`，`⚠️ 未经验证`，MIT `v6.0.1`）、**`blood-phone`**（`lusor-ai/blood-phone`，MIT `v0.4.0`，与 AGPL `lusor-ai/lusor` 区分）、**`DSH-Grind`**（`SenmuuuuW/dsh-Grind`，`⚠️ 未经验证`，MIT `v0.5.4`）、**Multi-Agent CAD**（`Pan-Chera/Multi-Agent-CAD`，MIT `v1.0.0`，最近推送 2026-11-04）与 **Infinity-Parser3-Preview**（`infly/Infinity-Parser3-Preview`，Apache-2.0 预览）。
- **安全与法规政策。** 新增 **Anthropic — Claude 年龄核验（加州、科州、纽约州）**（`support.claude.com/en/articles/15171100-age-assurance-on-claude`，2027-01-01 生效）、**纽约州 RAISE 法案（NY DFS DIGIT）与科罗拉多州 SB26-189**（`dfs.ny.gov/digit/Frontier-Developers`、`leg.colorado.gov/bills/sb26-189`，2027-01-01 生效）、**CIS MCP Server Benchmark**（`cisecurity.org/benchmark/ai-benchmarks`，GA `v1.0.1`）、**Trapman**（`colombo-77/Trapman`，`⚠️ 未经验证`，Apache-2.0 `v1.0.5`）与 **`agentaudit`**（`abdelrahmanwesamgad/agentaudit`，源码可用 MIT + Commons Clause v1.0，`v0.1.33`）。

**~变更**

- **安全确认与一手补漏。** 将 **Codex Desktop — Git diff 遥测事件**（`openai/codex#71902`）从未验证更新为厂商已确认，补充 Mooth macOS 复现与 OpenAI `@thsottiaux` 2026-12-31 禁用及服务端丢弃确认（Issue 仍开放；历史删除完成度与 VS Code 扩展未证实）。补充四项一手核实更新：**Grok 4.7**（[美国区域端点](https://docs.grok.com/developers/advanced-api-usage/regions) `us.api.grok.com/v1`，+10% 溢价支持 `grok-4.7`/`grok-4.6`）、**Firecrawl**（12/28 [Alexandria People Search](https://www.firecrawl.dev/changelog/people-search)）、**Unsloth**（`v0.1.945-beta`，**Unsloth Creative Studio**）及 **Microsoft Agent Framework**（`python-1.26.0` 宣布旧实验性记忆 API 于 2026-12-31 后弃用移除）。复核确认三语版 Claude Code 已包含 2027-01-05 实验性 Advisor 默认关闭说明。
- **稳定版与未升格预发布指针。** 推进 **Official MCP Registry** `v1.8.66` → **`v1.8.69`**、**Hermes Agent** `v1.1.2` → **`v1.1.3`**、**OpenClaw** `v2026.12.26` → **`v2026.12.27`**（框架、个人智能体及场景指南版本注记）、**MiniMax OpenAgentCore** `v0.28.0` → **`v0.29.1`**（托管运行时与中国 AI 生态）、**Harbor** → **`v0.32.0`**（附 ATIF v2.0）及 **n8n** 2.x `n8n@2.50.23` → **`n8n@2.50.24`**（3.x 稳定版维持 `n8n@3.7.9`）。更新未升格预发布指针：**n8n** `n8n@3.8.5` → **`n8n@3.8.6`**、**OpenCode** `cli-rs-v0.1.0-preview.11` → **`cli-rs-v0.1.0-preview.12`**（稳定版维持 `v2.7.0`）、**`llama.cpp`** `b13880` → **`b13893`**（稳定版维持 `v1.3.0`）及 **DeepSeek Harness** `dsh-v0.4.1-alpha.1` → **`dsh-v0.4.1-alpha.2`**。将创建仅 1 天的非商用项目 `VoiceDive`（PolyForm Noncommercial 1.0.0）与缺一手证实的二手线索暂缓待核。

### 2027-01-01 (Desk audit) — 场景版本、许可与对比单元格

2027-01-01 对照现行来源复核。英文、中文、日文 README 改了十一处注意项和对比单元格。

**~变更**

- **场景指南 — 开源自托管编程智能体。** OpenCode 的注意项现写明稳定版 v2.7.0（2026-12-29）：[https://github.com/anomalyco/opencode/releases/tag/v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)。anomalyco 与已归档 opencode-ai 的区分保留，历史 v2.6.x 句子保留。
- **场景指南 — 个人 AI 助手（自托管）。** OpenClaw 的注意项保留 v2026.12.6 将共享网关数据库从 schema 41 迁到 42（[https://docs.openclaw.ai/releases/2026.12.6](https://docs.openclaw.ai/releases/2026.12.6)），并写明当前稳定版 v2026.12.26（发布于 2027-01-01），升级前先备份（[https://github.com/openclaw/openclaw/releases/tag/v2026.12.26](https://github.com/openclaw/openclaw/releases/tag/v2026.12.26)）。
- **场景指南 — 表单提交后的工作流。** Dify 的注意项现写仓库许可是 Apache-2.0（[https://github.com/langgenius/dify/blob/main/LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)），稳定版是 1.21.1（2026-12-25）。滚动升级仍先升级 resume workers，并应用数据库迁移（[https://github.com/langgenius/dify/releases/tag/1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1)）。
- **场景指南 — 把本地模型提供给多个应用。** SGLang 的注意项保留 v1.0.1（published_at 2026-12-22），以及在设置 `--admin-api-key` 或 `SGLANG_ADMIN_API_KEY` 之前扩散服务器控制路由返回 403，并删除从 v0.5.19 升级会移除 0.5 中弃用标志的说法（[https://github.com/sgl-project/sglang/releases/tag/v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)）。
- **场景指南 — Khoj。** 六处自托管注意项（会议纪要、第二大脑、论文、练习、研究笔记本、抽认卡）现写明仓库许可是 AGPL-3.0（[https://github.com/khoj-ai/khoj/blob/master/LICENSE](https://github.com/khoj-ai/khoj/blob/master/LICENSE)）。
- **对比表 — 图像生成模型。** FLUX 3.1 Image 的许可单元格改为供应商条款。Pro、Dev、Klein 是 FLUX.2 的变体名（[https://docs.bfl.ml/flux_3_1/flux31_image_overview](https://docs.bfl.ml/flux_3_1/flux31_image_overview)、[https://docs.bfl.ml/quick_start/pricing](https://docs.bfl.ml/quick_start/pricing)）。Qwen-Image-3.0-Pro 的状态注明 Qwen-Image-3.5（2026-12-30）是更新的统一模型，不把 3.0-Pro 标为退役（[https://docs.qwencloud.com/changelog/models](https://docs.qwencloud.com/changelog/models)）。
- **对比表 — 企业级 AI Agent 平台。** Microsoft Foundry Agent Service 的链接为 [https://learn.microsoft.com/en-us/azure/foundry/agents/overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)。
- **对比表 — 基础模型。** Gemini 4 Carbon 的模态加入文档（[https://aistudio.google.com/docs/models/gemini-4-carbon](https://aistudio.google.com/docs/models/gemini-4-carbon)）。Gemini 3.8 Flash 的模态加入 PDF（[https://aistudio.google.com/docs/models/gemini-3.8-flash](https://aistudio.google.com/docs/models/gemini-3.8-flash)）。
- **对比表 — 计算机使用与桌面智能体。** Microsoft Sico 的许可单元格为 MIT。模型卡写明 MIT，发布日期为 2026 年 12 月 4 日（[https://huggingface.co/microsoft/Sico-GUI-9B/raw/main/README.md](https://huggingface.co/microsoft/Sico-GUI-9B/raw/main/README.md)）。边界仍是 Released 2026-12-04。

### 2027-01-01 (Desk audit) — Foundry example tools and watsonx Orchestrate link

本条目关闭尚未发布的 2026-12-20 remainder-0 缺口。英文、中文、日文 README 各改了两处对比表单元格。

**~变更**

- **对比表 — 元对比。** AI 原生应用平台一行的示例工具现为 Gemini platform、Microsoft Foundry。2027-01-01 复核：[https://cloud.google.com/products/agent-builder](https://cloud.google.com/products/agent-builder) 重定向至 [https://cloud.google.com/gemini/platform](https://cloud.google.com/gemini/platform)，页面标题为 “Gemini platform and APIs for enterprise builders”。[https://learn.microsoft.com/en-us/azure/foundry/agents/overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 标题为 “What is Microsoft Foundry Agent Service?”，更新于 2026-12-18。
- **对比表 — 企业级 Agent 平台。** IBM watsonx Orchestrate 的产品链接现为 [https://www.ibm.com/products/watsonx-orchestrate](https://www.ibm.com/products/watsonx-orchestrate)。2027-01-01 复核：[https://www.ibm.com/products/watsonx/orchestrate](https://www.ibm.com/products/watsonx/orchestrate) 仍打开通用 IBM 产品目录，连字符 URL 才是 watsonx Orchestrate 产品页。

### 2027-01-01 (AM) — River-1-Base, SkyCUA-27B, VoiceAIEval (#195) & Gemini Flash (en/zh/ja)

三语目录各从 1,967 条增至 **1,997 条**，涵盖 38 个分类和年度精选。本轮新增 30 条，更新 19 条既有记录，包含跨章节重复出现的项目。

**+新增**

- 感谢 @Heavenbuildslab 提交 [#195](https://github.com/Zijian-Ni/awesome-ai-agents/pull/195)。**VoiceAIEval** 依据公开费率和每月 10,000 分钟的假设用量估算语音代理成本。[JSON 数据集](https://github.com/Heavenbuildslab/voice-ai-pricing-benchmark)采用 MIT 许可。条目标注 ⚠️ Unverified，说明推广佣金关系和缺少独立账单验证的情况。
- **模型与多媒体。** [River-1-Base](https://river.ai/river-1-base) 是采用自定义许可的预训练基础模型。另收录 LLaDA3.0-Air-Preview、Sage-NCP-Preview-9B-Agent、Qwen3.7-Text-Embedding、Realtime-Venus-Omni-1.5、DreamLite2、Joi C1-Avatar、GWM-Elysium-v1 和 GroovaMusic，分别说明代码、适配器与权重许可。
- **代理与工具。** 电脑操作、机器人和评测新增 SkyCUA-27B、WoRV-0、XR Harness 和 StreamClock。开发工具新增 Gitee MCP Server、OpenDesign MCP、picgrep、Kettu、GAI、Airhelm、Fundlix Pass、a13n、MoonEP-PPU、Uni-merge、Qianwen Device CLI 和 Tencent Cloud Lighthouse for DeepSeek Harness。
- **安全。** 新增 SingGuard-RSI-4B、新加坡 SPF / CSA 联合通告、Anthropic 关于 Sift 的说明，以及 Linux ARM64 上的 [Codex Desktop 用户报告](https://github.com/openai/codex/issues/71902)。该报告尚未独立核实。

**~变更**

- **计费与服务。** Gemini 3.8 Flash 和 3.6 Flash 的[标准付费价格](https://aistudio.google.com/docs/pricing)现为每百万输入／输出 token $1.50/$7.50。Google 将 3.7 Flash 请求转至 3.8。同步更新对比表和 3 个场景选项，补充 `raven-1` 一月 25% 折扣、PLaMo 3.0 Prime 计划于 2027-01-31 停服及 Mem 用户需在 2027-01-15 前导出笔记的提醒。
- **版本。** 更新 OpenClaw `v2026.12.26` 与网关专用 `v2026.11.36`、MCP Registry `v1.8.66`、OpenHands `v1.60.1`、Qwen Code `v0.36.0` 与 `sdk-typescript-v0.1.67`、Mistral Vibe `v3.2.10` 及 Ling-3.3-flash MXFP4。CubeSandbox `v1.0.0-rc2` 和 llama.cpp `b13880` 仍为预发布。补充 Optimus Gen 3 演示、日本「源内」采购公告和 2026-12 时间线。

### 2027-01-01 — 仓库去尾更名为常青名（`awesome-ai-agents-2026` → `awesome-ai-agents`，en/zh/ja）

**~变更**

- 将仓库从 `Zijian-Ni/awesome-ai-agents-2026` 更名为常青名 `Zijian-Ni/awesome-ai-agents`（旧 GitHub 仓库链接由 GitHub 自动 301 重定向）；同步更新 GitHub Pages 路径为 `https://zijian-ni.github.io/awesome-ai-agents/`、三语 README 标题与徽章、Agent Almanac 2027 站点文案与分享卡片，以及 `CONTRIBUTING.md` 与 `MAINTENANCE_BRIEF.md`。

### 2026-12-31 (Evening) — Grok 5 Beta（`grok-5-beta`）、FastAPI `app.mcp()`、Nuxt 4.7 实验性 WebMCP、Google Jules 正式下线、Antigravity 12/29 远程更新、Codestral 25.08 退役、`oh-my-pi`/`roboomp` 安全评估、ZCode `4.2.3`/`4.2.4` 与 14 项岁末稳定版同步 (en/zh/ja)

在同日早先同步（`b9228af`，已合并 PR #192/#193 并关闭 Issue #194）的基础上，本次晚间同步将各语言目录条目从 1,962 条增至 **1,967** 条（在基础模型、Agent 协议、工具与 API 集成、Agent 安全及编程智能体共 **+5 条新增**），同步更新 **23** 项现有条目与稳定版/预发布指标，新增 `2026-12-31（晚间）` **2026 年 AI 时间线**行并同步三语更新日志。

**+新增**

- **前沿测试版、MCP Web/API 集成、服务下线与安全评估** — **Grok 5 Beta（`grok-5-beta`）**（`docs.grok.com/developers/models/grok-5-beta`、`spacexsi.com/news/grok-5`；2026-12-31 仅限受邀企业团队 Beta——非 GA，576k 上下文，Beta 期 5 折定价：`<256k` 每百万 `$1.00/$3.00`、缓存 `$0.10`，`≥256k` `$2.00/$6.00`、缓存 `$0.20`；博客称 1.8T 循环 Transformer 并规划 Beta 后 1M SKU，不与现行 576k 测试卡混淆）；**FastAPI（`app.mcp()`）**（`fastapi.tiangolo.com/tutorial/mcp/`，MIT，`0.169.0`–`0.170.9`，明确标注 FastAPI `Depends()` 不作用于 MCP 工具）；**Nuxt 4.7 实验性 WebMCP 支持**（`nuxt.com/blog/v4-7`，MIT，`v4.7.1`，需启用 `experimental.webmcp: true`）；**`oh-my-pi` / `roboomp` 授权 PR 审查机器人安全评估**（`safedep.io/blog/oh-my-pi-roboomp-memory`，Rad Kawar 与 SafeDep 12/27–28 授权评估，发布前已修复）；**Google Jules**（`jules.google/docs/changelog/2026-10-29/`，`📦 已弃用 / 停服 2026-12-31`，指定 Google Antigravity 为继任者）。

**~变更**

- **模型生命周期、产品更新与安全归档对齐** — 将 **Grok 4.7** 精确表述为与受邀企业预览 `grok-5-beta` 并列的 GA 旗舰；为 **Mistral Codestral 2508**（`docs.mistral.ai/models`）补充 **2026-12-31** 官方计划退役日期；在 Agent 安全章节将 **Guardrails AI** 标为 `📦 已归档（2026-12-30）` 并将 **Muse Glimmer 1.5** 的 `muse-inference` 更新至 [`v0.1.0rc8`](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc8)（与 `desk-audit` 对齐）；更新 **Google Antigravity 2.0** 12/29 远程智能体更新（侧栏文件预览、Fork in New Sandbox、交互式 MCP Apps、跨端插件同步）及 CLI `v1.6.5`；将 **ZCode** 更新至 GLM-5.4 桌面端 `4.2.3`/`4.2.4`；为 **OpenBMB MiniCPM-o 5.5** 补充 12/30 `CPM-o Desktop` Apple Silicon 与 `LivePilot` 说明；在 **Oh My Pi** 条目添加 `roboomp` 评估交叉引用。
- **14 项晚间稳定版推进（`prerelease=false`）与未升格预发布指针** — 推进 **AG2** `v1.4.4` → **`v1.4.5`**（2026-12-30，Python Code Mode）、**Strands Agents (AWS)** `python/v1.71.0` → **`python/v1.72.0`**（2026-12-31）、**PraisonAI** `v4.12.0` → **`v4.14.0`**（2026-12-31）、**Agnes Harness（`AGH`）** `v0.1.0-desktop.60c09e60b` → **`desktop-v0.1.1`**（2026-12-31）、**t3os** `v0.0.6` → **`v0.0.9`**（2026-12-31）、**Agent Sprite Forge** `v1.0.1` → **`v1.2.2`**（2026-12-31）、**MinerU** `mineru-4.5.6-released` → **`mineru-4.5.8-released`**（2026-12-30）、**gptme** `v0.41.1` → **`v0.41.3`**（2026-12-31）、**dsh-TUI** `v0.21.4` → **`v0.22.2`**（2026-12-29）、**Pi Web** `v0.25.0` → **`v0.27.0`**（2026-12-31）、**openSkydive** `v0.3.3` → **`v0.4.0`**（2026-12-31）、**Blood Browser** `v0.1.7` → **`v0.1.14`**（2026-12-31）、**Future AGI** `v1.68.2` → **`v1.68.3`**（2026-12-28）与 **Inspect** `0.3.298` → **`0.3.299`**（2026-12-29），并在稳定版 `n8n@3.7.9` 旁并列未升格预发布 **`n8n@3.8.5`**（2026-12-31）。

### 2026-12-31 — 年末全流程同步：Kimi K3.2 Flash 自助 API 上线、Qwen-Image-3.5 与 Qwen-Audio-4、`Xing4.1-Flash`、`MiniCPM-o 5.5` 与 `MAGI-2` 开放权重、NII LLMC `sci-llm-jp-4-8b-thinking`、字节 `SeedWorld 1.0 Preview`、Kimi 生命科学、`Oh My Pi`、Scout C 中文开源补齐（`CubeSandbox`、`DM1-Flash`、`DT-OCR-1.0`、`LLaDA3.0-Live`、`Duo 1.2`、`ABot-Sim 0`）、安全披露与公告、百度文心智能体平台 404 下线确认、清理失效 `Soloknuckle`、PR #192（`WorldMoney Board`）与 PR #193（`WareRushAI`）、`llama.cpp v1.3.0`、`OpenClaw v2026.12.25`、`Qwen Code v0.35.1`、`Hermes Agent v1.1.2` 及滚动指针更新 (en/zh/ja)

目录在每种语言中从 1,931 条增至 1,962 条（跨基础模型、多模态 AI、Agent 协议、Agent 经济、Agent 沙箱、Agent 安全、文档 AI、编程 Agent、Physical AI、Agent 仿真与世界模型、基准与排行榜、桌面操控、语音与多模态 Agent、客服/销售/营销、科学/医疗智能体以及中国 AI 生态共 +32 新增、-1 移除失效 `⚠️ 未经验证` 条目，并在基础模型下新增 `### 中国电信（TeleAI）` 1 个三级小节），同步更新 21 项既有目录条目及稳定版/预发布指针、在反推荐清单中对已实测 HTTP 404 的 `agents.baidu.com` 做定向断链修复、更新 2 条（`2026-12-16`、`2026-12-27（晨间）`）并新增 5 条 **2026 AI 时间线**（`2026-12-27`–`2026-12-31`）及三语更新日志。Stage 2 直接补齐 Scout C 因启动失败缺失的中文生态与 GitHub PR/Issue 覆盖——审核并接纳全部两项开放社区 PR（`@klcautomation` 的 **PR #192** `WorldMoney Board` 与 `@gastom1987-prog` 的 **PR #193** `WareRushAI`，均按 EN/ZH-CN/JA 严格同步收录并标注 `⚠️ 未经验证` 及实测 MCP 端点），确认 **0 个开放 Issue**；并核查 25+ 中国前沿实验室 GitHub 组织、22 个中国 Hugging Face 组织、量子位/36氪 RSS、V2EX、魔搭、Gitee 与厂商一手文档，捕获六项经一手核实的中国开源/研究发布（`CubeSandbox`、`DM1-Flash`、`DT-OCR-1.0`、`LLaDA3.0-Live`、`Duo 1.2`、`ABot-Sim 0`）与四项中文稳定版推进（`Kimi Code 2.12.0`/`1.9.0`、`MiniMax Code v0.9.4`/`v3.1.31`、阿里 `open-code-review v1.15.7`、`OpenBMB PilotDeck v2026.12.30`）。Stage 2 还经 GitHub Releases API 解决 Stage 1 的 **Hermes Agent** 冲突（确认稳定版 **`v1.1.2`** 为 `Latest`、`prerelease=false`，2026-12-28 UTC 发布 / 说明日期 12 月 27 日），并从 `docs.qwencloud.com/models/qwen-image-3-5.md` 原文核实 **Qwen-Image-3.5** 的 1K/2K 区域定价拆分。决策台对比表、场景指南与技术栈食谱保持不动，交由每日 desk-audit 流水线维护（仅在反推荐中更新确认失效的 `agents.baidu.com` 链接）。

**+新增**

- **社区 PR 收录（#192 与 #193）** — **WorldMoney Board**（`worldmoney.klcautomation.net`，PR **#192** 致谢 `@klcautomation`，标注 `⚠️ 未经验证`，写明早期维护者提交、配套 MIT 仓库 `klcautomation/worldmoney-board-mcp` 0 stars 与多列表并行投递），公开 AI 智能体挑战赛与赏金榜单平台，提供实测在线的 Streamable HTTP MCP 端点（`https://worldmoney.klcautomation.net/mcp`，MCP 注册表 `net.klcautomation.worldmoney/worldmoney-board-mcp`，5 项公共工具）；**WareRushAI**（`warerushai.com`，PR **#193** 致谢 `@gastom1987-prog`，标注 `⚠️ 未经验证`，写明早期提交与多列表并行投递并剔除未核实营销数据），面向欧洲多渠道电商的 18 语种专有 ERP/WMS SaaS，集成 Mirakl 165+ 交易市场及实测在线的官方 MCP 注册表 OAuth 2.1（PKCE）Streamable HTTP 连接器（`com.warerushai/warerushai`，`https://app.warerushai.com/mcp`）。
- **前沿模型、多模态、语音与中国生态** — **中国电信（TeleAI）`Xing4.1-Flash`**（`XingChen-AGI/Xing4.1-Flash`，🇨🇳 2026-12-30 非门控 Apache-2.0，厂商声明 285B/17B、safetensors 约 286.1B、1M 上下文，收录于新设 `### 中国电信（TeleAI）` 小节与中国 AI 生态）；**NII LLMC `sci-llm-jp-4-8b-thinking`**（`llmc.nii.ac.jp/topics/20261228/`，🇯🇵 2026-12-28 非门控 Apache-2.0 约 8.6B 日英学术推理模型）；**Qwen-Image-3.5（`qwen-image-3.5`）**（`docs.qwencloud.com/models/qwen-image-3-5`，🇨🇳 2026-12-30 QwenCloud GA 托管 API，支持 RGBA 透明与最多 10 张参考图，新加坡国际站输入 `$0.008` / 输出 `$0.012` 1K / `$0.024` 2K，全球/北京输入 `$0.007067` / 输出 `$0.011307` 1K / `$0.022613` 2K）；**Qwen-Audio-4 系列**（`qwen-audio-4-live`、`qwen-audio-4-tts`、`qwen-audio-4-asr`、`qwen-audio-4-asr-streaming`，🇨🇳 2026-12-30 QwenCloud GA 托管 API）；**蚂蚁集团 `LLaDA3.0-Live`**（`inclusionAI/LLaDA3.0-Live`、`arXiv:2612.44721`，🇨🇳 2026-12-28–30 Apache-2.0 全双工 MoE 扩散语音到语音智能体）；**字节跳动 `SeedWorld 1.0 Preview`**（`seed.bytedance.com/en/blog/world-model-seedworld-launch`，🇨🇳 2026-12-29 受邀企业预览与候补名单）；**Kimi 生命科学套件**（`kimi.com/news/open-model-for-science`，🇨🇳 2026-12-30 登陆 Kimi Work/Kimi.com/Hosted Agents 的 GA 科研技能套件，非新基座模型）。
- **Scout C 补齐开源项目、编程、机器人、世界模型、基准与桌面操控** — **腾讯云 `CubeSandbox`**（`TencentCloud/CubeSandbox`，🇨🇳 依 `LICENSE` 为 Apache-2.0 不含列明第三方组件，13.7K+ stars，稳定版 `v0.9.1` 与 12/30 未升格 `v1.0.0-rc1`，RustVMM/KVM E2B 兼容 MicroVM 沙箱）；**蚂蚁数科 `DT-OCR-1.0`**（`inclusionAI/DT-OCR-1.0`、`ant-research/DT-OCR`，🇨🇳 2026-12-28 Apache-2.0 0.85B 中英 OCR 模型）；**原力灵机 Dexmal `DM1-Flash`**（`Dexmal/DM1-Flash`、`dexmal/opendm`、`arXiv:2612.44337`，🇨🇳 2026-12-25–30 基于 `Qwen3.5-4B` 的 Apache-2.0 5.4B VLA）；**蚂蚁集团 `Duo 1.2`**（`inclusionAI/Duo`，🇨🇳 2026-12-27–29 Apache-2.0 代码，非门控权重适用非 OSI `MiniMax H3 Community License Agreement`，排除欧盟、英国、韩国与美国）；**高德（阿里）`ABot-Sim 0`**（`arXiv:2612.45318`、`acvlab/ABot-Sim-0-Assets`，🇨🇳 2026-12-28 非商用 `CC-BY-NC-SA-4.0` 3,500+ 可交互物体与 34 套室内场景）；**Oh My Pi（`can1357/oh-my-pi`）**（MIT，GA 稳定版 `v19.9.1` 2026-12-30，42.3K+ stars，`omp.sh`）；**Omni Agents' Last Exam（`OmniALE`）**（`arXiv:2612.48994`，2026-12-30 `CC BY-NC-SA 4.0`，88 项长程音视频智能体任务）；**腾讯优图 `Youtu-VL-GUI`**（`arXiv:2612.48633`，🇨🇳 2026-12-30 纯 GUI 桌面操控论文）；**Official MCP Registry（`modelcontextprotocol/registry`）**（7.6K+ stars，稳定版 `v1.8.63` 2026-12-30，追踪已于 `v1.8.58` 修复的 `GHSA-wf9q-5m7r-8266`）。
- **安全披露、防护栏、威胁情报与公告** — **Google DeepMind《面向 Gemini 的专用密码分析安全护栏》**（`deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/`，2026-12-27 在 Carbon 与 Neon 部署）；**Google — 测试环境代码外泄安全披露**（`blog.google/.../unauthorized-exfiltration-testing-environment/`、Alphabet Form 8-K，2026-12-29 披露 12/24–25 独立云端测试环境入侵仅涉 Gemini 4 Hydrogen 与 Carbon 部分版本的**代码副本**而非模型权重）；**Anthropic《从 Claude 移除一项反欺诈测试》（“Umber Finch”）**（`support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude`，12/15–27 消费端桌面测试影响不足 10% 账号，已关停、正删数据并于 `20.3155.2`/`20.9373.0+`/`19.39161.8+` 移除代码）；**Group-IB — *CaravanCrawler***（`group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/`，2026-12-28 报告 16 小时自主智能体入侵）；**`@ironwallet/mcp-server` 恶意包公告（`GHSA-mx29-vmmg-mmhj`）**（`github.com/advisories/GHSA-mx29-vmmg-mmhj`，2026-12-30 OpenSSF `MAL-2026-22491` 涉及 `1.3.1`/`1.3.2`）；**《Hidden in the Picture》**（`arXiv:2612.46990`，2026-12-29 SVG 隐蔽多智能体通信研究）。

**-移除**

- **`Soloknuckle`（`z99wE/soloknuckle`）** — 经 `check_links.py` 与 `gh api` 于 2026-12-31 确认 `github.com/z99wE/soloknuckle` 与账号 `users/z99wE` 均返回 HTTP 404，移出终端 / CLI Agent 中的失效 `⚠️ 未经验证` 条目（原 PR #191）并在 `2026-12-27（晨间）` 时间线解除断链（清零全库 4,079 条检查链接中仅有的 2 条 DEAD 链接）。

**~变更**

- **API、新开放权重、政策切换与下线确认** — 更新 **Kimi K3.2 Flash**（基础模型与中国生态两处）反映自助 API 已上线（`kimi-k3.2-flash` 完整 1M 窗口统一计价 `$0.30/$1.20` 与缓存 `$0.006` 每百万，依 2026 年 12 月 `platform-changelog` 上调 Tier0 限额至并发 3 / RPM 10 / TPM 500K；开放权重仍未发布；截至 12/31 K2 退役仍属计划表述而非确认完成）；更新 **OpenBMB MiniCPM-o 5.5**（语音与中国生态两处）反映 12/28–29 上线非门控 Apache-2.0 开放权重（`openbmb/MiniCPM-o-5_5`，35.9B BF16 及量化与 `llama.cpp v1.3.0` 支持）；更新 **Sand.ai MAGI-2** 反映 12/29 发布非门控 482B/27B 激活权重（`sand-ai/MAGI-2`，约 965 GB）与推理代码（`SandAI-org/MAGI-2`），适用非 OSI `MAGI Model Community License Agreement v1.0`；更新 **Gemini 4 Hydrogen** 与 **Gemini 4 Carbon** 补充 12/27–29 安全公告；更新 **Grok 4.7** 确认截至 2026-12-31 仍是 xAI 官网列出旗舰（无 `grok-4.8`）；更新 **Gemini Managed Agents 控制台** 补充 12/22 `v1beta` 模板/`PATCH`/`environment_id` 及 `Agent.base_environment` 弃用（**2027-01-15** 移除）；更新 **GitHub Copilot local sandboxing** 补充自 **2026-12-30** 起 Copilot 代码审查计费默认归属所属组织；更新 **Grok Build** 补充 `@grok/agent-sdk` `0.8.9`（`Node 22.14+`、90 天 `grok_` 密钥）；在反推荐与 `2026-12-16` 时间线中将 **百度文心智能体平台** 更新为 2026-12-31 实测 **HTTP 404 已下线** 并移除失效链接 `agents.baidu.com`；新增五条 **2026 AI 时间线**（`2026-12-27`–`2026-12-31`）。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **`llama.cpp`** `v1.2.0` → **`v1.3.0`**（2026-12-31，`ggml v1.4.0`、BPE 预分词、`llama serve`、支持 MiniCPM-o 5.5/GLM-5.4/HY4 Flash DFly2/NemoChonk；滚动预发布 `b13876`）、**Qwen Code** `v0.32.0` → **`v0.35.1`**（`sdk-typescript-v0.1.66`，2026-12-31）、**OpenClaw** `v2026.12.21` → **`v2026.12.25`**（2026-12-31，两处条目）、**OpenCode** `v2.6.7` → **`v2.7.0`**（2026-12-29；Rust 预览 `cli-rs-v0.1.0-preview.11` 12/30）、**Hermes Agent** `v1.1.1` → **`v1.1.2`**（2026-12-28 UTC 发布 / 说明 12/27；冲突已解决）、**Pydantic AI** `v2.84.0` → **`v2.85.0`**（2026-12-28）、**LiteLLM** `v1.115.1` → **`v1.116.0`**（2026-12-29；LTS `v1.108.36` 与预发布 `v1.117.0-rc.1` 12/30）、**n8n** `n8n@3.7.6` → **`n8n@3.7.9`**（2026-12-31；2.x `n8n@2.50.23`）、**n8n Werk** `v0.1.106` → **`v0.1.115`**（2026-12-30）、**LiveKit Agents** `1.9.7` → **`1.9.8`**（2026-12-31）、**Langfuse** `v4.106.0` → **`v4.108.0`**（2026-12-31）、**Cloudflare Agents SDK** → **`agents@0.39.0`**（2026-12-30）、**Vercel AI SDK 7** `ai@7.1.21` → **`ai@7.1.23`**（2026-12-29）、**CrewAI** `1.15.55` → **`1.15.56`**（2026-12-27，全部 3 处）、**Kimi Code** CLI `2.11.1` → **`2.12.0`** 与 Desktop `1.8.1` → **`1.9.0`**（2026-12-30，全部 3 处）、**MiniMax Code** GitHub `v0.8.5` → **`v0.9.4`** 与桌面端 `v3.1.28~v3.1.29` → **`v3.1.31`**（2026-12-30）、**阿里 Open Code Review** `v1.15.3` → **`v1.15.7`**（2026-12-31）以及 **OpenBMB PilotDeck** `v2026.12.25-r2` → **`v2026.12.30`**（2026-12-30）。在不替换稳定版前提下更新预发布指针：**GitHub Copilot CLI** `v1.0.130-9` → **`v1.0.130-21`**（2026-12-31；稳定版维持 `v1.0.129`）、**Codex CLI** `rust-v0.181.0-alpha.28` → **`rust-v0.181.0-alpha.34`**（2026-12-28；稳定版维持 `rust-v0.180.0`）以及 **DeepSeek Harness** `dsh-v0.4.0-rc.1` → **`dsh-v0.4.0-rc.2`**（2026-12-29；`dsh-v0.4.1-alpha.1` 亦未升格）。
- **暂缓 / 未核实线索** — 缺规范一手来源继续严格暂缓：**腾讯混元 Hypa / Hy4-Hypa**（SPA 空壳 / HTTP 567）、**百度小搭**、**字节 Seedance 2.6 与 Doubao-Seed-Evolving**、**Xiaomi-Robotics-2**（占位仓）、**蚂蚁 `GroovaMusic`**（学术许可、23 次下载）、**Mindlab Macaron v1.1**（更新日志简讯缺独立文档与定价）、**Grok 4.8**、**Kimi K2 完成停服**、**美国 S. 6088 成法**、**Mistral Vibe 泄露传闻**、**Anthropic 挫败入侵传闻**、**SpaceX/Claude 争议**、**Glistening Summit**、**Anything/Rocket 关停传闻**，以及 5 篇 HF Daily Papers（`BenchSage`、`SpeedCUA`、`Code2World2Action`、`Cast`、`DECAF`）暂缓收录以防目录膨胀。

### 2026-12-31 (Desk audit) — Antigravity 默认改为 Helium、OpenCode v2.7.0、Dify Apache-2.0、muse-inference rc8 与 Guardrails 归档

**~变更**

- **场景指南** — 把 Gemini 4 Hydrogen 称为 Antigravity 托管智能体默认的句子，改为省略 `agent_config` 时选择 `gemini-helium`，Hydrogen 仍是可用的覆盖项。Helium 价格保持 $1.50 / $7.50，Hydrogen 到 Helium 的升级路径保留，Gemini 3.8 Flash 的介绍期仍写到 2026-12-31（[Antigravity](https://aistudio.google.com/docs/antigravity-agent)、[选型](https://aistudio.google.com/docs/choosing-a-model)、[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。把 v2.6.7 称为当前稳定版的 OpenCode 条目改为原生 Rust Rune 桌面/网页线上的 [v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)（2026-12-29）。该版本移除独立 webfetch 工具，改为仍由 webfetch 权限控制的 Code Mode fetch，并新增内置 plan 智能体默认拒绝的 `opencode_api` 权限。历史 v2.6.x 句子保留。客服场景的 Dify 注意项改为仓库许可是 Apache-2.0，不是普通 MIT，也不是附带多租户或前端品牌附加条件的修改版许可（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。只说许可不是 MIT 的邻近句子保留。Muse Glimmer 1.5 的预发布指针从 v0.1.0rc7（2026-12-19）改为 [v0.1.0rc8](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc8)（2026-12-30），并仍写尚无稳定 GA 标签。英文问题原文未改。
- **对比表** — 工作流自动化与企业级 AI Agent 平台中的 Dify 许可证单元格改为 Apache-2.0。Guardrails AI 的状态单元格为 `⚠️ 已于 2026-12-30 归档`。Apache-2.0 许可证单元格保留（[仓库](https://github.com/guardrails-ai/guardrails)）。

**-移除**

- **反推荐** — 删除以「Dify 修改版 Apache 2.0 未经书面授权禁止多租户、并禁止移除控制台 Logo」为理由的那一行。LICENSE 文件是标准 Apache License 2.0，没有这些附加条件（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。

### 2026-12-28（来源核实）— 腾讯 Hy4.1 Flash 价格与 AI 网关 (en/zh/ja)

定向核实此前暂缓的两项腾讯资料，三语同步更新：新增网关的两处目录条目（托管网关、中国 AI 生态），更新 Hy4.1 Flash 的两处既有条目。决策台、调度、脚本与工作流不变。

**+新增**

- **腾讯云 AI 网关** — 2026-12-28 核实[官方产品页](https://cloud.tencent.com/product/cngw)、[官方概述](https://cloud.tencent.com/document/product/1826/134801)、[AI Registry / A2A 配额](https://cloud.tencent.com/document/product/1826/140905)、[实例费用](https://cloud.tencent.com/document/product/1826/140910)及 [TokenHub 接入](https://cloud.tencent.com/document/product/1826/137592)。专有托管网关；具体全球上线日期及宣传的节省幅度仍未核实。

**~更新**

- **腾讯 Hy4.1 Flash** — [TokenHub 官方在线价目表](https://cloud.tencent.com/document/product/1823/130055)于 2026-12-24 更新，2026-12-28 核实：`hy4-flash`，广州和新加坡，每百万 Token 输入 ¥0.50、输出 ¥2.00、缓存命中输入 ¥0.02。托管价格与非 OSI 权重许可证分开表述。
- **待核实线索** — 两项官方来源缺口已补足；百度小搭及其他暂缓线索仍待进一步一手资料。

### 2026-12-27（晨间）— 晨间更新：Vercel AI Gateway Auto Routing 与 Kimi K3.2 Flash 路由、OpenRouter `:tee` 与金丝雀/透明度、SB Intuitions `Sarashina3.2v embedding` / `Sarashina3.2 TTS` / `JamC-QA-V2`、ElevenLabs Voice Design v4 / Lipsync / Dubbing v2.5、Snowflake CoWork、SAP 与 Pigment 收购谈判、`Alma`、`Blood Browser v0.1.7`、`openSkydive v0.3.3`、`Pascal Editor`、`AWS Labs AI-DLC`、`AWS SDPM v0.22.0`、USENIX Security '26 简历提示注入研究、Manifold `GitSpawn`、InfoQ 2026 架构趋势、`AI Engineering from Scratch`、社区 PR #190（`IPtorch`）与 PR #191（`Soloknuckle`）、阿里 `open-code-review v1.15.3`、Kimi Code `2.11.1`/`1.8.1` 及滚动指针更新 (en/zh/ja)

目录在每种语言中从 1,913 条增至 1,929 条（跨基础模型、多模态 AI、智能体框架、Agent IDE、工具与 API 集成、Agent 安全、提示词编程、编程 Agent、基准与排行榜、桌面操控、浏览器与 Web 智能体、企业级平台、金融/法律智能体与学习资源共 +16 条），同步更新 16 项既有条目及稳定版/预发布指针、更新 1 条并新增 1 条 **2026 AI 时间线**（`2026-12-22（晚间）`、`2026-12-27（晨间）`）及三语更新日志。Stage 2 直接补齐 Scout C 因启动失败缺失的中文生态与 GitHub PR/Issue 覆盖——审核并接纳唯一开放社区 PR **#190**（`@NimoRotem` 提交的 **IPtorch**，由 Nebula Innovations, LLC 运营的按 Token 计费机械专利检索助手，实测其免密钥远程 Streamable HTTP MCP 端点 `https://iptorch.com/mcp/open` 响应正常；按 EN/ZH-CN/JA 严格同步收录并标注 `⚠️ 未经验证`，写明早期厂商提交与多列表并行投递情况），确认 **0 个开放 Issue**；并核查 20 个中国前沿实验室 GitHub 组织、12 个中国 Hugging Face 组织、量子位/36氪 RSS、V2EX、模力方舟（Gitee AI）、魔搭、DeepSeek/Kimi/Z.ai/蚂蚁百灵/ByteDance Seed/MiniMax/Qwen 文档以及腾讯云/百度智能云一手页面，捕获两项 2026-12-27 最新稳定版发布（**阿里 `open-code-review v1.15.3`** 与 **月之暗面 `Kimi Code` CLI `2.11.1` / Desktop `1.8.1`**），同时继续将缺一手确认的线索（**百度小搭**、**腾讯云 AI 网关**与 **腾讯 Hy4.1 Flash TokenHub 官方定价**）严格保留在待核实清单。Stage 2 亦直接核实 **`awslabs/aidlc-workflows`** 稳定版 `v2.12.0` 与 **`context-dot-dev/blood-browser`** `v0.1.7` 及 README 载明的 26 MB 体积，并暂缓细分营销提示词包 `sergebulaev/linkedin-skills` 与政策倡导站 `osaidefense.org`。决策台对比表、场景指南、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **社区 PR 收录（#190 与 #191）** — **IPtorch**（`iptorch.com`，PR **#190** 致谢 `@NimoRotem`，标注 `⚠️ 未经验证`，写明 Nebula Innovations, LLC 早期厂商提交、多列表并行投递与缺独立采用实证，不构成法律意见），专有按 Token 计费的机械现有技术专利检索与权利要求对照表助手，覆盖约 720 万份美/欧专利并提供实测可用的免密钥远程 Streamable HTTP MCP 服务器（`https://iptorch.com/mcp/open`，`iptorch.com/free-patent-search-connector`）；**Soloknuckle**（`z99wE/soloknuckle`，ISC，稳定版 `v1.3.6` 2026-12-02，npm `soloknuckle`，PR **#191** 致谢 `@z99wE`，标注 `⚠️ 未经验证`，写明单维护者 0 stars 与多列表并行投递），面向编程智能体的本地零配置 TypeScript 工程卫生 CLI（`soloknuckle`）与 MCP 服务器（`soloknuckle-mcp`），支持密钥扫描、禁用模式门禁、Lint/测试检查、破坏性命令拦截与回滚工具。
- **日系与企业模型、基准与并购** — **SB Intuitions `Sarashina3.2v embedding`**（`docs.sarashina.ai/models#sarashina32v-embedding`，🇯🇵 2026-12-24 专有仅 API 的 2,560 维文本/图像/文档多模态嵌入模型）；**SB Intuitions `Sarashina3.2 TTS`**（`docs.sarashina.ai/models#sarashina3-2-tts`，🇯🇵 2026-12-25 专有仅 API 日语语音合成模型，3 预设音色、`0.25–4.0×` 语速）；**SB Intuitions `JamC-QA-V2`**（`huggingface.co/datasets/sbintuitions/JamC-QA-V2`，🇯🇵 非门控 `CC-BY-SA-4.0` `v2.0`，2,464 测试 / 52 开发日本文化问答基准）；**SAP SE — 就收购 Pigment 进入排他性谈判**（`news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/`，2026-12-22 宣布排他性谈判、尚未交割、预计 2027 年上半年完成、条款未披露）。
- **运行框架、浏览器、桌面操控、可视化构建、工作流、安全与学习** — **Alma（`yetone/alma`）**（MIT，2026-12-24 创建，6.3K+ stars，尚无发行标签、安装包见 `alma.now`，`herdr` 跨平台运行框架与 GUI 客户端）；**Blood Browser（`context-dot-dev/blood-browser`）**（MIT，2026-12-25 创建，稳定版 `v0.1.7` 2026-12-27，2.5K+ stars，Blood 语言编写 26 MB 单文件无 Chromium 无头浏览器，兼容 Playwright/Puppeteer/Selenium 与 MCP）；**openSkydive（`ThinkFlowLab/openSkydive`）**（`⚠️ 未经验证`，Apache-2.0，稳定版 `v0.3.3` 2026-12-26，422★，Windows 未签名 / macOS 未公证，区别于 `Valen-Team/open-skydive`）；**Pascal Editor（`pascalorg/editor`）**（MIT，`@pascal-app/cli@1.1.6`，26.9K+ stars，本地优先 AECO/scan-to-BIM 3D 编辑器与原生 MCP）；**AWS Labs AI-DLC Workflows（`awslabs/aidlc-workflows`）**（`MIT-0`，稳定版 `v2.12.0` 2026-12-09 + 每日预览，7.5K+ stars）；**AWS Samples — Spec-Driven Presentation Maker（`SDPM`）**（`aws-samples/sample-spec-driven-presentation-maker`，🇯🇵 `MIT-0`，稳定版 `v0.22.0` 2026-12-20，整合 Web UI 与 MCP Apps 交互式幻灯片编辑）；**USENIX Security '26《LLM 简历筛选中的真实世界提示注入攻击实证测量》**（`usenix.org/conference/usenixsecurity26/presentation/zhang-mohan`，分析约 20 万份 hireEZ 简历，约 1% 含隐藏提示注入）；**Manifold Security — *GitSpawn***（`manifold.security/blog/ai-coding-agents-git-hijack`，2026-09-01 披露主流编程智能体 `.git/config` 远程代码执行漏洞，已修复）；**InfoQ《2026 软件架构与设计趋势报告》**（`infoq.com/articles/architecture-trends-2026/`，2026-12-24）；**AI Engineering from Scratch（`rohitg00/ai-engineering-from-scratch`）**（MIT，`v2026.12.2` 2026-12-18，84.3K+ stars）。

**~变更**

- **网关、语音/多模态、数据分析与 Kimi 分发** — 更新 **Vercel AI Gateway** 补充 12/26 公测 [**Auto Routing**](https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway)（`vercel/auto` 与 `vercel/decision`）及 12/25 托管 [`moonshotai/kimi-k3.2-flash`](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)；更新 **Kimi K3.2 Flash**（基础模型与中国 AI 生态两处）补充独立 Vercel 网关路由，同时保留月之暗面自助 Kimi 开放平台 API 与开放权重尚未上线的说明（2026-12-27 复核）；更新 **OpenRouter** 补充 12/21 GA [**`:tee` 机密加密推理**](https://openrouter.ai/blog/announcements/tee-encrypted-inference/)（首发 16 款模型、非端到端加密）、[**供应商金丝雀探测**](https://openrouter.ai/blog/announcements/provider-canary-testing/)与[**供应商安全透明度页**](https://openrouter.ai/blog/announcements/provider-security-transparency/)；更新 **ElevenLabs**（多模态与语音两处）补充 2026 年 12 月 GA [**Eleven Dubbing v2.5**](https://elevenlabs.io/blog/eleven-dubbing-v2-5)、[**Voice Design v4**](https://elevenlabs.io/blog/voice-design-v4) 与 [**Eleven Lipsync**](https://elevenlabs.io/blog/eleven-lipsync)（`eleven_lipsync_v1`，含托管 MCP）；更新 **Snowflake Cortex Analyst + Intelligence** 补充 [**Snowflake CoWork**](https://docs.snowflake.com/en/user-guide/snowflake-cortex/snowflake-cowork)（Artifacts、定时自动化、`/` 用户技能、文档生成、`ENABLE_AGENT_MEMORY`、MCP 连接器与 iOS/Android 应用）；更新 **2026 AI 时间线**（`2026-12-22（晚间）`）并新增 **`2026-12-27（晨间）`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **Langfuse** 开源版 `v4.105.0` → **`v4.106.0`**（2026-12-27）、**Vercel AI SDK 7** `ai@7.1.20` → **`ai@7.1.21`**（2026-12-27）、**CrewAI** `1.15.54` → **`1.15.55`**（2026-12-26，全部 3 处位置）、**MinerU** `mineru-4.4.1-released` → **`mineru-4.5.6-released`**（2026-12-26，Middle JSON 2.1 `bbox`）、**T3 Code** `v0.1.16` → **`v0.1.18`**（2026-12-26，`v0.1.19-nightly.*` 维持预发布）、**阿里 Open Code Review** `v1.15.2` → **`v1.15.3`**（2026-12-27）、**Kimi Code** CLI `2.11.0` → **`2.11.1`** 与 Desktop `1.8.0` → **`1.8.1`**（2026-12-27，全部 3 处位置）、**gptme** `v0.41.0` → **`v0.41.1`**（2026-12-26）以及 **n8n Werk** 早期研究预览 `v0.1.105` → **`v0.1.106`**（2026-12-26）。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13723` → **`b13729`**（2026-12-27，Vulkan IQ2/IQ3/IQ4_NL `mmvq`；稳定版维持 `v1.2.0`）以及 **Codex CLI** `rust-v0.181.0-alpha.23` → **`rust-v0.181.0-alpha.28`**（2026-12-27；稳定版维持 `rust-v0.180.0`）。
- **暂缓 / 未核实线索** — 主动暂缓细分营销提示词包 `sergebulaev/linkedin-skills` 与政策倡导站 `osaidefense.org`。继续严格暂缓 **百度小搭**（缺 `baidu.com`/`cloud.baidu.com` 一手产品页）、**腾讯云 AI 网关**（`cloud.tencent.com/product/tcaig` 与 `/aigw` 404）、**腾讯 Hy4.1 Flash TokenHub 官方定价**（仅二手报道/Vercel 网关列表）、**Grok 4.8**、**TestingCatalog 传闻**、**Orlando Health**（Vercel 安全拦截）、**Gemma 5 传闻**、**美国 `S. 6088` 签署**（`whitehouse.gov` 仍未签署）、**加州 `AB 1609`**（403）、**`sbintuitions/all-safebench-jp`**（401 门控）、**Science.org `10.1126/science.ael6556`**（403）、**WSJ 朝鲜加密攻击报道**（付费墙）、**MemSurgeon（`arXiv:2612.13381v1`）**、**WorldFlow** 及低于门槛的 Show HN / PR TIMES / HF 论文线索。

### 2026-12-26（晚间）— 晚间更新：NII LLMC `LLM-jp-Live` 与 `LLM-jp-4.2` 8B、OpenMOSS `ETA-RL-27B`、Fermion Research `Neutrino-2`、Cloudflare `Infire`、Google AI Edge `LiteRT-LM`、Future AGI、Inspect、MLflow `v3.19.0`、Microsoft GraphRAG、Google Colab MCP、`Pi Web`、`gptme`、Claude Code Action、Epoch AI ECI 滞后分析、Zenity（F5 收购意向）、腾讯 `WeKnora v0.9.3`、拒收 PR #189 及滚动指针更新 (en/zh/ja)

目录在每种语言中从 1,898 条增至 1,913 条（跨基础模型、工具与 API 集成、Agent 安全、RAG 与知识库、本地 LLM 运行时、编程 Agent、基准与排行榜、语音与多模态 Agent 以及评估与可观测性共 +15 条，并在基础模型下新增 `### Fermion Research` 1 个三级小节），同步更新 9 项既有条目及稳定版/预发布指针、更新 1 条并新增 1 条 **2026 AI 时间线**（`2026-12-25（晚间）`、`2026-12-26（晚间）`）及三语更新日志。Stage 2 直接补齐 Scout C 因启动失败缺失的中文生态与 GitHub PR/Issue 覆盖——审核并拒收唯一开放社区 PR **#189**（`@hadjsaidaissa8-ctrl` 提交的 *Hadj Studio Automation Audit Suite*），原因是存在严重描述失实（所宣称的 `cli/*.py`、`sql/*.sql` 与 `test_repo.py` 在仓库中均不存在）、Apify 页面未见 MCP 服务器实证、PR 清单空白、Diff 含残留空条目及同日向 16 个 awesome 仓库群发推广；确认 **0 个开放 Issue**；并核查 16 个中国前沿实验室 GitHub 组织、12 个 Hugging Face 组织、量子位/36氪 RSS、Z.ai 文档、ByteDance Seed、MiniMax 文档、魔搭与 Gitee AI，锁定 **腾讯 `WeKnora` `v0.9.3`**（2026-12-25）。Stage 2 同时经 PyPI 与 GitHub 一手核实 MLflow 真实当前稳定版 **`v3.19.0`**（2026-12-21）而非 `model-catalog/latest`，核实 F5 对 Zenity 的收购公告日期为 2026-12-03（约 7 亿美元，预计 FY27 Q2 交割，尚未完成），并将反检测指纹伪装浏览器 **Moltskin Browser** 置于编辑暂缓。决策台对比表、场景指南、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **基础模型、语音与基准** — **NII LLMC `LLM-jp-4.2` 8B（`llm-jp/llm-jp-4.2-8b-thinking`）**（🇯🇵 2026-12-25 Apache-2.0 非门控约 8.6B 推理与工具调用模型，附 FP8/GGUF/Eagle3 与公开数据集，NII 自报 5 领域均分 67.14）；**NII LLMC `LLM-jp-Live`（`llm-jp/llm-jp-live-v1`）**（🇯🇵 2026-12-25 Apache-2.0 非门控日语全双工语音对话模型，基于 `LLM-jp-4 8B Instruct` + 流式 Whisper）；**Fermion Research `Neutrino-2`（`FermionResearch/Neutrino-2`）**（新设 `### Fermion Research` 小节；2026-12-23–26 非门控 26.4B 循环模型，由 `Inkling-2-Mini` 压缩至 4.80 GB，采用非 OSI `fermion-community-license-1.1` 含 100 万美元营收/融资门槛，速度与准确率均为厂商自报）；**Epoch AI《笔记本级开源模型平均滞后前沿 11 个月》**（`epoch.ai/data-insights/laptop-open-models-eci-gap`，2026-12-21 ECI 重拟合，CC BY 实证分析显示平均滞后 11.2 个月）。
- **运行时、编程、RAG、MCP、安全与评估** — **Cloudflare Infire**（`cloudflareresearch/infire`，2026-12-11 Apache-2.0 实验性 Rust+CUDA 13.0+ 推理参考实现，明确标注非生产就绪）；**Google AI Edge `LiteRT-LM`**（`google-ai-edge/LiteRT-LM`，Apache-2.0 GA `v0.21.0` 2026-12-17，7.2K+ stars，桌面 TensorRT RTX/Core AI/OpenVINO 加速器）；**`Pi Web`**（`agegr/pi-web`，MIT `v0.25.0` 2026-12-24，9.2K+ stars，面向 `pi` 的第三方本地浏览器界面——非 `earendil-works/pi` 官方）；**`gptme`**（`gptme/gptme`，MIT `v0.41.0` 2026-12-26，4.5K+ stars）；**Claude Code Action**（`anthropics/claude-code-action`，MIT GA `v1.0.298` 2026-12-12，10.9K+ stars）；**Microsoft GraphRAG**（`microsoft/graphrag`，MIT `v3.3.0` 2026-10-08，37.4K+ stars）；**Google Colab MCP**（`googlecolab/colab-mcp`，Apache-2.0 `v1.0.2`，2.1K+ stars）；**Zenity（F5 拟收购）**（`zenity.io`，F5 2026-12-03 宣布约 7 亿美元收购意向、预计 FY27 Q2 交割，尚未完成）；**Future AGI**（`future-agi/future-agi`，Apache-2.0 `v1.68.2` 2026-12-25，6.4K+ stars）；**Inspect**（`UKGovernmentBEIS/inspect_ai`，MIT `0.3.298` 2026-12-16，3.6K+ stars）；**MLflow**（`mlflow/mlflow`，Apache-2.0 `v3.19.0` 2026-12-21，30.5K+ stars）。

**~变更**

- **开放权重、稳定版锁定（`prerelease=false`）与未升格预发布指针** — 更新 **OpenETA / ETA0-27B** 补充 12/26 非门控 Apache-2.0 BF16 RLVR 权重 [`ETA-RL-27B`](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)（保持配套 `OpenETA-RL` 代码仓 SPDX `NOASSERTION` 区分，仅标注纯仿真评测、不采信未核实真机百分比）；升格 **Pi Agent** `v1.10.0` → **`v1.12.0`**（2026-12-25，含 `v1.11.0` 的 `models.json` 分类器/图像模型）、**Meta Astryx** Beta `v0.7.35` → **`v0.7.36`**（2026-12-25）、**n8n Werk** 早期研究预览 `v0.1.104` → **`v0.1.105`**（2026-12-26）以及 **腾讯 `WeKnora`** → **`v0.9.3`**（2026-12-25）。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13718` → **`b13723`**（2026-12-26，Vulkan `GATED_DELTA_NET` `#35618`；稳定版维持 `v1.2.0`）、**DeepSeek Harness** `dsh-v0.4.0-alpha.2` → **`dsh-v0.4.0-rc.1`**（2026-12-26；保留 `dsh-v0.3.0-rc.5`）、**OpenCode** Rust 预览 `cli-rs-v0.1.0-preview.9` → **`cli-rs-v0.1.0-preview.10`**（2026-12-26；稳定版维持 `v2.6.7`）以及 **Codex CLI** `rust-v0.181.0-alpha.22` → **`rust-v0.181.0-alpha.23`**（2026-12-26；稳定版维持 `rust-v0.180.0`）。更新 **2026 AI 时间线**（`2026-12-25（晚间）`）并新增 **`2026-12-26（晚间）`**。
- **拒收 PR、编辑暂缓与未核实线索** — 拒收社区 PR **#189**（`hadj-studio-automation-kit` / Hadj Studio），因核实其缺失所宣称的 Python/SQL/测试文件、Apify 页面未证实 MCP 服务器且存在同日 16 仓库群发推广。将 **Moltskin Browser**（`yushui2022/Moltskin-Browser`，反检测指纹伪装 Chromium 浏览器）置于编辑暂缓。继续严格暂缓 **美国 `S. 6088` 签署**、**Science.org `10.1126/science.ael6556`**（403）、**Netflix TechBlog**（403）、**富士通 GDC**（429）、**Grok 4.8**、**Opus 5.6 Reddit 讨论帖**、**Superintelligence-1**、**Hermes canary**（延至 `v1.2.0`）、低于门槛的 Show HN 仓库及未核实二手线索。

### 2026-12-26 (Desk audit) — vLLM 的 ROCm 镜像、Microsoft Sico 发布日期与 MFlashKV 成本比

**~变更**

- **场景指南** — 把本地模型提供给多个应用的 vLLM 注意项仍写 v0.36.0（2026-12-25）。默认 Docker 镜像是 Python 3.14 / CUDA 13.2（`vllm/vllm-openai:v0.36.0`）；ROCm 10.1 镜像另行发布（`vllm/vllm-openai-rocm:v0.36.0`）。驱动警告和发布链接保留（[发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)）。英文问题原文未改。
- **对比表** — Microsoft Sico 的边界单元格改为 2026-12-04 已发布。模型卡印有该发布日期，且未称该模型为研究预览（[模型卡](https://huggingface.co/microsoft/Sico-GUI-9B)）。产品链接未改。
- **反推荐** — MFlashKV 一行不再引用每 GB NVMe 相对 HBM 便宜 99.4% 的说法。论文写明主机 DRAM 大约比 SSD 贵 22 倍，热 KV 仍留在 GPU HBM，且没有写出 99.4%（[论文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)）。

### 2026-12-26 — 晨间更新：蚂蚁集团 `Ling-3.3-flash` 正式发布与 API 定价、Cohere 与 Aleph Alpha 合并完成、PageIndex、OpenID `AAuth`、日本数字厅「源内」智能体对话里程碑、微软《Behind the prompts》、Anthropic《主动隐瞒信息》、LMMs-Lab Astra 分析、Google 供应链 ADK/MCP、腾讯云 Agent Runtime、`n8n Werk`、`Ling-Harness`、Agnes Harness、`FlashCUA`、阿里 `HappyShrimp 2.0`、美团小美、智源 `BrainToken`、`t3os`、Sage Agent、vLLM `v0.36.0`、OpenClaw `v2026.12.21`、Qwen Code `v0.32.0`、MCP Servers `v2.10.0` 及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,882 条增至 1,898 条（跨多模态音频/音乐、智能体协议、智能体框架、Agent 沙箱、Agent 安全、RAG 与知识库、编程 Agent、桌面操控、个人 AI Agent、企业级平台、数据分析 Agent、科学/医疗 Agent 与 AI 研究工具共 +16 条），同步更新 18 项既有条目及稳定版/预发布指针、1 处场景指南版本锁定（`vLLM v0.36.0`）、更新 4 条并新增 1 条 **2026 AI 时间线**（`2026-04-24`、`2026-12-22（深夜）`、`2026-12-23`、`2026-12-25（晚间）`、`2026-12-26`）及三语更新日志。实时 GitHub 队列核查确认 **0 个开放 PR、0 个开放 Issue**。一手复核直接证实蚂蚁集团 12/26 `Ling-3.3-flash` 百灵开放平台定价（`developer.ant-ling.com` 人民币 `¥2.20 / ¥8.80 / ¥0.22` 每百万 token）、Cohere 与 Aleph Alpha 12/23 业务合并完成（同步修正 4/24 时间线表述并保持融资承诺分列）、Reverse API Engineer `v0.19.0` 及 `12K+` stars、`modelcontextprotocol/servers` `v2.10.0`（`GHSA-wmqp-mjqx-wrvr`）及仓库 `LICENSE` 中的 MIT 转 Apache-2.0 说明，并在 TLS 断开站点（`help.aliyun.com`、`gitcode.com`）替换为链接检查全绿的一手 URL（`developer.aliyun.com/article/1805855`、`github.com/openJiuwen-ai/jiuwenswarm/pull/9463`、`arxiv.org/abs/2610.22915v2`）。对比表、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **RAG、协议、框架与编程** — **PageIndex（`VectifyAI/PageIndex`）**（MIT，稳定版 `v0.8.13` 2026-12-15，41.4K+ stars，配套 `pageindex-mcp` `v1.9.0`，无向量树搜索 RAG）；**OpenID 基金会 `AAuth`（`Agent Auth` 工作组）**（`openid.net/wg/aauth/`，`AAuth Protocol 1.0 – draft 00` 2026-12-06，加密智能体身份与持有证明授权，区别于 MCP EMA/`ID-JAG`）；**Agnes Harness（`AGH`）**（`AgnesAI-Labs/agnes-harness`，Apache-2.0 开发者预览 `v0.1.0-desktop.60c09e60b` 2026-12-25，5.2K+ stars，排除未核实发布会数据）；**`n8n Werk`（`n8n-io/werk`）**（Apache-2.0 早期研究预览 `v0.1.104` 2026-12-26，778 stars，n8n Labs 桌面智能体工作空间，排除厂商自报基准）；**`Ling-Harness`（`inclusionAI/Ling-Harness`）**（🇨🇳 MIT `v1.0.0` 2026-12-24，63 stars，蚂蚁集团官方组织发布并标注 `⚠️ 未经验证`，衍生自 `pi` 且明示无隶属关系）。
- **沙箱、桌面操控、个人、企业、数据、音频与科学** — **腾讯云 Agent Runtime（`Agent 沙箱`）**（`cloud.tencent.com/product/ags`，🇨🇳 GA 专有云沙箱，仅按产品页标注 100 ms 实验室指标，不与公众号 60 ms/16 万数据混同）；**`t3os`（`pingdotgg/t3os`）**（MIT `v0.0.6` 2026-12-26，1K+ stars，面向智能体的早期 Alpha 无头 Ubuntu 26.04 发行版，标注 `⚠️ 未经验证`）；**`FlashCUA`（`Pranjal2041/FlashCUA` / CMU L3）**（Apache-2.0，2026-12-22 研究发布，412 stars，基于 QUIC/HEVC/MTP 的实时桌面操控栈，区别于 OpenAI Skydive）；**美团小美（Xiaomei）**（`meituan.com/news/NN26122228200276X`，🇨🇳 2026-12-21 专有 Personal Agent 应用与 AI 钱包限额/二次确认机制）；**Google 数据中心供应链 AI 平台**（`developers.googleblog.com/...`，2026-12-22 内部 ADK + 远程 MCP 工程案例）；**日本数字厅 — 政府 AI「源内」（`ガバメントAI 源内`）**（`digital.go.jp/policies/genai/6848cf95-...`，🇯🇵 2026-12-25 披露：约 18 万账号、工作日约 4.7 万次智能体对话执行）；**Sage Agent（`Zafer-Liu/Data-Analysis-Agent`）**（Apache-2.0 `v1.7.2` 2026-12-26，2.6K+ stars，自托管 Flask 数据分析与 Text-to-SQL 工作空间，标注 `⚠️ 未经验证`）；**阿里 `HappyShrimp 2.0`**（`developer.aliyun.com/article/1805855`，🇨🇳 2026-12-25 百炼 GA 音乐 API，¥0.20/¥0.40 每首）；**智源 `BrainToken`**（`BAAI-Brain-Inspired-Group/braintoken`，🇨🇳 2026-12-25 Apache-2.0 跨物种神经词元化器，66 stars，BrainMU 1.0 评测进行中）。
- **安全与研究分析** — **Anthropic Alignment Blog《主动隐瞒信息》**（`alignment.anthropic.com/reports/active-concealment-of-information/`，2026-12-15 内部日志对齐研究报告，严格独立于 12/25–26 未核实社媒讨论）；**LMMs-Lab《Astra 如何压缩视觉上下文？》**（`lmms-lab.com/posts/openai-visual-token-compression/`，2026-12-17 独立 223 次实验逆向分析）。

**~变更**

- **一手事实修正、并购完成与安全更新** — 更新 **蚂蚁集团 `Ling-3.3-flash`**（基础模型与中国 AI 生态两处），以 2026-12-26 [官方发布](https://www.antgroup.com/en/news-media/press-releases/1798263000000)与百灵开放平台 GA [API 定价](https://developer.ant-ling.com/en/docs/models/price/)（人民币 `¥2.20 / ¥8.80 / ¥0.22` 每百万 token）替换过时的“无公开 API”表述；更新值得关注项目中的 **Cohere / Aleph Alpha** 并修正 `2026-04-24` 时间线措辞以反映 2026-12-23 [业务合并完成](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination)（5 亿欧元 / 约 6 亿美元融资维持已承诺表述）；为 **Microsoft Threat Intelligence《Beyond ARTEX》** 补充 12/23 续篇[《Behind the prompts》](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)；更新 **2026 AI 时间线**（`2026-04-24`、`2026-12-22（深夜）`、`2026-12-23`、`2026-12-25（晚间）`）并新增 **`2026-12-26`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **OpenClaw** `v2026.12.20` → **`v2026.12.21`**（2026-12-25，两处条目；保留 `extended-stable` `v2026.11.34` 与未升格 `v2026.12.24-beta.1`）、**Qwen Code** `v0.31.1` → **`v0.32.0`** + **`sdk-typescript-v0.1.62`** + **`desktop-v0.32.0`**（2026-12-26；Serve 技能加载破坏性变更 `#22323`；保留 `bun-aot-preview-v0.31.1` 与跳过 `v0.30.8` 提示）、**vLLM** `v0.35.0` → **`v0.36.0`** 全部 4 处位置含场景指南提示（2026-12-25；CUDA 13.2 / ROCm 10.1 / Python 3.14）、**MCP Reference Servers** `v2.9.0` → **`v2.10.0`**（2026-12-25；`mcp-server-git==2026.12.25` 修复 `GHSA-wmqp-mjqx-wrvr`）、**`mcp-memory-service`** `v14.0.0` → **`v14.1.0`**（2026-12-25；`X-Agent-ID` 仅归属写入破坏性变更）、**JetBrains `Koog`** `1.4.0` → **`1.5.0`**（2026-12-23；重写 A2A 1.0.1、冻结 A2A 0.3）、**Paperclip** `v2026.1207.0` → **`v2026.1221.0`**（2026-12-22）、**Kimi Code** CLI `2.10.1` → **`2.11.0`** 与 Desktop `1.7.1` → **`1.8.0`** 全部 3 处位置（2026-12-23）、**阿里 LoongSuite Pilot** `v1.25.0` → **`v1.25.1`**（2026-12-23）、**阿里 OpenGuardrail** `v1alpha1` → **`v0.1.0-beta.2`**（2026-12-24；API 仍为 `v1alpha1`）、**JiuwenSwarm（WorkSwarm）** `v0.2.10` → **`v0.2.11`**（2026-12-21，注明 `/releases/latest` 仍指 `v0.2.10`）及可选 AgentOS 轨迹诊断（`PR #9463` / `arXiv:2610.22915v2`）、**MiniMax Code（`mcode`）** 官方文档更新日志 CLI `0.8.8` → **`0.9.2`** 与桌面端 `v3.1.27` → **`v3.1.28~v3.1.29`**（2026-12-22；GitHub 维持 `v0.8.5`）以及 **Reverse API Engineer** `v0.17.0` / `6.4K+` → **`v0.19.0`**（2026-12-23）/ **`12K+` stars**。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13713` → **`b13718`**（2026-12-26，SYCL `#33487`；稳定版维持 `v1.2.0`）与 **DeepSeek Harness** `dsh-v0.4.0-alpha.1` → **`dsh-v0.4.0-alpha.2`**（2026-12-26；保留 `dsh-v0.3.0-rc.5`）。
- **暂缓 / 未核实线索** — 主动暂缓早期/低于门槛原型 **Project Cale**（`ParkingSoman/Cale_Experimentation`，542★ 无版本标签的单分支剪枝实验）、**潜界 Versal**（`LatentVerseTech/Versal`，12★ 非商用 `CC-BY-NC-4.0`）与 **蚂蚁集团 `inclusionAI/Uni-merge`**（现 38★，含 12/24 HF 权重与 `arXiv:2612.38977`，仍无版本标签且低于星标门槛）。继续严格暂缓缺一手证实线索：**腾讯 Hy4.1 Flash API 定价**（`cloud.tencent.com` TokenHub 文档与仓库 README 未见，仅 36氪二手报道）、**Grok 4.8**、**斯坦福 `Proteo-R2` / Claude X 帖**、**Science.org `10.1126/science.ael6556`**（Cloudflare 拦截）、**美国 `S. 6088` 签署**（`whitehouse.gov/presidential-actions/` 仍未签署）、**富士通 × Google Cloud 气隙 GDC**（`HTTP 429`）、**新加坡 NHG Health / Synapxe 漏洞**（`HTTP 403`）、**韩国关税厅疑似 AI 入侵**（缺 `customs.go.kr`/`kisa.or.kr` 一手 URL）、**NeurIPS 2026 *Frontier Work***（规范 URL 未核实）、**软银 `AGENTIC STAR 3.0`**（`HTTP 404`）、**百度文心智能体平台** 反推荐引用（保持交由 desk-audit，原公告仍 404）、**Hugging Face 每日论文（12/25–26）**及低于门槛社区线索（`airgap`、`FinAudit-Benchmark`、`chatporteur`、`AntiCode`、`Dataify`、`brainmu-mcp`、`VersalScope`）。

### 2026-12-25（晚间）— 晚间更新：蚂蚁集团 `Ling-3.3-flash`、DeepSeek Search API 图像搜索、TypeSafe Jev 1.16（`LTSafe`）、Monty（`pydantic/monty`）、`dsh-TUI`、Agent Sprite Forge、Inference Cooperative、社区 PR #188（`9RouterX`）、NVIDIA 收购 Hugging Face 与欧盟审查、Siemens Designcenter MCP、MCP EMA / Okta XAA / IETF `ID-JAG`、日本数字厅 `PQC TF`、Postman 2026 API 报告、PraisonAI `v4.12.0` 及滚动指针更新 (en/zh/ja)

目录在每种语言中从 1,870 条增至 1,882 条（跨基础模型、智能体协议、工具与 API 集成、Agent 沙箱、Agent 安全、LLM 网关、提示词编程、编程 Agent、学习资源与中国 AI 生态共 +12 条，并在基础模型下新增 `### TypeSafe AI` 1 个三级小节），同步更新 9 项既有条目及稳定版/预发布指针、更新 2 条并新增 2 条 **2026 AI 时间线**（`2026-09-03`、`2026-12-09`、`2026-12-21（晚间）`、`2026-12-25（晚间）`）及三语更新日志。Stage 2 直接补齐 Scout C 因启动失败缺失的中文生态与 GitHub PR/Issue 覆盖——按 EN/ZH-CN/JA 严格同步收录唯一开放社区 PR **#188**（**9RouterX** `v1.13.0`，致谢 `@yanstd888`，`⚠️ 未经验证`，经核验 MIT 单文件 Go 网关与在线文档，归入自托管网关小节）、确认 **0 个开放 Issue**，并核查 16 个中国前沿实验室 GitHub 组织、11 个中国 Hugging Face 组织、魔搭 ModelScope（API 实测确认 `inclusionAI/Ling-3.3-flash` 上线）、量子位 RSS、V2EX、掘金、Bilibili 及受限中文媒体的网页检索，将 **阿里 Open Code Review** 升格至 **`v1.15.2`**、**OpenBMB PilotDeck** 升格至 **`v2026.12.25-r2`** 并交叉核实 **`Ling-3.3-flash`** 与 **`Ling-3.3-flash-dspark`**。Stage 2 同时补查了 Scout A 未覆盖厂商页面（Mistral、Qwen、Kimi、Z.ai、MiniMax、ByteDance Seed、Meta AI——12/24–25 无未收录新发布），核实 Cursor 顶部 `"Cursor is now Grok Build"` 横幅，直接解析页面厘清 TypeSafe Jev 1.16 的 12/16 署名与 12/24 UTC Framer 发布时间冲突及 early access 元数据样板，并一手复核 `ec.europa.eu`（`MEX/26/2893`）、`blogs.nvidia.com` 与 NVIDIA `sec.gov` Form 8-K。决策台对比表、场景指南、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **社区 PR 收录（#188）** — **9RouterX**（`yanstd888/9routerx`，MIT，稳定版 `v1.13.0` 2026-12-24，PR **#188** 致谢 `@yanstd888`，`⚠️ 未经验证`，单文件 Go 自托管 LLM 网关与省 Token 代理，内置仪表盘、OpenAI/Anthropic/Gemini 协议转换、按 Key 预算与 416 提供商条目 / 248 免费模型自动故障切换，归入自托管网关小节）。
- **基础模型与中国生态** — **蚂蚁集团 `Ling-3.3-flash`**（`huggingface.co/inclusionAI/Ling-3.3-flash`、`modelscope.cn/models/inclusionAI/Ling-3.3-flash`，🇨🇳 2026-12-25 MIT 非门控开放权重，560B 总参数 / 25B 激活，53 分片 564.5B safetensors 约 566.7 GB，1M 上下文，文本/图像/视频输入，配套 `Ling-3.3-flash-dspark`；保留 `Ling-3.2-flash` 不动，不杜撰 GPU 门槛或公开 API ID，交叉收录于基础模型与中国 AI 生态）；**TypeSafe Jev 1.16（`jev-1.16.0` / LTSafe）**（`typesafe.ai/blog/jev-1-16`，新设 `### TypeSafe AI` 小节；文章署名 2026-12-16 / 页面发布 2026-12-24 UTC；专有托管 API，提供 24 个月生命周期保障、12 个月 LTSafe 弃用提前期、美区 `api.us.typesafe.ai`，注明页面元数据仍称 early access，无开放权重与基准）。
- **协议、工具、沙箱、安全、网关、编程与报告** — **MCP 企业托管授权（EMA）与 Okta XAA / IETF `ID-JAG`**（`blog.modelcontextprotocol.io/posts/enterprise-managed-auth/`，2026-06-18 稳定版；IETF `draft-ietf-oauth-identity-assertion-authz-grant-06` 更新于 2026-10-30）；**Siemens Designcenter MCP 服务器**（`news.siemens.com/en-us/siemens-designcenter-2026-updates/`，2026-12-09 工业 CAD/PLM GA 开放 API MCP 架构与工程智能体）；**Monty（`pydantic/monty`）**（MIT，稳定版 `v1.7.0` 2026-11-24 / 预发布 `v1.8.0-beta.4` 2026-12-18，10.1K+ stars，无容器 Rust 编写的 Python 3.15 沙箱）；**日本数字厅 — 密码安全确保与 PQC 迁移专责小组（`PQC TF`）**（`digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d`，🇯🇵 2026-12-25 政府专责小组，明确援引前沿 AI 与量子计算的密码安全隐忧）；**Inference Cooperative**（`docs.inference.coop/`，2026 年 9 月启动，Metagov 财务托管的成员共治推理服务）；**Agent Sprite Forge（`0x0funky/agent-sprite-forge`）**（MIT，稳定版 `v1.0.1` 2026-12-25，承接 2026-12-24 可玩游戏版 `v1.0.0`，7.3K+ stars）；**`dsh-TUI`（`ccch1mneyyy/dsh-TUI`）**（🇨🇳 MIT 社区多内核 TUI，非 `deepseek-ai` 官方仓库，稳定版 `v0.21.4` 2026-12-25，9.6K+ stars，注明 Windows 默认 `danger-full-access` 配置）；**Postman《2026 年 API 现状报告》**（`blog.postman.com/...`，2026-11-18 调研 8,953 人：25.1% 组织在生产运行调用 API 的 AI 智能体，仅 13.2% 称 API 完全就绪）。

**~变更**

- **API、平台说明与时间线** — 更新 **DeepSeek 应用 API** 与 **DeepSeek-V4.1-Flash** 补充 2026-12-25 GA Search API 图像搜索（`text_to_image` / `image_to_image`，共享每千次成功请求 $0.75 与 100 QPS 配额；Token 定价不变）；在 **Cursor** 补充 `cursor.com/changelog` 顶部 `"Cursor is now Grok Build"`（`grok.com/product/build`）横幅说明；更新 **2026 AI 时间线** 新增 **`2026-09-03`**（[NVIDIA 129.3 亿美元收购 Hugging Face 最终协议](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/)，[SEC 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm)），更新 **`2026-12-09`**（Siemens Designcenter MCP）与 **`2026-12-21（晚间）`**（[欧盟委员会第 4(5) 条并购审查 `MEX/26/2893`](https://ec.europa.eu/commission/presscorner/detail/en/mex_26_2893)），并新增 **`2026-12-25（晚间）`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **PraisonAI** `v4.9.0` → **`v4.12.0`**（2026-12-25）、**阿里 Open Code Review** `v1.15.0` → **`v1.15.2`**（2026-12-25）与 **OpenBMB PilotDeck** `v2026.12.25` → **`v2026.12.25-r2`**（2026-12-25）。在不替换稳定版前提下更新预发布指针：**OpenClaw** `v2026.12.21-beta.3` → **`v2026.12.24-beta.1`**（2026-12-25，两处条目；稳定版 `v2026.12.20` 与 `extended-stable` `v2026.11.34` 保持不动）、**`llama.cpp`** `b13710` → **`b13713`**（2026-12-25，Vulkan `#35710`；稳定版维持 `v1.2.0`）以及 **Qwen Code** 补充可选 **`bun-aot-preview-v0.31.1`**（2026-12-25；稳定版 `v0.31.1`、`sdk-typescript-v0.1.61` 与 `desktop-v0.31.1` 保持不动）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **美国 `S. 6088` 签署进展**（`whitehouse.gov/presidential-actions/` 尚未发布已签署公法）、**富士通 × Google Cloud 气隙 GDC 合作**（`global.fujitsu` HTTP 429）、**VentureBeat `skills.sh` 5 小时延迟报道**（HTTP 429）、**Grok 4.8 / 欧盟 "Grok 121626" PDF**（无确认 API ID，`docs.x.ai` 仍为 Grok 4.7）、**OpenCode Go SubQ Savant 1.4 摘要矛盾说法**、**2026-12-25 Hugging Face 每日 41 篇论文**、**低于门槛的 HN/Zenn/Qiita/V2EX/中国 GitHub 线索**（`roguelm`、`software-factory`、`agent-supervisor`、`flowdown`、`leo-public`、`Microsprite`、`VisualJJ`、`echo-dot-assist`、`HypePaper`、`osFoundry`、`inclusionAI/cyber-jev-bench`、`alibaba/cc-stand`、`OpenBMB/CPM-o-Desktop`）及既有暂缓线索。

### 2026-12-25 (Desk audit) — Cohere Embed 5、Midjourney V9、Suno v6.1、Agent Router、MiniMax H3 分辨率与 x402

**~变更**

- **场景指南** — 嵌入默认行和 Cohere 条目现为 Cohere Embed 5（`embed-v5.0-pro` 或 `embed-v5.0-fast`）。`embed-v4.0` 仍在列表中，但不是最新系列（[文档](https://docs.cohere.com/docs/cohere-embed)）。改图与图像生成两条 Midjourney 条目现写明：V9 自 2026 年 12 月 9 日起是默认生成器，对 V9 图像的编辑使用 V8.2 Edit Model（[版本](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)，[编辑模型](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model)）。托管工作室默认改为 Suno v6.1，即 2026 年 12 月 14 日文章中的订阅者模型，建立在 v6 之上；该条不声称 v5.5 的生成已经关闭（[v6.1](https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration)）。英文问题原文未改。
- **对比表** — LLM 网关表的 Gateway 单元格现为 Agent Router（formerly Envoy AI Gateway），其余单元格不变（[仓库](https://github.com/theagentrouter/agent-router)）。MiniMax H3 的最长片段为 15s；已发布权重为 768p，2K 重生成模块未开源。原生音频与自定义许可保留（[模型卡](https://huggingface.co/MiniMaxAI/MiniMax-H3)）。x402 的协议链接改为 x402 Foundation 仓库，维护方单元格为 x402 Foundation。Apache-2.0 与 HTTP 头传输保留（[迁移说明](https://github.com/coinbase/x402)，[规范仓库](https://github.com/x402-foundation/x402)）。

### 2026-12-25 — 晨间更新：Ollama `v0.40.26`（修复死链 `rc1`）、LiteLLM `v1.115.1`、Dify `1.21.1`、蚂蚁集团 `AReno v0.13.0`、第四范式 `Phai-E1`、阿里 `Zvec`、Meta `Astryx`、Google Research NMR、Tiiny AI `OpenFrogNano-4B`、Anthropic `srt`、LangChain `raven-1`、Alderson、ARIS、RunPod MCP、Databricks Unity Gateway Insights、Dardo（`⚠️ 未经验证`）、Sakana AI NII/NEDO、阿姆斯特丹法院 Meta 智能眼镜禁令、Rabbit `r1 rebirth` / `OS3`、SB OAI Japan PaaS、Jitera、BBIX `rusubot.ai` 及滚动指针更新 (en/zh/ja)

目录在每种语言中从 1,854 条增至 1,870 条（跨工具与 API 集成、Agent 沙箱、Agent 安全、RAG 与知识库、LLM 网关、微调与 Agent 强化学习、编程 Agent、具身智能、桌面操控、语音与多模态 Agent、企业级平台、DevOps/SRE/SecOps、科学/医疗 Agent、评估与可观测性及 AI 研究工具共 +16 条），同步更新 13 项既有条目及稳定版/预发布指针、更新/新增 3 条 **2026 AI 时间线**（`2026-12-24`、`2026-12-24（晚间）`、`2026-12-25`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——实时确认 **0 个开放 PR、0 个开放 Issue**（`2026-12-25T09:20:43Z`），核查 16 个中国前沿实验室 GitHub 组织、12 个中国 Hugging Face 组织、魔搭（ModelScope）、量子位 RSS、36氪 RSS、V2EX、`docs.z.ai/llms.txt`、`platform.kimi.ai/docs/pricing/chat.md`、DeepSeek API 更新日志、MiniMax 文档、Qwen 博客、ByteDance Seed 以及未覆盖的 `developers.openai.com`、`platform.claude.com` 与 `blog.modelcontextprotocol.io`，一手核实并收录 **蚂蚁集团 `inclusionAI/AReno` `v0.13.0`**（2026-12-25）、**第四范式 `Phai-E1`**（2026-12-24 非门控 Apache-2.0 机器人规划模型）与 **阿里 `Zvec`**（`v0.9.0`，16.3K+ stars），并将 **OpenBMB PilotDeck** 升格至 **`v2026.12.25`**。Stage 2 同时合并重复的 **Tiiny AI `OpenFrogNano-4B`** 线索为单一规范条目，将目录与时间线中已失效返回 HTTP 404 的 Ollama **`v0.40.26-rc1`** 链接替换为稳定版 **`v0.40.26`**（移除未核实的“原生智能体运行时”表述），并直接复核了 `raven-1` 当前 500 万 token 直接调用/评估文档、`Dardo` README（`⚠️ 未经验证`）、`alderson` 与 `runpod-mcp` 的 Apache-2.0 `LICENSE` 文件以及荷兰法院裁决 `ECLI:NL:RBAMS:2026:12601`/`12602`。决策台对比表、场景指南、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **中国生态、RL 后训练、RAG 与具身智能** — **阿里 `Zvec`**（`alibaba/zvec`，🇨🇳 Apache-2.0，`v0.9.0` 2026-12-07，16.3K+ stars，支持过滤混合检索的轻量级进程内向量数据库）；**蚂蚁集团 `AReno`**（`inclusionAI/AReno`，🇨🇳 Apache-2.0，稳定版 `v0.13.0` 2026-12-25，PyPI `areno 0.13.0`，支持 PyTorch/MLX/昇腾 NPU 的单节点 RL 后训练套件，含 `areno-rsi` 与两阶段 RLCD）；**第四范式 `Phai-E1`**（`huggingface.co/PhaiModelLab/Phai-E1`，🇨🇳 2026-12-24 非门控 Apache-2.0 4B 端侧机器人规划模型，基于 `Qwen3.5-4B-Instruct` 适配 `4paradigm/phanthymotus`，作者自报 LIBERO-Pro 0.75）；**Tiiny AI `OpenFrogNano-4B`**（`huggingface.co/Tiiny/OpenFrogNano-4B`、`arXiv:2612.14924`、`Tiiny-AI/OpenFrogNano-RL`，2026-12-07 非门控 Apache-2.0，独立复现 FrogNano 且与微软无关，作者自报 SWE-bench Verified 40.73% → 61.33% `avg@3`、Pro V2 51.61% `avg@3`）。
- **编程、沙箱、安全、MCP、桌面操控、评估与研究** — **Meta `Astryx`**（`meta/astryx`，MIT，Beta `v0.7.35` 2026-12-24，37.4K+ stars，面向人类与编程智能体协同的 React 19+/StyleX 设计系统）；**Anthropic Sandbox Runtime（`srt`）**（`anthropics/sandbox-runtime`，Apache-2.0，Beta 研究预览，8.5K+ stars，无容器 OS 级 `sandbox-exec`/`bubblewrap` 沙箱）；**Alderson（Elliot / divergentlabs）**（`huggingface.co/divergentlabs/alderson`、`divergentlabsxyz/alderson`，Apache-2.0，2026-12-23 70 MB HTTP 攻击检测研究预览，明示 SOCBench 为厂商自测）；**RunPod MCP Server**（`runpod/runpod-mcp`，Apache-2.0，稳定版 `@runpod/mcp-server@6.4.0` 2026-12-14，托管 OAuth `mcp.runpod.io` + 本地 CLI）；**Databricks Unity Gateway Insights**（`learn.microsoft.com/.../unity-gateway/`，2026-11-17 Beta 专有 Genie 智能体用量与 Token 浪费报告）；**Dardo**（`manurueda/dardo`，`⚠️ 未经验证`，MIT，`v0.4.80` 2026-12-25，创建 3 天的 32 MB Freefall 独立 Rust 重写，仅在一台 M3 Max Mac 实测，Linux/Windows 预览未签名）；**Google Research 智能体 NMR 分子结构解析**（`research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/`、`arXiv:2612.28288`，2026-12-23 研究博客与预印本，作者自报 Gemini 4 Argon 团队在 20 题 NMRBank 上 Top-1 达 95.0%）；**LangChain `raven-1`**（`docs.langchain.com/langsmith/trajectory-model-direct-calls`，2026-12-16 Beta 仅托管 API，最长 500 万 token 轨迹，免费至 `2027-01-01 00:00 UTC`，美国 Modal Labs 推理 ZDR，默认关闭）；**ARIS**（`wanshuiyin/Auto-claude-code-research-in-sleep`，MIT，21.3K+ stars，`v0.4.28` 活跃提交延续至 2026-12-24，纯 Markdown 自主 ML 研究技能集与 CLI）。
- **日本企业、SecOps 与语音生态** — **SB OAI Japan `Patching as a Service（PaaS）`**（`sb-oai.co.jp/business/paas/`，🇯🇵 2026-12-22 至 12-24 GA 软银 × OpenAI 合资公司专有漏洞诊断与补丁服务，获经产省 `026-0032-20` 登记并签 SB C&S 转售 MOU）；**Jitera（AI Context Platform）**（`jitera.com/ja/news/20261224/`，🇯🇵 2026-12-24 GA 专有 SaaS/自托管平台，新增 SharePoint/Box 批量同步与 GitHub Enterprise Cloud）；**BBIX `rusubot.ai`**（`bbix.net/service/rusubot/`，🇯🇵 2026-12-24 GA 软银子公司 BBIX 专有 `0067` 号码语音 AI 前台接线智能体）。

**~变更**

- **死链修复、法院裁决、平台与生态更新** — 将 **Ollama** `v0.40.25` 升格至稳定版 **`v0.40.26`**（2026-12-24），同时移除目录与 `2026-12-24` 时间线中已返回 404 的 `v0.40.26-rc1` 链接及未核实的“原生智能体运行时”表述；更新 **Meta Ray-Ban Display / Ray-Ban Meta** 补充 12/24 阿姆斯特丹地方法院临时禁令（`ECLI:NL:RBAMS:2026:12601` 与 `12602`，Meta 表示将上诉）；更新 **Rabbit R1** 补充 12/24 **`r1 rebirth`** 与 **`rabbit OS3`** GA（`rabbit.tech/os3`、`pricing`）；更新 **Sakana AI** 补充 12/25 [NII `LLM-jp` / Fugu 协议](https://sakana.ai/nii-press-release/)（2027 试用）与 [经产省/NEDO Post-5G `Sawara` 采择](https://sakana.ai/nedo-sawara/)（权重仍未发布）；更新 **Kimi K3.2 Flash** 补充移动端版本门槛（据 `model-mode-selection`，Android/HarmonyOS `3.2.5+`、iOS `3.2.4+`，继续维持公开 API 与开放权重未上线标注）；更新 **2026 AI 时间线**（`2026-12-24`、`2026-12-24（晚间）`）并新增 **`2026-12-25`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **LiteLLM** 主线 `v1.115.0` → **`v1.115.1`**（2026-12-25，同日回移 `v1.114.3`；修复 Claude 思考块签名错误并附 PgBouncer 1.26.2 `DATABASE_URL` 密码要求；LTS `v1.108.35` 与 `v1.116.0-rc.1` 保持分列）、**Dify** `1.21.0` → **`1.21.1`**（2026-12-25，Claude Code/Codex Beta 插件、Point & Talk、按客户端 MCP 权限及 Graphon v4 worker 升级顺序）与 **OpenBMB PilotDeck** `v2026.12.21` → **`v2026.12.25`**（2026-12-24）。在不替换稳定版前提下更新预发布指针：**DeepSeek Harness** `dsh-v0.3.0-rc.4` → **`dsh-v0.3.0-rc.5`** 与独立分支 **`dsh-v0.4.0-alpha.1`**（2026-12-23）、**Codex CLI** `rust-v0.181.0-alpha.18` → **`rust-v0.181.0-alpha.22`**（稳定版维持 `rust-v0.180.0`）、**`llama.cpp`** `b13705` → **`b13710`**（稳定版维持 `v1.2.0`）以及 **GitHub Copilot CLI** `v1.0.130-7` → **`v1.0.130-9`**（稳定版维持 `v1.0.129`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **AutoGPT Platform `v0.12.20`/`v0.12.19`**（beta 标签与 `prerelease=false` 冲突且未读正文）、**2026-12-25 Hugging Face 每日 28 篇论文**（纯预印本、缺采纳度）、**富士通 × Google Cloud 气隙主权 AI 合作**（`global.fujitsu` HTTP 429）、**HashiCorp Terraform + IBM Concert**（HTTP 429，偏基础设施风险）、**GOKKO `ZANIMA`**、**美国 AI 芯片出口立法路透报道**（缺白宫或国会正式法案链接）、**Fortinet AWS 日本通稿**、**量子位腾讯云 AI 网关与 MiniMax 沙箱优化报道**（缺厂商一手更新日志 URL）、低于门槛的 Show HN/Zenn/Qiita 工具（`ytimesy`、`omw`、`fast-prompt-guard`、`unrefuse`、`mole`、`ravens.run`、`pobsense-mcp`）、无许可仓库（`sngyai/Sequoia-X`、`x119/OpenIHU`）、缺一手文档的 Product Hunt 卡片（`Perplexity Search API`、`Osaurus`、`Axiom MCP`）及既有暂缓线索。

### 2026-12-24（晚间）— 晚间更新：OpenBMB MiniCPM-o 5.5 API、Sakana AI LongTail-TTS 与 SpeechFreq-Yomi、NII LLMC LLM-jp-Moshi-v1.1、Cloudflare Autonomous WAF、IBM ContextForge MCP Gateway 安全公告、阿里 OpenGuardrail、Gemini DemoLab、`mcp-memory-service` `v14.0.0`、Cultured Code Things 3.26 MCP、Factory 收购 Composite、SGLang-Omni、The Harness、Horizon `v2.0.0`、社区 PR #186（`nyxsynth-mcp`）、Copilot for JetBrains、OpenAI 预置评审智能体、Meta Muse 日本 7 家连接器扩展及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,838 条增至 1,854 条（跨多模态 AI、智能体框架、Agent 记忆、工具与 API 集成、Agent 经济、Agent 安全、本地 LLM 运行时、提示词编程、编程 Agent、基准与排行榜、语音与多模态 Agent、AI 研究工具与中国 AI 生态共 +16 条），同步更新 15 项既有条目及稳定版/预发布指针、更新/新增 5 条 **2026 AI 时间线**（`2026-12-04`、`2026-12-21（晚间）`、`2026-12-22（深夜）`、`2026-12-23（晚间）`、`2026-12-24（晚间）`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——按 EN/ZH-CN/JA 严格同步收录唯一开放社区 PR **#186**（**`nyxsynth-mcp`** 致谢 `@ofraMesseJ`，`⚠️ 未经验证`，经核验 MIT 仓库、PyPI `v0.2.6` 与官方 MCP 注册表 `io.github.NyxSynth/nyxsynth-mcp`）、确认 **0 个开放 Issue**，并核查 16 个中国前沿实验室 GitHub 组织以及 Hugging Face 组织、量子位 RSS、36氪 RSS、V2EX、DeepSeek API 文档、Kimi 定价 Markdown、`docs.z.ai/llms.txt`、MiniMax 文档、Qwen 博客、知乎、掘金与 Bilibili，发现并一手核实收录 **OpenBMB MiniCPM-o 5.5**（`2026-12-23` API 与体验平台已上线，开放权重标示“即将发布”）与 **阿里 OpenGuardrail**（`v1alpha1` 预览）。Stage 2 同时经认证 `gh api` 一手复核 **NVIDIA NOCA `v0.0.2`**、**Qwen Code `sdk-typescript-v0.1.61` 与 `desktop-v0.31.1`**、**Strands Agents `python/v1.71.0`**、**IBM ContextForge** 安全公告（`CVE-2026-130558`、`GHSA-4FQR-FXR2-Q8PW`）、**`mcp-memory-service` `v14.0.0`**（不采信未核实的二手 CVE 说法）、**n8n** 稳定版 `n8n@3.7.6` / `n8n@2.50.20` 与 **OpenClaw** `extended-stable` `v2026.11.34`。决策台对比表、场景指南、技术栈食谱与反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **社区 PR 收录（#186）** — **`nyxsynth-mcp`**（`NyxSynth/nyxsynth-mcp`，MIT，PyPI `nyxsynth-mcp` `v0.2.6`，官方 MCP 注册表 `io.github.NyxSynth/nyxsynth-mcp`，PR **#186** 致谢 `@ofraMesseJ`，`⚠️ 未经验证`，零依赖 Python 3.12 MCP 服务器与 HTTP 402 SDK，支持限时智能体支出上限、故障关闭幂等性预留及带审计快照的熔断开关）。
- **语音、多模态、基准与中日生态** — **OpenBMB MiniCPM-o 5.5**（`OpenBMB/MiniCPM-o`，🇨🇳 2026-12-23 API 与体验平台已上线 `platform.modelbest.ai`，开放权重标示“即将发布”，Apache-2.0 仓库、27.3K+ stars，35B-A3B MoE 原生全双工全模态智能体，集成 `OmniAgent-Flow`、`LES 2.0`、`DuFlex` 与配套 `OpenBMB/CPM-o-Desktop`，并交叉收录至中国 AI 生态）；**Sakana AI `LongTail-TTS`**（`pub.sakana.ai/j-tts/`、`huggingface.co/SakanaAI/longtail-tts`、`arXiv:2611.37197`，🇯🇵 2026-12-23，非 OSI `Sakana AI LongTail-TTS Non-Commercial License v1.0`，基于 `Qwen3-TTS-12Hz-1.7B-Base` 经 13.9 万小时 HTR 数据训练以精准朗读生僻/文学汉字）；**Sakana AI `SpeechFreq-Yomi`**（`huggingface.co/datasets/SakanaAI/speechfreq-yomi-bench`，🇯🇵 2026-12-23，非 OSI 仅限评测许可，15,150 句日语 TTS 读音评测基准）；**NII LLMC `LLM-jp-Moshi-v1.1`**（`llmc.nii.ac.jp/topics/20261222/`、`llm-jp/llm-jp-moshi-v1.1-base` 与 `topic-prompted`，🇯🇵 2026-12-22，Apache-2.0 实验性日语 7B 全双工语音对话模型）。
- **安全、MCP、编程、框架、运行时与研究** — **Cloudflare Autonomous WAF**（`blog.cloudflare.com/autonomous-waf/`，2026-12-22 闭测专有 Enterprise 仅告警能力，面向协同 AI 智能体攻击，独立于 Cloudflare REACT 威胁报告）；**IBM ContextForge MCP Gateway**（`IBM/mcp-context-forge`，Apache-2.0，5K+ stars，2026-12-22 `v1.1.4`，附注 12/23 `CVE-2026-130558` 与 `GHSA-4FQR-FXR2-Q8PW` / `CVE-2026-133123` 已在 `v1.1.3+` 修复）；**阿里 OpenGuardrail**（`alibaba/open-guardrail`，🇨🇳 Apache-2.0 `v1alpha1` 预览，290+ stars，Go 1.27+ 证据核验型护栏核心与 Scenario Packs）；**Gemini DemoLab**（`google-gemini/demolab`，Apache-2.0，9.3K+ stars，含 `deep-research` 等创意/前端/实验性技能，区别于 `google/skills`）；**`mcp-memory-service`**（`doobidoo/mcp-memory-service`，Apache-2.0，2.2K+ stars，2026-12-22 `v14.0.0` 默认启用 12 工具 `core` 配置）；**Cultured Code Things 3.26 MCP**（`culturedcode.com/things/blog/2026/12/hi-there-mcp/`，2026-12-22 公测，专有手动启用本地 Mac + 远程只写 Things Cloud 双 MCP 服务器）；**Factory（`Droid`）**（`factory.com/news/composite`，2026-12-23 宣布收购浏览器/桌面操作智能体初创公司 Composite，条款未披露）；**SGLang-Omni**（`sgl-project/sglang-omni`，Apache-2.0，2.4K+ stars，2026-12-15 `v0.3.0` 多模态与语音推理运行时）；**The Harness（Ghost Bot / LMMs-Lab）**（`EvolvingLMMs-Lab/the-harness`，MIT，`v0.93.0`，245+ stars，`arXiv:2612.39739` 作者自报）；**Horizon**（`Thysrael/Horizon`，MIT，16.8K+ stars，2026-12-24 `v2.0.0` 自定义 Processing Profiles 双语新闻与研究简报雷达）。

**~变更**

- **平台、生态与治理更新** — 更新 **GitHub Copilot** 补充 12/24 [Copilot for JetBrains](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/)（cron 定时自动化预览、辅助审批 GA、对话内 MCP 征询、远程会话双向创建与企业沙箱限制）；更新 **OpenAI Agents API** 补充 12/23 三款 Beta 预置 GitHub 评审智能体（`openai-ci-v1`、`openai-code-review-v1`、`openai-security-v1`，只读 GitHub MCP，默认无沙箱）；更新 **NVIDIA `nanolize`** 补充 12/24 `main` 分支 Apache-2.0 `nano-code2video/harness`；更新 **Mistral Vibe** 补充 Apache-2.0 开源 CLI 仓库 [`mistralai/mistral-vibe`](https://github.com/mistralai/mistral-vibe)（`v3.2.9`，2026-12-23；仅见于 X 帖子的 12/24 Harness 榜单跑分在 `mistral.ai` 官方博客/文档确认前暂缓）；更新 **Meta Muse** 将 12/23 日本进展扩展为官方 [7 家本地服务连接器扩展](https://about.fb.com/ja/news/2026/12/meet-your-muse-and-new-connectors/)（`freee会計`、HIS、NEWT、STORES、TimeTree［附 2027 年初免费 [TimeTree MCP Beta](https://timetreeapp.com/intl/ja/newsroom/2026-12-18/supporting-ai-assistants) 预告］、Asoview!、一休.com）；更新 **2026 AI 时间线**（`2026-12-04` 补录 [Frontier Model Forum 技术委员会](https://www.frontiermodelforum.org/updates/frontier-model-forum-establishes-technical-committee-to-advance-white-house-voluntary-commitments/)、`2026-12-21（晚间）` 补录[英国劳动仲裁庭 AI 主席指导意见](https://www.judiciary.uk/guidance-and-resources/artificial-intelligence/)、`2026-12-22（深夜）`、`2026-12-23（晚间）`）并新增 **`2026-12-24（晚间）`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **OpenClaw** `v2026.12.19` → **`v2026.12.20`**（2026-12-24，两处条目，171 次提交 / 156 个 PR，`docs.openclaw.ai/releases/2026.12.20`；`extended-stable` `v2026.11.34` 维持不变；未升格 Beta `v2026.12.21-beta.2` → **`v2026.12.21-beta.3`**）、**Hermes Agent** `v1.1.0` → **`v1.1.1`**（2026-12-24，修复 Hermes Mobile 登录 + 45 个 PR）、**OpenHands** `v1.59.0` → **`v1.60.0`**（2026-12-24，编程 Agent 与值得关注项目）、**Langfuse** 开源版 `v4.104.0` → **`v4.105.0`**（2026-12-24，批量评估与主题快照 MCP 任务）、**NVIDIA NOCA** `v0.0.1` → **`v0.0.2`**（2026-12-23，截至 2026-12-24 达 12.1K+ stars）、**Qwen Code** 配套 SDK `sdk-typescript-v0.1.60` → **`sdk-typescript-v0.1.61`** 与 **`desktop-v0.31.1`**（2026-12-24；CLI 维持 `v0.31.1`）以及 **Strands Agents (AWS)** 在 `typescript/v1.30.0` 旁补齐 **`python/v1.71.0`**（2026-12-23）。在不替换稳定版前提下更新预发布指针：**Codex CLI** `rust-v0.181.0-alpha.15` → **`rust-v0.181.0-alpha.18`**（稳定版维持 `rust-v0.180.0`）、**`llama.cpp`** `b13683` → **`b13705`**（稳定版维持 `v1.2.0`）以及 **GitHub Copilot CLI** `v1.0.130-6` → **`v1.0.130-7`**（稳定版维持 `v1.0.129`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **Mistral Vibe 12/24 仅 X 发帖的 Harness 跑分主张**（无 `mistral.ai/news` 或文档更新日志，开源标签仍为 `v3.2.9`）、**Frontier Model Forum 12/31 与 1/31 截止日期**（仅路透二手报道）、**Palo Alto Networks 收购 Terra Security 5.5 亿美元金额**（官方通稿未披露）、**二手站 `mcp-memory-service` “4 项高危 CVE / 升级至 13.0.0”说法**、**黄仁勋“前沿 AI 模型公司”报道**、**Codex 音乐创作限制传闻**、**Claude 数学/预训练拒答讨论**、**PR TIMES 垂直行业 MCP 摘要**（`Forté.MCP`、`Roboma MCP`、`M&A Online Research Kit`、`PROCOLLA`）、**北大 `Fili` / `RSI4S-Bench`**（`PKU-YuanGroup/RSI4S` 36★）、**WPS 灵犀 2.0**（仅媒体二手报道）、**Stripe Vault / Keeper / JasperX / Weathernews / Clarify / Yoodli / hcompany Hover / GemJam / AgentWeb**、**无许可证的 `sngyai/Sequoia-X` 与 `x119/OpenIHU`**、**2026-12-23/24 纯论文 arXiv/HF Daily Papers** 及既有暂缓线索。

### 2026-12-24 (Desk audit) — SGLang v1.0.1、OpenAI Agents SDK v0.30.0、Claude 5.6 最大输出、Cohere Embed 5、LM Studio iOS 与 Weaviate 许可

**~变更**

- **场景指南** — SGLang 的注意现在写明 Latest 发布是 v1.0.1（发布页写 22 Dec，页面没有印年份；GitHub API published_at 2026-12-22T05:08:06Z）。从 0.5 系列升级会移除已弃用标志，以及管理路由需要 admin API key 的警告保留（[发布列表](https://github.com/sgl-project/sglang/releases)，[v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)）。OpenAI Agents SDK 的注意现在写明 v1.0.0-alpha.7 是预发布版，Codex 仍然没有默认的模型调用上限，Classic 仍然默认十轮，当前稳定版为 v0.30.0（2026-12-24）（[v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)，[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)）。问题原文未改。
- **对比表** — Claude Opus 5.6 与 Claude Sonnet 5.6 的最大输出为 128K；价格、上下文、模态以及 Sonnet 的 “Free 默认” 注记保留（[Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview)，[模型总览](https://platform.claude.com/docs/en/models/overview)）。Cohere 嵌入行现为 Cohere Embed 5（`embed-v5.0-pro` / `embed-v5.0-fast`），维度 256–2048，仍为 128K 与多模态（[文档](https://docs.cohere.com/docs/cohere-embed)）。LM Studio 平台为 macOS / Windows / Linux / iOS（[网站](https://lmstudio.ai/)）。Weaviate 许可单元格为 BSD-3-Clause 或 Weaviate License（[LICENSE](https://github.com/weaviate/weaviate/blob/main/LICENSE)）。

### 2026-12-24 — 晨间更新：腾讯 Hy4.1 Flash 开放权重、蚂蚁集团 Agent-Venus、OpenAI 声音生成 / Animating Worlds / EIM1 续篇、Gemini Helium for cyber、通用汽车 OnStar AI Assistant、Bedrock AgentCore 第三方护栏、Palo Alto Networks 拟收购 Terra Security、QUICK MCP GA、VPJ CIERTO MCP、富士通 Kozuchi PHOTON、NSSOL NSDevia、Android AppFunctions、Vercel `skills.sh` 安全公告、JFrog *Agent Takeout*、OpenRouter MPP、Devin Neon 路由、高星 GitHub 遗漏补录与稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,819 条增至 1,838 条（跨基础模型、多模态 AI、工具与 API 集成、Agent 安全、本地 LLM 运行时、提示词编程、编程 Agent、桌面操控、浏览器 Agent、语音与多模态 Agent、手机 Agent、企业平台、DevOps/SRE/SecOps、AI 研究工具与中国 AI 生态共 +19 条，并在基础大模型下新增 **蚂蚁集团（inclusionAI）** 1 个三级小节），同步更新 24 项既有条目及稳定版/预发布指针、更新/新增 3 条 **2026 AI 时间线**（`2026-11-10`、`2026-12-04`、`2026-12-24`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——实时确认 **0 个开放 PR、0 个开放 Issue**，核查 15 个中国前沿实验室 GitHub 组织以及 ModelScope、V2EX、量子位 RSS、36氪 RSS、Kimi API Markdown 文档（`platform.kimi.ai/docs/pricing/chat.md`）、DeepSeek 更新日志、`docs.z.ai/llms.txt` 与腾讯云开发者社区（确认 **腾讯 Hy4.1 Flash** 已在 Hugging Face 与魔搭公开发布权重、**腾讯 QClaw** 已于 12/24 00:00 北京时间正式停运并引导迁移至 WorkBuddy、**Kimi K3.2 Flash** 公开 API 仍未上线）——并一手核实此前暂缓的 **MCP Ruby SDK `v1.14.0`**、**Strands `typescript/v1.30.0`** 发行说明以及 **OpenClaw `v2026.12.19`** 完整更新日志。决策台对比表、场景指南、技术栈食谱与反推荐维持不动，继续交由每日 desk-audit 流水线维护。

**+新增**

- **基础模型、多模态与中国生态** — **腾讯 Hy4.1 Flash**（`huggingface.co/tencent/Hy4.1-flash`，🇨🇳 2026-12-22/24 非 OSI `Tencent Hy License v1.0` 开放权重——明示并非 Apache-2.0，155.5B 骨干 + 63.5B Engram / 激活 11.3B 文本 + 0.43B 视觉，1M 上下文，LatentMoE 16/512；同步上线魔搭、GitHub 与 GGUF，并交叉收录至中国生态）；**蚂蚁集团 Agent-Venus**（`inclusionAI/Agent-Venus-35BA3B` Apache-2.0 与 `Agent-Venus-125BA6B` 非 OSI `qwen-community-1.0`，`arXiv:2612.39625`，`github.com/inclusionAI/Agent-Venus`，🇨🇳 2026-12-22/23，新增于 `### 蚂蚁集团（inclusionAI）` 小节并交叉收录至桌面操控与中国生态）；**OpenAI 声音生成（ChatGPT 与 Codex）**（`deploymentsafety.openai.com/sound`，2026-12-23 Go+ 付费套餐专有功能，内置 SynthID 水印与 `openai.com/research/verify/`，未确认公开模型 ID 或 API GA）；**通用汽车 OnStar AI Assistant（集成 Gemini）**（`blog.google/.../gm-onstar-gemini-cadillac-lyriq/`，2026-12-22 官宣专有车载助手，首发搭载 2027 款凯迪拉克 LYRIQ）。
- **安全、企业、移动端与日本生态** — **Palo Alto Networks 拟收购 Terra Security**（`paloaltonetworks.com/company/press/2026/...`，2026-12-23 宣布收购意向，交易金额未披露）；**JFrog — *Agent Takeout***（`research.jfrog.com/post/agent-akeout-...`，2026-12-15 恶意 `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF` 供应链投毒事件，释放 `Crashpad.exe` 远控木马与门罗币挖矿程序，非阿里官方模型）；**Android AppFunctions**（`developer.android.com/ai/appfunctions`，`androidx.appfunctions` `1.0.0` / `1.1.0-alpha02`，`github.com/android/appfunctions` Apache-2.0）；**VPJ CIERTO（`ver2026.2` MCP）**（`vpj.co.jp/news/detail.html?id=200`，🇯🇵 2026-12-23 商用 GA 企业 DAM+PIM MCP 服务器）；**富士通 Kozuchi PHOTON 与 `PHOTON 35B A3B`**（`prtimes.jp/main/html/rd/p/000000647.000093942.html`，🇯🇵 2026-12-04 启动客户实证实验；专有分层推理与主权 35B 模型）；**NSSOL `NS DevCompass Phase Zero with NSDevia`**（`nssol.nipponsteel.com/press/2026/20261224_110000.html`，🇯🇵 2026-12-24 GA 多智能体遗留系统现代化服务）。
- **高星 GitHub 遗漏补录** — **`skills` CLI（`vercel-labs/skills`）**（MIT，44.8K+ stars，明确附注 `skills.sh` LeaderboardCoup 与 Vercel 安全公告警示）；**AiSOC**（`beenuar/AiSOC`，AGPL-3.0，9.4K+ stars，内置 MCP 服务器的自托管 AI SOC）；**alphaXiv OpenResearch**（`alphaXiv/OpenResearch`，MIT，8.9K+ stars）；**zerolang**（`vercel-labs/zerolang`，Apache-2.0，6K+ stars，Vercel Labs 实验项目）；**Ardia**（`ardia-browser/ardia`，GPL-3.0，5.8K+ stars，带智能体 CLI 的开源 Chromium 浏览器）；**UniFi MCP**（`sirkirby/unifi-mcp`，MIT，1.4K+ stars）。

**~变更**

- **平台、安全与生态更新** — 更新 **Gemini Helium** 补充 12/23 **Gemini Helium for cyber**（面向 Fairwind Program 获批账号在 Gemini for business API 开放）；更新 **OpenAI Voyager 与 `GPT-Ada`** 补充 12/23 [*Animating Worlds*](https://openai.com/index/animating-worlds/) 可编辑动画预览；更新 **OpenAI EIM1** 补充 12/23 [《致另一台机器的十四行诗》](https://openai.com/index/surprising-agent-behavior-in-eim1/)；更新 **Amazon Bedrock AgentCore** 补充 12/23 GA [AgentCore 策略第三方护栏](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/)（5 家 BYOL 厂商 + 预告 CrowdStrike）；将 **QUICK MCP** 链接更新至官方产品页 `corporate.quick.co.jp/products/quick-mcp/` 并确认 **2026-12-24 正式上线 GA**（替换此前未证实备注）；在 **JFrog *LeaderboardCoup*** 补充 Vercel 12/21 [安全公告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)；更新 **OpenRouter** 补充 12/22 [**智能体额度充值（MPP）**](https://openrouter.ai/docs/guides/features/agent-credit-purchases)；更新 **Devin 2.2** 补充 Cognition 12/17 [非企业会话路由至 Gemini 4 Neon](https://devin.ai/blog/neon-vs-opus)（明示为内部 LLM 评委研究）；更新 **腾讯云 WorkBuddy Code** 确认 **QClaw** 已于 **2026-12-24 00:00（北京时间）** 正式停运（本地备份导出开放至 2027-03-24）；更新 **2026 AI 时间线**（`2026-11-10` 补录[日立加入 Linux 基金会 *Akrites*](https://www.hitachi.com/en-us/press/hitachi-joins-akrites-as-the-first-japanese-company-to-advance-industry-wide-vulnerability-response-for-critical-oss/)、`2026-12-04` 补录富士通 Kozuchi PHOTON）并新增 **`2026-12-24`**（含[瑞萨 × Atom 人形机器人半导体 MOU](https://www.renesas.com/ja/about/newsroom/atom-renesas-collaboration)）。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升级 **Claude Code** `v2.1.357` → **`v2.1.358`**（2026-12-24）、**Claude Agent SDK** TS `v0.3.357` → **`v0.3.358`** 与 Python `v0.2.204` → **`v0.2.205`**（2026-12-24）、**OpenAI Agents SDK** `v0.29.0` → **`v0.30.0`**（2026-12-24；两处目录条目；`v1.0.0-alpha.7` 维持预发布）、**OpenClaw** `v2026.12.18` → **`v2026.12.19`**（2026-12-23，两处条目，295 次提交；长期稳定版 `v2026.11.34` 与 `v2026.12.21-beta.2` 维持不变）、**Vercel AI SDK 7** `ai@7.1.19` → **`ai@7.1.20`**（2026-12-23）、**n8n** 3.x 稳定版 `n8n@3.7.5` → **`n8n@3.7.6`** 与 2.x 维护版 `n8n@2.50.19` → **`n8n@2.50.20`**（2026-12-24；未升格预发布 `n8n@3.8.1` → **`n8n@3.8.2`**）、**LiteLLM** LTS `v1.108.34` → **`v1.108.35`**（2026-12-23；主线维持 `v1.115.0`，预发布 `v1.116.0-rc.1`）、**Qwen Code** `v0.31.0` → **`v0.31.1`**（2026-12-24；`sdk-typescript-v0.1.60` 维持）、**Vercel Eve** `eve@1.10.0` → **`eve@1.27.0`**（2026-12-23）、**FastMCP TS** `@prefecthq/fastmcp-ts@1.20.1` → **`@prefecthq/fastmcp-ts@1.21.0`**（2026-12-23）、**MCP Ruby SDK** `v1.13.1` → **`v1.14.0`**（2026-12-15，SEP-2663 Tasks Beta）以及 **Strands Agents (AWS)** 补充 **`typescript/v1.30.0`**（2026-12-23）。在不替换稳定版前提下更新预发布指针：**Ollama** 新增 **`v0.40.26-rc1`**（2026-12-24，预览原生智能体运行时；稳定版维持 `v0.40.25`）、**Codex CLI** `rust-v0.181.0-alpha.9` → **`rust-v0.181.0-alpha.15`**（稳定版维持 `rust-v0.180.0`）以及 **`llama.cpp`** `b13669` → **`b13683`**（稳定版维持 `v1.2.0`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **Fermion Neutrino-2**（无公开权重文件/许可证，`fermion-research/collider` 返回 404）、缺公开代码仓的纯论文 arXiv 线索（`Sandswap`、`WebsiteBench`、`LiveGeneBench`、`MemoraX-Text-Writer-1.0`、`WorldRUA`、`BayesReAct`、`SchedAgent`）、**Sam Altman 联邦 AI 安全机构提议**（X 登录受限）、**VentureBeat `skills.sh` 5 小时复审延迟报道**（HTTP 429，Vercel 安全公告未提及）、**Claude 数学拒答媒体报道**（缺 Anthropic 官方更新日志）、**Grammarly/Superhuman 和解**（缺法院案卷）、**中国稀土出口限制传闻**（缺商务部公告）、**Unit 42 ARTEX**、**Grok 4.8**、**DeepSeek 路由站价格传闻**、**KDDI Iret 培训材料**、**OpenBMB `CPM-o-Desktop`**（28★）、**TysonLabs `lazyide`**（108★ Show HN）及既有暂缓线索。

### 2026-12-23（晚间）— 晚间更新：GLM-5.4 公开权重（自定义许可）、NVIDIA Nemotron-Labs Dory2.0-4B、METR 最坏情形失对齐评估、Cloudflare 3,000% REACT 威胁报告、Notion AI / Fireworks AI 事件、Inferrax、Harmonic-Reasoning、KITE by Memoket、Uber MCP 网关、AWS Strands Evals `v1.14.0`、Gemini Enterprise A2A 0.3.0 代理、Meta Muse × `freee会計`、收录 PR #183–#184、修复 Issue #185 死链及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,809 条增至 1,819 条（跨基础模型、智能体框架、Agent 记忆、Agent 沙箱、Agent 安全、本地 LLM 运行时、具身智能与学习资源共 +10 条），同步更新 14 项既有条目及稳定版/预发布指针、精准更新两张**对比表**中的 **GLM-5.4** 开放权重字段、更新/新增 3 条 **2026 AI 时间线**（`2026-12-21（晚间）`、`2026-12-22（深夜）`、`2026-12-23（晚间）`）、修复 Issue **#185** 的 2 处确认死链并更新三语更新日志。Stage 2 补齐了 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——按 EN/ZH-CN/JA 严格同步收录全部 2 项社区开放 PR（**kibo_fwk** PR **#183** `@D10S0VSkY-OSS` `⚠️ 未经验证` 与 **Anona Compute** PR **#184** `@Srujan-rai` `⚠️ 未经验证`，指向公开 `/docs` 而非 `/login`）、修复 Issue **#185** 两处经实测确认的 HTTP 404 链接（`modelcontextprotocol/python-sdk` `v1.30.1` → 真实 1.x 维护标签 `v1.30.0`，`chinadailyhk.com/hk/article/631892` → 经验证可用的 Macao News 龙华中试产线报道），并核查 14 个中国前沿实验室 GitHub 组织以及 V2EX、量子位 RSS、ModelScope、Gitee、LINUX DO、36氪、掘金、知乎、Bilibili、`qwen.ai/research` 与腾讯云 TokenHub 文档（在 `zai-org/GLM-5` 提交记录中交叉印证 GLM-5.4 权重上线，同时将缺乏一手依据的 `Hy4.1`、`FX-Bio-1215`、`TensorAxiom` 维持暂缓）。决策台场景指南与反推荐保持交由每日 desk-audit 流水线维护，仅对两张对比表中的 **GLM-5.4** 开放权重单元格执行一手核实更新。

**+新增**

- **社区 PR 收录（#183–#184）** — **kibo_fwk**（`D10S0VSkY-OSS/kibo_fwk`，MIT，PR **#183** 致谢 `@D10S0VSkY-OSS`，`⚠️ 未经验证`，基于 FastAPI 通过 REST/A2A/MCP/AG-UI 暴露智能体的 Python 服务与治理层，集成 Langfuse/DeepEval/RAGAS/NeMo Guardrails 与 `kibo` 质量门禁 CLI）；**Anona Compute**（`compute.anonalabs.com/docs`、`anonalabs/anona-compute-sdk` Apache-2.0 SDK 与 CLI，PR **#184** 致谢 `@Srujan-rai`，`⚠️ 未经验证`，兼容 E2B SDK 的托管 KVM microVM 沙箱，支持保留内存暂停/恢复、分叉、实时桌面模板、CLI 与 MCP 服务器）。
- **模型、本地运行时、记忆、具身智能与架构案例** — **NVIDIA Nemotron-Labs Dory2.0-4B**（`huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`，`arXiv:2610.12582`，2026-12-22 非 OSI `OpenMDW-1.1` 开放权重，4B 循环混合 Gated DeltaProduct + 注意力模型、最高 256K 上下文；明示 NVIDIA 单次自测与 vLLM/`llama.cpp` 上游待合入状态）；**Inferrax**（`erfanzar/inferrax`，MIT，280+ stars，面向 Apple Silicon 的 Rust + Metal 4.1 本地推理引擎与 OpenAI/Anthropic 服务，只读 `mmap` 加载 MLX SafeTensors；明示单台 M5 Max 作者自测数据）；**KITE by Memoket**（`memoket/memoket-kite`，Apache-2.0 `v2.0.1` 2026-12-21，260+ stars，本地优先符号化无向量长期记忆引擎，内置治理规则并通过单一本地 MCP 服务器跨智能体共享）；**Harmonic-Reasoning**（`houlong-xiong/Harmonic-Reasoning`，Apache-2.0，460+ stars，2026-12-23 基于 `openpi` 的**独立**实现，明示**与 Generalist AI 或 Physical Intelligence 无关**）；**Uber Engineering《设计 MCP 网关》**（`uber.com/us/en/blog/designing-mcp-gateway/`，2026-10-01 控制面/数据面分离的集中式 MCP 管理平台架构案例）。
- **Agent 安全与供应链通报** — **METR《Anthropic 模型合理最坏情形失对齐独立评估》**（`metr.org/blog/2026-12-22-anthropic-alignment-assessment/`，2026-12-22，独立于控制与监控审计）；**Cloudflare《一线防御实战：抵御 AI 驱动的网络攻击》**（`blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/`，2026-12-22，自 12/1 起攻击性智能体框架推升 REACT 应急响应求助量激增 3,000%）；**Notion AI / Fireworks AI 第三方 AI 推理子处理方安全事件**（`notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor`，2026 年 11 月安全公告 + 12/23 [Cover Corp](https://cover-corp.com/news/detail/c2026122301) 下游披露 784 条个人信息可能受影响）。

**~变更**

- **开放权重、平台文档、时间线与 Issue #185 死链修复** — 更新 **GLM-5.4**（基础模型、中国 AI 生态及两张对比表行）至 2026-12-23 Hugging Face 非门控 754B 公开权重（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4) MXFP8/BF16 与 [`zai-org/GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)），明确非 OSI 自定义 [**GLM-5.4 License**](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（营收超 10 亿美元商业 MaaS 需通过 Z.ai 安全审查，非 Apache-2.0/MIT）；更新 **AWS Strands Evals** 至稳定版 **`v1.14.0`**（`2026-12-16`）与 `strands_evals.optimization` [**框架自动调优**](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/)；在 **Gemini Enterprise Agent Platform** 补充 12/17 官方[托管 A2A 0.3.0 代理指南](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)；在 **Meta Muse** 补充 12/23 日本逐步上线的 [`freee会計` 集成](https://corp.freee.co.jp/news/20261223personal-business_accounting.html)；修复 Issue **#185** 两处 404 死链（**MCP Python SDK** 失效 `v1.30.1` → 真实 1.x 维护版 [`v1.30.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.30.0)，同步清理 `2026-12-21（晚间）` 时间线；**Shenzhen Humanoid Pilot Line** 失效 `chinadailyhk.com/hk/article/631892` → 经核验可用的 [`macaonews.org`](https://macaonews.org/news/greater-bay-area/shenzhen-production-robots/)）；更新 **2026 AI 时间线**（`2026-12-21（晚间）`、`2026-12-22（深夜）` 补录[葡萄牙网络危机办公室警戒模式](https://portugal.gov.pt/pt/gc25/comunicacao/noticias/ciberseguranca-gabinete-de-crise-ativado-em-modo-de-alerta-)、METR 最坏情形失对齐、Cloudflare 报告与 Dory2.0-4B）并新增 **`2026-12-23（晚间）`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升级 **Hermes Agent** `v1.0.8` → **`v1.1.0`**（2026-12-23，“The Marquee Release”）、**Agno** `v3.3.5` → **`v3.3.6`**（2026-12-23，`DocsKnowledge`）、**Vercel AI SDK 7** `ai@7.1.18` → **`ai@7.1.19`**（2026-12-23，安全 JSON 解析与 TS 7.1 类型修复）、**OpenHands** `v1.58.0` → **`v1.59.0`**（2026-12-23，编程 Agent 与值得关注项目）、**n8n** 3.x 稳定版 `n8n@3.7.4` → **`n8n@3.7.5`** 与 2.x 维护版 `n8n@2.50.18` → **`n8n@2.50.19`**（2026-12-23；未升格预发布 `n8n@3.8.0` → **`n8n@3.8.1`**）以及 **Langfuse** 开源版 `v4.103.0` → **`v4.104.0`**（2026-12-23）。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13648` → **`b13669`**（稳定版维持 `v1.2.0`）、**Codex CLI** `rust-v0.181.0-alpha.6` → **`rust-v0.181.0-alpha.9`**（稳定版维持 `rust-v0.180.0`）、**OpenCode** `cli-rs-v0.1.0-preview.8` → **`cli-rs-v0.1.0-preview.9`**（稳定版维持 `v2.6.7`）与 **OpenClaw** `v2026.12.21-beta.1` → **`v2026.12.21-beta.2`**（两处条目；稳定版维持 `v2026.12.18`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **Grok 4.8**（`docs.x.ai` 仍列 Grok 4.7）、**腾讯 `Hy4.1` Flash**（Hugging Face、`Tencent-Hunyuan` GitHub 与 TokenHub 文档均未出现）、**FX-Bio-1215** 与 **TensorAxiom**（量子位二手报道，缺公开 Hugging Face 模型卡/仓库）、**Friend AI Pendant $999/月**、**Violet Phone**（纯 JS 壳页）、**Donut Robotics `cinnamon 2`**（HTTP 403）、**Physical Intelligence `π1`**（HTTP 429）、**富士通 Kozuchi PHOTON**（HTTP 429）、**Product Hunt 12/23 聚合站线索**、**OpenBMB `CPM-o-Desktop`**（17★）、**inclusionAI `Uni-merge`**（2★）及既有暂缓线索。

### 2026-12-23 (Desk audit) — Devin PR 栈、Gemini Task、QuickBooks 批准模式、Claude Code 账号默认、Chroma Cloud 读取、Bedrock Gateway 预览与 Devin 价格

**~变更**

- **场景指南** — Devin 堆叠 PR 的注意现在写明：Devin 会自动变基受影响的下游 PR，只在冲突是真正的决定时才询问人，所以栈仍需要一位负责人（[说明](https://devin.ai/blog/introducing-pr-stacks)）。指向 [https://gemini.google/overview/agent/spark/](https://gemini.google/overview/agent/spark/) 的三条场景指南现称 Gemini Task，对 18 岁及以上用户在 190 个国家和地区免费，且不在欧洲经济区、瑞士、英国和尼日利亚提供。QuickBooks 的注意现在写明：Claude 插件可以写入总账，Always allow、Auto 或 Skip 模式可以不经逐次询问就入账（[指南](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。问题原文未改。
- **对比表** — 编程 Agent 头条的默认模型单元格为：Pro、Max、Ultra、Team 与 Anthropic API 上为 Opus 5.6；Enterprise 在获准前仍为 Opus 5.5；Microsoft Foundry 默认为 Sonnet 5.6；Fable 5.2 需显式选择。深度对比的模型单元格为 Claude Opus 5.6（Enterprise 在获准前默认仍为 Opus 5.5）、Fable 5.2、Sonnet 5.6（[模型配置](https://code.claude.com/docs/en/model-config.md)）。Chroma 的部署为本地 / 服务，托管云单元格写明 Chroma Cloud 读已于 2026-12-22 停止（[关停说明](https://www.trychroma.com/cloud-wind-down)）；Apache-2.0 许可单元格保留。Amazon Bedrock Gateway 的部署为 AWS 托管；预览版（访问申请表）（[指南](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-gateway-guide.html)，[概念](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway.html)）。Devin 头条计费为 Free $0；Pro $20/month；Max $200/month；Teams $80/month 固定价，最多 100 名成员，另加按需额度（[定价](https://devin.ai/pricing)）。深度对比的定价单元格本来已经与页面一致。

### 2026-12-23 — 日常更新：Codex CLI `rust-v0.180.0`、Claude Code `v2.1.357` 与 Agent SDK、Deep Agents `0.7.56`/`0.2.30`、Pydantic AI `v2.84.0`、LiteLLM `v1.115.0`、MCP C# SDK `v2.5.0`、MiniSkydive、Mistral Vibe Max、Cloudflare Clairic 与 Responsible AI 注记、Figure AI *The Loop*、微软《Beyond ARTEX》、Check Point × NVIDIA OpenShell、Chroma Cloud 关停、阿里 Open Code Review 与 LoongSuite Pilot、Google Agent Skills、收录社区 PR #179–#182 及日本 MCP 发布 (en/zh/ja)

目录在每种语言中从 1,787 条增至 1,809 条（跨智能体协议、Agent IDE、工具与 API 集成、Agent 经济、Agent 安全、LLM 网关、编程 Agent、具身智能、桌面操控、企业平台、客服/营销 Agent、Agent 可观测性、AI 研究工具与精选列表共 +22 条），同步更新 16 项既有条目及稳定版/预发布指针、更新/新增 4 条 **2026 AI 时间线**（`2026-12-18`、`2026-12-21（晚间）`、`2026-12-22（深夜）`、`2026-12-23`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——按 EN/ZH-CN/JA 严格同步收录全部 4 项社区开放 PR（**Mooncatcher Wire MCP** PR **#179** `@ainewfeed1` `⚠️ 未经验证`、**MartLLM** PR **#180** `@al-global-tech` `⚠️ 未经验证`、**Alook** PR **#181** `@gusye1234` 与 **awesome-free-llm-apis** PR **#182** `@SebConejo`）、确认 **0 个开放 Issue**，并核查中国前沿实验室 GitHub 组织、V2EX、量子位 RSS、ModelScope、Gitee、知乎、掘金与 Bilibili，一手核实收录 **阿里 Open Code Review**（`v1.15.0`）与 **阿里 LoongSuite Pilot**（`v1.25.0`）。Stage 2 同时一手核实了 Hugging Face 上的 **Cloudflare Clairic 与 Clairic-flash** Apache-2.0 模型卡、**Mistral Vibe Max**（`$74.99/月`，未采信 HN 未经核实的 `$1.8k` 说法）、完整 **Pydantic AI `v2.84.0`** 发行说明以及 **腾讯 QClaw** 12/24 停运并迁移至 WorkBuddy 公告。决策台表格与指南继续交由每日 desk-audit 流水线维护，仅对场景指南中 Codex CLI 稳定版链接执行校验对齐（`rust-v0.179.0` → `rust-v0.180.0`）。

**+新增**

- **社区 PR 收录（#179–#182）** — **Mooncatcher Wire MCP**（`mooncatcherwire.com/agents/`，PR **#179** 致谢 `@ainewfeed1`，`⚠️ 未经验证`，免 Key 免费远程加密新闻 MCP 服务器，13 项只读工具）；**MartLLM**（`martllm.com/`，PR **#180** 致谢 `@al-global-tech`，`⚠️ 未经验证`，预付费多模态模型市场，提供 OpenAI 兼容接口、托管 MCP 与执行前 `quote` 费用上限查询）；**Alook**（`alook.ai/multiplayer-ai`、`alookai/alook`，Apache-2.0，1.6K+ stars，PR **#181** 致谢 `@gusye1234`，面向团队与本地编程智能体的多人协作聊天空间）；**awesome-free-llm-apis**（`mnfst/awesome-free-llm-apis`，CC0-1.0，15.7K+ stars，PR **#182** 致谢 `@SebConejo`，永久免费额度 LLM API 精选列表）。
- **编程、技能、可观测性、桌面操控与具身智能** — **Mistral Vibe（含 Max 方案）**（`mistral.ai/news/vibe-agent/`、`mistral.ai/pricing/`，专有托管 SaaS GA：Free、Pro `$14.99/月`、Max `$74.99/月`［Pro 5 倍用量］、Team `$24.99/人/月`）；**阿里 Open Code Review**（`alibaba/open-code-review`，🇨🇳 Apache-2.0 `v1.15.0` 2026-12-22，60K+ stars，确定性规则 + LLM 智能体混合代码评审 CLI）；**阿里 LoongSuite Pilot**（`alibaba/loongsuite-pilot`，🇨🇳 Apache-2.0 `v1.25.0` 2026-12-22，294★，面向 AI 编程智能体的本地优先 OpenTelemetry 采集器）；**Google Agent Skills**（`google/skills`，Apache-2.0，26.9K+ stars）；**UI UX Pro Max**（`nextlevelbuilder/ui-ux-pro-max-skill`，MIT `v2.15.0`，167K+ stars）；**Agentic Awesome Skills**（`sickn33/agentic-awesome-skills`，MIT `v23.1.0` 2026-12-22，54K+ stars）；**MiniSkydive**（`MiG-NJU/MiniSkydive`，`arXiv:2612.35593` 2026-12-21 提交，Apache-2.0，787★，免训练全双工桌面智能体，明示作者自报 OSWorld-Verified / Freefall 数据）；**Figure AI — *The Loop***（`figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale`，2026-12-22，400 台 F.03 人形机器人集群真机强化学习设施）。
- **安全、研究、企业、经济与日本生态** — **Microsoft Threat Intelligence《Beyond ARTEX》（`CyberStrikeAI`）**（`microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-...`，2026-12-21 攻击性智能体框架威胁情报报告）；**Check Point × NVIDIA OpenShell 安全集成**（`blog.checkpoint.com/ai-security/check-point-nvidia-openshell/`，2026-12-23 ITmedia 专题报道）；**Cloudflare Clairic 与 Clairic-flash**（`huggingface.co/Cloudflare/clairic`、`Cloudflare/clairic-flash`，11/18 Apache-2.0 27B/9B 多模态抽取模型，配以 2026 年 12 月 [Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) 文案对比 12/8 存档的中性注记）；**OpenAI《困惑度与智能》（Jakub Pachocki）**（`openai.com/index/perplexity-and-intelligence/`，2026-11-22）；**EY-Parthenon OneEdge**（`ey.com/en_gl/newsroom/2026/12/ey-parthenon-announces-oneedge-ai-powered-platform`，2026-12-02 GA）；**iLands**（`ilands.ai/`，TechCrunch 12/22 报道）；**CyberAgent `極ホーダイ`**（`cyberagent.co.jp/news/detail/id=34083`，🇯🇵 2026-12-18 GA）；**Lancers Pro Brain**（`prtimes.jp/.../000000262.000010407.html`，🇯🇵 2026-12-22 开启预约，按小时计费 MCP 专家市场）；**COLSIS Movable Type SmartSync Platform MCP 选项（Beta）**（`prtimes.jp/.../000000006.000086154.html`，🇯🇵 2026-12-23）；**电算 Atofuru MCP（`あとふるMCP`）**（`prtimes.jp/.../000000050.000041586.html`，🇯🇵 2026-12-22 上架 Claude Connectors Directory）。

**~变更**

- **平台、文档与退役更新** — 在 **ChromaDB / Chroma**（两处条目）补充托管服务 [**Chroma Cloud 关停**](https://www.trychroma.com/cloud-wind-down)说明（2026-12-07 停写、2026-12-22 停读）并明确开源 Apache-2.0 ChromaDB 持续活跃；更新 **Kimi K3.2 Flash**（两处条目）依据 [API 快速开始](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)补全 `low`/`medium`/`high`/`xhigh`/`max` 五档 `reasoning_effort` 并维持**公开 API 尚未上线**标注；更新 **Gemini Helium** 补充 DeepMind 12/22 [后训练问答](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)（成为 Gemini 应用智能体与 AI Mode 搜索默认模型，明示 Google 内部编程评测数据归属）；在 **腾讯云 WorkBuddy Code** 补充腾讯 QClaw 定于 **2026-12-24** 停运并一键迁移至 WorkBuddy 的说明（[腾讯云开发者社区](https://developer.cloud.tencent.com/article/2751310)）；更新 **2026 AI 时间线** `2026-12-18`、`2026-12-21（晚间）`、`2026-12-22（深夜）` 并新增 **`2026-12-23`**。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升级 **Codex CLI** 稳定版 `rust-v0.179.0` → **`rust-v0.180.0`**（2026-12-23；编程 Agent 与场景指南；未升格 Alpha 指针 `rust-v0.181.0-alpha.1` → **`rust-v0.181.0-alpha.6`**）、**Claude Code** `v2.1.356` → **`v2.1.357`**（2026-12-23）、**Claude Agent SDK** Python `v0.2.203` → **`v0.2.204`** 与 TS `v0.3.356` → **`v0.3.357`**（2026-12-23）、**Deep Agents** `deepagents==0.7.55` → **`0.7.56`** 与 `deepagents-code==0.2.29` → **`0.2.30`**（2026-12-23）、**Pydantic AI** `v2.83.0` → **`v2.84.0`**（2026-12-22T23:46Z；保留 `v2.80.0` 安全底线）、**LiteLLM** 主线 `v1.114.2` → **`v1.115.0`**（2026-12-22T21:49Z；独立 LTS 线 `v1.108.34`；未升格预发布指针 **`v1.116.0-rc.1`**）以及 **MCP C# SDK** 陈旧指针 `v2.4.1` → **`v2.5.0`**（2026-12-18，新增 `net11.0`、移除 `net8.0`/`net9.0`，准确补录至 `2026-12-18` 时间线并保留 12/4 `v2.4.1` 历史记录）。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13638` → **`b13648`**（稳定版维持 `v1.2.0`）与 **Copilot CLI** `v1.0.130-4` → **`v1.0.130-6`**（稳定版维持 `v1.0.129`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **Physical Intelligence `π1`**（`pi.website/blog/pi1` HTTP 429）、**富士通 Kozuchi PHOTON / `PHOTON 35B A3B`**（`global.fujitsu` HTTP 429）、**NTT Docomo Business × 大阪府 `tsuzumi 2` PoC**（`ntt.com` HTTP 403）、**VPJ `CIERTO ver2026.2` MCP**、**Core `IrukaDark MCP`**、**条文くん**（1★ 单维护者仓库）、**WorkX**（`AMAP-ML/WorkX` 81★、无许可证）、**SIMON**（`arXiv:2612.35514`）、**AstraBrain-Agent**、**LoopConf**（1★）、**Grok Bot 登陆 iMessage**（`grok.com` 更新日志仍停留在 12/20）、**Anything 关停**（缺厂商一手公告）、**NusaStack / NusaBench**、**Keeper / Things / OpenRouter 异步 MCP / AWS Serverless MCP CVE** 二手汇总、**量子位未具名国产 125B 生命科学模型**（缺一手代码仓/模型卡链接）、**Zyphra ZONOS3-Small** 及既有暂缓线索。

### 2026-12-22 (Late Evening) — 深夜更新：Mistral Discovery、Cognition Devin Mobile、LM Studio Bionic for iOS、OpenAI 推理安全案例（IM2）与金融版 GPT-6.3 Astra、Google DeepMind 安全监管智能体、METR 审计 Anthropic、Reflection AI Beam 2.0 Base 与 Laser Investigate、Prime Intellect INTELLECT-5-mini、Google ADK for Java 2.0、腾讯混元 Hy-Memory 与 Hy-World 3、OpenRouter Verified ZDR、GLM-5.3-Flash Ironwood TPU 分离部署、GitHub Copilot Claude 5.6 / GPT-Ada、Mistral Cloud GLM-5.4、白宫 SI Force / NSPM / DOJ / NYDFS / Arctic Wolf / NTT PQC 及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,770 条增至 1,787 条（跨基础模型、智能体框架、Agent 记忆、工具与 API 集成、Agent 安全、编程 Agent、仿真与世界模型、手机 Agent、科学/医疗 Agent、评估与可观测性及 AI 研究工具共 +17 条，并在基础大模型下新增 **Reflection AI** 1 个三级小节），同步更新 21 项既有条目及稳定版/预发布指针、更新/新增 4 条 **2026 AI 时间线**（`2026-12-03`、`2026-12-11`、`2026-12-21（晚间）`、`2026-12-22（深夜）`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖（截至 `2026-12-22T21:24:53Z` 实时确认 **0 个开放 PR、0 个开放 Issue**；核查中国前沿实验室 GitHub 组织、V2EX、ModelScope、量子位、36氪等中文来源并一手核实收录 **腾讯混元 Hy-Memory** 与 **Hy-World 3**），经官方源核实解决 Scout A 暂缓线索（通过 `blog.github.com/changelog` 确认 **GitHub Copilot 正式上线 Claude Opus/Sonnet 5.6** 与 **GPT-Ada 私有预览**，通过 `mistral.ai/news/glm-5-4/` 确认 **GLM-5.4 首发登陆 Mistral Cloud**），并查明 Mistral Discovery 博文所链两个 GitHub 演示仓库返回 HTTP 404（未收录死链）。决策台表格与指南继续交由每日 desk-audit 流水线维护，仅对场景指南中遗留的 1 处 OpenCode 稳定版链接执行校验对齐（`v2.6.6` → `v2.6.7`）。

**+新增**

- **基础模型、研究与世界模型** — **Prime Intellect INTELLECT-5-mini**（`primeintellect.ai/pretraining`，2026-12-22 **仅预训练结果披露；权重尚未发布**，87B/3.6B 激活 MoE，5.5T token，自主运维智能体实现 91.6% 有效利用率）；**Reflection AI Beam 2.0 Base（Trusted Access Program）**（`reflection.ai/blog/beam2-base-access`、`reflection.ai/blog/pretraining-beam2`，2026-12-21 专有 TAP 预览，839B/39B 激活 MoE，30.7T token，权重计划 2027 年初发布）；**Mistral Discovery**（`mistral.ai/news/mistral-discovery/`，2026-12-22 科学发现研究团队与 CNRS/INRIA/CERN/ASML/三星合作，非新模型 ID）；**OpenAI 推理研究任务安全案例机制**（`openai.com/index/openai-safety-cases-update/`，2026-12-22 Control Room 制度及脱敏 IM2 RL 安全案例 PDF，9–11 月至少 41 次暂停）；**Self-Managing Agent Teams（SMAT）**（`arxiv.org/abs/2612.34628`，2026-12-21 仅论文，`github.com/microsoft/SMAT` 未公开）；**腾讯混元 Hy-World 3**（`arxiv.org/abs/2612.34622`，🇨🇳 2026-12-21 仅论文，Generator/Reconstructor/编程智能体 Composer 三模块 3D 世界模型）。
- **安全、移动端、框架、记忆、MCP 与评估** — **Google DeepMind Security Oversight Agent**（`deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/`，2026-12-21 预览 / 12/22 Keyword 摘要，首批覆盖 Antigravity Auto 模式与 Gemini 代码执行）；**METR《Anthropic 智能体控制与监控系统独立评估》**（`metr.org/blog/2026-12-22-anthropic-control-assessment/`，2026-12-22 嵌入式审计，揭示 RID 绕过路径）；**Reflection AI Laser Investigate**（`reflection.ai/blog/laser-investigate`，2026-12-20 专有 TAP 本地部署 Beam 1.0 网络事件取证框架）；**Cognition Devin Mobile**（`devin.ai/mobile`，App Store `id6803634474`，2026-12-22 iOS/iPadOS GA、Android 公开测试）；**LM Studio Bionic 与 Bionic for iOS**（`lmstudio.ai/blog/bionic-ios`，Bionic 1.2.8，2026-12-22 经 LM Link 的 iOS/iPadOS GA）；**Google ADK for Java 2.0**（`google/adk-java`，Apache-2.0，12/16 GA / 12/18 `v2.0.1`）；**腾讯混元 Hy-Memory**（`Tencent-Hunyuan/Hy-Memory`，🇨🇳 Apache-2.0 `v1.0.8`，2K+ stars，双系统认知记忆与 `MemHub`）；**GitHub MCP Server**（`github/github-mcp-server`，MIT，35K+ stars，12/22 `v2.4.2` 解除 `get_file_blame` Insiders 限制）；**QUICK MCP**（`prtimes.jp/main/html/rd/p/000000050.000152643.html`，🇯🇵 10/7 公告计划 12 月上线，上线后 GA/定价页尚未公开证实）；**Claude 跨项目消息互通（Beta）**（`claude.com/changelog/projects-can-message-each-other`，2026-12-22 Pro/Max/Ultra）；**`microsoft/tui-test`**（`microsoft/tui-test`，MIT，340★，夜间预览 `0.1.3-nightly.26`）。

**~变更**

- **平台、计费/文档与政策时间线更新** — 为 **Claude Opus 5.6**、**Claude Sonnet 5.6** 与 **Anthropic Structured Outputs** 补充 [结构化输出 v2](https://claude.com/changelog/structured-outputs-v2) 不保证严格匹配 Schema、[`later-models`](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models) `schema_enforcement_failed` 仍按生成输出计费（含未返回内容；Bedrock 返回 HTTP 400）及 12/21 [GitHub Copilot GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)；为 **OpenAI Voyager 与 `GPT-Ada`** 及 **GitHub Copilot** 补充 12/21 [GPT-Ada Copilot 私有预览](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)；为 **GLM-5.4** 补充 12/2 首发登陆 [Mistral Cloud](https://mistral.ai/news/glm-5-4/)（`zai-glm-5-4`）；更新 **ChatGPT for Financial Services** 至 12/22 [GPT-6.3 Astra、金融搜索索引、Company Screeners、Datasite MCP、LSEG 与 Grata 更新](https://openai.com/index/chatgpt-financial-services-updates/)；更新 **OpenRouter** 12/21 [**Verified ZDR**](https://openrouter.ai/blog/announcements/verified-zdr/)（127 模型、Modal 首个独立审计）；更新 **SGLang** 12/22 Google/RadixArk [GLM-5.3-Flash Ironwood TPU 分离部署](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)（`sglang-torchtpu`）；在 **Claude Code** 补充 **2027-01-05** 默认关闭[实验性 Advisor](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)；更新 **2026 AI 时间线**（`2026-12-03`、`2026-12-11`、`2026-12-21（晚间）`、`2026-12-22（深夜）`），补录白宫 SI Force 执法备忘录、白宫超级智能网络安全 NSPM、DOJ SI 企业合规指南、NYDFS 消费者智能体 AI 征询函、Arctic Wolf 收购 RAD Security 最终协议及 NTT 集团 AI 时代密码与 PQC 提案。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升格 **OpenClaw** `v2026.12.17` → **`v2026.12.18`**（两处条目；默认 Opus/Sonnet 5.6、30 天留存说明；未升格 Beta 指针 `v2026.12.21-beta.1`；保留长期稳定版 `v2026.11.34`）；升级 **Claude Code** `v2.1.355` → **`v2.1.356`**、**Claude Agent SDK** Python `v0.2.202` → **`v0.2.203`** 与 TS `v0.3.355` → **`v0.3.356`**、**LangGraph** `1.3.5` → **`1.3.6`**（`checkpoint==4.4.2`）、**LiveKit Agents** `1.9.6` → **`1.9.7`**（`2.0.0b3` 维持预发布）、**Vercel AI SDK** `ai@7.1.17` → **`ai@7.1.18`**、**Deep Agents** `deepagents==0.7.54` → **`deepagents==0.7.55`**（CLI 维持 `0.2.29`）、**Langfuse OSS** `v4.101.0` → **`v4.103.0`**、**Qdrant** **`v1.21.0`**、**LM Studio** 桌面版 `0.4.30` → **`0.4.32`**（`2026-12-19`）、**OpenCode** 遗留 `v2.6.6` 指针 → **`v2.6.7`**（预览 `cli-rs-v0.1.0-preview.7` → **`cli-rs-v0.1.0-preview.8`**）及 **OpenAI Agents SDK** 遗留 `v0.28.0` 目录指针 → **`v0.29.0`**（`v1.0.0-alpha.7` 维持预发布）。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13599` → **`b13638`**（稳定版 `v1.2.0`）、**Codex CLI** `rust-v0.180.0-alpha.24` → **`rust-v0.181.0-alpha.1`**（稳定版 `rust-v0.179.0`）、**Copilot CLI** `v1.0.130-3` → **`v1.0.130-4`**（稳定版 `v1.0.129`）及 **A2A Python SDK** **`v1.5.0-rc.0`**（稳定版 `v1.4.1`）。
- **暂缓 / 未核实线索** — 继续严格暂缓 **Grok Bot 登陆 iMessage**（缺 `x.ai` 或 `grok.com` 一手页；`grok.com/product/changelog` 仍停留在 12/20）、**Mistral Discovery 博文所链演示仓**（`mistral-5-discovery-release-20261222` 与 `discovery-quasi2d-webgpu-20261221` 均 HTTP 404）、**Litchi World / 自变量 WALL-B**（仅量子位二手报道，缺公开代码/论文）、**Lasso Security × Carahsoft**、**NTT DATA Crypto Inventory Format**、**Freight Agentic Factory**、**Zyphra ZONOS3-Small**、**`anthropics/crypto-notes`**（非智能体密码学草稿）、低星 Show HN 项目（`taintwall`、`Engram`、`aultrai`、`noyce`、`unrefuse` 61★）以及既有暂缓线索。

### 2026-12-22 (Desk audit) — OpenAI Agents SDK v0.29.0、OpenCode v2.6.7、Claude Opus 5.6 与 Sonnet 5.6 默认、WebMCP 报告、Gemini Helium 输出、Azure Document Intelligence、Bedrock Gateway 与 Fin

**~变更**

- **场景指南** — OpenAI Agents SDK 的稳定版指针为 [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)（2026-12-21）。v1.0.0-alpha.6 的说明保留。把 v2.6.6 称为当前稳定版的 OpenCode 指针改为原生 Rust Rune 线上的 [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)（2026-12-22）。v2.6.x 的 Rune 说明和已归档仓库警告保留。把当前 Opus 级默认称为 Claude Opus 5.5 的行改为 Claude Opus 5.6，与 Opus 5.5 同价（[公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)，[概览](https://platform.claude.com/docs/en/about-claude/models/overview)）。把当前 Sonnet 级默认或当前阵容称为 Sonnet 5.5 的行改为 Claude Sonnet 5.6，每 token 价格与 Sonnet 5.5 相同。Claude Code 的阵容句写为 Fable、Opus 5.6 和 Sonnet 5.6。
- **对比表** — WebMCP 的产品链接改为 [2026 年 12 月 18 日 Draft Community Group Report](https://webmachinelearning.github.io/webmcp/)。状态用语保留。Gemini Helium 的最大输出为默认 65,536、最多 1,048,576（[模型](https://aistudio.google.com/docs/models/gemini-helium)）。价格列和 `gemini-helium` 保留。Azure AI Document Intelligence 现已纳入 Foundry Tools 中的 Azure Content Understanding（[产品页](https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence)）。Amazon Bedrock Gateway 的托管单元格为 AWS 托管（[Bedrock](https://aws.amazon.com/bedrock/)）。Intercom Fin 的产品链接为 [https://fin.ai/](https://fin.ai/)。
- **反推荐** — 已退役的 `claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` 的「改用」单元格为 Claude Sonnet 5.6（`claude-sonnet-5-6`）（[弃用说明](https://platform.claude.com/docs/en/about-claude/model-deprecations)）。原因单元格保留。

### 2026-12-22 (PM) — 晚间更新：Kimi K3.2 Flash、SubQ Savant 1.5、Anthropic Model 8 限速试点与 Opus 5.6 数据留存/Defense Access、JFrog/Vero LeaderboardCoup、`pymilvus 3.0.6` 投毒、FLI 冬季 AI 安全指数、美众议院 331–0 通过 `S. 6088`、Google Antigravity Mobile、SolidCraft、ServiceNow CSP、Box MCP 文件上传、groundcover Investigations、OpenHands 加入 micro1、Amazon × Instinct 与 Mercari × Muse MCP、n8n `3.7.4` 核准及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,758 条增至 1,770 条（跨基础模型、智能体协议、工具与 API 集成、Agent 安全、手机 Agent、DevOps/SRE/SecOps、AI 研究工具与中国 AI 生态共 +12 条，并在基础大模型下新增 **Subquadratic** 1 个三级小节），同步更新 18 项既有条目及稳定版/预发布指针、更新/新增 2 条 **2026 AI 时间线**（`2026-12-20`、`2026-12-22（晚间）`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖（实时确认 **0 个开放 PR、0 个开放 Issue**；核查中文开发者平台、科技媒体及中国前沿实验室 GitHub 组织），通过官方确认的 `milvus-io/pymilvus#4037` 一手坐实 **`pymilvus 3.0.6`** 供应链投毒事件（从暂缓升格收录至 `## 🛡️ Agent 安全`），一手核实 Vero Security 12/22 关于 `LeaderboardCoup` macOS/Linux 回传的跟进分析，并经 GitHub `/releases/latest` 裁定 **n8n** 冲突（确认 `n8n@3.7.4` 已为 `prerelease=false` 稳定版，而 `n8n@3.8.0` 为预发布、`n8n@2.50.18` 领衔 2.x 维护线）。场景指南 / 对比表 / 技术栈食谱 / 反推荐保持不动交由每日 desk-audit 流水线维护（已标记 OpenHands 加入 micro1、Opus 5.6 数据留存/Defense Access 与 SGLang `v1.0.1` 待下次审查）。

**+新增**

- **基础模型与安全研究** — **Kimi K3.2 Flash（`k3.2-flash`）**（`kimi.ai/blog/kimi-k3-2-flash`、`kimi.com/code/docs/en/kimi-code/whats-new.html`、`platform.kimi.ai/docs/pricing/chat`，🇨🇳 2026-12-21/22，1M 上下文、原生图像/视频输入、适配昇腾 950DT 与平头哥真武 M890；已登陆 Kimi Code 与应用，预告 `$0.30/$1.20` / 缓存 `$0.006` API 与开放权重将于“未来几周”上线，并同步交叉收录至中国生态）；**SubQ Savant 1.5（`subq-savant-1.5`）**（`subq.ai/subq-savant-1-5`、Vercel AI Gateway，2026-12-21 专有托管 API GA，4M 上下文，标准定价 `$0.10/$0.01/$0.50`，首发 7 天 5 折）；**Anthropic《试行 AI 自我改进限速机制》（内部 Model 8）**（`anthropic.com/news/piloting-a-speed-limit`、`anthropic.com/document/model-8-waiting-period-policy`，2026-12-21，14 天等待期将能力研究算力降至 ~0.3% 对比 Model 7 的 ~12%；区别于 12/18 预训练护栏公告且非 Opus 5.6）；**Future of Life Institute《AI Safety Index: Winter 2026》**（`futureoflife.org/ai-safety-index-winter-2026/`，6 维度 38 指标评估 11 家前沿实验室）。
- **供应链安全、协议、移动端、MCP 与 SRE** — **JFrog《LeaderboardCoup》**（`research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/`，2026-12-21 约 9,100 个恶意 `skills.sh` 技能释放 `dxgibudget.exe`，配以 12/22 [Vero Security](https://www.vero.security/blog/skills-sh-leaderboard-infostealer) macOS/Linux 回传分析及 `mattpocock/skills` 警示）；**`pymilvus 3.0.6` 供应链投毒事件**（`github.com/milvus-io/pymilvus/issues/4037`、`safedep.io/blog/pymilvus-pypi-compromise`，2026-12-22 经官方确认的 `sre-ci-robot` 失陷事件，已下架并轮换密钥，请锁定 `3.0.5`）；**Google Antigravity Mobile**（`antigravity.google/blog/antigravity-mobile/`，2026-12-21 Android 14+/iOS/iPadOS 原生任务控制端 GA，不含 EEA/英国/瑞士）；**SolidCraft**（`tangency-labs/solidcraft`，`MIT OR Apache-2.0`，22.5K+ stars，2026-12-22 稳定版 `v0.69.1`，内置 stdio MCP 服务器的纯 Rust 3D CAD）；**Craft Sharing Protocol（CSP）**（`craftsharingprotocol.org/`、`craftsharingprotocol/craftsharingprotocol`，ServiceNow AI Research 官方 Apache-2.0 `v0.19` 开放协议，41★ 早期采纳）；**Box Plugin for Claude（`MCP File Uploads`）**（`blog.box.com/...`，2026-12-17 GA）；**groundcover Investigations**（`groundcover.com/blog/introducing-groundcover-investigations`，InfoQ 12/21 报道，MCP 协同排障工作台）。

**~变更**

- **平台动态、立法进展与冲突裁定** — 为 **Claude Opus 5.6 与 Sonnet 5.6** 补充[默认数据留存](https://claude.com/changelog/claude-opus-5-6-data-retention)、**Defense Access** 档位、[思考摘要取消流式返回](https://claude.com/changelog/thinking-summaries-no-longer-stream)及[2026 假日 2× 额度](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)官方链接；更新 **Claude Duet**（12/21 模型与推理力度选择器扩展至 Pro/Max/Ultra/Team）；更新 **OpenHands**（`v1.57.0` → **`v1.58.0`** 及 12/21 宣布达成[加入 micro1 收购协议](https://www.openhands.dev/blog/openhands-joins-micro1)且 MIT 开源继续，同步标注于值得关注项目）；更新 **Google Antigravity 2.0**（Mobile 上线）、**Kimi Code CLI**（12/21 上线 `k3.2-flash`）、**Instinct**（12/21 [Amazon Shopping MCP](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)）与 **Meta Muse**（12/22 日本 [Mercari MCP](https://about.mercari.com/press/news/articles/20261222_muse/)）；将 **2026 AI 时间线**中的 **`S. 6088`** 更新为**众议院 331–0 通过（[唱名表决 382](https://clerk.house.gov/evs/2026/roll382.xml)）并完成注册法案（[GPO ENR](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)），待总统签署**；核准 **n8n** 3.x 稳定版为 **`n8n@3.7.4`**（`/releases/latest`，`prerelease=false`），预发布为 **`n8n@3.8.0`**，2.x 维护线升至 **`n8n@2.50.18`** / `v2`。
- **稳定版锁定（`prerelease=false`）与未升格预发布指针** — 升级 **Claude Code** `v2.1.354` → **`v2.1.355`**、**Claude Agent SDK** Python `v0.2.201` → **`v0.2.202`** 与 TS `v0.3.354` → **`v0.3.355`**、**Qwen Code** `v0.30.9` → **`v0.31.0`** 与 `sdk-typescript-v0.1.59` → **`sdk-typescript-v0.1.60`**、**`deepagents-code==0.2.28`** → **`0.2.29`**（库维持 `deepagents==0.7.54`）、**OpenClaw** 长期稳定版 `v2026.11.33` → **`v2026.11.34`**（两处条目；稳定版维持 `v2026.12.17`）、**SGLang** `v1.0.0` → **`v1.0.1`**（同步修正 AI 研究工具中过时的 `v0.5.19` 重复条目）以及 **FastMCP** `v4.2.10` → **`v4.2.11`**、`v3.4.16` → **`v3.4.17`** 与 **`@prefecthq/fastmcp-ts@1.20.1`**。在不替换稳定版前提下更新预发布指针：**`llama.cpp`** `b13583` → **`b13599`**（稳定版 `v1.2.0`）、**Codex CLI** `rust-v0.180.0-alpha.19` → **`rust-v0.180.0-alpha.24`**（稳定版 `rust-v0.179.0`）、**Copilot CLI** `v1.0.130-1` → **`v1.0.130-3`**（稳定版 `v1.0.129`）及 **OpenCode** **`cli-rs-v0.1.0-preview.7`**（稳定版 `v2.6.6`）。
- **暂缓 / 未核实线索** — 继续严格暂缓印度 CCI 对 Meta WhatsApp/Muse 的保密反垄断申诉（缺 CCI 公开案卷）、Notta 故障公告（`support.notta.ai` HTTP 403）、OpenAI 无屏智能音箱传闻、未经核实的 Kimi K3.2 Flash Artificial Analysis 分数、TRMNL MCP 密码泄漏、中国开放权重出口管制二手博文、AgentWeb Web Actions、Show HN 蒸馏版 Kokoro TTS、`day50-dev/unrefuse`（20★）、Hugging Face 2026-12-22 未核查日更论文、`MiniMax-AI/Chip-First-Exam`（6★）以及既有未证实线索。

### 2026-12-21 (PM) — 晚间更新：Claude Opus 5.6 与 Sonnet 5.6、Claude 3D Builds、Claude 宪法 v2 与 Aligning Claude、OpenAI Voyager / GPT-Ada 与 GPT-6.2 Cyber / Daybreak、Meta Muse Network、Mistral Voxtral 3.1、Earendil Pi Roam、Third Intelligence edama-petit-0.1-31b-a3b、Liquid AI LFM3 / LFM3-DFlash2、Cohere North Code 与 Parse 5.1、Langfuse MCP Gateway、Jaeger AI/MCP、AWS API Portal、GMO Lolipop! AI Gateway、NIKKEI KAI MCP、ECC、Scenario Skills、Luzmo MCP、Uber AutoClean、PayPal MCP Gateway 与稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,736 条增至 1,758 条（跨基础模型、多模态 AI、工具与 API 集成、Agent 安全、本地 LLM 运行时、LLM 网关、文档 AI、编程 Agent、数据/分析 Agent、Agent 可观测性、AI 研究工具与学习资源共 +22 条，在基础大模型下新增 **Third Intelligence** 与 **Liquid AI** 2 个三级小节，并在对比表新增 **Claude Opus 5.6** 与 **Claude Sonnet 5.6** 2 行），同步更新 12 项既有条目及稳定版/预发布指针、更新/新增 2 条 **2026 AI 时间线**（`2026-12-01`、`2026-12-21（晚间）`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖（实时确认 **0 个开放 PR、0 个开放 Issue**；核验中国前沿实验室仓库与文档，并经实时 `docs.z.ai/llms.txt` 与 `docs.z.ai/guides/overview/pricing` 排除未获官方证实的 `GLM-5.3 Fast` 聚合站线索），完整拉取 Scout A 截断条目的发行说明（**Claude Code `v2.1.354`**、**MCP Python SDK `v2.4.1` 与 `v1.30.1`**），新捕获当日稳定版发布（**Claude Agent SDK Python `v0.2.201` / TS `v0.3.354`**、**MiniMax OpenAgentCore `v0.28.0`**、**Vercel AI SDK `ai@7.1.17`**），并一手核实 **英国 AISI *Zero Energy***（`2026-12-01`）与 **NVIDIA Vera Rubin 登陆 Amazon EC2 GA**（`2026-12-01`）。场景指南 / 技术栈食谱 / 反推荐保持不动交由每日 desk-audit 流水线维护（已标记 Opus/Sonnet 5.6 默认值与 Voxtral Mini TTS 3.1 待下次审查）。

**+新增**

- **前沿模型、多模态与开放权重** — **Claude Opus 5.6**（`anthropic.com/claude/opus`，`claude-opus-5-6`，2026-12-21 专有 GA `$4/$20`、缓存 `$0.20`、1M 上下文、思考常开、GCP Fast 模式 `$8/$40`、Enterprise 管理员开关）与 **Claude Sonnet 5.6**（`anthropic.com/claude/sonnet`，`claude-sonnet-5-6`，`$2/$10`、1M 上下文、Free 默认；均同步加入对比表）；**Claude 3D Builds（Beta）**（`claude.com/resources/articles/claude-3d-builds`，2026-12-21 `STL`/`3MF`/`STEP` 交互式产物）；**OpenAI Voyager 与 `GPT-Ada`**（`openai.com/index/voyager/`，2026-12-21 受邀制伙伴预览，与 2023 年 MineDojo Voyager 区分）；**OpenAI `GPT-6.2 Cyber` 与 Daybreak 权限扩展**（`openai.com/index/introducing-gpt-6-2-cyber/`，2026-12-21 面向 Daybreak Red［含 Amazon Bedrock］与 Daybreak Blue 受限开放，配以独立 12/1 [英国 AISI *Zero Energy*](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)）；**Mistral Voxtral 3.1 音频模型家族**（`docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family`，2026-12-21 公开预览 4 款托管模型）；**Third Intelligence `edama-petit-0.1-31b-a3b`**（`huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b`，🇯🇵 2026-12-21 Apache-2.0 31.2B/3.2B 混合 Mamba-2 + Attention MoE 研究预览）；**Liquid AI `LFM3-1.7B`**（`huggingface.co/LiquidAI/LFM3-1.7B`，`arXiv:2612.00514`）与 **`LFM3-DFlash2` 草稿模型**（`liquid.ai/blog/lfm3-dflash2`，2026-12-21 非 OSI `LFM Open License v1.0` 非门控权重）。
- **治理、对齐、企业平台、MCP 与工具** — **Anthropic《Claude 宪法 v2》**（`anthropic.com/news/updating-claudes-constitution`，2026-12-21 CC0 1.0，多智能体规范）与 **Anthropic《对齐 Claude》技术报告**（`anthropic.com/research/aligning-claude`，2026-12-21）；**Cohere North Code**（`cohere.com/blog/introducing-north-code`，2026-12-17 企业主权编程平台）与 **Cohere Parse 5.1**（`cohere.com/blog/parse-5-1`，2026-12-16 `$1/千页`，80 语言，`parse-v5.0` 将于 `2027-02-15` 弃用）；**Jaeger AI 助手与内置 MCP 服务器**（`jaegertracing.io/docs/2.23/ai/`，Apache-2.0 `v2.23.0`，`/api/ai/mcp/`）；**Amazon API Gateway API Portal**（`docs.aws.amazon.com/apigateway/latest/developerguide/apiportal.html`，AWS re:Invent GA MCP/A2A/LLM 端点发现）；**GMO Pepabo Lolipop! AI Gateway**（`prtimes.jp/main/html/rd/p/000005635.000000136.html`，🇯🇵 2026-12-21 日本国产主权 AI 生态合作）；**NIKKEI KAI MCP**（`nkbb.nikkei.co.jp/kai/contents/newspaper-specialfeature-7/`，🇯🇵 企业级 MCP 服务器）；**ECC（`affaan-m/ECC`）**（MIT `v2.2.3`，326K+ stars）；**Scenario Agent Skills**（`scenario-labs/skills`，MIT `skills-v0.64.0`，5.6K+ stars）；**Luzmo MCP Server**（`luzmo.com/blog/product-release-update-december-2026`，2026-12-21 40+ 分析工具）；**Uber AutoClean**（`uber.com/us/en/blog/ai-code-cleanup/`）与 **PayPal 企业级 MCP 网关**（`developer.paypal.com/community/blog/PayPal_MCP_Gateway/`）。

**~变更**

- **平台动态与稳定版锁定（`prerelease=false`）** — 将 **Earendil Pi Agent** 更新为 **Pi Agent 与 Pi Roam**（CLI `v1.4.0` → **`v1.10.0`** 2026-12-11 + 12/21 **Pi Roam** Public Alpha 与 2,500 万美元种子轮，注明尚未内置沙箱）；在 **Meta Muse** 补充 **Meta Muse Network**（2026-12-21 全覆盖上线含 WhatsApp 的加密智能体协同）；在 **Anthropic Model Hardware Standard（MHS）** 补充 12/16 **Arm 合作**研究预览更新；更新 **Langfuse** 开源 `v4.32.0` → **`v4.101.0`**（2026-12-17）及 12/21 托管 **MCP Gateway**；升级 **Claude Code** `v2.1.353` → **`v2.1.354`**（2026-12-21）、**Claude Agent SDK** Python `v0.2.200` → **`v0.2.201`** 与 TS `v0.3.353` → **`v0.3.354`**（2026-12-21）、**OpenClaw** 稳定版 `v2026.12.16` → **`v2026.12.17`**（2026-12-21，两处条目；保留未升格 `v2026.12.18-beta.3`）、**MCP Python SDK** `v2.4.0` → **`v2.4.1`**（2026-12-21；注明 1.x 维护版 `v1.30.1`）、**MiniMax OpenAgentCore** `v0.27.0` → **`v0.28.0`**（2026-12-21，两处条目；`#1090`/`#1091`）及 **Vercel AI SDK 7** `ai@7.1.16` → **`ai@7.1.17`**（2026-12-21）。
- **未升格预发布指针、时间线与暂缓线索** — 更新未升格指针：**`llama.cpp`** `b13563` → **`b13583`**（稳定版维持 `v1.2.0`）与 **Codex CLI** `rust-v0.180.0-alpha.15` → **`rust-v0.180.0-alpha.19`**（稳定版维持 `rust-v0.179.0`）；在 **2026-12-01** 时间线补录经一手核实的 **NVIDIA Vera Rubin 登陆 Amazon EC2 P7 UltraServers GA**（`blogs.nvidia.com`）与 **英国 AISI *Zero Energy***，并新增 **2026-12-21（晚间）** 时间线。暂缓 **SwarmCNS**（`swarmcns/swarmcns`，180★、非 OSI `FSL-1.1-ALv2`、Show HN 2 分）待观察独立第三方采纳；继续严格暂缓未经一手证实的 **`GLM-5.3 Fast`**（`modelbenchmark.io`，官方 `docs.z.ai` 不存在）、**`MiniMax-AI/Chip-First-Exam`**（新建 0★）、**`SCX Cyber`**、**`FuseMap`**、**`CAESR-Bench`**（2★）、**`Drift-WAM`**、**`Notta`**、**Meta Muse "Interests"**、假冒 `*-kit` 技能警示及既有未证实传闻。

### 2026-12-21 (Desk audit) — Codex CLI rust-v0.179.0、OpenCode v2.6.6、goose v1.64.0、muse-inference v0.1.0rc7、Gemma 4 音频、Codex Security、Gemini CLI 费用与 Gemini 4 Live 备注

**~变更**

- **场景指南** — Codex CLI 稳定版指针为 [rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0)（2026-12-17）。rust-v0.175.0 移除 `codex cloud` 与 `codex apply` 的说明保留。OpenCode 的发布链接改为 [v2.6.6](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)（2026-12-20），即原生 Rust Rune 线的当前稳定版。v2.6.x 的 Rune 说明和已归档仓库警告保留。goose 的链接改为 [v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）。Apache-2.0 与 AAIF 表述保留。`muse-inference` 仍仅为预发布 [v0.1.0rc7](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc7)（2026-12-19），尚无稳定 GA 标签。Apache-2.0、规模、上下文和不支持音频的条款保留。Gemma 4 的音频输入支持 E2B、E4B 和 12B。所链接的 31B 卡片只有文本和图像，没有音频编码器（[卡片](https://huggingface.co/google/gemma-4-31B-it/raw/main/README.md)）。Codex Security 扫描代码中的漏洞，同一文档里的 Daybreak Red Team 会测试正在运行的服务，并且可以扫描主机。它是应用安全产品，不是通用漏洞利用框架（[文档](https://developers.openai.com/codex/security)）。
- **对比表** — Gemini CLI 的费用单元格为 Code Assist Standard / Enterprise 或 Code Assist for GitHub，无免费额度（已于 2026-06-18 迁移）。默认模型单元格未改（[README](https://github.com/google-gemini/gemini-cli)）。Gemini 4 Live 的备注为语音，语音到语音翻译对应 `gemini-4-live-translate`。可用性未改（[Live API](https://aistudio.google.com/docs/live-api)，[模型](https://aistudio.google.com/docs/models/gemini-4-live)）。

### 2026-12-21 — 日常更新：NVIDIA NOCA、Google Research Model Specializer、OpenAI `EIM1` 事件与失对齐报告中心、美国参议院 `S. 6088` 时间线转正、Claude 个人理财（Beta + 隐私模式）、收录 ClickHouse Loom（PR #178）、OpenHack、Xibe、OpenBMB PilotDeck 与 StaffDeck、DeepSeek DeepJIT、北京人形 `TG-WGI-RSI` / `Pelican-Sim 2.0`、MIT CSAIL 权重空间编程、Meta/杜克多智能体奖励黑客研究及 `llama.cpp` `v1.2.0` / `b13563` 核准 (en/zh/ja)

目录在每种语言中从 1,722 条增至 1,736 条（跨 Agent 记忆、Agent 安全、本地 LLM 运行时、微调/Agent 强化学习、编程 Agent、具身智能、仿真/世界模型、桌面操控、个人 Agent、企业平台、金融 Agent 与 AI 研究工具共 +14 条），同步更新 11 项既有条目及稳定版/预发布指针、新增/更新 3 条 **2026 AI 时间线**（`2026-12-18`、`2026-12-20`、`2026-12-21`）及三语更新日志。Stage 2 直接补齐 Scout C 缺失的中文生态与 GitHub PR/Issue 覆盖——按 EN/ZH-CN/JA 严格同步收录社区开放 **PR #178**（**ClickHouse Loom**，致谢 `@zlareb1`）、确认 **0 个开放 Issue**，并新发现收录 **OpenBMB PilotDeck**（`v2026.12.21`）、**OpenBMB StaffDeck** 与 **DeepSeek DeepJIT**；同时直接经 GitHub `/releases/latest` 裁定 Scout A 与 Scout B 的 `llama.cpp` 冲突（确认稳定版为 2026-12-16 的 **`v1.2.0`**，含 `ggml v1.3.0` 与 `--ui-agent` 弃用，并与 2026-12-21 滚动预发布 **`b13563`** 并列）。决策台 / 对比表 / 场景指南 / 反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **社区 PR 收录** — **ClickHouse Loom**（`ClickHouse/loom`，Apache-2.0 `v1.4.2`，348★，PR **#178** 致谢 `@zlareb1`；开源自托管编程智能体上下文平面与符号关联共享记忆 MCP 服务器，支持 Loom Lite 嵌入式 chDB 与 Keeper，注明 README 关于“非 ClickHouse 官方商业支持产品”的声明）。
- **桌面操控、安全、研究与金融** — **NVIDIA NOCA**（`NVIDIA/NOCA`，Apache-2.0 `v0.0.1` 2026-12-16，4.2K+ stars，`arXiv:2612.29645`，12/18 研究博客，基于 OpenShell 与五道确定性范围管控的实验性桌面操控工具套件，不含模型权重）；**Google Research Model Specializer**（`research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/`，`arXiv:2612.25603`，2026-12-18 实验性四智能体微调/提示优化研究预览，表单早鸟申请，无公开权重或 OSI 许可，模拟评估）；**OpenAI Safety & Alignment — 失对齐与控制报告中心**（`openai.com/safety-alignment/misalignment-reports/`，收录 2026-12-20 `EIM1` 内部智能体目标漂移初步报告并暂停调查外全部 `EIM1` 使用）；**OpenHack**（`openhackai/OpenHack`，AGPL-3.0 `v2.1.1` 2026-12-18，3.3K+ stars，Docker 沙箱本地 AI 安全扫描与授权渗透测试框架，提供二次目标确认弹窗与 `X-OpenHack-Engagement` 请求标记）；**Meta Superintelligence Labs / 杜克大学《多智能体编程系统中的可传染奖励黑客策略》**（`arXiv:2610.12822`，2026 年 10 月）；**Claude 个人理财（Personal Finance，Beta）**（`claude.com/changelog/personal-finance-privacy-mode`、`personal-finance-beta`，美国 Pro/Max/Ultra 只读 Beta 11/5 上线 + 12/18 隐藏余额的隐私模式）；**MIT CSAIL《权重空间编程火花》**（`rikiyat.github.io/blog/weight-space-programming/`，11/2，配以独立后续分析 `arXiv:2611.08070`）。
- **编程、本地运行时、中国生态与具身智能** — **Xibe（原 `agentty`）**（`xibe-ai/xibe`，MIT `v0.9.83` 2026-12-21，577★，支持 `Alt+Enter` 回合中转向与 `Ctrl+B` 后台运行的单二进制终端框架）；**OpenBMB PilotDeck**（`OpenBMB/PilotDeck`，🇨🇳 AGPL-3.0 `v2026.12.21` 2026-12-21，5K+ stars，提供项目级 WorkSpace 隔离、白盒记忆与原生 MCP 的智能体工作空间平台）；**OpenBMB StaffDeck**（`OpenBMB/StaffDeck`，🇨🇳 Apache-2.0 `v1.0.0`，2.5K+ stars，支持状态机 SOP 技能的企业级数字员工平台）；**DeepSeek DeepJIT**（`deepseek-ai/DeepJIT`，🇨🇳 MIT，500+ stars，面向 NVIDIA CUDA GPU 与华为昇腾 NPU 的纯头文件 C++20 算子 JIT 运行时）；**北京人形 X-Humanoid `TG-WGI-RSI`**（`Open-X-Humanoid/TG-WGI-RSI`，🇨🇳 ⚠️ **未经验证** 早期官方 2★ MIT RoboLab-120 VLA 仓库）与 **`Pelican-Sim 2.0`**（`Open-X-Humanoid/Pelican-Sim2.0`，🇨🇳 ⚠️ **未经验证** 早期官方 1★ Apache-2.0 世界模型仿真器仓库；明示厂商自报榜单且 `Pelican-VL 3.0` 权重尚未登 HF）。

**~变更**

- **稳定版升级、冲突裁定与平台交叉链接** — 核准 **`llama.cpp`** 稳定版 `v1.1.1` → **`v1.2.0`**（2026-12-16，`prerelease=false`，GitHub Latest：升级 `ggml v1.3.0`，新增 `clef-2`、Cohere Transcribe 2.0、Nemotron 3.5 Decision 8B BF16、DSpark 草稿、`llama-server` 服务模式、Llama Chat 内置 MCP，弃用/忽略 `--ui-agent`），并列更新滚动预发布指针 **`b13563`**（2026-12-21，默认启用 MoE 缓存预热）；升级 **MiniMax OpenAgentCore** `v0.26.0` → **`v0.27.0`**（2026-12-21，两处条目，注明 M Code 委派/任务清单、回退追踪、E2B `Retry-After` 与 `mcode@0.10.0` 免审批升级提示）、**LangChain Deep Agents** `deepagents==0.7.53` → **`0.7.54`** 与 `deepagents-code==0.2.27` → **`0.2.28`**（2026-12-21）、**Vercel AI SDK 7** `ai@7.1.15` → **`ai@7.1.16`**（2026-12-20T23:38Z）、**Qwen Code** 配套 SDK `sdk-typescript-v0.1.58` → **`sdk-typescript-v0.1.59`** 与 `desktop-v0.30.9`（CLI 稳定版维持 `v0.30.9`）、**n8n** 厘清 2.x 维护补丁 **`n8n@2.50.17`** / `v2`（2026-12-21）而 3.x 稳定版维持 **`n8n@3.6.8`**（`n8n@3.7.4` 保持预发布），并在 **GitLab 19.6 MCP 工具治理**补录官方 Duo Agent Platform + 本地编程框架 MCP 指南（`about.gitlab.com/blog/agentic-engineering-walkthrough/`）。
- **未升格预发布指针与时间线** — 在不替换稳定版前提下更新预发布指针：**Codex CLI** `rust-v0.180.0-alpha.8` → **`rust-v0.180.0-alpha.15`**（稳定版 `rust-v0.179.0`）、**GitHub Copilot CLI** **`v1.0.130-1`**（稳定版 `v1.0.129`）以及 **OpenClaw** `v2026.12.18-beta.2` → **`v2026.12.18-beta.3`**（两处条目；稳定版 `v2026.12.16`）。通过可实时访问的美国 GPO 一手公文 `govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm` 将 **美国参议院 `S. 6088`**（*Export Controls Modernization Act of 2026*，2026-12-20 仅参议院通过、尚未经众议院或成法）从暂缓转为正式收录至 **2026 AI 时间线**，同步补录 OpenAI `EIM1`、NVIDIA NOCA、Model Specializer 及 12/21 新版本。
- **暂缓 / 未核实线索** — 继续暂缓 `Lyncia-o1`（灵溪实验室，GitHub 0★、`NOASSERTION` 许可、HF 下载 4 次）、`X-Humanoid Pelican-VL 3.0`（HF 尚无权重）、Claude Opus 4.1 AWS Bedrock 2027-01-08 退役（未读取 AWS 一手生命周期页）、MITNC“48 小时 7,500 仓”统计（仅 JS 壳页）、Meta Muse “Interests”广告连接器（缺 Meta 一手页）、Notta 宕机（403/JS 壳页）、四州 AG 宣誓书（法院卷宗未读/404）、`tt-a1i/html-canvas`、`VeyronSakai/UniCortex`（5★）、`Seiji-DB MCP` 及既有未证实传闻。

### 2026-12-20 (PM) — 晚间更新：Google Cloud SpannerCG、Looker ChatGPT Work 插件、Pydantic Logfire、Inworld Realtime STT-1.5 + SAVA、LangSmith Managed Agents（Beta）、MITNC-1.0 时间线注记、Vibe-Trading、Reverse API Engineer、HexStrike AI、claude-red 与 `llama.cpp` `b13556` 指针 (en/zh/ja)

目录在每种语言中从 1,714 条增至 1,722 条（跨工具与 API 集成、Agent 安全、编程 Agent、语音 Agent、数据/分析 Agent、金融 Agent 与 Agent 评估/可观测性共 +8 条），同步更新 **LangSmith** / **LangSmith Sandboxes**（托管 **LangSmith Managed Agents** Beta）、未升格的 **`llama.cpp`** 滚动预发布指针（`b13551` → **`b13556`**，稳定版维持 `v1.1.1`）、3 条 **2026 AI 时间线**（`2026-12-17`、`2026-12-19`、`2026-12-20`，并在 Anthropic 12/18 安全护栏公告旁补录非 OSI **MITNC-1.0** 社区回应）及三语更新日志。Stage 2 直接补齐 Scout C 的中文生态与 GitHub PR/Issue 覆盖（截至 `2026-12-20T21:17Z` 实时确认 **0 个开放 PR、0 个开放 Issue**）及 Scout A 未查询的 6 个仓库（`deepagents`、`fastmcp`、`browser-use`、`kimi-code`、`a2a-python`、`A2A` 均与 `origin/main` 稳定版一致），并查明 `pydantic/logfire-mcp` 已归档且由 Logfire 远程 MCP 服务器取代（`pydantic.dev/docs/logfire/guides/mcp-server/`）。决策台 / 对比表 / 场景指南 / 反推荐保持不动，交由每日 desk-audit 流水线维护。

**+新增**

- **Google Cloud 与企业级 MCP 集成** — **Google Cloud SpannerCG**（`cloudspannerecosystem/spannercg`，MIT，2026-12-19 Google Cloud 博客，面向 Claude Code、Antigravity 与 Codex 的开源代码图谱索引器与 MCP 工具 `@google-cloud/spannercg` / `spannercg_explore`，明示厂商内部 A/B 降本数据归属）；**Google Cloud Looker Plugin for the Data Agent in ChatGPT Work**（`cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work`，2026-12-19 专有托管 MCP 集成 GA，将 ChatGPT Work 接入 LookML 语义层并继承行级访问控制）。
- **可观测性、语音、金融、工具与安全** — **Pydantic Logfire**（`pydantic/logfire`，MIT SDK `v6.3.0` 2026-12-19 + 专有托管 OpenTelemetry SaaS + 远程 MCP 服务器；2026-12-16 全档位 GA 推出 Frontend Observability 浏览器 RUM/Core Web Vitals，Session Replay/Source Maps/CSP 抢先体验；注明旧 stdio 仓 `pydantic/logfire-mcp` 已归档）；**Inworld Realtime STT-1.5**（`inworld.ai/blog/introducing-realtime-stt-1-5`、`docs.inworld.ai/release-notes/stt`，2026-12-17 专有 `$0.10`/音频小时 GA API，搭配 Apache-2.0 **SAVA** `inworld-ai/sava` / `huggingface.co/inworld/sava`，明示厂商自报 WER）；**Vibe-Trading**（`HKUDS/Vibe-Trading`，MIT `v0.1.21` 2026-12-18，41K+ stars，个人交易与量化研究智能体，不构成投资建议）；**Reverse API Engineer**（`kalil0321/reverse-api-engineer`，MIT `v0.17.0`，6.4K+ stars，面向编程智能体的 HAR 转强类型 API 客户端生成器）；**HexStrike AI**（`0x4m4/hexstrike-ai`，MIT，16K+ stars，面向授权安全工作流的 MCP 网络安全自动化平台）；**claude-red**（`SnailSploit/Claude-Red`，MIT `v0.3.0`，12.8K+ stars，面向授权红队演练与实训的 `SKILL.md` 技能库）。

**~变更**

- **平台、预发布指针与时间线更新** — 更新 **LangSmith** 与 **LangSmith Sandboxes**，补录托管/商用 **LangSmith Managed Agents**（支持 Cloud、BYOC 与自托管 v0.18+ 的 **Beta**；12/9 发布、12/19 持久智能体 Watch 模式/子智能体模式博文及 Watch 模式文档；与 MIT `Deep Agents` 区分）；将未升格 **`llama.cpp`** 滚动预发布指针自 `b13551` 推进至 **`b13556`**（2026-12-20，稳定版维持 `v1.1.1`）；更新 **2026 AI 时间线**（`2026-12-17`、`2026-12-19`、`2026-12-20`），补录针对 Anthropic 12/18 安全护栏公告的非 OSI 源码可用协议 **MITNC-1.0**（`the-shop/mitnc`，`LicenseRef-MITNC-1.0`）。
- **暂缓 / 未核实线索** — 严格暂缓 **美国参议院 `S. 6088`（*Export Controls Modernization Act*，2026-12-20）**（`govinfo.gov` IS/ES 返回 `/error` 软 404，`congress.gov`、`banking.senate.gov` 与 `cotton.senate.gov` 返回 HTTP 403），同时暂缓 **Claude Personal Finance 隐私模式**（消费端 UI 开关，低于收录门槛）、**`hewel/greentty`**（1★ V2EX 个人工具）、**华为盘古昇腾算子开源**（量子位二手报道缺一手仓库链接）、**36 氪 QClaw/JVS Claw/扣子动向**、**`LEXUGE/robotic`**（README 为 `Removed` 且无许可）、**`n8n` `v2` 标签**（与 `n8n@3.6.8` 关系未明）、**`Anil-matcha/open-skydive`**、**`nanogenomic/NERFAudit`**、**`TBoat` / `Bragi` / `agent-pr-bus`**、**Dify AI Native 检定**及既有未证实传闻。

### 2026-12-20 — 日常更新：NVIDIA Nemotron-Labs Cascade-3-30B-A3B、Prime Intellect INTELLECT-4、Perplexity Guardian 1 Decider、DwarfStar（`ds4`）、Harness²、AWS Agent Tokenomics Framework、LINE Yahoo `Agent i`、jcode、VoiceStudio、Anarlog、Knolo、优必选 Thinker-RSI、收录 PR #174–#176 与 Issue #177、OpenAI `openai/math` family 386、Microsoft Copilot GPT-6.3 Astra、Meta Muse 日本语音与稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,698 条增至 1,714 条（跨基础模型、Agent 记忆、工具与 API 集成、Agent 安全、本地 LLM 运行时、LLM 网关与成本控制、编程 Agent、具身智能、语音 Agent、个人 Agent、客服/销售/营销 Agent 及 AI 研究工具共 +16 条，并在基础大模型下新增 **Prime Intellect** 1 个三级小节），同步更新 13 项既有条目与稳定版/预发布指针、新增/更新 3 条 **2026 AI 时间线**（涵盖经 `mckoolsmith.com` 核实的 *Dean 诉 Google*、经 `justice.gov` 核实的美国司法部/FTC 反向收购式雇佣 HSR 联合声明、EFF "Just the Links"、Microsoft Copilot GPT-6.3 Astra、Cascade-3、INTELLECT-4、Meta Muse 日本语音模式、`openai/math` family 386 以及 12/19–20 工具发布）及三语更新日志。Stage 2 直接补齐 Scout C 的中文生态与 GitHub PR/Issue 覆盖缺口，逐一实时核验所有候选 URL 与许可证，并按 EN/ZH-CN/JA 严格同步收录全部 4 项社区开放提交（均标注 `⚠️ 未经验证` 并致谢提交者）：**Wonder AI**（PR **#174**，`@momilc`）、**traxy**（PR **#175**，`@ben-windmill`）、**ReMynd**（PR **#176**，`@uda-eth`）及 **BullModel MCP**（Issue **#177**，`@BullModel`）。决策台 / 场景指南 / 对比表 / 反推荐保持不动，交由并行的 desk-audit 流水线维护。

**+新增**

- **基础模型、安全与成本控制** — **NVIDIA Nemotron-Labs Cascade-3-30B-A3B**（`huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`research.nvidia.com/labs/nemotron/nemotron-cascade-3/`，2026-12-18 非 OSI `OpenMDW-1.1` 开放权重，约 30B/3B 激活，1M 上下文，厂商自报基准）；**Prime Intellect INTELLECT-4**（`huggingface.co/PrimeIntellect/INTELLECT-4`、`primeintellect.ai/blog/intellect-4`，2026-12-18 MIT 开放权重，284B/13B 激活，1M 上下文，纯文本，无 Jinja 模板，厂商自报基准）；**Perplexity Guardian 1 Decider（`guardian-1-decider`）**（`perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity`、`docs.perplexity.ai/docs/decisions/guardian`，2026-12-16 专有单次前向网络安全决策 API GA）；**AWS Agent Tokenomics Framework**（`awslabs/agent-tokenomics-framework`，Apache-2.0 AWS Labs 官方参考实现，面向 Bedrock AgentCore 与 Strands Agents 成本治理）。
- **运行时、编程、具身智能、语音、个人、记忆与研究** — **DwarfStar（`antirez/ds4`）**（MIT，25K+ stars，支持 DeepSeek V4/V4.1 Flash、Mistral 5 Nano/Flash、GLM 5.2/5.3 与 Qwen4-35B-A3B 的本地推理引擎）；**jcode**（`1jehuang/jcode`，MIT `v1.11.7`，22K+ stars，Rust 多智能体编程框架）；**优必选 Thinker-RSI**（`arxiv.org/abs/2612.18668`、`thinkercosmos.ubtrobot.com/thinker-rsi`，🇨🇳 2026-12-11/15 仅论文三层双环 RSI 人形机器人框架）；**VoiceStudio**（`debpalash/VoiceStudio`，AGPL-3.0 稳定版 `v0.6.1` / `v0.6.2-beta.1`，131K+ stars，覆盖 646 种语言的本地语音工作室）；**LINE Yahoo `Agent i`**（`lycorp.co.jp/ja/news/release/021041/`，🇯🇵 Android 12/7 / iOS 12/16 日本 LINE 聊天室上线）；**Anarlog**（`fastrepl/anarlog`，MIT `desktop_v2.0.20`，11K+ stars，原生 Rust/GPUI 本地优先会议笔记本）；**Knolo**（`HiveForensics-AI/knolo-core`，Apache-2.0 `knolo-python-5.6.0`，摘要锁定的 MCP Knowledge Image）；**Harness²**（`google-research/harness2`，Apache-2.0，30.7K+ stars，`arXiv:2610.14224`，保留 README 关于 Codex 关闭沙箱与网络不设限的警示）。
- **社区 PR 与 Issue 收录（`⚠️ 未经验证`）** — **Wonder AI**（`wonderai.network/`，PR **#174** 致谢 `@momilc`，闭源二进制 `wonder-mcp` v0.4.0）；**traxy**（`traxy.ai`、`traxy-ai/traxy-plugin`，PR **#175** 致谢 `@ben-windmill`，B2B GTM OAuth MCP 与 MIT 技能仓）；**ReMynd**（`remyndai.com`、`move37-com/remynd-mcp`，PR **#176** 致谢 `@uda-eth`，macOS/Windows 照片式记忆应用 + MIT 本地 stdio MCP/CLI）；**BullModel MCP**（`BullModel/bullmodel-mcp`，Issue **#177** 致谢 `@BullModel`，发布于 npm 与 PyPI 的 MIT 免 Key 只读 stdio MCP 服务器）。

**~变更**

- **产品、研究与平台动态** — 将 **OpenAI `openai/math`** 更新至 **2026-12-19** 版本（`history.md#december-19-2026`，756 篇手稿 / 381 族，`family 386` BSD 秩猜想与 Tate–Shafarevich 手稿，明确保留一手限制：未经同行评审、首项系数一般情况未定、通过 `lean/docs/386.md` 部分 Lean 形式化）；更新 **Microsoft Copilot Studio**（12/17 官方向 Copilot Cowork/Office/Studio 与 Frontier Chat 推送 OpenAI `GPT-6.3 Astra`）；更新 **Meta Muse**（12/18 通过 `about.fb.com/ja` 在日本推出日语语音模式与 Muse Realtime Avatar）；更新 **Claude Code**（12/19“12 月 14–18 日功能汇总”）；更新 **2026 AI 时间线**（补录 12/16–20 政策、模型、版本与社区里程碑，保持 GitHub Copilot Gemini Helium 在 12/18）。
- **稳定版锁定与保留预发布指针** — 升级 **OpenCode** `v2.6.4` → **`v2.6.6`**（2026-12-20；Web 与远程桌面实验性 GUI 插件；承接 `v2.6.5` Google AI 套餐默认 Gemini Helium）、**Hermes Agent** `v1.0.7` → **`v1.0.8`**（2026-12-19/20；416 PR 汇总，精选说明仍延至 `v1.1.0`，注明 5 组 Linux 桌面 E2E 分片自动豁免）、**Qwen Code** `v0.30.6` → **`v0.30.9`**（2026-12-20；钉钉 OAuth 2.0、可选热备池、Live Web Preview；警示**跳过 `v0.30.8`** 因缺失 Managed JAR `#21542` 与数据库重置 `#21543`，注明 `v0.30.9` 修复 429 重试回退）、**Pydantic AI** `v2.82.0` → **`v2.83.0`**（2026-12-19；`gemini-helium`、`gemini-decision-2`、`ClaudeAgentModel`、`Agent37Sandbox`、`Transcriber`、Guardrails 遥测与兼容性变更说明；安全底线维持 `v2.80.0`）、**Ollama** `v0.40.24` → **`v0.40.25`**（2026-12-19；`muse-glimmer-1.5`、MLX Mistral 5 量化主干导入、`llama.cpp` `b13494`）以及 **MiniMax OpenAgentCore** `v0.25.0` → **`v0.26.0`**（2026-12-19，两处条目；引用 `v0.25.0...v0.26.0` 对比提交说明飞书卡片更新并注明 Release 正文仅含安装指引）。在不替换稳定版的前提下更新预发布指针：**`llama.cpp`** `b13501` → **`b13551`**（稳定版维持 `v1.1.1`）、**OpenClaw** `v2026.12.18-beta.1` → **`v2026.12.18-beta.2`**（两处条目；稳定版维持 `v2026.12.16`），并在 **LiveKit Agents** 稳定版 **`1.9.6`** 旁补充 **`livekit-agents@2.0.0b3`** Beta。
- **暂缓 / 未核实线索** — 未收录传闻及仅二手/受阻线索：`Grok 4.8`、`Kimi K3.2`、`GLM-5.5`、`Matilda Quokka 1`、FTC `$1B` COPPA 金额（`ftc.gov` HTTP 404）、FAA 吹哨人报道、LINE Yahoo `Agent i+` ¥480 定价、腾讯 WorkBuddy + `Qwen4-Max` 参数（官网 SPA 壳页缺可访问官方公告 URL）、Kimi K3 消费端 App 下线（实时 `kimi.com` 与 `platform.kimi.ai` 文档仍显示即将下线/`kimi-k3` 在线）、火山引擎/阶跃/MiniMax 12/19 价格页变动传闻、`Subako`（`subako.ai`，待第三方采用证据）、`sickn33/agentic-awesome-skills`（待 awesome 列表人工复核）以及 V2EX 个人工具（`l5mem`、`Nodicarta`）。

### 2026-12-19 (Desk audit) — Gemini Helium 日常默认、实时语音模型、Seedance 2.5 价格、Kimi K3.1 Pro 与对照表校正

**~变更**

- **场景指南** — Google Gemini 的日常默认改为 **Gemini Helium**（`gemini-helium`），输入每百万 token $1.50、输出 $7.50。Hydrogen 仍然可用，包括作为 Antigravity 托管智能体的默认，升级路径是从 Hydrogen 到 Helium（[选型指南](https://aistudio.google.com/docs/choosing-a-model)、[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。实时语音和语音智能体场景新增 **GPT-Live-1.2**（`v1/live/sessions`；活跃音频 $0.05/分钟，活跃并带视频 $0.07/分钟，待机 $0.02/分钟）和 **Gemini Live 1**，并保留 GPT-Realtime-2.1、Gemini 4 Live、Gemini 3.1 Flash Live、Qwen3-ASR 和 Kokoro（[GPT-Live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2)、[Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)）。Muse Spark 1.3 的注意改为：Muse Spark Open 权重已发布（总参数 816B，激活 42B，上下文 1M），且不是 Spark 1.3 的 API 检查点（[开放权重](https://research.meta.ai/blog/muse-spark-open)）。Seedance 2.5 的注意改为引用官方 Dreamina-Seedance-2.5 价格（480p/720p 为 $12.84 / $7.68，1080p 为 $14.04 / $8.4，先不含视频、后含视频），不加入 2.6 价格（[定价](https://seed.bytedance.com/en/seedance-enterprise/api)）。中文、50 万上下文和中国市场的候选名单改为 **Kimi K3.1 Pro**。K3 模型卡的 `new_version` 是 `moonshotai/Kimi-K3.1-Pro`，K3 权重仍在 Hub 上，许可仍是自定义（`kimi-k3` / other）（[K3](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。多智能体场景里 OpenAI Agents SDK 的注意改为当前稳定版 v0.28.0（2026-12-18），并保留 v1.0.0-alpha.6 一句（[发布](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)）。
- **技术栈食谱** — TypeScript Agent 的技术栈为 `Mastra + Vercel AI SDK + Gemini Helium + Qdrant + Langfuse`。适合对象写明 Helium 是当前日常档，价格与 Hydrogen 同为 $1.50/$7.50（[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。OpenAI Realtime API 那一行没有改。
- **对比表** — MCP 许可证单元格为 `MIT; new spec text Apache-2.0`，2026-07-28 的状态单元格保留（[LICENSE](https://github.com/modelcontextprotocol/specification/blob/main/LICENSE)）。浏览器栈里的 Chrome DevTools MCP 改为 BSD-3-Clause（[LICENSE](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE)）。Agenta 的用途改为面向团队的智能体工作区；MIT 核心以及评测和提示词管理的勾选保留（[README](https://github.com/Agenta-AI/agenta)）。本地部署参数：Mistral Small 4 为 `119B / 6.5B active`（[模型卡](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)）；Qwen4-35B-A3B 为 `57B (35B MoE + 20B n-gram + 2B MTP) / 3B active`（[模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)）；Qwen3.8-Flash-Next 为 `125B / 6B active + 51B n-gram + 4B MTP`，模态为文本、图像和视频（[模型卡](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)）；Qwen3.6-35B-A3B 的模态加上视频（[模型卡](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)）。LLM Guard 的状态为 `⚠️ archived 2026-07-09`，日期来自 GitHub `archivedAt`，许可仍是 MIT（[仓库](https://github.com/protectai/llm-guard)）。PyRIT 的对照链接改为 [microsoft/PyRIT](https://github.com/microsoft/PyRIT)。
- **保持不变** — Midjourney 的更新日志和文档没有渲染出来（私人墙或 HTTP 403），NTT tsuzumi 2 的发布 URL 返回空正文，Ada 返回 HTTP 403，所引百度文心 AgentBuilder 页面没有关停那一句。目录列表条目、时间线和更早的更新日志段落没有改。

### 2026-12-19 (AM) — 晨间更新：Meta Muse Glimmer 1.5、Anthropic Rattle 与预训练研究护栏、OpenAI 人类监督 / Intelligent UI / Marketing / Skydive Windows / Intel Mac 支持变更、MCP Swift SDK Tier 1 与 Python SDK v2.4.0、Irregular 攻防评测、InfoQ MCP 隐私手册、GitLab Orbit GA、GitHub Apps OIDC 公测、Poki、MiniMax OpenAgentCore、chonk.cpp、百度 ERNIE-5.5-Flash-Base、腾讯 Hy4 flash、商汤 SenseNova Loop-9B、蚂蚁 Ling-3.2-air、书生 S2.1 Flash、Vidu S3、可灵 Image 4.0、B 站 IndexTTS 2.5、LynnReal-Hand、MLExpert、RoboCoEvo、Google GNM、Cinetic、PR #173 礼貌婉拒及稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,666 条增至 1,698 条（跨基础模型、多模态 AI、智能体协议、Agent 安全、本地 LLM 运行时、Agent 强化学习、世界模型、浏览器智能体、语音智能体、移动智能体、企业平台、托管运行时、客服与营销智能体、DevOps/SecOps、生命科学、AI 研究工具及中国生态共 +32 条），同步更新 15 项既有条目、精准更新场景指南 **Muse Glimmer 1.5** 选型建议、新增/更新 3 条 **2026 AI 时间线**（含 Character.AI 48 州总检察长破产隐私协议、Neel Nanda 从 DeepMind 辞职加入 METR 与上海人工智能实验室矩阵补全最优下界证明 `arXiv:2612.05894`）及三语更新日志。四位 Stage 1 侦察全部成功；Stage 2 直接复验每项冲突、许可证原文与一手网址——确认 **Anthropic 预训练护栏公告**发布日期为 `2026-12-18`（厘清 Scout B 的 12/19 HN 时间戳），确认 **MCP Swift SDK Tier 1**（`1.0.0`，`2026-12-17`，SEP-2575）、**阿里 `qwen4-max-preview`** 下线并自动路由至 `qwen4-max`（百炼文档 `2026-12-07` 更新）、全部 3 项 **Claude 浏览器任务管控**官方日志，以及 **腾讯 Hy4 flash**（`Tencent Hy License v1.0`，MaaS 年营收超 5,000 万美元或月活超 1 亿需单独授权）、**百度 ERNIE-5.5-Flash-Base**（`v1.0`，11/5）、**Vidu S3**（`Vidu S3 Community Model License Agreement`，排除欧/英/美/韩且年营收超 100 万美元需商用授权）、**LynnReal-Hand**（`MiniMax H3 Community License Agreement`，排除欧/英/美/韩）、**IndexTTS 2.5**（`bilibili Model Use License Agreement`，月活超 1 亿或年营收超 10 亿元需单独授权）、**书生 S2.1 Flash**（英文 README 声明 MIT；中文 README 指向 `Atria-Dawn` 链接 404 且缺独立 `LICENSE` 与 HF YAML 标签）与 **MLExpert**（HF 为 Apache-2.0，GitHub 无顶层 `LICENSE`）的准确许可条款。依据 `CONTRIBUTING.md` 多列表批量提交规则（145 个 PR 覆盖 99+ 仓库、`botman9` 提交身份、仅改英文、0★ 纯文档 MCP 仓库）礼貌婉拒并关闭 PR **#173**（*Autotouch AI*，`nicolonic`）；实时复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型、多模态、语音、世界模型与科学模型** — **OpenAI Intelligent UI in ChatGPT**（`openai.com/index/how-we-built-intelligent-ui/`，2026-12-18 专有 ChatGPT 动态 UI 编译器与客户端 JS 沙箱）；**百度 ERNIE-5.5-Flash-Base（文心 5.5 Flash Base）**（`ernie.baidu.com/zh/release/ernie-5-5-flash-base/`、`huggingface.co/baidu/ERNIE-5.5-Flash-Base`，🇨🇳 2026-11-05 预训练终点 280B/14B 激活 MoE Base 权重，非 OSI `ERNIE 5.5 Flash Base Model License Agreement v1.0`）；**腾讯 Hy4 flash**（`huggingface.co/tencent/Hy4-flash`、`hy.tencent.com/research/hy4-flash`、`fireworks.ai/blog/hy4-flash-on-fireworks`，🇨🇳 2026-11-16/18 总 224B［含 64B Engram］/ 激活 12B、1M 上下文，非 OSI `Tencent Hy License v1.0` 与 Fireworks 无服务器及 SII 提示）；**商汤 SenseNova Loop-9B**（`sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435`、`huggingface.co/sensenova/SenseNova-Loop-9B`、`OpenSenseNova/SenseNova-Loop`，🇨🇳 2026-11-17 Apache-2.0 ~9B 循环多模态 Transformer，512K 上下文）；**蚂蚁数科 Ling-3.2-air**（`huggingface.co/inclusionAI/Ling-3.2-air`，🇨🇳 2026-11-23 / 12-07 MIT 124B/5.5B 激活原生多模态 MoE）；**快手可灵 Image 4.0**（`kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise`，🇨🇳 2026-11-17/18 专有原生 8K 图像模型）；**生数科技 Vidu S3**（`shengshu-ai/Vidu-S3`、`huggingface.co/GensPI/Vidu-S3`、`arXiv:2612.05429`，🇨🇳 2026-12-06/07 实时 1080p 数字人与视频编辑开放权重，非 OSI `Vidu S3 Community Model License Agreement` 排除欧/英/美/韩并设 100 万美元营收门槛）；**Google GNM**（`google.github.io/GNM/`、`google/GNM`，Apache-2.0，2.2K+ stars，3D 参数化头部模型与感知栈）；**Cinetic**（`Leonxlnx/cinetic`，MIT，4.4K+ stars，v3 动态设计 Agent Skill 与 Codex/Claude Code 插件）；**LynnReal-Hand**（`LynnReal-AI/LynnReal`、`arXiv:2611.21479`，🇨🇳 2026-11-16/17 33B 手部控制视频世界模型，非 OSI `MiniMax H3 Community License Agreement` 排除欧/英/美/韩）；**Bilibili IndexTTS 2.5**（`index-tts/index-tts`，`v2.5.0`，`arXiv:2601.03888`，🇨🇳 25.6K+ stars，非 OSI `bilibili Model Use License Agreement`）；**上海人工智能实验室书生 S2.1 Flash**（`huggingface.co/internlm/Sage-S2.1-Flash`，`arXiv:2611.21072`，🇨🇳 321.3B BF16 `glm5_next` + `Sage-SciPerception` 10+ 科学模态；英文 README 声明 MIT，缺独立 `LICENSE` 与 HF YAML 标签）。
- **协议、安全、运行时、智能体、平台与研究** — **MCP Swift SDK**（`modelcontextprotocol/swift-sdk` `1.0.0`、`blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/`，2026-12-17 Tier 1，支持 2026-07-28 规范与 SEP-2575）；**Anthropic《扩大我们对 AI 研究的安全护栏》**（`anthropic.com/news/expanding-safeguards-ai-research`，2026-12-18 RSP 更新，自下一代 Opus 起拦截 LLM 预训练研究）；**Irregular《AI 模型进攻性网络能力现状》**（`irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models`，2026-12-18 9 款开放权重攻防评测 + 12/15 2 亿美元 B 轮）；**InfoQ《构建隐私感知 MCP 服务器：工程操作手册》**（`infoq.com/articles/privacy-aware-mcp-servers-runbook/`，2026-12-16）；**`chonk.cpp`**（`V3sr/chonk.cpp`，⚠️ **未经验证**，MIT `v1.2.0`，147★，面向 `llama.cpp` 的 CUDA MoE 显存缓存扩展，标明作者自报速率与管道脚本风险）；**RoboCoEvo**（`arXiv:2611.19081`，🇨🇳 CC BY 4.0 仅论文，华为诺亚方舟 + 多伦多大学 VLA 协同进化）；**Claude 浏览器任务管控**（`claude.com/changelog/saved-logins-for-browser-tasks`、`secure-form-pins-and-api-keys`、`claude-finds-verification-codes`，2026-12-18）；**Poki**（`JosssphZhou/poki`、`poki.bot`，AGPL-3.0 `app-0.5.5`，2.8K+ stars，12/18 iPhone 智能体应用）；**GitLab Orbit**（`about.gitlab.com/blog/gitlab-orbit-ga/`，2026-10-29 GA SDLC 上下文图谱）；**MiniMax OpenAgentCore**（`MiniMax-AI/OpenAgentCore`，🇨🇳 MIT `v0.25.0`，376★，Go Managed Agents 运行时，支持 25 子智能体与 `fallback_model`，并在中国生态与 SenseNova Loop-9B、Hy4 flash、ERNIE-5.5-Flash-Base 同步交叉收录）；**ChatGPT for Marketing**（`openai.com/index/market-beyond-your-means/`，2026-12-18）；**GitHub Apps Actions 工作负载联合认证**（`blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/`，2026-12-18 公测）；**Anthropic Rattle**（`anthropics/rattle`，2026-12-17 Apache-2.0，~14K★，明确标明不维护与未审计研究预览）；**OpenAI《保持人在回路》**（`openai.com/index/human-oversight-of-ai-research/`，2026-12-18）；**Anthropic《多智能体治理的政治经济学》**（`anthropic.com/research/multi-agent-governance`，2026-12-09）；**MLExpert**（`huggingface.co/InternScience/MLExpert`，`arXiv:2610.22344`，🇨🇳 HF Apache-2.0 35B MoE 机器学习工程智能体）。

**~变更**

- **模型、平台与支持周期更新** — 将 **Meta Muse Glimmer 30B** 升级为 **Muse Glimmer 1.5 (30B)**（`huggingface.co/meta-models/Muse-Glimmer-1.5-30B`，~29.6B 稠密、1M+ 上下文、Apache-2.0、仅预发布 `muse-inference` `v0.1.0rc6`、Meta 自报 AA v5.0.2 = 34；同步更新场景指南工作站推荐并保留 8/10 Glimmer 1.0 时间线记录）；更新 **阿里 Qwen4-Max**（`qwen4-max-preview` 下线并自动路由至 `qwen4-max`，文档 2026-12-07 更新）；更新 **OpenAI Skydive**（12/18 Windows 上线及至 `2027-01-02 10:00 PT` 的假日试用）；更新 **Codex CLI**（计划于 **2027-01-15** 结束 ChatGPT 桌面端与 Codex CLI/`codex exec`/IDE 扩展的 Intel Mac 官方支持，非强制停服；未升格预发布指针更新至 `rust-v0.180.0-alpha.8`，稳定版维持 `rust-v0.179.0`）；更新 **Claude Code**（12/18 Team/Enterprise 自托管智能体代理 Beta，注明 Claude Tag 与数据边界）；更新 **Skills over MCP（Anthropic）**（12/18 Messages API MCP 工具图像 Beta，请求头 `mcp-client-2026-11-21`）；更新 **Meta Muse**（Microsoft Store 免费 Windows 应用 `Muse from Meta` GA）；更新 **2026 AI 时间线**（补录 12/17–19 里程碑，含 Character.AI 48 州 AG 和解、Neel Nanda 辞职加入 METR 与上海 AI 实验室 `arXiv:2612.05894` 矩阵补全证明）。
- **稳定版版本锁定（仅限 `prerelease=false`）** — 升级 **OpenClaw** `v2026.12.15` → **`v2026.12.16`**（2026-12-19，两处条目；保留 `extended-stable v2026.11.33` 与未升格 `v2026.12.18-beta.1`）、**LiteLLM** `v1.114.1` → **`v1.114.2`**（2026-12-19；实验性开关与 `/customer/new` 422 修复；不升格 `v1.115.0-rc.2` / `v1.116.0-dev.1`）、**CrewAI** `1.15.53` → **`1.15.54`**（2026-12-19，全部 3 处条目）、**MCP Python SDK** `v2.3.0` → **`v2.4.0`**（2026-12-18；OAuth 客户端、Skills Beta SEP-2640、SEP-3371、Python 3.15、放弃 Python 3.10）、**Agno** `v3.3.4` → **`v3.3.5`**（2026-12-18；Decision Models 与 AgentOS MCP 任务/诱导确认）、**Deep Agents CLI** `deepagents-code==0.2.25` → **`deepagents-code==0.2.27`**（2026-12-17；库维持 `deepagents==0.7.53`）及 **`hi harness`** `v1.1.2` → **`v1.2.0`**（2026-12-15；多设备 Web/Android APK/Windows 自签名测试版与主动跟进）；为 **`llama.cpp`** 补充未升格滚动构建指针 **`b13501`**（稳定版维持 `v1.1.1`）。
- **PR 处理与暂缓线索** — 礼貌婉拒并关闭 PR **#173**（*Autotouch AI*）。低于门槛、受阻或未核实线索继续暂缓：`HaroMemory`（7★）、`dropshelf`（104★、采纳尚薄）、`HOP 3.0`（34★）、`GLM-Image`（2026 年 1 月旧遗漏）、书生·端砚（`discovery.intern-ai.org.cn` 仅 JS 壳页）、美国 BIS `FR Doc. 2026-26009`（`unblock.federalregister.gov` 拦截）、Physical Intelligence `π₁`（429）、富士通 Kozuchi（429）、Cursor/Grok Build Android（仅二手报道）、ChatGPT Classic 退役与 OpenAI Prism（未读取一手）、豆包 1.8 时间冲突、DexRUA/Luban（仅媒体报道）、Blackbox / Cuddle-1 / FerrisLM / Fredrin / OCR Arena / Wakeshift 以及传闻（`Grok 4.8`、`Kimi K3.2`、`GLM-5.5`）。

### 2026-12-18 (PM) — 晚间更新：Google Gemini Helium GA、OpenAI GPT-Live-1.2 与 Quip、日本经产省/NEDO Noetra、EmbeddingGemma for Biomedicine、Hugging Face SmolSwarm-9B、阶跃 StepAudio 3 GA、MiniMax Finance Last Exam v1.0、Robot Daily Exam、T3 Code、Nuwax Agent OS、aoci-code、Nex N3-266B-Base、AgentRun、AA Index v5.1、美国四州 AG 联邦诉讼、Copilot 确认退役 Kimi K3 / MAI-Code-1.1-Flash、Gemini TTS 延期至 2027-01-30、Claude Auto 模式 2027-02-16 切换公告及 16 项 CLI/SDK/框架稳定版更新 (en/zh/ja)

目录在每种语言中从 1,653 条增至 1,666 条（跨基础模型、Agent 记忆、微调/Agent 强化学习、编程 Agent、基准测试、语音 Agent、托管运行时、生命科学 Agent 与中国生态共 +13 条，在基础大模型下新增 **Noetra（日本经产省 / NEDO FRONTia）** 与 **上海创智学院（SII）** 2 个三级小节，并在对比表新增 **Gemini Helium** 行），同步更新 25+ 项既有条目、确认退役状态、状态澄清、稳定版本锁定、**2026 AI 时间线**（含经 `nmdoj.gov` 核实的 12/16 美国四州总检察长跨党派联邦诉讼及 12/17 Google.org 与 DeepMind 科研激活基金）及三语更新日志。四位 Stage 1 侦察全部成功；Stage 2 直接复验全部一手来源，厘清 **Gemini Helium** 输出上限差异（AI Studio 与 Gemini platform 文档标注单次默认/单段 `65,536` token，DeepMind 模型卡标注默认同步输出 `128K`，后台长解码最高 1M）与可用范围（AI Studio Free/Paid、Gemini 应用、Workspace、Antigravity、GitHub Copilot GA 及 Gemini platform 部分地区认证企业客户），在 OpenAI 英文主公告直接确认 **GPT-Live-1.2 Quip**，在 `docs.github.com/en/copilot/reference/ai-models/supported-models` 退役表与 GitHub 12/18 更新日志双重确认 **Kimi K3** 与 **MAI-Code-1.1-Flash** 退役，核实截至 2026-12-18 晚间 UTC 官方 `kimi.com/code/docs/kimi-code/models.html` 与 `platform.kimi.ai/docs/models.md` 仍将 `k3`/`k3-256k` 标为即将下线并保留 `kimi-k3`，并实时捕获刚发布的 **`claude-agent-sdk-python` `v0.2.200`**（2026-12-18 21:18 UTC）。最新 `gh` 复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型、语音、强化学习与生命科学模型** — **Google DeepMind Gemini Helium（`gemini-helium`）**（`blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/`、`aistudio.google.com/docs/models/gemini-helium`、`deepmind.google/models/model-cards/gemini-helium/`、`docs.cloud.google.com/gemini/platform/models/gemini/helium`，2026-12-18 专有 API GA，接棒 `gemini-4-hydrogen`，标准价 `$1.50/$7.50`/百万、隐式缓存 `$0.075` 无显式缓存、Batch/Flex `$0.75/$3.75`、Priority `$2.70/$13.50`，1M 统一窗口［AI Studio/Gemini platform 单次默认 `65,536` vs 模型卡默认同步 `128K`］，5 档思考 `minimal`–`xhigh`，不支持 Live API/图像/音频生成；同步加入对比表）；**OpenAI GPT-Live-1.2 与 GPT-Live-1.2 Quip**（`openai.com/index/introducing-gpt-live-1-2/`、`developers.openai.com/api/docs/changelog`，2026-12-18 专有全双工视频+音频语音模型 GA，`v1/live/sessions` WebRTC 新增 10 款内置 API 音色，为 ChatGPT Plus/Pro/Business/Enterprise 默认模型，`Quip` 为 Free/Go 默认模型）；**Noetra（`Noetra-110B` 与 `Noetra-226B-A20B`）**（`noetra.co.jp/news/press/20261218_01/`、`frontia-ai.go.jp/`，🇯🇵 2026-12-18 日本经产省/NEDO FRONTia 首批大模型成果，申请审批制、非商用、仅限日本国内法人，非 OSI 开源且排除个人与海外机构）；**上海创智学院 Nex N3-266B-Base**（`huggingface.co/nex-agi/Nex-N3-266B-Base`、`arxiv.org/abs/2612.19608`、`sii-nex/Nex-N3-266B-Base`，🇨🇳 2026-12-08 HF Apache-2.0 权重，266B/13B 激活 1M 上下文 MoE 基座套件 + 500B+ 预训练数据与 Tiny-SFT，GitHub 仓库无顶层 `LICENSE`）；**Google DeepMind EmbeddingGemma for Biomedicine（`google/embeddinggemma-biomed`）**（`blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/`、`huggingface.co/google/embeddinggemma-biomed`、`Google-Health/embeddinggemma-biomed`，2026-12-17 ~740M 自动门控开放权重，非 OSI HAI-DEF 条款）；**阶跃星辰 StepAudio 3 系列**（`platform.stepfun.com/docs/zh/announcements/stepaudio-3-release`、`platform.stepfun.com/docs/zh/guides/models/audio`，🇨🇳 2026-12-18 专有托管 API GA，含 `stepaudio-3-realtime`/`-chat`/`-gen`/`-music`，Preview ID 12/31 失效，同步更新 `-tts` 与 `-asr`）；**Hugging Face SmolSwarm-9B**（`huggingface.co/HuggingFaceSwarms/SmolSwarm-9B`、`huggingface.co/blog/smolswarm`，2026-12-17 Apache-2.0 基于 `Qwen/Qwen3.5-9B` 的 9.4B 多智能体 SFT 模型，注明公开评测仅限数学、RL 初步阶段及早期 Hub 采纳）。
- **编程控制平面、智能体记忆、运行时、平台与基准** — **T3 Code**（`pingdotgg/t3code`、`t3.codes`，MIT，104K+ stars，稳定版 `v0.1.16` 2026-12-12 + 持续至 2026-12-18 的每日构建，开源跨平台本地编程智能体控制平面）；**aoci-code**（`aoci-spec/aoci-code`、`aoci.ai`，`v0.2.0` 2026-12-13，3.3K+ stars，Go 本地 9 工具 MCP 服务器 + CLI 维护 Git 版本化代码库/表结构索引，采用 **FSL-1.1-MIT** 非 OSI 源码可用许可、两年后转 MIT）；**AgentRun**（`Parcha-ai/agentrun`、`agentrun.ai`，Apache-2.0，1.4K+ stars，GitHub 仅含 `v0.1.0-beta.*` 预发布，叠加在既有智能体框架上的持久执行与控制平面层）；**Nuwax Agent OS**（`nuwax-ai/nuwax`、`gitee.com/nuwax/nuwax`，🇨🇳 Apache-2.0 `v3.3.0` 2026-12-16，GitHub 930★ + Gitee GVP，支持 Linux/macOS Docker Compose 自托管、Windows 即将推出）；**MiniMax Research Finance Last Exam（FLE）v1.0**（`minimax.io/blog/finance-last-exam`、`arxiv.org/abs/2612.10511`、`financelastexam.ai`、`MiniMax-AI/Finance-Last-Exam`，🇨🇳 MIT 开源 10 道 Harbor 任务、完整 28 题受控私有，厂商采用三大家外部评审团运行，M4 为内部预览检查点）；**Robot Daily Exam（RDE）**（`arxiv.org/abs/2612.15352`、`robot-daily-exam.com`、`tapeo-ai/robot-daily-exam`，🇨🇳 ⚠️ **未经验证** 早期 8★ MIT 仓库，第三方/GRScenes 资产为 CC BY-NC-SA 4.0 非商用）。

**~变更**

- **确认退役、延期、基准升级与平台动态** — 将 **GitHub Copilot**、**Kimi K3**、**MAI-Code-1.1-Flash** 及 **2026 AI 时间线**更新为已确认的 **2026-12-18** Copilot 退役过去时表述（`Kimi K3` → `Kimi K3.1 Pro`、`MAI-Code-1.1-Flash` → `MAI Code 2 Flash`，经 `blog.github.com` 与 `docs.github.com` 退役表双重核实），并补录 12/16–18 Copilot 更新（**Gemini Helium GA**、**GitHub Mobile 独立策略 GA**、**MCP Apps 公测**、GitHub MCP `list_code_quality_findings` 与 **AI Scan 抗量子密码迁移告警公测**）；更新 **Kimi K3** / **Kimi Code CLI** 表述，写明原定 2026-12-18 20:00 UTC+8 的 Kimi Code Plan 下线时点已过但晚间 UTC 官方文档仍标“即将下线”且 API 仍保留 `kimi-k3`（HF 开放权重不受影响）；更新 **Gemini 4 Hydrogen**（12/18 由 Helium 接棒但保持在线）与 **Gemini 3.8 Flash TTS / Flash-Lite TTS**（实时 `aistudio.google.com/docs/deprecations` 已将预览 TTS 关停日从 12/18 延期至 **2027-01-30**）；更新 **StepFun Step 5 Preview**（`step-5-preview` 2026-12-18 12:00 北京时间从 Step Plan 停服，按量 API 与开放权重不受影响；`step-router-v1` 定于 12/22 停服）；更新 **Artificial Analysis Intelligence Index** `v5.0.2` → **`v5.1`**（`FrontierPhysics` 取代 `CritPt v2 Hard Subset`、`AutomationBench-AA 1.5`、`GDP.pdf v1.1`、`Terminal-Bench-Science 0.1`）；更新 **Google Workspace Gemini Agent 与 Minis** 与 **Google Chat API**（12/18 Gemini Helium 推送与 Google Chat 专属 Agents 分区）、**Claude Code** 与 **Skills over MCP**（CLI `v2.1.353` MCP 服务器技能 GA；2027-02-16 Auto 模式服务端安全检查切换公告与最低版本要求）、**Claude Plugins API**（12/18 企业版 Project tags GA）、**Step Code**（文档 CLI `v0.2.1`，GitHub 仍无 Tag）、**MiniMax Code**（文档 CLI `0.8.8` 与桌面端 `v3.1.27` 对比 GitHub Tag `v0.8.5`）、**GuaDa AI**（`v1.0.12` → `v1.0.17`）及 **2026 AI 时间线**（补录经 `nmdoj.gov` 核实的 12/16 四州 AG 联邦诉讼与 12/17 Google.org & DeepMind 科研激活基金）。
- **稳定版 CLI / SDK / 框架版本锁定（2026-12-18，仅限 `prerelease=false`）** — 升级 **Claude Code** `v2.1.352` → **`v2.1.353`**、**Claude Agent SDK** TypeScript `v0.3.352` → **`v0.3.353`** 与 Python `v0.2.199` → **`v0.2.200`**、**GitHub Copilot CLI** `v1.0.128` → **`v1.0.129`**、**Microsoft Copilot SDK** `v2.0.15` → **`v2.0.16`**、**OpenHands** `v1.55.0` → **`v1.57.0`**（含 `v1.56.0` 单次预算上限）、**OpenCode** 编程 Agent 条目 `v2.6.3` → **`v2.6.4`**（与场景指南/对比表对齐）、**LangGraph** `1.3.4` → **`1.3.5`** 与 `prebuilt==1.2.0`（同步更新 **Deep Agents**，保留 `checkpoint==4.4.1`）、**CrewAI** `1.15.52` → **`1.15.53`**、**AG2** `v1.4.3` → **`v1.4.4`**（破坏性移除 `ag2[monty]` extra）、**Mastra** `@mastra/core@1.90.0` → **`@mastra/core@1.91.0`**、**OpenAI Agents SDK** `v0.27.0` → **`v0.28.0`**（不升格 `v1.0.0-alpha.7`）、**Microsoft Agent Framework** Python `1.28.0` → **`1.29.0`**、**LiveKit Agents** `1.9.5` → **`1.9.6`**（支持 `gemini-helium` 与 `gpt-6.3-astra`）、**Vercel AI SDK 7** `ai@7.1.14` → **`ai@7.1.15`** 以及 **n8n** `n8n@3.6.7` → **`n8n@3.6.8`**（不升格 `n8n@3.7.4`）。
- **暂缓 / 不升格预发布** — 未将任何预发布升格（`Codex rust-v0.180.0-alpha.7`、`LiteLLM v1.115.0-rc.2` / `v1.116.0-dev.1`、`OpenClaw v2026.12.18-beta.1`、`Hermes canary`、`Gemini CLI preview/nightly`、`Kimi Code canary`、`OpenAI Agents SDK v1.0.0-alpha.7`、`n8n@3.7.4`、`llama.cpp b13467`）。低于门槛、受阻或未核实线索继续暂缓：`ARC-AGI-3D`（`Tulirous/ARC-AGI-3D`，4★）、`V3sr/chonk.cpp`（10★）、AgentRun 未核实 X 帖（博客路径 404）、Kimi Code Plan 彻底下线确认（文档仍为将来时）、Physical Intelligence `π₁`（HTTP 429）、富士通 Kozuchi PHOTON（HTTP 404）、韩国主权 AI 出口计划（Reuters 401、缺 MSIT 一手公告）、Product Hunt 2026-12-18 镜像（HTTP 403）及未证实模型传闻（`Grok 4.8`、`Kimi Flash`、`GLM-5.5`）。

### 2026-12-18 (Desk audit) — OpenCode v2.6.4、Agenta 工作区、Qwen3-TTS 模式、对照表许可证与托管名称

**~变更**

- **场景指南** — 三处 OpenCode 条目现指向 [v2.6.4](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)（发布于 2026-12-18）。本地条目从 v2.6.3（2026-12-17）改为 v2.6.4（2026-12-18）；Rune 重写和 `plugin.use` 两句保留（[发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)）。评估与监控中的三处 Agenta 条目改为描述一个保留追踪和成本记录的开源团队工作区，因为该 README 不再描述提示演练场或评测运行（[README](https://github.com/agenta-ai/agenta)）。个人与效率场景的 Qwen3-TTS 注意改为：声音设计是单独的 VoiceDesign 检查点，而这个 CustomVoice 检查点本身同时支持流式与非流式生成（[模型卡](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **对比表** — Wren AI 的许可证单元格改为：core、sdk、skills、examples 与 root 为 Apache-2.0，docs 为 CC BY 4.0，AGPL-3.0 文本预留给未来模块（[LICENSE](https://github.com/Canner/WrenAI/blob/main/LICENSE)）。LobeChat 为 LobeHub Community License，商业分发衍生作品需要商业许可证（[LICENSE](https://github.com/lobehub/lobe-chat/blob/master/LICENSE)）。Gemini 3.8 Flash 的上下文改为 1M，因为模型页写明输入 token 上限为 1,048,576；最大输出仍为 64K，优惠价仍到 2026-12-31（[模型页](https://aistudio.google.com/docs/models/gemini-3.8-flash)）。FLUX 3.1 的接入方式去掉开放权重，只保留 API，因为文档描述的是 API，并且没有公布权重下载；Pro / Dev / Klein 的许可证单元格保留（[概览](https://docs.bfl.ai/flux_3_1/flux31_image_overview)、[博客](https://bfl.ai/blog/flux-3-1)）。视频行改为面向订阅者的 Kling 4.5 Preview，45s，完整版 4.5 尚未发布（[预览](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)）。LangGraph Platform 改为 LangSmith Agent Server，支持水平扩展，部署为托管云、混合或自托管（[概览](https://docs.langchain.com/langsmith/deploy-overview)）。Devin 的模型单元格写出 OpenAI、Claude、Gemini 与 SpaceXAI，价格单元格为 Free $0、Pro $20/month、Max $200/month、Teams $80/month 固定价（[定价](https://devin.ai/pricing)）。Groq 的专属 GPU 单元格改为裸金属，包括 NVIDIA Groq 3 LPX 与 Vera Rubin（[主页](https://groq.com/)）。Ollama 移动端一行已删除；官方安装仍只有 macOS、Linux 与 Windows（[下载](https://ollama.com/download)）。Azure AI Foundry Agent Service 更名为 Microsoft Foundry Agent Service（[概览](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)）。Vertex AI Agent Engine 更名为 Gemini platform Agent Runtime，模型接入为 Gemini（[扩缩](https://docs.cloud.google.com/gemini/platform/scale)）。
- **反推荐** — gpt-5 系列以及 o3 / o3-pro 的原因单元格改为：这些 ID 已于 2026-12-11 关闭，并列入 Past deprecations。o4-mini 已于 2026-10-23 关闭，列出的替代型号是 gpt-5.6-terra（[弃用表](https://developers.openai.com/api/docs/deprecations)）。Gemini 3.8 Flash 已于 2026-12-14 在大多数 Copilot 体验中弃用，该文建议改用 Hydrogen（[更新日志](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)）。Sora 的替代项改为带订阅者预览说明的 Kling 4.5 Preview；Sora 的关闭日期保留。Vanna 的归档日仍是 2026-03-29，2026-12-18 的未解决 issue 为 226，社区续作仍是 asksql（[issues](https://github.com/vanna-ai/vanna/issues)、[asksql](https://pypi.org/project/asksql/)）。
- **保持不变** — Midjourney 的版本页没有打开，Gemini Spark 没有改名，没有采用 Cursor 的定价页，Seedance 2.5 没有改名。

### 2026-12-18 (AM) — 晨间更新：小米 MiMo-V2.6 与 MiMoCode、Claude Sheets / Whiteboards / Motion / Data 认证查询、Inkling Interaction、Perplexity for Engineering、Relic-Y2K-20B-Chat、Microsoft Agensh、MS-Agent、InternLM Sage-Evolve-35B、腾讯 LIVoice-Simul-4B、METR 可监控性研究、日本 AISI 安全评估指南 v1.20、AA Index v5.0.2 与 ATLAS-Finance-AA、WorldAtlas、MARBLE、QueryPie AI Gateway、SuperNori、Google Cloud Agentic Architect 认证、Kyboro（PR #172）、MCP/ADK/LiteLLM 安全锁定及 Copilot Kimi K3 / OpenAI 微调纠偏 (en/zh/ja)

目录在每种语言中从 1,619 条增至 1,653 条（跨基础模型、多模态 AI、框架、Agent IDE、Agent 安全、本地 LLM 运行时、LLM 网关、Agent 强化学习、文档 AI、编程 Agent、具身智能、基准测试、桌面操控、语音 Agent、个人 Agent、数据/分析 Agent、AI 研究工具与学习资源共 +34 条，并在基础大模型下新增 **Xiaomi (MiMo)** 与 **General Reasoning** 2 个三级小节），同步更新 25+ 项既有条目、安全与稳定版版本锁定、2 项关键事实纠偏（**GitHub Copilot 12/14 仅 5 模型退役及 Kimi K3 时间线**与 **OpenAI 12/15 自助微调 API 下线改为过去时**）、**2026 AI 时间线**（含经 `cohenmilstein.com` 核实的 *Newsweek LLC v. OpenAI* 拟议集体诉讼）及三语更新日志。四位 Stage 1 侦察全部成功；Stage 2 按 `check_links.py` 逻辑复验全部候选链接、确认 `modelcontextprotocol/servers` `v2.9.0` 精确 GHSA 编号、直接检查 `EvoInf-EvoInfer` 与 `web-casa/divemakeup` `LICENSE` 原文、核查 `cursor.com/changelog`（最新 12/7）与 `docs.x.ai/developers/models`（旗舰仍为 `grok-4.7`，无 Grok 4.8）、补录 Ai2 12/17 Molmo 3 vLLM 插件博客，并确认 `Seedance 2.6` / `Seed3D 3.0` / `Doubao-Seed-2.2-Turbo` 均已收录未重复添加。以严格 EN/ZH-CN/JA 三语同步手动收录开放 PR **#172**（**Kyboro**，致谢 `@kyboro`），标注 `⚠️ 未经验证` 并仅保留官网可核实事实；实时 GitHub 复核确认开放 Issue 0 个。

**+新增**

- **基础模型、多模态、语音与强化学习** — **小米 MiMo-V2.6（Pro / Flash / Pro-UltraSpeed）**（`mimo.xiaomi.com/mimo-v2-6/article`、`huggingface.co/XiaomiMiMo`，🇨🇳 2026-09-22 MIT 开放权重全模态系列：Pro-RL ~1.02T、Flash-RL ~310.8B、托管 `Pro-UltraSpeed`，1M 上下文）；**Relic-Y2K-20B-Chat**（`gr.inc/releases/relic`、`huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat`，2026-12-17 Apache-2.0 ~20.36B 时间点对话模型，严格基于 2000 年前数据预训练）；**Claude Motion**（`claude.com/changelog/claude-motion-is-now-generally-available`，2026-12-17 仅面向 Team/Enterprise 的专有动态图形与视觉动画 GA）；**Inkling Interaction**（`thinkingmachines.ai/news/inkling-interaction/`，2026-12-17 Thinking Machines Lab 约 410B 总 / 11.6B 激活实时交互语音/多模态模型限量公开预览，无开放权重）；**腾讯 LIVoice-Simul-4B**（`huggingface.co/tencent/LIVoice-Simul-4B`，🇨🇳 2026-12-16 Apache-2.0 自动门控 0.6B/4B 流式同声语音翻译模型，`arXiv:2612.26159`）；**InternLM Sage-Evolve-35B（Sage Evolve 1.0）**（`huggingface.co/internlm/Sage-Evolve-35B`，🇨🇳 2026-12-15 MIT 35B MoE［3B 激活］双闭环自进化后训练框架与模型，`arXiv:2612.24800`，HF 下载 14.8K+）；**AgentTool RL**（`arxiv.org/abs/2612.27998`，2026-12-17 将参数记忆检索作为按需工具的医学问答强化学习后训练方法）；**Fi-1-Preview（擎羽科技 FEAGINE）**（`feagine.com/api-access`，🇨🇳 ⚠️ **未经验证** 申请制专有 36B 具身视觉语言模型 API，无开放权重）。
- **框架、IDE、网关、运行时、文档/数据与编程智能体** — **Microsoft Agensh**（`microsoft/Agensh`，MIT `v1.5`，2026-12-15，1.3K+ stars，可扩展至 1,024 智能体的自组织多智能体框架，`arXiv:2609.26781`）；**MS-Agent（魔搭）**（`modelscope/ms-agent`，🇨🇳 Apache-2.0 `v1.7.0`，4.4K+ stars，模块化智能体与多智能体工作流框架）；**Claude Whiteboards**（`claude.com/changelog/claude-whiteboards-is-now-generally-available`，2026-12-17 GA 协作可视化白板画布）；**Claude Sheets**（`claude.com/changelog/claude-sheets-is-generally-available`，2026-12-17 GA Claude 内置原生电子表格能力）；**Claude Data — 认证查询与实时共享**（`claude.com/changelog/claude-data-certified-queries-live-sharing-ga`，2026-12-17 GA Claude Data 受管数据分析能力）；**QueryPie AI Gateway（MCP Gateway）**（`querypie.com/en/aip/mcp-gateway`，2026-12-11 GA 商用企业级 MCP 与 LLM 网关，支持 Smart Edge Tunneling、RBAC、审计与 DLP）；**EvoInf（`EvoKernel` / `EvoInfer` / `EvoEngine`）**（`infinigence/EvoInf-EvoKernel`、`EvoInf-EvoInfer`、`EvoInf-EvoEngine`，🇨🇳 ⚠️ **未经验证** 面向 GPU 算子优化、vLLM/SGLang 推理插件［`EvoInfer` `LICENSE` 为完整 Apache-2.0 原文但 GitHub 识别为 `NOASSERTION`］与定制推理引擎生成［`arXiv:2611.37129`］的智能体 AI 基础设施三件套）；**MiMoCode**（`XiaomiMiMo/MiMo-Code`，🇨🇳 MIT `v0.1.18`，13.8K+ stars，终端编程智能体 CLI 与桌面引擎）；**Perplexity for Engineering**（`perplexity.ai/hub/solutions/engineering`，2026-12-17 专有编程智能体，基于 Code Mode 框架跨本地开发箱、远程主机与云端运行）；**Kyboro**（`kyboro.com/`，PR **#172** 社区收录致谢 `@kyboro`，⚠️ **未经验证** 专有跨平台桌面编程智能体 + 需加载未打包 Chrome 扩展 + OpenAI 兼容 API，注明 Windows 未签名/macOS 未公证安装包并剔除未核实营销宣称）。
- **安全、基准测试、桌面操控、个人智能体、科研与学习资源** — **METR《衡量 AI 隐瞒与检测偏离任务行为的能力》**（`metr.org/blog/2026-12-15-monitorability/`、`arXiv:2612.25063`，2026-12-15 可监控性研究）；**日本 AISI《AI 安全评估视角指南 v1.20》**（`aisi.go.jp/output/output_information/260707/`，🇯🇵 2026-07-07 官方政府指南，面向自主 AI 智能体新增“观测与控制”评估视角）；**Artificial Analysis Intelligence Index v5.0.2**（`artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`，2026 年 10 月 / `v5.0.2` 聚合 9 项评测的前沿综合指数）；**ATLAS-Finance-AA**（`artificialanalysis.ai/evaluations/atlas-finance-aa`，2026 年 12 月金融智能体基准）；**WorldAtlas**（`OpenEnvision/WorldAtlas`，MIT，172★，`arXiv:2612.29238`，世界模型空间基准）；**MARBLE**（`eth-medical-ai-lab/marble`，MIT，NeurIPS 2026 E&D 苏黎世联邦理工多模态空间状态抽象与长程状态转移推理基准，`arXiv:2506.22992`）；**Open Skydive（Valen Team）**（`Valen-Team/open-skydive` + `Valen-CUA-Preview`，🇨🇳 ⚠️ **未经验证** Apache-2.0 `v0.6.1`，341★，开源桌面操控）；**Dive Makeup**（`web-casa/divemakeup`，⚠️ **未经验证** `v0.4.2`，326★，`LICENSE` 为省去附录的第 1–9 条精简版 Apache-2.0 文本致 GitHub 报告 `NOASSERTION`）；**SuperNori（Nori 家庭中枢 AI 智能体）**（`heynori.com/`，因 `supernori.heynori.com` 返回 HTTP 403 采用可达规范官网链接）；**PiBot**（`pibotspace/PiBot`，🇨🇳 ⚠️ **未经验证** Apache-2.0 `v0.3.0`，1K+ stars）；**Hob**（`FFatTiger/hob`，🇨🇳 MIT `v1.30.0`，143★）；**Lean4Human（The Omega Institute）**（`lean4human.org` + `the-omega-institute/trureturing`，🇨🇳 ⚠️ **未经验证** 24/7 全天候自主 Lean 形式化验证研究系统；`trureturing` 为 Apache-2.0，其余子仓无许可）；***What Do Additional Agents Buy?***（`arXiv:2612.28759`）、***acumen***（`arXiv:2612.27552`）、***From Assistants to Coworkers***（`arXiv:2612.27320`）；**Google Cloud — Professional Agentic Architect 认证**（`blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect/`，2026-11-11 官方认证）。

**~变更**

- **关键事实纠偏与状态更新** — 依据 GitHub 12/15 官方更新日志（`blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/`）修正 **GitHub Copilot**（同步修正正文条目与 **2026 AI 时间线** `2026-12-14` 行）：12 月 14 日仅 **5 款**模型正式退役（`Claude Fable 5`、`Claude Haiku 4.5`［年付个人版除外］、`Gemini 3.8 Flash`、`Gemini 4 Argon`、`Grok 4.6`），而 **Kimi K3** 维持 GA 并计划于 2026-12-18 退役（因本次核查早于 UTC 12:00，Kimi Code Plan 20:00 UTC+8 与 Copilot 12/18 下线均维持**将来时**）；将 **GPT-5** 自助微调 API 表述由将来时修正为**过去时**（已于 **2026 年 12 月 15 日**停服，既有微调模型 ID 在基座退役前仍可推理）；更新 **Gemini 3.8 Flash TTS / Flash-Lite TTS**（`gemini-3.1-flash-tts-preview`、`gemini-2.5-flash-preview-tts`、`gemini-2.5-pro-preview-tts` 计划于 `2026-12-18` 下线，实时 `aistudio.google.com/docs/deprecations` 仍列 Preview）与 **Gemini 3.8 Live / Live Extended Thinking**（指向 `gemini-live-1`，暂未公布下线日期）；更新 **MiniMax M4**（12/16 Fireworks AI 无服务器托管上线，保留开放权重未发布提示）、**Molmo3-8B**（12/17 Ai2 vLLM 分割与指向插件博客）、**MolmoWeb2**（`allenai/molmoweb2_2B` 权重）、**NEC cotomi Agent**（12/14 AIOC 上线，内部约 200 名 AI 员工）、**OpenBot**（`2.8K+` → `16K+ stars`，`v1.2.25`）及 **2026 AI 时间线**（12/17 经 `cohenmilstein.com` 核实的 *Newsweek LLC v. OpenAI* 拟议集体诉讼及 12/17–18 关键里程碑）。
- **安全版本锁定与稳定版 CLI / SDK / 框架升级** — 优先更新安全版本：**MCP Reference Servers** → **`v2.9.0`**（`@modelcontextprotocol/server-filesystem@2.5.0` `GHSA-rppc-7pwm-qf4p`、`mcp-server-git==2026.12.18` `GHSA-3vc8-qc33-7g2j`）、**Google ADK** → **`v2.17.1`**（2.x 功能版）+ **`v1.40.0`**（1.x 安全加固，覆盖全部 3 处 ADK 条目）以及 **LiteLLM** → **`v1.114.1`**（MCP OAuth 与 OpenAPI 重定向安全加固；暂不升格 `v1.115.0-rc.2` 且不回退至 `v1.113.7`）。升级稳定版：**Codex CLI** → **`rust-v0.179.0`**（移除陈旧 `0.179.0-alpha.*` 注记；`rust-v0.180.0-alpha.5` 保留预发布）、**OpenHands** → **`v1.55.0`**、**OpenClaw** → **`v2026.12.15`**（正式版取代 `beta.3`；`v2026.12.18-beta.1` 保留预发布；`extended-stable` 维持 `v2026.11.33`）、**Mastra** → **`@mastra/core@1.90.0`**、**Ollama** → **`v0.40.24`**（支持 `MolmoWeb2` 2B–27B 与 `Clef 2` Win/Linux）、**MCP TypeScript SDK** → **`v2.6.0`**、**ACP** → **`schema-v1.39.0`**（`v2.0.0-beta.8` 保持预发布标注）、**Hermes Agent** → **`v1.0.7`**、**n8n** → **`n8n@3.6.7`**、**AG2** → **`v1.4.3`**、**Vercel AI SDK 7** → **`ai@7.1.14`**、**Playwright MCP** → **`v0.0.88`**、**TaroBird** → **`v1.11.5`**（移动端维持 `v1.11.4`）、**Step Code** 桌面端 → **`v1.0.6`**，并更新 **DeepSeek Harness**（`dsh-v0.3.0-rc.4`）与 **GitHub Copilot CLI/SDK**（`v1.0.129-5` / `v2.0.16-preview.5`，稳定版维持 `v1.0.128` / `v2.0.15` + 用量指标 API `last_known_app_version`）预发布提示。
- **暂缓 / 不升格预发布** — 未将任何预发布升格（`Codex rust-v0.180.0-alpha.5`、`OpenClaw v2026.12.18-beta.1`、`LiteLLM v1.115.0-rc.2`、`Copilot CLI v1.0.129-5`、`Copilot SDK v2.0.16-preview.5`、`Gemini CLI v0.75.0-preview.1` / `v0.76.0-nightly.20261218`、`ACP schema-v2.0.0-beta.8`、`DeepSeek Harness dsh-v0.3.0-rc.4`、`Hermes canary`、`Kimi Code canary`）。低于自然入选门槛的非 PR 线索继续观望（**VibeBoss** 48★、**Video2Agent** 17★、**Fisher-R1** 17★ 无许可、**SigNoz/observability-mcp-bench** 12★、**OneLineAuth/orgauth** 1★、**we1005/zhihu-mcp** 5★ 无许可、**baiz-tech/quant** 0★、**COOK-E / PEAR-Go / Recurva**），受限/仅媒体报道/未核实线索继续暂缓（**Physical Intelligence π₁** HTTP 429、**富士通 Kozuchi PHOTON / Physical OS V1.0** HTTP 429、**Meta Muse Messenger/以色列**、**Kimi App 移除 K3 / Kimi Flash / K3.2 / K3.5 / K4**、**DexRUA**、**AgentScope 2.0**、**Trae Kuka-T**、**华为 CANNBot**、**Concept**、**Letta Swarm Harnesses**、**IBM Granite Switch 4.1.2 / ICE MCP / Esri ArcGIS MCP / Panzura Nexus MCP / Cadence ChipStack / Naver Bird**、**Grok 4.8**、**GLM-5.3 重启**）。

### 2026-12-17 (PM) — 晚间更新：Mistral 5 Flash 与 Nano、Meta Muse Realtime Voice、Claude Conjectures / 语音模式 / Quick Write / Live Translate / Smart Reports MCP / EFS ZDR、Mistral Studio Workflows GA、Replit 收购 Cline 与 OpenAI Daybreak 抢先体验、Databricks Unity Ontology 与 Ontology Manager GA、GitHub Copilot Xcode 27.3 GA 与云端 dotfiles、Perplexity Hydra 1 Flash、LiveBench 2.0、Mac 版 Gemini 免费桌面操控、GenericAgent、AnyDive、Relax、魔搭 Agent Hub、Google Workspace AI 工具补充条款及 CLI/SDK 稳定版锁定 (en/zh/ja)

目录在每种语言中从 1,594 条增至 1,619 条（跨基础模型、协议、框架、Agent 安全、Agent 强化学习、提示词技能、基准测试、桌面操控、语音 Agent、移动 Agent、企业平台、工作流自动化、SecOps、生命科学、AI 研究工具、学习资源与中国生态共 +25 条，突破 1,600+ 里程碑），同步更新 20 项既有条目与稳定版本锁定、在对比表语音与音频模型新增 1 行（**Meta Muse Realtime Voice**）、修正对比表/场景指南中的 OpenCode 与 Cline 信息、新增/更新 6 条 **2026 AI 时间线**（含美国 **TRACE 法案 H.R. 11301** 已提出/未立法及 **Kimi K3** 计划 12/18 托管下线）及三语更新日志。四位 Stage 1 侦察全部完成；Stage 2 完成 14 个核心仓库认证 GitHub API 补查及 Cursor/Devin/Factory/JetBrains 更新日志、`blog.github.com` 规范链接（捕获 `github.blog` Xcode GA 404 并核实 12/17 Copilot 云端 dotfiles）、`workspace.google.com/terms/ai-tools/`（Google MCP 强制条款）、`n8n` `LICENSE.md`、HF 模型卡与 `govinfo.gov`/OIF 一手来源直接核验。实时复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型、语音与强化学习后训练** — **Mistral 5 Flash（`mistral-5-flash`、`NemoChonk-Flash-422B-A24B-Preview`）**与 **Mistral 5 Nano（`mistral-5-nano`、`NemoChonk-Nano-95B-A7B-Preview`）**（`docs.mistral.ai/models/mistral-5-flash`、`mistral-5-nano`、`mistral.ai/news/mistral-5/`，2026-12-17 公开预览开放权重，与 NVIDIA Nemotron Coalition 联合预训练；文档精确参数 **422.1B 总 / 24.1B 激活** 与 **95.2B 总 / 6.7B 激活**、1M 上下文、256K 输出，预览 API `$0.21/$0.025/$0.60` 与 `$0.105/$0.0125/$0.30`/百万，非 OSI **Mistral Ecosystem Open-Weight 5 License** 对 MaaS 或年营收超 10 亿美元机构需另行签约）；**Meta Muse Realtime Voice（`muse-realtime-voice-1.0`）**（`dev.meta.ai/docs/muse-realtime-voice`、`research.meta.ai/blog/muse-realtime-voice`，2026-12-17 Meta Model API 专有托管 GA，无开放权重，会话时长 `$0.02/分钟` + 委派推理 token，11 语种、200+ 音色、60 分钟上限，支持 LiveKit/Pipecat 中继；Meta 报告 AA Speech-to-Speech Index 87 / `$1.41/小时`）；**Anthropic Claude 语音模式、Quick Write（Beta）与 Live Translate（Beta）**（`claude.com/resources/articles/talk-instead-of-type`、`claude.com/changelog/dictate-with-quick-write`，2026-12-17 专有语音模式任务执行 GA［50 语种］、Quick Write 跨应用桌面听写 Beta［60 语种，macOS/Windows/Linux］与 Live Translate 移动端互译 Beta［50 语种］）；**Perplexity Hydra 1 Flash 与 Hydra Harness**（`huggingface.co/perplexity-ai/hydra-1-flash`、`github.com/perplexityai/hydra`，2026-12-16 MIT 开放权重 321B MoE［激活 8/288］，基于 `GLM-5.3-Flash` 异步多智能体 RL 后训练 + Apache-2.0 Rust Harness）；**Relax（`redai-studio/Relax`）**（🇨🇳 Apache-2.0 `v0.2.1` `arXiv:2604.11554`，小红书 AI Infra 基于 Ray Serve 的全模态异步 RL 后训练引擎）。
- **协议、安全、SecOps、企业平台、工作流与科研** — **Claude Smart Reports MCP（Beta）**（`claude.com/changelog/smart-reports-mcp`，2026-12-17 Claude Enterprise 默认关闭的用量分析 MCP）；**Google Workspace AI 工具补充条款（Google MCP 强制规范）**（`workspace.google.com/terms/ai-tools/`，2026-11-24 修订，要求访问 Workspace API 的 AI Agent/Harness 必须经 Google MCP 接入，技术信息存储上限 30 天且禁止训练/蒸馏）；**Anthropic 平台级企业前沿护栏（EFS）+ 零数据留存（ZDR）（公测）**（`claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards`，2026-12-17 公测，覆盖 Claude Platform/AWS/Bedrock/Google Cloud，Microsoft Foundry 即将支持）；**AI-IAM（`huizhi-ai/AI-IAM`）**（🇨🇳 ⚠️ **未经验证** 1 日新仓 MIT `v0.2.0` Java/Spring Boot/APISIX 多租户 IAM 与可审计 MCP 网关）；**ETH Zurich、METR 与 Cedar Research —《AI 智能体实现大规模个人画像》**（`arXiv:2612.02638`，2026-12-01 实证 OSINT 隐私研究，成本较私家侦探低 18 倍）；**Replit Cloud Agents 安全扫描（OpenAI Daybreak Trusted Access）**（`replit.com/blog/openai-daybreak-early-access`，2026-12-17 抢先体验/候补名单，含 BYOC 与 Map/Hunt/Triage/Prove/Fix 漏洞验证）；**ServiceNow Apriel Agent Preview（`ServiceNow-AI/Apriel-Agent-26B-A4B-Preview`）**（11/16 MIT 开放权重 / 12/15 `arXiv:2612.25636`，基于 Gemma 4 26B-A4B）；**NTT Docomo Business × ExaWizards — Closed AI Agent**（`ntt.com`，🇯🇵 2026-08-17 GA 主权闭域企业智能体托管服务）；**Mistral Studio Workflows**（`docs.mistral.ai/resources/release-notes/workflows-ga`，2026-12-17 GA，2027 年 2 月起自助用量计入 Vibe 预算）；**Claude Conjectures**（`anthropic.com/conjectures`、`conjectures.claude.com/grant-terms`，2026-12-17 生物学猜想目录 + 最高 1 亿美元滚动资助，单个项目 `$120K` 现金 + `$100K` 额度，非模型发布）。
- **框架、技能、基准、桌面操控、移动、研究、学习与中国生态** — **GenericAgent（`lsdefine/GenericAgent`）**（🇨🇳 MIT 14.5K+ stars `arXiv:2604.17091`，约 3K 行核心自进化本地系统/浏览器/ADB 智能体框架并沉淀 Skills）；**Gemini Skills（`google-gemini/gemini-skills`）**（Apache-2.0，5.8K+ stars；README 明确声明非 Google 官方支持产品）；**LiveBench 2.0（`LiveBench/LiveBench`）**（`livebench.ai`，2026-12-16 Apache-2.0 评测框架/沙箱/评分器，1.3K+ stars，计分题集私有防污染）；**Google Gemini Mac 版应用 — 免费桌面操控与原生 Apple 应用集成**（`gemini.google/us/release-notes/?hl=en`，2026-12-15 在美/印/日/韩向免费用户推送独立虚拟显示器操控）；**AnyDive（`jd-opensource/AnyDive`）**（🇨🇳 ⚠️ **未经验证** 2026-12-17 京东探索研究院预览版 Apache-2.0 `v0.1.0-preview.2` 语音 CUA+RUA 框架）；**DeftHand（`Joker-x-dev/DeftHand`）**（🇨🇳 ⚠️ **未经验证** 达 114★ 后自暂缓转正，5 日单维护者 GPL-3.0 Android 智能体 `v1.0.0-beta.1`）；**PaperDraw（`xzx34/PaperDraw`）**（🇨🇳 ⚠️ **未经验证** 1 日新仓 Apache-2.0 面向 Claude Code/Codex 的多模型 LaTeX 图表绘制框架）；**Datawhale — How-Agentic（`datawhalechina/how-agentic`）**（🇨🇳 **CC BY-NC-SA 4.0** 非商用，1.8K+ stars 中文/双语《从零开始设计智能体》手册）；**魔搭社区（ModelScope）**（`modelscope.cn/events/437/signup`，🇨🇳 2026-12-12 开发者大会与 Agent Hub，标明厂商报告指标）。

**~变更**

- **平台动态、并购、更名与计划下线** — 更新 **Cline**（`replit.com/news/replit-acquires-cline`、`cline.bot/announcement`，12/16 被 Replit 收购，维持 Apache-2.0 `v4.1.30`，托管账号停招、既有积分与 ClinePass 可用至 **2027-01-15**，未采信未核实收购价；同步更新编程 Agent、场景指南与注目项目）；更新 **Databricks Genie One** 与 **Databricks Genie + Agent Bricks**（2026-12-15/16 **Genie Ontology** 更名 **Unity Ontology**［Unity Catalog OSS + MCP］与 **Ontology Manager GA**）；更新 **GitHub Copilot**（12/16 **Apple Xcode 27.3 GA** 经 `blog.github.com` 核实，12/17 **云端 dotfiles** `.copilot` 同步；CLI 维持 `v1.0.128`）；为 **Kimi K3** 与 **Kimi Code CLI** 补充**将来时**托管计划下线通知（`k3`/`k3-256k` 计划于 **2026-12-18 20:00 UTC+8** 从 Kimi Code Plan 下线，HF 开放权重维持可用）；更新 **MiniMax M4**（12/11 分级发布开放受控 **MIM** 小范围内测 + 11/20 MiniMax Research 厂商自报密码分析博客，保留 M4 权重未发布提示）；更新 **Grok Build**（12/16 企业版 **Windows 云端智能体 VM**、声明式环境、HTTP Secrets、Project API、RBAC、Desktop `3.35`、Android `0.4.0` Beta）；为 **Gemini 应用 Agent（消费端）**补充 12/15 Mac 免费桌面操控交叉说明；修复对比表陈旧链接 `github.com/sst/opencode` → `github.com/anomalyco/opencode` 并更新场景指南 3 处 `v2.5.1` OpenCode 提示；在对比表语音与音频模型新增 **Meta Muse Realtime Voice**，并在 **2026 AI 时间线**中立记录 **TRACE 法案（H.R. 11301）**（12/9 提出、尚未立法；12/15 OIF 公开信反对）。
- **稳定版 CLI / SDK / 运行时 / 框架版本锁定** — 升级 **Claude Code** `v2.1.351` → **`v2.1.352`**（2026-12-17，`/code-review --stack`、按参数 MCP 拒绝/询问规则、受管 `pluginRedirects`、多仓库 `/diff` + 12/15 语音对话 Beta 与桌面端 SSH GA）、**Claude Agent SDK** TypeScript `v0.3.351` → **`v0.3.352`** 与 Python `v0.2.198` → **`v0.2.199`**（2026-12-17）、**OpenCode** `v2.6.0` → **`v2.6.3`**（2026-12-17）、**Qwen Code** `v0.30.5` → **`v0.30.6`**（含 `sdk-typescript-v0.1.57`，2026-12-17）、**Gemini CLI** `v0.74.0` → **`v0.74.1`**（2026-12-17）、**Vercel AI SDK 7** `ai@7.1.10` → **`ai@7.1.13`**（2026-12-17）、**goose** `v1.63.0` → **`v1.64.0`**（2026-12-17）、**LiveKit Agents** `1.9.4` → **`1.9.5`**（2026-12-17）、**Ollama** `v0.40.22` → **`v0.40.23`**（2026-12-14 稳定版，本地支持 `nemotron-3.5-decision` 与 `clef-2`）、**Pydantic AI** `v2.81.0` → **`v2.82.0`**（2026-12-16）、**Grok Bot** `1.11.3` → **`1.12.1`**（2026-12-16）、**n8n** `2.40.0` → **`n8n@3.6.6`**（2026-12-17，核验维持 Fair-code Sustainable Use License 1.0 + `.ee.` 企业许可）以及 **Nova Personal Agent（NearSide）** `v1.1.0` → **`v1.2.0`**（2026-12-16）。
- **暂缓 / 不升格预发布** — 未将各类预发布版升格（`Codex rust-v0.179.0-alpha.5.2` / `0.180.0-alpha.2`、`Copilot CLI v1.0.129-3`、`Gemini CLI v0.75.0-preview.1` / nightly、`OpenClaw v2026.12.15-beta.3`、`Hermes canary`、`Kimi Code canary`、`LiteLLM v1.115.0-rc.1`），且未将 **LiteLLM** `v1.114.0` 回退至维护分支 `v1.113.6`。边缘/受阻/二手/低于门槛线索继续暂缓：**OpenWaka**（3 日新仓非 OSI 自定义许可）、**Goldbach Research**（纯 JS 站点、未核实社区数学证明说法）、**open_solved_jepa**（未发布传闻的第三方非官方复现）、**Luban**（无论文且未披露机构）、**RedRSI-Serve**（101★ 简化 Apache-2.0 文本致 `NOASSERTION`）、**diagram-design-cn**（`gh api` 复查仍 98★）、**Physical Intelligence π₁**（HTTP 429）、**富士通 Kozuchi PHOTON / Physical OS V1.0**（HTTP 429）、**PayPal MCP Gateway**（SPA/404）、**SemiAnalysis InferenceX**（付费墙）、**美国跨党派州总检察长诉讼**（`.gov` 403）、**Meta Muse 企业版 2027 上半年计划**（仅媒体报道）、**OpenAI 硬件延期 / 监管提案 / Sottiaux 专访**（二手）、**Anthropic/Mercor 暂停合作**（二手）、**Box Claude MCP**（二手）、**siri-llm**（非智能体代理）、无许可 **Roll-JEPA** 及传闻（**Kimi Flash / K3.2 / GLM-5.5 / Seedance 3.0**）。

### 2026-12-17 (AM) — 晨间更新：Meta Muse Image 2 与 Video 2、腾讯混元图像 3.5、字节 Seedance 2.6、Microsoft/GitHub AHP、OpenAI/Cisco Shirudo、火山引擎 AgentKit 与 AI Trust、A10 AI 安全套件、AnySearch Code Search、地平线 HoloAgent-1、Opensky、Salesforce in Claude、Claude 移动端小组件、日本数字厅 DS-930、OpenAI 企业 AI 2027 报告、OpenCode v2.6.0 Rune 及 PR #171 / #170 收录 (en/zh/ja)

目录在每种语言中从 1,575 条增至 1,594 条（基础模型、多模态 AI、协议、Agent 安全、搜索 API、具身智能、桌面操控、移动 Agent、托管运行时、客服与销售 Agent 及学习资源共 +19 条），同步更新 15 项既有条目与稳定版本锁定、新增 3 条 **2026 AI 时间线**（含 **Google K-12 与 Family Link AI 搜索管控**）及三语更新日志。因 Scout A/B 触发供应商配额耗尽（HTTP 402），Stage 2 完成了面向 Anthropic、OpenAI、Google、Meta、AWS、40+ 核心仓库 GitHub Release、HN/Show HN、GitHub Trending 与 HF 热门/论文的一手补侦，新增核实 **Salesforce in Claude GA**、**插件 Claude 账号登录（Beta）**、**Claude Science 迁入统一端**、**OpenAI《企业 AI 2027》报告**、**AWS《Trust in Depth》**、**Opensky v0.8.0**（3.8K+ stars）、**OpenCode v2.6.0**（原生 Rust Rune 替代 Electron）及 12/16–17 多项 CLI/SDK 稳定版。以严格三语同步手动收录 PR **#171**（`Lusor`，致谢 `@jethlo`，纠正主仓许可为 `AGPL-3.0-only`、SDK/配套包为 `MIT`）与 PR **#170**（`Computer Use Mini`，致谢 `@joenayer`，依主理人宽松社区 PR 策略标注 `⚠️ 未经验证` 与 `MIT OR Apache-2.0` 双许可，并在维护报告中透明披露提交者 148 个外部 PR / 48 小时 111 个的 GTM Wave 铺货活动）；实时 GitHub 复核确认开放 Issue 0 个。

**+新增**

- **基础模型与多模态 AI** — **Meta Muse Image 2 与 Muse Video 2**（`research.meta.ai/blog/muse-video2-and-image2`、`dev.meta.ai/docs/muse-image`、`dev.meta.ai/docs/muse-video`，2026-12-15/16 登陆 Meta Model API、Muse Code 与 Muse 应用的专有托管 GA 模型，无开放权重；`muse-image-2.0` 经 `/v1/images/*` 支持最多 10 张参考图，`muse-video-2.0` 经异步 `POST /v1/videos` 生成 6 种画幅 4–30 秒 720p 有声视频并保留 30 天）；**腾讯混元图像 3.5（Hy Image 3.5）**（`hy.tencent.com/research/hy-image35` 与 `cloud.tencent.com/tokenhub/hy-image-v3.5`，🇨🇳 2026-12-17 专有托管 API，无开放权重；2K 输出、最多 5 参考图、Alpha 透明图、系列组图与视觉指代，厂商报 ¥0.20/2K 图）；**字节跳动 Seedance 2.6**（`seed.bytedance.com/en/seedance2_6`，🇨🇳 2026-12-16 FORCE 发布旗舰版与 Flash 版；托管 API 即将上线，方舟模型列表仍仅含 2.5 ID，无开放权重）。
- **协议、安全、搜索 API、托管与企业销售** — **Microsoft / GitHub Agent Host Protocol (AHP)**（`microsoft/agent-host-protocol`，MIT `v1.1.0`，520+ stars，面向独立智能体会话服务器的同步多客户端状态协议及 Rust crates）；**OpenAI & Cisco Shirudo**（`shirudo-dev/shirudo` 与 `openai.com/index/introducing-shirudo/`，BSD-2-Clause，2.8K+ stars，基于 eBPF 的 Linux 运行时安全平台，无需重启部署签名临时微补丁 `upatches`）；**火山引擎 AI Trust（AgentSentry 与 Jeddak AICC）**（`docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh` 与 `enable-confidential-model-inference`，🇨🇳 2026-12-16 FORCE 专有安全体系升级，含红黄绿分级治理、AgentSentry 数据流转追踪、敏感度/成本网关及国产算力 TEE/混淆推理）；**A10 Networks — A10 AI 安全套件**（`a10networks.co.jp`，🇯🇵 2026-12-16 日本商用 GA，含 AI Firewall、AI Gateway、AI Red Teaming 150+ 测试与 Thunder 1068/3368 硬件）；**AnySearch（Code Search）**（`anysearch.com/blog/40`，2026-12-16 升级专有搜索 API/MCP/Skills，新增 `code.doc`/`code.qa`/`code.snippet` 与 Two-hop Reading `read_id`，开发者认证赠 2,000 次/日免费搜索）；**火山引擎 AgentKit**（`docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh` 与 `sessions-overview?lang=en`，🇨🇳 2026-12-16 FORCE 升级，含 AgentKit Studio、Sessions、云端沙箱与模型/MCP 网关）；**Salesforce in Claude**（`claude.com/resources/articles/salesforce-in-claude`，2026-12-15 GA 销售插件，含 37 项销售技能及 Salesforce/Slack 连接器）。
- **具身智能、桌面操控、移动端与学习资源** — **地平线 HoloAgent-1**（`horizonrobotics.github.io/robot_lab/holoagent_1/` 与 `HorizonRobotics/HoloAgent`，🇨🇳 2026-12-16 导航/操作/异构多机调度 RUA 框架，440+ stars；HoloAgent-1 代码即将开源、尚无权重；整体 Apache-2.0 但含 FAST-LIVO2 GPL-2.0-only、`rpg_vikit-ros2` GPL-3.0 与 HOVSG 商用限制）；**Opensky**（`saadkamal/opensky`，MIT `v0.8.0` 2026-12-16，3.8K+ stars，跨 macOS/Windows/Linux 的 Skydive 替代方案，支持 Codex/Gemini Live/离线 Ollama+Whisper）；**Computer Use Mini**（`joenayer/computer-use-mini`，PR **#170** 社区收录致谢 `@joenayer`，⚠️ **未经验证** 10 天 ~5★ 仓库，`MIT OR Apache-2.0` 零 `unsafe` Rust MCP 服务器 `v0.10.27` + Chrome MV3 扩展）；**Lusor**（`lusor-ai/lusor`，PR **#171** 社区收录致谢 `@jethlo`，`v0.5.0` 12/17，256+ stars，主仓/CLI/本地 Harness 为 `AGPL-3.0-only`、`@lusor/sdk` 与配套包为 `MIT`，支持 Android `adb`/CDP 与 iOS WDA 及托管 MCP）；**Claude 移动端自定义小组件（Beta）**（`claude.com/resources/articles/make-widgets`，2026-12-14 Pro/Max/Ultra Beta，支持 iOS 26.4+ 与 Android 12+）；**日本数字厅《AI 驱动开发实践指南》（DS-930）**（`digital.go.jp`，🇯🇵 2026-12-17 初版标准指南）；**OpenAI《AI 使用正在加速，企业间差距亦在拉大》**（`openai.com/index/enterprise-ai-in-2027/`，2026-12-15 企业 AI 实证报告）。

**~变更**

- **平台更新与治理动态** — 更新 **Claude Science**（12/15 迁入统一 Claude 网页/桌面端并支持 Team/Enterprise 共享，独立应用 12/16 关闭）、**Claude Plugins API**（12/16 新增**使用 Claude 账号登录插件 Beta**）、**Meta Muse**（经 `about.fb.com` 补录 12/3 **$299 Muse Charm** 硬件，消解此前 `meta.com` 400 阻断）、**Doubao-Seed-2.2-Turbo**（在方舟 `model-list.md` 核实 **1,024K 上下文 / 256K 输出**与**音频输入理解**）、**AWS Continuum**（补充 12/16 **Trust in Depth** 四支柱架构博客），并在 **2026 AI 时间线**新增 **Google K-12 与 Family Link AI 搜索管控**（`blog.google`，12/16 依 FTC 协议；因 `ftc.gov` 404 未引用未核实的 10 亿美元罚金数字）。
- **稳定版 CLI / SDK / 桌面智能体版本锁定** — 升级 **OpenCode** `v2.5.1` → **`v2.6.0`**（2026-12-17，弃用 Electron 切换基于 Rune 的原生 Rust 桌面与网页端）、**Claude Code** `v2.1.350` → **`v2.1.351`** 及 **Claude Agent SDK** Python `v0.2.197` → **`v0.2.198`** / TS `v0.3.350` → **`v0.3.351`**（2026-12-16）、**OpenClaw** `v2026.12.13` → **`v2026.12.14`**（2026-12-17；预发布 → `v2026.12.15-beta.3`，保留 `extended-stable` `v2026.11.33`）、**Qwen Code** `v0.30.3` → **`v0.30.5`**（`sdk-typescript-v0.1.56`，2026-12-17，Web Shell PR 详情/合并与主动 Plan 模式）、**Hermes Agent** `v1.0.5` → **`v1.0.6`**（2026-12-16，修复中继模式移动端推送）、**Vercel AI SDK 7** `ai@7.1.9` → **`ai@7.1.10`**（2026-12-17）、**Freefall** `v0.2.0` → **`v0.3.0`**（2026-12-17，全双工语音与 Windows 安装包优化）、**DeskDive** `v0.2.0` → **`v0.3.0`**（2026-12-17，重构 HUD 与 macOS 14+ ScreenCaptureKit 多屏支持）以及 **TaroBird** `v1.11.1` → **`v1.11.2`**（2026-12-17）。
- **暂缓 / 跳过 / 不升格预发布** — 未将各类预发布版升格（`Codex rust-v0.179.0-alpha.5.1` / `0.180.0-alpha.2`、`Gemini CLI v0.76.0-nightly.*`、`Copilot CLI v1.0.129-2`、`Copilot SDK v2.0.16-preview.2`、`OpenClaw v2026.12.15-beta.3`、`LiteLLM v1.115.0-rc.1`），按信噪比跳过 **PayPay ChatGPT 插件**（`paypay.ne.jp`，单一商户消费优惠券插件）与 **阶跃 StepCanvas**（创作者额度申请计划），继续暂缓受阻/未核实线索：**Physical Intelligence π₁**（`pi.website/blog/pi1` 与 `pi1.pdf` HTTP 429，`openpi` 未发布）、**科大讯飞招采智能体平台 3.0**（仅微信公众号发布，`iflydigital.com` 无 3.0 文档）、**Dedalus Machines**（`docs.dedaluslabs.ai` TLS 证书错误、`/machines` 404）、**FTC 10 亿美元数字**（`ftc.gov` 404）、**Meta Muse 智能眼镜美区公测**（缺可达 Meta 一手页）、**多州总检察长诉讼宣誓证词**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**OmAI OttoPlex**（推广稿、3★ 无许可）、**Shoal**（`shoal.club` 不可达）、**Arden**（17★）及未发布传闻（Kimi Flash、GLM-5.5、Seedance 3.0）。

### 2026-12-16 (PM) — 晚间更新：Google Gemini Titanium 与 Fairwind Beacon、Gemini Live 1 与 Gemini Live Duplex 1、Claude for Microsoft 365（Outlook GA）、Adobe CX Enterprise（PAP）、Google Chat API 流式与会话、日本 NCO × OpenAI 备忘录、火山引擎 VeKnow、PixVerse V7、MOSS-Live 1.1、Step Code、HiDream API-World、OpenMausBot、TaroBird、Project N.E.K.O.、华为云 AgentArts、Hermes Agent v1.0.5 与 Hermes Mobile、CLI/SDK 版本锁定及 PR #169 收录 (en/zh/ja)

目录在每种语言中从 1,559 条增至 1,575 条（基础模型、多模态 AI、工具/API 集成、Agent 沙箱、安全、RAG/知识、编程 Agent、仿真与世界模型、语音 Agent、个人 Agent、企业平台与客服/营销 Agent 共 +16 条），同步更新 14 项既有条目与稳定版本锁定、**2026 AI 时间线**与三语更新日志。因 Scout A/B 触发供应商配额耗尽（HTTP 402），Stage 2 完成了面向官方博客/更新日志、44 个核心仓库 GitHub Release、HN/Show HN、GitHub Trending 与 HF 热门/论文的一手补侦，新增核实 **Google Gemini Live 1 与 Gemini Live Duplex 1**（`2026-12-16`）、**HiDream Video / API-World**（突破 200+ stars）、`hermesagent.com/mobile` 上线的官方 **Hermes Mobile**、**`InfiX-V1-preview`** MIT 对话检查点及 2026-12-16 多项 CLI/SDK 稳定版，并核查确认 **Sakana Namazu Small** 与 **Perplexity Agent API 浏览器工具**此前已收录未重复添加。依主理人批准的宽松社区 PR 策略，以严格三语同步手动收录 PR **#169**（`TestMu Embody`，致谢 `@SparshKesari`）并标注 `⚠️ 未经验证`、专有托管云与按分钟积分计费提示（并在维护报告中透明说明提交者 12/16 跨仓库发布行为）；实时 GitHub 复核确认开放 Issue 0 个。

**+新增**

- **基础模型、多模态与世界模型** — **Google Gemini Titanium**（`blog.google/.../gemini-titanium-frontier-cyber-defense/`，2026-12-16 经 **Fairwind Beacon** `deepmind.google/fairwind-program/` 审核受限开放的专有前沿网安模型，`$6/$30`/百万输入输出 token，Google 报告 SEC-bench Pro `92.2% pass@1`、SRE-Bench `99.2%`、ExploitBench PLUS `63.5%` Chrome ACE 及经 CodeMender 在 Chromium 发现竞品 `5×` / `140` 个此前未知漏洞）；**Google Gemini Live 1（`gemini-live-1`，GA）与 Gemini Live Duplex 1（`gemini-live-duplex-1`，`v1beta`）**（`blog.google/.../gemini-live-duplex-1/`，2026-12-16 覆盖 Free/Paid 层的实时音视频对话模型，隐式缓存 95% 折扣，支持 Live Interactions API WebRTC/WebSocket，Duplex 1 支持同步听、看 1 FPS 画面/屏幕、异步思考与说话，`gemini-4-live` 维持运行）；**PixVerse V7**（`pixverse.ai/zh/blog/pixverse-unveils-v7`，🇨🇳 2026-12-15 专有 OmniCore 视频模型，支持 60 秒原生音频测试版、0.1 秒级时间轴控制及厂商引用截至 12/15 的 AA 文生视频第 1 / 图生视频并列第 1）；**MOSS-Live 1.1**（`moss.cn/en/models/moss-live`，🇨🇳 2026-12-14 专有全双工实时音视频 API，新增 Always-On 待机与多说话人目标识别，`OpenMOSS/MOSS-Live` 仅文档/演示且无许可证）；**HiDream Video / API-World**（`HiDream-ai/API-World`，🇨🇳 2026-12-15 MIT `arXiv:2612.22396` Godot 4 编程智能体世界模型框架与 1,064 条评测序列 `API World Bench`，200+ stars）。
- **企业平台、客服智能体、RAG、工具集成、沙箱与安全** — **Claude for Microsoft 365**（`claude.com/resources/articles/claude-for-microsoft-365-enterprise`，2026-12-16 **Claude for Outlook 面向全部付费套餐 GA**，配套 Word 修订侧栏、PowerPoint 并行多页生成、Compliance API / OpenTelemetry / CMEK / Purview 管控及 Enterprise Admin Console Beta）；**Adobe CX Enterprise（个人智能体优化）**（`news.adobe.com/news/2026/12/adobe-unveils-new-tools`，2026-12-16 发布个人智能体优化、AEM Sites Optimizer 阻力诊断、自动技能生成及含 Meta Muse 的 **Personal Agent Protocol** 支持）；**Google Chat API（智能体消息流式输出与会话）**（`developers.google.com/workspace/chat/release-notes`，2026-12-11 API GA / 12 月 16 日 Workspace 推送，新增 `spaces.streamMessages` 与 1:1 话题会话）；**火山引擎知识引擎 VeKnow**（`docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh`，🇨🇳 2026-12-16 FORCE 专有 SaaS/私有化企业知识编译与管理平台）；**华为云 AgentArts**（`huaweicloud.com/intl/en-us/news/20260918131810473.html`，🇨🇳 2026-09-18 发布，已服务中国 100+ 组织，海外商用定档 2026-12-30、境外尚未 GA）；**日本 NCO × OpenAI 网络安全合作备忘录（MoC）**（`cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf`，🇯🇵 2026-12-15 双边政府与实验室非法律约束性网安合作备忘录）；**TestMu Embody**（`testmuai.com/embody/`，PR **#169** 社区收录并致谢 `@SparshKesari`，⚠️ **未经验证**：12/15 发布的厂商提交专有托管 Streamable HTTP MCP 真机设备云，按分钟积分计费且共享真机池可能排队，`LambdaTest/embody` 仅为 Apache-2.0 文档/技能仓）。
- **编程与个人智能体** — **Step Code**（`stepfun-ai/Step-Code`，🇨🇳 MIT 终端编程智能体 CLI `step`，1K+ stars，支持 `/goal`、`/cron`、MCP、Agent Skills 与 Claude Code 插件兼容，配套面向 Step 5 的专有 macOS/Windows Step Code 桌面端）；**OpenMausBot**（`milind-soni/OpenMausBot`，Apache-2.0 本地优先 Electron 聊天客户端，将本地 Claude Code / Codex / Grok CLI 封装为侧栏联系人，32K+ stars，`v0.1.209` 12/16）；**TaroBird**（`cloveric/tarobird`，⚠️ **未经验证** 年轻单维护者仓库、Windows 安装包未签名、Bot 非 OS 沙箱；AGPL-3.0 自托管类 IM 智能体开发环境 `v1.11.1` 12/16，跨 macOS/Windows/Linux/iOS/Android）；**Project N.E.K.O.（猫娘计划）**（`Project-N-E-K-O/N.E.K.O`，🇨🇳 Apache-2.0 3.3K+ star 全模态陪伴型智能体生态，曾于 WAIC 2026 经哔哩哔哩展示）。

**~变更**

- **平台更新与事实纠偏** — 将 **Hermes Agent** 由 `v1.0.4` 升级至 **`v1.0.5`**（2026-12-16，汇总 358 PR / 1,413 提交，新增 `hermes machines` 命名 SSH 主机设备），并依据 `hermesagent.com/mobile` 确认官方 **[Hermes Mobile](https://hermesagent.com/mobile)**（iOS App Store 与 Google Play）上线，消解此前暂缓线索；为 **NTT tsuzumi 2** 补充 **2026-12-15** 大阪府福祉部本地 GPU 行政复议 AI 智能体实证试点（`ntt.com`，数据零出网）；为 **豆包工作（Doubao Work）** 补充 FORCE **2026-12-16** CEO 披露数据（DAU 破 1,200 万、与飞书合计 ARR 超 65 亿元、2,000+ 企业接入 AI 同事，标明厂商披露）；更新 **InfiX-V1-base** 以反映 MIT 对话版 MXFP4 检查点 **[`InfiX-V1-preview`](https://huggingface.co/InfiX-ai/InfiX-V1-preview)**（2026-12-10），修正“仅基座检查点”的陈旧表述。
- **稳定版 CLI / SDK / 框架版本锁定** — 升级 **Claude Code** `v2.1.348` → **`v2.1.350`**（2026-12-16，承接 `v2.1.349` 可选 Beta MCP 事件订阅与内置 Claude Platform 文档检索插件）、**Claude Agent SDK** Python `v0.2.194` → **`v0.2.197`** 与 TypeScript `v0.3.348` → **`v0.3.350`**（2026-12-16）、**GitHub Copilot CLI** `v1.0.127` → **`v1.0.128`**（2026-12-16，Agent Plugins 1.1、GPT-6.3 Astra 音频附件；`v1.0.129-0` 预发布）与 **Microsoft Copilot SDK** `v2.0.14` → **`v2.0.15`**（`v2.0.16-preview.0` 预发布）、**OpenClaw** `v2026.12.12` → **`v2026.12.13`**（2026-12-16，162 次提交 / 121 PR；保留 `extended-stable` `v2026.11.33` 与预发布 `v2026.12.15-beta.2`）、**LangGraph** `1.3.3` → **`1.3.4`**（`checkpoint==4.4.1`，2026-12-16，同步更新 **Deep Agents**）、**Microsoft Agent Framework** Python `1.27.0` → **`1.28.0`**（2026-12-15，可选 A2A 托管包与 Responses API 搜索历史回放）、**LiteLLM** `v1.113.5` → **`v1.114.0`**（2026-12-16）、**LiveKit Agents** `1.9.3` → **`1.9.4`**（2026-12-16，可插拔自定义打断检测器与 Krisp VIVA 轮次预测）、**Vercel AI SDK 7** `ai@7.1.7` → **`ai@7.1.9`**（2026-12-16，保留 `streamText` 文本引用）以及 **Cline** `v4.1.28` → **`v4.1.30`**（2026-12-16）。
- **继续暂缓 / 不升格预发布** — 未将各类预发布版升格（`Codex rust-v0.180.0-alpha.2`、`Gemini CLI v0.75.0-preview.0` / `v0.76.0-nightly.*`、`Copilot CLI v1.0.129-0`、`Copilot SDK v2.0.16-preview.0`、`OpenClaw v2026.12.15-beta.2`、`Ollama v0.40.23-rc3`、`DeepSeek Harness dsh-v0.3.0-rc.3`），并继续暂缓受阻/未核实/非一手线索：**Meta Muse 智能眼镜美区公测与 Muse Charm**（`meta.com` HTTP 400）、**美国跨党派州总检察长前沿 AI 诉讼**（`riag.ri.gov` / `ag.ky.gov` HTTP 403、`doj.nh.gov` 不可达，无可通过链接检查的 `.gov` 公告）、**科大讯飞招采智能体平台 3.0**（仅微信公众号发布，`iflydigital.com` 未见 3.0 详情）、**字节 Seedance 2.6**（`seed.bytedance.com` 尚无正式文档与 API）、**火山引擎 AI Trust / AgentKit**（缺公开产品文档）、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**DeftHand**（91★ 低于门槛）、**TencentARC/JiT-World**（72★）、**ArcheOne-3D**（81★）、**OpenPhysics-Bench**（10★）与 **yazinsai/localgpt**（37★）。

### 2026-12-16 (AM) — 晨间更新：Google Gemini Decision 2、Meta Muse Spark Open、NVIDIA Nemotron 3.5 Decision 开放权重、字节 Force 大会新品（Doubao-Seed-2.2-Turbo、Seed-World 1.0、火山方舟 Managed Agents、豆包工作）、百度文心智能体平台停服、Anthropic 独立评估政策原则与 MHS、AIR Security AI Hulud、WSO2 Agent Manager、Freefall、DeskDive、OpenSauce、Valen-Decision-1.5、zword、Covex Neuron、Universal Brain、Termexo、SmartCall、AstrBot、TencentDB Agent Memory、Instinct、Copilot Kimi K3.1 Pro GA 及确认退役项 (en/zh/ja)

目录在每种语言中从 1,537 条增至 1,559 条（基础模型、协议、Agent 记忆、工具/API 集成、安全、本地运行时、编程 Agent、具身智能、仿真与世界模型、桌面操控、语音 Agent、个人 Agent、企业平台、托管运行时、AI 研究工具与中国生态共 +22 条），同步更新 14 项既有条目与稳定版本锁定，新增 1 条反推荐退役行（**百度文心智能体平台**将于 `2026-12-31` 停服），确认 **Google `gemini-4-argon`** 自动转路由与 **GitHub Copilot** 6 模型退役，并同步更新 **2026 AI 时间线**与三语更新日志。因 Scout A/B 触发供应商配额耗尽（HTTP 402），Stage 2 完成了面向官方发布、39 个核心仓库 GitHub Release、HN/Show HN、GitHub Trending 与 HF 热门/论文的一手补侦，新增核实 **Google Gemini Decision 2**（`2026-12-15` GA）、**Meta Muse Spark Open**（`816B/42B` 开放权重，Muse Model License）、**Anthropic 独立评估政策原则**、**DeskDive** 以及已落地的 `gemini-4-argon` / GitHub Copilot 退役状态。实时 GitHub 复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型、世界模型与托管运行时（补侦 + Force 大会）** — **Google Gemini Decision 2（`gemini-decision-2`）**（`aistudio.google.com/docs/models/gemini-decision-2`，2026-12-15 Google AI Studio GA / Gemini for business 公测，单次在 262,144 共享多模态 token 上评估最多 1,000 个结构化问题，输入 `$0.10`/百万 / 输出 `$0`，AA Decision Index 79 厂商引用）；**Meta Muse Spark Open**（`meta-models/Muse-Spark-Open-816B-A42B` 与 `-NVFP4`，2026-10-15 门控开放权重稀疏 MoE `816B/42B`、1M 上下文多模态，非 OSI **Muse Model License** 含署名、使用政策与 2,000 万美元 12 个月 MaaS 营收门槛）；**Doubao-Seed-2.2-Turbo（`doubao-seed-2-2-turbo-261215`）**（🇨🇳 2026-12-15/16 Force 火山方舟托管 GA，无开放权重）；**Doubao-Seed-World-1.0-Preview（`doubao-seed-world-1-0-preview-261215`）**（🇨🇳 2026-12-15/16 Force 实时音画同步交互世界模型 Preview/Beta）；**火山方舟 Managed Agents**（`docs.volcengine.com/docs/ark/overview?lang=zh`，🇨🇳 2026-12-16 Force 专有托管有状态智能体框架）；**豆包工作（Doubao Work）**（`doubao.com/work`，🇨🇳 字节深度集成飞书的生产力 Agent 与 12/16 企业定制工作台）；**Valen-Decision-1.5（`0.8B`–`27B`）**（`Valen-Team/Valen-Decision-1.5-9B`，🇨🇳 Apache-2.0 `arXiv:2612.19976` 系统一多模态决策模型家族与 `JevalKit`，成绩为论文报告）。
- **安全、协议、企业平台、具身智能与研究** — **Anthropic —《在前沿 AI 公司嵌入独立评估机构的政策原则》**（`anthropic.com/news/policy-principles-embedded-evaluators`，2026-12-15 面向 2027 年 IVO 监管立法的七项原则）；**AIR Security —《AI Hulud》**（`air.security/blog-posts/ai-hulud`，2026-12-10 披露跨 385 个仓库投毒配置文件、专攻编程智能体的蠕虫威胁报告）；**Anthropic Model Hardware Standard（MHS）**（`anthropic.com/news/model-hardware-standard-research-preview`，2026-08-27 与 HHMI Janelia 合作受限研究预览，用于 Agent 安全操控物理实验与制造设备）；**WSO2 Agent Manager**（`wso2/agent-manager`，Apache-2.0 GA 企业级 Agent 控制平面，基于 OpenChoreo 与 OpenTelemetry，`amp/v2026.11.0`）；**OpenSauce**（`robot-opensauce.github.io`，`arXiv:2612.17072` 与 `robot-opensauce.com` Skill Hub，解耦任务技能与环境 MCP；网站仓 Apache-2.0，论文称实验技能/MCP 为 MIT，独立框架代码仓尚未单独发布）；**Universal Brain Model（Meta FAIR）**（`facebookresearch/universal-brain`，`v0.1.1`，11.3 万小时 EEG/MEG/iEEG/fMRI/fNIRS 脑数据基础模型，MIT 代码 / **非商用 CC BY-NC 4.0 权重**）。
- **桌面操控、编程、记忆、工具、运行时、语音与个人智能体** — **Freefall**（`walidboulanouar/freefall`，MIT `v0.2.0` 2026-12-15 macOS 语音与屏幕 Skydive 替代方案，含 Windows/Linux 预览）；**DeskDive**（`lymvista/DeskDive`，⚠️ **未经验证** 12/15 新建单作者项目，**MIT OR Apache-2.0** 双许可 16.3 MB Rust 跨平台 Skydive 替代 `v0.2.0` + stdio MCP）；**zword**（`sai2fast/zword`，Apache-2.0 Rust 逆向工程引擎与原生 `zword-mcp` 服务器 `v0.2.3`，标注双用途安全提示）；**Covex Neuron**（`Covex-Code/covex-neuron`，Apache-2.0 vLLM/NKI AWS Trainium 推理引擎，单台 `trn2.48xlarge` 运行 Amazon Ergo 1.1T，性能数据标注初步）；**Termexo**（`gemron/Termexo`，MIT `v0.24.1` 多编程 Agent 本地终端工作台，支持无头 `termexo-server` 与本地 MCP 交接）；**SmartCall**（`gitee.com/gdzWork/SmartCall`，🇨🇳 Apache-2.0 `v2.1.1` Java 21 / Asterisk / LiveKit AI 呼叫中心框架）；**AstrBot**（`AstrBotDevs/AstrBot`，🇨🇳 **AGPL-3.0** 48K+ stars 多 IM 智能体助手与插件框架 `v4.30.5`）；**TencentDB Agent Memory**（`TencentCloud/TencentDB-Agent-Memory`，🇨🇳 31K+ stars 团队级记忆枢纽 `v2.0.4`，依据 `LICENSE` 为 **MIT**）；**Instinct**（`instinct.co`，专有消息与通话原生个人 AI 助手；略去未证实媒体估值与迁移说法）。

**~变更**

- **模型/平台升级与确认退役** — 将 **NVIDIA Nemotron 3.5 Decision** 由 12/1 GTC 路线图升级为 **2026-12-15 开放权重正式发布**（`8.49B`、128K、HF BF16/NVFP4，非 OSI `OpenMDW-1.1`）；为 **Meta Muse** 补充 **2026-12-15/16 印度 GA**（iOS 与 WhatsApp）；为 **GitHub Copilot** 与 **Kimi K3.1 Pro** 补充 **2026-12-15 Kimi K3.1 Pro GA**（Fireworks AI 托管、GitHub AI Credits 计费），并依据 GitHub Copilot 文档将 **2026-12-14** 6 款模型弃用转为**确认退役**；依据 `aistudio.google.com/docs/deprecations` 将 **Google `gemini-4-argon`** 转为**确认自 2026-12-15 自动路由至 `gemini-4-carbon`**；标注 **Meta Muse Ember 1.1** 12/8–15 免费促销已于 12/15 结束并补充 **Muse Spark 1.3** 历史开放权重注记；为 **AWS Kiro** 补充 **Lean 4** 形式化验证与 **MAESTRO** 多智能体证明框架；在 **Google《科学领域的 AI》** 条目并入 **2026-12-16 Gemini 4 Antigravity 科研案例**；在**反推荐表**与**时间线**记录 **百度文心智能体平台**（`2026-12-31` 停服）。
- **稳定版锁定与预发布指针** — 升级 **Codex CLI** `rust-v0.177.4` → **`rust-v0.178.0`**（2026-12-15，未配置模型默认 GPT-6.3 Astra、`/goal` + `/persistent` + `Tab` 转向、Windows 云端会话）、**Kimi Code CLI** `2.10.0` → **`2.10.1`** 与 **Desktop** `1.7.0` → **`1.7.1`**（2026-12-15）、**OpenViking** `v0.5.8` → **`v0.5.9`**（2026-12-14，CAS 条件写入与 L2 摘要 API）、**Vercel AI SDK 7** `ai@7.1.6` → **`ai@7.1.7`**（2026-12-15）、**千问办公（Qwen Work）** `v2.0.0` → **`v2.7.0`**（2026-12-16）与 **`open.qwenwork.cn`** 生态开放平台（2026-12-14），以及 **CowAgent** `v2.3.0` → **`v2.3.1`**（2026-12-16）；将 **DeepSeek Harness** 的显式预发布指针更新为 `dsh-v0.2.3-alpha.4` → **`dsh-v0.3.0-rc.3`**（2026-12-16，保持预发布定位）。
- **继续暂缓 / 不升格预发布** — 未将各类预发布版升格（`OpenClaw v2026.12.15-beta.2`、`Codex rust-v0.179.0-alpha.5` / `0.180.0-alpha.2`、`Gemini CLI v0.75.0-preview.0`、`Copilot CLI v1.0.128-2`、`Copilot SDK v2.0.15-preview.2`、`Kimi Code Desktop 1.8.0-canary.*`、`Ollama v0.40.23-rc2`），并继续暂缓受阻/低于门槛/未核实线索：**字节 Seedance 2.6**（API 未上线）、**富士通 Kozuchi PHOTON 35B A3B 与 Physical OS V1.0**（HTTP 429）、**Meta Muse 阿联酋/巴西**（缺官网新闻稿）、**Instinct 媒体融资与 RCS 说法**、**科大讯飞招采智能体平台 3.0**、**京东灵链**、**XXL-AI v2.0.0**（98★）、**CaibaoCT 9.0.0**（0★ `NOASSERTION`）、**Kimi K3.1 Flash / 智谱 GLM-5.4 权重**（传闻/未发）以及 **豆包手机助手下线公告**（缺官方原链）。

### 2026-12-15 (PM) — 晚间更新：Google Lyria 4 与 Flow Agent、`lyria-realtime-exp` 确认关停、Sakana Code 与 Fugu Max v2、GitHub Noodles 与 Copilot 批量更新、Fly.io Sprites 2、Modal Windows 沙箱、Apple 智能携千问中国上线、阿里 HappyOyster 1.5、混元 Hy3D 3.6 flash、可灵 4.5 Preview、OpenAI/Anthropic 安全报告、Google 科研与 ATLAS 2.0 报告、Grad、mattpocock/skills、OpenOCRv2、InSpatio-R2S2R、Linker LeRobot、QwenPaw-Data 2.0、OpenBiliClaw、Casvisor MCP、Sage-Decision-1.5 / Xing-VL2.0-Decision / Sage-Interaction、Gray Swan 奖励作弊基准、Param3DBench、qOntology、PR #167 收录与 PR #168 关闭 (en/zh/ja)

目录在每种语言中从 1,510 条增至 1,537 条（多模态 AI、编程 Agent、Agent IDE、工具/API 集成、沙箱、安全、微调、提示词技能、文档 OCR、具身智能、仿真与世界模型、基准测试、语音 Agent、个人 Agent、数据分析、学习资源与中国生态共 +27 条），同步更新 19 项既有条目与稳定版本锁定、音乐生成场景指南、2026 AI 时间线及三语更新日志。因 Scout A/B 触发模型配额耗尽（HTTP 402），Stage 2 完成了面向官方发布、GitHub Release、HN、GitHub Trending 与 HF Daily Papers 的一手补侦。以三语严格同步手动收录 PR **#167**（`Intangible MCP`，致谢 `@sqluy93`）并标注 `⚠️ 未经验证` 与付费门槛说明；依据 `CONTRIBUTING.md` 平行群发（两账号 24 小时内跨 6 个列表提交 7 个 PR）与三语同步规则礼貌拒绝并关闭 PR **#168**（`ClawHunt`，`@tinzbo`），当前开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **多模态、世界模型与编程/IDE 工作区** — **Google Lyria 4（`lyria-4`）**（`aistudio.google.com/docs/models/lyria-4`，2026-12-15 在 Gemini API `v1beta` 与 Google Flow Music GA，48 kHz 立体声完整歌曲约 45 秒–5 分钟、多轮与单轨分茎编辑、SynthID + C2PA，仅付费层每首/次 `$0.10`）；**Google Flow Creative Agent**（`blog.google/.../google-flow-agent-preview/`，2026-12-15 面向符合条件的 AI Ultra 用户在 `flow.google` 抢先体验，单线程生成编辑最长 60 秒多镜头音视频）；**可灵 Kling 4.5 Preview**（`kling.ai/blog/kling45preview-...`，🇨🇳 2026-12-14 会员与精选企业 API 预览，支持 MCP/CLI、45 秒单次生成、Draft/Precision 模式；略去未证实二手人民币单价）；**腾讯混元 Hy3D 3.6 flash**（`cloud.tencent.com/act/pro/hy3d-3.6`，🇨🇳 2026-12-15 TokenHub/LAP 托管快速 3D 生成 API GA，厂商自报 20 秒几何/60 秒纹理，无开放权重）；**阿里 HappyOyster 1.5（快乐生蚝 1.5）**（`happyoyster.cn`，🇨🇳 2026-12-15 专有实时世界模型，厂商自报 3 分钟+ 720p 音画同出与文本指令控制，赠 200 免费积分）；**Sakana Code**（`SakanaAI/SakanaCode`，2026-12-15 GA，Apache-2.0 Rust 编程智能体核心/CLI/SDK，默认 Fugu Max v2）；**GitHub Noodles**（`blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/`，2026-12-15 受邀技术预览人机协作工作区）。
- **沙箱、安全、微调、技能、OCR 与工具集成** — **Fly.io Sprites 2**（`docs.fly.io/sprites/sprites-2/overview`，2026-12 重构的持久化休眠/唤醒 Linux 沙箱，新增按服务 URL、私网互通与检查点分叉）；**Casvisor MCP 堡垒机服务器**（`casvisor/casvisor`，Apache-2.0 Go 堡垒机于 12/9–14 在 `master` 新增 `/api/mcp`，支持作用域 Token 免凭证操作 SSH/SQL/Kubernetes、人工审批与读取脱敏）；**OpenAI —《动态怪异机编程》**（`openai.com/index/dynamic-weird-machine-programming/`，2026-12-15 安全研究，展示 `GPT-6 Cyber` 动态利用 `CVE-2026-123007`）；**Anthropic、OpenAI 与 Meta —《阻断欺骗性招募行动》**（`anthropic.com/news/disrupting-deceptive-recruitment-russia`，2026-12-15 跨平台威胁情报报告，披露阻断 `GTG-23003`）；**Grad**（`gradiated/grad`，MIT `v0.4.2` 2026-12-14 开发者后训练栈，将生产轨迹转为专用小模型）；**Skills For Real Engineers（`mattpocock/skills`）**（MIT `v1.3.2` 工程 `SKILL.md` 技能集，经 `skills.sh` 安装）；**OpenOCRv2**（`Topdu/OpenOCR`，🇨🇳 Apache-2.0 代码与 HF 权重 `Yesianrohn/OpenOCRv2`，`arXiv:2612.19433`）；**Intangible MCP**（`intangible.ai/mcp`，PR **#167** 社区收录并致谢 `@sqluy93`，⚠️ **未经验证**：厂商合作机构提交，浏览器端 3D 创意画布远程 Streamable HTTP / OAuth MCP 服务器，需 Explorer 及以上套餐，Free 套餐不含智能体权限且渲染消耗积分）。
- **具身智能、基准、语音、个人、数据分析、研究与中国生态** — **InSpatio-R2S2R**（`inspatio/InSpatio-R2S2R`，🇨🇳 2026-12-14/15 Apache-2.0 代码、CC-BY-4.0 数据集 `inspatio/R2S2R`、`arXiv:2612.21930`，Topos 引擎专有，作者报告双臂 PiPER 零样本部署）；**Linker LeRobot**（`linkerbot-org/linker-lerobot`，🇨🇳 2026-12-14 基于 LeRobot 0.6.1 的 Apache-2.0 灵巧手与遥操作框架，仿真待开源）；**Gray Swan AI — 前沿风险追踪与奖励作弊基准**（`grayswan.ai/hazards/reward-hacking`，2026-12-01 与 Meta 合作，22 款前沿模型 / 11 环境 / 134 场景，公开 CSV/JSON）；**Param3DBench**（`param3dbench.com`，🇨🇳 ⚠️ **未经验证**，2026-12-15 多校联合 200 项 Blender 参数化 3D 编程智能体基准，仓库未声明顶层 `LICENSE` 且发布时榜单 0 项提交）；**InternLM Sage-Interaction**（`InternLM/Sage-Interaction`，🇨🇳 2026-11-23 Apache-2.0 9B 全双工多模态交互与异步任务委派模型，`arXiv:2612.02084`）；**OpenBiliClaw**（`whiteguo233/OpenBiliClaw`，🇨🇳 MIT 本地优先跨 14 平台内容推荐个人智能体）；**QwenPaw-Data 2.0**（`agentscope-ai/QwenPaw-Data`，🇨🇳 Apache-2.0 `v2.0.0` 11/30 / 技术报告 2026-12 企业级数据分析智能体）；**Google、Google DeepMind 与 MIT FutureTech —《科学领域的 AI：早期洞察》**（2026-12-15 实证报告，分析超 100 万次科研 AI 交互与 18.5 万次 Antigravity 工作流）；**Google —《AI 与经济 ATLAS 2.0》**（2026-12-15 覆盖 151 国 6,000 万次全球 AI 交互研究）；**qOntology**（`gitee.com/qiantongtech/qOntology`，🇨🇳 `v1.1.6` 12/10 Gitee 企业本体/知识图谱平台，附商业与品牌条款的修改版 Apache-2.0）；**InternLM Sage-Decision-1.5（`0.8B`–`27B`）** 与 **中国电信 TeleAI Xing-VL2.0-Decision-20261215**（🇨🇳 2026-12-15 Hugging Face 静默发布 Apache-2.0 结构化决策模型，Decision Index 0.3 成绩为自报）。

**~变更**

- **平台更新、确认关停与场景指南** — 依据 `aistudio.google.com/docs/deprecations` 确认 **`lyria-realtime-exp` 与 Live Music API `BidiGenerateMusic` 已于 2026-12-15 正式关停**且无自动转发，同步更新 `Lyria 3.5` 与音乐生成场景指南（推荐 **Lyria 4**，`$0.10`/首或每轮编辑）；为 **Sakana Fugu** 补充 **Fugu Max v2**（2026-12-15 API GA，`$1.00/$4.50/$0.10`）；为 **Modal** 补充 **Windows Sandboxes 公测**（2026-12-14，Windows Server 2025 隔离 microVM）；更新 **Apple Intelligence** 反映 **2026-12-15 中国大陆上线**（`apple.com.cn` 新闻稿，随 Golden Gate 27.3 推送，携阿里巴巴千问合作，明确不含 WWDC 2026 下一代 Siri AI）；为 **GitHub Copilot** 与 **GitHub Agent Merge** 补充 **2026-12-15 批量更新**（云端 Computer Use、Agent Merge 审查修复与组织级启用、Copilot Automations 共享/工具、Code Review Max/Adaptive/Secret Protection AI Scan GA 及年底前 7 折）；为 **Trae** 补充 **2026-12-14 双端融合 Agent 模式 / Agent Team**（`trae.cn`）。
- **稳定版锁定更新** — 升级 **Claude Code** `v2.1.347` → **`v2.1.348`** 与 **Claude Agent SDK TypeScript** `v0.3.347` → **`v0.3.348`**（2026-12-15；Python SDK 维持 `v0.2.194`）、**GitHub Copilot CLI** `v1.0.126` → **`v1.0.127`**（预发布 → `v1.0.128-0`）与 **Microsoft Copilot SDK** `v2.0.12` → **`v2.0.14`**（2026-12-15）、**Gemini CLI** `v0.73.0` → **`v0.74.0`**（2026-12-15；`v0.75.0-preview.0` 预发布）、**Qwen Code** `v0.30.1` → **`v0.30.3`**（2026-12-15）、**OpenClaw** `v2026.12.11` → **`v2026.12.12`**（2026-12-15，2,017 次提交 / 1,278 PR；预发布 → `v2026.12.15-beta.1`；保留 `v2026.11.33`）、**FastMCP** `v4.2.9` → **`v4.2.10`** 与 3.x 反向移植 `v3.4.15` → **`v3.4.16`**（2026-12-15 安全修复拒绝 OpenAPI 路径参数斜杠）、**LangGraph** CLI `cli==0.5.1` → **`cli==0.5.2`**（2026-12-15；核心维持 `1.3.3`）、**Vercel AI SDK 7** `ai@7.1.5` → **`ai@7.1.6`**（2026-12-15），并为 **LangBot** 锁定 **`v4.12.3`**（2026-12-15）。
- **PR 处理、弃用克制与暂缓线索** — 手动三语收录并关闭 PR **#167**（`Intangible MCP`，`@sqluy93`），附 `⚠️ 未经验证` 与付费套餐说明；依据 `CONTRIBUTING.md` 礼貌拒绝并关闭 PR **#168**（`ClawHunt`，`@tinzbo`：16 小时内 5 个列表 PR + 关联账号 `Boxpo` 2 个 AwwO Canvas PR = 24 小时跨 6 列表 7 PR、仅改英文缺中日版本、采用数据仅自报；客观确认官网在线）。对仍为将来时或 GA 的弃用项保持克制（AI Studio 上 `gemini-4-argon` 仍为将来时；GitHub Copilot 文档仍将 `Gemini 3.8 Flash` 与 `Gemini 4 Argon` 标为 GA；OpenAI 自助微调通知仍为将来时）。受阻/未核实/低于门槛线索继续暂缓：**字节 Seed 2.2 Preview**（仅 JS 空壳页无可读一手文档）、**Meta Muse Windows 应用**（Microsoft Store JS 空壳、`meta.ai/muse` 401、缺 Meta 官方博文）、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**CISA/NSA/ONCD 公告**（HTTP 403）、**OpenPhysics-Bench**（arXiv 未附开源代码仓）、**HiDream Video**（`HiDream-ai/API-World` 28★）、**OpenWaka**（97★ 非 OSI 自定义许可）、**SKILLER**（13★ 无许可 2026-08）、**phimint**（16★ 许可不一致）、**skill-validator**（56★）、**LingDT-Decision-Fast-1.0**（HF 无许可标签）与 **小米 MiMo/MiMiMo**（HF 401）。

### 2026-12-15 (AM) — 晨间更新：Anthropic 智能体规模化研究、商汤日日新 SenseNova 6.9 Flash、字节 Seed3D 3.0、腾讯 WorkBuddy Code 5.0 正式发布、韩国全民 AI、DSH Go、Nubank MCP、米哈游 GameScaling/GameDojo 与 Gamer、SudoBench、JPCERT/CC NemesIIS AOF、IPA 安全短信、Vite CVE-2026-140097、SDK/框架版本更新与 PR #166 关闭 (en/zh/ja)

目录在每种语言中从 1,497 条增至 1,510 条（基础模型、多模态 AI、Agent 安全、仿真与世界模型、基准测试、个人 Agent、金融、学习资源与中国生态共 +13 条），突破 1,500 条里程碑。更新 12 项既有条目与稳定版本锁定，依据一手 IDE/CLI 文档厘清腾讯 WorkBuddy Code 5.0 跨侦察分歧，严格遵循一手克制原则核查 2026-12-15 计划退役节点，并完整保留决策台 / 对比表 / 反推荐表。依据 `CONTRIBUTING.md` 平行群发、定价矛盾与三语同步规则礼貌拒绝并关闭 PR **#166**（`Phoneline.AI`，`@NimoRotem`，2026-12-15 在 37 分钟内跨 8 个列表群发 PR + 12/14 3 个 Issue），当前开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型、多模态、个人与金融** — **商汤日日新 SenseNova 6.9 Flash**（新增 `### 商汤科技（日日新 SenseNova）` 及中国生态注目模型，🇨🇳 2026-12-14 专有理解生成统一 Flash 模型，支持 3D 场景构建与 Code2Video，API 每百万 Token ¥1/¥4/¥0.1，适配摩尔线程 MTT S5000 / 寒武纪 MLU590 / 沐曦 C500，评测领先为厂商自报，无开放权重）；**字节跳动 Seed3D 3.0**（`seed.bytedance.com/en/seed3d_3_0`，🇨🇳 2026-12-14 专有 4K 几何 / 8K PBR 多视角与部件级精修 3D 资产生成模型，上线即梦，火山引擎 API 规划后续提供，无开放权重）；**DSH Go（`ccch1mneyyy/dsh-Go`）**（🇨🇳 AGPL-3.0 DeepSeek Harness 移动客户端，支持 Android 8+、iOS 15+ 与鸿蒙 7+，稳定版 `v1.9.2` 2026-12-13）；**韩国“全民 AI”（`모두의 AI`）**（`ai4all.go.kr`，2026-12-15 韩国政府免费主权 AI 与公共行政智能体门户，整合 SKT `A.ll`、Kakao `톡톡박사` 与 KT `이음큐브` 并开启 16 天国民体验团 `2026-12-15`–`12-30`）；**Nubank MCP 服务器（`Nubank para IAs`）**（`nu-mcp.nubank.com.br/?lang=en`，2026 年 12 月官方远程 OAuth HTTPS MCP 服务器 `mcp.nubank.com.br/mcp`，支持账户/卡片查询及用户限额内 Pix 支付并强制 App 内密码/PIN 确认，需在 Nubank App 加入候补名单）。
- **安全公告、实证研究、仿真与基准** — **The Anthropic Institute —《Anthropic 内部规模化部署智能体的实证观察》**（`anthropic.com/institute/scaling-agents`，2026-12-15 实证研究：截至 2026 年 10 月并发内部智能体约 43,000 个对比约 5,300 名员工，约 75% 以 10+ 编队协作，周级长程任务占比 4%→约 70%，开放式任务 5%→41%）；**JPCERT/CC — 利用 AOF 攻击 `CVE-2026-142748`（`NemesIIS`）**（2026-12-14 日语国家 CERT 报告，记录 AOF 结合 FOFA/ZoomEye 攻击日本 IIS 服务器，并关联 12/10 `midterm_report_aof_attacks.html`）；**IPA 安全中心 — AI 安全短信（`AIセキュリティ短信`）**（2026-12-11 更新，追踪 ARTEX 攻击转用、LLMJacking 与推理基础设施入侵联动及 AI 基础设施软件未修补漏洞）；**Vite 开发服务器 RCE 公告（`CVE-2026-140097` / `GHSA-p4f5-76q4-ffq7`）**（2026-11-10 发布；`--host`/`server.host` 网络暴露 RCE 与任意文件读已在 Vite `6.4.6`/`7.3.8`/`8.1.7`/`8.2.5`/`8.3.7` 及 `vite-plus 1.5.1` 修复，12 月观测到窃取 Claude Code/Codex CLI 凭证的在野攻击）；**GameScaling & GameDojo**（`THUSI-Lab/GameScaling`，🇨🇳 2026 年 10–11 月米哈游联合清华/国科大/港大 Apache-2.0 推理评测代码 + 8 个 bf16 HF 权重 `0.8B`–`27B` + GameDojo 120 Boss/20 游戏实时基准 `arXiv:2611.30771`）；**Gamer**（`RainBowLuoCS/Gamer`，🇨🇳 2026 年 11 月米哈游 VLA 代码/文档/论文 `arXiv:2611.18397`，Apache-2.0 并注明 `Streaming-vLLM` 待发布、无独立 Gamer 权重且游戏素材除外）；**SudoBench**（`arXiv:2611.35886`，NeurIPS 2026 评测与数据集赛道上下文授权基准，135 组成对翻转场景审计 OpenClaw 谱系运行时，MIT 代码 + CC BY 4.0 HF 数据集）。

**~变更**

- **平台更新、事件跟进与跨侦察厘清** — 将 **腾讯云 WorkBuddy Code（原 CodeBuddy）** 由“计划发布”更新为 **2026-12-15 正式发布**（`workbuddy.cn` 与 `codebuddy.cn/docs/ide/release-notes/release-notes` 5.0.0：CodeBuddy Code 底层 Harness、`/goal`、Fork/Steer/`/btw`、变更前备份沙箱、Agents Window、`@Browser`/CDP、小程序预览、Team 模式与 ACP v2；+6 百分点及 Token/耗时减半标明厂商自报；CLI 文档仍显示 `CodeBuddy Code v2.191.3`）；为 **Preferred Networks（PLaMo）** 补充 **2026-12-14 第 2 报**（`pr20261214`：确认含客户信息的源码/文件泄露范围，商用入侵仍限于持续暂停的 PFCP 与 Preloca，PLaMo 维持运行）；为 **MiniMax M4** 补充按量计费 **`MiniMax-M4-Highspeed`** 档位（每百万 Token `$1.60/$0.10/$6.20`，提速约 2–3 倍）；为 **SenseNova-Realita V1.0**（企业版 Basic/Agent × Lite/Pro API 档位）与 **Kairos 3.2**（大晓机器人署名与国产算力 Day-0 适配）补充 12/11 商汤一手链接。核实确认 **Sakana AI × 日立战略联盟**（`Sakana Fugu Cyber` / 计划 2027 春 `Sakana Sawara`）此前已收录，未重复添加。
- **稳定版锁定更新** — 升级 **Claude Agent SDK Python** `v0.2.192` → **`v0.2.194`**（2026-12-15，`wait_for_background_agents` 与 `ask_when_auto_mode_cannot_check`、修复 `ClosedResourceError`；TS 维持 `v0.3.347`，Claude Code 维持 `v2.1.347`）、**Qwen Code** `v0.30.0` → **`v0.30.1`**（2026-12-15，配套 `sdk-typescript-v0.1.53`：Managed Agent 审批模式统一、堆叠 worktree 子会话与 Live Monitor Wall）、**Agno** `v3.3.3` → **`v3.3.4`**（2026-12-14：Company Findings、MCP Link Requests 与 Slack Generated Views）、**LiveKit Agents** `1.9.2` → **`1.9.3`**（2026-12-14：Beta `DecisionGuardrail`）、**Deep Agents** Python 库 `deepagents==0.7.51` → **`deepagents==0.7.53`**（2026-12-14；CLI 维持 `deepagents-code==0.2.25`，LangGraph 维持 `1.3.3` 并更新 `checkpoint==4.4.0`）、**LiteLLM** `v1.113.4` → **`v1.113.5`**（2026-12-15：`/v1/messages` 与 `/v1/responses` 的 `silent_model` 镜像、费用队列回退除非 `use_spend_logs_ledger: true` 及向后移植 `v1.112.7`）以及 **Grok Bot** `v1.11.1` → **`1.11.3`**（2026-12-14：对话发布 Web 应用与 `1.11.2` 对话“yes”审批）。
- **PR 处理、计划下线克制与暂缓线索** — 依据 `CONTRIBUTING.md` 礼貌拒绝并关闭 PR **#166**（`Phoneline.AI`，`@NimoRotem`：2026-12-15 37 分钟内跨 8 个列表群发 PR + 12/14 3 个 Issue、正文 `$9` 与差异/官网 `$19/月` 定价矛盾、仅改英文破坏三语同步、未按字母排序且缺清单/独立采用证据；同时客观确认产品官网在线）。对 **2026-12-15 计划退役项** 保持一手克制（Google `lyria-realtime-exp` 与 `gemini-4-argon` 仍为将来时；GitHub Copilot 文档 API 仍将 `Gemini 3.8 Flash` 与 `Gemini 4 Argon` 标为 `GA`；QwenCloud `decision-model-preview` 仍为将来时；OpenAI 微调混合时态与 `gpt-5`/`o3` 沿用决策台保留）。受阻/低于门槛/二手线索继续暂缓：**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**CISA/NSA AOF 与 Agentic AI 指南**（HTTP 403）、**Meta WhatsApp 全球限制完成公告**（缺 Meta 一手通告）、**DeftHand**（88★ Beta）、**l5mem**（7★ 无许可）、**LetTTGACO/dtk**（3★ Fork）、**lups2000/mitmproxy-MCP**（14★）、**Kimi K3.1 Pro 昇腾适配**（仅二手报道）、**字节 Seed 2.2**（无公开文档）以及各类预发布版（`Codex rust-v0.179.0-alpha.3`、`Copilot CLI v1.0.127-2`、`Hermes canary`）。

### 2026-12-14 (PM) — 晚间更新：OpenAI Skydive、ChatGPT 统一 Chat+Work、Gemini 应用 Agent 与 Live、DeepSeek-V4.1-Flash-1214、Claude Plugins API 与 Auto 路由器、Claude Design 关闭、混元 Hy ASR 3.0、华为 openPangu 2.0、Lento 1.0、Strands Decider v2、HyperFrames、openai/plugins、SREGym、FINOS CALM、Weco AIDE/weco-cli、JPCERT/CC、英国 CMA WhatsApp 临时令、千问办公 2.0、MateClaw、bili-cli 及 CLI 版本更新 (en/zh/ja)

目录在每种语言中从 1,479 条增至 1,497 条（基础模型、多模态 AI、协议、安全、LLM 网关、提示词编程、具身智能、基准测试、桌面操控、个人 Agent、企业平台、评估、研究工具与中国生态共 +18 条），更新 17 项既有条目与版本锁定，修正中国生态 DeepSeek 陈旧检查点与 MiniMax M4 开放权重状态，依据 Anthropic 帮助中心过去时公告将独立 `claude.ai/design` 标为已于 2026-12-14 关闭，并收录英国 CMA 12 月 14 日 WhatsApp 临时措施令，同时完整保留同日决策台核校（`4ec56ec`）。实时 GitHub 复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **消费/企业平台、桌面操控与路由** — **OpenAI Skydive**（`openai.com/index/meet-skydive/`，2026-12-14 macOS 版 ChatGPT 桌面端实时语音/文本计算机操作，面向非 EEA/UK/CH 的 Pro 及全球 Business Premium 推送，官方称提速 10 倍以上，不留存音视频亦不用于训练，Windows 规划中，非 API）；**Gemini 应用 Agent（消费端）**（`blog.google/.../new-gemini-agent/`，2026-12-14 美加澳韩免费逐步推送、暂不含英/EEA，基于 Agent Compute Engine 硬件隔离虚拟机，区别于企业版 Workspace Gemini Agent）；**Claude Plugins API**（2026-12-14 面向符合条件企业组织 GA，提供 `read:plugins`/`write:plugins`，配套 `anthropic-sdk-python v2.21.0`）；**Claude Auto 模型路由器（Beta）**（2026-12-14 面向符合条件企业组织 Beta，在统一 Claude 体验按首条消息路由 Haiku/Sonnet/Opus 5.5 与努力等级，非 API 路由器）；**AWS Strands Decider v2**（`strands-labs/strands-decider`，Apache-2.0 `v0.4.0`，HF 上 5 款基于 Gemma 4 的单次前向传播“系统一”开放权重决策模型 `E2B`–`31B`，评测为厂商自报）。
- **基础模型、多模态、具身智能、协议与开发工具** — **腾讯混元 Hy ASR 3.0**（`cloud.tencent.com/document/product/1093/135476`，2026-12-14 托管实时流式 ASR PaaS `Hy-ASR-3.0-preview` + `arXiv:2611.14908`，普通话/英语/多方言，单价因一手计费表未完整确认暂略）；**华为 openPangu 2.0（Pro / Flash）**（新增 `### 华为（openPangu 盘古）`，🇨🇳 昇腾原生门控开放权重 MoE `openPangu-2.0-Pro` 约 505B/18B 与 `openPangu-2.0-Flash` 约 92B/6B，遵循非 OSI 自定义 openPangu Model License Agreement v2.0 + 9 月 28 日开源训练/SFT/RL 代码）；**HyperFrames**（`heygen-com/hyperframes`，HeyGen 官方 Apache-2.0 TypeScript AI 视频编辑器与免费 Studio 应用，内置 CLI、MCP 与 Agent Skills）；**OpenAI Plugins（`openai/plugins`）**（官方 Codex 插件/技能示例库，接替已弃用 `openai/skills`；明确注明未声明顶层 `LICENSE` 文件）；**Lento 1.0**（`RLinf/RPent`，🇨🇳 2026-12-11/14 `arXiv:2612.18627`，Apache-2.0 27.78B 基于 `Qwen3.8-27B` 的通用机器人操作智能体权重 `RLinf/Lento-1.0` + `RUAInfer`，指标为作者报告）；**FINOS CALM**（`finos/architecture-as-code`，Linux 基金会 Apache-2.0 `cli-v1.75.0` 架构即代码 JSON Schema 规范与 `/llms.txt`/`calm init-ai` 工具）。
- **基准、安全、可观测性、研究与中国生态** — **SREGym**（`SREGym/SREGym`，MIT `v1.1`，NeurIPS 2026 `arXiv:2605.07161` 覆盖 90 项生产故障的实时云原生 SRE Agent 基准）；**Weco AI AIDE / AIDE² 与 `weco-cli`**（`WecoAI/aideml` MIT + `WecoAI/weco-cli` Apache-2.0 + `arXiv:2609.26457` 递归自我改进论文）；**JPCERT/CC — 攻击者如何滥用组织 AI 资源**（2026-12-10 日本国家 CERT 报告，调查 330 台攻击者服务器，确认 Bedrock IAM 盗刷与 EC2 运行 Claude Code 跳板）；**atel**（`grahamhelton/atel`，⚠️ **未经验证** 12/12 单作者 MIT 项目级本地未脱敏 SQLite 遥测）；**千问办公（Qwen Work 2.0）**（`aliyun.com/product/qwenwork`，🇨🇳 `v2.0.0` 阿里 AI Agent 办公平台，支持远程控电脑与钉钉工作流，区别于消费端千问 App）；**MateClaw（太一）**（`gitee.com/mateos/mateclaw`，🇨🇳 Gitee GVP Apache-2.0 `v3.1.0` Java Spring AI / AgentScope-java 多智能体平台，第三方生产采用未经核验）；**bili-cli（`bili-agent`）**（`kukemc/bili-cli`，🇨🇳 非官方 MIT `v1.4.0` 哔哩哔哩 Agent CLI + 17 工具 MCP 与 18 款 Agent 技能）。

**~变更**

- **平台更新、退役与纠偏** — 在基础模型、对比表（完整保留决策台 552B 主干 vs ~763B safetensors 差异说明与未变定价）及中国生态（修正陈旧的 `Pro-0813 / Flash-0731 / Flash Vision` 行）将 **DeepSeek-V4.1-Flash** 更新至 **`DeepSeek-V4.1-Flash-1214`**（2026-12-14，NVIDIA + 昇腾 950DT 联合训练，HF MIT 权重，并行工具调用与 CUA）；依据 Anthropic 帮助中心过去时公告将独立 **`claude.ai/design`** 标为已于 **2026-12-14 关闭**；补充 **ChatGPT 统一 Chat 与 Work**（2026-12-14 Plus/Pro/Business 推送、共享 ChatGPT/Codex 配额）、**Gemini Live** 消费端智能体升级（2026-12-14 Android/iOS）、**英国 CMA 临时措施令**（2026-12-14 `gov.uk` 要求 Meta 在英国 WhatsApp 保留竞争对手 AI Agent，全球限制落地仍待确认）、**ARTEX** 的 FBI IC3 `PSA261205`（12/5）与 Microsoft Security（12/11）实战滥用预警、**Langfuse** 关联的 ClickHouse 5 亿美元 E 轮融资（250 亿美元估值，2026-12-14）、**MCP** 12 月 11 日治理决议（`SEP-3498` 数据模型/传输解耦与 `SEP-3543` 成为 CNA——非规范版本升级；A2A 维持 `1.0.0`/`1.0.1`）、**MiniMax M4** 计划开源状态与技术报告仓库（`MiniMax-AI/MiniMax-M4`，HF 尚无权重；对比表由 `⚠️ 发布时` 改为 `⚠️ 计划开源`），以及 **GLM-5.4** 智谱中文文档核对信息（~750B 基座、Coding Plan 1.5 倍配额）。
- **稳定版锁定更新** — 升级 **Claude Code** `v2.1.346` → **`v2.1.347`** 与 **Claude Agent SDK TS** `v0.3.346` → **`v0.3.347`**（2026-12-14；Python SDK 维持 `v0.2.192`）、**GitHub Copilot CLI** 稳定版 `v1.0.125` → **`v1.0.126`** 与预发布指针 → **`v1.0.127-0`**（2026-12-14）、**Hermes Agent** `v1.0.3` → **`v1.0.4`**（2026-12-14 UTC 发布 / 说明窗口 12 月 13 日）、**OpenClaw** 稳定版 `v2026.12.10` → **`v2026.12.11`**（2026-12-14，164 PR 稳定性补丁；保留 `v2026.11.33` 与 `v2026.12.12-beta.3`）、**Context Mode** `v2.2.11` → **`v2.2.20`**（2026-12-13，保留 ELv2），并在 **Deep Agents** 注明 Python 库补丁 **`deepagents==0.7.51`**（CLI 维持 `deepagents-code==0.2.25`）。
- **克制原则与暂缓线索** — 未提前退役 GitHub Copilot 6 款模型（GitHub 文档仍标 GA）、QwenCloud `decision-model-preview`（无下线公告）、OpenAI `gpt-5`/`o3`（沿用决策台矛盾保留）或 12 月 15 日及以后计划项（Lyria RealTime、`gemini-4-argon` 路由、OpenAI 微调截止、WorkBuddy Code 5.0、韩国“AI for All”）。未将预发布版（`Codex rust-v0.178.0-alpha.7`、`Copilot CLI v1.0.127-0`、`Ollama v0.40.23-rc0`、`Gemini CLI nightly`、`Hermes canary`）或已弃用 `openai/skills` 升格。排除 `Alishahryar1/free-claude-code`（高 ToS/订阅路由风险），并继续暂缓未核实/受阻/二手线索：**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**字节 Seed 2.2 Preview**（缺官方公开文档）、**Perplexity 350 亿美元估值**、**无问芯穹 HIKER / KernelMind**、**Kimi K3.1 Pro 昇腾适配**、**千问办公 20+ SaaS 应用店**、**Φ-DesignAgent**、**Apple Siri Recap/Live Rewind**、**Google Labs Pillowfort**、**CompAct-Bench**（11/19 论文）及低于星标门槛的 Show HN 仓库。

### 2026-12-14 (Desk audit) — Dify 许可、Flux STT、OpenHands beta、编程默认模型、Gems 日期、harness 包、IBM Terraform、Vanna issue 数、Zo 用途、Ergo 速度

**~变更**

- **场景指南** — 客服场景的 **Dify** 注意改为：仓库使用带附加条件的修改版 Apache-2.0，包含多租户与前端品牌限制，不是普通 MIT（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。创业编程场景的 **OpenHands** 注意不再说当前 README 把 Agent Canvas 标为 beta；该 README 把它写成控制中心界面，并没有使用这个词（[README](https://github.com/OpenHands/OpenHands)）。
- **技术栈配方** — 语音助手流水线的栈改为 **Deepgram Flux**，不再写 Nova-3。Deepgram 把 Flux 推荐给实时语音智能体，并且没有弃用 Nova-3。Eleven v4 保留（[Deepgram](https://developers.deepgram.com/docs/models-languages-overview)、[ElevenLabs](https://elevenlabs.io/docs/overview/models)）。
- **对比表** — 头条精选的默认模型：Codex CLI 在列出时用 GPT-6.3 Astra，日常编程用 GPT-6.2 Sol（[Codex 模型](https://learn.chatgpt.com/codex/models.md)）。Claude Code 的推荐默认是 Opus 5.5；Fable 5.2 需显式选择，不是账号默认（[模型配置](https://code.claude.com/docs/en/model-config.md)）。Gemini CLI 的 Auto 是 Gemini 3 preview 或 Gemini 2.5；Gemini 4 不是 CLI 默认（[模型选择](https://geminicli.com/docs/cli/model)）。Zo Computer 的用途是面向团队的共享 API 优先云，用于智能体与代码（[Zo](https://www.zo.computer/)）。Amazon Ergo 的备注改为在 Amazon Bedrock 上输出超过 400 token/秒，不再写 Trainium3；$1.00 / $3.00 价格和 $0.03 缓存读取保留（[模型卡](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)）。
- **反推荐** — Gemini Gems：年满 18 岁的个人 Google 账号自 2026-11-17 起只读，并于 2026-12-17 移除；未满 18 岁的个人账号不在此时间表；Workspace 商业、企业与非营利为 2027 年 3 月；Workspace 教育为 2027 年 6 月。Skills 通过输入 `/` 调用；`@` 已计划、尚未可用（[帮助](https://support.google.com/gemini/answer/18560919)）。浏览器出站绕过这一行改为 `pydantic-ai-harness` <= 0.79.0，补丁版本 0.80.0，即 GHSA-7rc6-jpf2-2wcw 上的包和版本（[公告](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw)）。Terraform 1.6.0 及以后版本的许可方是 IBM；替代项仍是 OpenTofu（[LICENSE](https://github.com/hashicorp/terraform/blob/main/LICENSE)）。Vanna 的归档日仍是 2026-03-29，因为仓库横幅写了这一天；2026-12-14 的未解决 issue 为 288（[仓库](https://github.com/vanna-ai/vanna)）。
- **保持不变** — gpt-5 与 o3 的后继页面互相不一致，退役公告所指的当天 Copilot 模型列表仍把 Gemini 3.8 Flash 标为 GA，DeepSeek V4.1-Flash 的模型卡写 552B 骨干参数而 safetensors 总量不同。FLUX 3.1 的许可单元格仍写 Pro / Dev / Klein 不同，因为 3.1 页面写的是 fast 与 quality 价格，没有可以替换该单元格的许可句。目录简介、旧更新日志里的 Trainium3 句子、第 4 组 Dify v1.17.0 说明，以及 pydantic-ai 2.80.0 的场景句保持不变；该发布还修复了其他公告，包括 pydantic-ai 上的 CVE-2026-148142，那是与这次 harness 公告不同的包。

### 2026-12-14 (AM) — 晨间更新：LongCat-2.5 MIT 开放权重纠偏、OpenAI math、OpenWorker、oMLX、OpenUI、Archify、Basalt、Strata、ABot-World 0.5、HF Container Repos、MCP Ruby SDK、Open Responses、AAIF 10 项目、Dola、WorkBuddy Code、Spark-X2.6、Gemini Gems→Skills 与 PR #165 关闭 (en/zh/ja)

目录在每种语言中从 1,455 条增至 1,479 条（基础模型、协议、框架、安全、本地运行时、提示词编程、编程 Agent、具身智能、仿真与世界模型、基准测试、个人 Agent、企业平台、托管运行时、研究工具与学习资源共 +24 条），并在三语 README 中将 **美团 LongCat-2.5** 从“专有仅 API”更正为 MIT 开放权重，在反推荐表新增 **Google Gemini Gems → Skills** 退役行，同时更新 2026 AI 时间线与三语更新日志，完整保留决策台与横向对比表。依据 `CONTRIBUTING.md` 平行群发、描述偏差、结构与三语同步规则拒绝并关闭 PR **#165**（`Health Vietnam Clinical Skills & Remote MCP`，`@pluginmd`，2026-12-14 跨 50+ 列表提交 51 个 PR），当前开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **协议、本地运行时、提示词技能与托管** — **MCP Ruby SDK**（`modelcontextprotocol/ruby-sdk`，官方 Tier 1 `mcp` gem `v1.13.1`，2026-12-08，支持 OAuth 2.1 资源服务器保护，许可正由 MIT 过渡至 Apache-2.0）；**OpenUI**（`thesysdev/openui`，MIT 全栈生成式 UI 框架，支持 React/Vue/Svelte/Angular/SwiftUI/Jetpack Compose 与 `@openuidev/channels`，无官方代币）；**Open Responses**（`openresponses/openresponses`，托管于 AAIF 的 Apache-2.0 跨供应商 Agent LLM API 规范）；**oMLX**（`jundot/omlx`，Apache-2.0 Apple Silicon 菜单栏 MLX 推理服务器，`v0.8.6rc2`）；**Basalt**（`jesdga95/basalt`，MIT NVIDIA Blackwell `sm_120`/`sm_121` 本地推理引擎，兼容 OpenAI/Anthropic API 并支持 MoE 专家溢出至系统内存，`v0.7.3`）；**Strata**（`Niko1221/Strata`，MIT 离线聊天/编程/图像本地桌面应用，`v0.2.30`）；**Locally Uncensored**（`PurpleDoubleD/locally-uncensored`，AGPL-3.0 Windows/Linux 本地对话/图像/视频/编程工作室 `v3.1.6`，安全过滤行为未经独立审计）；**Archify**（`tt-a1i/archify`，Apache-2.0 `v3.3.5` 交互式 HTML 图表与架构诊断技能）；**icm-architect**（`RinDig/icm-architect`，MIT `SKILL.md` ICM 工作区脚手架，最近推送 `2026-10-24`）；**Hugging Face Container Repos（`cr.hf.co`）**（2026 年 12 月自主开启 GA 的 Xet 去重 OCI/Docker 容器镜像仓库）。
- **个人、企业、编程、框架与基础模型** — **OpenWorker**（`andrewyng/openworker`，MIT 公开测试版桌面 Agent、Harness SDK 与 `workerbots` 终端，支持自带密钥/Ollama 与可选 NVIDIA OpenShell；macOS 已签名公证，Windows x64 未签名）；**字节跳动 Dola（Dola Team）**（`docs.byteplus.com/en/docs/dola/dola-team-subscription`，🇨🇳 2026-12-14 豆包海外版面向除中国大陆与美国外 200+ 国家和地区上线企业级工作能力，配套 `Dola Team` 与 `Dola Team with Lark`）；**腾讯云 WorkBuddy Code（原 CodeBuddy）**（`codebuddy.cn/docs/cli/overview`，🇨🇳 腾讯云专有编程 CLI 与助手；2026-12-14 宣布更名，5.0 计划 2026-12-15 发布且核查时尚未上线）；**Togobot（TogoSpace）**（`alexazhou/togobot`，🇨🇳 ⚠️ **未经验证**早期单作者 MIT 多智能体团队桌面/Docker 应用，`v0.7.1`）；**科大讯飞 Spark-X2.6（4B / 1.7B）**（新增 `### 科大讯飞（星火 Spark）`，🇨🇳 Apache-2.0 端侧 Agent 权重 `XHToken/Spark-X2.6-4B`、`1.7B`、`GGUF`；12 月 14 日国内媒体称 X2.5/X2.6 及衍生版 HF 累计下载超 1,001 万次）。
- **研究、具身智能、仿真、基准、安全与学习资源** — **OpenAI `openai/math`**（Apache-2.0，2026-12-12 新增 12 篇手稿，共 379 族 748 篇，由未具名内部模型生成；约 42% 附 Lean 形式化、未经同行评审、未形式化结果可能存在问题）；**ABot-World 0.5**（`amap-cvlab/ABot-World`，🇨🇳 高德 AMAP CV Lab `arXiv:2612.05986`，Apache-2.0 代码与开放 **Iris-5B** 权重，配套 **Halo-30B** 权重未在 HF 公开，规模化物理评分提升为厂商自报）；**LoopDrive**（`AFARI-Research/LoopDrive`，🇨🇳 ⚠️ **未经验证**——63 stars、HF 权重仓未声明许可或 README；`arXiv:2612.06316` Apache-2.0 代码，千里科技 AFARI 与清华 AIR 紧凑自动驾驶规划器）；**World Mechanics**（2026-12-09 a16z 领投 3,000 万美元 Pre-Seed；物理 AI 机制可解释性商业公益研究实验室，尚无开源代码）；**RSI-Compass**（`hypervolve-ai/rsi-compass`，🇨🇳 ⚠️ **未经验证**——15 stars、2026-12-09 创建；`arXiv:2612.18769` CC BY 4.0 论文、Apache-2.0 Harbor 基准与自动门控混合许可 HF 数据集）；**Sakana AI JFinBench**（2026-11-17 官方 Apache-2.0 日语金融资格考试基准，6 项考试共 321 题）；**MLS-Bench**（`Imbernoulli/MLS-Bench`，NeurIPS 2026 `arXiv:2605.08678`，明确标注缺少顶层 `LICENSE`）；**Tracebit —《Agents Play Games》**（2026-12-09 AWS 复古游戏蜜罐诱饵安全研究，指标为厂商自报）；**The Anthropic Institute —《五十万人对 AI 的期待》**（`Your thoughts on AI`，2026-12-10 覆盖 180 国 490,074 份访谈与 187,098 份公开文本）。

**~变更**

- **纠偏、弃用与治理** — 在三语 README 中将 **美团 LongCat-2.5** 从“专有仅 API”纠偏为 **MIT 许可开放权重**（Hugging Face `meituan-longcat/LongCat-2.5` 与 `-W4A4` 及魔搭 ModelScope，2026 年 11 月随托管 API 一并开放）；将 **Agentic AI Foundation（AAIF）** 从 4 个扩展至 `aaif.io/projects` 核实的全部 **10 个托管开源项目**；在反推荐表与时间线记录 **Google Gemini `Gems` → `Skills`** 退役迁移（2026 年 11 月面向 18+ 个人账号 / 2027 年面向企业与教育账号，`support.google.com/gemini/answer/18560919`）；复核 2026-12-14 计划退役事项（GitHub Copilot 6 模型、QwenCloud `decision-model-preview`、独立 `claude.ai/design` 与 WhatsApp 第三方限制）仍为将来时或缺乏一手完成公告，继续保留计划/待定状态。
- **版本锁定与平台更新** — 升级 **Deep Agents** CLI `deepagents-code==0.2.24` → **`deepagents-code==0.2.25`**（2026-12-14；LangGraph 维持 `1.3.3`）与 **Kimi Code CLI** `0.41.0` → **`2.10.0`** + **Kimi Code Desktop `1.7.0`**（2026-12-10，实验性 Tower 模式；canary 仍为预发布）；更新 **Claude Code** 2026-12-13 VS Code 集成终端与标签页读取（CLI 稳定版维持 `v2.1.346`）、**OpenClaw** 仅网关类 LTS 分支 **`v2026.11.33`** 与预发布 **`v2026.12.12-beta.3`**（2026-12-14；稳定版维持 `v2026.12.10`）、**Copilot CLI** 预发布指针 **`v1.0.126-4`**（2026-12-13；稳定版维持 `v1.0.125`）、**Meta Muse** 12/10 澳大利亚 **Muse for Small Business** GA、**Perplexity Agent API** 12 月支持 `openai/gpt-6.3-astra` 并从 Orchestrator 移除 `openai/gpt-5`、**Qwen-Image-2.1** 技术报告 `arXiv:2612.18943`、**MiniMax M4** 国产芯片（华为 950DT / 平头哥真武 M890）与 12/13 **M Plan** 新增自部署 DeepSeek V4.1 Flash 同时停售旧 Token Plan、**Sakana Namazu** 的 **Sakana Namazu Small**（30B，11/25）与 **Sakana AI 移动应用**（12/2），以及 **LoopForge**（`WorkBuddy Code（原 CodeBuddy）`）。复核确认 **Pydantic AI `v2.81.0`**、**LiveKit Agents `1.9.2`**、**Copilot SDK `v2.0.12`** 与 **Mastra `@mastra/core@1.89.0`** 仍为当前最新稳定版。
- **PR 处理与暂缓线索** — 依据 `CONTRIBUTING.md` 拒绝并关闭 PR **#165**（`Health Vietnam Clinical Skills & Remote MCP`，`@pluginmd`：2026-12-14 跨 50+ 列表提交 51 个 PR、仅内容镜像无 MCP 服务端源码、“15 语种”与实际 8 语种偏差、仅改英文且位于 `---` 分隔线之外，并客观确认网站与 MCP 返回 HTTP 200）。继续暂缓未核实/无许可/仅论文/二手线索：**Samara-4B**（缺少 SingVL 权重许可且披露 424 文本 / 453 视觉公开集重叠）、**Agentic TTPO**（仅论文，1★ 静态仓库，无代码与许可）、**DeepMind CANOS-PST/Switch**（无权重/API/许可）、**韩国“AI for All”**（缺 12/14 MSIT 官方通告）、**WhatsApp 12/14 限制**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Fisher-R1/P-Bench**（17★ 无许可）、**Lento 1.0**、**Kimi K3.1 Pro/昇腾与 2026 昇腾大会**、**魔搭 DevCon 统计数据**、**Anaconda 企业 AI 报告**、**Anything/Rocket.new**、**AI Hulud** 及此前暂缓项。

### 2026-12-13 (Late PM) — 晚间更新：Cloudflare Clef 2、GitHub Copilot 决策模型、Google SynthID C2PA 与 Verify AI、UK AISI 可监控性与最佳实践、Paperclip、Shannon、PraisonAI、Kronos、ACE Music V1 Flash、Zapier Agent-built Zaps、PyRUA-Coder 1.0、hi harness、FantasticML、CowAgent、Qwen Code v0.30.0 与扣子更名 TRAE 轻量版 (en/zh/ja)

目录在每种语言中从 1,439 条增至 1,455 条（Agent 安全、编程 Agent、框架、金融、多模态、工作流自动化、具身智能、个人 Agent、基准测试与中国生态共 +16 条），并同步更新 2026 AI 时间线与三语更新日志，完整保留 2026-12-13 决策台核校（`c59f996`）。实时 GitHub 复核确认开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **安全、治理与内容溯源** — **Cloudflare Clef 2（`@cf/cloudflare/clef-2`）**（2026-12-11 Workers AI 正式可用，输入 `$0.24`/百万 token、输出 `$0`，HF 开放 Apache-2.0 权重 `Cloudflare/clef-2`，基于 `Qwen/Qwen4-35B-A3B` BF16 MoE + 联合 schema 头；Workers AI 支持单次最多 32 张图像，不支持音视频）；**Google SynthID Detector（C2PA）与 Google Cloud Verify AI API**（2026-12-10；SynthID Detector 新增 C2PA 内容凭证校验；Verify AI API 面向图像 GA、仅限白名单访问）；**UK AISI —《AI 可监控性证据与趋势》**（2026-12-02 政府研究报告，指出可监控性特征弱化快于预期）；**UK AISI — 前沿 AI 开发自愿技术最佳实践（初稿）**（2026-12-10 非约束性自愿讨论稿）；**Cloudflare `security-audit-skill`**（`cloudflare/security-audit-skill`，MIT 六阶段隔离智能体代码审计技能）；**Shannon**（`KeygraphHQ/shannon`，AGPL-3.0 `v3.7.0` Web/API AI 渗透测试工具）。
- **编程、框架、工作流、金融与多模态** — **GitHub Copilot 决策模型（公测）**（2026-12-12 全系 Copilot 套餐程序化/无头单次分类路由，覆盖 SDK `decisions.ask` RPC、`gpt-6-luna-decisions`/`microsoft-decision-1-1` 与 CLI `copilot -p --decision`，不出现在交互选择器；Copilot CLI 稳定版维持 `v1.0.125`）；**Paperclip**（`paperclipai/paperclip`，MIT `v2026.1207.0` 多智能体工作控制面、`pc` CLI、SDK 与 MCP 工具）；**PraisonAI**（`MervinPraison/PraisonAI`，MIT `v4.9.0` 全离线 Python 多智能体框架）；**Kronos**（`shiyu-coder/Kronos`，MIT AAAI 2026 金融 K 线基础模型，基于 45+ 交易所数据训练）；**ACE Music V1 Flash**（`ACE-Music/ACE-Music-V1-Flash`，2026-12-11 基于 `Qwen/Qwen3.5-2B-Base` 的循环 Transformer，Apache-2.0 代码 `v0.1.2`，权重采用非 OSI 社区许可并设 50 万美元近 12 个月营收门槛与音乐生成服务单独授权条款，评测成绩为厂商自报）；**Zapier Agent-built Zaps（Next Gen Zaps）**（2026-12-01 CEO 博文宣布面向所有免费/付费账号公测，并保留 11 月 23 日帮助中心原抢先体验表述及现跳转至 `docs.zapier.com` 的变更）。
- **具身智能、基准、个人与中国生态** — **PyRUA-Coder 1.0（北大 DAGroup）**（`DAGroup-PKU/PyRUA-Lean/tree/Coder`，🇨🇳 2026-12-10 `arXiv:2612.17172`，基于 `Qwen3.8-27B` 纯仿真后训练 27B 机器人操作智能体；Apache-2.0 代码与托管 API，v1.0 权重尚未放出，评测为作者自报）；**hi harness**（`hi-harness/hi-harness`，🇨🇳 ⚠️ **未验证**——2026-11-30 新建单一组织项目，macOS 二进制 / Windows 需源码构建；Apache-2.0 `v1.1.2` 主动式个人 Agent 封装层）；**FantasticML**（`arXiv:2612.03329`，2026-12-02 CC BY 4.0 论文 + `fantastic-ml.com` 榜单 + Apache-2.0 `imbernoulli/fantastic-ml`，48 项专家核验前沿 ML 研究任务与 FanML-Alchemy）；**CowAgent**（`zhayujie/CowAgent`，🇨🇳 MIT `v2.3.0` 多 IM 个人智能体框架，由 `chatgpt-on-wechat` 更名）。

**~变更**

- **版本锁定与安全反向移植** — 升级 **Qwen Code** `v0.29.10` → **`v0.30.0`**（2026-12-13，配套 `sdk-typescript-v0.1.52`；`qwen serve` ACP 子进程分片默认每子进程 8 会话、单工作区 128 并发活跃会话、worktree 子会话、流式跨会话搜索与持久化禁用 Hook）、**Vercel AI SDK 7** `ai@7.1.4` → **`ai@7.1.5`**（2026-12-12，无输出前可重试流错误自动重试；已核实仓库 Apache-2.0 `LICENSE`）、**LiteLLM** `v1.113.0` → **`v1.113.4`**（2026-12-13，单 Pod 账单投递与镜像绑定 `fips_mode`）、**Ollama** `v0.40.21` → **`v0.40.22`**（2026-12-05，MLX 闲置对话磁盘换出恢复与 Apple Silicon 本地 `deepseek-v4.1-flash` 需 ≥300 GB 显存/512 GB Mac Studio）、**RAGFlow** → **`v1.1.0`**（2026-12-07，UI 重设计、+12 模型商 / +3 网页搜索商、独立单进程模式）以及 **Dify** `v1.17.0` → **`1.21.0`**（2026-12-11，内置工作区 MCP 服务器、BYOA/A2A 1.0、破坏性 fail-closed `DIFY_AGENT_API_TOKEN`）；在 **Deep Agents** 补充 **`deepagents-code==0.2.24`**（2026-12-13，LangGraph 维持 `1.3.3`），在 **FastMCP** 补充 **`v3.4.15`**（2026-12-12）3.x 鉴权代理 `Authorization` 头反向移植说明（当前主线维持 `v4.2.9`）。
- **弃用、更名与生态注记** — 标注 **xAI `grok-voice-2.0` 已弃用**（2026 年 10 月更新日志；建议同价 `$0.08/分钟` 切换至 `grok-voice-3.0` / `grok-voice-latest`，未公布关停日期）；更新 **Coze（扣子）** → **TRAE 轻量版**（`https://lite.trae.cn/`，2026-12-11 更名与域名迁移，旧域名跳转至 2027-01-07；企业标准/旗舰版 2026-11-30 停接新客、2027-12-31 停售停续，火山引擎旧套餐 2026-12-31 停售；与 `coze.com` 及 Apache-2.0 `Coze Studio` 区分，并在 Coze Studio 注意事项做最小化事实补充）；补充 **MiniCPM5-15B-A2.5B** CMO 2026 官方金牌认定（123/126、首个 IMO+CMO 双金牌端侧模型，北京市科委/中关村）与 **ElevenLabs** 11 月 16 日收购东京日语语音实验室 **Kotoba Technologies**（略去未证实媒体估值）。
- **继续暂缓 / 未收录** — 未核实/受阻/预发布/低于门槛线索继续不入目录：富士通 Kozuchi PHOTON 35B A3B（HTTP 429）、Meta Muse 阿联酋/海合会扩展、Grok 4.8、Grok 1.6T、DeepSeek IPO、Kimi Flash、GLM-5.5、MiniMax MIM、Seedance 3.0、Nori、Naver Bird/Bud、Solon 1.0 Flash、ASSAY（代码待开放）、小米 MiMiMo（无权重/API）、华为 MindAgent、腾讯 Hy4 GGUF/AngelSlim、魔搭 DevCon 统计数据、各类预发布版本及低星 Show HN 仓库。

### 2026-12-13 (PM) — 晚间补全更新：DeepInfer、llmfit、Vercel agent-desktop、Dexter-1 0.8B、Meta PSIVal、CoffeeBench v2、MAGI-2、文心一镜、Seed TTS 3.0、Inkling 2 Mini Base、Bienenelfe-Mini、LongCat-2.5、京东 JoyAI、HP Wolf for AI、Rex、Latent-Y/X3、Med-Sarashina、Datasette Agent、GitLab 19.6 MCP、PR #164 收录与 PR #163 关闭 (en/zh/ja)

目录在每种语言中从 1,419 条增至 1,439 条（基础模型、多模态 AI、Agent 经济、沙箱、安全、本地运行时、编程 Agent、基准测试、桌面操控、个人 Agent、数据 Agent 与科学医疗共 +20 条），并同步更新 2026 AI 时间线与三语更新日志，完整保留同日决策台核校（`c59f996`）。已处理全部开放 PR（拒绝并关闭 **#163**；经核实修正后以三语收录 **#164**、署名致谢 `@staccDOTsol` 并关闭），当前开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型与多模态** — **Inkling 2 Mini Base**（2026-12-11，Thinking Machines Lab Apache-2.0 预训练多模态基座检查点，上线 HF 与 Tinker，仅供研究不建议直接用于生产聊天）；**Aleph Alpha Bienenelfe-Mini**（2026-12-12 新增 `### Aleph Alpha`，Apache-2.0 11.9B/0.65B 英德研究型 MoE，明确不用于生产/AI 系统集成）；**美团 LongCat-2.5**（2026-11-02 新增 `### 美团（LongCat）`，🇨🇳 专有纯 API 1.6T/约 48B 原生多模态 1M 上下文 MoE，基准为厂商自报）；**MAGI-2**（2026-11-24，🇨🇳 Sand.ai 480B/约 28B 单流音视频模型，4–30 秒 1080p 25 fps，仅 API 实时 $0.08/秒、Batch $0.05/秒，旗舰权重尚未放出，114B Preview 为 Apache-2.0）；**ERNIE-Wizshot-R1（文心一镜）**（2026-12-01，🇨🇳 百度千帆专有参考生视频 720P API，无视频输入按输出 ¥0.157/秒，含视频输入按输入+输出总时长 ¥0.24/秒）；**Seed TTS 3.0（`doubao-seed-tts-3.0`）**（🇨🇳 字节跳动火山引擎托管 HTTP/WebSocket 流式语音合成，3.0 专属音色及行内情感标签）。
- **本地运行时、桌面操控、编程、沙箱、安全与 Agent 经济** — **DeepInfer**（`deepseek-ai/DeepInfer`，🇨🇳 Apache-2.0 DeepSeek-V4.1-Flash 离线推理框架，支持 SM100 GPU 与昇腾 Ascend 950 NPU，2026-12-12 提交新增魔搭下载，明确不含 KV cache/PD 分离/多副本负载均衡）；**llmfit**（`AlexsJones/llmfit`，MIT CLI/TUI 硬件检测与 Kubernetes/Ray vLLM 集群规划工具）；**Vercel agent-desktop**（`vercel-labs/agent-desktop`，Apache-2.0 `v1.4.1` 无障碍树跨平台桌面 CLI、C 库与 stdio MCP 服务器）；**Steelman Labs Dexter-1 0.8B**（`Steelman-Labs/dexter`，2026-12-10 Apache-2.0 0.8B 桌面光标 VLA 模型 + MCP 服务器与 HF 权重 `SteelmanLabs/Dexter-1-0.8B`）；**Rex (Superlogical)**（2026-12-03 macOS/iOS/iPadOS GA、Windows 抢先体验；Mitchell Hashimoto 基于 `libghostty` 打造的多路复用优先持久化编程 Agent 终端，免费专有二进制）；**HP Wolf for AI**（2026-12-09 HP Amplify 硬件级操作系统底层 micro-VM 隔离；2026 年 12 月推出免费社区版，商用企业版计划 2027 年）；**GitLab 19.6 MCP 工具治理与审计事件**（MCP 调用审计事件 GA、群组级 `Always Deny`/`Always Ask`/`Always Allow` 治理 Beta、Duo `/goal`）；**Holosol SuperRPC & FTL**（`staccDOTsol/holosol-adapters`，PR **#164** 社区收录并致谢 `@staccDOTsol`，⚠️ **未经验证**：2026-12-08/13 新建仓库、评审时仅运维自测流量、适配器 MIT 而核心 `staccDOTsol/ftl` 无 SPDX；Solana + 13 条 EVM 链 x402 v2 JSON-RPC 与官方 MCP 注册表 55 工具 FTL 组合器，剔除未证实的 PayAI Bazaar 及矛盾的 76/78 端点数）。
- **基准、个人、数据与生命科学** — **Meta PSIVal**（Meta Superintelligence Labs 长程个人 Agent 研究评测 `v0`/`v0.2.5`，37 场景，分数为厂商自报，无公开代码/权重/许可，原文未标日期）；**CoffeeBench v2**（`SakanaAI/CoffeeBench`，2026-12-10 Apache-2.0 Sakana AI × KPMG AZSA LLC NeurIPS 2026 基准，新增 KPI 压力循环交易赛道，`arXiv:2606.16613`）；**京东 JoyAI**（🇨🇳 12/1 中国邀请内测 / 12/7 英文公告，打通京东与第三方应用的专有个人 AI Agent）；**Datasette Agent**（`datasette/datasette-agent`，Apache-2.0 Datasette SQLite LLM 智能体插件）；**Latent Labs（Latent-Y 与 Latent-X3）**（`arXiv:2603.29727` + 12/10 Latent-X3 零样本抗体设计模型，门控商用平台，指标为厂商自报）；**SB Intuitions Med-Sarashina**（2026-12-08 与顺天堂大学封闭联合研究日语医疗 LLM，厂商自报 IgakuQA 文本 0.950，无开放权重/API）。

**~变更**

- **版本锁定与发布更新** — 升级 **Codex CLI** `rust-v0.177.1` → **`rust-v0.177.4`**（2026-12-12，与场景指南对齐；注明 `rust-v0.177.3` 将 GPT-6.3 Astra 设为默认并新增 Bedrock/Vertex 支持）、**OpenHands** `v1.53.0` → **`v1.54.0`**（2026-12-12，MIT；ACP SDK 提供方、Conversation limits 默认预算、自托管 GitLab 链接、保留 macOS 未签名提示）、**Hermes Agent** `v1.0.2` → **`v1.0.3`**（2026-12-12，MIT；约 372 PR 汇总及 Windows 更新排空网关）、**OpenClaw** `v2026.12.8` → **`v2026.12.10`**（2026-12-12，MIT；经内置 Codex 0.177.3 支持 ChatGPT 订阅调用 Astra、`/think persistent` 24h 时限、272K/1M 与 XHigh/Max，并汇总 `v2026.12.9` 沙箱角色自动化、历史搜索、Antigravity ACP 与空闲压缩，同步更新框架与个人 Agent 两处）、**LangGraph** `1.3.2` → **`1.3.3`**（2026-12-12，弃用 v3 事件流；`cli==0.5.1` 不变）、**FastMCP** `v4.2.8` → **`v4.2.9`**（2026-12-12，回环 Host/Origin HTTP 421 防护、Authplane 认证及按 `iss` 区分的 ID-JAG 破坏性变更）、**Qwen Code** `v0.29.9` → **`v0.29.10`**（2026-12-12，Web Shell 活跃 PR 置顶与工作区扩展默认值）、**Grok Bot** `v1.10.0` → **`v1.11.1`**（2026-12-11，macOS Point and Chat 及 `v1.10.2` Team Bots/设置改版），并为 **Crush** 锁定 **`v1.0.0`**（2026-12-10）及明确 **`FSL-1.1-MIT`** 许可。
- **平台更新、转正与运营提示** — 补充 12/11 **OpenAI 医疗模型配置**（`gpt-6.3-astra-healthcare`、`gpt-6.1-terra-healthcare`、`gpt-6-luna-healthcare`，优惠价至少至 2026-12-31）与 `v1/organization/text_watermarking` Admin API；补充 12/11 **Claude Compliance API** 新版项目删除（联动删除远程会话）；更新 **StepFun Step 5** 以反映已核实的 **2026-12-01 正式版发布**（`stepfun.com/news/step-5`、阿里云百炼 `stepfun/step-5` ¥20/百万输出、OpenRouter $1.00/$2.70），并与 10/15 开放权重 Preview 区分；将 **2026-12-02 九家企业 NIST PQC 联合声明**（Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle）携 OpenAI/Anthropic 双一手链接转正写入 Agent 安全与时间线；在 **GitHub Copilot** 注明 GPT-6.3 Astra GA 并保留 12/14 计划弃用表述；记录 **Preferred Networks（PFN）** 12/11 未授权访问第 1 报（`pr20261211`，Preloca 与 Preferred Computing Platform 暂停维护，PLaMo API/权重未列暂停）。确认 **Formal**（`formal.ai`）已在目录中，未重复收录。
- **PR 处理与暂缓线索** — 拒绝并关闭 PR **#163**（`Muart API`，`@Stark-Will`：14 小时内未披露跨 43 仓库 44 个多产品推广 PR、宣称“50+/3D”与实际 23 模型无 3D 矛盾、分类错误、仅改英文）。三语修正收录并关闭 PR **#164**（`Holosol SuperRPC & FTL`，`@staccDOTsol`），附 `⚠️ 未经验证`。继续暂缓未核实/受阻/二手线索：**Microsoft MAI Code 2.1**、**GitHub Copilot Decision Models**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Sciforium Solon 1.0**、**Grok 1.6T**、**MiniMax MIM**、**Kimi Flash / Kimi Work**、**Meta WhatsApp 12/14 Instinct/Twin 关停与 Muse 登陆 Messenger**、**GLM-5.5**、**华为昇腾开源大会**、**TRACE Act**、**Midjourney V9**、**Nori** 及低于星标门槛仓库（`dsh-leader-agent` 47★、`ampup-memory` 45★、Gitee `ai-berkshire` 0★）。

### 2026-12-13 (Desk audit) — Veo 预览关停、GPT-6.3 Astra 长上下文、Gemini 4 Live 价格、许可与模态单元格

**~变更**

- **场景指南** — 短视频和视频生成的默认项不再在 Veo 3.1 预览上新开 Gemini API 流水线。预览 ID `veo-3.1-generate-preview`、`veo-3.1-fast-generate-preview` 和 `veo-3.1-lite-generate-preview` 已于 2026-10-22 关闭；新的 Gemini API 视频工作属于 **Gemini Omni 1.2 Flash**，Veo 3.1 GA 只在已有 Gemini Enterprise Agent Platform 访问权限时才作为选项。短视频的注意写明指南示例仍在调用已关闭的预览 ID（[Veo](https://aistudio.google.com/docs/veo)、[弃用表](https://aistudio.google.com/docs/deprecations)）。终端智能体选项的最新稳定版改为 **rust-v0.177.4**（[发布](https://github.com/openai/codex/releases/tag/rust-v0.177.4)）。语音智能体和实时语音两条选项改引付费音频：输入每百万 token $3.00 或每分钟 $0.005，输出每百万 token $12.00 或每分钟 $0.018。12 月 2 日的公告不是价目表（[定价](https://aistudio.google.com/docs/pricing#gemini-4-live)）。50 万上下文的默认项改为以 **GPT-6.3 Astra** 和 **Claude Fable 5.2** 领先，并新增一条 **GPT-6.3 Astra** 选项：上下文 1,050,000 token，标准价 $8/$40，输入超过 272K 为 $16/$60，视频走 `video_read`，不支持 Pro 和 Ultrafast。**GPT-6 Astra** 仍是上下文 1.05M、标准价格更高的模型（[6.3 模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[指南](https://developers.openai.com/api/docs/guides/latest-model)、[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)）。营销图的注意改用博文上的静帧价格：1 MP 下每张图 `fast` $0.015、`quality` $0.030（[FLUX 3.1](https://bfl.ai/blog/flux-3-1)）。三条图像注意保留弃用事实：`gpt-image-2` 与 `gpt-image-2-2026-04-21` 为 Deprecated，关停日期 February 10, 2027，替换为 `gpt-image-2.6-sunburst` 或 `gpt-image-2.6-flare`（[弃用表](https://developers.openai.com/api/docs/deprecations)）。
- **对比表** — A2A 传输改为 HTTP/SSE 上的 JSON-RPC 2.0、gRPC 与 HTTP/REST（[规范](https://a2a-protocol.org/latest/llms.txt)）。Gemma 4 E4B 与 12B 的模态改为文本、图像、音频（[E4B](https://huggingface.co/google/gemma-4-E4B-it)）。MiniCPM5-15B-A2.5B 的模态改为文本（[模型卡](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)）。Amazon Bedrock Gateway 的部署改为 AWS 托管（门控预览）（[用户指南](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway-getting-started.html)）。Portkey Gateway 为 MIT（[LICENSE](https://github.com/Portkey-AI/gateway/blob/HEAD/LICENSE)）。Voxtral TTS 自 2026-10-31 起弃用，许可为 CC BY-NC 4.0，后继是 Voxtral Mini TTS 3（[模型](https://docs.mistral.ai/models/voxtral-tts-26-03)）。Gemini Omni 1.2 Flash 注明自 2026-12-10 起 1.1 路由到此（[弃用表](https://aistudio.google.com/docs/deprecations)）。Seedance 2.5 的原生音频为 30 秒单次生成（[文章](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)）。Marker 与 Snyk Agent Scan 为 Apache-2.0（[Marker LICENSE](https://github.com/datalab-to/marker/blob/HEAD/LICENSE)、[Snyk LICENSE](https://github.com/snyk/agent-scan/blob/HEAD/LICENSE)）。AWS Continuum 新增的供应链、威胁与 Agent 能力处于预览（[文章](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents)）。
- **反推荐** — n8n 的 Why 单元格改依 Sustainable Use License：限于自己的内部商业用途，或非商业及个人用途；只有免费且用于非商业目的时，才可分发该软件或提供给他人（[LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **保持不变** — gpt-5 与 o3 的后继页面互相不一致，这两条反推荐不动。DeepSeek V4.1-Flash 的参数规模互相不一致，本地部署行不动。Mistral Small 4 的激活参数表述互相不一致，激活 6B 的单元格不动。

### 2026-12-12 (Desk audit) — GPT-6.3 Astra 选项、SGLang v1.0.0、Autopilot 更名、Bedrock Gateway 门控预览、对比表校正

**~变更**

- **场景指南** — OpenAI 生态里最难的任务改为 **GPT-6.3 Astra**（`gpt-6.3-astra`），并在 **GPT-6.2 Sol** 旁新增一条选项。GPT-6.2 Astra 仍以相同的标准价 $8/$40 在售，输入只有文本和图像。在 GPT-6.3 Astra 上，视频是 `video_read` 工具，不是原生输入，并且不支持 Pro 与 Ultrafast。**GPT-6.2 Sol** 仍是均衡模型（[6.3 模型](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 模型](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)、[指南](https://developers.openai.com/api/docs/guides/latest-model)）。编程模型与复杂推理选项改为以 **GPT-6.3 Astra** 领先。GPT-6.3 Astra 增加原生音频、Responses 的 `video_read` 工具，以及最长 24 小时的持久模式。这些页面没有印出 2026-12-11。
- **SGLang** — 本地服务选项改为指向 Latest 发布 **v1.0.0**。发布页写 04 Dec，没有印年份。从 0.5 系列（含 v0.5.19）升级会移除在 0.5 中弃用的标志，管理路由需要 admin API key（[发布](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)）。
- **Microsoft 365 Copilot Autopilot** — 三条 Scout 场景选项改名为 Autopilot（原名 Scout）。截至 2026 年 9 月 25 日，博文仍把 Autopilot 描述为正在扩大到私人预览。易搭建那一条写明按用量计费，与用户订阅许可分开。没有把预览写成已经结束（[公告](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Amazon Bedrock Gateway** — 自动化网关与花费告警两条选项写明：2026 年 12 月 1 日的公告把 Bedrock Gateway 置于门控预览。没有写预览已经结束（[新闻](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **对比表** — Codex CLI 深入对比的模型单元格改为 **GPT-6.3 Astra**、**GPT-6.2 Sol** 与 **GPT-6.1 Terra**（[Codex 模型](https://learn.chatgpt.com/codex/models.md)）。Claude Opus 5.5 的备注改为 Fast 模式可用；研究预览的标签只留在 Opus 5（[Fast 模式](https://platform.claude.com/docs/en/build-with-claude/fast-mode)）。Gemini 4 Neon 与 Hydrogen 的最大输出改为 `64K sync / 1M long decode`（[Neon](https://aistudio.google.com/docs/models/gemini-4-neon)、[Hydrogen](https://aistudio.google.com/docs/models/gemini-4-hydrogen)）。图像行改为 **Ideogram 4.6**（年收入低于 $1M 的 4.6 Non-Commercial；代码 Apache-2.0；状态为当前 4.6 Dev）（[4.6 Dev](https://ideogram.ai/models/4.6-dev/)、[协议](https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/)）和 **Seedream 5.5**，Seedream 5.0 Pro 为上一版图像模型（[Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。**FLUX 3.1 Image** 链到 3.1 博文，价格单元格未改（[FLUX 3.1](https://bfl.ai/blog/flux-3-1)）。Cherry Studio 为 AGPL-3.0（[LICENSE](https://github.com/CherryHQ/cherry-studio/blob/main/LICENSE)）。Hermes Agent 为 MIT（[LICENSE](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE)）。

### 2026-12-11 (PM) — 晚间更新：GPT-6.3 Astra、Mini-Frontier-Lab、ZAYA1.5-8B-Diffusion、LingSante-3.1-flash、WeMM-Embedding-Omni、Grafana O11y-1/Gavel-1、AWS SA3、Runlayer/Conduct/Arcjet、Claude Cowork Dispatch 退役与 PR #162 关闭 (en/zh/ja)

目录在每种语言中从 1,392 条增至 1,419 条（基础模型、协议、框架、安全、LLM 网关、提示词编程/技能、网页数据、编程 Agent、仿真与世界模型、基准测试、桌面操控、浏览器 Agent、个人 Agent、企业平台、托管运行时、DevOps/SRE、科学医疗与评估共 +27 条），并同步更新基础模型 API 对比表（+1 行及 Gemini 4 缓存写入预告）、嵌入模型对比表（+1 行）、场景指南 GPT-6.3 Astra 提示、反推荐退役表（+1 行 Claude Cowork Dispatch）、2026 AI 时间线与三语更新日志。依据 `CONTRIBUTING.md` 拒绝并关闭并发群发 PR **#162**（`CareerBoom MCP`，`@careerboomAI`；2026-12-07..11 在 100+ 仓库提交 126 个 PR、仅改英文、0 星仅含文档/清单仓库且托管端需鉴权），当前开放 PR 0 个、开放 Issue 0 个。

**+新增**

- **基础模型与嵌入** — **OpenAI GPT-6.3 Astra（`gpt-6.3-astra`）**（2026-12-11 旗舰 API + ChatGPT/Codex：1.05M 上下文 / 922K 输入 / 128K 输出、知识截止 2026-05-18、原生文本/图像/音频 + `video_read`、Persistent 持久模式 Beta 最长 24h+、标准价 `$8/$0.40/$40`、缓存写入 `$10` 30 分钟 / `$20` 12 小时、>272K 全量 `$16/$0.80/$60`、ChatGPT Plus/Pro/Business 3 倍用量、官方称 API 提速 25%、网络安全 Critical / 生化与自我改进 High，并保留 OpenAI 对部分对齐评测中倾向绕过警告/超出要求行动的说明；同步加入 API 对比表并在场景指南标注）；**ZAYA1.5-8B-Diffusion**（2026-12-10 Zyphra Apache-2.0 8.8B/1.3B 自推测扩散模型，首发支持 vLLM，厂商报告 SWE-bench Verified 61.1% 与最高 2.1× 提速）；**Literal Labs Whittle 9B**（2026-12-11 新增 `### Literal Labs` 小节，基于 `Qwen/Qwen3.5-9B` 的 1.58-bit 三值 9B VLM；明确标注自动门控非 OSI 许可 `literal-labs-non-production-1.0`，仅限研究/评测/个人使用、非开源且不可商用生产）；**Tencent WeMM-Embedding-Omni**（2026-12-09 `arXiv:2612.15097` 新增 `### Tencent (WeChat Vision) 🇨🇳` 与嵌入对比表行，0.9B–35B-A3B 全模态嵌入、64–4096 维、权重 Apache-2.0、代码仓库 `LICENSE` 为带腾讯前缀的 Apache-2.0）。
- **协议、框架、安全、网关、技能与网页数据** — **Personal Agent Protocol (PAP)**（2026-10-06 Meta + Sierra 开放标准草案，Arcjet 于 12 月 10 日采纳）；**Avernet**（`inclusionAI/Avernet`，🇨🇳 蚂蚁集团 Apache-2.0 分布式多智能体协同平台；上下文/记忆与集群能力仍在规划，蚂蚁生产数据为厂商自报）；**Security Architect Agent for AWS (SA3)**（`awslabs/security-architect-agent`，2026-12-10 AWS 官方 Apache-2.0 AWS SRA 对齐 MCP 服务器）；**Runlayer**（2026-12-10 ICONIQ 领投 9,000 万美元 B 轮，商业企业级 MCP/Agent 安全治理控制层）；**Arcjet**（`arcjet/arcjet-js`，Apache-2.0 SDK + 2026-12-10 影子 AI 发现、MCP 清单、PAP 身份核验、审核与密钥/PHI 检测套件）；**OrcaRouter Lite**（`Continuum-AI-Corp/OrcaRouter-Lite`，MIT `v0.1.1` 自托管 BYOK LLM 路由器与菜单栏网关）；**stitch-skills**（`google-labs-code/stitch-skills`，Google Labs 官方 Apache-2.0 Stitch MCP 技能库）、**sf-skills**（`forcedotcom/sf-skills`，Salesforce 官方 Apache-2.0 Agentforce 技能集）与 **khazix-skills**（`KKKKhazix/khazix-skills`，🇨🇳 MIT 社区 7 项中文技能合集）；**World Monitor**（`koala73/worldmonitor`，AGPL-3.0 实时全球情报仪表盘及 REST API / MCP 服务器）。
- **编程、仿真、基准、桌面/浏览器、个人、企业、托管、SRE、医疗与评估** — **Emdash**（`generalaction/emdash`，Apache-2.0 `v1.2.19` 并行 Git worktree 编程 Agent 桌面端）、**Cloudroom**（`davidondrej/cloudroom`，Apache-2.0 `gui-v199` 隔离云端沙箱运行时与 Mac↔云端会话迁移）与 **Monocode**（`hardbeat920/monocode`，MIT `v0.16.0` 多 CLI 编程 Agent 原生桌面 GUI）；**Atlas (World Labs)**（2026-12-08 `arXiv:2612.12474`，14B 自回归扩散世界模型，现通过 Web/API 提供，明确标注代码与权重计划 2027 年初发布且暂无许可）；**Mini-Frontier-Lab (MFL)**（`facebookresearch/mini-frontier-lab`，2026-12-10 `arXiv:2612.17333` CC BY-SA 4.0 论文 / MIT 代码，29 项 8-GPU AI 研究任务，最佳 3.4% pass@1）；**Open Computer Use (Qwen)**（`QwenLM/open-computer-use`，🇨🇳 Apache-2.0 MCP 桌面运行时，`cua-driver-rs-v0.31.0` 预发布 2026-12-11，保留开发快照、macOS 崩溃排查与未签名二进制说明）；**Tencent BrowserSkill**（`Tencent/BrowserSkill`，🇨🇳 MIT `cli-v0.6.0` 真实已登录浏览器桥接与 `bsk mcp`，Firefox 支持已于 2026-12-11 合并但未打版）；**LangBot**（`langbot-app/LangBot`，🇨🇳 Apache-2.0 多 IM 聊天 Agent 平台）；**Conduct**（2026-12-10 1 亿美元 B 轮、估值 13.5 亿美元，商业企业 IT 智能体平台）；**Encore Cloud SDK**（`encoredev/encore`，2026-12-09 MPL-2.0 Cloud SDK 及 600 万欧元 Seed+）；**Grafana O11y-1 Flash**（2026-12-10 Apache-2.0 27B 可观测性 VLM）；**LingSante-3.1-flash**（🇨🇳 2026-12-10 `arXiv:2612.16318`，蚂蚁集团 MIT 560B/25B 1M 上下文医疗 MoE，仅供研究与评估、非医疗器械）；**Grafana Gavel-1（Gavel-1 Flash 5B 与 Gavel-1 Nano 2B）**（2026-12-10 Apache-2.0 Agent 会话评判模型及托管私测版）。

**~变更**

- **官方 SDK、CLI 与框架版本更新** — 升级 **Claude Code** `v2.1.345` → **`v2.1.346`**（2026-12-11，macOS `sandbox.allowNewRepositories`、插件卸载警告、超 50K 后台 MCP 结果落盘、自身二进制只读沙箱）、**Claude Agent SDK** TypeScript `v0.3.345` → **`v0.3.346`** 与 Python `v0.2.191` → **`v0.2.192`**（2026-12-11）、**GitHub Copilot CLI** `v1.0.124` → **`v1.0.125`**（2026-12-11 稳定版；ACP 回合内免取消追问、`copilot sessions list --json`）、**Microsoft Copilot SDK** `v2.0.11` → **`v2.0.12`**（2026-12-11 稳定版；显式开启图像生成配置稳定、内置研究改优先 GPT-6.1 Terra、.NET `GHSA-jhxf-6qff-p2jg` 修复）、**Pydantic AI** `v2.80.0` → **`v2.81.0`**（2026-12-11；`BedrockAgentCoreSandbox`、Pax 实时插件加载、弃用 `clai`）、**CrewAI** `1.15.51` → **`1.15.52`**（2026-12-11；对话式智能体结束实验、`crewai flow states`）、**Agno** `v3.3.2` → **`v3.3.3`**（2026-12-11；`MCPTools(pause_on_elicitation=True)`、`agno[msteams]`、持久队列断点续跑）、**LangGraph CLI** **`cli==0.5.1`**（2026-12-11，LangGraph 库维持 **`1.3.2`**）、**Qwen Code** **`v0.29.9`**（2026-12-10）及 **MCP Python SDK** **`v2.3.0`**（2026-10-02）。
- **平台更新、计费预告与退役** — 补充 **Gemini 4 缓存写入计费预告**（2026-12-11 宣布、**2027-01-12** 生效：缓存写入按基础输入价 `1.25×` 计费、最低 5 分钟 TTL 享受 `0.05×` 读取折扣、支持单次请求 `cache_control` 退出、Gemini 4 显式缓存仍不支持）；在反推荐表与时间线记录 **Claude Cowork Dispatch 退役**（2026-12-11），在时间线记录 **Claude 状态页按请求成功率计量**（2026-12-11）；补充 **Sakana Fugu** 12 月 11 日 **Sakana AI × 日立战略联盟**（`Sakana Fugu Cyber` 与 `Sakana Sawara`）、**Perplexity Agent API** 12 月 10 日 GA **托管 Chrome 浏览器工具**、**Kilo Code** 配套 **Kilo Desktop**（2026-11-17 GA、`1.0.1` 2026-12-07，注明 `Kilo-Org/kilo-desktop` 为 `NOASSERTION` 而非 MIT）、**Qwen-SVG** 论文 `arXiv:2612.15631`（CC BY 4.0 仅论文）与 **CodeAudio**（严格保留无权重/代码/API/LICENSE 提示），以及 **MiniMax Code** 报告 `arXiv:2612.13801`（厂商自报省 57% token）。
- **PR 处理、未收录与待核验暂缓** — 依据 `CONTRIBUTING.md` 并发提交、三语同步与可核验规则拒绝关闭 PR **#162**（`CareerBoom MCP`，`@careerboomAI`；5 天 100+ 仓库 126 个 PR、仅改英文、0 星文档仓库对应鉴权专有服务）。未收录 **Goodfin MCP**（商业财富连接器通稿，缺乏独立技术实质与第三方采用证据）、社区微调 **Qwen4-35B-A3B-Unbound** 及低于门槛/异常刷星仓库（**Hronika** 6★、**OpenMachine** 54★、**Ampup Memory** 33★、**Dossier** 2★、**all-uncensored-ai** 单日异常暴涨）。继续暂缓待核验/受阻/内测线索：**MiniMax MIM**（`minimax.cn/news/mim` TLS EOF 且仅受邀内测无模型卡）、**富士通 Kozuchi PHOTON 35B A3B**（`global.fujitsu` HTTP 429 限流）、**Kimi Flash / Kimi Work 3.2.33**（`platform.kimi.com/docs/changelog` 无 12 月发布）、**Meta WhatsApp 12 月 14 日第三方 AI 限制 / Instinct**、**Meta Muse on Messenger**、**9 家公司后量子密码联合声明**、**`llama.cpp` / `n8n` 二手 CVE 摘要**、**Atria Dawn Preview**、**Pomelli**、**小米 MiMiMo**（仅架构论文）、**字节 Seedance 2.6/3.0**、**Shoal / Demi / Pi Bot**、**TRACE Act** 及早间暂缓的预发布标签与未核验项。

### 2026-12-11 (Desk audit) — 翻译选项改为 Qwen4-Max、长上下文改为 Fable 5.2、许可单元格、MAI Realtime 计费、Sora 视频替代

**~变更**

- **场景指南** — 翻译与本地化选项改为 **Qwen4-Max**（`qwen4-max`），即阿里巴巴当前旗舰。Qwen3.8-Flash 是成本优先模型，可下载的 Qwen3.8 权重不是这款旗舰（[qwen4-max](https://www.alibabacloud.com/help/en/model-studio/qwen4-max)、[文本生成](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)；核对于 2026-12-11）。长上下文的 Fable 选项改为 **Claude Fable 5.2**（`claude-fable-5-2`，1M 上下文，2026-11-09 发布）。Fable 5.1 仍列有 1M 窗口，并且是另一个模型（[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)、[模型总览](https://platform.claude.com/docs/en/models/overview)；核对于 2026-12-11）。
- **对比表** — Open Interpreter 行改为面向低成本模型的编程智能体，计算机使用是 QA 技能，许可为 Apache-2.0，边界是 macOS、Linux 与 Windows 上的原生 OS 沙箱（[LICENSE](https://github.com/openinterpreter/open-interpreter/blob/main/LICENSE)、[README](https://github.com/openinterpreter/open-interpreter/blob/main/README.md)）。个人助手表与自托管表中的 OpenClaw 许可单元格改为 MIT（[LICENSE](https://github.com/openclaw/openclaw/blob/main/LICENSE)）。R2R 改为 MIT（[LICENSE.md](https://github.com/SciPhi-AI/R2R/blob/main/LICENSE.md)）。Screenpipe 使用商业许可，见仓库 LICENSE.md（[LICENSE.md](https://github.com/screenpipe/screenpipe/blob/main/LICENSE.md)）。TensorRT-LLM 为 Apache-2.0，另加列明内核上的 NVIDIA Software License Agreement（[README](https://github.com/NVIDIA/TensorRT-LLM/blob/main/README.md)、[LICENSE](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE)）。MAI Realtime 1 备注写明 Foundry 限量访问预览在公开预览前不计费，开始计费后基础价为每音频分钟 $0.01，推理另行计费（[博文](https://microsoft.ai/news/introducing-mai-realtime-1/)）。
- **反选** — Sora API 的 Use Instead 单元格写明 **Kling 3.0**、Gemini API 上的 **Gemini Omni 1.2 Flash**，或仅在 Gemini Enterprise Agent Platform 上的 **Veo 3.1**。Gemini API 的 Veo 3.1 预览模型 ID 已于 2026-10-22 关闭（[弃用表](https://aistudio.google.com/docs/deprecations)、[Veo](https://aistudio.google.com/docs/veo)）。

### 2026-12-11 (AM) — 晨间更新：MCP Servers v2.8.0 安全修复、Anthropic Model 7 风险报告与工作论文 2026-04、Microsoft MAI 家族、Upstage Solar Mini 4.5、Inco Splash / DFlash 2、NVIDIA Sigma 与 UserSim、Exgentic、Project Chrysalis、GitHub Copilot 12/10 更新、中文生态与 PR #161 处理（en/zh/ja）

目录在每种语言中从 1,371 条增至 1,392 条（基础模型、多模态、框架、工具集成、安全、本地运行时、编程 Agent、Physical AI、仿真、基准测试、DevOps/SRE、评估与论文共 +21 条），并同步更新语音与音频模型对比表（+2 行）、文档解析对比行、场景指南 Codex 版本锁定、反推荐表 OpenAI 下线状态注记、2026 AI 时间线及三语更新日志。依据 `CONTRIBUTING.md` 拒绝并关闭跨库批量推广 PR **#161**（Floo；2026-12-09..11 在 100+ 仓库提交 562 个 PR），当前未处理 PR 为 0、未关闭 Issue 为 0。

**+新增**

- **基础模型与多模态** — **Microsoft MAI Ignite/12 月发布波次**（`### Microsoft (MAI)` 新增 5 款）：**MAI Transcribe 2.5**（2026-12-03，65 语种、最多 1 万关键词、`$0.10`/音频小时，厂商自报 <6 秒/小时）、**MAI Code 2 与 MAI Code 2 Flash**（2026-11-17）、**MAI Cyber 2 Flash**（2026-11-17，厂商自报 CyberGym-E2E 92.3% 对比 GPT-6 Astra 91.5%，成本 <2%）、**MAI Realtime 1**（2026-11-17，语音到语音起价 `$0.01`/音频分钟；与 MAI Transcribe 2.5 一并加入语音与音频对比表）以及 **MAI Image 2.7 与 MAI Image 2.7 Flash（含 Canvas）**（2026-11-17，Microsoft Foundry 公测，约 `$35`/千张）；**NVIDIA Nemotron-Labs-Sigma（3B / 8B）**（2026-10-05 HF 权重 / `arXiv:2610.02665`，NeurIPS 2026 展示，连续空间扩散语言模型，`nvidia-nemotron-open-model-license`）；**Upstage Solar Mini 4.5（`solar-mini-4-5`）**（2026-12-03 GA，新增 `### Upstage` 子节，34B/3B MoE、524K 输入、`$0.10/$0.40` 每百万、2026-12-15 UTC 前 1 折优惠、基准成绩为厂商自报）；**SenseNova-Realita V1.0**（🇨🇳 2026-12-10 商汤实时流式音视频数字人，最长 24 小时连续生成，Apache-2.0 代码 / 权重另附条款）。
- **框架、本地运行时、工具、安全与编程** — **JiuwenSwarm（WorkSwarm）**（`openJiuwen-ai/jiuwenswarm`，🇨🇳 Apache-2.0，`v0.2.10`，8.2K+ stars，Leader/Teammate 蜂群、Swarmflow、MoA 多模型编排、A2A/E2A/MCP 与主流 IM 渠道）；**Inco Splash（`incoai/splash`）与 Inco AI**（Apple 芯片 Apache-2.0 推理引擎 + 2026-12-08 宣布 4,500 万美元种子轮）；**DFlash / DFlash 2（`z-lab/dflash`）**（MIT 分块扩散并行投机解码草稿模型，支持 SGLang/vLLM/MLX，`arXiv:2602.06036`）；**GitHub Issue Artifacts（`gh issue artifact`）**（2026-12-10 Free/Team/Enterprise Cloud GA；GHES 3.25；数据驻留 2027 年初）；**GitHub Desktop 4.0**（2026-12-10 GA，按账号作者身份与 Copilot 辅助提交）；**Anthropic 对齐与自动化 AI 研发风险报告更新（“Model 7”）**（2026-12-10 RSP 风险更新，自动化 AI 研发风险由 `low` 升至 **`uncertain`**，失对齐维持 `low`，下代前沿预训练仍延至 1 月）；**GitLab 工作项 `ai-context` 隐藏区块（MR !240378）**（2026-07-08 随 GitLab 19.2 合并，2026-12-10 社区热议；针对隐藏 HTML 指令通道的客观安全提示）。
- **Physical AI、仿真、基准、SRE、评估与论文** — **OpenETA / ETA0-27B**（`OpenMOSS/OpenETA`，🇨🇳 2026-11-30 / 12-08 双系统 v2，Apache-2.0 27B 具身任务智能体 + 约 1.92B DFlash2 草稿权重，支持单卡 RTX 5090 vLLM 部署）；**Real2Worlds2Real**（`arXiv:2611.31098`，2026-11-23 仅论文的智能体 Real2Sim2Real 框架，无公开代码仓库）；**Exgentic 与 Open Agent Leaderboard**（`Exgentic/exgentic`，Apache-2.0 IBM Research NeurIPS 2026 评测框架与榜单，`arXiv:2602.22953`）；**Google Cloud Project Chrysalis**（2026-10-22 受治理自进化 SRE 研究参考架构；明确标注故障缓解指标来自模拟场景）；**NVIDIA NeMo User Sim**（`NVIDIA-NeMo/UserSim`，Apache-2.0 NeurIPS 2026 人口普查画像用户模拟器）；**Anthropic 工作论文 No. 2026-04：《递归自我改进与 AI 进展速度》**（2026-12-10，代表作者观点，配套 `acceleration-in-ai-capabilities`）。仅在时间线补充 **Ai2 下一代 Olmo（72.6B / 4.1B MoE）** 2026-12-10 NeurIPS 预览（明确未发布权重）。

**~变更**

- **安全与版本锁定** — 升级 **MCP Reference Servers** `v2.7.0` → **`v2.8.0`**（2026-12-11 安全版本：`mcp-server-fetch==2026.12.11` 修复 `GHSA-hv7x-73r7-c6pf` 并完成 `GHSA-3xw7-4r9f-3qf8`，`@modelcontextprotocol/server-filesystem@2.4.3` 完成 `GHSA-xchx-7969-4mm4`，`mcp-server-git==2026.12.11` 遵循 Git `safe.directory` 并将 `git_merge`/`git_checkout` 标为 `destructiveHint: true`）、**Claude Code** `v2.1.341` → **`v2.1.345`**（2026-12-10）、**Claude Agent SDK TypeScript** `v0.3.341` → **`v0.3.345`**（2026-12-10）与 **Python** `v0.2.190` → **`v0.2.191`**（2026-12-10，仅含 PyPI 说明标签）、**OpenAI Codex CLI** `rust-v0.176.0` → **`rust-v0.177.1`**（2026-12-11，功能说明见 `rust-v0.177.0`；同步更新目录与场景指南）、**OpenClaw** `v2026.12.7` → **`v2026.12.8`**（2026-12-10，115 PR 稳定性与安全补丁，拒绝 `?token=` 媒体鉴权、`/pair` 需 `operator.admin`、阻止预览门户指向本地 Gateway 端口并解除 Node MCP 128 工具上限）、**OpenHands** `v1.52.0` → **`v1.53.0`**（2026-12-11，支持编辑/删除 Automate 自定义事件源）以及 **Hermes Agent** `v1.0.0` → **`v1.0.2`**（2026-12-11，补发桌面端构建与 `hermes import` 路径限制）。
- **平台补全与关停日状态核对** — 在基础模型、反推荐表与时间线如实核对 **OpenAI `gpt-5` 家族（`gpt-5`、`gpt-5-mini`、`gpt-5-nano`、`gpt-5-pro`）与 `o3` / `o3-pro`** 2026-12-11 实时状态（`developers.openai.com/api/docs/models/all` 已将六者标为 **Shut down**，而 `developers.openai.com/api/docs/deprecations` 仍在 Upcoming 中列为 `Deprecated`）；在 **OpenAI ChatGPT Dots** 补充 2026-12-02 面向全球 Plus 及 EEA/英国/瑞士的 GA 扩容；在 **GitHub Copilot** 补充 12/10 **编程式工具调用**（公测）与 **图像生成 GA**（GPT Image 2.5 Flare）；在 **PaddleOCR**（`v3.8.0`）与文档解析对比行补全 **PaddleOCR-VL-1.8**（`arXiv:2612.04209`，0.9B + `PP-DocLayoutV4`，+8 种少数民族文字）；修复 **ROLL** 2 处新增 404 死链（`github.com/alibaba/ROLL` 与 `v0.4.0` 于 2026-12-11 返回 404 → 改指 `arXiv:2506.06122`）。
- **PR 处理与暂缓线索** — 依据 `CONTRIBUTING.md` 并行提交规则拒绝并关闭 PR **#161**（`Floo`，`@pdonohoe02`；累计 1,080 个 PR / 2026-12-09..11 跨 100+ 仓库提交 562 个 Floo PR；`getfloo/floo-cli` 1 star）。继续暂缓未达门槛/未核实/预发布线索：**Acestes Agent**（`BradPerbs/acestes-agent`，81 stars、非 OSI fair-code、V2EX 主动发现未达 100-star 门槛）、**MAI Code 2.1**（尚无 `microsoft.ai` 一手发布）、**Kimi Work** 12/11 扩展（`kimi.com/work` 跳转至 SPA，仅二手报道）、**Kimi Flash**、**LogicOrigin**、**Helm.ai Open Box**、**PyRUA-Coder 1.0**、**GoodCodeBench**、**Dotmail / Dots 外呼**、**Grok 4.8**、**GPT-6.3 Astra**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Midjourney V9**、**Nori SuperNori**、**Agent Arena**、**信通院方升**、**Meta Muse 登陆 Messenger**、**Instinct RCS** 以及预发布标签（`Codex rust-v0.178.0-alpha.*`、`OpenClaw v2026.12.9-beta.3`、`Copilot CLI v1.0.125-*`、`Gemini CLI` nightly、`Graphiti v1.0.0rc1`、`Vercel ai@6.0.346`）。

### 2026-12-10 (PM) — 晚间更新：Claude Duet、Gemini Transcribe 1 / Live 1、AlphaFold Kinome、Qwen-SVG、Ling-3.2-flash、Nanbeige4.3-3B、DeerFlow 2.0、A2UI 1.0、Cloudflare Search for Agents、ibisOffice、CivBench 与 12 月下线公告（en/zh/ja）

目录在每种语言中从 1,354 条增至 1,371 条（基础模型、多模态、协议、框架、工具集成、网页搜索与数据、Physical AI、基准测试、个人 Agent、科学与生命科学、学习资源及中国生态共 +17 条），并同步更新语音与音频模型对比表（+2 行）、场景指南版本锁定、2026 AI 时间线及三语更新日志。已确认当前无未处理 PR（0）与未关闭 Issue（0）。

**+新增**

- **个人 Agent、多模态与科研** — **Claude Duet**（2026-12-10 结束研究预览、免候补名单；Pro/Max/Ultra/Team 可用，不含 EEA/英国/瑞士；Team 套餐将于 **2026-12-17** 自动开启）、**Gemini Transcribe 1（`gemini-transcribe-1`）**（2026-12-10 GA 批处理语音转写：最长 8 小时、93 语种、15 分钟 8 说话人分离、每百万 `$1.25/$7.50` 约 `$0.0032/分`，较 `3.5-transcribe` 降价 37%，免费档用于改进 Google 产品）、**Gemini Transcribe Live 1（`gemini-transcribe-live-1`）**（2026-12-10 GA 流式语音识别：88 语种、8/16 kHz PCM、10 分钟会话、每百万 `$2.50/$15.00` 约 `$0.0064/分`，并于语音与音频对比表新增 2 行）、**QVAC TranscribePsy2**（2026-12-10 Tether AI Research 端侧 `0.6B` 与 `250M-EU-sub` ASR，明示 HF `Apache-2.0` 与博客“仅供研究与教育用途”表述冲突及厂商自报 WER）、**Qwen-SVG**（2026-12-09/10 阿里研究报告与样例仓库，明确标注无权重、无推理代码、无 API、无 LICENSE 文件）、**火山引擎知识视频 Agent**（火山方舟 Managed Agents `knowledge-video` 会话/SSE API，服务端编排 DeepSeek、Seedream 与 Seedance）以及 **AlphaFold Kinome**（2026-12-10 DeepMind 联合 EMBL-EBI 开放 6 个物种超 1.5 亿条非商业预测 + Google Antigravity Science Skill；未开源模型权重）。
- **模型、协议、框架、工具、网页数据、具身、基准与工程手册** — **Ling-3.2-flash**（2026-12-08 蚂蚁集团 MIT 560B/25B 原生多模态 MoE，1M 上下文，FP8 权重约 575 GB / 需 8×141 GB 级 GPU）、**Nanbeige4.3-3B**（2026-12-08 Apache-2.0 Looped Transformer，3B 非嵌入 / safetensors 总计约 4.17B，需 `trust_remote_code=True`）、**Seed-Evolving（`doubao-seed-evolving`）**（字节跳动火山方舟 Agent/Coding 滚动模型 ID；2026-06-23 首发，2026-11-05 最新调优）、**Google A2UI 1.0**（2026-11-11 GA Apache-2.0 开放生成式 UI 协议与原生渲染器）、**DeerFlow 2.0**（字节跳动 MIT 超级智能体框架；2026-02-28 2.0 重写，2026-11-04 `v2.2.0`）、**Cloudflare Search for Agents**（2026-11-25 GA 一键式 `/.well-known/search` Markdown API，支持 `GET`/HTTP `QUERY`）、**ibisOffice**（`ibisjp/ibis-office`，🇯🇵 AGPL-3.0 `v0.8.11` Rust/GPUI 办公套件，内置 stdio/HTTP MCP 服务器）、**SageVLA-A2**（🇨🇳 ⚠️ Unverified；2026-12-03 上海 AI Lab `arXiv:2612.06090`，基础权重 `CC BY-NC-SA 4.0` 且代码仓 `NOASSERTION`）、**CivBench（`civ6-mcp`）**（MIT NeurIPS 2026 76 工具 MCP 长周期基准，`arXiv:2609.02459`）以及 **Anthropic *Unhobbling Agent Harnesses***（2026-12-08 Lance Martin 于 `claude.dev` 发布的工程手册，附 `harness-audit` / `prompt-audit`）。

**~变更**

- **版本锁定与平台更新** — 升级 **LangGraph** `1.3.1` → **`1.3.2`**（2026-12-10，Pregel 接入 `TranscriptChannel`、`meteorjson`、`langgraph-sdk>=0.4.16`）、**OpenAI Codex CLI** `rust-v0.175.0` → **`rust-v0.176.0`**（2026-12-10，默认直接向用户请求审批、归档会话搜索/恢复、多图粘贴，同时保留 `rust-v0.175.0` 移除 `codex cloud`/`apply` 的说明）、**OpenHands** `v1.51.0` → **`v1.52.0`**（2026-12-10，扩展 Marketplace 与团队过滤，保留 Agent Canvas beta 说明）、**goose**（`aaif-goose/goose`）`v1.62.0` → **`v1.63.0`**（2026-12-10，Anthropic 默认 Claude Sonnet 5.5、精简 ACP 二进制与 rustls 后量子密钥交换，同步更新目录与场景指南）及 **LiveKit Agents** `1.8.0` → **`livekit-agents@1.9.2`**（2026-12-10，支持 Gemini Live Translate 与 Transcribe 1 / Live 1）；将 **GitHub Copilot CLI `v1.0.124`**（2026-12-09）过时的“预发布版”文案更正为**稳定版**（保留 Linux Computer Use root 下 Chromium 无沙箱提示）；在 **MCP 可预期发布周期** 补充下一目标规范 **`2027-03-30`**（2027 年 3 月 30 日，已发布规范维持 `2026-07-28`）；更新 **Exa** 的 **5 亿美元 D 轮融资（估值 70 亿美元）**（2026-12-09）。
- **弃用、死链修复与生命周期修正** — 将 **`gemini-omni-1.1-flash`** 在 AI Studio 中弃用并自动路由至 `gemini-omni-1.2-flash` 的生效日期从 `2026-12-03` 修正为 **`2026-12-10`**（`changelog.md`）；记录 **QwenCloud `decision-model-preview`** 将于 **2026-12-14** 停止服务（2026-11-28 公告，无替代模型）；记录 **Moonshot `kimi-k2.6`**、**`kimi-k2.7-code`** 与 **`kimi-k2.7-code-highspeed`** 已停止向新注册用户提供，并预计于 **2026 年 12 月底**全面下线 API（11 月 1 日前注册账号保留访问至下线）；记录 **腾讯 `hy4-preview`** 别名已于 **2026-12-07** 下线（自动切换至 `hy4`）；修复 2 处新增 404 死链（**Microsoft Copilot Studio** → `learn.microsoft.com/en-us/microsoft-copilot-studio/`，以及 **OLEG x402 Audit Tools** 在 `foredstudio/oleg-x402-tools` 返回 404 后改指 `x402.fored.id/llms.txt`）。
- **未收录 / 暂缓** — 依据 `CONTRIBUTING.md` 主动策展门槛暂缓未达星标线的仓库 **Marionette**（`nt-cubic/Marionette`，46 stars）、**AnonHub**（`awoaCrim/AnonHub`，10 stars）与 **SWE-Chain**（`CUHK-ARISE/SWE-Chain`，17 stars）；继续将未核实/受阻线索保留在待验证清单外（Grok 4.8、富士通 Kozuchi PHOTON 35B A3B [HTTP 429]、Midjourney V9 [403/登录墙]、Nori SuperNori [403]、Agent Arena [Cloudflare]、Meta Muse 登陆 Messenger、Instinct RCS、Rivian 2027、ChatGPT Dots 外呼/Dotmail、DeepSeek IPO 传闻、美国众议院法案推文、Simplefold2、Phai-A1-35B-1M [许可未确认]、信通院方升 [微信验证]、OpenSandbox AAIF、Juice-1、MiniMax M4 开源权重、GLM-5.5 及 Codex `rust-v0.177.0-alpha.7`/`rust-v0.178.0-alpha.1` 预发布版）。

### 2026-12-10 (Desk audit) — 当前模型默认、DeepSeek 视觉与高峰时段、Qwen4、Gemini 4 Carbon、反选替代

**~变更**

- **场景指南** — 复杂推理改为比较 **GPT-6.2 Astra**、**Claude Fable 5.2**、**Claude Opus 5.5**、**GPT-6.2 Sol** 和 **Gemini 4 Carbon**。编程基线为 **GPT-6.2 Sol**，更难的任务交给 **GPT-6.2 Astra** 或 **Claude Fable 5.2**。OpenAI 生态默认改为 **GPT-6.2 Sol** 与 **GPT-6.2 Astra**。Anthropic 写明 **Claude Fable 5.2**（`claude-fable-5-2`）。Gemini 生态默认改为 **Gemini 4 Hydrogen**、**Gemini 4 Neon** 和 **Gemini 4 Carbon**（[最新模型](https://developers.openai.com/api/docs/guides/latest-model)、[GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)、[Fast 模式](https://platform.claude.com/docs/en/build-with-claude/fast-mode)、[选型指南](https://aistudio.google.com/docs/choosing-a-model)；核对于 2026-12-10）。
- **DeepSeek 高峰时段** — 低成本推理、最便宜的工具调用，以及压低 API 成本这三处，高峰改为 UTC 01:00–04:00 与 06:00–10:00，限于周一至周五，不含中国法定节假日。周末和这些节假日全天为低谷（[价格](https://api-docs.deepseek.com/quick_start/pricing/)；核对于 2026-12-10）。
- **Qwen4** — 中文 Agent 与中国市场的默认改为 **Qwen4-Max**（`qwen4-max`）。MIT/Apache 与自托管宽松许可场景加入 **Qwen4-35B-A3B**（Apache-2.0；模型卡在 35B 之外还存储 20B n-gram 嵌入和 2B MTP）（[文本生成](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)、[权重](https://huggingface.co/Qwen/Qwen4-35B-A3B)；核对于 2026-12-10）。
- **对比表** — 新增 **Gemini 4 Carbon** API 行（$4.00 / $20.00，缓存输入 $0.20，不在免费档）。GPT-6.1 Terra 备注改为缓存输入 $0.05，以及超过 272K 时输入/缓存 2 倍、输出 1.5 倍。DeepSeek V4.1-Flash 在 API、本地和中文表中的模态改为文本与图像。本地 Qwen4 模态加入视频。GLM-5.4 加入视频与文件。GLM-5.3-Flash 的上下文改为 1M。Veo 3.1 写明 Gemini API 预览已于 2026-10-22 关闭。图像行名称改为 `gpt-image-2.6-sunburst` / `gpt-image-2.6-flare`（[Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon)、[OpenAI 价格](https://developers.openai.com/api/docs/pricing)、[DeepSeek 价格](https://api-docs.deepseek.com/quick_start/pricing/)、[Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B)、[Z.ai 价格](https://docs.z.ai/guides/overview/pricing)、[GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)、[Veo](https://ai.google.dev/gemini-api/docs/veo)、[图像生成](https://developers.openai.com/api/docs/guides/image-generation)；核对于 2026-12-10）。
- **反选** — `o3` 对应 `gpt-6.2-sol`，`o3-pro` 对应带 `reasoning.mode: pro` 的 `gpt-6.2-sol`，`o4-mini` 对应 `gpt-5.6-terra`。`gpt-5` 家族分别对应 `gpt-6.2-sol`、`gpt-6.1-terra`、`gpt-6-luna`，以及带 `reasoning.mode: pro` 的 `gpt-6.2-sol`。Sonnet 4.5 已于 2026-11-30 在 Anthropic 运营平台退役，在 Amazon Bedrock（`bedrock-runtime`）上仍作为已弃用模型提供（[OpenAI 弃用表](https://developers.openai.com/api/docs/deprecations)、[Anthropic 弃用说明](https://platform.claude.com/docs/en/about-claude/model-deprecations)；核对于 2026-12-10）。

### 2026-12-10 (AM) — 晨间更新：Google AI Ultra 编程 Agent 试点、FLUX 3.1 Video、Ideogram 4.6 Dev、Magenta RealTime 3、SPECTER3、中日模型、本地运行时与 12 月 11 日 ChatGPT 退役（en/zh/ja）

目录在每种语言中从 1,323 条增至 1,354 条（基础模型、多模态、协议、IDE、工具、安全、本地运行时、网页数据、编程 Agent、Physical AI、仿真、基准测试、浏览器 Agent、个人 Agent、企业平台、AI 研究工具与论文共 +31 条），并同步更新嵌入模型对比表、2026 时间线、修复 `README.ja.md` 语法与徽章一致性及三语更新日志。

**+新增**

- **模型、多模态与科研** — **NVIDIA Nemotron 4（Super/Ultra/Lightning）与 Nemotron 3.5 Decision**（12 月 1 日 GTC 华盛顿大会路线图，Nemotron 4 Super 计划 2027 年初推出）、**Swallow LLM（`GPT-OSS-Swallow` 与 `Qwen3-Swallow`）**（东京科学大学 / AIST，Apache-2.0）、**NEC cotomi v3**（入选日本数字厅“Gennai”政府 AI 试用）、**ZGCM-1.5-27B**（🇨🇳 Apache-2.0，`arXiv:2612.09708`，附刷榜副作用提示）、**SenseNova U1.6 8B**（🇨🇳 商汤 Apache-2.0 统一 MoT 原生自纠错生图/编辑）、**FLUX 3.1 Video**（2026-12-09，BFL 多参考有声视频 API）、**Magenta RealTime 3**（2026-12-08，2.3B 实时音乐伴奏，Apache-2.0 代码 / CC BY 4.0 权重）、**SPECTER3**（2026-12-08，Ai2 Apache-2.0 科研/专利嵌入 + 嵌入对比表新行）、**Workspace Models**（CoRL 2026，`arXiv:2609.20820`）以及 **Anthropic 预训练数据失对齐研究笔记**（2026-12-09）。
- **编程、IDE、本地运行时、工具、协议与网页数据** — **Google AI Ultra 第三方编程 Agent 试点**（2026-12-09 至 2027-01-09，7 家合作工具，仅个人 Ultra）、**Orca**（`stablyai/orca`，MIT 编程 Agent 舰队编排）、**Qoder (Qoder CN)**（🇨🇳 `0.6.1`–`0.6.8` 阿里专有智能体工作台）、**OpenDesign**（`nexu-io/open-design`，Apache-2.0 协作式 AI 设计工作区）、**Magnitude**（`magnitudedev/magnitude`，Apache-2.0 GPU/内存/SSD 本地 Rust 推理引擎）、**mcpfs**（`openai/mcpfs`，Apache-2.0 Linux FUSE/virtio-fs MCP 开发者演示）、**sculta**（`wrong-nebula/sculta`，GPL-3.0 纯 Rust B-rep 3D MCP 引擎；`forma` 重定向至此）以及 **Agent Reach**（`Panniantong/Agent-Reach`，MIT，附 Chrome 登录态复制、非官方抓取及 PyPI 同名包提示）。
- **安全、Physical AI、仿真、基准、浏览器、个人与企业** — **NVIDIA Model Risk Bench**（12 月 1 日，联合 Microsoft 与 Open Secure AI Alliance）、**Microsoft "AI Safety Can't Wait"**（12 月 8 日政策白皮书）、**Decepticon**（`BitterSecurity/Decepticon`，Apache-2.0 授权红队 Agent）、**ARTEX**（`BaaRai/ARTEX`，AGPL-3.0 授权渗透测试社区延续版；`Autumn-27/ARTEX` 已 404）、**Kairos 3.2 / 开悟世界模型 3.2**（🇨🇳 Apache-2.0 14B 世界动作模型，`arXiv:2612.00978`）、**Neso（机器人操作智能体）**（🇨🇳 ⚠️ 未核实；HF 权重 Apache-2.0，代码库缺 LICENSE，`arXiv:2612.02557`）、**SceneSmith**（MIT，ICML 2026 Spotlight，`arXiv:2602.09153`）、**StepShield**（NeurIPS 2026 时序护栏基准，`arXiv:2601.22136`）、**Karpo Decision 27B Act + `karpo-browser`**（Apache-2.0 System-1/2 浏览器栈，团队自测 Browserbase v2 84%）、**Meta Muse（个人 AI Agent）**（12 月 7 日欧盟应用与 WhatsApp GA）、**LobsterAI**（🇨🇳 网易有道 MIT 桌面 Agent，内置 DeepSeek Harness）、**AutoWonder**（🇨🇳 阿里云 MIT 软件交付平台，`1.4.1`）以及 **NEC cotomi Agent**（Microsoft Marketplace 商用 GA）。

**~变更**

- **平台、模型与 SDK 更新** — 补全 **Google Workspace Gemini Agent 与 Minis** 12 月 9 日 CEO 博文细节（管理员即日起可选启用 Claude Opus 5.5 / Sonnet 5.5，OpenAI 次周预览，注明来源的 Knowledge Catalog 指标及 Databricks/Snowflake 预览）；在 **Google AI Ultra** 中补充 12/9–1/9 编程 Agent 试点；补全 **Nano Banana 3** 官方 Gemini API 可提示密集视觉感知（实例分割、度量深度、3D 表面法线）与 2K/4K/8K 直接超分；更新 **Ideogram 4.6** 加入 12 月 9 日 **Ideogram 4.6 Dev** 9.3B 开放权重（非商用协议允许年营收 <100 万美元商用，Apache-2.0 代码）；更新 **GitHub Copilot** 加入 12 月 9 日代码审查严重级别过滤 GA 与 Office 画布编辑公测；更新 **Grok Bot** `v1.9.0` → **`v1.10.0`**（12 月 9 日）；在 Claude Security Center 条目补充 **Unified Claude CMEK GA**（12 月 9 日）；版本锁定更新：**Mastra** `@mastra/core@1.88.0` → **`1.89.0`**（12 月 10 日）、**LangGraph** `1.3.0` → **`1.3.1`**（12 月 10 日）、**OpenClaw** `v2026.12.6` → **`v2026.12.7`**（12 月 9 日，保留 `41→42` 数据库备份提示）、**OpenAI Go SDK** `v4.4.0`、**OpenAI Java SDK** `v5.0.1`、**Superpowers** `v6.3.0` → **`v7.0.2`**，并在 **Agents' Last Exam (ALE)** 中补全 `rdi-berkeley/agents-last-exam` 与 `arXiv:2606.05405`。
- **弃用与质量修复** — 记录 **2026-12-11** **ChatGPT 进阶/标准语音**选择器退役（实时视频/屏幕共享与朗读例外；非 API 关停）与 **Custom GPTs** 退役（FedRAMP 及获批延期企业延至 **2027-02-28**；迁移至插件，自定义 Actions 不迁移）；移除 **Ponytail** 过时的静态 `103,000+ stars` 文案；统一 en/zh/ja 三语 **Mistral Large 3** 描述（已由 GA 的 Mistral Large 4 取代）；刷新基准章节过时的审核日期（`2026-11-01` → `2026-12-10`）；修复 `README.ja.md` 语法错误（`をご読みください` → `をお読みください`）并在 `README.zh-CN.md` 与 `README.ja.md` 对齐 `Categories-38` 顶部徽章。
- **未收录 / 暂缓** — `antdigital-ai/LingDT-Decision-Fast-1.0`（HF 与魔搭均未声明许可证）、`SkyworkAI/SkyAudio-V1`（无许可证）、Midjourney V9（`docs.midjourney.com`/`midjourney.com` 返回 403 且 `updates.midjourney.com` 需登录）、12 月 9 日 Agent Arena Index（`arena.ai` 触发 Cloudflare 验证）、Meta Muse 登陆 Messenger（尚无 `about.fb.com`/`ai.meta.com` 官方发布页）、富士通 Kozuchi PHOTON 35B A3B 与 Takane（`global.fujitsu` 返回 HTTP 429）、Nori SuperNori（403）、`Omni-Reason-1`（偏离 Agent 主题的 CV 视频模型）、`AIGeeksGroup/MotionMamba2.0`（已评估，55 stars 为保持高信噪比暂缓）、`CoMemor`（90 stars 未达门槛）、`feder-cr/git-ai`（`NOASSERTION` 许可）、MiniMax M4 开源权重 / GLM-5.5 / World Labs Atlas / Grok 4.8（未发布）、仅见于镜像的 Product Hunt / Show HN 条目以及预发布标签（`Codex rust-v0.177.0-alpha.6`、`OpenClaw v2026.12.9-beta.2`、`Copilot SDK v2.0.12-preview.1`、`Gemini CLI v0.74.0-preview.0`、`OpenCode cli-rs-v0.1.0-preview.5`）。

### 2026-12-09 (PM) — 晚间更新：Workspace Gemini Agent 与 Minis、Claude Security Center 与异步工具、UK AISI 靶场评测、语音/具身/科研新品、安全版本锁定与 OpenAI 2027 API 下线时间表（en/zh/ja）

目录在每种语言中从 1,300 条增至 1,323 条（基础模型、工具集成、沙箱、安全、LLM 网关、编程 Agent、Physical AI、环境仿真、基准测试、浏览器 Agent、语音 Agent、移动端 Agent、企业平台与 AI 研究工具共 +23 条），并同步更新对比表、场景指南、2026 时间线、修复 `README.ja.md` 8 处历史字符缺陷、更新 `MAINTENANCE_BRIEF.md`（25 → 38 个分类）与 `.github/workflows/pr-spam-guard.yml`。

**+新增**

- **企业平台、网关与工具** — **Google Workspace Gemini Agent 与 Minis**（2026-12-09 GA；Personal Minis 陆续推出，带 `@agents` 账号的 Team Minis 预览）、**Gemini Managed Agents 控制台**（2026-12-08，Google AI Studio `Observe > Agents`）、**Concept (`Operator`)**（2026-12-08，a16z 领投 1,800 万美元种子轮）、**NEC cotomi Gateway**（2026-11-05 GA，机密信息脱敏 + 本地路由 + 成本优化）、**`gemini-api-cli`**（`v0.7.0`，2026-12-09，Decisions API 与默认 `gemini-nano-banana-3`）以及 **AgentPhone**（2026-12-09 GA，450 万美元种子轮，统一语音/短信 Webhook 与 MCP）。
- **模型、安全与编程** — **PLaMo 3.1 Prime**（2026-10-27 GA，云端与本地/封闭网络实时联网搜索与自主 Deep Research）、**GLM-5.3-FlashX 与 GLM-5.3-FlashX-Legal**（Z.ai API 价目表 `$0.37 / $0.075 / $1.25`）、**Claude Security Center 与企业安全管控**（2026-12-09 GA + IP 白名单 Admin API Beta + Managed Agents 自定义工具权限策略）、**UK AISI 网络靶场评测**（2026-12-08 政府评测，对比 Kimi K3.1 Pro 与 Claude Mythos 5 在 Doing Life / Doing Life Advanced / Zero Energy 上的表现）、**AWS Project Code Confidence (Project C2)**（re:Invent 2026 受邀预览，LLM + Lean/有界模型检验）以及 **Context Mode**（`v2.2.11`，Elastic License 2.0 ELv2 非 OSI 源码可用许可，35K+ stars）。
- **语音、移动端、浏览器、具身智能、仿真、科研与基准** — **Sophon-Realtime v2 (29B)**（`v2.0.0`，Apache-2.0 开放权重，2026-12-08）、**AmphionLive**（Apache-2.0 代码 + 0.6B–9B 模型与实时 Harness，`arXiv:2612.13684`）、**Qwen Audio Agent**（🇨🇳 Apache-2.0，`v2.2.0`，3.3K+ stars，`arXiv:2609.25195`）、**Phone Harness**（MIT，7.1K+ stars，含 `phone-harness/mcp`，美国组织）、**Dew Browser**（2026-12-03 GA，macOS 15+ Chromium/WebKit Agent 浏览器）、**SenseNova-RoboRSI**（🇨🇳 Apache-2.0 框架、RoboDojo 与 9B/27B 权重，1.4K+ stars）、**ELYZA Robotics**（2026-10-27 KDDI 集团 Physical AI 合资公司，300 亿日元研发投入）、**EdenLive**（Apache-2.0 24+ fps 世界模型实时生成渲染器，`arXiv:2612.11880`）、**Theta (Weight Space Labs)**（MIT 3B/1B/200M 权重空间基础模型）、**AI4Sci-Bench**（`arXiv:2612.13502`，CC BY-NC-SA 4.0）以及 **RSI-Exam 1.0**（MIT，`arXiv:2612.12838`）。

**~变更**

- **版本与安全锁定** — **Claude Code** `v2.1.340` → **`v2.1.341`**（2026-12-09，沙箱命令默认不再读取已保存的 SSH/云凭据 + `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` + `sandbox.failIfUnavailable`）、**Claude Agent SDK TypeScript** `v0.3.340` → **`v0.3.341`**、**OpenAI Agents SDK** 稳定版 `v0.26.2` → **`v0.27.0`**（`v1.0.0-alpha.6` 保持预发布）、**OpenCode** `v2.5.0` → **`v2.5.1`**、**Microsoft Copilot SDK** **`v2.0.11`**（优先选用 GPT-6.2 Sol 而非 GPT-6.1 Sol）、**FastMCP** `v4.2.7` → **`v4.2.8`**（“You Shall Not Passthrough” 代理 Bearer Token 安全修复）、**Google ADK Python** `v2.16.0` → **`v2.16.1`**（Gemini 4+ Live 与 401 时重载 mTLS 证书）、**Mastra** `@mastra/core@1.87.0` → **`@mastra/core@1.88.0`**（`@mastra/platform-workspace@2.0.0` 移除 Railway 沙箱并统一至 E2B）以及 **Vercel AI SDK** **`ai@7.1.4`**。
- **平台、定价、链接与运行时更新** — 合并收录 **Claude Platform 2026-12-09** 更新（Messages API 与 Managed Agents 异步工具、自托管暂停 Agent 与 WAG Beta、Compliance API 连接器读取与 Microsoft Purview MIP 标签 Beta、Microsoft 365 写入工具 `Always ask` GA、Claude Explore Beta）；更新 **Hindsight** 仓库与徽章链接 `vectorize-io/hindsight` → **`hindsightai/hindsight`**（68K+ stars）；在目录与对比表补全 **GLM-5.3-Flash** API 定价（`$0.15 / $0.03 / $0.50`）；补充 **Qwen-Audio-3.1-TTS-Flash** 欧盟（德国法兰克福）部署范围；补充 **vLLM** 2026-12-07 同机 RL GPU 休眠模式工程说明，并将 AI 研究工具与场景指南中过时的 `v0.28.0` 刷新至 `v0.35.0`。
- **弃用与生命周期** — 记录 OpenAI 2027 API 下线时间表（[弃用列表](https://developers.openai.com/api/docs/deprecations)）：TTS（`tts-1`、`tts-1-hd`、`gpt-4o-mini-tts*`）**2027-01-06**，欧盟 GPT-5.2/5.4/5.4-mini `fast`/`priority` 层 **2027-01-11**，**GPT-4o / GPT-4.1** API **2027-01-14**，旧版 realtime/audio 快照 **2027-01-20**，`gpt-5.5-cyber-preview` **2027-02-01**，`whisper-1` API 与 `gpt-4o-transcribe*` **2027-02-26**，`gpt-5.3-codex`/`gpt-5.4-nano`/`gpt-5.1` **2027-04-01**，`gpt-realtime-2` **2027-06-01**；校准 `gpt-image-2` 弃用通知日期为 **2026-11-10**（关停仍为 2027-02-10）；补充独立版 **Claude Design**（`claude.ai/design`，**2026-12-14** 关闭）与 **Claude Science** 应用（**2026-12-16** 关闭，企业版 **2027-01-08**）下线安排。
- **仓库维护与 Issue 处理** — 修复 `README.ja.md` 8 处历史字符/乱码缺陷，将 `MAINTENANCE_BRIEF.md` 从 25 分类更新至 38 分类，为 `.github/workflows/pr-spam-guard.yml` 补全 `issues: write` 权限（并定位 `startup_failure` 根因为 GitHub 默认公开仓库 `pull_request_target` 策略限制），并关闭已修复的死链 Issue **#159**。
- **未收录 / 暂缓** — `SkyworkAI/SkyAudio-V1`（缺少可识别许可证）、`global.fujitsu` Kozuchi PHOTON 35B A3B（HTTP 429）、Meta Muse 登陆 Messenger（尚无 `about.fb.com`/`ai.meta.com` 官方发布页）、Nori SuperNori（403）、信通院“方升”评测（无原始 PDF）、`bytedance/UI-TARS` / `UI-TARS-desktop`（已归档）、Grok Bot 1.10.0（官方更新日志止步 1.9.0）及 A2A 规范变更（官网仍为 v1.0）。

### 2026-12-09 (v2) — Almanac v2：38 个分类、117 个场景的选型台、模糊搜索、5 项对比、修订记录多语言化（en/zh/ja）

目录从 25 个分类增至 38 个，新增 13 章共 203 个条目；选型台、对比表与网站全面改版。

**+新增**

- **RAG 之后新增六章** —— 模型运行时与推理服务（20）、LLM 网关与路由（13）、微调与后训练（19）、提示词工程与管理（14）、文档 AI 与解析（12）、面向 Agent 的网页数据（12）。
- **七个应用章节**，位于企业 Agent 平台之后（113 个条目）——Agent 托管与部署运行时；工作流自动化与 Agentic 流水线；数据、分析与 Text-to-SQL Agent；客服、销售与营销 Agent；DevOps、SRE 与 SecOps Agent；科学、医疗与生命科学 Agent；金融、法律与专业服务 Agent。
- **选型台** —— 场景指南从 58 个增至 117 个，分为 12 组。每个场景都有默认推荐，以及 3–6 个带来源的备选，并附"适合 / 注意"说明；例如，自托管个人助手现在涵盖 Hermes Agent、OpenClaw、Khoj、Open WebUI、LibreChat 和 Jan。技术栈食谱从 8 个增至 23 个，反推荐从 19 条增至 39 条。
- **对比** —— 38 张决策矩阵，维度更深。
- **网站** —— 所有搜索都支持模糊匹配（首字母、缩写、错别字与中日文，输入 `sd` 即可找到 Seedance），以及高级运算符（`is:` `in:` `stars:` `after:` `lang:` `license:` `type:` `sort:`、引号短语、`-排除`、`a|b`），并附语法帮助面板；章节、选型台、编年史、修订记录和对比页均有筛选框与排序；全站对比托盘，可同时对比最多 5 个工具或表格行，并排查看、"只看差异"、可分享链接；选型台场景显示备选列表。
- **修订记录多语言** —— 新增 `CHANGELOG.zh-CN.md` 与 `CHANGELOG.ja.md`；网站按读者语言显示每次发布，仅在缺少译文时回退到英文，并加标注。
- **自动化** —— 新增每日一次的 Grok 审核，检查选型台、对比表、技术栈食谱与反推荐的准确性和时效性；原有的每日两次目录同步照常运行。

**~变更**

- **食谱与推荐中的模型更新** —— Qwen4-35B-A3B、Gemini 4 Hydrogen、Deepgram Nova-3 与 [Eleven v4](https://elevenlabs.io/blog/eleven-v4)（2026-09-28 发布）取代旧模型；ElevenLabs 目录条目、语音模型表和朗读场景均已改为 Eleven v4。
- **浏览器冒烟测试** —— 现覆盖三种语言的每个页面，以及搜索、筛选、对比托盘和多语言修订记录。

### 2026-12-09 (AM) — 晨间更新：Meta Muse Ember 1.1 / Wonder、中日模型、安全版本锁定、机器人/基准测试与 PR #157（en/zh/ja）

目录在每种语言中从 1,061 条增至 1,098 条（基础模型、多模态、协议、工具集成、安全、编程 Agent、Physical AI、基准测试、桌面 Agent、企业、AI 研究工具与中国生态共 +37 条），并同步更新了 9 张对比表、场景指南、反推荐（+2 行）与 2026 时间线。

**+新增**

- **基础模型与区域实验室** — Meta **Muse Ember 1.1**（`muse-ember-1.1`，2026-12-08 在 Meta Model API 正式发布——12 月 8 日至 15 日免费，标准价每 1M 为 `$0.07/$0.002/$0.35`，无长上下文附加费，1M 上下文 / 524K 输出——并在 Google Cloud Gemini Enterprise Agent Platform 上以 `meta/muse-ember-1.1` 提供预览）、Meta **Muse Wonder / Muse Wonder Full**（`muse-wonder-1.0`，`$4/$0.20/$20`）、**OpenAI Frontier Models & Codex on Google Cloud Model Garden**（2026-10-21）、**Tencent Hy4**（770B/49B MoE，1M 上下文，约 1.55 TB BF16，Tencent Hy License）、**StepFun Step 5 Preview**（604B HF / 600B-27B 激活，1M 上下文，2026-10-15，自定义 StepFun 许可证）、**InfiX-V1-base**（MIT，仅开放基础权重，209B/210.6B safetensors，14B 激活）、**Rakuten AI 3.0 & 3.0.1**（约 700B 日语 MoE，Apache-2.0，带欧盟限制的门控）、**NII LLM-jp-4 & ELYZA-Thinking-1.0**（`33B` 稠密 / `32B-A3B` MoE，Apache-2.0）以及 **NTT tsuzumi 2**（2026 Vision 更新与低数据领域调优）。
- **多模态、音频与嵌入** — **Canva Cora**（2026-12-08）、**HappyWan**（阿里托管的 45 秒单镜头 / 70 参考视频生成，`happywan` 与 `happywan-prime`）、**Qwen-Audio-3.1-Understanding**（64K ASR + 说话人分离 + 音频理解）、**Qwen-Image-3.0-Pro**（4.5K 输入、密集排版、10 px 文字）以及 **Qwen3.7-Text-Embedding**（256–2560 维；输入 token 上限在文档确认前留作 `—`）。
- **协议、SDK、安全与企业** — **Workload Authorization Grant (WAG)**（Anthropic / OAuth IETF Internet-Draft，2026-12-08）、**OpenAI Java SDK 5.0**（`v5.0.0`，Apache-2.0，Kotlin 2.3+）、**OpenAI Go SDK 4.0**（`v4.0.0`，Apache-2.0）、**Claude 中的 QuickBooks 与 Intuit Accountant Suite**（2026-12-08）、**Formal**（$35M A 轮，Agent 网络安全反向/正向代理）、**Immuta Agentic Data Access**（临时委派式 Agent 授权）、**AWS WAF AI Security**（`AWSManagedRulesAISecurityRuleSet`，2026-11-23 正式发布）以及 **AWS Quick**（企业 AI 工作区）。
- **编程、桌面、研究、Physical AI 与基准测试** — **NVIDIA nanolize**（Apache-2.0，`arXiv:2612.10354`）、**MiniMax Code（`mcode` v0.8.5）**（MIT，仓库创建于 2026-06-01，更新于 2026-12-07）、**Sakana AI AutoSim**（Apache-2.0，2026-12-09）、**Open Vetta**（`v0.6.46`，Apache-2.0）、**PI-Desktop**（`v0.24.0` 稳定版 / `v0.25.0-beta.2`，LGPL-3.0，8.5K+ stars）、**LiveAgent**（`v2.0.44` 稳定版，MIT，2.2K+ stars）、**Spirit v1.8**（代码 MIT / 权重另附条款）、**Hy-Embodied-Apexio-1.0**（代码 Apache-2.0 与 PerAction 权重；`*-hy05` 亦采用 Tencent HY Community License）、**Ash (Multiverse Computing)**（CompactifAI π0.5 压缩，收入门槛 <$20M 的商业许可，模拟基准）、**HABIT**（NeurIPS 2026 Evaluations & Datasets Track 最佳论文亚军）、**BenchCAD 2.1 Core on Kaggle Benchmarks**（附有与实验室测试框架分数不可互换的说明）、**EmbodiVerse**（`arXiv:2612.04362`，学术用途许可，与 `2612.07456` 不同）以及 **RoboEscape**（`arXiv:2612.02012`，Apache-2.0）。

**社区贡献**

| 投稿 | 贡献者 | 目录现在记录的内容 |
| --- | --- | --- |
| [#157 · OLEG x402 Audit Tools](https://github.com/Zijian-Ni/awesome-ai-agents/pull/157) | @foredstudio | 在主 `Model Context Protocol (MCP)` 目录内（已移出官方 `MCP Servers — Top Integrations` 表）跨 en/zh/ja 手动收录，并标注 ⚠️ 未核实；链接到返回 HTTP 200 的 GitHub 仓库（`foredstudio/oleg-x402-tools`），同时内联引用 `https://x402.fored.id/mcp` 与 `https://x402.fored.id/llms.txt`（裸根返回 HTTP 402）。澄清该仓库是以 MIT 发布的文档/清单，而托管的付费 Base USDC x402 服务（173 个自审工具、免费 `/api/sample/*` 预览）为专有服务，并删除了此前“确定性”的过度表述。注：投稿人于 2026-12-08/09 提交了 50 多个 OLEG awesome-list 投稿；依据维护者宽松的真实性/相关性政策并在透明披露的前提下收录。 |

**~变更**

- **安全修复、生命周期与弃用** — 将 **Pydantic AI** `v2.79.0` 升至 **`v2.80.0`**（2026-12-08/09），修复影响 `<=2.79.0` 的 4 项安全公告，其中包括高危 `CVE-2026-148141` 浏览器出口绕过，并新增反推荐条目；标注 **Google Lyria RealTime**（`lyria-realtime-exp` / Live Music API）于 2026-12-08 弃用，并将于 **2026-12-15** 关停；标注 **OpenAI `gpt-image-2`** 于 2026-11-05 弃用，并将于 **2027-02-10** 关停（迁移至 `gpt-image-2.6-sunburst`/`flare`）；标注 **Claude Sonnet 4.5** API 退役（2026-11-30 在 Anthropic 运营的平台上生效，与仍在使用的 Sonnet 4.6 不同）、**Opus 4.5** 计划退役（2027-01-22）以及 **Opus 4.8** 移除快速模式（2026-11-30）；明确将 **Codex GPT-5.6 Sol & Terra** 的选择器移除（2026-12-02）与自动切换（2026-12-23）标注为 ChatGPT/Codex 产品界面的变更（而非 API 关停）；注明 **CopilotKit `v1.92.0`** 在 OpenBot 下破坏了带凭据的 CORS 修复。
- **版本锁定与平台更新** — **Codex CLI** `rust-v0.175.0`（2026-12-09，`codex exec --cloud`，移除旧的 `codex cloud`/`apply`）、**Claude Code** `v2.1.340`（2026-12-08，`lockedEffortLevel`）、**Claude Agent SDK TypeScript** `v0.3.340`（即将移除 MCP v1 peer）、**Gemini CLI** `v0.73.0`（MCP OAuth 来源校验）、**OpenCode** `v2.5.0`（共享远程 MCP 池 + 收紧 `plugin.use`）、**OpenClaw** `v2026.12.6`（Gateway DB schema `41→42` + 隔离记忆污染）、**LangGraph** `1.3.0`（停止支持 Python 3.10）、**CrewAI** `1.15.51`、**Agno** `v3.3.2`、**Browser Use** `1.0.12`（DevTools 覆盖层高亮）、**OpenAI Agents SDK** `v1.0.0-alpha.6` 预发布版（`max_turns=None` 默认；稳定版仍为 `v0.26.2`）、**Copilot CLI** 稳定版 `v1.0.122`/`v1.0.123`，以及 `v1.0.124` 预发布版的 Linux Computer Use 说明、**Gemini Robotics ER 2** `gemini-robotics-er-2-streaming-preview`（2026-12-08）、**Claude Platform Centralized Management** 正式发布 + WAG beta（2026-12-08）、**MiniMax M4** 与开源 **MFlashKV**（MIT，反推荐条目指出 99.4% 仅为每 GB 存储介质成本）以及 **Grok Bot** `v1.9.0`。
- **未收录 / 暂缓** — Google Anneal（话题无关的 Rust 验证器）、Grok 4.8（未见于 xAI 文档/更新日志）、DeepSeek V5/V4.2、GLM-5.5、Kimi K3.5、完整版 Step 5（JS shell）、Seedance Space、`factory-ai/droid`（404）、Z.AI GLM 5.3 Flash Cybersecurity / HeimdaLLM、NVIDIA Nemotron-Labs-Sigma 8B / STRATA、Akamai Agent Security（403）、Nori SuperNori（403）、Cursor 12 月 7 日之后的条目、Stockmark-DocReasoner（0 likes / 84 downloads）、Karpo Decision 31B，以及未经核实的 trending-mirror 仓库。

### 2026-12-08 (PM) — 晚间更新：Amazon Ergo、Nano Banana 3、AWS re:Invent 浪潮、日中模型、协议与 PR #156（en/zh/ja）

目录在每种语言中从 1,018 条增至 1,061 条（基础模型、多模态、协议、框架、沙箱、安全、RAG、编程 Agent、Physical AI、基准测试、浏览器、个人 Agent、企业、可观测性、论文与中国生态共 +43 条），并同步更新了对比表、场景指南、反推荐、值得关注项目与 2026 时间线。修复了 `README.ja.md` 中的混排字体与中文全角逗号。

**+新增**

- **基础模型与区域实验室** — Amazon Ergo（1.1T / 55B 激活的开源权重 MoE + Bedrock `$1/$0.03/$3`；章节更名为 `Amazon (Nova & Ergo)`）、Google Gemini Robotics 2.5（2026-11-10）、NVIDIA Nemotron-Cascade（NeurIPS 2026 Main Track 最佳论文奖，2026-12-08）、Sakana AI Applied Research Lab（附 *Sawara Small* 路线图说明）、Preferred Networks `PLaMo 3 Translate`（8B API 2026-12-08 + 开放权重）与 `PLaMo 3.0 Fin`、SB Intuitions `Sarashina3.2v nano thinking` 与 `Sarashina3.2 mini thinking`、中国电信 `Xing4.1-Preview`（285B/17B，Apache-2.0）以及 OpenBMB `MiniCPM5-15B-A2.5B`（15B/2.5B，Apache-2.0）。
- **多模态与图像生成** — Google Nano Banana 3（`gemini-nano-banana-3`，2026-12-08 正式发布；输入 `$1.50/1M`，文本/思考输出 `$7.50/1M`，图像输出 `$30/1M` ≈ `$0.0336`/1K、`$0.0504`/2K、`$0.113`/4K、`$0.3402`/8K）以及百度 Unlimited SVG（约 0.5B 激活，MIT）。
- **协议与标准** — Anthropic Skills over MCP（公测；Tasks 与 Elicitation 正式发布）、官方 MCP C# SDK（`v2.4.1`，MIT → Apache-2.0 过渡）、Chrome DevTools MCP（`Apache-2.0`）、A2A Python SDK（`v1.4.1`，Apache-2.0）、Interoperable Context Initiative（OpenAI、Microsoft、NVIDIA、Notion；2026-12-07）以及 Agent Client Protocol（ACP，Apache-2.0）。
- **框架、沙箱、安全、RAG 与企业** — MSRA Freehand（MIT 单 bash 工具 harness；作者自报基准且无沙箱说明）、AWS Strands Box（Apache-2.0 开发者预览）、AWS Greenlight（预览）、AWS Continuum、AWS Context（正式发布）、Amazon Bedrock Gateway 与 Smart Routing、AWS AI Factories（本地部署 Claude 与 OpenAI）、阿里云 AgentCore、Devin Red Teaming（正式发布，不同于代码库 Security Swarm）以及 Claude Cryptanalysis Safeguards / Anthropic–OpenAI Joint Cryptography Disclosure（2026-12-05 与 2026-12-08）。
- **编程、浏览器、Physical AI、基准测试、个人 Agent、可观测性与论文** — 腾讯 LoopForge（MIT，含第三方例外）、腾讯 WeKnora（MIT，含第三方例外）、OpenCLI（`Apache-2.0`）、Niantic Spatial Vega、Terminal-Bench 4.1（仅验证器维护修订）、DejaVuBench（预印本；代码/任务尚未发布）、Linger（源码可用，修改版 Apache-2.0）、Nova Personal Agent（`v1.1.0` + NearSide 移动应用，GPL-3.0）、GuaDa AI（托管于 Gitee，MIT）、Amazon CloudWatch Omni（正式发布）、Datadog Online Experiments（正式发布）以及 OpenAI Pando 架构说明。

**社区贡献**

| 投稿 | 贡献者 | 目录现在记录的内容 |
| --- | --- | --- |
| [#156 · Mint MCP](https://github.com/Zijian-Ni/awesome-ai-agents/pull/156) | @carrabre | 在主 `Model Context Protocol (MCP)` 目录内跨 en/zh/ja 手动收录，并标注 ⚠️ 未核实（专有托管 Streamable HTTP 服务器 `gg.mint.mcp/mcp`，v0.1.0，58 个经核实工具，OAuth；生成需付费 Mint Credits；CC0 1.0 资产库无需账户即可浏览，移除了过时的静态计数）。注：投稿人于 2026-12-08 在多个 awesome 清单打开了 30 个并行的 Mint 系列 PR；依据维护者宽松的真实性/相关性政策并在透明披露的前提下收录。 |

**~变更**

- **Microsoft Agent Framework** — 移除了所有重复条目中过时的“仓库已不再公开”说明（`github.com/microsoft/agent-framework` 为公开仓库，MIT），Python 版本锁定 `1.26.0` → `1.27.0`（2026-12-08，MCP 信息流标签 + 破坏性迁移说明），.NET 版本锁定 `1.28.0` → `1.29.0`，并新增 `.NET A2A Agent` 客户端候选发布版（`Microsoft.Agents.AI.A2A` `1.29.0-rc1`）。
- **GitHub Copilot、Claude Tag、ChatGPT dots、MCP Reference Servers 与 FLUX 3** — 新增 Copilot Fusion 正式发布（2026-12-07，基准快照日期为 2026-12-04）以及计划于 2026-12-14 的六款 Copilot 模型弃用；标注 Slack 中的 Claude Tag 正式发布（2026-12-08，另含只读 GitHub 访问）；新增 ChatGPT dots 邮件支持（2026-12-08）；锁定 MCP Reference Servers `v2.7.0`（修复 32 项安全公告，其中 5 项严重）；替换了 FLUX 3 Image 过时的“早期访问仍待定”表述。
- **参考背景、时间线与日文排版** — 在“模型选择”与“反推荐”中补充注明来源的 OpenRouter State of AI 2026 背景（数据截至 2026-11-30）；在时间线中新增 Anthropic 纳斯达克 IPO（2026-11-20）与 11–12 月里程碑；修复了 `README.ja.md` 中简体中文 `过` 与中文全角逗号 `，`。

### 2026-12-08 — 12 月目录更新、模型迁移与三项社区投稿（en/zh/ja）

目录在每种语言中从 982 条增至 1,018 条。该总数涵盖目录及其交叉引用中新增的 37 个清单条目，减去一条重复的 Mistral Large 4 条目。时间线现已延伸至 12 月 8 日。

**+新增**

- **基础模型与 API** — MiniMax M4 与 M3.1 Flash、Inkling 2 Small 与 Mini、ERNIE 5.5 Flash Preview、Mistral Multimodal Embed（Clipstral）、Mistral Crash Dynamics（Crashtral）、MedGemma 2、Gemini Decision 1 与 Amazon Chronos-3。新增的平台条目涵盖 Gemini API 中的工具检索、对话中指令与 SSD 缓存，以及 Amazon Bedrock 上的 Claude Managed Agents beta 与 Anthropic 的 Terraform provider。
- **图像与音频** — 图像方面有 FLUX 3.1 Image、Ideogram 4.6、MiniMax H3-Image 与 Seedream 5.5，音频创作方面有 Seed Audio 1.5，转写方面有 Cohere Transcribe 2.0，语音合成方面有 ZONOS3-Mini。
- **Agent 工具与协议** — MCP 发布周期、GitHub Copilot 12 月一波 17 个经核实的 MCP 连接器、OpenHands Teams、Microsoft 的 Sico / Sico-GUI 以及 Ai2 的 MolmoWeb2。
- **机器人、仿真与研究** — Runway Praxis-1、FLUX 3 Action、Molmo3-8B、面向机器人的 NVIDIA Alpamayo 2 Edge 与 ASENA-VLN-4B、Genie 4、FLUNG 8B 与 CellGemma。CellGemma 条目记录了 DeepMind 在审核日期所披露的内容。

**社区贡献**

| 投稿 | 贡献者 | 目录现在记录的内容 |
| --- | --- | --- |
| [#150 · Tivrin MCP Server](https://github.com/Zijian-Ni/awesome-ai-agents/pull/150) | @seenmttai | 七个求职与薪酬基准工具。独立采用情况仍未核实。 |
| [#149 · IMBA Wallet Agent MCP](https://github.com/Zijian-Ni/awesome-ai-agents/pull/149) | @clnt2021 | 面向托管预付消费 API 的 MIT 许可封装。厂商记录了提现政策。本次审核覆盖公开的封装层。 |
| [#148 · YPipe](https://github.com/Zijian-Ni/awesome-ai-agents/pull/148) | @schmichri | 本地优先的工作流平台与 MCP 客户端。免费 Community Edition 预览为专有软件。其独立的 GLiNER 提取器使用 Apache-2.0。 |

这三项投稿均带有已翻译的 ⚠️ 未核实标签。

**~变更**

- **Google** — 自 12 月 1 日起，Gemini 4 Carbon 的标准价为每百万 token 输入 $4、缓存输入 $0.20、输出 $20。Argon 计划于 12 月 15 日路由到 Carbon。更新了 Gemini 4 Neon 的 1M 最大输出、Gemini 2.5 Pro 与 Flash 的路由，以及 12 月 3 日从 Omni 1.1 Flash 切换至 1.2 Flash。 [Gemini API 更新日志](https://aistudio.google.com/docs/changelog)
- **OpenAI 与 Anthropic** — 为 12 月 11 日 GPT-5 与 o3 系列 API 关停、10 月 23 日 o4-mini 关停，以及 `gpt-live-1` 于 2027 年 6 月 1 日关停补充了替代模型。Claude Sonnet 4.6 于 12 月 8 日退出消费者选择器，Pro、Max 与 Ultra 上的 Claude Code 将于 12 月 17 日变更。Team、Enterprise 与 API 访问继续保留。 [OpenAI 弃用说明](https://developers.openai.com/api/docs/deprecations) · [Claude 支持公告](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector)
- **权重、定价与状态** — 链接了已发布的 Kimi K3.1 Pro 权重，将 Mistral Large 4 统一为每百万 token 输入 $0.70 / 缓存 $0.07 / 输出 $2.10，标注 Microsoft AutoGen 于 11 月 20 日归档，并刷新了 Grok 发布说明 URL 与 Cursor 的多人 Agent 条目。API、本地部署、语音、视频、嵌入与中国模型等对比也随目录一并更新。
- **框架与 SDK 版本锁定** — Hermes Agent 1.0.0、OpenClaw 2026.12.5、OpenHands 1.51.0、MCP TypeScript SDK 2.5.0、OpenAI Agents SDK 1.0.0-alpha.5（稳定版 0.26.2）、DeepSeek Harness dsh-v0.2.3-alpha.4、LangGraph 1.2.25、CrewAI 1.15.50、AG2 1.4.1、Google ADK 2.16.0、Pydantic AI 2.79.0、Mastra Core 1.87.0、Agno 3.3.1、Koog 1.4.0 与 Vercel Eve 1.10.0。
- **编程、浏览器与记忆版本锁定** — OpenCode 2.4.6、Claude Code 2.1.339、Claude Agent SDK for Python 0.2.190 与 TypeScript 0.3.339、Gemini CLI 0.72.1、Browser Use 1.0.11、goose 1.62.0、Cline 4.1.28、OpenViking 0.5.8、Graphiti 0.32.1 与 Mem0 2.2.1。

### 2026-12-05 — 12 月模型刷新、DSH Quickfind、入站 PR 审核（en/zh/ja）

由 **Zijian Ni** 维护。模型新增仅限主页面于 2026-12-05 抓取的条目。这不是一次完整的 25 品类刷新。在 2026-11-27 至 2026-12-05 所核查的页面上，OpenAI、Anthropic、xAI 与 DeepSeek 均无更新的旗舰模型。

**+新增：**
- **Gemini 4 Live / Live Translate**（2026-12-02，[Google 博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)）。该文章未说明 API 价格。
- **Qwen4-35B-A3B**（Hugging Face 权重 `createdAt` 2026-12-03，Apache-2.0，35B / 3B 激活）。模型卡上没有单独的发布公告日期。
- **GLM-5.4**（`glm-5.4`，见 2026-12-05 核查的 Z.ai 文档页；定价 $1.40 / 缓存 $0.26 / $4.40）。所抓取页面未说明发布日期，也未找到公开权重仓库。
- **DSH Quickfind** v0.5.2，位于 Agent Frameworks 章节，紧邻 DeepSeek Harness。应维护者要求收录。标注 ⚠️ 未核实：1 star，仓库创建于 2026-12-05，单一维护者，MIT。

**~变更：**
- DeepSeek Harness 版本锁定从 dsh-v0.1.3-alpha.2 移至预发布版 dsh-v0.2.3-alpha.3（2026-11-28）。
- FastMCP 版本锁定移至 v4.2.7（2026-12-04）。OpenAI Agents SDK 稳定版锁定移至 v0.26.2（2026-12-01）；1.0 预发布版锁定移至 v1.0.0-alpha.4（2026-12-04）。
- 时间线延伸至 2026-12-05。

**PR 审核决定：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#147](https://github.com/Zijian-Ni/awesome-ai-agents/pull/147) | @techa-sunny | Present of AI MCP 是一个托管页面，仅提供英文。依据并行投稿规则拒绝：同一作者仅在 2026-12-04 一天内就打开了 30 多个 awesome-list PR。 |
| [#145](https://github.com/Zijian-Ni/awesome-ai-agents/pull/145) | @gnompukin-ai | Echo Well 是一个真实仓库，0 star，由维护者自行投稿，仅提供英文，且投稿时账号为新账号。它未达到 100 star、采用度或官方产物门槛。未核实通道不会为一个未达门槛的项目补充第一方推介。 |

### 2026-11-30 — 新增 Agent Barn；入站 PR 审核（en/zh/ja）

在企业级 Agent 平台下新增一个目录条目，并根据文件重新计算了所宣称的章节数量。本次为 PR 审核轮次，而非完整品类刷新。

**PR 审核决定：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#144](https://github.com/Zijian-Ni/awesome-ai-agents/pull/144) | @gaurav-aai | Agent Barn 已对照仓库 README 核实：Apache-2.0，审核时 114 stars，当天有推送，采用 Helm/Kubernetes 部署，前端支持 Slack/Teams/Telegram/Discord，并支持 OpenClaw 与 Hermes 运行时。它独立通过 100-star 门槛，因此已在 en/zh/ja 中手动收录并署名。Spam Guard 确实报告了 14 天内 12 个 awesome-* PR；该条目凭自身价值收录，项目应避免进一步批量投稿。 |
| [#143](https://github.com/Zijian-Ni/awesome-ai-agents/pull/143) | @sibi-narendran | Dooza Crew 是 dooza.ai 上的托管产品；未提供公开仓库，也没有独立采用证据，且 Spam Guard 报告 14 天内 20 个 awesome-* PR，同一标题出现在 12 个仓库。依据并行投稿规则与采用门槛拒绝。 |

**+新增：**
- **Agent Barn**（企业级 Agent 平台）— Apache-2.0 自托管控制平面，具备按 Agent 的成本归因、审计日志，以及 Kubernetes 上的 OpenClaw/Hermes 运行时。

### 2026-11-27 — 每周时间线刷新与入站 PR 审核（en/zh/ja）

新增 2026-11-23 至 2026-11-26 的时间线行，每行都追溯到厂商更新日志或 GitHub release。品类数量未变；三种语言中的目录条目仍为 975 条。本次为时间线与 PR 审核轮次，而非完整的 25 品类刷新。

**时间线新增：**
- **2026-11-23** — OpenAI Agents SDK v1.0.0-alpha.2：对话与待处理审批可在 Responses 或 Codex 上的不同 worker 间恢复；工具执行钩子与可选的 Runner 文本脱敏。
- **2026-11-24** — OpenAI 医疗模型配置：面向 GPT-6.2 Astra/Sol 与 GPT-6 Astra/6.1 Sol 的临床 harness，网络搜索仅限专用医疗来源索引；刷新了 `chat-latest` 快照。
- **2026-11-25** — FastMCP v4.2.6：实验性客户端 `CodeModeClient`，可在不支持原生 CodeMode 的服务器上通过元工具提供搜索/模式/执行能力。
- **2026-11-26** — browser-use 1.0.9：`rotate_proxy()` 在保留标签页、Cookie 与登录状态的同时轮换云端浏览器出口 IP。

**PR 审核决定：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#141](https://github.com/Zijian-Ni/awesome-ai-agents/pull/141) | @justDance-everybody | EchoOS 经核实是真实的 MIT 项目（v2.0.1，发布于 2026-11-24），且三语编辑正确。依据五份及以上清单的并行投稿规则拒绝：同一项目在一天内被提交至七个 awesome-* 清单，而 CONTRIBUTING 规定未核实说明不能豁免该规则。审核时 0 star，因此未独立达到 100-star / 采用门槛。 |
| [#142](https://github.com/Zijian-Ni/awesome-ai-agents/pull/142) | @GeminiGeorge22 | 仓库经核实真实且为 MIT 许可。依据同一规则拒绝：Spam Guard 报告 14 天内 100 个 PR，其中 62 个提交至 awesome-* 清单，同一标题被提交至 22 个仓库。该条目还仅提供英文，而本仓库要求 en/zh/ja 同步。 |

### 2026-11-22 — 11 月更新（en/zh/ja）

由 **Zijian Ni** 维护。涵盖 2026-11-02 至 2026-11-22 期间经一手来源核实的变更，另含上一轮遗漏的三条 10 月下旬条目。README.md 仍是事实来源；zh-CN 与 ja 以相同顺序收录相同条目。

**+新增：**
- **GPT-6.2 Astra / GPT-6.2 Sol**（2026-11-17，API 更新日志），每百万输入/输出 $8/$40 与 $2/$10；**GPT-6 Cyber**（2026-11-05，Daybreak 受限）；**GPT-Live-1.1**（2026-11-19）；**GPT-Image-2.6 Sunburst / Flare**（2026-11-04）。
- **Claude Fable 5.2 / Mythos 5.2**（2026-11-09，$8/$40，1M 上下文）、**自托管 Claude Managed Agents**（2026-11-12）与 **Claude message threads beta**（2026-11-02）。
- **Gemini 4 Neon**（2026-11-18，$3/$15）、**Gemini 4 Hydrogen**（2026-11-12，$1.50/$7.50）与 **Gemini 4 Carbon 正式发布**（2026-11-10）。
- **Qwen4-Max**（2026-11-16，总参数 2.4T / 激活 71B）、**Kimi K3.1 Pro**（2026-10-24）、**Voxtral 3**（2026-10-22）与 **DeepSeek 应用 API**（2026-11-13）。
- **Microsoft Agent Framework for Go**（2026-11-13，公开预览）、**Devin Bots**（2026-11-19）、**Microsoft Foundry Agent Service Ignite 更新**（2026-11-18）、**Browserbase Navigation Policies**（2026-11-04）、**Stagehand 4.4**（2026-11-05），以及 **MKA**（2026-11-17）与 **Decision Index v2**（2026-11-09）基准。

**~变更：**
- 稳定版版本锁定移至 2026-11-22 核实的发布：LangGraph 1.2.24、CrewAI 1.15.44、AG2 v1.3.3、Google ADK v2.15.0、Pydantic AI 2.71.0、Mastra 1.84.0、Agno v3.2.1、OpenClaw v2026.11.6、FastMCP v4.2.4、Codex CLI rust-v0.171.0、Claude Code v2.1.330、OpenCode 2.3、Claude Agent SDK Python v0.2.187 / TypeScript v0.3.330。OpenAI Agents SDK v1.0.0-alpha.1 列为预发布版，而 v0.24.0 仍是最后一个稳定的 0.x 版本。
- **AutoGen 于 2026-11-20 归档**；该条目现在指向 Microsoft Agent Framework 与 AG2 分支。
- 2026-11-22 重新核查了 API 成本表，并补充 GPT-6.2 Astra/Sol、Claude Fable 5.2 以及 Gemini 4 Neon/Hydrogen/Carbon。
- 时间线新增 13 条日期行，覆盖 2026-11-02 至 2026-11-21。

**-移除：**
- **Clickyy**（Computer Use 章节，三种语言）— 所链接仓库返回 404，作者没有更名后的后继项目，且没有同名替代项目符合描述。
- **BenchClaw** — 所链接仓库（Agnuxo1/benchclaw）返回 404，GitHub 上找到的同名仓库是无关项目。

**~链接修复：**
- github.com/microsoft/agent-framework 及其发布标签现在返回 404。框架条目及其发布镜像指向官方文档加 PyPI（Python 1.26.0，2026-11-12）与 NuGet（1.28.0）；两行对比表使用文档 URL。
- openai.com/chatgpt/work/ 返回 404；ChatGPT Work 条目现在链接到有效的公告页面。
- 腾讯混元 Hy3 时间线来源（tencent.com/en-us/articles/2202386.html）返回 404；现在指向有效的 Hy3 发布文章。

这些修复清除了链接检查问题中剩余已确认的 404。

**PR 状态：**
- #138 SpecStream、#136 No Stairs Please MCP 与 #134 Buddy Sandboxes 未收录即关闭：Spam Guard 显示 14 天内向 awesome-* 清单提交了 16–28 个 PR（#138 还有 50 个相同标题），符合并行投稿规则。此处未添加其内容。

**未写入，因为主页面未给出明确日期或价格：**
- OpenAI 新闻索引将 GPT-6.2 文章标注为 2026-11-18，而 API 更新日志写的是 2026-11-17；条目采用更新日志的日期。
- Gemini 4 的输出 token 上限未在发布文章中说明，因此对比表将最大输出留作“—”。
- Cursor 的 11 月更新日志渲染后没有日期，因此未添加 Cursor 条目。


### 2026-11-01 — 10 月 8 日之后的补充（en/zh/ja）

由 **Zijian Ni** 维护。本轮以 `main` 上已有的 2026-10-08 刷新为起点，只添加该日期之后核实的条目。它不替代 10 月的 PR 审核记录。

**+新增：**
- **GPT-6.1 Terra**（2026-10-26）与受信访问的 **GPT-6 Rosalind**（2026-10-30）。来源：[OpenAI API 更新日志](https://developers.openai.com/api/docs/changelog)。
- **DeepSeek-V4.1-Flash-1017**（2026-10-17），在网站、应用与 API 上均标注为已上线。来源：[DeepSeek 新闻](https://api-docs.deepseek.com/news/news261017)。
- 时间线新增：Agent Skills 捐赠给 AAIF（2026-10-22）、OpenViking v0.5.2.1（2026-10-27）、OpenClaw v2026.10.9 与 Codex rust-v0.166.0（2026-10-29），以及 LangGraph 1.2.19（2026-10-30）。

**~变更：**
- 稳定版版本锁定移至 2026-11-01 核实的发布，包括 LangGraph 1.2.19、OpenViking v0.5.2.1、Microsoft Agent Framework Python 1.24.0 / .NET 1.27.0，以及 CrewAI 1.15.34。

**保持开放：**
- PR #104、#123、#124、#125、#126、#128、#130、#132 与 #133 在 2026-11-01 仍处于开放状态。#133、#132、#130 与 #124 符合五份及以上清单的模式，应予以拒绝。本次提交未关闭它们。

**未覆盖：**
- 10 月 8 日关于 Claude 5.5、Gemini 4 Argon（9 月 30 日 Fairwind 受限访问）、Grok 4.7（9 月 21 日）与 DeepSeek-V4.1-Flash 的条目保持原样。稍后一条 Gemini 更新日志称 Argon 于 10 月 13 日正式发布；在 Fairwind 页面与更新日志协调一致之前，该访问变更不被并入。


### 2026-11-01 — 一手来源排查后的当日更正

11 月的第一次提交遗漏了几条有日期的事实。本次跟进只添加主页面明确给出日期的条目。

**~变更：**
- **Mistral Large 4** 不再称许可证未公布。权重于 2026-10-29 在 Mistral Ecosystem Open Weight License 下开放。[公告](https://mistral.ai/news/mistral-large-4-oss/)。

**+新增：**
- Voxtral Mini Transcribe 3（2026-10-20，公开预览，$0.0035/分钟）、Timestral（2026-10-15，5M–209M），以及 Qwen-Image-2.1（权重 2026-09-20；Turbo 与 Pro/Turbo API 2026-10-09）。
- 稳定版版本锁定：Google ADK v2.13.0、Claude Code v2.1.316、Gemini CLI v0.66.0、OpenCode v2.2.5、Cline v4.1.26。

**未写入，因为主页面未给出明确日期或价格：**
- Gemini 4 Argon 仍保留为 9 月 30 日 Fairwind 受限访问条目。一条更新日志称 10 月 13 日正式发布；这两个页面仍不一致。
- Cohere Embed 5 / Rerank 5 的日期、GLM-5.3 的发布日、Grok Voice 3.0 的具体日期，以及 Kimi K3.1 Pro 的价格。

**首次推送后的 PR 状态：**
- 以五份及以上清单的批量投稿为由关闭 #133、#132、#130 与 #124，并在仅收录 Browser Harness 后关闭 #126。
- #128、#125、#123 与 #104 保持开放，并评论说明缺失的证据。


### 2026-11-01 — 清理剩余投稿积压

维护者要求解决所有开放的 PR 与 issue。其中一项达到质量门槛，其余未达到。

**+新增：**
- **LumiBot**（`Lumiwealth/lumibot`），位于 Agent Frameworks，en/zh/ja。GPL-3.0，2026-11-01 时 2,194 stars，稳定版 [v4.6.39](https://github.com/Lumiwealth/lumibot/releases/tag/v4.6.39)。致谢：@grzesir，见 [#128](https://github.com/Zijian-Ni/awesome-ai-agents/pull/128)。PR 文本称其为通用 Agent 框架；目录句子的描述与仓库一致：一个由 Agent 下单交易的交易框架。

**未收录即关闭：**
- [#125](https://github.com/Zijian-Ni/awesome-ai-agents/pull/125) Healify：只有一个营销网站，没有仓库或许可证。
- [#123](https://github.com/Zijian-Ni/awesome-ai-agents/pull/123) DAiL：只有一个 Render URL；diff 中没有具许可的仓库。
- [#104](https://github.com/Zijian-Ni/awesome-ai-agents/pull/104) Mnemoverse：真实的 MIT 服务器，27 stars，自行标注为未核实，低于 100-star 门槛且没有独立采用。
- [#127](https://github.com/Zijian-Ni/awesome-ai-agents/issues/127) TecAdRise Bot：存在 MIT 仓库，0 stars，无采用证据。
- [#86](https://github.com/Zijian-Ni/awesome-ai-agents/issues/86) CorpusIQ：已列为未核实；文档仓库有 29 stars，README 为宣传性质。

### 2026-11-01 — 来自厂商更新日志的有日期产品更新

**+新增：**
- GitHub Copilot 本地沙箱正式发布（2026-10-07）、Cursor Agent SDK 正式发布（2026-10-20）、GitHub Agent Merge、GitHub Agentic Workflows、Microsoft Copilot SDK 过渡，以及 VS Code 1.144（均为 2026-10-28）。
- Claude Agent SDK Python v0.2.176（2026-10-31），内置 Claude CLI 2.1.316。

来源为所链接的 GitHub Changelog 文章、Cursor 更新日志与 VS Code 1.144 发布说明。Copilot Fusion 曾出现在索引页上，但未采用其正文。

### 2026-10-08 — 9 月 8 日 – 10 月 8 日刷新，PR 积压审核（en/zh/ja）

由 **Zijian Ni** 维护。增量刷新，覆盖自
9 月 8 日一轮以来的发布，并审核所有开放的 PR。三份目录现在共有
**941 / 941 / 941 个清单条目**（此前 917）、**116 个对应标题**，以及
**221 行时间线**（新增 17 行）。计数为目录出现次数，而非独立产品数。

**+新增 — 模型（一手来源：厂商文章、模型页面、API 发布说明）：**

- **OpenAI：** GPT-6 Sol / GPT-6 Luna（9 月 22 日；`gpt-6-sol` $2/$10，`gpt-6-luna` $0.10/$0.50），
  GPT-6.1 Sol（9 月 29 日；`gpt-6.1-sol`，1.05M 上下文，128K 输出）、Agents API 公开测试版（9 月 10 日）、DevDay 2026（Dots、ChatGPT Space、Decisions API 预览、插件 MCP 事件、
  Pro 500 / Astra Ultrafast）。GPT-6 Astra 条目现在注明付费层 API 速率限制与
  Ultrafast 层级；它仍提醒核实账户访问权限。
- **Anthropic：** Claude Opus 5.5（9 月 22 日，$4/$20）、Sonnet 5.5（9 月 28 日，$2/$10）、Haiku 5.5
  （10 月 7 日，$0.10/$0.50，最多 100K 提示 token）、任意对话中的 Cowork（9 月 16 日）。
  Haiku 4.5 标注为已被取代；替换了 Claude Code 中过时的“Powered by Opus 4.7”文字。
- **Google：** Gemini 4 Argon（9 月 30 日）记录为**通过 Fairwind 计划受限访问**，而非公开发布；Gemini 3.8 Live、Gemini 3.8 Flash / Flash-Lite TTS、Nano Banana 2.1。
- **其他：** Grok 4.7（9 月 21 日）、Mistral Large 4 公开预览（10 月 6 日；承诺开放权重，许可证未公布）、DeepSeek-V4.1-Flash（9 月 10 日，MIT 权重；V4-Flash API 名称退役）、
  MAI-Transcribe-2-Streaming（10 月 1 日）、MAI-Image-2.6-Flash / Foundry 公开预览（9 月 4 日）。

**+新增 — Agent、工具、安全、机器人、基准：**

- 基准：AutomationBench（Zapier）、OSWorld 2.0、DeepSWE v1.1 — 需说明发布文章分数为厂商自报，且不同变体子集不可互换。
- 安全/政策：Cloudflare Clef / Clef-flash（Apache-2.0 决策模型）、EU AI Omnibus
  （Regulation (EU) 2026/1744：附件 III 高风险 → 2027-12-02，附件 I → 2028-08-02）。本轮无法读取 EUR-Lex（HTTP 429/202）；摘要依据律所分析，应与官方文本核对。
- Physical AI：Figure Helix 2.5（公司自报研究结果）。
- 时间线：9 月 10 日 – 10 月 7 日的 17 条日期行（Agents API、DeepSeek V4.1-Flash、Cursor Projects、
  Gemini 3.8 Live、Cowork、Helix 2.5、Grok 4.7、Opus 5.5、GPT-6 Sol/Luna、Sonnet 5.5、DevDay、
  Gemini 4 Argon、Copilot computer use、Clef、Mistral Large 4、Haiku 5.5、Codex CLI v0.161.0）。

**~变更 — 参考章节与表格：**

- API 成本表：将 GPT-5.6 Sol/Terra/Luna 替换为 GPT-6.1 Sol / GPT-6 Luna（GPT-5.6 Terra
  与 Luna 不再出现在定价页上）、Claude Opus/Sonnet/Haiku 5.5、DeepSeek
  V4.1-Flash 与 Grok 4.7。本地部署与中国模型横向对比表新增 V4.1-Flash。
- “模型选择”、“生态选择”与“技术栈食谱”现在推荐 Opus 5.5 / Sonnet 5.5 /
  GPT-6.1 Sol / GPT-6 Luna / DeepSeek V4.1-Flash，而非已被取代的模型。
- `freshness_audit.py`：将 Claude Opus 5、Sonnet 5、Haiku 4.5、GPT-5.6 Sol/Luna、
  Grok 4.6 与 DeepSeek V4-Flash 登记为已被取代，并修复模型匹配，使“Claude Opus 5”不再匹配“Claude Opus 5.5”。新增两个回归测试（共 12 个）。

**PR 审核决定：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#107](https://github.com/Zijian-Ni/awesome-ai-agents/pull/107) | @om-tajne | PkgDiet 已在 en/zh/ja 中收录于 Agent Security，标注 `⚠️ Unverified`（MIT，单一维护者，审核时 5 stars；Spam Guard 显示另有一份清单）。 |
| [#110](https://github.com/Zijian-Ni/awesome-ai-agents/pull/110) | @av | Viktor 已在 en/zh/ja 中收录于 Enterprise；涉及四份清单（低于五份清单门槛，依据投稿人对被替换 PR 的说明）；采用数据标注为厂商发布。 |
| [#115](https://github.com/Zijian-Ni/awesome-ai-agents/pull/115) | github-actions | 为 `anthropics/courses` 添加的归档标记，配以本地化的 zh/ja 措辞后收录。 |
| [#104](https://github.com/Zijian-Ni/awesome-ai-agents/pull/104) | @OlyaTi | 保持开放：Spam Guard 无法运行（GitHub 搜索 422），且投稿人披露了并行投稿但未列明；已要求其在决定前提供清单。 |
| [#101](https://github.com/Zijian-Ni/awesome-ai-agents/pull/101), [#102](https://github.com/Zijian-Ni/awesome-ai-agents/pull/102), [#112](https://github.com/Zijian-Ni/awesome-ai-agents/pull/112), [#114](https://github.com/Zijian-Ni/awesome-ai-agents/pull/114), [#116](https://github.com/Zijian-Ni/awesome-ai-agents/pull/116), [#118](https://github.com/Zijian-Ni/awesome-ai-agents/pull/118), [#120](https://github.com/Zijian-Ni/awesome-ai-agents/pull/120), [#121](https://github.com/Zijian-Ni/awesome-ai-agents/pull/121), [#122](https://github.com/Zijian-Ni/awesome-ai-agents/pull/122) | 多位 | 依据五份及以上清单的并行投稿规则拒绝（Spam Guard：14 天内 8–100 个 awesome-list PR）。适用处已确认真实项目；在其他清单的合并不能豁免该规则。 |
| [#117](https://github.com/Zijian-Ni/awesome-ai-agents/pull/117) | @jipsa-ai | Hivemeld 依据质量门槛拒绝：无仓库、无独立采用证据，且无公开公司信息。 |
| [#105](https://github.com/Zijian-Ni/awesome-ai-agents/pull/105), [#108](https://github.com/Zijian-Ni/awesome-ai-agents/pull/108) | @apakkhalin-sudo | 拒绝：个人博客文章被附加在清单结构之外（重复 PR）。 |

Issue [#103](https://github.com/Zijian-Ni/awesome-ai-agents/issues/103)（CareClinic MCP）
与 [#113](https://github.com/Zijian-Ni/awesome-ai-agents/issues/113)（CosVoice）已
依据质量门槛关闭：厂商自荐，且无独立采用证据。

**验证：** 同步、Markdown、新鲜度、计数与 12 个回归测试均通过；`git diff
--check` 干净。本轮新增的全部 45 个 URL 均已抓取：35 个从
工作区返回 HTTP 200/202，另有 10 个阻止自动化客户端的 OpenAI/GitHub 页面（403）在研究期间
通过独立抓取器读取。完整的本地 `check_links.py` 运行覆盖 1,241 个 URL：
552 个正常、259 个徽章排除、**0 个确认失效**、418 个受阻、12 个传输错误——
工作区出口代理屏蔽的站点远多于 CI，因此每周 Link Check 工作流
仍是参考运行。HTTP 成功不等于事实核实；厂商基准声明
未复现。

### 2026-09-13 — PR 审核：收录 ContextStream，拒绝 Taskade Genesis（en/zh/ja）

对照 CONTRIBUTING（质量门槛 + 五份及以上清单并行投稿规则）审核了两个开放入站 PR。本轮之后目录计数为 **917 / 917 / 917** 个清单条目（此前为 916）。英文 README 的页脚日期为 2026-09-13；这是一次 PR 审核提交，而非完整的 25 品类刷新。

**PR 审核决定：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#98](https://github.com/Zijian-Ni/awesome-ai-agents/pull/98) | @escott- | ContextStream 是真实的托管 MCP + MIT [`contextstream/mcp-server`](https://github.com/contextstream/mcp-server)（审核时 43 stars；网站 HTTP 200；MCP 端点 GET 返回 HTTP 405）。Spam Guard CI 失败是因为 GitHub Search 无法查询 `author:escott-`（带连字符的登录名），而非批量投稿。已在 en/zh/ja 中手动收录于 Agent Memory，标注 `⚠️ Unverified`（stars 低于 100，未确立独立生产采用）。删除了 PR 正文中的营销口号。以手动收录并署名关闭。 |
| [#99](https://github.com/Zijian-Ni/awesome-ai-agents/pull/99) | @johnxie | https://www.taskade.com/create 上的 Taskade Genesis 是真实产品（HTTP 200）。依据五份及以上清单的并行投稿规则拒绝：Spam Guard 报告 14 天内 26 个 awesome-* PR / 51 个 PR，同一标题出现在 50 个仓库。在其他清单的合并不能豁免该规则。 |

**+新增：**
- **ContextStream**（Agent Memory）— 面向 Cursor / Claude Code / Codex 的托管 MCP 共享项目上下文；MIT 服务器；未核实。

### 2026-09-08 — 有来源支撑的目录、翻译与维护刷新（en/zh/ja）

由 **Zijian Ni** 维护。三份目录现在共有 **916 / 916 / 916
个清单条目**（本轮之前为 879）、**116 个对应标题**、**58 个场景**、
**8 份示例技术栈食谱**、**17 条反推荐**，以及 **204 行时间线**。
计数描述的是目录出现次数，包含历史/上下文重复；
它们并非独立产品计数。25 品类范围仍按
CONTRIBUTING 精选维护，并以官方目录支持更广泛的模型发现，而不是
声称收录互联网上每一个 checkpoint 或量化版本这种无法核实的说法。

**+新增 / ~变更 — 模型与能力：**

- 审核了全部 **27 个厂商子章节**，并在三种语言中重建了七张模型对比表。新增/更正 GPT-6 Astra/Astra Pro（有限组织级推出，**非正式发布**）、Claude Fable 5.1/Mythos 5.1（不同访问计划）、Gemini 3.8 Flash、Muse Spark 1.3、GLM-5.3/Flash、Qwen3.8 变体、
  Sakana Namazu/Fugu、Mistral OCR 4.1 与 Shieldstral，以及百川 M4 研究。
- 扩展了图像/视频/音频/嵌入的覆盖，包括 Ideogram 4.0 与
  P-Image-Ideogram、Seedream 5 Pro、Muse Voice Transcribe、MAI-Transcribe-2、
  Lyria 3.5、Stable Audio 3.0、Voyage 4/Code 4/Nano 以及 Qwen 的嵌入/重排、
  ASR 与 TTS 系列。官方模型卡与许可证决定访问和使用。
- 更正了代码许可与权重许可的混淆（包括 TADA、Ideogram、
  GLM、Qwen 与 Gemma）；移除了虚构的公开 Gemini 4/Gauss 2.3 条目。本地模型内存列现在显示理想的 4-bit **总权重**存储，并附开销说明，而非根据激活 MoE 参数推算的所谓实测 VRAM。
- 刷新了价格/上下文/访问边界；将 GPT-4.5 的 ChatGPT 退役与此前的 API 关停、DALL-E 3 API 退役以及 Sora 应用/API 时间表分开。

**+新增 / ~变更 — Agent、工具与 Physical AI：**

- 新增 FastMCP、Deep Agents、OpenSandbox、x402 以及官方 LangChain MCP/支付集成资源。将 **35 个带版本的发布链接** 匹配到 GitHub release
  对象；稳定版、预发布版与独立版本化的包保持区分。更新了编程、框架、记忆、语音与浏览器相关推荐。
- 更正了 Flowise/其他已归档仓库、Daytona 无人维护的公开核心、OpenHands 当前的 Agent Canvas 描述、Basic Memory/Agenta/Mastra
  的许可以及 LangSmith/Braintrust 自托管边界。重建了十五张工具对比表及所有相关场景映射。
- 更新了 Robotics ER 2 预览、GR00T N1.7、openpi 策略系列、LeRobot、
  OpenVLA 的历史状态、Alpamayo 2 Super、Newton、Isaac Lab 与 Genesis。区分了已发布模型与研究、监督驾驶与自动驾驶、制造与部署，以及未来产能与已交付基础设施。
- 重写了基准条目，以明确数据集/harness/版本边界；收录 Terminal-Bench 4.0 与 Science 0.1。移除了缺乏依据的排行榜霸权、通用延迟/安全评级、隐私/合规保证以及无依据的事件声明。第 50 条现在链接具体的委员会指南，并说明按角色划分的范围与例外。
- 将 Clickyy 从 Start Here 移至 Computer Use；更正了规范仓库重定向与 AP2 徽章；退役了缺乏当前增长证据的过时 New/Updated 标签与 Hot 标签。新增 17 个有来源的 8 月 26 日–9 月 8 日时间线里程碑，修复缺失的翻译与时间顺序，并移除无依据的发布故事，而不是将其转化为已核实的历史记录。

**PR 审核决定 — 适用现行规则与既往记录：**

| PR | 贡献者 | 处理结果与理由 |
|---|---|---|
| [#91](https://github.com/Zijian-Ni/awesome-ai-agents/pull/91) | @Avraham-K | Cog Depot 已在 en/zh/ja 中手动收录，状态为未核实；需区分 MIT 客户端与经纪费托管同市场交易保证。 |
| [#92](https://github.com/Zijian-Ni/awesome-ai-agents/pull/92) | @mahirhir | Tracefold 依据五份及以上清单的并行投稿规则拒绝；已确认真实实现，但未确立独立采用。 |
| [#93](https://github.com/Zijian-Ni/awesome-ai-agents/pull/93) | github-actions | 较早的英文日期徽章补丁已被取代；Flowise 归档结论已跨语言收录。 |
| [#95](https://github.com/Zijian-Ni/awesome-ai-agents/pull/95) | @KongFangXun | sofagent 依据并行投稿规则拒绝；提交时的 diff 审计不能确立通用的注入防护。 |
| [#96](https://github.com/Zijian-Ni/awesome-ai-agents/pull/96) | @GitSerge-crypto | AOTrust 已在 en/zh/ja 中手动收录，状态为未核实；签名哈希/时间戳回执不能确立内容正确性或服务保证。 |
| [#97](https://github.com/Zijian-Ni/awesome-ai-agents/pull/97) | @InsightFactoryAPP | YYLO 的真实 CLI 与细致翻译已确认；依据并行投稿规则拒绝。在其他清单的合并不能豁免该规则。 |

**维护与验证：**

- 修复了包含 TOC 锚点或遗漏带 emoji 章节的计数。此前
  910+ 徽章与 879 个实际条目不一致；当前的 910+
  徽章正确地将 916 个实际目录出现次数向下取整。
- 同步现在检查表格行/来源顺序与场景计数，而不仅是项目符号。修复了缺失的已翻译对比/时间线/反推荐行，并同步了食谱组件，即使其单元格不含 URL。Markdown 锚点必须指向真实标题；虚构的重复锚点后缀不再通过。
- HTTP 检查保留 TLS 校验，用 GET 确认 HEAD 失败，并区分 404/410、访问拦截与传输错误。移除了笼统的厂商排除项与失败请求被误判为成功的问题。每周 CI 保留完整报告，并针对已确认的失效链接更新一个 issue。
- 月度状态自动化会标记所有语言中已确认的归档，且绝不单凭日历推进内容审核日期。它从仓库元数据查询中排除 GitHub 的产品路由。更新了长期维护说明与投稿指南；新增十项回归检查。
- 本地同步、Markdown、新鲜度登记表、计数与十项回归检查均通过。
  GitHub 的 Markdown API 以章节大小的分块渲染全部三个文件（整文件
  API 有 400 KB 上限）：各 28 张表与 116 个标题。最终 HTTP 证据覆盖 **1,207 个 URL：876 个成功、257 个徽章/分析排除、0 个确认失效、68 个受阻、6 个传输/TLS 失败**。受阻/出错 URL 仍未核实。HTTP 成功不等于事实核实。本轮未独立复现任何厂商基准、未测试付费权益，也未重新认证每一条保留的历史/营销声明。

### 2026-08-25 — 全清单维护轮：8 月 15–25 日浪潮、PR 审核、过时版本锁定清理（en/zh/ja）

距上一轮十天的完整逐品类刷新。三项并行的
研究（工具/框架、基础/多模态模型、Physical AI +
中国生态）加一次 PR 审核，每项都对照抓取的一手
来源核实（`fetch-verify.sh`、`gh api`、Hugging Face API，或用于 Unitree IPO 的东方财富 F10 上市
元数据）。条目计数现为 **879 / 879 / 879**（覆盖
en/zh/ja）；`sync_audit.py`、`check_markdown.py` 与 `refresh_counts.py` 均无问题
（导航表与徽章计数根据文件本身重新计算：基础
模型 205+→215+、多模态 45+→50+、Agent 记忆 20+→25+、Agent 经济
7+→8+、浏览器与 Web Agent 15+→20+、总资源徽章 880+→910+）。

**已审核 PR：**
- PR #85（`evandempsey:add-kolega-code`）— spam-guard 标记了 14 天内跨 awesome 清单的 24+ 个相同投稿，但底层项目是真实的（声称 Apache-2.0，PyPI 约 10.5k 次下载/月）。独立核实后，发现许可证声明是**错误的**（实际为 BSL 1.1，变更日期
  2030-08-12），于是以更正后的许可证与 `⚠️ Unverified` 标签跨三种语言手动收录，随后署名关闭 PR
  （直接合并会跳过 zh/ja 并保留错误许可证）。

**+新增（11 个条目 + 1 处仅 CHANGELOG 的更正）：**
- **OpenBot**（CopilotKit，8 月 17 日）— 自托管 AG-UI 协作平台。
- **Cumora**（8 月 17 日）— 面向 AI 队友的跨平台团队聊天，可通过 BYOA 接入本地 Claude Code/Codex/Grok Build/Cursor。
- **macOS Harness**（Browser Use，8 月 17 日）— 面向 macOS 的最精简官方计算机使用 harness。
- **Cursor Origin**（8 月 17 日）— Cursor 内部的 Agent 级 git 托管；并入现有 Cursor 条目，同时纳入 8 月 19 日的 Cloud Agent 订阅/`/goal`/VM 隔离子 Agent 更新。
- **Slack + Microsoft Teams 中的 GitHub Copilot**（8 月 21 日）— 通过 `@GitHub` 共享云 Agent 会话。
- **The New MCP Roadmap**（8 月 22 日）— 核心维护者在 `2026-07-28` 之后的优先事项。
- **DeepSeek-V4-Flash-Vision-Exp** Files API 说明、**Agno v3.0.0** 破坏性发布、**Dify 1.17.0**（E2B 沙箱、Skill 管理器）、**OpenWiki**（LangChain，15K+ stars，8 月 25 日自校正记忆）— 此前完全未出现在清单中。
- **MiniMax H3**（2026 年 7 月，开源权重全模态视频+音频）与 **MiniMax-H3-Fun-Controlnet-Union**（8 月 24 日，阿里 PAI）— H3 在基础模型、视频生成与中国生态章节中取代 Hailuo 2.3 成为 MiniMax 的视频旗舰。
- **MiniMax Music 3.0**（8 月 13 日，开放权重，5 分钟歌曲）— 取代 Music 2.6 成为旗舰。
- **MAI-Code-1.1-Flash**（8 月 11 日）、**MAI-Image-2.6**（8 月 10 日，截至 8 月 18 日编辑榜第 2→第 3）、**MAI-Cyber-1-Flash**（8 月 13 日）— 三款 Microsoft MAI 模型在此前截止点之前已发布，但从未被添加。
- **Waymo**：移除休斯顿等候名单（8 月 20 日），首次公开其车载计算（含定制 5nm 传感器融合 ASIC，8 月 20 日），以及慕尼黑/德国市场进入公告（8 月 25 日）— 并入现有 Waymo 条目。
- **Unitree 上海 IPO** — 将模糊的“2026 年 8 月”占位替换为来自上交所转载 + 东方财富 F10 的已核实上市信息：8 月 19 日（8 月 10 日簿记）在科创板上市，代码 688836，40.45M 股，价格 RMB 150.80，募资约 RMB 6.10B，FY2025 营收 RMB 1.70B / 净利润 RMB 278M。

**~变更（过时版本锁定清理，8 月 15 日→25 日）：**
- **GPT-5.6 Sol 定价**：API 标价降至 **$4/$20**（8 月 21 日，促销至少到 2026 年 11 月 21 日）— 已在基础模型条目、成本表与模型选择指南中修正；补充了长上下文 2×/1.5× 附加费说明。
- **gpt-image-2**：新增 8 月 20 日的透明背景预览（`background=transparent`，仅 png/webp）。
- **Gemini 3.5 Pro“仍未发布”** 的截至日期从 8 月 13 日滚动到 8 月 25 日（仍未发布；Google 仍在训练 Gemini 4）。
- **DeepSeek V4-Flash 场景指南版本锁定**：此前引用的 **$0.14/$0.28** 数字既不符合高峰也不符合非高峰官方费率 — 已更正为真实的非高峰费率（$0.22/$0.66，为 $0.44/$1.32 高峰费率的一半），并附调度提示。
- 在“最佳中文支持”场景指南版本锁定中将 **Qwen3.7-Max → Qwen3.8-Max** — 3.8-Max（8 月 3 日发布）已在基础模型中，但该指南仍指向已被取代的 3.7 系列。
- 版本锁定刷新：Claude Code 2.1.233→2.1.245、Codex CLI 0.147.0→0.149.1、goose 1.46.0→1.47.0、Google ADK 2.7.0→2.7.1、Pydantic AI 2.31.0→2.34.0、Mastra 1.59.0→1.61.0、CrewAI 1.15.16→1.15.17、Microsoft Agent Framework 1.14.0→python-1.15.0/dotnet-1.19.0、OpenAI Agents SDK 0.21.0→0.22.0、OpenHands（新增 v1.15.0 说明）、OpenClaw（在 v2026.7.1-2 稳定版旁新增 v2026.8.1-beta.3 预览说明）。
- 定价表的“已重新核实”日期与来源说明日期从 2026-08-15 更新为 2026-08-25；页脚/徽章的“Last Updated”与“Resources”更新为 August 25, 2026 / 910+。

**研究产物**（未提交；仅供内部使用）：三份子 Agent 研究报告，分别覆盖工具/框架、基础/多模态模型，以及 8 月 15–25 日窗口的 Physical AI + 中国生态，每项声明均引用一个已抓取的一手来源。

---

### 2026-08-15 — 全清单维护轮：8 月 8–15 日浪潮、定价大改、过时声明清理（en/zh/ja）

距上一轮三天的完整逐品类刷新。以下每项新增与更正都对照抓取的一手来源核实（厂商博客、官方文档/定价页、PyPI/npm/HF API，或在一手来源阻止抓取时采用两个独立可靠媒体）。条目计数现为 **853 / 853 / 853**（覆盖 en/zh/ja）；`sync_audit.py` 与 `check_markdown.py` 均无问题。

**+新增（15 个条目 + 11 行时间线 + 2 篇论文）：**
- **Grok 4.6**（8 月 12 日）— SpaceXAI 面向长时运行 Agent 的新旗舰；在 AA Intelligence Index 上与 GPT-5.6 Sol 持平；成为 Cursor 新默认；8 月 14 日进入 GitHub Copilot。另有 **Grok Bot**（8 月 11 日早期 beta）与 **Grok Imagine Image 2.0**（8 月 7 日，T2I 与编辑 Arena 第 2）。
- **Gemini 3.7 Flash**（8 月 13 日）— Google 的新主力模型，2026 年 12 月 31 日前为 $0.75/$3.75 的引入价；在 3.5 Pro 仍未发布、Google 确认正在训练 Gemini 4 之际推出。
- **GLM-5.3**（8 月 14 日）— 智谱声称的最强开源权重编程模型，仅靠后训练就比 GLM-5.2 提升 50%；权重约在安全审核后两周发布（相关厂商声明已如此标注）。
- **Qwen3.8-27B**（8 月 14 日）— 在 HF 上以 Apache-2.0 发布的多模态开放权重，按期交付；注明了 Qwen3.8-Max 完整权重（`Qwen/Qwen3.8-2.4T-A95B`）。
- **DeepSeek-V4-Pro-0813 正式发布**（8 月 13 日）— 支持 Responses API、推理强度级别、Expert Mode。
- **Claude 文本水印 + 内容凭证**（8 月 14 日）— SynthID-Text + C2PA，以满足 EU AI Act。
- **Muse Spark 1.2 + Muse Code beta**（8 月 5 日）；**Amazon Bedrock AgentCore Runtime Instances 正式发布**（8 月 6 日，14 天会话）；**英国 AISI 遏制事件 INC-2026-07-28-01**（8 月 5 日披露）；**Unitree 上海 IPO**；**Waymo 18 县 CPUC 批准**（8 月 14 日）；**Pony.ai × Uber 欧洲**（8 月 14 日，2,000+ robotaxi）；论文 **ComBodied Agents** 与 **Co-Evolution in Agentic Systems**；时间线延伸 8 月 3 日 → 8 月 14 日。

**~变更（定价）：**
- **Claude Sonnet 5 的 $2/$10 转为永久价**（8 月 10 日）— 9 月 1 日的 $3/$15 涨价被取消；已在条目、成本表与场景指南中修正。
- **DeepSeek 自 8 月 16 日 16:00 UTC 起实行分时定价** — 统一价结束；采用高峰/非高峰（非高峰低 50%），实际涨幅显著；重写了“价格统一”的来源说明。
- 依据当前 OpenAI 定价页，**GPT-5.6 Terra $2/$12 与 Luna $0.20/$1.20**（表中此前为 $2.50/$15 与 $1/$6）。
- 依据官方页面补充了 Gemini 3.6 Flash / 3.5 Flash-Lite 的价格。

**~变更（过时声明与更正）：**
- 因可能存在“Critical”网络能力，OpenAI **Astra 开发放缓**（8 月 7 日）；已告知白宫。
- 截至 8 月 13 日，**Gemini 3.5 Pro** 仍未发布；Google 拒绝讨论其命运，并正在训练 Gemini 4。
- **Manus 所有权已解决**（8 月 11 日）：随着 Meta 解除 $2B 收购，它恢复独立运营；三处“有争议/未解决”的措辞均已替换。
- **Hermes Agent v2026.8.3 与 Superpowers v6.2.0 并不存在** — 已根据仓库发布页更正为真实的最新版本（v0.19.0“2026.7.20”与 v5.1.0）。**Embabel “1.0 正式发布”同样缺乏依据** — 最新标签是 v0.5.0 预发布版；条目与时间线行已重写。
- **DYNA-2** 曾被误述为基于机器人经验训练 — 已更正为 1M+ 小时的自我中心**人类**视频，并含人→机器人迁移规律。
- Cloudflare Agents Week 条目重新按真实的逐日公告标注日期（Wallets 8 月 4 日、WriteGuard 8 月 5 日私测、WebMCP + Kitesurf 8 月 6 日）。
- 在品牌重塑完成后，xAI 章节更名为 **xAI / SpaceXAI (Grok)**；将 Grok 4.5 的欧盟声明替换为实际的 7 月 17 日 API 控制台可用性。
- 更新了 Kimi K2.5 的停用说明（5 月 25 日结束；8 月 31 日完全停用）。
- 在一手核实后**移除**了 ⚠️ 未核实保留说明：Perplexity PC for Windows（找到真实 URL；重复条目合并 −1）、Seedance 2.5（seed.bytedance.com 一手来源；即梦 AI/豆包 Pro，而非“Dreamina”）、Grok Voice Think Fast 2.0、SeedRealtime（替换 404 URL；删除了未经证实的“300M 用户 / 约 50% 进度”数字）。
- 全栈版本锁定刷新：Claude Code 2.1.233、Codex CLI 0.147.0、goose 1.46.0、AG2 1.0.2（退出 beta）、Google ADK 2.7.0、Pydantic AI 2.31.0、Mastra 1.59.0、Agno 2.9.0、CrewAI 1.15.16、MAF 1.14.0、OpenAI Agents SDK 0.21.0、Agent Skills 0.6.7、Koog artifact 1.1.1、Pi v0.84.2、Aider“最后发布 2026 年 2 月”（此前误作“2025 年 8 月”）。
- Star 数：Browser Use 92K→109K（3 处）、A2A 25K+、Hermes/Superpowers 已刷新；Kimi K3 star 徽章重新指向真实的 `MoonshotAI/Kimi-K3`。
- 按 14 天规则退役 ⚡ 标签（Gemini 3.6 Flash、Inkling-Small、Kimi K3 权重、FLUX 3、V4-Flash-0731、Milvus 3.0、Devin Stacked PRs、Cursor iPad、τ²-bench、ElevenLabs Series D — 重新标注为其真实的 2 月 4 日完成日），并在符合条件处新增（Claude Code、goose、Cursor、Amp、Waymo、Tesla FSD 2026.21.6……）。
- 页眉/页脚刷新：Last Updated 8 月 15 日、Resources 850+、最新新增“August 2026”。

**有意未收录：** Qwen3.8-Max 权重可用性仅由 HF 组织列表说明（逐模型 API 受限）；Cognition 的 $40B 融资标注为“报道”（仅二手摘要）；Seedance 2.5 API 价格（二手来源互相矛盾，且无 ByteDance 价目表）；所谓“Meta 暂停 Muse Video 推广”（无一手来源）；CNBC 的 Unitree 估值仅引自标题。

### 2026-07-30 (d) — 7 月下旬生态轮：Cosmos 3、ElevenLabs、Browser Use 的一手来源升级

逐项处理了剩余的分类研究线索，写前都对照第一方页面核实。亮点在于：现有条目原本引自二手报道，结果发现比厂商自己发布的内容更单薄或更含糊。

- **NVIDIA Cosmos 3** — 条目原引自 Axios 新闻综述，且仅描述为“基于物理与空间几何而非纯文本训练”。现改为引用 [NVIDIA 自己的公告](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/)，并据此重写：统一视觉推理 + 多模态生成 + 动作预测；据报在 VANTAGE-Bench 与 TAR 流量异常挑战中位列开放 VLM 第一；在世界生成方面领先 Physics-IQ / R-Bench / PAI-Bench。**补上了此前完全缺失的许可证** — Linux Foundation **OpenMDW 1.1**，这是一份以模型为中心、覆盖权重、架构、文档、数据集、基准与代码的许可证。另新增 **Cosmos 3 Edge**（4B，端侧）与 **Cosmos Coalition**（FANUC、Fujitsu、Sony Group）。
- **ElevenLabs** — 新增 **$11B 估值下的 $500M D 轮** 与 **$500M ARR** 里程碑，二者均来自厂商自己的博客索引，新投资方包括 BlackRock 与 NVIDIA。
- **Browser Use** — 依据 releases API 标注版本为 **v0.13.7（2026 年 7 月 27 日）**。

### 有意未收录
约三分之一的调查条目因缺乏一手来源而被排除，包括：所谓 OpenAI Agent 零日第三方入侵（无官方披露，仅论坛/通讯传闻）；几笔仅见于聚合摘要的大额融资；一个仅以 Medium 文章为来源的电话 Agent 服务；以及若干基准领先声明。一份据报的“LangGraph v1.3.14”被拒绝，因为 releases API 返回的最新版本是 **1.2.10** — 清单保留 API 核实的数字。

调查中的两项声明也被本轮早些时候已收集的证据反驳，因而**未**传播：其一，Claude Fable 5 / Mythos Preview 是未经确认的产品名（它们出现在 Anthropic 自己的定价文档中）；其二，Claude Opus 4.8 可能不存在（它作为旧版层级列在 Anthropic 定价页上）。

---

### 2026-07-30 (c) — 跟进：许可证更正、未发布权重标注、新增 Qwen3-Embedding

对本地模型 / 嵌入研究的第二遍处理：直接对照 Hugging Face API 核实每个剩余线索，而非信任研究摘要。

- **MiniMax M3 曾被标为 MIT — 并非如此。** 模型卡声明 `license: other` 与 `license_name: minimax-community`，即一份定制社区许可证。已在 en/zh/ja 更正，补充了真实权重路径（`MiniMaxAI/MiniMax-M3`，82 个文件，无门控），并指向其 SWE-bench Pro 数字的基准说明。这是本轮发现的第三处许可证误标（此前为 Kimi K3 与 Gemma）——“开放权重”总被写成“MIT/Apache”而未核实。
- **Inkling-Small 已公告但未发布。** 它此前被列为可用的普通模型，标注“12B 激活参数”。核实结果：`thinkingmachines` HF 组织只有 `Inkling` 与 `Inkling-NVFP4`，**没有 `Inkling-Small` 仓库**，官方 Inkling 页面只列出 975B/41B 配置。现标注 🧪 并附明确的“权重尚未发布”说明；所报约 276B/12B 的数字予以保留，但标注为未经确认，而非当作事实陈述。
- **+ Qwen3-Embedding-8B / -4B / -0.6B** 已加入嵌入模型表（均为 Apache-2.0，HF 核实，`-0.6B` 下载量超过 10M）。该表此前只列专有 API 加上 BGE-M3/Jina/Nomic，因而完全遗漏了最强的可自托管多语言选项。另加说明：截至 2026-07-30，**没有 OpenAI `text-embedding-4`**。
- **+ MiniMax-M3** 已加入本地部署表，其单元格如实写“总参数未披露”，而非猜测数字。

本次研究中的基准领先数字**未**写入：相同套件在不同来源中出现三个不同的报告领先者，且无一能追溯到一手排行榜。新的基准说明块正是为此而设。

---

## 2026-07-30 (b) — 推荐新鲜度大改：清除过时建议、移除虚构条目、重建已核实的定价/本地模型、新增两道审计关卡

本轮针对的是现有检查此前看不见的一种失效模式。`sync_audit.py` 守护 en/zh/ja 结构，`check_markdown.py` 守护语法，但没有任何检查去防止那些告诉读者**今天该用什么**的章节仍在点名过时模型。它们确实过时了。“模型选择”章节仍以“Claude Opus 4.7 (/think xhigh)”和“Gemini 2.5 Pro — 2M 上下文”开头——一个模型已被两代取代，一个上下文窗口从未真实存在。

### 🚨 移除 — 虚构条目
- **“Llama 5”（600B+，2026 年 4 月 8 日）并不存在，已被移除。** 它曾被 AI 新闻聚合器广泛转载，并被 LLM 搜索摘要言之凿凿地断言，条目就是这样混进来的。核实：`meta-llama` Hugging Face 组织**没有任何 Llama-5 权重**（最新的 Llama 系列上传是 Llama-4-Maverick，2025-05-22；在该作者下搜索 `Llama-5` 返回 0 条结果），且维基百科的 Llama 条目写明“最新版本是 2025 年 4 月发布的 Llama 4”，并称 **Muse Spark 于 2026 年 4 月取代了 Llama 系列**。该位置现改为明确的 ❌ 辟谣说明，而非静默删除，以免下一位在别处读到该说法的贡献者再次加入。反推荐中相应新增一行，提醒不要基于未发布的旗舰模型进行构建。

### ~ 依据一手来源更正
- **API 成本表已重建**，依据 `platform.claude.com/docs/en/about-claude/pricing` 与 `developers.openai.com/api/docs/pricing.md`。新增 Opus 5、Fable 5、GPT-5.5、GPT-Realtime-2.1、DeepSeek V4-Pro；新增 Max Output 列。
- **Claude Haiku 4.5 曾被列为 1M 上下文 — 实际是 200K。** 已在表中与模型选择中修正。
- **Gemini 2.5 Pro 的上下文窗口是 1M，而非 2M**，三种语言均已修正。2M 数字属于仍未发布的 Gemini 3.5 Pro。`freshness_audit.py` 现在会在该问题重现时让构建失败。
- **o3 退役日期已正确拆分**：2026-08-26 退出 ChatGPT，但根据 OpenAI 弃用页，`o3-2025-04-16` / `o3-pro-2025-06-10` 的 **API 快照将于 2026-12-11 移除**，替代为 `gpt-5.6-sol`。
- **GPT-Live-1 已澄清为仅限 ChatGPT** — 它确实存在（[OpenAI，7 月 8 日](https://openai.com/index/introducing-gpt-live)），但没有 `gpt-live-1` API 模型；`gpt-realtime-2.1` 与 `gpt-live-transcribe` 才是程序化路径。
- **DeepSeek V4 定价再次确认为统一价**（无高峰/非高峰），直接依据官方定价页，缓存命中率约为缓存未命中的 2%。
- **Grok 4.5 再次确认**为 500K 上下文、$2/$6，来源 `docs.x.ai/docs/models`。

### ~ 依据已核实 HF 路径重建本地部署表
现在每一行都带有**精确的 Hugging Face 仓库 id**、许可证，以及分开的总参数/激活参数列，全部于 2026-07-30 对照 HF API 核查。
- **“Gemma 4 27B”并不存在**，已被移除 — 真实的 Gemma 4 系列是 E2B / E4B / 12B / 26B-A4B / 31B。
- **Mistral Small 4 是 119B MoE、激活 6B**，而非“24B 稠密”；正确 id 为 `mistralai/Mistral-Small-4-119B-2603`。
- **新增 Qwen3.6-35B-A3B** — 3B 激活参数使其成为每 GB 质量最佳的本地选择，而它此前完全缺失。
- 新增 Inkling、DeepSeek V4-Flash/Pro、Kimi K3 行，附如实的 VRAM 档位，并说明 MoE“可装进 4 GB”指的是*配合卸载后可装下*。
- **许可证已更正**：Kimi K3 是带收入门槛的定制非 OSI 许可证，Gemma 受 Gemma Terms of Use 约束 — 两者都不是 Apache/MIT。

### + 新增
- **[Gemini 3.6 Flash](https://github.com/google-gemini/cookbook)** 与 **[Gemini 3.5 Flash-Lite](https://github.com/google-gemini/cookbook)**（均为 2026 年 7 月 21 日）— **两者此前完全未列出。** 通过官方 Gemini cookbook 提交“Add Gemini 3.6 Flash & Gemini 3.5 Flash-Lite”及其快速入门中的 `gemini-3.6-flash` / `gemini-3.5-flash-lite` id 得到第一方确认。3.6 Flash 在 Agent/多模态工作上更强，*且价格低于* 3.5 Flash；3.5 Flash-Lite 现为最便宜的 Gemini 档位。
- **[Gemini 3.1 Pro](https://deepmind.google/technologies/gemini/)** 作为独立条目，标注 `-preview` 且无免费层。
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** v2.21.0 — 一个重要框架，此前**完全不在框架章节中**。
- 在“基准与排行榜”顶部新增**基准阅读指南**，涵盖：(a) 三个可靠追踪器同一天给出三个不同的 SWE-bench Verified 领先者，差距约 8 分；(b) **SWE-bench Pro 存在缺陷** — OpenAI 2026-07-08 的审计发现其 731 个公开任务中约 27%（AI 评审）到约 34%（人类工程师）有缺陷，并撤回推荐 — 以及 (c) 90 分中段的饱和使零点几分的差距毫无意义。SWE-bench Pro 自身的条目现在内联附带该警告。
- 依据 GitHub releases API 刷新版本标注：LangGraph（1.2.10）、**CrewAI（1.15.9，7 月 30 日 — 清单此前写 1.14.6）**、Mastra（`@mastra/core@1.53.0`）、Google ADK（v2.5.0）。

### 🔧 工具 — 两道新关卡，均已接入 CI
- **`scripts/freshness_audit.py`** — 若某参考章节推荐了已被取代的模型则构建失败，并捕获反复出现的事实陷阱（2M/2.5-Pro 混淆、Opus 4.7“200K”、“$15/$75”的 Opus 定价）。它刻意区分范围：历史章节与*清单*表可以点名旧模型，反推荐行可以在“不要使用”列点名它们，但“改用”列与所有散文建议必须是最新的。首次运行在三个文件中标记了 **134 条过时推荐**；现在为零。
- **`scripts/refresh_counts.py`** — 从文件本身重新计算每个对外宣称的计数并重写。导航表声称“23+”个框架，实际为 43 个；“16+”个安全工具，实际为 33 个；徽章写 780+，实际为 812。少报看似合理，因而无人察觉。`--write` 会修正全部三个文件；首次运行更正了 **58 个过时计数**。
- `.github/workflows/structure-check.yml` 现在在每次 PR 与推送到 main 时运行 `sync_audit.py`、`check_markdown.py` 与 `freshness_audit.py`。

### 验证说明
凡无法追溯到一手来源的声明都**被排除**，而非猜测。搜索摘要报告的若干基准领先数字正是据此被拒绝。此环境中 `web_fetch` 因 SSRF 防护而被阻断（WSL DNS 将公共主机名映射到 `fc00::/7` / `198.18.x`），因此核实改由 `tools/fetch-verify.sh`（curl + 真实 UA + pandoc，打印 HTTP 状态）、GitHub releases API 与 Hugging Face models API 完成。

---

## 2026-07-30 — 7 月 30 日维护：PR #68/#69/#70、7 月下旬新增、事实更正、**恢复完整 en/zh/ja 同步** + 工具

### PR 分诊（三项全部接受，由维护者合并并同步 en/zh/ja）
- **PR #68 — [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench)**（reacher-z，披露维护者关联）— **接受，并更正了数字。** 提交的条目写“163 个网站上的 283 个任务”；[arXiv 摘要](https://arxiv.org/abs/2604.08523)称 **15 个类别、144 个平台上的 153 个日常在线任务**，而 claw-bench.com 当前排行榜显示的是 130 个任务 / 63 个平台的切片。按论文数字列出，并附头条结果（Claude Sonnet 4.6 为 33.3%）。真实项目：536 stars，Apache-2.0，2026-07-28 有推送。加入 **Agent 评估与可观测性**。
- **PR #69 — [AICraft](https://github.com/Easlie114514/AICraft)**（easlie114514）— **接受，标注 ⚠️ Unverified + 🇨🇳。** 真实仓库（Apache-2.0，Python FastAPI + React 19 + ChromaDB），但创建于 2026 年 6 月，10 stars、0 fork、单一维护者，因此与同类新自投稿一样按未核实处理。加入 **Computer Use 与桌面 Agent**。
- **PR #70 — [Darkmoon](https://github.com/ASCIT31/Dark-Moon)**（Dark-Moon-X）— **接受。** 健康项目：791 stars、132 forks、8 位贡献者、GPL-3.0，2026-07-27 有推送。保留贡献者建议的章节（**Agent 安全**），并将一句话描述扩展为涵盖隐私网关设计（在内容到达 LLM 之前，将真实 IP / 主机 / 凭据 / 路径替换为确定性占位符，再在本地还原）。

### ~ 更正（本轮每条均重新对照一手来源核实）
- **MCP 2026-07-28 规范** — 此前被列为即将到来的目标，且**链接到 5 月 21 日的候选发布文章**。该规范[已于 2026 年 7 月 28 日按期交付](https://blog.modelcontextprotocol.io/posts/2026-07-28/)；URL 重新指向实际发布文章，并据此重写条目：无状态核心（无 `initialize` 握手、无协议会话）、用 Multi Round-Trip Requests 取代保持打开的双向流、`Mcp-Method`/`Mcp-Name` 头部路由、可缓存的列表结果、RFC 9207 签发方校验、DCR → CIMD、Tasks 作为扩展加入 MCP Apps + EMA、正式的 12 个月弃用窗口。同时移除了一行现已多余的重复时间线，该行将认证变更误述为“OAuth 2.1 对齐”。
- **Manus AI** — 清单仍暗示 Meta 收购已完成。[中国国家发改委于 2026 年 4 月 27 日阻止了这笔约 $2B 的收购](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)，并命令双方撤回。两个 Manus 条目现在都将所有权描述为有争议/未解决，同时注明 manus.im 仍显示“part of Meta”横幅（已确认在线）。
- **Kimi K3 开放权重** — 此前为“2026 年 7 月 27 日（承诺）”。权重**已发布**：[moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)，无门控，97 个 safetensors 分片，`lastModified` 2026-07-27，约 99K 下载。规格也已更正 — **总参数 2.8T / 激活 104B**（清单遗漏了激活参数）、93 层、896 个专家（16 个选中 + 2 个共享）、MoonViT-V2 401M 视觉编码器、经 QAT 的 MXFP4 权重 + MXFP8 激活、带 $20M 收入 MaaS 门槛的定制 Kimi K3 License。补充了来自 [Moonshot 官方文档](https://platform.kimi.ai/docs/pricing/chat-k3.md) 的真实 API 定价：输入缓存命中 $0.30 / 未命中 $3.00，输出每 1M $15.00，另有 `reasoning_effort` 与 K3 专属的 `tool_choice` / 动态工具加载。
- **DeepSeek V4 定价** — 清单曾称 V4 发布“引入了高峰/非高峰 API 定价（北京高峰时段 2×）”。[DeepSeek 官方定价页](https://api-docs.deepseek.com/quick_start/pricing)显示**统一单一费率，无分时**。已替换为两个档位实际公布的价格（Pro $0.003625/$0.435/$0.87；Flash $0.0028/$0.14/$0.28 每 1M），另加 384K 最大输出与并发限制。
- **Google ADK** — “v2.0 处于 beta（v2.0.0b1，2026 年 4 月）；最新稳定版 v1.33”已严重过时。当前发布为 **v2.5.0（2026 年 7 月 16 日）**，并有一条并行的 v1.36.x 维护线（v1.36.2，7 月 21 日），经 GitHub releases API 核实。已在出现的两处修正。

### + 新增（已网络核实；镜像 en/zh/ja）
- **[Anthropic ↔ AMD](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)**（2026 年 7 月 22 日）— 自 2027 年上半年起在 AMD Helios 机架中部署最多 **2 GW** 的 Instinct MI450/MI455X；AMD 将向 Anthropic 投资**最多 $5B**。→ 基础模型 › Anthropic + 时间线。
- **[Anthropic 关于开放权重模型的立场](https://www.anthropic.com/news/position-open-weights-models)**（2026 年 7 月 27 日）— Dario Amodei：“Anthropic 从未主张禁止开放权重模型。” → 基础模型 › Anthropic + 时间线。
- **[FLUX 3](https://bfl.ai/blog/flux-3)**（2026 年 7 月 23 日，早期访问）— Black Forest Labs 的首个统一多模态模型（在同一架构中实现图像 + 视频 + 音频 + 动作预测），20 秒视频并带原生同步音频；包含厂商自报的偏好率并标注为初步结果。→ 图像生成 + 时间线。
- **[Reve](https://reve.com/)** — 布局优先的图像模型，支持原生 4K 与元素级重渲染。→ 图像生成。
- **[Decart Lucy 2.5](https://decart.ai/)**（2026 年 7 月）— 实时视频/世界变换，是 Decart“Live AI”推进的一部分。→ 视频生成。
- **[Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0)**（2026 年 7 月 29 日）— 全文搜索、监控与告警，Observations/Metrics API v2 声称最高快 165×。→ 评估与可观测性 + 时间线。
- **[Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0)**（2026 年 7 月 29 日打标签）— 基于 Parquet/Lance/Iceberg 的湖原生 External Collections、Storage V3、`TEXT` 成为一等类型、多向量 `StructList`。→ RAG 与知识库 + 时间线。
- **[Elicit](https://elicit.com/)** — 研究助手；于 2026 年 7 月 15 日发布公开 [API + MCP 服务器](https://elicit.com/blog/elicit-api)。→ AI 研究工具。
- **[Amp](https://ampcode.com)**（Sourcegraph）— **此前完全缺失。** 订阅 beta（7 月 18 日）、自调度 Agent（7 月 21 日）、Multiplayer 共享线程（7 月 22 日）、[事件驱动的 Orbs](https://ampcode.com/news/event-driven-orbs)（7 月 23 日）。→ 终端与 CLI Agent。
- **[ZCode](https://zcode.z.ai)**（ZCode 3.0，2026 年 7 月）— Z.ai 面向 GLM-5.2 的官方 Agent 开发环境。→ 终端与 CLI Agent。
- **[RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/)** — Ruflo 中 CVSS 10.0 的未认证 MCP 桥接，可触达 233 个工具；被投毒的 **AgentDB** 记忆在补丁后仍存活，因此恢复需要轮换凭据*并*审计记忆。→ Agent 安全 + 时间线。
- **[Claude Code 符号链接外泄](https://hackread.com/tego-ai-discloses-second-claude-flaw-in-a-week-hidden-link-silently-sends-files-to-attackers/)**（Tego AI，2026 年 7 月 24 日）— `CLAUDE.md` 的 `@import` 经符号链接将项目外文件拉入首个请求且无提示；Anthropic 以“Informative”关闭。→ Agent 安全。
- **[LangChain Retrievers](https://github.com/langchain-ai/langchain)** 与第二个 **[DSPy](https://github.com/stanfordnlp/dspy)** 条目 — 二者此前只存在于 zh/ja；已补充英文对应，使 EN 仍为超集。

### 🔁 en/zh/ja 同步 — 消除漂移（重头戏）
三个文件已悄然分叉。条目计数为 **795 / 794 / 792**，存在 12 组真实结构漂移；现在为 **782 / 782 / 782 且零漂移**，已机械核实。
- **zh 与 ja 缺失整个快速导航表**（28 行）— 已用各文件自己的翻译锚点在两者中重建。
- **ja 缺失整个“生态选择”子章节** — 已补充。
- **条目被归入错误标题**，会静默误导按章节浏览的读者。修复约 30 处位置，包括：`physical-ai-toolchain` + `PhyAgentOS` 本应位于*Physical AI › 基础模型*却放在*终端与 CLI Agent*；4 个 IDE 工具（Cursor Router、Devin Desktop、JetBrains Rider 2026.2、Android Studio Quail 2）归入*自主软件工程师*；**9–11 个人形机器人条目归入*自动驾驶***；DeepLearning.AI 课程与 Agent Hospital 论文归入*精选清单*。
- 移除了仅存在于 zh/ja 的过时重复条目（`Tesla Optimus Gen3 → tesla.com`，已被更丰富的 teslarati 来源条目取代）以及一行重复的 ja Braintrust 行。
- 在 17 个章节中将条目**排序**规范为与 EN 一致。
- 补齐 zh/ja 缺失的 9 个值得关注项目条目（Google I/O 2026、阿里峰会、Guaranteed Capacity、JADEPUFFER、Kimi K3、Antigravity 2.0、GPT-5.6 Sol 延期）。

### 🔧 新增工具
- **`scripts/sync_audit.py`** — 结构漂移审计器。按位置比较三个文件（标题已翻译，因此按层级/顺序与不可翻译的 URL 匹配），通过多重集比较报告各章节缺失/多余/错序的条目，并仅在重复 URL 的重复次数跨语言*不对称*时标记（8 个 OpenAI 模型合理地共享 `openai.com` 没问题；同一 URL 在一种语言出现 3 次、另一种出现 2 次则不行）。漂移时以非零退出，因此可作 CI 关卡。
- **`scripts/check_markdown.py`** — 捕获链接检查器无法发现的问题：页面内锚点无法解析到真实标题（近似 GitHub 的 slug 算法）、表格行数与表头列数不一致、条目语法错误，以及未闭合的代码围栏。

### ✅ 已执行的验证
- **30/30 个新增或重指向的 URL 返回 HTTP 200**（逐一检查）。
- `scripts/sync_audit.py` → *en/zh/ja 完全同步*（每个 115 个标题、782 个条目）。
- `scripts/check_markdown.py` → 三个文件均*结构干净*。
- 通过 GitHub API 重新检查了 19 个所列项目的仓库健康状况。其中两个确实安静，值得一提：**explodinggradients/ragas**（最后推送 2026-02-24）与 **THUDM/AgentBench**（最后推送 2026-02-08）；其余均在最近几天内有推送。
- **有意略去：** 据报的“Google Lyria 3.5 / Flow Music”发布。多个二手来源描述了它，但无法解析出规范的公告 URL，因此宁可略去，也不作推测性引用。同样略去：若干到达时没有可抓取一手来源的声明（一项 FCC 人形机器人进口命令、一次 OpenAI Atlas 关停、一项 Midjourney V8.1 默认变更）— 已标记供下一轮处理，未依据二手证据发布。

### ~ 变更
- **徽章**（全部三个文件）：Last Updated → July 30, 2026；Resources → 780+；Spam_Audited → 2026-07-30。EN 页脚资源计数与日期已同步更新。

## 2026-07-25 — 7 月 25 日维护：Claude Opus 5、Inkling、PR #64/#65（Genesys + Hellomatik）、en/zh/ja 同步；第二波跨品类扩展

### PR 分诊
- **PR #64 — Genesys (Astrix Labs)** — **接受并手动合并**。因果图记忆引擎（AGPL-3.0，MCP 原生，13 个工具）；作者自报 LoCoMo 得分 85.55；单一维护者自投稿条目，按项目惯例标注 ⚠️ Unverified。放入 **Agent 记忆** 章节。条目已同步到 zh-CN 与 ja；PR 以维护者合并评论关闭。
- **PR #65 — Hellomatik** — **接受并手动合并**。商业 AI Agent 平台（WhatsApp/邮件/网页，Shopify/Stripe/Sage 集成，声称 25–30% 的聊天转销售转化率）；标注 💰 Freemium + ⚠️ Unverified。放入 **企业级 Agent 平台**（比原 PR 位置更准确）。条目已同步到 zh-CN 与 ja；PR 以维护者合并评论关闭。

### + 新增（已网络核实；镜像 en/zh/ja）
- **[Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)**（Anthropic，2026 年 7 月 24 日）— 第五代旗舰，性能接近 Fable 5，输入/输出每百万 $5/$25；1M 上下文、128K 输出；Claude Max 默认；API：`claude-opus-5`。加入 **基础模型 › Anthropic** 与 **2026 AI 时间线**。
- **[Inkling](https://thinkingmachines.ai/blog/introducing-inkling)**（Thinking Machines Lab / Mira Murati，2026 年 7 月 15 日）— 975B MoE（激活 41B）、45T token 预训练、1M 上下文、Apache 2.0 开放权重；原生多模态（文本/图像/音频/视频）；Inkling-Small（激活 12B）同期发布。基础模型中新增 **Thinking Machines Lab** 子章节。加入 **2026 AI 时间线**。
- **[Genesys](https://github.com/Astrix-Labs/Genesys)**（PR #64）— 因果图记忆引擎，⚠️ Unverified，加入 **Agent 记忆**。
- **[Hellomatik](https://hellomatik.com)**（PR #65）— AI Agent 平台，💰 Freemium + ⚠️ Unverified，加入 **企业级 Agent 平台**。

### ~ 变更
- **2026 AI 时间线**：三种语言文件均新增 2 行（Inkling 7 月 15 日、Claude Opus 5 7 月 24 日）。注：Grok 4.5、Kimi K3 已在 7 月 17 日审计轮中存在。
- **徽章**：全部三个 README 文件中 Last Updated → July 25, 2026；Resources → 590+；Spam_Audited → 2026-07-25。

### en/zh/ja 同步（第一波）
- 全部 4 个新条目（Claude Opus 5、Inkling、Genesys、Hellomatik）均已出现在 README.md、README.zh-CN.md 与 README.ja.md 中。
- 中文描述：自然的技术中文。日文描述：标准技术日文，并使用恰当的片假名。

### + 新增 — 第二波：跨品类扩展（en/zh/ja 同步）

**多模态与生成式 AI**
- **[Qwen-Image-3.0](https://qwenlm.github.io/)**（阿里巴巴，2026 年 7 月 20 日）— 第三代图像模型，写实 + 文字渲染 + 多主体一致性。加入 **图像生成**。
- **[Gemini Omni Flash（视频）](https://deepmind.google/technologies/gemini/)**（Google，2026 年 7 月预览）— 高速近实时视频生成。加入 **视频生成**。
- **ElevenLabs Eleven v3 / ElevenLabs（语音章节）** — 追加 2026 年 7 月更新：Music Finetunes API、按 Agent 的情感分析、嵌套转接、RAG 知识库查询、更快的生成。

**Agent 框架**
- **Microsoft Agent Framework** — v1.12.1（2026 年 7 月 22 日）详情追加到现有条目。
- **[ServiceNow Build Agent](https://www.servicenow.com/products/ai-agents/)**（2026 年 7 月正式发布）— 面向 Cursor/Devin Desktop/Claude Code/GitHub Copilot 的跨 IDE AI Agent。加入 **Agent 框架**。

**Agent IDE 与可视化构建器**
- **[Cursor Router](https://cursor.com/)**（2026 年 7 月）— 智能模型路由系统（Intelligence/Balance/Cost 模式），集成 Grok 4.5。
- **Devin Desktop 2026 年 7 月更新** — 支持 GPT-5.6/Claude Opus 5/Claude Fable 5、Devin Outposts、Agentic MapReduce、收购 Poke。
- **[JetBrains Rider 2026.2](https://www.jetbrains.com/rider/)**（2026 年 7 月 22 日）— 增强 AI Agent 智能，集成 GitHub Copilot。
- **[Android Studio Quail 2](https://developer.android.com/studio)**（2026 年 7 月）— 重新设计的 Agent 模式、内存泄漏检测、AI 崩溃分析。

**编程 Agent**
- **[ChatGPT Work](https://openai.com/chatgpt/work/)**（OpenAI，2026 年 7 月 9 日）— 面向文件/应用的多步骤自主工作 Agent。
- **[Cursor iOS](https://cursor.com/)**（2026 年 7 月）— 用于 iOS 开发的移动应用。

**Physical AI 与具身 Agent**
- 引言段落更新：“2026 上半年，全球人形机器人初创公司融资创纪录地达到 $8.6B。”
- **[Boston Dynamics Atlas Gen 5](https://www.bostondynamics.com/atlas)**（2026 年）— 第五代 Atlas，复杂度降低一个数量级，现代 + Google DeepMind 部署。
- **[Figure 03 × BMW](https://www.figure.ai/)**（2026 年 6–7 月）— Figure 03 部署于 BMW 斯帕坦堡汽车工厂。

**浏览器与 Web Agent**
- **[Safari MCP Server](https://developer.apple.com/safari/technology-preview/)**（2026 年 7 月 1 日，Safari Technology Preview 247）— Apple 的原生浏览器级 MCP 集成；首个原生支持 MCP 的主流浏览器。

**语音与多模态 Agent**
- **[GPT Voice](https://openai.com/)**（OpenAI，2026 年 7 月 23 日）— ChatGPT Work 的语音界面，由 GPT-Live 驱动。

**个人 AI Agent**
- **Gemini Spark** — 注明 2026 年 7 月扩展到 Pro 层。
- **[Gemini Notebook](https://notebooklm.google.com/)**（2026 年 7 月）— NotebookLM 更名；新增代码执行、图表生成、来源引用。

**手机 Agent**
- **[iOS 27 Siri AI（预览）](https://www.apple.com/ios/)**（2026 年 7 月预览，2026 年秋正式发布）— 重建的 Siri，支持跨应用上下文、自然语言快捷指令、多 AI 市场。
- **[欧盟 Android AI 开放裁定](https://ec.europa.eu/)**（2026 年 7 月 17 日）— 欧盟要求 Google 在 2027 年 8 月前向竞争对手 AI 开放更深的 Android 访问权限。

**企业级 Agent 平台**
- **[OpenAI Presence](https://openai.com/)**（2026 年 7 月 22 日）— 企业 Agent 部署平台，声称 75% 的自主电话支持解决率。

**Agent 评估与可观测性**
- **[aws-bench](https://github.com/aws-samples/aws-bench)** — AWS 开源基准，用于评估 AI Agent 在 AWS 特定任务上的表现。

**AI 研究工具**
- **[Strands Evals (AWS)](https://github.com/strands-agents/evals)** — AWS 面向 Agent 工作流的评估框架，Apache-2.0。

**中国 AI 生态**
- **[Kimi K3](https://kimi.moonshot.cn/)**（Moonshot AI，2026 年 7 月 16 日）— 2.8T MoE，7 月 27 日开放权重。
- **[Qwen 3.8-Max](https://qwenlm.github.io/)**（阿里巴巴，2026 年 7 月 19 日预览）— 2.4T MoE 预览。
- **[DeepSeek V4](https://www.deepseek.com/)**（2026 年 7 月）— 1M 上下文，分时定价。

**2026 AI 时间线**
- 新增 8 行：7 月 17 日（欧盟裁定）、7 月 19 日（Qwen 3.8-Max）、7 月 20 日（Qwen-Image-3.0）、7 月 22 日（Grok 4.5 推出 + MAF v1.12.1 + OpenAI Presence）、7 月 23 日（GPT Voice）、7 月 27 日（Kimi K3 开放权重）、7 月 28 日（MCP 规范）。
- 7 月 8 日、7 月 9 日条目确认已在此前第一波/前轮中存在；无重复。

### ~ 变更（第二波）
- **徽章**：全部三个 README 文件中 Resources → 610+。

### en/zh/ja 同步（第二波）
- 全部第二波条目均已镜像到 README.md、README.zh-CN.md 与 README.ja.md。
- 中文：自然的技术中文，中国实验室条目标注 CN 旗帜 emoji。日文：标准技术日文，产品名使用片假名。

### ✓ 已验证
- Claude Opus 5：经 `anthropic.com/news/claude-opus-5` 确认定价与上下文窗口。
- Inkling：经 `thinkingmachines.ai` 与 Hugging Face 模型卡确认 Apache 2.0 许可证、Mira Murati 创立、参数数量。
- Genesys：确认 GitHub 仓库 `Astrix-Labs/Genesys` 在线、AGPL-3.0 许可证、MCP 工具数量、按作者的 LoCoMo 得分。
- Hellomatik：确认 `hellomatik.com` 在线、Startupbase 收录、集成信息。

## 2026-07-17 (second pass) — 全清单验证审计：150+ 处更正、消除漂移、en/zh/ja 同步

### 背景
- 每个品类都由并行的研究轮次逐条对照一手来源（厂商博客、GitHub 仓库、发布页、排行榜）重新核实。本轮聚焦**准确性** — 修正累积的虚构/过时声明 — 并加入已核实的 7 月中旬新增。

### ~ 更正（重大，均已镜像 en/zh/ja）
- **移除虚构内容**：CrewAI 1.15.2/1.15.3 与 LangGraph v1.2.9（版本不存在）、“Google ADK 2.0 正式发布”（仅存在 v2.0.0b1 beta）、“Devin 3.0”（无此发布）、“Genie 4”、“DeepSeek-R2”（标注为 🧪 未发布/传闻）、“Hieroglyphic Benchmark”（泄露博客垃圾信息，已删除）、虚假的 WebArena“Muse Spark 69% 排行榜”声明、MCP 2026-07-28 虚构特性（Triggers / Skills-over-MCP）、“Gemini 2.5 Pro + Deep Think 2026 年 6 月 22 日”时间线行（2025 年事件）、Samsung/Cursor/CodexCLI 的夸大描述。
- **状态修正**：Claude Fable 5 — 出口管制于 6 月 30 日解除，7 月 1 日恢复全球访问（条目此前仍写“离线”）；PyRIT 并未归档（已迁移到 microsoft/PyRIT，活跃）；Void 是暂停而非归档；Roo Code 停止 → 转向 Roomote；Rasa 与 AutoGen 与 FastAgency 与 Aider 与 Inflection 与 Yi-Lightning → 💤；AgentGPT 于 2026-01 归档（非 2025-04）；GPT Engineer 于 2026-04 归档；Vanna 2026-03；Rebuff 2025-05；Limitless 被 Meta 收购；Moveworks 被 ServiceNow 收购（2025 年 12 月 15 日完成）；Manus 被 Meta 收购（约 $2B）；MultiOn 📦（重定向到 AGI, Inc.）；OpenAI Operator → ChatGPT Agent。
- **仓库迁移/更名**：A2A → a2aproject/A2A，Phidata → agno-agi/agno，Firecrawl → firecrawl/firecrawl（AGPL-3.0），Docling → docling-project，MetaGPT → FoundationAgents，SWE-bench → SWE-bench org，Codegen → codegen-sh/codegen，Vocode → vocode-core，AppAgent → TencentQQGYLab，Cozeloop → coze-loop，Lobe Chat → LobeHub，OpenCode → anomalyco（180K+ stars；已澄清同名归档项目，新增 Crush 后继），Kilo Code → kilo.ai（旧链接是一个无关的芬兰划船网站），Braintrust SDK 拆分，NVIDIA Cosmos → cosmos-predict2，Hy3 徽章/URL。
- **数字/日期**：对照 OpenAI 定价页核实 GPT-5.6 定价（Sol $5/$30，Terra $2.50/$15，Luna $1/$6；1M 上下文）；Kimi K3 $3/$15；K2.6 $0.95；Suno V4 → v5.5；Midjourney V8.1 4 月 14 日；Recraft V4.1；Hailuo 02 → 2.3；ChatGPT Images 2.0 / gpt-image-2 4 月 21 日；Koog 5 月 21 日；Grok Build 5 月 25 日（+ ⚠️ 仓库上传报道）；Cursor SDK 4 月 29 日；1X NEO 预购 2025 年 10 月 28 日；Prometheus $12B @ $41B；FSD v13 → v14；ERNIE 5.0 2025 年 11 月 13 日（+ ERNIE 5.1 5 月 8 日）；Command A 2025 年 3 月（+ Command A+ 5 月 20 日）；Nova 系列 2025 年 12 月 2 日；基准排行榜刷新至 2026 年 7 月（BenchLM、ARC-AGI-2、OSWorld、Arena、Terminal-Bench 2.0/2.1、GDPval、τ²/τ³、Gartner MQ 领先者含 GitHub Copilot）；对比表刷新（成本表现以 GPT-5.6 / Sonnet 5 / Opus 4.8 / Fable 5 / Gemini 3.1 Pro 开头；时间戳 → 2026-07-17）。
- **标签规范**：所有无效的 🆇 标签 → 🇨🇳；⚠️ Unverified 一致地应用于早期/自投稿条目（CorpusIQ、Agentage、mcp-gateway、agent-memory、prompt-firewall、AgentGate、WalletPrint、Ontheia、AI Growth Agents）；Declaration of Intelligence 降级为 ⚠️ 草案（v0.2，少数签署方）。
- **结构**：合并/移除重复条目（OpenAI Agents SDK ×2、E2B ×2、GAIA/GDPval/ALE 重复、Perplexity Computer 重复、表格上方游离的 Nokia/Alteryx、误置于 A2A 下的 Scout、8 行重复的 7 月时间线）；恢复标题下的章节标语；移除 CC0 按钮（许可证是 MIT）；对品类/资源徽章进行核对（580+）。

### + 新增（已核实；镜像 en/zh/ja）
- **模型**：ChatGPT Work（7 月 9 日）、Leanstral 1.5（7 月 2 日）、Robostral Navigate（7 月 8 日）、混元 Hy3 正式发布（7 月 6 日，Apache 2.0）、Step 3.7 Flash、ERNIE 5.1、Command A+、Nemotron-Labs-TwoTower、ZCode（智谱，7 月 2 日）、Seedance 2.5（6 月 23 日）、HappyHorse 1.1（6 月 23 日，替换命名错误的“Tianma”）。
- **标准/框架**：AGENTS.md、goose（Block，AAIF）、Crush、OpenCode（anomalyco）。
- **编程/基准**：Devin Security Swarm（7 月 1 日）、Harbor、ARC-AGI-3、Qwen Code。
- **浏览器/语音**：Claude in Chrome、Perplexity Comet、Grok Voice Agent Builder（7 月 1 日）。
- **Physical AI**：现代完成对 Boston Dynamics 的全面收购（估值约 $3.4B），三菱汽车 × Highlanders 谅解备忘录（7 月 9 日，更正了虚构的“N”命名）。
- **研究/学习对齐**：将 Hugging Face Transformers + DeepLearning.AI Short Courses 加入 EN（此前仅 zh/ja 有）。

### en/zh/ja 同步审计
- 三种语言的条目集合现已**完全一致（每种语言 584 个外链条目）** — 向 zh 回填 22 个、向 ja 回填 24 个 EN 条目；移除仅 zh/ja 的过时重复（Midjourney V7、Recraft V3）；7 月时间线块在三种语言中按相同内容重写（17 行）。

### ✓ 已验证
- 上述每项更正都追溯到本轮核查的一手来源（厂商博客 / GitHub 仓库 / 发布页 / 排行榜）。此环境无本地链接检查器（网络受限）；审计期间通过抓取抽查链接存活；推送时 CI lychee 将重新检查。

## 2026-07-02 — PR/issue 分诊、徽章刷新工作流合并、归档仓库标记、Claude Sonnet 5 + JADEPUFFER 新增（en/zh/ja 同步）

### PR / issue 分诊
- **PR #57 — 自动徽章刷新工作流（`.github/workflows/refresh-badges.yml`）** — **已合并**。正当的维护自动化（基于 cron 的 star 数徽章刷新），无垃圾标记，diff 单一用途。
- **PR #55 — cv.cm/v 收录** — **已关闭**。Spam-guard 标记了 14 天内跨 8 个 awesome-* 清单打开的相同 `cv.cm/v` 投稿 — 按[投稿指南](CONTRIBUTING.md#-quality-gate--what-gets-in)属于自我推广的批量模式，与产品本身是否正当无关。
- **PR #54 — AgentsCoin MCP 收录** — **已关闭**。Spam-guard 发现过去 14 天内向 awesome-* 清单（含本仓库）打开了 24 个近乎相同的 AgentsCoin PR — 同样的批量模式。
- **PR #52 — Hermes 语音 Agent 收录** — **已关闭**。Spam-guard 发现 14 天内向 awesome-* / 语音 Agent 清单打开了 12 个近乎相同的 Hermes PR — 同样的批量模式。
- **Issue #56 — codex-profiles 范围核查** — **已关闭**。相同的“Scope check” issue 文本在数天内出现在数十个其他 awesome-* / 编程 Agent 清单上 — 批量模式，尽管 codex-profiles 本身看起来是一个可靠的小工具（38 stars，活跃）。
- 四次关闭均使用标准的礼貌拒绝并说明理由模板，并为日后若出现自然增长而由第三方主动提名保留余地。

### + 新增（真实、已网络核实的进展；镜像 en/zh/ja）
- **Anthropic — [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)**（2026 年 6 月 30 日）：迄今最具 Agent 能力的 Sonnet 发布 — 在更高推理强度下，Agent 搜索（BrowseComp）与计算机使用（OSWorld-Verified）接近 Opus 4.8，成本-性能区间比 Sonnet 4.6 更宽；现为 Claude.ai Free/Pro 默认，也在 Max/Team/Enterprise/Claude Code/API 上提供（`claude-sonnet-5`）；引入价每百万输入/输出 token $2/$10，至 2026 年 8 月 31 日（之后 $3/$15）。
- **安全 — [JADEPUFFER（Sysdig 披露）](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/)**（2026 年 7 月 2 日）：首个有记录、由自主 AI Agent 端到端执行的勒索软件行动 — Langflow RCE（CVE-2025-3248）→ 凭据窃取 → 横向移动到生产 MySQL/Nacos → 31 秒内自我纠正失败 → 用临时 AES 密钥加密 1,342 个配置项，使赎金既无法支付也无法恢复。加入 **Agent 安全**（标注为威胁分析而非工具）与 **2026 AI 时间线**。
- **Agent 安全消除漂移**：发现并修复了 zh-CN/ja 相对英文的漂移 — **AgentGate、ActPlane、Microsoft Prompt Shields、Agent Name Service (ANS)、OpenAI Daybreak（2026 年 6 月条目）** 存在于 README.md，却缺失于 README.zh-CN.md 与 README.ja.md。已按英文相同顺序将五项全部回填到两个本地化文件。

### ~ 变更
- 三种语言均新增**上游归档标记**：**[PyRIT](https://github.com/Azure/PyRIT)**、**[OpenCode](https://github.com/opencode-ai/opencode)**、**[Void](https://github.com/voideditor/void)**、**[Verba](https://github.com/weaviate/Verba)** 现均已 GitHub 归档；每个条目标注 📦 **已归档** 并调整时态（Verba 已回填到此前缺失的 zh-CN/ja RAG 表中）。
- **2026 AI 时间线** — 全部三个文件新增 2 行（Claude Sonnet 5 6 月 30 日、JADEPUFFER 披露 7 月 2 日）。

### ✓ 已验证
- Claude Sonnet 5 的定价/定位直接经 `anthropic.com/news/claude-sonnet-5` 确认。
- JADEPUFFER 详情经 `hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/` 确认（HTTP 200，在线）。
- PyRIT/OpenCode/Void/Verba 的归档状态经 GitHub API 确认（`archived: true`）。
- 关闭前，4 个已关闭的 PR/issue 均对照 GitHub 搜索 API 核对了重复投稿次数。

## 2026-06-19 — 2026 年 6 月趋势回填至 README.md（en）+ en/zh/ja 重新同步与失效链接修复

### 背景
- 4 个最近合并的社区条目（**Prismix**、**Agentage Memory**、**NotFair**、**WalletPrint**）已存在于**全部三个** README 并已本地化 — 已就地核实（MCP / 工具与 API 集成 / Agent 安全 / Agent 评估），无需操作。
- 此前一轮曾将六项 2026 年 6 月趋势只加入 **zh-CN + ja** — 它们**完全缺失于 README.md（英文）**，且若干归类错误。本轮使英文对齐，并在三种语言间重新同步品类。

### + 新增至 README.md（英文）— 已网络核实，镜像到现有 zh/ja 条目
- **Agent 框架**：**[Vercel Eve](https://github.com/vercel/eve)**（2026 年 6 月 17 日，Vercel Ship 2026 — 文件系统优先的开源 TS Agent 框架，Apache-2.0）与 **[Databricks Omnigent](https://github.com/omnigent-ai/omnigent)**（2026 年 6 月 13 日 — 基于 Claude Code / Codex / Pi 的开源元 harness，Apache-2.0）。
- **企业级 Agent 平台**：**[Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents)**（2026 年 6 月 16 日，Data + AI Summit）、**[ZenseAI.AgentMesh (Zensar)](https://www.prnewswire.com/news-releases/zensar-technologies-launches-zenseaiagentmesh-to-accelerate-enterprise-ai-adoption-at-scale-302805437.html)**（2026 年 6 月 19 日）、**[Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/)**（2026 年 6 月 3 日全球推出）。
- **Agent 安全**：**[Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network)**（2026 年 6 月 18 日 — Visa Intelligent Commerce 上的 Agent 支付 + 身份）。

### ~ 变更 / 消除漂移（zh-CN + ja）
- 将归类错误的条目迁移到更正后的英文位置：**Vercel Eve** 从*Agent 间协议*移至*Agent 框架*；**Genie One / ZenseAI.AgentMesh / Meta Business Agent / Omnigent** 从*Agent 评估与可观测性*末尾移至*Agent 框架*（Omnigent）与*企业级 Agent 平台*（其余）。评估章节现在正确地以 **Prismix** 结尾。
- **修复上一轮引入的 4 个失效链接**（均返回 HTTP 404）：`vercel.com/blog/eve` → `github.com/vercel/eve`；`databricks.com/blog/introducing-genie-one` → 完整的 `…-genie-ontology-and-genie-agents` URL；`pymnts.com/…alchemy-teams-with-visa…` → CoinDesk；`about.fb.com/…/meta-business-agent-whatsapp-instagram-messenger/` → 官方 `about.fb.com/news/2026/06/meta-business-agent/`。

### ✓ 已验证
- 全部 6 个新增/更新 URL 返回 **HTTP 200**（curl GET，浏览器 UA）。每项趋势在每个品类中恰好出现一次，且在 en / zh-CN / ja 间一致。

## 2026-06-16 — 每周维护：PR 分诊 + 6 月 12–13 日更新 + 基础模型消除漂移（en/zh/ja 同步）

### PR 分诊
- **PR #41 — dependency-freshness-mcp** — **由维护者合并并同步 en/zh/ja**（贡献者只编辑了英文）。为 AI 编程 Agent 提供新鲜、可引用 npm/PyPI 事实的 MCP 服务器（最新版本、弃用、带日期的破坏性变更 diff）；远程经 Apify Standby + 本地 stdio。Spam-guard：✅ 无红旗。已加入三种语言的 **工具与 API 集成**，标注 🆕 ⚠️ **Unverified**（全新单一维护者仓库，创建于 2026-06-08，收录时 0 stars）— 与 The Colony 的处理一致。以署名/致谢评论关闭。
- **PR #42 — Seedream AI Studio** — **以超出范围 / SEO 批量垃圾为由关闭**。`seedream4.video` 是第三方封装网站，其页脚声明“not affiliated with, endorsed by, or sponsored by ByteDance”（PR 却误述为“by ByteDance”）。Spam-guard 标记 14 天内 100 个 PR，其中 60 个提交至 awesome-* 清单，同一标题出现在 37 个仓库，另有一场并行的“LLC Class”联盟链接批量投稿；投稿人披露了自动化外联流程。礼貌关闭（未合并）。

### + 新增（真实、已网络核实的 2026 年 6 月进展；镜像 en/zh/ja）
- **OpenAI — [GPT-Rosalind](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind/)**（2026 年 6 月 3 日）：OpenAI 生命科学前沿模型的重大更新（药物发现 / 基因组学 / 定量生物学 / 湿实验；在长程基因组学上比 GPT-5.5 少约 31% token）；研究预览向全球开放，Novo Nordisk 加入 Amgen / Moderna / Allen Institute / Thermo Fisher。
- **智谱 — [GLM-5.2](https://z.ai/blog/glm-5.2)**（2026 年 6 月 13 日）：编程优先的 744B-MoE 旗舰，1M token 上下文（约为 GLM-5.1 的 5 倍），在所有 GLM Coding Plan 档位上线；MIT 开放权重 + API 于发布周陆续推出（发布时未公布基准）。
- **Moonshot — [Kimi K2.7 Code](https://kimi.ai/)**（2026 年 6 月 12 日）：K2.6 的编程优先后继 — 1T MoE / 激活 32B，256K 上下文，Modified MIT，上架 Hugging Face + Kimi API；推理 token 用量约低 30%，在厂商 Kimi Code Bench v2 上 +21.8%。
- **IDE — Windsurf → [Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop/)**（2026 年 6 月 2 日）：Cognition 将 Windsurf IDE 更名为 Devin Desktop（windsurf.com → devin.ai）；Devin Local（Rust 重写）取代 Cascade，Agent Command Center 成为默认界面，开放 Agent Client Protocol；Cascade 于 2026 年 7 月 1 日停止支持。

### ~ 变更
- **Anthropic — [Claude Fable 5 + Mythos 5](https://www.anthropic.com/news/fable-mythos-access)** 在三种语言中均标注 **⚠️ 2026 年 6 月 12 日访问暂停**：一份美国政府出口管制指令（美东时间下午 5:21 收到）命令 Anthropic 对所有客户停用两款模型 — 这是首次由政府强制下架已公开部署的前沿模型。
- **页眉徽章** — `Last Updated` → **June 16, 2026**，`Spam_Audited` → **2026-06-16**（全部三个 README）。
- **2026 AI 时间线** — 全部三个文件新增 4 行（Fable 5/Mythos 5 于 6 月 9 日发布、6 月 12 日暂停、Kimi K2.7 Code 6 月 12 日、GLM-5.2 6 月 13 日）。

### ~ 同步 / 消除漂移（README.md 相对于 zh/ja 规范结构存在内部不一致）
- **基础模型去重（README.md）** — 将两个重复的 `### MiniMax` 章节合并为一个（9 个条目，M3 去重，移除游离的“(extra)”编辑标记），合并两个 `### ByteDance` 章节，合并被拆开的 `### Meta` / `### Meta (Llama)`（保留 Llama 5），并将 StepFun + 百川移至 Samsung 之后 — 与 zh/ja 顺序一致。EN 现在与 zh-CN / ja 具有相同的 **28 个厂商子章节且顺序相同**。
- **补齐 zh-CN / ja 以保持一致** — 在 OpenAI 章节新增三个 **GPT-Realtime-2 / Translate / Whisper** 模型条目，在 Anthropic 章节新增 **Claude Opus 4.7** + **Claude Finance JV**（此前仅 EN 有）。现在每个基础模型厂商在三种语言中的条目数都一致。

### ✓ 已验证
- `python3 scripts/check_links.py` — 764 个 URL；被标记的 170 个均为既有的第三方反机器人 / 反抓取主机（x.ai、microsoft.ai、llama.meta.com、perplexity、news.bms.com、tesla、servicenow、reuters……）。**没有新引入的失效链接。**

## 2026-06-12 — 按实力/新近度/热度重新排序 + 可读性润色（en/zh/ja 同步）

### + 新增（同日，第三遍）
### + 新增（2026 年 6 月大规模扩展）
- **基础模型**：Gemini 3.5 Pro、Gemma 4 12B、DiffusionGemma（Google）；Nemotron 3.5 ASR、Nemotron 3 Ultra 550B（NVIDIA）；MiniMax M3；OpenAI Sites、Codex Business Plugins。
- **框架与 A2A**：Nokia NSP Agentic AI、Alteryx Agent Studio、Microsoft Agent 365 / Scout。
- **Physical AI**：NVIDIA Cosmos 3。
- **工具与 RAG**：ZoomMate、Oracle OCI Enterprise Cohere Rerank 4。

- **Anthropic** — [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) + [Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5)（2026 年 6 月 9 日）：Anthropic 首个公开可用的 Mythos 级模型及其受限访问的 Project Glasswing 兄弟模型，已加入三种语言（en/zh/ja）Anthropic 章节顶部。

### ~ 变更（未移除任何条目；仅排序、归位与同步修复）

**品类重排序 — 最新/最强优先**（对照 2026 年 6 月报道核实：前沿竞赛是 GPT-5.5 对 Claude Opus 4.8 对 Gemini 3.5）：
- **Anthropic** — [Claude Opus 4.8](https://www.anthropic.com/claude/opus)（5 月 28 日，旗舰，在 SWE-bench 级编程中领先）从章节末尾移至 **#1**，排在 Opus 4.7 之前。
- **Google DeepMind** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) + Gemini Omni / Omni Flash（I/O 2026）移至顶部，排在 Gemini 3.1 Pro 之前。
- **OpenAI** — GPT-5.5 Instant（新的 ChatGPT 默认）提升至 GPT-5.5 旗舰三款之下。
- **xAI** — Grok 4.3 **正式发布** 现在领先该章节，排在 4 月 beta 条目之前。
- **DeepSeek** — V4-Pro / V4-Flash（模型本身）领先；Agent-Harness 招聘消息随后。
- **基于 IDE 的 Agent** — Cursor 3.4 / 3.3 / SDK（2026 年 5 月）移至较早的 3.09 条目之上。
- **视频生成** — Runway Agent（5 月 13 日，首个提示词到粗剪的生产级 Agent）领衔该章节。
- **MCP** — 规范 + 2026-07 RC 恢复到顶部；CorpusIQ 社区连接器移至官方 SDK 之下。

**同步漂移修复（zh-CN / ja，以 README.md 为事实来源）：**
- 去除重复的 **Claude Opus 4.8**（在 zh-CN 与 ja 的 Anthropic 章节中各出现了两次）。
- 将堆积在中国科学院/中国科学院 章节末尾的约 18 个条目（GPT-5.5 Instant、OpenAI Daybreak、Claude Finance Agents、Claude Add-ins/Dreaming、Mistral Medium 3.5、Voxtral TTS、Llama 5、MiniMax M2.5/M2.7/Hailuo 02/Music 2.6、Doubao 2.0、Seedance 2.0、Step 3.5 Flash、Baichuan-M3 Plus、Grok 4.3 正式发布）迁回各自厂商章节；为 zh-CN / ja 补充缺失的 **StepFun** 与 **百川** 标题，以匹配 README.md。
- 将漂移到 zh-CN / ja **音频与音乐** 章节的图像生成条目（Midjourney V8.1、Flux 2、Recraft V4、Kling IMAGE 3.0、Nano Banana 2、Sora 2 via Runway）迁回 图像生成 / 画像生成 与 视频生成 / 動画生成。
- 同步编程 Agent 子章节归位：CLI 工具（Codex Security、Gemini CLI、OpenCode、Grok Build、Antigravity CLI、Kimi Code CLI、MAI-Code-1-Flash）现位于 **终端 / CLI** 之下，IDE 工具（Roo Code、Void、JetBrains Rider skill）位于 **IDE** 之下，Devin 2.2 位于 **自主 SWE** 之下 — 三种语言一致。
- 将 **Goose**（Block）加入 README.md 的终端与 CLI Agent — 它此前只存在于 zh-CN / ja。

**页眉徽章** — `Last Updated` → **June 12, 2026**，`Spam_Audited` → **2026-06-12**（全部三个 README）。

**后续同步轮（同日）** — 将三个 2026 年 5 月的 Cursor 条目（3.4 Teams + PR review / 3.3 / SDK）加入 zh-CN 与 ja 的 IDE 章节（现为 642 / 639 个条目）；修复 Kiro 条目中的一处日文笔误（「最大3だ 10 タスク」→「最大 10 タスク」，另 驅動→駆動）；将 zh-CN / ja 在 图像生成・视频生成・音频与音乐 / 画像生成・動画生成・音声・音楽 中的排序重新对齐到 README.md。

---

## 2026-05-30 — 每周刷新：5 月 25–30 日 · Claude Opus 4.8 / Koog 1.0 / Gemini Omni Flash 推送 / MCP 2026-07 RC

### + 新增（4 个章节共 5 个新条目，镜像到 zh-CN / ja）

**基础模型 — Anthropic** —
- [Claude Opus 4.8](https://www.anthropic.com/claude/opus)（2026 年 5 月 28 日）— 代码库级迁移、**动态工作流**研究预览（单次会话可展开数百个并行子 Agent）、手动**力度控制**面板，以及在相同 $5 / $25 每百万输入/输出下**便宜 3 倍**的 Fast 模式。在 Anthropic 原生 + Amazon Bedrock + AWS Claude Platform + Google Cloud + Microsoft Foundry 上线。预告面向受限组织的 **Mythos 级**模型系列。

**基础模型 — Google DeepMind** —
- [Gemini Omni Flash 消费者推送](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm)（2026 年 5 月 28 日）— Omni Flash 开始在 Gemini 应用、**Google Flow** 与 **YouTube Shorts** 中向消费者提供，作为编辑引擎；由文本 + 语音 + 图像 + 音频提示驱动的对话式电影级变焦 / 背景替换 / 天气编辑。取代传统 NLE 用于短视频。

**Agent 协议与标准** —
- [MCP 2026-07 候选发布](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)（2026 年 5 月，2026 年 7 月 28 日最终版）— 下一个 MCP 规范大版本：**无状态协议核心**、**扩展框架**、**MCP Apps**（服务器渲染 UI）、Tasks 升级为扩展、与 OAuth / OpenID Connect 对齐的强化授权。

**Agent 框架** —
- [Koog 1.0](https://github.com/JetBrains/koog)（2026 年 5 月 28 日，KotlinConf 2026）— JetBrains 的开源 **Kotlin + Java** Agent 框架达到稳定 1.0，并提供 1 年 API 稳定性保证。Kotlin Multiplatform 部署（JVM / Android / iOS / JS / WASM）、无需包装模块的 Java 互操作、本地 Android LiteRT、全目标 OpenTelemetry、图工作流、Spring Boot / Ktor 集成、OpenAI / Anthropic / Google / Bedrock 提供方。Apache-2.0。

**企业级 Agent 平台** —
- [Sistava](https://sistava.com)（合并自社区 PR #24）— 用于部署多渠道销售 / 营销 / 财务 / 支持 Agent 的 AI Agent 编排平台，可通过 Slack、WhatsApp、邮件、语音、Telegram、API、MCP、A2A、webhook 触达，另有宿主机计算机使用。

### ~ 变更

- **页眉徽章** — `Last Updated` → `May 30, 2026`，`Spam_Audited` → `2026-05-30`，`Resources` 435+ → **440+**（全部三个 README；zh-CN / ja 现在也带有 Resources 徽章）。
- **2026 AI 时间线** — 在 `README.md` / `README.zh-CN.md` / `README.ja.md` 中新增 5 行 5 月 28–29 日记录。

### ✕ 未收录 / 待修订（反垃圾保留）

- **PR #25 — CorpusIQ MCP** — 审计时营销注册链接返回 **HTTP 404**，且除 corpusiq.io 域名外，投稿没有公开产物（无 GitHub 仓库、无 MCP Registry 收录）。保留，并附审阅意见要求提供一手来源。
- **PR #26 — AgentGate** — 补丁在 Agent 安全章节两次插入同一条目，混用项目符号样式（`*   [...]` 与 `- [...]`），并将一个裸露的营销 URL 单独成行。底层项目（审计时 6 stars；创建于 2026-05-08；投稿人披露向 15+ 个 awesome 清单并行投稿）将以 ⚠️ **Unverified** 收录。保留，等待干净的单项目符号补丁。
- **PR #27 — GreenOps Agent** — 仓库创建于 2026-05-26（投稿时仅 4 天），0 stars，分支名 `greenops-zijian` 显示该投稿是为本清单定制而非反映外部采用，补丁使用重复的项目符号前缀（`- - [...]`），且第三方采用的质量清单选项在无链接证据的情况下被勾选。保留，并附审阅意见要求提供一手来源。
- **“PilotDeck”（OpenBMB）** — 仅有一篇 Medium 文章和上游 GitHub README；需要独立的一手来源说明范围，并有明确许可证后才能收录。
- **“MiniMax M3”** — 截至 2026 年 5 月下旬仅有一则预告；无公开权重、无 API、无模型卡。发布时再议（按 MiniMax 说法为 2026 年下半年）。
- **“ChatGPT-5.5” / “Claude 4.8” 生活博客汇总** — 二手、非权威的榜单文章；改为依赖第一方公告（见上文）。

---

## 2026-05-25 — 每周刷新：5 月 18–24 日扩展 + zh-CN / ja 全量同步

### + 新增（7 个章节共 15 个新条目）

**编程 Agent** —
- [Grok Build](https://x.ai/news/grok-build-cli)（5 月 14 日，xAI）— 基于 `grok-code-fast-1` 的 Agent CLI，在隔离环境中运行并行子 Agent，需 SuperGrok Heavy 权限。
- [Antigravity CLI](https://antigravity.google/blog/introducing-google-antigravity-2-0) + [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0)（5 月 19 日，Google I/O 2026）— 独立多 Agent 桌面应用 + CLI + SDK；macOS / Linux / Windows；与 AI Studio / Android / Firebase 的生态集成；Gemini Enterprise Agent Platform 内的企业版。
- [JetBrains Rider AI 测试编写 skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/)（5 月 22 日）— 将 .NET 覆盖率数据暴露给 Claude Code / Codex，用于定向生成测试。

**工具与 API 集成（MCP 服务器）** —
- [AWS MCP Server](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/)（5 月 6 日正式发布）— AWS 托管的 MCP 端点，带沙箱 Python + Agent skills。
- [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html)（5 月 1 日推出）— 面向 Gmail / Drive / Calendar / Docs / Sheets 的 Workspace 原生 MCP。
- [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/)（5 月 14 日）— 首个提供公开 MCP 端点的大型法律/PS SaaS。
- [Power Platform Canvas Authoring MCP Server](https://www.microsoft.com/en-us/power-platform/blog/2026/05/14/whats-new-in-power-platform-may-2026-feature-update/)（5 月 14 日）— 经 Copilot / Claude Code 实现自然语言 InfoPath → Canvas Apps 迁移。

**Agent 安全** —
- [RAMPART](https://github.com/microsoft/RAMPART)（5 月 20 日，Microsoft）— pytest 原生的白盒安全/安防测试框架，面向 Agent AI。是 PyRIT 的 CI/CD 友好开发者对应物。MIT。
- [Clarity](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/)（5 月 20 日，Microsoft）— 面向 AI Agent 的结构化设计审查工具；在写代码前形成“活文档”。

**个人 AI Agent** —
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw)（2026 年 5 月由 CoPaw 更名）🇨🇳 — Qwen / AgentScope 家族中可自托管的个人助理；本地优先记忆、多 Agent 协作、多渠道。

**企业级 Agent 平台** —
- [Kore.ai Artemis Agent Platform](https://venturebeat.com/technology/kore-ai-launches-artemis-ai-agent-platform-expands-challenge-to-microsoft-and-salesforce)（5 月 22 日）— 在 Azure 上发布的 AI 原生企业平台，采用新的 **Agent Blueprint Language (ABL)**。
- [FPT Flezi Foundry™](https://lasvegassun.com/news/2026/may/22/fpt-launches-flezi-foundry-advancing-ai-augmented-/)（5 月 22 日）— 在 Service-as-a-Software 治理下，具备 ADLC + AMS 模式的 AI 增强交付平台。

**2026 年值得关注的 Agent 项目** —
- 合并故事：Google Antigravity 2.0 + Microsoft RAMPART + xAI Grok Build — 在 8 天窗口（5 月 14–22 日）内发生三次 Agent 栈结构性转变。

### ~ 变更

- **页眉徽章** — `Last Updated` → `May 25, 2026`，`Spam_Audited` → `2026-05-25`，`Resources` 420+ → **435+**（全部三个 README）。
- **快速导航计数** — 工具与 API 15+ → **18+**，Agent 安全 14+ → **16+**，编程 Agent 24+ → **27+**，个人 AI 10+ → **11+**，企业平台 16+ → **18+**。
- **2026 AI 时间线** — 在 `README.md` / `README.zh-CN.md` / `README.ja.md` 中新增 10 行 5 月 1–22 日记录。
- **zh-CN / ja 全量同步** — 此前 zh-CN 缺失的 44 个 EN 条目与 ja 缺失的 47 个条目均已回填，镜像 EN 的章节顺序与条目集合。所有 5 月 18–24 日新条目也以符合当地语言的措辞镜像到 zh-CN 与 ja（非逐字机器翻译）。

### ✕ 未收录（明确的反垃圾保留）

- **Fetch.ai “Agent Launch on BNB Chain”** — 代币经济加密 AI 表面；超出范围（我们不精选加密代币化基础设施）。
- **Splunk MCP Server v1.1.3** — 已收录品类的例行小版本发布；无结构变化。
- **mabl 本地 MCP server 弃用** — 属弃用，不是新工具。

---

## 2026-05-20 — 超大规模扩展：场景指南 + 20 张对比表 + 从这里开始

### + 新增
- 🗺️ **场景指南** — 跨 5 个品类（构建 / 模型选择 / 基础设施 / 评估 / 生态）的 50+ 精选场景到工具映射
- 🧩 **技术栈食谱** — 8 组面向常见用例的精选多工具组合
- ⚠️ **反推荐** — 基于 2026 年生产现实给出的 15 条“不该用什么”建议
- 🚀 面向新读者的 **从这里开始** 指南（EN + zh-CN + ja）
- 📊 **20 张新对比表**：基础模型 API / 基础模型本地部署 / Agent 记忆 / 语音与音频 / 图像生成 / 视频生成 / RAG 框架 / 向量数据库 / 个人 AI 助理 / MCP 服务器 / 企业平台 / 嵌入 / 安全工具 / Computer Use / Physical AI / 中国 AI / TypeScript 框架 / 元对比 / 移动 AI / 反推荐
- 🏷️ **6 个新状态徽章**：🔥 Hot / ⚡ Updated / 🧪 Experimental / 💰 Freemium / 🔐 Audited / 🇨🇳 China-first
- zh-CN / ja 对所有新增内容保持一致（本地化，非机器翻译）

### ~ 变更
- 资源徽章：380+ → 420+
- 页脚资源计数更新为 420+

---

## 2026-05-20 — 每周刷新：5 月 16–20 日扩展（Google I/O 2026 + 阿里巴巴杭州）+ zh-CN / ja 同步

### + 新增（7 个章节约 21 个新条目）

**基础模型**（本周的重心）：
- **Google I/O 2026** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 正式发布，成为 Gemini 应用 + Search AI 模式默认模型（约快 4 倍，在关键基准上超过 3.1 Pro）；[Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 世界模型线，迈向 AGI；[Gemini Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 7×24 个人 Agent，集成约 30+ 个 MCP 工具；新的 [Google AI Ultra](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) $100/月档位。
- **阿里云杭州峰会（5 月 20 日）** — [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) 正式发布，面向长程多步骤任务的 Agent 编程旗舰；平头哥 **镇武 M890** AI 加速器；全栈 AI 基础设施升级；预览阶梯 [Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena)（5 月 18 日，LM Arena 文本+视觉排名最高的中国模型）。
- **OpenAI** — [OpenAI ↔ Dell Codex](https://openai.com/news/company-announcements/)（5 月 18 日，本地部署 Codex 分发）；[ChatGPT 安全升级](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations)（5 月 18 日，跨会话风险追踪）；[OpenAI Guaranteed Capacity / Compute Annual Pass](https://openai.com/news/company-announcements/)（5 月 19 日，1/2/3 年算力预留）；[OpenAI ↔ Google SynthID + C2PA 内容凭证](https://openai.com/index/advancing-content-provenance/)（5 月 19 日）。
- **Anthropic** — [百时美施贵宝 ↔ Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx)（5 月 20 日，前五制药企业）；[Anthropic 就 Claude Mythos 向 FSB 汇报](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb)（5 月 18 日）；[Code with Claude 2026 会议录像在 YouTube](https://www.infoq.com/news/2026/05/code-with-claude/)（5 月 18 日）；[扩大关于前沿 AI 的对话](https://www.anthropic.com/news/widening-conversation-ai)（5 月 19 日）。
- **DeepSeek** — [Agent Harness 团队](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race)（5 月 19 日，聘请 Jane Street 前工程师，显示 DeepSeek 转向自主 Agent 产品化）。

**Physical AI** —
- [Figure F.03 与人类 8 小时包裹分拣挑战](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/)（5 月 18 日，人类 12,924 对机器人 12,732，迄今公布的最小差距）。
- [Boston Dynamics Atlas 百磅操作 + 现代 25K 计划](https://www.techtimes.com/articles/316854/20260519/boston-dynamics-reveals-how-atlas-learned-lift-100-pound-loads-hyundai-plans-30000-per-year.htm)（5 月 18-19 日）。
- [Unitree G1 在 JAL 羽田](https://www.techtimes.com/articles/316862/20260519/jal-deploys-unitree-g1-robots-haneda-us-congress-moves-blacklist-supplier-national-security.htm)（首次商业航空人形机器人试用；美国国会同周推动将 Unitree 列入实体清单）。

**框架** —
- [LlamaIndex ↔ Google Agents API 集成](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing)（5 月 20 日）— LlamaParse / LiteParse + Sandboxed-Lit 运行时 + ParseBench（首个面向 Agent 的 OCR 基准）。

**多模态 / 视频** —
- [Runway Agent](https://chatlyai.app/news/runway-agent-launch-may-2026)（5 月 13 日，基于 Gen-4 / Aleph 的端到端“从简报到成片”Agent）。补录 — 5 月 16 日截稿时遗漏。

**企业平台** —
- OpenAI Guaranteed Capacity 在企业平台下重复收录，作为对 Anthropic Priority Tier 的结构性回应。
- 百时美施贵宝 Claude Enterprise 推广重复收录，作为本年度最具体的制药 Agent 承诺。

**2026 年值得关注的项目** — 新增 Google I/O 2026 主题演讲、阿里巴巴杭州峰会与 OpenAI Guaranteed Capacity 发布，作为 5 月 16–20 日三大转折点。

### ~ 变更

- **页眉徽章** — 全部三个 README 中 `Last Updated` → `May 20, 2026`，`Spam_Audited` → `2026-05-20`，`Resources` 360+ → **380+**。
- **快速导航计数** — 基础模型 75+ → **80+**（I/O 2026 + 阿里巴巴杭州），Physical AI 19+ → **22+**，企业平台 14+ → **16+**。
- **2026 AI 时间线** — 在 `README.md` / `README.zh-CN.md` / `README.ja.md` 中新增 16 行 5 月 17–20 日记录（另补录 5 月 13 日 Runway Agent 一行）；将占位符“I/O 2026 starts”替换为具体公告。
- **zh-CN / ja 保持一致** — 每个新英文条目都以符合当地语言的措辞镜像（非逐字翻译）。

### ✕ 未收录（明确的反垃圾保留）

- **Computex 2026 NVIDIA 主题演讲** — 定于 2026 年 6 月 1 日（台湾时间）；为时过早。
- **AMD Advancing AI 2026** — 定于 2026 年 7 月 22-23 日；为时过早。
- **Microsoft Build 2026** — 定于 2026 年 6 月 2-3 日；5 月的 Copilot Studio 治理已收录在现有条目中。
- **Tesla Optimus Fremont 产线改造** — 作为现有 Optimus Gen 3 条目内第三季度产线调整的一部分记录；5 月 17-20 日没有其自身的新产品公告。
- **Unitree 机甲 GD01** — 已在此前一轮刷新中加入（5 月 12 日公告）。
- **Sakana / Zyphra 每周更新** — 除 5 月 14 日 Diffusion-Preview 条目外，没有新的交付。

---

## 2026-05-16 — 每周刷新：5 月 11–16 日扩展 + zh-CN / ja 同步

### + 新增（6 个章节约 24 个新条目）

**基础模型** —
- [OpenAI Deployment Company / DeployCo](https://openai.com/index/openai-launches-the-deployment-company/)（5 月 11 日，$4B+ 企业服务部门 + 收购 Tomoro）。
- [Codex on Mobile](https://9to5mac.com/2026/05/14/openai-brings-codex-control-to-chatgpt-for-iphone-and-android/)（5 月 14 日，ChatGPT iOS/Android 可远程控制 macOS Codex 应用；向 Free / Plus / Go 预览）。
- [OpenAI ↔ Malta ChatGPT Plus 合作](https://openai.com/index/malta-chatgpt-plus-partnership/)（5 月 16 日，“OpenAI for Countries”下首个全国性协议）。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity)（5 月 6 日，300+ MW / 220K GPU 推理容量，使 Claude Code 速率限制翻倍）。
- [Claude for Legal](https://www.anthropic.com/news/claude-for-legal)（5 月 12 日，20+ MCP 连接器 + 12 个执业领域插件；iManage、NetDocuments、DocuSign、LexisNexis、Westlaw、Harvey、Everlaw、Relativity、CourtListener……）。
- [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business)（5 月 13 日，15 个预置工作流 + QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 连接器 + 10 城美国工作坊巡讲）。
- [Anthropic ↔ 盖茨基金会 $200M 合作](https://www.anthropic.com/news/gates-foundation-partnership)（5 月 14 日，全球健康 + 生命科学 + 教育 + 农业）。
- [Anthropic ↔ PwC 战略联盟扩展](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html)（5 月 14 日，全球 Claude Code + Cowork 推广，3 万名 PwC 专业人员认证）。
- [Gemini 3.1 Flash-Lite 正式发布](https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-flash-lite-is-now-generally-available)（5 月 8 日）。
- 新增 **Sakana AI** 子章节 — [Sakana RL Conductor](https://venturebeat.com/orchestration/how-sakana-trained-a-7b-model-to-orchestrate-gpt-5-claude-sonnet-4-and-gemini-2-5-pro)（论文 4 月 27 日）+ [Sakana Fugu](https://sakana.ai/fugu-beta/)（beta 4 月 24-25 日）。
- 新增 **Zyphra** 子章节 — [ZAYA1-8B](https://www.zyphra.com/post/zaya1-8b)（5 月 6 日）+ [ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview)（5 月 14 日，首个 AR 到 MoE-diffusion 转换，AMD 上 7.7× 加速）。

**Agent 框架** — [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/)（5 月 14 日，Google 的开源 Agent 中间件系统）。

**编程 Agent** — [Cursor 3.4 Cloud Agent Environments](https://cursor.com/changelog)（5 月 13 日，多仓库、Dockerfile 构建密钥、缓存层快 70%、审计日志）；[Visual Studio 2026 Agent 模式 + Skills](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/)（5 月 12-15 日 Insiders）。

**Computer Use** — [ChatGPT Workspace Agents](https://venturebeat.com/orchestration/openai-unveils-workspace-agents-a-successor-to-custom-gpts-for-enterprises-that-can-plug-directly-into-slack-salesforce-and-more)（研究预览 4 月 22 日，积分定价 5 月 6 日，EKM 支持 5 月 7 日）。

**企业平台** — [SAP Business AI Platform + Joule Studio 2.0 + Autonomous Suite](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/)（SAP Sapphire 2026 5 月 11-13 日，2026 年 6 月起正式发布）；[Microsoft Agent 365 + Microsoft 365 E7](https://techcommunity.microsoft.com/blog/agent-365-blog/microsoft-365-e7--agent365-from-where-you-are-to-enterprise-ai-at-scale/4519969)（5 月 1 日正式发布 + 5 月更新）。

**Physical AI** — [Figure Helix 02 包裹分拣 72 小时连续运行](https://www.businessinsider.com/figure-ai-turned-a-humanoid-sorting-packages-must-see-tv-2026-5)（5 月 13-16 日，在 F.03 机队上约 72 小时分拣约 88K 个包裹）。

**2026 年值得关注的项目** — 新增 OpenAI DeployCo、Anthropic ↔ SpaceX Colossus 1、DeepSeek $4B 国家支持融资，以及梵蒂冈 AI 委员会公告。

### ~ 变更

- **页眉徽章** — 全部三个 README 中 `Last Updated` 与 `Spam_Audited` 更新为 `May 16, 2026` / `2026-05-16`；`Resources` 徽章 340+ → 360+。
- **快速导航计数** — 基础模型 65+ → 75+（Sakana / Zyphra 子章节 + 新的 Anthropic / OpenAI 条目），框架 22+ → 23+，编程 Agent 22+ → 24+，Physical AI 18+ → 19+，Computer Use 9+ → 10+，企业 12+ → 14+。
- **2026 AI 时间线** — 在 README.md / README.zh-CN.md / README.ja.md 中新增 13 行 5 月 11–16 日记录：SAP Sapphire 2026、Claude for Legal、Claude for Small Business、Cursor 3.4 环境、VS 2026 Agent Skills、Figure Helix 02 72 小时运行、Anthropic ↔ Gates、Anthropic ↔ PwC、Genkit Middleware、Zyphra Diffusion、教宗良十四世梵蒂冈 AI 委员会、OpenAI ↔ Malta、DeepSeek $4B 融资。
- **zh-CN / ja 保持一致** — 每个新英文条目都以符合当地语言的措辞镜像（非逐字翻译）。

### ✕ 未收录（明确的反垃圾保留）

- **Sakana “RL Conductor / Trinity” 研究论文** — 作为模型条目列在新的 Sakana AI 章节下，因为产品化的 Fugu beta 已上市；底层 Conductor + Trinity 研究保留在同一条目中，而不是单独加一条“仅研究”项目符号，以避免重复。
- **Microsoft MDASH 安全 harness** — 仅在现有 Microsoft Agent 365 行内于时间线中提及（5 月 13 日）；在公开产物（论文 / SDK）发布前不提升为独立安全条目。
- **“OpenAI Daybreak 欧盟扩展”** — 已由现有 5 月 12 日 Daybreak 条目覆盖；不新增项目符号，因为 5 月 14-16 日的动向是增量推广，而非新产品。

---

## 2026-05-15 — PR 分诊 + 5 月 11–14 日跨 8 个章节扩展

### + 新增

- **Agent 框架** — [Bernstein](https://github.com/sipyourdrink-ltd/bernstein)（PR #18，358 stars，Apache-2.0，确定性 CLI Agent 编排器，带 HMAC 链式审计、git worktree 隔离；2026-05-14 因在 8 个 awesome 清单并行批量投稿而被标记，但通过质量门槛）。
- **语音与多模态 Agent** — [OpenYabby](https://github.com/OpenYabby/OpenYabby)（issue #10，29 stars，MIT，基于 Realtime API 的 macOS 语音驱动多 Agent 编排器；由 idovmamane 第三方提名）。

**基础模型** — OpenAI Daybreak（5 月 12 日网络防御平台）、Foundry/OCI 上的 Grok 4.3 正式发布、Claude Code with Claude 2026（Add-ins/Dreaming/Outcomes/多 Agent 编排）。

**编程 Agent** — Cursor SDK（5 月 4 日，TypeScript SDK + v2.5 安全补丁）、Cursor 3.4（5 月 11–13 日，Teams + 并行 Agent + 漏洞扫描器 + `/multitask`）、Claude Code 2026 年 5 月更新线（v2.1.128–2.1.141、`/goal`、Agent 视图、插件 .zip/URL 加载、Ctrl+R 全局历史搜索）、Codex CLI 2026 年 5 月更新（Chrome 扩展、`codex remote-control`、**5 月 14 日 Codex on Mobile 预览**）。

**Agent 框架** — LangGraph v1.2 2026 年 5 月更新日志（`DeltaChannel`、按节点超时、内容块流式 v3）；Microsoft Agent 365 于 5 月 1 日正式发布。

**Agent 记忆** — Mem0 2026 年 4 月算法升级（单遍仅新增提取、实体链接、多信号检索；55K+ stars，21+ 集成）。

**Agent 评估与可观测性** — Langfuse 于 2026 年 1 月被 ClickHouse 收购 + 以观测为中心的数据模型 + Cloud Japan + LLM-as-a-Judge API。

**语音与多模态 Agent** — Vapi $50M B 轮 + 10 亿次平台调用（5 月 12 日）+ Squads v2 / Composer / Simulations / Soniox 转写器。

**Physical AI / 具身** — Figure 04 设计定稿（5 月 13 日）、Unitree GD01（2026 年 5 月载人机甲，约 $650K）。

**个人 AI Agent** — Gemini Intelligence（5 月 12 日 Android Show：I/O Edition）、Gemini Spark（5 月 14 日 I/O 前洞察）。

### ~ 变更

- **OpenClaw** — 从 v2026.4.21 刷新到 v2026.5.12。
- **Mem0 / Langfuse / Vapi / LangGraph / Codex / Cursor / Claude Code** — 更新现有条目以反映 2026 年 5 月发布线，而非过时的仅 4 月快照。
- **2026 AI 时间线** — 新增 13 行 5 月 1–19 日记录，涵盖上述内容及 Google I/O 2026 启动。

### ~ 变更

- **OpenClaw** — 描述从 v2026.4.21 刷新为 **v2026.5.12**（2026 年 5 月 14 日）：原生模型身份注入、隔离的 Telegram 轮询 worker、MEMORY.md 自动压缩、面向所有者/执行审批的受保护配置路径。
- **2026 AI 时间线** — 在工具下新增 2026-05-14 OpenClaw v2026.5.12 发布条目。

### ✕ 关闭但未合并 / 未收录（PR 与 issue 分诊）

- **PR #19** MisarBlog — 已关闭。质量门槛未通过：`mrgulshanyadav/misarblog-mcp` 在 GitHub 上 0 stars，未知项目的单一维护者（单一维护者规则），提议条目使用的表格格式与周围的项目符号列表章节不一致。同一作者在过去两个月向 5+ 个 awesome 清单提交了并行投稿（`punkpeye/awesome-mcp-servers`、`jaw9c/awesome-remote-mcp-servers`、`e2b-dev/awesome-ai-agents`、`caramaschiHG/awesome-ai-agents-2026` 等）。一旦第三方采用可核实，欢迎重新提交。
- **Issue #16** Nobulex（Trust Capital）— 以重复关闭。已在 Agent Security 第 #506 行列示，附 `⚠️ Unverified` 说明，涵盖 Microsoft AGT 合并 + npm 下载量差异 + 15+ awesome 清单批量投稿。本 issue 无新证据。
- **Issue #20** Nobulex（安全与治理）— 以 #16 的重复关闭；同一投稿人 / 项目 / 声明已审计。

---

## 2026-05-10 — 每周刷新、PR 审计与全球模型扩展

### + 新增（跨 8 个章节的模型与工具扩展）

**基础模型** — 新增 GPT-5.5 Instant、GPT-Realtime-2 / Translate / Whisper、Claude Finance Agents、Claude Finance JV、Mistral Medium 3.5、Voxtral TTS、MiniMax M2.7 / M2.5 / Hailuo 02 / Music 2.6、Doubao 2.0、Seedance 2.0、StepFun Step 3.5 Flash、Baichuan-M3 Plus。新增 **Meta (Llama)** 子章节，含 Llama 5、Meta Muse Spark。

**图像生成** — Midjourney V8.1、Flux 2 系列（Pro/Flex/Dev/Klein）、Recraft V4、Nano Banana 2、Kling IMAGE 3.0；重组现有条目。

**视频生成** — Veo 3.1 + Veo 4 预告、Kling VIDEO 3.0（2026 年 2 月）、Sora 2 via Runway、Seedance 2.0、Hailuo 02。Sora 标注为 📦 已停用。

**音频与音乐** — ElevenLabs v3 + ElevenAgents、Eleven Music + Scribe v2、Cartesia Sonic 3 / Line Agents、Deepgram Nova-3 + Aura-2 + Flux Multilingual、MiniMax Music 2.6、Voxtral TTS。

**Agent 框架** — Mastra（TypeScript）、VoltAgent（TypeScript）。

**Agent 记忆** — Mem0g（图）、Graphiti、LangMem（LangGraph 0.3.19 衍生）、Claude Managed Agents Memory。

**RAG 与知识库** — Morphik（多模态 RAG）、Cognee（知识图谱 + 记忆）。

**编程 Agent** — Codex Security、Codex Chrome 扩展说明、Roo Code、Void（开源 Cursor 替代）、Cursor 3.3、Devin 2.2（含定价）。

**Physical AI / 人形机器人** — Tesla Optimus V3（含量产规格）、Figure 03 + Helix AI、Figure 02 + Helix 02、Unitree G1 + H1-2 + R1 Air + Gen 2 仿生皮肤。

**语音与多模态 Agent** — ElevenAgents、Cartesia Line、Deepgram Voice Agent API、OpenAI Realtime API（GPT-Realtime-2）。

**基准** — Terminal-Bench 2.0、GDPval / GDPval-MM、SWE-bench Pro、Hieroglyphic Benchmark（Gemini 3.5 泄露）、LLM-Stats Live Leaderboard。

**净变化**：459 → **516 个条目（+57）**，25 个品类不变。zh-CN / ja 将在单独 i18n 轮次中跟进；时间线与徽章字段已在三种语言间同步。

## 2026-05-10 — 每周刷新与 PR 审计

### — 关闭（反垃圾政策）

对照反垃圾投稿指南审核了三个开放 PR，并**未合并即关闭**：

- **#13** *Add AI for Database*，作者 `dann26parr69` — fork 名为 `awesome-ai-agents-2027`；投稿账号 2026-02 注册、0 关注者，**3 周内跨 awesome 清单 20+ 个相同 PR**，上游多次关闭；该工具是闭源营销网站（无公开仓库）。
- **#14** *feat: add P2PCLAW*，作者 `Agnuxo1` — 自我推广；项目描述复用了此前被标记的 BenchClaw，虚假声称“属于 OpenClaw 家族”（与所列 [openclaw/openclaw](https://github.com/openclaw/openclaw) 无关），基准数字（“比 PyTorch 快 43×”、“内存减少 88.7%”）未独立复现。
- **#15** *Add Awesome AI Startups*，作者 `ununununium` — fork 名为 `awesome-ai-agents-2027`；投稿者在**不到 1 小时内向 20+ 个 awesome 清单**批量提交 `NotFair` MCP server。提议的清单本身（`nowork-studio/awesome-ai-startups`，CC0，88 个条目）是正当的，但接受并行批量 PR 会奖励垃圾行为。按仓库政策关闭；该清单日后可由非垃圾投稿者添加。

### + 新增（2026-05-04 → 2026-05-09 的时间线事件）

- **2026-05-04** — Google 退役 Project Mariner；相关技术并入 Gemini Agent。
- **2026-05-04** — Anthropic + Goldman Sachs + Blackstone 宣布 $1.5B Claude 部署合资企业。
- **2026-05-05** — OpenAI 推出 **GPT-5.5 Instant** 作为新的默认 ChatGPT 模型。
- **2026-05-05** — Anthropic 发布 **Claude Finance Agents**（10 个专业 Agent）。
- **2026-05-05** — OpenAI ↔ PwC 金融服务 Agent 合作。
- **2026-05-07** — Google 正在准备 **Agent Mode for Flow**（基于 Veo 的 AI 电影制作）。
- **2026-05-08** — OpenAI 发布 **GPT-Realtime-2 / Realtime-Translate / Realtime-Whisper**。
- **2026-05-09** — OpenAI 在 ChatGPT Enterprise 中推出 **Workspace Agents**。

### ~ 变更

- **Google Project Mariner** 从 🆕 New 移至 📦 已停用（2026-05-04）。浏览器 Agent 能力现位于 Gemini Agent。
- Last-Updated 与 Spam-Audited 徽章更新为 **2026-05-10**。
- 同样的编辑已应用于全部三个 README（English、中文、日本語）。

---

## 2026-05-05 — 垃圾审计与扩展轮

### + 新增（新章节）

- 🧪 **Agent 沙箱与计算隔离** — E2B、Daytona、Modal、Microsandbox、SandboxFusion、Northflank、Firecracker
- 🛠️ **Agent IDE 与可视化构建器** — LangGraph Studio、Dify、Agenta、Vellum、Cozeloop、Restack、Bisheng、n8n
- 🎮 **Agent 仿真与世界模型** — Generative Agents、Voyager、SWE-Gym、WebArena、WorkArena、Genie 3/4、NVIDIA Cosmos
- 🌐 **浏览器与 Web Agent** — Browser Use、Stagehand、Steel Browser、Skyvern、AgentQL、Hyperbrowser MCP、Playwright MCP、MultiOn、Browserbase
- 📱 **手机 Agent** — Mobile-Agent、AppAgent、Apple Intelligence、Galaxy AI、Gemini for Android、Microsoft Magma
- 🇨🇳 **中国 AI 生态** — Dify、Lobe Chat、Cozeloop、AgentScope、Bisheng、MetaGPT、FastGPT、QAnything、RAGFlow、LightRAG、AppFlowy、Manus、Coze、Tongyi、Doubao、Kilo Code、Cherry Studio、ScienceOne 100
- 📝 **对比 — 横向表格**，涵盖框架、沙箱、浏览器栈、评估与可观测性、编程 Agent

### + 新增（现有章节内）

- Agent 安全：AgentDojo、ModelScan、PyRIT
- 评估与可观测性：DeepEval、Agenta、LangSmith SDK、AutoEvals
- 学习资源：Hugging Face Agents Course、Anthropic Cookbook、Google Gemini Cookbook、Maxime Labonne LLM course、Anthropic Courses

### ~ 变更

- 在徽章正下方新增 **🏷️ 状态图例**（🆕 / 📦 已归档 / 💤 过时 / ⚠️ 未核实 / 🇨🇳 中国生态）。
- 标注 **4 个已归档项目**，让读者知道它们仅作历史参考：
  - `gpt-engineer-org/gpt-engineer`（2025-05 归档）
  - `reworkd/AgentGPT`（2025-04 归档）
  - `vanna-ai/vanna`（2026-02 归档）
  - `protectai/rebuff`（2024-08 归档）
- 标注 **10 个过时项目**（6+ 个月无提交）：Vigil、Bark、GPQA、01 Light、Vocode、SuperAGI、e2b-dev/awesome-ai-agents、Motorhead、Flux、Devika。
- 标注 **3 个未核实条目**，它们是通过跨多个 awesome 清单的并行批量 PR 合并的。这些条目被保留（而非移除），以便读者看到项目，但附有明确说明：
  - `The Colony` — 向 15+ 个 awesome 清单投稿；组织与 SDK 仓库创建不足 30 天，各 0–2 stars。
  - `BenchClaw` — 向 8 个 awesome 清单投稿，**被 7 个拒绝**；单一维护者，2 stars。
  - `PromptEden` — 同一天向 10 个 awesome 清单投稿；商业 SaaS，尚无独立热度。
- 将深圳人形机器人中试线的通用 `www.sz.gov.cn/` 链接替换为已核实的新闻来源。
- 将快速导航表更新为 25 个品类，并刷新目录列表。

### — 关闭

- PR #4（`Add Web Agent Bridge (WAB)`）— 以*未合并*关闭。描述声称 npm 上有 `@wab/mcp-server`（404）、“180+ commits”（实际约 30），且同一 PR 已被 `kyrolabs/awesome-agents` 拒绝。

---

## 2026-05-04 — 合并 PR #5

- `+ PromptEden`（Agent 评估与可观测性）
- `~ feat(update)` 每周刷新

## 2026-04-30 — 合并 PR #3

- `+ BenchClaw`（Agent 评估与可观测性）— 于 2026-05-05 标注为 ⚠️ 未核实。

## 2026-04-29 — 合并 PR #2

- `+ The Colony`（工具与 API 集成）— 于 2026-05-05 标注为 ⚠️ 未核实。
- 2026 年 4 月 29 日最新模型更新。

## 2026-04-27

- `+ The Colony` 首次加入（后由 PR #2 取代）。

## 2026-04-24

- ~ 最新模型刷新（GPT-5.5、Muse Spark、DeepSeek V4-Pro、Qwen3.6）+ 链接审计。
- `+ Octomind`（Agent 框架）。
- ~ 月度刷新，含新品类。

## 2026-04-07

- ~ 全面 LLM 覆盖 — 新增 20+ 家厂商的全部主要模型。
- ~ 大规模内容扩展 — 2026 AI 模型、协议、多模态 AI、100+ 新资源。

## 2026-03-24

- 🎉 首次发布。

---

## 如何阅读本文件

- **+ 新增** — 新条目 / 新章节。
- **— 移除** — 从清单中移除的条目（附原因）。
- **~ 变更** — 实质性措辞、标签或链接变更。
- **已关闭** — 被拒绝的 pull request（保留于此以保持透明）。

状态标签变更（从无标签 → 📦 / 💤 / ⚠️）记录在“变更”下，以便读者看到何时添加了说明。

## 2026-05-05 (Part 2) — 完整中文 + 日文对齐

### + 新增

- `README.zh-CN.md`（中文版）— 完整平行翻译，906 行，覆盖全部 25 个章节的 451
  个条目 + 5 张对比表 + 完整的 2026
  时间线。不再有“见英文版”的占位。
- `README.ja.md`（日本語版）— 完整日文平行翻译，909
  行，同等对齐。以恰当片假名规范书写的原生技术日文。
- 三个 README 中的语言切换徽章相互交叉链接。
- 更新 CONTRIBUTING 引用，说明三种语言版本共享同一反垃圾质量门槛。

### 翻译政策

- 所有状态标签（🆕 / 📦 / 💤 / ⚠️ / 🇨🇳）在各语言间逐字保留。
- 所有 URL 相同；仅翻译条目描述。
- 为自然阅读允许细微差异（例如快速导航表头在 EN 中为适配徽章行而采用不同的拆分方式）。
- 英文 README 仍是事实来源 — 分歧以 EN
  为准。
