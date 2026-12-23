# Changelog

All notable changes to **Awesome AI Agents 2026** are recorded here.
Format: `YYYY-MM-DD  +Added  -Removed  ~Changed`.

### 2026-12-23 (Desk audit) — Devin PR stacks, Gemini Task, QuickBooks approval modes, Claude Code account defaults, Chroma Cloud reads, Bedrock Gateway preview, and Devin prices

**~Changed**

- **Scenario Guide** — The Devin stacked-PR watch-out now says Devin rebases affected downstream PRs automatically and asks a person only when a conflict is a real decision, so a stack still needs a human owner ([notes](https://devin.ai/blog/introducing-pr-stacks)). The three Scenario Guide bullets at [https://gemini.google/overview/agent/spark/](https://gemini.google/overview/agent/spark/) now name Gemini Task, free for users 18 and older in 190 countries and territories, and unavailable in the EEA, Switzerland, the United Kingdom, and Nigeria. The QuickBooks watch-out now says the Claude plugin can write the ledger, and Always allow, Auto, or Skip mode can commit without asking each time ([guide](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)). Question text is unchanged.
- **Compare** — The Coding Agents headline default-models cell is Opus 5.6 on Pro, Max, Ultra, Team, and the Anthropic API; Enterprise stays Opus 5.5 until allowed; Microsoft Foundry defaults to Sonnet 5.6; Fable 5.2 is opt-in. The in-depth models cell is Claude Opus 5.6 (Enterprise default remains Opus 5.5 until allowed), Fable 5.2, Sonnet 5.6 ([model config](https://code.claude.com/docs/en/model-config.md)). Chroma deployment is Local / server, and the managed-cloud cell states that Chroma Cloud reads were disabled 2026-12-22 ([wind-down](https://www.trychroma.com/cloud-wind-down)); the Apache-2.0 licence cell stays. Amazon Bedrock Gateway deployment is AWS managed; preview release (access form) ([guide](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-gateway-guide.html), [concepts](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway.html)). The Devin headline cost cell is Free $0; Pro $20/month; Max $200/month; Teams $80/month flat for up to 100 members plus on-demand credits ([pricing](https://devin.ai/pricing)). The in-depth pricing cell was already current.

### 2026-12-23 — Daily refresh: Codex CLI `rust-v0.180.0`, Claude Code `v2.1.357` & Agent SDKs, Deep Agents `0.7.56`/`0.2.30`, Pydantic AI `v2.84.0`, LiteLLM `v1.115.0`, MCP C# SDK `v2.5.0`, MiniSkydive, Mistral Vibe Max, Cloudflare Clairic & Responsible AI Note, Figure AI *The Loop*, Microsoft *Beyond ARTEX*, Check Point × NVIDIA OpenShell, Chroma Cloud Wind-Down, Alibaba Open Code Review & LoongSuite Pilot, Google Agent Skills, PRs #179–#182 Incorporated & Japanese MCP Launches (en/zh/ja)

The catalogue grew from 1,787 to 1,809 entries in each language (+22 entries across agent protocols, agent IDEs, tool & API integration, agent economy, agent security, LLM gateways, coding agents, physical AI, computer use, enterprise platforms, customer/marketing agents, agent observability, AI research tools, and curated lists), alongside 16 updated entries / stable & prerelease pins, 4 updated/added **2026 AI Timeline** rows (`2026-12-18`, `2026-12-21 (PM)`, `2026-12-22 (Late Evening)`, `2026-12-23`), and trilingual changelogs. Stage 2 directly backfilled Scout C's missed Chinese ecosystem and GitHub PR/Issue coverage—incorporating all four open community PRs in strict EN/ZH-CN/JA lockstep (**Mooncatcher Wire MCP** PR **#179** `@ainewfeed1` `⚠️ Unverified`, **MartLLM** PR **#180** `@al-global-tech` `⚠️ Unverified`, **Alook** PR **#181** `@gusye1234`, and **awesome-free-llm-apis** PR **#182** `@SebConejo`), confirming **0 open Issues**, and auditing Chinese frontier lab GitHub orgs, V2EX, QbitAI RSS, ModelScope, Gitee, Zhihu, Juejin, and Bilibili to surface and primary-verify **Alibaba Open Code Review** (`v1.15.0`) and **Alibaba LoongSuite Pilot** (`v1.25.0`). Stage 2 also directly verified **Cloudflare Clairic & Clairic-flash** Apache-2.0 model cards on Hugging Face, **Mistral Vibe Max** (`$74.99/mo`, omitting HN's unverified `$1.8k` claim), full **Pydantic AI `v2.84.0`** release notes, and the **Tencent QClaw** Dec 24 shutdown / WorkBuddy migration notice. Decision Desk tables and guides were preserved for the daily desk-audit pipeline, applying only the single verified Codex CLI stable pin update (`rust-v0.179.0` → `rust-v0.180.0`) on the Scenario Guide line.

**+Added**

- **Community PR incorporations (#179–#182)** — **Mooncatcher Wire MCP** (`mooncatcherwire.com/agents/`, PR **#179** credited to `@ainewfeed1`, `⚠️ Unverified`, free no-key remote crypto-news MCP server with 13 read-only tools); **MartLLM** (`martllm.com/`, PR **#180** credited to `@al-global-tech`, `⚠️ Unverified`, prepaid multi-modal model marketplace with OpenAI-compatible API, hosted MCP server, and pre-run `quote` cost cap); **Alook** (`alook.ai/multiplayer-ai`, `alookai/alook`, Apache-2.0, 1.6K+ stars, PR **#181** credited to `@gusye1234`, multiplayer chat workspace for teams and local coding agents); **awesome-free-llm-apis** (`mnfst/awesome-free-llm-apis`, CC0-1.0, 15.7K+ stars, PR **#182** credited to `@SebConejo`, curated list of permanent free-tier LLM APIs).
- **Coding, skills, observability, computer use & physical AI** — **Mistral Vibe (incl. Max Plan)** (`mistral.ai/news/vibe-agent/`, `mistral.ai/pricing/`, GA proprietary SaaS: Free, Pro `$14.99/mo`, Max `$74.99/mo` 5× Pro usage, Team `$24.99/user/mo`); **Alibaba Open Code Review** (`alibaba/open-code-review`, 🇨🇳 Apache-2.0 `v1.15.0` 2026-12-22, 60K+ stars, hybrid deterministic + LLM agent code-review CLI); **Alibaba LoongSuite Pilot** (`alibaba/loongsuite-pilot`, 🇨🇳 Apache-2.0 `v1.25.0` 2026-12-22, 294★, local-first OpenTelemetry collector for AI coding agents); **Google Agent Skills** (`google/skills`, Apache-2.0, 26.9K+ stars); **UI UX Pro Max** (`nextlevelbuilder/ui-ux-pro-max-skill`, MIT `v2.15.0`, 167K+ stars); **Agentic Awesome Skills** (`sickn33/agentic-awesome-skills`, MIT `v23.1.0` 2026-12-22, 54K+ stars); **MiniSkydive** (`MiG-NJU/MiniSkydive`, `arXiv:2612.35593` submitted 2026-12-21, Apache-2.0, 787★, training-free full-duplex CUA; author-reported OSWorld-Verified / Freefall figures qualified); **Figure AI — *The Loop*** (`figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale`, 2026-12-22, 400 F.03 humanoids fleet-scale real-world RL facility).
- **Security, research, enterprise, economy & Japanese ecosystem** — **Microsoft Threat Intelligence — *Beyond ARTEX* (`CyberStrikeAI`)** (`microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-...`, 2026-12-21 Agentic Offensive Frameworks threat report); **Check Point × NVIDIA OpenShell Integration** (`blog.checkpoint.com/ai-security/check-point-nvidia-openshell/`, featured ITmedia 2026-12-23); **Cloudflare Clairic & Clairic-flash** (`huggingface.co/Cloudflare/clairic`, `Cloudflare/clairic-flash`, Nov 18 Apache-2.0 27B/9B multimodal extraction models on Workers AI, with neutral Dec 2026 [Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) wording note vs Dec 8 archive); **OpenAI — *Perplexity and Intelligence* (Jakub Pachocki)** (`openai.com/index/perplexity-and-intelligence/`, 2026-11-22); **EY-Parthenon OneEdge** (`ey.com/en_gl/newsroom/2026/12/ey-parthenon-announces-oneedge-ai-powered-platform`, 2026-12-02 GA); **iLands** (`ilands.ai/`, TechCrunch Dec 22); **CyberAgent `極ホーダイ`** (`cyberagent.co.jp/news/detail/id=34083`, 🇯🇵 2026-12-18 GA); **Lancers Pro Brain** (`prtimes.jp/.../000000262.000010407.html`, 🇯🇵 2026-12-22 pre-registration, hourly MCP marketplace); **COLSIS Movable Type SmartSync Platform MCP Option (Beta)** (`prtimes.jp/.../000000006.000086154.html`, 🇯🇵 2026-12-23); **Densan Atofuru MCP (`あとふるMCP`)** (`prtimes.jp/.../000000050.000041586.html`, 🇯🇵 2026-12-22 GA in Claude Connectors Directory).

**~Changed**

- **Platform, docs & retirement updates** — Updated **ChromaDB / Chroma** (both bullets) with managed [**Chroma Cloud wind-down**](https://www.trychroma.com/cloud-wind-down) (writes disabled 2026-12-07, reads disabled 2026-12-22) while emphasizing open-source Apache-2.0 ChromaDB continues active; updated **Kimi K3.2 Flash** (both bullets) with five `reasoning_effort` levels (`low`/`medium`/`high`/`xhigh`/`max`) per [API quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) while keeping **public API not yet live**; updated **Gemini Helium** with DeepMind's Dec 22 [post-training Q&A](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) (default model for the Gemini agent in the Gemini app & AI Mode in Search, with Google-internal coding measurements qualified); updated **Tencent WorkBuddy Code** with Tencent QClaw's scheduled **2026-12-24** shutdown & WorkBuddy migration ([Tencent Cloud Developer Community](https://developer.cloud.tencent.com/article/2751310)); updated **2026 AI Timeline** rows `2026-12-18`, `2026-12-21 (PM)`, `2026-12-22 (Late Evening)` and added **`2026-12-23`**.
- **Stable pins (`prerelease=false`) & unpromoted prerelease pointers** — Bumped **Codex CLI** stable `rust-v0.179.0` → **`rust-v0.180.0`** (2026-12-23; Coding Agents + Scenario Guide; unpromoted alpha pointer `rust-v0.181.0-alpha.1` → **`rust-v0.181.0-alpha.6`**), **Claude Code** `v2.1.356` → **`v2.1.357`** (2026-12-23), **Claude Agent SDK** Python `v0.2.203` → **`v0.2.204`** & TS `v0.3.356` → **`v0.3.357`** (2026-12-23), **Deep Agents** `deepagents==0.7.55` → **`0.7.56`** & `deepagents-code==0.2.29` → **`0.2.30`** (2026-12-23), **Pydantic AI** `v2.83.0` → **`v2.84.0`** (2026-12-22T23:46Z; keeping `v2.80.0` security floor), **LiteLLM** mainline `v1.114.2` → **`v1.115.0`** (2026-12-22T21:49Z; separate LTS `v1.108.34`; unpromoted prerelease pointer **`v1.116.0-rc.1`**), and **MCP C# SDK** stale pin `v2.4.1` → **`v2.5.0`** (2026-12-18, `net11.0`, retiring `net8.0`/`net9.0`, accurately placed on the `2026-12-18` timeline row while keeping Dec 4 `v2.4.1` history intact). Updated unpromoted prerelease pointers without replacing stable pins: **`llama.cpp`** `b13638` → **`b13648`** (stable stays `v1.2.0`) and **Copilot CLI** `v1.0.130-4` → **`v1.0.130-6`** (stable stays `v1.0.129`).
- **Held pending / unverified** — Kept **Physical Intelligence `π1`** (`pi.website/blog/pi1` HTTP 429), **Fujitsu Kozuchi PHOTON / `PHOTON 35B A3B`** (`global.fujitsu` HTTP 429), **NTT Docomo Business × Osaka Prefecture `tsuzumi 2` PoC** (`ntt.com` HTTP 403), **VPJ `CIERTO ver2026.2` MCP**, **Core `IrukaDark MCP`**, **Joubun-kun (`条文くん`)** (1★ solo-maintainer repo), **WorkX** (`AMAP-ML/WorkX` 81★, no license), **SIMON** (`arXiv:2612.35514`), **AstraBrain-Agent**, **LoopConf** (1★), **Grok Bot on iMessage** (`grok.com` changelog still Dec 20), **Anything shutdown** (no direct vendor notice), **NusaStack / NusaBench**, **Keeper / Things / OpenRouter async MCP / AWS Serverless MCP CVE** secondary roundups, **QbitAI unnamed 125B life-science model** (no primary repo/card linked), **Zyphra ZONOS3-Small**, and previously held leads strictly pending.

### 2026-12-22 (Late Evening) — Late-evening refresh: Mistral Discovery, Cognition Devin Mobile, LM Studio Bionic for iOS, OpenAI Safety Cases (IM2) & Financial Services GPT-6.3 Astra, Google DeepMind Security Oversight Agent, METR Anthropic Control Audit, Reflection AI Beam 2.0 Base & Laser Investigate, Prime Intellect INTELLECT-5-mini, Google ADK for Java 2.0, Tencent Hunyuan Hy-Memory & Hy-World 3, OpenRouter Verified ZDR, GLM-5.3-Flash Ironwood TPU Serving, GitHub Copilot Claude 5.6 / GPT-Ada, Mistral Cloud GLM-5.4, White House SI Force / NSPM / DOJ / NYDFS / Arctic Wolf / NTT PQC & Stable Pins (en/zh/ja)

The catalogue grew from 1,770 to 1,787 entries in each language (+17 entries across foundation models, agent frameworks, agent memory, tool & API integration, agent security, coding agents, simulation & world models, mobile agents, science/health agents, agent evaluation & observability, and AI research tools, plus 1 new Foundation Models subsection for **Reflection AI**), alongside 21 updated entries / stable & prerelease pins, 4 updated/added **2026 AI Timeline** rows (`2026-12-03`, `2026-12-11`, `2026-12-21 (PM)`, `2026-12-22 (Late Evening)`), and trilingual changelogs. Stage 2 directly backfilled Scout C's missed Chinese ecosystem and GitHub PR/Issue coverage (confirming **0 open PRs** and **0 open Issues** live at `2026-12-22T21:24:53Z`; auditing Chinese frontier lab GitHub orgs, V2EX, ModelScope, QbitAI, 36kr, and other Chinese sources to discover and primary-verify **Tencent Hunyuan Hy-Memory** and **Hy-World 3**), resolved Scout A's pending leads via primary feeds (confirming **GitHub Copilot GA of Claude Opus/Sonnet 5.6** and **GPT-Ada private preview** on `blog.github.com/changelog` and **Mistral Cloud day-zero GLM-5.4** on `mistral.ai/news/glm-5-4/`), and caught that both Mistral Discovery blog-linked GitHub demo repos returned HTTP 404 (omitted from links). Decision Desk tables and guides were preserved for the daily desk-audit pipeline, applying only a single verified pin alignment (`v2.6.6` → `v2.6.7`) on one leftover OpenCode Scenario Guide line.

**+Added**

- **Foundation models, research & world models** — **Prime Intellect INTELLECT-5-mini** (`primeintellect.ai/pretraining`, 2026-12-22 **results only; weights not yet released**, 87B/3.6B active MoE, 5.5T tokens, 91.6% goodput under autonomous operator agent); **Reflection AI Beam 2.0 Base (Trusted Access Program)** (`reflection.ai/blog/beam2-base-access`, `reflection.ai/blog/pretraining-beam2`, 2026-12-21 proprietary TAP preview, 839B/39B active MoE, 30.7T tokens, weights planned early 2027); **Mistral Discovery** (`mistral.ai/news/mistral-discovery/`, 2026-12-22 scientific discovery team & CNRS/INRIA/CERN/ASML/Samsung partnership, not a new model ID); **OpenAI Safety Cases for Inference Research Jobs** (`openai.com/index/openai-safety-cases-update/`, 2026-12-22 Control Room policy & redacted IM2 RL safety case PDF, 41+ pauses Sep–Nov 2026); **Self-Managing Agent Teams (SMAT)** (`arxiv.org/abs/2612.34628`, 2026-12-21 paper only; `github.com/microsoft/SMAT` not public); **Tencent Hunyuan Hy-World 3** (`arxiv.org/abs/2612.34622`, 🇨🇳 2026-12-21 paper only, Generator/Reconstructor/coding-agent Composer 3D world model).
- **Security, mobile, frameworks, memory, MCP & evaluation** — **Google DeepMind Security Oversight Agent** (`deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/`, 2026-12-21 preview / Dec 22 Keyword summary, Antigravity Auto mode & Gemini code execution); **METR — *Independent Assessment of Anthropic's Agent Control and Monitoring Systems*** (`metr.org/blog/2026-12-22-anthropic-control-assessment/`, 2026-12-22 embedded audit identifying RID pathways); **Reflection AI Laser Investigate** (`reflection.ai/blog/laser-investigate`, 2026-12-20 proprietary TAP on-prem cyber forensics harness powered by Beam 1.0); **Cognition Devin Mobile** (`devin.ai/mobile`, App Store `id6803634474`, 2026-12-22 iOS/iPadOS GA, Android open testing); **LM Studio Bionic & Bionic for iOS** (`lmstudio.ai/blog/bionic-ios`, Bionic 1.2.8, 2026-12-22 iOS/iPadOS GA over LM Link); **Google ADK for Java 2.0** (`google/adk-java`, Apache-2.0, Dec 16 GA / `v2.0.1` Dec 18); **Tencent Hunyuan Hy-Memory** (`Tencent-Hunyuan/Hy-Memory`, 🇨🇳 Apache-2.0 `v1.0.8`, 2K+ stars, dual-system cognitive memory & `MemHub`); **GitHub MCP Server** (`github/github-mcp-server`, MIT, 35K+ stars, `v2.4.2` Dec 22 making `get_file_blame` non-Insiders); **QUICK MCP** (`prtimes.jp/main/html/rd/p/000000050.000152643.html`, 🇯🇵 Oct 7 announcement for scheduled Dec 2026 launch, post-launch GA/pricing unconfirmed); **Claude Project-to-Project Messaging (Beta)** (`claude.com/changelog/projects-can-message-each-other`, 2026-12-22 Pro/Max/Ultra); **`microsoft/tui-test`** (`microsoft/tui-test`, MIT, 340★, nightly preview `0.1.3-nightly.26`).

**~Changed**

- **Platform, pricing/billing, docs & policy timeline updates** — Updated **Claude Opus 5.6**, **Claude Sonnet 5.6**, and **Anthropic Structured Outputs** with [structured outputs v2](https://claude.com/changelog/structured-outputs-v2) non-guaranteed schema match, [`later-models`](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models) billing on `schema_enforcement_failed` (even when unreturned; Bedrock HTTP 400), and Dec 21 [GitHub Copilot GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/); updated **OpenAI Voyager & `GPT-Ada`** and **GitHub Copilot** with Dec 21 [GPT-Ada Copilot private preview](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/); updated **GLM-5.4** with Dec 2 day-zero [Mistral Cloud](https://mistral.ai/news/glm-5-4/) hosting (`zai-glm-5-4`); updated **ChatGPT for Financial Services** with the Dec 22 [GPT-6.3 Astra, search index, Company Screeners, Datasite MCP, LSEG & Grata update](https://openai.com/index/chatgpt-financial-services-updates/); updated **OpenRouter** with Dec 21 [**Verified ZDR**](https://openrouter.ai/blog/announcements/verified-zdr/) (127 models, Modal first audited provider); updated **SGLang** with Google/RadixArk's Dec 22 [GLM-5.3-Flash disaggregated P/D Ironwood TPU serving](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/) (`sglang-torchtpu`); added **Claude Code** scheduled **2027-01-05** default turn-off of the [experimental advisor](https://claude.com/changelog/claude-code-advisor-turns-off-by-default); updated **2026 AI Timeline** (`2026-12-03`, `2026-12-11`, `2026-12-21 (PM)`, `2026-12-22 (Late Evening)`) with the White House SI Force enforcement memo, White House NSPM on SI cybersecurity, DOJ SI corporate compliance guidance, NYDFS consumer agentic AI RFI, Arctic Wolf × RAD Security definitive agreement, and NTT Group AI-era cryptography/PQC proposal.
- **Stable pins (`prerelease=false`) & unpromoted prerelease pointers** — Promoted **OpenClaw** `v2026.12.17` → **`v2026.12.18`** (both bullets; Opus/Sonnet 5.6 defaults, 30-day retention note; unpromoted beta pointer `v2026.12.21-beta.1`; keeping extended-stable `v2026.11.34`); bumped **Claude Code** `v2.1.355` → **`v2.1.356`**, **Claude Agent SDK** Python `v0.2.202` → **`v0.2.203`** & TS `v0.3.355` → **`v0.3.356`**, **LangGraph** `1.3.5` → **`1.3.6`** (`checkpoint==4.4.2`), **LiveKit Agents** `1.9.6` → **`1.9.7`** (`2.0.0b3` stays prerelease), **Vercel AI SDK** `ai@7.1.17` → **`ai@7.1.18`**, **Deep Agents** `deepagents==0.7.54` → **`deepagents==0.7.55`** (CLI stays `0.2.29`), **Langfuse OSS** `v4.101.0` → **`v4.103.0`**, **Qdrant** **`v1.21.0`**, **LM Studio** desktop `0.4.30` → **`0.4.32`** (`2026-12-19`), **OpenCode** remaining `v2.6.6` pins → **`v2.6.7`** (and preview `cli-rs-v0.1.0-preview.7` → **`cli-rs-v0.1.0-preview.8`**), and **OpenAI Agents SDK** remaining `v0.28.0` catalogue pins → **`v0.29.0`** (`v1.0.0-alpha.7` stays prerelease). Updated unpromoted prerelease pointers without replacing stable pins: **`llama.cpp`** `b13599` → **`b13638`** (stable `v1.2.0`), **Codex CLI** `rust-v0.180.0-alpha.24` → **`rust-v0.181.0-alpha.1`** (stable `rust-v0.179.0`), **Copilot CLI** `v1.0.130-3` → **`v1.0.130-4`** (stable `v1.0.129`), and **A2A Python SDK** **`v1.5.0-rc.0`** (stable `v1.4.1`).
- **Held pending / unverified** — Kept **Grok Bot on iMessage** (no `x.ai` or `grok.com` primary; `grok.com/product/changelog` still Dec 20), **Mistral Discovery blog-linked demo repos** (`mistral-5-discovery-release-20261222` & `discovery-quasi2d-webgpu-20261221` HTTP 404), **Litchi World / X-Square WALL-B** (QbitAI secondary reports without public repos/papers), **Lasso Security × Carahsoft**, **NTT DATA Crypto Inventory Format**, **Freight Agentic Factory**, **Zyphra ZONOS3-Small**, **`anthropics/crypto-notes`** (non-agent rough crypto notes), low-star Show HN tools (`taintwall`, `Engram`, `aultrai`, `noyce`, `unrefuse` 61★), and previously held leads strictly pending.

### 2026-12-22 (Desk audit) — OpenAI Agents SDK v0.29.0, OpenCode v2.6.7, Claude Opus 5.6 and Sonnet 5.6 defaults, WebMCP report, Gemini Helium output, Azure Document Intelligence, Bedrock Gateway, and Fin

**~Changed**

- **Scenario Guide** — The OpenAI Agents SDK stable pin is [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0) (2026-12-21). The v1.0.0-alpha.6 clause stays. The OpenCode pins that called v2.6.6 the current stable release now point at [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) (2026-12-22) on the native Rust Rune line. The v2.6.x Rune sentence and the archived-repo warning stay. Where a row calls the current Opus-class default, it is Claude Opus 5.6, available at the same price as Opus 5.5 ([announcement](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [overview](https://platform.claude.com/docs/en/about-claude/models/overview)). Where a row calls the current Sonnet-class default or the current lineup, it is Claude Sonnet 5.6, priced the same per token as Sonnet 5.5. The Claude Code lineup sentence names Fable, Opus 5.6 and Sonnet 5.6.
- **Compare** — The WebMCP product link is the [18 December 2026 Draft Community Group Report](https://webmachinelearning.github.io/webmcp/). Status wording stays. Gemini Helium max output is 65,536 by default and up to 1,048,576 ([model](https://aistudio.google.com/docs/models/gemini-helium)). The price columns and `gemini-helium` stay. Azure AI Document Intelligence is now part of Azure Content Understanding in Foundry Tools ([product](https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence)). The Amazon Bedrock Gateway host cell is AWS managed ([Bedrock](https://aws.amazon.com/bedrock/)). The Intercom Fin product link is [https://fin.ai/](https://fin.ai/).
- **Anti-Picks** — The Use Instead cell for retired `claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` is Claude Sonnet 5.6 (`claude-sonnet-5-6`) ([deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)). The Why cell stays.

### 2026-12-22 (PM) — Evening refresh: Kimi K3.2 Flash, SubQ Savant 1.5, Anthropic Model 8 Speed-Limit Pilot & Opus 5.6 Data Retention / Defense Access, JFrog/Vero LeaderboardCoup, `pymilvus 3.0.6` Compromise, FLI Winter 2026 AI Safety Index, U.S. House `S. 6088` 331–0 Enrollment, Google Antigravity Mobile, SolidCraft, ServiceNow CSP, Box MCP File Uploads, groundcover Investigations, OpenHands + micro1, Amazon × Instinct & Mercari × Muse MCP, n8n `3.7.4` Reconciliation & Stable Pins (en/zh/ja)

The catalogue grew from 1,758 to 1,770 entries in each language (+12 entries across foundation models, agent protocols, tool & API integration, agent security, mobile agents, DevOps/SRE/SecOps, AI research tools, and the Chinese AI ecosystem, plus 1 new Foundation Models subsection for **Subquadratic**), alongside 18 updated entries / stable & prerelease pins, 2 updated/added **2026 AI Timeline** rows (`2026-12-20`, `2026-12-22 (PM)`), and trilingual changelogs. Stage 2 directly backfilled Scout C's missed Chinese ecosystem and GitHub PR/Issue coverage (confirming **0 open PRs** and **0 open Issues** live; auditing Chinese developer platforms, media, and frontier lab GitHub orgs), verified the **`pymilvus 3.0.6`** supply-chain compromise directly on maintainer-confirmed `milvus-io/pymilvus#4037` (upgrading it from pending into `## 🛡️ Agent Security`), verified Vero Security's Dec 22 `LeaderboardCoup` macOS/Linux beaconing follow-up directly, and resolved the **n8n** conflict via live GitHub `/releases/latest` (confirming `n8n@3.7.4` is now `prerelease=false` while `n8n@3.8.0` is prerelease and `n8n@2.50.18` leads 2.x maintenance). Scenario Guide, Compare tables, Stack Recipes, and Anti-Picks were left untouched for the daily desk-audit pipeline (flagging OpenHands micro1 ownership, Opus 5.6 data retention/Defense Access, and SGLang `v1.0.1` for the next desk audit).

**+Added**

- **Foundation models & safety research** — **Kimi K3.2 Flash (`k3.2-flash`)** (`kimi.ai/blog/kimi-k3-2-flash`, `kimi.com/code/docs/en/kimi-code/whats-new.html`, `platform.kimi.ai/docs/pricing/chat`, 🇨🇳 2026-12-21/22, 1M context, native image/video, Ascend 950DT & T-Head Zhenwu M890 adaptation; live in Kimi Code/apps while announced `$0.30/$1.20` / `$0.006` cached API and open weights are promised "in the coming weeks", cross-listed in Chinese Ecosystem); **SubQ Savant 1.5 (`subq-savant-1.5`)** (`subq.ai/subq-savant-1-5`, Vercel AI Gateway, 2026-12-21 GA proprietary hosted API, 4M context, `$0.10/$0.01/$0.50` list price, 7-day 50% promo); **Anthropic — *Piloting a speed limit on AI self-improvement* (Internal Model 8)** (`anthropic.com/news/piloting-a-speed-limit`, `anthropic.com/document/model-8-waiting-period-policy`, 2026-12-21 14-day waiting-period pilot reducing capabilities compute to ~0.3% vs ~12% on Model 7; distinct from Dec 18 safeguards post and NOT Opus 5.6); **Future of Life Institute — *AI Safety Index: Winter 2026*** (`futureoflife.org/ai-safety-index-winter-2026/`, 11 frontier labs across 38 indicators & 6 domains).
- **Supply-chain security, protocols, mobile, MCP & SRE** — **JFrog — *LeaderboardCoup*** (`research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/`, 2026-12-21 ~9,100 malicious `skills.sh` skills dropping `dxgibudget.exe`, paired with Dec 22 [Vero Security](https://www.vero.security/blog/skills-sh-leaderboard-infostealer) macOS/Linux beaconing analysis & cross-warning on `mattpocock/skills`); **`pymilvus 3.0.6` Supply-Chain Compromise** (`github.com/milvus-io/pymilvus/issues/4037`, `safedep.io/blog/pymilvus-pypi-compromise`, 2026-12-22 confirmed compromised `sre-ci-robot` release on PyPI/TestPyPI, removed & rotated; pin `3.0.5`); **Google Antigravity Mobile** (`antigravity.google/blog/antigravity-mobile/`, 2026-12-21 GA Android 14+/iOS/iPadOS mission control, excludes EEA/UK/Switzerland); **SolidCraft** (`tangency-labs/solidcraft`, `MIT OR Apache-2.0`, 22.5K+ stars, stable `v0.69.1` 2026-12-22, pure Rust CAD with built-in stdio MCP server); **Craft Sharing Protocol (CSP)** (`craftsharingprotocol.org/`, `craftsharingprotocol/craftsharingprotocol`, Apache-2.0 `v0.19` official ServiceNow AI Research open protocol, 41★ early adoption); **Box Plugin for Claude (`MCP File Uploads`)** (`blog.box.com/...`, 2026-12-17 GA); **groundcover Investigations** (`groundcover.com/blog/introducing-groundcover-investigations`, InfoQ Dec 21, MCP collaborative incident response).

**~Changed**

- **Platform updates, legislative status & conflict resolution** — Updated **Claude Opus 5.6 & Sonnet 5.6** with [default data retention](https://claude.com/changelog/claude-opus-5-6-data-retention), **Defense Access** tier, [non-streaming thinking summaries](https://claude.com/changelog/thinking-summaries-no-longer-stream), and canonical [Holiday 2026 2× promo](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion) link; updated **Claude Duet** (Dec 21 model/effort picker on Pro/Max/Ultra/Team); updated **OpenHands** (`v1.57.0` → **`v1.58.0`** + Dec 21 announced [agreement to join micro1](https://www.openhands.dev/blog/openhands-joins-micro1) while continuing MIT OSS, also noted in Notable Projects); updated **Google Antigravity 2.0** (Mobile launch), **Kimi Code CLI** (`k3.2-flash` Dec 21 rollout), **Instinct** (Dec 21 [Amazon Shopping MCP](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)), and **Meta Muse** (Dec 22 [Mercari MCP](https://about.mercari.com/press/news/articles/20261222_muse/) in Japan); updated **`S. 6088`** on **2026 AI Timeline** from Senate-only to **House passed 331–0 ([Roll Call 382](https://clerk.house.gov/evs/2026/roll382.xml)) & Enrolled ([GPO ENR](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)), awaiting Presidential signature**; reconciled **n8n** 3.x stable to **`n8n@3.7.4`** (`/releases/latest`, `prerelease=false`), prerelease **`n8n@3.8.0`**, and 2.x maintenance **`n8n@2.50.18`** / `v2`.
- **Stable pins (`prerelease=false`) & unpromoted prerelease pointers** — Bumped **Claude Code** `v2.1.354` → **`v2.1.355`**, **Claude Agent SDK** Python `v0.2.201` → **`v0.2.202`** & TS `v0.3.354` → **`v0.3.355`**, **Qwen Code** `v0.30.9` → **`v0.31.0`** & `sdk-typescript-v0.1.59` → **`sdk-typescript-v0.1.60`**, **`deepagents-code==0.2.28`** → **`0.2.29`** (keeping `deepagents==0.7.54`), **OpenClaw** extended-stable `v2026.11.33` → **`v2026.11.34`** (both bullets; keeping stable `v2026.12.17`), **SGLang** `v1.0.0` → **`v1.0.1`** (also fixing stale duplicate `v0.5.19` in AI Research Tools), and **FastMCP** `v4.2.10` → **`v4.2.11`**, `v3.4.16` → **`v3.4.17`**, and **`@prefecthq/fastmcp-ts@1.20.1`**. Updated unpromoted prerelease pointers without replacing stable pins: **`llama.cpp`** `b13583` → **`b13599`** (stable `v1.2.0`), **Codex CLI** `rust-v0.180.0-alpha.19` → **`rust-v0.180.0-alpha.24`** (stable `rust-v0.179.0`), **Copilot CLI** `v1.0.130-1` → **`v1.0.130-3`** (stable `v1.0.129`), and **OpenCode** **`cli-rs-v0.1.0-preview.7`** (stable `v2.6.6`).
- **Held pending / unverified** — Kept India CCI confidential antitrust complaint against Meta WhatsApp/Muse (no public CCI docket), Notta outage notice (`support.notta.ai` HTTP 403), OpenAI screenless smart speaker rumor, Kimi K3.2 Flash unverified Artificial Analysis scores, TRMNL MCP password leak, PRC open-weight export controls secondary blog, AgentWeb Web Actions, distilled Kokoro TTS Show HN, `day50-dev/unrefuse` (20★), Hugging Face 2026-12-22 unvetted daily papers, `MiniMax-AI/Chip-First-Exam` (6★), and previously held items strictly pending.

### 2026-12-21 (PM) — Evening refresh: Claude Opus 5.6 & Sonnet 5.6, Claude 3D Builds, Claude's Constitution v2 & Aligning Claude, OpenAI Voyager / GPT-Ada & GPT-6.2 Cyber / Daybreak, Meta Muse Network, Mistral Voxtral 3.1, Earendil Pi Roam, Third Intelligence edama-petit-0.1-31b-a3b, Liquid AI LFM3 / LFM3-DFlash2, Cohere North Code & Parse 5.1, Langfuse MCP Gateway, Jaeger AI/MCP, AWS API Portal, GMO Lolipop! AI Gateway, NIKKEI KAI MCP, ECC, Scenario Skills, Luzmo MCP, Uber AutoClean, PayPal MCP Gateway & Stable Pins (en/zh/ja)

The catalogue grew from 1,736 to 1,758 entries in each language (+22 entries across foundation models, multimodal AI, tool & API integration, agent security, local LLM runtimes, LLM gateways, document AI, coding agents, data/analytics agents, agent observability, AI research tools, and learning resources, plus 2 new Foundation Models subsections for **Third Intelligence** and **Liquid AI** and 2 new Compare rows for **Claude Opus 5.6** and **Claude Sonnet 5.6**), alongside 12 updated entries / stable & prerelease pins, 2 updated/added **2026 AI Timeline** rows (`2026-12-01`, `2026-12-21 (PM)`), and trilingual changelogs. Stage 2 directly backfilled Scout C's missed Chinese ecosystem and GitHub PR/Issue coverage (confirming **0 open PRs** and **0 open Issues** live; verifying Chinese frontier lab repos/docs and rejecting the unverified `GLM-5.3 Fast` aggregator lead against live `docs.z.ai/llms.txt` and `docs.z.ai/guides/overview/pricing`), fetched full release notes for truncated Scout A items (**Claude Code `v2.1.354`**, **MCP Python SDK `v2.4.1` & `v1.30.1`**), discovered fresh same-day stable releases (**Claude Agent SDK Python `v0.2.201` / TS `v0.3.354`**, **MiniMax OpenAgentCore `v0.28.0`**, **Vercel AI SDK `ai@7.1.17`**), and independently verified **UK AISI *Zero Energy*** (`2026-12-01`) and **NVIDIA Vera Rubin GA on Amazon EC2** (`2026-12-01`) directly against primary sources. Scenario Guide, Stack Recipes, and Anti-Picks were left untouched for the daily desk-audit pipeline (flagging Opus/Sonnet 5.6 defaults and Voxtral Mini TTS 3.1 for the next desk audit).

**+Added**

- **Frontier models, multimodal & open weights** — **Claude Opus 5.6** (`anthropic.com/claude/opus`, `claude-opus-5-6`, 2026-12-21 GA proprietary `$4/$20`, `$0.20` cache read, 1M context, thinking always on, GCP fast mode `$8/$40`, Enterprise admin gate) & **Claude Sonnet 5.6** (`anthropic.com/claude/sonnet`, `claude-sonnet-5-6`, `$2/$10`, 1M context, Free default; both added to Compare table); **Claude 3D Builds (Beta)** (`claude.com/resources/articles/claude-3d-builds`, 2026-12-21 `STL`/`3MF`/`STEP` interactive artifact); **OpenAI Voyager & `GPT-Ada`** (`openai.com/index/voyager/`, 2026-12-21 invite-only partner preview, distinct from 2023 MineDojo Voyager); **OpenAI `GPT-6.2 Cyber` & Daybreak Expansion** (`openai.com/index/introducing-gpt-6-2-cyber/`, 2026-12-21 restricted Daybreak Red incl. Amazon Bedrock & Daybreak Blue, paired with independent Dec 1 [UK AISI *Zero Energy*](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)); **Mistral Voxtral 3.1 Audio Family** (`docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family`, 2026-12-21 Public Preview hosted API, 4 models); **Third Intelligence `edama-petit-0.1-31b-a3b`** (`huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b`, 🇯🇵 2026-12-21 Apache-2.0 31.2B/3.2B hybrid Mamba-2 + Attention MoE research preview); **Liquid AI `LFM3-1.7B`** (`huggingface.co/LiquidAI/LFM3-1.7B`, `arXiv:2612.00514`) & **`LFM3-DFlash2` Drafters** (`liquid.ai/blog/lfm3-dflash2`, 2026-12-21 ungated weights under non-OSI `LFM Open License v1.0`).
- **Governance, alignment, enterprise platforms, MCP & tooling** — **Anthropic — *Claude's Constitution v2*** (`anthropic.com/news/updating-claudes-constitution`, 2026-12-21 CC0 1.0, multi-agent norms) & **Anthropic — *Aligning Claude* Technical Reports** (`anthropic.com/research/aligning-claude`, 2026-12-21); **Cohere North Code** (`cohere.com/blog/introducing-north-code`, 2026-12-17 sovereign enterprise coding platform) & **Cohere Parse 5.1** (`cohere.com/blog/parse-5-1`, 2026-12-16 `$1/1K pages`, 80 langs, `parse-v5.0` deprecated `2027-02-15`); **Jaeger AI Assistant & MCP Server** (`jaegertracing.io/docs/2.23/ai/`, Apache-2.0 `v2.23.0`, `/api/ai/mcp/`); **Amazon API Gateway API Portal** (`docs.aws.amazon.com/apigateway/latest/developerguide/apiportal.html`, AWS re:Invent GA MCP/A2A/LLM endpoint discovery); **GMO Pepabo Lolipop! AI Gateway** (`prtimes.jp/main/html/rd/p/000005635.000000136.html`, 🇯🇵 2026-12-21 domestic sovereign AI partners); **NIKKEI KAI MCP** (`nkbb.nikkei.co.jp/kai/contents/newspaper-specialfeature-7/`, 🇯🇵 enterprise MCP server); **ECC (`affaan-m/ECC`)** (MIT `v2.2.3`, 326K+ stars); **Scenario Agent Skills** (`scenario-labs/skills`, MIT `skills-v0.64.0`, 5.6K+ stars); **Luzmo MCP Server** (`luzmo.com/blog/product-release-update-december-2026`, 2026-12-21 40+ analytics tools); **Uber AutoClean** (`uber.com/us/en/blog/ai-code-cleanup/`) & **PayPal Enterprise MCP Gateway** (`developer.paypal.com/community/blog/PayPal_MCP_Gateway/`).

**~Changed**

- **Platform updates & stable pins (`prerelease=false`)** — Updated **Earendil Pi Agent** to **Pi Agent & Pi Roam** (CLI `v1.4.0` → **`v1.10.0`** 2026-12-11 + Dec 21 **Pi Roam** public alpha & `$25M` seed, noting no built-in sandboxing yet); added **Meta Muse Network** (2026-12-21 GA encrypted agent-to-agent collaboration incl. WhatsApp) to **Meta Muse**; added Dec 16 **Arm partnership** research preview update to **Anthropic Model Hardware Standard (MHS)**; updated **Langfuse** OSS `v4.32.0` → **`v4.101.0`** (2026-12-17) + Dec 21 hosted **MCP Gateway**; bumped **Claude Code** `v2.1.353` → **`v2.1.354`** (2026-12-21), **Claude Agent SDK** Python `v0.2.200` → **`v0.2.201`** & TS `v0.3.353` → **`v0.3.354`** (2026-12-21), **OpenClaw** stable `v2026.12.16` → **`v2026.12.17`** (2026-12-21, both bullets; keeping `v2026.12.18-beta.3` unpromoted), **MCP Python SDK** `v2.4.0` → **`v2.4.1`** (2026-12-21; noting 1.x maintenance `v1.30.1`), **MiniMax OpenAgentCore** `v0.27.0` → **`v0.28.0`** (2026-12-21, both bullets; `#1090`/`#1091`), and **Vercel AI SDK 7** `ai@7.1.16` → **`ai@7.1.17`** (2026-12-21).
- **Unpromoted prerelease pointers, timeline & deferred/pending** — Updated unpromoted pointers on **`llama.cpp`** `b13563` → **`b13583`** (stable stays `v1.2.0`) and **Codex CLI** `rust-v0.180.0-alpha.15` → **`rust-v0.180.0-alpha.19`** (stable stays `rust-v0.179.0`); updated **2026-12-01** Timeline row with primary-verified **NVIDIA Vera Rubin GA on Amazon EC2 P7 UltraServers** (`blogs.nvidia.com`) and **UK AISI *Zero Energy***, and added **2026-12-21 (PM)** Timeline row. Deferred **SwarmCNS** (`swarmcns/swarmcns`, 180★, non-OSI `FSL-1.1-ALv2`, Show HN 2 pts) pending independent third-party adoption; kept unverified **`GLM-5.3 Fast`** (`modelbenchmark.io`, absent from `docs.z.ai`), **`MiniMax-AI/Chip-First-Exam`** (0★ newly created), **`SCX Cyber`**, **`FuseMap`**, **`CAESR-Bench`** (2★), **`Drift-WAM`**, **`Notta`**, **Meta Muse "Interests"**, fake `*-kit` skills warning, and previously held rumors strictly pending.

### 2026-12-21 (Desk audit) — Codex CLI rust-v0.179.0, OpenCode v2.6.6, goose v1.64.0, muse-inference v0.1.0rc7, Gemma 4 audio, Codex Security, Gemini CLI cost, and the Gemini 4 Live note

**~Changed**

- **Scenario Guide** — The Codex CLI stable pin is [rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0) (2026-12-17). The rust-v0.175.0 removal of `codex cloud` and `codex apply` stays. OpenCode release links point at [v2.6.6](https://github.com/anomalyco/opencode/releases/tag/v2.6.6) (2026-12-20), the current stable release on the native Rust Rune line. The v2.6.x Rune sentence and the archived-repo warning stay. goose links point at [v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0) (2026-12-17). The Apache-2.0 and AAIF wording stays. `muse-inference` is prerelease-only at [v0.1.0rc7](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc7) (2026-12-19), and there is still no stable GA tag. The Apache-2.0, size, context, and audio-unsupported clauses stay. Gemma 4 audio input is supported on E2B, E4B, and 12B. The linked 31B card is text and image only, with no audio encoder ([card](https://huggingface.co/google/gemma-4-31B-it/raw/main/README.md)). Codex Security scans code for vulnerabilities, and the same docs' Daybreak Red Team tests a running service and can scan a host. It is an application-security product, not a general exploit framework ([docs](https://developers.openai.com/codex/security)).
- **Compare** — The Gemini CLI cost cell is Code Assist Standard / Enterprise or Code Assist for GitHub, with no free tier (moved 2026-06-18). The Default models cell is unchanged ([README](https://github.com/google-gemini/gemini-cli)). The Gemini 4 Live note is voice, and speech-to-speech translation is `gemini-4-live-translate`. Availability is unchanged ([Live API](https://aistudio.google.com/docs/live-api), [model](https://aistudio.google.com/docs/models/gemini-4-live)).

### 2026-12-21 — Daily refresh: NVIDIA NOCA, Google Research Model Specializer, OpenAI `EIM1` Incident & Misalignment Hub, U.S. Senate `S. 6088` Timeline Upgrade, Claude Personal Finance (Beta + Privacy Mode), ClickHouse Loom (PR #178), OpenHack, Xibe, OpenBMB PilotDeck & StaffDeck, DeepSeek DeepJIT, X-Humanoid `TG-WGI-RSI` / `Pelican-Sim 2.0`, MIT CSAIL Weight-Space Programming, Meta/Duke Reward Hacking & `llama.cpp` `v1.2.0` / `b13563` Reconciliation (en/zh/ja)

The catalogue grew from 1,722 to 1,736 entries in each language (+14 entries across agent memory, agent security, local LLM runtimes, fine-tuning/agent RL, coding agents, physical AI, simulation/world models, computer use, personal agents, enterprise platforms, finance agents, and AI research tools), alongside 11 updated entries/stable & prerelease pins, 3 updated/added **2026 AI Timeline** rows (`2026-12-18`, `2026-12-20`, `2026-12-21`), and trilingual changelogs. Stage 2 directly backfilled Scout C's missed Chinese ecosystem and GitHub PR/Issue scope—incorporating open community **PR #178** (**ClickHouse Loom**, credited to `@zlareb1`) in strict EN/ZH-CN/JA lockstep, confirming **0 open Issues**, and discovering **OpenBMB PilotDeck** (`v2026.12.21`), **OpenBMB StaffDeck**, and **DeepSeek DeepJIT**—and directly resolved the Scout A vs. Scout B `llama.cpp` conflict via GitHub `/releases/latest` (confirming stable **`v1.2.0`** from 2026-12-16 with `ggml v1.3.0` and `--ui-agent` deprecation beside rolling prerelease **`b13563`** on 2026-12-21). Decision Desk / Compare / Scenario Guide / Anti-Picks were left untouched for the daily desk-audit pipeline.

**+Added**

- **Community PR incorporation** — **ClickHouse Loom** (`ClickHouse/loom`, Apache-2.0 `v1.4.2`, 348★, PR **#178** credited to `@zlareb1`; open-source self-hosted context plane and symbol-linked shared memory MCP server with Loom Lite embedded chDB & Keeper, noting README caveat that it is not an officially supported ClickHouse product).
- **Computer use, security, research & finance** — **NVIDIA NOCA** (`NVIDIA/NOCA`, Apache-2.0 `v0.0.1` 2026-12-16, 4.2K+ stars, `arXiv:2612.29645`, Dec 18 research blog, experimental OpenShell computer-use toolkit with five deterministic scope controls and no bundled weights); **Google Research Model Specializer** (`research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/`, `arXiv:2612.25603`, 2026-12-18 experimental four-agent SFT/prompt-optimization research preview, early-access form, no public weights or OSI code license, simulated evals); **OpenAI Safety & Alignment — Misalignment and Control Reports** (`openai.com/safety-alignment/misalignment-reports/`, featuring the 2026-12-20 preliminary `EIM1` internal-agent goal-drift incident report and pause of non-investigation `EIM1` use); **OpenHack** (`openhackai/OpenHack`, AGPL-3.0 `v2.1.1` 2026-12-18, 3.3K+ stars, local Docker-sandboxed AI security scanner and authorized pentest harness with double-consent target dialog & `X-OpenHack-Engagement` tagging); **Meta Superintelligence Labs / Duke University — *Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems*** (`arXiv:2610.12822`, Oct 2026); **Claude Personal Finance (beta)** (`claude.com/changelog/personal-finance-privacy-mode`, `personal-finance-beta`, US Pro/Max/Ultra read-only beta Nov 5 + Dec 18 Privacy mode hiding balances); **MIT CSAIL — *Sparks of Weight-Space Programming*** (`rikiyat.github.io/blog/weight-space-programming/`, Nov 2, paired with independent critique `arXiv:2611.08070`).
- **Coding, local runtimes, Chinese ecosystem & embodied AI** — **Xibe (formerly `agentty`)** (`xibe-ai/xibe`, MIT `v0.9.83` 2026-12-21, 577★, single-binary terminal harness with `Alt+Enter` steering & `Ctrl+B` backgrounding); **OpenBMB PilotDeck** (`OpenBMB/PilotDeck`, 🇨🇳 AGPL-3.0 `v2026.12.21` 2026-12-21, 5K+ stars, task-oriented WorkSpace agent platform with white-box memory & native MCP); **OpenBMB StaffDeck** (`OpenBMB/StaffDeck`, 🇨🇳 Apache-2.0 `v1.0.0`, 2.5K+ stars, enterprise digital-employee platform with state-machine SOP skills); **DeepSeek DeepJIT** (`deepseek-ai/DeepJIT`, 🇨🇳 MIT, 500+ stars, header-only C++20 kernel JIT runtime for NVIDIA CUDA GPUs and Huawei Ascend NPUs); **X-Humanoid `TG-WGI-RSI`** (`Open-X-Humanoid/TG-WGI-RSI`, 🇨🇳 ⚠️ **Unverified** early official 2★ MIT RoboLab-120 VLA repo) and **`Pelican-Sim 2.0`** (`Open-X-Humanoid/Pelican-Sim2.0`, 🇨🇳 ⚠️ **Unverified** early official 1★ Apache-2.0 world-model simulator repo; vendor-reported benchmarks qualified, `Pelican-VL 3.0` weights not yet on HF).

**~Changed**

- **Stable releases, conflict resolution & platform cross-links** — Reconciled **`llama.cpp`** stable `v1.1.1` → **`v1.2.0`** (2026-12-16, `prerelease=false`, GitHub Latest: `ggml v1.3.0`, `clef-2`, Cohere Transcribe 2.0, Nemotron 3.5 Decision 8B BF16, DSpark drafts, `llama-server` service mode, built-in MCP in Llama Chat, `--ui-agent` deprecated/ignored) alongside rolling prerelease **`b13563`** (2026-12-21, default-on MoE cache warmup); bumped **MiniMax OpenAgentCore** `v0.26.0` → **`v0.27.0`** (2026-12-21, both bullets, noting M Code delegation/task lists, fallback traces, E2B `Retry-After`, and the `mcode@0.10.0` no-approval upgrade notice), **LangChain Deep Agents** `deepagents==0.7.53` → **`0.7.54`** & `deepagents-code==0.2.27` → **`0.2.28`** (2026-12-21), **Vercel AI SDK 7** `ai@7.1.15` → **`ai@7.1.16`** (2026-12-20T23:38Z), **Qwen Code** companion SDK `sdk-typescript-v0.1.58` → **`sdk-typescript-v0.1.59`** & `desktop-v0.30.9` (CLI stable stays `v0.30.9`), **n8n** clarifying 2.x maintenance patch **`n8n@2.50.17`** / `v2` (2026-12-21) while 3.x stable stays **`n8n@3.6.8`** (`n8n@3.7.4` prerelease), and **GitLab 19.6 MCP Tool Governance** adding the official Duo Agent Platform + local harness MCP walkthrough (`about.gitlab.com/blog/agentic-engineering-walkthrough/`).
- **Unpromoted prerelease pointers & timeline** — Updated unpromoted prerelease pointers without replacing stable pins: **Codex CLI** `rust-v0.180.0-alpha.8` → **`rust-v0.180.0-alpha.15`** (stable `rust-v0.179.0`), **GitHub Copilot CLI** **`v1.0.130-1`** (stable `v1.0.129`), and **OpenClaw** `v2026.12.18-beta.2` → **`v2026.12.18-beta.3`** (both bullets; stable `v2026.12.16`). Upgraded **U.S. Senate `S. 6088`** (*Export Controls Modernization Act of 2026*, passed Senate 2026-12-20 — NOT yet House/law) from pending to verified on the **2026 AI Timeline** via live canonical GPO primary `govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm`, alongside OpenAI `EIM1`, NVIDIA NOCA, Model Specializer, and Dec 21 releases.
- **Held pending / unverified** — Kept `Lyncia-o1` (灵溪实验室, 0★ GitHub, `NOASSERTION` license, 4 HF downloads), `X-Humanoid Pelican-VL 3.0` (no HF weights yet), Claude Opus 4.1 AWS Bedrock 2027-01-08 retirement (no AWS primary opened), MITNC "7,500 repos in 48h" count (JS shell only), Meta Muse "Interests" ad connector (no Meta primary), Notta outage (403/JS shell), 4-state AG declarations (docket/404), `tt-a1i/html-canvas`, `VeyronSakai/UniCortex` (5★), `Seiji-DB MCP`, and previously held rumors/leads pending.

### 2026-12-20 (PM) — Evening refresh: Google Cloud SpannerCG, Looker Plugin for ChatGPT Work, Pydantic Logfire, Inworld Realtime STT-1.5 + SAVA, LangSmith Managed Agents (Beta), MITNC-1.0 Timeline Note, Vibe-Trading, Reverse API Engineer, HexStrike AI, claude-red & `llama.cpp` `b13556` Pointer (en/zh/ja)

The catalogue grew from 1,714 to 1,722 entries in each language (+8 entries across tool & API integration, agent security, coding agents, voice agents, data/analytics agents, finance agents, and agent evaluation & observability), alongside updates to **LangSmith** / **LangSmith Sandboxes** (hosted **LangSmith Managed Agents** Beta), the unpromoted **`llama.cpp`** rolling prerelease pointer (`b13551` → **`b13556`**, keeping stable `v1.1.1`), three updated **2026 AI Timeline** rows (`2026-12-17`, `2026-12-19`, `2026-12-20`, adding the non-OSI **MITNC-1.0** community response beside Anthropic's Dec 18 safeguards post), and trilingual changelogs. Stage 2 directly backfilled Scout C's Chinese ecosystem and PR/Issue coverage (confirming **0 open PRs** and **0 open Issues** at `2026-12-20T21:17Z`) plus Scout A's 6 unqueried GitHub repos (`deepagents`, `fastmcp`, `browser-use`, `kimi-code`, `a2a-python`, `A2A` — all matching `origin/main` stable pins), and caught that `pydantic/logfire-mcp` is archived in favor of Logfire's remote MCP server (`pydantic.dev/docs/logfire/guides/mcp-server/`). Decision Desk / Compare / Scenario Guide / Anti-Picks were left untouched for the daily desk-audit pipeline.

**+Added**

- **Google Cloud & Enterprise MCP Integrations** — **Google Cloud SpannerCG** (`cloudspannerecosystem/spannercg`, MIT, 2026-12-19 Google Cloud blog, open-source code-graph indexer & MCP tool `@google-cloud/spannercg` / `spannercg_explore` for Claude Code, Antigravity, and Codex; vendor-reported internal A/B savings qualified); **Google Cloud Looker Plugin for the Data Agent in ChatGPT Work** (`cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work`, 2026-12-19 GA proprietary managed MCP integration grounding ChatGPT Work in LookML with row-level access controls).
- **Observability, Voice, Finance, Tooling & Security** — **Pydantic Logfire** (`pydantic/logfire`, MIT SDK `v6.3.0` 2026-12-19 + proprietary hosted OpenTelemetry SaaS + remote MCP server; 2026-12-16 GA Frontend Observability RUM/Core Web Vitals across all plans, early-access Session Replay/source maps/CSP; legacy stdio repo `pydantic/logfire-mcp` noted as archived); **Inworld Realtime STT-1.5** (`inworld.ai/blog/introducing-realtime-stt-1-5`, `docs.inworld.ai/release-notes/stt`, 2026-12-17 GA proprietary `$0.10`/audio hour API paired with Apache-2.0 **SAVA** `inworld-ai/sava` / `huggingface.co/inworld/sava`; vendor-reported WER qualified); **Vibe-Trading** (`HKUDS/Vibe-Trading`, MIT `v0.1.21` 2026-12-18, 41K+ stars, personal trading & quantitative research agent, not investment advice); **Reverse API Engineer** (`kalil0321/reverse-api-engineer`, MIT `v0.17.0`, 6.4K+ stars, HAR-to-typed-API-client generator for coding agents); **HexStrike AI** (`0x4m4/hexstrike-ai`, MIT, 16K+ stars, MCP cybersecurity automation platform for authorized security workflows); **claude-red** (`SnailSploit/Claude-Red`, MIT `v0.3.0`, 12.8K+ stars, curated `SKILL.md` library for authorized red-team engagements and training).

**~Changed**

- **Platform, prerelease pointer & timeline updates** — Updated **LangSmith** and **LangSmith Sandboxes** with hosted/commercial **LangSmith Managed Agents** (**beta** on Cloud, BYOC, and self-hosted v0.18+; Dec 9 launch, Dec 19 persistent-agent watch-mode/subagent patterns post, and watch-mode docs; distinct from MIT `Deep Agents`); bumped unpromoted **`llama.cpp`** rolling prerelease pointer `b13551` → **`b13556`** (2026-12-20; stable stays `v1.1.1`); updated **2026 AI Timeline** (`2026-12-17`, `2026-12-19`, `2026-12-20`) including the non-OSI source-available **MITNC-1.0** (`the-shop/mitnc`, `LicenseRef-MITNC-1.0`) community response to Anthropic's Dec 18 safeguards update.
- **Held pending / unverified** — Kept **U.S. Senate `S. 6088` (*Export Controls Modernization Act*, 2026-12-20)** strictly pending (`govinfo.gov` IS/ES soft-404 `/error`; `congress.gov`, `banking.senate.gov`, and `cotton.senate.gov` HTTP 403), alongside **Claude Personal Finance privacy mode** (consumer UI toggle below add bar), **`hewel/greentty`** (1★ V2EX solo project), **Huawei Pangu Ascend operators** (secondary QbitAI without primary repo URL), **36kr QClaw/JVS Claw/Coze** roundups, **`LEXUGE/robotic`** (README `Removed`, no license), **`n8n` `v2` tag** (ambiguous vs `n8n@3.6.8`), **`Anil-matcha/open-skydive`**, **`nanogenomic/NERFAudit`**, **`TBoat` / `Bragi` / `agent-pr-bus`**, **Dify AI Native検定**, and previously held rumors/leads.

### 2026-12-20 — Daily refresh: NVIDIA Nemotron-Labs Cascade-3-30B-A3B, Prime Intellect INTELLECT-4, Perplexity Guardian 1 Decider, DwarfStar (`ds4`), Harness², AWS Agent Tokenomics Framework, LINE Yahoo `Agent i`, jcode, VoiceStudio, Anarlog, Knolo, UBTECH Thinker-RSI, PRs #174–#176 & Issue #177 Incorporated, OpenAI `openai/math` family 386, Microsoft Copilot GPT-6.3 Astra, Meta Muse Japan Voice & Stable Pins (en/zh/ja)

The catalogue grew from 1,698 to 1,714 entries in each language (+16 entries across foundation models, agent memory, tool & API integration, agent security, local LLM runtimes, LLM gateways/cost control, coding agents, physical AI, voice agents, personal agents, customer/sales/marketing agents, and AI research tools, plus 1 new Foundation Models subsection for **Prime Intellect**), alongside 13 updated entries and stable/prerelease pointers, 3 new/updated **2026 AI Timeline** rows (covering *Dean v. Google* via `mckoolsmith.com`, the DOJ/FTC reverse-acquihire HSR joint statement via `justice.gov`, EFF "Just the Links", Microsoft Copilot GPT-6.3 Astra, Cascade-3, INTELLECT-4, Meta Muse Japan Voice Mode, `openai/math` family 386, and Dec 19–20 tool releases), and trilingual changelogs. Stage 2 directly filled Scout C's Chinese ecosystem & GitHub PR/Issue coverage gaps, verified every candidate URL and license live, and incorporated all four open community submissions in strict EN/ZH-CN/JA lockstep with `⚠️ Unverified` and contributor credit: **Wonder AI** (PR **#174**, `@momilc`), **traxy** (PR **#175**, `@ben-windmill`), **ReMynd** (PR **#176**, `@uda-eth`), and **BullModel MCP** (Issue **#177**, `@BullModel`). Decision Desk / Scenario Guide / Compare / Anti-Picks were left untouched for the concurrent desk-audit pipeline.

**+Added**

- **Foundation models, security & cost control** — **NVIDIA Nemotron-Labs Cascade-3-30B-A3B** (`huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, `research.nvidia.com/labs/nemotron/nemotron-cascade-3/`, 2026-12-18 non-OSI `OpenMDW-1.1` open weights, ~30B/3B active, 1M context, vendor-reported benchmarks); **Prime Intellect INTELLECT-4** (`huggingface.co/PrimeIntellect/INTELLECT-4`, `primeintellect.ai/blog/intellect-4`, 2026-12-18 MIT open weights, 284B/13B active, 1M context, text-only, no Jinja template, vendor-reported benchmarks); **Perplexity Guardian 1 Decider (`guardian-1-decider`)** (`perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity`, `docs.perplexity.ai/docs/decisions/guardian`, 2026-12-16 GA proprietary single-pass cybersecurity decision API); **AWS Agent Tokenomics Framework** (`awslabs/agent-tokenomics-framework`, Apache-2.0 official AWS Labs reference implementation for Bedrock AgentCore & Strands Agents token cost governance).
- **Runtimes, coding, physical AI, voice, personal, memory & research** — **DwarfStar (`antirez/ds4`)** (MIT, 25K+ stars, local inference engine for DeepSeek V4/V4.1 Flash, Mistral 5 Nano/Flash, GLM 5.2/5.3, Qwen4-35B-A3B); **jcode** (`1jehuang/jcode`, MIT `v1.11.7`, 22K+ stars, Rust multi-agent coding harness); **UBTECH Thinker-RSI** (`arxiv.org/abs/2612.18668`, `thinkercosmos.ubtrobot.com/thinker-rsi`, 🇨🇳 2026-12-11/15 paper-only three-system dual-loop RSI humanoid harness); **VoiceStudio** (`debpalash/VoiceStudio`, AGPL-3.0 stable `v0.6.1` / `v0.6.2-beta.1`, 131K+ stars, local voice studio across 646 languages); **LINE Yahoo `Agent i`** (`lycorp.co.jp/ja/news/release/021041/`, 🇯🇵 Android Dec 7 / iOS Dec 16 Japan GA in LINE talk rooms); **Anarlog** (`fastrepl/anarlog`, MIT `desktop_v2.0.20`, 11K+ stars, local-first Rust/GPUI meeting notepad); **Knolo** (`HiveForensics-AI/knolo-core`, Apache-2.0 `knolo-python-5.6.0`, digest-pinned MCP Knowledge Images); **Harness²** (`google-research/harness2`, Apache-2.0, 30.7K+ stars, `arXiv:2610.14224`, with README caveats on disabled Codex sandbox & unrestricted network).
- **Community PR & Issue incorporations (`⚠️ Unverified`)** — **Wonder AI** (`wonderai.network/`, PR **#174** credited to `@momilc`, private-source binary `wonder-mcp` v0.4.0); **traxy** (`traxy.ai`, `traxy-ai/traxy-plugin`, PR **#175** credited to `@ben-windmill`, B2B GTM OAuth MCP & MIT skills repo); **ReMynd** (`remyndai.com`, `move37-com/remynd-mcp`, PR **#176** credited to `@uda-eth`, macOS/Windows photographic memory app + MIT local stdio MCP/CLI); **BullModel MCP** (`BullModel/bullmodel-mcp`, Issue **#177** credited to `@BullModel`, MIT zero-key stdio MCP server on npm & PyPI).

**~Changed**

- **Product, research & platform updates** — Updated **OpenAI `openai/math`** to the **2026-12-19** update (`history.md#december-19-2026`, 756 manuscripts / 381 families, `family 386` BSD-rank / Tate–Shafarevich manuscripts with explicit primary caveats: unrefereed, leading coefficient undetermined in general, partial Lean via `lean/docs/386.md`); updated **Microsoft Copilot Studio** (Dec 17 official rollout of OpenAI `GPT-6.3 Astra` across Copilot Cowork/Office/Studio & Frontier Chat); updated **Meta Muse** (Dec 18 Japan GA of Japanese Voice Mode & Muse Realtime Avatar via `about.fb.com/ja`); updated **Claude Code** (Dec 19 "Also shipped December 14–18" roundup); updated **2026 AI Timeline** with Dec 16–20 policy, model, release, and community milestones (keeping GitHub Copilot Gemini Helium on Dec 18).
- **Stable pins & held prerelease pointers** — Bumped **OpenCode** `v2.6.4` → **`v2.6.6`** (2026-12-20; experimental GUI plugins in Web & remote Desktop; building on `v2.6.5` Gemini Helium Google AI plan default), **Hermes Agent** `v1.0.7` → **`v1.0.8`** (2026-12-19/20; 416-PR rollup, curated notes deferred to `v1.1.0`, five Linux Desktop E2E shards auto-waived), **Qwen Code** `v0.30.6` → **`v0.30.9`** (2026-12-20; DingTalk OAuth 2.0, opt-in standby pool, Live Web Preview; warns to **skip `v0.30.8`** due to missing Managed JAR `#21542` & Managed DB reset `#21543`, noting `v0.30.9` fixes the 429 retry bug), **Pydantic AI** `v2.82.0` → **`v2.83.0`** (2026-12-19; `gemini-helium`, `gemini-decision-2`, `ClaudeAgentModel`, `Agent37Sandbox`, `Transcriber`, guardrail telemetry & compatibility notes; keeps `v2.80.0` security floor), **Ollama** `v0.40.24` → **`v0.40.25`** (2026-12-19; `muse-glimmer-1.5`, MLX Mistral 5 quantized trunk import, `llama.cpp` `b13494`), and **MiniMax OpenAgentCore** `v0.25.0` → **`v0.26.0`** (2026-12-19, both bullets; cites `v0.25.0...v0.26.0` compare commits for Feishu reply-card updates while noting install-only release body). Updated held prerelease pointers without replacing stable pins: **`llama.cpp`** `b13501` → **`b13551`** (stable stays `v1.1.1`), **OpenClaw** `v2026.12.18-beta.1` → **`v2026.12.18-beta.2`** (both bullets; stable stays `v2026.12.16`), and **LiveKit Agents** noting **`livekit-agents@2.0.0b3`** beta beside stable **`1.9.6`**.
- **Held pending / unverified** — Kept unconfirmed rumors and secondary/blocked leads out of the catalogue: `Grok 4.8`, `Kimi K3.2`, `GLM-5.5`, `Matilda Quokka 1`, FTC `$1B` COPPA figure (`ftc.gov` HTTP 404), FAA whistleblower report, LINE Yahoo `Agent i+` ¥480 pricing, Tencent WorkBuddy + `Qwen4-Max` specs (SPA shell without accessible official release URL), Kimi K3 consumer app retirement (live `kimi.com` & `platform.kimi.ai` docs still show retiring soon / `kimi-k3` active), Volcengine/StepFun/MiniMax Dec 19 price-diff rumors, `Subako` (`subako.ai`, pending third-party adoption evidence), `sickn33/agentic-awesome-skills` (pending awesome-list review), and V2EX solo tools (`l5mem`, `Nodicarta`).

### 2026-12-19 (Desk audit) — Gemini Helium everyday default, live voice models, Seedance 2.5 prices, Kimi K3.1 Pro, and compare-table corrections

**~Changed**

- **Scenario Guide** — The Google Gemini everyday default is **Gemini Helium** (`gemini-helium`) at $1.50 input and $7.50 output per 1M tokens. Hydrogen stays available, including as the Antigravity managed-agent default, and the upgrade path is Hydrogen to Helium ([choosing a model](https://aistudio.google.com/docs/choosing-a-model), [Helium](https://aistudio.google.com/docs/models/gemini-helium)). Real-time voice and the voice-agent scenario add **GPT-Live-1.2** (`v1/live/sessions`; active audio $0.05/min, active with video $0.07/min, standby $0.02/min) and **Gemini Live 1**, and keep GPT-Realtime-2.1, Gemini 4 Live, Gemini 3.1 Flash Live, Qwen3-ASR, and Kokoro ([GPT-Live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2), [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)). The Muse Spark 1.3 watch-out now says Muse Spark Open weights are released (816B total, 42B active, 1M context) and are not the Spark 1.3 API checkpoint ([open weights](https://research.meta.ai/blog/muse-spark-open)). Seedance 2.5 watch-outs cite the official Dreamina-Seedance-2.5 rates ($12.84 / $7.68 at 480p/720p and $14.04 / $8.4 at 1080p, without video then with video) and do not add a 2.6 price ([pricing](https://seed.bytedance.com/en/seedance-enterprise/api)). Chinese-language, 500K-context, and Chinese-market shortlists name **Kimi K3.1 Pro**. The K3 card's `new_version` is `moonshotai/Kimi-K3.1-Pro`, K3 weights stay on the hub, and the licence stays custom (`kimi-k3` / other) ([K3](https://huggingface.co/moonshotai/Kimi-K3), [K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)). The multi-agent OpenAI Agents SDK watch-out says the current stable release is v0.28.0 (2026-12-18) and keeps the v1.0.0-alpha.6 clause ([release](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)).
- **Stack Recipes** — The TypeScript Agent stack is `Mastra + Vercel AI SDK + Gemini Helium + Qdrant + Langfuse`. Best For names Helium as the current everyday tier at Hydrogen's $1.50/$7.50 price ([Helium](https://aistudio.google.com/docs/models/gemini-helium)). The OpenAI Realtime API recipe row is unchanged.
- **Compare** — The MCP licence cell is `MIT; new spec text Apache-2.0`; the 2026-07-28 status cell stays ([LICENSE](https://github.com/modelcontextprotocol/specification/blob/main/LICENSE)). Chrome DevTools MCP in Browser-Use Stacks is BSD-3-Clause ([LICENSE](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE)). Agenta's purpose is an agent workspace for a team; MIT core and the evaluation and prompt-management checkmarks stay ([README](https://github.com/Agenta-AI/agenta)). Local-deployment parameters: Mistral Small 4 is `119B / 6.5B active` ([card](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)); Qwen4-35B-A3B is `57B (35B MoE + 20B n-gram + 2B MTP) / 3B active` ([card](https://huggingface.co/Qwen/Qwen4-35B-A3B)); Qwen3.8-Flash-Next is `125B / 6B active + 51B n-gram + 4B MTP` and its modality is text, image, and video ([card](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)); Qwen3.6-35B-A3B modality adds video ([card](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)). LLM Guard's status is `⚠️ archived 2026-07-09` from GitHub `archivedAt`, and the licence stays MIT ([repo](https://github.com/protectai/llm-guard)). The PyRIT compare link is [microsoft/PyRIT](https://github.com/microsoft/PyRIT).
- **Left unchanged** — Midjourney's changelog and docs did not render (private wall or HTTP 403), NTT's tsuzumi 2 release URL returned an empty body, Ada returned HTTP 403, and the cited Baidu Wenxin AgentBuilder page did not contain the shutdown sentence. Catalogue list bullets, the timeline, and older changelog paragraphs were not edited.

### 2026-12-19 (AM) — Morning refresh: Meta Muse Glimmer 1.5, Anthropic Rattle & Pretraining Safeguards, OpenAI Human Oversight / Intelligent UI / Marketing / Skydive Windows / Intel Mac Notice, MCP Swift SDK Tier 1 & Python SDK v2.4.0, Irregular Cyber Eval, InfoQ MCP Privacy Runbook, GitLab Orbit GA, GitHub Apps OIDC Preview, Poki, MiniMax OpenAgentCore, chonk.cpp, Baidu ERNIE-5.5-Flash-Base, Tencent Hy4 flash, SenseNova Loop-9B, Ant Ling-3.2-air, Sage S2.1 Flash, Vidu S3, Kling Image 4.0, Bilibili IndexTTS 2.5, LynnReal-Hand, MLExpert, RoboCoEvo, Google GNM, Cinetic, PR #173 Declined & Stable Pins (en/zh/ja)

The catalogue grew from 1,666 to 1,698 entries in each language (+32 entries across foundation models, multimodal AI, agent protocols, agent security, local LLM runtimes, agent RL, world models, browser agents, voice agents, mobile agents, enterprise platforms, hosting runtimes, customer/marketing agents, DevOps/SecOps, life sciences, AI research tools, and the Chinese ecosystem), alongside 15 updated entries, surgical **Muse Glimmer 1.5** Scenario Guide updates, 3 new/updated **2026 AI Timeline** rows (including Character.AI's 48-state AG bankruptcy privacy settlement, Neel Nanda's DeepMind resignation / METR move, and Shanghai AI Lab's order-optimal matrix-completion proof `arXiv:2612.05894`), and trilingual changelogs. All four Stage 1 scouts succeeded; Stage 2 directly re-verified every conflict, license file, and primary URL — confirming **Anthropic safeguards** publication date as `2026-12-18` (resolving Scout B's Dec 19 HN date), **MCP Swift SDK Tier 1** (`1.0.0`, `2026-12-17`, SEP-2575), **Alibaba `qwen4-max-preview`** retirement / auto-routing to `qwen4-max` (`2026-12-07` Model Studio docs), all three **Claude browser-task controls** changelogs, exact non-OSI license texts for **Tencent Hy4 flash** (`Tencent Hy License v1.0`, MaaS >$50M rev / >100M MAU), **Baidu ERNIE-5.5-Flash-Base** (`v1.0`, Nov 5), **Vidu S3** (`Vidu S3 Community Model License Agreement`, excluding EU/UK/US/KR + >$1M rev threshold), **LynnReal-Hand** (`MiniMax H3 Community License Agreement`, excluding EU/UK/US/KR), **IndexTTS 2.5** (`bilibili Model Use License Agreement`, >100M MAU / >RMB 1B rev), **Sage S2.1 Flash** (MIT declared in English README; broken `Atria-Dawn` link in CN README & missing standalone `LICENSE` / HF YAML tag), and **MLExpert** (Apache-2.0 on HF; no top-level GitHub `LICENSE`). Politely declined and closed open PR **#173** (*Autotouch AI*, `nicolonic`) under `CONTRIBUTING.md`'s parallel multi-list blast rule (145 PRs across 99+ repos, `botman9` commit identity, EN-only diff, 0★ docs-only MCP repo); live checks confirmed **0 open PRs and 0 open Issues**.

**+Added**

- **Foundation models, multimodal, voice, world models & science** — **OpenAI Intelligent UI in ChatGPT** (`openai.com/index/how-we-built-intelligent-ui/`, 2026-12-18 proprietary dynamic ChatGPT UI compiler & sandboxed JS runtime); **Baidu ERNIE-5.5-Flash-Base (文心 5.5 Flash Base)** (`ernie.baidu.com/zh/release/ernie-5-5-flash-base/`, `huggingface.co/baidu/ERNIE-5.5-Flash-Base`, 🇨🇳 2026-11-05 pretraining-end 280B/14B-active MoE Base weights under non-OSI `ERNIE 5.5 Flash Base Model License Agreement v1.0`); **Tencent Hy4 flash** (`huggingface.co/tencent/Hy4-flash`, `hy.tencent.com/research/hy4-flash`, `fireworks.ai/blog/hy4-flash-on-fireworks`, 🇨🇳 2026-11-16/18 224B incl. 64B Engram / 12B active, 1M context, non-OSI `Tencent Hy License v1.0` & Fireworks serverless with SII caveats); **SenseTime SenseNova Loop-9B** (`sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435`, `huggingface.co/sensenova/SenseNova-Loop-9B`, `OpenSenseNova/SenseNova-Loop`, 🇨🇳 2026-11-17 Apache-2.0 ~9B looped multimodal Transformer, 512K context); **Ant Digital Ling-3.2-air** (`huggingface.co/inclusionAI/Ling-3.2-air`, 🇨🇳 2026-11-23 / 12-07 MIT 124B/5.5B-active native-multimodal MoE); **Kuaishou Kling Image 4.0** (`kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise`, 🇨🇳 2026-11-17/18 proprietary native 8K image model); **Shengshu Vidu S3** (`shengshu-ai/Vidu-S3`, `huggingface.co/GensPI/Vidu-S3`, `arXiv:2612.05429`, 🇨🇳 2026-12-06/07 real-time 1080p Avatar/Editing open weights under non-OSI `Vidu S3 Community Model License Agreement` excluding EU/UK/US/KR + >$1M revenue); **Google GNM** (`google.github.io/GNM/`, `google/GNM`, Apache-2.0, 2.2K+ stars, 3D parametric human head & perception stack); **Cinetic** (`Leonxlnx/cinetic`, MIT, 4.4K+ stars, v3 motion-design Agent Skill & Codex/Claude Code plugin); **LynnReal-Hand** (`LynnReal-AI/LynnReal`, `arXiv:2611.21479`, 🇨🇳 2026-11-16/17 33B hand-controlled video world model under non-OSI `MiniMax H3 Community License Agreement` excluding EU/UK/US/KR); **Bilibili IndexTTS 2.5** (`index-tts/index-tts`, `v2.5.0`, `arXiv:2601.03888`, 🇨🇳 25.6K+ stars, non-OSI `bilibili Model Use License Agreement`); **Shanghai AI Lab Sage S2.1 Flash** (`huggingface.co/internlm/Sage-S2.1-Flash`, `arXiv:2611.21072`, 🇨🇳 321.3B BF16 `glm5_next` + `Sage-SciPerception` 10+ scientific modalities; MIT per English README, no standalone `LICENSE` or HF YAML tag).
- **Protocols, security, runtimes, agents, platforms & research** — **MCP Swift SDK** (`modelcontextprotocol/swift-sdk` `1.0.0`, `blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/`, 2026-12-17 Tier 1 with 2026-07-28 spec & SEP-2575); **Anthropic — *Expanding our safeguards on AI research*** (`anthropic.com/news/expanding-safeguards-ai-research`, 2026-12-18 RSP update blocking LLM pretraining research starting with next Opus); **Irregular — *The State of Offensive Cyber Capabilities of AI Models*** (`irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models`, 2026-12-18 9-model open-weight eval + Dec 15 `$200M` Series B); **InfoQ — *Building Privacy-Aware MCP Servers: An Engineering Runbook*** (`infoq.com/articles/privacy-aware-mcp-servers-runbook/`, 2026-12-16); **`chonk.cpp`** (`V3sr/chonk.cpp`, ⚠️ **Unverified**, MIT `v1.2.0`, 147★, CUDA MoE VRAM caching for `llama.cpp`, author-reported speed & shell-pipe install caveats); **RoboCoEvo** (`arXiv:2611.19081`, 🇨🇳 CC BY 4.0 paper-only Huawei Noah's Ark + U of T VLA co-evolution); **Claude Browser-Task Controls** (`claude.com/changelog/saved-logins-for-browser-tasks`, `secure-form-pins-and-api-keys`, `claude-finds-verification-codes`, 2026-12-18); **Poki** (`JosssphZhou/poki`, `poki.bot`, AGPL-3.0 `app-0.5.5`, 2.8K+ stars, Dec 18 iPhone agent app); **GitLab Orbit** (`about.gitlab.com/blog/gitlab-orbit-ga/`, 2026-10-29 GA SDLC context graph); **MiniMax OpenAgentCore** (`MiniMax-AI/OpenAgentCore`, 🇨🇳 MIT `v0.25.0`, 376★, Go Managed Agents runtime with 25 sub-agents & `fallback_model`, also cross-referenced in Chinese Ecosystem alongside SenseNova Loop-9B, Hy4 flash, and ERNIE-5.5-Flash-Base); **ChatGPT for Marketing** (`openai.com/index/market-beyond-your-means/`, 2026-12-18); **GitHub Apps Workload Federation for Actions** (`blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/`, 2026-12-18 Public Preview); **Anthropic Rattle** (`anthropics/rattle`, 2026-12-17 Apache-2.0, ~14K★, explicitly unmaintained & unaudited research preview); **OpenAI — *Staying in the loop*** (`openai.com/index/human-oversight-of-ai-research/`, 2026-12-18); **Anthropic — *The political economy of multi-agent governance*** (`anthropic.com/research/multi-agent-governance`, 2026-12-09); **MLExpert** (`huggingface.co/InternScience/MLExpert`, `arXiv:2610.22344`, 🇨🇳 Apache-2.0 on HF, 35B MoE ML-engineering agent).

**~Changed**

- **Model, platform & support updates** — Upgraded **Meta Muse Glimmer 30B** → **Muse Glimmer 1.5 (30B)** (`huggingface.co/meta-models/Muse-Glimmer-1.5-30B`, ~29.6B dense, 1M+ context, Apache-2.0, prerelease-only `muse-inference` `v0.1.0rc6`, Meta-reported AA v5.0.2 = 34; also updated Scenario Guide workstation pick while keeping Aug 10 Glimmer 1.0 Timeline row); updated **Alibaba Qwen4-Max** (`qwen4-max-preview` retired / auto-routed to `qwen4-max`, docs updated 2026-12-07); updated **OpenAI Skydive** (Windows GA Dec 18 + holiday promo until `2027-01-02 10:00 PT`); updated **Codex CLI** (scheduled **2027-01-15** end of official Intel Mac support for ChatGPT desktop, Codex CLI/`codex exec`, and Codex IDE extension — not a breaking shutdown; held alpha pointer updated to `rust-v0.180.0-alpha.8`, stable stays `rust-v0.179.0`); updated **Claude Code** (Dec 18 Self-hosted Agent Proxy Beta for Team/Enterprise with Claude Tag & data-boundary caveats); updated **Skills over MCP (Anthropic)** (Dec 18 Messages API MCP tool images Beta, header `mcp-client-2026-11-21`); updated **Meta Muse** (free `Muse from Meta` Windows app GA on Microsoft Store); updated **2026 AI Timeline** with Dec 17–19 milestones (incl. Character.AI 48-state AG settlement, Neel Nanda DeepMind resignation / METR move, and Shanghai AI Lab `arXiv:2612.05894` matrix-completion proof).
- **Stable version pins (`prerelease=false` only)** — Bumped **OpenClaw** `v2026.12.15` → **`v2026.12.16`** (2026-12-19, both bullets; keeping `extended-stable v2026.11.33` & held `v2026.12.18-beta.1`), **LiteLLM** `v1.114.1` → **`v1.114.2`** (2026-12-19; experimental opt-in flags & `/customer/new` 422 fix; holding `v1.115.0-rc.2` / `v1.116.0-dev.1`), **CrewAI** `1.15.53` → **`1.15.54`** (2026-12-19, all 3 bullets), **MCP Python SDK** `v2.3.0` → **`v2.4.0`** (2026-12-18; OAuth client, Skills Beta SEP-2640, SEP-3371, Python 3.15, drops Python 3.10), **Agno** `v3.3.4` → **`v3.3.5`** (2026-12-18; Decision Models & AgentOS MCP tasks/elicitation), **Deep Agents CLI** `deepagents-code==0.2.25` → **`deepagents-code==0.2.27`** (2026-12-17; keeping `deepagents==0.7.53`), and **`hi harness`** `v1.1.2` → **`v1.2.0`** (2026-12-15; multi-device Web/Android APK/Windows self-signed test build & proactive follow-ups); added unpromoted prerelease build pointer **`b13501`** on **`llama.cpp`** (stable stays `v1.1.1`).
- **PR resolution & held pending** — Politely declined and closed PR **#173** (*Autotouch AI*). Held below-gate, blocked, or unverified leads: `HaroMemory` (7★), `dropshelf` (104★, thin adoption), `HOP 3.0` (34★), `GLM-Image` (Jan 2026 old omission), 书生·端砚 (`discovery.intern-ai.org.cn` JS shell only), U.S. BIS `FR Doc. 2026-26009` (`unblock.federalregister.gov`), Physical Intelligence `π₁` (429), Fujitsu Kozuchi (429), Cursor/Grok Build Android (secondary only), ChatGPT Classic retirement & OpenAI Prism (unread primaries), Doubao 1.8 conflict, DexRUA/Luban (media only), Blackbox / Cuddle-1 / FerrisLM / Fredrin / OCR Arena / Wakeshift, and rumors (`Grok 4.8`, `Kimi K3.2`, `GLM-5.5`).

### 2026-12-18 (PM) — Evening refresh: Google Gemini Helium GA, OpenAI GPT-Live-1.2 & Quip, Japan METI/NEDO Noetra, EmbeddingGemma for Biomedicine, Hugging Face SmolSwarm-9B, StepAudio 3 GA, MiniMax Finance Last Exam v1.0, Robot Daily Exam, T3 Code, Nuwax Agent OS, aoci-code, Nex N3-266B-Base, AgentRun, AA Index v5.1, 4-State AG Federal Lawsuit, Copilot Kimi K3 / MAI-Code-1.1-Flash Confirmed Retirements, Gemini TTS 2027-01-30 Extension, Claude Auto Mode 2027-02-16 Notice & 16 Stable CLI/SDK/Framework Pins (en/zh/ja)

The catalogue grew from 1,653 to 1,666 entries in each language (+13 entries across foundation models, agent memory, fine-tuning/agent RL, coding agents, benchmarks, voice agents, hosting runtimes, life-science agents, and the Chinese ecosystem, plus 2 new Foundation Models subsections for **Noetra (METI / NEDO FRONTia)** and **Shanghai Innovation Institute (SII)** and 1 new Compare row for **Gemini Helium**), alongside 25+ updated entries, confirmed retirements, status clarifications, stable version pins, updated **2026 AI Timeline** rows (including the Dec 16 bipartisan four-state AG federal lawsuit via `nmdoj.gov` and Dec 17 Google.org & DeepMind Research Activation Fund), and trilingual changelogs. All four Stage 1 scouts succeeded; Stage 2 directly re-verified every primary source, resolved the **Gemini Helium** output-limit wording (`65,536`-token default per request / single-segment limit in AI Studio and Gemini platform docs vs `128K` default synchronous output in the DeepMind model card; up to 1M via background long decode) and availability boundary (AI Studio Free/Paid, Gemini app, Workspace, Antigravity, GitHub Copilot GA, and verified enterprise customers in select regions on Gemini platform), confirmed **GPT-Live-1.2 Quip** directly on OpenAI's English launch post, confirmed **Kimi K3** and **MAI-Code-1.1-Flash** moved into the Retired table on `docs.github.com/en/copilot/reference/ai-models/supported-models` alongside GitHub's Dec 18 changelog, verified live `kimi.com/code/docs/kimi-code/models.html` and `platform.kimi.ai/docs/models.md` still listing `k3`/`k3-256k` as retiring soon and `kimi-k3` as active at 2026-12-18 PM UTC, and caught freshly published **`claude-agent-sdk-python` `v0.2.200`** (2026-12-18 21:18 UTC). Fresh `gh` checks confirmed **0 open PRs and 0 open Issues**.

**+Added**

- **Foundation models, voice, RL & life-science models** — **Google DeepMind Gemini Helium (`gemini-helium`)** (`blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/`, `aistudio.google.com/docs/models/gemini-helium`, `deepmind.google/models/model-cards/gemini-helium/`, `docs.cloud.google.com/gemini/platform/models/gemini/helium`, 2026-12-18 GA proprietary API succeeding `gemini-4-hydrogen` at `$1.50/$7.50` per 1M standard, `$0.075` implicit cache read / no explicit cache, Batch/Flex `$0.75/$3.75`, Priority `$2.70/$13.50`, 1M unified context with `65,536`-token default per-request/single-segment limit vs model-card `128K` default synchronous output, 5 thinking levels `minimal`–`xhigh`, no Live API / image or audio gen; also added to Compare table); **OpenAI GPT-Live-1.2 & GPT-Live-1.2 Quip** (`openai.com/index/introducing-gpt-live-1-2/`, `developers.openai.com/api/docs/changelog`, 2026-12-18 GA proprietary full-duplex video + audio voice model on `v1/live/sessions` WebRTC with 10 new built-in API voices & ChatGPT Plus/Pro/Business/Enterprise default + `Quip` as Free/Go ChatGPT default); **Noetra (`Noetra-110B` & `Noetra-226B-A20B`)** (`noetra.co.jp/news/press/20261218_01/`, `frontia-ai.go.jp/`, 🇯🇵 2026-12-18 METI/NEDO FRONTia LLM deliverables under application-gated, non-commercial license for Japan-domestic organizations only — NOT OSI open-source, individuals and overseas orgs excluded); **Shanghai Innovation Institute Nex N3-266B-Base** (`huggingface.co/nex-agi/Nex-N3-266B-Base`, `arxiv.org/abs/2612.19608`, `sii-nex/Nex-N3-266B-Base`, 🇨🇳 2026-12-08 Apache-2.0 HF weights for 266B/13B-active 1M-context MoE base suite + 500B+ pretraining data & Tiny-SFT; GitHub repo declares no top-level `LICENSE`); **Google DeepMind EmbeddingGemma for Biomedicine (`google/embeddinggemma-biomed`)** (`blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/`, `huggingface.co/google/embeddinggemma-biomed`, `Google-Health/embeddinggemma-biomed`, 2026-12-17 ~740M auto-gated open weights under non-OSI HAI-DEF terms); **StepFun StepAudio 3 Series** (`platform.stepfun.com/docs/zh/announcements/stepaudio-3-release`, `platform.stepfun.com/docs/zh/guides/models/audio`, 🇨🇳 2026-12-18 GA proprietary hosted API for `stepaudio-3-realtime`/`-chat`/`-gen`/`-music`, preview IDs expire 2026-12-31, plus updated `-tts` & `-asr`); **Hugging Face SmolSwarm-9B** (`huggingface.co/HuggingFaceSwarms/SmolSwarm-9B`, `huggingface.co/blog/smolswarm`, 2026-12-17 Apache-2.0 9.4B multi-agent SFT model on `Qwen/Qwen3.5-9B`, noting math-only published eval, preliminary RL, and early Hub adoption).
- **Coding control planes, agent memory, runtimes, platforms & benchmarks** — **T3 Code** (`pingdotgg/t3code`, `t3.codes`, MIT, 104K+ stars, stable `v0.1.16` 2026-12-12 + nightlies through 2026-12-18, open-source desktop/web/mobile control plane for local coding agents); **aoci-code** (`aoci-spec/aoci-code`, `aoci.ai`, `v0.2.0` 2026-12-13, 3.3K+ stars, Go local 9-tool MCP server + CLI for Git-versioned codebase/DB maps under **FSL-1.1-MIT** non-OSI source-available converting to MIT after 2 years); **AgentRun** (`Parcha-ai/agentrun`, `agentrun.ai`, Apache-2.0, 1.4K+ stars, beta-only `v0.1.0-beta.*` prereleases on GitHub, durable-execution and control-plane layer on existing agent harnesses); **Nuwax Agent OS** (`nuwax-ai/nuwax`, `gitee.com/nuwax/nuwax`, 🇨🇳 Apache-2.0 `v3.3.0` 2026-12-16, 930★ GitHub + Gitee GVP, Docker Compose self-hosting on Linux/macOS with Windows coming soon); **MiniMax Research Finance Last Exam (FLE) v1.0** (`minimax.io/blog/finance-last-exam`, `arxiv.org/abs/2612.10511`, `financelastexam.ai`, `MiniMax-AI/Finance-Last-Exam`, 🇨🇳 MIT 10 public Harbor tasks while full 28-task suite stays controlled private; vendor-run with 3-family external jury; M4 row internal preview); **Robot Daily Exam (RDE)** (`arxiv.org/abs/2612.15352`, `robot-daily-exam.com`, `tapeo-ai/robot-daily-exam`, 🇨🇳 ⚠️ **Unverified** early 8★ MIT repo with CC BY-NC-SA 4.0 non-commercial third-party/GRScenes assets).

**~Changed**

- **Confirmed retirements, extensions, benchmarks & platform updates** — Updated **GitHub Copilot**, **Kimi K3**, **MAI-Code-1.1-Flash**, and the **2026 AI Timeline** to confirmed past-tense **2026-12-18** Copilot retirements (`Kimi K3` → `Kimi K3.1 Pro`, `MAI-Code-1.1-Flash` → `MAI Code 2 Flash`, confirmed on `blog.github.com` and Retired table on `docs.github.com`), plus Dec 16–18 Copilot additions (**Gemini Helium GA**, **GitHub Mobile standalone policy GA**, **MCP Apps public preview**, GitHub MCP `list_code_quality_findings`, and **AI Scan PQC migration alerts public preview**); updated **Kimi K3** / **Kimi Code CLI** wording to note the scheduled 2026-12-18 20:00 UTC+8 Kimi Code Plan cutoff passed while primary Moonshot docs still listed `k3`/`k3-256k` as retiring soon and `kimi-k3` as active at PM UTC (HF weights unaffected); updated **Gemini 4 Hydrogen** (succeeded by Helium Dec 18, remains active) and **Gemini 3.8 Flash TTS / Flash-Lite TTS** (preview TTS shutdown extended from Dec 18 to **2027-01-30** on live `aistudio.google.com/docs/deprecations`); updated **StepFun Step 5 Preview** (`step-5-preview` retired from Step Plan on 2026-12-18 12:00 Beijing while pay-as-you-go API & open weights stay unaffected; `step-router-v1` scheduled Dec 22); updated **Artificial Analysis Intelligence Index** `v5.0.2` → **`v5.1`** (`FrontierPhysics` replacing `CritPt v2 Hard Subset`, `AutomationBench-AA 1.5`, `GDP.pdf v1.1`, `Terminal-Bench-Science 0.1`); updated **Google Workspace Gemini Agent & Minis** and **Google Chat API** (Dec 18 Gemini Helium rollout & dedicated Google Chat Agents section), **Claude Code** & **Skills over MCP** (MCP server skills GA in CLI `v2.1.353`; 2027-02-16 auto mode server-side safety cutover notice with minimum version floors), **Claude Plugins API** (Dec 18 Enterprise Project tags GA), **Step Code** (docs CLI `v0.2.1`, GitHub still untagged), **MiniMax Code** (docs CLI `0.8.8` & Desktop `v3.1.27` vs GitHub tag `v0.8.5`), **GuaDa AI** (`v1.0.12` → `v1.0.17`), and **2026 AI Timeline** (adding Dec 16 four-state AG federal lawsuit via `nmdoj.gov` and Dec 17 Google.org & DeepMind Research Activation Fund).
- **Stable CLI / SDK / framework version pins (2026-12-18, `prerelease=false` only)** — Bumped **Claude Code** `v2.1.352` → **`v2.1.353`**, **Claude Agent SDK** TypeScript `v0.3.352` → **`v0.3.353`** & Python `v0.2.199` → **`v0.2.200`**, **GitHub Copilot CLI** `v1.0.128` → **`v1.0.129`**, **Microsoft Copilot SDK** `v2.0.15` → **`v2.0.16`**, **OpenHands** `v1.55.0` → **`v1.57.0`** (incl. `v1.56.0` per-run budgets), **OpenCode** Coding Agents bullet `v2.6.3` → **`v2.6.4`** (aligning with Scenario Guide/Compare), **LangGraph** `1.3.4` → **`1.3.5`** & `prebuilt==1.2.0` (also reflected in **Deep Agents**, keeping `checkpoint==4.4.1`), **CrewAI** `1.15.52` → **`1.15.53`**, **AG2** `v1.4.3` → **`v1.4.4`** (breaking `ag2[monty]` extra removal), **Mastra** `@mastra/core@1.90.0` → **`@mastra/core@1.91.0`**, **OpenAI Agents SDK** `v0.27.0` → **`v0.28.0`** (keeping `v1.0.0-alpha.7` unpromoted), **Microsoft Agent Framework** Python `1.28.0` → **`1.29.0`**, **LiveKit Agents** `1.9.5` → **`1.9.6`** (`gemini-helium` & `gpt-6.3-astra`), **Vercel AI SDK 7** `ai@7.1.14` → **`ai@7.1.15`**, and **n8n** `n8n@3.6.7` → **`n8n@3.6.8`** (keeping `n8n@3.7.4` unpromoted).
- **Held pending / unpromoted** — Kept all prereleases unpromoted (`Codex rust-v0.180.0-alpha.7`, `LiteLLM v1.115.0-rc.2` / `v1.116.0-dev.1`, `OpenClaw v2026.12.18-beta.1`, `Hermes canary`, `Gemini CLI preview/nightly`, `Kimi Code canary`, `OpenAI Agents SDK v1.0.0-alpha.7`, `n8n@3.7.4`, `llama.cpp b13467`). Held below-gate, blocked, or unverified leads: `ARC-AGI-3D` (`Tulirous/ARC-AGI-3D`, 4★), `V3sr/chonk.cpp` (10★), AgentRun unconfirmed X computer-tools post (404 blog path), Kimi Code Plan completion (docs still future tense), Physical Intelligence `π₁` (HTTP 429), Fujitsu Kozuchi PHOTON (HTTP 404), South Korea sovereign AI export push (Reuters 401, no MSIT primary), Product Hunt 2026-12-18 mirrors (HTTP 403), and unconfirmed model rumors (`Grok 4.8`, `Kimi Flash`, `GLM-5.5`).

### 2026-12-18 (Desk audit) — OpenCode v2.6.4, Agenta workspace, Qwen3-TTS modes, compare licences and hosting names

**~Changed**

- **Scenario Guide** — The three OpenCode bullets now point at [v2.6.4](https://github.com/anomalyco/opencode/releases/tag/v2.6.4) (published 2026-12-18). The local bullet moves from v2.6.3 (2026-12-17) to v2.6.4 (2026-12-18); the Rune rewrite and `plugin.use` sentences stay ([release](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)). The three Evaluation & Monitoring Agenta bullets now describe an open-source team workspace that keeps a trace and a cost record, because the README no longer describes a prompt playground or eval runs ([README](https://github.com/agenta-ai/agenta)). The Personal & Productivity Qwen3-TTS watch-out now says voice design is the separate VoiceDesign checkpoint and that this CustomVoice checkpoint does both streaming and non-streaming ([model card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)).
- **Compare** — Wren AI's licence cell is Apache-2.0 for core, sdk, skills, examples, and root, with docs under CC BY 4.0 and AGPL-3.0 text reserved for future modules ([LICENSE](https://github.com/Canner/WrenAI/blob/main/LICENSE)). LobeChat is the LobeHub Community License, which requires a commercial licence to distribute a derivative ([LICENSE](https://github.com/lobehub/lobe-chat/blob/master/LICENSE)). Gemini 3.8 Flash context is 1M because the model page states 1,048,576 input tokens; max output stays 64K and the intro price stays through 2026-12-31 ([model page](https://aistudio.google.com/docs/models/gemini-3.8-flash)). FLUX 3.1 access drops open weights and stays API, because the docs describe an API and do not publish a weight download; the Pro / Dev / Klein licence cell stays ([overview](https://docs.bfl.ai/flux_3_1/flux31_image_overview), [blog](https://bfl.ai/blog/flux-3-1)). The video row is Kling 4.5 Preview for subscribers, 45s, with the full 4.5 release not yet out ([preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)). LangGraph Platform is LangSmith Agent Server, with horizontal scaling and managed cloud, hybrid, or self-host deployment ([overview](https://docs.langchain.com/langsmith/deploy-overview)). Devin's models cell names OpenAI, Claude, Gemini, and SpaceXAI, and the price cell is Free $0, Pro $20/month, Max $200/month, and Teams $80/month flat ([pricing](https://devin.ai/pricing)). Groq's dedicated-GPU cell is bare metal, including NVIDIA Groq 3 LPX and Vera Rubin ([home](https://groq.com/)). The Ollama mobile-client row is removed; official installs are macOS, Linux, and Windows ([download](https://ollama.com/download)). Azure AI Foundry Agent Service is renamed Microsoft Foundry Agent Service ([overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)). Vertex AI Agent Engine is renamed Gemini platform Agent Runtime, and model access is Gemini ([scale](https://docs.cloud.google.com/gemini/platform/scale)).
- **Anti-Picks** — The gpt-5 family and o3 / o3-pro Why cells now say those IDs shut down on 2026-12-11 and sit under Past deprecations. o4-mini shut down on 2026-10-23 and the listed replacement is gpt-5.6-terra ([deprecations](https://developers.openai.com/api/docs/deprecations)). Gemini 3.8 Flash was deprecated across most Copilot experiences on 2026-12-14, and the post suggests Hydrogen ([changelog](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)). The Sora Use Instead cell names Kling 4.5 Preview with the subscriber-preview caveat; the Sora shutdown dates stay. Vanna stays archived on 2026-03-29, the open-issue count on 2026-12-18 is 226, and asksql stays the continuation ([issues](https://github.com/vanna-ai/vanna/issues), [asksql](https://pypi.org/project/asksql/)).
- **Left unchanged** — Midjourney's version page did not load, Gemini Spark was not renamed, Cursor's pricing page was not used, and Seedance 2.5 was not renamed.

### 2026-12-18 (AM) — Morning refresh: Xiaomi MiMo-V2.6 & MiMoCode, Claude Sheets / Whiteboards / Motion / Data Certified Queries, Inkling Interaction, Perplexity for Engineering, Relic-Y2K-20B-Chat, Microsoft Agensh, MS-Agent, InternLM Sage-Evolve-35B, Tencent LIVoice-Simul-4B, METR Monitorability Study, Japan AISI Safety Guide v1.20, AA Index v5.0.2 & ATLAS-Finance-AA, WorldAtlas, MARBLE, QueryPie AI Gateway, SuperNori, Google Cloud Agentic Architect, Kyboro (PR #172), MCP/ADK/LiteLLM security pins & Copilot Kimi K3 / OpenAI fine-tuning corrections (en/zh/ja)

The catalogue grew from 1,619 to 1,653 entries in each language (+34 entries across foundation models, multimodal AI, frameworks, agent IDEs, agent security, local LLM runtimes, LLM gateways, agent RL, document AI, coding agents, physical AI, benchmarks, computer use, voice agents, personal agents, data/analytics agents, AI research tools and learning resources, plus 2 new Foundation Models subsections for **Xiaomi (MiMo)** and **General Reasoning**), alongside 25+ updated entries, security/stable version pins, 2 critical factual corrections (**GitHub Copilot Dec 14 5-model retirement / Kimi K3 timing** and **OpenAI Dec 15 self-serve fine-tuning shutdown past tense**), updated **2026 AI Timeline** rows (including *Newsweek LLC v. OpenAI* via `cohenmilstein.com`) and trilingual changelogs. All four Stage 1 scouts succeeded; Stage 2 re-verified candidate URLs with `check_links.py` logic, confirmed exact GHSA IDs on `modelcontextprotocol/servers` `v2.9.0`, inspected `EvoInf-EvoInfer` and `web-casa/divemakeup` `LICENSE` files directly, confirmed `cursor.com/changelog` (latest Dec 7) and `docs.x.ai/developers/models` (`grok-4.7` flagship, no Grok 4.8), added Ai2's Dec 17 Molmo 3 vLLM plugin blog, and confirmed `Seedance 2.6` / `Seed3D 3.0` / `Doubao-Seed-2.2-Turbo` were already catalogued. Manually incorporated open PR **#172** (**Kyboro**, credited to `@kyboro`) in strict EN/ZH-CN/JA lockstep with `⚠️ Unverified` and strictly site-verified factual framing; live GitHub re-check confirmed 0 open Issues.

**+Added**

- **Foundation models, multimodal, voice & agent RL** — **Xiaomi MiMo-V2.6 (Pro / Flash / Pro-UltraSpeed)** (`mimo.xiaomi.com/mimo-v2-6/article`, `huggingface.co/XiaomiMiMo`, 🇨🇳 2026-09-22 MIT open-weight omnimodal series: Pro-RL ~1.02T, Flash-RL ~310.8B, hosted `Pro-UltraSpeed`; 1M context); **Relic-Y2K-20B-Chat** (`gr.inc/releases/relic`, `huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat`, 2026-12-17 Apache-2.0 ~20.36B point-in-time chat model pretrained strictly on pre-2000 data); **Claude Motion** (`claude.com/changelog/claude-motion-is-now-generally-available`, 2026-12-17 GA proprietary motion-graphics & visual-animation capability on Team/Enterprise only); **Inkling Interaction** (`thinkingmachines.ai/news/inkling-interaction/`, 2026-12-17 Thinking Machines Lab limited public preview of ~410B-total/~11.6B-active real-time interactive voice/multimodal model, no open weights); **Tencent LIVoice-Simul-4B** (`huggingface.co/tencent/LIVoice-Simul-4B`, 🇨🇳 2026-12-16 Apache-2.0 auto-gated 0.6B/4B streaming simultaneous speech translation, `arXiv:2612.26159`); **InternLM Sage-Evolve-35B (Sage Evolve 1.0)** (`huggingface.co/internlm/Sage-Evolve-35B`, 🇨🇳 2026-12-15 MIT 35B MoE [3B active] dual-loop self-evolving post-training framework & model, `arXiv:2612.24800`, 14.8K+ HF downloads); **AgentTool RL** (`arxiv.org/abs/2612.27998`, 2026-12-17 RL post-training method for medical QA treating parametric recall as an on-demand tool); **Fi-1-Preview (FEAGINE 擎羽科技)** (`feagine.com/api-access`, 🇨🇳 ⚠️ **Unverified** proprietary 36B physical VLM via application-gated API, no open weights).
- **Frameworks, IDEs, gateways, runtimes, document/data & coding agents** — **Microsoft Agensh** (`microsoft/Agensh`, MIT `v1.5`, 2026-12-15, 1.3K+ stars, self-organized multi-agent harness scaling to 1,024 agents, `arXiv:2609.26781`); **MS-Agent (ModelScope)** (`modelscope/ms-agent`, 🇨🇳 Apache-2.0 `v1.7.0`, 4.4K+ stars, modular agent & multi-agent workflow framework); **Claude Whiteboards** (`claude.com/changelog/claude-whiteboards-is-now-generally-available`, 2026-12-17 GA collaborative visual whiteboard canvas); **Claude Sheets** (`claude.com/changelog/claude-sheets-is-generally-available`, 2026-12-17 GA native spreadsheet capability inside Claude); **Claude Data — Certified Queries & Live Sharing** (`claude.com/changelog/claude-data-certified-queries-live-sharing-ga`, 2026-12-17 GA governed data-analytics capabilities inside Claude Data); **QueryPie AI Gateway (MCP Gateway)** (`querypie.com/en/aip/mcp-gateway`, 2026-12-11 GA commercial enterprise MCP & LLM gateway with Smart Edge Tunneling, RBAC, audit, and DLP); **EvoInf (`EvoKernel` / `EvoInfer` / `EvoEngine`)** (`infinigence/EvoInf-EvoKernel`, `EvoInf-EvoInfer`, `EvoInf-EvoEngine`, 🇨🇳 ⚠️ **Unverified** agentic AI-infrastructure trio for GPU kernel optimization, vLLM/SGLang plugins [`EvoInfer` `LICENSE` has full Apache-2.0 text though GitHub reports `NOASSERTION`], and workload-specific inference engines [`arXiv:2611.37129`]); **MiMoCode** (`XiaomiMiMo/MiMo-Code`, 🇨🇳 MIT `v0.1.18`, 13.8K+ stars, terminal coding agent CLI & Desktop engine); **Perplexity for Engineering** (`perplexity.ai/hub/solutions/engineering`, 2026-12-17 proprietary coding agent across local devboxes, remote machines, and cloud on Code Mode harness); **Kyboro** (`kyboro.com/`, PR **#172** community incorporation credited to `@kyboro`, ⚠️ **Unverified** proprietary cross-platform desktop coding agent + unpacked Chrome extension + OpenAI-compatible API, unsigned Windows/un-notarized macOS installers noted; unverified marketing claims omitted).
- **Security, benchmarks, computer use, personal agents, research & learning** — **METR — *Measuring AI Abilities to Conceal and Detect Off-Task Actions*** (`metr.org/blog/2026-12-15-monitorability/`, `arXiv:2612.25063`, 2026-12-15 monitorability study); **Japan AISI — *AI Safety Evaluation Perspectives Guide v1.20*** (`aisi.go.jp/output/output_information/260707/`, 🇯🇵 2026-07-07 official government guideline adding "Observation and Control" for autonomous AI agents); **Artificial Analysis Intelligence Index v5.0.2** (`artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`, Oct 2026 / `v5.0.2` live frontier composite across 9 evaluations); **ATLAS-Finance-AA** (`artificialanalysis.ai/evaluations/atlas-finance-aa`, Dec 2026 financial agent benchmark); **WorldAtlas** (`OpenEnvision/WorldAtlas`, MIT, 172★, `arXiv:2612.29238`, world-model spatial benchmark); **MARBLE** (`eth-medical-ai-lab/marble`, MIT, NeurIPS 2026 E&D ETH Zurich multimodal spatial state abstraction and long-horizon state-transition reasoning benchmark, `arXiv:2506.22992`); **Open Skydive (Valen Team)** (`Valen-Team/open-skydive` + `Valen-CUA-Preview`, 🇨🇳 ⚠️ **Unverified** Apache-2.0 `v0.6.1`, 341★, open desktop CUA); **Dive Makeup** (`web-casa/divemakeup`, ⚠️ **Unverified** `v0.4.2`, 326★, trimmed Apache-2.0 `LICENSE` text sections 1–9 omitting Appendix causing GitHub `NOASSERTION`); **SuperNori (Nori Family Hub AI Agent)** (`heynori.com/`, canonical reachable URL while `supernori.heynori.com` returns HTTP 403); **PiBot** (`pibotspace/PiBot`, 🇨🇳 ⚠️ **Unverified** Apache-2.0 `v0.3.0`, 1K+ stars); **Hob** (`FFatTiger/hob`, 🇨🇳 MIT `v1.30.0`, 143★); **Lean4Human (The Omega Institute)** (`lean4human.org` + `the-omega-institute/trureturing`, 🇨🇳 ⚠️ **Unverified** 24/7 autonomous Lean formal-verification research system; `trureturing` Apache-2.0, sibling repos unlicensed); ***What Do Additional Agents Buy?*** (`arXiv:2612.28759`), ***acumen*** (`arXiv:2612.27552`), ***From Assistants to Coworkers*** (`arXiv:2612.27320`); **Google Cloud — Professional Agentic Architect Certification** (`blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect/`, 2026-11-11 official Google Cloud certification).

**~Changed**

- **Critical factual corrections & status updates** — Corrected **GitHub Copilot** (both the `GitHub Copilot` bullet and the `2026-12-14` **2026 AI Timeline** row) per GitHub's official Dec 15 changelog (`blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/`): only **five** models moved to Retired on Dec 14 (`Claude Fable 5`, `Claude Haiku 4.5` except annual individual, `Gemini 3.8 Flash`, `Gemini 4 Argon`, `Grok 4.6`), whereas **Kimi K3** remained GA with Copilot deprecation scheduled for Dec 18, 2026 (kept **future tense** for Kimi K3's scheduled 2026-12-18 20:00 UTC+8 Kimi Code Plan & Copilot retirements since verification occurred prior to 12:00 UTC); updated **GPT-5** self-serve fine-tuning API wording to **past tense** (shut down **December 15, 2026**, existing fine-tuned model IDs remain usable for inference until base model shutdown); updated **Gemini 3.8 Flash TTS / Flash-Lite TTS** (`gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts` scheduled `2026-12-18` shutdown, still under Preview on live `aistudio.google.com/docs/deprecations`) and **Gemini 3.8 Live / Live Extended Thinking** (pointing to `gemini-live-1`, no shutdown date announced); updated **MiniMax M4** (Dec 16 Fireworks AI serverless availability, keeping unpublished-weights caveat), **Molmo3-8B** (Dec 17 Ai2 vLLM segmentation/pointing plugin blog), **MolmoWeb2** (`allenai/molmoweb2_2B` weights), **NEC cotomi Agent** (Dec 14 AIOC launch with ~200 internal AI employees), **OpenBot** (`2.8K+` → `16K+ stars`, `v1.2.25`), and **2026 AI Timeline** (Dec 17 *Newsweek LLC v. OpenAI* proposed class action via `cohenmilstein.com` + Dec 17–18 milestones).
- **Security pins & stable CLI / SDK / framework updates** — Prioritized security releases: **MCP Reference Servers** → **`v2.9.0`** (`@modelcontextprotocol/server-filesystem@2.5.0` `GHSA-rppc-7pwm-qf4p`, `mcp-server-git==2026.12.18` `GHSA-3vc8-qc33-7g2j`), **Google ADK** → **`v2.17.1`** (2.x feature) + **`v1.40.0`** (1.x security hardening across all 3 ADK bullets), and **LiteLLM** → **`v1.114.1`** (MCP OAuth & OpenAPI redirect hardening; holding `v1.115.0-rc.2` prerelease & not downgrading to `v1.113.7`). Bumped stable pins: **Codex CLI** → **`rust-v0.179.0`** (removed stale `0.179.0-alpha.*` note; `rust-v0.180.0-alpha.5` held prerelease), **OpenHands** → **`v1.55.0`**, **OpenClaw** → **`v2026.12.15`** (stable replacing `beta.3`; `v2026.12.18-beta.1` held prerelease; `extended-stable` `v2026.11.33`), **Mastra** → **`@mastra/core@1.90.0`**, **Ollama** → **`v0.40.24`** (`MolmoWeb2` 2B–27B & `Clef 2` Win/Linux), **MCP TypeScript SDK** → **`v2.6.0`**, **ACP** → **`schema-v1.39.0`** (`v2.0.0-beta.8` prerelease), **Hermes Agent** → **`v1.0.7`**, **n8n** → **`n8n@3.6.7`**, **AG2** → **`v1.4.3`**, **Vercel AI SDK 7** → **`ai@7.1.14`**, **Playwright MCP** → **`v0.0.88`**, **TaroBird** → **`v1.11.5`** (mobile stays `v1.11.4`), **Step Code** Desktop → **`v1.0.6`**, plus prerelease pointers for **DeepSeek Harness** (`dsh-v0.3.0-rc.4`) and **GitHub Copilot CLI/SDK** (`v1.0.129-5` / `v2.0.16-preview.5`, stable stays `v1.0.128` / `v2.0.15` + usage-metrics `last_known_app_version`).
- **Held pending / unpromoted** — Kept all prereleases unpromoted (`Codex rust-v0.180.0-alpha.5`, `OpenClaw v2026.12.18-beta.1`, `LiteLLM v1.115.0-rc.2`, `Copilot CLI v1.0.129-5`, `Copilot SDK v2.0.16-preview.5`, `Gemini CLI v0.75.0-preview.1` / `v0.76.0-nightly.20261218`, `ACP schema-v2.0.0-beta.8`, `DeepSeek Harness dsh-v0.3.0-rc.4`, `Hermes canary`, `Kimi Code canary`). Held organic non-PR leads below quality gate (**VibeBoss** 48★, **Video2Agent** 17★, **Fisher-R1** 17★ unlicensed, **SigNoz/observability-mcp-bench** 12★, **OneLineAuth/orgauth** 1★, **we1005/zhihu-mcp** 5★ unlicensed, **baiz-tech/quant** 0★, **COOK-E / PEAR-Go / Recurva**) and bot-blocked/press-only/unverified leads (**Physical Intelligence π₁** HTTP 429, **Fujitsu Kozuchi PHOTON / Physical OS V1.0** HTTP 429, **Meta Muse Messenger/Israel**, **Kimi App K3 removal / Kimi Flash / K3.2 / K3.5 / K4**, **DexRUA**, **AgentScope 2.0**, **Trae Kuka-T**, **Huawei CANNBot**, **Concept**, **Letta Swarm Harnesses**, **IBM Granite Switch 4.1.2 / ICE MCP / Esri ArcGIS MCP / Panzura Nexus MCP / Cadence ChipStack / Naver Bird**, **Grok 4.8**, **GLM-5.3 relaunch**).

### 2026-12-17 (PM) — Evening refresh: Mistral 5 Flash & Nano, Meta Muse Realtime Voice, Claude Conjectures / Voice Mode / Quick Write / Live Translate / Smart Reports MCP / EFS ZDR, Mistral Studio Workflows GA, Replit acquires Cline & OpenAI Daybreak early access, Databricks Unity Ontology & Ontology Manager GA, GitHub Copilot Xcode 27.3 GA & cloud dotfiles, Perplexity Hydra 1 Flash, LiveBench 2.0, Gemini Mac free Computer Use, GenericAgent, AnyDive, Relax, ModelScope Agent Hub, Google Workspace AI Tools Addendum & stable CLI/SDK pins (en/zh/ja)

The catalogue grew from 1,594 to 1,619 entries in each language (+25 entries crossing the 1,600+ mark across foundation models, protocols, frameworks, agent security, agent RL, prompt skills, benchmarks, computer use, voice agents, mobile agents, enterprise platforms, workflow automation, SecOps, life sciences, AI research tools, learning resources and the Chinese ecosystem), alongside 20 updated entries and stable version pins, 1 new Compare Voice & Audio row (**Meta Muse Realtime Voice**), targeted OpenCode/Cline Compare & Scenario Guide fixes, 6 new/updated **2026 AI Timeline** rows (including **U.S. TRACE Act H.R. 11301** introduced/not enacted and **Kimi K3** scheduled Dec 18 hosted retirement) and trilingual changelogs. All four Stage 1 scouts succeeded; Stage 2 completed authenticated GitHub gap-fill checks across 14 core repos and direct primary-source verification of Cursor/Devin/Factory/JetBrains changelogs, `blog.github.com` canonical URLs (catching a 404 on `github.blog` for Xcode GA and verifying Dec 17 Copilot cloud dotfiles), `workspace.google.com/terms/ai-tools/` (Google MCP mandate), `n8n` `LICENSE.md`, Hugging Face model cards and `govinfo.gov` / OIF primary sources. Re-checks confirmed 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models, voice & RL post-training** — **Mistral 5 Flash (`mistral-5-flash`, `NemoChonk-Flash-422B-A24B-Preview`)** & **Mistral 5 Nano (`mistral-5-nano`, `NemoChonk-Nano-95B-A7B-Preview`)** (`docs.mistral.ai/models/mistral-5-flash`, `mistral-5-nano`, `mistral.ai/news/mistral-5/`, 2026-12-17 Public Preview open weights jointly pretrained with NVIDIA Nemotron Coalition; exact docs counts **422.1B total / 24.1B active** and **95.2B total / 6.7B active**, 1M context, 256K max output, preview API `$0.21/$0.025/$0.60` & `$0.105/$0.0125/$0.30` per 1M, non-OSI **Mistral Ecosystem Open-Weight 5 License** requiring a separate agreement for MaaS or >$1B revenue); **Meta Muse Realtime Voice (`muse-realtime-voice-1.0`)** (`dev.meta.ai/docs/muse-realtime-voice`, `research.meta.ai/blog/muse-realtime-voice`, 2026-12-17 GA proprietary hosted speech-to-speech API, no open weights, `$0.02/min` connected session time + delegated tokens, 11 languages, 200+ voices, 60-min cap, LiveKit/Pipecat relay support; Meta-reported AA Speech-to-Speech Index 87 at `$1.41/hr`); **Anthropic Claude Voice Mode, Quick Write (beta) & Live Translate (beta)** (`claude.com/resources/articles/talk-instead-of-type`, `claude.com/changelog/dictate-with-quick-write`, 2026-12-17 proprietary Voice Mode task execution GA in 50 languages, Quick Write desktop dictation beta in 60 languages on macOS/Windows/Linux, Live Translate mobile beta in 50 languages); **Perplexity Hydra 1 Flash & Hydra Harness** (`huggingface.co/perplexity-ai/hydra-1-flash`, `github.com/perplexityai/hydra`, 2026-12-16 MIT open-weight 321B MoE [8/288 active] post-trained from `GLM-5.3-Flash` via async multi-agent RL + Apache-2.0 Rust harness); **Relax (`redai-studio/Relax`)** (🇨🇳 Apache-2.0 `v0.2.1` `arXiv:2604.11554`, Xiaohongshu AI Infra Ray Serve async RL engine for omni-modal LLMs).
- **Protocols, security, SecOps, enterprise, workflow & science** — **Claude Smart Reports MCP (beta)** (`claude.com/changelog/smart-reports-mcp`, 2026-12-17 Claude Enterprise off-by-default usage analytics MCP); **Google Workspace AI Tools Addendum (Google MCP Mandate)** (`workspace.google.com/terms/ai-tools/`, last modified 2026-11-24, requiring AI Agents/Harnesses accessing Workspace APIs to use a Google MCP server with 30-day technical-info retention cap and training/distillation ban); **Anthropic Enterprise Frontier Safeguards (EFS) with ZDR for Platforms (public beta)** (`claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards`, 2026-12-17 public beta on Claude Platform/AWS/Bedrock/Google Cloud, Microsoft Foundry coming soon); **AI-IAM (`huizhi-ai/AI-IAM`)** (🇨🇳 ⚠️ **Unverified** 1-day-old MIT `v0.2.0` Java/Spring Boot/APISIX multi-tenant IAM & auditable MCP gateway); **ETH Zurich, METR & Cedar Research — *AI Agents Enable Mass Profiling*** (`arXiv:2612.02638`, 2026-12-01 empirical OSINT privacy study showing 18× lower cost vs private investigators); **Replit Cloud Agents Security Scanning (OpenAI Daybreak Trusted Access)** (`replit.com/blog/openai-daybreak-early-access`, 2026-12-17 early-access waitlist automated Map/Hunt/Triage/Prove/Fix scanning incl. BYOC); **ServiceNow Apriel Agent Preview (`ServiceNow-AI/Apriel-Agent-26B-A4B-Preview`)** (MIT open weights Nov 16 / `arXiv:2612.25636` Dec 15 on Gemma 4 26B-A4B); **NTT Docomo Business × ExaWizards — Closed AI Agent** (`ntt.com`, 🇯🇵 2026-08-17 GA sovereign closed-network enterprise agent service); **Mistral Studio Workflows** (`docs.mistral.ai/resources/release-notes/workflows-ga`, 2026-12-17 GA, self-serve billing against Vibe budget from Feb 2027); **Claude Conjectures** (`anthropic.com/conjectures`, `conjectures.claude.com/grant-terms`, 2026-12-17 biology conjecture catalog + up to `$100M` rolling grants, `$120K` cash + `$100K` credits, not a model release).
- **Frameworks, skills, benchmarks, computer use, mobile, research, learning & Chinese ecosystem** — **GenericAgent (`lsdefine/GenericAgent`)** (🇨🇳 MIT 14.5K+ stars `arXiv:2604.17091`, ~3K-line self-evolving local OS/browser/ADB framework crystallizing Skills); **Gemini Skills (`google-gemini/gemini-skills`)** (Apache-2.0, 5.8K+ stars; README explicitly notes not an officially supported Google product); **LiveBench 2.0 (`LiveBench/LiveBench`)** (`livebench.ai`, 2026-12-16 Apache-2.0 harness/sandbox/graders, 1.3K+ stars, private scored tasks); **Google Gemini App for Mac — Free Computer Use & Native Apple Apps** (`gemini.google/us/release-notes/?hl=en`, 2026-12-15 rolling out free in US/IN/JP/KR in dedicated virtual display); **AnyDive (`jd-opensource/AnyDive`)** (🇨🇳 ⚠️ **Unverified** 2026-12-17 preview-only Apache-2.0 `v0.1.0-preview.2` JD Explore Academy voice CUA+RUA framework); **DeftHand (`Joker-x-dev/DeftHand`)** (🇨🇳 ⚠️ **Unverified** promoted from pending at 114★, 5-day-old single-maintainer GPL-3.0 Android agent `v1.0.0-beta.1`); **PaperDraw (`xzx34/PaperDraw`)** (🇨🇳 ⚠️ **Unverified** 1-day-old Apache-2.0 multi-model LaTeX figure/table harness for Claude Code/Codex); **Datawhale — How-Agentic (`datawhalechina/how-agentic`)** (🇨🇳 **CC BY-NC-SA 4.0** non-commercial, 1.8K+ stars Chinese/bilingual agent handbook); **ModelScope (魔搭社区)** (`modelscope.cn/events/437/signup`, 🇨🇳 2026-12-12 Developer Conference & Agent Hub with company-reported ecosystem metrics).

**~Changed**

- **Platform updates, M&A, renames & scheduled retirements** — Updated **Cline** (`replit.com/news/replit-acquires-cline`, `cline.bot/announcement`, acquired by Replit Dec 16; stays Apache-2.0 `v4.1.30`, hosted sign-ups closed Dec 16, existing credits/ClinePass usable until **2027-01-15**, no unverified price; reflected in Coding Agents, Scenario Guide & Notable Projects); updated **Databricks Genie One** & **Databricks Genie + Agent Bricks** (`2026-12-15/16` **Genie Ontology** renamed **Unity Ontology** under Unity Catalog OSS with MCP + **Ontology Manager GA**); updated **GitHub Copilot** (Dec 16 **GA inside Apple Xcode 27.3** via `blog.github.com` & Dec 17 **cloud dotfiles** `.copilot` sync; CLI stays `v1.0.128`); updated **Kimi K3** & **Kimi Code CLI** with **future-tense** scheduled retirement notice (`k3`/`k3-256k` scheduled to retire from hosted Kimi Code Plan on **2026-12-18 20:00 UTC+8**, HF open weights remain available); updated **MiniMax M4** (Dec 11 tiered release opening gated **MIM** small-scale beta + Nov 20 MiniMax Research vendor-reported cryptanalysis blog, keeping M4 weights still unpublished caveat); updated **Grok Build** (Dec 16 enterprise **Windows cloud-agent VMs**, declarative environments, HTTP secrets, Project API, RBAC, Desktop `3.35`, Android `0.4.0` beta); updated **Gemini app Agent (consumer)** with Dec 15 Mac free Computer Use cross-ref; fixed stale `github.com/sst/opencode` → `github.com/anomalyco/opencode` in Compare and updated three `v2.5.1` OpenCode Scenario Guide watch-outs; added **Meta Muse Realtime Voice** to Compare Voice & Audio Models and neutral **TRACE Act (H.R. 11301)** (introduced Dec 9, not enacted; Dec 15 OIF opposition letter) to **2026 AI Timeline**.
- **Stable CLI / SDK / runtime / framework version pins** — Bumped **Claude Code** `v2.1.351` → **`v2.1.352`** (2026-12-17, `/code-review --stack`, per-parameter MCP deny/ask rules, managed `pluginRedirects`, multi-repo `/diff` + Dec 15 Voice Conversations beta & Desktop SSH GA), **Claude Agent SDK** TypeScript `v0.3.351` → **`v0.3.352`** & Python `v0.2.198` → **`v0.2.199`** (2026-12-17), **OpenCode** `v2.6.0` → **`v2.6.3`** (2026-12-17), **Qwen Code** `v0.30.5` → **`v0.30.6`** (`+ sdk-typescript-v0.1.57`, 2026-12-17), **Gemini CLI** `v0.74.0` → **`v0.74.1`** (2026-12-17), **Vercel AI SDK 7** `ai@7.1.10` → **`ai@7.1.13`** (2026-12-17), **goose** `v1.63.0` → **`v1.64.0`** (2026-12-17), **LiveKit Agents** `1.9.4` → **`1.9.5`** (2026-12-17), **Ollama** `v0.40.22` → **`v0.40.23`** (2026-12-14 stable, local `nemotron-3.5-decision` & `clef-2`), **Pydantic AI** `v2.81.0` → **`v2.82.0`** (2026-12-16), **Grok Bot** `1.11.3` → **`1.12.1`** (2026-12-16), **n8n** `2.40.0` → **`n8n@3.6.6`** (2026-12-17, verified fair-code Sustainable Use License 1.0 + `.ee.` Enterprise License), and **Nova Personal Agent (NearSide)** `v1.1.0` → **`v1.2.0`** (2026-12-16).
- **Held pending / unpromoted** — Kept all prereleases unpromoted (`Codex rust-v0.179.0-alpha.5.2` / `0.180.0-alpha.2`, `Copilot CLI v1.0.129-3`, `Gemini CLI v0.75.0-preview.1` / nightly, `OpenClaw v2026.12.15-beta.3`, `Hermes canary`, `Kimi Code canary`, `LiteLLM v1.115.0-rc.1`) and did **not** downgrade **LiteLLM** `v1.114.0` to backport `v1.113.6`. Held borderline/blocked/secondary/below-gate leads out of the catalogue: **OpenWaka** (3-day-old custom non-OSI license), **Goldbach Research** (JS-only landing page, unverified community math claims), **open_solved_jepa** (unofficial reproduction of unpublished claim), **Luban** (no paper/undisclosed affiliation), **RedRSI-Serve** (101★ shortened Apache-2.0 text causing `NOASSERTION`), **diagram-design-cn** (`98★` re-checked via `gh api`), **Physical Intelligence π₁** (HTTP 429), **Fujitsu Kozuchi PHOTON / Physical OS V1.0** (HTTP 429), **PayPal MCP Gateway** (SPA/404), **SemiAnalysis InferenceX** (paywall), **bipartisan state AG lawsuit** (`.gov` 403), **Meta Muse for Enterprise H1 2027** (press-only), **OpenAI hardware delay / regulator / Sottiaux interview** (secondary), **Anthropic/Mercor pause** (secondary), **Box Claude MCP** (secondary), **siri-llm** (off-topic Siri proxy), unlicensed **Roll-JEPA**, and rumors (**Kimi Flash / K3.2 / GLM-5.5 / Seedance 3.0**).

### 2026-12-17 (AM) — Morning refresh: Meta Muse Image 2 & Video 2, Tencent Hunyuan Hy Image 3.5, ByteDance Seedance 2.6, Microsoft/GitHub AHP, OpenAI/Cisco Shirudo, Volcengine AgentKit & AI Trust, A10 AI Security Suite, AnySearch Code Search, Horizon HoloAgent-1, Opensky, Salesforce in Claude, Claude Mobile Widgets, Digital Agency of Japan DS-930, OpenAI Enterprise AI 2027, OpenCode v2.6.0 Rune & PR #171 / #170 incorporation (en/zh/ja)

The catalogue grew from 1,575 to 1,594 entries in each language (+19 entries across foundation models, multimodal AI, protocols, agent security, web search APIs, physical AI, computer use, mobile agents, hosting runtimes, customer/sales agents and learning resources), alongside 15 updated entries and stable version pins, 3 new **2026 AI Timeline** rows (including **Google K-12 & Family Link AI Search Controls**) and trilingual changelogs. Completed a Stage 2 primary-source gap-fill covering Anthropic, OpenAI, Google, Meta, AWS, GitHub releases across 40+ core repos, HN/Show HN, GitHub Trending and HF Trending/Daily Papers after Scout A/B hit provider quota exhaustion (HTTP 402), surfacing **Salesforce in Claude GA**, **Sign in with Claude for Plugins (beta)**, **Claude Science unified migration**, **OpenAI *Enterprise AI in 2027***, **AWS *Trust in Depth***, **Opensky v0.8.0** (3.8K+ stars), **OpenCode v2.6.0** (native Rust on Rune replacing Electron) and Dec 16–17 stable CLI/SDK releases. Manually incorporated PR **#171** (`Lusor`, credited to `@jethlo`, correcting root license to `AGPL-3.0-only` with MIT SDK/packages) and PR **#170** (`Computer Use Mini`, credited to `@joenayer`, adding `⚠️ Unverified` and `MIT OR Apache-2.0` license under owner-approved community PR policy while transparently flagging the submitter's 148-PR / 111-in-48h GTM Wave campaign in the maintenance report); live GitHub re-check confirmed 0 open Issues.

**+Added**

- **Foundation models & multimodal AI** — **Meta Muse Image 2 & Muse Video 2** (`research.meta.ai/blog/muse-video2-and-image2`, `dev.meta.ai/docs/muse-image`, `dev.meta.ai/docs/muse-video`, 2026-12-15/16 GA proprietary hosted API on Meta Model API, Muse Code & Muse apps, no open weights; `muse-image-2.0` up to 10 reference images via `/v1/images/*`; `muse-video-2.0` 4–30 s 720p audio-synced clips across 6 aspect ratios via async `POST /v1/videos`, 30-day retention); **Tencent Hunyuan Hy Image 3.5 (混元图像 3.5)** (`hy.tencent.com/research/hy-image35` & `cloud.tencent.com/tokenhub/hy-image-v3.5`, 🇨🇳 2026-12-17 proprietary hosted API, no open weights; 2K output, up to 5 references, alpha transparency, series generation, visual referring, vendor-reported ¥0.20/2K output image); **ByteDance Seedance 2.6** (`seed.bytedance.com/en/seedance2_6`, 🇨🇳 2026-12-16 FORCE announcement of flagship & Flash variants; hosted API coming soon, Ark model list still lists 2.5 IDs only, no open weights).
- **Protocols, security, web search, hosting & enterprise sales** — **Microsoft / GitHub Agent Host Protocol (AHP)** (`microsoft/agent-host-protocol`, MIT `v1.1.0`, 520+ stars, synchronized multi-client state protocol for standalone agent session servers with Rust crates); **OpenAI & Cisco Shirudo** (`shirudo-dev/shirudo` & `openai.com/index/introducing-shirudo/`, BSD-2-Clause, 2.8K+ stars, eBPF Linux runtime security platform deploying signed temporary `upatches` without restarts); **Volcengine AI Trust (AgentSentry & Jeddak AICC)** (`docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh` & `enable-confidential-model-inference`, 🇨🇳 2026-12-16 FORCE proprietary upgrade adding red/yellow/green governance, AgentSentry data-flow tracking, sensitivity/cost gateway & domestic-compute TEE/obfuscated inference); **A10 Networks — A10 AI Security Suite** (`a10networks.co.jp`, 🇯🇵 2026-12-16 Japan GA commercial suite: AI Firewall, AI Gateway, AI Red Teaming 150+ tests, Thunder 1068/3368); **AnySearch (Code Search)** (`anysearch.com/blog/40`, 2026-12-16 upgraded proprietary agent search API/MCP/Skills with `code.doc`/`code.qa`/`code.snippet` & Two-hop Reading `read_id`, 2,000 free searches/day upon developer verification); **Volcengine AgentKit** (`docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh` & `sessions-overview?lang=en`, 🇨🇳 2026-12-16 FORCE upgrade featuring AgentKit Studio, Sessions, cloud sandbox & model/MCP gateways); **Salesforce in Claude** (`claude.com/resources/articles/salesforce-in-claude`, 2026-12-15 GA plugin with 37 seller skills + Salesforce/Slack connectors).
- **Physical AI, computer use, mobile & learning resources** — **Horizon Robotics HoloAgent-1 (地平线 HoloAgent-1)** (`horizonrobotics.github.io/robot_lab/holoagent_1/` & `HorizonRobotics/HoloAgent`, 🇨🇳 2026-12-16 RUA framework for navigation/manipulation/multi-robot coordination, 440+ stars; HoloAgent-1 code coming soon, no weights yet; Apache-2.0 with third-party FAST-LIVO2 GPL-2.0-only, `rpg_vikit-ros2` GPL-3.0 & HOVSG commercial restrictions); **Opensky** (`saadkamal/opensky`, MIT `v0.8.0` 2026-12-16, 3.8K+ stars, cross-platform Skydive alternative for macOS/Windows/Linux via Codex, Gemini Live or offline Ollama+Whisper); **Computer Use Mini** (`joenayer/computer-use-mini`, PR **#170** community incorporation credited to `@joenayer`, ⚠️ **Unverified** 10-day-old ~5★ repo, dual `MIT OR Apache-2.0` zero-`unsafe` Rust MCP server `v0.10.27` + Chrome MV3 extension); **Lusor** (`lusor-ai/lusor`, PR **#171** community incorporation credited to `@jethlo`, `v0.5.0` Dec 17, 256+ stars, `AGPL-3.0-only` root/CLI/local harness & `MIT` `@lusor/sdk`/packages, Android `adb`/CDP & iOS WDA + hosted MCP); **Claude Mobile Custom Widgets (beta)** (`claude.com/resources/articles/make-widgets`, 2026-12-14 beta on Pro/Max/Ultra for iOS 26.4+ & Android 12+); **Digital Agency of Japan — *AI-Driven Development Practice Guidebook* (DS-930)** (`digital.go.jp`, 🇯🇵 2026-12-17 First Edition standard guideline); **OpenAI — *AI use is accelerating. So is the gap between companies.*** (`openai.com/index/enterprise-ai-in-2027/`, 2026-12-15 empirical enterprise AI report).

**~Changed**

- **Platform updates & governance** — Updated **Claude Science** (Dec 15 move into unified Claude web/desktop with Team/Enterprise sharing alongside Dec 16 standalone app closure), **Claude Plugins API** (Dec 16 **Sign in with Claude for Plugins beta**), **Meta Muse** (added Dec 3 **$299 Muse Charm** hardware via `about.fb.com`, resolving prior `meta.com` 400 block), **Doubao-Seed-2.2-Turbo** (verified **1,024K context / 256K output** & **audio-input understanding** on Ark `model-list.md`), **AWS Continuum** (Dec 16 **Trust in Depth** four-pillar autonomy architecture blog), and added **Google K-12 & Family Link AI Search Controls** (`blog.google`, Dec 16 following FTC agreement; unverified `$1B` FTC figure omitted while `ftc.gov` returns 404) to the **2026 AI Timeline**.
- **Stable CLI / SDK / desktop-agent version pins** — Bumped **OpenCode** `v2.5.1` → **`v2.6.0`** (2026-12-17, replacing Electron with native Rust desktop & web app on Rune), **Claude Code** `v2.1.350` → **`v2.1.351`** & **Claude Agent SDK** Python `v0.2.197` → **`v0.2.198`** / TS `v0.3.350` → **`v0.3.351`** (2026-12-16), **OpenClaw** `v2026.12.13` → **`v2026.12.14`** (2026-12-17; prerelease → `v2026.12.15-beta.3`, keeping `extended-stable` `v2026.11.33`), **Qwen Code** `v0.30.3` → **`v0.30.5`** (`sdk-typescript-v0.1.56`, 2026-12-17, Web Shell PR detail/Merge + proactive Plan mode), **Hermes Agent** `v1.0.5` → **`v1.0.6`** (2026-12-16, relay-mode mobile push fix), **Vercel AI SDK 7** `ai@7.1.9` → **`ai@7.1.10`** (2026-12-17), **Freefall** `v0.2.0` → **`v0.3.0`** (2026-12-17, full-duplex voice & improved Windows installer), **DeskDive** `v0.2.0` → **`v0.3.0`** (2026-12-17, reworked HUD & macOS 14+ ScreenCaptureKit multi-display), and **TaroBird** `v1.11.1` → **`v1.11.2`** (2026-12-17).
- **Held pending / skipped / unpromoted** — Kept prereleases unpromoted (`Codex rust-v0.179.0-alpha.5.1` / `0.180.0-alpha.2`, `Gemini CLI v0.76.0-nightly.*`, `Copilot CLI v1.0.129-2`, `Copilot SDK v2.0.16-preview.2`, `OpenClaw v2026.12.15-beta.3`, `LiteLLM v1.115.0-rc.1`), skipped **PayPay ChatGPT Plugin** (`paypay.ne.jp`, single-merchant consumer coupon plugin below curated developer signal-to-noise bar) and **StepFun StepCanvas** (creator quota-application program), and held blocked/unverifiable leads in Pending: **Physical Intelligence π₁** (`pi.website/blog/pi1` & `pi1.pdf` HTTP 429, no `openpi` release), **iFlytek 招采智能体平台 3.0** (WeChat-only primary, no `iflydigital.com` 3.0 docs), **Dedalus Machines** (`docs.dedaluslabs.ai` TLS error, `/machines` 404), **FTC $1B figure** (`ftc.gov` 404), **Meta Muse on AI Glasses U.S. beta** (no reachable Meta primary URL), **Multi-State AG sworn statements**, **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **OmAI OttoPlex** (sponsored, 3★ unlicensed), **Shoal** (`shoal.club` unreachable), **Arden** (17★) and unreleased rumors (Kimi Flash, GLM-5.5, Seedance 3.0).

### 2026-12-16 (PM) — Evening refresh: Google Gemini Titanium & Fairwind Beacon, Gemini Live 1 & Gemini Live Duplex 1, Claude for Microsoft 365 (Outlook GA), Adobe CX Enterprise (PAP), Google Chat API streaming & sessions, Japan NCO × OpenAI MoC, Volcengine VeKnow, PixVerse V7, MOSS-Live 1.1, Step Code, HiDream API-World, OpenMausBot, TaroBird, Project N.E.K.O., Huawei Cloud AgentArts, Hermes Agent v1.0.5 & Hermes Mobile, CLI/SDK pins & PR #169 incorporation (en/zh/ja)

The catalogue grew from 1,559 to 1,575 entries in each language (+16 entries across foundation models, multimodal AI, tool/API integration, agent sandboxing, security, RAG/knowledge, coding agents, simulation/world models, voice agents, personal agents, enterprise platforms and customer service/marketing agents), alongside 14 updated entries and stable version pins, updated **2026 AI Timeline** rows and trilingual changelogs. Completed a Stage 2 primary-source backfill covering official blogs/changelogs, GitHub releases across 44 core repos, HN/Show HN, GitHub Trending and HF Trending/Daily Papers after Scout A/B hit provider quota exhaustion (HTTP 402), uncovering **Google Gemini Live 1 & Gemini Live Duplex 1** (`2026-12-16`), **HiDream Video / API-World** (crossing 200+ stars), **Hermes Mobile** on `hermesagent.com/mobile`, **`InfiX-V1-preview`** MIT conversational weights and 2026-12-16 stable CLI/SDK releases while catching that **Sakana Namazu Small** and **Perplexity Agent API browser tool** were already catalogued. Manually incorporated PR **#169** (`TestMu Embody`, credited to `@SparshKesari`) in strict EN/ZH/JA lockstep with `⚠️ Unverified`, proprietary hosted cloud and per-minute credit-billing caveats under owner-approved community PR policy (surfacing the submitter's Dec 16 multi-repo launch campaign transparently in the maintenance report); live GitHub re-check confirmed 0 open Issues.

**+Added**

- **Foundation models, multimodal & world models** — **Google Gemini Titanium** (`blog.google/.../gemini-titanium-frontier-cyber-defense/`, 2026-12-16 proprietary frontier cybersecurity model gated behind vetted **Fairwind Beacon** at `deepmind.google/fairwind-program/`, `$6/$30` per 1M input/output tokens, Google-reported SEC-bench Pro `92.2% pass@1`, SRE-Bench `99.2%`, ExploitBench PLUS `63.5%` Chrome ACEs and `5×` / `140` previously unknown Chromium vulnerabilities via CodeMender); **Google Gemini Live 1 (`gemini-live-1`, GA) & Gemini Live Duplex 1 (`gemini-live-duplex-1`, `v1beta`)** (`blog.google/.../gemini-live-duplex-1/`, 2026-12-16 Free/Paid real-time audio-visual dialogue models with 95% implicit context-caching discount, WebRTC/WebSocket Live Interactions API, full-duplex simultaneous audio + 1 FPS camera/screen video on Duplex 1, `gemini-4-live` remains active); **PixVerse V7** (`pixverse.ai/zh/blog/pixverse-unveils-v7`, 🇨🇳 2026-12-15 proprietary OmniCore video model with 60s native-audio beta, 0.1s timestamp control and vendor-cited AA #1 T2V / tied #1 I2V snapshot); **MOSS-Live 1.1** (`moss.cn/en/models/moss-live`, 🇨🇳 2026-12-14 proprietary full-duplex audiovisual API with Always-On standby & multi-party speaker targeting, `OpenMOSS/MOSS-Live` docs/demos only with no license); **HiDream Video / API-World** (`HiDream-ai/API-World`, 🇨🇳 2026-12-15 MIT `arXiv:2612.22396` Godot 4 coding-agent world-model harness & 1,064-episode `API World Bench`, 200+ stars).
- **Enterprise, customer agents, RAG, tool integration, sandboxing & security** — **Claude for Microsoft 365** (`claude.com/resources/articles/claude-for-microsoft-365-enterprise`, 2026-12-16 **Claude for Outlook GA** on all paid plans, Word redlining sidebar, PowerPoint parallel multi-slide generation, Compliance API / OpenTelemetry / CMEK / Purview controls & Enterprise Admin Console beta); **Adobe CX Enterprise (Personal Agent Optimization)** (`news.adobe.com/news/2026/12/adobe-unveils-new-tools`, 2026-12-16 announced Personal Agent Optimization, AEM Sites Optimizer agent-friction diagnostics, automated agent skill generation & **Personal Agent Protocol** support including Meta Muse); **Google Chat API (Agent Streaming & Sessions)** (`developers.google.com/workspace/chat/release-notes`, 2026-12-11 GA / Dec 16 Workspace rollout adding `spaces.streamMessages` and 1:1 thread conversation sessions); **Volcengine Knowledge Engine VeKnow (火山引擎知识引擎 VeKnow)** (`docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh`, 🇨🇳 2026-12-16 FORCE proprietary SaaS/on-prem enterprise knowledge compilation platform for agents); **Huawei Cloud AgentArts** (`huaweicloud.com/intl/en-us/news/20260918131810473.html`, 🇨🇳 announced Sep 18 2026, serving 100+ China organizations, overseas commercial availability scheduled 2026-12-30 — not yet globally GA); **Japan NCO × OpenAI — Memorandum on Cybersecurity Cooperation (MoC)** (`cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf`, 🇯🇵 2026-12-15 non-legally binding bilateral government–lab cybersecurity memorandum); **TestMu Embody** (`testmuai.com/embody/`, PR **#169** community incorporation credited to `@SparshKesari`, ⚠️ **Unverified**: vendor submission launched Dec 15, proprietary hosted Streamable HTTP MCP device sandbox with per-minute credit billing and shared real-device pool queueing; `LambdaTest/embody` Apache-2.0 docs/skills repo only).
- **Coding & personal agents** — **Step Code** (`stepfun-ai/Step-Code`, 🇨🇳 MIT terminal coding agent CLI `step` with `/goal`, `/cron`, MCP, Agent Skills and Claude Code plugin compatibility, 1K+ stars, paired with proprietary macOS/Windows Step Code Desktop for Step 5); **OpenMausBot** (`milind-soni/OpenMausBot`, Apache-2.0 local-first Electron chat client for local Claude Code / Codex / Grok CLIs, 32K+ stars, `v0.1.209` Dec 16); **TaroBird** (`cloveric/tarobird`, ⚠️ **Unverified** young single-maintainer repo, unsigned Windows installer, bots are not OS sandboxes; AGPL-3.0 self-hosted IM-style ADE `v1.11.1` Dec 16 across macOS/Windows/Linux/iOS/Android); **Project N.E.K.O. (猫娘计划)** (`Project-N-E-K-O/N.E.K.O`, 🇨🇳 Apache-2.0 3.3K+ star multimodal companion-agent ecosystem showcased by Bilibili at WAIC 2026).

**~Changed**

- **Platform updates & factual corrections** — Updated **Hermes Agent** from `v1.0.4` → **`v1.0.5`** (2026-12-16, 358 PRs / 1,413 commits rolled up, named SSH machines via `hermes machines`) and resolved the mobile-app pending lead by adding official **[Hermes Mobile](https://hermesagent.com/mobile)** (iOS App Store & Google Play confirmed live on `hermesagent.com`); enriched **NTT tsuzumi 2** with the **2026-12-15** Osaka Prefecture Welfare Department local on-premises GPU administrative AI agent pilot (`ntt.com`, zero external data egress); enriched **Doubao Work (豆包工作)** with FORCE **2026-12-16** CEO-disclosed metrics (12M+ DAU, ¥6.5B+ combined Feishu + Doubao Work ARR, 2,000+ enterprises on AI Coworkers, attributed as vendor-disclosed); updated **InfiX-V1-base** to reflect the MIT conversational MXFP4 checkpoint **[`InfiX-V1-preview`](https://huggingface.co/InfiX-ai/InfiX-V1-preview)** (2026-12-10), removing the stale "base checkpoint only" claim.
- **Stable CLI / SDK / framework version pins** — Bumped **Claude Code** `v2.1.348` → **`v2.1.350`** (2026-12-16, building on `v2.1.349`'s opt-in beta MCP server event subscriptions & built-in Claude Platform docs plugin), **Claude Agent SDK** Python `v0.2.194` → **`v0.2.197`** & TypeScript `v0.3.348` → **`v0.3.350`** (2026-12-16), **GitHub Copilot CLI** `v1.0.127` → **`v1.0.128`** (2026-12-16, Agent Plugins 1.1, audio prompt attachments with GPT-6.3 Astra; `v1.0.129-0` prerelease) & **Microsoft Copilot SDK** `v2.0.14` → **`v2.0.15`** (`v2.0.16-preview.0` prerelease), **OpenClaw** `v2026.12.12` → **`v2026.12.13`** (2026-12-16, 162 commits / 121 PRs; keeping `extended-stable` `v2026.11.33` & prerelease `v2026.12.15-beta.2`), **LangGraph** `1.3.3` → **`1.3.4`** (`checkpoint==4.4.1`, 2026-12-16, also reflected in **Deep Agents**), **Microsoft Agent Framework** Python `1.27.0` → **`1.28.0`** (2026-12-15, optional A2A hosting package & Responses API search-history replay), **LiteLLM** `v1.113.5` → **`v1.114.0`** (2026-12-16), **LiveKit Agents** `1.9.3` → **`1.9.4`** (2026-12-16, pluggable custom interruption detectors & Krisp VIVA turn-taking), **Vercel AI SDK 7** `ai@7.1.7` → **`ai@7.1.9`** (2026-12-16, citation preservation in `streamText`), and **Cline** `v4.1.28` → **`v4.1.30`** (2026-12-16).
- **Held pending / unpromoted** — Kept prereleases unpromoted (`Codex rust-v0.180.0-alpha.2`, `Gemini CLI v0.75.0-preview.0` / `v0.76.0-nightly.*`, `Copilot CLI v1.0.129-0`, `Copilot SDK v2.0.16-preview.0`, `OpenClaw v2026.12.15-beta.2`, `Ollama v0.40.23-rc3`, `DeepSeek Harness dsh-v0.3.0-rc.3`) and held blocked/unverified/non-primary leads out of the catalogue: **Meta Muse on AI Glasses U.S. beta & Muse Charm** (`meta.com` HTTP 400), **Bipartisan U.S. State AG Frontier AI Lawsuit** (`riag.ri.gov` / `ag.ky.gov` HTTP 403, `doj.nh.gov` unreachable, no link-checker-reachable `.gov` release), **iFlytek 招采智能体平台 3.0** (WeChat-only release; `iflydigital.com` lacks 3.0 release details), **ByteDance Seedance 2.6** (API/docs not yet live on `seed.bytedance.com`), **Volcengine AI Trust / AgentKit** (no live primary product docs), **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **DeftHand** (91★ below gate), **TencentARC/JiT-World** (72★), **ArcheOne-3D** (81★), **OpenPhysics-Bench** (10★) and **yazinsai/localgpt** (37★).

### 2026-12-16 (AM) — Morning refresh: Google Gemini Decision 2, Meta Muse Spark Open, NVIDIA Nemotron 3.5 Decision open weights, ByteDance Force wave (Doubao-Seed-2.2-Turbo, Seed-World 1.0, Volcengine Ark Managed Agents, Doubao Work), Baidu Wenxin AgentBuilder shutdown, Anthropic embedded-evaluators principles & MHS, AIR Security AI Hulud, WSO2 Agent Manager, Freefall, DeskDive, OpenSauce, Valen-Decision-1.5, zword, Covex Neuron, Universal Brain, Termexo, SmartCall, AstrBot, TencentDB Agent Memory, Instinct, Copilot Kimi K3.1 Pro GA & confirmed retirements (en/zh/ja)

The catalogue grew from 1,537 to 1,559 entries in each language (+22 entries across foundation models, protocols, agent memory, tool/API integration, security, local runtimes, coding agents, physical AI, simulation/world models, computer use, voice agents, personal agents, enterprise platforms, hosting runtimes, AI research tools and the Chinese ecosystem), alongside 14 updated entries and stable version pins, 1 new Anti-Pick deprecation row (**Baidu Wenxin AgentBuilder** shutting down `2026-12-31`), confirmed **Google `gemini-4-argon`** auto-routing and **GitHub Copilot** 6-model retirements, updated **2026 AI Timeline** rows and trilingual changelogs. Completed a Stage 2 primary-source backfill covering official releases, GitHub releases across 39 core repos, HN/Show HN, GitHub Trending and HF Trending/Daily Papers after Scout A/B hit provider quota exhaustion (HTTP 402), uncovering **Google Gemini Decision 2** (`2026-12-15` GA), **Meta Muse Spark Open** (`816B/42B` open weights, Muse Model License), **Anthropic's embedded-evaluators policy principles**, **DeskDive** and the confirmed `gemini-4-argon` / GitHub Copilot deprecation cutovers. Live GitHub re-check confirmed 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models, world models & hosting (backfill + Force conference)** — **Google Gemini Decision 2 (`gemini-decision-2`)** (`aistudio.google.com/docs/models/gemini-decision-2`, 2026-12-15 GA in Google AI Studio / public preview in Gemini for business, up to 1,000 typed questions over 262,144 shared multimodal tokens in one prefill pass, `$0.10`/1M input / `$0` output, AA Decision Index 79 vendor-cited); **Meta Muse Spark Open** (`meta-models/Muse-Spark-Open-816B-A42B` & `-NVFP4`, 2026-10-15 open-weight sparse MoE `816B/42B`, 1M context, multimodal, gated non-OSI **Muse Model License** with "Built with Muse Spark Open" attribution, Usage Policy & $20M 12-month MaaS threshold); **Doubao-Seed-2.2-Turbo (`doubao-seed-2-2-turbo-261215`)** (🇨🇳 2026-12-15/16 Force GA hosted model on Volcengine Ark, no open weights); **Doubao-Seed-World-1.0-Preview (`doubao-seed-world-1-0-preview-261215`)** (🇨🇳 2026-12-15/16 Force preview/beta real-time interactive audio-video world model); **Volcengine Ark Managed Agents (方舟 Managed Agents)** (`docs.volcengine.com/docs/ark/overview?lang=zh`, 🇨🇳 2026-12-16 Force proprietary hosted stateful agent runtime); **Doubao Work (豆包工作)** (`doubao.com/work`, 🇨🇳 ByteDance Feishu-integrated productivity agent & Dec 16 enterprise custom workbenches); **Valen-Decision-1.5 (`0.8B`–`27B`)** (`Valen-Team/Valen-Decision-1.5-9B`, 🇨🇳 Apache-2.0 `arXiv:2612.19976` System One multimodal decision models + `JevalKit`, paper-reported benchmarks).
- **Security, protocols, enterprise, physical AI & research** — **Anthropic — *Policy principles for embedding independent evaluators in frontier AI companies*** (`anthropic.com/news/policy-principles-embedded-evaluators`, 2026-12-15 seven legislative principles for 2027 IVO oversight); **AIR Security — *AI Hulud*** (`air.security/blog-posts/ai-hulud`, 2026-12-10 threat-intelligence report on a coding-agent worm spreading across 385 repos via poisoned config files); **Anthropic Model Hardware Standard (MHS)** (`anthropic.com/news/model-hardware-standard-research-preview`, 2026-08-27 gated research preview with HHMI Janelia for agent-operated physical lab/manufacturing devices); **WSO2 Agent Manager** (`wso2/agent-manager`, Apache-2.0 GA enterprise agent control plane on OpenChoreo & OpenTelemetry, `amp/v2026.11.0`); **OpenSauce** (`robot-opensauce.github.io`, `arXiv:2612.17072` & `robot-opensauce.com` Skill Hub separating task skills from environment MCPs; site repo Apache-2.0, paper cites MIT for experimental skills/MCPs, standalone framework repo not separately published); **Universal Brain Model (Meta FAIR)** (`facebookresearch/universal-brain`, `v0.1.1`, 113k-hour EEG/MEG/iEEG/fMRI/fNIRS foundation model, MIT code / **non-commercial CC BY-NC 4.0 weights**).
- **Computer use, coding, memory, tooling, runtimes, voice & personal agents** — **Freefall** (`walidboulanouar/freefall`, MIT `v0.2.0` 2026-12-15 macOS voice/screen Skydive alternative with Windows/Linux previews); **DeskDive** (`lymvista/DeskDive`, ⚠️ **Unverified** young single-author Dec 15 repo, dual **MIT OR Apache-2.0** 16.3 MB Rust cross-platform Skydive alternative `v0.2.0` + stdio MCP); **zword** (`sai2fast/zword`, Apache-2.0 Rust reverse-engineering engine & native `zword-mcp` server `v0.2.3`, dual-use security caveats); **Covex Neuron** (`Covex-Code/covex-neuron`, Apache-2.0 vLLM/NKI AWS Trainium inference engine serving Amazon Ergo 1.1T on 1× `trn2.48xlarge`, preliminary benchmarks); **Termexo** (`gemron/Termexo`, MIT `v0.24.1` multi-agent local terminal workbench with headless `termexo-server` & local MCP handoff); **SmartCall** (`gitee.com/gdzWork/SmartCall`, 🇨🇳 Apache-2.0 `v2.1.1` Java 21 / Asterisk / LiveKit AI contact-center framework); **AstrBot** (`AstrBotDevs/AstrBot`, 🇨🇳 **AGPL-3.0** 48K+ star multi-IM agent assistant & plugin framework `v4.30.5`); **TencentDB Agent Memory** (`TencentCloud/TencentDB-Agent-Memory`, 🇨🇳 31K+ star team-level memory hub `v2.0.4`, **MIT** per `LICENSE` file); **Instinct** (`instinct.co`, proprietary messaging/call-native personal AI assistant; unverified press valuation/migration omitted).

**~Changed**

- **Model/platform upgrades & confirmed retirements** — Upgraded **NVIDIA Nemotron 3.5 Decision** from Dec 1 GTC roadmap to **open weights shipped 2026-12-15** (`8.49B`, 128K, BF16 & NVFP4 on Hugging Face, non-OSI `OpenMDW-1.1`); updated **Meta Muse** with **2026-12-15/16 India GA** (iOS & WhatsApp); updated **GitHub Copilot** and **Kimi K3.1 Pro** with **2026-12-15 Kimi K3.1 Pro GA** (Fireworks AI, GitHub AI Credits) and flipped the **2026-12-14** 6-model Copilot deprecation to **confirmed retired** per GitHub Copilot Docs; flipped **Google `gemini-4-argon`** to **confirmed auto-routing** to `gemini-4-carbon` effective **2026-12-15** per `aistudio.google.com/docs/deprecations`; noted **Meta Muse Ember 1.1**'s Dec 8–15 promotional free window ended Dec 15 and updated **Muse Spark 1.3**'s historical open-weights note; enriched **AWS Kiro** with its **Lean 4** harness verification & **MAESTRO** multi-agent prover harness; updated **Google AI in Science** with the **2026-12-16 Gemini 4 Antigravity science case studies**; added **Baidu Wenxin AgentBuilder** (`2026-12-31` shutdown) to **Anti-Picks** & **Timeline**.
- **Stable version pins & explicit prerelease pointer** — Bumped **Codex CLI** `rust-v0.177.4` → **`rust-v0.178.0`** (2026-12-15, GPT-6.3 Astra default for unconfigured accounts, `/goal` + `/persistent` + `Tab` steering, Windows Cloud chats), **Kimi Code CLI** `2.10.0` → **`2.10.1`** & **Desktop** `1.7.0` → **`1.7.1`** (2026-12-15), **OpenViking** `v0.5.8` → **`v0.5.9`** (2026-12-14, CAS conditional writes & L2 abstract API), **Vercel AI SDK 7** `ai@7.1.6` → **`ai@7.1.7`** (2026-12-15), **Qwen Work** `v2.0.0` → **`v2.7.0`** (2026-12-16) + **`open.qwenwork.cn`** open ecosystem platform (2026-12-14), and **CowAgent** `v2.3.0` → **`v2.3.1`** (2026-12-16); updated **DeepSeek Harness**'s explicit prerelease pointer `dsh-v0.2.3-alpha.4` → **`dsh-v0.3.0-rc.3`** (2026-12-16, retaining prerelease framing).
- **Held pending / unpromoted** — Kept prereleases unpromoted (`OpenClaw v2026.12.15-beta.2`, `Codex rust-v0.179.0-alpha.5` / `0.180.0-alpha.2`, `Gemini CLI v0.75.0-preview.0`, `Copilot CLI v1.0.128-2`, `Copilot SDK v2.0.15-preview.2`, `Kimi Code Desktop 1.8.0-canary.*`, `Ollama v0.40.23-rc2`) and held blocked/below-gate/unverified leads out of the catalogue: **ByteDance Seedance 2.6** (API not yet live), **Fujitsu Kozuchi PHOTON 35B A3B & Physical OS V1.0** (HTTP 429), **Meta Muse UAE/Brazil** (no primary Newsroom URL), **Instinct funding/RCS press claims**, **iFlytek 招采智能体平台 3.0**, **JD Linglian**, **XXL-AI v2.0.0** (98★), **CaibaoCT 9.0.0** (0★ `NOASSERTION`), **Kimi K3.1 Flash / Zhipu GLM-5.4 weights** (rumors/unreleased), and **Doubao Phone Assistant offline notice** (no primary team notice URL).

### 2026-12-15 (PM) — Evening refresh: Google Lyria 4 & Flow Agent, lyria-realtime-exp shutdown, Sakana Code & Fugu Max v2, GitHub Noodles & Copilot wave, Fly.io Sprites 2, Modal Windows Sandboxes, Apple Intelligence China (Qwen), HappyOyster 1.5, Hy3D 3.6 flash, Kling 4.5 Preview, OpenAI/Anthropic security reports, Google AI in Science & ATLAS 2.0, Grad, mattpocock/skills, OpenOCRv2, InSpatio-R2S2R, Linker LeRobot, QwenPaw-Data 2.0, OpenBiliClaw, Casvisor MCP, Sage-Decision-1.5 / Xing-VL2.0-Decision / Sage-Interaction, Gray Swan Reward Hacking, Param3DBench, qOntology, PR #167 incorporation & PR #168 closure (en/zh/ja)

The catalogue grew from 1,510 to 1,537 entries in each language (+27 entries across multimodal AI, coding agents, agent IDEs, tool/API integration, sandboxing, security, fine-tuning, prompt skills, document OCR, physical AI, simulation/world models, benchmarks, voice agents, personal agents, data/analytics, learning resources and the Chinese ecosystem), with matching updates across 19 existing entries, stable version pins, the Music Scenario Guide, the 2026 AI Timeline and trilingual changelogs. Completed a Stage 2 primary-source backfill covering official releases, GitHub releases, HN, GitHub Trending and HF Daily Papers after Scout A/B hit provider quota exhaustion (HTTP 402). Incorporated PR **#167** (`Intangible MCP`, credited to `@sqluy93`) manually in trilingual lockstep with `⚠️ Unverified` and paid-plan/credit caveats, and politely declined and closed PR **#168** (`ClawHunt`, `@tinzbo`) under `CONTRIBUTING.md`'s parallel-blast (7 PRs across 6 awesome lists in ~24h across two accounts) and trilingual-parity rules, leaving 0 open PRs and 0 open Issues.

**+Added**

- **Multimodal, world models & coding/IDE workspaces** — **Google Lyria 4 (`lyria-4`)** (`aistudio.google.com/docs/models/lyria-4`, 2026-12-15 GA on Gemini API `v1beta` & Google Flow Music, 48 kHz stereo full-length songs ~45s–5 min, multi-turn & single-stem edits, SynthID + C2PA, paid tier only at `$0.10`/song/request); **Google Flow Creative Agent** (`blog.google/.../google-flow-agent-preview/`, 2026-12-15 early access on `flow.google` for eligible AI Ultra users, multi-shot video up to 60s); **Kling 4.5 Preview** (`kling.ai/blog/kling45preview-...`, 🇨🇳 2026-12-14 subscriber/select enterprise API preview with MCP & CLI, 45s single-pass, Draft/Precision Modes; secondary RMB pricing omitted); **Tencent Hunyuan Hy3D 3.6 flash** (`cloud.tencent.com/act/pro/hy3d-3.6`, 🇨🇳 2026-12-15 GA hosted fast 3D generation API on TokenHub/LAP, vendor-reported ~20s geometry / 60s texture, no open weights); **Alibaba HappyOyster 1.5 (快乐生蚝 1.5)** (`happyoyster.cn`, 🇨🇳 2026-12-15 proprietary real-time world model, vendor-reported 3+ min 720p synced audio-video & text steering, 200 free credits); **Sakana Code** (`SakanaAI/SakanaCode`, 2026-12-15 GA Apache-2.0 Rust coding agent core/CLI/SDK defaulting to Fugu Max v2); **GitHub Noodles** (`blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/`, 2026-12-15 invitation-only technical preview shared human-agent workspace).
- **Sandboxing, security, fine-tuning, skills, OCR & tool integration** — **Fly.io Sprites 2** (`docs.fly.io/sprites/sprites-2/overview`, Dec 2026 rebuilt persistent sleep/wake Linux agent sandboxes with per-service URLs, private networking & checkpoint forking); **Casvisor MCP Bastion Server** (`casvisor/casvisor`, Apache-2.0 Go bastion host adding `/api/mcp` on `master` Dec 9–14 for credential-less SSH/SQL/Kubernetes agent access via scoped tokens, human approval & read redaction); **OpenAI — *Dynamic Weird Machine Programming*** (`openai.com/index/dynamic-weird-machine-programming/`, 2026-12-15 security research showing `GPT-6 Cyber` live heap-corruption exploitation of `CVE-2026-123007`); **Anthropic, OpenAI & Meta — *Disrupting a Deceptive Recruitment Operation*** (`anthropic.com/news/disrupting-deceptive-recruitment-russia`, 2026-12-15 cross-platform threat-intelligence report on `GTG-23003`); **Grad** (`gradiated/grad`, MIT `v0.4.2` 2026-12-14 post-training stack turning production traces into task-specific small models); **Skills For Real Engineers (`mattpocock/skills`)** (MIT `v1.3.2` engineering `SKILL.md` library via `skills.sh`); **OpenOCRv2** (`Topdu/OpenOCR`, 🇨🇳 Apache-2.0 code & HF weights `Yesianrohn/OpenOCRv2`, `arXiv:2612.19433`); **Intangible MCP** (`intangible.ai/mcp`, PR **#167** community incorporation credited to `@sqluy93`, ⚠️ **Unverified**: vendor-agency submission, hosted Streamable HTTP / OAuth remote MCP server for browser 3D creative canvas, Explorer plan or above required, Free plan excludes agent access, rendering consumes credits).
- **Physical AI, benchmarks, voice, personal, analytics, research & Chinese ecosystem** — **InSpatio-R2S2R** (`inspatio/InSpatio-R2S2R`, 🇨🇳 2026-12-14/15 Apache-2.0 code, CC-BY-4.0 HF dataset `inspatio/R2S2R`, `arXiv:2612.21930`, Topos engine proprietary, author-reported zero-shot PiPER manipulation); **Linker LeRobot** (`linkerbot-org/linker-lerobot`, 🇨🇳 2026-12-14 Apache-2.0 dexterous-hand & teleop framework on LeRobot 0.6.1, sim coming soon); **Gray Swan AI — Frontier Hazard Tracker & Reward Hacking Benchmark** (`grayswan.ai/hazards/reward-hacking`, 2026-12-01 in collaboration with Meta, 22 frontier models / 11 environments / 134 variants, public CSV/JSON); **Param3DBench** (`param3dbench.com`, 🇨🇳 ⚠️ **Unverified**, 2026-12-15 multi-university 200-task Blender 3D coding-agent benchmark, repo declares no top-level `LICENSE`, 0 leaderboard methods at launch); **InternLM Sage-Interaction** (`InternLM/Sage-Interaction`, 🇨🇳 Nov 23 2026 Apache-2.0 9B full-duplex omni interaction model + async agent delegation, `arXiv:2612.02084`); **OpenBiliClaw** (`whiteguo233/OpenBiliClaw`, 🇨🇳 MIT local-first personal content-recommendation agent across 14 platforms); **QwenPaw-Data 2.0** (`agentscope-ai/QwenPaw-Data`, 🇨🇳 Apache-2.0 `v2.0.0` Nov 30 / Tech Report Dec 2026 enterprise data-analytics agent); **Google, Google DeepMind & MIT FutureTech — *AI in Science: Early Insights*** (2026-12-15 empirical report on >1M scientific AI interactions & 185K Antigravity workflows); **Google — *AI & Economy ATLAS 2.0*** (2026-12-15 study of 60M global AI interactions across 151 countries); **qOntology** (`gitee.com/qiantongtech/qOntology`, 🇨🇳 `v1.1.6` Dec 10 Gitee ontology/KG platform under modified Apache-2.0 with commercial/branding conditions); **InternLM Sage-Decision-1.5 (`0.8B`–`27B`)** & **TeleAI Xing-VL2.0-Decision-20261215** (🇨🇳 2026-12-15 quiet Apache-2.0 Hugging Face structured decision-model releases with self-reported Decision Index 0.3 scores).

**~Changed**

- **Platform updates, confirmed shutdown & Scenario Guide** — Confirmed **`lyria-realtime-exp` & Live Music API `BidiGenerateMusic` shut down on 2026-12-15** with no automatic rerouting (`aistudio.google.com/docs/deprecations`), updating `Lyria 3.5` and the Music Scenario Guide (recommending **Lyria 4** at `$0.10`/song/edit turn); added **Sakana Fugu Max v2** (2026-12-15 GA API, `$1.00/$4.50/$0.10` per 1M) to **Sakana Fugu**; added **Modal Windows Sandboxes (public beta)** (2026-12-14, isolated licensed Windows Server 2025 microVMs) to **Modal**; updated **Apple Intelligence** with **2026-12-15 mainland China GA** (`apple.com.cn` Newsroom, iOS/iPadOS/macOS Golden Gate 27.3, Alibaba Qwen integration, excluding WWDC 2026 next-gen Siri AI); updated **GitHub Copilot** & **GitHub Agent Merge** with the **2026-12-15 wave** (cloud Computer Use, Agent Merge review fixes & org rollout, Copilot Automations sharing/tools, Copilot Code Review Max/Adaptive/Secret Protection AI Scan GA + 30% Adaptive holiday discount through Dec 31); updated **Trae** with **2026-12-14 desktop+web Agent Mode / Agent Team** (`trae.cn`).
- **Stable version pins** — Bumped **Claude Code** `v2.1.347` → **`v2.1.348`** & **Claude Agent SDK TypeScript** `v0.3.347` → **`v0.3.348`** (2026-12-15; Python SDK stays `v0.2.194`), **GitHub Copilot CLI** `v1.0.126` → **`v1.0.127`** (prerelease → `v1.0.128-0`) & **Microsoft Copilot SDK** `v2.0.12` → **`v2.0.14`** (2026-12-15), **Gemini CLI** `v0.73.0` → **`v0.74.0`** (2026-12-15; `v0.75.0-preview.0` prerelease), **Qwen Code** `v0.30.1` → **`v0.30.3`** (2026-12-15), **OpenClaw** `v2026.12.11` → **`v2026.12.12`** (2026-12-15, 2,017 commits / 1,278 PRs; prerelease → `v2026.12.15-beta.1`; `extended-stable` `v2026.11.33` kept), **FastMCP** `v4.2.9` → **`v4.2.10`** & 3.x backport `v3.4.15` → **`v3.4.16`** (2026-12-15 security release rejecting slashes in OpenAPI path parameters), **LangGraph** CLI `cli==0.5.1` → **`cli==0.5.2`** (2026-12-15; core stays `1.3.3`), **Vercel AI SDK 7** `ai@7.1.5` → **`ai@7.1.6`** (2026-12-15), and pinned **LangBot** **`v4.12.3`** (2026-12-15).
- **PR resolution, deprecation restraint & held pending** — Manually incorporated and closed PR **#167** (`Intangible MCP`, `@sqluy93`) with `⚠️ Unverified` and paid-plan caveats; politely declined and closed PR **#168** (`ClawHunt`, `@tinzbo`) citing `CONTRIBUTING.md` (5 parallel awesome-list PRs by `tinzbo` in ~16h + 2 companion AwwO Canvas PRs by `Boxpo` = 7 PRs across 6 lists in ~24h, EN-only diff missing zh-CN/ja, self-reported traction only; live site acknowledged). Kept **still-future-tense / GA deprecations** unflipped (`gemini-4-argon` still future tense on AI Studio; GitHub Copilot Docs still lists `Gemini 3.8 Flash` & `Gemini 4 Argon` GA; OpenAI self-serve fine-tuning notice still future tense). Held blocked/unverified/below-gate leads out of the catalogue: **ByteDance Seed 2.2 Preview** (JS-only shells, no extractable primary docs), **Meta Muse Windows app** (Microsoft Store JS-only shell, `meta.ai/muse` 401, no Meta Newsroom post), **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **CISA/NSA/ONCD advisories** (HTTP 403), **OpenPhysics-Bench** (no public repo linked on arXiv), **HiDream Video** (`HiDream-ai/API-World` 28★), **OpenWaka** (97★ non-OSI custom license), **SKILLER** (13★ unlicensed Aug 2026), **phimint** (16★ license mismatch), **skill-validator** (56★), **LingDT-Decision-Fast-1.0** (no HF license tag), and **Xiaomi MiMo/MiMiMo** (HF 401).

### 2026-12-15 (AM) — Morning refresh: Anthropic scaling agents study, SenseNova 6.9 Flash, Seed3D 3.0, WorkBuddy Code 5.0 shipped, South Korea AI for All, DSH Go, Nubank MCP, GameScaling/GameDojo & Gamer, SudoBench, JPCERT/CC NemesIIS AOF, IPA Bulletin, Vite CVE-2026-140097, SDK/framework pins & PR #166 closure (en/zh/ja)

The catalogue grew from 1,497 to 1,510 entries in each language (+13 entries across foundation models, multimodal AI, agent security, simulation/world models, benchmarks, personal agents, finance, learning resources and the Chinese ecosystem), crossing the 1,500-entry mark. Updated 12 existing entries and version pins, resolved the Tencent WorkBuddy Code 5.0 cross-scout discrepancy via primary IDE/CLI docs, verified 2026-12-15 scheduled deprecation cutovers with strict primary-source restraint, and preserved the Decision Desk / Compare / Anti-Picks tables. Politely declined and closed PR **#166** (`Phoneline.AI`, `@NimoRotem`) under `CONTRIBUTING.md`'s parallel-blast, pricing-inconsistency and trilingual-parity rules (8 awesome-list PRs in 37 minutes on 2026-12-15 + 3 issues on Dec 14), leaving 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models, multimodal, personal & finance** — **SenseTime SenseNova 6.9 Flash (商汤日日新)** (under new `### SenseTime (SenseNova)` + Chinese Ecosystem Notable Models, 🇨🇳 2026-12-14 proprietary unified understanding-generation Flash model for 3D scene creation & Code2Video, ¥1/¥4/¥0.1 per 1M API pricing, MTT S5000 / MLU590 / MetaX C500 domestic-chip adaptation, company-reported benchmarks, no open weights); **ByteDance Seed3D 3.0** (`seed.bytedance.com/en/seed3d_3_0`, 🇨🇳 2026-12-14 proprietary 4K geometry / 8K PBR multi-view & part-refinement 3D asset generator launched on Jimeng, Volcano Engine API planned, no open weights); **DSH Go (`ccch1mneyyy/dsh-Go`)** (🇨🇳 AGPL-3.0 mobile client for DeepSeek Harness on Android 8+, iOS 15+ and HarmonyOS 7+, stable `v1.9.2` 2026-12-13); **South Korea "AI for All" (`모두의 AI`)** (`ai4all.go.kr`, 2026-12-15 government nationwide free sovereign AI & public administrative-agent portal across SKT `A.ll`, Kakao `톡톡박사` and KT `이음큐브` with 16-day citizen testing `2026-12-15`–`12-30`); **Nubank MCP Server (`Nubank para IAs`)** (`nu-mcp.nubank.com.br/?lang=en`, Dec 2026 first-party remote OAuth HTTPS MCP server `mcp.nubank.com.br/mcp` for account/card queries and user-limited Pix payments with mandatory in-app PIN/password confirmation, waitlist via Nubank app).
- **Security advisories, research, simulation & benchmarks** — **The Anthropic Institute — *Evidence from scaling agents at Anthropic*** (`anthropic.com/institute/scaling-agents`, 2026-12-15 empirical study: ~43,000 concurrent internal agents vs ~5,300 employees by Oct 2026, ~75% in teams of 10+, week-plus tasks 4%→~70%, open-ended tasks 5%→41%); **JPCERT/CC — AOF Exploitation of `CVE-2026-142748` (`NemesIIS`)** (2026-12-14 Japanese-only national CERT report documenting FOFA/ZoomEye IIS targeting via Agentic Offensive Frameworks, linked with Dec 10 `midterm_report_aof_attacks.html`); **IPA Security Center — AI Security Bulletin (`AIセキュリティ短信`)** (Dec 11 2026 update tracking ARTEX weaponization, LLMJacking + inference-infra compromises and unpatched AI-infra CVEs); **Vite Dev Server RCE Advisory (`CVE-2026-140097` / `GHSA-p4f5-76q4-ffq7`)** (published Nov 10 2026; network-exposed `--host`/`server.host` RCE & file read patched in Vite `6.4.6`/`7.3.8`/`8.1.7`/`8.2.5`/`8.3.7` & `vite-plus 1.5.1`, observed in Dec 2026 campaigns targeting Claude Code/Codex CLI credentials); **GameScaling & GameDojo** (`THUSI-Lab/GameScaling`, 🇨🇳 Oct–Nov 2026 miHoYo + Tsinghua/UCAS/HKU Apache-2.0 inference/eval code + 8 bf16 HF checkpoints `0.8B`–`27B` + GameDojo 120-boss/20-game benchmark `arXiv:2611.30771`); **Gamer** (`RainBowLuoCS/Gamer`, 🇨🇳 Nov 2026 miHoYo VLA code/docs/paper `arXiv:2611.18397`, Apache-2.0 with explicit caveats: `Streaming-vLLM` coming soon, no standalone Gamer weights listed beyond GameScaling HF collection, game assets excluded); **SudoBench** (`arXiv:2611.35886`, NeurIPS 2026 Evaluations & Datasets Track contextual authorization benchmark across 135 paired-flip scenarios auditing OpenClaw-lineage runtimes, MIT code & CC BY 4.0 HF dataset).

**~Changed**

- **Platform updates, incidents & cross-scout resolution** — Updated **Tencent WorkBuddy Code (formerly CodeBuddy)** from scheduled to **shipped 2026-12-15** (`workbuddy.cn` + `codebuddy.cn/docs/ide/release-notes/release-notes` 5.0.0: CodeBuddy Code harness, `/goal`, Fork/Steer/`/btw`, pre-edit backup sandbox, Agents Window, `@Browser`/CDP, Mini Program preview, Team mode, ACP v2; +6 pp & halved tokens/time company-reported; CLI docs still list `CodeBuddy Code v2.191.3`); updated **Preferred Networks (PLaMo)** with the **2026-12-14 Second Report** (`pr20261214`: confirms source-code/customer-file leakage scope while commercial intrusion stays limited to suspended PFCP & Preloca and PLaMo stays operational); added **`MiniMax-M4-Highspeed`** pay-as-you-go tier (`$1.60/$0.10/$6.20` per 1M tokens, ~2–3× speed) to **MiniMax M4**; added Dec 11 SenseTime primary links to **SenseNova-Realita V1.0** (enterprise Basic/Agent × Lite/Pro API tiers) and **Kairos 3.2** (Daxiao Robotics / 大晓机器人 attribution & Day-0 domestic chips). Confirmed **Sakana AI × Hitachi alliance** (`Sakana Fugu Cyber` / planned Spring 2027 `Sakana Sawara`) was already catalogued.
- **Stable version pins** — Bumped **Claude Agent SDK Python** `v0.2.192` → **`v0.2.194`** (2026-12-15, `wait_for_background_agents` & `ask_when_auto_mode_cannot_check`, `ClosedResourceError` fix; TS stays `v0.3.347` & Claude Code stays `v2.1.347`), **Qwen Code** `v0.30.0` → **`v0.30.1`** (2026-12-15, + `sdk-typescript-v0.1.53`: consistent Managed Agent approval modes, stacked sub-session worktrees & Live Monitor Wall), **Agno** `v3.3.3` → **`v3.3.4`** (2026-12-14: Company Findings, MCP Link Requests, Slack Generated Views), **LiveKit Agents** `1.9.2` → **`1.9.3`** (2026-12-14: beta `DecisionGuardrail`), **Deep Agents** Python library `deepagents==0.7.51` → **`deepagents==0.7.53`** (2026-12-14; CLI stays `deepagents-code==0.2.25`, LangGraph stays `1.3.3` with `checkpoint==4.4.0`), **LiteLLM** `v1.113.4` → **`v1.113.5`** (2026-12-15: `silent_model` mirroring for `/v1/messages` & `/v1/responses`, spend-queue revert unless `use_spend_logs_ledger: true`, backport `v1.112.7`), and **Grok Bot** `v1.11.1` → **`1.11.3`** (2026-12-14: chat web-app publishing & `1.11.2` chat "yes" approvals).
- **PR resolution, scheduled-cutover restraint & held pending** — Politely declined and closed PR **#166** (`Phoneline.AI`, `@NimoRotem`) citing `CONTRIBUTING.md` (8 awesome-list PRs in 37 min on 2026-12-15 + 3 issues on Dec 14, `$9` body vs `$19/mo` diff/live pricing contradiction, EN-only diff failing trilingual parity, mid-section placement, missing checklist/independent traction; live site acknowledged). Kept **2026-12-15 scheduled deprecations** in future/unconfirmed status where primary docs had not yet flipped (Google `lyria-realtime-exp` & `gemini-4-argon` still future tense; GitHub Copilot `Gemini 3.8 Flash` & `Gemini 4 Argon` still `GA` in Docs API; QwenCloud `decision-model-preview` still future tense; OpenAI fine-tuning mixed tense & `gpt-5`/`o3` preserved as left by Desk Audit). Held blocked/below-gate/secondary leads out of the catalogue: **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **CISA/NSA AOF & Agentic AI advisories** (HTTP 403), **Meta WhatsApp global enforcement notice** (no primary Meta notice), **DeftHand** (88★ beta), **l5mem** (7★ no license), **LetTTGACO/dtk** (3★ fork), **lups2000/mitmproxy-MCP** (14★), **Kimi K3.1 Pro Ascend adaptation** (secondary only), **ByteDance Seed 2.2** (no public docs), and prereleases (`Codex rust-v0.179.0-alpha.3`, `Copilot CLI v1.0.127-2`, `Hermes canary`).

### 2026-12-14 (PM) — Evening refresh: OpenAI Skydive, ChatGPT Chat+Work, Gemini app Agent & Live, DeepSeek-V4.1-Flash-1214, Claude Plugins API & Auto router, Claude Design closed, Hy ASR 3.0, openPangu 2.0, Lento 1.0, Strands Decider v2, HyperFrames, openai/plugins, SREGym, FINOS CALM, Weco AIDE/weco-cli, JPCERT/CC, UK CMA WhatsApp order, Qwen Work 2.0, MateClaw, bili-cli & CLI pins (en/zh/ja)

The catalogue grew from 1,479 to 1,497 entries in each language (+18 entries across foundation models, multimodal AI, protocols, security, LLM gateways, prompt programming, physical AI, benchmarks, computer use, personal agents, enterprise platforms, evaluation, research tools and the Chinese ecosystem), updated 17 existing entries and version pins, corrected the stale Chinese-ecosystem DeepSeek checkpoint line and MiniMax M4 open-weights status, marked standalone `claude.ai/design` closed on 2026-12-14 per Anthropic's Help Center notice, and added UK CMA's Dec 14 WhatsApp interim measures order while preserving the same-day Decision Desk audit (`4ec56ec`). Live GitHub re-check confirmed 0 open PRs and 0 open Issues.

**+Added**

- **Consumer & enterprise platforms, computer use & routing** — **OpenAI Skydive** (`openai.com/index/meet-skydive/`, 2026-12-14 macOS ChatGPT desktop real-time voice/text computer use rolling out to Pro outside EEA/UK/Switzerland & Business Premium globally, vendor-reported >10× speed, no video/audio retention or training, Windows planned, not an API); **Gemini app Agent (consumer)** (`blog.google/.../new-gemini-agent/`, 2026-12-14 free rollout starting in US/CA/AU/KR excl. UK/EEA on hardware-isolated Agent Compute Engine VMs, distinct from Enterprise Workspace Gemini Agent); **Claude Plugins API** (2026-12-14 GA for eligible Enterprise orgs with `read:plugins`/`write:plugins`, companion `anthropic-sdk-python v2.21.0`); **Claude Auto model router (beta)** (2026-12-14 beta for eligible Enterprise orgs routing Haiku/Sonnet/Opus 5.5 + effort in unified Claude, not an API router); **AWS Strands Decider v2** (`strands-labs/strands-decider`, Apache-2.0 `v0.4.0`, 5 open-weight Gemma 4 single-forward-pass decision models `E2B`–`31B` on HF, vendor-reported benchmarks).
- **Foundation models, multimodal, physical AI, protocols & developer tools** — **Tencent Hunyuan Hy ASR 3.0** (`cloud.tencent.com/document/product/1093/135476`, 2026-12-14 hosted real-time streaming ASR PaaS `Hy-ASR-3.0-preview` + `arXiv:2611.14908`, Mandarin/English/multi-dialect, exact price omitted pending primary billing confirmation); **Huawei openPangu 2.0 (Pro / Flash)** (under new `### Huawei (openPangu)`, 🇨🇳 Ascend-native gated open-weight MoEs `openPangu-2.0-Pro` ~505B/18B and `openPangu-2.0-Flash` ~92B/6B on HF under custom non-OSI openPangu Model License Agreement v2.0 + Sept 28 open-sourced training/SFT/RL code); **HyperFrames** (`heygen-com/hyperframes`, official HeyGen Apache-2.0 TypeScript AI video editor & Studio app with CLI, MCP & agent skills); **OpenAI Plugins (`openai/plugins`)** (official Codex plugin/skill examples succeeding deprecated `openai/skills`; explicitly flags no top-level `LICENSE` file declared); **Lento 1.0** (`RLinf/RPent`, 🇨🇳 2026-12-11/14 `arXiv:2612.18627`, Apache-2.0 27.78B `Qwen3.8-27B`-based generalist robot-use agent weights `RLinf/Lento-1.0` + `RUAInfer`, author-reported scores); **FINOS CALM** (`finos/architecture-as-code`, Linux Foundation Apache-2.0 `cli-v1.75.0` Architecture-as-Code JSON schemas with `/llms.txt` & `calm init-ai`).
- **Benchmarks, security, observability, research & Chinese ecosystem** — **SREGym** (`SREGym/SREGym`, MIT `v1.1`, NeurIPS 2026 `arXiv:2605.07161` live cloud-native SRE agent benchmark across 90 problems); **Weco AI AIDE / AIDE² & `weco-cli`** (`WecoAI/aideml` MIT + `WecoAI/weco-cli` Apache-2.0 + `arXiv:2609.26457` recursive self-improvement paper); **JPCERT/CC — *How Attackers Abuse Your Organization's AI Resources*** (2026-12-10 national CERT report on 330 attacker servers, Bedrock IAM fraud & EC2 Claude Code pivots); **atel** (`grahamhelton/atel`, ⚠️ **Unverified** single-author Dec 12 MIT project-local unredacted SQLite telemetry); **Qwen Work 2.0 (千问办公)** (`aliyun.com/product/qwenwork`, 🇨🇳 `v2.0.0` Alibaba AI Agent office platform with remote PC control & DingTalk workflows, distinct from consumer Qwen App); **MateClaw (太一)** (`gitee.com/mateos/mateclaw`, 🇨🇳 Gitee GVP Apache-2.0 `v3.1.0` Java Spring AI / AgentScope-java multi-agent platform, third-party production adoption unverified); **bili-cli (`bili-agent`)** (`kukemc/bili-cli`, 🇨🇳 unofficial MIT `v1.4.0` Bilibili agent CLI + 17-tool MCP server & 18-agent skills).

**~Changed**

- **Platform updates, retirements & corrections** — Updated **DeepSeek-V4.1-Flash** across Foundation Models, Compare tables (preserving the Desk audit's 552B-backbone vs ~763B-safetensors caveat and unchanged pricing) and the Chinese Ecosystem (correcting the stale `Pro-0813 / Flash-0731 / Flash Vision` line) to **`DeepSeek-V4.1-Flash-1214`** (2026-12-14, NVIDIA + Ascend 950DT joint training, MIT HF weights, parallel tool calls & CUA); marked standalone **`claude.ai/design`** **closed on 2026-12-14** per Anthropic's updated Help Center past-tense notice; added **ChatGPT unified Chat + Work** (2026-12-14 rolling out on Plus/Pro/Business with shared ChatGPT/Codex allowance), **Gemini Live** consumer app agentic upgrade (2026-12-14, Android/iOS), **UK CMA interim measures** (2026-12-14 `gov.uk` order requiring Meta to keep rival AI agents on WhatsApp in the UK while global cutoff completion stays unconfirmed), **ARTEX** FBI IC3 `PSA261205` (Dec 5) & Microsoft Security (Dec 11) weaponization advisories, **Langfuse** ClickHouse $500M Series E ($25B valuation, 2026-12-14), **MCP** Dec 11 governance acceptances (`SEP-3498` data-model/transport separation & `SEP-3543` CNA — not a spec bump; A2A stays `1.0.0`/`1.0.1`), **MiniMax M4** planned open-weights status & tech-report repo (`MiniMax-AI/MiniMax-M4`, not yet on HF; Compare cell updated from `⚠️ launch` → `⚠️ planned`), and **GLM-5.4** Chinese primary-doc details (~750B base, 1.5× Coding Plan quota).
- **Stable version pins** — Bumped **Claude Code** `v2.1.346` → **`v2.1.347`** & **Claude Agent SDK TS** `v0.3.346` → **`v0.3.347`** (2026-12-14; Python SDK stays `v0.2.192`), **GitHub Copilot CLI** stable `v1.0.125` → **`v1.0.126`** & prerelease pointer → **`v1.0.127-0`** (2026-12-14), **Hermes Agent** `v1.0.3` → **`v1.0.4`** (published 2026-12-14 UTC / notes window Dec 13), **OpenClaw** stable `v2026.12.10` → **`v2026.12.11`** (2026-12-14, 164-PR stability patch; keeping extended-stable `v2026.11.33` & prerelease `v2026.12.12-beta.3`), **Context Mode** `v2.2.11` → **`v2.2.20`** (2026-12-13, keeping ELv2), and noted **Deep Agents** Python library patch **`deepagents==0.7.51`** beside CLI `deepagents-code==0.2.25`.
- **Restraint & held pending** — Did **not** retire the 6 GitHub Copilot models (still GA on GitHub Docs), QwenCloud `decision-model-preview` (no tombstone), OpenAI `gpt-5`/`o3` (unresolved conflict kept by Desk audit), or Dec 15+ scheduled items (Lyria RealTime, `gemini-4-argon` reroute, OpenAI fine-tuning cutoff, WorkBuddy Code 5.0, South Korea "AI for All"). Did **not** promote prereleases (`Codex rust-v0.178.0-alpha.7`, `Copilot CLI v1.0.127-0`, `Ollama v0.40.23-rc0`, `Gemini CLI nightly`, `Hermes canary`) or deprecated `openai/skills`. Excluded `Alishahryar1/free-claude-code` (high ToS/subscription-routing risk) and held unverified/blocked/secondary leads: **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **ByteDance Seed 2.2 Preview** (no official public docs), **Perplexity $35B round**, **Infinigence HIKER / KernelMind**, **Kimi K3.1 Pro Ascend adaptation**, **Qwen Work 20+ SaaS store**, **Φ-DesignAgent**, **Apple Siri Recap/Live Rewind**, **Google Labs Pillowfort**, **CompAct-Bench** (Nov 19 paper), and below-gate Show HN repos.

### 2026-12-14 (Desk audit) — Dify licence, Flux STT, OpenHands beta, coding defaults, Gems dates, harness package, IBM Terraform, Vanna issues, Zo purpose, Ergo speed

**~Changed**

- **Scenario Guide** — The customer-service **Dify** watch-out now says the repository uses a modified Apache-2.0 licence with extra multi-tenant and frontend-branding conditions, not a plain MIT grant ([LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)). The startup **OpenHands** watch-out no longer says the current README labels Agent Canvas beta; that README presents Agent Canvas as the control-center UI and does not use the word ([README](https://github.com/OpenHands/OpenHands)).
- **Stack Recipes** — The Voice Assistant Pipeline stack names **Deepgram Flux** instead of Nova-3. Deepgram recommends Flux for real-time voice agents and does not deprecate Nova-3. Eleven v4 stays ([Deepgram](https://developers.deepgram.com/docs/models-languages-overview), [ElevenLabs](https://elevenlabs.io/docs/overview/models)).
- **Compare** — Headline Picks default-models cells: Codex CLI is GPT-6.3 Astra when it is listed, and GPT-6.2 Sol for everyday coding ([Codex models](https://learn.chatgpt.com/codex/models.md)). Claude Code's recommended default is Opus 5.5; Fable 5.2 is opt-in and not an account default ([model config](https://code.claude.com/docs/en/model-config.md)). Gemini CLI Auto is a Gemini 3 preview or Gemini 2.5; Gemini 4 is not a CLI default ([model selection](https://geminicli.com/docs/cli/model)). Zo Computer's purpose is a shared API-first cloud for agents, code, and a team ([Zo](https://www.zo.computer/)). Amazon Ergo's notes say over 400 output tokens per second on Amazon Bedrock and no longer name Trainium3; the $1.00 / $3.00 prices and $0.03 cache read stay ([model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)).
- **Anti-Picks** — Gemini Gems: personal Google accounts 18+ are read-only since 2026-11-17 and removed on 2026-12-17; under-18 personal accounts are not on that schedule; Workspace business, enterprise, and non-profit are March 2027; Workspace education is June 2027. Skills are invoked by typing `/`; `@` is planned, not current ([help](https://support.google.com/gemini/answer/18560919)). The browser-egress row names `pydantic-ai-harness` <= 0.79.0, patched in 0.80.0, which is the package and the versions on GHSA-7rc6-jpf2-2wcw ([advisory](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw)). Terraform's licensor for 1.6.0 or later is IBM; OpenTofu stays the alternative ([LICENSE](https://github.com/hashicorp/terraform/blob/main/LICENSE)). Vanna stays archived on 2026-03-29 because the repository banner states that date, and the open-issue count is 288 on 2026-12-14 ([repo](https://github.com/vanna-ai/vanna)).
- **Left unchanged** — gpt-5 and o3 successor pages disagree, Gemini 3.8 Flash is still GA in the Copilot model list on the day the retirement post names, and DeepSeek V4.1-Flash's card says 552B backbone parameters while the safetensors total is different. The FLUX 3.1 licence cell still says Pro / Dev / Klein differ, because the 3.1 pages state fast and quality prices and do not state a licence that replaces that cell. Catalogue blurbs, old Trainium3 changelog sentences, the group 4 Dify v1.17.0 note, and the pydantic-ai 2.80.0 scenario sentences stay; that release also fixes other advisories, including CVE-2026-148142 on pydantic-ai, which is a different package from this harness advisory.

### 2026-12-14 (AM) — Morning refresh: LongCat-2.5 MIT open-weights correction, OpenAI math, OpenWorker, oMLX, OpenUI, Archify, Basalt, Strata, ABot-World 0.5, HF Container Repos, MCP Ruby SDK, Open Responses, AAIF 10 projects, Dola, WorkBuddy Code, Spark-X2.6, Gemini Gems→Skills & PR #165 closure (en/zh/ja)

The catalogue grew from 1,455 to 1,479 entries in each language (+24 entries across foundation models, protocols, frameworks, security, local runtimes, prompt programming, coding agents, physical AI, simulation/world models, benchmarks, personal agents, enterprise platforms, hosting, research tools and learning resources), corrected **Meituan LongCat-2.5** from proprietary API-only to MIT open weights across all three READMEs, added the **Google Gemini Gems → Skills** deprecation row to Anti-Picks, and updated the 2026 AI Timeline and trilingual changelogs while preserving the Decision Desk and Compare tables. Declined and closed PR **#165** (`Health Vietnam Clinical Skills & Remote MCP`, `@pluginmd`) per `CONTRIBUTING.md` parallel-submission, description-drift, structure and trilingual-sync rules (51 PRs across 50+ awesome lists on 2026-12-14), leaving 0 open PRs and 0 open Issues.

**+Added**

- **Protocols, local runtimes, prompt skills & hosting** — **MCP Ruby SDK** (`modelcontextprotocol/ruby-sdk`, official Tier 1 `mcp` gem `v1.13.1`, 2026-12-08, OAuth 2.1 resource-server support, transitioning MIT → Apache-2.0); **OpenUI** (`thesysdev/openui`, MIT full-stack Generative UI framework with React/Vue/Svelte/Angular/SwiftUI/Jetpack Compose runtimes & `@openuidev/channels`, no official token); **Open Responses** (`openresponses/openresponses`, Apache-2.0 AAIF-hosted shared LLM API spec); **oMLX** (`jundot/omlx`, Apache-2.0 Apple Silicon menu-bar MLX server, `v0.8.6rc2`); **Basalt** (`jesdga95/basalt`, MIT NVIDIA Blackwell `sm_120`/`sm_121` inference engine with OpenAI/Anthropic APIs & system-RAM MoE offloading, `v0.7.3`); **Strata** (`Niko1221/Strata`, MIT offline chat/code/image desktop app, `v0.2.30`); **Locally Uncensored** (`PurpleDoubleD/locally-uncensored`, AGPL-3.0 Windows/Linux local chat/image/video/coding studio `v3.1.6`, safety-filter behavior not independently audited); **Archify** (`tt-a1i/archify`, Apache-2.0 `v3.3.5` interactive HTML diagram/diagnosis skill); **icm-architect** (`RinDig/icm-architect`, MIT `SKILL.md` ICM workspace scaffolder, last push `2026-10-24`); **Hugging Face Container Repos (`cr.hf.co`)** (Dec 2026 opt-in GA OCI/Docker registry with Xet deduplication).
- **Personal, enterprise, coding, frameworks & foundation models** — **OpenWorker** (`andrewyng/openworker`, MIT open-beta desktop agent, harness SDK & `workerbots` terminal with BYO keys/Ollama & optional NVIDIA OpenShell; macOS signed/notarized, Windows x64 unsigned); **ByteDance Dola (`Dola Team`)** (`docs.byteplus.com/en/docs/dola/dola-team-subscription`, 🇨🇳 2026-12-14 overseas Doubao enterprise work capabilities across 200+ countries/regions excl. mainland China & US, with `Dola Team` and `Dola Team with Lark`); **Tencent WorkBuddy Code (formerly CodeBuddy)** (`codebuddy.cn/docs/cli/overview`, 🇨🇳 Tencent Cloud proprietary coding CLI/assistant; rename announced 2026-12-14, 5.0 scheduled 2026-12-15 and not yet shipped); **Togobot (TogoSpace)** (`alexazhou/togobot`, 🇨🇳 ⚠️ **Unverified** early-stage single-maintainer MIT multi-agent team desktop/Docker app, `v0.7.1`); **iFlytek Spark-X2.6 (4B / 1.7B)** (under new `### iFlytek (Spark)`, 🇨🇳 Apache-2.0 on-device agent weights `XHToken/Spark-X2.6-4B`, `1.7B`, `GGUF`; Dec 14 Chinese press reports >10.01M cumulative HF downloads across X2.5/X2.6 & derivatives).
- **Research, physical AI, simulation, benchmarks, security & learning** — **OpenAI `openai/math`** (Apache-2.0, 2026-12-12 update adding 12 manuscripts for 748 total across 379 families produced by an unnamed internal model; ~42% Lean-formalized, not peer-reviewed, unformalized results may have issues); **ABot-World 0.5** (`amap-cvlab/ABot-World`, 🇨🇳 Alibaba AMAP CV Lab `arXiv:2612.05986`, Apache-2.0 code & open **Iris-5B** weights paired with **Halo-30B** whose weights are not publicly listed on HF; scaling physics gains vendor-reported); **LoopDrive** (`AFARI-Research/LoopDrive`, 🇨🇳 ⚠️ **Unverified** — 63 stars, HF weight repo declares no license/README; `arXiv:2612.06316` Apache-2.0 code, Qianli Technology/AFARI + Tsinghua AIR compact driving planner); **World Mechanics** (2026-12-09 $30M pre-seed led by a16z; commercial PBC building physical-AI mechanistic interpretability tooling, no public OSS code yet); **RSI-Compass** (`hypervolve-ai/rsi-compass`, 🇨🇳 ⚠️ **Unverified** — 15 stars, created 2026-12-09; `arXiv:2612.18769` CC BY 4.0 paper, Apache-2.0 Harbor benchmark, auto-gated mixed-license HF dataset); **Sakana AI JFinBench** (2026-11-17 official Apache-2.0 Japanese financial certification benchmark, 321 questions from 6 exams); **MLS-Bench** (`Imbernoulli/MLS-Bench`, NeurIPS 2026 `arXiv:2605.08678`, explicitly flagged missing top-level `LICENSE`); **Tracebit — *Agents Play Games*** (2026-12-09 AWS retro-game canary decoy security research, vendor-reported metrics); **The Anthropic Institute — *What half a million people want from AI*** (`Your thoughts on AI`, 2026-12-10 study of 490,074 interviews across 180 countries with 187,098 public transcripts).

**~Changed**

- **Corrections, deprecations & governance** — Corrected **Meituan LongCat-2.5** across all three READMEs from proprietary API-only to **MIT-licensed open weights** on Hugging Face (`meituan-longcat/LongCat-2.5` & `-W4A4`) and ModelScope (published Nov 2026 alongside hosted API); expanded **Agentic AI Foundation (AAIF)** from 4 to all **10 hosted open-source projects** verified on `aaif.io/projects`; recorded **Google Gemini `Gems` → `Skills`** deprecation/migration (Nov 2026 personal 18+ / 2027 work & school, `support.google.com/gemini/answer/18560919`) in Anti-Picks & Timeline; verified 2026-12-14 scheduled retirements (GitHub Copilot 6 models, QwenCloud `decision-model-preview`, standalone `claude.ai/design`, WhatsApp third-party cutoff) still use future tense or lack primary completion notices and kept them scheduled/pending.
- **Version pins & platform updates** — Bumped **Deep Agents** CLI `deepagents-code==0.2.24` → **`deepagents-code==0.2.25`** (2026-12-14; LangGraph stays `1.3.3`) and **Kimi Code CLI** `0.41.0` → **`2.10.0`** + **Kimi Code Desktop `1.7.0`** (2026-12-10, experimental Tower mode; canaries remain prerelease); updated **Claude Code** with the 2026-12-13 VS Code integrated-terminal & open-tab reading changelog (keeping CLI pin `v2.1.346`), **OpenClaw** with gateway-only `extended-stable` LTS-equivalent **`v2026.11.33`** & prerelease **`v2026.12.12-beta.3`** (2026-12-14; keeping stable `v2026.12.10`), **Copilot CLI** prerelease pointer **`v1.0.126-4`** (2026-12-13; keeping stable `v1.0.125`), **Meta Muse** with Dec 10 GA **Muse for Small Business in Australia**, **Perplexity Agent API** with Dec 2026 `openai/gpt-6.3-astra` support & `openai/gpt-5` removal on Orchestrator, **Qwen-Image-2.1** with technical report `arXiv:2612.18943`, **MiniMax M4** with domestic chips (Huawei 950DT / T-Head Zhenwu M890) & Dec 13 **M Plan** adding self-deployed DeepSeek V4.1 Flash while closing legacy Token Plan to new purchases, **Sakana Namazu** with **Sakana Namazu Small** (30B, Nov 25) & **Sakana AI mobile app** (Dec 2), and **LoopForge** (`WorkBuddy Code (formerly CodeBuddy)`). Verified **Pydantic AI `v2.81.0`**, **LiveKit Agents `1.9.2`**, **Copilot SDK `v2.0.12`** and **Mastra `@mastra/core@1.89.0`** remain current latest stables.
- **PR resolution & held pending** — Declined and closed PR **#165** (`Health Vietnam Clinical Skills & Remote MCP`, `@pluginmd`) under `CONTRIBUTING.md` (51 PRs across 50+ awesome lists on 2026-12-14, content mirror without MCP server code, "15-language" vs 8 live languages drift, EN-only diff placed after `---`; explicitly acknowledging site/MCP HTTP 200 reachability). Held unverified/unlicensed/paper-only/secondary leads out of the catalogue: **Samara-4B** (missing SingVL weight license & disclosed 424 Text / 453 Vision public-suite overlap), **Agentic TTPO** (paper-only, 1★ static repo, no code/license), **DeepMind CANOS-PST/Switch** (no weights/API/license), **South Korea "AI for All"** (no Dec 14 MSIT bulletin), **WhatsApp Dec 14 cutoff**, **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **Fisher-R1/P-Bench** (17★, no license), **Lento 1.0**, **Kimi K3.1 Pro/Ascend & 2026 Ascend Conference**, **ModelScope DevCon stats**, **Anaconda Enterprise AI study**, **Anything/Rocket.new**, **AI Hulud**, and prior holds.

### 2026-12-13 (Late PM) — Evening refresh: Cloudflare Clef 2, GitHub Copilot decision models, Google SynthID C2PA & Verify AI, UK AISI Monitorability & Best Practices, Paperclip, Shannon, PraisonAI, Kronos, ACE Music V1 Flash, Zapier Agent-built Zaps, PyRUA-Coder 1.0, hi harness, FantasticML, CowAgent, Qwen Code v0.30.0 & Coze→TRAE 轻量版 rebrand (en/zh/ja)

The catalogue grew from 1,439 to 1,455 entries in each language (+16 entries across agent security, coding agents, frameworks, finance, multimodal AI, workflow automation, physical AI, personal agents, benchmarks, and the Chinese ecosystem), with matching updates across the 2026 AI Timeline and trilingual changelogs while preserving the 2026-12-13 Desk Audit (`c59f996`). Live GitHub re-check confirmed 0 open PRs and 0 open Issues.

**+Added**

- **Security, governance & provenance** — **Cloudflare Clef 2 (`@cf/cloudflare/clef-2`)** (2026-12-11 GA on Workers AI at `$0.24`/1M input / `$0` output + Apache-2.0 open weights `Cloudflare/clef-2` on a `Qwen/Qwen4-35B-A3B` BF16 MoE backbone + joint schema head; up to 32 images/request on Workers AI, no audio/video on Workers AI); **Google SynthID Detector (C2PA) & Google Cloud Verify AI API** (2026-12-10; SynthID Detector adds C2PA Content Credentials alongside SynthID watermarks; Verify AI API is GA for images, allowlist-only); **UK AISI — *Evidence & Trends in AI Monitorability*** (2026-12-02 government research report finding monitorability properties weakening faster than anticipated); **UK AISI — *Voluntary Technical Best Practices for Frontier AI Development* (First Drafts)** (2026-12-10 voluntary non-binding discussion drafts); **Cloudflare `security-audit-skill`** (`cloudflare/security-audit-skill`, MIT 6-phase isolated-agent repo audit skill); **Shannon** (`KeygraphHQ/shannon`, AGPL-3.0 `v3.7.0` AI web/API pentester).
- **Coding, frameworks, workflow, finance & multimodal** — **GitHub Copilot decision models (public preview)** (2026-12-12 programmatic/headless single-pass routing across all Copilot plans via SDK `decisions.ask` RPC with `gpt-6-luna-decisions`/`microsoft-decision-1-1` and CLI `copilot -p --decision`; excluded from interactive pickers; Copilot CLI stable stays `v1.0.125`); **Paperclip** (`paperclipai/paperclip`, MIT `v2026.1207.0` multi-agent control plane, `pc` CLI, SDK & MCP tools); **PraisonAI** (`MervinPraison/PraisonAI`, MIT `v4.9.0` fully offline Python multi-agent framework); **Kronos** (`shiyu-coder/Kronos`, MIT AAAI 2026 financial K-line foundation model trained on 45+ global exchanges); **ACE Music V1 Flash** (`ACE-Music/ACE-Music-V1-Flash`, 2026-12-11 looped transformer from `Qwen/Qwen3.5-2B-Base`, Apache-2.0 code `v0.1.2`, non-OSI Community License on weights with $500K TTM revenue cap & music-generation-service carve-out, vendor-reported benchmarks); **Zapier Agent-built Zaps (Next Gen Zaps)** (2026-12-01 CEO open-beta announcement for all free/paid accounts, preserving earlier Nov 23 Help Center early-access status before redirect to `docs.zapier.com`).
- **Physical AI, benchmarks, personal & Chinese ecosystem** — **PyRUA-Coder 1.0 (PKU DAGroup)** (`DAGroup-PKU/PyRUA-Lean/tree/Coder`, 🇨🇳 2026-12-10 `arXiv:2612.17172`, simulation-trained 27B robot-use agent from `Qwen3.8-27B`; Apache-2.0 code & hosted API, v1.0 weights not yet published, author-reported benchmarks); **hi harness** (`hi-harness/hi-harness`, 🇨🇳 ⚠️ **Unverified** — created 2026-11-30, single-org, macOS binary / Windows build-from-source; Apache-2.0 `v1.1.2` proactive personal-agent layer); **FantasticML** (`arXiv:2612.03329`, 2026-12-02 CC BY 4.0 paper + `fantastic-ml.com` leaderboard + Apache-2.0 `imbernoulli/fantastic-ml`, 48 expert-verified frontier ML research tasks + FanML-Alchemy); **CowAgent** (`zhayujie/CowAgent`, 🇨🇳 MIT `v2.3.0` multi-IM personal agent harness, renamed from `chatgpt-on-wechat`).

**~Changed**

- **Version pins & security backports** — Bumped **Qwen Code** `v0.29.10` → **`v0.30.0`** (2026-12-13, + `sdk-typescript-v0.1.52`; `qwen serve` ACP child sharding default 8/child, 128 live sessions/workspace, worktree sub-sessions, streaming cross-session search, persistent hook disabling), **Vercel AI SDK 7** `ai@7.1.4` → **`ai@7.1.5`** (2026-12-12, pre-output stream-error retries under `maxRetries`; verified Apache-2.0 `LICENSE`), **LiteLLM** `v1.113.0` → **`v1.113.4`** (2026-12-13, single-pod spend-ledger delivery & image-bound `fips_mode`), **Ollama** `v0.40.21` → **`v0.40.22`** (2026-12-05, MLX inactive-conversation disk paging/restore & local Apple Silicon `deepseek-v4.1-flash` requiring ≥300 GB VRAM / 512 GB Mac Studio), **RAGFlow** → **`v1.1.0`** (2026-12-07, UI redesign, +12 model / +3 web search providers, standalone single-process mode) and **Dify** `v1.17.0` → **`1.21.0`** (2026-12-11, built-in workspace MCP server, BYOA/A2A 1.0, breaking fail-closed `DIFY_AGENT_API_TOKEN`); added **`deepagents-code==0.2.24`** (2026-12-13) to **Deep Agents** (keeping LangGraph `1.3.3`) and **`v3.4.15`** (2026-12-12) 3.x authenticated-proxy `Authorization` header backport note to **FastMCP** (keeping `v4.2.9` current).
- **Deprecations, rebrands & ecosystem notes** — Marked **xAI `grok-voice-2.0` deprecated** (October 2026 release notes; upgrade to `grok-voice-3.0` / `grok-voice-latest` at the same `$0.08/min`, no shutdown date printed); updated **Coze (扣子)** → **TRAE 轻量版** (`https://lite.trae.cn/`, 2026-12-11 rebrand & domain migration with redirects ending 2027-01-07; Enterprise Standard/Flagship suspended new customers 2026-11-30 and end sales/renewals 2027-12-31, legacy Volcengine plans end 2026-12-31; distinct from `coze.com` and Apache-2.0 `Coze Studio`, with minimal watch-out note in Coze Studio entries); added **MiniCPM5-15B-A2.5B** CMO 2026 official gold certification (123/126, first IMO+CMO gold on-device model, NCSTI) and **ElevenLabs** Nov 16 acquisition of Tokyo voice AI lab **Kotoba Technologies** (unconfirmed press valuation omitted).
- **Pending / held out** — Kept unverified/blocked/prerelease/below-gate leads out of the catalogue: Fujitsu Kozuchi PHOTON 35B A3B (HTTP 429), Meta Muse UAE/GCC, Grok 4.8, Grok 1.6T, DeepSeek IPO, Kimi Flash, GLM-5.5, MiniMax MIM, Seedance 3.0, Nori, Naver Bird/Bud, Solon 1.0 Flash, ASSAY (code coming soon), Xiaomi MiMiMo (no weights/API), Huawei MindAgent, Tencent Hy4 GGUF/AngelSlim, ModelScope DevCon stats, prereleases, and below-gate Show HN repos.

### 2026-12-13 (PM) — Catch-up refresh: DeepInfer, llmfit, Vercel agent-desktop, Dexter-1 0.8B, Meta PSIVal, CoffeeBench v2, MAGI-2, ERNIE-Wizshot-R1, Seed TTS 3.0, Inkling 2 Mini Base, Bienenelfe-Mini, LongCat-2.5, JD JoyAI, HP Wolf for AI, Rex, Latent-Y/X3, Med-Sarashina, Datasette Agent, GitLab 19.6 MCP, PR #164 incorporation & PR #163 closure (en/zh/ja)

The catalogue grew from 1,419 to 1,439 entries in each language (+20 entries across foundation models, multimodal AI, agent economy, sandboxing, security, local runtimes, coding agents, benchmarks, computer use, personal agents, data agents and science/health), with matching updates across the 2026 AI Timeline and trilingual changelogs while preserving the same-day Decision Desk audit (`c59f996`). Resolved all open PRs (**#163** declined and closed; **#164** incorporated trilingually with verified adjustments, crediting `@staccDOTsol`, and closed), leaving 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models & multimodal** — **Inkling 2 Mini Base** (2026-12-11, Thinking Machines Lab Apache-2.0 pretrained multimodal base checkpoint on HF & Tinker, research-only — not for direct production chat); **Aleph Alpha Bienenelfe-Mini** (2026-12-12 under new `### Aleph Alpha`, Apache-2.0 11.9B/0.65B English–German research MoE, explicitly not for production/AI-system integration); **Meituan LongCat-2.5** (2026-11-02 under new `### Meituan (LongCat)`, 🇨🇳 proprietary API-only 1.6T/~48B native-multimodal 1M-context MoE, vendor-reported benchmarks); **MAGI-2** (2026-11-24, 🇨🇳 Sand.ai 480B/~28B audio-video model, 4–30 s 1080p 25 fps, API-only $0.08/s real-time & $0.05/s Batch, flagship weights promised not released, 114B Preview Apache-2.0); **ERNIE-Wizshot-R1 (文心一镜)** (2026-12-01, 🇨🇳 Baidu Qianfan proprietary reference-to-video 720P API, ¥0.157/s output-only without video input and ¥0.24/s summed input+output duration with video input); **Seed TTS 3.0 (`doubao-seed-tts-3.0`)** (🇨🇳 ByteDance Volcengine hosted HTTP/WebSocket streaming TTS with 3.0-only voice IDs and inline emotion tags).
- **Local runtimes, computer use, coding, sandboxing, security & economy** — **DeepInfer** (`deepseek-ai/DeepInfer`, 🇨🇳 Apache-2.0 offline inference for DeepSeek-V4.1-Flash on SM100 GPUs and Ascend 950 NPUs, 2026-12-12 ModelScope download commit, explicitly excluding KV cache/PD disaggregation/multi-replica LB); **llmfit** (`AlexsJones/llmfit`, MIT CLI/TUI hardware profiler & Kubernetes/Ray vLLM cluster planner); **Vercel agent-desktop** (`vercel-labs/agent-desktop`, Apache-2.0 `v1.4.1` accessibility-tree desktop CLI, C library and stdio MCP server); **Steelman Labs Dexter-1 0.8B** (`Steelman-Labs/dexter`, 2026-12-10 Apache-2.0 0.8B computer-use VLA cursor manipulator + MCP server & HF weights `SteelmanLabs/Dexter-1-0.8B`); **Rex (Superlogical)** (2026-12-03 GA macOS/iOS/iPadOS, Windows early access; Mitchell Hashimoto's `libghostty`-based multiplexer-first terminal for persistent coding-agent sessions, free proprietary binary); **HP Wolf for AI** (2026-12-09 HP Amplify hardware-enforced below-OS micro-VM containment; free Community Edition Dec 2026, commercial enterprise tier 2027); **GitLab 19.6 MCP Tool Governance & Audit Events** (GA MCP audit events, Beta group-level `Always Deny`/`Always Ask`/`Always Allow` MCP governance, Duo `/goal`); **Holosol SuperRPC & FTL** (`staccDOTsol/holosol-adapters`, PR **#164** community incorporation credited to `@staccDOTsol`, ⚠️ **Unverified**: new 2026-12-08/13 repos, operator-only telemetry at review, MIT adapters / `staccDOTsol/ftl` no SPDX license; Solana + 13 EVM chains x402 v2 JSON-RPC & 55-tool FTL composer on Official MCP Registry, dropping unverified PayAI Bazaar and conflicting 76/78 endpoint figures).
- **Benchmarks, personal, data & life sciences** — **Meta PSIVal** (Meta Superintelligence Labs long-horizon personal-agent research eval `v0`/`v0.2.5`, 37 scenarios, vendor-reported scores, no public code/weights/license, no printed publish date); **CoffeeBench v2** (`SakanaAI/CoffeeBench`, 2026-12-10 Apache-2.0 Sakana AI × KPMG AZSA LLC NeurIPS 2026 Evaluations & Datasets Track benchmark adding KPI-pressure circular-trading track, `arXiv:2606.16613`); **JD JoyAI (京东)** (🇨🇳 Dec 1 China invite-only beta / Dec 7 EN announcement, proprietary personal AI agent across JD and third-party apps); **Datasette Agent** (`datasette/datasette-agent`, Apache-2.0 LLM SQLite agent plugin for Datasette); **Latent Labs (Latent-Y & Latent-X3)** (`arXiv:2603.29727` + Dec 10 Latent-X3 zero-shot antibody design model, gated commercial platform, vendor-reported metrics); **SB Intuitions Med-Sarashina** (2026-12-08 closed joint-research Japanese medical LLM with Juntendo University, vendor-reported 0.950 IgakuQA text score, no public weights/API).

**~Changed**

- **Version pins & releases** — Bumped **Codex CLI** `rust-v0.177.1` → **`rust-v0.177.4`** (2026-12-12, aligning catalogue & Timeline with Scenario Guide; notes `rust-v0.177.3` making GPT-6.3 Astra the bundled default + Bedrock/Vertex availability), **OpenHands** `v1.53.0` → **`v1.54.0`** (2026-12-12, MIT; ACP SDK providers, Conversation limits default budget, self-hosted GitLab links, unsigned macOS caveat), **Hermes Agent** `v1.0.2` → **`v1.0.3`** (2026-12-12, MIT; ~372-PR rollup & Windows gateway drain on update), **OpenClaw** `v2026.12.8` → **`v2026.12.10`** (2026-12-12, MIT; GPT-6.3 Astra on ChatGPT sub via bundled Codex 0.177.3, `/think persistent` 24h deadline, 272K/1M + XHigh/Max; plus `v2026.12.9` sandbox-role automations, session-history search, Antigravity ACP & idle compaction across Frameworks and Personal Agents), **LangGraph** `1.3.2` → **`1.3.3`** (2026-12-12, deprecates v3 event streaming; `cli==0.5.1` unchanged), **FastMCP** `v4.2.8` → **`v4.2.9`** (2026-12-12, loopback Host/Origin HTTP 421 guard, Authplane auth, breaking issuer-keyed ID-JAG task-scope lookup change), **Qwen Code** `v0.29.9` → **`v0.29.10`** (2026-12-12, Web Shell active PR promotion & workspace extension defaults), **Grok Bot** `v1.10.0` → **`v1.11.1`** (2026-12-11, macOS Point and Chat; plus `v1.10.2` Team Bots/Settings), and pinned **Crush** **`v1.0.0`** (2026-12-10) with explicit **`FSL-1.1-MIT`** license note.
- **Platform updates, promotions & operational notes** — Added Dec 11 **OpenAI Healthcare model configurations** (`gpt-6.3-astra-healthcare`, `gpt-6.1-terra-healthcare`, `gpt-6-luna-healthcare`; promo through at least 2026-12-31) and `v1/organization/text_watermarking` Admin API; added Dec 11 **Claude Compliance API** project deletion (also deleting remote sessions); updated **StepFun Step 5** to reflect the verified **2026-12-01 official release** (`stepfun.com/news/step-5`, Alibaba Cloud Bailian `stepfun/step-5` ¥20/1M output, OpenRouter $1.00/$2.70 per 1M) while keeping the Oct 15 open-weight Preview distinct; promoted the **2026-12-02 9-company NIST PQC joint statement** (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle) with OpenAI + Anthropic primary links into Agent Security and the Timeline; noted **GitHub Copilot** GPT-6.3 Astra GA alongside scheduled Dec 14 removals; recorded **Preferred Networks (PFN)** Dec 11 unauthorized-access First Report (`pr20261211`, Preloca & Preferred Computing Platform suspended; PLaMo API/weights not listed as suspended). Confirmed **Formal** (`formal.ai`) was already catalogued (no duplicate added).
- **PR resolution & held pending** — Declined and closed PR **#163** (`Muart API`, `@Stark-Will`: undisclosed 44-PR/43-repo multi-product blast across 8+ products in 14h, contradicted "50+ / 3D" claim vs live 23-model catalogue with no 3D, wrong category, EN-only diff). Incorporated and closed PR **#164** (`Holosol SuperRPC & FTL`, `@staccDOTsol`) trilingually with verified corrections and `⚠️ Unverified`. Held unverified/blocked/secondary leads pending: **Microsoft MAI Code 2.1**, **GitHub Copilot Decision Models**, **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **Sciforium Solon 1.0**, **Grok 1.6T**, **MiniMax MIM**, **Kimi Flash / Kimi Work**, **Meta WhatsApp Dec 14 Instinct/Twin cutoff & Muse on Messenger**, **GLM-5.5**, **Huawei Ascend Conference**, **TRACE Act**, **Midjourney V9**, **Nori**, and below-gate repos (`dsh-leader-agent` 47★, `ampup-memory` 45★, Gitee `ai-berkshire` 0★).

### 2026-12-13 (Desk audit) — Veo preview shutdown, GPT-6.3 Astra long context, Gemini 4 Live prices, licence and modality cells

**~Changed**

- **Scenario Guide** — Short-video and video-generation defaults no longer start a new Gemini API pipeline on Veo 3.1 preview. Preview IDs `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` and `veo-3.1-lite-generate-preview` shut down on 2026-10-22; new Gemini API video work belongs on **Gemini Omni 1.2 Flash**, and Veo 3.1 GA is a pick only with Gemini Enterprise Agent Platform access. The short-video watch-out notes that the guide's sample still calls the shut-down preview ID ([Veo](https://aistudio.google.com/docs/veo), [deprecations](https://aistudio.google.com/docs/deprecations)). The terminal-agent option names latest stable **rust-v0.177.4** ([release](https://github.com/openai/codex/releases/tag/rust-v0.177.4)). The voice-agent and real-time-voice options cite paid audio at $3.00 per 1M tokens or $0.005 per minute in, and $12.00 per 1M tokens or $0.018 per minute out. The 2 December announcement post is not the price card ([pricing](https://aistudio.google.com/docs/pricing#gemini-4-live)). The 500K default now leads with **GPT-6.3 Astra** and **Claude Fable 5.2**, and one **GPT-6.3 Astra** option is added: 1,050,000-token context, standard $8/$40, above 272K input $16/$60, video via `video_read`, Pro and Ultrafast not supported. **GPT-6 Astra** remains a 1.05M model at a higher standard price ([6.3 model](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [guide](https://developers.openai.com/api/docs/guides/latest-model), [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)). The marketing-image watch-out uses the blog's stills prices, $0.015 (`fast`) and $0.030 (`quality`) per image at 1 MP ([FLUX 3.1](https://bfl.ai/blog/flux-3-1)). The three image watch-outs keep the deprecation: `gpt-image-2` and `gpt-image-2-2026-04-21` are Deprecated, shutdown date February 10, 2027, replacement `gpt-image-2.6-sunburst` or `gpt-image-2.6-flare` ([deprecations](https://developers.openai.com/api/docs/deprecations)).
- **Compare** — A2A transport is JSON-RPC 2.0 over HTTP/SSE, gRPC, and HTTP/REST ([spec](https://a2a-protocol.org/latest/llms.txt)). Gemma 4 E4B and 12B modality is text, image, and audio ([E4B](https://huggingface.co/google/gemma-4-E4B-it)). MiniCPM5-15B-A2.5B modality is text ([card](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)). Amazon Bedrock Gateway deployment is AWS managed (gated preview) ([user guide](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway-getting-started.html)). Portkey Gateway is MIT ([LICENSE](https://github.com/Portkey-AI/gateway/blob/HEAD/LICENSE)). Voxtral TTS is deprecated since 2026-10-31 under CC BY-NC 4.0, with successor Voxtral Mini TTS 3 ([model](https://docs.mistral.ai/models/voxtral-tts-26-03)). Gemini Omni 1.2 Flash notes that 1.1 routes here since 2026-12-10 ([deprecations](https://aistudio.google.com/docs/deprecations)). Seedance 2.5 native audio is a 30-second one-shot ([post](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)). Marker and Snyk Agent Scan are Apache-2.0 ([Marker LICENSE](https://github.com/datalab-to/marker/blob/HEAD/LICENSE), [Snyk LICENSE](https://github.com/snyk/agent-scan/blob/HEAD/LICENSE)). AWS Continuum's new supply-chain, threat, and agent capabilities are in preview ([article](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents)).
- **Anti-Picks** — The n8n Why cell follows the Sustainable Use License: internal business purposes or non-commercial or personal use, and distribution or provision to others only free of charge for non-commercial purposes ([LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)).
- **Left unchanged** — gpt-5 and o3 successor pages disagree, so those anti-pick rows stay. DeepSeek V4.1-Flash parameter counts disagree, so the local row stays. Mistral Small 4 active-parameter wording disagrees, so the 6B active cell stays.

### 2026-12-12 (Desk audit) — GPT-6.3 Astra picks, SGLang v1.0.0, Autopilot rename, Bedrock Gateway gated preview, compare-table corrections

**~Changed**

- **Scenario Guide** — The OpenAI-ecosystem hardest tasks name **GPT-6.3 Astra** (`gpt-6.3-astra`), and one option is added beside **GPT-6.2 Sol**. GPT-6.2 Astra stays sold at the same $8/$40 standard price with text and image only. On GPT-6.3 Astra, video is the `video_read` tool, not a native input, and Pro and Ultrafast are not supported. **GPT-6.2 Sol** stays the balanced model ([6.3 model](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [6.2 model](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol), [guide](https://developers.openai.com/api/docs/guides/latest-model)). The coding-model and complex-reasoning options now lead with **GPT-6.3 Astra**. GPT-6.3 Astra adds native audio, the Responses `video_read` tool, and persistent mode up to 24 hours. Those pages do not print 2026-12-11.
- **SGLang** — The local-serving option now points at the Latest release, **v1.0.0**. The release page prints 04 Dec and does not print a year. Upgrading from the 0.5 line, including v0.5.19, removes flags deprecated in 0.5, and admin routes need an admin API key ([release](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)).
- **Microsoft 365 Copilot Autopilot** — The three Scout scenario options are renamed to Autopilot, previously called Scout. As of 25 September 2026 the post still described Autopilot as expanding to private preview. The building option notes usage-based billing, separate from the user subscription licence. The preview is not described as ended ([announcement](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)).
- **Amazon Bedrock Gateway** — The automation-gateway and spend-alert options say the 1 December 2026 announcement put Bedrock Gateway in gated preview. They do not say the preview has ended ([news](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)).
- **Compare** — The Codex CLI in-depth models cell names **GPT-6.3 Astra**, **GPT-6.2 Sol**, and **GPT-6.1 Terra** ([Codex models](https://learn.chatgpt.com/codex/models.md)). Claude Opus 5.5 notes say Fast mode available; the research-preview label stays on Opus 5 ([fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)). Gemini 4 Neon and Hydrogen max output are `64K sync / 1M long decode` ([Neon](https://aistudio.google.com/docs/models/gemini-4-neon), [Hydrogen](https://aistudio.google.com/docs/models/gemini-4-hydrogen)). The image row names **Ideogram 4.6** (4.6 Non-Commercial under $1M annual revenue; code Apache-2.0; status current 4.6 Dev) ([4.6 Dev](https://ideogram.ai/models/4.6-dev/), [agreement](https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/)) and **Seedream 5.5**, with Seedream 5.0 Pro as the previous image model ([Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)). **FLUX 3.1 Image** links to the 3.1 post; the price cell is unchanged ([FLUX 3.1](https://bfl.ai/blog/flux-3-1)). Cherry Studio is AGPL-3.0 ([LICENSE](https://github.com/CherryHQ/cherry-studio/blob/main/LICENSE)). Hermes Agent is MIT ([LICENSE](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE)).

### 2026-12-11 (PM) — Evening refresh: GPT-6.3 Astra, Mini-Frontier-Lab, ZAYA1.5-8B-Diffusion, LingSante-3.1-flash, WeMM-Embedding-Omni, Grafana O11y-1/Gavel-1, AWS SA3, Runlayer/Conduct/Arcjet, Claude Cowork Dispatch retirement & PR #162 closure (en/zh/ja)

The catalogue grew from 1,392 to 1,419 entries in each language (+27 entries across foundation models, protocols, frameworks, security, LLM gateways, prompt programming/skills, web data, coding agents, simulation/world models, benchmarks, computer use, browser agents, personal agents, enterprise platforms, agent hosting, DevOps/SRE, science/health and evaluation), with matching updates across the Foundation Models API Compare table (+1 row + Gemini 4 cache-write notice), Embedding Models Compare table (+1 row), Scenario Guide GPT-6.3 Astra pointer, Anti-Picks deprecation table (+1 row for Claude Cowork Dispatch), 2026 AI Timeline and trilingual changelogs. Declined and closed parallel-blast PR **#162** (`CareerBoom MCP`, `@careerboomAI`; 126 PRs across 100+ repos in 2026-12-07..11, EN-only diff, 0-star docs/manifests repo for an auth-gated proprietary service), leaving 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models & embeddings** — **OpenAI GPT-6.3 Astra (`gpt-6.3-astra`)** (2026-12-11 flagship API + ChatGPT/Codex: 1.05M ctx / 922K in / 128K out, May 18 2026 cutoff, text/image/audio + `video_read`, beta persistent mode up to 24h+, `$8/$0.40/$40` standard / `$10` 30m & `$20` 12h cache writes / >272K `$16/$0.80/$60`, 3× ChatGPT Plus/Pro/Business usage, vendor-reported 25% faster API serving, Critical cyber / High bio & self-improvement, plus OpenAI's alignment caveat on continuing past warnings / acting beyond requests; added to Compare API table and noted in Scenario Guide); **ZAYA1.5-8B-Diffusion** (2026-12-10 Zyphra Apache-2.0 8.8B/1.3B self-speculative diffusion LM with day-0 vLLM support; vendor-reported 61.1% SWE-bench Verified & up to 2.1× speedup); **Literal Labs Whittle 9B** (2026-12-11 under new `### Literal Labs`, 1.58-bit ternary 9B VLM from `Qwen/Qwen3.5-9B`; explicitly flagged auto-gated non-OSI `literal-labs-non-production-1.0` — research/eval/personal only, not open-source and not commercial production); **Tencent WeMM-Embedding-Omni** (2026-12-09 `arXiv:2612.15097` under new `### Tencent (WeChat Vision)` + Embedding Models Compare row, 0.9B–35B-A3B omnimodal embeddings, 64–4096 dims, Apache-2.0 weights & Tencent-preamble Apache-2.0 code `LICENSE`).
- **Protocols, frameworks, security, gateways, skills & web data** — **Personal Agent Protocol (PAP)** (2026-10-06 Meta + Sierra draft open standard, newly adopted by Arcjet Dec 10); **Avernet** (`inclusionAI/Avernet`, 🇨🇳 Ant Group Apache-2.0 distributed multi-agent coordination platform; context/memory & cluster support planned, Ant Group production figures vendor-reported); **Security Architect Agent for AWS (SA3)** (`awslabs/security-architect-agent`, 2026-12-10 official AWS Apache-2.0 MCP server for AWS SRA alignment); **Runlayer** (2026-12-10 $90M Series B led by ICONIQ, commercial enterprise MCP/agent security control layer); **Arcjet** (`arcjet/arcjet-js`, Apache-2.0 SDKs + 2026-12-10 shadow AI discovery, MCP inventory, PAP identity, moderation & secrets/PHI suite); **OrcaRouter Lite** (`Continuum-AI-Corp/OrcaRouter-Lite`, MIT `v0.1.1` self-hosted BYOK LLM router & menu-bar gateway); **stitch-skills** (`google-labs-code/stitch-skills`, official Google Labs Apache-2.0 Stitch MCP skills), **sf-skills** (`forcedotcom/sf-skills`, official Salesforce Apache-2.0 Agentforce skills) and **khazix-skills** (`KKKKhazix/khazix-skills`, 🇨🇳 MIT 7-skill community pack); **World Monitor** (`koala73/worldmonitor`, AGPL-3.0 real-time global intelligence dashboard with REST API & MCP server).
- **Coding, simulation, benchmarks, desktop/browser, personal, enterprise, hosting, SRE, health & eval** — **Emdash** (`generalaction/emdash`, Apache-2.0 `v1.2.19` parallel Git-worktree coding-agent desktop app), **Cloudroom** (`davidondrej/cloudroom`, Apache-2.0 `gui-v199` isolated cloud sandbox runtime with Mac↔cloud session migration) and **Monocode** (`hardbeat920/monocode`, MIT `v0.16.0` native multi-CLI coding-agent GUI); **Atlas (World Labs)** (2026-12-08 `arXiv:2612.12474`, 14B autoregressive-diffusion world model via web/API; explicitly notes code/weights planned early 2027 and no license published yet); **Mini-Frontier-Lab (MFL)** (`facebookresearch/mini-frontier-lab`, 2026-12-10 `arXiv:2612.17333` CC BY-SA 4.0 paper / MIT repo, 29 8-GPU AI-research tasks, 3.4% best pass@1); **Open Computer Use (Qwen)** (`QwenLM/open-computer-use`, 🇨🇳 Apache-2.0 MCP desktop runtime, `cua-driver-rs-v0.31.0` prerelease 2026-12-11, development snapshot with unresolved macOS crash & unsigned Windows/Linux binaries); **Tencent BrowserSkill** (`Tencent/BrowserSkill`, 🇨🇳 MIT `cli-v0.6.0` logged-in browser bridge + `bsk mcp`, Firefox support merged 2026-12-11 not yet tagged); **LangBot** (`langbot-app/LangBot`, 🇨🇳 Apache-2.0 multi-IM chat agent platform); **Conduct** (2026-12-10 $100M Series B at $1.35B valuation, commercial enterprise IT agentic platform); **Encore Cloud SDK** (`encoredev/encore`, 2026-12-09 MPL-2.0 Cloud SDK + €6M seed+); **Grafana O11y-1 Flash** (2026-12-10 Apache-2.0 27B observability VLM); **LingSante-3.1-flash** (🇨🇳 2026-12-10 `arXiv:2612.16318`, Ant Group MIT 560B/25B 1M-ctx medical MoE, research/eval only — not a medical device); **Grafana Gavel-1 (Gavel-1 Flash 5B & Gavel-1 Nano 2B)** (2026-12-10 Apache-2.0 agent session judge models + hosted Private Preview).

**~Changed**

- **Official SDK, CLI & framework bumps** — Bumped **Claude Code** `v2.1.345` → **`v2.1.346`** (2026-12-11, macOS `sandbox.allowNewRepositories`, plugin uninstall warning, >50K background MCP file spilling, read-only self-binary sandbox), **Claude Agent SDK** TypeScript `v0.3.345` → **`v0.3.346`** & Python `v0.2.191` → **`v0.2.192`** (2026-12-11), **GitHub Copilot CLI** `v1.0.124` → **`v1.0.125`** (2026-12-11 stable; mid-turn ACP follow-ups, `copilot sessions list --json`), **Microsoft Copilot SDK** `v2.0.11` → **`v2.0.12`** (2026-12-11 stable; opt-in image generation config GA, GPT-6.1 Terra research default, .NET `GHSA-jhxf-6qff-p2jg` fix), **Pydantic AI** `v2.80.0` → **`v2.81.0`** (2026-12-11; `BedrockAgentCoreSandbox`, Pax live plugin loading, deprecates `clai`), **CrewAI** `1.15.51` → **`1.15.52`** (2026-12-11; conversational agents graduate from experimental, `crewai flow states`), **Agno** `v3.3.2` → **`v3.3.3`** (2026-12-11; `MCPTools(pause_on_elicitation=True)`, `agno[msteams]`, durable-queue resume), **LangGraph CLI** **`cli==0.5.1`** (2026-12-11 while keeping LangGraph library at **`1.3.2`**), **Qwen Code** **`v0.29.9`** (2026-12-10) and **MCP Python SDK** **`v2.3.0`** (2026-10-02).
- **Platform updates, pricing notices & retirements** — Added **Gemini 4 cache-write pricing notice** (announced 2026-12-11, effective **2027-01-12**: `1.25×` base input rate, min 5-min TTL for `0.05×` read discount, per-request `cache_control` opt-out; explicit caching stays unsupported on Gemini 4); recorded **Claude Cowork Dispatch retirement** (2026-12-11) in Anti-Picks & Timeline and **Claude status-page request-based uptime measurement** (2026-12-11) in Timeline; enriched **Sakana Fugu** with the Dec 11 **Sakana AI × Hitachi strategic alliance** (`Sakana Fugu Cyber` + `Sakana Sawara`), **Perplexity Agent API** with its Dec 10 GA **managed Chrome browser tool**, **Kilo Code** with **Kilo Desktop** (GA 2026-11-17, `1.0.1` 2026-12-07; noting `Kilo-Org/kilo-desktop` is `NOASSERTION`, not MIT), **Qwen-SVG** with `arXiv:2612.15631` (CC BY 4.0 paper only) & **CodeAudio** while strictly retaining no weights/code/API/LICENSE, and **MiniMax Code** with `arXiv:2612.13801` (vendor-attributed 57%-fewer-tokens report).
- **PR resolution, omissions & held pending** — Declined and closed PR **#162** (`CareerBoom MCP`, `@careerboomAI`) per `CONTRIBUTING.md` parallel-submission, trilingual-sync and verifiability rules (126 PRs across 100+ repos in 5 days, EN-only diff, 0-star docs-only repo for an auth-gated service). Omitted **Goodfin MCP** (promotional press release for a proprietary wealth connector lacking independent technical substance/adoption), community derivative **Qwen4-35B-A3B-Unbound**, and below-gate/unverified-spike repos (**Hronika** 6★, **OpenMachine** 54★, **Ampup Memory** 33★, **Dossier** 2★, **all-uncensored-ai** 1-day unverified star spike). Held pending unverified/blocked/beta leads: **MiniMax MIM** (`minimax.cn/news/mim` TLS EOF & invite-only beta without model card), **Fujitsu Kozuchi PHOTON 35B A3B** (`global.fujitsu` HTTP 429 rate-limited), **Kimi Flash / Kimi Work 3.2.33** (absent from `platform.kimi.com/docs/changelog`), **Meta WhatsApp Dec 14 third-party AI cutoff / Instinct**, **Meta Muse on Messenger**, **9-company PQC statement**, **`llama.cpp` / `n8n` secondary CVE digests**, **Atria Dawn Preview**, **Pomelli**, **Xiaomi MiMiMo** (architecture paper only), **ByteDance Seedance 2.6/3.0**, **Shoal / Demi / Pi Bot**, **TRACE Act**, and prior AM-held items/prereleases.

### 2026-12-11 (Desk audit) — Qwen4-Max translation pick, Fable 5.2 long context, license cells, MAI Realtime billing, Sora video replacement

**~Changed**

- **Scenario Guide** — The translation and localization option names **Qwen4-Max** (`qwen4-max`), Alibaba's current flagship. Qwen3.8-Flash is the cost-first model, and downloadable Qwen3.8 weights are not this flagship ([qwen4-max](https://www.alibabacloud.com/help/en/model-studio/qwen4-max), [text generation](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/); checked 2026-12-11). The long-context Fable option names **Claude Fable 5.2** (`claude-fable-5-2`, 1M context, released 2026-11-09). Fable 5.1 remains listed with a 1M window and is a different model ([Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview), [models overview](https://platform.claude.com/docs/en/models/overview); checked 2026-12-11).
- **Compare** — The Open Interpreter row is a coding agent for low-cost models; computer use is a QA skill; the license is Apache-2.0; the boundary is a native OS sandbox on macOS, Linux, and Windows ([LICENSE](https://github.com/openinterpreter/open-interpreter/blob/main/LICENSE), [README](https://github.com/openinterpreter/open-interpreter/blob/main/README.md)). OpenClaw license cells in the personal-assistant and self-hosted tables are MIT ([LICENSE](https://github.com/openclaw/openclaw/blob/main/LICENSE)). R2R is MIT ([LICENSE.md](https://github.com/SciPhi-AI/R2R/blob/main/LICENSE.md)). Screenpipe uses a commercial license; see the repo LICENSE.md ([LICENSE.md](https://github.com/screenpipe/screenpipe/blob/main/LICENSE.md)). TensorRT-LLM is Apache-2.0 plus the NVIDIA Software License Agreement on listed kernels ([README](https://github.com/NVIDIA/TensorRT-LLM/blob/main/README.md), [LICENSE](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE)). The MAI Realtime 1 note says the limited-access Foundry preview is not billed until public preview, the base price is $0.01 per audio minute once billed, and reasoning is billed separately ([post](https://microsoft.ai/news/introducing-mai-realtime-1/)).
- **Anti-Picks** — The Sora API Use Instead cell names **Kling 3.0**, **Gemini Omni 1.2 Flash** on the Gemini API, or **Veo 3.1** only on Gemini Enterprise Agent Platform. Gemini API Veo 3.1 preview model IDs shut down on 2026-10-22 ([deprecations](https://aistudio.google.com/docs/deprecations), [Veo](https://aistudio.google.com/docs/veo)).

### 2026-12-11 (AM) — Morning refresh: MCP Servers v2.8.0 security fixes, Anthropic Model 7 risk updates & Working Paper 2026-04, Microsoft MAI wave, Upstage Solar Mini 4.5, Inco Splash / DFlash 2, NVIDIA Sigma & UserSim, Exgentic, Project Chrysalis, GitHub Copilot Dec 10 wave, CN releases & PR #161 closure (en/zh/ja)

The catalogue grew from 1,371 to 1,392 entries in each language (+21 entries across foundation models, multimodal AI, frameworks, tool integration, security, local runtimes, coding agents, physical AI, simulation, benchmarks, DevOps/SRE, evaluation and papers), with matching updates across the Voice & Audio Models Compare table (+2 rows), Document Parsing Compare row, Scenario Guide Codex pin, Anti-Picks OpenAI shutdown annotations, 2026 AI Timeline and trilingual changelogs. Declined and closed promotional multi-list blast PR **#161** (Floo; 562 PRs in 2026-12-09..11 across 100+ repos per `CONTRIBUTING.md`), leaving 0 open PRs and 0 open Issues.

**+Added**

- **Foundation models & multimodal** — **Microsoft MAI Ignite/Dec wave** (5 models under `### Microsoft (MAI)`): **MAI Transcribe 2.5** (2026-12-03, 65 langs, up to 10K keywords, `$0.10`/audio-hour, <6 s/h vendor-reported), **MAI Code 2 & MAI Code 2 Flash** (2026-11-17), **MAI Cyber 2 Flash** (2026-11-17, vendor-reported 92.3% CyberGym-E2E vs GPT-6 Astra 91.5% at <2% cost/task), **MAI Realtime 1** (2026-11-17, speech-to-speech from `$0.01`/audio-min; added alongside MAI Transcribe 2.5 to Voice & Audio Compare table) and **MAI Image 2.7 & MAI Image 2.7 Flash (+ Canvas)** (2026-11-17, Microsoft Foundry public preview, ~`$35`/1,000 images); **NVIDIA Nemotron-Labs-Sigma (3B / 8B)** (2026-10-05 HF weights / `arXiv:2610.02665`, NeurIPS 2026 showcase, continuous-space diffusion LMs under `nvidia-nemotron-open-model-license`); **Upstage Solar Mini 4.5 (`solar-mini-4-5`)** (2026-12-03 GA under new `### Upstage` subheading, 34B/3B MoE, 524K input, `$0.10/$0.40` per 1M, 90% promo through 2026-12-15 UTC, vendor-reported benchmarks); **SenseNova-Realita V1.0** (🇨🇳 2026-12-10 SenseTime streaming audio-video digital human, up to 24h continuous, Apache-2.0 code / separate checkpoint terms).
- **Frameworks, local runtimes, tools, security & coding** — **JiuwenSwarm (WorkSwarm)** (`openJiuwen-ai/jiuwenswarm`, 🇨🇳 Apache-2.0, `v0.2.10`, 8.2K+ stars, Leader/Teammate swarm, Swarmflow, MoA orchestration, A2A/E2A/MCP & IM channels); **Inco Splash (`incoai/splash`) & Inco AI** (Apache-2.0 Apple Silicon inference engine + $45M seed announced 2026-12-08); **DFlash / DFlash 2 (`z-lab/dflash`)** (MIT block-diffusion parallel speculative drafter for SGLang/vLLM/MLX, `arXiv:2602.06036`); **GitHub Issue Artifacts (`gh issue artifact`)** (2026-12-10 GA across Free/Team/Enterprise Cloud; GHES 3.25; data residency early 2027); **GitHub Desktop 4.0** (2026-12-10 GA per-account authorship & Copilot-assisted commits); **Anthropic Alignment & AI R&D Risk Report Updates ("Model 7")** (2026-12-10 RSP risk update raising automated AI R&D risk `low` → **`uncertain`** while misalignment stays `low`, next frontier pretraining delayed until January); **GitLab work-item `ai-context` block (MR !240378)** (merged 2026-07-08 in GitLab 19.2, community prompt-injection discussion 2026-12-10; factual security caveat for hidden HTML agent instructions).
- **Physical AI, simulation, benchmarks, SRE, evaluation & papers** — **OpenETA / ETA0-27B** (`OpenMOSS/OpenETA`, 🇨🇳 2026-11-30 / v2 2026-12-08, Apache-2.0 27B embodied task agent + ~1.92B DFlash2 draft weights for single RTX 5090 vLLM serving); **Real2Worlds2Real** (`arXiv:2611.31098`, 2026-11-23 paper-only agentic Real2Sim2Real framework, no public code repo confirmed); **Exgentic & Open Agent Leaderboard** (`Exgentic/exgentic`, Apache-2.0 IBM Research NeurIPS 2026 evaluation framework & leaderboard, `arXiv:2602.22953`); **Google Cloud Project Chrysalis** (2026-10-22 research reference architecture for governed self-evolving SRE remediation; outage metrics explicitly qualified as simulated); **NVIDIA NeMo User Sim** (`NVIDIA-NeMo/UserSim`, Apache-2.0 NeurIPS 2026 census-grounded user simulator); **Anthropic Working Paper No. 2026-04: *Recursive Self-Improvement and the Pace of AI Progress*** (2026-12-10, authors' views + companion `acceleration-in-ai-capabilities`). Added **Ai2 next Olmo (72.6B / 4.1B MoE)** NeurIPS 2026-12-10 preview to Timeline only (explicitly no weights released).

**~Changed**

- **Security & version pins** — Bumped **MCP Reference Servers** `v2.7.0` → **`v2.8.0`** (2026-12-11, security release: `mcp-server-fetch==2026.12.11` fixing `GHSA-hv7x-73r7-c6pf` and completing `GHSA-3xw7-4r9f-3qf8`, `@modelcontextprotocol/server-filesystem@2.4.3` completing `GHSA-xchx-7969-4mm4`, `mcp-server-git==2026.12.11` deferring to Git `safe.directory` & marking `git_merge`/`git_checkout` `destructiveHint: true`), **Claude Code** `v2.1.341` → **`v2.1.345`** (2026-12-10), **Claude Agent SDK TypeScript** `v0.3.341` → **`v0.3.345`** (2026-12-10) and **Python** `v0.2.190` → **`v0.2.191`** (2026-12-10, PyPI-only tag), **OpenAI Codex CLI** `rust-v0.176.0` → **`rust-v0.177.1`** (2026-12-11, features in `rust-v0.177.0`; updated catalogue and Scenario Guide pin), **OpenClaw** `v2026.12.7` → **`v2026.12.8`** (2026-12-10, 115-PR stability/security patch rejecting `?token=` media auth, requiring `operator.admin` on `/pair`, blocking local Gateway preview ports & raising Node MCP inventory past 128 tools), **OpenHands** `v1.52.0` → **`v1.53.0`** (2026-12-11, Automate custom event sources edit/delete) and **Hermes Agent** `v1.0.0` → **`v1.0.2`** (2026-12-11, omitted desktop builds & `hermes import` path limits).
- **Platform enrichments & shutdown-day reconciliation** — Reconciled **OpenAI `gpt-5` family (`gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`) & `o3` / `o3-pro`** 2026-12-11 live state across Foundation Models, Anti-Picks and Timeline (`developers.openai.com/api/docs/models/all` now labels all six **Shut down**, while `developers.openai.com/api/docs/deprecations` still lists them under Upcoming as `Deprecated`); enriched **OpenAI ChatGPT Dots** with its 2026-12-02 GA expansion to ChatGPT Plus worldwide + EEA/UK/Switzerland; enriched **GitHub Copilot** with Dec 10 **Programmatic tool calling** (public preview) and **Image generation GA** (GPT Image 2.5 Flare); enriched **PaddleOCR** (`v3.8.0`) and the Document Parsing Compare row with **PaddleOCR-VL-1.8** (`arXiv:2612.04209`, 0.9B + `PP-DocLayoutV4`, +8 ethnic-minority scripts); repaired 2 newly broken 404 URLs on **ROLL** (`github.com/alibaba/ROLL` & `v0.4.0` returned 404 on 2026-12-11 → redirected to `arXiv:2506.06122`).
- **PR resolution & held pending** — Declined and closed PR **#161** (`Floo`, `@pdonohoe02`) under `CONTRIBUTING.md` parallel-submission policy (1,080 total PRs / 562 Floo PRs in 2026-12-09..11 across 100+ repos; `getfloo/floo-cli` 1 star). Held below-gate / unverified / prerelease leads out of the catalogue: **Acestes Agent** (`BradPerbs/acestes-agent`, 81 stars, non-OSI fair-code, proactive V2EX lead below 100-star gate), **MAI Code 2.1** (no `microsoft.ai` primary release), **Kimi Work** Dec 11 expansion (`kimi.com/work` redirects to SPA, secondary-only), **Kimi Flash**, **LogicOrigin**, **Helm.ai Open Box**, **PyRUA-Coder 1.0**, **GoodCodeBench**, **Dotmail / Dots calling**, **Grok 4.8**, **GPT-6.3 Astra**, **Fujitsu Kozuchi PHOTON 35B A3B** (HTTP 429), **Midjourney V9**, **Nori SuperNori**, **Agent Arena**, **CAICT 方升**, **Meta Muse on Messenger**, **Instinct RCS**, and prereleases (`Codex rust-v0.178.0-alpha.*`, `OpenClaw v2026.12.9-beta.3`, `Copilot CLI v1.0.125-*`, `Gemini CLI` nightlies, `Graphiti v1.0.0rc1`, `Vercel ai@6.0.346`).

### 2026-12-10 (PM) — Evening refresh: Claude Duet, Gemini Transcribe 1 / Live 1, AlphaFold Kinome, Qwen-SVG, Ling-3.2-flash, Nanbeige4.3-3B, DeerFlow 2.0, A2UI 1.0, Cloudflare Search for Agents, ibisOffice, CivBench & Dec retirements (en/zh/ja)

The catalogue grew from 1,354 to 1,371 entries in each language (+17 entries across foundation models, multimodal, protocols, frameworks, tool integration, web search/data, physical AI, benchmarks, personal agents, science/health, learning resources and Chinese ecosystem), with matching updates across the Voice & Audio Models Compare table (+2 rows), Scenario Guide pins, the 2026 AI Timeline and trilingual changelogs. Open PRs (0) and open Issues (0) were verified clear.

**+Added**

- **Personal agents, multimodal & science** — **Claude Duet** (2026-12-10, out of research preview, no waitlist; Pro/Max/Ultra/Team excl. EEA/UK/Switzerland; auto-enables on Team **2026-12-17**), **Gemini Transcribe 1 (`gemini-transcribe-1`)** (2026-12-10 GA batch ASR: up to 8h, 93 langs, 15-min 8-speaker diarization, `$1.25/$7.50` per 1M ≈ `$0.0032/min`, 37% lower than `3.5-transcribe`, free tier improves Google products), **Gemini Transcribe Live 1 (`gemini-transcribe-live-1`)** (2026-12-10 GA streaming ASR: 88 langs, 8/16 kHz PCM, 10-min sessions, `$2.50/$15.00` per 1M ≈ `$0.0064/min`, +2 rows in Voice & Audio Compare table), **QVAC TranscribePsy2** (2026-12-10 Tether AI Research on-device `0.6B` & `250M-EU-sub` ASR with explicit HF `Apache-2.0` vs blog "research and educational purposes" license tension & vendor-reported WER), **Qwen-SVG** (2026-12-09/10 Alibaba research report & samples only — explicitly marked no weights, no inference code, no API, no LICENSE file), **Volcengine Knowledge Video Agent** (Volcengine Ark Managed Agents `knowledge-video` session/SSE API orchestrating DeepSeek, Seedream & Seedance) and **AlphaFold Kinome** (2026-12-10 DeepMind + EMBL-EBI >150M non-commercial predictions across 6 species + Google Antigravity Science Skill; weights not open-sourced).
- **Models, protocols, frameworks, tools, web data, physical AI, benchmarks & playbooks** — **Ling-3.2-flash** (2026-12-08 Ant Group MIT 560B/25B native-multimodal MoE, 1M ctx, FP8 weights ~575 GB / 8×141 GB-class GPU floor), **Nanbeige4.3-3B** (2026-12-08 Apache-2.0 Looped Transformer, 3B non-embedding / ~4.17B total safetensors, requires `trust_remote_code=True`), **Seed-Evolving (`doubao-seed-evolving`)** (ByteDance rolling Volcengine Ark agent/coding model ID; first released 2026-06-23, latest tuning 2026-11-05), **Google A2UI 1.0** (2026-11-11 GA Apache-2.0 open generative UI protocol & native renderers), **DeerFlow 2.0** (ByteDance MIT SuperAgent harness; 2.0 rewrite 2026-02-28, `v2.2.0` 2026-11-04), **Cloudflare Search for Agents** (2026-11-25 GA one-toggle `/.well-known/search` Markdown API over `GET`/HTTP `QUERY`), **ibisOffice** (`ibisjp/ibis-office`, 🇯🇵 AGPL-3.0 `v0.8.11` Rust/GPUI office suite with built-in stdio/HTTP MCP server), **SageVLA-A2** (🇨🇳 ⚠️ Unverified; 2026-12-03 Shanghai AI Lab `arXiv:2612.06090`, `CC BY-NC-SA 4.0` base weights & `NOASSERTION` code repo), **CivBench (`civ6-mcp`)** (MIT NeurIPS 2026 76-tool MCP long-horizon benchmark, `arXiv:2609.02459`) and **Anthropic *Unhobbling Agent Harnesses*** (2026-12-08 playbook by Lance Martin on `claude.dev` with `harness-audit` / `prompt-audit`).

**~Changed**

- **Version pins & platform updates** — Bumped **LangGraph** `1.3.1` → **`1.3.2`** (2026-12-10, `TranscriptChannel` in Pregel, `meteorjson`, `langgraph-sdk>=0.4.16`), **OpenAI Codex CLI** `rust-v0.175.0` → **`rust-v0.176.0`** (2026-12-10, direct-to-user approval default, archived-chat search/restore, multi-image paste, keeping `rust-v0.175.0`'s `codex cloud`/`apply` removal intact), **OpenHands** `v1.51.0` → **`v1.52.0`** (2026-12-10, extensions Marketplace & team filters, keeping Agent Canvas beta note), **goose** (`aaif-goose/goose`) `v1.62.0` → **`v1.63.0`** (2026-12-10, Claude Sonnet 5.5 Anthropic default, lean ACP binary & rustls PQ key exchange, across catalogue and Scenario Guide pins) and **LiveKit Agents** `1.8.0` → **`livekit-agents@1.9.2`** (2026-12-10, Gemini Live Translate & Transcribe 1 / Live 1 support); updated **GitHub Copilot CLI `v1.0.124`** (2026-12-09) from stale "pre-release" wording to **stable** (keeping the Linux Computer Use unsandboxed-Chromium-as-root caveat); added next target spec **`2027-03-30`** (March 30, 2027) to **MCP Predictable Release Cycle** (keeping shipped spec `2026-07-28`); updated **Exa** with its **$500M Series D at $7B valuation** (2026-12-09).
- **Deprecations, link fixes & lifecycle corrections** — Corrected **`gemini-omni-1.1-flash`** deprecation in AI Studio selection and auto-routing to `gemini-omni-1.2-flash` effective date from `2026-12-03` → **`2026-12-10`** (`changelog.md`); recorded **QwenCloud `decision-model-preview`** end of service on **2026-12-14** (announced 2026-11-28, no replacement named); recorded **Moonshot `kimi-k2.6`**, **`kimi-k2.7-code`** and **`kimi-k2.7-code-highspeed`** closure to new registrations and expected full API shutdown at the **end of December 2026** (pre-Nov-1 accounts retained until shutdown); recorded **Tencent `hy4-preview`** alias retirement on **2026-12-07** (auto-switches to `hy4`); repaired 2 newly broken 404 URLs (**Microsoft Copilot Studio** → `learn.microsoft.com/en-us/microsoft-copilot-studio/` and **OLEG x402 Audit Tools** → `x402.fored.id/llms.txt` after `foredstudio/oleg-x402-tools` returned 404).
- **Not added / held pending** — Held below-gate proactive OSS repos **Marionette** (`nt-cubic/Marionette`, 46 stars), **AnonHub** (`awoaCrim/AnonHub`, 10 stars) and **SWE-Chain** (`CUHK-ARISE/SWE-Chain`, 17 stars) per `CONTRIBUTING.md` proactive curation criteria; kept unverified/blocked leads out of the catalogue (Grok 4.8, Fujitsu Kozuchi PHOTON 35B A3B [HTTP 429], Midjourney V9 [403/login], Nori SuperNori [403], Agent Arena [Cloudflare], Meta Muse on Messenger, Instinct RCS, Rivian 2027, ChatGPT Dots calling / Dotmail, DeepSeek IPO rumor, US House bill tweet, Simplefold2, Phai-A1-35B-1M [unconfirmed license], CAICT 方升 [WeChat captcha], OpenSandbox AAIF, Juice-1, MiniMax M4 open weights, GLM-5.5, Codex `rust-v0.177.0-alpha.7`/`rust-v0.178.0-alpha.1` prereleases).

### 2026-12-10 (Desk audit) — Current model defaults, DeepSeek vision and peak hours, Qwen4, Gemini 4 Carbon, anti-pick replacements

**~Changed**

- **Scenario Guide** — Complex reasoning now compares **GPT-6.2 Astra**, **Claude Fable 5.2**, **Claude Opus 5.5**, **GPT-6.2 Sol** and **Gemini 4 Carbon**. The coding baseline is **GPT-6.2 Sol**, with harder tasks on **GPT-6.2 Astra** or **Claude Fable 5.2**. OpenAI ecosystem defaults move to **GPT-6.2 Sol** and **GPT-6.2 Astra**. Anthropic names **Claude Fable 5.2** (`claude-fable-5-2`). Gemini ecosystem defaults move to **Gemini 4 Hydrogen**, **Gemini 4 Neon** and **Gemini 4 Carbon** ([latest model](https://developers.openai.com/api/docs/guides/latest-model), [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), [fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode), [choosing a model](https://aistudio.google.com/docs/choosing-a-model); checked 2026-12-10).
- **DeepSeek peak hours** — The inexpensive-inference, cheapest tool-calling and minimize-API-cost lines now state peak as 01:00–04:00 and 06:00–10:00 UTC, Monday through Friday, excluding Chinese public holidays. Weekends and those holidays are fully off-peak ([pricing](https://api-docs.deepseek.com/quick_start/pricing/); checked 2026-12-10).
- **Qwen4** — Chinese-language and Chinese-market defaults name **Qwen4-Max** (`qwen4-max`). The MIT/Apache and self-hosted permissive scenarios add **Qwen4-35B-A3B** (Apache-2.0; the card stores 35B plus 20B n-gram embeddings and 2B MTP) ([text generation](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/), [weights](https://huggingface.co/Qwen/Qwen4-35B-A3B); checked 2026-12-10).
- **Compare** — Added a **Gemini 4 Carbon** API row ($4.00 / $20.00, cached input $0.20, not on the free tier). GPT-6.1 Terra notes now state cached input $0.05 and the above-272K multiplier (2× input/cache, 1.5× output). DeepSeek V4.1-Flash modalities are text and image on the API, local and Chinese tables. The local Qwen4 modality adds video. GLM-5.4 adds video and file. GLM-5.3-Flash context is 1M. Veo 3.1 records the Gemini API preview shutdown on 2026-10-22. The image row names `gpt-image-2.6-sunburst` / `gpt-image-2.6-flare` ([Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon), [OpenAI pricing](https://developers.openai.com/api/docs/pricing), [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/), [Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B), [Z.ai pricing](https://docs.z.ai/guides/overview/pricing), [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash), [Veo](https://ai.google.dev/gemini-api/docs/veo), [image generation](https://developers.openai.com/api/docs/guides/image-generation); checked 2026-12-10).
- **Anti-Picks** — `o3` maps to `gpt-6.2-sol`, `o3-pro` to `gpt-6.2-sol` with `reasoning.mode: pro`, and `o4-mini` to `gpt-5.6-terra`. The `gpt-5` family maps to `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna` and `gpt-6.2-sol` with `reasoning.mode: pro`. Sonnet 4.5 retired on Anthropic-operated platforms on 2026-11-30 and remains a deprecated model on Amazon Bedrock (`bedrock-runtime`) ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations), [Anthropic deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations); checked 2026-12-10).

### 2026-12-10 (AM) — Morning refresh: Google AI Ultra coding-agent pilot, FLUX 3.1 Video, Ideogram 4.6 Dev, Magenta RealTime 3, SPECTER3, CN/JP models, local runtimes & Dec 11 ChatGPT retirements (en/zh/ja)

The catalogue grew from 1,323 to 1,354 entries in each language (+31 entries across foundation models, multimodal, protocols, IDEs, tools, security, local runtimes, web data, coding agents, physical AI, simulation, benchmarks, browser agents, personal agents, enterprise platforms, AI research tools and papers), with matching updates across the Embeddings Compare table, the 2026 timeline, `README.ja.md` grammar/badge parity fixes, and trilingual changelogs.

**+Added**

- **Models, multimodal & research** — **NVIDIA Nemotron 4 (Super/Ultra/Lightning) & Nemotron 3.5 Decision** (GTC Washington, D.C. Dec 1 announcement/roadmap; Nemotron 4 Super early 2027), **Swallow LLM (`GPT-OSS-Swallow` & `Qwen3-Swallow`)** (Institute of Science Tokyo / AIST, Apache-2.0), **NEC cotomi v3** (selected for Japan Digital Agency "Gennai" trial), **ZGCM-1.5-27B** (🇨🇳 Apache-2.0, `arXiv:2612.09708`, with benchmaxxing caveat), **SenseNova U1.6 8B** (🇨🇳 Apache-2.0 unified MoT image self-correction), **FLUX 3.1 Video** (2026-12-09, BFL multi-reference video-with-sound API), **Magenta RealTime 3** (2026-12-08, 2.3B live music accompaniment, Apache-2.0 code / CC BY 4.0 weights), **SPECTER3** (2026-12-08, Ai2 Apache-2.0 scientific/patent embeddings + Embeddings table row), **Workspace Models** (CoRL 2026, `arXiv:2609.20820`) and **Anthropic pretraining-data misalignment note** (2026-12-09).
- **Coding, IDEs, local runtimes, tools, protocols & web data** — **Google AI Ultra Third-Party Coding Agents Pilot** (Dec 9, 2026 – Jan 9, 2027, 7 partners, personal Ultra only), **Orca** (`stablyai/orca`, MIT coding-agent fleet orchestrator), **Qoder (Qoder CN)** (🇨🇳 `0.6.1`–`0.6.8` proprietary agent workspace), **OpenDesign** (`nexu-io/open-design`, Apache-2.0 collaborative AI design workspace), **Magnitude** (`magnitudedev/magnitude`, Apache-2.0 GPU/RAM/SSD local Rust inference engine), **mcpfs** (`openai/mcpfs`, Apache-2.0 Linux FUSE/virtio-fs MCP developer demo), **sculta** (`wrong-nebula/sculta`, GPL-3.0 Rust B-rep 3D MCP engine; `forma` redirects here) and **Agent Reach** (`Panniantong/Agent-Reach`, MIT, with Chrome login-copy, unofficial-scraper & PyPI collision caveats).
- **Security, physical AI, simulation, benchmarks, browser, personal & enterprise** — **NVIDIA Model Risk Bench** (Dec 1, with Microsoft & Open Secure AI Alliance), **Microsoft "AI Safety Can't Wait"** (Dec 8 policy white paper), **Decepticon** (`BitterSecurity/Decepticon`, Apache-2.0 authorized red-team agent), **ARTEX** (`BaaRai/ARTEX`, AGPL-3.0 authorized pentest continuation; `Autumn-27/ARTEX` is 404), **Kairos 3.2 / 开悟世界模型 3.2** (🇨🇳 Apache-2.0 14B WAM, `arXiv:2612.00978`), **Neso (Robot-Use Agent)** (🇨🇳 ⚠️ Unverified; Apache-2.0 HF weights, code repo lacks LICENSE, `arXiv:2612.02557`), **SceneSmith** (MIT, ICML 2026 Spotlight, `arXiv:2602.09153`), **StepShield** (NeurIPS 2026 temporal guardrail benchmark, `arXiv:2601.22136`), **Karpo Decision 27B Act + `karpo-browser`** (Apache-2.0 System-1/2 browser stack, self-run 84% Browserbase v2), **Meta Muse (Personal AI Agent)** (EU GA Dec 7 in app & WhatsApp), **LobsterAI** (🇨🇳 MIT NetEase Youdao desktop agent bundling DeepSeek Harness), **AutoWonder** (🇨🇳 Alibaba Cloud MIT software-delivery platform, `1.4.1`) and **NEC cotomi Agent** (GA SaaS on Microsoft Marketplace).

**~Changed**

- **Platform, model & SDK updates** — Enriched **Google Workspace Gemini Agent & Minis** with Dec 9 CEO-post details (admin opt-in Claude Opus 5.5 / Sonnet 5.5 today, OpenAI preview next week, attributed Knowledge Catalog claims & Databricks/Snowflake preview); updated **Google AI Ultra** with the Dec 9–Jan 9 coding-agent pilot; enriched **Nano Banana 3** with official Gemini API Promptable Dense Visual Perception (instance segmentation, metric depth, 3D surface normals) & direct 2K/4K/8K upsampling; added **Ideogram 4.6 Dev** (Dec 9, 9.3B open weights under Ideogram 4.6 Non-Commercial Model Agreement <$1M revenue, Apache-2.0 code); added Dec 9 **GitHub Copilot** updates (code review severity filters GA & Office canvas editing preview); moved **Grok Bot** `v1.9.0` → **`v1.10.0`** (Dec 9); added **Unified Claude CMEK GA** (Dec 9) under Claude Security Center; updated **Mastra** `@mastra/core@1.88.0` → **`1.89.0`** (Dec 10), **LangGraph** `1.3.0` → **`1.3.1`** (Dec 10), **OpenClaw** `v2026.12.6` → **`v2026.12.7`** (Dec 9, keeping `41→42` DB backup warning), **OpenAI Go SDK** `v4.4.0`, **OpenAI Java SDK** `v5.0.1`, **Superpowers** `v6.3.0` → **`v7.0.2`**, and enriched **Agents' Last Exam (ALE)** with `rdi-berkeley/agents-last-exam` & `arXiv:2606.05405`.
- **Deprecations & quality fixes** — Recorded the **2026-12-11** **ChatGPT Advanced/Standard Voice** picker retirement (live video/screen-share & Read Aloud exceptions; not an API shutdown) and **Custom GPTs** retirement (FedRAMP/approved Enterprise deferrals through **2027-02-28**; plugins migration, custom actions not transferred); removed stale static `103,000+ stars` prose on **Ponytail**; reconciled **Mistral Large 3** wording across en/zh/ja (superseded by GA Mistral Large 4); refreshed stale Benchmarks review date (`November 1` → `December 10, 2026`); fixed broken Japanese grammar (`をご読みください` → `をお読みください`) and aligned the `Categories-38` header badge across `README.zh-CN.md` and `README.ja.md`.
- **Not added / kept pending** — `antdigital-ai/LingDT-Decision-Fast-1.0` (no declared license on HF or ModelScope), `SkyworkAI/SkyAudio-V1` (no license), Midjourney V9 (`docs.midjourney.com`/`midjourney.com` HTTP 403 and `updates.midjourney.com` private login wall), Agent Arena Index Dec 9 refresh (`arena.ai` Cloudflare interstitial), Meta Muse on Messenger (no primary `about.fb.com`/`ai.meta.com` post yet), Fujitsu Kozuchi PHOTON 35B A3B & Takane (`global.fujitsu` HTTP 429), Nori SuperNori (HTTP 403), `Omni-Reason-1` (off-topic CV video model), `AIGeeksGroup/MotionMamba2.0` (evaluated; held for signal-to-noise at 55 stars), `CoMemor` (90 stars, below gate), `feder-cr/git-ai` (`NOASSERTION` license), MiniMax M4 open weights / GLM-5.5 / World Labs Atlas / Grok 4.8 (unreleased), Product Hunt / Show HN mirror-only items, and prerelease tags (`Codex rust-v0.177.0-alpha.6`, `OpenClaw v2026.12.9-beta.2`, `Copilot SDK v2.0.12-preview.1`, `Gemini CLI v0.74.0-preview.0`, `OpenCode cli-rs-v0.1.0-preview.5`).

### 2026-12-09 (PM) — Evening refresh: Workspace Gemini Agent & Minis, Claude Security Center & async tools, UK AISI cyber-range eval, voice/robotics/research launches, security pins & 2027 OpenAI API deprecations (en/zh/ja)

The catalogue grew from 1,300 to 1,323 entries in each language (+23 entries across foundation models, tool integration, sandboxing, security, LLM gateways, coding agents, physical AI, environments/simulation, benchmarks, browser agents, voice agents, mobile agents, enterprise platforms and AI research tools), with matching updates across comparison tables, the scenario guide, the 2026 timeline, `README.ja.md` legacy typography fixes, `MAINTENANCE_BRIEF.md` (25 → 38 categories), and `.github/workflows/pr-spam-guard.yml`.

**+Added**

- **Enterprise, gateways & tools** — **Google Workspace Gemini Agent & Minis** (GA 2026-12-09; Personal Minis rolling out, Team Minis `@agents` in Preview), **Gemini Managed Agents Dashboard** (2026-12-08, Google AI Studio `Observe > Agents`), **Concept (`Operator`)** (2026-12-08, $18M a16z seed), **NEC cotomi Gateway** (GA 2026-11-05, confidential-data masking + on-prem routing + cost optimization), **`gemini-api-cli`** (`v0.7.0`, 2026-12-09, Decisions API + `gemini-nano-banana-3` default) and **AgentPhone** (GA 2026-12-09, $4.5M seed, unified voice/SMS webhook & MCP).
- **Models, security & coding** — **PLaMo 3.1 Prime** (GA 2026-10-27, live Web Search + autonomous Deep Research for cloud & on-prem), **GLM-5.3-FlashX & GLM-5.3-FlashX-Legal** (Z.ai API price card `$0.37 / $0.075 / $1.25`), **Claude Security Center & Enterprise Controls** (GA 2026-12-09 + IP allowlist Admin API beta + Managed Agents custom-tool permission policies), **UK AISI Cyber-Range Eval** (2026-12-08 government evaluation comparing Kimi K3.1 Pro vs Claude Mythos 5 on Doing Life / Doing Life Advanced / Zero Energy), **AWS Project Code Confidence (Project C2)** (re:Invent 2026 invite-only preview, LLM + Lean/bounded model checking) and **Context Mode** (`v2.2.11`, Elastic License 2.0 ELv2 non-OSI source-available, 35K+ stars).
- **Voice, mobile, browser, robotics, simulation, research & benchmarks** — **Sophon-Realtime v2 (29B)** (`v2.0.0`, Apache-2.0 open weights, 2026-12-08), **AmphionLive** (Apache-2.0 code + 0.6B–9B models & live harness, `arXiv:2612.13684`), **Qwen Audio Agent** (🇨🇳 Apache-2.0, `v2.2.0`, 3.3K+ stars, `arXiv:2609.25195`), **Phone Harness** (MIT, 7.1K+ stars, + `phone-harness/mcp`, US org), **Dew Browser** (GA 2026-12-03, macOS 15+ Chromium/WebKit agentic browser), **SenseNova-RoboRSI** (🇨🇳 Apache-2.0 framework, RoboDojo & 9B/27B checkpoints, 1.4K+ stars), **ELYZA Robotics** (2026-10-27 KDDI Group Physical AI JV, ¥30B R&D commitment), **EdenLive** (Apache-2.0 24+ fps world-model generative renderer, `arXiv:2612.11880`), **Theta (Weight Space Labs)** (MIT 3B/1B/200M weight-space foundation model), **AI4Sci-Bench** (`arXiv:2612.13502`, CC BY-NC-SA 4.0) and **RSI-Exam 1.0** (MIT, `arXiv:2612.12838`).

**~Changed**

- **Version & security pins** — **Claude Code** `v2.1.340` → **`v2.1.341`** (2026-12-09, sandboxed commands stop reading saved SSH/cloud logins by default + `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` + `sandbox.failIfUnavailable`), **Claude Agent SDK TypeScript** `v0.3.340` → **`v0.3.341`**, **OpenAI Agents SDK** stable `v0.26.2` → **`v0.27.0`** (`v1.0.0-alpha.6` stays prerelease), **OpenCode** `v2.5.0` → **`v2.5.1`**, **Microsoft Copilot SDK** **`v2.0.11`** (prefers GPT-6.2 Sol over GPT-6.1 Sol), **FastMCP** `v4.2.7` → **`v4.2.8`** (*"You Shall Not Passthrough"* proxy bearer-token security fix), **Google ADK Python** `v2.16.0` → **`v2.16.1`** (Gemini 4+ Live & mTLS 401 reload), **Mastra** `@mastra/core@1.87.0` → **`@mastra/core@1.88.0`** (plus `@mastra/platform-workspace@2.0.0` removing Railway sandboxes in favor of E2B) and **Vercel AI SDK** **`ai@7.1.4`**.
- **Platform, pricing, URL & runtime updates** — Consolidated **Claude Platform 2026-12-09** updates (Messages API & Managed Agents async tools, self-hosted pause-an-agent & WAG beta, Compliance API connectors read & Microsoft Purview MIP labels beta, Microsoft 365 write tools `Always ask` GA, Claude Explore beta); updated **Hindsight** repository/badge URL `vectorize-io/hindsight` → **`hindsightai/hindsight`** (68K+ stars); added **GLM-5.3-Flash** API pricing (`$0.15 / $0.03 / $0.50`) in catalogue and Compare table; noted **Qwen-Audio-3.1-TTS-Flash** EU (Germany/Frankfurt) deployment scope; added **vLLM** 2026-12-07 colocated-RL GPU sleep-mode engineering note and refreshed stale `v0.28.0` references in AI Research Tools and Scenario Guide to `v0.35.0`.
- **Deprecations & lifecycle** — Recorded OpenAI's 2027 API shutdown schedule ([deprecations](https://developers.openai.com/api/docs/deprecations)): TTS (`tts-1`, `tts-1-hd`, `gpt-4o-mini-tts*`) **2027-01-06**, EU `fast`/`priority` tiers for GPT-5.2/5.4/5.4-mini **2027-01-11**, **GPT-4o / GPT-4.1** API **2027-01-14**, older realtime/audio snapshots **2027-01-20**, `gpt-5.5-cyber-preview` **2027-02-01**, `whisper-1` API & `gpt-4o-transcribe*` **2027-02-26**, `gpt-5.3-codex`/`gpt-5.4-nano`/`gpt-5.1` **2027-04-01**, and `gpt-realtime-2` **2027-06-01**; reconciled `gpt-image-2` deprecation notice date to **2026-11-10** (shutdown remains 2027-02-10); added standalone **Claude Design** (`claude.ai/design`, closes **2026-12-14**) and **Claude Science** app (closes **2026-12-16**, Enterprise **2027-01-08**) retirements.
- **Repository hygiene & issue resolution** — Repaired 8 legacy character/mojibake defects in `README.ja.md`, updated `MAINTENANCE_BRIEF.md` from 25 to 38 categories, added missing `issues: write` permission to `.github/workflows/pr-spam-guard.yml` (root cause of `startup_failure` identified as GitHub's default public-repo `pull_request_target` policy restriction), and closed resolved broken-link issue **#159**.
- **Not added / kept pending** — `SkyworkAI/SkyAudio-V1` (no identifiable license), `global.fujitsu` Kozuchi PHOTON 35B A3B (HTTP 429), Meta Muse on Messenger (no `about.fb.com`/`ai.meta.com` primary release yet), Nori SuperNori (403), CAICT 方升 benchmark (no primary PDF), `bytedance/UI-TARS` / `UI-TARS-desktop` (archived), Grok Bot 1.10.0 (unconfirmed; official changelog stops at 1.9.0), and A2A spec change (site remains v1.0).

### 2026-12-09 (v2) — Almanac v2: 38 categories, 117-scenario Decision Desk, fuzzy search, 5-way compare, translated revisions (en/zh/ja)

The catalogue now has 38 categories (up from 25) and 203 more entries in 13 new chapters. The Decision Desk, comparison tables and the website were reworked.

**+Added**

- **Six chapters after RAG** — model runtimes & inference servers (20), LLM gateways & routers (13), fine-tuning & post-training (19), prompt engineering & management (14), document AI & parsing (12), and web data for agents (12).
- **Seven application chapters** after Enterprise Agent Platforms (113 entries) — agent hosting & deployment runtimes; workflow automation & agentic pipelines; data, analytics & text-to-SQL agents; customer service, sales & marketing agents; DevOps, SRE & SecOps agents; science, health & life-science agents; finance, legal & professional-services agents.
- **Decision Desk** — the scenario guide grew from 58 to 117 scenarios in 12 groups. Every scenario now has a default pick plus 3–6 sourced options with "Pick if / Watch out" notes; for example, self-hosted personal assistants now cover Hermes Agent, OpenClaw, Khoj, Open WebUI, LibreChat and Jan. Stack Recipes grew from 8 to 23 and Anti-Picks from 19 to 39.
- **Compare** — 38 decision matrices with deeper dimensions.
- **Website** — fuzzy search everywhere (initials, abbreviations, typos and CJK, so `sd` finds Seedance), advanced operators (`is:` `in:` `stars:` `after:` `lang:` `license:` `type:` `sort:`, quoted phrases, `-exclude`, `a|b`) with a syntax-help panel; filter boxes and sorting on chapters, the Decision Desk, the chronicle, revisions and compare; a site-wide compare tray for up to five tools or table rows with a side-by-side sheet, "only differences" and shareable links; scenario option lists on the Decision Desk.
- **Revisions in every language** — `CHANGELOG.zh-CN.md` and `CHANGELOG.ja.md`; the site shows each release in the reader's language and falls back to English, marked as such, only when a translation is missing.
- **Automation** — a daily Grok audit of the Decision Desk, compare tables, recipes and anti-picks for accuracy and timeliness, alongside the twice-daily catalogue sync.

**~Changed**

- **Model refresh in recipes and picks** — Qwen4-35B-A3B, Gemini 4 Hydrogen, Deepgram Nova-3 and [Eleven v4](https://elevenlabs.io/blog/eleven-v4) (released 2026-09-28) replace older models; the ElevenLabs catalogue entry, the speech-model table and the read-aloud scenario now point to Eleven v4.
- **Browser smoke test** — now covers every page in all three languages, plus search, filters, the compare tray and translated revisions.

### 2026-12-09 (AM) — Morning refresh: Meta Muse Ember 1.1 / Wonder, CN/JP models, security pins, robotics/benchmarks & PR #157 (en/zh/ja)

The catalogue grew from 1,061 to 1,098 entries in each language (+37 entries across foundation models, multimodal, protocols, tool integration, security, coding agents, physical AI, benchmarks, desktop agents, enterprise, AI research tools and Chinese ecosystem), with matching updates across 9 comparison tables, the scenario guide, anti-picks (+2 rows), and the 2026 timeline.

**+Added**

- **Foundation models & regional labs** — Meta **Muse Ember 1.1** (`muse-ember-1.1`, GA 2026-12-08 on Meta Model API — free Dec 8–15, standard `$0.07/$0.002/$0.35` per 1M with no long-context surcharge, 1M ctx / 524K out — and Preview on Google Cloud Gemini Enterprise Agent Platform as `meta/muse-ember-1.1`), Meta **Muse Wonder / Muse Wonder Full** (`muse-wonder-1.0`, `$4/$0.20/$20`), **OpenAI Frontier Models & Codex on Google Cloud Model Garden** (2026-10-21), **Tencent Hy4** (770B/49B MoE, 1M ctx, ~1.55 TB BF16, Tencent Hy License), **StepFun Step 5 Preview** (604B HF / 600B-27B active, 1M ctx, 2026-10-15, custom StepFun license), **InfiX-V1-base** (MIT open base weights only, 209B/210.6B safetensors, 14B active), **Rakuten AI 3.0 & 3.0.1** (~700B Japanese MoE, Apache-2.0 gated with EU restriction), **NII LLM-jp-4 & ELYZA-Thinking-1.0** (`33B` dense / `32B-A3B` MoE, Apache-2.0), and **NTT tsuzumi 2** (2026 Vision update & low-data domain tuning).
- **Multimodal, audio & embeddings** — **Canva Cora** (2026-12-08), **HappyWan** (Alibaba hosted 45s single-shot / 70-reference video generation, `happywan` & `happywan-prime`), **Qwen-Audio-3.1-Understanding** (64K ASR + diarization + audio understanding), **Qwen-Image-3.0-Pro** (4.5K input, dense layout, 10 px text), and **Qwen3.7-Text-Embedding** (256–2560 dims; input token limit left `—` until confirmed in docs).
- **Protocols, SDKs, security & enterprise** — **Workload Authorization Grant (WAG)** (Anthropic / OAuth IETF Internet-Draft, 2026-12-08), **OpenAI Java SDK 5.0** (`v5.0.0`, Apache-2.0, Kotlin 2.3+), **OpenAI Go SDK 4.0** (`v4.0.0`, Apache-2.0), **QuickBooks & Intuit Accountant Suite in Claude** (2026-12-08), **Formal** ($35M Series A, agent network-security reverse/forward proxy), **Immuta Agentic Data Access** (ephemeral delegated agent authorization), **AWS WAF AI Security** (`AWSManagedRulesAISecurityRuleSet`, GA 2026-11-23), and **AWS Quick** (enterprise AI workspace).
- **Coding, desktop, research, physical AI & benchmarks** — **NVIDIA nanolize** (Apache-2.0, `arXiv:2612.10354`), **MiniMax Code (`mcode` v0.8.5)** (MIT, repo created 2026-06-01, updated 2026-12-07), **Sakana AI AutoSim** (Apache-2.0, 2026-12-09), **Open Vetta** (`v0.6.46`, Apache-2.0), **PI-Desktop** (`v0.24.0` stable / `v0.25.0-beta.2`, LGPL-3.0, 8.5K+ stars), **LiveAgent** (`v2.0.44` stable, MIT, 2.2K+ stars), **Spirit v1.8** (code MIT / weights separate terms), **Hy-Embodied-Apexio-1.0** (Apache-2.0 code & PerAction weights; `*-hy05` also under Tencent HY Community License), **Ash (Multiverse Computing)** (CompactifAI π0.5 compression, revenue-gated <$20M commercial license, simulated benchmarks), **HABIT** (NeurIPS 2026 Evaluations & Datasets Track Best Paper Runner-Up), **BenchCAD 2.1 Core on Kaggle Benchmarks** (with non-interchangeable-score caveat vs lab harnesses), **EmbodiVerse** (`arXiv:2612.04362`, academic-use license, distinct from `2612.07456`), and **RoboEscape** (`arXiv:2612.02012`, Apache-2.0).

**Community contributions**

| Submission | Contributor | What the catalogue now documents |
| --- | --- | --- |
| [#157 · OLEG x402 Audit Tools](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/157) | @foredstudio | Incorporated manually across en/zh/ja inside the main `Model Context Protocol (MCP)` directory (moved out of the official `MCP Servers — Top Integrations` table) with the ⚠️ Unverified tag, linking the HTTP-200 GitHub repository (`foredstudio/oleg-x402-tools`) while referencing `https://x402.fored.id/mcp` and `https://x402.fored.id/llms.txt` inline (bare root returns HTTP 402). Clarified that the repo is MIT docs/manifests while the hosted paid Base USDC x402 service (173 self-audited tools, free `/api/sample/*` previews) is proprietary, and dropped the overstated "deterministic" phrasing. Note: the submitter opened 50+ OLEG awesome-list submissions on 2026-12-08/09; incorporated under the owner's lenient realness/relevance policy with transparent disclosure. |

**~Changed**

- **Security fixes, lifecycle & deprecations** — Bumped **Pydantic AI** `v2.79.0` → **`v2.80.0`** (2026-12-08/09) fixing 4 security advisories affecting `<=2.79.0` including High `CVE-2026-148141` browser egress bypass, plus Anti-Pick entry; annotated **Google Lyria RealTime** (`lyria-realtime-exp` / Live Music API) deprecated 2026-12-08 and shutting down **2026-12-15**; annotated **OpenAI `gpt-image-2`** deprecated 2026-11-05 and shutting down **2027-02-10** (migrate to `gpt-image-2.6-sunburst`/`flare`); annotated **Claude Sonnet 4.5** API retirement (2026-11-30 on Anthropic-operated platforms, distinct from active Sonnet 4.6), **Opus 4.5** scheduled retirement (2027-01-22), and **Opus 4.8** fast-mode removal (2026-11-30); annotated **Codex GPT-5.6 Sol & Terra** picker removal (2026-12-02) and auto-switch (2026-12-23) explicitly as ChatGPT/Codex product-surface changes (not API shutdown); noted **CopilotKit `v1.92.0`** breaking credentialed CORS fix under OpenBot.
- **Version pin & platform updates** — **Codex CLI** `rust-v0.175.0` (2026-12-09, `codex exec --cloud`, removing legacy `codex cloud`/`apply`), **Claude Code** `v2.1.340` (2026-12-08, `lockedEffortLevel`), **Claude Agent SDK TypeScript** `v0.3.340` (upcoming MCP v1 peer removal), **Gemini CLI** `v0.73.0` (MCP OAuth origin check), **OpenCode** `v2.5.0` (shared remote MCP pool + tightened `plugin.use`), **OpenClaw** `v2026.12.6` (Gateway DB schema `41→42` + quarantined memory taint), **LangGraph** `1.3.0` (drops Python 3.10), **CrewAI** `1.15.51`, **Agno** `v3.3.2`, **Browser Use** `1.0.12` (DevTools overlay highlight), **OpenAI Agents SDK** `v1.0.0-alpha.6` prerelease (`max_turns=None` default; stable remains `v0.26.2`), **Copilot CLI** stable `v1.0.122`/`v1.0.123` with `v1.0.124` pre-release Linux Computer Use note, **Gemini Robotics ER 2** `gemini-robotics-er-2-streaming-preview` (2026-12-08), **Claude Platform Centralized Management GA** + WAG beta (2026-12-08), **MiniMax M4** + open-source **MFlashKV** (MIT, with Anti-Pick noting 99.4% is per-GB storage-media cost only), and **Grok Bot** `v1.9.0`.
- **Not added / kept pending** — Google Anneal (off-topic Rust verifier), Grok 4.8 (absent from xAI docs/changelog), DeepSeek V5/V4.2, GLM-5.5, Kimi K3.5, full Step 5 (JS shell), Seedance Space, `factory-ai/droid` (404), Z.AI GLM 5.3 Flash Cybersecurity / HeimdaLLM, NVIDIA Nemotron-Labs-Sigma 8B / STRATA, Akamai Agent Security (403), Nori SuperNori (403), Cursor post-Dec-7 entries, Stockmark-DocReasoner (0 likes / 84 downloads), Karpo Decision 31B, and unverified trending-mirror repos.

### 2026-12-08 (PM) — Evening refresh: Amazon Ergo, Nano Banana 3, AWS re:Invent wave, Japanese/Chinese models, protocols & PR #156 (en/zh/ja)

The catalogue grew from 1,018 to 1,061 entries in each language (+43 entries across foundation models, multimodal, protocols, frameworks, sandboxing, security, RAG, coding agents, physical AI, benchmarks, browser, personal agents, enterprise, observability, papers and Chinese ecosystem), with matching updates to comparison tables, scenario guide, anti-picks, notable projects and the 2026 timeline. Fixed mixed-script typography and Chinese full-width commas in `README.ja.md`.

**+Added**

- **Foundation models & regional labs** — Amazon Ergo (1.1T / 55B active open-weight MoE + Bedrock `$1/$0.03/$3`; section renamed to `Amazon (Nova & Ergo)`), Google Gemini Robotics 2.5 (2026-11-10), NVIDIA Nemotron-Cascade (NeurIPS 2026 Main Track Best Paper Award, 2026-12-08), Sakana AI Applied Research Lab (with *Sawara Small* roadmap caveat), Preferred Networks `PLaMo 3 Translate` (8B API 2026-12-08 + open weights) & `PLaMo 3.0 Fin`, SB Intuitions `Sarashina3.2v nano thinking` & `Sarashina3.2 mini thinking`, China Telecom `Xing4.1-Preview` (285B/17B, Apache-2.0) and OpenBMB `MiniCPM5-15B-A2.5B` (15B/2.5B, Apache-2.0).
- **Multimodal & image generation** — Google Nano Banana 3 (`gemini-nano-banana-3`, GA 2026-12-08; `$1.50/1M` input, `$7.50/1M` text/thinking output, `$30/1M` image output ≈ `$0.0336`/1K, `$0.0504`/2K, `$0.113`/4K, `$0.3402`/8K) and Baidu Unlimited SVG (~0.5B active, MIT).
- **Protocols & standards** — Anthropic Skills over MCP (public beta; Tasks & Elicitation GA), Official MCP C# SDK (`v2.4.1`, MIT → Apache-2.0 transition), Chrome DevTools MCP (`Apache-2.0`), A2A Python SDK (`v1.4.1`, Apache-2.0), Interoperable Context Initiative (OpenAI, Microsoft, NVIDIA, Notion; 2026-12-07) and Agent Client Protocol (ACP, Apache-2.0).
- **Frameworks, sandboxing, security, RAG & enterprise** — MSRA Freehand (MIT one-bash-tool harness; author-reported benchmarks & no-sandbox caveat), AWS Strands Box (Apache-2.0 developer preview), AWS Greenlight (preview), AWS Continuum, AWS Context (GA), Amazon Bedrock Gateway & Smart Routing, AWS AI Factories (on-premises Claude & OpenAI), Alibaba Cloud AgentCore, Devin Red Teaming (GA, distinct from codebase Security Swarm) and Claude Cryptanalysis Safeguards / Anthropic–OpenAI Joint Cryptography Disclosure (2026-12-05 & 2026-12-08).
- **Coding, browser, physical AI, benchmarks, personal agents, observability & papers** — Tencent LoopForge (MIT with third-party exceptions), Tencent WeKnora (MIT with third-party exceptions), OpenCLI (`Apache-2.0`), Niantic Spatial Vega, Terminal-Bench 4.1 (verifier-only maintenance revision), DejaVuBench (preprint; code/tasks not yet released), Linger (source-available modified Apache-2.0), Nova Personal Agent (`v1.1.0` + NearSide mobile app, GPL-3.0), GuaDa AI (Gitee-hosted, MIT), Amazon CloudWatch Omni (GA), Datadog Online Experiments (GA) and OpenAI Pando architecture note.

**Community contributions**

| Submission | Contributor | What the catalogue now documents |
| --- | --- | --- |
| [#156 · Mint MCP](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/156) | @carrabre | Incorporated manually across en/zh/ja inside the main `Model Context Protocol (MCP)` catalogue with ⚠️ Unverified badge (proprietary hosted Streamable HTTP server `gg.mint.mcp/mcp`, v0.1.0, 58 verified tools, OAuth; paid Mint Credits for generation; CC0 1.0 asset library browsable without an account, dropping the stale static count). Note: the submitter opened 30 parallel Mint-family PRs across awesome lists on 2026-12-08; accepted under the owner's lenient realness/relevance policy with transparent disclosure. |

**~Changed**

- **Microsoft Agent Framework** — Removed the stale "repository is no longer public" note across all repeated entries (`github.com/microsoft/agent-framework` is public, MIT), updated Python pin `1.26.0` → `1.27.0` (2026-12-08, MCP information-flow labels + breaking migration notes), updated .NET pin `1.28.0` → `1.29.0`, and added the `.NET A2A Agent` client Release Candidate (`Microsoft.Agents.AI.A2A` `1.29.0-rc1`).
- **GitHub Copilot, Claude Tag, ChatGPT dots, MCP Reference Servers & FLUX 3** — Added Copilot Fusion GA (2026-12-07, dated 2026-12-04 benchmark snapshot) and the scheduled 2026-12-14 six-model Copilot deprecation; marked Claude Tag in Slack GA (2026-12-08, plus read-only GitHub access); added ChatGPT dots email support (2026-12-08); pinned MCP Reference Servers `v2.7.0` (32 security advisories fixed, 5 critical); replaced the stale FLUX 3 Image "early access still pending" clause.
- **Advisory context, timeline & JA typography** — Added attributed OpenRouter State of AI 2026 context (data through 2026-11-30) to Model Selection and Anti-Picks; added Anthropic Nasdaq IPO (2026-11-20) and Nov–Dec milestones to the timeline; fixed simplified Chinese `过` and full-width Chinese commas `，` in `README.ja.md`.

### 2026-12-08 — December catalogue refresh, model migrations and three community submissions (en/zh/ja)

The catalogue grew from 982 to 1,018 entries in each language. The total includes 37 new list entries across the catalogue and its cross-references, less one duplicate Mistral Large 4 entry. The timeline now runs through December 8.

**+Added**

- **Foundation models and APIs** — MiniMax M4 and M3.1 Flash, Inkling 2 Small and Mini, ERNIE 5.5 Flash Preview, Mistral Multimodal Embed (Clipstral), Mistral Crash Dynamics (Crashtral), MedGemma 2, Gemini Decision 1 and Amazon Chronos-3. New platform entries cover tool retrieval, mid-conversation instructions and SSD caching in the Gemini API, plus the Claude Managed Agents beta on Amazon Bedrock and Anthropic's Terraform provider.
- **Image and audio** — FLUX 3.1 Image, Ideogram 4.6, MiniMax H3-Image and Seedream 5.5 for images, Seed Audio 1.5 for audio creation, Cohere Transcribe 2.0 for transcription and ZONOS3-Mini for speech synthesis.
- **Agent tools and protocols** — the MCP release cycle, GitHub Copilot's December wave of 17 verified MCP connectors, OpenHands Teams, Microsoft's Sico / Sico-GUI and Ai2's MolmoWeb2.
- **Robotics, simulation and research** — Runway Praxis-1, FLUX 3 Action, Molmo3-8B, NVIDIA Alpamayo 2 Edge for Robotics and ASENA-VLN-4B, Genie 4, FLUNG 8B and CellGemma. The CellGemma entry records what DeepMind disclosed on the review date.

**Community contributions**

| Submission | Contributor | What the catalogue now documents |
| --- | --- | --- |
| [#150 · Tivrin MCP Server](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/150) | @seenmttai | Seven job-search and pay-benchmark tools. Independent adoption remains unverified. |
| [#149 · IMBA Wallet Agent MCP](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/149) | @clnt2021 | MIT-licensed wrappers for a hosted prepaid-spend API. The vendor documents the withdrawal policy. The review covered the public wrapper. |
| [#148 · YPipe](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/148) | @schmichri | Local-first workflow platform and MCP client. The free Community Edition preview is proprietary. Its separate GLiNER extractor uses Apache-2.0. |

All three contributions carry the translated ⚠️ Unverified label.

**~Changed**

- **Google** — Gemini 4 Carbon's standard price is $4 input, $0.20 cached input and $20 output per million tokens from December 1. Argon is scheduled to route to Carbon on December 15. Updated Gemini 4 Neon's 1M maximum output, Gemini 2.5 Pro and Flash routing, and the December 3 switch from Omni 1.1 Flash to 1.2 Flash. [Gemini API changelog](https://aistudio.google.com/docs/changelog)
- **OpenAI and Anthropic** — added replacement models for the December 11 GPT-5 and o3 family API shutdowns, the October 23 o4-mini shutdown and the June 1, 2027 shutdown date for `gpt-live-1`. Claude Sonnet 4.6 left the consumer selector on December 8, with a December 17 change for Claude Code on Pro, Max and Ultra. Team, Enterprise and API access continue. [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) · [Claude support notice](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector)
- **Weights, pricing and status** — linked the published Kimi K3.1 Pro weights, consolidated Mistral Large 4 at $0.70 input / $0.07 cached / $2.10 output per million tokens, marked Microsoft AutoGen archived on November 20, and refreshed the Grok release-notes URL and Cursor's multiplayer agent entry. The API, local deployment, voice, video, embedding and Chinese-model comparisons were updated alongside the catalogue.
- **Framework and SDK pins** — Hermes Agent 1.0.0, OpenClaw 2026.12.5, OpenHands 1.51.0, MCP TypeScript SDK 2.5.0, OpenAI Agents SDK 1.0.0-alpha.5 (stable 0.26.2), DeepSeek Harness dsh-v0.2.3-alpha.4, LangGraph 1.2.25, CrewAI 1.15.50, AG2 1.4.1, Google ADK 2.16.0, Pydantic AI 2.79.0, Mastra Core 1.87.0, Agno 3.3.1, Koog 1.4.0 and Vercel Eve 1.10.0.
- **Coding, browser and memory pins** — OpenCode 2.4.6, Claude Code 2.1.339, Claude Agent SDK for Python 0.2.190 and TypeScript 0.3.339, Gemini CLI 0.72.1, Browser Use 1.0.11, goose 1.62.0, Cline 4.1.28, OpenViking 0.5.8, Graphiti 0.32.1 and Mem0 2.2.1.

### 2026-12-05 — December model refresh, DSH Quickfind, inbound PR review (en/zh/ja)

Maintained by **Zijian Ni**. Model additions are limited to items whose primary page was fetched on 2026-12-05. This is not a full 25-category refresh. OpenAI, Anthropic, xAI and DeepSeek had no newer flagship model on the pages checked for 2026-11-27 through 2026-12-05.

**+Added:**
- **Gemini 4 Live / Live Translate** (2026-12-02, [Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)). The post does not state an API price.
- **Qwen4-35B-A3B** (Hugging Face weights `createdAt` 2026-12-03, Apache-2.0, 35B / 3B active). No separate announcement date was on the model card.
- **GLM-5.4** (`glm-5.4` on the Z.ai docs page checked 2026-12-05; pricing $1.40 / $0.26 cached / $4.40). The fetched page does not state a launch date, and no public weights repository was found.
- **DSH Quickfind** v0.5.2 under Agent Frameworks, next to DeepSeek Harness. Maintainer-requested. Tagged ⚠️ Unverified: 1 star, repository created 2026-12-05, single maintainer, MIT.

**~Changed:**
- DeepSeek Harness pin moved from dsh-v0.1.3-alpha.2 to prerelease dsh-v0.2.3-alpha.3 (2026-11-28).
- FastMCP pin moved to v4.2.7 (2026-12-04). OpenAI Agents SDK stable pin moved to v0.26.2 (2026-12-01); the 1.0 prerelease pin moved to v1.0.0-alpha.4 (2026-12-04).
- Timeline extended through 2026-12-05.

**PR review decisions:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#147](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/147) | @techa-sunny | Present of AI MCP is a hosted page, English-only. Declined under the parallel-submission rule: the same author opened more than 30 awesome-list PRs on 2026-12-04 alone. |
| [#145](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/145) | @gnompukin-ai | Echo Well is a real repository with 0 stars, self-submitted by its maintainer, English-only, and the account was new at submission. It does not meet the 100-star, adoption or official-artefact gate. The Unverified route does not add a first-party pitch that fails that gate. |

### 2026-11-30 — Agent Barn added; inbound PR review (en/zh/ja)

One catalogue entry added under Enterprise Agent Platforms, with the advertised section count recomputed from the files. This is a PR-review pass, not a full category refresh.

**PR review decisions:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#144](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/144) | @gaurav-aai | Agent Barn verified against the repository README: Apache-2.0, 114 stars at review, pushed the same day, Helm/Kubernetes deployment, Slack/Teams/Telegram/Discord front ends, and OpenClaw plus Hermes runtimes. It passes the 100-star gate independently, so it was incorporated manually across en/zh/ja with credit. Spam Guard did report 12 awesome-* PRs in 14 days; the entry is included on its own merit, and the project should avoid further bulk submissions. |
| [#143](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/143) | @sibi-narendran | Dooza Crew is a hosted product at dooza.ai; no public repository and no independent adoption evidence was supplied, and Spam Guard reported 20 awesome-* PRs in 14 days with the same title on 12 repositories. Declined under the parallel-submission rule and the adoption gate. |

**+Added:**
- **Agent Barn** (Enterprise Agent Platforms) — Apache-2.0 self-hosted control plane with per-agent cost attribution, audit logs and OpenClaw/Hermes runtimes on Kubernetes.

### 2026-11-27 — weekly timeline refresh and inbound PR review (en/zh/ja)

Timeline rows added for 2026-11-23 through 2026-11-26, each traced to a vendor changelog or GitHub release. No category counts changed; catalogue entries remain 975 in all three languages. This is a timeline and PR-review pass, not a full 25-category refresh.

**Timeline additions:**
- **2026-11-23** — OpenAI Agents SDK v1.0.0-alpha.2: conversations and pending approvals resume across workers on Responses or Codex; tool execution hooks and optional Runner text redaction.
- **2026-11-24** — OpenAI healthcare model configurations: clinical harness for GPT-6.2 Astra/Sol and GPT-6 Astra/6.1 Sol, with web search restricted to a dedicated medical-source index; `chat-latest` snapshot refreshed.
- **2026-11-25** — FastMCP v4.2.6: experimental client-side `CodeModeClient` exposing search/schema/execute meta-tools over servers without native CodeMode.
- **2026-11-26** — browser-use 1.0.9: `rotate_proxy()` rotates the cloud browser exit IP while keeping tabs, cookies and logins.

**PR review decisions:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#141](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/141) | @justDance-everybody | EchoOS verified as a real MIT project (v2.0.1, published 2026-11-24), and the tri-lingual edit was correct. Declined under the five-or-more-list parallel-submission rule: the same project was opened against seven awesome-* lists within one day, and CONTRIBUTING states that an Unverified caveat does not waive that rule. 0 stars at review, so the 100-star / adoption gate was not met independently. |
| [#142](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/142) | @GeminiGeorge22 | Repository verified as real and MIT-licensed. Declined under the same rule: Spam Guard reported 100 PRs in 14 days, 62 to awesome-* lists, with the same title submitted to 22 repositories. The entry was also English-only, while this repository requires en/zh/ja sync. |

### 2026-11-22 — November refresh (en/zh/ja)

Maintained by **Zijian Ni**. Covers changes verified from primary sources between 2026-11-02 and 2026-11-22, plus three items dated late October that the previous pass missed. README.md stays the source of truth; zh-CN and ja carry the same entries in the same order.

**+Added:**
- **GPT-6.2 Astra / GPT-6.2 Sol** (2026-11-17, API changelog) at $8/$40 and $2/$10 per million input/output; **GPT-6 Cyber** (2026-11-05, Daybreak-restricted); **GPT-Live-1.1** (2026-11-19); **GPT-Image-2.6 Sunburst / Flare** (2026-11-04).
- **Claude Fable 5.2 / Mythos 5.2** (2026-11-09, $8/$40, 1M context), **self-hosted Claude Managed Agents** (2026-11-12) and **Claude message threads beta** (2026-11-02).
- **Gemini 4 Neon** (2026-11-18, $3/$15), **Gemini 4 Hydrogen** (2026-11-12, $1.50/$7.50) and **Gemini 4 Carbon GA** (2026-11-10).
- **Qwen4-Max** (2026-11-16, 2.4T total / 71B active), **Kimi K3.1 Pro** (2026-10-24), **Voxtral 3** (2026-10-22) and the **DeepSeek application APIs** (2026-11-13).
- **Microsoft Agent Framework for Go** (2026-11-13, public preview), **Devin Bots** (2026-11-19), **Microsoft Foundry Agent Service Ignite updates** (2026-11-18), **Browserbase Navigation Policies** (2026-11-04), **Stagehand 4.4** (2026-11-05), and the **MKA** (2026-11-17) and **Decision Index v2** (2026-11-09) benchmarks.

**~Changed:**
- Stable pins moved to releases verified on 2026-11-22: LangGraph 1.2.24, CrewAI 1.15.44, AG2 v1.3.3, Google ADK v2.15.0, Pydantic AI 2.71.0, Mastra 1.84.0, Agno v3.2.1, OpenClaw v2026.11.6, FastMCP v4.2.4, Codex CLI rust-v0.171.0, Claude Code v2.1.330, OpenCode 2.3, Claude Agent SDK Python v0.2.187 / TypeScript v0.3.330. OpenAI Agents SDK v1.0.0-alpha.1 is listed as a prerelease while v0.24.0 remains the last stable 0.x.
- **AutoGen archived on 2026-11-20**; the entry now points to Microsoft Agent Framework and the AG2 fork.
- API cost table re-checked 2026-11-22 and extended with GPT-6.2 Astra/Sol, Claude Fable 5.2, and Gemini 4 Neon/Hydrogen/Carbon.
- Timeline extended with 13 dated rows for 2026-11-02 through 2026-11-21.

**-Removed:**
- **Clickyy** (Computer Use section, all three languages) — the linked repository returns 404, the author has no renamed successor, and no replacement project under that name matches the description.
- **BenchClaw** — the linked repository (Agnuxo1/benchclaw) returns 404, and the same-name repositories found on GitHub are unrelated projects.

**~Link repairs:**
- github.com/microsoft/agent-framework and its release tags now return 404. The framework entry and its release mirror point to the official documentation plus PyPI (Python 1.26.0, 2026-11-12) and NuGet (1.28.0); the two comparison-table rows use the documentation URL.
- openai.com/chatgpt/work/ returns 404; the ChatGPT Work entry now links to the live announcement page.
- The Tencent Hunyuan Hy3 timeline source (tencent.com/en-us/articles/2202386.html) returns 404; it now points to the live Hy3 release post.

These repairs close the remaining confirmed 404s from the link-check issue.

**PR state:**
- #138 SpecStream, #136 No Stairs Please MCP and #134 Buddy Sandboxes were closed without incorporation: Spam Guard showed 16–28 PRs to awesome-* lists in 14 days (and 50 identical titles for #138), which meets the parallel-submission rule. Their content was not added here.

**Not written, because the primary page did not state a clean date or price:**
- The OpenAI news index dates the GPT-6.2 post 2026-11-18 while the API changelog says 2026-11-17; the entry uses the changelog date.
- Gemini 4 output-token ceilings were not stated on the launch posts, so the comparison table leaves Max output as "—".
- Cursor's November changelog renders without dates, so no Cursor entry was added.


### 2026-11-01 — post-October-8 additions (en/zh/ja)

Maintained by **Zijian Ni**. This pass starts from the 2026-10-08 refresh already on `main` and adds only items verified after that date. It does not replace the October PR-review record.

**+Added:**
- **GPT-6.1 Terra** (2026-10-26) and trusted-access **GPT-6 Rosalind** (2026-10-30). Source: [OpenAI API changelog](https://developers.openai.com/api/docs/changelog).
- **DeepSeek-V4.1-Flash-1017** (2026-10-17), listed as live on the site, app and API. Source: [DeepSeek news](https://api-docs.deepseek.com/news/news261017).
- Timeline rows for the Agent Skills donation to AAIF (2026-10-22), OpenViking v0.5.2.1 (2026-10-27), OpenClaw v2026.10.9 and Codex rust-v0.166.0 (2026-10-29), and LangGraph 1.2.19 (2026-10-30).

**~Changed:**
- Stable pins moved to releases verified on 2026-11-01, including LangGraph 1.2.19, OpenViking v0.5.2.1, Microsoft Agent Framework Python 1.24.0 / .NET 1.27.0, and CrewAI 1.15.34.

**Left open:**
- PRs #104, #123, #124, #125, #126, #128, #130, #132 and #133 were still open on 2026-11-01. #133, #132, #130 and #124 match the five-or-more-list pattern and should be declined. They were not closed in this commit.

**Not overwritten:**
- The October 8 entries for Claude 5.5, Gemini 4 Argon (Fairwind limited access on September 30), Grok 4.7 (September 21) and DeepSeek-V4.1-Flash stay as written there. A later Gemini changelog line says Argon GA on October 13; that access change is not folded in until the Fairwind page and the changelog are reconciled.


### 2026-11-01 — same-day corrections after the primary-source sweep

The first November commit left a few dated facts unwritten. This follow-up only adds items whose primary page states the date.

**~Changed:**
- **Mistral Large 4** no longer says the licence is unpublished. Weights opened on 2026-10-29 under the Mistral Ecosystem Open Weight License. [Announcement](https://mistral.ai/news/mistral-large-4-oss/).

**+Added:**
- Voxtral Mini Transcribe 3 (2026-10-20, public preview, $0.0035/min), Timestral (2026-10-15, 5M–209M), and Qwen-Image-2.1 (weights 2026-09-20; Turbo and Pro/Turbo APIs 2026-10-09).
- Stable pins: Google ADK v2.13.0, Claude Code v2.1.316, Gemini CLI v0.66.0, OpenCode v2.2.5, Cline v4.1.26.

**Not written, because the primary page did not state a clean date or price:**
- Gemini 4 Argon remains the September 30 Fairwind limited-access entry. A changelog line says GA on October 13; those two pages still disagree.
- Cohere Embed 5 / Rerank 5 dates, GLM-5.3 launch day, Grok Voice 3.0 calendar day, and Kimi K3.1 Pro price.

**PR state after the first push:**
- Closed #133, #132, #130 and #124 as five-or-more-list campaigns, and #126 after incorporating Browser Harness only.
- Left #128, #125, #123 and #104 open, with a comment stating the missing evidence.


### 2026-11-01 — clear the remaining submission backlog

The owner asked for every open PR and issue to be resolved. One met the quality gate; the rest did not.

**+Added:**
- **LumiBot** (`Lumiwealth/lumibot`) in Agent Frameworks, en/zh/ja. GPL-3.0, 2,194 stars on 2026-11-01, stable [v4.6.39](https://github.com/Lumiwealth/lumibot/releases/tag/v4.6.39). Credit: @grzesir in [#128](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/128). The PR text called it a general agent framework; the catalogue sentence matches the repository: a trading framework whose agents place trades.

**Closed without incorporation:**
- [#125](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/125) Healify: only a marketing site, no repository or licence.
- [#123](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/123) DAiL: only a Render URL; no licensed repository in the diff.
- [#104](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/104) Mnemoverse: real MIT server, 27 stars, self-marked Unverified, below the 100-star bar and without independent adoption.
- [#127](https://github.com/Zijian-Ni/awesome-ai-agents-2026/issues/127) TecAdRise Bot: MIT repository exists, 0 stars, no adoption evidence.
- [#86](https://github.com/Zijian-Ni/awesome-ai-agents-2026/issues/86) CorpusIQ: already listed as unverified; the docs repository has 29 stars and the README is promotional.

### 2026-11-01 — dated product updates from vendor changelogs

**+Added:**
- GitHub Copilot local sandboxing GA (2026-10-07), Cursor Agent SDK GA (2026-10-20), GitHub Agent Merge, GitHub Agentic Workflows, the Microsoft Copilot SDK transition, and VS Code 1.144 (all 2026-10-28).
- Claude Agent SDK Python v0.2.176 (2026-10-31), which bundles Claude CLI 2.1.316.

Sources are the linked GitHub Changelog posts, the Cursor changelog, and the VS Code 1.144 release notes. Copilot Fusion was visible on an index but its post body was not used.

### 2026-10-08 — September 8 – October 8 refresh, PR backlog review (en/zh/ja)

Maintained by **Zijian Ni**. Incremental refresh covering releases since the
September 8 pass, plus review of every open PR. The three catalogues now contain
**941 / 941 / 941 list entries** (917 before), **116 matching headings**, and
**221 timeline rows** (17 new). Counts are catalogue appearances, not unique products.

**+Added — models (primary sources: vendor posts, model pages, API release notes):**

- **OpenAI:** GPT-6 Sol / GPT-6 Luna (Sep 22; `gpt-6-sol` $2/$10, `gpt-6-luna` $0.10/$0.50),
  GPT-6.1 Sol (Sep 29; `gpt-6.1-sol`, 1.05M context, 128K output), Agents API public beta
  (Sep 10), DevDay 2026 (Dots, ChatGPT Space, Decisions API preview, MCP events for plugins,
  Pro 500 / Astra Ultrafast). GPT-6 Astra entry now notes paid-tier API rate limits and the
  Ultrafast tier; it still says to verify account access.
- **Anthropic:** Claude Opus 5.5 (Sep 22, $4/$20), Sonnet 5.5 (Sep 28, $2/$10), Haiku 5.5
  (Oct 7, $0.10/$0.50 up to 100K prompt tokens), Cowork-in-any-conversation (Sep 16).
  Haiku 4.5 marked superseded; stale "Powered by Opus 4.7" Claude Code text replaced.
- **Google:** Gemini 4 Argon (Sep 30) recorded as **limited access via the Fairwind Program**,
  not a public release; Gemini 3.8 Live, Gemini 3.8 Flash / Flash-Lite TTS, Nano Banana 2.1.
- **Others:** Grok 4.7 (Sep 21), Mistral Large 4 public preview (Oct 6; weights promised, licence
  unpublished), DeepSeek-V4.1-Flash (Sep 10, MIT weights; V4-Flash API names retired),
  MAI-Transcribe-2-Streaming (Oct 1), MAI-Image-2.6-Flash / Foundry public preview (Sep 4).

**+Added — agents, tools, safety, robotics, benchmarks:**

- Benchmarks: AutomationBench (Zapier), OSWorld 2.0, DeepSWE v1.1 — with the caveat that
  launch-post scores are vendor-reported and variant subsets are not interchangeable.
- Security/policy: Cloudflare Clef / Clef-flash (Apache-2.0 decision models), EU AI Omnibus
  (Regulation (EU) 2026/1744: Annex III high-risk → 2027-12-02, Annex I → 2028-08-02).
  EUR-Lex could not be read during this pass (HTTP 429/202); the summary relies on law-firm
  analyses and should be checked against the official text.
- Physical AI: Figure Helix 2.5 (company-reported research results).
- Timeline: 17 dated rows for Sep 10 – Oct 7 (Agents API, DeepSeek V4.1-Flash, Cursor Projects,
  Gemini 3.8 Live, Cowork, Helix 2.5, Grok 4.7, Opus 5.5, GPT-6 Sol/Luna, Sonnet 5.5, DevDay,
  Gemini 4 Argon, Copilot computer use, Clef, Mistral Large 4, Haiku 5.5, Codex CLI v0.161.0).

**~Changed — advisory sections and tables:**

- API cost table: replaced GPT-5.6 Sol/Terra/Luna with GPT-6.1 Sol / GPT-6 Luna (GPT-5.6 Terra
  and Luna no longer appear on the pricing page), Claude Opus/Sonnet/Haiku 5.5, DeepSeek
  V4.1-Flash and Grok 4.7. Local-deployment and Chinese head-to-head tables gained V4.1-Flash.
- Model Selection, Ecosystem Choices and Stack Recipes now recommend Opus 5.5 / Sonnet 5.5 /
  GPT-6.1 Sol / GPT-6 Luna / DeepSeek V4.1-Flash instead of superseded models.
- `freshness_audit.py`: registered Claude Opus 5, Sonnet 5, Haiku 4.5, GPT-5.6 Sol/Luna,
  Grok 4.6 and DeepSeek V4-Flash as superseded, and fixed model matching so "Claude Opus 5"
  no longer matches "Claude Opus 5.5". Two regression tests added (12 total).

**PR review decisions:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#107](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/107) | @om-tajne | PkgDiet incorporated in en/zh/ja under Agent Security with `⚠️ Unverified` (MIT, single maintainer, 5 stars at review; Spam Guard showed one other list). |
| [#110](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/110) | @av | Viktor incorporated in en/zh/ja under Enterprise; four lists (below the five-list threshold, per submitter's explanation of replaced PRs); adoption figures marked vendor-published. |
| [#115](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/115) | github-actions | Archival flag for `anthropics/courses` incorporated with localized zh/ja wording. |
| [#104](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/104) | @OlyaTi | Kept open: Spam Guard could not run (GitHub search 422) and the submitter discloses parallel submissions without naming them; asked for the list before deciding. |
| [#101](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/101), [#102](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/102), [#112](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/112), [#114](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/114), [#116](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/116), [#118](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/118), [#120](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/120), [#121](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/121), [#122](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/122) | various | Declined under the five-or-more-list parallel-submission rule (Spam Guard: 8–100 awesome-list PRs in 14 days). Real projects acknowledged where applicable; other-list merges do not waive the rule. |
| [#117](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/117) | @jipsa-ai | Hivemeld declined under the quality gate: no repository, no independent adoption evidence and no public company information. |
| [#105](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/105), [#108](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/108) | @apakkhalin-sudo | Declined: personal blog post appended outside the list structure (duplicate PRs). |

Issues [#103](https://github.com/Zijian-Ni/awesome-ai-agents-2026/issues/103) (CareClinic MCP)
and [#113](https://github.com/Zijian-Ni/awesome-ai-agents-2026/issues/113) (CosVoice) were
closed under the quality gate: vendor self-suggestions with no independent adoption evidence.

**Verification:** sync, Markdown, freshness, counts and 12 regression tests pass; `git diff
--check` clean. All 45 URLs added in this pass were fetched: 35 returned HTTP 200/202 from the
workspace and the 10 OpenAI/GitHub pages that block automated clients (403) were read through
an independent fetcher during research. A full local `check_links.py` run covered 1,241 URLs:
552 OK, 259 badge exclusions, **0 confirmed dead**, 418 blocked and 12 transport errors — the
workspace egress proxy blocks far more sites than CI does, so the weekly Link Check workflow
remains the reference run. HTTP success is not factual verification; vendor benchmark claims
were not reproduced.

### 2026-09-13 — PR review: ContextStream incorporated, Taskade Genesis declined (en/zh/ja)

Reviewed the two open inbound PRs against CONTRIBUTING (quality gate + five-or-more-list parallel-submission rule). Catalogue count after this pass is **917 / 917 / 917** list entries (was 916). Footer date on the English README is 2026-09-13; this is a PR-review commit, not a full 25-category refresh.

**PR review decisions:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#98](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/98) | @escott- | ContextStream is a real hosted MCP + MIT [`contextstream/mcp-server`](https://github.com/contextstream/mcp-server) (43 stars at review; site HTTP 200; MCP endpoint HTTP 405 on GET). Spam Guard CI failed because GitHub Search cannot query `author:escott-` (hyphenated login), not because of a blast campaign. Manually incorporated in en/zh/ja under Agent Memory with `⚠️ Unverified` (stars below 100, independent production adoption not established). Dropped the marketing slogan from the PR body. Closed as manually incorporated, with credit. |
| [#99](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/99) | @johnxie | Taskade Genesis at https://www.taskade.com/create is a real product (HTTP 200). Declined under the five-or-more-list parallel-submission rule: Spam Guard reported 26 awesome-* PRs / 51 PRs in 14 days and an identical title across 50 repos. Other-list merges do not waive the rule. |

**+Added:**
- **ContextStream** (Agent Memory) — hosted MCP shared project context for Cursor / Claude Code / Codex; MIT server; Unverified.

### 2026-09-08 — source-backed catalogue, translation and maintenance refresh (en/zh/ja)

Maintained by **Zijian Ni**. The three catalogues now contain **916 / 916 / 916
list entries** (879 before this pass), **116 matching headings**, **58 scenarios**,
**8 illustrative stack recipes**, **17 Anti-Picks**, and **204 timeline rows**.
Counts describe catalogue appearances, including historical/contextual repeats;
they are not unique-product counts. The 25-category scope remains curated under
CONTRIBUTING, with official catalogues for broader model discovery, rather than
an unverifiable claim to include every checkpoint or quantization on the internet.

**+Added / ~Changed — models and capabilities:**

- Reviewed all **27 provider subsections** and rebuilt seven model comparison
  tables in three languages. Added/corrected GPT-6 Astra/Astra Pro (limited
  organizational rollout, **not GA**), Claude Fable 5.1/Mythos 5.1 (different access
  programs), Gemini 3.8 Flash, Muse Spark 1.3, GLM-5.3/Flash, Qwen3.8 variants,
  Sakana Namazu/Fugu, Mistral OCR 4.1 and Shieldstral, and Baichuan M4 research.
- Expanded image/video/audio/embedding coverage, including Ideogram 4.0 and
  P-Image-Ideogram, Seedream 5 Pro, Muse Voice Transcribe, MAI-Transcribe-2,
  Lyria 3.5, Stable Audio 3.0, Voyage 4/Code 4/Nano and Qwen embedding/reranking,
  ASR and TTS families. Official model cards and licences govern access and use.
- Corrected code-versus-weight licence conflations (including TADA, Ideogram,
  GLM, Qwen and Gemma); removed fabricated public Gemini 4/Gauss 2.3 entries.
  Local-model memory columns now show ideal 4-bit **total-weight** storage with
  overhead caveats, not purported measured VRAM derived from active MoE parameters.
- Refreshed prices/context/access boundaries; separated GPT-4.5 ChatGPT retirement
  from the earlier API shutdown, DALL-E 3 API retirement, and Sora app/API schedules.

**+Added / ~Changed — agents, tools and physical AI:**

- Added FastMCP, Deep Agents, OpenSandbox, x402 and official LangChain MCP/payment
  integration resources. Matched **35 versioned release links** to GitHub release
  objects; stable releases, prereleases and independently versioned packages remain
  distinct. Updated coding, framework, memory, voice and browser recommendations.
- Corrected Flowise/other archived repositories, Daytona's unmaintained public
  core, OpenHands' current Agent Canvas description, Basic Memory/Agenta/Mastra
  licensing, and LangSmith/Braintrust self-hosting boundaries. Rebuilt fifteen
  tool comparison tables and all associated scenario mappings.
- Updated Robotics ER 2 previews, GR00T N1.7, openpi policy families, LeRobot,
  OpenVLA's historical status, Alpamayo 2 Super, Newton, Isaac Lab and Genesis.
  Distinguished released models from research, supervised driving from autonomy,
  manufacturing from deployment, and future capacity from delivered infrastructure.
- Rewrote benchmark entries to identify dataset/harness/version boundaries;
  incorporated Terminal-Bench 4.0 and Science 0.1. Removed unsupported leaderboard
  supremacy, universal latency/security ratings, privacy/compliance guarantees
  and unsupported incident claims. Article 50 now links specific Commission
  guidance and acknowledges role-specific scope and exceptions.
- Moved Clickyy from Start Here to Computer Use; corrected canonical repository
  redirects and the AP2 badge; retired stale New/Updated tags and Hot tags without
  current growth evidence. Added 17 sourced Aug 26–Sep 8 timeline milestones,
  repaired missing translations and chronology, and removed unsupported launch
  stories rather than turning them into verified historical records.

**PR review decisions — current rules and prior logs applied:**

| PR | Contributor | Disposition and reason |
|---|---|---|
| [#91](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/91) | @Avraham-K | Cog Depot manually incorporated in en/zh/ja with Unverified status; distinguish MIT client and broker-fee escrow from marketplace trade guarantees. |
| [#92](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/92) | @mahirhir | Tracefold declined under the five-plus-list parallel-submission rule; real implementation acknowledged, independent adoption not established. |
| [#93](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/93) | github-actions | Older English date-badge patch superseded; Flowise archival finding incorporated across languages. |
| [#95](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/95) | @KongFangXun | sofagent declined under the parallel-submission rule; commit-time diff auditing does not establish general injection prevention. |
| [#96](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/96) | @GitSerge-crypto | AOTrust manually incorporated in en/zh/ja with Unverified status; signed hash/timestamp receipts do not establish content correctness or service guarantees. |
| [#97](https://github.com/Zijian-Ni/awesome-ai-agents-2026/pull/97) | @InsightFactoryAPP | YYLO's real CLI and careful translation acknowledged; declined under the parallel-submission rule. Other-list merges do not waive it. |

**Maintenance and verification:**

- Fixed counts that included TOC anchors or missed emoji-bearing sections. The
  former 910+ badge was inconsistent with 879 actual entries; the current 910+
  badge correctly rounds down 916 actual catalogue appearances.
- Sync now checks table rows/source order and scenario counts, not just bullets.
  Fixed missing translated comparison/timeline/Anti-Pick rows and synchronized
  recipe components even when their cells contain no URLs. Markdown anchors must
  refer to real headings; fabricated duplicate-anchor suffixes no longer pass.
- HTTP checks preserve TLS verification, confirm HEAD failures with GET and
  distinguish 404/410, access blocks and transport errors. Removed blanket vendor
  exclusions and false success on failed requests. Weekly CI retains the full
  report and updates one issue for confirmed broken links.
- Monthly status automation flags confirmed archives across all languages and
  never advances content-review dates by calendar alone. It excludes GitHub's
  product routes from repository metadata lookup. Updated durable maintenance
  instructions and contribution guidance; added ten regression checks.
- Local sync, Markdown, freshness-registry, count and ten regression checks pass.
  GitHub's Markdown API renders all three files in section-sized chunks (the
  whole-file API has a 400 KB limit): 28 tables and 116 headings each.
  Final HTTP evidence covers **1,207 URLs: 876 successful, 257 badge/analytics
  exclusions, zero confirmed dead, 68 blocked and six transport/TLS failures**.
  Blocked/error URLs remain unverified. HTTP success is not factual verification.
  No vendor benchmark was independently reproduced, paid entitlement tested, or
  every retained historical/marketing assertion recertified by this pass.

### 2026-08-25 — full-list maintenance pass: Aug 15–25 wave, PR review, stale-pin sweep (en/zh/ja)

Full category-by-category refresh, ten days after the previous run. Three parallel
research passes (tools/frameworks, foundation/multimodal models, physical AI +
Chinese ecosystem) plus one PR review, each verified against a fetched primary
source (`fetch-verify.sh`, `gh api`, Hugging Face API, or Eastmoney F10 listing
metadata for the Unitree IPO). Entry counts now **879 / 879 / 879** across
en/zh/ja; `sync_audit.py`, `check_markdown.py`, and `refresh_counts.py` all clean
(nav-table and badge counts recomputed from the files themselves: Foundation
Models 205+→215+, Multimodal 45+→50+, Agent Memory 20+→25+, Agent Economy
7+→8+, Browser & Web Agents 15+→20+, total Resources badge 880+→910+).

**Reviewed PRs:**
- PR #85 (`evandempsey:add-kolega-code`) — spam-guard flagged 24+ identical
  submissions across awesome lists in 14 days, but the underlying project is
  real (Apache-2.0 claimed, PyPI ~10.5k downloads/month). Verified independently,
  found the license claim was **wrong** (actual: BSL 1.1, Change Date
  2030-08-12), incorporated manually across all three languages with the
  corrected license and an `⚠️ Unverified` tag, then closed the PR with credit
  (raw merge would have skipped zh/ja and kept the wrong license).

**+Added (11 entries + 1 CHANGELOG-only correction):**
- **OpenBot** (CopilotKit, Aug 17) — self-hosted AG-UI coworker platform.
- **Cumora** (Aug 17) — cross-platform team chat with AI teammates, BYOA to
  local Claude Code/Codex/Grok Build/Cursor.
- **macOS Harness** (Browser Use, Aug 17) — thinnest official computer-use
  harness for macOS.
- **Cursor Origin** (Aug 17) — agent-scale git hosting inside Cursor; folded
  into the existing Cursor entry alongside the Aug 19 Cloud Agent
  Subscriptions/`/goal`/VM-isolated-subagents update.
- **GitHub Copilot in Slack + Microsoft Teams** (Aug 21) — shared cloud-agent
  sessions via `@GitHub`.
- **The New MCP Roadmap** (Aug 22) — post-`2026-07-28` priorities from the
  core maintainers.
- **DeepSeek-V4-Flash-Vision-Exp** Files API note, **Agno v3.0.0** breaking
  release, **Dify 1.17.0** (E2B sandboxes, Skill manager), **OpenWiki**
  (LangChain, 15K+ stars, self-correcting memory Aug 25) — previously missing
  from the list entirely.
- **MiniMax H3** (Jul 2026, open-weight omni video+audio) and
  **MiniMax-H3-Fun-Controlnet-Union** (Aug 24, Alibaba PAI) — H3 supersedes
  Hailuo 2.3 as MiniMax's video flagship across Foundation, Video Generation,
  and the Chinese-ecosystem sections.
- **MiniMax Music 3.0** (Aug 13, open weights, 5-minute songs) — supersedes
  Music 2.6 as the flagship.
- **MAI-Code-1.1-Flash** (Aug 11), **MAI-Image-2.6** (Aug 10, Arena #2→#3
  editing by Aug 18), **MAI-Cyber-1-Flash** (Aug 13) — three Microsoft MAI
  models that shipped before the previous cutoff but were never added.
- **Waymo**: Houston waitlist removed (Aug 20), first public look at its
  in-vehicle compute incl. a purpose-built 5nm sensor-fusion ASIC (Aug 20),
  and a Munich/Germany market entry announcement (Aug 25) — folded into the
  existing Waymo entry.
- **Unitree Shanghai IPO** — replaced the vague "August 2026" placeholder with
  verified listing facts from the SSE reprint + Eastmoney F10: listed Aug 19
  (bookbuilding Aug 10) on the STAR Market as 688836, 40.45M shares at
  RMB 150.80, ~RMB 6.10B raised, FY2025 revenue RMB 1.70B / net profit
  RMB 278M.

**~Changed (stale-pin sweep, Aug 15→25):**
- **GPT-5.6 Sol pricing**: API list price cut to **$4/$20** (Aug 21, promo
  through at least Nov 21, 2026) — fixed in the Foundation entry, cost table,
  and Model Selection guide; long-context 2×/1.5× surcharge note added.
- **gpt-image-2**: added the Aug 20 transparent-background preview
  (`background=transparent`, png/webp only).
- **Gemini 3.5 Pro "still unreleased"** as-of date rolled from Aug 13 → Aug 25
  (still unreleased; Google still training Gemini 4).
- **DeepSeek V4-Flash Scenario Guide pin**: was quoting a **$0.14/$0.28**
  figure that matched neither the peak nor off-peak official rate — corrected
  to the real off-peak rate ($0.22/$0.66, half of the $0.44/$1.32 peak) with a
  scheduling tip.
- **Qwen3.7-Max → Qwen3.8-Max** in the "best Chinese language support"
  Scenario Guide pin — 3.8-Max (Aug 3 launch) was already in Foundation but
  the guide still pointed at the superseded 3.7 line.
- Version pins refreshed: Claude Code 2.1.233→2.1.245, Codex CLI
  0.147.0→0.149.1, goose 1.46.0→1.47.0, Google ADK 2.7.0→2.7.1, Pydantic AI
  2.31.0→2.34.0, Mastra 1.59.0→1.61.0, CrewAI 1.15.16→1.15.17, Microsoft
  Agent Framework 1.14.0→python-1.15.0/dotnet-1.19.0, OpenAI Agents SDK
  0.21.0→0.22.0, OpenHands (added v1.15.0 note), OpenClaw (added the
  v2026.8.1-beta.3 preview note alongside the v2026.7.1-2 stable).
- Pricing-table "re-verified" date and source-notes date bumped
  2026-08-15→2026-08-25; footer/badge "Last Updated" and "Resources" bumped
  to August 25, 2026 / 910+.

**Research artefacts** (not committed; internal use only): three subagent
research reports covering tools/frameworks, foundation/multimodal models, and
physical AI + Chinese ecosystem for the Aug 15–25 window, each citing a fetched
primary source per claim.

---

### 2026-08-15 — full-list maintenance pass: Aug 8–15 wave, pricing overhaul, stale-claim sweep (en/zh/ja)

Full category-by-category refresh, three days after the previous run. Every
addition and correction below was verified against a fetched primary source
(vendor blog, official docs/pricing page, PyPI/npm/HF API, or two independent
reputable outlets where the primary blocks fetching). Entry counts now
**853 / 853 / 853** across en/zh/ja; `sync_audit.py` and `check_markdown.py`
clean.

**+Added (15 entries + 11 timeline rows + 2 papers):**
- **Grok 4.6** (Aug 12) — SpaceXAI's new flagship for long-running agents;
  matches GPT-5.6 Sol on the AA Intelligence Index; new Cursor default; in
  GitHub Copilot Aug 14. Plus **Grok Bot** (Aug 11 early beta) and
  **Grok Imagine Image 2.0** (Aug 7, Arena #2 for T2I and editing).
- **Gemini 3.7 Flash** (Aug 13) — Google's new workhorse model, $0.75/$3.75
  intro pricing through Dec 31, 2026; shipped while 3.5 Pro stays unreleased
  and Google confirms it is training Gemini 4.
- **GLM-5.3** (Aug 14) — Zhipu's claimed strongest open-weights coding model,
  +50% over GLM-5.2 from post-training alone; weights ~2 weeks post security
  review (vendor claims flagged as such).
- **Qwen3.8-27B** (Aug 14) — Apache-2.0 multimodal open weights on HF, shipped
  on schedule; Qwen3.8-Max full weights (`Qwen/Qwen3.8-2.4T-A95B`) noted.
- **DeepSeek-V4-Pro-0813 GA** (Aug 13) — Responses API support, reasoning
  effort levels, Expert Mode.
- **Claude text watermarking + content credentials** (Aug 14) — SynthID-Text +
  C2PA for EU AI Act compliance.
- **Muse Spark 1.2 + Muse Code beta** (Aug 5); **Amazon Bedrock AgentCore
  Runtime Instances GA** (Aug 6, 14-day sessions); **UK AISI containment
  incident INC-2026-07-28-01** (disclosed Aug 5); **Unitree Shanghai IPO**;
  **Waymo 18-county CPUC approval** (Aug 14); **Pony.ai × Uber Europe** (Aug 14,
  2,000+ robotaxis); papers **ComBodied Agents** and **Co-Evolution in Agentic
  Systems**; timeline extended Aug 3 → Aug 14.

**~Changed (pricing):**
- **Claude Sonnet 5 $2/$10 made permanent** (Aug 10) — the Sep 1 $3/$15
  step-up was cancelled; fixed in entry, cost table, and scenario guide.
- **DeepSeek tiered pricing from Aug 16 16:00 UTC** — flat pricing ends;
  peak/off-peak (off-peak 50% lower) with a significant effective increase;
  "prices are flat" source note rewritten.
- **GPT-5.6 Terra $2/$12 and Luna $0.20/$1.20** per current OpenAI pricing
  page (table previously said $2.50/$15 and $1/$6).
- Gemini 3.6 Flash / 3.5 Flash-Lite prices filled in from the official page.

**~Changed (stale claims & corrections):**
- OpenAI **Astra development slowed** (Aug 7) over possible "Critical" cyber
  capability; White House informed.
- **Gemini 3.5 Pro** still unreleased as of Aug 13; Google declines to discuss
  its fate and is training Gemini 4.
- **Manus ownership resolved** (Aug 11): resumes independent operation as Meta
  unwinds the $2B acquisition; "contested/unresolved" wording replaced in all
  three places.
- **Hermes Agent v2026.8.3 and Superpowers v6.2.0 did not exist** — corrected
  to the real latest releases (v0.19.0 "2026.7.20" and v5.1.0) from the
  repos' releases pages. **Embabel "1.0 GA" likewise unsupported** — latest tag
  is v0.5.0 pre-release; entry and timeline row rewritten.
- **DYNA-2** was mis-described as trained on robot experience — corrected to
  1M+ hours of egocentric *human* video with a human-to-robot transfer law.
- Cloudflare Agents Week items re-dated to their real per-day announcements
  (Wallets Aug 4, WriteGuard Aug 5 private beta, WebMCP + Kitesurf Aug 6).
- xAI section renamed **xAI / SpaceXAI (Grok)** after the completed rebrand;
  Grok 4.5 EU claim replaced with the actual July 17 API-console availability.
- Kimi K2.5 sunset language updated (ended May 25; full sunset Aug 31).
- ⚠️ Unverified hedges **removed** after primary verification: Perplexity PC
  for Windows (real URL found; duplicate entry merged −1), Seedance 2.5
  (seed.bytedance.com primary; Jimeng AI/Doubao Pro, not "Dreamina"),
  Grok Voice Think Fast 2.0, SeedRealtime (404 URL replaced; unconfirmed
  "300M users / ~50% pacing" figures dropped).
- Version pins refreshed across the stack: Claude Code 2.1.233, Codex CLI
  0.147.0, goose 1.46.0, AG2 1.0.2 (out of beta), Google ADK 2.7.0,
  Pydantic AI 2.31.0, Mastra 1.59.0, Agno 2.9.0, CrewAI 1.15.16, MAF 1.14.0,
  OpenAI Agents SDK 0.21.0, Agent Skills 0.6.7, Koog artifact 1.1.1,
  Pi v0.84.2, Aider "last release Feb 2026" (was wrongly "Aug 2025").
- Star counts: Browser Use 92K→109K (3 places), A2A 25K+, Hermes/Superpowers
  refreshed; Kimi K3 star badge repointed to the real `MoonshotAI/Kimi-K3`.
- ⚡ tags aged out per the 14-day rule (Gemini 3.6 Flash, Inkling-Small,
  Kimi K3 weights, FLUX 3, V4-Flash-0731, Milvus 3.0, Devin Stacked PRs,
  Cursor iPad, τ²-bench, ElevenLabs Series D — re-dated to its real Feb 4
  close) and added where earned (Claude Code, goose, Cursor, Amp, Waymo,
  Tesla FSD 2026.21.6…).
- Header/footer refreshed: Last Updated Aug 15, Resources 850+, latest
  additions "August 2026".

**Deliberately not added:** Qwen3.8-Max weights availability stated only via
the HF org listing (per-model API is gated); Cognition's $40B raise marked
"reported" (secondary digests only); Seedance 2.5 API prices (conflicting
secondary sources, no ByteDance rate card); an alleged "Meta pause on Muse
Video rollout" (no primary); CNBC's Unitree valuation cited from headline only.

### 2026-07-30 (d) — late-July ecosystem pass: primary-source upgrades for Cosmos 3, ElevenLabs, Browser Use

Worked through the remaining per-category research leads, verifying each against
a first-party page before writing. Highlights are where the existing entry was
sourced from secondary coverage and turned out to be thinner or vaguer than what
the vendor itself published.

- **NVIDIA Cosmos 3** — entry was cited to an Axios news roundup and described
  only as "trained on physics and spatial geometry rather than just text."
  Repointed to [NVIDIA's own announcement](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/)
  and rewritten from it: unifies vision reasoning + multimodal generation +
  action prediction; reported top-ranked open VLM on VANTAGE-Bench and the TAR
  traffic-anomaly challenge; leads Physics-IQ / R-Bench / PAI-Bench for world
  generation. **Added the licence, which was missing entirely** — Linux
  Foundation **OpenMDW 1.1**, a single model-centric licence covering weights,
  architecture, docs, datasets, benchmarks and code. Also added **Cosmos 3 Edge**
  (4B, on-device) and the **Cosmos Coalition** (FANUC, Fujitsu, Sony Group).
- **ElevenLabs** — added the **$500M Series D at $11B valuation** and the
  **$500M ARR** milestone, both from the vendor's own blog index, with BlackRock
  and NVIDIA among new investors.
- **Browser Use** — version stamped at **v0.13.7 (July 27, 2026)** from the
  releases API.

### Deliberately not added
Roughly a third of the surveyed items were left out for lack of a primary
source, including: an alleged OpenAI agent zero-day third-party breach (no
official disclosure, only forum/newsletter chatter); several large funding
rounds visible only in aggregator summaries; a phone-call agent service sourced
to Medium posts; and assorted benchmark leader claims. A reported
"LangGraph v1.3.14" was rejected because the releases API returns **1.2.10** as
latest — the list keeps the API-verified figure.

Two claims in the survey were also contradicted by evidence already gathered
earlier in this run and were **not** propagated: that Claude Fable 5 / Mythos
Preview are unconfirmed product names (they appear in Anthropic's own pricing
documentation), and that Claude Opus 4.8 may not exist (it is listed on
Anthropic's pricing page as a legacy tier).

---

### 2026-07-30 (c) — follow-up: licence corrections, unshipped-weights flags, Qwen3-Embedding added

Second pass over the local-model / embedding research, after verifying each
remaining lead against the Hugging Face API directly rather than trusting the
research summary.

- **MiniMax M3 was labelled MIT — it is not.** The model card declares
  `license: other` with `license_name: minimax-community`, i.e. a bespoke
  community licence. Corrected in en/zh/ja, added the real weights path
  (`MiniMaxAI/MiniMax-M3`, 82 files, ungated) and a pointer to the benchmark
  caution for its SWE-bench Pro figure. This is the third licence mislabel found
  this run (after Kimi K3 and Gemma) — "open weights" kept getting written as
  "MIT/Apache" without checking.
- **Inkling-Small is announced but unshipped.** It was listed as a plain
  available model with "12B active parameters". Verified: the `thinkingmachines`
  HF org contains only `Inkling` and `Inkling-NVFP4`, there is **no
  `Inkling-Small` repo**, and the official Inkling page lists only the 975B/41B
  configuration. Now tagged 🧪 with an explicit "weights not published yet" note;
  the reported ~276B/12B figure is included but marked as unconfirmed rather
  than stated as fact.
- **+ Qwen3-Embedding-8B / -4B / -0.6B** added to the Embedding Models table
  (all Apache-2.0, HF-verified, `-0.6B` past 10M downloads). The table previously
  listed only proprietary APIs plus BGE-M3/Jina/Nomic, so the strongest
  self-hostable multilingual option was missing entirely. Added a note that
  there is **no OpenAI `text-embedding-4`** as of 2026-07-30.
- **+ MiniMax-M3** row in the local-deployment table with an honest
  "total params not disclosed" cell rather than a guessed number.

Benchmark leader figures from this research were **not** written in: the same
suites had three different reported leaders across sources, and none traced to a
primary leaderboard. That is what the new benchmark caution block exists for.

---

## 2026-07-30 (b) — recommendation-freshness overhaul: stale advice purge, fabricated entry removed, verified pricing/local-model rebuild, two new audit gates

This run targeted a failure mode the existing checks were blind to. `sync_audit.py`
guards en/zh/ja structure and `check_markdown.py` guards syntax, but nothing
guarded whether the sections that tell a reader **what to use today** were still
naming current models. They were not. The Model Selection section still opened
with "Claude Opus 4.7 (/think xhigh)" and "Gemini 2.5 Pro — 2M context" — one
model two generations superseded, one context window that was never real.

### 🚨 Removed — fabricated entry
- **"Llama 5" (600B+, April 8 2026) did not exist and has been removed.** It was
  widely repeated by AI-news aggregators and is asserted confidently by LLM
  search summaries, which is how it got in. Verification: the `meta-llama`
  Hugging Face organisation contains **no Llama-5 weights of any kind** (newest
  Llama-family upload is Llama-4-Maverick, 2025-05-22; a search for `Llama-5`
  under that author returns 0 results), and Wikipedia's Llama article states
  "the latest version is Llama 4, released in April 2025" and that **Muse Spark
  replaced the Llama line in April 2026**. The slot now holds an explicit
  ❌ debunk note rather than a silent deletion, so the claim doesn't get
  re-added by the next contributor who reads it elsewhere. A matching
  Anti-Picks row now warns against building on unreleased flagships generally.

### ~ Corrected against primary sources
- **API cost table rebuilt** from `platform.claude.com/docs/en/about-claude/pricing`
  and `developers.openai.com/api/docs/pricing.md`. Added Opus 5, Fable 5, GPT-5.5,
  GPT-Realtime-2.1, DeepSeek V4-Pro; added a Max Output column.
- **Claude Haiku 4.5 was listed at 1M context — it is 200K.** Fixed in the table
  and in Model Selection.
- **Gemini 2.5 Pro's context window is 1M, not 2M**, in all three languages. The
  2M figure belongs to the still-unreleased Gemini 3.5 Pro. `freshness_audit.py`
  now fails the build if this reappears.
- **o3 retirement dates split correctly**: leaves ChatGPT 2026-08-26, but the
  `o3-2025-04-16` / `o3-pro-2025-06-10` **API snapshots are removed 2026-12-11**
  per OpenAI's deprecations page, replacement `gpt-5.6-sol`.
- **GPT-Live-1 clarified as ChatGPT-only** — it is real ([OpenAI, July 8](https://openai.com/index/introducing-gpt-live)),
  but there is no `gpt-live-1` API model; `gpt-realtime-2.1` and
  `gpt-live-transcribe` are the programmatic paths.
- **DeepSeek V4 pricing re-confirmed flat** (no peak/off-peak) directly from the
  official pricing page, with cache-hit rates ~2% of cache-miss.
- **Grok 4.5 re-confirmed** at 500K context, $2/$6, from `docs.x.ai/docs/models`.

### ~ Local-deployment table rebuilt with verified HF paths
Every row now carries the **exact Hugging Face repo id**, license, and separate
total/active parameter columns, all checked against the HF API on 2026-07-30.
- **"Gemma 4 27B" does not exist** and has been removed — the real Gemma 4 line
  is E2B / E4B / 12B / 26B-A4B / 31B.
- **Mistral Small 4 is a 119B MoE with 6B active**, not "24B dense"; correct id
  is `mistralai/Mistral-Small-4-119B-2603`.
- **Qwen3.6-35B-A3B added** — 3B active params makes it the best quality-per-GB
  local pick, and it was absent entirely.
- Added Inkling, DeepSeek V4-Flash/Pro, Kimi K3 rows with honest VRAM tiers, and
  a note that MoE "fits in 4 GB" claims mean *fits with offloading*.
- **Licensing corrected**: Kimi K3 is a bespoke non-OSI licence with a revenue
  threshold, and Gemma is under the Gemma Terms of Use — neither is Apache/MIT.

### + Added
- **[Gemini 3.6 Flash](https://github.com/google-gemini/cookbook)** and
  **[Gemini 3.5 Flash-Lite](https://github.com/google-gemini/cookbook)** (both
  July 21, 2026) — **neither was listed at all.** Confirmed first-party via the
  official Gemini cookbook commit "Add Gemini 3.6 Flash & Gemini 3.5 Flash-Lite"
  and the `gemini-3.6-flash` / `gemini-3.5-flash-lite` ids in its quickstart.
  3.6 Flash is stronger on agentic/multimodal work *at a lower price than* 3.5
  Flash; 3.5 Flash-Lite is now the cheapest Gemini tier.
- **[Gemini 3.1 Pro](https://deepmind.google/technologies/gemini/)** as its own
  entry, flagged `-preview` with no free tier.
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** v2.21.0 — a major
  framework that was **missing from the Frameworks section entirely**.
- **Benchmark reading guide** at the top of Benchmarks & Leaderboards, covering
  (a) that three reputable trackers gave three different SWE-bench Verified
  leaders on the same day with an ~8-point spread, (b) that **SWE-bench Pro is
  compromised** — OpenAI's 2026-07-08 audit found ~27% (AI reviewer) to ~34%
  (human engineers) of its 731 public tasks defective and withdrew its
  recommendation — and (c) that mid-90s saturation makes sub-point gaps
  meaningless. SWE-bench Pro's own entry now carries the warning inline.
- Version stamps refreshed from the GitHub releases API for LangGraph (1.2.10),
  **CrewAI (1.15.9, July 30 — the list said 1.14.6)**, Mastra
  (`@mastra/core@1.53.0`), Google ADK (v2.5.0).

### 🔧 Tooling — two new gates, both wired into CI
- **`scripts/freshness_audit.py`** — fails if an advisory section recommends a
  superseded model, and catches recurring factual traps (the 2M/2.5-Pro
  conflation, Opus 4.7 "200K", "$15/$75" Opus pricing). It is deliberately
  scope-aware: historical sections and *inventory* tables may name old models,
  Anti-Picks rows may name them in the "don't use" column, but the "use instead"
  column and all prose advice must be current. First run flagged **134 stale
  recommendations** across the three files; now zero.
- **`scripts/refresh_counts.py`** — recomputes every advertised count from the
  file itself and rewrites it. The nav table claimed "23+" frameworks against 43
  actual and "16+" security tools against 33; the badge said 780+ against 812.
  Undercounts look plausible so nobody ever notices. `--write` fixes all three
  files; **58 stale counts** corrected on first run.
- `.github/workflows/structure-check.yml` now runs `sync_audit.py`,
  `check_markdown.py`, and `freshness_audit.py` on every PR and push to main.

### Verification note
Where a claim could not be traced to a primary source it was **left out**, not
guessed. Several benchmark leader figures reported by search summaries were
rejected on exactly this basis. `web_fetch` is blocked in this environment by
SSRF protection (WSL DNS maps public hostnames into `fc00::/7` / `198.18.x`), so
verification went through `tools/fetch-verify.sh` (curl + real UA + pandoc,
printing HTTP status), the GitHub releases API, and the Hugging Face models API.

---

## 2026-07-30 — July 30 maintenance: PR #68/#69/#70, late-July additions, factual corrections, **full en/zh/ja lockstep restored** + tooling

### PR triage (all three accepted, merged-by-maintainer with en/zh/ja sync)
- **PR #68 — [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench)** (reacher-z, discloses maintainer affiliation) — **accepted, with corrected figures.** The submitted entry said "283 tasks across 163 websites"; the [arXiv abstract](https://arxiv.org/abs/2604.08523) states **153 everyday online tasks across 144 platforms in 15 categories**, and claw-bench.com's current leaderboard shows a 130-task / 63-platform slice. Listed with the paper's numbers plus the headline result (Claude Sonnet 4.6 at 33.3%). Real project: 536 stars, Apache-2.0, pushed 2026-07-28. Added to **Agent Evaluation & Observability**.
- **PR #69 — [AICraft](https://github.com/Easlie114514/AICraft)** (easlie114514) — **accepted, tagged ⚠️ Unverified + 🇨🇳.** Real repo (Apache-2.0, Python FastAPI + React 19 + ChromaDB) but created June 2026 with 10 stars, 0 forks and a sole maintainer, so it carries the same Unverified treatment as comparable new self-submissions. Added to **Computer Use & Desktop Agents**.
- **PR #70 — [Darkmoon](https://github.com/ASCIT31/Dark-Moon)** (Dark-Moon-X) — **accepted.** Healthy project: 791 stars, 132 forks, 8 contributors, GPL-3.0, pushed 2026-07-27. Kept the contributor's suggested section (**Agent Security**) and expanded the one-liner to cover the privacy-gateway design (real IPs / hosts / credentials / paths replaced with deterministic placeholders before anything reaches the LLM, rehydrated locally).

### ~ Corrected (each re-verified against a primary source this run)
- **MCP 2026-07-28 spec** — was listed as an upcoming target and **linked to the May 21 release-candidate post**. The spec [shipped on schedule on July 28, 2026](https://blog.modelcontextprotocol.io/posts/2026-07-28/); URL repointed to the actual release post and the entry rewritten from it: stateless core (no `initialize` handshake, no protocol session), Multi Round-Trip Requests replacing held-open bidirectional streams, `Mcp-Method`/`Mcp-Name` header routing, cacheable list results, RFC 9207 issuer validation, DCR → CIMD, Tasks joining MCP Apps + EMA as extensions, formal 12-month deprecation window. Also removed a now-redundant duplicate timeline row that mis-stated the auth change as "OAuth 2.1 alignment".
- **Manus AI** — the list still implied a completed Meta acquisition. [China's NDRC blocked the ~$2B takeover on April 27, 2026](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer) and ordered the parties to withdraw. Both Manus entries now describe ownership as contested/unresolved, while noting manus.im still displays its "part of Meta" banner (confirmed live).
- **Kimi K3 open weights** — was "July 27, 2026 (promised)". The weights **shipped**: [moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3), ungated, 97 safetensors shards, `lastModified` 2026-07-27, ~99K downloads. Corrected the spec too — **2.8T total / 104B activated** (the list omitted the activated count), 93 layers, 896 experts (16 selected + 2 shared), MoonViT-V2 401M vision encoder, MXFP4 weights + MXFP8 activations via QAT, bespoke Kimi K3 License with a $20M-revenue MaaS threshold. Added real API pricing from [Moonshot's own docs](https://platform.kimi.ai/docs/pricing/chat-k3.md): $0.30 cache-hit / $3.00 cache-miss input, $15.00 output per 1M, plus `reasoning_effort` and K3-only `tool_choice` / dynamic tool loading.
- **DeepSeek V4 pricing** — the list claimed the V4 launch "introduced peak/off-peak API pricing (2× during Beijing peak hours)". [DeepSeek's official pricing page](https://api-docs.deepseek.com/quick_start/pricing) shows **flat single-rate pricing with no time tiering**. Replaced with the actual published rates for both tiers (Pro $0.003625/$0.435/$0.87; Flash $0.0028/$0.14/$0.28 per 1M), plus 384K max output and concurrency limits.
- **Google ADK** — "v2.0 in beta (v2.0.0b1, April 2026); latest stable v1.33" was badly stale. Current release is **v2.5.0 (July 16, 2026)** with a parallel v1.36.x maintenance line (v1.36.2, July 21), verified via the GitHub releases API. Fixed in both places it appears.

### + Added (web-verified; mirrored en/zh/ja)
- **[Anthropic ↔ AMD](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)** (July 22, 2026) — up to **2 GW** of Instinct MI450/MI455X in AMD Helios racks from H1 2027; AMD to invest **up to $5B** in Anthropic. → Foundation Models › Anthropic + timeline.
- **[Anthropic's position on open-weights models](https://www.anthropic.com/news/position-open-weights-models)** (July 27, 2026) — Dario Amodei: "Anthropic has never advocated for a ban on open-weights models." → Foundation Models › Anthropic + timeline.
- **[FLUX 3](https://bfl.ai/blog/flux-3)** (July 23, 2026, early access) — Black Forest Labs' first unified multimodal model (image + video + audio + action prediction in one architecture), 20s video with native synchronized audio; vendor-reported preference rates included and labelled preliminary. → Image Generation + timeline.
- **[Reve](https://reve.com/)** — layout-first image model with native 4K and element-level re-rendering. → Image Generation.
- **[Decart Lucy 2.5](https://decart.ai/)** (July 2026) — real-time video/world transformation behind Decart's "Live AI" push. → Video Generation.
- **[Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0)** (July 29, 2026) — full-text search, monitors & alerts, Observations/Metrics API v2 claimed up to 165× faster. → Eval & Observability + timeline.
- **[Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0)** (tagged July 29, 2026) — lake-native External Collections over Parquet/Lance/Iceberg, Storage V3, `TEXT` as a first-class type, multi-vector `StructList`. → RAG & Knowledge + timeline.
- **[Elicit](https://elicit.com/)** — research assistant; shipped a public [API + MCP server](https://elicit.com/blog/elicit-api) on July 15, 2026. → AI Research Tools.
- **[Amp](https://ampcode.com)** (Sourcegraph) — **was missing entirely.** Subscriptions beta (July 18), self-scheduling agents (July 21), Multiplayer shared threads (July 22), [event-driven Orbs](https://ampcode.com/news/event-driven-orbs) (July 23). → Terminal & CLI Agents.
- **[ZCode](https://zcode.z.ai)** (ZCode 3.0, July 2026) — Z.ai's official agentic dev environment for GLM-5.2. → Terminal & CLI Agents.
- **[RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/)** — CVSS 10.0 unauthenticated MCP bridge in Ruflo reaching 233 tools; poisoned **AgentDB** memory survives the patch, so recovery needs credential rotation *and* a memory audit. → Agent Security + timeline.
- **[Claude Code symlink exfiltration](https://hackread.com/tego-ai-discloses-second-claude-flaw-in-a-week-hidden-link-silently-sends-files-to-attackers/)** (Tego AI, July 24, 2026) — `CLAUDE.md` `@import` via symlink pulls out-of-project files into the first request with no prompt; Anthropic closed it "Informative". → Agent Security.
- **[LangChain Retrievers](https://github.com/langchain-ai/langchain)** and a second **[DSPy](https://github.com/stanfordnlp/dspy)** listing — these existed only in zh/ja; English counterparts added so EN remains the superset.

### 🔁 en/zh/ja lockstep — drift eliminated (the big one)
The three files had silently diverged. Entry counts were **795 / 794 / 792** with 12 groups of real structural drift; they are now **782 / 782 / 782 with zero drift**, verified mechanically.
- **zh and ja were missing the entire Quick Navigation table** (28 rows) — rebuilt in both, using each file's own translated anchors.
- **ja was missing the whole "Ecosystem Choices" subsection** — added.
- **Entries were filed under the wrong headings**, silently misleading readers browsing by section. Fixed ~30 placements, including: `physical-ai-toolchain` + `PhyAgentOS` sitting in *Terminal & CLI Agents* instead of *Physical AI › Foundational Models*; 4 IDE tools (Cursor Router, Devin Desktop, JetBrains Rider 2026.2, Android Studio Quail 2) filed under *Autonomous Software Engineers*; **9–11 humanoid-robot entries filed under *Autonomous Driving***; DeepLearning.AI courses and the Agent Hospital paper filed under *Curated Lists*.
- Removed a stale zh/ja-only duplicate (`Tesla Optimus Gen3 → tesla.com`, superseded by the richer teslarati-sourced entry) and a duplicated ja Braintrust row.
- Normalized entry **ordering** to match EN across 17 sections.
- Backfilled 9 Notable-Projects entries missing from zh/ja (Google I/O 2026, Alibaba summit, Guaranteed Capacity, JADEPUFFER, Kimi K3, Antigravity 2.0, GPT-5.6 Sol delay).

### 🔧 Tooling added
- **`scripts/sync_audit.py`** — structural drift auditor. Compares the three files positionally (headings are translated, so it matches on level/order and on non-translatable URLs), reports per-section missing/extra/misordered entries via multiset comparison, and flags repeated URLs only when the repeat count is *asymmetric* across languages (8 OpenAI models legitimately sharing `openai.com` is fine; the same URL appearing 3× in one language and 2× in another is not). Exits non-zero on drift, so it can gate CI.
- **`scripts/check_markdown.py`** — catches what a link checker can't: in-page anchors that don't resolve to a real heading (approximating GitHub's slug algorithm), table rows whose column count disagrees with their table, malformed entry syntax, and unclosed code fences.

### ✅ Verification performed
- **30/30 new-or-repointed URLs return HTTP 200** (checked individually).
- `scripts/sync_audit.py` → *en/zh/ja fully in sync* (115 headings, 782 entries each).
- `scripts/check_markdown.py` → *structurally clean* on all three files.
- Repo health re-checked via the GitHub API for 19 listed projects. Two are worth noting as genuinely quiet: **explodinggradients/ragas** (last push 2026-02-24) and **THUDM/AgentBench** (last push 2026-02-08); everything else was pushed within the last few days.
- **Deliberately omitted:** a reported "Google Lyria 3.5 / Flow Music" launch. Multiple secondary sources describe it, but no canonical announcement URL could be resolved, so it was left out rather than cited speculatively. Also omitted: several claims that arrived without a fetchable primary source (an FCC humanoid-import order, an OpenAI Atlas shutdown, a Midjourney V8.1 default change) — flagged for the next run, not published on secondhand evidence.

### ~ Changed
- **Badges** (all three files): Last Updated → July 30, 2026; Resources → 780+; Spam_Audited → 2026-07-30. EN footer resource count and date updated to match.

## 2026-07-25 — July 25 maintenance: Claude Opus 5, Inkling, PR #64/#65 (Genesys + Hellomatik), en/zh/ja sync; wave-2 cross-category expansion

### PR triage
- **PR #64 — Genesys (Astrix Labs)** — **accepted & manually merged**. Causal-graph memory engine (AGPL-3.0, MCP-native, 13 tools); author-reported LoCoMo score 85.55; single-maintainer self-submitted entry labelled ⚠️ Unverified per project convention. Placed in **Agent Memory** section. Entry synced to zh-CN and ja; PR closed with maintainer-merge comment.
- **PR #65 — Hellomatik** — **accepted & manually merged**. Commercial AI agent platform (WhatsApp/email/web, Shopify/Stripe/Sage integrations, 25–30% claimed chat-to-sale conversion rate); labelled 💰 Freemium + ⚠️ Unverified. Placed in **Enterprise Agent Platforms** (more accurate than original PR position). Entry synced to zh-CN and ja; PR closed with maintainer-merge comment.

### + Added (web-verified; mirrored en/zh/ja)
- **[Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)** (Anthropic, July 24, 2026) — fifth-generation flagship, near Fable 5 performance at $5/$25 per million in/out tokens; 1M context, 128K output; default on Claude Max; API: `claude-opus-5`. Added to **Foundation Models › Anthropic** and **2026 AI Timeline**.
- **[Inkling](https://thinkingmachines.ai/blog/introducing-inkling)** (Thinking Machines Lab / Mira Murati, July 15, 2026) — 975B MoE (41B active), 45T-token pretraining, 1M context, Apache 2.0 open weights; natively multimodal (text/image/audio/video); Inkling-Small (12B active) ships alongside. New **Thinking Machines Lab** subsection added to Foundation Models. Added to **2026 AI Timeline**.
- **[Genesys](https://github.com/Astrix-Labs/Genesys)** (PR #64) — causal-graph memory engine, ⚠️ Unverified, added to **Agent Memory**.
- **[Hellomatik](https://hellomatik.com)** (PR #65) — AI agent platform, 💰 Freemium + ⚠️ Unverified, added to **Enterprise Agent Platforms**.

### ~ Changed
- **2026 AI Timeline**: 2 new rows added (Inkling Jul 15, Claude Opus 5 Jul 24) across all three language files. Note: Grok 4.5, Kimi K3 were already present from the Jul 17 audit pass.
- **Badges**: Last Updated → July 25, 2026; Resources → 590+; Spam_Audited → 2026-07-25 across all three README files.

### en/zh/ja sync (wave-1)
- All 4 new entries (Claude Opus 5, Inkling, Genesys, Hellomatik) present in README.md, README.zh-CN.md, and README.ja.md.
- Chinese descriptions: natural technical Chinese. Japanese descriptions: standard technical Japanese with appropriate katakana.

### + Added — Wave 2: Cross-category expansion (en/zh/ja sync)

**Multimodal & Generative AI**
- **[Qwen-Image-3.0](https://qwenlm.github.io/)** (Alibaba, July 20, 2026) — third-generation image model, photorealism + text rendering + multi-subject consistency. Added to **Image Generation**.
- **[Gemini Omni Flash (video)](https://deepmind.google/technologies/gemini/)** (Google, July 2026 preview) — high-speed near-real-time video generation. Added to **Video Generation**.
- **ElevenLabs Eleven v3 / ElevenLabs (Voice section)** — July 2026 update appended: Music Finetunes API, per-agent sentiment analysis, nested transfers, RAG KB queries, faster generation.

**Agent Frameworks**
- **Microsoft Agent Framework** — v1.12.1 (July 22, 2026) details appended to existing entry.
- **[ServiceNow Build Agent](https://www.servicenow.com/products/ai-agents/)** (GA July 2026) — cross-IDE AI agent for Cursor/Devin Desktop/Claude Code/GitHub Copilot. Added to **Agent Frameworks**.

**Agent IDEs & Visual Builders**
- **[Cursor Router](https://cursor.com/)** (July 2026) — intelligent model-routing system (Intelligence/Balance/Cost modes), Grok 4.5 integration.
- **Devin Desktop July 2026 updates** — GPT-5.6/Claude Opus 5/Claude Fable 5 support, Devin Outposts, Agentic MapReduce, Poke acquisition.
- **[JetBrains Rider 2026.2](https://www.jetbrains.com/rider/)** (July 22, 2026) — enhanced AI agent intelligence, GitHub Copilot integration.
- **[Android Studio Quail 2](https://developer.android.com/studio)** (July 2026) — redesigned Agent Mode, memory leak detection, AI crash analysis.

**Coding Agents**
- **[ChatGPT Work](https://openai.com/chatgpt/work/)** (OpenAI, July 9, 2026) — multi-step autonomous work agent for files/apps.
- **[Cursor iOS](https://cursor.com/)** (July 2026) — mobile app for iOS development.

**Physical AI & Embodied Agents**
- Intro paragraph updated: "2026 H1 humanoid robot startups raised a record $8.6B globally."
- **[Boston Dynamics Atlas Gen 5](https://www.bostondynamics.com/atlas)** (2026) — fifth-generation Atlas, order of magnitude less complex, Hyundai + Google DeepMind deployments.
- **[Figure 03 × BMW](https://www.figure.ai/)** (June–July 2026) — Figure 03 deployed in BMW Spartanburg automotive plant.

**Browser & Web Agents**
- **[Safari MCP Server](https://developer.apple.com/safari/technology-preview/)** (July 1, 2026, Safari Technology Preview 247) — Apple's native browser-level MCP integration; first major browser with native MCP support.

**Voice & Multimodal Agents**
- **[GPT Voice](https://openai.com/)** (OpenAI, July 23, 2026) — voice interface for ChatGPT Work, GPT-Live powered.

**Personal AI Agents**
- **Gemini Spark** — July 2026 expansion to Pro tier noted.
- **[Gemini Notebook](https://notebooklm.google.com/)** (July 2026) — NotebookLM rebranded; adds code execution, chart generation, source citation.

**Mobile Agents**
- **[iOS 27 Siri AI (preview)](https://www.apple.com/ios/)** (Preview July 2026, GA fall 2026) — rebuilt Siri with cross-app context, natural language Shortcuts, multi-AI marketplace.
- **[EU Android AI Openness Ruling](https://ec.europa.eu/)** (July 17, 2026) — EU orders Google to give rival AIs deeper Android access by August 2027.

**Enterprise Agent Platforms**
- **[OpenAI Presence](https://openai.com/)** (July 22, 2026) — enterprise agent deployment platform, 75% claimed autonomous phone support resolution.

**Agent Evaluation & Observability**
- **[aws-bench](https://github.com/aws-samples/aws-bench)** — AWS open-source benchmark for AI agents on AWS-specific tasks.

**AI Research Tools**
- **[Strands Evals (AWS)](https://github.com/strands-agents/evals)** — AWS evaluation framework for agent workflows, Apache-2.0.

**Chinese AI Ecosystem**
- **[Kimi K3](https://kimi.moonshot.cn/)** (Moonshot AI, July 16, 2026) — 2.8T MoE, open weights July 27.
- **[Qwen 3.8-Max](https://qwenlm.github.io/)** (Alibaba, July 19, 2026 preview) — 2.4T MoE preview.
- **[DeepSeek V4](https://www.deepseek.com/)** (July 2026) — 1M context, tiered pricing.

**2026 AI Timeline**
- Added 8 new rows: Jul 17 (EU ruling), Jul 19 (Qwen 3.8-Max), Jul 20 (Qwen-Image-3.0), Jul 22 (Grok 4.5 rollout + MAF v1.12.1 + OpenAI Presence), Jul 23 (GPT Voice), Jul 27 (Kimi K3 open weights), Jul 28 (MCP spec).
- Jul 8, Jul 9 entries confirmed already present from wave-1/prior pass; no duplication.

### ~ Changed (wave-2)
- **Badges**: Resources → 610+ across all three README files.

### en/zh/ja sync (wave-2)
- All wave-2 entries mirrored across README.md, README.zh-CN.md, and README.ja.md.
- Chinese: natural technical Chinese, CN flag emoji on Chinese-lab entries. Japanese: standard technical Japanese with katakana for product names.

### ✓ Verified
- Claude Opus 5: pricing and context window confirmed via `anthropic.com/news/claude-opus-5`.
- Inkling: Apache 2.0 license, Mira Murati founding, parameter counts confirmed via `thinkingmachines.ai` and Hugging Face model card.
- Genesys: GitHub repo `Astrix-Labs/Genesys` confirmed live, AGPL-3.0 license, MCP tools count, LoCoMo score per author.
- Hellomatik: `hellomatik.com` confirmed live, Startupbase listing, integrations confirmed.

## 2026-07-17 (second pass) — Full-list verification audit: 150+ corrections, drift elimination, en/zh/ja lockstep

### Context
- Every category was re-verified entry-by-entry against primary sources (vendor blogs, GitHub repos, release pages, leaderboards) by parallel research passes. This pass focused on **accuracy** — fixing fabricated/stale claims that had accumulated — plus verified mid-July additions.

### ~ Corrected (major, all mirrored en/zh/ja)
- **Fabrications removed**: CrewAI 1.15.2/1.15.3 and LangGraph v1.2.9 (versions don't exist), "Google ADK 2.0 GA" (only v2.0.0b1 beta exists), "Devin 3.0" (no such release), "Genie 4", "DeepSeek-R2" (marked 🧪 unreleased/rumored), "Hieroglyphic Benchmark" (leak blogspam, deleted), fake WebArena "Muse Spark 69% leaderboard" claim, MCP 2026-07-28 invented features (Triggers / Skills-over-MCP), "Gemini 2.5 Pro + Deep Think Jun 22, 2026" timeline row (2025 event), Samsung/Cursor/CodexCLI embellishments.
- **Status fixes**: Claude Fable 5 — export controls lifted Jun 30, global access restored Jul 1 (entry previously still said "offline"); PyRIT is NOT archived (moved to microsoft/PyRIT, active); Void is paused, not archived; Roo Code discontinued → Roomote pivot; Rasa & AutoGen & FastAgency & Aider & Inflection & Yi-Lightning → 💤; AgentGPT archived 2026-01 (not 2025-04); GPT Engineer archived 2026-04; Vanna 2026-03; Rebuff 2025-05; Limitless acquired by Meta; Moveworks acquired by ServiceNow (closed Dec 15, 2025); Manus acquired by Meta (~$2B); MultiOn 📦 (redirects to AGI, Inc.); OpenAI Operator → ChatGPT Agent.
- **Repo moves/renames**: A2A → a2aproject/A2A, Phidata → agno-agi/agno, Firecrawl → firecrawl/firecrawl (AGPL-3.0), Docling → docling-project, MetaGPT → FoundationAgents, SWE-bench → SWE-bench org, Codegen → codegen-sh/codegen, Vocode → vocode-core, AppAgent → TencentQQGYLab, Cozeloop → coze-loop, Lobe Chat → LobeHub, OpenCode → anomalyco (180K+ stars; archived namesake clarified, Crush successor added), Kilo Code → kilo.ai (old link was an unrelated Finnish boating site), Braintrust SDK split, NVIDIA Cosmos → cosmos-predict2, Hy3 badge/URLs.
- **Numbers/dates**: GPT-5.6 pricing verified against OpenAI pricing page (Sol $5/$30, Terra $2.50/$15, Luna $1/$6; 1M context); Kimi K3 $3/$15; K2.6 $0.95; Suno V4 → v5.5; Midjourney V8.1 Apr 14; Recraft V4.1; Hailuo 02 → 2.3; ChatGPT Images 2.0 / gpt-image-2 Apr 21; Koog May 21; Grok Build May 25 (+ ⚠️ repo-upload reports); Cursor SDK Apr 29; 1X NEO pre-orders Oct 28, 2025; Prometheus $12B @ $41B; FSD v13 → v14; ERNIE 5.0 Nov 13, 2025 (+ ERNIE 5.1 May 8); Command A Mar 2025 (+ Command A+ May 20); Nova family Dec 2, 2025; benchmark leaderboards refreshed to July 2026 (BenchLM, ARC-AGI-2, OSWorld, Arena, Terminal-Bench 2.0/2.1, GDPval, τ²/τ³, Gartner MQ leaders incl. GitHub Copilot); compare tables refreshed (cost table now leads with GPT-5.6 / Sonnet 5 / Opus 4.8 / Fable 5 / Gemini 3.1 Pro; stamps → 2026-07-17).
- **Tag hygiene**: all invalid 🆇 tags → 🇨🇳; ⚠️ Unverified applied consistently to early-stage/self-submitted entries (CorpusIQ, Agentage, mcp-gateway, agent-memory, prompt-firewall, AgentGate, WalletPrint, Ontheia, AI Growth Agents); Declaration of Intelligence downgraded to ⚠️ draft (v0.2, handful of signatories).
- **Structure**: duplicate entries merged/removed (OpenAI Agents SDK ×2, E2B ×2, GAIA/GDPval/ALE dups, Perplexity Computer dup, Nokia/Alteryx strays above tables, misfiled Scout under A2A, 8 duplicate July timeline rows); section taglines restored under headings; CC0 button removed (license is MIT); category/resource badges reconciled (580+).

### + Added (verified; mirrored en/zh/ja)
- **Models**: ChatGPT Work (Jul 9), Leanstral 1.5 (Jul 2), Robostral Navigate (Jul 8), Hunyuan Hy3 official release (Jul 6, Apache 2.0), Step 3.7 Flash, ERNIE 5.1, Command A+, Nemotron-Labs-TwoTower, ZCode (Zhipu, Jul 2), Seedance 2.5 (Jun 23), HappyHorse 1.1 (Jun 23, replaces wrongly-named "Tianma").
- **Standards/Frameworks**: AGENTS.md, goose (Block, AAIF), Crush, OpenCode (anomalyco).
- **Coding/Benchmarks**: Devin Security Swarm (Jul 1), Harbor, ARC-AGI-3, Qwen Code.
- **Browser/Voice**: Claude in Chrome, Perplexity Comet, Grok Voice Agent Builder (Jul 1).
- **Physical AI**: Hyundai completes full Boston Dynamics buyout (~$3.4B valuation), Mitsubishi Motors × Highlanders MOU (Jul 9, corrected from fabricated "N" naming).
- **Research/Learning parity**: Hugging Face Transformers + DeepLearning.AI Short Courses added to EN (were zh/ja-only).

### en/zh/ja sync audit
- Entry sets now **identical across all three languages (584 external-link entries each)** — 22 EN entries backfilled into zh, 24 into ja; stale zh/ja-only dupes (Midjourney V7, Recraft V3) removed; July timeline block rewritten identically (17 rows) in all three.

### ✓ Verified
- Every correction above traces to a primary source checked this run (vendor blog / GitHub repo / release page / leaderboard). Local link-checker unavailable in this environment (network-restricted); link liveness spot-verified via fetches during the audit; CI lychee will re-check on push.

## 2026-07-02 — PR/issue triage, badges-refresh workflow merge, archived-repo flags, Claude Sonnet 5 + JADEPUFFER additions (en/zh/ja sync)

### PR / issue triage
- **PR #57 — automated badges-refresh workflow (`.github/workflows/refresh-badges.yml`)** — **merged**. Legitimate maintenance automation (cron-based star-count badge refresh), no spam flags, single-purpose diff.
- **PR #55 — cv.cm/v listing** — **closed**. Spam-guard flagged the identical `cv.cm/v` submission opened across 8 awesome-* lists within 14 days — self-promotional blast pattern per [contributing guidelines](CONTRIBUTING.md#-quality-gate--what-gets-in), independent of the product's own legitimacy.
- **PR #54 — AgentsCoin MCP listing** — **closed**. Spam-guard found 24 near-identical AgentsCoin PRs opened to awesome-* lists in the last 14 days (this repo included) — same blast pattern.
- **PR #52 — Hermes voice-agent listing** — **closed**. Spam-guard found 12 near-identical Hermes PRs opened to awesome-* / voice-agent lists within 14 days — same blast pattern.
- **Issue #56 — codex-profiles scope-check** — **closed**. Same "Scope check" issue text opened across dozens of other awesome-* / coding-agent lists within days — blast pattern, despite codex-profiles itself looking like a solid small tool (38 stars, active).
- All four closures used the standard courteous decline-with-reason template and left the door open for a single, unsolicited third-party nomination later if organic traction develops.

### + Added (real, web-verified developments; mirrored en/zh/ja)
- **Anthropic — [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)** (June 30, 2026): most agentic Sonnet release yet — approaches Opus 4.8 on agentic search (BrowseComp) and computer use (OSWorld-Verified) at higher effort settings, wider cost-performance range than Sonnet 4.6; now default for Claude.ai Free/Pro, also on Max/Team/Enterprise/Claude Code/API (`claude-sonnet-5`); intro pricing $2/$10 per million input/output tokens through Aug 31, 2026 (then $3/$15).
- **Security — [JADEPUFFER (Sysdig disclosure)](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/)** (July 2, 2026): first documented ransomware operation executed end-to-end by an autonomous AI agent — Langflow RCE (CVE-2025-3248) → credential harvesting → lateral movement to production MySQL/Nacos → self-corrected failure in 31s → ephemeral-AES-key encryption of 1,342 config items, rendering the ransom unpayable-but-unrecoverable. Added to **Agent Security** (flagged as a threat writeup, not a tool) and the **2026 AI Timeline**.
- **Agent Security de-drift**: found and fixed a zh-CN/ja drift vs. English — **AgentGate, ActPlane, Microsoft Prompt Shields, Agent Name Service (ANS), OpenAI Daybreak (June 2026 entry)** existed in README.md but were missing from README.zh-CN.md and README.ja.md. Backfilled all five into both localized files in the same order as English.

### ~ Changed
- **Archived-upstream flags** added across all three languages: **[PyRIT](https://github.com/Azure/PyRIT)**, **[OpenCode](https://github.com/opencode-ai/opencode)**, **[Void](https://github.com/voideditor/void)**, **[Verba](https://github.com/weaviate/Verba)** are all now GitHub-archived; each entry marked 📦 **Archived** with tense adjusted (Verba backfilled into the zh-CN/ja RAG tables where it was previously missing).
- **2026 AI Timeline** — 2 new rows (Claude Sonnet 5 Jun 30, JADEPUFFER disclosure Jul 2) across all three files.

### ✓ Verified
- Claude Sonnet 5 pricing/positioning confirmed directly from `anthropic.com/news/claude-sonnet-5`.
- JADEPUFFER details confirmed via `hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/` (HTTP 200, live).
- PyRIT/OpenCode/Void/Verba archived status confirmed via GitHub API (`archived: true`).
- All 4 closed PRs/issues cross-checked against GitHub search API for repeat-submission counts before closing.

## 2026-06-19 — June 2026 trend backfill into README.md (en) + en/zh/ja re-sync & broken-link fixes

### Context
- The 4 recently merged community items (**Prismix**, **Agentage Memory**, **NotFair**, **WalletPrint**) were already present and localized in **all three** READMEs — verified in place (MCP / Tool & API Integration / Agent Security / Agent Evaluation), no action needed.
- A prior run had added six June 2026 trends to **zh-CN + ja only** — they were **missing entirely from README.md (English)** and several were mis-categorized. This run brings English to parity and re-syncs categories across all three.

### + Added to README.md (English) — web-verified, mirrored to existing zh/ja entries
- **Agent Frameworks**: **[Vercel Eve](https://github.com/vercel/eve)** (June 17, 2026, Vercel Ship 2026 — filesystem-first open-source TS agent framework, Apache-2.0) and **[Databricks Omnigent](https://github.com/omnigent-ai/omnigent)** (June 13, 2026 — open-source meta-harness over Claude Code / Codex / Pi, Apache-2.0).
- **Enterprise Agent Platforms**: **[Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents)** (June 16, 2026, Data + AI Summit), **[ZenseAI.AgentMesh (Zensar)](https://www.prnewswire.com/news-releases/zensar-technologies-launches-zenseaiagentmesh-to-accelerate-enterprise-ai-adoption-at-scale-302805437.html)** (June 19, 2026), **[Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/)** (June 3, 2026 global rollout).
- **Agent Security**: **[Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network)** (June 18, 2026 — agent payments + identity on Visa Intelligent Commerce).

### ~ Changed / de-drift (zh-CN + ja)
- Relocated mis-categorized entries to match the corrected English placement: **Vercel Eve** moved out of *Agent-to-Agent Protocol* into *Agent Frameworks*; **Genie One / ZenseAI.AgentMesh / Meta Business Agent / Omnigent** moved out of the tail of *Agent Evaluation & Observability* into *Agent Frameworks* (Omnigent) and *Enterprise Agent Platforms* (the rest). Eval sections now correctly end at **Prismix**.
- **Fixed 4 broken links** introduced by the prior run (all returned HTTP 404): `vercel.com/blog/eve` → `github.com/vercel/eve`; `databricks.com/blog/introducing-genie-one` → the full `…-genie-ontology-and-genie-agents` URL; `pymnts.com/…alchemy-teams-with-visa…` → CoinDesk; `about.fb.com/…/meta-business-agent-whatsapp-instagram-messenger/` → the official `about.fb.com/news/2026/06/meta-business-agent/`.

### ✓ Verified
- All 6 new/updated URLs return **HTTP 200** (curl GET, browser UA). Each trend appears exactly once per category and is consistent across en / zh-CN / ja.

## 2026-06-16 — Weekly maintenance: PR triage + June 12–13 updates + Foundation Models de-drift (en/zh/ja sync)

### PR triage
- **PR #41 — dependency-freshness-mcp** — **merged by maintainer with en/zh/ja sync** (contributor edited English only). MCP server giving AI coding agents fresh, cited npm/PyPI facts (latest version, deprecations, dated breaking-change diffs); remote via Apify Standby + local stdio. Spam-guard: ✅ no red flags. Added to **Tool & API Integration** in all three languages tagged 🆕 ⚠️ **Unverified** (brand-new single-maintainer repo, created 2026-06-08, 0 stars at listing) — consistent with The Colony's handling. Closed with a credit/thank-you comment.
- **PR #42 — Seedream AI Studio** — **closed as out-of-scope / SEO-blast spam**. `seedream4.video` is a third-party wrapper site whose own footer states it is "not affiliated with, endorsed by, or sponsored by ByteDance" (the PR mis-described it as "by ByteDance"). Spam-guard flagged 100 PRs / 14 days, 60 to awesome-* lists, identical title to 37 repos, plus a parallel "LLC Class" affiliate-link blast; submitter disclosed an automated outreach workflow. Closed politely (no merge).

### + Added (real, web-verified June 2026 developments; mirrored en/zh/ja)
- **OpenAI — [GPT-Rosalind](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind/)** (June 3, 2026): major update to OpenAI's life-sciences frontier model (drug discovery / genomics / quantitative biology / wet-lab; ≈31% fewer tokens than GPT-5.5 on long-horizon genomics); research preview opened worldwide, Novo Nordisk joins Amgen / Moderna / Allen Institute / Thermo Fisher.
- **Zhipu — [GLM-5.2](https://z.ai/blog/glm-5.2)** (June 13, 2026): coding-first 744B-MoE flagship, 1M-token context (~5× GLM-5.1), live across all GLM Coding Plan tiers; MIT open weights + API rolling out launch week (no benchmarks published at launch).
- **Moonshot — [Kimi K2.7 Code](https://kimi.ai/)** (June 12, 2026): coding-first successor to K2.6 — 1T MoE / 32B active, 256K context, Modified MIT, on Hugging Face + Kimi API; ~30% lower reasoning-token use, +21.8% on vendor Kimi Code Bench v2.
- **IDE — Windsurf → [Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop/)** (June 2, 2026): Cognition rebranded the Windsurf IDE to Devin Desktop (windsurf.com → devin.ai); Devin Local (Rust rewrite) replaces Cascade, Agent Command Center default surface, open Agent Client Protocol; Cascade EOL July 1, 2026.

### ~ Changed
- **Anthropic — [Claude Fable 5 + Mythos 5](https://www.anthropic.com/news/fable-mythos-access)** marked **⚠️ Access suspended June 12, 2026** in all three languages: a US-government export-control directive (received 5:21pm ET) ordered Anthropic to disable both models for all customers — the first government-forced takedown of a publicly deployed frontier model.
- **Header badges** — `Last Updated` → **June 16, 2026**, `Spam_Audited` → **2026-06-16** (all three READMEs).
- **2026 AI Timeline** — 4 new rows (Fable 5/Mythos 5 launch Jun 9, the Jun 12 suspension, Kimi K2.7 Code Jun 12, GLM-5.2 Jun 13) across all three files.

### ~ Sync / de-drift (README.md was internally inconsistent vs the zh/ja canonical structure)
- **Foundation Models de-duplicated (README.md)** — collapsed two duplicate `### MiniMax` sections into one (9 entries, M3 deduped, stray "(extra)" editing marker removed), merged the two `### ByteDance` sections, merged the split `### Meta` / `### Meta (Llama)` (kept Llama 5), and relocated StepFun + Baichuan to after Samsung — matching the zh/ja order. EN now has the same **28 provider sub-sections in the same order** as zh-CN / ja.
- **zh-CN / ja backfill for parity** — added the three **GPT-Realtime-2 / Translate / Whisper** model entries to the OpenAI section and **Claude Opus 4.7** + **Claude Finance JV** to the Anthropic section (were present in EN only). Every Foundation Models provider now has matching entry counts across all three languages.

### ✓ Verified
- `python3 scripts/check_links.py` — 764 URLs; the 170 flagged are all pre-existing third-party bot-blockers / anti-scrape hosts (x.ai, microsoft.ai, llama.meta.com, perplexity, news.bms.com, tesla, servicenow, reuters, …). **No newly introduced broken links.**

## 2026-06-12 — Re-rank by strength / recency / popularity + readability polish (en/zh/ja sync)

### + Added (same day, third pass)
### + Added (June 2026 massive expansion)
- **Foundation Models**: Gemini 3.5 Pro, Gemma 4 12B, DiffusionGemma (Google); Nemotron 3.5 ASR, Nemotron 3 Ultra 550B (NVIDIA); MiniMax M3; OpenAI Sites, Codex Business Plugins.
- **Frameworks & A2A**: Nokia NSP Agentic AI, Alteryx Agent Studio, Microsoft Agent 365 / Scout.
- **Physical AI**: NVIDIA Cosmos 3.
- **Tools & RAG**: ZoomMate, Oracle OCI Enterprise Cohere Rerank 4.

- **Anthropic** — [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) + [Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) (June 9, 2026): Anthropic's first publicly available Mythos-class model and its restricted-access Project Glasswing sibling, added to the top of the Anthropic section in all three languages (en/zh/ja).

### ~ Changed (no entries removed; ordering, placement, and sync fixes only)

**Category re-ranking — newest/strongest first** (verified against June 2026 coverage: the frontier race is GPT-5.5 vs Claude Opus 4.8 vs Gemini 3.5):
- **Anthropic** — [Claude Opus 4.8](https://www.anthropic.com/claude/opus) (May 28, flagship, leads SWE-bench-class coding) moved from bottom of section to **#1**, ahead of Opus 4.7.
- **Google DeepMind** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) + Gemini Omni / Omni Flash (I/O 2026) moved to top, ahead of Gemini 3.1 Pro.
- **OpenAI** — GPT-5.5 Instant (new ChatGPT default) promoted directly under the GPT-5.5 flagship trio.
- **xAI** — Grok 4.3 **GA** now leads the section ahead of the April beta entry.
- **DeepSeek** — V4-Pro / V4-Flash (the models) lead; the Agent-Harness hiring news follows.
- **IDE-Based Agents** — Cursor 3.4 / 3.3 / SDK (May 2026) moved above the older 3.09 entry.
- **Video Generation** — Runway Agent (May 13, first prompt-to-rough-cut production agent) leads the section.
- **MCP** — spec + 2026-07 RC restored to the top; the CorpusIQ community connector moved below official SDKs.

**Sync-drift repairs (zh-CN / ja, with README.md as source of truth):**
- De-duplicated **Claude Opus 4.8** (was listed twice in both zh-CN and ja Anthropic sections).
- Relocated ~18 entries that had piled up at the end of the 中国科学院/中国科学院 section (GPT-5.5 Instant, OpenAI Daybreak, Claude Finance Agents, Claude Add-ins/Dreaming, Mistral Medium 3.5, Voxtral TTS, Llama 5, MiniMax M2.5/M2.7/Hailuo 02/Music 2.6, Doubao 2.0, Seedance 2.0, Step 3.5 Flash, Baichuan-M3 Plus, Grok 4.3 GA) into their proper provider sections; added missing **StepFun** and **Baichuan** headings to zh-CN / ja to match README.md.
- Moved image-generation entries (Midjourney V8.1, Flux 2, Recraft V4, Kling IMAGE 3.0, Nano Banana 2, Sora 2 via Runway) that had drifted into the **Audio & Music** section of zh-CN / ja back into 图像生成 / 画像生成 and 视频生成 / 動画生成.
- Synced Coding Agents subsection placement: CLI tools (Codex Security, Gemini CLI, OpenCode, Grok Build, Antigravity CLI, Kimi Code CLI, MAI-Code-1-Flash) now live under **Terminal / CLI**, IDE tools (Roo Code, Void, JetBrains Rider skill) under **IDE**, Devin 2.2 under **Autonomous SWE** — consistent across all three languages.
- Added **Goose** (Block) to README.md Terminal & CLI Agents — it existed only in zh-CN / ja.

**Header badges** — `Last Updated` → **June 12, 2026**, `Spam_Audited` → **2026-06-12** (all three READMEs).

**Follow-up sync pass (same day)** — added the three May-2026 Cursor entries (3.4 Teams + PR review / 3.3 / SDK) to the zh-CN and ja IDE sections (now 642 / 639 entries); fixed a ja typo in the Kiro entry (「最大3だ 10 タスク」→「最大 10 タスク」, plus 驅動→駆動); realigned zh-CN / ja ordering in 图像生成・视频生成・音频与音乐 / 画像生成・動画生成・音声・音楽 to match README.md.

---

## 2026-05-30 — Weekly refresh: May 25–30 · Claude Opus 4.8 / Koog 1.0 / Gemini Omni Flash rollout / MCP 2026-07 RC

### + Added (5 new entries across 4 sections, mirrored to zh-CN / ja)

**Foundation Models — Anthropic** —
- [Claude Opus 4.8](https://www.anthropic.com/claude/opus) (May 28, 2026) — codebase-scale migrations, **dynamic workflows** research preview that fans out hundreds of parallel sub-agents in one session, a manual **effort-control** panel, and **3× cheaper Fast mode** at the same $5 / $25 per million in/out. Live on Anthropic native + Amazon Bedrock + AWS Claude Platform + Google Cloud + Microsoft Foundry. Teases a forthcoming **Mythos-class** model line for limited orgs.

**Foundation Models — Google DeepMind** —
- [Gemini Omni Flash consumer rollout](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm) (May 28, 2026) — Omni Flash starts shipping to consumers in the Gemini app, **Google Flow**, and **YouTube Shorts** as the editing engine; conversational cinematic zooms / background swaps / weather edits driven by text + voice + image + audio prompts. Replaces traditional NLEs for short-form video.

**Agent Protocols & Standards** —
- [MCP 2026-07 Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/) (May 2026, final July 28, 2026) — next major MCP spec revision: **stateless protocol core**, **extensions framework**, **MCP Apps** (server-rendered UI), Tasks graduated to an extension, hardened authorization aligned with OAuth / OpenID Connect.

**Agent Frameworks** —
- [Koog 1.0](https://github.com/JetBrains/koog) (May 28, 2026, KotlinConf 2026) — JetBrains' open-source **Kotlin + Java** agent framework hits stable 1.0 with a 1-year API stability guarantee. Kotlin Multiplatform deployment (JVM / Android / iOS / JS / WASM), Java interop without wrapper modules, local Android LiteRT, OpenTelemetry across all targets, graph workflows, Spring Boot / Ktor integration, OpenAI / Anthropic / Google / Bedrock providers. Apache-2.0.

**Enterprise Agent Platforms** —
- [Sistava](https://sistava.com) (merged from community PR #24) — AI agent orchestration platform for deploying multi-channel sales / marketing / finance / support agents reachable via Slack, WhatsApp, email, voice, Telegram, API, MCP, A2A, webhooks, plus on-host computer use.

### ~ Changed

- **Header badges** — `Last Updated` → `May 30, 2026`, `Spam_Audited` → `2026-05-30`, `Resources` 435+ → **440+** (all three READMEs; zh-CN / ja now also carry the Resources badge).
- **2026 AI Timeline** — 5 new May 28–29 rows added across `README.md` / `README.zh-CN.md` / `README.ja.md`.

### ✕ Not added / held for revision (anti-spam holds)

- **PR #25 — CorpusIQ MCP** — marketing registry link returned **HTTP 404** at audit time, and the submission had no public artefact (no GitHub repo, no MCP Registry listing) beyond the corpusiq.io domain. Held with reviewer comment asking for a primary source.
- **PR #26 — AgentGate** — the patch inserts the same entry twice in the Agent Security section, mixes bullet styles (`*   [...]` vs `- [...]`), and drops a bare marketing URL on its own line. Underlying project (6 stars at audit; created 2026-05-08; submitter disclosed parallel submissions to 15+ awesome lists) would land with ⚠️ **Unverified**. Held pending a clean single-bullet patch.
- **PR #27 — GreenOps Agent** — repository created 2026-05-26 (4 days old at submission) with 0 stars, branch name `greenops-zijian` shows the submission is tailored to this list rather than reflecting external adoption, patch uses a doubled bullet prefix (`- - [...]`), and the quality-checklist line for third-party adoption is checked without linked evidence. Held with reviewer comment asking for primary sources.
- **"PilotDeck" (OpenBMB)** — covered by a single Medium write-up and the upstream GitHub README; needs an independent primary source describing scope and a clear license before listing.
- **"MiniMax M3"** — only a teaser as of late May 2026; no public weights, no API, no model card. Will revisit on launch (second half of 2026 per MiniMax).
- **"ChatGPT-5.5" / "Claude 4.8" lifestyle-blog round-ups** — secondary, non-authoritative listicles; relying on first-party announcements (covered above) instead.

---

## 2026-05-25 — Weekly refresh: May 18–24 expansion + full zh-CN / ja sync

### + Added (15 new entries across 7 sections)

**Coding Agents** —
- [Grok Build](https://x.ai/news/grok-build-cli) (May 14, xAI) — agentic CLI on `grok-code-fast-1`, parallel sub-agents in isolated envs, SuperGrok Heavy gating.
- [Antigravity CLI](https://antigravity.google/blog/introducing-google-antigravity-2-0) + [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0) (May 19, Google I/O 2026) — standalone multi-agent desktop app + CLI + SDK; macOS / Linux / Windows; ecosystem integrations with AI Studio / Android / Firebase; enterprise edition inside Gemini Enterprise Agent Platform.
- [JetBrains Rider AI test-writing skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/) (May 22) — .NET coverage data exposed to Claude Code / Codex for targeted test generation.

**Tool & API Integration (MCP servers)** —
- [AWS MCP Server](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) (GA May 6) — AWS-managed MCP endpoint with sandboxed Python + agent skills.
- [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) (May 1 rollout) — Workspace-native MCP for Gmail / Drive / Calendar / Docs / Sheets.
- [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/) (May 14) — first major legal/PS SaaS with a public MCP endpoint.
- [Power Platform Canvas Authoring MCP Server](https://www.microsoft.com/en-us/power-platform/blog/2026/05/14/whats-new-in-power-platform-may-2026-feature-update/) (May 14) — natural-language InfoPath → Canvas Apps migration via Copilot / Claude Code.

**Agent Security** —
- [RAMPART](https://github.com/microsoft/RAMPART) (May 20, Microsoft) — pytest-native white-box safety/security testing framework for agentic AI. CI/CD-friendly developer counterpart to PyRIT. MIT.
- [Clarity](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/) (May 20, Microsoft) — structured design-review tool for AI agents; "living artifacts" before code.

**Personal AI Agents** —
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw) (May 2026 rebrand from CoPaw) 🇨🇳 — self-hostable personal assistant in the Qwen / AgentScope family; local-first memory, multi-agent collaboration, multi-channel.

**Enterprise Agent Platforms** —
- [Kore.ai Artemis Agent Platform](https://venturebeat.com/technology/kore-ai-launches-artemis-ai-agent-platform-expands-challenge-to-microsoft-and-salesforce) (May 22) — AI-native enterprise platform launched on Azure with the new **Agent Blueprint Language (ABL)**.
- [FPT Flezi Foundry™](https://lasvegassun.com/news/2026/may/22/fpt-launches-flezi-foundry-advancing-ai-augmented-/) (May 22) — AI-augmented delivery platform with ADLC + AMS modes under Service-as-a-Software governance.

**Notable Agent Projects of 2026** —
- Combined story: Google Antigravity 2.0 + Microsoft RAMPART + xAI Grok Build — three structural agent-stack shifts in one 8-day window (May 14–22).

### ~ Changed

- **Header badges** — `Last Updated` → `May 25, 2026`, `Spam_Audited` → `2026-05-25`, `Resources` 420+ → **435+** (all three READMEs).
- **Quick Navigation counts** — Tool & API 15+ → **18+**, Agent Security 14+ → **16+**, Coding Agents 24+ → **27+**, Personal AI 10+ → **11+**, Enterprise Platforms 16+ → **18+**.
- **2026 AI Timeline** — 10 new May 1–22 rows across `README.md` / `README.zh-CN.md` / `README.ja.md`.
- **zh-CN / ja full sync** — 44 EN entries previously missing in zh-CN and 47 missing in ja are now backfilled, mirroring the EN section order and entry set. All new May 18–24 entries also mirrored in zh-CN and ja with locale-appropriate phrasing (not literal MT).

### ✕ Not added (explicit anti-spam holds)

- **Fetch.ai "Agent Launch on BNB Chain"** — token-economy crypto-AI surface; out of scope (we don't curate crypto-tokenisation infrastructure).
- **Splunk MCP Server v1.1.3** — routine point release of an already-listed category; no structural change.
- **mabl local MCP server deprecation** — deprecation, not a new tool.

---

## 2026-05-20 — Mega expansion: Scenario Guide + 20 Compare tables + Start Here

### + Added
- 🗺️ **Scenario Guide** — 50+ curated scenario-to-tool mappings across 5 categories (Building / Model Selection / Infrastructure / Eval / Ecosystem)
- 🧩 **Stack Recipes** — 8 curated multi-tool combinations for common use cases
- ⚠️ **Anti-Picks** — 15 “what not to use for” recommendations based on 2026 production reality
- 🚀 **Start Here** guide for new readers (EN + zh-CN + ja)
- 📊 **20 new Compare tables**: Foundation Models API / Foundation Models Local / Agent Memory / Voice & Audio / Image Gen / Video Gen / RAG Frameworks / Vector DBs / Personal AI Assistants / MCP Servers / Enterprise Platforms / Embeddings / Security Tools / Computer Use / Physical AI / Chinese AI / TypeScript Frameworks / Meta-Comparison / Mobile AI / Anti-Picks
- 🏷️ **6 new Status badges**: 🔥 Hot / ⚡ Updated / 🧪 Experimental / 💰 Freemium / 🔐 Audited / 🇨🇳 China-first
- zh-CN / ja parity for all additions (localized, not machine-translated)

### ~ Changed
- Resources badge: 380+ → 420+
- Footer resource count updated to 420+

---

## 2026-05-20 — Weekly refresh: May 16–20 expansion (Google I/O 2026 + Alibaba Hangzhou) + zh-CN / ja sync

### + Added (≈21 new entries across 7 sections)

**Foundation Models** (this week's centre of gravity):
- **Google I/O 2026** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) GA as default Gemini app + Search AI Mode model (~4× faster, beats 3.1 Pro on key benchmarks); [Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) world-model line toward AGI; [Gemini Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 24/7 personal agent with ~30+ MCP tool integrations; new [Google AI Ultra](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) $100/mo tier.
- **Alibaba Cloud Summit Hangzhou (May 20)** — [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) GA, agentic-coding flagship designed for long-horizon multi-step missions; T-Head **Zhenwu M890** AI accelerator; full-stack AI infra upgrade; preview ladder [Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena) (May 18, top Chinese model on LM Arena text+vision).
- **OpenAI** — [OpenAI ↔ Dell Codex](https://openai.com/news/company-announcements/) (May 18, on-prem Codex distribution); [ChatGPT safety upgrade](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations) (May 18, cross-session risk tracking); [OpenAI Guaranteed Capacity / Compute Annual Pass](https://openai.com/news/company-announcements/) (May 19, 1/2/3-year compute reservations); [OpenAI ↔ Google SynthID + C2PA content provenance](https://openai.com/index/advancing-content-provenance/) (May 19).
- **Anthropic** — [Bristol Myers Squibb ↔ Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) (May 20, top-5 pharma); [Anthropic briefs FSB on Claude Mythos](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb) (May 18); [Code with Claude 2026 sessions on YouTube](https://www.infoq.com/news/2026/05/code-with-claude/) (May 18); [Widening the conversation on frontier AI](https://www.anthropic.com/news/widening-conversation-ai) (May 19).
- **DeepSeek** — [Agent Harness team](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race) (May 19, Jane Street hire, signal of DeepSeek pivoting to autonomous-agent productisation).

**Physical AI** —
- [Figure F.03 vs human 8h package-sort challenge](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/) (May 18, human 12,924 vs robot 12,732, narrowest published gap to date).
- [Boston Dynamics Atlas 100-lb manipulation + Hyundai 25K plan](https://www.techtimes.com/articles/316854/20260519/boston-dynamics-reveals-how-atlas-learned-lift-100-pound-loads-hyundai-plans-30000-per-year.htm) (May 18-19).
- [Unitree G1 at JAL Haneda](https://www.techtimes.com/articles/316862/20260519/jal-deploys-unitree-g1-robots-haneda-us-congress-moves-blacklist-supplier-national-security.htm) (first commercial-airline humanoid trial; US Congress moves to entity-list Unitree same week).

**Frameworks** —
- [LlamaIndex ↔ Google Agents API integration](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing) (May 20) — LlamaParse / LiteParse + Sandboxed-Lit runtime + ParseBench (first OCR benchmark for agents).

**Multimodal / Video** —
- [Runway Agent](https://chatlyai.app/news/runway-agent-launch-may-2026) (May 13, end-to-end "brief-to-finished-video" agent on Gen-4 / Aleph). Backfilled — missed in the May 16 cut.

**Enterprise Platforms** —
- OpenAI Guaranteed Capacity duplicated under Enterprise as a structural reply to Anthropic Priority Tier.
- Bristol Myers Squibb Claude Enterprise rollout duplicated as the year's most concrete pharma agent commitment.

**Notable Projects of 2026** — added Google I/O 2026 keynote, Alibaba Hangzhou summit, and OpenAI Guaranteed Capacity launches as the three biggest May 16–20 turning points.

### ~ Changed

- **Header badges** — `Last Updated` → `May 20, 2026`, `Spam_Audited` → `2026-05-20`, `Resources` 360+ → **380+** across all three READMEs.
- **Quick Navigation counts** — Foundation Models 75+ → **80+** (I/O 2026 + Alibaba Hangzhou), Physical AI 19+ → **22+**, Enterprise Platforms 14+ → **16+**.
- **2026 AI Timeline** — 16 new May 17–20 rows (plus a backfilled May 13 Runway Agent row) across `README.md` / `README.zh-CN.md` / `README.ja.md`; the placeholder "I/O 2026 starts" stub replaced with concrete announcements.
- **zh-CN / ja parity** — every new English entry mirrored with locale-appropriate phrasing (not literal translation).

### ✕ Not added (explicit anti-spam holds)

- **Computex 2026 NVIDIA keynote** — scheduled June 1, 2026 (Taiwan time); too early.
- **AMD Advancing AI 2026** — scheduled July 22-23, 2026; too early.
- **Microsoft Build 2026** — scheduled June 2-3, 2026; only May rollouts of Copilot Studio governance already captured under existing entries.
- **Tesla Optimus Fremont conversion** — covered as a Q3 production-line reshuffle inside the existing Optimus Gen 3 entry; no public May 17-20 product announcement of its own.
- **Unitree mecha GD01** — already added in the previous refresh (May 12 announcement).
- **Sakana / Zyphra weekly updates** — no new ship beyond the May 14 Diffusion-Preview entry.

---

## 2026-05-16 — Weekly refresh: May 11–16 expansion + zh-CN / ja sync

### + Added (≈24 new entries across 6 sections)

**Foundation Models** —
- [OpenAI Deployment Company / DeployCo](https://openai.com/index/openai-launches-the-deployment-company/) (May 11, $4B+ enterprise services unit + Tomoro acquisition).
- [Codex on Mobile](https://9to5mac.com/2026/05/14/openai-brings-codex-control-to-chatgpt-for-iphone-and-android/) (May 14, ChatGPT iOS/Android remote-control for the macOS Codex app; preview to Free / Plus / Go).
- [OpenAI ↔ Malta ChatGPT Plus partnership](https://openai.com/index/malta-chatgpt-plus-partnership/) (May 16, first country-wide deal under "OpenAI for Countries").
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity) (May 6, 300+ MW / 220K GPU inference capacity, doubles Claude Code rate limits).
- [Claude for Legal](https://www.anthropic.com/news/claude-for-legal) (May 12, 20+ MCP connectors + 12 practice-area plugins; iManage, NetDocuments, DocuSign, LexisNexis, Westlaw, Harvey, Everlaw, Relativity, CourtListener…).
- [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business) (May 13, 15 pre-built workflows + connectors for QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 + 10-city US workshop tour).
- [Anthropic ↔ Gates Foundation $200M partnership](https://www.anthropic.com/news/gates-foundation-partnership) (May 14, global health + life sciences + education + agriculture).
- [Anthropic ↔ PwC strategic alliance expansion](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html) (May 14, global Claude Code + Cowork rollout, 30,000 PwC professionals certified).
- [Gemini 3.1 Flash-Lite GA](https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-flash-lite-is-now-generally-available) (May 8).
- New **Sakana AI** subsection — [Sakana RL Conductor](https://venturebeat.com/orchestration/how-sakana-trained-a-7b-model-to-orchestrate-gpt-5-claude-sonnet-4-and-gemini-2-5-pro) (paper Apr 27) + [Sakana Fugu](https://sakana.ai/fugu-beta/) (beta Apr 24-25).
- New **Zyphra** subsection — [ZAYA1-8B](https://www.zyphra.com/post/zaya1-8b) (May 6) + [ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview) (May 14, first AR-to-MoE-diffusion conversion, 7.7× speedup on AMD).

**Agent Frameworks** — [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/) (May 14, Google's open-source agent middleware system).

**Coding Agents** — [Cursor 3.4 Cloud Agent Environments](https://cursor.com/changelog) (May 13, multi-repo, Dockerfile build secrets, 70% faster cached layers, audit logs); [Visual Studio 2026 Agent Mode + Skills](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/) (May 12-15 Insiders).

**Computer Use** — [ChatGPT Workspace Agents](https://venturebeat.com/orchestration/openai-unveils-workspace-agents-a-successor-to-custom-gpts-for-enterprises-that-can-plug-directly-into-slack-salesforce-and-more) (research preview Apr 22, credit pricing May 6, EKM support May 7).

**Enterprise Platforms** — [SAP Business AI Platform + Joule Studio 2.0 + Autonomous Suite](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/) (SAP Sapphire 2026 May 11-13, GA from June 2026); [Microsoft Agent 365 + Microsoft 365 E7](https://techcommunity.microsoft.com/blog/agent-365-blog/microsoft-365-e7--agent365-from-where-you-are-to-enterprise-ai-at-scale/4519969) (May 1 GA + May updates).

**Physical AI** — [Figure Helix 02 package-sort 72h continuous run](https://www.businessinsider.com/figure-ai-turned-a-humanoid-sorting-packages-must-see-tv-2026-5) (May 13-16, ~88K packages over ~72h on the F.03 fleet).

**Notable Projects of 2026** — added OpenAI DeployCo, Anthropic ↔ SpaceX Colossus 1, DeepSeek $4B state-backed round, and the Vatican AI Commission announcement.

### ~ Changed

- **Header badges** — `Last Updated` and `Spam_Audited` bumped to `May 16, 2026` / `2026-05-16` across all three READMEs; `Resources` badge bumped 340+ → 360+.
- **Quick Navigation counts** — Foundation Models 65+ → 75+ (Sakana / Zyphra subsections + new Anthropic / OpenAI entries), Frameworks 22+ → 23+, Coding Agents 22+ → 24+, Physical AI 18+ → 19+, Computer Use 9+ → 10+, Enterprise 12+ → 14+.
- **2026 AI Timeline** — added 13 new May 11–16 rows across README.md / README.zh-CN.md / README.ja.md: SAP Sapphire 2026, Claude for Legal, Claude for Small Business, Cursor 3.4 environments, VS 2026 Agent Skills, Figure Helix 02 72h run, Anthropic ↔ Gates, Anthropic ↔ PwC, Genkit Middleware, Zyphra Diffusion, Pope Leo XIV's Vatican AI commission, OpenAI ↔ Malta, DeepSeek $4B raise.
- **zh-CN / ja parity** — mirrored every new English entry with locale-appropriate phrasing (not literal translation).

### ✕ Not added (explicit anti-spam holds)

- **Sakana "RL Conductor / Trinity" research paper** — listed as a model entry under the new Sakana AI section because the productised Fugu beta is in market; the underlying Conductor + Trinity research lives in the same entry rather than a separate "research only" bullet to avoid duplication.
- **Microsoft MDASH security harness** — acknowledged in the timeline (May 13) only inside the existing Microsoft Agent 365 row; not promoted to its own Security entry until a public artifact (paper / SDK) ships.
- **"OpenAI Daybreak EU expansion"** — covered by the existing May 12 Daybreak entry; no new bullet because the May 14-16 movement is incremental rollout, not a new product.

---

## 2026-05-15 — PR triage + May 11–14 expansion across 8 sections

### + Added

- **Agent Frameworks** — [Bernstein](https://github.com/sipyourdrink-ltd/bernstein) (PR #18, 358 stars, Apache-2.0, deterministic CLI agent orchestrator with HMAC-chained audit, git worktree isolation; flagged for parallel blast across 8 awesome lists 2026-05-14 but passes quality gate).
- **Voice & Multimodal Agents** — [OpenYabby](https://github.com/OpenYabby/OpenYabby) (issue #10, 29 stars, MIT, macOS voice-driven multi-agent orchestrator on the Realtime API; third-party nomination by idovmamane).

**Foundation Models** — OpenAI Daybreak (May 12 cyber-defense platform), Grok 4.3 GA on Foundry/OCI, Claude Code with Claude 2026 (Add-ins/Dreaming/Outcomes/multi-agent orchestration).

**Coding Agents** — Cursor SDK (May 4, TypeScript SDK + v2.5 security patch), Cursor 3.4 (May 11–13, Teams + parallel agents + Vulnerability Scanner + `/multitask`), Claude Code May 2026 update line (v2.1.128–2.1.141, `/goal`, agent view, plugin .zip/URL loading, Ctrl+R global history search), Codex CLI May 2026 update (Chrome extension, `codex remote-control`, **Codex on Mobile preview May 14**).

**Agent Frameworks** — LangGraph v1.2 May 2026 changelog (`DeltaChannel`, per-node timeouts, content-block streaming v3); Microsoft Agent 365 GA May 1.

**Agent Memory** — Mem0 April 2026 algorithm upgrade (single-pass add-only extraction, entity linking, multi-signal retrieval; 55K+ stars, 21+ integrations).

**Agent Evaluation & Observability** — Langfuse acquired by ClickHouse Jan 2026 + observations-centric data model + Cloud Japan + LLM-as-a-Judge API.

**Voice & Multimodal Agents** — Vapi $50M Series B + 1B platform calls (May 12) + Squads v2 / Composer / Simulations / Soniox transcriber.

**Physical AI / Embodied** — Figure 04 design finalized (May 13), Unitree GD01 (May 2026 manned mecha, ~$650K).

**Personal AI Agents** — Gemini Intelligence (May 12 Android Show: I/O Edition), Gemini Spark (May 14 pre-I/O insight).

### ~ Changed

- **OpenClaw** — refreshed from v2026.4.21 → v2026.5.12.
- **Mem0 / Langfuse / Vapi / LangGraph / Codex / Cursor / Claude Code** — updated existing entries to reflect May 2026 release lines instead of stale April-only snapshots.
- **2026 AI Timeline** — added 13 new May 1–19 rows covering the above plus Google I/O 2026 kickoff.

### ~ Changed

- **OpenClaw** — description refreshed from v2026.4.21 to **v2026.5.12** (May 14, 2026): native model identity injection, isolated Telegram polling worker, MEMORY.md auto-compaction, protected config paths for owner/exec approvals.
- **2026 AI Timeline** — added 2026-05-14 OpenClaw v2026.5.12 release entry under Tools.

### ✕ Closed without merge / list (PR & issue triage)

- **PR #19** MisarBlog — closed. Quality-gate fail: 0 GitHub stars on `mrgulshanyadav/misarblog-mcp`, single maintainer of an unknown project (sole-maintainer rule), proposed entry used a table format inconsistent with the surrounding bullet-list section. Same author has filed parallel submissions across 5+ awesome lists in the past two months (`punkpeye/awesome-mcp-servers`, `jaw9c/awesome-remote-mcp-servers`, `e2b-dev/awesome-ai-agents`, `caramaschiHG/awesome-ai-agents-2026`, etc.). Welcome to re-submit once third-party adoption is verifiable.
- **Issue #16** Nobulex (Trust Capital) — closed as duplicate. Already listed in Agent Security at line #506 with the `⚠️ Unverified` caveat covering the Microsoft AGT merge + npm download discrepancy + 15+ awesome-list blast. No new evidence in this issue.
- **Issue #20** Nobulex (Security & Governance) — closed as duplicate of #16; same submitter / project / claim already audited.

---

## 2026-05-10 — Weekly refresh, PR audit & global model expansion

### + Added (model & tool expansion across 8 sections)

**Foundation Models** — added GPT-5.5 Instant, GPT-Realtime-2 / Translate / Whisper, Claude Finance Agents, Claude Finance JV, Mistral Medium 3.5, Voxtral TTS, MiniMax M2.7 / M2.5 / Hailuo 02 / Music 2.6, Doubao 2.0, Seedance 2.0, StepFun Step 3.5 Flash, Baichuan-M3 Plus. New **Meta (Llama)** subsection with Llama 5, Meta Muse Spark.

**Image Generation** — Midjourney V8.1, Flux 2 family (Pro/Flex/Dev/Klein), Recraft V4, Nano Banana 2, Kling IMAGE 3.0; reorganised existing entries.

**Video Generation** — Veo 3.1 + Veo 4 hint, Kling VIDEO 3.0 (Feb 2026), Sora 2 via Runway, Seedance 2.0, Hailuo 02. Sora marked 📦 Discontinued.

**Audio & Music** — ElevenLabs v3 + ElevenAgents, Eleven Music + Scribe v2, Cartesia Sonic 3 / Line Agents, Deepgram Nova-3 + Aura-2 + Flux Multilingual, MiniMax Music 2.6, Voxtral TTS.

**Agent Frameworks** — Mastra (TypeScript), VoltAgent (TypeScript).

**Agent Memory** — Mem0g (graph), Graphiti, LangMem (LangGraph 0.3.19 spinout), Claude Managed Agents Memory.

**RAG & Knowledge** — Morphik (multimodal RAG), Cognee (knowledge-graph + memory).

**Coding Agents** — Codex Security, Codex Chrome extension note, Roo Code, Void (open-source Cursor alt), Cursor 3.3, Devin 2.2 with pricing.

**Physical AI / Humanoids** — Tesla Optimus V3 with mass-production specs, Figure 03 + Helix AI, Figure 02 + Helix 02, Unitree G1 + H1-2 + R1 Air + Gen 2 lifelike skin.

**Voice & Multimodal Agents** — ElevenAgents, Cartesia Line, Deepgram Voice Agent API, OpenAI Realtime API (GPT-Realtime-2).

**Benchmarks** — Terminal-Bench 2.0, GDPval / GDPval-MM, SWE-bench Pro, Hieroglyphic Benchmark (Gemini 3.5 leaks), LLM-Stats Live Leaderboard.

**Net change**: 459 → **516 entries (+57)**, 25 categories unchanged. zh-CN / ja will catch up in a separate i18n pass; Timeline and badge fields are already synced across all three.

## 2026-05-10 — Weekly refresh & PR audit

### — Closed (anti-spam policy)

Three open PRs were reviewed against the anti-spam contributor guidelines and **closed without merge**:

- **#13** *Add AI for Database* by `dann26parr69` — fork named `awesome-ai-agents-2027`; submitter account 2026-02-old, 0 followers, **20+ identical PRs across awesome-lists in 3 weeks** with multiple closures upstream; tool is a closed-source marketing site (no public repo).
- **#14** *feat: add P2PCLAW* by `Agnuxo1` — self-promotion; project description recycles previously-flagged BenchClaw, false claim of being "part of the OpenClaw family" (no relation to the listed [openclaw/openclaw](https://github.com/openclaw/openclaw)), benchmark numbers ("43× faster than PyTorch", "88.7% memory reduction") not independently reproduced.
- **#15** *Add Awesome AI Startups* by `ununununium` — fork named `awesome-ai-agents-2027`; submitter blast-PRed **20+ awesome lists in <1 hour** for `NotFair` MCP server. The proposed list itself (`nowork-studio/awesome-ai-startups`, CC0, 88 entries) is legitimate, but accepting parallel-blast PRs rewards spam behaviour. Closed per repository policy; the list may be added later by a non-spam contributor.

### + Added (timeline events for 2026-05-04 → 2026-05-09)

- **2026-05-04** — Google retires Project Mariner; tech folded into Gemini Agent.
- **2026-05-04** — Anthropic + Goldman Sachs + Blackstone announce $1.5B Claude deployment JV.
- **2026-05-05** — OpenAI rolls out **GPT-5.5 Instant** as the new default ChatGPT model.
- **2026-05-05** — Anthropic launches **Claude Finance Agents** (10 specialised agents).
- **2026-05-05** — OpenAI ↔ PwC partnership for financial-services agents.
- **2026-05-07** — Google preparing **Agent Mode for Flow** (Veo-based AI filmmaking).
- **2026-05-08** — OpenAI launches **GPT-Realtime-2 / Realtime-Translate / Realtime-Whisper**.
- **2026-05-09** — OpenAI rolls out **Workspace Agents** in ChatGPT Enterprise.

### ~ Changed

- **Google Project Mariner** moved from 🆕 New → 📦 Discontinued (2026-05-04). Browser-agent capabilities now live in Gemini Agent.
- Last-Updated and Spam-Audited badges bumped to **2026-05-10**.
- Same edits applied to all three READMEs (English, 中文, 日本語).

---

## 2026-05-05 — Spam audit & expansion pass

### + Added (new sections)

- 🧪 **Agent Sandboxing & Compute Isolation** — E2B, Daytona, Modal, Microsandbox, SandboxFusion, Northflank, Firecracker
- 🛠️ **Agent IDEs & Visual Builders** — LangGraph Studio, Dify, Agenta, Vellum, Cozeloop, Restack, Bisheng, n8n
- 🎮 **Agent Simulation & World Models** — Generative Agents, Voyager, SWE-Gym, WebArena, WorkArena, Genie 3/4, NVIDIA Cosmos
- 🌐 **Browser & Web Agents** — Browser Use, Stagehand, Steel Browser, Skyvern, AgentQL, Hyperbrowser MCP, Playwright MCP, MultiOn, Browserbase
- 📱 **Mobile Agents** — Mobile-Agent, AppAgent, Apple Intelligence, Galaxy AI, Gemini for Android, Microsoft Magma
- 🇨🇳 **Chinese AI Ecosystem** — Dify, Lobe Chat, Cozeloop, AgentScope, Bisheng, MetaGPT, FastGPT, QAnything, RAGFlow, LightRAG, AppFlowy, Manus, Coze, Tongyi, Doubao, Kilo Code, Cherry Studio, ScienceOne 100
- 📝 **Compare — Side-by-Side Tables** for Frameworks, Sandboxes, Browser stacks, Eval & Observability, and Coding Agents

### + Added (within existing sections)

- Agent Security: AgentDojo, ModelScan, PyRIT
- Evaluation & Observability: DeepEval, Agenta, LangSmith SDK, AutoEvals
- Learning Resources: Hugging Face Agents Course, Anthropic Cookbook, Google Gemini Cookbook, Maxime Labonne LLM course, Anthropic Courses

### ~ Changed

- Added a **🏷️ Status Legend** (🆕 / 📦 Archived / 💤 Stale / ⚠️ Unverified / 🇨🇳 Chinese ecosystem) directly below the badges.
- Marked **4 archived projects** so readers know they are kept for historical reference only:
  - `gpt-engineer-org/gpt-engineer` (archived 2025-05)
  - `reworkd/AgentGPT` (archived 2025-04)
  - `vanna-ai/vanna` (archived 2026-02)
  - `protectai/rebuff` (archived 2024-08)
- Marked **10 stale projects** (no commits in 6+ months): Vigil, Bark, GPQA, 01 Light, Vocode, SuperAGI, e2b-dev/awesome-ai-agents, Motorhead, Flux, Devika.
- Marked **3 unverified entries** that were merged via parallel-blast PRs across many awesome lists. They are kept (not removed) so readers can see the projects, but with explicit caveats:
  - `The Colony` — submitted to 15+ awesome lists; org and SDK repos <30 days old, 0–2 stars each.
  - `BenchClaw` — submitted to 8 awesome lists, **rejected by 7**; single-maintainer with 2 stars.
  - `PromptEden` — submitted to 10 awesome lists on the same day; commercial SaaS with no independent traction yet.
- Replaced generic `www.sz.gov.cn/` link for Shenzhen Humanoid Pilot Line with a verified news source.
- Updated Quick Navigation table to 25 categories and refreshed Contents list.

### — Closed

- PR #4 (`Add Web Agent Bridge (WAB)`) — closed as *not merged*. Description claimed `@wab/mcp-server` on npm (404), "180+ commits" (actual ~30), and the same PR was already rejected by `kyrolabs/awesome-agents`.

---

## 2026-05-04 — PR #5 merged

- `+ PromptEden` (Agent Evaluation & Observability)
- `~ feat(update)` weekly refresh

## 2026-04-30 — PR #3 merged

- `+ BenchClaw` (Agent Evaluation & Observability) — flagged as ⚠️ Unverified on 2026-05-05.

## 2026-04-29 — PR #2 merged

- `+ The Colony` (Tool & API Integration) — flagged as ⚠️ Unverified on 2026-05-05.
- Latest models update for April 29, 2026.

## 2026-04-27

- `+ The Colony` first added (later replaced by PR #2).

## 2026-04-24

- ~ Latest model refresh (GPT-5.5, Muse Spark, DeepSeek V4-Pro, Qwen3.6) + link audit.
- `+ Octomind` (Agent Frameworks).
- ~ Monthly refresh with new categories.

## 2026-04-07

- ~ Comprehensive LLM coverage — added all major models from 20+ providers.
- ~ Major content expansion — 2026 AI models, protocols, multimodal AI, 100+ new resources.

## 2026-03-24

- 🎉 Initial release.

---

## How to read this file

- **+ Added** — new entry / new section.
- **— Removed** — entry removed from the list (with reason).
- **~ Changed** — material wording, tagging, or link change.
- **Closed** — pull requests rejected (kept here for transparency).

Status tag changes (from no-tag → 📦 / 💤 / ⚠️) are documented under "Changed" so readers can see when caveats were added.

## 2026-05-05 (Part 2) — Full Chinese + Japanese parity

### + Added

- `README.zh-CN.md` (中文版) — full parallel translation, 906 lines, 451
  entries across all 25 sections + 5 comparison tables + complete 2026
  timeline. No more "see English version" stubs.
- `README.ja.md` (日本語版) — full Japanese parallel translation, 909
  lines, same parity. Native technical Japanese with proper katakana
  conventions.
- Language-switch badges in all three READMEs cross-link to each other.
- Updated CONTRIBUTING reference to mention all three language versions
  share the same anti-spam quality gate.

### Translation policy

- All status tags (🆕 / 📦 / 💤 / ⚠️ / 🇨🇳) preserved verbatim across
  languages.
- All URLs identical; only entry descriptions translated.
- Minor differences allowed for natural reading (e.g., the Quick Nav
  table header is split differently in EN to fit the badge row).
- English README remains the source of truth — divergence is resolved
  in EN's favour.
