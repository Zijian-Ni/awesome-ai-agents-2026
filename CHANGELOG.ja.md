# 変更履歴

**Awesome AI Agents** に関する主な変更はすべてここに記録しています。
形式: `YYYY-MM-DD  +Added  -Removed  ~Changed`。

### 2027-01-02 (Desk audit) — Sonnet 5.6 のピン、Kimi のコンテキスト、Dify のアップグレード、AWS のリンク

2027-01-02 に現行の出典を再確認した。英語、中国語、日本語の README で、シナリオの注意点、六つのレシピのスタック、比較セルを変えた。

**~変更**

- **シナリオガイド — 少なくとも 500K token のコンテキスト。** Sonnet の選択肢は Claude Sonnet 5.6 で、1M コンテキスト、100万入力/出力トークンあたり Sonnet 5.5 と同じ $2/$10 である（[モデル](https://www.anthropic.com/claude/sonnet)）。
- **シナリオガイド — フォーム送信時のワークフロー。** Dify の注意点は Apache-2.0 と安定版 1.21.1（2026-12-25）を残す。ローリングアップグレードでは resume workers を先に更新し、ロールバックは最後にする。Graphon 0.10.0 は v4 の一時停止チェックポイントを書き、1.21.0 の workers はそれを読めない。アップグレード済みコンポーネントが一時停止を保存する前に、古いコンシューマをドレインする（[リリース](https://github.com/langgenius/dify/releases/tag/1.21.1)）。
- **シナリオガイド — Kimi K3.1 Pro。** 二つの注意点は、K3.1 Pro カードのライセンス名が `kimi-k3.1-pro`（`other`）だと書く。K3 カードは引き続き `kimi-k3` である。`new_version` は `moonshotai/Kimi-K3.1-Pro` のままである（[K3.1 Pro カード](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/README.md)、[K3 カード](https://huggingface.co/moonshotai/Kimi-K3/raw/main/README.md)）。
- **スタックレシピ。** エンタープライズ RAG、音声アシスタントパイプライン、ブラウザ自動化、Text-to-SQL、SRE / インシデント Agent、Web 検索付きリサーチ Agent の Stack セルは Claude Sonnet 5.6 を名指しする（[モデル](https://www.anthropic.com/claude/sonnet)）。
- **比較表 — 中国語 AI モデル。** Kimi K3 と Kimi K3.1 Pro のコンテキスト欄は 1M である（[モデル一覧](https://platform.kimi.ai/docs/models)、[パラメータ参照](https://platform.kimi.ai/docs/api/models-overview)）。
- **比較表 — エージェントセキュリティツール。** AWS Greenlight のリンクは [https://aws.amazon.com/greenlight/](https://aws.amazon.com/greenlight/) である。状態はプレビューのままである（[ユーザーガイド](https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html)）。AWS Continuum のリンクは [https://aws.amazon.com/continuum/](https://aws.amazon.com/continuum/) である。状態は preview のままである。
- **比較表 — 評価とオブザーバビリティ。** CloudWatch Omni のプロンプト管理欄は部分対応である。プロンプト管理は Omni Web UI では不可、IDE 拡張では可である（[ドキュメント](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/omni-monitor-ai-agents.html)）。評価は部分対応のままである。

### 2027-01-02 (PM) — ProjectDiscovery 事後報告・Plaud 事案・Arcee Neo・MOBIUS-1・GR00T 2 RoboDojo・TRELLIS.3・Xiaomi-Robotics-1/2・Meta-Infer・MCP Servers `v2.11.0`・Agnes 3.1 API 料金＆夜同期ピン (en/zh/ja)

各言語版の収録数は 2,020 件から **2,045 件**へ増えました（38 カテゴリと年間注目リスト全体で +25 件追加、基盤モデルに 2 ベンダー小節を新設、重複掲載を含む既存 18 項目／22 箇所を EN/ZH-CN/JA で同期更新、`2027-01-02` タイムライン 1 行を追加）。ライブ再確認でオープン PR 0 件・オープン Issue 0 件を確認済みです。

**+追加**

- **基盤モデル・3D・ロボティクス。** 基盤モデルに 2 ベンダー小節を新設：**Arcee AI**（**Arcee Neo-Flash-Base** `arcee-ai/Neo-Flash-Base` 426B／13.19B 活性重み・**Arcee Neo-Lite-Base** `arcee-ai/Neo-Lite-Base` 206B／4.07B 活性、いずれも 2027-01-01 公開の非ゲート・非 OSI OpenMDW-1.1 事前学習ベース重みで指示チューニング未実施）および **vLLM Semantic Router（MOBIUS）**（**MOBIUS-1（30B）** `vllm-sr/mobius-1` 総計約 28.4B／26.51B LM・**MOBIUS-1 Flash** `vllm-sr/mobius-1-flash` 約 7.94B BF16、いずれも非ゲート Apache-2.0 マルチモーダル意思決定モデル）。マルチモーダル AI に **Microsoft TRELLIS.3**（`microsoft/TRELLIS.3`・`arXiv:2612.49085`、MIT 形状生成推論コードのみ公開・事前学習重みは未公開／承認待ち）、Physical AI に 4 件を追加：**NVIDIA GR00T 2 RoboDojo チェックポイント**（`nvidia/gr00t2-robodojo`、2027-01-02 非ゲート・非 OSI OpenMDW-1.1 重み、Apache-2.0 Isaac GR00T N1.7 と区別）、**Native-RUA**（`WZDTHU/NativeRUA`・`arXiv:2612.28879`、Apache-2.0 コード＆非ゲート 9B HF 重み、学習データはゲート制）、**Xiaomi-Robotics-1（XR-1）**（`XiaomiRobotics/Xiaomi-Robotics-1`・`arXiv:2607.15330`、Apache-2.0 コード＆非ゲート HF 重み）、**Xiaomi-Robotics-2（XR-2）**（`robotics.xiaomi.com/xiaomi-robotics-2.html`、2026-12-30 公式研究ページ、重み・論文・API は公開待ち、`XiaomiRobotics/Xiaomi-Robotics-2` は骨組みのみ、Composite-Unseen 44.8% 対 GPT-6.2-Astra 61.1% を注記）。
- **セキュリティ事案・ポリシー・アドバイザリ。** **ProjectDiscovery — 2027 年 1 月 1 日 社内 AI エージェントサプライチェーン事案＆Nuclei `v3.12.0`**（`projectdiscovery.io/blog/post-mortem-1-january-2027-incident`、`nuclei-templates v10.5.6` で `-code` を実行した利用者向けの `nuclei v3.12.0` 鍵ローテーション）、**Plaud AI — AWS クラウドストレージ不正アクセス事案**（`security.plaud.ai/notice`、2026-12-31 公表・是正済み）、**Anthropic — 協調的脆弱性開示（CVD）30 日タイムライン**（`anthropic.com/research/coordinated-vulnerability-disclosure-timelines`、2027-01-01 適用：高／重大 30 日・その他 45 日）、**Google — 生成 AI 禁止使用ポリシー改定（プレビュー）**（`policies.google.com/terms/generative-ai/use-policy/update`、2027-01-05 発効）、**MCP Inspector — メモリ枯渇アドバイザリ（`GHSA-hw5f-c6cc-f6q2`）**（`2.22.0`・最終 `1.0.11` で修正、v1 は 2027-01-01 に EOL）、**`@agent-infra/mcp-server-filesystem` — パストラバーサル＆無認証 HTTP アドバイザリ（`CVE-2026-150238` / `GHSA-gfx5-pwxj-c2j7`）**（公式 `@modelcontextprotocol/server-filesystem` と別パッケージ；npm `1.2.30` tarball 直接検証で `startsWith()` プレフィックス衝突が未修正であることを確認し `CVE-2026-81735` / `GHSA-p68p-fq8j-3639` も併記）、**Diel Cloud（旧 Aeon、`aeonfun/diel-cloud`）**（MIT `v0.2.0`）を追加。
- **フレームワーク・メモリ・推論ランタイム・コーディング・CUA・音声・ホスティング。** **OpenFactory（Agently）**（`AgentlyLabs/OpenFactory`、MIT `v1.36.0`）、**Spool**（`matt-quant-heads-io/spool`、`⚠️ 未検証`、MIT）、**Hindsight Flywheel**（`hindsightai/flywheel`、MIT、`hindsightai/hindsight` と区別）、**Meta-Infer（Meta-Stone / 是石科技）**（`Meta-Stone-AI/Meta-Infer`、Apache-2.0 `v1.0.0`、公式リリースノート記載の対 SGLang `v1.0.1` 1.66〜2.79× ベンダー報告値を採用し二次記事の「約 10 倍」表現を除外）、**Impeccable**（`pbakaus/impeccable`、Apache-2.0、beta 表題の `skill-v4.13.24`）、**Bungee**（`sherwinvishesh/bungee`、Apache-2.0 `v1.0.0`）、**SkydiveLight**（`skydivelight/SkydiveLight`、`⚠️ 未検証`、Apache-2.0）、**FunASR**（`modelscope/FunASR`、MIT ツールキット `v1.5.0`、モデル重みは別途 `MODEL_LICENSE` v1.1 適用）、**Paddock**（`wenfengwang/paddock`、`⚠️ 未検証`、デュアルライセンス：サーバー／デーモン／CLI は AGPL-3.0-only・SDK は Apache-2.0、1.0 未満の破壊的 `v0.3.3`）を追加。

**~変更**

- **開示詳細・料金・日付補正・構文修正。** **Agnes 3.1 Pro＆Agnes 3.1 Flash** に一次確認済みの国際 API 料金（`wiki.agnes-ai.com/en/docs/pricing`）・`Limited rollout` 状態・Flash `$0` Angel User Trial 無料枠・Sapiens AI / Agnes AI（愛思科技）帰属を追記；**Anthropic — Sift** に対象サーフェス／期間・モバイル `≥ 1.260709` 更新案内・明示的対象外（API・Bedrock・Vertex AI・Foundry・Claude Code CLI・サードパーティモード・Gov）を追記；NY RAISE / CO SB26-189 に施行済み **コロラド州 HB26-1263** を追記（`2027-01-02` タイムラインにカリフォルニア州データセンター透明性 7 法案も記載）；**Tencent Cloud CubeSandbox**（サンドボックス＆中国エコシステム）に `<0.5.1` の **`CVE-2026-120699` / `GHSA-8frp-jfpv-5vhv`** および **`GHSA-h742-mfwr-h2j4`** 警告を追記；**Uni-merge** の公開日（`2026-12-30/31` HF 重みと `2027-01-01` README 同期）を補正し `Uni-Merge-Qwen3.5-9B-Embodied-9in1` を併記；**Ant Group `LLaDA3.0-Live`** にモデルカード指標と方言制御 58.40% の制限を追記；**SMAT** に MSRA／HUST／復旦大の帰属を補完し `github.com/microsoft/SMAT` の 404 継続を確認；**Qwen Code** の版更新にあわせ 3 言語すべてで括弧不整合・文切れを修正。
- **安定版ピン＆プレリリース指標。** **MCP Reference Servers** `v2.10.0` → **`v2.11.0`**（破壊的 `server-filesystem@3.0.0`、`mcp-server-git`/`fetch` `2027.1.1` で `GHSA-767g-jfjh-q6cm`・`GHSA-787h-3pcj-2q7j` を修正）、**Official MCP Registry** `v1.8.69` → **`v1.8.70`**、**Qwen Code** `v0.36.0` → **`v0.36.1`**＆`sdk-typescript-v0.1.68`、**MS-Agent（ModelScope）** `v1.7.0` → **`v1.7.1`**、**ReMe** → 破壊的 **`v0.5.0`**（`ReMeFS`）、**Nuwax Agent OS** `v3.3.0` → **`v3.4.2`**、**qOntology** `v1.1.6` → **`v1.1.8`**、**GuaDa AI** `v1.0.17` → **`v2.0.0`** へ更新。未昇格プレリリース注記は **`llama.cpp`** `b13893` → **`b13895`**（安定版 `v1.3.0` 維持）、および **OpenClaw** `v2027.1.1-beta.1` のペアリング済み Mac/Linux 既定チャットホスト注記（安定版 `v2026.12.27` 維持）を更新。QwenCloud の `kimi-k2.5` / `MiniMax-M2.5` 廃止予定日は 2027-03-01（2027-01-01 ではない）と一次確認し、未確認二次情報・噂・非商用リードは引き続き保留維持。

### 2027-01-01 (PM) — Agnes 3.1・Marlin・Macaron v1.1・ATIF v2.0・NY RAISE / CO SB26-189・Codex テレメトリ確認＆夜同期ピン (en/zh/ja)

各言語版の収録数は 1,997 件から **2,020 件**へ増えました（38 カテゴリと年間注目リスト全体で +23 件追加、基盤モデルに 3 ベンダー小節を新設、重複掲載を含む既存 16 箇所を EN/ZH-CN/JA で同期更新、タイムライン 5 行を更新・追加）。ライブ再確認でオープン PR 0 件・オープン Issue 0 件を確認済みです。

**+追加**

- **基盤モデル＆4D 生成。** 基盤モデルに 3 ベンダー小節を新設：**Agnes 3.1 Pro**（`Agnes-AI/Agnes-3.1-Pro`、非 OSI の Qwen Community License 1.0）＆**Agnes 3.1 Flash**（`Agnes-AI/Agnes-3.1-Flash`、Apache-2.0、`AgnesAI-Labs/agnes-harness` と明確に区別し二次報道のみの未確認料金を除外）、**Marlin-4B＆Marlin-9B**（`SimeronAI/Marlin-4B`・`simeronAI/marlin`・`arXiv:2612.39723`、Apache-2.0 Qwen3.5 基盤と整合する Apache-2.0、`Marlin-4B-Dory` は OpenMDW-1.1）、QwenCloud 国際提供のサードパーティ **MindLab Macaron v1.1 Venti Ultra＆Venti Max**（`docs.qwencloud.com/models/macaron-v1-1-venti-ultra-by-mindlab`）。動画生成に **Meta ActionMeshV2**（`facebookresearch/ActionMeshV2`、`arXiv:2612.29558`、FAIR Noncommercial Research License v1）を追加。
- **規格・フレームワーク・コーディング・CUA・ロボティクス・ベンチマーク・文書解析。** **ATIF v2.0**（`harbor-framework/atif`、Apache-2.0 `python-v2.0.0`）、**MCP ファイルアップロード拡張**（`modelcontextprotocol/experimental-ext-file-uploads`、実験的 Apache-2.0）、**NVIDIA NeMo Relay**（`NVIDIA/NeMo-Relay`、Apache-2.0 `1.0.1`）、**Google Agents CLI**（`google/agents-cli`、Apache-2.0 `v1.19.0`＋未昇格 `v2.0.0a2`）、**MatterBench**（`MatterBench/MatterBench`、Apache-2.0、arXiv 審査中）、**Innata-0**（BAAI、`arXiv:2611.30254`、RoboCasa365 閉ループ評価未完了注記＆`Innata-0-Hand` 併記）、**NavInOne-8B**（SenseNova、`⚠️ 未検証`、SR 11.40）、**Alibaba `page-agent`**（MIT）、**BUA Dive**（`AliSharjeell/BUADive`、`⚠️ 未検証`、MIT `v6.0.1`）、**`blood-phone`**（`lusor-ai/blood-phone`、MIT `v0.4.0`、AGPL `lusor-ai/lusor` と区別）、**`DSH-Grind`**（`SenmuuuuW/dsh-Grind`、`⚠️ 未検証`、MIT `v0.5.4`）、**Multi-Agent CAD**（`Pan-Chera/Multi-Agent-CAD`、MIT `v1.0.0`、最終 push 2026-11-04）、**Infinity-Parser3-Preview**（`infly/Infinity-Parser3-Preview`、Apache-2.0 プレビュー）を追加。
- **セキュリティ＆政策。** **Anthropic — Claude 年齢確認（CA・CO・NY）**（`support.claude.com/en/articles/15171100-age-assurance-on-claude`、2027-01-01 開始）、**ニューヨーク州 RAISE 法（NY DFS DIGIT）＆コロラド州 SB26-189**（`dfs.ny.gov/digit/Frontier-Developers`、`leg.colorado.gov/bills/sb26-189`、2027-01-01 施行）、**CIS MCP Server Benchmark**（`cisecurity.org/benchmark/ai-benchmarks`、GA `v1.0.1`）、**Trapman**（`colombo-77/Trapman`、`⚠️ 未検証`、Apache-2.0 `v1.0.5`）、**`agentaudit`**（`abdelrahmanwesamgad/agentaudit`、ソースアベイラブル MIT + Commons Clause v1.0、`v0.1.33`）を追加。

**~変更**

- **セキュリティ確認＆一次情報補完。** **Codex Desktop — Git diff テレメトリ**（`openai/codex#71902`）を未検証からベンダー確認済みへ更新し、Mooth の macOS 再現と OpenAI `@thsottiaux` の 2026-12-31 無効化・サーバー側破棄確認を追記（Issue 未解決、過去分削除完了・VS Code 拡張影響は未確認）。一次確認済みの補完更新として **Grok 4.7**（[米国リージョンエンドポイント](https://docs.grok.com/developers/advanced-api-usage/regions) `us.api.grok.com/v1`、+10% 料金で `grok-4.7`/`grok-4.6` 提供）、**Firecrawl**（12/28 [Alexandria People Search](https://www.firecrawl.dev/changelog/people-search)）、**Unsloth**（`v0.1.945-beta`、**Unsloth Creative Studio**）、**Microsoft Agent Framework**（`python-1.26.0` の旧実験的メモリ API 2026-12-31 以降削除非推奨化）を反映。Claude Code の 2027-01-05 実験的 Advisor 既定オフ告知は 3 言語とも記載済みであることを確認。
- **安定版ピン＆未昇格プレリリース。** **Official MCP Registry** `v1.8.66` → **`v1.8.69`**、**Hermes Agent** `v1.1.2` → **`v1.1.3`**、**OpenClaw** `v2026.12.26` → **`v2026.12.27`**（フレームワーク・個人エージェント・シナリオガイド注意点ピン）、**MiniMax OpenAgentCore** `v0.28.0` → **`v0.29.1`**（ホスティング＆中国エコシステム）、**Harbor** → **`v0.32.0`**（ATIF v2.0 併記）、**n8n** 2.x `n8n@2.50.23` → **`n8n@2.50.24`**（3.x 安定版 `n8n@3.7.9` 維持）へ更新。未昇格プレリリース指標は **n8n** `n8n@3.8.5` → **`n8n@3.8.6`**、**OpenCode** `cli-rs-v0.1.0-preview.11` → **`cli-rs-v0.1.0-preview.12`**（安定版 `v2.7.0` 維持）、**`llama.cpp`** `b13880` → **`b13893`**（安定版 `v1.3.0` 維持）、**DeepSeek Harness** `dsh-v0.4.1-alpha.1` → **`dsh-v0.4.1-alpha.2`** へ更新。作成 1 日の非商用 `VoiceDive`（PolyForm Noncommercial 1.0.0）および一次未確認の二次リードは保留維持。

### 2027-01-01 (Desk audit) — シナリオの版、ライセンス、比較セル

2027-01-01 に現行の出典を再確認した。英語、中国語、日本語の README で、注意点と比較セルを十一件変えた。

**~変更**

- **シナリオガイド — オープンソースのセルフホスト型コーディングエージェント。** OpenCode の注意点は安定版 v2.7.0（2026-12-29）を名指しする：[https://github.com/anomalyco/opencode/releases/tag/v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)。anomalyco とアーカイブ済み opencode-ai の区別は残し、歴史的な v2.6.x の文も残す。
- **シナリオガイド — 個人 AI アシスタント（セルフホスト）。** OpenClaw の注意点は、v2026.12.6 が共有ゲートウェイデータベースを schema 41 から 42 へ移すことを残し（[https://docs.openclaw.ai/releases/2026.12.6](https://docs.openclaw.ai/releases/2026.12.6)）、現行の安定版 v2026.12.26（2027-01-01 公開）を名指しして、アップグレード前のバックアップを書く（[https://github.com/openclaw/openclaw/releases/tag/v2026.12.26](https://github.com/openclaw/openclaw/releases/tag/v2026.12.26)）。
- **シナリオガイド — フォーム送信時のワークフロー。** Dify の注意点は、リポジトリのライセンスが Apache-2.0 であり（[https://github.com/langgenius/dify/blob/main/LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）、安定版が 1.21.1（2026-12-25）だと書く。ローリングアップグレードでは引き続き resume workers を先に更新し、データベースマイグレーションを適用する（[https://github.com/langgenius/dify/releases/tag/1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1)）。
- **シナリオガイド — ローカルモデルを複数アプリへ提供。** SGLang の注意点は v1.0.1（published_at 2026-12-22）と、`--admin-api-key` または `SGLANG_ADMIN_API_KEY` を設定するまで拡散サーバーの制御ルートが 403 を返すことを残し、v0.5.19 からのアップグレードが 0.5 で非推奨のフラグを削除するという主張を外す（[https://github.com/sgl-project/sglang/releases/tag/v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)）。
- **シナリオガイド — Khoj。** セルフホストを勧める六つの注意点（会議メモ、セカンドブレイン、論文、ドリル、研究ノート、フラッシュカード）に、リポジトリのライセンスが AGPL-3.0 であることを加えた（[https://github.com/khoj-ai/khoj/blob/master/LICENSE](https://github.com/khoj-ai/khoj/blob/master/LICENSE)）。
- **比較表 — 画像生成モデル。** FLUX 3.1 Image のライセンス欄はプロバイダ条件である。Pro、Dev、Klein は FLUX.2 のバリアント名である（[https://docs.bfl.ml/flux_3_1/flux31_image_overview](https://docs.bfl.ml/flux_3_1/flux31_image_overview)、[https://docs.bfl.ml/quick_start/pricing](https://docs.bfl.ml/quick_start/pricing)）。Qwen-Image-3.0-Pro の状態は、Qwen-Image-3.5（2026-12-30）がより新しい統合モデルであることを記し、3.0-Pro を退役とは書かない（[https://docs.qwencloud.com/changelog/models](https://docs.qwencloud.com/changelog/models)）。
- **比較表 — エンタープライズ AI エージェントプラットフォーム。** Microsoft Foundry Agent Service のリンクは [https://learn.microsoft.com/en-us/azure/foundry/agents/overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)。
- **比較表 — 基盤モデル。** Gemini 4 Carbon のモダリティに文書を加えた（[https://aistudio.google.com/docs/models/gemini-4-carbon](https://aistudio.google.com/docs/models/gemini-4-carbon)）。Gemini 3.8 Flash のモダリティに PDF を加えた（[https://aistudio.google.com/docs/models/gemini-3.8-flash](https://aistudio.google.com/docs/models/gemini-3.8-flash)）。
- **比較表 — コンピュータ使用とデスクトップエージェント。** Microsoft Sico のライセンス欄は MIT である。モデルカードは MIT と 2026 年 12 月 4 日の公開日を記す（[https://huggingface.co/microsoft/Sico-GUI-9B/raw/main/README.md](https://huggingface.co/microsoft/Sico-GUI-9B/raw/main/README.md)）。境界は Released 2026-12-04 のままである。

### 2027-01-01 (Desk audit) — Foundry example tools and watsonx Orchestrate link

未公開の 2026-12-20 remainder-0 の差分を閉じる。英語、中国語、日本語の README で比較表のセルを 2 つずつ変えた。

**~変更**

- **比較表 — メタ比較。** AI ネイティブアプリ基盤の行の代表ツールは Gemini platform、Microsoft Foundry になった。2027-01-01 に再確認：[https://cloud.google.com/products/agent-builder](https://cloud.google.com/products/agent-builder) は [https://cloud.google.com/gemini/platform](https://cloud.google.com/gemini/platform) へリダイレクトし、タイトルは “Gemini platform and APIs for enterprise builders”。[https://learn.microsoft.com/en-us/azure/foundry/agents/overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) のタイトルは “What is Microsoft Foundry Agent Service?” で、更新日は 2026-12-18。
- **比較表 — エンタープライズ AI エージェントプラットフォーム。** IBM watsonx Orchestrate の製品リンクは [https://www.ibm.com/products/watsonx-orchestrate](https://www.ibm.com/products/watsonx-orchestrate)。2027-01-01 に再確認：[https://www.ibm.com/products/watsonx/orchestrate](https://www.ibm.com/products/watsonx/orchestrate) は引き続き汎用の IBM 製品カタログを開き、ハイフン URL が watsonx Orchestrate の製品ページである。

### 2027-01-01 (AM) — River-1-Base, SkyCUA-27B, VoiceAIEval (#195) & Gemini Flash (en/zh/ja)

各言語版の収録数は 1,967 件から **1,997 件**に増えた。38 カテゴリと年間注目リスト全体で 30 件を追加し、複数の章に登場する項目を含めて既存の 19 件を更新した。

**+追加**

- [#195](https://github.com/Zijian-Ni/awesome-ai-agents/pull/195) を投稿した @Heavenbuildslab に感謝します。**VoiceAIEval** は公開料金と月間 10,000 分の想定利用量から音声エージェントの費用を試算する。[JSON データセット](https://github.com/Heavenbuildslab/voice-ai-pricing-benchmark)は MIT ライセンス。アフィリエイト関係と請求書による第三者検証が未確認である点を ⚠️ Unverified とともに記載した。
- **モデルとメディア。** [River-1-Base](https://river.ai/river-1-base) は独自ライセンスの事前学習済み基盤モデル。LLaDA3.0-Air-Preview、Sage-NCP-Preview-9B-Agent、Qwen3.7-Text-Embedding、Realtime-Venus-Omni-1.5、DreamLite2、Joi C1-Avatar、GWM-Elysium-v1、GroovaMusic も収録し、コード、アダプター、重みのライセンスを区別した。
- **エージェントとツール。** コンピューター操作、ロボット、評価に SkyCUA-27B、WoRV-0、XR Harness、StreamClock を追加。開発関連では Gitee MCP Server、OpenDesign MCP、picgrep、Kettu、GAI、Airhelm、Fundlix Pass、a13n、MoonEP-PPU、Uni-merge、Qianwen Device CLI、Tencent Cloud Lighthouse for DeepSeek Harness を追加した。
- **セキュリティ。** SingGuard-RSI-4B、シンガポール SPF / CSA の共同勧告、Sift に関する Anthropic の告知、Linux ARM64 版 [Codex Desktop の利用者報告](https://github.com/openai/codex/issues/71902)を収録。利用者報告は第三者による検証が済んでいない。

**~変更**

- **料金と提供状況。** Gemini 3.8 Flash と 3.6 Flash の[標準有料枠](https://aistudio.google.com/docs/pricing)は入出力 百万トークン当たり $1.50/$7.50 となった。Google は 3.7 Flash のリクエストを 3.8 に転送する。比較表と 3 件のシナリオの選択肢を更新し、`raven-1` の一月分の 25% 割引、PLaMo 3.0 Prime の 2027-01-31 提供終了予定、Mem の 2027-01-15 終了前のノート保存について追記した。
- **リリース。** OpenClaw `v2026.12.26` とゲートウェイ専用 `v2026.11.36`、MCP Registry `v1.8.66`、OpenHands `v1.60.1`、Qwen Code `v0.36.0` と `sdk-typescript-v0.1.67`、Mistral Vibe `v3.2.10`、Ling-3.3-flash MXFP4 を反映。CubeSandbox `v1.0.0-rc2` と llama.cpp `b13880` は引き続きプレリリース。Optimus Gen 3 のデモ、日本の「源内」の調達公告、2026-12 の年表を更新した。

### 2027-01-01 — リポジトリ名を常緑名へ変更（`awesome-ai-agents-2026` → `awesome-ai-agents`、en/zh/ja）

**~変更**

- リポジトリ名を `Zijian-Ni/awesome-ai-agents-2026` から常緑名の `Zijian-Ni/awesome-ai-agents` へ変更しました（旧 GitHub URL は自動的に 301 リダイレクトされます）。あわせて GitHub Pages のベースパスを `https://zijian-ni.github.io/awesome-ai-agents/` へ更新し、3 言語 README のタイトル・バッジ、Agent Almanac の 2027 向けサイト文言と OG カード、`CONTRIBUTING.md` および `MAINTENANCE_BRIEF.md` を同期しました。

### 2026-12-31 (Evening) — Grok 5 Beta（`grok-5-beta`）・FastAPI `app.mcp()`・Nuxt 4.7 実験的 WebMCP・Google Jules 終了・Antigravity 12/29 リモート更新・Codestral 25.08 退役・`oh-my-pi`/`roboomp` 安全性評価・ZCode `4.2.3`/`4.2.4`＆14 種の年末安定版ピン同期 (en/zh/ja)

同日先行同期（`b9228af`、PR #192/#193 収録および Issue #194 解消済み）の上に重複なく積み上げ、今回の夜同期で各言語のカタログを 1,962 件から **1,967** 件へ拡充し（基盤モデル・エージェントプロトコル・ツール＆API 統合・エージェントセキュリティ・コーディングエージェントで **+5 件追加**）、既存 **23** 項目および安定版／プレリリース指標を更新、`2026-12-31（夜）` の **2026 年 AI タイムライン**行追加と 3 言語変更履歴の同期を実施しました。

**+追加**

- **フロンティアベータ・MCP Web/API 統合・終了・安全性評価** — **Grok 5 Beta（`grok-5-beta`）**（`docs.grok.com/developers/models/grok-5-beta`、`spacexsi.com/news/grok-5`；2026-12-31 選定企業向け限定ベータ・GA ではない、576k コンテキスト、ベータ期 50% オフ価格 `<256k` `$1.00/$3.00`・キャッシュ `$0.10` / `≥256k` `$2.00/$6.00`・キャッシュ `$0.20` per MTok；ブログの 1.8T ループ型 Transformer・ベータ後 1M SKU 計画と現行 576k ベータを明確に区別）；**FastAPI（`app.mcp()`）**（`fastapi.tiangolo.com/tutorial/mcp/`、MIT、`0.169.0`〜`0.170.9`、FastAPI `Depends()` は MCP ツールへ非適用と公式注意を明記）；**Nuxt 4.7 実験的 WebMCP サポート**（`nuxt.com/blog/v4-7`、MIT、`v4.7.1`、オプトイン `experimental.webmcp: true`）；**`oh-my-pi`／`roboomp` 認可済み PR レビューボット安全性評価**（`safedep.io/blog/oh-my-pi-roboomp-memory`、Rad Kawar＆SafeDep 12/27〜28 の認可済み評価・公開前修正済み）；**Google Jules**（`jules.google/docs/changelog/2026-10-29/`、`📦 非推奨／サービス終了 2026-12-31`、後継 Google Antigravity）。

**~変更**

- **モデルライフサイクル・製品更新・アーカイブ整合** — **Grok 4.7** を企業限定 `grok-5-beta` と並ぶ一般利用向け GA 最上位モデルとして明記；**Mistral Codestral 2508**（`docs.mistral.ai/models`）に公式の **2026-12-31** 退役予定日を追記；エージェントセキュリティ節の **Guardrails AI** を `📦 アーカイブ済み（2026-12-30）` とし **Muse Glimmer 1.5** の `muse-inference` を [`v0.1.0rc8`](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc8) へ更新（`desk-audit` と整合）；**Google Antigravity 2.0** に 12/29 リモートエージェント更新（サイドパネルファイルプレビュー、Fork in New Sandbox、対話 MCP Apps、プラグイン同期）と CLI `v1.6.5` を追記；**ZCode** を GLM-5.4 デスクトップ `4.2.3`/`4.2.4` へ更新；**OpenBMB MiniCPM-o 5.5** に 12/30 `CPM-o Desktop` Apple Silicon／`LivePilot` 補足を追記；**Oh My Pi** に `roboomp` 評価への相互参照を追加。
- **14 種の夜同期安定版ピン（`prerelease=false`）＆未昇格プレリリース指標** — **AG2** `v1.4.4` → **`v1.4.5`**（2026-12-30、Python Code Mode）、**Strands Agents (AWS)** `python/v1.71.0` → **`python/v1.72.0`**（2026-12-31）、**PraisonAI** `v4.12.0` → **`v4.14.0`**（2026-12-31）、**Agnes Harness（`AGH`）** `v0.1.0-desktop.60c09e60b` → **`desktop-v0.1.1`**（2026-12-31）、**t3os** `v0.0.6` → **`v0.0.9`**（2026-12-31）、**Agent Sprite Forge** `v1.0.1` → **`v1.2.2`**（2026-12-31）、**MinerU** `mineru-4.5.6-released` → **`mineru-4.5.8-released`**（2026-12-30）、**gptme** `v0.41.1` → **`v0.41.3`**（2026-12-31）、**dsh-TUI** `v0.21.4` → **`v0.22.2`**（2026-12-29）、**Pi Web** `v0.25.0` → **`v0.27.0`**（2026-12-31）、**openSkydive** `v0.3.3` → **`v0.4.0`**（2026-12-31）、**Blood Browser** `v0.1.7` → **`v0.1.14`**（2026-12-31）、**Future AGI** `v1.68.2` → **`v1.68.3`**（2026-12-28）、**Inspect** `0.3.298` → **`0.3.299`**（2026-12-29）へ更新し、安定版 `n8n@3.7.9` と並べて未昇格 **`n8n@3.8.5`**（2026-12-31）を併記。

### 2026-12-31 — 年末フルパイプライン同期：Kimi K3.2 Flash セルフサーブ API 稼働、Qwen-Image-3.5＆Qwen-Audio-4、`Xing4.1-Flash`、`MiniCPM-o 5.5`＆`MAGI-2` 公開重み、NII LLMC `sci-llm-jp-4-8b-thinking`、ByteDance `SeedWorld 1.0 Preview`、Kimi 生命科学、`Oh My Pi`、Scout C 中国語 OSS 補完（`CubeSandbox`・`DM1-Flash`・`DT-OCR-1.0`・`LLaDA3.0-Live`・`Duo 1.2`・`ABot-Sim 0`）、セキュリティ開示＆アドバイザリ、Baidu AgentBuilder 404 終了確認、失効 `Soloknuckle` 削除、PR #192（`WorldMoney Board`）＆PR #193（`WareRushAI`）、`llama.cpp v1.3.0`・`OpenClaw v2026.12.25`・`Qwen Code v0.35.1`・`Hermes Agent v1.1.2`＆ローリングピン更新 (en/zh/ja)

カタログは各言語で 1,931 件から 1,962 件へ拡大し（基盤モデル、マルチモーダル AI、エージェントプロトコル、エージェント経済、サンドボックス、セキュリティ、ドキュメント AI、コーディングエージェント、Physical AI、シミュレーション＆世界モデル、ベンチマーク、Computer Use、音声＆マルチモーダル、CX・営業・マーケティング、科学・医療エージェント、中国 AI エコシステムの計 +32 件追加・404 失効 `⚠️ 未検証` 1 件削除、基盤モデル配下に `### China Telecom（TeleAI）` 1 小節を新設）、あわせて既存 21 項目の更新および安定版／プレリリース指標反映、非推奨リストでの `agents.baidu.com` HTTP 404 リンク解除、**2026 年 AI タイムライン** 2 行更新（`2026-12-16`・`2026-12-27（朝）`）・5 行新設（`2026-12-27`〜`2026-12-31`）、3 言語変更履歴を同期更新しました。Stage 2 で起動失敗した Scout C の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、オープン中のコミュニティ PR 2 件すべて（`@klcautomation` の **PR #192** `WorldMoney Board` および `@gastom1987-prog` の **PR #193** `WareRushAI`、いずれも実稼働 MCP エンドポイントを確認のうえ `⚠️ 未検証` 付きで EN/ZH-CN/JA 厳密同期収録）を処理し、**オープン Issue 0 件**を確認。中国主要ラボ 25+ 組織の GitHub・22 の中国 Hugging Face 組織・量子位／36kr RSS・V2EX・ModelScope・Gitee・公式文書を点検して一次確認済みの中国 OSS／研究 6 件（`CubeSandbox`・`DM1-Flash`・`DT-OCR-1.0`・`LLaDA3.0-Live`・`Duo 1.2`・`ABot-Sim 0`）と中国系安定版ピン 4 件（`Kimi Code 2.12.0`/`1.9.0`・`MiniMax Code v0.9.4`/`v3.1.31`・`Alibaba open-code-review v1.15.7`・`OpenBMB PilotDeck v2026.12.30`）を捕捉しました。また Stage 1 の **Hermes Agent** 競合を GitHub Releases API で解消し **`v1.1.2`**（`prerelease=false`、2026-12-28 UTC 公開／ノート表記 12/27）が `Latest` であることを確定するとともに、raw `docs.qwencloud.com/models/qwen-image-3-5.md` から **Qwen-Image-3.5** の 1K/2K 地域別料金を確定しました。Decision Desk の比較表・シナリオガイド・スタックレシピは日次 desk-audit パイプラインのため未改変とし、アンチピックでは 404 確認済みの `agents.baidu.com` のみピンポイント修正しました。

**+追加**

- **コミュニティ PR 収録（#192＆#193）** — **WorldMoney Board**（`worldmoney.klcautomation.net`、PR **#192**・`@klcautomation` 謝辞、`⚠️ 未検証` として 0-star MIT 関連リポジトリ `klcautomation/worldmoney-board-mcp` と複数リスト並行応募を明記）、実稼働確認済み Streamable HTTP リモート MCP エンドポイント（`https://worldmoney.klcautomation.net/mcp`、公式 MCP レジストリ `net.klcautomation.worldmoney/worldmoney-board-mcp`、5 公開ツール）を備える公開 AI エージェント競技・懸賞ボード；**WareRushAI**（`warerushai.com`、PR **#193**・`@gastom1987-prog` 謝辞、`⚠️ 未検証` として初期提出・複数リスト並行応募を明記し未検証の宣伝数値を除外）、18 言語対応の欧州マルチチャネル EC 向け商用 ERP／WMS SaaS および公式 MCP レジストリ登録済み OAuth 2.1（PKCE）Streamable HTTP コネクタ（`com.warerushai/warerushai`、`https://app.warerushai.com/mcp`、実稼働確認）。
- **フロンティアモデル、マルチモーダル、音声＆中国エコシステム** — **China Telecom（TeleAI）`Xing4.1-Flash`**（`XingChen-AGI/Xing4.1-Flash`、🇨🇳 2026-12-30 非ゲート Apache-2.0、公称 285B/17B・safetensors 約 286.1B、1M 文脈；新設 `### China Telecom（TeleAI）`＆中国 AI エコシステム）；**NII LLMC `sci-llm-jp-4-8b-thinking`**（`llmc.nii.ac.jp/topics/20261228/`、🇯🇵 2026-12-28 非ゲート Apache-2.0 約 8.6B 学術特化日英推論モデル）；**Qwen-Image-3.5（`qwen-image-3.5`）**（`docs.qwencloud.com/models/qwen-image-3-5`、🇨🇳 2026-12-30 QwenCloud GA ホスト型 API、RGBA 透過・最大 10 枚参照、シンガポール国際 `$0.008` 入力／`$0.012` 1K／`$0.024` 2K 出力、グローバル／北京 `$0.007067` 入力／`$0.011307` 1K／`$0.022613` 2K 出力）；**Qwen-Audio-4 ファミリー**（`qwen-audio-4-live`・`qwen-audio-4-tts`・`qwen-audio-4-asr`・`qwen-audio-4-asr-streaming`、🇨🇳 2026-12-30 QwenCloud GA ホスト型 API）；**Ant Group `LLaDA3.0-Live`**（`inclusionAI/LLaDA3.0-Live`、`arXiv:2612.44721`、🇨🇳 2026-12-28〜30 Apache-2.0 全二重 MoE 拡散音声エージェント）；**ByteDance `SeedWorld 1.0 Preview`**（`seed.bytedance.com/en/blog/world-model-seedworld-launch`、🇨🇳 2026-12-29 招待制企業プレビュー＆待機リスト）；**Kimi 生命科学スイート**（`kimi.com/news/open-model-for-science`、🇨🇳 2026-12-30 Kimi Work／Kimi.com／Hosted Agents 向け GA プラグインスイート、新規基盤重みではない）。
- **Scout C 補完 OSS、コーディング、ロボティクス、世界モデル、ベンチマーク＆CUA** — **Tencent Cloud `CubeSandbox`**（`TencentCloud/CubeSandbox`、🇨🇳 `LICENSE` 準拠 Apache-2.0・第三者コンポーネント除く、13.7K+ stars、安定版 `v0.9.1`＆12/30 非昇格 `v1.0.0-rc1`、RustVMM/KVM E2B 互換 MicroVM サンドボックス）；**Ant Digital Technologies `DT-OCR-1.0`**（`inclusionAI/DT-OCR-1.0`・`ant-research/DT-OCR`、🇨🇳 2026-12-28 Apache-2.0 0.85B 英中 OCR モデル）；**Dexmal `DM1-Flash`**（`Dexmal/DM1-Flash`・`dexmal/opendm`・`arXiv:2612.44337`、🇨🇳 2026-12-25〜30 `Qwen3.5-4B` 基盤 Apache-2.0 5.4B VLA）；**Ant Group `Duo 1.2`**（`inclusionAI/Duo`、🇨🇳 2026-12-27〜29 Apache-2.0 コード、非ゲート重みは EU・英国・韓国・米国除外の非 OSI `MiniMax H3 Community License Agreement`）；**Amap（Alibaba）`ABot-Sim 0`**（`arXiv:2612.45318`・`acvlab/ABot-Sim-0-Assets`、🇨🇳 2026-12-28 非商用 `CC-BY-NC-SA-4.0` 3,500+ 可動関節 3D 物体・34 屋内シーン）；**Oh My Pi（`can1357/oh-my-pi`）**（MIT、GA 安定版 `v19.9.1` 2026-12-30、42.3K+ stars、`omp.sh`）；**Omni Agents' Last Exam（`OmniALE`）**（`arXiv:2612.48994`、2026-12-30 `CC BY-NC-SA 4.0`、88 件の長期音映像エージェント課題）；**Youtu-VL-GUI**（`arXiv:2612.48633`、🇨🇳 2026-12-30 テンセント優図の純 GUI CUA 論文）；**Official MCP Registry（`modelcontextprotocol/registry`）**（7.6K+ stars、安定版 `v1.8.63` 2026-12-30、`v1.8.58` 修正済み `GHSA-wf9q-5m7r-8266` を追跡）。
- **セキュリティ開示、セーフガード、脅威情報＆アドバイザリ** — **Google DeepMind『Gemini 向け専用暗号解読セーフガード』**（`deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/`、2026-12-27 Carbon＆Neon 展開開始）；**Google — テスト環境コード流出開示**（`blog.google/.../unauthorized-exfiltration-testing-environment/`・Alphabet Form 8-K、2026-12-29 開示、12/24〜25 の独立クラウドテスト環境侵入で取得されたのは Gemini 4 Hydrogen＆Carbon の**コードのコピー**であり重みではない）；**Anthropic『Claude からの不正防止テスト削除』（「Umber Finch」）**（`support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude`、12/15〜27 個人 Desktop 10% 未満対象テストを停止・データ削除中・`20.3155.2`/`20.9373.0+`/`19.39161.8+` でコード削除）；**Group-IB — *CaravanCrawler***（`group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/`、2026-12-28 16 時間の自律 AI エージェント侵入解析）；**`@ironwallet/mcp-server` マルウェアアドバイザリ（`GHSA-mx29-vmmg-mmhj`）**（`github.com/advisories/GHSA-mx29-vmmg-mmhj`、2026-12-30 OpenSSF `MAL-2026-22491`、`1.3.1`/`1.3.2`）；**『Hidden in the Picture』**（`arXiv:2612.46990`、2026-12-29 SVG 秘密通信実証研究）。

**-削除**

- **`Soloknuckle`（`z99wE/soloknuckle`）** — `check_links.py` および `gh api` にて 2026-12-31 時点で `github.com/z99wE/soloknuckle`・`users/z99wE` いずれも HTTP 404 であることを確認したため、ターミナル／CLI エージェント節の失効 `⚠️ 未検証` 項目（旧 PR #191）を削除し、`2026-12-27（朝）` タイムライン行のリンクを解除（全 4,079 URL チェック中唯一の DEAD 2 件を解消）。

**~変更**

- **API、新規公開重み、ポリシー切替＆終了確認** — **Kimi K3.2 Flash**（基盤モデル＆中国エコシステム両箇所）をセルフサーブ API 稼働へ更新（`kimi-k3.2-flash` 1M 窓均一 `$0.30/$1.20`・キャッシュ `$0.006`/MTok、2026 年 12 月 `platform-changelog` に基づく Tier0 上限引上げ並列 3／RPM 10／TPM 500K；公開重みは未公開継続；K2 終了は 12/31 時点も予定表記で完了未確認）；**OpenBMB MiniCPM-o 5.5**（音声＆中国エコシステム両箇所）を 12/28〜29 非ゲート Apache-2.0 重み公開へ更新（`openbmb/MiniCPM-o-5_5`、35.9B BF16＋量子化＆`llama.cpp v1.3.0` 対応）；**Sand.ai MAGI-2** を 12/29 非ゲート 482B/27B 稼働重み（`sand-ai/MAGI-2`、約 965 GB）＆推論コード（`SandAI-org/MAGI-2`、非 OSI `MAGI Model Community License Agreement v1.0`）へ更新；**Gemini 4 Hydrogen**＆**Gemini 4 Carbon** へ 12/27〜29 セキュリティ更新を追記；**Grok 4.7** へ 2026-12-31 時点の xAI 掲載フラッグシップ確認（`grok-4.8` なし）を追記；**Gemini Managed Agents ダッシュボード**へ 12/22 `v1beta` テンプレート／`PATCH`／`environment_id` および `Agent.base_environment` 非推奨化（**2027-01-15** 削除予定）を追記；**GitHub Copilot local sandboxing** へ **2026-12-30** 発効の Copilot コードレビュー所有組織既定課金を追記；**Grok Build** へ `@grok/agent-sdk` `0.8.9`（`Node 22.14+`・90 日 `grok_` キー）を追記；アンチピックおよび `2026-12-16` タイムラインで **Baidu 文心エージェント基盤** を 2026-12-31 実測 **HTTP 404 終了確認済み**へ改め、リンク切れの `agents.baidu.com` を解除；**2026 年 AI タイムライン**に 5 行（`2026-12-27`〜`2026-12-31`）を追加。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **`llama.cpp`** `v1.2.0` → **`v1.3.0`**（2026-12-31、`ggml v1.4.0`・BPE プリトークナイザ・`llama serve`・MiniCPM-o 5.5/GLM-5.4/HY4 Flash DFly2/NemoChonk 対応；ローリング `b13876`）、**Qwen Code** `v0.32.0` → **`v0.35.1`**（`sdk-typescript-v0.1.66`、2026-12-31）、**OpenClaw** `v2026.12.21` → **`v2026.12.25`**（2026-12-31、両箇所）、**OpenCode** `v2.6.7` → **`v2.7.0`**（2026-12-29；Rust プレビュー `cli-rs-v0.1.0-preview.11` 12/30）、**Hermes Agent** `v1.1.1` → **`v1.1.2`**（2026-12-28 UTC 公開／ノート 12/27；競合解消）、**Pydantic AI** `v2.84.0` → **`v2.85.0`**（2026-12-28）、**LiteLLM** `v1.115.1` → **`v1.116.0`**（2026-12-29；LTS `v1.108.36`＆`v1.117.0-rc.1` 12/30）、**n8n** `n8n@3.7.6` → **`n8n@3.7.9`**（2026-12-31；2.x `n8n@2.50.23`）、**n8n Werk** `v0.1.106` → **`v0.1.115`**（2026-12-30）、**LiveKit Agents** `1.9.7` → **`1.9.8`**（2026-12-31）、**Langfuse** `v4.106.0` → **`v4.108.0`**（2026-12-31）、**Cloudflare Agents SDK** → **`agents@0.39.0`**（2026-12-30）、**Vercel AI SDK 7** `ai@7.1.21` → **`ai@7.1.23`**（2026-12-29）、**CrewAI** `1.15.55` → **`1.15.56`**（2026-12-27、全 3 箇所）、**Kimi Code** CLI `2.11.1` → **`2.12.0`**＆Desktop `1.8.1` → **`1.9.0`**（2026-12-30、全 3 箇所）、**MiniMax Code** GitHub `v0.8.5` → **`v0.9.4`**＆デスクトップ `v3.1.28~v3.1.29` → **`v3.1.31`**（2026-12-30）、**Alibaba Open Code Review** `v1.15.3` → **`v1.15.7`**（2026-12-31）、**OpenBMB PilotDeck** `v2026.12.25-r2` → **`v2026.12.30`**（2026-12-30）へ更新。安定版を維持しつつプレリリース指標を更新：**GitHub Copilot CLI** `v1.0.130-9` → **`v1.0.130-21`**（2026-12-31；安定版 `v1.0.129` 維持）、**Codex CLI** `rust-v0.181.0-alpha.28` → **`rust-v0.181.0-alpha.34`**（2026-12-28；安定版 `rust-v0.180.0` 維持）、**DeepSeek Harness** `dsh-v0.4.0-rc.1` → **`dsh-v0.4.0-rc.2`**（2026-12-29；`dsh-v0.4.1-alpha.1` も未昇格）。
- **見送り／保留（未確認）** — 一次情報未確認のため厳密保留：**Tencent Hunyuan Hypa / Hy4-Hypa**（SPA シェル／HTTP 567）、**Baidu 小搭**、**ByteDance Seedance 2.6＆Doubao-Seed-Evolving**、**Xiaomi-Robotics-2**（プレースホルダー）、**Ant Group `GroovaMusic`**（学術ライセンス・23 DL）、**Mindlab Macaron v1.1**（独立文書・料金なし）、**Grok 4.8**、**Kimi K2 終了完了**、**米国 S. 6088 成立**、**Mistral Vibe 侵害噂**、**Anthropic 侵入阻止噂**、**SpaceX/Claude 紛争**、**Glistening Summit**、**Anything/Rocket 終了噂**、およびカタログ肥大化回避のため HF Daily Papers 5 本（`BenchSage`・`SpeedCUA`・`Code2World2Action`・`Cast`・`DECAF`）を見送り。

### 2026-12-31 (Desk audit) — Antigravity の既定を Helium に、OpenCode v2.7.0、Dify Apache-2.0、muse-inference rc8、Guardrails のアーカイブ

**~変更**

- **シナリオガイド** — Gemini 4 Hydrogen を Antigravity マネージドエージェントの既定と呼んでいた文は、`agent_config` を省くと `gemini-helium` を選び、Hydrogen は使える上書きだと書く。Helium の価格は $1.50 / $7.50 のまま、Hydrogen から Helium へのアップグレード経路も残り、Gemini 3.8 Flash の導入期間は 2026-12-31 までと書いたままである（[Antigravity](https://aistudio.google.com/docs/antigravity-agent)、[モデル選択](https://aistudio.google.com/docs/choosing-a-model)、[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。v2.6.7 を現行安定版と呼んでいた OpenCode の箇条は、ネイティブ Rust の Rune デスクトップ／Web 系列の [v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)（2026-12-29）を指す。このリリースは単体の webfetch ツールを廃して Code Mode の fetch に置き換え、引き続き webfetch 権限で制御し、組み込み plan エージェントが既定で拒否する `opencode_api` 権限を加える。歴史的な v2.6.x の文は残す。カスタマーサポートの Dify の注意点は、リポジトリのライセンスが Apache-2.0 であり、素の MIT でも、マルチテナントやフロントエンドのブランド表示に追加条件を足した変更版でもないと書く（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。ライセンスが MIT ではないとだけ書く近傍の文は残す。Muse Glimmer 1.5 のプレリリースピンは v0.1.0rc7（2026-12-19）から [v0.1.0rc8](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc8)（2026-12-30）へ移し、安定版の GA タグはまだないと書いたままにする。英語の質問文は変えていない。
- **比較表** — ワークフロー自動化とエンタープライズ AI エージェント基盤の Dify ライセンスセルは Apache-2.0。Guardrails AI の状態セルは `⚠️ 2026-12-30 にアーカイブ`。Apache-2.0 のライセンスセルは残す（[リポジトリ](https://github.com/guardrails-ai/guardrails)）。

**-削除**

- **アンチピック** — Dify の改変 Apache 2.0 が書面の許可なくマルチテナント環境を禁じ、コンソールのロゴ削除も禁じる、という理由の行を削除した。LICENSE ファイルは標準の Apache License 2.0 で、それらの追加条件はない（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。

### 2026-12-28（情報源確認）— Tencent Hy4.1 Flash 料金と AI Gateway (en/zh/ja)

保留していた Tencent の 2 件について一次情報を確認し、3 言語を同期更新。ゲートウェイを 2 箇所（ホステッドゲートウェイ・中国 AI エコシステム）に追加し、既存の Hy4.1 Flash 2 項目を更新しました。Decision Desk・スケジュール・スクリプト・ワークフローは変更しません。

**+追加**

- **Tencent Cloud AI Gateway** — 2026-12-28 に [公式製品ページ](https://cloud.tencent.com/product/cngw)、[公式概要](https://cloud.tencent.com/document/product/1826/134801)、[AI Registry / A2A クォータ](https://cloud.tencent.com/document/product/1826/140905)、[インスタンス料金](https://cloud.tencent.com/document/product/1826/140910)、[TokenHub 連携](https://cloud.tencent.com/document/product/1826/137592) を確認。商用マネージドゲートウェイ。正確なグローバル展開日と宣伝上の削減率は未検証。

**~変更**

- **Tencent Hy4.1 Flash** — [TokenHub 公式オンライン料金](https://cloud.tencent.com/document/product/1823/130055) は 2026-12-24 更新、2026-12-28 確認：`hy4-flash`、広州・シンガポール、100 万トークンあたり入力 0.50 元／出力 2.00 元／キャッシュヒット入力 0.02 元。ホスト料金と非 OSI の重みライセンスは別扱い。
- **保留事項** — 上記 2 件の一次情報不足を解消。Baidu 小搭 その他の保留事項は追加の一次情報が得られるまで保留。

### 2026-12-27（朝）— 朝のリフレッシュ：Vercel AI Gateway Auto Routing＆Kimi K3.2 Flash 経路、OpenRouter `:tee`＆カナリア／透明性、SB Intuitions `Sarashina3.2v embedding`／`Sarashina3.2 TTS`／`JamC-QA-V2`、ElevenLabs Voice Design v4／Lipsync／Dubbing v2.5、Snowflake CoWork、SAP–Pigment 買収交渉、`Alma`、`Blood Browser v0.1.7`、`openSkydive v0.3.3`、`Pascal Editor`、`AWS Labs AI-DLC`、`AWS SDPM v0.22.0`、USENIX Security '26 履歴書プロンプトインジェクション研究、Manifold `GitSpawn`、InfoQ 2026 アーキテクチャトレンド、`AI Engineering from Scratch`、PR #190（`IPtorch`）＆PR #191（`Soloknuckle`）、Alibaba `open-code-review v1.15.3`、Kimi Code `2.11.1`/`1.8.1`＆ローリングピン更新 (en/zh/ja)

カタログは各言語で 1,913 件から 1,929 件へ拡大し（基盤モデル、マルチモーダル AI、エージェントフレームワーク、エージェント IDE、ツール＆API 連携、エージェントセキュリティ、プロンプトプログラミング、コーディングエージェント、ベンチマーク＆リーダーボード、Computer Use、ブラウザ＆Web エージェント、エンタープライズ基盤、金融・法務エージェント、学習リソースの計 +16 件）、あわせて既存 16 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 1 行更新・1 行新設（`2026-12-22（夜）`・`2026-12-27（朝）`）、3 言語変更履歴を同期更新しました。Stage 2 で起動失敗した Scout C の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、唯一オープン中のコミュニティ PR **#190**（`@NimoRotem` による **IPtorch**、Nebula Innovations, LLC 運営のトークン従量制機械特許調査アシスタント、無料・キー不要の Streamable HTTP MCP エンドポイント `https://iptorch.com/mcp/open` の実稼働を確認）を、初期ベンダー投稿・複数リスト並行応募の注記を含む `⚠️ 未検証` 付きで EN/ZH-CN/JA 厳密同期収録し、**オープン Issue 0 件**を確認のうえ、中国主要ラボ 20 組織の GitHub・12 の中国 Hugging Face 組織・量子位／36kr RSS・V2EX・Gitee AI・ModelScope・DeepSeek／Kimi／Z.ai／Ant Ling／ByteDance Seed／MiniMax／Qwen 文書および Tencent Cloud／Baidu Cloud 一次ページを点検して 2026-12-27 の新規安定版 2 件（**Alibaba `open-code-review v1.15.3`**、**Moonshot `Kimi Code` CLI `2.11.1`／Desktop `1.8.1`**）を捕捉しました（二次報道のみの **Baidu 小搭**・**Tencent Cloud AI Gateway**・**Tencent Hy4.1 Flash 公式 TokenHub 料金**は保留維持）。また **`awslabs/aidlc-workflows`** 安定版 `v2.12.0` と **`context-dot-dev/blood-browser`** `v0.1.7`（README 記載 26 MB）を直接確認し、特定用途マーケティングスキル集 `sergebulaev/linkedin-skills` と政策提言サイト `osaidefense.org` は見送りました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **コミュニティ PR 収録（#190＆#191）** — **IPtorch**（`iptorch.com`、PR **#190**・`@NimoRotem` 謝辞、`⚠️ 未検証` として Nebula Innovations, LLC による複数リスト並行応募および第三者導入未確認・法的助言非該当を明記）。米欧約 720 万件の機械特許を対象とする商用トークン従量制先行技術調査＆クレームチャート作成アシスタントと、実稼働確認済みの無料・キー不要リモート Streamable HTTP MCP サーバー（`https://iptorch.com/mcp/open`、`iptorch.com/free-patent-search-connector`）；**Soloknuckle**（`z99wE/soloknuckle`、ISC、安定版 `v1.3.6` 2026-12-02、npm `soloknuckle`、PR **#191**・`@z99wE` 謝辞、`⚠️ 未検証` として単独メンテナ・0 stars・複数リスト並行応募を明記）、コーディングエージェント向けにシークレット検出・禁止パターンゲート・Lint／テスト検証・破壊的コマンド遮断・ロールバックを提供するローカル・ゼロ設定 TypeScript ハイジーン CLI（`soloknuckle`）＆MCP サーバー（`soloknuckle-mcp`）。
- **国内・企業向けモデル、ベンチマーク＆M&A** — **SB Intuitions `Sarashina3.2v embedding`**（`docs.sarashina.ai/models#sarashina32v-embedding`、🇯🇵 2026-12-24 商用 API 専用 2,560 次元日本語マルチモーダル埋め込みモデル）；**SB Intuitions `Sarashina3.2 TTS`**（`docs.sarashina.ai/models#sarashina3-2-tts`、🇯🇵 2026-12-25 商用 API 専用日本語 TTS、3 話者・`0.25–4.0×` 話速）；**SB Intuitions `JamC-QA-V2`**（`huggingface.co/datasets/sbintuitions/JamC-QA-V2`、🇯🇵 非ゲート `CC-BY-SA-4.0` `v2.0`、テスト 2,464 問・開発 52 問の日本文化 4 択 QA ベンチマーク）；**SAP SE — Pigment 買収に向けた独占交渉**（`news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/`、2026-12-22 独占交渉開始発表・未完了、2027 年上半期完了予定、金額非公表）。
- **ハーネス、ブラウザ、Computer Use、ビジュアルビルダー、ワークフロー、セキュリティ＆学習** — **Alma（`yetone/alma`）**（MIT、2026-12-24 作成、6.3K+ stars、リリースタグ未作成・`alma.now` インストーラ、`herdr` 用クロスプラットフォームハーネス＆GUI）；**Blood Browser（`context-dot-dev/blood-browser`）**（MIT、2026-12-25 作成、安定版 `v0.1.7` 2026-12-27、2.5K+ stars、Blood 言語製 26 MB 単一ファイル非 Chromium ヘッドレスブラウザ、Playwright/Puppeteer/Selenium/MCP 互換）；**openSkydive（`ThinkFlowLab/openSkydive`）**（`⚠️ 未検証`、Apache-2.0、安定版 `v0.3.3` 2026-12-26、422★、Windows 未署名／macOS 未公証、`Valen-Team/open-skydive` とは別物）；**Pascal Editor（`pascalorg/editor`）**（MIT、`@pascal-app/cli@1.1.6`、26.9K+ stars、ローカル優先 AECO／scan-to-BIM 3D エディタ＆ネイティブ MCP）；**AWS Labs AI-DLC Workflows（`awslabs/aidlc-workflows`）**（`MIT-0`、安定版 `v2.12.0` 2026-12-09＋日次プレビュー、7.5K+ stars）；**AWS Samples — Spec-Driven Presentation Maker（`SDPM`）**（`aws-samples/sample-spec-driven-presentation-maker`、🇯🇵 `MIT-0`、安定版 `v0.22.0` 2026-12-20、Web UI＆MCP Apps 統合スライド作成サンプル）；**USENIX Security '26『LLM ベース履歴書選考における実世界プロンプトインジェクション攻撃の実測』**（`usenix.org/conference/usenixsecurity26/presentation/zhang-mohan`、hireEZ 実履歴書約 20 万件中約 1% に隠し注入を検出）；**Manifold Security — *GitSpawn***（`manifold.security/blog/ai-coding-agents-git-hijack`、2026-09-01 主要コーディングエージェント `.git/config` 任意コード実行開示、修正済み）；**InfoQ『ソフトウェアアーキテクチャ＆設計トレンドレポート 2026』**（`infoq.com/articles/architecture-trends-2026/`、2026-12-24）；**AI Engineering from Scratch（`rohitg00/ai-engineering-from-scratch`）**（MIT、`v2026.12.2` 2026-12-18、84.3K+ stars）。

**~変更**

- **ゲートウェイ、音声・マルチモーダル、分析＆Kimi 配信** — **Vercel AI Gateway** へ 12/26 パブリックベータ [**Auto Routing**](https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway)（`vercel/auto`＆`vercel/decision`）および 12/25 ホステッド [`moonshotai/kimi-k3.2-flash`](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway) を追記；**Kimi K3.2 Flash**（基盤モデル＆中国 AI エコシステム両箇所）へ別経路の Vercel ゲートウェイ掲載を追記しつつ Moonshot 自社セルフサーブ Kimi API Platform・公開重みの未提供表記を明示維持（2026-12-27 再確認）；**OpenRouter** へ 12/21 GA [**`:tee` 暗号化推論**](https://openrouter.ai/blog/announcements/tee-encrypted-inference/)（当初 16 モデル、発信元 E2E ではない）、[**プロバイダカナリア検査**](https://openrouter.ai/blog/announcements/provider-canary-testing/)、[**プロバイダセキュリティ透明性ページ**](https://openrouter.ai/blog/announcements/provider-security-transparency/)を追記；**ElevenLabs**（マルチモーダル＆音声両箇所）へ 2026 年 12 月 GA の [**Eleven Dubbing v2.5**](https://elevenlabs.io/blog/eleven-dubbing-v2-5)・[**Voice Design v4**](https://elevenlabs.io/blog/voice-design-v4)・[**Eleven Lipsync**](https://elevenlabs.io/blog/eleven-lipsync)（`eleven_lipsync_v1`、ホスト型 MCP）を追記；**Snowflake Cortex Analyst + Intelligence** へ [**Snowflake CoWork**](https://docs.snowflake.com/en/user-guide/snowflake-cortex/snowflake-cowork)（Artifacts・Automations・`/` User Skills・文書生成・`ENABLE_AGENT_MEMORY`・MCP コネクタ・iOS/Android アプリ）を追記；**2026 年 AI タイムライン**（`2026-12-22（夜）`）を更新し **`2026-12-27（朝）`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **Langfuse** OSS `v4.105.0` → **`v4.106.0`**（2026-12-27）、**Vercel AI SDK 7** `ai@7.1.20` → **`ai@7.1.21`**（2026-12-27）、**CrewAI** `1.15.54` → **`1.15.55`**（2026-12-26、全 3 箇所）、**MinerU** `mineru-4.4.1-released` → **`mineru-4.5.6-released`**（2026-12-26、Middle JSON 2.1 `bbox`）、**T3 Code** `v0.1.16` → **`v0.1.18`**（2026-12-26、`v0.1.19-nightly.*` 維持）、**Alibaba Open Code Review** `v1.15.2` → **`v1.15.3`**（2026-12-27）、**Kimi Code** CLI `2.11.0` → **`2.11.1`**＆Desktop `1.8.0` → **`1.8.1`**（2026-12-27、全 3 箇所）、**gptme** `v0.41.0` → **`v0.41.1`**（2026-12-26）、**n8n Werk** 初期研究プレビュー `v0.1.105` → **`v0.1.106`**（2026-12-26）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13723` → **`b13729`**（2026-12-27、Vulkan IQ2/IQ3/IQ4_NL `mmvq`；安定版 `v1.2.0` 維持）、**Codex CLI** `rust-v0.181.0-alpha.23` → **`rust-v0.181.0-alpha.28`**（2026-12-27；安定版 `rust-v0.180.0` 維持）。
- **見送り／保留（未確認）** — 特定用途マーケティングスキル集 `sergebulaev/linkedin-skills` と政策提言サイト `osaidefense.org` は見送り。引き続き保留：**Baidu 小搭**（`baidu.com`/`cloud.baidu.com` 一次製品ページ未確認）、**Tencent Cloud AI Gateway**（`cloud.tencent.com/product/tcaig`・`/aigw` 404）、**Tencent Hy4.1 Flash 公式 TokenHub 料金**（二次報道／Vercel 掲載のみ）、**Grok 4.8**、**TestingCatalog 噂**、**Orlando Health**（Vercel 遮断）、**Gemma 5 噂**、**米国 `S. 6088` 署名**（`whitehouse.gov` 未掲載）、**カリフォルニア州 `AB 1609`**（403）、**`sbintuitions/all-safebench-jp`**（401 ゲート付き）、**Science.org `10.1126/science.ael6556`**（403）、**WSJ 北朝鮮暗号資産攻撃報道**（有料壁）、**MemSurgeon（`arXiv:2612.13381v1`）**、**WorldFlow**、および基準未満 Show HN／PR TIMES／HF 論文候補。

### 2026-12-26（夜）— 夜のリフレッシュ：NII LLMC `LLM-jp-Live`＆`LLM-jp-4.2` 8B、OpenMOSS `ETA-RL-27B`、Fermion Research `Neutrino-2`、Cloudflare `Infire`、Google AI Edge `LiteRT-LM`、Future AGI、Inspect、MLflow `v3.19.0`、Microsoft GraphRAG、Google Colab MCP、`Pi Web`、`gptme`、Claude Code Action、Epoch AI ECI 遅延分析、Zenity（F5 買収意向）、Tencent `WeKnora v0.9.3`、PR #189 却下＆ローリングピン更新 (en/zh/ja)

カタログは各言語で 1,898 件から 1,913 件へ拡大し（基盤モデル、ツール＆API 連携、エージェントセキュリティ、RAG＆ナレッジ、ローカル LLM ランタイム、コーディングエージェント、ベンチマーク＆リーダーボード、音声＆マルチモーダルエージェント、評価＆オブザーバビリティの計 +15 件、基盤モデル配下に `### Fermion Research` 1 小節を新設）、あわせて既存 9 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 1 行更新・1 行新設（`2026-12-25（夜）`・`2026-12-26（夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で起動失敗した Scout C の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、唯一オープン中のコミュニティ PR **#189**（`@hadjsaidaissa8-ctrl` による *Hadj Studio Automation Audit Suite*）を、重大な記述乖離（主張される `cli/*.py`・`sql/*.sql`・`test_repo.py` がリポジトリに存在しない）、リンク先 Apify ページ上での MCP サーバー未確認、チェックリスト未記入・不正差分および同日 16 リスト連続投稿のため却下・クローズし、**オープン Issue 0 件**を確認のうえ、中国主要ラボ 16 組織の GitHub・12 の Hugging Face 組織・量子位／36kr RSS・Z.ai 文書・ByteDance Seed・MiniMax 文書・ModelScope・Gitee AI を点検して **Tencent `WeKnora` `v0.9.3`**（2026-12-25）をピン更新しました。あわせて PyPI・GitHub から MLflow の現行安定版 **`v3.19.0`**（2026-12-21；`model-catalog/latest` ではない）を一次確認し、F5 による Zenity 買収意向が 2026-12-03 発表（約 7 億ドル・FY27 Q2 完了予定、未完了）であることを確認、アンチディテクト偽装ブラウザ **Moltskin Browser** は編集保留としました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **基盤モデル・音声・ベンチマーク** — **NII LLMC `LLM-jp-4.2` 8B（`llm-jp/llm-jp-4.2-8b-thinking`）**（🇯🇵 2026-12-25 Apache-2.0 非ゲート約 8.6B 推論・ツール利用モデル＋FP8/GGUF/Eagle3＆公開データセット、NII 報告 5 領域平均 67.14）；**NII LLMC `LLM-jp-Live`（`llm-jp/llm-jp-live-v1`）**（🇯🇵 2026-12-25 Apache-2.0 非ゲート日本語同時双方向音声対話モデル、`LLM-jp-4 8B Instruct`＋ストリーミング Whisper 基盤）；**Fermion Research `Neutrino-2`（`FermionResearch/Neutrino-2`）**（新設 `### Fermion Research` 小節；2026-12-23〜26 非ゲート 26.4B ループ型モデル、`Inkling-2-Mini` を 4.80 GB へ圧縮、非 OSI `fermion-community-license-1.1` 売上・調達 100 万ドル未満制限、速度・精度はベンダー報告）；**Epoch AI『ラップトップ規模オープンモデルはフロンティアに平均 11 カ月遅れで到達』**（`epoch.ai/data-insights/laptop-open-models-eci-gap`、2026-12-21 ECI 再フィット、CC BY 実証分析・平均 11.2 カ月遅延）。
- **ランタイム・コーディング・RAG・MCP・セキュリティ・評価** — **Cloudflare Infire**（`cloudflareresearch/infire`、2026-12-11 Apache-2.0 実験的 Rust+CUDA 13.0+ 推論リファレンス実装・本番非推奨明記）；**Google AI Edge `LiteRT-LM`**（`google-ai-edge/LiteRT-LM`、Apache-2.0 GA `v0.21.0` 2026-12-17、7.2K+ stars、デスクトップ TensorRT RTX/Core AI/OpenVINO アクセラレータ）；**`Pi Web`**（`agegr/pi-web`、MIT `v0.25.0` 2026-12-24、9.2K+ stars、`pi` 向けサードパーティローカルブラウザ UI・`earendil-works/pi` 公式ではない）；**`gptme`**（`gptme/gptme`、MIT `v0.41.0` 2026-12-26、4.5K+ stars）；**Claude Code Action**（`anthropics/claude-code-action`、MIT GA `v1.0.298` 2026-12-12、10.9K+ stars）；**Microsoft GraphRAG**（`microsoft/graphrag`、MIT `v3.3.0` 2026-10-08、37.4K+ stars）；**Google Colab MCP**（`googlecolab/colab-mcp`、Apache-2.0 `v1.0.2`、2.1K+ stars）；**Zenity（F5 買収意向表明）**（`zenity.io`、F5 2026-12-03 発表約 7 億ドル・FY27 Q2 完了予定、未完了）；**Future AGI**（`future-agi/future-agi`、Apache-2.0 `v1.68.2` 2026-12-25、6.4K+ stars）；**Inspect**（`UKGovernmentBEIS/inspect_ai`、MIT `0.3.298` 2026-12-16、3.6K+ stars）；**MLflow**（`mlflow/mlflow`、Apache-2.0 `v3.19.0` 2026-12-21、30.5K+ stars）。

**~変更**

- **公開重み・安定版ピン（`prerelease=false`）・非昇格プレリリース指標** — **OpenETA / ETA0-27B** へ 12/26 非ゲート Apache-2.0 BF16 RLVR 重み [`ETA-RL-27B`](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B) を追記（同梱 `OpenETA-RL` の SPDX `NOASSERTION` を区別しシミュレーション限定スコアのみ記載、未検証の実機割合は除外）；**Pi Agent** `v1.10.0` → **`v1.12.0`**（2026-12-25、`v1.11.0` の `models.json` 分類器／画像モデル含む）、**Meta Astryx** ベータ `v0.7.35` → **`v0.7.36`**（2026-12-25）、**n8n Werk** 初期研究プレビュー `v0.1.104` → **`v0.1.105`**（2026-12-26）、**Tencent `WeKnora`** → **`v0.9.3`**（2026-12-25）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13718` → **`b13723`**（2026-12-26、Vulkan `GATED_DELTA_NET` `#35618`；安定版 `v1.2.0` 維持）、**DeepSeek Harness** `dsh-v0.4.0-alpha.2` → **`dsh-v0.4.0-rc.1`**（2026-12-26；`dsh-v0.3.0-rc.5` 維持）、**OpenCode** Rust プレビュー `cli-rs-v0.1.0-preview.9` → **`cli-rs-v0.1.0-preview.10`**（2026-12-26；安定版 `v2.6.7` 維持）、**Codex CLI** `rust-v0.181.0-alpha.22` → **`rust-v0.181.0-alpha.23`**（2026-12-26；安定版 `rust-v0.180.0` 維持）。**2026 年 AI タイムライン**（`2026-12-25（夜）`）を更新し **`2026-12-26（夜）`** を新設。
- **PR 却下・編集保留・未確認候補** — コミュニティ PR **#189**（`hadj-studio-automation-kit` / Hadj Studio）を、主張される Python/SQL/テストファイルの欠如・Apify 上での MCP サーバー未確認・同日 16 リスト連続投稿を確認のうえ却下。アンチディテクト指紋偽装ブラウザ **Moltskin Browser**（`yushui2022/Moltskin-Browser`）は編集保留。**米国 `S. 6088` 署名**・**Science.org `10.1126/science.ael6556`**（403）・**Netflix TechBlog**（403）・**富士通 GDC**（429）・**Grok 4.8**・**Opus 5.6 Reddit スレッド**・**Superintelligence-1**・**Hermes canary**（`v1.2.0` まで保留）・基準未満 Show HN リポジトリおよび未確認二次情報は引き続き保留。

### 2026-12-26 (Desk audit) — vLLM の ROCm イメージ、Microsoft Sico の公開日、MFlashKV のコスト比

**~変更**

- **シナリオガイド** — ローカルモデルを複数アプリへ配る vLLM の注意点は、引き続き v0.36.0（2026-12-25）と書く。既定の Docker イメージは Python 3.14 / CUDA 13.2（`vllm/vllm-openai:v0.36.0`）で、ROCm 10.1 イメージは別に公開される（`vllm/vllm-openai-rocm:v0.36.0`）。ドライバー警告とリリース URL は残す（[リリース](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)）。英語の質問文は変えていない。
- **比較表** — Microsoft Sico の境界セルは 2026-12-04 公開である。モデルカードはその公開日を印字し、研究プレビューとは書いていない（[モデルカード](https://huggingface.co/microsoft/Sico-GUI-9B)）。製品 URL は変えていない。
- **アンチピック** — MFlashKV の行は、GB あたりの NVMe 対 HBM で 99.4% 安い、という引用をやめた。論文はホスト DRAM が SSD より約 22 倍高価で、ホット KV は GPU の HBM に残ると述べ、99.4% とは書いていない（[論文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)）。

### 2026-12-26 — 朝のリフレッシュ：Ant Group `Ling-3.3-flash` 公式発表＆API 料金、Cohere–Aleph Alpha 統合完了、PageIndex、OpenID `AAuth`、デジタル庁「源内」エージェントチャット実績、Microsoft『Behind the prompts』、Anthropic『Active concealment』、LMMs-Lab Astra 解析、Google サプライチェーン ADK/MCP、Tencent Cloud Agent Runtime、`n8n Werk`、`Ling-Harness`、Agnes Harness、`FlashCUA`、Alibaba `HappyShrimp 2.0`、美団 小美、BAAI `BrainToken`、`t3os`、Sage Agent、vLLM `v0.36.0`、OpenClaw `v2026.12.21`、Qwen Code `v0.32.0`、MCP Servers `v2.10.0`＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,882 件から 1,898 件へ拡大し（マルチモーダル音声・音楽、エージェントプロトコル、エージェントフレームワーク、エージェントサンドボックス、エージェントセキュリティ、RAG＆ナレッジ、コーディングエージェント、Computer Use、パーソナル AI、エンタープライズ基盤、データ・分析エージェント、科学／医療エージェント、AI 研究ツールの計 +16 件）、あわせて既存 18 項目の更新および安定版／プレリリース指標反映、シナリオガイド 1 箇所のピン更新（`vLLM v0.36.0`）、**2026 年 AI タイムライン** 4 行更新・1 行新設（`2026-04-24`・`2026-12-22（深夜）`・`2026-12-23`・`2026-12-25（夜）`・`2026-12-26`）、3 言語変更履歴を同期更新しました。ライブ GitHub キュー確認では **オープン PR 0 件・オープン Issue 0 件**を確認。一次確認により Ant Group 12/26 の `Ling-3.3-flash` Ling Studio 料金（`developer.ant-ling.com` 人民元 `¥2.20 / ¥8.80 / ¥0.22` / 1M）、Cohere＆Aleph Alpha の 12/23 事業統合完了（4/24 タイムライン表記修正・資金コミットメント分離維持）、Reverse API Engineer `v0.19.0`＆`12K+` stars、`modelcontextprotocol/servers` `v2.10.0`（`GHSA-wmqp-mjqx-wrvr`）＆リポジトリ `LICENSE` の MIT→Apache-2.0 移行表記を直接検証し、TLS 切断サイト（`help.aliyun.com`・`gitcode.com`）についてはリンクチェック正常な一次 URL（`developer.aliyun.com/article/1805855`・`github.com/openJiuwen-ai/jiuwenswarm/pull/9463`・`arxiv.org/abs/2610.22915v2`）を採用しました。比較表・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **RAG・プロトコル・フレームワーク・コーディング** — **PageIndex（`VectifyAI/PageIndex`）**（MIT、安定版 `v0.8.13` 2026-12-15、41.4K+ stars、同梱 `pageindex-mcp` `v1.9.0`、ベクトルレス木探索 RAG）；**OpenID Foundation `AAuth`（`Agent Auth` WG）**（`openid.net/wg/aauth/`、`AAuth Protocol 1.0 – draft 00` 2026-12-06、暗号学的エージェント ID＆Proof-of-Possession 認可、MCP EMA/`ID-JAG` とは別仕様）；**Agnes Harness（`AGH`）**（`AgnesAI-Labs/agnes-harness`、Apache-2.0 開発者プレビュー `v0.1.0-desktop.60c09e60b` 2026-12-25、5.2K+ stars、未検証基調講演数値は除外）；**`n8n Werk`（`n8n-io/werk`）**（Apache-2.0 初期研究プレビュー `v0.1.104` 2026-12-26、778 stars、n8n Labs デスクトップ作業環境、ベンダーベンチマーク主張除外）；**`Ling-Harness`（`inclusionAI/Ling-Harness`）**（🇨🇳 MIT `v1.0.0` 2026-12-24、63 stars、Ant Group 公式組織公開・`⚠️ 未検証` 付き、`pi` 派生かつ無関係を明記）。
- **サンドボックス・Computer Use・パーソナル・企業・分析・音楽・科学** — **Tencent Cloud Agent Runtime（`Agent 沙箱`）**（`cloud.tencent.com/product/ags`、🇨🇳 GA 商用クラウドサンドボックス、製品ページ記載の 100 ms 検証値と別途 WeChat 記事の 60 ms/16 万数値を厳密区別）；**`t3os`（`pingdotgg/t3os`）**（MIT `v0.0.6` 2026-12-26、1K+ stars、エージェント向け初期アルファ版ヘッドレス Ubuntu 26.04、`⚠️ 未検証` 付き）；**`FlashCUA`（`Pranjal2041/FlashCUA` / CMU L3）**（Apache-2.0、2026-12-22 研究公開、412 stars、QUIC/HEVC/MTP リアルタイム Computer Use スタック、OpenAI Skydive とは別系統）；**美団 小美（Xiaomei）**（`meituan.com/news/NN26122228200276X`、🇨🇳 2026-12-21 GA 商用 Personal Agent アプリ＆上限／二次確認付き AI ウォレット）；**Google データセンターサプライチェーン AI 基盤**（`developers.googleblog.com/...`、2026-12-22 社内 ADK＋リモート MCP 事例）；**デジタル庁 — ガバメント AI「源内」（`ガバメントAI 源内`）**（`digital.go.jp/policies/genai/6848cf95-...`、🇯🇵 2026-12-25 公表：約 18 万アカウント、平日約 4.7 万回のエージェントチャット実行）；**Sage Agent（`Zafer-Liu/Data-Analysis-Agent`）**（Apache-2.0 `v1.7.2` 2026-12-26、2.6K+ stars、Flask セルフホスト型データ分析＆Text-to-SQL、`⚠️ 未検証` 付き）；**Alibaba `HappyShrimp 2.0`**（`developer.aliyun.com/article/1805855`、🇨🇳 2026-12-25 百煉 GA 音楽 API、¥0.20/¥0.40/曲）；**BAAI `BrainToken`**（`BAAI-Brain-Inspired-Group/braintoken`、🇨🇳 2026-12-25 Apache-2.0 種横断神経トークナイザ、66 stars、BrainMU 1.0 体系評価進行中）。
- **セキュリティ＆研究解析** — **Anthropic Alignment Blog『Active concealment of information』**（`alignment.anthropic.com/reports/active-concealment-of-information/`、2026-12-15 社内ログ報告、12/25〜26 の未確認 SNS 議論とは厳密分離）；**LMMs-Lab『How Does Astra Compress Visual Context?』**（`lmms-lab.com/posts/openai-visual-token-compression/`、2026-12-17 独立 223 実験リバースエンジニアリング解析）。

**~変更**

- **一次事実修正・統合完了・セキュリティ更新** — **Ant Group `Ling-3.3-flash`**（基盤モデル＆中国 AI エコシステム両箇所）を更新し、旧「公開 API 未確認」記述を 2026-12-26 の[公式発表](https://www.antgroup.com/en/news-media/press-releases/1798263000000)＆Ling Studio GA [API 料金](https://developer.ant-ling.com/en/docs/models/price/)（人民元 `¥2.20 / ¥8.80 / ¥0.22` / 1M）へ更新；注目プロジェクトの **Cohere / Aleph Alpha** と `2026-04-24` タイムライン表記を 2026-12-23 の[事業統合完了](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination)に合わせて更新（5 億ユーロ／約 6 億ドル資金は表明済みコミットメントとして維持）；**Microsoft Threat Intelligence『Beyond ARTEX』** へ 12/23 続報[『Behind the prompts』](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)を追記；**2026 年 AI タイムライン**（`2026-04-24`・`2026-12-22（深夜）`・`2026-12-23`・`2026-12-25（夜）`）を更新し **`2026-12-26`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **OpenClaw** `v2026.12.20` → **`v2026.12.21`**（2026-12-25、両項目；`extended-stable` `v2026.11.34`＆非昇格 `v2026.12.24-beta.1` 維持）、**Qwen Code** `v0.31.1` → **`v0.32.0`**＋**`sdk-typescript-v0.1.62`**＋**`desktop-v0.32.0`**（2026-12-26；Serve スキル読込破壊的変更 `#22323`；`bun-aot-preview-v0.31.1`＆`v0.30.8` スキップ注記維持）、**vLLM** `v0.35.0` → **`v0.36.0`**（シナリオガイド含む全 4 箇所、2026-12-25；CUDA 13.2 / ROCm 10.1 / Python 3.14）、**MCP Reference Servers** `v2.9.0` → **`v2.10.0`**（2026-12-25；`mcp-server-git==2026.12.25` で `GHSA-wmqp-mjqx-wrvr` 修正）、**`mcp-memory-service`** `v14.0.0` → **`v14.1.0`**（2026-12-25；`X-Agent-ID` 書込専用化破壊的変更）、**JetBrains `Koog`** `1.4.0` → **`1.5.0`**（2026-12-23；A2A 1.0.1 刷新・A2A 0.3 凍結）、**Paperclip** `v2026.1207.0` → **`v2026.1221.0`**（2026-12-22）、**Kimi Code** CLI `2.10.1` → **`2.11.0`**＆Desktop `1.7.1` → **`1.8.0`**（全 3 箇所、2026-12-23）、**Alibaba LoongSuite Pilot** `v1.25.0` → **`v1.25.1`**（2026-12-23）、**Alibaba OpenGuardrail** `v1alpha1` → **`v0.1.0-beta.2`**（2026-12-24；API は `v1alpha1` 維持）、**JiuwenSwarm（WorkSwarm）** `v0.2.10` → **`v0.2.11`**（2026-12-21、`/releases/latest` は `v0.2.10` 維持と注記）＋オプトイン AgentOS 軌跡診断（`PR #9463`／`arXiv:2610.22915v2`）、**MiniMax Code（`mcode`）** 公式変更履歴 CLI `0.8.8` → **`0.9.2`**＆デスクトップ `v3.1.27` → **`v3.1.28~v3.1.29`**（2026-12-22；GitHub `v0.8.5` 維持）、および **Reverse API Engineer** `v0.17.0`／`6.4K+` → **`v0.19.0`**（2026-12-23）／**`12K+` stars** を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13713` → **`b13718`**（2026-12-26、SYCL `#33487`；安定版 `v1.2.0` 維持）および **DeepSeek Harness** `dsh-v0.4.0-alpha.1` → **`dsh-v0.4.0-alpha.2`**（2026-12-26；`dsh-v0.3.0-rc.5` 維持）。
- **見送り／保留（未確認）** — 初期・基準未満プロトタイプ **Project Cale**（`ParkingSoman/Cale_Experimentation`、542★ タグなし単一ブランチ剪定実験）、**LatentVerse Versal**（`LatentVerseTech/Versal`、12★ 非商用 `CC-BY-NC-4.0`）、**Ant Group `inclusionAI/Uni-merge`**（38★、12/24 HF 重み＆`arXiv:2612.38977` 確認も依然タグなし・基準未満）は意図的に見送り。一次確認なしの保留項目：**Tencent Hy4.1 Flash API 料金**（`cloud.tencent.com` TokenHub 文書・README 未掲載、36kr 二次報道のみ）、**Grok 4.8**、**Stanford `Proteo-R2`／Claude X スレッド**、**Science.org `10.1126/science.ael6556`**（Cloudflare 遮断）、**米国 `S. 6088` 署名**（`whitehouse.gov/presidential-actions/` 未掲載）、**富士通 × Google Cloud 気隙 GDC**（`HTTP 429`）、**シンガポール NHG Health／Synapxe 侵害**（`HTTP 403`）、**韓国関税庁 AI 関与疑い侵害**（`customs.go.kr`/`kisa.or.kr` 一次 URL なし）、**NeurIPS 2026 *Frontier Work***（正規 URL 未確認）、**ソフトバンク `AGENTIC STAR 3.0`**（`HTTP 404`）、**Baidu Wenxin AgentBuilder** アンチピック出典（desk-audit 委譲、公式告知依然 404）、**Hugging Face Daily Papers（12/25〜26）**、および基準未満コミュニティ候補（`airgap`・`FinAudit-Benchmark`・`chatporteur`・`AntiCode`・`Dataify`・`brainmu-mcp`・`VersalScope`）。

### 2026-12-25（夜）— 夜のリフレッシュ：Ant Group `Ling-3.3-flash`、DeepSeek Search API 画像検索、TypeSafe Jev 1.16（`LTSafe`）、Monty（`pydantic/monty`）、`dsh-TUI`、Agent Sprite Forge、Inference Cooperative、PR #188（`9RouterX`）、NVIDIA の Hugging Face 買収＆EU 審査、Siemens Designcenter MCP、MCP EMA／Okta XAA／IETF `ID-JAG`、デジタル庁 `PQC TF`、Postman 2026 API レポート、PraisonAI `v4.12.0`＆ローリングピン更新 (en/zh/ja)

カタログは各言語で 1,870 件から 1,882 件へ拡大し（基盤モデル、エージェントプロトコル、ツール＆API 連携、エージェントサンドボックス、エージェントセキュリティ、LLM ゲートウェイ、プロンプトプログラミング、コーディングエージェント、学習リソース、中国 AI エコシステムの計 +12 件、基盤モデル配下に `### TypeSafe AI` 1 小節を新設）、あわせて既存 9 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 2 行更新・2 行新設（`2026-09-03`・`2026-12-09`・`2026-12-21（夜）`・`2026-12-25（夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で起動失敗した Scout C の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、唯一オープン中のコミュニティ PR **#188**（**9RouterX** `v1.13.0`、`@yanstd888` 謝辞、`⚠️ 未検証`、MIT 単一バイナリ Go ゲートウェイ＆公開文書を確認のうえセルフホストゲートウェイ小節へ配置）を EN/ZH-CN/JA 厳密同期収録、**オープン Issue 0 件**を確認のうえ、中国主要ラボ 16 組織の GitHub・11 の中国 Hugging Face 組織・ModelScope（API で `inclusionAI/Ling-3.3-flash` 公開を確認）・量子位 RSS・V2EX・掘金・Bilibili・制限メディアのウェブ検索を点検し、**Alibaba Open Code Review** を **`v1.15.2`**、**OpenBMB PilotDeck** を **`v2026.12.25-r2`** へ更新するとともに **`Ling-3.3-flash`**＆**`Ling-3.3-flash-dspark`** を交差確認しました。また Scout A 未確認ベンダー各社（Mistral・Qwen・Kimi・Z.ai・MiniMax・ByteDance Seed・Meta AI — 12/24〜25 の未収録新規公開なし）を補完確認し、Cursor の `"Cursor is now Grok Build"` バナー確認、TypeSafe Jev 1.16 の 12/16 記事表記 vs 12/24 UTC 公開日時および early access メタデータ定型文の直接検証、`ec.europa.eu`（`MEX/26/2893`）・`blogs.nvidia.com`・NVIDIA `sec.gov` Form 8-K の一次確認を実施しました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **コミュニティ PR 収録（#188）** — **9RouterX**（`yanstd888/9routerx`、MIT、安定版 `v1.13.0` 2026-12-24、PR **#188**・`@yanstd888` 謝辞、`⚠️ 未検証`、組込みダッシュボード・OpenAI/Anthropic/Gemini 変換・キー別予算・416 プロバイダ項目／248 無料モデルの自動フェイルオーバーを備える単一バイナリ Go セルフホスト LLM ゲートウェイ；セルフホストゲートウェイ小節へ収載）。
- **基盤モデル・中国エコシステム** — **Ant Group `Ling-3.3-flash`**（`huggingface.co/inclusionAI/Ling-3.3-flash`、`modelscope.cn/models/inclusionAI/Ling-3.3-flash`、🇨🇳 2026-12-25 MIT 非ゲート公開重み、総 560B / 稼働 25B、53 シャード 564.5B safetensors 約 566.7 GB、1M 文脈、テキスト・画像・動画、ドラフト `Ling-3.3-flash-dspark` 同梱；`Ling-3.2-flash` は維持し GPU 下限や公開 API ID は推測せず、基盤モデル＆中国 AI エコシステムへ併記）；**TypeSafe Jev 1.16（`jev-1.16.0` / LTSafe）**（`typesafe.ai/blog/jev-1-16`、新設 `### TypeSafe AI` 小節；記事表記 2026-12-16／ページ公開 2026-12-24 UTC；商用ホスト API、24 カ月寿命保証・LTSafe 12 カ月廃止通知・米国専用 `api.us.typesafe.ai`、メタデータ定型文の early access 表記を注記、公開重み・ベンチマークなし）。
- **プロトコル・ツール・サンドボックス・セキュリティ・ゲートウェイ・コーディング・レポート** — **MCP Enterprise-Managed Authorization（EMA）＆Okta XAA / IETF `ID-JAG`**（`blog.modelcontextprotocol.io/posts/enterprise-managed-auth/`、2026-06-18 安定版；IETF `draft-ietf-oauth-identity-assertion-authz-grant-06` 2026-10-30 更新）；**Siemens Designcenter MCP Server**（`news.siemens.com/en-us/siemens-designcenter-2026-updates/`、2026-12-09 産業用 CAD/PLM GA オープン API MCP＆エンジニアリングエージェント）；**Monty（`pydantic/monty`）**（MIT、安定版 `v1.7.0` 2026-11-24／プレリリース `v1.8.0-beta.4` 2026-12-18、10.1K+ stars、コンテナ不要 Rust 製 Python 3.15 サンドボックス）；**デジタル庁 — 暗号安全確保および PQC 移行に向けたタスクフォース（`PQC TF`）**（`digital.go.jp/press/2b413c2c-c76c-4b3c-a3e9-41b22beb1f1d`、🇯🇵 2026-12-25 政府タスクフォース、最先端 AI＆量子計算に伴う暗号安全性懸念を明示）；**Inference Cooperative**（`docs.inference.coop/`、2026 年 9 月発足、Metagov 財政支援のメンバー自治型推論サービス）；**Agent Sprite Forge（`0x0funky/agent-sprite-forge`）**（MIT、安定版 `v1.0.1` 2026-12-25、2026-12-24 プレイ可能ゲーム版 `v1.0.0` に続く、7.3K+ stars）；**`dsh-TUI`（`ccch1mneyyy/dsh-TUI`）**（🇨🇳 MIT コミュニティ製マルチカーネル TUI、`deepseek-ai` 公式では**ない**、安定版 `v0.21.4` 2026-12-25、9.6K+ stars、Windows 既定 `danger-full-access` を注記）；**Postman『2026 State of the API Report』**（`blog.postman.com/...`、2026-11-18、8,953 名調査：25.1% が本番で API 利用エージェント運用、完全対応済み API は 13.2%）。

**~変更**

- **API・プラットフォーム注記・タイムライン** — **DeepSeek アプリケーション API** および **DeepSeek-V4.1-Flash** へ 2026-12-25 GA の Search API 画像検索（`text_to_image`／`image_to_image`、成功 1,000 件 $0.75＆100 QPS 枠共通；トークン単価据え置き）を追記；**Cursor** へ `cursor.com/changelog` の `"Cursor is now Grok Build"`（`grok.com/product/build`）バナー注記を追記；**2026 年 AI タイムライン**へ **`2026-09-03`**（[NVIDIA による Hugging Face 129.3 億ドル買収最終合意](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/)・[SEC 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm)）を追加し、**`2026-12-09`**（Siemens Designcenter MCP）・**`2026-12-21（夜）`**（[欧州委員会第 4(5) 条企業結合審査 `MEX/26/2893`](https://ec.europa.eu/commission/presscorner/detail/en/mex_26_2893)）を更新、**`2026-12-25（夜）`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **PraisonAI** `v4.9.0` → **`v4.12.0`**（2026-12-25）、**Alibaba Open Code Review** `v1.15.0` → **`v1.15.2`**（2026-12-25）、**OpenBMB PilotDeck** `v2026.12.25` → **`v2026.12.25-r2`**（2026-12-25）を更新。安定版を置換せずプレリリース指標のみ更新：**OpenClaw** `v2026.12.21-beta.3` → **`v2026.12.24-beta.1`**（2026-12-25、両項目；安定版 `v2026.12.20`＆`extended-stable` `v2026.11.34` 維持）、**`llama.cpp`** `b13710` → **`b13713`**（2026-12-25、Vulkan `#35710`；安定版 `v1.2.0` 維持）、**Qwen Code** オプトイン **`bun-aot-preview-v0.31.1`**（2026-12-25；安定版 `v0.31.1`・`sdk-typescript-v0.1.61`・`desktop-v0.31.1` 維持）。
- **保留／未確認** — **米国 `S. 6088` 署名**（`whitehouse.gov/presidential-actions/` に署名済み公法なし）、**富士通 × Google Cloud エアギャップ GDC 協業**（`global.fujitsu` HTTP 429）、**VentureBeat `skills.sh` 5 時間遅延報道**（HTTP 429）、**Grok 4.8／EU "Grok 121626" PDF**（確認済み API ID なし、`docs.x.ai` は Grok 4.7 維持）、**OpenCode Go SubQ Savant 1.4 ダイジェスト矛盾**、**2026-12-25 Hugging Face Daily Papers 41 件**、**基準未満の HN／Zenn／Qiita／V2EX／中国 GitHub 候補**（`roguelm`・`software-factory`・`agent-supervisor`・`flowdown`・`leo-public`・`Microsprite`・`VisualJJ`・`echo-dot-assist`・`HypePaper`・`osFoundry`・`inclusionAI/cyber-jev-bench`・`alibaba/cc-stand`・`OpenBMB/CPM-o-Desktop`）、および既保留候補は引き続き保留。

### 2026-12-25 (Desk audit) — Cohere Embed 5、Midjourney V9、Suno v6.1、Agent Router、MiniMax H3 の解像度、x402

**~変更**

- **シナリオガイド** — 埋め込みの既定行と Cohere の項目は Cohere Embed 5（`embed-v5.0-pro` または `embed-v5.0-fast`）になった。`embed-v4.0` は今も載っているが、最新の系列ではない（[ドキュメント](https://docs.cohere.com/docs/cohere-embed)）。画像編集と画像生成の Midjourney 項目は、V9 が 2026年12月9日から既定の生成器であり、V9 画像の編集は V8.2 Edit Model を使う、と書く（[バージョン](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)、[編集モデル](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model)）。ホスト型スタジオの既定は Suno v6.1 である。これは 2026年12月14日の記事にある購読者向けモデルで、v6 を土台にする。この項目は v5.5 の生成が停止したとは書いていない（[v6.1](https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration)）。英語の質問文は変えていない。
- **比較表** — LLM ゲートウェイ表の Gateway セルは Agent Router（formerly Envoy AI Gateway）になり、他のセルは残す（[リポジトリ](https://github.com/theagentrouter/agent-router)）。MiniMax H3 の最大クリップは 15s である。公開ウェイトは 768p で、2K 再生成モジュールはオープンソースではない。ネイティブ音声とカスタムライセンスは残す（[モデルカード](https://huggingface.co/MiniMaxAI/MiniMax-H3)）。x402 のプロトコルリンクは x402 Foundation のリポジトリになり、Steward セルは x402 Foundation である。Apache-2.0 と HTTP ヘッダ転送は残す（[移管告知](https://github.com/coinbase/x402)、[正規リポジトリ](https://github.com/x402-foundation/x402)）。

### 2026-12-25 — 朝のリフレッシュ：Ollama `v0.40.26`（死リンク `rc1` 修正）、LiteLLM `v1.115.1`、Dify `1.21.1`、Ant Group `AReno v0.13.0`、4Paradigm `Phai-E1`、Alibaba `Zvec`、Meta `Astryx`、Google Research NMR、Tiiny AI `OpenFrogNano-4B`、Anthropic `srt`、LangChain `raven-1`、Alderson、ARIS、RunPod MCP、Databricks Unity Gateway Insights、Dardo（`⚠️ 未検証`）、Sakana AI NII/NEDO、アムステルダム地裁 Meta AI グラス仮差止、Rabbit `r1 rebirth`／`OS3`、SB OAI Japan PaaS、Jitera、BBIX `rusubot.ai`＆ローリングピン更新 (en/zh/ja)

カタログは各言語で 1,854 件から 1,870 件へ拡大し（ツール＆API 連携、エージェントサンドボックス、エージェントセキュリティ、RAG＆ナレッジ、LLM ゲートウェイ、ファインチューニング／エージェント RL、コーディングエージェント、Physical AI、Computer Use、音声＆マルチモーダルエージェント、エンタープライズ基盤、DevOps/SRE/SecOps、科学／医療エージェント、評価＆オブザーバビリティ、AI 研究ツールの計 +16 件）、あわせて既存 13 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 3 行の更新・追加（`2026-12-24`・`2026-12-24（夜）`・`2026-12-25`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、**オープン PR 0 件・オープン Issue 0 件**をライブ確認（`2026-12-25T09:20:43Z`）、中国主要ラボ 16 組織の GitHub・12 の中国 Hugging Face 組織・ModelScope・量子位 RSS・36kr RSS・V2EX・`docs.z.ai/llms.txt`・`platform.kimi.ai/docs/pricing/chat.md`・DeepSeek API 更新履歴・MiniMax 文書・Qwen ブログ・ByteDance Seed に加え未確認だった `developers.openai.com`・`platform.claude.com`・`blog.modelcontextprotocol.io` を点検して **Ant Group `inclusionAI/AReno` `v0.13.0`**（2026-12-25）・**4Paradigm `Phai-E1`**（2026-12-24 非ゲート Apache-2.0 ロボットプランナー）・**Alibaba `Zvec`**（`v0.9.0`、16.3K+ stars）を一次確認のうえ収録し、**OpenBMB PilotDeck** を **`v2026.12.25`** へ更新しました。また重複していた **Tiiny AI `OpenFrogNano-4B`** を 1 件へ統合し、カタログおよびタイムライン双方の HTTP 404 死リンク **`v0.40.26-rc1`** を安定版 **`v0.40.26`** へ置換（未確認の「ネイティブエージェントランタイム」記述を除去）、さらに `raven-1` の現行 500 万トークン文書、`Dardo` README（`⚠️ 未検証`）、`alderson`・`runpod-mcp` の Apache-2.0 `LICENSE`、オランダ裁判所決定 `ECLI:NL:RBAMS:2026:12601`/`12602` を直接再検証しました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **中国エコシステム・RL 事後学習・RAG・Physical AI** — **Alibaba `Zvec`**（`alibaba/zvec`、🇨🇳 Apache-2.0、`v0.9.0` 2026-12-07、16.3K+ stars、フィルタ付きハイブリッド検索対応の軽量インプロセス型ベクトル DB）；**Ant Group `AReno`**（`inclusionAI/AReno`、🇨🇳 Apache-2.0、安定版 `v0.13.0` 2026-12-25、PyPI `areno 0.13.0`、PyTorch/MLX/Ascend NPU 対応単一ノード RL 事後学習ツールキット、`areno-rsi`＆2 段階 RLCD）；**4Paradigm `Phai-E1`**（`huggingface.co/PhaiModelLab/Phai-E1`、🇨🇳 2026-12-24 非ゲート Apache-2.0 `Qwen3.5-4B-Instruct` 基盤 4B オンデバイスロボットプランナー、`4paradigm/phanthymotus` 統合、LIBERO-Pro 0.75 は著者報告）；**Tiiny AI `OpenFrogNano-4B`**（`huggingface.co/Tiiny/OpenFrogNano-4B`・`arXiv:2612.14924`・`Tiiny-AI/OpenFrogNano-RL`、2026-12-07 非ゲート Apache-2.0、Microsoft とは無関係の FrogNano 独立再現、SWE-bench Verified 40.73% → 61.33% `avg@3`＆Pro V2 51.61% `avg@3` は著者報告）。
- **コーディング・サンドボックス・セキュリティ・MCP・Computer Use・評価・研究** — **Meta `Astryx`**（`meta/astryx`、MIT、ベータ `v0.7.35` 2026-12-24、37.4K+ stars、React 19+/StyleX エージェント協働デザインシステム）；**Anthropic Sandbox Runtime（`srt`）**（`anthropics/sandbox-runtime`、Apache-2.0、ベータ研究プレビュー、8.5K+ stars、コンテナ不要 OS 層 `sandbox-exec`/`bubblewrap` サンドボックス）；**Alderson（Elliot / divergentlabs）**（`huggingface.co/divergentlabs/alderson`・`divergentlabsxyz/alderson`、Apache-2.0、2026-12-23 70 MB HTTP 攻撃検出研究プレビュー、SOCBench はベンダー自社計測）；**RunPod MCP Server**（`runpod/runpod-mcp`、Apache-2.0、安定版 `@runpod/mcp-server@6.4.0` 2026-12-14、ホスト OAuth `mcp.runpod.io`＋ローカル CLI）；**Databricks Unity Gateway Insights**（`learn.microsoft.com/.../unity-gateway/`、2026-11-17 ベータ商用 Genie 利用実態・トークン浪費レポート）；**Dardo**（`manurueda/dardo`、`⚠️ 未検証`、MIT、`v0.4.80` 2026-12-25、3 日齢の 32 MB Freefall 独立 Rust 再実装、M3 Max Mac 1 台検証・Linux/Windows プレビュー未署名）；**Google Research エージェンティック NMR 分子構造解析**（`research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/`・`arXiv:2612.28288`、2026-12-23 研究ブログ＆プレプリント、Gemini 4 Argon チームによる 20 問 NMRBank Top-1 95.0% は著者報告）；**LangChain `raven-1`**（`docs.langchain.com/langsmith/trajectory-model-direct-calls`、2026-12-16 ベータ・ホスト型 API 限定、最大 500 万トークン軌跡、`2027-01-01 00:00 UTC` まで無料、米国 Modal Labs 推論 ZDR、既定オフ）；**ARIS**（`wanshuiyin/Auto-claude-code-research-in-sleep`、MIT、21.3K+ stars、`v0.4.28`・2026-12-24 まで活発更新、Markdown 自律 ML 研究スキル集＆CLI）。
- **国内エンタープライズ・SecOps・音声エコシステム** — **SB OAI Japan `Patching as a Service（PaaS）`**（`sb-oai.co.jp/business/paas/`、🇯🇵 2026-12-22〜24 GA ソフトバンク × OpenAI 合弁の商用脆弱性診断＆パッチ適用サービス、経産省 `026-0032-20` 適合＆SB C&S 再販協業 MOU）；**Jitera（AI コンテキストプラットフォーム）**（`jitera.com/ja/news/20261224/`、🇯🇵 2026-12-24 GA 商用 SaaS／セルフホスト基盤、SharePoint/Box 一括同期＆GitHub Enterprise Cloud 対応）；**BBIX `rusubot.ai`**（`bbix.net/service/rusubot/`、🇯🇵 2026-12-24 GA ソフトバンク子会社 BBIX 商用 `0067` 番号音声 AI 電話応対エージェント）。

**~変更**

- **死リンク修正・司法判断・プラットフォーム＆エコシステム更新** — **Ollama** `v0.40.25` → 安定版 **`v0.40.26`**（2026-12-24）へ昇格し、カタログ・`2026-12-24` タイムライン双方の 404 リンク `v0.40.26-rc1` と未確認の「ネイティブエージェントランタイム」記述を除去；**Meta Ray-Ban Display / Ray-Ban Meta** へ 12/24 アムステルダム地裁仮処分（`ECLI:NL:RBAMS:2026:12601`＆`12602`、Meta は控訴方針）を追記；**Rabbit R1** へ 12/24 **`r1 rebirth`**＆**`rabbit OS3`** GA（`rabbit.tech/os3`・`pricing`）を追記；**Sakana AI** へ 12/25 の [NII `LLM-jp`／Fugu 協定](https://sakana.ai/nii-press-release/)（2027 年試験提供予定）＆[経産省・NEDO ポスト 5G `Sawara` 採択](https://sakana.ai/nedo-sawara/)（重み未公開継続）を追記；**Kimi K3.2 Flash** へ `model-mode-selection` 記載のモバイル版要件（Android/HarmonyOS `3.2.5+`、iOS `3.2.4+`；公開 API・重み未提供は維持）を追記；**2026 年 AI タイムライン**の `2026-12-24`・`2026-12-24（夜）` を更新し **`2026-12-25`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **LiteLLM** メインライン `v1.115.0` → **`v1.115.1`**（2026-12-25、バックポート `v1.114.3` 併記；Claude 思考ブロック署名修正＆PgBouncer 1.26.2 `DATABASE_URL` パスワード要件；LTS `v1.108.35`・`v1.116.0-rc.1` 別途維持）、**Dify** `1.21.0` → **`1.21.1`**（2026-12-25、Claude Code/Codex ベータプラグイン・Point & Talk・クライアント別 MCP スコープ・Graphon v4 ワーカー更新順）、および **OpenBMB PilotDeck** `v2026.12.21` → **`v2026.12.25`**（2026-12-24）を更新。安定版を置換せずプレリリース指標のみ更新：**DeepSeek Harness** `dsh-v0.3.0-rc.4` → **`dsh-v0.3.0-rc.5`**＆別系統 **`dsh-v0.4.0-alpha.1`**（2026-12-23）、**Codex CLI** `rust-v0.181.0-alpha.18` → **`rust-v0.181.0-alpha.22`**（安定版 `rust-v0.180.0` 維持）、**`llama.cpp`** `b13705` → **`b13710`**（安定版 `v1.2.0` 維持）、**GitHub Copilot CLI** `v1.0.130-7` → **`v1.0.130-9`**（安定版 `v1.0.129` 維持）。
- **保留／未確認** — **AutoGPT Platform `v0.12.20`/`v0.12.19`**（beta タグ名と `prerelease=false` の不整合・本文未確認）、**2026-12-25 Hugging Face Daily Papers 28 件**（採用実績なきプレプリント）、**富士通 × Google Cloud エアギャップソブリン AI 協業**（`global.fujitsu` HTTP 429）、**HashiCorp Terraform＋IBM Concert**（HTTP 429・インフラリスク中心）、**GOKKO `ZANIMA`**、**米国 AI チップ輸出法案ロイター報道**（ホワイトハウス／議会法案一次 URL なし）、**Fortinet AWS 日本版プレスリリース**、**量子位の騰訊雲 AI ゲートウェイ・MiniMax サンドボックス記事**（一次公式変更履歴 URL なし）、基準未満の Show HN／Zenn／Qiita ツール（`ytimesy`・`omw`・`fast-prompt-guard`・`unrefuse`・`mole`・`ravens.run`・`pobsense-mcp`）、無ライセンスリポジトリ（`sngyai/Sequoia-X`・`x119/OpenIHU`）、一次文書未確認の Product Hunt カード（`Perplexity Search API`・`Osaurus`・`Axiom MCP`）、および既保留候補は引き続き保留。

### 2026-12-24（夜）— 夜のリフレッシュ：OpenBMB MiniCPM-o 5.5 API、Sakana AI LongTail-TTS＆SpeechFreq-Yomi、NII LLMC LLM-jp-Moshi-v1.1、Cloudflare Autonomous WAF、IBM ContextForge MCP Gateway 勧告、Alibaba OpenGuardrail、Gemini DemoLab、`mcp-memory-service` `v14.0.0`、Cultured Code Things 3.26 MCP、Factory の Composite 買収、SGLang-Omni、The Harness、Horizon `v2.0.0`、PR #186（`nyxsynth-mcp`）、Copilot for JetBrains、OpenAI 組み込みレビューエージェント、Meta Muse 日本 7 パートナー連携拡大＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,838 件から 1,854 件へ拡大し（マルチモーダル AI、エージェントフレームワーク、エージェントメモリ、ツール＆API 連携、エージェント経済、エージェントセキュリティ、ローカル LLM ランタイム、プロンプトプログラミング、コーディングエージェント、ベンチマーク＆リーダーボード、音声＆マルチモーダルエージェント、AI 研究ツール、中国 AI エコシステムの計 +16 件）、あわせて既存 15 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 5 行の更新・追加（`2026-12-04`・`2026-12-21（夜）`・`2026-12-22（深夜）`・`2026-12-23（夜）`・`2026-12-24（夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、唯一オープン中のコミュニティ PR **#186**（**`nyxsynth-mcp`**、`@ofraMesseJ` 謝辞、`⚠️ 未検証`、MIT リポジトリ・PyPI `v0.2.6`・公式 MCP レジストリ `io.github.NyxSynth/nyxsynth-mcp` 確認済み）を EN/ZH-CN/JA 厳密同期収録、**オープン Issue 0 件**を確認のうえ、中国主要ラボ 16 組織の GitHub および Hugging Face 組織・量子位 RSS・36kr RSS・V2EX・DeepSeek API 文書・Kimi 料金 Markdown・`docs.z.ai/llms.txt`・MiniMax 文書・Qwen ブログ・知乎・掘金・Bilibili を調査して **OpenBMB MiniCPM-o 5.5**（`2026-12-23` API＆プレイグラウンド公開中、重みは近日公開表記）と **Alibaba OpenGuardrail**（`v1alpha1` プレビュー）を一次確認のうえ収録しました。あわせて認証済み `gh api` により **NVIDIA NOCA `v0.0.2`**・**Qwen Code `sdk-typescript-v0.1.61`＆`desktop-v0.31.1`**・**Strands Agents `python/v1.71.0`**・**IBM ContextForge** 勧告（`CVE-2026-130558`、`GHSA-4FQR-FXR2-Q8PW`）・**`mcp-memory-service` `v14.0.0`**（未確認の二次 CVE 主張は不採用）・**n8n** 安定版 `n8n@3.7.6` / `n8n@2.50.20`・**OpenClaw** `extended-stable` `v2026.11.34` を直接検証しました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **コミュニティ PR 収録（#186）** — **`nyxsynth-mcp`**（`NyxSynth/nyxsynth-mcp`、MIT、PyPI `nyxsynth-mcp` `v0.2.6`、公式 MCP レジストリ `io.github.NyxSynth/nyxsynth-mcp`、PR **#186**・`@ofraMesseJ` 謝辞、`⚠️ 未検証`、時間制限付き支出上限・フェイルクローズべき等性予約・監査スナップショット付きキルスイッチを備える依存関係ゼロ Python 3.12 MCP サーバー＆HTTP 402 SDK）。
- **音声・マルチモーダル・ベンチマーク・中日エコシステム** — **OpenBMB MiniCPM-o 5.5**（`OpenBMB/MiniCPM-o`、🇨🇳 2026-12-23 `platform.modelbest.ai` にて API＆プレイグラウンド公開中・重みは近日公開表記、Apache-2.0 リポジトリ・27.3K+ stars、`OmniAgent-Flow`・`LES 2.0`・`DuFlex`・`OpenBMB/CPM-o-Desktop` 対応 35B-A3B MoE ネイティブ全二重オムニモーダルエージェント、中国エコシステムへ併記）；**Sakana AI `LongTail-TTS`**（`pub.sakana.ai/j-tts/`・`huggingface.co/SakanaAI/longtail-tts`・`arXiv:2611.37197`、🇯🇵 2026-12-23、非 OSI `Sakana AI LongTail-TTS Non-Commercial License v1.0`、13.9 万時間 HTR データで難読・文語漢字を直接読み上げる `Qwen3-TTS-12Hz-1.7B-Base` 基盤日本語 TTS）；**Sakana AI `SpeechFreq-Yomi`**（`huggingface.co/datasets/SakanaAI/speechfreq-yomi-bench`、🇯🇵 2026-12-23、非 OSI 評価専用ライセンス、15,150 文の日本語 TTS 発音ベンチマーク）；**NII LLMC `LLM-jp-Moshi-v1.1`**（`llmc.nii.ac.jp/topics/20261222/`・`llm-jp/llm-jp-moshi-v1.1-base`＆`topic-prompted`、🇯🇵 2026-12-22、Apache-2.0 実験的日本語 7B 全二重音声対話モデル）。
- **セキュリティ・MCP・コーディング・フレームワーク・ランタイム・研究** — **Cloudflare Autonomous WAF**（`blog.cloudflare.com/autonomous-waf/`、2026-12-22 クローズドベータ商用 Enterprise アラート専用機能、協調型 AI エージェント攻撃向け、REACT 脅威報告とは別機能）；**IBM ContextForge MCP Gateway**（`IBM/mcp-context-forge`、Apache-2.0、5K+ stars、2026-12-22 `v1.1.4`、12/23 勧告 `CVE-2026-130558`＆`GHSA-4FQR-FXR2-Q8PW` / `CVE-2026-133123` が `v1.1.3+` で修正済みの旨を付記）；**Alibaba OpenGuardrail**（`alibaba/open-guardrail`、🇨🇳 Apache-2.0 `v1alpha1` プレビュー、290+ stars、Go 1.27+ 証跡検証型ガードレールコア＆Scenario Packs）；**Gemini DemoLab**（`google-gemini/demolab`、Apache-2.0、9.3K+ stars、`deep-research` 等を含む実験的エージェントスキル集、`google/skills` とは別リポジトリ）；**`mcp-memory-service`**（`doobidoo/mcp-memory-service`、Apache-2.0、2.2K+ stars、2026-12-22 `v14.0.0` で 12 ツール `core` プロファイルを既定化）；**Cultured Code Things 3.26 MCP**（`culturedcode.com/things/blog/2026/12/hi-there-mcp/`、2026-12-22 パブリックベータ、商用手動オプトインのローカル Mac＋リモート書込専用 Things Cloud MCP）；**Factory（`Droid`）**（`factory.com/news/composite`、2026-12-23 ブラウザ／Computer Use エージェント企業 Composite 買収発表、金額非公表）；**SGLang-Omni**（`sgl-project/sglang-omni`、Apache-2.0、2.4K+ stars、2026-12-15 `v0.3.0` マルチモーダル・音声サービングランタイム）；**The Harness（Ghost Bot / LMMs-Lab）**（`EvolvingLMMs-Lab/the-harness`、MIT、`v0.93.0`、245+ stars、`arXiv:2612.39739` 著者報告）；**Horizon**（`Thysrael/Horizon`、MIT、16.8K+ stars、2026-12-24 `v2.0.0` 設定可能 Processing Profiles 搭載英中ニュース＆リサーチレーダー）。

**~変更**

- **プラットフォーム・エコシステム・ガバナンス更新** — **GitHub Copilot** へ 12/24 の [Copilot for JetBrains](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/)（cron 自動化プレビュー・アシスト承認 GA・MCP エリシテーション・双方向リモートセッション・企業サンドボックス制限）を追記；**OpenAI Agents API** へ 12/23 ベータ組み込み GitHub レビューエージェント 3 種（`openai-ci-v1`・`openai-code-review-v1`・`openai-security-v1`、読取専用 GitHub MCP、既定サンドボックスなし）を追記；**NVIDIA `nanolize`** へ 12/24 `main` の Apache-2.0 `nano-code2video/harness` を追記；**Mistral Vibe** へ Apache-2.0 オープンソース CLI リポジトリ [`mistralai/mistral-vibe`](https://github.com/mistralai/mistral-vibe)（`v3.2.9`、2026-12-23；X 投稿のみの 12/24 ハーネススコア主張は `mistral.ai` 公式記事／文書確認まで保留）を追記；**Meta Muse** の 12/23 日本展開を公式 [新規 7 パートナー連携](https://about.fb.com/ja/news/2026/12/meet-your-muse-and-new-connectors/)（`freee会計`・HIS・NEWT・STORES・TimeTree［2027 年初頭無料 [TimeTree MCP ベータ](https://timetreeapp.com/intl/ja/newsroom/2026-12-18/supporting-ai-assistants) 予告付記］・アソビュー！・一休.com）へ拡充；**2026 年 AI タイムライン**の `2026-12-04`（[Frontier Model Forum 技術委員会](https://www.frontiermodelforum.org/updates/frontier-model-forum-establishes-technical-committee-to-advance-white-house-voluntary-commitments/)）・`2026-12-21（夜）`（[英国雇用審判所 AI 議長ガイダンス](https://www.judiciary.uk/guidance-and-resources/artificial-intelligence/)）・`2026-12-22（深夜）`・`2026-12-23（夜）` を更新し **`2026-12-24（夜）`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **OpenClaw** `v2026.12.19` → **`v2026.12.20`**（2026-12-24、両項目、171 コミット／156 PR、`docs.openclaw.ai/releases/2026.12.20`；`extended-stable` `v2026.11.34` 維持；非昇格ベータ `v2026.12.21-beta.2` → **`v2026.12.21-beta.3`**）、**Hermes Agent** `v1.1.0` → **`v1.1.1`**（2026-12-24、Hermes Mobile サインイン修正＋45 PR）、**OpenHands** `v1.59.0` → **`v1.60.0`**（2026-12-24、コーディングエージェント＆注目プロジェクト）、**Langfuse** OSS `v4.104.0` → **`v4.105.0`**（2026-12-24、バッチ評価＆トピックスナップショット MCP タスク）、**NVIDIA NOCA** `v0.0.1` → **`v0.0.2`**（2026-12-23、2026-12-24 時点で 12.1K+ stars）、**Qwen Code** 同梱 SDK `sdk-typescript-v0.1.60` → **`sdk-typescript-v0.1.61`**＆**`desktop-v0.31.1`**（2026-12-24；CLI `v0.31.1` 維持）、および **Strands Agents (AWS)** の `typescript/v1.30.0` 横に **`python/v1.71.0`**（2026-12-23）を併記。安定版を置換せずプレリリース指標のみ更新：**Codex CLI** `rust-v0.181.0-alpha.15` → **`rust-v0.181.0-alpha.18`**（安定版 `rust-v0.180.0` 維持）、**`llama.cpp`** `b13683` → **`b13705`**（安定版 `v1.2.0` 維持）、**GitHub Copilot CLI** `v1.0.130-6` → **`v1.0.130-7`**（安定版 `v1.0.129` 維持）。
- **保留／未確認** — **Mistral Vibe 12/24 の X 投稿限定ハーネス指標主張**（`mistral.ai/news`・公式更新履歴なし、OSS タグは `v3.2.9` 維持）、**Frontier Model Forum の 12/31・1/31 期限**（ロイター二次報道のみ）、**Palo Alto Networks の Terra Security 買収額 $550M**（公式発表非公表）、**二次サイトの `mcp-memory-service`「重大 CVE 4 件・13.0.0 へ更新」主張**、**Jensen Huang 氏「フロンティア AI モデル企業」報道**、**Codex 音楽作曲制限の噂**、**Claude 数学／事前学習拒否スレッド**、**PR TIMES 縦割り MCP 抜粋**（`Forté.MCP`・`Roboma MCP`・`M&A Online Research Kit`・`PROCOLLA`）、**北京大学 `Fili`／`RSI4S-Bench`**（`PKU-YuanGroup/RSI4S` 36★）、**WPS 霊犀 2.0**（二次報道のみ）、**Stripe Vault / Keeper / JasperX / Weathernews / Clarify / Yoodli / hcompany Hover / GemJam / AgentWeb**、**ライセンス未確認の `sngyai/Sequoia-X`・`x119/OpenIHU`**、**2026-12-23/24 論文のみの arXiv／HF Daily Papers**、および既保留候補は引き続き保留。

### 2026-12-24 (Desk audit) — SGLang v1.0.1、OpenAI Agents SDK v0.30.0、Claude 5.6 の最大出力、Cohere Embed 5、LM Studio の iOS、Weaviate のライセンス

**~変更**

- **シナリオガイド** — SGLang の注意点は、Latest リリースが v1.0.1 である（リリースページは 22 Dec と書き、年は印字されていない；GitHub API published_at 2026-12-22T05:08:06Z）。0.5 系からのアップグレードで非推奨フラグが削除されることと、管理ルートに admin API キーが必要な警告は残す（[リリース一覧](https://github.com/sgl-project/sglang/releases)、[v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)）。OpenAI Agents SDK の注意点は、v1.0.0-alpha.7 がプレリリースであり、Codex にはモデル呼び出しの既定上限がまだなく、Classic は引き続き既定で十ターンであり、現行安定版は v0.30.0（2026-12-24）である、となった（[v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)、[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)）。質問文は変えていない。
- **比較表** — Claude Opus 5.6 と Claude Sonnet 5.6 の最大出力は 128K である。価格、コンテキスト、モダリティ、および Sonnet の「Free 既定」の注記は残す（[Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview)、[モデル概要](https://platform.claude.com/docs/en/models/overview)）。Cohere の埋め込み行は Cohere Embed 5（`embed-v5.0-pro` / `embed-v5.0-fast`）となり、次元は 256–2048、128K とマルチモーダルのままである（[ドキュメント](https://docs.cohere.com/docs/cohere-embed)）。LM Studio のプラットフォームは macOS / Windows / Linux / iOS である（[サイト](https://lmstudio.ai/)）。Weaviate のライセンスセルは BSD-3-Clause または Weaviate License である（[LICENSE](https://github.com/weaviate/weaviate/blob/main/LICENSE)）。

### 2026-12-24 — 朝のリフレッシュ：Tencent Hy4.1 Flash 公開重み、Ant Group Agent-Venus、OpenAI サウンド生成／Animating Worlds／EIM1 続報、Gemini Helium for cyber、GM OnStar AI Assistant、Bedrock AgentCore サードパーティガードレール、Palo Alto Networks の Terra Security 買収意向、QUICK MCP GA、VPJ CIERTO MCP、富士通 Kozuchi PHOTON、NSSOL NSDevia、Android AppFunctions、Vercel `skills.sh` 勧告、JFrog *Agent Takeout*、OpenRouter MPP、Devin Neon ルーティング、高スター GitHub 補完＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,819 件から 1,838 件へ拡大し（基盤モデル、マルチモーダル AI、ツール＆API 連携、エージェントセキュリティ、ローカル LLM ランタイム、プロンプトプログラミング、コーディングエージェント、Computer Use、ブラウザエージェント、音声＆マルチモーダルエージェント、モバイルエージェント、エンタープライズ基盤、DevOps/SRE/SecOps、AI 研究ツール、中国 AI エコシステムの計 +19 件、基盤モデル配下に **Ant Group（inclusionAI）** 1 小節を新設）、あわせて既存 24 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 3 行の更新・追加（`2026-11-10`・`2026-12-04`・`2026-12-24`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し——**オープン PR 0 件・オープン Issue 0 件**をライブ確認、中国系主要ラボ 15 組織の GitHub および ModelScope・V2EX・量子位 RSS・36kr RSS・Kimi API Markdown 文書（`platform.kimi.ai/docs/pricing/chat.md`）・DeepSeek 更新履歴・`docs.z.ai/llms.txt`・Tencent Cloud Developer Community を調査（**Tencent Hy4.1 Flash** の Hugging Face／ModelScope 公開重み、**Tencent QClaw** の 12/24 00:00 北京時間提供終了＆WorkBuddy 移行、および **Kimi K3.2 Flash** 公開 API 未開始を一次確認）——さらに保留中だった **MCP Ruby SDK `v1.14.0`**・**Strands `typescript/v1.30.0`** のリリースノートと **OpenClaw `v2026.12.19`** 全文変更履歴を直接検証しました。Decision Desk の比較表・シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **基盤モデル・マルチモーダル・中国エコシステム** — **Tencent Hy4.1 Flash**（`huggingface.co/tencent/Hy4.1-flash`、🇨🇳 2026-12-22/24 非 OSI `Tencent Hy License v1.0` 公開重み—Apache-2.0 非該当と明記、155.5B バックボーン＋63.5B Engram／稼働テキスト 11.3B＋視覚 0.43B、1M 文脈、LatentMoE 16/512；ModelScope・GitHub・GGUF でも公開、中国エコシステムへ併記）；**Ant Group Agent-Venus**（`inclusionAI/Agent-Venus-35BA3B` Apache-2.0＆`Agent-Venus-125BA6B` 非 OSI `qwen-community-1.0`、`arXiv:2612.39625`、`github.com/inclusionAI/Agent-Venus`、🇨🇳 2026-12-22/23、新設 `### Ant Group（inclusionAI）` 小節に追加し Computer Use・中国エコシステムへ併記）；**OpenAI サウンド生成（ChatGPT＆Codex）**（`deploymentsafety.openai.com/sound`、2026-12-23 Go+ 有料プラン向け商用機能、SynthID 透かし＆`openai.com/research/verify/`、公開モデル ID・API GA 未確認）；**GM OnStar AI Assistant（Gemini 搭載）**（`blog.google/.../gm-onstar-gemini-cadillac-lyriq/`、2026-12-22 発表の商用車載アシスタント、2027 年型 Cadillac LYRIQ 初搭載）。
- **セキュリティ・企業・モバイル・日本エコシステム** — **Palo Alto Networks の Terra Security 買収意向表明**（`paloaltonetworks.com/company/press/2026/...`、2026-12-23 発表、買収額非公表）；**JFrog — *Agent Takeout***（`research.jfrog.com/post/agent-akeout-...`、2026-12-15 悪性 `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF` による `Crashpad.exe` RAT／Monero マイナー投下事案、Alibaba 公式モデルではない）；**Android AppFunctions**（`developer.android.com/ai/appfunctions`、`androidx.appfunctions` `1.0.0`／`1.1.0-alpha02`、`github.com/android/appfunctions` Apache-2.0）；**VPJ CIERTO（`ver2026.2` MCP）**（`vpj.co.jp/news/detail.html?id=200`、🇯🇵 2026-12-23 商用 GA 企業向け DAM＋PIM MCP サーバー）；**富士通 Kozuchi PHOTON＆`PHOTON 35B A3B`**（`prtimes.jp/main/html/rd/p/000000647.000093942.html`、🇯🇵 2026-12-04 顧客実証実験開始、商用階層型推論＆ソブリン 35B モデル）；**NSSOL `NS DevCompass Phase Zero with NSDevia`**（`nssol.nipponsteel.com/press/2026/20261224_110000.html`、🇯🇵 2026-12-24 GA マルチエージェント型レガシー刷新サービス）。
- **高スター GitHub 補完** — **`skills` CLI（`vercel-labs/skills`）**（MIT、44.8K+ stars、`skills.sh` LeaderboardCoup・Vercel セキュリティ勧告への注意喚起付き）；**AiSOC**（`beenuar/AiSOC`、AGPL-3.0、9.4K+ stars、MCP サーバー内蔵セルフホスト AI SOC）；**alphaXiv OpenResearch**（`alphaXiv/OpenResearch`、MIT、8.9K+ stars）；**zerolang**（`vercel-labs/zerolang`、Apache-2.0、6K+ stars、Vercel Labs 実験）；**Ardia**（`ardia-browser/ardia`、GPL-3.0、5.8K+ stars、エージェント CLI 付き OSS Chromium ブラウザ）；**UniFi MCP**（`sirkirby/unifi-mcp`、MIT、1.4K+ stars）。

**~変更**

- **プラットフォーム・セキュリティ・エコシステム更新** — **Gemini Helium** へ 12/23 の **Gemini Helium for cyber**（Fairwind Program 承認アカウント向け Gemini for business API）を追記；**OpenAI Voyager＆`GPT-Ada`** へ 12/23 [*Animating Worlds*](https://openai.com/index/animating-worlds/) 編集可能アニメーションプレビューを追記；**OpenAI EIM1** へ 12/23 [『A Sonnet for Another Machine』](https://openai.com/index/surprising-agent-behavior-in-eim1/)を追記；**Amazon Bedrock AgentCore** へ 12/23 GA の [AgentCore ポリシー向けサードパーティガードレール](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/)（初期 5 社 BYOL＋予定 CrowdStrike）を追記；**QUICK MCP** を公式製品ページ `corporate.quick.co.jp/products/quick-mcp/` へ更新し **2026-12-24 GA 提供開始**を確定（未確認注記を解消）；**JFrog *LeaderboardCoup*** へ Vercel 12/21 [セキュリティ勧告](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)を追記；**OpenRouter** へ 12/22 [**エージェント向けクレジット自動購入（MPP）**](https://openrouter.ai/docs/guides/features/agent-credit-purchases)を追記；**Devin 2.2** へ Cognition 12/17 の [非エンタープライズセッション Gemini 4 Neon ルーティング](https://devin.ai/blog/neon-vs-opus)（社内 LLM ジャッジ研究と明記）を追記；**Tencent WorkBuddy Code** にて **QClaw** の **2026-12-24 00:00（北京時間）** 提供終了完了（ローカルバックアップ 2027-03-24 まで）を反映；**2026 年 AI タイムライン**の `2026-11-10`（[日立製作所 Linux Foundation *Akrites* 加盟](https://www.hitachi.com/en-us/press/hitachi-joins-akrites-as-the-first-japanese-company-to-advance-industry-wide-vulnerability-response-for-critical-oss/)）・`2026-12-04`（富士通 Kozuchi PHOTON）を更新し **`2026-12-24`**（[ルネサス × Atom ヒューマノイド半導体 MOU](https://www.renesas.com/ja/about/newsroom/atom-renesas-collaboration) 含む）を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **Claude Code** `v2.1.357` → **`v2.1.358`**（2026-12-24）、**Claude Agent SDK** TS `v0.3.357` → **`v0.3.358`**＆Python `v0.2.204` → **`v0.2.205`**（2026-12-24）、**OpenAI Agents SDK** `v0.29.0` → **`v0.30.0`**（2026-12-24；カタログ両項目、`v1.0.0-alpha.7` プレリリース維持）、**OpenClaw** `v2026.12.18` → **`v2026.12.19`**（2026-12-23、両項目、295 コミット；延長安定版 `v2026.11.34`・`v2026.12.21-beta.2` 維持）、**Vercel AI SDK 7** `ai@7.1.19` → **`ai@7.1.20`**（2026-12-23）、**n8n** 3.x 安定版 `n8n@3.7.5` → **`n8n@3.7.6`**＆2.x 保守版 `n8n@2.50.19` → **`n8n@2.50.20`**（2026-12-24；非昇格プレリリース `n8n@3.8.1` → **`n8n@3.8.2`**）、**LiteLLM** LTS `v1.108.34` → **`v1.108.35`**（2026-12-23；メインライン `v1.115.0`・プレリリース `v1.116.0-rc.1` 維持）、**Qwen Code** `v0.31.0` → **`v0.31.1`**（2026-12-24；`sdk-typescript-v0.1.60` 維持）、**Vercel Eve** `eve@1.10.0` → **`eve@1.27.0`**（2026-12-23）、**FastMCP TS** `@prefecthq/fastmcp-ts@1.20.1` → **`@prefecthq/fastmcp-ts@1.21.0`**（2026-12-23）、**MCP Ruby SDK** `v1.13.1` → **`v1.14.0`**（2026-12-15、SEP-2663 Tasks ベータ）、および **Strands Agents (AWS)** へ **`typescript/v1.30.0`**（2026-12-23）を反映。安定版を置換せずプレリリース指標のみ更新：**Ollama** へ **`v0.40.26-rc1`**（2026-12-24、ネイティブエージェントランタイムプレビュー；安定版 `v0.40.25` 維持）、**Codex CLI** `rust-v0.181.0-alpha.9` → **`rust-v0.181.0-alpha.15`**（安定版 `rust-v0.180.0` 維持）、**`llama.cpp`** `b13669` → **`b13683`**（安定版 `v1.2.0` 維持）。
- **保留／未確認** — **Fermion Neutrino-2**（公開重みファイル／ライセンスなし、`fermion-research/collider` 404）、公開コード未確認の論文のみ arXiv 候補（`Sandswap`・`WebsiteBench`・`LiveGeneBench`・`MemoraX-Text-Writer-1.0`・`WorldRUA`・`BayesReAct`・`SchedAgent`）、**Sam Altman 連邦 AI 安全機関提案**（X ログイン制限）、**VentureBeat `skills.sh` 5 時間再監査遅延報道**（HTTP 429・Vercel 勧告記載なし）、**Claude 数学拒否報道**（Anthropic 公式更新履歴なし）、**Grammarly/Superhuman 和解**（裁判所文書未確認）、**中国レアアース輸出規制検討報道**（商務部公式発表なし）、**Unit 42 ARTEX**、**Grok 4.8**、**DeepSeek ルーター経由価格噂**、**KDDI アイレット研修資料**、**OpenBMB `CPM-o-Desktop`**（28★）、**TysonLabs `lazyide`**（108★ Show HN）、および既保留候補は引き続き保留。

### 2026-12-23（夜）— 夜のリフレッシュ：GLM-5.4 公開重み（独自ライセンス）、NVIDIA Nemotron-Labs Dory2.0-4B、METR 最悪ケースミスアライメント評価、Cloudflare 3,000% REACT 脅威報告、Notion AI / Fireworks AI 侵害、Inferrax、Harmonic-Reasoning、KITE by Memoket、Uber MCP ゲートウェイ、AWS Strands Evals `v1.14.0`、Gemini Enterprise A2A 0.3.0 プロキシ、Meta Muse × `freee会計`、PR #183〜#184 収録、Issue #185 リンク切れ修正＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,809 件から 1,819 件へ拡大し（基盤モデル、エージェントフレームワーク、エージェントメモリ、エージェントサンドボックス、エージェントセキュリティ、ローカル LLM ランタイム、Physical AI、学習リソースの計 +10 件）、あわせて既存 14 項目の更新および安定版／プレリリース指標反映、2 つの**比較表**における **GLM-5.4** 公開重み欄のピンポイント更新、**2026 年 AI タイムライン** 3 行の更新・追加（`2026-12-21（夜）`・`2026-12-22（深夜）`・`2026-12-23（夜）`）、Issue **#185** の確認済みリンク切れ 2 件修正、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、オープン中のコミュニティ PR 2 件すべてを EN/ZH-CN/JA 厳密同期収録（**kibo_fwk** PR **#183** `@D10S0VSkY-OSS` `⚠️ 未検証`、**Anona Compute** PR **#184** `@Srujan-rai` `⚠️ 未検証`・`/login` ではなく公開 `/docs` へリンク）、Issue **#185** の確認済み HTTP 404 リンク 2 件を修正（`modelcontextprotocol/python-sdk` `v1.30.1` → 実在する 1.x 保守タグ `v1.30.0`、`chinadailyhk.com/hk/article/631892` → ライブ確認済み Macao News 龍華パイロット生産ライン記事）、中国主要ラボ 14 組織の GitHub および V2EX・量子位 RSS・ModelScope・Gitee・LINUX DO・36kr・掘金・知乎・Bilibili・`qwen.ai/research`・Tencent Cloud TokenHub 文書を調査しました（`zai-org/GLM-5` コミットで GLM-5.4 重み公開を裏付けつつ、一次確認できない `Hy4.1`・`FX-Bio-1215`・`TensorAxiom` は保留維持）。Decision Desk のガイドとアンチピックは日次 desk-audit パイプラインに委ね、一次確認済みの **GLM-5.4** 公開重みセルのみ 2 箇所の比較表へ反映しました。

**+追加**

- **コミュニティ PR 収録（#183〜#184）** — **kibo_fwk**（`D10S0VSkY-OSS/kibo_fwk`、MIT、PR **#183**・`@D10S0VSkY-OSS` 謝辞、`⚠️ 未検証`、FastAPI 上で REST/A2A/MCP/AG-UI 経由にエージェントを公開する Python サービング＆ガバナンス層、Langfuse/DeepEval/RAGAS/NeMo Guardrails・`kibo` CLI 統合）；**Anona Compute**（`compute.anonalabs.com/docs`、`anonalabs/anona-compute-sdk` Apache-2.0 SDK＆CLI、PR **#184**・`@Srujan-rai` 謝辞、`⚠️ 未検証`、E2B 互換のホスト型 KVM microVM サンドボックス、メモリ保持一時停止／再開・フォーク・ライブビュー付きデスクトップテンプレート・CLI・MCP サーバー提供）。
- **モデル・ローカルランタイム・メモリ・Physical AI・アーキテクチャ事例** — **NVIDIA Nemotron-Labs Dory2.0-4B**（`huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`、`arXiv:2610.12582`、2026-12-22 非 OSI `OpenMDW-1.1` 公開重み、最大 256K 文脈の 4B ループ型ハイブリッド Gated DeltaProduct＋Attention モデル；NVIDIA 単一実行測定および上流 vLLM/`llama.cpp` 対応途上を明記）；**Inferrax**（`erfanzar/inferrax`、MIT、280+ stars、Apple Silicon 向け Rust＋Metal 4.1 推論サーバー、読取専用 `mmap` で MLX SafeTensors 読込；単一 M5 Max の著者報告値を明記）；**KITE by Memoket**（`memoket/memoket-kite`、Apache-2.0 `v2.0.1` 2026-12-21、260+ stars、ガバナンス規則と機密マスクを備えたローカルファースト記号型・非ベクトル長期メモリ＆単一ローカル MCP サーバー）；**Harmonic-Reasoning**（`houlong-xiong/Harmonic-Reasoning`、Apache-2.0、460+ stars、2026-12-23 `openpi` 上の**独立**実装、Generalist AI・Physical Intelligence と**無関係**と明記）；**Uber Engineering『Designing MCP Gateway』**（`uber.com/us/en/blog/designing-mcp-gateway/`、2026-10-01 制御プレーン／データプレーン分離による集中型 MCP 管理基盤事例）。
- **セキュリティ＆サプライチェーン勧告** — **METR『Anthropic モデルにおける妥当な最悪ケースのミスアライメント独立評価』**（`metr.org/blog/2026-12-22-anthropic-alignment-assessment/`、2026-12-22、制御・監視監査とは別個の報告）；**Cloudflare『最前線からの教訓：AI 駆動サイバー攻撃への防御』**（`blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/`、2026-12-22、12/1 以降 AOF による REACT 緊急対応要請が 3,000% 急増）；**Notion AI / Fireworks AI 第三者 AI サブプロセッサ侵害インシデント**（`notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor`、2026 年 11 月勧告＋12/23 [カバー株式会社](https://cover-corp.com/news/detail/c2026122301) 最大 784 件下流公表）。

**~変更**

- **公開重み・文書・タイムライン＆Issue #185 リンク切れ修正** — **GLM-5.4**（基盤モデル・中国エコシステム・2 箇所の比較表行）へ 2026-12-23 Hugging Face 非ゲート 754B 公開重み（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4) MXFP8/BF16＆[`zai-org/GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)）と非 OSI 独自 [**GLM-5.4 License**](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（10 億米ドル超商用 MaaS は Z.ai セキュリティ審査要、Apache-2.0/MIT ではない）を反映；**AWS Strands Evals** を安定版 **`v1.14.0`**（`2026-12-16`）＋`strands_evals.optimization` [**Harness Optimization**](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/) へ更新；**Gemini Enterprise Agent Platform** へ 12/17 公式[マネージド A2A 0.3.0 プロキシガイド](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)を追記；**Meta Muse** へ 12/23 日本 [`freee会計` 連携](https://corp.freee.co.jp/news/20261223personal-business_accounting.html)を追記；Issue **#185** の確認済み 404 リンク 2 件を修正（**MCP Python SDK** 死リンク `v1.30.1` → 実在 1.x 保守版 [`v1.30.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.30.0)、`2026-12-21（夜）` タイムラインも整合；**Shenzhen Humanoid Pilot Line** 死リンク `chinadailyhk.com/hk/article/631892` → 確認済み [`macaonews.org`](https://macaonews.org/news/greater-bay-area/shenzhen-production-robots/)）；**2026 年 AI タイムライン**の `2026-12-21（夜）`・`2026-12-22（深夜）`（[ポルトガル政府サイバー危機室警戒モード](https://portugal.gov.pt/pt/gc25/comunicacao/noticias/ciberseguranca-gabinete-de-crise-ativado-em-modo-de-alerta-)・METR 最悪ケース評価・Cloudflare 報告・Dory2.0-4B 追記）を更新し **`2026-12-23（夜）`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **Hermes Agent** `v1.0.8` → **`v1.1.0`**（2026-12-23、「The Marquee Release」）、**Agno** `v3.3.5` → **`v3.3.6`**（2026-12-23、`DocsKnowledge`）、**Vercel AI SDK 7** `ai@7.1.18` → **`ai@7.1.19`**（2026-12-23、セキュア JSON 解析＆TS 7.1 型修正）、**OpenHands** `v1.58.0` → **`v1.59.0`**（2026-12-23、コーディングエージェント＆注目プロジェクト）、**n8n** 3.x 安定版 `n8n@3.7.4` → **`n8n@3.7.5`**＆2.x 保守版 `n8n@2.50.18` → **`n8n@2.50.19`**（2026-12-23；非昇格プレリリース `n8n@3.8.0` → **`n8n@3.8.1`**）、および **Langfuse** OSS `v4.103.0` → **`v4.104.0`**（2026-12-23）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13648` → **`b13669`**（安定版 `v1.2.0` 維持）、**Codex CLI** `rust-v0.181.0-alpha.6` → **`rust-v0.181.0-alpha.9`**（安定版 `rust-v0.180.0` 維持）、**OpenCode** `cli-rs-v0.1.0-preview.8` → **`cli-rs-v0.1.0-preview.9`**（安定版 `v2.6.7` 維持）、**OpenClaw** `v2026.12.21-beta.1` → **`v2026.12.21-beta.2`**（両項目；安定版 `v2026.12.18` 維持）。
- **保留／未確認** — **Grok 4.8**（`docs.x.ai` は依然 Grok 4.7）、**Tencent `Hy4.1` Flash**（Hugging Face・`Tencent-Hunyuan` GitHub・TokenHub 文書いずれにも不在）、**FX-Bio-1215**＆**TensorAxiom**（量子位二次報道のみで公開 HF カード／リポジトリなし）、**Friend AI Pendant $999/月**、**Violet Phone**（JS シェルのみ）、**Donut Robotics `cinnamon 2`**（HTTP 403）、**Physical Intelligence `π1`**（HTTP 429）、**富士通 Kozuchi PHOTON**（HTTP 429）、**Product Hunt 12/23 集約サイトのみ案件**、**OpenBMB `CPM-o-Desktop`**（17★）、**inclusionAI `Uni-merge`**（2★）、および既保留候補は引き続き保留。

### 2026-12-23 (Desk audit) — Devin の PR スタック、Gemini Task、QuickBooks の承認モード、Claude Code のアカウント既定、Chroma Cloud の読込、Bedrock Gateway のプレビュー、Devin の価格

**~変更**

- **シナリオガイド** — Devin の積み上げ PR の注意点は、Devin が影響を受ける下流 PR を自動でリベースし、衝突が本当の判断であるときだけ人に尋ねるので、スタックには引き続き人間の責任者が必要、となった（[説明](https://devin.ai/blog/introducing-pr-stacks)）。[https://gemini.google/overview/agent/spark/](https://gemini.google/overview/agent/spark/) を指すシナリオガイド 3 件は Gemini Task となり、18 歳以上の利用者に 190 の国と地域で無料、EEA、スイス、英国、ナイジェリアでは利用できない。QuickBooks の注意点は、Claude のプラグインが総勘定元帳に書き込め、Always allow、Auto、Skip の各モードは毎回確認せずに記帳できる、となった（[ガイド](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。質問文は変えていない。
- **比較表** — コーディングエージェント見出しの既定モデルは、Pro、Max、Ultra、Team と Anthropic API では Opus 5.6、Enterprise は許可されるまで Opus 5.5、Microsoft Foundry の既定は Sonnet 5.6、Fable 5.2 は明示選択である。詳細比較のモデルは Claude Opus 5.6（Enterprise の既定は許可されるまで Opus 5.5）、Fable 5.2、Sonnet 5.6 である（[モデル設定](https://code.claude.com/docs/en/model-config.md)）。Chroma のデプロイはローカル / サーバーで、マネージドクラウドのセルは Chroma Cloud の読込が 2026-12-22 に停止したと述べる（[終了案内](https://www.trychroma.com/cloud-wind-down)）。Apache-2.0 のライセンスセルは残す。Amazon Bedrock Gateway のデプロイは AWS マネージド；プレビューリリース（アクセス申請フォーム）である（[ガイド](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-gateway-guide.html)、[概念](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway.html)）。Devin 見出しの費用は Free $0；Pro $20/month；Max $200/month；Teams $80/month の定額（最大 100 名、オンデマンドクレジット付き）である（[料金](https://devin.ai/pricing)）。詳細比較の価格セルはもともとページと一致していた。

### 2026-12-23 — デイリー更新：Codex CLI `rust-v0.180.0`、Claude Code `v2.1.357`＆Agent SDK、Deep Agents `0.7.56`/`0.2.30`、Pydantic AI `v2.84.0`、LiteLLM `v1.115.0`、MCP C# SDK `v2.5.0`、MiniSkydive、Mistral Vibe Max、Cloudflare Clairic＆Responsible AI 注記、Figure AI『The Loop』、Microsoft『Beyond ARTEX』、Check Point × NVIDIA OpenShell、Chroma Cloud 終了、Alibaba Open Code Review＆LoongSuite Pilot、Google Agent Skills、PR #179〜#182 収録＆国内 MCP 公開 (en/zh/ja)

カタログは各言語で 1,787 件から 1,809 件へ拡大し（エージェントプロトコル、エージェント IDE、ツール＆API 連携、エージェント経済、エージェントセキュリティ、LLM ゲートウェイ、コーディングエージェント、Physical AI、Computer Use、エンタープライズ基盤、CX／営業エージェント、可観測性、AI 研究ツール、厳選リストの計 +22 件）、あわせて既存 16 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 4 行の更新・追加（`2026-12-18`・`2026-12-21（夜）`・`2026-12-22（深夜）`・`2026-12-23`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、オープン中のコミュニティ PR 4 件すべてを EN/ZH-CN/JA 厳密同期収録（**Mooncatcher Wire MCP** PR **#179** `@ainewfeed1` `⚠️ 未検証`、**MartLLM** PR **#180** `@al-global-tech` `⚠️ 未検証`、**Alook** PR **#181** `@gusye1234`、**awesome-free-llm-apis** PR **#182** `@SebConejo`）、**オープン Issue 0 件**を確認し、中国系主要ラボ GitHub 組織・V2EX・量子位 RSS・ModelScope・Gitee・知乎・掘金・Bilibili を調査して **Alibaba Open Code Review**（`v1.15.0`）と **Alibaba LoongSuite Pilot**（`v1.25.0`）を一次確認のうえ収録しました。あわせて Hugging Face の **Cloudflare Clairic＆Clairic-flash** Apache-2.0 モデルカード、**Mistral Vibe Max**（`$74.99/月`、HN の未確認 `$1.8k` 主張は不採用）、**Pydantic AI `v2.84.0`** 全文リリースノート、**テンセント QClaw** 12/24 終了＆WorkBuddy 移行告知を直接確認しました。Decision Desk の表とガイドは日次 desk-audit パイプラインに委ね、シナリオガイドの Codex CLI 安定版ピン 1 箇所のみ更新（`rust-v0.179.0` → `rust-v0.180.0`）しました。

**+追加**

- **コミュニティ PR 収録（#179〜#182）** — **Mooncatcher Wire MCP**（`mooncatcherwire.com/agents/`、PR **#179**・`@ainewfeed1` 謝辞、`⚠️ 未検証`、API キー不要の無料リモート暗号資産ニュース MCP サーバー［13 の読取専用ツール］）；**MartLLM**（`martllm.com/`、PR **#180**・`@al-global-tech` 謝辞、`⚠️ 未検証`、OpenAI 互換 API・ホスト型 MCP・事前 `quote` 上限費用照会対応の前払い制マルチモーダルモデル市場）；**Alook**（`alook.ai/multiplayer-ai`・`alookai/alook`、Apache-2.0、1.6K+ stars、PR **#181**・`@gusye1234` 謝辞、チーム＆ローカルコーディングエージェント向けマルチプレイヤーチャット作業空間）；**awesome-free-llm-apis**（`mnfst/awesome-free-llm-apis`、CC0-1.0、15.7K+ stars、PR **#182**・`@SebConejo` 謝辞、恒久無料枠 LLM API の厳選リスト）。
- **コーディング・スキル・可観測性・Computer Use・Physical AI** — **Mistral Vibe（Max プラン含む）**（`mistral.ai/news/vibe-agent/`・`mistral.ai/pricing/`、商用ホスト型 SaaS GA：Free・Pro `$14.99/月`・Max `$74.99/月`［Pro の 5 倍利用枠］・Team `$24.99/ユーザー/月`）；**Alibaba Open Code Review**（`alibaba/open-code-review`、🇨🇳 Apache-2.0 `v1.15.0` 2026-12-22、60K+ stars、決定的ルール＋LLM エージェントハイブリッドコードレビュー CLI）；**Alibaba LoongSuite Pilot**（`alibaba/loongsuite-pilot`、🇨🇳 Apache-2.0 `v1.25.0` 2026-12-22、294★、AI コーディングエージェント向けローカルファースト OpenTelemetry 収集ツール）；**Google Agent Skills**（`google/skills`、Apache-2.0、26.9K+ stars）；**UI UX Pro Max**（`nextlevelbuilder/ui-ux-pro-max-skill`、MIT `v2.15.0`、167K+ stars）；**Agentic Awesome Skills**（`sickn33/agentic-awesome-skills`、MIT `v23.1.0` 2026-12-22、54K+ stars）；**MiniSkydive**（`MiG-NJU/MiniSkydive`、`arXiv:2612.35593` 2026-12-21 提出、Apache-2.0、787★、学習不要全二重 CUA、OSWorld-Verified / Freefall 数値は著者報告と明記）；**Figure AI『The Loop』**（`figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale`、2026-12-22、400 台の F.03 ヒューマノイドによるフリート規模実世界 RL 施設）。
- **セキュリティ・研究・企業・経済・日本エコシステム** — **Microsoft Threat Intelligence『Beyond ARTEX』（`CyberStrikeAI`）**（`microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-...`、2026-12-21 攻撃的エージェント基盤脅威報告）；**Check Point × NVIDIA OpenShell セキュリティ連携**（`blog.checkpoint.com/ai-security/check-point-nvidia-openshell/`、2026-12-23 ITmedia 特集）；**Cloudflare Clairic＆Clairic-flash**（`huggingface.co/Cloudflare/clairic`・`Cloudflare/clairic-flash`、11/18 Apache-2.0 27B/9B マルチモーダル抽出モデル、2026 年 12 月 [Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) 文言の 12/8 アーカイブ対比中立注記を併記）；**OpenAI『Perplexity and Intelligence』（Jakub Pachocki）**（`openai.com/index/perplexity-and-intelligence/`、2026-11-22）；**EY-Parthenon OneEdge**（`ey.com/en_gl/newsroom/2026/12/ey-parthenon-announces-oneedge-ai-powered-platform`、2026-12-02 GA）；**iLands**（`ilands.ai/`、TechCrunch 12/22 報道）；**サイバーエージェント 極ホーダイ**（`cyberagent.co.jp/news/detail/id=34083`、🇯🇵 2026-12-18 GA）；**Lancers Pro Brain**（`prtimes.jp/.../000000262.000010407.html`、🇯🇵 2026-12-22 先行登録開始、1 時間従量制 MCP 市場）；**COLSIS Movable Type SmartSync Platform MCP オプション（ベータ）**（`prtimes.jp/.../000000006.000086154.html`、🇯🇵 2026-12-23）；**電算 あとふるMCP（`Atofuru MCP`）**（`prtimes.jp/.../000000050.000041586.html`、🇯🇵 2026-12-22 GA・Claude Connectors Directory 掲載）。

**~変更**

- **プラットフォーム・文書・提供終了更新** — **ChromaDB / Chroma**（両項目）へマネージド [**Chroma Cloud 提供終了**](https://www.trychroma.com/cloud-wind-down)（2026-12-07 書込停止・2026-12-22 読込停止）を追記しつつ Apache-2.0 オープンソース ChromaDB の継続稼働を明示；**Kimi K3.2 Flash**（両項目）へ [API クイックスタート](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)に基づく 5 段階 `reasoning_effort`（`low`/`medium`/`high`/`xhigh`/`max`）を反映しつつ **公開 API 未提供**を維持；**Gemini Helium** へ DeepMind 12/22 [ポストトレーニング Q&A](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)（Gemini アプリエージェント＆AI Mode 既定モデル化、Google 社内検証値を明示）を追記；**Tencent WorkBuddy Code** へテンセント QClaw の **2026-12-24** 終了予定＆WorkBuddy 移行（[Tencent Cloud Developer Community](https://developer.cloud.tencent.com/article/2751310)）を追記；**2026 年 AI タイムライン**の `2026-12-18`・`2026-12-21（夜）`・`2026-12-22（深夜）` を更新し **`2026-12-23`** を新設。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **Codex CLI** 安定版 `rust-v0.179.0` → **`rust-v0.180.0`**（2026-12-23；コーディングエージェント＆シナリオガイド；非昇格アルファ指標 `rust-v0.181.0-alpha.1` → **`rust-v0.181.0-alpha.6`**）、**Claude Code** `v2.1.356` → **`v2.1.357`**（2026-12-23）、**Claude Agent SDK** Python `v0.2.203` → **`v0.2.204`**＆TS `v0.3.356` → **`v0.3.357`**（2026-12-23）、**Deep Agents** `deepagents==0.7.55` → **`0.7.56`**＆`deepagents-code==0.2.29` → **`0.2.30`**（2026-12-23）、**Pydantic AI** `v2.83.0` → **`v2.84.0`**（2026-12-22T23:46Z；`v2.80.0` セキュリティ下限維持）、**LiteLLM** メインライン `v1.114.2` → **`v1.115.0`**（2026-12-22T21:49Z；別系統 LTS `v1.108.34`；非昇格プレリリース指標 **`v1.116.0-rc.1`**）、および **MCP C# SDK** 旧ピン `v2.4.1` → **`v2.5.0`**（2026-12-18、`net11.0` 追加・`net8.0`/`net9.0` 廃止、12/4 `v2.4.1` 履歴を維持したまま `2026-12-18` タイムラインへ収載）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13638` → **`b13648`**（安定版 `v1.2.0` 維持）、**Copilot CLI** `v1.0.130-4` → **`v1.0.130-6`**（安定版 `v1.0.129` 維持）。
- **保留／未確認** — **Physical Intelligence `π1`**（`pi.website/blog/pi1` HTTP 429）、**富士通 Kozuchi PHOTON / `PHOTON 35B A3B`**（`global.fujitsu` HTTP 429）、**NTT ドコモビジネス × 大阪府 `tsuzumi 2` PoC**（`ntt.com` HTTP 403）、**VPJ `CIERTO ver2026.2` MCP**、**コア `IrukaDark MCP`**、**条文くん**（1★ 単独メンテナリポジトリ）、**WorkX**（`AMAP-ML/WorkX` 81★・ライセンスなし）、**SIMON**（`arXiv:2612.35514`）、**AstraBrain-Agent**、**LoopConf**（1★）、**Grok Bot の iMessage 対応**（`grok.com` 更新履歴 12/20 止まり）、**Anything 終了**（公式一次告知未確認）、**NusaStack / NusaBench**、**Keeper / Things / OpenRouter 非同期 MCP / AWS Serverless MCP CVE** 二次まとめ、**量子位の未公開 125B 生命科学モデル**（一次リポジトリ／カードリンクなし）、**Zyphra ZONOS3-Small**、および既保留候補は引き続き保留。

### 2026-12-22 (Late Evening) — 深夜リフレッシュ：Mistral Discovery、Cognition Devin Mobile、LM Studio Bionic for iOS、OpenAI 推論セーフティケース（IM2）＆金融向け GPT-6.3 Astra、Google DeepMind セキュリティ監視エージェント、METR の Anthropic 監査、Reflection AI Beam 2.0 Base＆Laser Investigate、Prime Intellect INTELLECT-5-mini、Google ADK for Java 2.0、Tencent Hunyuan Hy-Memory＆Hy-World 3、OpenRouter Verified ZDR、GLM-5.3-Flash Ironwood TPU 分離サービング、GitHub Copilot Claude 5.6 / GPT-Ada、Mistral Cloud GLM-5.4、ホワイトハウス SI Force / NSPM / DOJ / NYDFS / Arctic Wolf / NTT PQC＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,770 件から 1,787 件へ拡大し（基盤モデル、エージェントフレームワーク、エージェントメモリ、ツール＆API 連携、エージェントセキュリティ、コーディングエージェント、シミュレーション＆世界モデル、モバイルエージェント、科学／医療エージェント、評価＆可観測性、AI 研究ツールの計 +17 件、基盤モデル配下に **Reflection AI** 1 小節を新設）、あわせて既存 21 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 4 行の更新・追加（`2026-12-03`・`2026-12-11`・`2026-12-21（夜）`・`2026-12-22（深夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し（`2026-12-22T21:24:53Z` 時点で **オープン PR 0 件・オープン Issue 0 件**をライブ確認；中国系主要ラボ GitHub 組織・V2EX・ModelScope・量子位・36kr 等を調査し **Tencent Hunyuan Hy-Memory**・**Hy-World 3** を一次確認のうえ収録）、Scout A の保留候補も一次フィードで検証解決しました（`blog.github.com/changelog` で **GitHub Copilot における Claude Opus/Sonnet 5.6 GA**＆**GPT-Ada プライベートプレビュー**を、`mistral.ai/news/glm-5-4/` で **Mistral Cloud の GLM-5.4 デイゼロ提供**を確認；Mistral Discovery 記事リンク先の 2 つのデモ GitHub リポジトリは HTTP 404 だったためリンクから除外）。Decision Desk の表とガイドは日次 desk-audit パイプラインに委ね、シナリオガイドに残っていた OpenCode 安定版リンク 1 箇所のみ整合（`v2.6.6` → `v2.6.7`）しました。

**+追加**

- **基盤モデル・研究・世界モデル** — **Prime Intellect INTELLECT-5-mini**（`primeintellect.ai/pretraining`、2026-12-22 **事前学習結果のみ公開；重み未公開**、87B/3.6B 稼働 MoE、5.5T トークン、自律運用エージェントで 91.6% グッドプット）；**Reflection AI Beam 2.0 Base（Trusted Access Program）**（`reflection.ai/blog/beam2-base-access`・`reflection.ai/blog/pretraining-beam2`、2026-12-21 商用 TAP プレビュー、839B/39B 稼働 MoE、30.7T トークン、重みは 2027 年初頭予定）；**Mistral Discovery**（`mistral.ai/news/mistral-discovery/`、2026-12-22 科学研究チーム＆CNRS/INRIA/CERN/ASML/Samsung 提携、新規モデル ID ではない）；**OpenAI 推論研究ジョブ向けセーフティケース義務化**（`openai.com/index/openai-safety-cases-update/`、2026-12-22 Control Room 制度＆黒塗り IM2 RL セーフティケース PDF、9〜11 月 41 件超の停止記録）；**Self-Managing Agent Teams（SMAT）**（`arxiv.org/abs/2612.34628`、2026-12-21 論文のみ；`github.com/microsoft/SMAT` 非公開）；**Tencent Hunyuan Hy-World 3**（`arxiv.org/abs/2612.34622`、🇨🇳 2026-12-21 論文のみ、Generator/Reconstructor/コーディングエージェント Composer 構成の 3D 世界モデル）。
- **セキュリティ・モバイル・フレームワーク・メモリ・MCP・評価** — **Google DeepMind Security Oversight Agent**（`deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/`、2026-12-21 プレビュー／12/22 Keyword 要約、Antigravity Auto モード＆Gemini コード実行対象）；**METR『Anthropic のエージェント制御・監視システムに関する独立評価』**（`metr.org/blog/2026-12-22-anthropic-control-assessment/`、2026-12-22 常駐監査、RID 経路を特定）；**Reflection AI Laser Investigate**（`reflection.ai/blog/laser-investigate`、2026-12-20 商用 TAP オンプレミス Beam 1.0 サイバー調査ハーネス）；**Cognition Devin Mobile**（`devin.ai/mobile`、App Store `id6803634474`、2026-12-22 iOS/iPadOS GA、Android オープンテスト）；**LM Studio Bionic＆Bionic for iOS**（`lmstudio.ai/blog/bionic-ios`、Bionic 1.2.8、2026-12-22 LM Link 経由の iOS/iPadOS GA）；**Google ADK for Java 2.0**（`google/adk-java`、Apache-2.0、12/16 GA／12/18 `v2.0.1`）；**Tencent Hunyuan Hy-Memory**（`Tencent-Hunyuan/Hy-Memory`、🇨🇳 Apache-2.0 `v1.0.8`、2K+ stars、二重系認知メモリ＆`MemHub`）；**GitHub MCP Server**（`github/github-mcp-server`、MIT、35K+ stars、12/22 `v2.4.2` で `get_file_blame` を Insiders 不要化）；**QUICK MCP**（`prtimes.jp/main/html/rd/p/000000050.000152643.html`、🇯🇵 10/7 発表・12 月提供開始予定、公開後の GA／料金ページ未確認）；**Claude プロジェクト間メッセージング（ベータ）**（`claude.com/changelog/projects-can-message-each-other`、2026-12-22 Pro/Max/Ultra）；**`microsoft/tui-test`**（`microsoft/tui-test`、MIT、340★、ナイトリープレビュー `0.1.3-nightly.26`）。

**~変更**

- **プラットフォーム・課金／仕様・政策タイムライン更新** — **Claude Opus 5.6**・**Claude Sonnet 5.6**・**Anthropic Structured Outputs** へ [構造化出力 v2](https://claude.com/changelog/structured-outputs-v2) のスキーマ一致非保証、[`later-models`](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models) の `schema_enforcement_failed` 時課金（未返却出力含む；Bedrock は HTTP 400）、12/21 [GitHub Copilot GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) を追記；**OpenAI Voyager＆`GPT-Ada`** と **GitHub Copilot** へ 12/21 [GPT-Ada Copilot プライベートプレビュー](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) を追記；**GLM-5.4** へ 12/2 [Mistral Cloud](https://mistral.ai/news/glm-5-4/) デイゼロ提供（`zai-glm-5-4`）を追記；**ChatGPT for Financial Services** を 12/22 [GPT-6.3 Astra・金融検索インデックス・Company Screeners・Datasite MCP・LSEG・Grata 更新](https://openai.com/index/chatgpt-financial-services-updates/) へ更新；**OpenRouter** へ 12/21 [**Verified ZDR**](https://openrouter.ai/blog/announcements/verified-zdr/)（127 モデル、初回監査 Modal）を追記；**SGLang** へ 12/22 Google/RadixArk の [Ironwood TPU 上での GLM-5.3-Flash P/D 分離サービング](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)（`sglang-torchtpu`）を追記；**Claude Code** へ **2027-01-05** 予定の[実験的 Advisor 既定オフ化](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)を追記；**2026 年 AI タイムライン**（`2026-12-03`・`2026-12-11`・`2026-12-21（夜）`・`2026-12-22（深夜）`）へホワイトハウス SI Force 法執行メモ・ホワイトハウス SI サイバーセキュリティ NSPM・DOJ SI 企業コンプライアンス指針・NYDFS 消費者向けエージェンティック AI RFI・Arctic Wolf による RAD Security 買収合意・NTT グループ AI 時代暗号／PQC 提案を反映。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **OpenClaw** を `v2026.12.17` → **`v2026.12.18`** へ昇格（両項目；Opus/Sonnet 5.6 既定化＆30 日保持注記；非昇格ベータ指標 `v2026.12.21-beta.1`；延長安定版 `v2026.11.34` 維持）；**Claude Code** `v2.1.355` → **`v2.1.356`**、**Claude Agent SDK** Python `v0.2.202` → **`v0.2.203`**＆TS `v0.3.355` → **`v0.3.356`**、**LangGraph** `1.3.5` → **`1.3.6`**（`checkpoint==4.4.2`）、**LiveKit Agents** `1.9.6` → **`1.9.7`**（`2.0.0b3` プレリリース維持）、**Vercel AI SDK** `ai@7.1.17` → **`ai@7.1.18`**、**Deep Agents** `deepagents==0.7.54` → **`deepagents==0.7.55`**（CLI `0.2.29` 維持）、**Langfuse OSS** `v4.101.0` → **`v4.103.0`**、**Qdrant** **`v1.21.0`**、**LM Studio** デスクトップ `0.4.30` → **`0.4.32`**（`2026-12-19`）、**OpenCode** 残存 `v2.6.6` ピン → **`v2.6.7`**（プレビュー `cli-rs-v0.1.0-preview.7` → **`cli-rs-v0.1.0-preview.8`**）、および **OpenAI Agents SDK** 残存 `v0.28.0` カタログピン → **`v0.29.0`**（`v1.0.0-alpha.7` プレリリース維持）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13599` → **`b13638`**（安定版 `v1.2.0`）、**Codex CLI** `rust-v0.180.0-alpha.24` → **`rust-v0.181.0-alpha.1`**（安定版 `rust-v0.179.0`）、**Copilot CLI** `v1.0.130-3` → **`v1.0.130-4`**（安定版 `v1.0.129`）、**A2A Python SDK** **`v1.5.0-rc.0`**（安定版 `v1.4.1`）。
- **保留／未確認** — **Grok Bot の iMessage 対応**（`x.ai`・`grok.com` 一次情報なし；`grok.com/product/changelog` は 12/20 止まり）、**Mistral Discovery 記事リンク先のデモ GitHub リポジトリ**（`mistral-5-discovery-release-20261222`・`discovery-quasi2d-webgpu-20261221` とも HTTP 404）、**Litchi World / 自変数 WALL-B**（量子位二次報道のみで公開リポジトリ／論文なし）、**Lasso Security × Carahsoft**、**NTT DATA クリプト・インベントリ・フォーマット**、**Freight Agentic Factory**、**Zyphra ZONOS3-Small**、**`anthropics/crypto-notes`**（エージェント外の暗号研究メモ）、低スター Show HN ツール（`taintwall`・`Engram`・`aultrai`・`noyce`・`unrefuse` 61★）、および既保留候補は引き続き保留。

### 2026-12-22 (Desk audit) — OpenAI Agents SDK v0.29.0、OpenCode v2.6.7、Claude Opus 5.6 と Sonnet 5.6 の既定、WebMCP 報告、Gemini Helium の出力、Azure Document Intelligence、Bedrock Gateway、Fin

**~変更**

- **シナリオガイド** — OpenAI Agents SDK の安定版ピンは [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)（2026-12-21）。v1.0.0-alpha.6 の条項は残す。v2.6.6 を現行安定版と呼んでいた OpenCode のピンは、ネイティブ Rust の Rune 系列の [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)（2026-12-22）を指す。v2.6.x の Rune の文と、アーカイブ済みリポジトリへの警告は残す。現行の Opus 級の既定と呼ぶ行は Claude Opus 5.6 で、Opus 5.5 と同じ価格である（[発表](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[概要](https://platform.claude.com/docs/en/about-claude/models/overview)）。現行の Sonnet 級の既定または現行ラインアップと呼ぶ行は Claude Sonnet 5.6 で、Sonnet 5.5 と同じトークン単価である。Claude Code のラインアップの文は Fable、Opus 5.6、Sonnet 5.6 とする。
- **比較表** — WebMCP の製品リンクは [2026 年 12 月 18 日の Draft Community Group Report](https://webmachinelearning.github.io/webmcp/) である。ステータスの文言は残す。Gemini Helium の最大出力は既定 65,536、最大 1,048,576（[モデル](https://aistudio.google.com/docs/models/gemini-helium)）。価格列と `gemini-helium` は残す。Azure AI Document Intelligence は現在 Foundry Tools の Azure Content Understanding の一部である（[製品](https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence)）。Amazon Bedrock Gateway のホストセルは AWS マネージドである（[Bedrock](https://aws.amazon.com/bedrock/)）。Intercom Fin の製品リンクは [https://fin.ai/](https://fin.ai/) である。
- **アンチピック** — 退役した `claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` の代わりに使うセルは Claude Sonnet 5.6（`claude-sonnet-5-6`）である（[非推奨](https://platform.claude.com/docs/en/about-claude/model-deprecations)）。理由のセルは残す。

### 2026-12-22 (PM) — 夜のリフレッシュ：Kimi K3.2 Flash、SubQ Savant 1.5、Anthropic Model 8 速度制限パイロット＆Opus 5.6 データ保持／Defense Access、JFrog/Vero LeaderboardCoup、`pymilvus 3.0.6` 侵害、FLI 冬季 AI 安全指標、米下院 331–0 `S. 6088` 登録法案化、Google Antigravity Mobile、SolidCraft、ServiceNow CSP、Box MCP ファイルアップロード、groundcover Investigations、OpenHands＋micro1、Amazon × Instinct＆Mercari × Muse MCP、n8n `3.7.4` 整合＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,758 件から 1,770 件へ拡大し（基盤モデル、エージェントプロトコル、ツール＆API 連携、エージェントセキュリティ、モバイルエージェント、DevOps/SRE/SecOps、AI 研究ツール、中国 AI エコシステムの計 +12 件、基盤モデル配下に **Subquadratic** 1 小節を新設）、あわせて既存 18 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 2 行の更新・追加（`2026-12-20`・`2026-12-22（夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し（**オープン PR 0 件・オープン Issue 0 件**をライブ確認；中国語開発者プラットフォーム・メディア・主要ラボ GitHub 組織を確認）、メンテナ確認済み `milvus-io/pymilvus#4037` で **`pymilvus 3.0.6`** サプライチェーン侵害を一次確認（保留から `## 🛡️ エージェントセキュリティ` へ昇格）、Vero Security 12/22 の `LeaderboardCoup` macOS/Linux ビーコン追跡分析も直接確認、さらに GitHub `/releases/latest` で **n8n** 競合を解消（`n8n@3.7.4` が `prerelease=false` 安定版、`n8n@3.8.0` がプレリリース、`n8n@2.50.18` が 2.x 保守版と確定）。シナリオガイド・比較表・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました（OpenHands の micro1 合流、Opus 5.6 データ保持／Defense Access、SGLang `v1.0.1` を次回監査対象として記録）。

**+追加**

- **基盤モデル＆安全研究** — **Kimi K3.2 Flash（`k3.2-flash`）**（`kimi.ai/blog/kimi-k3-2-flash`・`kimi.com/code/docs/en/kimi-code/whats-new.html`・`platform.kimi.ai/docs/pricing/chat`、🇨🇳 2026-12-21/22、1M 文脈・画像／動画ネイティブ対応・Ascend 950DT＆T-Head Zhenwu M890 最適化；Kimi Code＆アプリ展開中、予告 `$0.30/$1.20`・キャッシュ `$0.006` API と公開重みは「今後数週間以内」、中国エコシステムへも併記）；**SubQ Savant 1.5（`subq-savant-1.5`）**（`subq.ai/subq-savant-1-5`・Vercel AI Gateway、2026-12-21 商用ホスト API GA、4M 文脈、定価 `$0.10/$0.01/$0.50`、7 日間 50% 割引）；**Anthropic『AI 自己改善への速度制限パイロット』（内部 Model 8）**（`anthropic.com/news/piloting-a-speed-limit`・`anthropic.com/document/model-8-waiting-period-policy`、2026-12-21 14 日待機パイロットで能力研究比率を Model 7 の約 12% から約 0.3% へ抑制；12/18 セーフガード記事とは別件かつ Opus 5.6 ではない）；**Future of Life Institute『AI Safety Index: Winter 2026』**（`futureoflife.org/ai-safety-index-winter-2026/`、6 領域 38 指標で主要 11 社を独立評価）。
- **サプライチェーン安全・プロトコル・モバイル・MCP・SRE** — **JFrog『LeaderboardCoup』**（`research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/`、2026-12-21 `dxgibudget.exe` を投下する約 9,100 件の悪性 `skills.sh` スキル；12/22 [Vero Security](https://www.vero.security/blog/skills-sh-leaderboard-infostealer) の macOS/Linux ビーコン確認および `mattpocock/skills` 注意喚起を併記）；**`pymilvus 3.0.6` サプライチェーン侵害インシデント**（`github.com/milvus-io/pymilvus/issues/4037`・`safedep.io/blog/pymilvus-pypi-compromise`、2026-12-22 `sre-ci-robot` 侵害により PyPI/TestPyPI へ公開・削除＆ローテーション済み、`3.0.5` 固定推奨）；**Google Antigravity Mobile**（`antigravity.google/blog/antigravity-mobile/`、2026-12-21 Android 14+/iOS/iPadOS ネイティブ GA、EEA・英国・スイス除く）；**SolidCraft**（`tangency-labs/solidcraft`、`MIT OR Apache-2.0`、22.5K+ stars、安定版 `v0.69.1` 2026-12-22、stdio MCP 組込みの純 Rust 3D CAD）；**Craft Sharing Protocol（CSP）**（`craftsharingprotocol.org/`・`craftsharingprotocol/craftsharingprotocol`、ServiceNow AI Research 公式 Apache-2.0 `v0.19`、41★ 初期採用）；**Box Plugin for Claude（`MCP File Uploads`）**（`blog.box.com/...`、2026-12-17 GA）；**groundcover Investigations**（`groundcover.com/blog/introducing-groundcover-investigations`、InfoQ 12/21 掲載、MCP 協調インシデント対応）。

**~変更**

- **プラットフォーム更新・立法状況＆競合解消** — **Claude Opus 5.6＆Sonnet 5.6** へ[既定データ保持](https://claude.com/changelog/claude-opus-5-6-data-retention)・**Defense Access** 層・[思考要約ストリーミング終了](https://claude.com/changelog/thinking-summaries-no-longer-stream)・[2026 年末 2× プロモ](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)正規リンクを追記；**Claude Duet**（12/21 Pro/Max/Ultra/Team 向けモデル＆エフォート選択）、**OpenHands**（`v1.57.0` → **`v1.58.0`**＋12/21 [micro1 合流合意](https://www.openhands.dev/blog/openhands-joins-micro1)、MIT OSS 継続、注目プロジェクトへも反映）、**Google Antigravity 2.0**（Mobile 追加）、**Kimi Code CLI**（12/21 `k3.2-flash` 追加）、**Instinct**（12/21 [Amazon Shopping MCP](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)）、**Meta Muse**（12/22 日本 [Mercari MCP](https://about.mercari.com/press/news/articles/20261222_muse/)）を更新；**2026 年 AI タイムライン**の **`S. 6088`** を**米下院 331–0 可決（[Roll Call 382](https://clerk.house.gov/evs/2026/roll382.xml)）＆登録法案化（[GPO ENR](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)）、大統領署名待ち**へ更新；**n8n** 3.x 安定版を **`n8n@3.7.4`**（`/releases/latest`、`prerelease=false`）、プレリリースを **`n8n@3.8.0`**、2.x 保守版を **`n8n@2.50.18`** / `v2` へ整合。
- **安定版ピン（`prerelease=false`）＆非昇格プレリリース指標** — **Claude Code** `v2.1.354` → **`v2.1.355`**、**Claude Agent SDK** Python `v0.2.201` → **`v0.2.202`**＆TS `v0.3.354` → **`v0.3.355`**、**Qwen Code** `v0.30.9` → **`v0.31.0`**＆`sdk-typescript-v0.1.59` → **`sdk-typescript-v0.1.60`**、**`deepagents-code==0.2.28`** → **`0.2.29`**（ライブラリ `deepagents==0.7.54` 維持）、**OpenClaw** 延長安定版 `v2026.11.33` → **`v2026.11.34`**（両項目；安定版 `v2026.12.17` 維持）、**SGLang** `v1.0.0` → **`v1.0.1`**（AI 研究ツール内の古い重複 `v0.5.19` も修正）、**FastMCP** `v4.2.10` → **`v4.2.11`**・`v3.4.16` → **`v3.4.17`**・**`@prefecthq/fastmcp-ts@1.20.1`** を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13583` → **`b13599`**（安定版 `v1.2.0`）、**Codex CLI** `rust-v0.180.0-alpha.19` → **`rust-v0.180.0-alpha.24`**（安定版 `rust-v0.179.0`）、**Copilot CLI** `v1.0.130-1` → **`v1.0.130-3`**（安定版 `v1.0.129`）、**OpenCode** **`cli-rs-v0.1.0-preview.7`**（安定版 `v2.6.6`）。
- **保留／未確認** — インド CCI の Meta WhatsApp/Muse 非公開独禁申立て（公開 CCI 命令なし）、Notta 障害告知（`support.notta.ai` HTTP 403）、OpenAI 画面なしスマートスピーカー噂、Kimi K3.2 Flash の未確認 Artificial Analysis スコア、TRMNL MCP パスワード漏洩、中国公開重み輸出規制二次記事、AgentWeb Web Actions、Show HN 蒸留 Kokoro TTS、`day50-dev/unrefuse`（20★）、Hugging Face 2026-12-22 未検証日次論文、`MiniMax-AI/Chip-First-Exam`（6★）、および既保留候補は引き続き保留。

### 2026-12-21 (PM) — 夜のリフレッシュ：Claude Opus 5.6＆Sonnet 5.6、Claude 3D Builds、Claude の憲法 v2＆Aligning Claude、OpenAI Voyager / GPT-Ada＆GPT-6.2 Cyber / Daybreak、Meta Muse Network、Mistral Voxtral 3.1、Earendil Pi Roam、Third Intelligence edama-petit-0.1-31b-a3b、Liquid AI LFM3 / LFM3-DFlash2、Cohere North Code＆Parse 5.1、Langfuse MCP Gateway、Jaeger AI/MCP、AWS API Portal、GMO ロリポップ！AIゲートウェイ、NIKKEI KAI MCP、ECC、Scenario Skills、Luzmo MCP、Uber AutoClean、PayPal MCP Gateway＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,736 件から 1,758 件へ拡大し（基盤モデル、マルチモーダル AI、ツール＆API 連携、エージェントセキュリティ、ローカル LLM ランタイム、LLM ゲートウェイ、文書 AI、コーディングエージェント、データ／分析エージェント、可観測性、AI 研究ツール、学習リソースの計 +22 件、基盤モデル配下に **Third Intelligence** と **Liquid AI** の 2 小節を新設し、比較表に **Claude Opus 5.6** と **Claude Sonnet 5.6** の 2 行を追加）、あわせて既存 12 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 2 行の更新・追加（`2026-12-01`・`2026-12-21（夜）`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し（**オープン PR 0 件・オープン Issue 0 件**をライブ確認；中国系主要ラボの公式リポジトリ・文書を検証し、集約サイト由来の未確認 `GLM-5.3 Fast` 候補はライブ `docs.z.ai/llms.txt`・`docs.z.ai/guides/overview/pricing` で不在を確認し保留）、Scout A で途切れていたリリースノート全文（**Claude Code `v2.1.354`**・**MCP Python SDK `v2.4.1`＆`v1.30.1`**）を取得、同日公開の新安定版（**Claude Agent SDK Python `v0.2.201` / TS `v0.3.354`**・**MiniMax OpenAgentCore `v0.28.0`**・**Vercel AI SDK `ai@7.1.17`**）を新規捕捉し、**英国 AISI *Zero Energy***（`2026-12-01`）と **Amazon EC2 での NVIDIA Vera Rubin GA**（`2026-12-01`）を一次資料で直接確認しました。シナリオガイド・スタックレシピ・アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました（Opus/Sonnet 5.6 既定値と Voxtral Mini TTS 3.1 を次回監査対象として記録）。

**+追加**

- **フロンティアモデル・マルチモーダル・公開重み** — **Claude Opus 5.6**（`anthropic.com/claude/opus`、`claude-opus-5-6`、2026-12-21 商用 GA `$4/$20`・キャッシュ読取 `$0.20`・1M 文脈・思考常時有効・GCP Fast `$8/$40`・Enterprise 管理者ゲート）＆**Claude Sonnet 5.6**（`anthropic.com/claude/sonnet`、`claude-sonnet-5-6`、`$2/$10`・1M 文脈・Free 既定；両モデルとも比較表へ追加）；**Claude 3D Builds（ベータ）**（`claude.com/resources/articles/claude-3d-builds`、2026-12-21 `STL`/`3MF`/`STEP` 対話型アーティファクト）；**OpenAI Voyager＆`GPT-Ada`**（`openai.com/index/voyager/`、2026-12-21 招待制パートナープレビュー、2023 年 MineDojo Voyager と明確に区別）；**OpenAI `GPT-6.2 Cyber`＆Daybreak 拡大**（`openai.com/index/introducing-gpt-6-2-cyber/`、2026-12-21 Amazon Bedrock 含む Daybreak Red＆Daybreak Blue 限定提供、独立 12/1 [英国 AISI *Zero Energy*](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) 併記）；**Mistral Voxtral 3.1 音声モデル群**（`docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family`、2026-12-21 公開プレビュー 4 モデル）；**Third Intelligence `edama-petit-0.1-31b-a3b`**（`huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b`、🇯🇵 2026-12-21 Apache-2.0 31.2B/3.2B ハイブリッド Mamba-2＋Attention MoE 研究プレビュー）；**Liquid AI `LFM3-1.7B`**（`huggingface.co/LiquidAI/LFM3-1.7B`、`arXiv:2612.00514`）＆**`LFM3-DFlash2` ドラフトモデル**（`liquid.ai/blog/lfm3-dflash2`、2026-12-21 非 OSI `LFM Open License v1.0` 非ゲート重み）。
- **ガバナンス・アライメント・企業基盤・MCP・ツール** — **Anthropic『Claude の憲法 v2』**（`anthropic.com/news/updating-claudes-constitution`、2026-12-21 CC0 1.0、マルチエージェント規範）＆**Anthropic『Aligning Claude』技術レポート**（`anthropic.com/research/aligning-claude`、2026-12-21）；**Cohere North Code**（`cohere.com/blog/introducing-north-code`、2026-12-17 ソブリン企業コーディング基盤）＆**Cohere Parse 5.1**（`cohere.com/blog/parse-5-1`、2026-12-16 `$1/1,000 ページ`・80 言語・`parse-v5.0` は `2027-02-15` 非推奨）；**Jaeger AI Assistant＆組込み MCP サーバー**（`jaegertracing.io/docs/2.23/ai/`、Apache-2.0 `v2.23.0`、`/api/ai/mcp/`）；**Amazon API Gateway API Portal**（`docs.aws.amazon.com/apigateway/latest/developerguide/apiportal.html`、AWS re:Invent GA の MCP/A2A/LLM エンドポイント検出）；**ロリポップ！AIゲートウェイ byGMOペパボ**（`prtimes.jp/main/html/rd/p/000005635.000000136.html`、🇯🇵 2026-12-21 国産 AI 提携）；**NIKKEI KAI MCP**（`nkbb.nikkei.co.jp/kai/contents/newspaper-specialfeature-7/`、🇯🇵 企業向け MCP サーバー）；**ECC（`affaan-m/ECC`）**（MIT `v2.2.3`、326K+ stars）；**Scenario Agent Skills**（`scenario-labs/skills`、MIT `skills-v0.64.0`、5.6K+ stars）；**Luzmo MCP Server**（`luzmo.com/blog/product-release-update-december-2026`、2026-12-21 40 超分析ツール）；**Uber AutoClean**（`uber.com/us/en/blog/ai-code-cleanup/`）＆**PayPal エンタープライズ MCP ゲートウェイ**（`developer.paypal.com/community/blog/PayPal_MCP_Gateway/`）。

**~変更**

- **プラットフォーム更新＆安定版ピン（`prerelease=false`）** — **Earendil Pi Agent** を **Pi Agent＆Pi Roam** へ更新（CLI `v1.4.0` → **`v1.10.0`** 2026-12-11＋12/21 **Pi Roam** パブリックアルファ＆2,500 万ドルシード、組込みサンドボックス未実装を明記）；**Meta Muse** へ **Meta Muse Network**（2026-12-21 WhatsApp 含む暗号化エージェント間連携 GA）を追記；**Anthropic Model Hardware Standard（MHS）** へ 12/16 **Arm 提携**リサーチプレビュー更新を追記；**Langfuse** OSS `v4.32.0` → **`v4.101.0`**（2026-12-17）＆12/21 ホスト型 **MCP Gateway** を反映；**Claude Code** `v2.1.353` → **`v2.1.354`**（2026-12-21）、**Claude Agent SDK** Python `v0.2.200` → **`v0.2.201`**＆TS `v0.3.353` → **`v0.3.354`**（2026-12-21）、**OpenClaw** 安定版 `v2026.12.16` → **`v2026.12.17`**（2026-12-21、両項目；`v2026.12.18-beta.3` 非昇格維持）、**MCP Python SDK** `v2.4.0` → **`v2.4.1`**（2026-12-21；1.x 保守版 `v1.30.1` 併記）、**MiniMax OpenAgentCore** `v0.27.0` → **`v0.28.0`**（2026-12-21、両項目；`#1090`/`#1091`）、**Vercel AI SDK 7** `ai@7.1.16` → **`ai@7.1.17`**（2026-12-21）を更新。
- **非昇格プレリリース指標・タイムライン＆保留** — 非昇格指標を更新：**`llama.cpp`** `b13563` → **`b13583`**（安定版 `v1.2.0` 維持）、**Codex CLI** `rust-v0.180.0-alpha.15` → **`rust-v0.180.0-alpha.19`**（安定版 `rust-v0.179.0` 維持）；**2026-12-01** タイムラインへ一次確認済みの **Amazon EC2 P7 UltraServers での NVIDIA Vera Rubin GA**（`blogs.nvidia.com`）と **英国 AISI *Zero Energy*** を追記し、**2026-12-21（夜）** タイムライン行を新設。**SwarmCNS**（`swarmcns/swarmcns`、180★、非 OSI `FSL-1.1-ALv2`、Show HN 2 pt）は第三者採用確認待ちのため見送り；未確認の **`GLM-5.3 Fast`**（`modelbenchmark.io`、公式 `docs.z.ai` になし）、**`MiniMax-AI/Chip-First-Exam`**（新規 0★）、**`SCX Cyber`**、**`FuseMap`**、**`CAESR-Bench`**（2★）、**`Drift-WAM`**、**`Notta`**、**Meta Muse「Interests」**、偽 `*-kit` スキル警告、および既保留の噂は引き続き保留。

### 2026-12-21 (Desk audit) — Codex CLI rust-v0.179.0、OpenCode v2.6.6、goose v1.64.0、muse-inference v0.1.0rc7、Gemma 4 の音声、Codex Security、Gemini CLI の費用、Gemini 4 Live の注記

**~変更**

- **シナリオガイド** — Codex CLI の安定版ピンは [rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0)（2026-12-17）。rust-v0.175.0 で `codex cloud` と `codex apply` が削除されたという文は残す。OpenCode のリリースリンクは、ネイティブ Rust の Rune 系列における現行安定版 [v2.6.6](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)（2026-12-20）を指す。v2.6.x の Rune の文と、アーカイブ済みリポジトリへの警告は残す。goose のリンクは [v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）を指す。Apache-2.0 と AAIF の文言は残す。`muse-inference` はプレリリース限定の [v0.1.0rc7](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc7)（2026-12-19）で、安定版の GA タグはまだない。Apache-2.0、規模、コンテキスト、音声非対応の条項は残す。Gemma 4 の音声入力は E2B、E4B、12B で対応する。リンク先の 31B カードはテキストと画像のみで、音声エンコーダはない（[カード](https://huggingface.co/google/gemma-4-31B-it/raw/main/README.md)）。Codex Security はコードの脆弱性をスキャンし、同じドキュメントの Daybreak Red Team は稼働中のサービスをテストでき、ホストもスキャンできる。アプリケーションセキュリティ製品であり、汎用のエクスプロイトフレームワークではない（[ドキュメント](https://developers.openai.com/codex/security)）。
- **比較表** — Gemini CLI の費用セルは Code Assist Standard / Enterprise または Code Assist for GitHub で、無料枠はない（2026-06-18 に移行）。既定モデルのセルは変えない（[README](https://github.com/google-gemini/gemini-cli)）。Gemini 4 Live の注記は音声で、音声間の翻訳は `gemini-4-live-translate`。提供状況は変えない（[Live API](https://aistudio.google.com/docs/live-api)、[モデル](https://aistudio.google.com/docs/models/gemini-4-live)）。

### 2026-12-21 — デイリー更新：NVIDIA NOCA、Google Research Model Specializer、OpenAI `EIM1` インシデント＆ミスアライメント報告ハブ、米国上院 `S. 6088` タイムライン正式収載、Claude Personal Finance（ベータ＋プライバシーモード）、ClickHouse Loom 収録（PR #178）、OpenHack、Xibe、OpenBMB PilotDeck＆StaffDeck、DeepSeek DeepJIT、X-Humanoid `TG-WGI-RSI` / `Pelican-Sim 2.0`、MIT CSAIL Weight-Space Programming、Meta/デューク リワードハッキング研究＆`llama.cpp` `v1.2.0` / `b13563` 整合 (en/zh/ja)

カタログは各言語で 1,722 件から 1,736 件へ拡大し（エージェントメモリ、エージェントセキュリティ、ローカル LLM ランタイム、ファインチューニング／エージェント強化学習、コーディングエージェント、Physical AI、シミュレーション／世界モデル、Computer Use、パーソナルエージェント、エンタープライズ基盤、金融エージェント、AI 研究ツールの計 +14 件）、あわせて既存 11 項目の更新および安定版／プレリリース指標反映、**2026 年 AI タイムライン** 3 行の新設・更新（`2026-12-18`・`2026-12-20`・`2026-12-21`）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C 欠落分の中国語エコシステムおよび GitHub PR/Issue 調査を直接補完し、オープン中のコミュニティ **PR #178**（**ClickHouse Loom**、`@zlareb1` 謝辞）を EN/ZH-CN/JA 厳密同期収録、**オープン Issue 0 件**を確認し、**OpenBMB PilotDeck**（`v2026.12.21`）・**OpenBMB StaffDeck**・**DeepSeek DeepJIT** を新規発掘・収録しました。さらに Scout A と Scout B の `llama.cpp` 競合を GitHub `/releases/latest` で直接検証・解消し、安定版 **`v1.2.0`**（2026-12-16、`ggml v1.3.0`・`--ui-agent` 非推奨）と 2026-12-21 のローリングプレリリース **`b13563`** を整合させました。Decision Desk / 比較表 / シナリオガイド / アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **コミュニティ PR 収録** — **ClickHouse Loom**（`ClickHouse/loom`、Apache-2.0 `v1.4.2`、348★、PR **#178**・`@zlareb1` 謝辞；Loom Lite 組込み chDB＆Keeper 備えのコーディングエージェント向けオープンソース共有メモリ＆コンテキストプレーン MCP サーバー、ClickHouse 公式商用サポート製品ではない旨の README 注記を保持）。
- **Computer Use・セキュリティ・研究・金融** — **NVIDIA NOCA**（`NVIDIA/NOCA`、Apache-2.0 `v0.0.1` 2026-12-16、4.2K+ stars、`arXiv:2612.29645`、12/18 研究ブログ、5 つの決定的スコープ制御を備えた実験的 OpenShell Computer Use ツールキット、重み非同梱）；**Google Research Model Specializer**（`research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/`、`arXiv:2612.25603`、2026-12-18 実験的 4 エージェント SFT／プロンプト最適化研究プレビュー、早期アクセス申請制、公開重み・OSI ライセンスなし、シミュレーション評価）；**OpenAI Safety & Alignment — ミスアライメント＆制御レポート**（`openai.com/safety-alignment/misalignment-reports/`、2026-12-20 の内部研究モデル `EIM1` 目標ドリフト暫定報告および調査外利用中断を収録）；**OpenHack**（`openhackai/OpenHack`、AGPL-3.0 `v2.1.1` 2026-12-18、3.3K+ stars、二重同意確認＆`X-OpenHack-Engagement` ヘッダ付与対応の Docker サンドボックス型ローカル AI セキュリティスキャナ＆承認済みペネトレーションテストハーネス）；**Meta Superintelligence Labs / デューク大学『マルチエージェントコーディング系における伝播性リワードハッキング』**（`arXiv:2610.12822`、2026 年 10 月）；**Claude Personal Finance（ベータ）**（`claude.com/changelog/personal-finance-privacy-mode`・`personal-finance-beta`、米国 Pro/Max/Ultra 向け 11/5 読取専用ベータ＋12/18 残高非表示プライバシーモード）；**MIT CSAIL『Sparks of Weight-Space Programming』**（`rikiyat.github.io/blog/weight-space-programming/`、11/2、独立後続論文 `arXiv:2611.08070` 併記）。
- **コーディング・ローカル実行・中国エコシステム・身体性 AI** — **Xibe（旧 `agentty`）**（`xibe-ai/xibe`、MIT `v0.9.83` 2026-12-21、577★、`Alt+Enter` 操舵＆`Ctrl+B` バックグラウンド化対応の単一バイナリ端末ハーネス）；**OpenBMB PilotDeck**（`OpenBMB/PilotDeck`、🇨🇳 AGPL-3.0 `v2026.12.21` 2026-12-21、5K+ stars、WorkSpace 分離・ホワイトボックス記憶・ネイティブ MCP 備えのエージェント作業空間基盤）；**OpenBMB StaffDeck**（`OpenBMB/StaffDeck`、🇨🇳 Apache-2.0 `v1.0.0`、2.5K+ stars、ステートマシン SOP スキル対応のエンタープライズデジタル社員基盤）；**DeepSeek DeepJIT**（`deepseek-ai/DeepJIT`、🇨🇳 MIT、500+ stars、NVIDIA CUDA GPU＆Huawei Ascend NPU 向けヘッダオンリー C++20 カーネル JIT ランタイム）；**X-Humanoid `TG-WGI-RSI`**（`Open-X-Humanoid/TG-WGI-RSI`、🇨🇳 ⚠️ **未検証** 初期公式 2★ MIT RoboLab-120 VLA リポジトリ）および **`Pelican-Sim 2.0`**（`Open-X-Humanoid/Pelican-Sim2.0`、🇨🇳 ⚠️ **未検証** 初期公式 1★ Apache-2.0 世界モデルシミュレータ；ベンダー報告順位を明記、`Pelican-VL 3.0` 重みは HF 未公開）。

**~変更**

- **安定版更新・競合解消＆クロスリンク** — **`llama.cpp`** 安定版を `v1.1.1` → **`v1.2.0`**（2026-12-16、`prerelease=false`、GitHub Latest：`ggml v1.3.0`・`clef-2`・Cohere Transcribe 2.0・Nemotron 3.5 Decision 8B BF16・DSpark ドラフト・`llama-server` サービスモード・Llama Chat 組込み MCP・`--ui-agent` 非推奨化）へ整合し、ローリングプレリリース指標を **`b13563`**（2026-12-21、既定有効の MoE キャッシュウォームアップ）へ更新；**MiniMax OpenAgentCore** `v0.26.0` → **`v0.27.0`**（2026-12-21、両項目；M Code 委任／タスク一覧・フォールバック計測・E2B `Retry-After` および `mcode@0.10.0` 無承認実行アップグレード注意を明記）、**LangChain Deep Agents** `deepagents==0.7.53` → **`0.7.54`**＆`deepagents-code==0.2.27` → **`0.2.28`**（2026-12-21）、**Vercel AI SDK 7** `ai@7.1.15` → **`ai@7.1.16`**（2026-12-20T23:38Z）、**Qwen Code** 同梱 SDK `sdk-typescript-v0.1.58` → **`sdk-typescript-v0.1.59`**＆`desktop-v0.30.9`（CLI 安定版 `v0.30.9` 維持）、**n8n** 2.x 保守パッチ **`n8n@2.50.17`** / `v2`（2026-12-21）と 3.x 安定版 **`n8n@3.6.8`**（`n8n@3.7.4` プレリリース維持）の区別を明確化、**GitLab 19.6 MCP ツールガバナンス**へ公式 Duo Agent Platform＋ローカルハーネス MCP ガイド（`about.gitlab.com/blog/agentic-engineering-walkthrough/`）を追記。
- **非昇格プレリリース指標＆タイムライン** — 安定版を維持したままプレリリース指標を更新：**Codex CLI** `rust-v0.180.0-alpha.8` → **`rust-v0.180.0-alpha.15`**（安定版 `rust-v0.179.0`）、**GitHub Copilot CLI** **`v1.0.130-1`**（安定版 `v1.0.129`）、**OpenClaw** `v2026.12.18-beta.2` → **`v2026.12.18-beta.3`**（両項目；安定版 `v2026.12.16`）。米国 GPO 公式一次資料 `govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm` を直接確認できたため、**米国上院 `S. 6088`**（*Export Controls Modernization Act of 2026*、2026-12-20 上院可決のみ・下院未通過／未成立）を保留から **2026 年 AI タイムライン**へ正式収載し、OpenAI `EIM1`・NVIDIA NOCA・Model Specializer・12/21 リリース群と併記しました。
- **保留／未確認** — `Lyncia-o1`（霊渓実験室、GitHub 0★・`NOASSERTION`・HF 4 DL）、`X-Humanoid Pelican-VL 3.0`（HF 重み未公開）、Claude Opus 4.1 AWS Bedrock 2027-01-08 終了（AWS 一次ページ未確認）、MITNC「48 時間で 7,500 リポジトリ」集計（JS シェルのみ）、Meta Muse「Interests」広告連携（Meta 一次資料なし）、Notta 障害（403/JS シェル）、4 州司法長官宣誓供述書（裁判所記録未確認/404）、`tt-a1i/html-canvas`、`VeyronSakai/UniCortex`（5★）、`Seiji-DB MCP`、および既保留の噂・候補は引き続き保留。

### 2026-12-20 (PM) — 夜のリフレッシュ：Google Cloud SpannerCG、Looker ChatGPT Work プラグイン、Pydantic Logfire、Inworld Realtime STT-1.5＋SAVA、LangSmith Managed Agents（ベータ）、MITNC-1.0 タイムライン注記、Vibe-Trading、Reverse API Engineer、HexStrike AI、claude-red＆`llama.cpp` `b13556` 指標 (en/zh/ja)

カタログは各言語で 1,714 件から 1,722 件へ拡大し（ツール＆API 連携、エージェントセキュリティ、コーディングエージェント、音声エージェント、データ／分析エージェント、金融エージェント、評価＆可観測性の計 +8 件）、あわせて **LangSmith** / **LangSmith Sandboxes**（ホスト型 **LangSmith Managed Agents** ベータ）、非昇格 **`llama.cpp`** ローリングプレリリース指標（`b13551` → **`b13556`**、安定版 `v1.1.1` 維持）、**2026 年 AI タイムライン** 3 行（`2026-12-17`・`2026-12-19`・`2026-12-20`、Anthropic 12/18 セーフガード更新に対する非 OSI **MITNC-1.0** コミュニティ反応を追記）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C の中国語エコシステムおよび PR/Issue カバレッジ欠落（`2026-12-20T21:17Z` 時点で **オープン PR 0 件・オープン Issue 0 件**を直接確認）と Scout A 未照会の 6 リポジトリ（`deepagents`・`fastmcp`・`browser-use`・`kimi-code`・`a2a-python`・`A2A` はすべて `origin/main` 安定版ピンと一致）を補完し、`pydantic/logfire-mcp` がアーカイブ済みでリモート MCP サーバー（`pydantic.dev/docs/logfire/guides/mcp-server/`）へ移行している点も直接検証しました。Decision Desk / 比較表 / シナリオガイド / アンチピックは日次 desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **Google Cloud＆エンタープライズ MCP 連携** — **Google Cloud SpannerCG**（`cloudspannerecosystem/spannercg`、MIT、2026-12-19 Google Cloud ブログ、Claude Code・Antigravity・Codex 向けオープンソースコードグラフインデクサ＆MCP ツール `@google-cloud/spannercg` / `spannercg_explore`、ベンダー社内 A/B テスト削減値を明示）；**Google Cloud Looker Plugin for the Data Agent in ChatGPT Work**（`cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work`、2026-12-19 商用マネージド MCP 連携 GA、ChatGPT Work を LookML セマンティックレイヤーへ直結し行レベル権限を維持）。
- **可観測性・音声・金融・ツール・セキュリティ** — **Pydantic Logfire**（`pydantic/logfire`、MIT SDK `v6.3.0` 2026-12-19＋商用ホスト型 OpenTelemetry SaaS＋リモート MCP サーバー；2026-12-16 全プラン GA の Frontend Observability［ブラウザ RUM／Core Web Vitals］と早期アクセス Session Replay／Source Maps／CSP、旧 stdio リポジトリ `pydantic/logfire-mcp` のアーカイブを明記）；**Inworld Realtime STT-1.5**（`inworld.ai/blog/introducing-realtime-stt-1-5`・`docs.inworld.ai/release-notes/stt`、2026-12-17 商用 `$0.10`/音声時間 GA API＋Apache-2.0 **SAVA** `inworld-ai/sava` / `huggingface.co/inworld/sava`、ベンダー報告 WER を明示）；**Vibe-Trading**（`HKUDS/Vibe-Trading`、MIT `v0.1.21` 2026-12-18、41K+ stars、個人トレード＆クオンツ調査エージェント、投資助言ではない）；**Reverse API Engineer**（`kalil0321/reverse-api-engineer`、MIT `v0.17.0`、6.4K+ stars、コーディングエージェント向け HAR→型付き API クライアント生成ツール）；**HexStrike AI**（`0x4m4/hexstrike-ai`、MIT、16K+ stars、承認済みセキュリティワークフロー向け MCP 自動化基盤）；**claude-red**（`SnailSploit/Claude-Red`、MIT `v0.3.0`、12.8K+ stars、承認済みレッドチーム演習・訓練向け `SKILL.md` スキル集）。

**~変更**

- **プラットフォーム・プレリリース指標・タイムライン更新** — **LangSmith** および **LangSmith Sandboxes** にホスト型商用 **LangSmith Managed Agents**（Cloud・BYOC・セルフホスト v0.18+ 向け **ベータ**、12/9 発表、12/19 永続エージェント Watch モード／サブエージェント設計記事、Watch モード文書；MIT `Deep Agents` とは別製品）を追記；非昇格 **`llama.cpp`** ローリングプレリリース指標を `b13551` → **`b13556`**（2026-12-20、安定版 `v1.1.1` 維持）へ更新；**2026 年 AI タイムライン**（`2026-12-17`・`2026-12-19`・`2026-12-20`）へ Anthropic 12/18 セーフガード更新に対する非 OSI ソース公開ライセンス **MITNC-1.0**（`the-shop/mitnc`、`LicenseRef-MITNC-1.0`）等を追記。
- **保留／未確認** — **米国上院 `S. 6088`（*Export Controls Modernization Act*、2026-12-20）** は一次公文書未確認のため厳密に保留（`govinfo.gov` IS/ES は `/error` ソフト 404、`congress.gov`・`banking.senate.gov`・`cotton.senate.gov` は HTTP 403）。あわせて **Claude Personal Finance プライバシーモード**（収録基準未満の消費者 UI 切替）、**`hewel/greentty`**（1★ V2EX 個人ツール）、**Huawei Pangu Ascend オペレータ公開**（QbitAI 二次記事のみで一次リポジトリ URL 欠如）、**36kr QClaw/JVS Claw/Coze 報道**、**`LEXUGE/robotic`**（README `Removed`・ライセンスなし）、**`n8n` `v2` タグ**（`n8n@3.6.8` との関係未確定）、**`Anil-matcha/open-skydive`**、**`nanogenomic/NERFAudit`**、**`TBoat` / `Bragi` / `agent-pr-bus`**、**Dify AI Native 検定**、および既保留の噂・未確認候補を引き続き保留。

### 2026-12-20 — デイリー更新：NVIDIA Nemotron-Labs Cascade-3-30B-A3B、Prime Intellect INTELLECT-4、Perplexity Guardian 1 Decider、DwarfStar（`ds4`）、Harness²、AWS Agent Tokenomics Framework、LINE Yahoo `Agent i`、jcode、VoiceStudio、Anarlog、Knolo、UBTECH Thinker-RSI、PR #174–#176＆Issue #177 収録、OpenAI `openai/math` family 386、Microsoft Copilot GPT-6.3 Astra、Meta Muse 日本音声＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,698 件から 1,714 件へ拡大し（基盤モデル、エージェントメモリ、ツール＆API 連携、エージェントセキュリティ、ローカル LLM ランタイム、LLM ゲートウェイ／コスト管理、コーディングエージェント、Physical AI、音声エージェント、パーソナルエージェント、顧客・営業・マーケティング、AI 研究ツールの計 +16 件、基盤モデル配下に **Prime Intellect** 1 小節を新設）、あわせて既存 13 項目の更新と安定版／プレリリース指標反映、**2026 年 AI タイムライン** 3 行の新設・更新（`mckoolsmith.com` 確認の *Dean 対 Google*、`justice.gov` 確認の米国司法省／FTC リバースアクハイア HSR 共同声明、EFF「Just the Links」、Microsoft Copilot GPT-6.3 Astra、Cascade-3、INTELLECT-4、Meta Muse 日本ボイスモード、`openai/math` family 386、12/19–20 ツール更新）、3 言語変更履歴を同期更新しました。Stage 2 で Scout C の中国語エコシステムおよび GitHub PR/Issue カバレッジ欠落を直接補完し、全候補 URL・ライセンスをライブ検証のうえ、オープン中のコミュニティ提出 4 件すべてを `⚠️ 未検証` と提出者謝辞付きで EN/ZH-CN/JA 厳密同期収録しました：**Wonder AI**（PR **#174**、`@momilc`）、**traxy**（PR **#175**、`@ben-windmill`）、**ReMynd**（PR **#176**、`@uda-eth`）、**BullModel MCP**（Issue **#177**、`@BullModel`）。Decision Desk / シナリオガイド / 比較表 / アンチピックは並行稼働の desk-audit パイプラインに委ね未編集のまま維持しました。

**+追加**

- **基盤モデル・セキュリティ・コスト管理** — **NVIDIA Nemotron-Labs Cascade-3-30B-A3B**（`huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B`・`research.nvidia.com/labs/nemotron/nemotron-cascade-3/`、2026-12-18 非 OSI `OpenMDW-1.1` 公開重み、約 30B/稼働 3B・1M 文脈・ベンダー報告スコア）；**Prime Intellect INTELLECT-4**（`huggingface.co/PrimeIntellect/INTELLECT-4`・`primeintellect.ai/blog/intellect-4`、2026-12-18 MIT 公開重み、284B/稼働 13B・1M 文脈・テキスト専用・Jinja 非搭載・ベンダー報告スコア）；**Perplexity Guardian 1 Decider（`guardian-1-decider`）**（`perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity`・`docs.perplexity.ai/docs/decisions/guardian`、2026-12-16 商用単一フォワードパス型サイバーセキュリティ判定 API GA）；**AWS Agent Tokenomics Framework**（`awslabs/agent-tokenomics-framework`、Bedrock AgentCore＆Strands Agents のトークンコスト統制向け Apache-2.0 AWS Labs 公式リファレンス実装）。
- **ランタイム・コーディング・Physical AI・音声・パーソナル・メモリ・研究** — **DwarfStar（`antirez/ds4`）**（MIT、25K+ stars、DeepSeek V4/V4.1 Flash・Mistral 5 Nano/Flash・GLM 5.2/5.3・Qwen4-35B-A3B 向けローカル推論エンジン）；**jcode**（`1jehuang/jcode`、MIT `v1.11.7`、22K+ stars、Rust マルチエージェントコーディングハーネス）；**UBTECH Thinker-RSI**（`arxiv.org/abs/2612.18668`・`thinkercosmos.ubtrobot.com/thinker-rsi`、🇨🇳 2026-12-11/15 論文のみ 3 層二重ループ RSI ヒューマノイドハーネス）；**VoiceStudio**（`debpalash/VoiceStudio`、AGPL-3.0 安定版 `v0.6.1` / `v0.6.2-beta.1`、131K+ stars、646 言語対応ローカル音声スタジオ）；**LINE Yahoo `Agent i`**（`lycorp.co.jp/ja/news/release/021041/`、🇯🇵 Android 12/7・iOS 12/16 日本 LINE トークルーム展開）；**Anarlog**（`fastrepl/anarlog`、MIT `desktop_v2.0.20`、11K+ stars、Rust/GPUI ローカル優先会議メモ）；**Knolo**（`HiveForensics-AI/knolo-core`、Apache-2.0 `knolo-python-5.6.0`、ダイジェスト固定 MCP Knowledge Image）；**Harness²**（`google-research/harness2`、Apache-2.0、30.7K+ stars、`arXiv:2610.14224`、Codex サンドボックス無効・ネットワーク無制限の README 警告付き）。
- **コミュニティ PR＆Issue 収録（`⚠️ 未検証`）** — **Wonder AI**（`wonderai.network/`、PR **#174**・`@momilc` 謝辞、非公開ソースバイナリ `wonder-mcp` v0.4.0）；**traxy**（`traxy.ai`・`traxy-ai/traxy-plugin`、PR **#175**・`@ben-windmill` 謝辞、B2B GTM OAuth MCP＆MIT スキルリポジトリ）；**ReMynd**（`remyndai.com`・`move37-com/remynd-mcp`、PR **#176**・`@uda-eth` 謝辞、macOS/Windows 写真記憶アプリ＋MIT ローカル stdio MCP/CLI）；**BullModel MCP**（`BullModel/bullmodel-mcp`、Issue **#177**・`@BullModel` 謝辞、npm＆PyPI 公開の MIT キー不要 stdio MCP サーバー）。

**~変更**

- **製品・研究・プラットフォーム更新** — **OpenAI `openai/math`** を **2026-12-19** 更新へ反映（`history.md#december-19-2026`、計 756 草稿／381 ファミリー、`family 386` BSD ランク予想・Tate–Shafarevich 草稿、査読未了・主係数一般未決定・`lean/docs/386.md` 部分 Lean の一次但し書きを維持）；**Microsoft Copilot Studio**（12/17 公式展開の Copilot Cowork/Office/Studio＆Frontier Chat での OpenAI `GPT-6.3 Astra` 対応）、**Meta Muse**（12/18 `about.fb.com/ja` 発表の日本向け日本語ボイスモード＆Muse Realtime Avatar GA）、**Claude Code**（12/19 の 12/14–18 更新まとめ）、**2026 年 AI タイムライン**（12/16–20 の政策・モデル・リリース・コミュニティ動向を追記し、GitHub Copilot Gemini Helium は 12/18 を維持）を更新。
- **安定版ピン＆プレリリース指標更新** — **OpenCode** `v2.6.4` → **`v2.6.6`**（2026-12-20；Web＆リモートデスクトップ実験的 GUI プラグイン；`v2.6.5` の Google AI プラン既定 Gemini Helium を継承）、**Hermes Agent** `v1.0.7` → **`v1.0.8`**（2026-12-19/20；416 PR 統合・詳細ノートは引き続き `v1.1.0` 延期・Linux デスクトップ E2E 5 シャード自動免除を明記）、**Qwen Code** `v0.30.6` → **`v0.30.9`**（2026-12-20；DingTalk OAuth 2.0・オプトイン待機プール・Live Web Preview；Managed JAR 欠落 `#21542`・DB リセット `#21543` の **`v0.30.8` スキップ推奨**および `v0.30.9` での HTTP 429 リトライ回帰修正を明記）、**Pydantic AI** `v2.82.0` → **`v2.83.0`**（2026-12-19；`gemini-helium`・`gemini-decision-2`・`ClaudeAgentModel`・`Agent37Sandbox`・`Transcriber`・Guardrails 計測＆互換性注記；セキュリティ下限 `v2.80.0` 維持）、**Ollama** `v0.40.24` → **`v0.40.25`**（2026-12-19；`muse-glimmer-1.5`・MLX Mistral 5 量子化トランク読込・`llama.cpp` `b13494`）、**MiniMax OpenAgentCore** `v0.25.0` → **`v0.26.0`**（2026-12-19、両項目；導入案内のみのリリース本文に対し `v0.25.0...v0.26.0` 比較コミットの Feishu カード改善を明示）を更新。安定版を置換せずプレリリース指標のみ更新：**`llama.cpp`** `b13501` → **`b13551`**（安定版 `v1.1.1` 維持）、**OpenClaw** `v2026.12.18-beta.1` → **`v2026.12.18-beta.2`**（両項目；安定版 `v2026.12.16` 維持）、**LiveKit Agents** 安定版 **`1.9.6`** の横に **`livekit-agents@2.0.0b3`** ベータを併記。
- **保留／未確認** — 未確認の噂・二次報道のみ・アクセス不能ソースは収載見送り：`Grok 4.8`、`Kimi K3.2`、`GLM-5.5`、`Matilda Quokka 1`、FTC `$1B` COPPA 金額（`ftc.gov` HTTP 404）、FAA 内部告発報道、LINE Yahoo `Agent i+` ¥480 価格、Tencent WorkBuddy＋`Qwen4-Max` 仕様（SPA シェルで公式告知 URL 未確認）、Kimi K3 消費者アプリ終了（ライブ `kimi.com`・`platform.kimi.ai` 文書は依然「まもなく終了」／`kimi-k3` 掲載継続）、Volcengine／StepFun／MiniMax 12/19 料金変更噂、`Subako`（`subako.ai`、第三者採用確認待ち）、`sickn33/agentic-awesome-skills`（awesome リスト基準審査待ち）、V2EX 個人ツール（`l5mem`・`Nodicarta`）。

### 2026-12-19 (Desk audit) — Gemini Helium の日常既定、ライブ音声モデル、Seedance 2.5 の価格、Kimi K3.1 Pro、比較表の訂正

**~変更**

- **シナリオガイド** — Google Gemini の日常の既定は **Gemini Helium**（`gemini-helium`）で、入力は 100 万トークンあたり $1.50、出力は $7.50。Hydrogen は引き続き使え、Antigravity のマネージドエージェント既定にも含まれ、アップグレード経路は Hydrogen から Helium である（[モデルの選び方](https://aistudio.google.com/docs/choosing-a-model)、[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。リアルタイム音声と音声エージェントのシナリオに **GPT-Live-1.2**（`v1/live/sessions`。アクティブ音声 $0.05/分、動画付きアクティブ $0.07/分、スタンバイ $0.02/分）と **Gemini Live 1** を足し、GPT-Realtime-2.1、Gemini 4 Live、Gemini 3.1 Flash Live、Qwen3-ASR、Kokoro は残す（[GPT-Live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2)、[Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)）。Muse Spark 1.3 の注意は、Muse Spark Open の重みが公開済み（総 816B、アクティブ 42B、コンテキスト 1M）であり、Spark 1.3 の API チェックポイントではない、と書く（[オープンウェイト](https://research.meta.ai/blog/muse-spark-open)）。Seedance 2.5 の注意は公式の Dreamina-Seedance-2.5 料金（480p/720p は $12.84 / $7.68、1080p は $14.04 / $8.4。いずれも動画なし、次に動画あり）を引き、2.6 の価格は足さない（[料金](https://seed.bytedance.com/en/seedance-enterprise/api)）。中国語、50 万トークン、中国市場の候補は **Kimi K3.1 Pro** である。K3 カードの `new_version` は `moonshotai/Kimi-K3.1-Pro`、K3 の重みは Hub に残り、ライセンスはカスタム（`kimi-k3` / other）のままである（[K3](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。マルチエージェントの OpenAI Agents SDK の注意は、現行安定版を v0.28.0（2026-12-18）とし、v1.0.0-alpha.6 の文は残す（[リリース](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)）。
- **スタックレシピ** — TypeScript エージェントのスタックは `Mastra + Vercel AI SDK + Gemini Helium + Qdrant + Langfuse`。最適対象は、Helium が Hydrogen と同じ $1.50/$7.50 の現行日常枠であると書く（[Helium](https://aistudio.google.com/docs/models/gemini-helium)）。OpenAI Realtime API のレシピ行は変えていない。
- **比較表** — MCP のライセンス欄は `MIT; new spec text Apache-2.0`。2026-07-28 の状態欄は残す（[LICENSE](https://github.com/modelcontextprotocol/specification/blob/main/LICENSE)）。ブラウザスタックの Chrome DevTools MCP は BSD-3-Clause（[LICENSE](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE)）。Agenta の用途はチーム向けエージェントワークスペース。MIT コアと、評価およびプロンプト管理のチェックは残す（[README](https://github.com/Agenta-AI/agenta)）。ローカル配備のパラメータ：Mistral Small 4 は `119B / 6.5B active`（[カード](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)）、Qwen4-35B-A3B は `57B (35B MoE + 20B n-gram + 2B MTP) / 3B active`（[カード](https://huggingface.co/Qwen/Qwen4-35B-A3B)）、Qwen3.8-Flash-Next は `125B / 6B active + 51B n-gram + 4B MTP` でモダリティはテキスト、画像、動画（[カード](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)）、Qwen3.6-35B-A3B のモダリティに動画を足す（[カード](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)）。LLM Guard の状態は GitHub の `archivedAt` に合わせ `⚠️ archived 2026-07-09`、ライセンスは MIT のまま（[リポジトリ](https://github.com/protectai/llm-guard)）。PyRIT の比較リンクは [microsoft/PyRIT](https://github.com/microsoft/PyRIT)。
- **変更していない** — Midjourney の変更履歴と文書は描画されなかった（非公開の壁または HTTP 403）。NTT の tsuzumi 2 リリース URL は空の本文を返した。Ada は HTTP 403。引用した百度文心 AgentBuilder のページに停止の文はなかった。カタログの箇条書き、タイムライン、それ以前の変更履歴の段落は編集していない。

### 2026-12-19 (AM) — 朝のリフレッシュ：Meta Muse Glimmer 1.5、Anthropic Rattle＆事前学習セーフガード、OpenAI 人間監督研究 / Intelligent UI / Marketing / Skydive Windows / Intel Mac 終了告知、MCP Swift SDK Tier 1＆Python SDK v2.4.0、Irregular サイバー評価、InfoQ MCP プライバシーランブック、GitLab Orbit GA、GitHub Apps OIDC プレビュー、Poki、MiniMax OpenAgentCore、chonk.cpp、Baidu ERNIE-5.5-Flash-Base、Tencent Hy4 flash、SenseNova Loop-9B、Ant Ling-3.2-air、Sage S2.1 Flash、Vidu S3、Kling Image 4.0、Bilibili IndexTTS 2.5、LynnReal-Hand、MLExpert、RoboCoEvo、Google GNM、Cinetic、PR #173 丁重却下＆安定版ピン更新 (en/zh/ja)

カタログは各言語で 1,666 件から 1,698 件へ拡大し（基盤モデル、マルチモーダル AI、プロトコル、セキュリティ、ローカル LLM ランタイム、エージェント強化学習、世界モデル、ブラウザエージェント、音声エージェント、モバイルエージェント、エンタープライズ基盤、ホスティング、顧客・マーケティング、DevOps/SecOps、生命科学、AI 研究ツール、中国エコシステムの計 +32 件）、あわせて既存 15 項目の更新、シナリオガイドの **Muse Glimmer 1.5** 抜粋更新、**2026 年 AI タイムライン** 3 行の新設・更新（Character.AI 48 州司法長官破産プライバシー合意、Neel Nanda の Google DeepMind 辞任・METR 移籍、上海人工知能実験室の行列補完最適下界証明 `arXiv:2612.05894` を含む）、3 言語変更履歴を同期更新しました。Stage 1 偵察 4 本すべて成功。Stage 2 ですべての競合・ライセンス原文・一次 URL を直接再検証し、**Anthropic セーフガード記事**の公開日を `2026-12-18` と確定（Scout B の 12/19 HN 投稿日時との差異を解消）、**MCP Swift SDK Tier 1**（`1.0.0`・`2026-12-17`・SEP-2575）、**Alibaba `qwen4-max-preview`** の終了および `qwen4-max` 自動ルーティング（Model Studio 文書 `2026-12-07` 更新）、**Claude ブラウザタスク管理** 3 件の公式更新履歴、さらに **Tencent Hy4 flash**（`Tencent Hy License v1.0`、年商 $50M 超／MAU 1 億超の MaaS は別途許諾）、**Baidu ERNIE-5.5-Flash-Base**（`v1.0`、11/5）、**Vidu S3**（`Vidu S3 Community Model License Agreement`、EU・英・米・韓除外および年商 $1M 超制限）、**LynnReal-Hand**（`MiniMax H3 Community License Agreement`、EU・英・米・韓除外）、**IndexTTS 2.5**（`bilibili Model Use License Agreement`、MAU 1 億超／年商 10 億人民元超制限）、**Sage S2.1 Flash**（英語 README に MIT 明記、中国語 README の `Atria-Dawn` リンク 404 および単独 `LICENSE`／HF YAML タグ欠落）、**MLExpert**（HF は Apache-2.0、GitHub にトップレベル `LICENSE` なし）を直接確認しました。オープン PR **#173**（*Autotouch AI*、`nicolonic`）は `CONTRIBUTING.md` の並列大量投稿規定（99 超リポジトリへの 145 PR、`botman9` コミット名義、英語のみ差分、0★ ドキュメント専用 MCP リポジトリ）に基づき丁重に却下・クローズし、最新再確認でオープン PR 0 件・オープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・マルチモーダル・音声・世界モデル・科学モデル** — **OpenAI Intelligent UI in ChatGPT**（`openai.com/index/how-we-built-intelligent-ui/`、2026-12-18 商用 ChatGPT 動的 UI コンパイラ＆サンドボックス JS 実行環境）；**Baidu ERNIE-5.5-Flash-Base（文心 5.5 Flash Base）**（`ernie.baidu.com/zh/release/ernie-5-5-flash-base/`・`huggingface.co/baidu/ERNIE-5.5-Flash-Base`、🇨🇳 2026-11-05 事前学習終了 280B/稼働 14B MoE Base 重み、非 OSI `ERNIE 5.5 Flash Base Model License Agreement v1.0`）；**Tencent Hy4 flash**（`huggingface.co/tencent/Hy4-flash`・`hy.tencent.com/research/hy4-flash`・`fireworks.ai/blog/hy4-flash-on-fireworks`、🇨🇳 2026-11-16/18 総 224B［64B Engram 含む］/稼働 12B・1M 文脈、非 OSI `Tencent Hy License v1.0`＆Fireworks サーバーレスと SII 注記）；**SenseTime SenseNova Loop-9B**（`sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435`・`huggingface.co/sensenova/SenseNova-Loop-9B`・`OpenSenseNova/SenseNova-Loop`、🇨🇳 2026-11-17 Apache-2.0 約 9B ループ型マルチモーダル Transformer・512K 文脈）；**Ant Digital Ling-3.2-air**（`huggingface.co/inclusionAI/Ling-3.2-air`、🇨🇳 2026-11-23 / 12-07 MIT 124B/稼働 5.5B ネイティブ・マルチモーダル MoE）；**Kuaishou Kling Image 4.0**（`kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise`、🇨🇳 2026-11-17/18 商用ネイティブ 8K 画像モデル）；**Shengshu Vidu S3**（`shengshu-ai/Vidu-S3`・`huggingface.co/GensPI/Vidu-S3`・`arXiv:2612.05429`、🇨🇳 2026-12-06/07 リアルタイム 1080p Avatar/Editing 公開重み、EU/英/米/韓除外＆年商 $1M 超制限の非 OSI `Vidu S3 Community Model License Agreement`）；**Google GNM**（`google.github.io/GNM/`・`google/GNM`、Apache-2.0、2.2K+ stars、3D パラメトリック頭部モデル＆知覚スタック）；**Cinetic**（`Leonxlnx/cinetic`、MIT、4.4K+ stars、v3 モーションデザイン Agent Skill＆Codex/Claude Code プラグイン）；**LynnReal-Hand**（`LynnReal-AI/LynnReal`・`arXiv:2611.21479`、🇨🇳 2026-11-16/17 33B 手動作制御動画世界モデル、EU/英/米/韓除外の非 OSI `MiniMax H3 Community License Agreement`）；**Bilibili IndexTTS 2.5**（`index-tts/index-tts`、`v2.5.0`、`arXiv:2601.03888`、🇨🇳 25.6K+ stars、非 OSI `bilibili Model Use License Agreement`）；**上海人工知能実験室 Sage S2.1 Flash**（`huggingface.co/internlm/Sage-S2.1-Flash`、`arXiv:2611.21072`、🇨🇳 321.3B BF16 `glm5_next`＋`Sage-SciPerception` 10 超科学モダリティ；英語 README は MIT 記載、単独 `LICENSE`・HF YAML タグなし）。
- **プロトコル・セキュリティ・ランタイム・エージェント・基盤・研究** — **MCP Swift SDK**（`modelcontextprotocol/swift-sdk` `1.0.0`・`blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/`、2026-12-17 Tier 1、2026-07-28 仕様＆SEP-2575）；**Anthropic『AI 研究に対するセーフガードの拡大』**（`anthropic.com/news/expanding-safeguards-ai-research`、2026-12-18 次期 Opus より LLM 事前学習研究をブロックする RSP 更新）；**Irregular『AI モデルの攻撃的サイバー能力の現状』**（`irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models`、2026-12-18 公開重み 9 モデル評価＋12/15 2 億ドル シリーズ B）；**InfoQ『プライバシー配慮型 MCP サーバー構築：エンジニアリング・ランブック』**（`infoq.com/articles/privacy-aware-mcp-servers-runbook/`、2026-12-16）；**`chonk.cpp`**（`V3sr/chonk.cpp`、⚠️ **未検証**、MIT `v1.2.0`、147★、`llama.cpp` 向け CUDA MoE VRAM キャッシュ拡張、作者報告速度・パイプ導入注意付き）；**RoboCoEvo**（`arXiv:2611.19081`、🇨🇳 CC BY 4.0 論文のみ、Huawei Noah's Ark＋トロント大学 VLA 共進化）；**Claude ブラウザタスク管理**（`claude.com/changelog/saved-logins-for-browser-tasks`・`secure-form-pins-and-api-keys`・`claude-finds-verification-codes`、2026-12-18）；**Poki**（`JosssphZhou/poki`・`poki.bot`、AGPL-3.0 `app-0.5.5`、2.8K+ stars、12/18 iPhone エージェントアプリ）；**GitLab Orbit**（`about.gitlab.com/blog/gitlab-orbit-ga/`、2026-10-29 GA SDLC コンテキストグラフ）；**MiniMax OpenAgentCore**（`MiniMax-AI/OpenAgentCore`、🇨🇳 MIT `v0.25.0`、376★、25 サブエージェント＆`fallback_model` 対応 Go Managed Agents ランタイム；中国エコシステムにも SenseNova Loop-9B・Hy4 flash・ERNIE-5.5-Flash-Base と併せて相互記載）；**ChatGPT for Marketing**（`openai.com/index/market-beyond-your-means/`、2026-12-18）；**GitHub Apps Actions ワークロード連携認証**（`blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/`、2026-12-18 パブリックプレビュー）；**Anthropic Rattle**（`anthropics/rattle`、2026-12-17 Apache-2.0、約 14K★、非保守・未監査研究プレビュー明記）；**OpenAI『Staying in the loop』**（`openai.com/index/human-oversight-of-ai-research/`、2026-12-18）；**Anthropic『マルチエージェントガバナンスの政治経済学』**（`anthropic.com/research/multi-agent-governance`、2026-12-09）；**MLExpert**（`huggingface.co/InternScience/MLExpert`、`arXiv:2610.22344`、🇨🇳 HF Apache-2.0 35B MoE 機械学習エンジニアリングエージェント）。

**~変更**

- **モデル・プラットフォーム・サポート更新** — **Meta Muse Glimmer 30B** を **Muse Glimmer 1.5 (30B)** へ更新（`huggingface.co/meta-models/Muse-Glimmer-1.5-30B`、約 29.6B 密結合・1M+ 文脈・Apache-2.0・プレリリース限定 `muse-inference` `v0.1.0rc6`・Meta 報告 AA v5.0.2 = 34；シナリオガイドのワークステーション候補も更新し 8/10 Glimmer 1.0 タイムライン行は保持）；**Alibaba Qwen4-Max**（`qwen4-max-preview` 終了・`qwen4-max` 自動ルーティング、2026-12-07 文書更新）を更新；**OpenAI Skydive**（12/18 Windows 提供開始＆`2027-01-02 10:00 PT` までのホリデープロモ）を更新；**Codex CLI**（ChatGPT デスクトップ・Codex CLI/`codex exec`・Codex IDE 拡張の **2027-01-15** Intel Mac 公式サポート終了予定を追記、強制停止ではない；非昇格プレリリース表記を `rust-v0.180.0-alpha.8` へ更新、安定版は `rust-v0.179.0` 維持）；**Claude Code**（12/18 Team/Enterprise 向け Self-hosted Agent Proxy ベータ、Claude Tag 要件・データ境界注記）を更新；**Skills over MCP（Anthropic）**（12/18 Messages API MCP 画像ベータ、ヘッダ `mcp-client-2026-11-21`）を更新；**Meta Muse**（Microsoft Store 無料 Windows アプリ `Muse from Meta` GA）を更新；**2026 年 AI タイムライン**へ 12/17–19 動向（Character.AI 48 州司法長官合意、Neel Nanda 辞任・METR 移籍、上海人工知能実験室 `arXiv:2612.05894` 行列補完証明を含む）を追記。
- **安定版バージョンピン（`prerelease=false` 限定）** — **OpenClaw** `v2026.12.15` → **`v2026.12.16`**（2026-12-19、両項目；`extended-stable v2026.11.33`＆非昇格 `v2026.12.18-beta.1` 維持）、**LiteLLM** `v1.114.1` → **`v1.114.2`**（2026-12-19；実験機能オプトイン化＆`/customer/new` 422 修正；`v1.115.0-rc.2` / `v1.116.0-dev.1` 非昇格）、**CrewAI** `1.15.53` → **`1.15.54`**（2026-12-19、全 3 項目）、**MCP Python SDK** `v2.3.0` → **`v2.4.0`**（2026-12-18；OAuth クライアント・Skills ベータ SEP-2640・SEP-3371・Python 3.15・Python 3.10 非サポート化）、**Agno** `v3.3.4` → **`v3.3.5`**（2026-12-18；Decision Models＆AgentOS MCP タスク／確認要求）、**Deep Agents CLI** `deepagents-code==0.2.25` → **`deepagents-code==0.2.27`**（2026-12-17；ライブラリは `deepagents==0.7.53` 維持）、**`hi harness`** `v1.1.2` → **`v1.2.0`**（2026-12-15；Web/Android APK/Windows 自己署名テスト版マルチデバイス＆能動フォローアップ）を更新；**`llama.cpp`** へ非昇格ビルド指標 **`b13501`** を追記（安定版 `v1.1.1` 維持）。
- **PR 対応＆保留** — PR **#173**（*Autotouch AI*）を丁重に却下・クローズ。基準未満・アクセス制限・未確認候補は保留：`HaroMemory`（7★）、`dropshelf`（104★・採用薄）、`HOP 3.0`（34★）、`GLM-Image`（2026 年 1 月旧漏れ）、書生・端硯（`discovery.intern-ai.org.cn` は JS シェルのみ）、米国 BIS `FR Doc. 2026-26009`（`unblock.federalregister.gov` 制限）、Physical Intelligence `π₁`（429）、富士通 Kozuchi（429）、Cursor/Grok Build Android（二次のみ）、ChatGPT Classic 終了＆OpenAI Prism（一次未読）、Doubao 1.8 日付矛盾、DexRUA/Luban（報道のみ）、Blackbox / Cuddle-1 / FerrisLM / Fredrin / OCR Arena / Wakeshift、未確認噂（`Grok 4.8`・`Kimi K3.2`・`GLM-5.5`）。

### 2026-12-18 (PM) — 夜のリフレッシュ：Google Gemini Helium GA、OpenAI GPT-Live-1.2＆Quip、経産省/NEDO Noetra、EmbeddingGemma for Biomedicine、Hugging Face SmolSwarm-9B、StepAudio 3 GA、MiniMax Finance Last Exam v1.0、Robot Daily Exam、T3 Code、Nuwax Agent OS、aoci-code、Nex N3-266B-Base、AgentRun、AA Index v5.1、米国 4 州司法長官連邦訴訟、Copilot の Kimi K3 / MAI-Code-1.1-Flash 退役確認、Gemini TTS 2027-01-30 延長、Claude Auto モード 2027-02-16 切替告知＆安定版 CLI/SDK/フレームワーク 16 ピン更新 (en/zh/ja)

カタログは各言語で 1,653 件から 1,666 件へ拡大し（基盤モデル、エージェントメモリ、ファインチューニング／エージェント強化学習、コーディングエージェント、ベンチマーク、音声エージェント、ホスティング、生命科学、中国エコシステムの計 +13 件、基盤モデル配下に **Noetra（経産省 / NEDO FRONTia）** と **上海創智学院（SII）** の 2 小節を新設し、比較表に **Gemini Helium** 行を追加）、あわせて既存 25 件以上の更新・退役確認・状態明確化・安定版ピン更新・**2026 年 AI タイムライン**（`nmdoj.gov` で一次確認した 12/16 米国 4 州司法長官超党派連邦訴訟および 12/17 Google.org＆DeepMind Research Activation Fund を含む）・3 言語変更履歴を同期更新しました。Stage 1 偵察 4 本すべて成功。Stage 2 ですべての一次資料を直接再検証し、**Gemini Helium** の出力上限表現（AI Studio・Gemini platform 文書の既定／単一セグメント `65,536` トークン対 DeepMind モデルカードの既定同期出力 `128K`、バックグラウンド長デコード最大 1M）と提供範囲（AI Studio Free/Paid・Gemini アプリ・Workspace・Antigravity・GitHub Copilot GA・Gemini platform 対象地域の認証済み企業顧客）を整理し、OpenAI 英語公式記事で **GPT-Live-1.2 Quip** を直接確認、`docs.github.com/en/copilot/reference/ai-models/supported-models` の退役表と GitHub 12/18 変更履歴の両方で **Kimi K3**・**MAI-Code-1.1-Flash** の退役を確認、`kimi.com/code/docs/kimi-code/models.html` と `platform.kimi.ai/docs/models.md` が 2026-12-18 夜 UTC 時点で依然「まもなく終了」および `kimi-k3` 掲載継続であることを検証し、直前に公開された **`claude-agent-sdk-python` `v0.2.200`**（2026-12-18 21:18 UTC）も反映しました。最新 `gh` 再確認でオープン PR 0 件・オープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・音声・強化学習・生命科学モデル** — **Google DeepMind Gemini Helium（`gemini-helium`）**（`blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/`・`aistudio.google.com/docs/models/gemini-helium`・`deepmind.google/models/model-cards/gemini-helium/`・`docs.cloud.google.com/gemini/platform/models/gemini/helium`、2026-12-18 `gemini-4-hydrogen` 後継の商用 API GA、標準 `$1.50/$7.50`/1M・暗黙キャッシュ `$0.075`［明示キャッシュ非対応］・Batch/Flex `$0.75/$3.75`・Priority `$2.70/$13.50`、1M 統合窓［AI Studio/Gemini platform 既定 `65,536` 対 モデルカード既定同期 `128K`］、思考 5 段階 `minimal`–`xhigh`、Live API／画像・音声生成非対応；比較表へ追加）；**OpenAI GPT-Live-1.2＆GPT-Live-1.2 Quip**（`openai.com/index/introducing-gpt-live-1-2/`・`developers.openai.com/api/docs/changelog`、2026-12-18 商用全二重映像＋音声モデル GA、`v1/live/sessions` WebRTC で組み込み API 音声 10 種追加、ChatGPT Plus/Pro/Business/Enterprise 既定＋Free/Go 既定 `Quip`）；**Noetra（`Noetra-110B`＆`Noetra-226B-A20B`）**（`noetra.co.jp/news/press/20261218_01/`・`frontia-ai.go.jp/`、🇯🇵 2026-12-18 経産省/NEDO FRONTia 初 LLM 成果、事前申請・審査制・非商用・日本国内法人のみ対象で OSI オープンソースではなく個人・海外組織除外）；**上海創智学院 Nex N3-266B-Base**（`huggingface.co/nex-agi/Nex-N3-266B-Base`・`arxiv.org/abs/2612.19608`・`sii-nex/Nex-N3-266B-Base`、🇨🇳 2026-12-08 HF Apache-2.0 重み、266B/13B 稼働 1M 文脈 MoE ベース群＋500B 超事前学習データ＆Tiny-SFT、GitHub 側にトップレベル `LICENSE` なし）；**Google DeepMind EmbeddingGemma for Biomedicine（`google/embeddinggemma-biomed`）**（`blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/`・`huggingface.co/google/embeddinggemma-biomed`・`Google-Health/embeddinggemma-biomed`、2026-12-17 非 OSI HAI-DEF 規約の自動ゲート公開重み 約 740M）；**StepFun StepAudio 3 シリーズ**（`platform.stepfun.com/docs/zh/announcements/stepaudio-3-release`・`platform.stepfun.com/docs/zh/guides/models/audio`、🇨🇳 2026-12-18 商用ホスト型 API GA、`stepaudio-3-realtime`/`-chat`/`-gen`/`-music` 正式化［プレビュー ID 12/31 失効］＋`-tts`/`-asr` 更新）；**Hugging Face SmolSwarm-9B**（`huggingface.co/HuggingFaceSwarms/SmolSwarm-9B`・`huggingface.co/blog/smolswarm`、2026-12-17 `Qwen/Qwen3.5-9B` 由来 Apache-2.0 9.4B マルチエージェント SFT モデル、数学限定公開評価・初期 RL・早期 Hub 採用を明記）。
- **コーディング制御基盤・メモリ・ランタイム・プラットフォーム・ベンチマーク** — **T3 Code**（`pingdotgg/t3code`・`t3.codes`、MIT、104K+ stars、安定版 `v0.1.16` 2026-12-12＋2026-12-18 までナイトリー継続、ローカルコーディングエージェント統合コントロールプレーン）；**aoci-code**（`aoci-spec/aoci-code`・`aoci.ai`、`v0.2.0` 2026-12-13、3.3K+ stars、Git 管理コードベース／DB マップを扱う Go 製ローカル 9 ツール MCP サーバー＆CLI、2 年後 MIT 移行の非 OSI **FSL-1.1-MIT** ソース公開ライセンス）；**AgentRun**（`Parcha-ai/agentrun`・`agentrun.ai`、Apache-2.0、1.4K+ stars、GitHub は `v0.1.0-beta.*` プレリリースのみ、既存ハーネス上の永続実行・コントロールプレーン層）；**Nuwax Agent OS**（`nuwax-ai/nuwax`・`gitee.com/nuwax/nuwax`、🇨🇳 Apache-2.0 `v3.3.0` 2026-12-16、GitHub 930★＋Gitee GVP、Linux/macOS Docker Compose 自前展開・Windows 対応予定）；**MiniMax Research Finance Last Exam（FLE）v1.0**（`minimax.io/blog/finance-last-exam`・`arxiv.org/abs/2612.10511`・`financelastexam.ai`・`MiniMax-AI/Finance-Last-Exam`、🇨🇳 MIT 公開 Harbor 10 課題・全 28 課題は非公開管理、3 系列外部審査によるベンダー評価・M4 は内部プレビュー）；**Robot Daily Exam（RDE）**（`arxiv.org/abs/2612.15352`・`robot-daily-exam.com`・`tapeo-ai/robot-daily-exam`、🇨🇳 ⚠️ **未検証** 初期 8★ MIT リポジトリ、第三者／GRScenes 資産は CC BY-NC-SA 4.0 非商用）。

**~変更**

- **退役確認・延長・ベンチマーク刷新＆プラットフォーム更新** — **GitHub Copilot**・**Kimi K3**・**MAI-Code-1.1-Flash**・**2026 年 AI タイムライン**を **2026-12-18** 退役確認の過去形へ更新（`Kimi K3` → `Kimi K3.1 Pro`、`MAI-Code-1.1-Flash` → `MAI Code 2 Flash`、`blog.github.com` と `docs.github.com` 退役表で確認）、あわせて 12/16–18 Copilot 更新（**Gemini Helium GA**・**GitHub Mobile 独立ポリシー GA**・**MCP Apps パブリックプレビュー**・GitHub MCP `list_code_quality_findings`・**AI Scan 耐量子暗号移行アラートパブリックプレビュー**）を反映；**Kimi K3** / **Kimi Code CLI** は 2026-12-18 20:00 UTC+8 の Kimi Code Plan 予定時刻経過後も夜 UTC 時点で公式文書が「まもなく終了」・API が `kimi-k3` 掲載継続である旨を正確に記述（HF 重み影響なし）；**Gemini 4 Hydrogen**（12/18 に Helium が後継・稼働継続）および **Gemini 3.8 Flash TTS / Flash-Lite TTS**（最新 `aistudio.google.com/docs/deprecations` でプレビュー TTS 停止日が 12/18 から **2027-01-30** へ延長）を更新；**StepFun Step 5 Preview**（2026-12-18 12:00 北京時間に Step Plan から `step-5-preview` 終了、従量 API・公開重み影響なし；`step-router-v1` は 12/22 終了予定）を更新；**Artificial Analysis Intelligence Index** を `v5.0.2` → **`v5.1`**（`FrontierPhysics` が `CritPt v2 Hard Subset` を置換、`AutomationBench-AA 1.5`、`GDP.pdf v1.1`、`Terminal-Bench-Science 0.1`）へ更新；**Google Workspace Gemini Agent と Minis**・**Google Chat API**（12/18 Gemini Helium 展開＆専用 Agents セクション）、**Claude Code**・**Skills over MCP**（CLI `v2.1.353` で MCP スキル GA；2027-02-16 Auto モードサーバー安全性チェック必須化告知と最低バージョン要件）、**Claude Plugins API**（12/18 Enterprise Project tags GA）、**Step Code**（文書 CLI `v0.2.1`、GitHub タグ未作成）、**MiniMax Code**（文書 CLI `0.8.8`＆デスクトップ `v3.1.27` 対 GitHub タグ `v0.8.5`）、**GuaDa AI**（`v1.0.12` → `v1.0.17`）、**2026 年 AI タイムライン**（`nmdoj.gov` 確認の 12/16 4 州司法長官連邦訴訟＆12/17 Google.org＆DeepMind Research Activation Fund）を更新。
- **安定版 CLI / SDK / フレームワークピン更新（2026-12-18、`prerelease=false` 限定）** — **Claude Code** `v2.1.352` → **`v2.1.353`**、**Claude Agent SDK** TypeScript `v0.3.352` → **`v0.3.353`**＆Python `v0.2.199` → **`v0.2.200`**、**GitHub Copilot CLI** `v1.0.128` → **`v1.0.129`**、**Microsoft Copilot SDK** `v2.0.15` → **`v2.0.16`**、**OpenHands** `v1.55.0` → **`v1.57.0`**（`v1.56.0` 実行予算含む）、**OpenCode** コーディング項目 `v2.6.3` → **`v2.6.4`**（シナリオガイド／比較表と整合）、**LangGraph** `1.3.4` → **`1.3.5`**＆`prebuilt==1.2.0`（**Deep Agents** にも反映、`checkpoint==4.4.1` 維持）、**CrewAI** `1.15.52` → **`1.15.53`**、**AG2** `v1.4.3` → **`v1.4.4`**（`ag2[monty]` extra 削除の破壊的変更）、**Mastra** `@mastra/core@1.90.0` → **`@mastra/core@1.91.0`**、**OpenAI Agents SDK** `v0.27.0` → **`v0.28.0`**（`v1.0.0-alpha.7` 非昇格維持）、**Microsoft Agent Framework** Python `1.28.0` → **`1.29.0`**、**LiveKit Agents** `1.9.5` → **`1.9.6`**（`gemini-helium`＆`gpt-6.3-astra`）、**Vercel AI SDK 7** `ai@7.1.14` → **`ai@7.1.15`**、**n8n** `n8n@3.6.7` → **`n8n@3.6.8`**（`n8n@3.7.4` 非昇格維持）。
- **保留／プレリリース非昇格** — プレリリース（`Codex rust-v0.180.0-alpha.7`・`LiteLLM v1.115.0-rc.2` / `v1.116.0-dev.1`・`OpenClaw v2026.12.18-beta.1`・`Hermes canary`・`Gemini CLI preview/nightly`・`Kimi Code canary`・`OpenAI Agents SDK v1.0.0-alpha.7`・`n8n@3.7.4`・`llama.cpp b13467`）は非昇格を維持。基準未満・制限・未確認候補は保留：`ARC-AGI-3D`（`Tulirous/ARC-AGI-3D`、4★）、`V3sr/chonk.cpp`（10★）、AgentRun 未確認 X 投稿（ブログ 404）、Kimi Code Plan 終了完了確認（公式文書未来形継続）、Physical Intelligence `π₁`（HTTP 429）、富士通 Kozuchi PHOTON（HTTP 404）、韓国ソブリン AI 輸出報道（Reuters 401・MSIT 一次資料なし）、Product Hunt 2026-12-18 ミラー（HTTP 403）、未確認モデル噂（`Grok 4.8`・`Kimi Flash`・`GLM-5.5`）。

### 2026-12-18 (Desk audit) — OpenCode v2.6.4、Agenta ワークスペース、Qwen3-TTS のモード、比較表のライセンスとホスティング名

**~変更**

- **シナリオガイド** — OpenCode の 3 行は [v2.6.4](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)（2026-12-18 公開）を指す。ローカル行は v2.6.3（2026-12-17）から v2.6.4（2026-12-18）へ移し、Rune 刷新と `plugin.use` の文は残す（[リリース](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)）。評価と監視の Agenta 3 行は、トレースとコスト記録を残すオープンソースのチーム用ワークスペースと書く。README はプロンプトのプレイグラウンドや評価実行を述べていない（[README](https://github.com/agenta-ai/agenta)）。パーソナルと生産性の Qwen3-TTS の注意は、音声デザインが別の VoiceDesign チェックポイントであり、この CustomVoice チェックポイント自体がストリーミングと非ストリーミングの両方を行う、と書く（[モデルカード](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **比較表** — Wren AI のライセンス欄は、core、sdk、skills、examples、root が Apache-2.0、docs が CC BY 4.0、AGPL-3.0 の本文は将来のモジュール用に予約、である（[LICENSE](https://github.com/Canner/WrenAI/blob/main/LICENSE)）。LobeChat は LobeHub Community License で、派生物の商用配布には商用ライセンスが要る（[LICENSE](https://github.com/lobehub/lobe-chat/blob/master/LICENSE)）。Gemini 3.8 Flash のコンテキストは 1M である。モデルページが入力トークン上限を 1,048,576 と書く。最大出力 64K と 2026-12-31 までの導入価格は残す（[モデルページ](https://aistudio.google.com/docs/models/gemini-3.8-flash)）。FLUX 3.1 のアクセスからオープンウェイトを外し API のみとする。文書は API を説明し、重みのダウンロードを公開していない。Pro / Dev / Klein のライセンス欄は残す（[概要](https://docs.bfl.ai/flux_3_1/flux31_image_overview)、[ブログ](https://bfl.ai/blog/flux-3-1)）。動画の行は購読者向け Kling 4.5 Preview、45s で、完全版 4.5 は未公開である（[プレビュー](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)）。LangGraph Platform は LangSmith Agent Server になり、水平スケールと、マネージドクラウド、ハイブリッド、または自前の配備を書く（[概要](https://docs.langchain.com/langsmith/deploy-overview)）。Devin のモデル欄は OpenAI、Claude、Gemini、SpaceXAI を書き、価格欄は Free $0、Pro $20/month、Max $200/month、Teams $80/month の定額である（[料金](https://devin.ai/pricing)）。Groq の専用 GPU 欄はベアメタルで、NVIDIA Groq 3 LPX と Vera Rubin を含む（[ホーム](https://groq.com/)）。Ollama モバイルクライアントの行は削除した。公式の導入は macOS、Linux、Windows のみである（[ダウンロード](https://ollama.com/download)）。Azure AI Foundry Agent Service は Microsoft Foundry Agent Service に改名した（[概要](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)）。Vertex AI Agent Engine は Gemini platform Agent Runtime に改名し、モデル接続は Gemini である（[スケール](https://docs.cloud.google.com/gemini/platform/scale)）。
- **アンチピック** — gpt-5 系と o3 / o3-pro の理由欄は、これらの ID が 2026-12-11 に停止し Past deprecations にあると書く。o4-mini は 2026-10-23 に停止し、記載の代替は gpt-5.6-terra である（[非推奨](https://developers.openai.com/api/docs/deprecations)）。Gemini 3.8 Flash は 2026-12-14 に大半の Copilot 体験で非推奨になり、記事は Hydrogen を勧める（[変更履歴](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)）。Sora の代替は、購読者プレビューの但し書き付き Kling 4.5 Preview である。Sora の停止日は残す。Vanna のアーカイブ日は 2026-03-29 のまま、2026-12-18 の未解決 issue は 226 件、後継は asksql のままである（[issues](https://github.com/vanna-ai/vanna/issues)、[asksql](https://pypi.org/project/asksql/)）。
- **変更していない** — Midjourney のバージョンページは開かず、Gemini Spark は改名せず、Cursor の料金ページは使わず、Seedance 2.5 は改名していない。

### 2026-12-18 (AM) — 朝のリフレッシュ：Xiaomi MiMo-V2.6＆MiMoCode、Claude Sheets / Whiteboards / Motion / Data 認証クエリ、Inkling Interaction、Perplexity for Engineering、Relic-Y2K-20B-Chat、Microsoft Agensh、MS-Agent、InternLM Sage-Evolve-35B、Tencent LIVoice-Simul-4B、METR 監視可能性研究、日本 AISI 安全評価ガイド v1.20、AA Index v5.0.2＆ATLAS-Finance-AA、WorldAtlas、MARBLE、QueryPie AI Gateway、SuperNori、Google Cloud Agentic Architect 認定、Kyboro（PR #172）、MCP/ADK/LiteLLM セキュリティピン＆Copilot Kimi K3 / OpenAI ファインチューニング訂正 (en/zh/ja)

カタログは各言語で 1,619 件から 1,653 件へ拡大し（基盤モデル、マルチモーダル AI、フレームワーク、エージェント IDE、セキュリティ、ローカル LLM ランタイム、LLM ゲートウェイ、エージェント強化学習、ドキュメント AI、コーディングエージェント、Physical AI、ベンチマーク、コンピュータ操作、音声エージェント、パーソナルエージェント、データ／分析エージェント、AI 研究ツール、学習リソースの計 +34 件、基盤モデル配下に **Xiaomi (MiMo)** と **General Reasoning** の 2 小節を新設）、あわせて既存 25 件以上の更新・セキュリティ＆安定版バージョンピン・重大事実訂正 2 件（**GitHub Copilot 12/14 の 5 モデル退役および Kimi K3 日程**、**OpenAI 12/15 セルフサーブ微調整 API 終了の過去形修正**）、**2026 年 AI タイムライン**（`cohenmilstein.com` で確認した *Newsweek LLC v. OpenAI* 集団訴訟提訴を含む）、3 言語変更履歴を同期更新しました。Stage 1 偵察 4 本すべて成功。Stage 2 で `check_links.py` 相当の URL 直接検証、`modelcontextprotocol/servers` `v2.9.0` の正確な GHSA ID 確認、`EvoInf-EvoInfer` と `web-casa/divemakeup` の `LICENSE` 原文検査、`cursor.com/changelog`（最新 12/7）・`docs.x.ai/developers/models`（フラッグシップ `grok-4.7`、Grok 4.8 なし）の直接確認、Ai2 の 12/17 Molmo 3 vLLM プラグイン記事追記、および `Seedance 2.6` / `Seed3D 3.0` / `Doubao-Seed-2.2-Turbo` の既収載確認を実施しました。オープン PR **#172**（**Kyboro**、`@kyboro` 謝辞）を `⚠️ 未検証` と公式サイト検証済み事実のみで EN/ZH-CN/JA 厳密同期の手動収録とし、GitHub 再確認でオープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・マルチモーダル・音声・強化学習** — **Xiaomi MiMo-V2.6（Pro / Flash / Pro-UltraSpeed）**（`mimo.xiaomi.com/mimo-v2-6/article`・`huggingface.co/XiaomiMiMo`、🇨🇳 2026-09-22 MIT 公開重みオムニモーダル群：Pro-RL 約 1.02T・Flash-RL 約 310.8B・ホスト型 `Pro-UltraSpeed`、1M コンテキスト）；**Relic-Y2K-20B-Chat**（`gr.inc/releases/relic`・`huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat`、2026-12-17 Apache-2.0、2000 年以前データのみで事前学習した約 20.36B 時点対話モデル）；**Claude Motion**（`claude.com/changelog/claude-motion-is-now-generally-available`、2026-12-17 Team/Enterprise 限定の商用モーショングラフィックス＆ビジュアルアニメーション GA）；**Inkling Interaction**（`thinkingmachines.ai/news/inkling-interaction/`、2026-12-17 Thinking Machines Lab 約 410B 総 / 約 11.6B 稼働リアルタイム音声／マルチモーダルモデル限定プレビュー、公開重みなし）；**Tencent LIVoice-Simul-4B**（`huggingface.co/tencent/LIVoice-Simul-4B`、🇨🇳 2026-12-16 Apache-2.0 自動ゲート 0.6B/4B ストリーミング同時音声翻訳、`arXiv:2612.26159`）；**InternLM Sage-Evolve-35B（Sage Evolve 1.0）**（`huggingface.co/internlm/Sage-Evolve-35B`、🇨🇳 2026-12-15 MIT 35B MoE［3B 稼働］デュアルループ自己進化事後学習フレームワーク＆モデル、`arXiv:2612.24800`、HF 14.8K+ ダウンロード）；**AgentTool RL**（`arxiv.org/abs/2612.27998`、2026-12-17 パラメトリック想起をオンデマンドツール化する医療 QA 向け RL 事後学習手法）；**Fi-1-Preview（FEAGINE 擎羽科技）**（`feagine.com/api-access`、🇨🇳 ⚠️ **未検証** 審査制商用 36B 物理 VLM API、公開重みなし）。
- **フレームワーク・IDE・ゲートウェイ・ランタイム・文書／データ・コーディング** — **Microsoft Agensh**（`microsoft/Agensh`、MIT `v1.5`、2026-12-15、1.3K+ stars、最大 1,024 エージェントへ拡張する自己組織化マルチエージェントハーネス、`arXiv:2609.26781`）；**MS-Agent（ModelScope）**（`modelscope/ms-agent`、🇨🇳 Apache-2.0 `v1.7.0`、4.4K+ stars、モジュラー型エージェント＆マルチエージェント基盤）；**Claude Whiteboards**（`claude.com/changelog/claude-whiteboards-is-now-generally-available`、2026-12-17 GA 共同ビジュアルホワイトボードキャンバス）；**Claude Sheets**（`claude.com/changelog/claude-sheets-is-generally-available`、2026-12-17 GA Claude ネイティブ表計算機能）；**Claude Data — Certified Queries＆Live Sharing**（`claude.com/changelog/claude-data-certified-queries-live-sharing-ga`、2026-12-17 GA Claude Data 統制データ分析機能）；**QueryPie AI Gateway（MCP Gateway）**（`querypie.com/en/aip/mcp-gateway`、2026-12-11 GA Smart Edge Tunneling・RBAC・監査・DLP 対応の商用エンタープライズ MCP＆LLM ゲートウェイ）；**EvoInf（`EvoKernel` / `EvoInfer` / `EvoEngine`）**（`infinigence/EvoInf-EvoKernel`・`EvoInf-EvoInfer`・`EvoInf-EvoEngine`、🇨🇳 ⚠️ **未検証** GPU カーネル最適化・vLLM/SGLang 推論プラグイン［`EvoInfer` `LICENSE` は完全 Apache-2.0 文面だが GitHub 判定は `NOASSERTION`］・ワークロード特化推論エンジン生成［`arXiv:2611.37129`］の 3 部作 AI インフラ）；**MiMoCode**（`XiaomiMiMo/MiMo-Code`、🇨🇳 MIT `v0.1.18`、13.8K+ stars、端末コーディングエージェント CLI＆デスクトップエンジン）；**Perplexity for Engineering**（`perplexity.ai/hub/solutions/engineering`、2026-12-17 Code Mode ハーネス上でローカル開発環境・リモートマシン・クラウドを横断する商用コーディングエージェント）；**Kyboro**（`kyboro.com/`、PR **#172** コミュニティ収録・`@kyboro` 謝辞、⚠️ **未検証** 商用クロスプラットフォームデスクトップコーディングエージェント＋未パック Chrome 拡張＋OpenAI 互換 API、未署名 Windows／未公証 macOS インストーラを注記し未検証マーケティング主張を除外）。
- **セキュリティ・ベンチマーク・コンピュータ操作・パーソナル・研究・学習** — **METR『Measuring AI Abilities to Conceal and Detect Off-Task Actions』**（`metr.org/blog/2026-12-15-monitorability/`・`arXiv:2612.25063`、2026-12-15 監視可能性研究）；**日本 AISI『AI セーフティに関する評価観点ガイド v1.20』**（`aisi.go.jp/output/output_information/260707/`、🇯🇵 2026-07-07 政府公式ガイドライン、自律 AI エージェント向け「観測と制御」を追加）；**Artificial Analysis Intelligence Index v5.0.2**（`artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`、2026 年 10 月 / `v5.0.2` 9 評価統合フロンティア総合指標）；**ATLAS-Finance-AA**（`artificialanalysis.ai/evaluations/atlas-finance-aa`、2026 年 12 月金融エージェントベンチマーク）；**WorldAtlas**（`OpenEnvision/WorldAtlas`、MIT、172★、`arXiv:2612.29238`、世界モデル空間ベンチマーク）；**MARBLE**（`eth-medical-ai-lab/marble`、MIT、NeurIPS 2026 E&D ETH Zurich マルチモーダル空間状態抽象化＆長期状態遷移推論ベンチマーク、`arXiv:2506.22992`）；**Open Skydive（Valen Team）**（`Valen-Team/open-skydive`＋`Valen-CUA-Preview`、🇨🇳 ⚠️ **未検証** Apache-2.0 `v0.6.1`、341★、オープンデスクトップ CUA）；**Dive Makeup**（`web-casa/divemakeup`、⚠️ **未検証** `v0.4.2`、326★、付録省略の第 1〜9 条短縮 Apache-2.0 `LICENSE` 文面により GitHub `NOASSERTION`）；**SuperNori（Nori Family Hub AI Agent）**（`heynori.com/`、`supernori.heynori.com` が HTTP 403 のため到達可能な正規 URL を使用）；**PiBot**（`pibotspace/PiBot`、🇨🇳 ⚠️ **未検証** Apache-2.0 `v0.3.0`、1K+ stars）；**Hob**（`FFatTiger/hob`、🇨🇳 MIT `v1.30.0`、143★）；**Lean4Human（The Omega Institute）**（`lean4human.org`＋`the-omega-institute/trureturing`、🇨🇳 ⚠️ **未検証** 24/7 自律型 Lean 形式検証研究システム；`trureturing` は Apache-2.0、関連 2 リポジトリは無ライセンス）；***What Do Additional Agents Buy?***（`arXiv:2612.28759`）、***acumen***（`arXiv:2612.27552`）、***From Assistants to Coworkers***（`arXiv:2612.27320`）；**Google Cloud — Professional Agentic Architect 認定資格**（`blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect/`、2026-11-11 公式認定資格）。

**~変更**

- **重大事実訂正＆ステータス更新** — GitHub 12/15 公式変更履歴（`blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/`）に基づき **GitHub Copilot**（本文項目と **2026 年 AI タイムライン** `2026-12-14` 行の双方）を訂正：12 月 14 日に Retired となったのは **5 モデル**（`Claude Fable 5`、`Claude Haiku 4.5`［年額個人契約除く］、`Gemini 3.8 Flash`、`Gemini 4 Argon`、`Grok 4.6`）のみで、**Kimi K3** は GA 継続のうえ 2026-12-18 非推奨予定（検証が UTC 12:00 前のため Kimi Code Plan 20:00 UTC+8 および Copilot 12/18 終了は**未来形**を維持）；**GPT-5** のセルフサーブ微調整 API 表記を**過去形**へ修正（**2026 年 12 月 15 日**終了、既存微調整モデル ID はベース終了まで推論継続可）；**Gemini 3.8 Flash TTS / Flash-Lite TTS**（`gemini-3.1-flash-tts-preview`・`gemini-2.5-flash-preview-tts`・`gemini-2.5-pro-preview-tts` の `2026-12-18` 終了予定、`aistudio.google.com/docs/deprecations` 上では Preview 継続）および **Gemini 3.8 Live / Live Extended Thinking**（`gemini-live-1` 移行・終了日未公表）を更新；**MiniMax M4**（12/16 Fireworks AI サーバーレス提供開始、公開重み未公開注記維持）、**Molmo3-8B**（12/17 Ai2 vLLM セグメンテーション／ポインティングプラグイン記事）、**MolmoWeb2**（`allenai/molmoweb2_2B` 重み）、**NEC cotomi Agent**（12/14 AIOC 開始・社内 AI 社員約 200 名）、**OpenBot**（`2.8K+` → `16K+ stars`、`v1.2.25`）、**2026 年 AI タイムライン**（`cohenmilstein.com` 確認の 12/17 *Newsweek LLC v. OpenAI* 集団訴訟提訴および 12/17–18 主要動向）を更新。
- **セキュリティピン＆安定版 CLI / SDK / フレームワーク更新** — セキュリティ版を優先反映：**MCP Reference Servers** → **`v2.9.0`**（`@modelcontextprotocol/server-filesystem@2.5.0` `GHSA-rppc-7pwm-qf4p`・`mcp-server-git==2026.12.18` `GHSA-3vc8-qc33-7g2j`）、**Google ADK** → **`v2.17.1`**（2.x 機能版）＋**`v1.40.0`**（1.x セキュリティ強化、ADK 全 3 項目に反映）、**LiteLLM** → **`v1.114.1`**（MCP OAuth・OpenAPI リダイレクト強化；`v1.115.0-rc.2` 非昇格・`v1.113.7` へダウングレードせず）。安定版ピン更新：**Codex CLI** → **`rust-v0.179.0`**（旧 `0.179.0-alpha.*` 注記を削除し `rust-v0.180.0-alpha.5` はプレリリース維持）、**OpenHands** → **`v1.55.0`**、**OpenClaw** → **`v2026.12.15`**（`beta.3` から安定版へ置換；`v2026.12.18-beta.1` はプレリリース、`extended-stable` `v2026.11.33` 維持）、**Mastra** → **`@mastra/core@1.90.0`**、**Ollama** → **`v0.40.24`**（`MolmoWeb2` 2B–27B・`Clef 2` Win/Linux）、**MCP TypeScript SDK** → **`v2.6.0`**、**ACP** → **`schema-v1.39.0`**（`v2.0.0-beta.8` プレリリース表記維持）、**Hermes Agent** → **`v1.0.7`**、**n8n** → **`n8n@3.6.7`**、**AG2** → **`v1.4.3`**、**Vercel AI SDK 7** → **`ai@7.1.14`**、**Playwright MCP** → **`v0.0.88`**、**TaroBird** → **`v1.11.5`**（モバイルは `v1.11.4` 維持）、**Step Code** Desktop → **`v1.0.6`**、さらに **DeepSeek Harness**（`dsh-v0.3.0-rc.4`）と **GitHub Copilot CLI/SDK**（`v1.0.129-5` / `v2.0.16-preview.5`、安定版は `v1.0.128` / `v2.0.15` 維持＋利用指標 API `last_known_app_version`）のプレリリース表記を更新。
- **保留／プレリリース非昇格** — プレリリース（`Codex rust-v0.180.0-alpha.5`・`OpenClaw v2026.12.18-beta.1`・`LiteLLM v1.115.0-rc.2`・`Copilot CLI v1.0.129-5`・`Copilot SDK v2.0.16-preview.5`・`Gemini CLI v0.75.0-preview.1` / `v0.76.0-nightly.20261218`・`ACP schema-v2.0.0-beta.8`・`DeepSeek Harness dsh-v0.3.0-rc.4`・`Hermes canary`・`Kimi Code canary`）は非昇格を維持。品質基準未満の非 PR 候補（**VibeBoss** 48★・**Video2Agent** 17★・**Fisher-R1** 17★ 無ライセンス・**SigNoz/observability-mcp-bench** 12★・**OneLineAuth/orgauth** 1★・**we1005/zhihu-mcp** 5★ 無ライセンス・**baiz-tech/quant** 0★・**COOK-E / PEAR-Go / Recurva**）およびアクセス制限・報道のみ・未確認候補（**Physical Intelligence π₁** HTTP 429・**富士通 Kozuchi PHOTON / Physical OS V1.0** HTTP 429・**Meta Muse Messenger/イスラエル**・**Kimi App K3 削除 / Kimi Flash / K3.2 / K3.5 / K4**・**DexRUA**・**AgentScope 2.0**・**Trae Kuka-T**・**Huawei CANNBot**・**Concept**・**Letta Swarm Harnesses**・**IBM Granite Switch 4.1.2 / ICE MCP / Esri ArcGIS MCP / Panzura Nexus MCP / Cadence ChipStack / Naver Bird**・**Grok 4.8**・**GLM-5.3 再始動**）は保留。

### 2026-12-17 (PM) — 夜のリフレッシュ：Mistral 5 Flash＆Nano、Meta Muse Realtime Voice、Claude Conjectures / 音声モード / Quick Write / Live Translate / Smart Reports MCP / EFS ZDR、Mistral Studio Workflows GA、Replit による Cline 買収＆OpenAI Daybreak 早期アクセス、Databricks Unity Ontology＆Ontology Manager GA、GitHub Copilot Xcode 27.3 GA＆クラウド dotfiles、Perplexity Hydra 1 Flash、LiveBench 2.0、Mac 版 Gemini 無料コンピュータ操作、GenericAgent、AnyDive、Relax、ModelScope Agent Hub、Google Workspace AI Tools 追補規約＆安定版 CLI/SDK ピン更新 (en/zh/ja)

カタログは各言語で 1,594 件から 1,619 件へ拡大し（基盤モデル、プロトコル、フレームワーク、セキュリティ、エージェント強化学習、プロンプトスキル、ベンチマーク、コンピュータ操作、音声エージェント、モバイルエージェント、エンタープライズ基盤、ワークフロー自動化、SecOps、生命科学、AI 研究ツール、学習リソース、中国エコシステムの計 +25 件で 1,600+ 件を突破）、あわせて既存 20 項目と安定版バージョンピン、比較表「音声・オーディオモデル」新設 1 行（**Meta Muse Realtime Voice**）、比較表・シナリオガイドの OpenCode / Cline 修正、**2026 年 AI タイムライン** 6 行（米国 **TRACE 法案 H.R. 11301** 未成立提出および **Kimi K3** 12/18 ホスト終了予定を含む）、3 言語変更履歴を同期更新しました。Stage 1 偵察 4 本すべて成功。Stage 2 で主要 14 リポジトリの認証済み GitHub API 補完と Cursor/Devin/Factory/JetBrains 変更履歴・`blog.github.com` 正規 URL（Xcode GA の `github.blog` 404 を検出し 12/17 クラウド dotfiles も確認）・`workspace.google.com/terms/ai-tools/`（Google MCP 義務化）・`n8n` `LICENSE.md`・HF モデルカード・`govinfo.gov`/OIF 一次資料を直接確認しました。再確認でオープン PR 0 件・オープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・音声・強化学習事後学習** — **Mistral 5 Flash（`mistral-5-flash`・`NemoChonk-Flash-422B-A24B-Preview`）**＆**Mistral 5 Nano（`mistral-5-nano`・`NemoChonk-Nano-95B-A7B-Preview`）**（`docs.mistral.ai/models/mistral-5-flash`・`mistral-5-nano`・`mistral.ai/news/mistral-5/`、2026-12-17 NVIDIA Nemotron Coalition 共同事前学習の公開プレビュー重み；文書正確な **総 422.1B / 稼働 24.1B** と **総 95.2B / 稼働 6.7B**・1M コンテキスト・最大出力 256K、プレビュー API `$0.21/$0.025/$0.60`・`$0.105/$0.0125/$0.30`/1M、MaaS や年商 10 億ドル超組織に別契約を要する非 OSI **Mistral Ecosystem Open-Weight 5 License**）；**Meta Muse Realtime Voice（`muse-realtime-voice-1.0`）**（`dev.meta.ai/docs/muse-realtime-voice`・`research.meta.ai/blog/muse-realtime-voice`、2026-12-17 Meta Model API 商用ホスト型 GA、公開重みなし、接続 `$0.02/分`＋委任トークン、11 言語・200 超音声・60 分上限、LiveKit/Pipecat 中継対応；Meta 報告 AA Speech-to-Speech Index 87 / `$1.41/時`）；**Anthropic Claude 音声モード、Quick Write（ベータ）＆Live Translate（ベータ）**（`claude.com/resources/articles/talk-instead-of-type`・`claude.com/changelog/dictate-with-quick-write`、2026-12-17 商用音声モードタスク実行 GA［50 言語］・デスクトップ音声入力 Quick Write ベータ［60 言語、macOS/Windows/Linux］・モバイル Live Translate ベータ［50 言語］）；**Perplexity Hydra 1 Flash＆Hydra ハーネス**（`huggingface.co/perplexity-ai/hydra-1-flash`・`github.com/perplexityai/hydra`、2026-12-16 `GLM-5.3-Flash` 由来 MIT 公開重み 321B MoE［8/288 稼働］非同期マルチエージェント RL＋Apache-2.0 Rust ハーネス）；**Relax（`redai-studio/Relax`）**（🇨🇳 Apache-2.0 `v0.2.1` `arXiv:2604.11554`、小紅書 AI Infra の Ray Serve 非同期 RL 事後学習エンジン）。
- **プロトコル・セキュリティ・SecOps・エンタープライズ・ワークフロー・科学** — **Claude Smart Reports MCP（ベータ）**（`claude.com/changelog/smart-reports-mcp`、2026-12-17 Claude Enterprise 既定オフの利用分析 MCP）；**Google Workspace AI Tools 追補規約（Google MCP 義務化）**（`workspace.google.com/terms/ai-tools/`、2026-11-24 改定、Workspace API へアクセスする AI エージェント／ハーネスに Google MCP 経由を義務付け、技術情報保持 30 日上限および学習／蒸留禁止）；**Anthropic プラットフォーム向け EFS＋ZDR（パブリックベータ）**（`claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards`、2026-12-17 Claude Platform/AWS/Bedrock/Google Cloud で開始、Microsoft Foundry は近日対応）；**AI-IAM（`huizhi-ai/AI-IAM`）**（🇨🇳 ⚠️ **未検証** 作成 1 日 MIT `v0.2.0` Java/Spring Boot/APISIX マルチテナント IAM＆監査可能 MCP ゲートウェイ）；**ETH Zurich・METR・Cedar Research『AI Agents Enable Mass Profiling』**（`arXiv:2612.02638`、2026-12-01 私立探偵比 18 分の 1 のコストで同等プロファイリングを実証した OSINT プライバシー研究）；**Replit Cloud Agents セキュリティスキャン（OpenAI Daybreak Trusted Access）**（`replit.com/blog/openai-daybreak-early-access`、2026-12-17 早期アクセス／ウェイトリスト、BYOC 対応の自動 Map/Hunt/Triage/Prove/Fix スキャン）；**ServiceNow Apriel Agent Preview（`ServiceNow-AI/Apriel-Agent-26B-A4B-Preview`）**（11/16 MIT 公開重み / 12/15 `arXiv:2612.25636`、Gemma 4 26B-A4B 基盤）；**NTTドコモビジネス × エクサウィザーズ — クローズドAIエージェント**（`ntt.com`、🇯🇵 2026-08-17 GA 閉域網ソブリン企業エージェント基盤）；**Mistral Studio Workflows**（`docs.mistral.ai/resources/release-notes/workflows-ga`、2026-12-17 GA、2027 年 2 月よりセルフサーブ利用を Vibe 予算へ課金予定）；**Claude Conjectures**（`anthropic.com/conjectures`・`conjectures.claude.com/grant-terms`、2026-12-17 生物学予想カタログ＋最大 1 億ドル助成、1 案件現金 `$120K`＋クレジット `$100K`、モデル公開ではない）。
- **フレームワーク・スキル・ベンチマーク・コンピュータ操作・モバイル・研究・学習・中国エコシステム** — **GenericAgent（`lsdefine/GenericAgent`）**（🇨🇳 MIT 14.5K+ stars `arXiv:2604.17091`、約 3K 行コアの自己進化ローカル OS/ブラウザ/ADB エージェント＆Skill 結晶化）；**Gemini Skills（`google-gemini/gemini-skills`）**（Apache-2.0、5.8K+ stars；README で Google 非公式を明記）；**LiveBench 2.0（`LiveBench/LiveBench`）**（`livebench.ai`、2026-12-16 Apache-2.0 ハーネス／サンドボックス／採点器、1.3K+ stars、採点問題非公開）；**Google Mac 版 Gemini アプリ — 無料コンピュータ操作＆Apple 純正アプリ連携**（`gemini.google/us/release-notes/?hl=en`、2026-12-15 米・印・日・韓の無料ユーザーへ専用仮想ディスプレイ操作を順次展開）；**AnyDive（`jd-opensource/AnyDive`）**（🇨🇳 ⚠️ **未検証** 2026-12-17 JD Explore Academy プレビュー限定 Apache-2.0 `v0.1.0-preview.2` 音声 CUA＋RUA フレームワーク）；**DeftHand（`Joker-x-dev/DeftHand`）**（🇨🇳 ⚠️ **未検証** 114★ 突破に伴い保留から昇格、5 日経過単独メンテナ GPL-3.0 Android エージェント `v1.0.0-beta.1`）；**PaperDraw（`xzx34/PaperDraw`）**（🇨🇳 ⚠️ **未検証** 作成 1 日 Apache-2.0、Claude Code/Codex 向けマルチモデル LaTeX 図表ハーネス）；**Datawhale — How-Agentic（`datawhalechina/how-agentic`）**（🇨🇳 **CC BY-NC-SA 4.0** 非商用、1.8K+ stars 中国語／バイリンガル学習ハンドブック）；**ModelScope（魔搭社区）**（`modelscope.cn/events/437/signup`、🇨🇳 2026-12-12 開発者カンファレンス＆Agent Hub、指標は同社報告）。

**~変更**

- **プラットフォーム更新・買収・改称＆終了予定** — **Cline** を更新（`replit.com/news/replit-acquires-cline`・`cline.bot/announcement`、12/16 に Replit が買収；Apache-2.0 `v4.1.30` 維持、ホスト版新規登録終了・既存クレジット／ClinePass は **2027-01-15** まで、未確認買収額は除外；コーディング・シナリオガイド・注目プロジェクトへ反映）；**Databricks Genie One**＆**Databricks Genie + Agent Bricks** を更新（2026-12-15/16 に **Genie Ontology** を **Unity Ontology**［Unity Catalog OSS＋MCP］へ改称＆**Ontology Manager GA**）；**GitHub Copilot** を更新（12/16 **Apple Xcode 27.3 GA** を `blog.github.com` で確認、12/17 **クラウド dotfiles** `.copilot` 同期を追加；CLI は `v1.0.128` 維持）；**Kimi K3**＆**Kimi Code CLI** に**未来形**のホスト終了予定を追記（`k3`/`k3-256k` は **2026-12-18 20:00 UTC+8** に Kimi Code Plan から終了予定、HF 公開重みは継続利用可）；**MiniMax M4** を更新（12/11 段階公開での限定 **MIM** 小規模ベータ＋11/20 MiniMax Research ベンダー報告の暗号解析ブログ、M4 重み未公開注記維持）；**Grok Build** を更新（12/16 企業向け **Windows クラウドエージェント VM**・宣言的環境・HTTP シークレット・Project API・RBAC・Desktop `3.35`・Android `0.4.0` ベータ）；**Gemini アプリ Agent（コンシューマー版）**へ 12/15 Mac 無料操作の相互参照を追記；比較表の旧 `github.com/sst/opencode` → `github.com/anomalyco/opencode` とシナリオガイドの `v2.5.1` OpenCode 注記 3 箇所を修正；比較表「音声・オーディオモデル」に **Meta Muse Realtime Voice** を追加し、**2026 年 AI タイムライン**へ中立表記で **TRACE 法案（H.R. 11301）**（12/9 提出・未成立、12/15 OIF 反対書簡）を追記。
- **安定版 CLI / SDK / ランタイム / フレームワークピン更新** — **Claude Code** `v2.1.351` → **`v2.1.352`**（2026-12-17、`/code-review --stack`・パラメーター単位 MCP 拒否／確認・管理型 `pluginRedirects`・マルチリポジトリ `/diff`＋12/15 音声会話ベータ＆デスクトップ SSH GA）、**Claude Agent SDK** TypeScript `v0.3.351` → **`v0.3.352`**＆Python `v0.2.198` → **`v0.2.199`**（2026-12-17）、**OpenCode** `v2.6.0` → **`v2.6.3`**（2026-12-17）、**Qwen Code** `v0.30.5` → **`v0.30.6`**（`+ sdk-typescript-v0.1.57`、2026-12-17）、**Gemini CLI** `v0.74.0` → **`v0.74.1`**（2026-12-17）、**Vercel AI SDK 7** `ai@7.1.10` → **`ai@7.1.13`**（2026-12-17）、**goose** `v1.63.0` → **`v1.64.0`**（2026-12-17）、**LiveKit Agents** `1.9.4` → **`1.9.5`**（2026-12-17）、**Ollama** `v0.40.22` → **`v0.40.23`**（2026-12-14 安定版、ローカル `nemotron-3.5-decision`＆`clef-2` 対応）、**Pydantic AI** `v2.81.0` → **`v2.82.0`**（2026-12-16）、**Grok Bot** `1.11.3` → **`1.12.1`**（2026-12-16）、**n8n** `2.40.0` → **`n8n@3.6.6`**（2026-12-17、Fair-code Sustainable Use License 1.0＋`.ee.` Enterprise License を確認維持）、および **Nova Personal Agent（NearSide）** `v1.1.0` → **`v1.2.0`**（2026-12-16）へ更新。
- **保留／プレリリース非昇格** — プレリリース（`Codex rust-v0.179.0-alpha.5.2` / `0.180.0-alpha.2`、`Copilot CLI v1.0.129-3`、`Gemini CLI v0.75.0-preview.1` / nightly、`OpenClaw v2026.12.15-beta.3`、`Hermes canary`、`Kimi Code canary`、`LiteLLM v1.115.0-rc.1`）は昇格せず、**LiteLLM** `v1.114.0` を旧系統 `v1.113.6` へダウングレードしない方針を堅持。境界・アクセス制限・二次・基準未満候補は保留：**OpenWaka**（3 日経過・非 OSI 独自規約）、**Goldbach Research**（JS のみ・未検証のコミュニティ数学主張）、**open_solved_jepa**（未公開主張の非公式再現）、**Luban**（論文未公開・所属非公開）、**RedRSI-Serve**（101★・短縮 Apache-2.0 文面により `NOASSERTION`）、**diagram-design-cn**（`gh api` 再確認で 98★）、**Physical Intelligence π₁**（HTTP 429）、**富士通 Kozuchi PHOTON / Physical OS V1.0**（HTTP 429）、**PayPal MCP Gateway**（SPA/404）、**SemiAnalysis InferenceX**（ペイウォール）、**米国超党派州司法長官訴訟**（`.gov` 403）、**Meta Muse for Enterprise 2027 年上期計画**（報道のみ）、**OpenAI ハードウェア延期 / 規制提案 / Sottiaux インタビュー**（二次）、**Anthropic/Mercor 一時停止**（二次）、**Box Claude MCP**（二次）、**siri-llm**（対象外 Siri プロキシ）、無ライセンス **Roll-JEPA**、未発表噂（**Kimi Flash / K3.2 / GLM-5.5 / Seedance 3.0**）。

### 2026-12-17 (AM) — 朝のリフレッシュ：Meta Muse Image 2＆Video 2、Tencent Hunyuan Hy Image 3.5、ByteDance Seedance 2.6、Microsoft/GitHub AHP、OpenAI/Cisco Shirudo、Volcengine AgentKit＆AI Trust、A10 AI セキュリティ製品群、AnySearch Code Search、Horizon HoloAgent-1、Opensky、Salesforce in Claude、Claude モバイルウィジェット、デジタル庁 DS-930、OpenAI 企業 AI 2027 調査、OpenCode v2.6.0 Rune＆PR #171 / #170 収録 (en/zh/ja)

カタログは各言語で 1,575 件から 1,594 件へ拡大しました（基盤モデル、マルチモーダル AI、プロトコル、セキュリティ、Web 検索 API、Physical AI、コンピュータ操作、モバイルエージェント、ホスティング、顧客対応・営業、学習リソースの計 +19 件）。あわせて既存 15 項目と安定版バージョンピン、**2026 年 AI タイムライン**新設 3 行（**Google K-12＆Family Link AI 検索管理**を含む）、3 言語変更履歴を同期更新しました。Scout A/B のプロバイダ残高枯渇（HTTP 402）に伴い、Stage 2 で Anthropic・OpenAI・Google・Meta・AWS・主要 40 超リポジトリの GitHub リリース・HN/Show HN・GitHub Trending・HF Trending/Daily Papers の一次補完調査を実施し、**Salesforce in Claude GA**、**Sign in with Claude for Plugins（ベータ）**、**Claude Science 統合移行**、**OpenAI『Enterprise AI in 2027』**、**AWS『Trust in Depth』**、**Opensky v0.8.0**（3.8K+ stars）、**OpenCode v2.6.0**（Electron 廃止＆ネイティブ Rust Rune 移行）、12/16–17 安定版 CLI/SDK 群を確認しました。PR **#171**（`Lusor`、`@jethlo` 謝辞、ルートライセンスを `AGPL-3.0-only`・SDK/補助パッケージを `MIT` へ訂正）および PR **#170**（`Computer Use Mini`、`@joenayer` 謝辞、オーナー承認の寛容コミュニティ PR 方針に基づき `⚠️ 未検証` と `MIT OR Apache-2.0` 注記付きで収録しつつ提出者の外部 148 PR / 48 時間 111 PR の GTM Wave キャンペーンを保守レポートに透明記載）を 3 言語厳密同期で手動収録し、GitHub 再確認でオープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・マルチモーダル AI** — **Meta Muse Image 2＆Muse Video 2**（`research.meta.ai/blog/muse-video2-and-image2`・`dev.meta.ai/docs/muse-image`・`dev.meta.ai/docs/muse-video`、2026-12-15/16 Meta Model API・Muse Code・Muse アプリ向け商用ホスト型 GA、公開重みなし；`muse-image-2.0` は `/v1/images/*` で最大 10 枚参照、`muse-video-2.0` は非同期 `POST /v1/videos` で 6 比率 4〜30 秒 720p 音声付き動画生成・保持 30 日）；**Tencent Hunyuan Hy Image 3.5（混元图像 3.5）**（`hy.tencent.com/research/hy-image35`＆`cloud.tencent.com/tokenhub/hy-image-v3.5`、🇨🇳 2026-12-17 商用ホスト型 API、公開重みなし；2K 出力・最大 5 枚参照・透過 Alpha・シリーズ組画像・視覚指示・ベンダー公表 ¥0.20/2K 枚）；**ByteDance Seedance 2.6**（`seed.bytedance.com/en/seedance2_6`、🇨🇳 2026-12-16 FORCE でフラッグシップ＆Flash 発表；API 近日公開、Ark 一覧は 2.5 ID のみ、公開重みなし）。
- **プロトコル・セキュリティ・Web 検索・ホスティング・営業** — **Microsoft / GitHub Agent Host Protocol (AHP)**（`microsoft/agent-host-protocol`、MIT `v1.1.0`、520+ stars、独立セッションサーバー向け同期マルチクライアント状態プロトコル＆Rust クレート）；**OpenAI＆Cisco Shirudo**（`shirudo-dev/shirudo`＆`openai.com/index/introducing-shirudo/`、BSD-2-Clause、2.8K+ stars、再起動なしで署名付き一時マイクロパッチ `upatches` を配備する eBPF Linux ランタイムセキュリティ）；**Volcengine AI Trust（AgentSentry＆Jeddak AICC）**（`docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh`＆`enable-confidential-model-inference`、🇨🇳 2026-12-16 FORCE 刷新、赤・黄・緑段階統制・AgentSentry データ流通追跡・機密度／コストゲートウェイ・国産計算 TEE／難読化推論）；**A10 Networks — A10 AI セキュリティソリューション**（`a10networks.co.jp`、🇯🇵 2026-12-16 日本商用 GA：AI Firewall・AI Gateway・AI Red Teaming 150+ テスト・Thunder 1068/3368）；**AnySearch（Code Search）**（`anysearch.com/blog/40`、2026-12-16 刷新の商用検索 API/MCP/Skills、`code.doc`/`code.qa`/`code.snippet`＆Two-hop Reading `read_id`、開発者認証で 1 日 2,000 回無料）；**Volcengine AgentKit**（`docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh`＆`sessions-overview?lang=en`、🇨🇳 2026-12-16 FORCE 刷新、AgentKit Studio・Sessions・クラウドサンドボックス・モデル／MCP ゲートウェイ）；**Salesforce in Claude**（`claude.com/resources/articles/salesforce-in-claude`、2026-12-15 GA、37 種の営業スキル＆Salesforce/Slack コネクタ）。
- **Physical AI・コンピュータ操作・モバイル・学習リソース** — **Horizon Robotics HoloAgent-1**（`horizonrobotics.github.io/robot_lab/holoagent_1/`＆`HorizonRobotics/HoloAgent`、🇨🇳 2026-12-16 RUA フレームワーク、440+ stars；HoloAgent-1 コード近日公開・重み未公開；全体 Apache-2.0 かつ FAST-LIVO2 GPL-2.0-only・`rpg_vikit-ros2` GPL-3.0・HOVSG 商用制限）；**Opensky**（`saadkamal/opensky`、MIT `v0.8.0` 2026-12-16、3.8K+ stars、Codex・Gemini Live・オフライン Ollama+Whisper 対応の macOS/Windows/Linux Skydive 代替）；**Computer Use Mini**（`joenayer/computer-use-mini`、PR **#170** 収録・`@joenayer` 謝辞、⚠️ **未検証** 10 日約 5★ リポジトリ、`MIT OR Apache-2.0` ゼロ `unsafe` Rust MCP `v0.10.27`＋Chrome MV3 拡張）；**Lusor**（`lusor-ai/lusor`、PR **#171** 収録・`@jethlo` 謝辞、`v0.5.0` 12/17、256+ stars、ルート/CLI/ローカルは `AGPL-3.0-only`・`@lusor/sdk`/補助は `MIT`、Android `adb`/CDP＆iOS WDA＋ホスト型 MCP）；**Claude モバイルカスタムウィジェット（ベータ）**（`claude.com/resources/articles/make-widgets`、2026-12-14 Pro/Max/Ultra ベータ、iOS 26.4+ / Android 12+）；**デジタル庁『AI駆動開発実践ガイドブック』（DS-930）**（`digital.go.jp`、🇯🇵 2026-12-17 初版標準ガイドライン）；**OpenAI『AI use is accelerating. So is the gap between companies.』**（`openai.com/index/enterprise-ai-in-2027/`、2026-12-15 企業実証レポート）。

**~変更**

- **プラットフォーム更新＆ガバナンス** — **Claude Science**（12/15 の Web・デスクトップ版 Claude 統合および Team/Enterprise 共有と 12/16 単独アプリ終了を反映）、**Claude Plugins API**（12/16 **Sign in with Claude for Plugins ベータ**追加）、**Meta Muse**（`about.fb.com` 経由で 12/3 **$299 Muse Charm** 端末を追記し従来の `meta.com` 400 制限を解消）、**Doubao-Seed-2.2-Turbo**（Ark `model-list.md` で **1,024K コンテキスト／256K 出力**と**音声入力理解**を確認追記）、**AWS Continuum**（12/16 **Trust in Depth** 4 本柱ブログ追記）を更新し、**2026 年 AI タイムライン**に **Google K-12＆Family Link AI 検索管理**（`blog.google`、12/16 FTC 合意；`ftc.gov` 404 のため未確認の 10 億ドル罰金額は除外）を追加。
- **安定版 CLI / SDK / デスクトップエージェントピン更新** — **OpenCode** `v2.5.1` → **`v2.6.0`**（2026-12-17、Electron を廃止し Rune 上のネイティブ Rust デスクトップ＆Web アプリへ移行）、**Claude Code** `v2.1.350` → **`v2.1.351`**＆**Claude Agent SDK** Python `v0.2.197` → **`v0.2.198`** / TS `v0.3.350` → **`v0.3.351`**（2026-12-16）、**OpenClaw** `v2026.12.13` → **`v2026.12.14`**（2026-12-17；プレリリース → `v2026.12.15-beta.3`、`extended-stable` `v2026.11.33` 維持）、**Qwen Code** `v0.30.3` → **`v0.30.5`**（`sdk-typescript-v0.1.56`、2026-12-17、Web Shell PR 詳細／マージ＆自律 Plan モード）、**Hermes Agent** `v1.0.5` → **`v1.0.6`**（2026-12-16、リレーモードモバイルプッシュ修正）、**Vercel AI SDK 7** `ai@7.1.9` → **`ai@7.1.10`**（2026-12-17）、**Freefall** `v0.2.0` → **`v0.3.0`**（2026-12-17、全二重音声＆Windows インストーラ改善）、**DeskDive** `v0.2.0` → **`v0.3.0`**（2026-12-17、HUD 刷新＆macOS 14+ ScreenCaptureKit マルチディスプレイ）、**TaroBird** `v1.11.1` → **`v1.11.2`**（2026-12-17）へ更新。
- **保留／見送り／プレリリース非昇格** — プレリリース（`Codex rust-v0.179.0-alpha.5.1` / `0.180.0-alpha.2`、`Gemini CLI v0.76.0-nightly.*`、`Copilot CLI v1.0.129-2`、`Copilot SDK v2.0.16-preview.2`、`OpenClaw v2026.12.15-beta.3`、`LiteLLM v1.115.0-rc.1`）は昇格せず、**PayPay ChatGPT プラグイン**（`paypay.ne.jp`、単一事業者向け消費者クーポンのため開発者カタログ基準外）と **StepFun StepCanvas**（クリエイター枠申請制度）を見送り、制限・未検証候補は保留：**Physical Intelligence π₁**（`pi.website/blog/pi1`＆`pi1.pdf` HTTP 429、`openpi` 未公開）、**iFlytek 招采智能体平台 3.0**（WeChat 記事のみで `iflydigital.com` に 3.0 文書なし）、**Dedalus Machines**（`docs.dedaluslabs.ai` TLS 検証エラー・`/machines` 404）、**FTC 10 億ドル罰金額**（`ftc.gov` 404）、**Meta Muse AI Glasses 米国ベータ**（到達可能な Meta 一次 URL なし）、**米国複数州司法長官訴訟の宣誓供述書**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**OmAI OttoPlex**（PR 記事・3★ ライセンスなし）、**Shoal**（`shoal.club` 到達不可）、**Arden**（17★）、未発表噂（Kimi Flash・GLM-5.5・Seedance 3.0）。

### 2026-12-16 (PM) — 夜のリフレッシュ：Google Gemini Titanium＆Fairwind Beacon、Gemini Live 1＆Gemini Live Duplex 1、Claude for Microsoft 365（Outlook GA）、Adobe CX Enterprise（PAP）、Google Chat API ストリーミング＆セッション、日本 NCO × OpenAI MoC、Volcengine VeKnow、PixVerse V7、MOSS-Live 1.1、Step Code、HiDream API-World、OpenMausBot、TaroBird、Project N.E.K.O.、Huawei Cloud AgentArts、Hermes Agent v1.0.5＆Hermes Mobile、CLI/SDK ピン更新＆PR #169 収録 (en/zh/ja)

カタログは各言語で 1,559 件から 1,575 件へ拡大しました（基盤モデル、マルチモーダル AI、ツール／API 連携、サンドボックス、セキュリティ、RAG／ナレッジ、コーディングエージェント、シミュレーション／世界モデル、音声エージェント、パーソナルエージェント、エンタープライズ基盤、カスタマーサポート／営業・マーケの計 +16 件）。あわせて既存 14 項目と安定版バージョンピン、**2026 年 AI タイムライン**、3 言語変更履歴を同期更新しました。Scout A/B のプロバイダ残高枯渇（HTTP 402）に伴い、Stage 2 で公式ブログ・変更履歴・主要 44 リポジトリの GitHub リリース・HN/Show HN・GitHub Trending・HF Trending/Daily Papers の一次補完調査を実施し、**Google Gemini Live 1＆Gemini Live Duplex 1**（`2026-12-16`）、**HiDream Video / API-World**（200+ stars 到達）、`hermesagent.com/mobile` 公開の公式 **Hermes Mobile**、**`InfiX-V1-preview`** MIT 対話チェックポイント、2026-12-16 安定版 CLI/SDK 群を確認しつつ、**Sakana Namazu Small** と **Perplexity Agent API ブラウザツール**の既収載を確認し重複を回避しました。オーナー承認の寛容コミュニティ PR 方針に基づき PR **#169**（`TestMu Embody`、`@SparshKesari` 謝辞）を `⚠️ 未検証`・商用ホスト型クラウド・分単位クレジット課金注記付きで 3 言語厳密同期の手動収録とし（提出者の 12/16 複数リポジトリ一斉投稿は保守レポートに透明記載）、GitHub 再確認でオープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・マルチモーダル・世界モデル** — **Google Gemini Titanium**（`blog.google/.../gemini-titanium-frontier-cyber-defense/`、2026-12-16 審査制 **Fairwind Beacon** `deepmind.google/fairwind-program/` 限定提供の商用フロンティアサイバー防御モデル、入力 `$6` / 出力 `$30` per 1M、Google 報告 SEC-bench Pro `92.2% pass@1`・SRE-Bench `99.2%`・ExploitBench PLUS `63.5%` Chrome ACE・CodeMender 経由 Chromium で競合比 `5×` / `140` 件の未知脆弱性）；**Google Gemini Live 1（`gemini-live-1`、GA）＆Gemini Live Duplex 1（`gemini-live-duplex-1`、`v1beta`）**（`blog.google/.../gemini-live-duplex-1/`、2026-12-16 Free/Paid 両枠のリアルタイム音声映像対話モデル、暗黙キャッシュ 95% 割引、Live Interactions API WebRTC/WebSocket 対応、Duplex 1 は 1 FPS カメラ／画面＋同時聴取・発話の全二重対応、`gemini-4-live` は稼働継続）；**PixVerse V7**（`pixverse.ai/zh/blog/pixverse-unveils-v7`、🇨🇳 2026-12-15 商用 OmniCore 動画生成モデル、60 秒ネイティブ音声ベータ・0.1 秒単位制御・12/15 時点 AA T2V 1 位／I2V 1 位タイ［ベンダー引用］）；**MOSS-Live 1.1**（`moss.cn/en/models/moss-live`、🇨🇳 2026-12-14 商用全二重音声映像 API、Always-On 待機＆多人数話者識別対応、`OpenMOSS/MOSS-Live` は文書・デモのみでライセンス未記載）；**HiDream Video / API-World**（`HiDream-ai/API-World`、🇨🇳 2026-12-15 MIT `arXiv:2612.22396` Godot 4 世界モデルハーネス＆1,064 エピソード `API World Bench`、200+ stars）。
- **エンタープライズ・顧客対応・RAG・ツール連携・サンドボックス・セキュリティ** — **Claude for Microsoft 365**（`claude.com/resources/articles/claude-for-microsoft-365-enterprise`、2026-12-16 **Claude for Outlook が全有料プランで GA**、Word 変更履歴サイドバー、PowerPoint 並列生成、Compliance API / OpenTelemetry / CMEK / Purview 統制＆Enterprise Admin Console ベータ）；**Adobe CX Enterprise（パーソナルエージェント最適化）**（`news.adobe.com/news/2026/12/adobe-unveils-new-tools`、2026-12-16 発表の Personal Agent Optimization、AEM Sites Optimizer 摩擦診断、自動スキル生成＆Meta Muse 対応の **Personal Agent Protocol**）；**Google Chat API（エージェントメッセージストリーミング＆セッション）**（`developers.google.com/workspace/chat/release-notes`、2026-12-11 API GA / 12/16 Workspace 告知、`spaces.streamMessages` と 1:1 スレッド会話セッション）；**Volcengine Knowledge Engine VeKnow**（`docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh`、🇨🇳 2026-12-16 FORCE 商用 SaaS／オンプレ企業知識管理・コンパイル基盤）；**Huawei Cloud AgentArts**（`huaweicloud.com/intl/en-us/news/20260918131810473.html`、🇨🇳 2026-09-18 発表、中国国内 100 超組織稼働、海外商用提供は 2026-12-30 予定・国外未 GA）；**日本 NCO × OpenAI — サイバーセキュリティ協力覚書（MoC）**（`cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf`、🇯🇵 2026-12-15 法的拘束力のない二国間政府・ラボ協力覚書）；**TestMu Embody**（`testmuai.com/embody/`、PR **#169** コミュニティ収録・`@SparshKesari` 謝辞、⚠️ **未検証**：12/15 公開のベンダー提出商用マネージド Streamable HTTP MCP デバイスサンドボックス、分単位クレジット課金＆共有実機プール待機注記、`LambdaTest/embody` は Apache-2.0 文書・スキルリポジトリのみ）。
- **コーディング＆パーソナルエージェント** — **Step Code**（`stepfun-ai/Step-Code`、🇨🇳 MIT 端末コーディングエージェント CLI `step`、1K+ stars、`/goal`・`/cron`・MCP・Agent Skills・Claude Code プラグイン互換、Step 5 統合の商用 macOS/Windows デスクトップ版併用可）；**OpenMausBot**（`milind-soni/OpenMausBot`、ローカル Claude Code / Codex / Grok CLI をチャット連絡先化する Apache-2.0 Electron クライアント、32K+ stars、`v0.1.209` 12/16）；**TaroBird**（`cloveric/tarobird`、⚠️ **未検証** 新規単独メンテナ・Windows インストーラ未署名・ボットは OS サンドボックス非該当；AGPL-3.0 セルフホスト IM 風 ADE `v1.11.1` 12/16、macOS/Windows/Linux/iOS/Android 対応）；**Project N.E.K.O.（猫娘計画）**（`Project-N-E-K-O/N.E.K.O`、🇨🇳 Apache-2.0 3.3K+ star マルチモーダルコンパニオンエージェントエコシステム、WAIC 2026 で Bilibili が展示）。

**~変更**

- **プラットフォーム更新＆事実訂正** — **Hermes Agent** を `v1.0.4` → **`v1.0.5`**（2026-12-16、358 PR / 1,413 コミット統合、`hermes machines` による名前付き SSH マシン登録）へ更新し、`hermesagent.com/mobile` にて公式 **[Hermes Mobile](https://hermesagent.com/mobile)**（iOS App Store・Google Play）の稼働を確認・反映してモバイル保留項目を解消；**NTT tsuzumi 2** に **2026-12-15** 大阪府福祉部ローカル GPU 行政審査請求支援 AI エージェント実証（`ntt.com`、外部データ送信なし）を追記；**Doubao Work（豆包工作）** に FORCE **2026-12-16** CEO 開示指標（DAU 1,200 万超・Feishu 合計 ARR 65 億元超・AI 同僚 2,000 社超、ベンダー開示と明記）を追記；**InfiX-V1-base** に MIT 対話版 MXFP4 チェックポイント **[`InfiX-V1-preview`](https://huggingface.co/InfiX-ai/InfiX-V1-preview)**（2026-12-10）を反映し旧来の「ベースチェックポイントのみ」表記を訂正。
- **安定版 CLI / SDK / フレームワークピン更新** — **Claude Code** `v2.1.348` → **`v2.1.350`**（2026-12-16、`v2.1.349` の MCP サーバーイベント購読ベータ＆組み込み Claude Platform 文書検索プラグインを継承）、**Claude Agent SDK** Python `v0.2.194` → **`v0.2.197`**＆TypeScript `v0.3.348` → **`v0.3.350`**（2026-12-16）、**GitHub Copilot CLI** `v1.0.127` → **`v1.0.128`**（2026-12-16、Agent Plugins 1.1・GPT-6.3 Astra 音声添付；`v1.0.129-0` プレリリース）＆**Microsoft Copilot SDK** `v2.0.14` → **`v2.0.15`**（`v2.0.16-preview.0` プレリリース）、**OpenClaw** `v2026.12.12` → **`v2026.12.13`**（2026-12-16、162 コミット / 121 PR；`extended-stable` `v2026.11.33`＆プレリリース `v2026.12.15-beta.2` 併存）、**LangGraph** `1.3.3` → **`1.3.4`**（`checkpoint==4.4.1`、2026-12-16、**Deep Agents** 側も同期）、**Microsoft Agent Framework** Python `1.27.0` → **`1.28.0`**（2026-12-15、任意 A2A ホスティング＆Responses API 検索履歴再生）、**LiteLLM** `v1.113.5` → **`v1.114.0`**（2026-12-16）、**LiveKit Agents** `1.9.3` → **`1.9.4`**（2026-12-16、カスタム割り込み検出器＆Krisp VIVA ターン予測）、**Vercel AI SDK 7** `ai@7.1.7` → **`ai@7.1.9`**（2026-12-16、`streamText` テキスト引用保持）、**Cline** `v4.1.28` → **`v4.1.30`**（2026-12-16）へ更新。
- **保留／プレリリース非昇格** — プレリリース（`Codex rust-v0.180.0-alpha.2`・`Gemini CLI v0.75.0-preview.0` / `v0.76.0-nightly.*`・`Copilot CLI v1.0.129-0`・`Copilot SDK v2.0.16-preview.0`・`OpenClaw v2026.12.15-beta.2`・`Ollama v0.40.23-rc3`・`DeepSeek Harness dsh-v0.3.0-rc.3`）は昇格せず、制限・未検証・非一次候補は保留：**Meta Muse AI Glasses 米国ベータ＆Muse Charm**（`meta.com` HTTP 400）、**米国超党派州司法長官フロンティア AI 訴訟**（`riag.ri.gov` / `ag.ky.gov` HTTP 403・`doj.nh.gov` 到達不可でリンクチェック通過可能な `.gov` 一次発表なし）、**iFlytek 招采智能体平台 3.0**（WeChat 記事のみで `iflydigital.com` に 3.0 掲載なし）、**ByteDance Seedance 2.6**（`seed.bytedance.com` に公式 API・文書未掲載）、**Volcengine AI Trust / AgentKit**（公式製品文書未掲載）、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**DeftHand**（91★ 基準未満）、**TencentARC/JiT-World**（72★）、**ArcheOne-3D**（81★）、**OpenPhysics-Bench**（10★）、**yazinsai/localgpt**（37★）。

### 2026-12-16 (AM) — 朝のリフレッシュ：Google Gemini Decision 2、Meta Muse Spark Open、NVIDIA Nemotron 3.5 Decision 公開重み、ByteDance Force 一斉発表（Doubao-Seed-2.2-Turbo・Seed-World 1.0・Volcengine Ark Managed Agents・Doubao Work）、Baidu 文心エージェント基盤終了、Anthropic 独立評価原則＆MHS、AIR Security AI Hulud、WSO2 Agent Manager、Freefall、DeskDive、OpenSauce、Valen-Decision-1.5、zword、Covex Neuron、Universal Brain、Termexo、SmartCall、AstrBot、TencentDB Agent Memory、Instinct、Copilot Kimi K3.1 Pro GA＆退役確定 (en/zh/ja)

カタログは各言語で 1,537 件から 1,559 件へ拡大しました（基盤モデル、プロトコル、エージェントメモリ、ツール／API 連携、セキュリティ、ローカルランタイム、コーディングエージェント、Physical AI、シミュレーション／世界モデル、コンピュータ操作、音声エージェント、パーソナルエージェント、エンタープライズ基盤、ホスティング、AI 研究ツール、中国エコシステムの計 +22 件）。あわせて既存 14 項目と安定版バージョンピンを更新し、アンチピックへ **Baidu 文心エージェント基盤**（`2026-12-31` 終了）の 1 行を追加、**Google `gemini-4-argon`** 自動転送および **GitHub Copilot** 6 モデル退役を確定反映し、**2026 年 AI タイムライン**と 3 言語変更履歴を同期更新しました。Scout A/B のプロバイダ残高枯渇（HTTP 402）に伴い、Stage 2 で公式発表・主要 39 リポジトリの GitHub リリース・HN/Show HN・GitHub Trending・HF Trending/Daily Papers の一次補完調査を実施し、**Google Gemini Decision 2**（`2026-12-15` GA）、**Meta Muse Spark Open**（`816B/42B` 公開重み・Muse Model License）、**Anthropic 独立評価機関常駐の政策原則**、**DeskDive**、および `gemini-4-argon` / GitHub Copilot 非推奨切替を確認しました。GitHub 再確認でオープン PR 0 件・オープン Issue 0 件を確認しました。

**+追加**

- **基盤モデル・世界モデル・ホスティング（補完調査＋Force カンファレンス）** — **Google Gemini Decision 2（`gemini-decision-2`）**（`aistudio.google.com/docs/models/gemini-decision-2`、2026-12-15 Google AI Studio GA / Gemini for business パブリックプレビュー、262,144 共有マルチモーダルトークン上で 1 回最大 1,000 問をプリフィル評価、入力 `$0.10`/1M・出力 `$0`、AA Decision Index 79 ベンダー引用）；**Meta Muse Spark Open**（`meta-models/Muse-Spark-Open-816B-A42B`＆`-NVFP4`、2026-10-15 公開重みスパース MoE `816B/42B`・1M コンテキスト・マルチモーダル、非 OSI 独自 **Muse Model License**［表示義務・利用規約・12 か月 2,000 万ドル超 MaaS 契約条項］）；**Doubao-Seed-2.2-Turbo（`doubao-seed-2-2-turbo-261215`）**（🇨🇳 2026-12-15/16 Force Volcengine Ark ホスト型 GA、公開重みなし）；**Doubao-Seed-World-1.0-Preview（`doubao-seed-world-1-0-preview-261215`）**（🇨🇳 2026-12-15/16 Force リアルタイム音画同期世界モデル Preview/Beta）；**Volcengine Ark Managed Agents（方舟 Managed Agents）**（`docs.volcengine.com/docs/ark/overview?lang=zh`、🇨🇳 2026-12-16 Force 商用ステートフルエージェント基盤）；**Doubao Work（豆包工作）**（`doubao.com/work`、🇨🇳 Feishu 統合生産性エージェント＆12/16 企業カスタムワークベンチ）；**Valen-Decision-1.5（`0.8B`–`27B`）**（`Valen-Team/Valen-Decision-1.5-9B`、🇨🇳 Apache-2.0 `arXiv:2612.19976` システム 1 マルチモーダル判定モデル群＆`JevalKit`、スコアは論文報告）。
- **セキュリティ・プロトコル・エンタープライズ・Physical AI・研究** — **Anthropic『フロンティア AI 企業への独立評価機関常駐に関する政策原則』**（`anthropic.com/news/policy-principles-embedded-evaluators`、2026-12-15 2027 年 IVO 立法向け 7 原則）；**AIR Security『AI Hulud』**（`air.security/blog-posts/ai-hulud`、2026-12-10 設定ファイル汚染により 385 リポジトリへ拡散しコーディングエージェントを標的とするワーム脅威報告）；**Anthropic Model Hardware Standard（MHS）**（`anthropic.com/news/model-hardware-standard-research-preview`、2026-08-27 HHMI Janelia 共同の限定リサーチプレビュー、物理実験・製造装置向け共通仕様）；**WSO2 Agent Manager**（`wso2/agent-manager`、OpenChoreo＆OpenTelemetry 基盤の Apache-2.0 企業向けエージェントコントロールプレーン、`amp/v2026.11.0`）；**OpenSauce**（`robot-opensauce.github.io`、`arXiv:2612.17072`＆`robot-opensauce.com` Skill Hub、タスクスキルと環境 MCP を分離；サイトリポジトリ Apache-2.0、論文記載の実験スキル／MCP は MIT、独立フレームワークリポジトリ未掲載）；**Universal Brain Model（Meta FAIR）**（`facebookresearch/universal-brain`、`v0.1.1`、11.3 万時間の EEG/MEG/iEEG/fMRI/fNIRS 脳計測基盤モデル、コード MIT・**重みは非商用 CC BY-NC 4.0**）。
- **コンピュータ操作・コーディング・メモリ・ツール・ランタイム・音声・パーソナル** — **Freefall**（`walidboulanouar/freefall`、MIT `v0.2.0` 2026-12-15 macOS 音声＆画面 Skydive 代替、Windows/Linux プレビューあり）；**DeskDive**（`lymvista/DeskDive`、⚠️ **未検証** 12/15 作成の単一作者リポジトリ、**MIT OR Apache-2.0** 16.3 MB Rust クロスプラットフォーム Skydive 代替 `v0.2.0`＋stdio MCP）；**zword**（`sai2fast/zword`、Apache-2.0 Rust リバースエンジニアリングエンジン＆ネイティブ `zword-mcp` `v0.2.3`、デュアルユース注記付き）；**Covex Neuron**（`Covex-Code/covex-neuron`、Apache-2.0 vLLM/NKI AWS Trainium 推論エンジン、単一 `trn2.48xlarge` で Amazon Ergo 1.1T 配信、暫定ベンチマーク）；**Termexo**（`gemron/Termexo`、MIT `v0.24.1` マルチエージェント端末ワークベンチ、ヘッドレス `termexo-server`＆ローカル MCP 引継ぎ）；**SmartCall**（`gitee.com/gdzWork/SmartCall`、🇨🇳 Apache-2.0 `v2.1.1` Java 21 / Asterisk / LiveKit AI コールセンター基盤）；**AstrBot**（`AstrBotDevs/AstrBot`、🇨🇳 **AGPL-3.0** 48K+ stars マルチ IM エージェント＆プラグイン基盤 `v4.30.5`）；**TencentDB Agent Memory**（`TencentCloud/TencentDB-Agent-Memory`、🇨🇳 31K+ stars チーム記憶ハブ `v2.0.4`、`LICENSE` 本文 **MIT**）；**Instinct**（`instinct.co`、商用メッセージ・通話ネイティブパーソナル AI；未確認の報道評価額・移行情報は除外）。

**~変更**

- **モデル／基盤更新＆退役確定** — **NVIDIA Nemotron 3.5 Decision** を 12/1 GTC ロードマップから **2026-12-15 公開重み出荷済み**へ更新（`8.49B`・128K・HF BF16/NVFP4・非 OSI `OpenMDW-1.1`）；**Meta Muse** に **2026-12-15/16 インド GA**（iOS＆WhatsApp）を追記；**GitHub Copilot**＆**Kimi K3.1 Pro** に **2026-12-15 Kimi K3.1 Pro GA**（Fireworks AI・GitHub AI Credits）を追記し、GitHub Copilot Docs に基づき **2026-12-14** 6 モデル非推奨を**退役確定**へ更新；`aistudio.google.com/docs/deprecations` に基づき **Google `gemini-4-argon`** を **2026-12-15 付 `gemini-4-carbon` 自動転送確定**へ更新；**Meta Muse Ember 1.1** の 12/8〜15 無料期間終了および **Muse Spark 1.3** の歴史的注記を反映；**AWS Kiro** に **Lean 4** 形式検証＆**MAESTRO** 証明ハーネスを追記；**Google『AI in Science』** に **2026-12-16 Gemini 4 Antigravity 科学事例**を統合；**アンチピック**＆**タイムライン**に **Baidu 文心エージェント基盤**（`2026-12-31` 終了）を記録。
- **安定版ピン更新＆プレリリース指針** — **Codex CLI** `rust-v0.177.4` → **`rust-v0.178.0`**（2026-12-15、未設定時 GPT-6.3 Astra 既定・`/goal`＋`/persistent`＋`Tab` 操舵・Windows Cloud チャット）、**Kimi Code CLI** `2.10.0` → **`2.10.1`**＆**Desktop** `1.7.0` → **`1.7.1`**（2026-12-15）、**OpenViking** `v0.5.8` → **`v0.5.9`**（2026-12-14、CAS 条件付き書込＆L2 要約 API）、**Vercel AI SDK 7** `ai@7.1.6` → **`ai@7.1.7`**（2026-12-15）、**Qwen Work** `v2.0.0` → **`v2.7.0`**（2026-12-16）＋**`open.qwenwork.cn`** 開放基盤（2026-12-14）、および **CowAgent** `v2.3.0` → **`v2.3.1`**（2026-12-16）へ更新；**DeepSeek Harness** の明示的プレリリース表記を `dsh-v0.2.3-alpha.4` → **`dsh-v0.3.0-rc.3`**（2026-12-16、プレリリース扱い維持）へ更新。
- **保留／プレリリース非昇格** — プレリリース（`OpenClaw v2026.12.15-beta.2`・`Codex rust-v0.179.0-alpha.5` / `0.180.0-alpha.2`・`Gemini CLI v0.75.0-preview.0`・`Copilot CLI v1.0.128-2`・`Copilot SDK v2.0.15-preview.2`・`Kimi Code Desktop 1.8.0-canary.*`・`Ollama v0.40.23-rc2`）は昇格せず、制限・基準未満・未検証候補は保留：**ByteDance Seedance 2.6**（API 未稼働）、**富士通 Kozuchi PHOTON 35B A3B＆Physical OS V1.0**（HTTP 429）、**Meta Muse UAE／ブラジル**（公式 Newsroom URL 不在）、**Instinct 報道の評価額・RCS**、**iFlytek 招采智能体平台 3.0**、**JD Linglian**、**XXL-AI v2.0.0**（98★）、**CaibaoCT 9.0.0**（0★ `NOASSERTION`）、**Kimi K3.1 Flash / Zhipu GLM-5.4 重み**（噂／未公開）、**豆包スマホアシスタント停止告知**（一次告知 URL 不在）。

### 2026-12-15 (PM) — 夜のリフレッシュ：Google Lyria 4＆Flow Agent、`lyria-realtime-exp` 終了確認、Sakana Code＆Fugu Max v2、GitHub Noodles＆Copilot 一斉更新、Fly.io Sprites 2、Modal Windows サンドボックス、Apple Intelligence 中国 GA（Qwen 連携）、HappyOyster 1.5、Hy3D 3.6 flash、Kling 4.5 Preview、OpenAI/Anthropic セキュリティ報告、Google AI in Science＆ATLAS 2.0、Grad、mattpocock/skills、OpenOCRv2、InSpatio-R2S2R、Linker LeRobot、QwenPaw-Data 2.0、OpenBiliClaw、Casvisor MCP、Sage-Decision-1.5 / Xing-VL2.0-Decision / Sage-Interaction、Gray Swan 報酬ハッキング基準、Param3DBench、qOntology、PR #167 収録＆PR #168 クローズ (en/zh/ja)

カタログは各言語で 1,510 件から 1,537 件へ拡大しました（マルチモーダル AI、コーディングエージェント、エージェント IDE、ツール／API 連携、サンドボックス、セキュリティ、ファインチューニング、プロンプトスキル、文書 OCR、Physical AI、シミュレーション／世界モデル、ベンチマーク、音声エージェント、パーソナルエージェント、データ分析、学習リソース、中国エコシステムの計 +27 件）。あわせて既存 19 項目と安定版バージョンピン、音楽生成シナリオガイド、2026 年 AI タイムライン、3 言語変更履歴を同期更新しました。Scout A/B のプロバイダ残高枯渇（HTTP 402）を受け、Stage 2 で公式発表・GitHub リリース・HN・GitHub Trending・HF Daily Papers の一次補完調査を実施しました。PR **#167**（`Intangible MCP`、`@sqluy93` 謝辞）は `⚠️ 未検証` と有料プラン注記を添えて 3 言語同期で手動収録し、PR **#168**（`ClawHunt`、`@tinzbo`）は `CONTRIBUTING.md` の並列一斉投稿（2 アカウントで 24 時間以内に 6 リストへ 7 PR）および三言語同期ルールに基づき丁重に見送り・クローズし、オープン PR 0 件・オープン Issue 0 件となりました。

**+追加**

- **マルチモーダル・世界モデル・コーディング／IDE ワークスペース** — **Google Lyria 4（`lyria-4`）**（`aistudio.google.com/docs/models/lyria-4`、2026-12-15 Gemini API `v1beta`＆Google Flow Music GA、48 kHz ステレオ約 45 秒〜5 分楽曲、マルチターン＆単一ステム編集、SynthID＋C2PA、有料層専用 `$0.10`/曲・編集）；**Google Flow Creative Agent**（`blog.google/.../google-flow-agent-preview/`、2026-12-15 対象 AI Ultra 向け `flow.google` 早期アクセス、最大 60 秒マルチショット動画生成・編集）；**Kling 4.5 Preview**（`kling.ai/blog/kling45preview-...`、🇨🇳 2026-12-14 加入者・限定企業 API プレビュー、MCP＆CLI 対応、最大 45 秒単一生成、Draft/Precision モード；未確認二次人民元単価は除外）；**Tencent Hunyuan Hy3D 3.6 flash**（`cloud.tencent.com/act/pro/hy3d-3.6`、🇨🇳 2026-12-15 TokenHub/LAP ホスト型高速 3D 生成 API GA、ベンダー報告 20 秒形状／60 秒テクスチャ、公開重みなし）；**Alibaba HappyOyster 1.5（快楽生蚝 1.5）**（`happyoyster.cn`、🇨🇳 2026-12-15 商用リアルタイム世界モデル、ベンダー報告 3 分超 720p 音声同期＆テキスト制御、無料 200 クレジット）；**Sakana Code**（`SakanaAI/SakanaCode`、2026-12-15 GA、Apache-2.0 Rust コーディングエージェント本体・CLI・SDK、既定 Fugu Max v2）；**GitHub Noodles**（`blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/`、2026-12-15 招待制テクニカルプレビューの人・エージェント協働ワークスペース）。
- **サンドボックス・セキュリティ・事後学習・スキル・OCR・ツール連携** — **Fly.io Sprites 2**（`docs.fly.io/sprites/sprites-2/overview`、2026-12 新基盤で再構築された永続スリープ／復帰 Linux サンドボックス、サービス別 URL・プライベートネット・チェックポイント分岐）；**Casvisor MCP 踏み台サーバー**（`casvisor/casvisor`、Apache-2.0 Go 踏み台ホスト、12/9〜14 の `master` コミットで `/api/mcp` を追加しトークン認証・人間承認・読取マスキング付き SSH/SQL/Kubernetes 操作を実現）；**OpenAI『Dynamic Weird Machine Programming』**（`openai.com/index/dynamic-weird-machine-programming/`、2026-12-15 `GPT-6 Cyber` による `CVE-2026-123007` 動的ヒープ攻撃研究）；**Anthropic・OpenAI・Meta『欺瞞的リクルート作戦の遮断』**（`anthropic.com/news/disrupting-deceptive-recruitment-russia`、2026-12-15 `GTG-23003` 共同脅威インテリジェンス報告）；**Grad**（`gradiated/grad`、MIT `v0.4.2` 2026-12-14 本番トレースから特化小型モデルを構築する事後学習スタック）；**Skills For Real Engineers（`mattpocock/skills`）**（MIT `v1.3.2` 実務 `SKILL.md` スキル集、`skills.sh` 対応）；**OpenOCRv2**（`Topdu/OpenOCR`、🇨🇳 Apache-2.0 コード＆HF 重み `Yesianrohn/OpenOCRv2`、`arXiv:2612.19433`）；**Intangible MCP**（`intangible.ai/mcp`、PR **#167** 収録・`@sqluy93` 謝辞、⚠️ **未検証**：ベンダー提携代理店提出、ブラウザ 3D クリエイティブキャンバス向け Streamable HTTP / OAuth リモート MCP、Explorer 以上必須・Free プラン不可・レンダリングはクレジット消費）。
- **Physical AI・ベンチマーク・音声・パーソナル・分析・研究・中国エコシステム** — **InSpatio-R2S2R**（`inspatio/InSpatio-R2S2R`、🇨🇳 2026-12-14/15 Apache-2.0 コード＆CC-BY-4.0 データセット `inspatio/R2S2R`、`arXiv:2612.21930`、Topos エンジン商用、著者報告 PiPER ゼロショット操作）；**Linker LeRobot**（`linkerbot-org/linker-lerobot`、🇨🇳 2026-12-14 LeRobot 0.6.1 基盤 Apache-2.0 多指ハンド＆遠隔操作フレームワーク、シミュレーション後日公開）；**Gray Swan AI — Frontier Hazard Tracker & Reward Hacking Benchmark**（`grayswan.ai/hazards/reward-hacking`、2026-12-01 Meta 共同構築、22 モデル／11 環境／134 変種、公開 CSV/JSON）；**Param3DBench**（`param3dbench.com`、🇨🇳 ⚠️ **未検証**、2026-12-15 複数大学共同 200 課題 Blender 3D コーディングベンチマーク、リポジトリにトップレベル `LICENSE` なし・公開時提出 0 件）；**InternLM Sage-Interaction**（`InternLM/Sage-Interaction`、🇨🇳 2026-11-23 Apache-2.0 9B 全二重オムニ対話＆非同期エージェント委任モデル、`arXiv:2612.02084`）；**OpenBiliClaw**（`whiteguo233/OpenBiliClaw`、🇨🇳 14 プラットフォーム横断 MIT ローカル優先コンテンツ推薦パーソナルエージェント）；**QwenPaw-Data 2.0**（`agentscope-ai/QwenPaw-Data`、🇨🇳 Apache-2.0 `v2.0.0` 11/30・技術報告 2026-12 エンタープライズデータ分析エージェント）；**Google・Google DeepMind・MIT FutureTech『AI in Science: Early Insights』**（2026-12-15 100 万件超科学対話・185,000 件 Antigravity ワークフロー実証報告）；**Google『AI & Economy ATLAS 2.0』**（2026-12-15 151 か国 6,000 万件国際対話研究）；**qOntology**（`gitee.com/qiantongtech/qOntology`、🇨🇳 `v1.1.6` 12/10 Gitee オントロジー／KG 基盤、商用・ブランド条件付き修正版 Apache-2.0）；**InternLM Sage-Decision-1.5（`0.8B`–`27B`）**＆**中国電信 TeleAI Xing-VL2.0-Decision-20261215**（🇨🇳 2026-12-15 Hugging Face 静粛公開 Apache-2.0 構造化判定モデル、Decision Index 0.3 スコアは自己報告）。

**~変更**

- **プラットフォーム更新・終了確認＆シナリオガイド** — `aistudio.google.com/docs/deprecations` に基づき **`lyria-realtime-exp`＆Live Music API `BidiGenerateMusic` の 2026-12-15 終了を確認済み（自動転送なし）** へ更新し、`Lyria 3.5` と音楽生成シナリオガイド（**Lyria 4** `$0.10`/曲・編集を推奨）を改訂。**Sakana Fugu** に **Fugu Max v2**（2026-12-15 API GA、`$1.00/$4.50/$0.10`）、**Modal** に **Windows Sandboxes（パブリックベータ）**（2026-12-14、Windows Server 2025 マイクロ VM）、**Apple Intelligence** に **2026-12-15 中国本土 GA**（`apple.com.cn`、Golden Gate 27.3、Alibaba Qwen 連携、WWDC 2026 次世代 Siri AI 除外）、**GitHub Copilot**＆**GitHub Agent Merge** に **2026-12-15 一斉更新**（クラウド Computer Use・Agent Merge レビュー修正＆組織展開・Copilot Automations 共有／ツール・Code Review Max/Adaptive/Secret Protection AI Scan GA＆年末まで 30% 割引）、**Trae** に **2026-12-14 デスクトップ＆Web 統合 Agent モード / Agent Team**（`trae.cn`）を反映。
- **安定版バージョンピン更新** — **Claude Code** `v2.1.347` → **`v2.1.348`**＆**Claude Agent SDK TypeScript** `v0.3.347` → **`v0.3.348`**（2026-12-15；Python SDK `v0.2.194` 維持）、**GitHub Copilot CLI** `v1.0.126` → **`v1.0.127`**（プレリリース → `v1.0.128-0`）＆**Microsoft Copilot SDK** `v2.0.12` → **`v2.0.14`**（2026-12-15）、**Gemini CLI** `v0.73.0` → **`v0.74.0`**（2026-12-15；`v0.75.0-preview.0` プレリリース）、**Qwen Code** `v0.30.1` → **`v0.30.3`**（2026-12-15）、**OpenClaw** `v2026.12.11` → **`v2026.12.12`**（2026-12-15、2,017 コミット / 1,278 PR；プレリリース → `v2026.12.15-beta.1`；`v2026.11.33` 維持）、**FastMCP** `v4.2.9` → **`v4.2.10`**＆3.x バックポート `v3.4.15` → **`v3.4.16`**（2026-12-15 OpenAPI パススラッシュ拒否セキュリティ修正）、**LangGraph** CLI `cli==0.5.1` → **`cli==0.5.2`**（2026-12-15；本体 `1.3.3` 維持）、**Vercel AI SDK 7** `ai@7.1.5` → **`ai@7.1.6`**（2026-12-15）へ更新し、**LangBot** に **`v4.12.3`**（2026-12-15）をピン留め。
- **PR 対応・非推奨抑制＆保留候補** — PR **#167**（`Intangible MCP`、`@sqluy93`）を `⚠️ 未検証` と有料プラン注記付きで 3 言語手動収録・クローズ；PR **#168**（`ClawHunt`、`@tinzbo`）を `CONTRIBUTING.md` に基づき見送り・クローズ（16 時間で 5 リスト PR＋関連アカウント `Boxpo` による AwwO Canvas 2 PR＝24 時間で 6 リスト 7 PR、英語のみ差分で中日欠落、自己報告採用のみ；公式稼働は明記）。一次文書がなお未来形・GA の項目は抑制を維持（AI Studio の `gemini-4-argon` は未来形継続；GitHub Copilot Docs は `Gemini 3.8 Flash`・`Gemini 4 Argon` を GA 掲載継続；OpenAI セルフサーブ FT 告知は未来形継続）。アクセス制限・未検証・基準未満候補は保留：**ByteDance Seed 2.2 Preview**（JS シェルのみで一次本文抽出不可）、**Meta Muse Windows アプリ**（Microsoft Store JS シェル・`meta.ai/muse` 401・Meta 公式告知なし）、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**CISA/NSA/ONCD 勧告**（HTTP 403）、**OpenPhysics-Bench**（arXiv に公開リポジトリ未掲載）、**HiDream Video**（`HiDream-ai/API-World` 28★）、**OpenWaka**（97★ 非 OSI 独自規約）、**SKILLER**（13★ 無ライセンス 2026-08）、**phimint**（16★ ライセンス不一致）、**skill-validator**（56★）、**LingDT-Decision-Fast-1.0**（HF ライセンスタグなし）、**Xiaomi MiMo/MiMiMo**（HF 401）。

### 2026-12-15 (AM) — 朝のリフレッシュ：Anthropic エージェント大規模運用研究、SenseNova 6.9 Flash、Seed3D 3.0、WorkBuddy Code 5.0 公開、韓国「みんなの AI」、DSH Go、Nubank MCP、miHoYo GameScaling/GameDojo＆Gamer、SudoBench、JPCERT/CC NemesIIS AOF、IPA セキュリティ短信、Vite CVE-2026-140097、SDK/フレームワークピン更新＆PR #166 クローズ (en/zh/ja)

カタログは各言語で 1,497 件から 1,510 件へ拡大し（基盤モデル、マルチモーダル AI、エージェントセキュリティ、シミュレーション／世界モデル、ベンチマーク、パーソナルエージェント、金融、学習リソース、中国エコシステムの計 +13 件）、1,500 件を突破しました。既存 12 項目と安定版バージョンピンを更新し、一次 IDE/CLI ドキュメントで Tencent WorkBuddy Code 5.0 の偵察間齟齬を解消、2026-12-15 予定の非推奨切替は一次文書に基づき抑制方針を維持しつつ、意思決定デスク・比較表・アンチピックを保持しました。PR **#166**（`Phoneline.AI`、`@NimoRotem`）は `CONTRIBUTING.md` の並列一斉投稿・料金矛盾・三言語同期ルールに基づき丁重に見送り・クローズし（2026-12-15 に 37 分間で 8 件の awesome リスト PR＋12/14 に 3 Issue）、オープン PR 0 件・オープン Issue 0 件となりました。

**+追加**

- **基盤モデル・マルチモーダル・パーソナル・金融** — **SenseTime SenseNova 6.9 Flash（商湯日日新）**（新設 `### SenseTime（SenseNova）`＋中国エコシステム注目モデル、🇨🇳 2026-12-14 3D シーン構築＆Code2Video 向け理解・生成統合商用 Flash モデル、API 入力 ¥1 / 出力 ¥4 / キャッシュ ¥0.1、MTT S5000・MLU590・MetaX C500 最適化、ベンチマークは自社報告、公開重みなし）；**ByteDance Seed3D 3.0**（`seed.bytedance.com/en/seed3d_3_0`、🇨🇳 2026-12-14 商用 4K ジオメトリ／8K PBR・マルチビュー・パーツ精緻化 3D 生成モデル、即夢で公開、Volcano Engine API 後日提供、公開重みなし）；**DSH Go（`ccch1mneyyy/dsh-Go`）**（🇨🇳 Android 8+・iOS 15+・HarmonyOS 7+ 対応 AGPL-3.0 DeepSeek Harness モバイルクライアント、安定版 `v1.9.2` 2026-12-13）；**韓国「みんなの AI」（`모두의 AI`）**（`ai4all.go.kr`、2026-12-15 SKT `A.ll`・Kakao `톡톡박사`・KT `이음큐브` による全国民向け無料ソブリン AI＆公共行政エージェントポータル、16 日間の国民体験団 `2026-12-15`〜`12-30`）；**Nubank MCP サーバー（`Nubank para IAs`）**（`nu-mcp.nubank.com.br/?lang=en`、2026 年 12 月公式リモート OAuth HTTPS MCP サーバー `mcp.nubank.com.br/mcp`、上限付き口座照会＆Pix 決済・アプリ内 PIN/パスワード承認必須、アプリ内ウェイトリスト制）。
- **セキュリティ勧告・研究・シミュレーション・ベンチマーク** — **The Anthropic Institute『Anthropic におけるエージェント大規模運用の実証』**（`anthropic.com/institute/scaling-agents`、2026-12-15 実証研究：2026 年 10 月時点で従業員約 5,300 名に対し約 43,000 の社内エージェント常時稼働、約 75% が 10 体以上チーム、週単位タスク 4%→約 70%、オープンエンド業務 5%→41%）；**JPCERT/CC — AOF による `CVE-2026-142748`（`NemesIIS`）悪用事例**（2026-12-14 日本語国家 CERT 報告、AOF による FOFA/ZoomEye 国内 IIS 標的化を記録し 12/10 `midterm_report_aof_attacks.html` と併記）；**IPA セキュリティセンター — AI セキュリティ短信**（2026-12-11 更新、ARTEX 攻撃転用・LLMJacking＋推論基盤侵害・AI 基盤ソフト未修正脆弱性を整理）；**Vite 開発サーバー RCE 勧告（`CVE-2026-140097` / `GHSA-p4f5-76q4-ffq7`）**（2026-11-10 公開；`--host`/`server.host` 露出環境での任意ファイル読取＆RCE、Vite `6.4.6`/`7.3.8`/`8.1.7`/`8.2.5`/`8.3.7`・`vite-plus 1.5.1` で修正済み、12 月に Claude Code・Codex CLI 認証情報窃取の実悪用を観測）；**GameScaling & GameDojo**（`THUSI-Lab/GameScaling`、🇨🇳 2026 年 10〜11 月 miHoYo＋清華大・UCAS・HKU の Apache-2.0 推論／評価コード＋bf16 HF チェックポイント 8 種 `0.8B`〜`27B`＋GameDojo 120 ボス／20 ゲーム実時間ベンチマーク `arXiv:2611.30771`）；**Gamer**（`RainBowLuoCS/Gamer`、🇨🇳 2026 年 11 月 miHoYo VLA コード／文書／論文 `arXiv:2611.18397`、Apache-2.0 かつ `Streaming-vLLM` 公開予定・単独重み未掲載・第三者ゲーム素材除外を明記）；**SudoBench**（`arXiv:2611.35886`、NeurIPS 2026 評価＆データセットトラックの文脈認可ベンチマーク、135 組の対称反転シナリオで OpenClaw 系ランタイムを監査、MIT コード＆CC BY 4.0 HF データセット）。

**~変更**

- **プラットフォーム更新・事案続報・偵察齟齬の解消** — **Tencent WorkBuddy Code（旧 CodeBuddy）** を予定表記から **2026-12-15 正式公開** へ更新（`workbuddy.cn`＆`codebuddy.cn/docs/ide/release-notes/release-notes` 5.0.0：CodeBuddy Code ハーネス、`/goal`、Fork/Steer/`/btw`、変更前バックアップ付き安全サンドボックス、Agents Window、`@Browser`/CDP、ミニプログラムプレビュー、Team モード、ACP v2；解決率 +6pt・トークン／時間半減は自社報告；CLI 文書は引き続き `CodeBuddy Code v2.191.3` を記載）；**Preferred Networks（PLaMo）** に **2026-12-14 第 2 報**（`pr20261214`：ソースコード・顧客ファイル漏えい範囲を確認しつつ商用環境侵入は停止継続中の PFCP・Preloca に限定され PLaMo は稼働継続）を追記；**MiniMax M4** に従量課金 **`MiniMax-M4-Highspeed`**（100 万トークン `$1.60/$0.10/$6.20`、約 2〜3 倍高速）を追記；**SenseNova-Realita V1.0**（企業向け Basic/Agent × Lite/Pro API 層）と **Kairos 3.2**（大暁ロボット表記・Day-0 国産チップ最適化）に 12/11 SenseTime 一次発表を追記。**Sakana AI × 日立戦略的アライアンス**（`Sakana Fugu Cyber`・2027 年春予定 `Sakana Sawara`）は既収載を確認し重複追加せず。
- **安定版バージョンピン更新** — **Claude Agent SDK Python** `v0.2.192` → **`v0.2.194`**（2026-12-15、`wait_for_background_agents`・`ask_when_auto_mode_cannot_check`・`ClosedResourceError` 修正；TS `v0.3.347`・Claude Code `v2.1.347` 維持）、**Qwen Code** `v0.30.0` → **`v0.30.1`**（2026-12-15、`sdk-typescript-v0.1.53` 同梱：Managed Agent 承認モード統一・スタック worktree サブセッション・Live Monitor Wall）、**Agno** `v3.3.3` → **`v3.3.4`**（2026-12-14：Company Findings・MCP Link Requests・Slack Generated Views）、**LiveKit Agents** `1.9.2` → **`1.9.3`**（2026-12-14：ベータ `DecisionGuardrail`）、**Deep Agents** Python ライブラリ `deepagents==0.7.51` → **`deepagents==0.7.53`**（2026-12-14；CLI `deepagents-code==0.2.25`・LangGraph `1.3.3`＋`checkpoint==4.4.0`）、**LiteLLM** `v1.113.4` → **`v1.113.5`**（2026-12-15：`/v1/messages`・`/v1/responses` の `silent_model` ミラーリング、`use_spend_logs_ledger: true` 未設定時のキュー戻し、バックポート `v1.112.7`）、および **Grok Bot** `v1.11.1` → **`1.11.3`**（2026-12-14：チャットからの Web アプリ公開＆`1.11.2` チャット「yes」承認）へ更新。
- **PR 対応・予定終了の抑制方針＆保留候補** — PR **#166**（`Phoneline.AI`、`@NimoRotem`）を `CONTRIBUTING.md` に基づき丁重に見送り・クローズ（2026-12-15 に 37 分で 8 件の awesome リスト PR＋12/14 に 3 Issue、本文 `$9` と差分／公式 `$19/月` の価格矛盾、英語のみ差分で三言語同期違反、アルファベット順外配置、チェックリスト／第三者実績欠如；公式稼働は明記）。**2026-12-15 予定の非推奨切替**は一次文書が未切替のため抑制を維持（Google `lyria-realtime-exp`・`gemini-4-argon` は未来形のまま；GitHub Copilot Docs API は `Gemini 3.8 Flash`・`Gemini 4 Argon` を `GA` のまま掲載；QwenCloud `decision-model-preview` は未来形；OpenAI ファインチューニング混在表記＆`gpt-5`/`o3` はデスク監査状態を維持）。アクセス制限・基準未満・二次報道候補は引き続き保留：**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**CISA/NSA AOF・Agentic AI ガイダンス**（HTTP 403）、**Meta WhatsApp 世界的制限完了通知**（Meta 一次告知なし）、**DeftHand**（88★ ベータ）、**l5mem**（7★ ライセンスなし）、**LetTTGACO/dtk**（3★ フォーク）、**lups2000/mitmproxy-MCP**（14★）、**Kimi K3.1 Pro Ascend 適合**（二次報道のみ）、**ByteDance Seed 2.2**（公式公開文書なし）、各プレリリース（`Codex rust-v0.179.0-alpha.3`、`Copilot CLI v1.0.127-2`、`Hermes canary`）。

### 2026-12-14 (PM) — 夜のリフレッシュ：OpenAI Skydive、ChatGPT Chat+Work 統合、Gemini アプリ Agent＆Live、DeepSeek-V4.1-Flash-1214、Claude Plugins API＆Auto ルーター、Claude Design 閉鎖、Hy ASR 3.0、Huawei openPangu 2.0、Lento 1.0、Strands Decider v2、HyperFrames、openai/plugins、SREGym、FINOS CALM、Weco AIDE/weco-cli、JPCERT/CC、英国 CMA WhatsApp 暫定命令、Qwen Work 2.0、MateClaw、bili-cli＆CLI ピン更新 (en/zh/ja)

カタログは各言語で 1,479 件から 1,497 件へ拡大しました（基盤モデル、マルチモーダル AI、プロトコル、セキュリティ、LLM ゲートウェイ、プロンプトプログラミング、Physical AI、ベンチマーク、コンピュータ操作、パーソナルエージェント、エンタープライズ基盤、評価、研究ツール、中国エコシステムの計 +18 件）。あわせて既存 17 項目とバージョンピンを更新し、中国エコシステムの古い DeepSeek チェックポイント行と MiniMax M4 公開重み状況を訂正、Anthropic ヘルプセンターの過去形告知に基づき単独 `claude.ai/design` を 2026-12-14 閉鎖済みに更新、英国 CMA の 12/14 WhatsApp 暫定措置命令を収録しつつ同日の意思決定デスク監査（`4ec56ec`）を保持しました。GitHub 再確認でオープン PR 0 件・オープン Issue 0 件を確認しました。

**+追加**

- **コンシューマー／企業基盤・コンピュータ操作・ルーティング** — **OpenAI Skydive**（`openai.com/index/meet-skydive/`、2026-12-14 macOS 版 ChatGPT デスクトップのリアルタイム音声／テキスト操作、EEA・英国・スイス以外の Pro および世界の Business Premium へ順次展開、ベンダー報告 10 倍超高速、映像・音声の非保持／学習不使用、Windows 予定、API ではない）；**Gemini アプリ Agent（コンシューマー版）**（`blog.google/.../new-gemini-agent/`、2026-12-14 米・加・豪・韓から無料展開［英国・EEA 対象外］、Agent Compute Engine 隔離 VM 採用、企業版 Workspace Gemini Agent とは別製品）；**Claude Plugins API**（2026-12-14 対象 Enterprise 組織向け GA、`read:plugins`/`write:plugins`、対応 `anthropic-sdk-python v2.21.0`）；**Claude Auto モデルルーター（ベータ）**（2026-12-14 対象 Enterprise 組織向けベータ、統合 Claude 体験の初回メッセージで Haiku/Sonnet/Opus 5.5 と努力レベルを選択、API ルーターではない）；**AWS Strands Decider v2**（`strands-labs/strands-decider`、Apache-2.0 `v0.4.0`、HF 上の Gemma 4 基盤 1 パス判定モデル 5 種 `E2B`〜`31B`、スコアはベンダー報告）。
- **基盤モデル・マルチモーダル・Physical AI・プロトコル・開発ツール** — **Tencent Hunyuan Hy ASR 3.0**（`cloud.tencent.com/document/product/1093/135476`、2026-12-14 リアルタイム音声認識 PaaS `Hy-ASR-3.0-preview`＋`arXiv:2611.14908`、普通話・英語・諸方言対応、単価は一次料金表未確認のため省略）；**Huawei openPangu 2.0（Pro / Flash）**（新設 `### Huawei（openPangu）`、🇨🇳 Ascend ネイティブ承認ゲート付き公開重み MoE `openPangu-2.0-Pro` 約 505B/18B・`openPangu-2.0-Flash` 約 92B/6B、非 OSI 独自規約 openPangu Model License Agreement v2.0＋9/28 公開の学習/SFT/RL コード）；**HyperFrames**（`heygen-com/hyperframes`、HeyGen 公式 Apache-2.0 TypeScript AI 動画エディタ＆無料 Studio アプリ、CLI・MCP・エージェントスキル対応）；**OpenAI Plugins（`openai/plugins`）**（非推奨化 `openai/skills` 後継の公式 Codex プラグイン＆スキル集；トップレベル `LICENSE` 未宣言を明記）；**Lento 1.0**（`RLinf/RPent`、🇨🇳 2026-12-11/14 `arXiv:2612.18627`、Apache-2.0 27.78B `Qwen3.8-27B` 基盤汎用ロボット操作エージェント重み `RLinf/Lento-1.0`＋`RUAInfer`、スコアは著者報告）；**FINOS CALM**（`finos/architecture-as-code`、Linux Foundation FINOS Apache-2.0 `cli-v1.75.0` Architecture-as-Code JSON スキーマ仕様＆`/llms.txt`・`calm init-ai`）。
- **ベンチマーク・セキュリティ・可観測性・研究・中国エコシステム** — **SREGym**（`SREGym/SREGym`、MIT `v1.1`、NeurIPS 2026 `arXiv:2605.07161` 90 課題ライブ SRE エージェント評価ベンチマーク）；**Weco AI AIDE / AIDE²＆`weco-cli`**（`WecoAI/aideml` MIT＋`WecoAI/weco-cli` Apache-2.0＋`arXiv:2609.26457` 再帰的自己改善論文）；**JPCERT/CC — 攻撃者による組織 AI リソースの悪用**（2026-12-10 国家 CERT 報告書、330 台の攻撃者サーバー調査で Bedrock IAM 不正課金と EC2 上 Claude Code 踏み台を確認）；**atel**（`grahamhelton/atel`、⚠️ **未検証** 12/12 単独作者 MIT プロジェクトローカル未マスキング SQLite テレメトリ）；**Qwen Work 2.0（千問弁公）**（`aliyun.com/product/qwenwork`、🇨🇳 `v2.0.0` Alibaba AI エージェントオフィス基盤、PC 遠隔操作・DingTalk 連携、一般向け Qwen App と区別）；**MateClaw（太一）**（`gitee.com/mateos/mateclaw`、🇨🇳 Gitee GVP Apache-2.0 `v3.1.0` Java Spring AI / AgentScope-java マルチエージェント基盤、第三者本番採用未検証）；**bili-cli（`bili-agent`）**（`kukemc/bili-cli`、🇨🇳 非公式 MIT `v1.4.0` Bilibili エージェント CLI＋17 ツール MCP＆18 種エージェントスキル）。

**~変更**

- **プラットフォーム更新・終了・訂正** — 基盤モデル・比較表（意思決定デスクの 552B バックボーン対 ~763B safetensors 注記および料金据え置きを維持）・中国エコシステム（古い `Pro-0813 / Flash-0731 / Flash Vision` 行を訂正）で **DeepSeek-V4.1-Flash** を **`DeepSeek-V4.1-Flash-1214`** へ更新（2026-12-14、NVIDIA＋Ascend 950DT 共同学習、HF MIT 重み、並列ツール呼出＆CUA）；Anthropic ヘルプセンターの過去形告知に基づき単独 **`claude.ai/design`** を **2026-12-14 閉鎖済み**へ更新；**ChatGPT の Chat＋Work 統合**（2026-12-14 Plus/Pro/Business 順次展開、ChatGPT/Codex 共通枠）、**Gemini Live** コンシューマーアプリ強化（2026-12-14 Android/iOS）、**英国 CMA 暫定措置命令**（2026-12-14 `gov.uk` 英国 WhatsApp で競合 AI エージェント継続義務付け；世界的制限実施は未確認）、**ARTEX** の FBI IC3 `PSA261205`（12/5）＆Microsoft Security（12/11）悪用警告、**Langfuse** の ClickHouse 5 億ドルシリーズ E（評価額 250 億ドル、2026-12-14）、**MCP** 12/11 ガバナンス承認（`SEP-3498` データモデル／トランスポート分離＆`SEP-3543` CNA 化——仕様版上げではない；A2A は `1.0.0`/`1.0.1` 維持）、**MiniMax M4** の重み公開予定と技術報告リポジトリ（`MiniMax-AI/MiniMax-M4`、HF 未公開；比較表を `⚠️ 公開時` → `⚠️ 公開予定` へ修正）、**GLM-5.4** の中国語一次文書詳細（約 750B ベース、Coding Plan 1.5 倍枠）を反映。
- **安定版バージョンピン更新** — **Claude Code** `v2.1.346` → **`v2.1.347`**＆**Claude Agent SDK TS** `v0.3.346` → **`v0.3.347`**（2026-12-14；Python SDK `v0.2.192` 維持）、**GitHub Copilot CLI** 安定版 `v1.0.125` → **`v1.0.126`**＆プレリリース指針 → **`v1.0.127-0`**（2026-12-14）、**Hermes Agent** `v1.0.3` → **`v1.0.4`**（2026-12-14 UTC 公開 / 本文 12 月 13 日付）、**OpenClaw** 安定版 `v2026.12.10` → **`v2026.12.11`**（2026-12-14、164 PR 安定性パッチ；`v2026.11.33`・`v2026.12.12-beta.3` 併存）、**Context Mode** `v2.2.11` → **`v2.2.20`**（2026-12-13、ELv2 維持）へ更新し、**Deep Agents** に Python ライブラリパッチ **`deepagents==0.7.51`**（CLI `deepagents-code==0.2.25` 維持）を追記。
- **抑制方針＆保留候補** — GitHub Copilot 6 モデル（GitHub Docs で GA 維持）、QwenCloud `decision-model-preview`（終了告知なし）、OpenAI `gpt-5`/`o3`（デスク監査の矛盾維持）、および 12/15 以降の予定事項（Lyria RealTime、`gemini-4-argon` ルーティング、OpenAI ファインチューニング終了、WorkBuddy Code 5.0、韓国「AI for All」）は前倒し退役せず保持。プレリリース（`Codex rust-v0.178.0-alpha.7`、`Copilot CLI v1.0.127-0`、`Ollama v0.40.23-rc0`、`Gemini CLI nightly`、`Hermes canary`）や非推奨 `openai/skills` は昇格せず。`Alishahryar1/free-claude-code` は規約・サブスク中継リスクのため除外し、未検証／制限／二次報道候補は保留：**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**ByteDance Seed 2.2 Preview**（公式公開文書なし）、**Perplexity 350 億ドル調達**、**Infinigence HIKER / KernelMind**、**Kimi K3.1 Pro Ascend 適合**、**Qwen Work 20 超 SaaS ストア**、**Φ-DesignAgent**、**Apple Siri Recap/Live Rewind**、**Google Labs Pillowfort**、**CompAct-Bench**（11/19 論文）、基準未満 Show HN リポジトリ。

### 2026-12-14 (Desk audit) — Dify のライセンス、Flux STT、OpenHands の beta、コーディング既定、Gems の日付、harness パッケージ、IBM Terraform、Vanna の issue 数、Zo の用途、Ergo の速度

**~変更**

- **シナリオガイド** — カスタマーサポートの **Dify** の注意は、リポジトリが変更版 Apache-2.0 で、マルチテナントとフロントエンドのブランド表示に追加条件があり、素の MIT ではない、と書いた（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)）。スタートアップ向けの **OpenHands** の注意は、現行 README が Agent Canvas を beta と表示する、とは書かない。その README は Agent Canvas を管理画面として示し、その語を使っていない（[README](https://github.com/OpenHands/OpenHands)）。
- **スタックレシピ** — 音声アシスタントパイプラインのスタックは Nova-3 ではなく **Deepgram Flux** である。Deepgram はリアルタイム音声エージェントに Flux を推奨し、Nova-3 は非推奨にしていない。Eleven v4 は残す（[Deepgram](https://developers.deepgram.com/docs/models-languages-overview)、[ElevenLabs](https://elevenlabs.io/docs/overview/models)）。
- **比較表** — ヘッドラインの既定モデル：Codex CLI は一覧にあれば GPT-6.3 Astra、日常のコーディングは GPT-6.2 Sol（[Codex モデル](https://learn.chatgpt.com/codex/models.md)）。Claude Code の推奨既定は Opus 5.5 で、Fable 5.2 は明示選択でありアカウント既定ではない（[モデル設定](https://code.claude.com/docs/en/model-config.md)）。Gemini CLI の Auto は Gemini 3 preview または Gemini 2.5 で、Gemini 4 は CLI の既定ではない（[モデル選択](https://geminicli.com/docs/cli/model)）。Zo Computer の用途は、エージェント、コード、チーム向けの共有 API ファーストクラウドである（[Zo](https://www.zo.computer/)）。Amazon Ergo の注記は Amazon Bedrock 上で出力 400 トークン/秒超とし、Trainium3 は書かない。$1.00 / $3.00 の価格と $0.03 のキャッシュ読み取りは残す（[モデルカード](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)）。
- **アンチピック** — Gemini Gems：18 歳以上の個人 Google アカウントは 2026-11-17 から読み取り専用で、2026-12-17 に削除される。18 歳未満の個人アカウントはこの日程に含まれない。Workspace のビジネス、エンタープライズ、非営利は 2027 年 3 月、Workspace 教育は 2027 年 6 月。Skills は `/` を入力して呼び、`@` は予定であり現行ではない（[ヘルプ](https://support.google.com/gemini/answer/18560919)）。ブラウザの出域回避の行は `pydantic-ai-harness` <= 0.79.0、修正版 0.80.0 と書く。これは GHSA-7rc6-jpf2-2wcw のパッケージと版である（[アドバイザリ](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw)）。Terraform 1.6.0 以降の許諾者は IBM で、代替は OpenTofu のままである（[LICENSE](https://github.com/hashicorp/terraform/blob/main/LICENSE)）。Vanna のアーカイブ日は 2026-03-29 のままである。リポジトリのバナーがその日を示している。2026-12-14 時点の未解決 issue は 288 件である（[リポジトリ](https://github.com/vanna-ai/vanna)）。
- **変更していない** — gpt-5 と o3 の後継ページは食い違い、退役告知が名指しした日の Copilot モデル一覧は Gemini 3.8 Flash をなお GA と書き、DeepSeek V4.1-Flash のカードはバックボーン 552B と書き safetensors の合計はそれと異なる。FLUX 3.1 のライセンス欄は Pro / Dev / Klein で異なる、のままである。3.1 のページは fast と quality の価格を書き、その欄を置き換えるライセンス文を書いていない。カタログの紹介、古い変更履歴の Trainium3 の文、グループ 4 の Dify v1.17.0 の注記、pydantic-ai 2.80.0 のシナリオ文はそのままである。そのリリースは別のアドバイザリも直しており、pydantic-ai の CVE-2026-148142 を含む。これは今回の harness アドバイザリとは別のパッケージである。

### 2026-12-14 (AM) — 朝のリフレッシュ：LongCat-2.5 MIT 公開重み訂正、OpenAI math、OpenWorker、oMLX、OpenUI、Archify、Basalt、Strata、ABot-World 0.5、HF Container Repos、MCP Ruby SDK、Open Responses、AAIF 10 プロジェクト、Dola、WorkBuddy Code、Spark-X2.6、Gemini Gems→Skills＆PR #165 クローズ (en/zh/ja)

カタログは各言語で 1,455 件から 1,479 件へ拡大しました（基盤モデル、プロトコル、フレームワーク、セキュリティ、ローカルランタイム、プロンプトプログラミング、コーディングエージェント、Physical AI、シミュレーション／世界モデル、ベンチマーク、パーソナルエージェント、エンタープライズ基盤、ホスティング、研究ツール、学習リソースの計 +24 件）。あわせて全 3 言語の README で **Meituan LongCat-2.5** を商用 API 専用から MIT 公開重みへ訂正し、アンチピックに **Google Gemini Gems → Skills** 非推奨行を追加、意思決定デスクと比較表を保持したまま 2026 年 AI タイムラインと 3 言語変更履歴を更新しました。PR **#165**（`Health Vietnam Clinical Skills & Remote MCP`、`@pluginmd`）は `CONTRIBUTING.md` の並列一斉投稿・記述乖離・構造・三言語同期ルールに基づき見送り・クローズし（2026-12-14 に 50 超リストへ 51 PR）、オープン PR 0 件・オープン Issue 0 件となりました。

**+追加**

- **プロトコル・ローカルランタイム・プロンプトスキル・ホスティング** — **MCP Ruby SDK**（`modelcontextprotocol/ruby-sdk`、公式 Tier 1 `mcp` gem `v1.13.1`、2026-12-08、OAuth 2.1 リソースサーバー保護、MIT → Apache-2.0 移行中）；**OpenUI**（`thesysdev/openui`、MIT フルスタック生成 UI フレームワーク、React/Vue/Svelte/Angular/SwiftUI/Jetpack Compose ランタイム＆`@openuidev/channels`、公式トークンなし）；**Open Responses**（`openresponses/openresponses`、AAIF ホストの Apache-2.0 共通 LLM API 仕様）；**oMLX**（`jundot/omlx`、Apache-2.0 Apple Silicon メニューバー MLX 推論サーバー、`v0.8.6rc2`）；**Basalt**（`jesdga95/basalt`、MIT NVIDIA Blackwell `sm_120`/`sm_121` ローカル推論エンジン、OpenAI/Anthropic 互換 API＆システム RAM MoE 退避、`v0.7.3`）；**Strata**（`Niko1221/Strata`、MIT オフラインチャット／コーディング／画像デスクトップアプリ、`v0.2.30`）；**Locally Uncensored**（`PurpleDoubleD/locally-uncensored`、AGPL-3.0 Windows/Linux ローカル統合スタジオ `v3.1.6`、安全フィルタ挙動は第三者未監査）；**Archify**（`tt-a1i/archify`、Apache-2.0 `v3.3.5` 対話型 HTML 図・構成診断スキル）；**icm-architect**（`RinDig/icm-architect`、MIT `SKILL.md` ICM ワークスペース構築スキル、最終プッシュ `2026-10-24`）；**Hugging Face Container Repos（`cr.hf.co`）**（2026 年 12 月オプトイン GA、Xet 重複排除付き OCI/Docker レジストリ）。
- **パーソナル・エンタープライズ・コーディング・フレームワーク・基盤モデル** — **OpenWorker**（`andrewyng/openworker`、MIT オープンベータ版デスクトップエージェント・ハーネス SDK・`workerbots` 端末、BYO キー／Ollama・任意 NVIDIA OpenShell 対応、macOS 署名公証済み・Windows x64 未署名）；**ByteDance Dola（Dola Team）**（`docs.byteplus.com/en/docs/dola/dola-team-subscription`、🇨🇳 2026-12-14 中国本土・米国除く 200 超国地域向け海外版豆包の企業業務機能、`Dola Team`・`Dola Team with Lark`）；**Tencent WorkBuddy Code（旧 CodeBuddy）**（`codebuddy.cn/docs/cli/overview`、🇨🇳 テンセントクラウド商用コーディング CLI＆アシスタント；2026-12-14 改称発表、5.0 は 2026-12-15 予定で未配信）；**Togobot（TogoSpace）**（`alexazhou/togobot`、🇨🇳 ⚠️ **未検証** 初期単独メンテナ MIT マルチエージェントチームアプリ、`v0.7.1`）；**iFlytek Spark-X2.6（4B / 1.7B）**（新設 `### iFlytek（Spark）`、🇨🇳 Apache-2.0 オンデバイス重み `XHToken/Spark-X2.6-4B`・`1.7B`・`GGUF`；12/14 中国報道で X2.5/X2.6 派生含む累計 HF 1,001 万回超）。
- **研究・Physical AI・シミュレーション・ベンチマーク・セキュリティ・学習** — **OpenAI `openai/math`**（Apache-2.0、2026-12-12 に 12 本追加し計 379 ファミリー 748 本、非公開内部モデル生成；約 42% Lean 形式化、査読未了、未形式化結果に誤りの可能性あり）；**ABot-World 0.5**（`amap-cvlab/ABot-World`、🇨🇳 Alibaba AMAP CV Lab `arXiv:2612.05986`、Apache-2.0 コード＆公開 **Iris-5B** 重み＋**Halo-30B**［HF 未公開］、物理スコア改善はベンダー報告）；**LoopDrive**（`AFARI-Research/LoopDrive`、🇨🇳 ⚠️ **未検証** — 63★、HF 重みリポジトリにライセンス・README なし；`arXiv:2612.06316` Apache-2.0 コード、千里科技 AFARI・清華 AIR 自動運転プランナー）；**World Mechanics**（2026-12-09 a16z 主導 3,000 万ドルプレシード、物理 AI 機械的解釈性の商用公益研究ラボ、公開 OSS コード未公開）；**RSI-Compass**（`hypervolve-ai/rsi-compass`、🇨🇳 ⚠️ **未検証** — 15★、2026-12-09 作成；`arXiv:2612.18769` CC BY 4.0 論文・Apache-2.0 Harbor ベンチマーク・自動ゲート付き混合ライセンスデータセット）；**Sakana AI JFinBench**（2026-11-17 公式 Apache-2.0 日本語金融資格ベンチマーク、6 試験 321 問）；**MLS-Bench**（`Imbernoulli/MLS-Bench`、NeurIPS 2026 `arXiv:2605.08678`、トップレベル `LICENSE` 欠落を明記）；**Tracebit『Agents Play Games』**（2026-12-09 AWS レトロゲームおとり研究、数値はベンダー報告）；**The Anthropic Institute『50 万人が AI に望むこと』**（`Your thoughts on AI`、2026-12-10、180 か国 490,074 件対話・187,098 件公開）。

**~変更**

- **訂正・非推奨・ガバナンス** — 全 3 言語 README の **Meituan LongCat-2.5** を商用 API 専用から **MIT 公開重み**（Hugging Face `meituan-longcat/LongCat-2.5`・`-W4A4` および ModelScope、2026 年 11 月公開、ホスト API 併用）へ訂正。**Agentic AI Foundation（AAIF）** を 4 件から `aaif.io/projects` 確認済みの全 **10 オープンソースプロジェクト**へ更新。アンチピック＆タイムラインに **Google Gemini `Gems` → `Skills`** 移行（個人 18 歳以上 2026 年 11 月〜／職場・学校 2027 年、`support.google.com/gemini/answer/18560919`）を記録。2026-12-14 予定の各種終了（GitHub Copilot 6 モデル、QwenCloud `decision-model-preview`、単独 `claude.ai/design`、WhatsApp 第三者制限）は一次ページが未来形のままか一次完了通知不在のため予定・保留を維持。
- **バージョンピン＆プラットフォーム更新** — **Deep Agents** CLI を `deepagents-code==0.2.24` → **`deepagents-code==0.2.25`**（2026-12-14；LangGraph `1.3.3` 維持）、**Kimi Code CLI** を `0.41.0` → **`2.10.0`**＋**Kimi Code Desktop `1.7.0`**（2026-12-10、実験的 Tower モード；canary はプレリリース）へ更新。**Claude Code** の 2026-12-13 VS Code 統合ターミナル＆タブ読み取り（CLI 安定版 `v2.1.346` 維持）、**OpenClaw** のゲートウェイ限定 `extended-stable` LTS 相当 **`v2026.11.33`**＆プレリリース **`v2026.12.12-beta.3`**（2026-12-14；安定版 `v2026.12.10` 維持）、**Copilot CLI** プレリリース **`v1.0.126-4`**（2026-12-13；安定版 `v1.0.125` 維持）、**Meta Muse** の 12/10 豪州 **Muse for Small Business** GA、**Perplexity Agent API** の 12 月 `openai/gpt-6.3-astra` 対応＆Orchestrator からの `openai/gpt-5` 削除、**Qwen-Image-2.1** の技術報告 `arXiv:2612.18943`、**MiniMax M4** の国産チップ（Huawei 950DT / T-Head Zhenwu M890）＆12/13 **M Plan** での自社配備 DeepSeek V4.1 Flash 追加・旧 Token Plan 新規購入終了、**Sakana Namazu** の **Sakana Namazu Small**（30B、11/25）＆**Sakana AI アプリ**（12/2）、**LoopForge**（`WorkBuddy Code（旧 CodeBuddy）`）を反映。**Pydantic AI `v2.81.0`**・**LiveKit Agents `1.9.2`**・**Copilot SDK `v2.0.12`**・**Mastra `@mastra/core@1.89.0`** が現行最新安定版であることを確認。
- **PR 対応＆保留候補** — PR **#165**（`Health Vietnam Clinical Skills & Remote MCP`、`@pluginmd`）を `CONTRIBUTING.md` に基づき見送り・クローズ（2026-12-14 に 50 超リストへ 51 PR、MCP サーバー実装コードのないディレクトリミラー、「15 言語」対実稼働 8 言語の乖離、`---` 外に置かれた英語のみ差分；サイト・MCP の HTTP 200 到達性は明記）。未検証／ライセンス欠落／論文のみ／二次報道候補は保留：**Samara-4B**（SingVL 重みライセンス未宣言＆公開セット 424 テキスト / 453 画像重複開示）、**Agentic TTPO**（論文のみ、1★ 静的リポジトリ、コード・ライセンスなし）、**DeepMind CANOS-PST/Switch**（重み・API・ライセンスなし）、**韓国「AI for All」**（12/14 MSIT 公式発表未取得）、**WhatsApp 12/14 制限**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Fisher-R1/P-Bench**（17★・ライセンスなし）、**Lento 1.0**、**Kimi K3.1 Pro/Ascend＆2026 Ascend カンファレンス**、**ModelScope DevCon 統計**、**Anaconda 企業 AI 調査**、**Anything/Rocket.new**、**AI Hulud** および従来の保留項目。

### 2026-12-13 (Late PM) — 夜間リフレッシュ：Cloudflare Clef 2、GitHub Copilot 判定モデル、Google SynthID C2PA＆Verify AI、英国 AISI 可監視性・ベストプラクティス、Paperclip、Shannon、PraisonAI、Kronos、ACE Music V1 Flash、Zapier Agent-built Zaps、PyRUA-Coder 1.0、hi harness、FantasticML、CowAgent、Qwen Code v0.30.0 ＆ Coze→TRAE 轻量版リブランド (en/zh/ja)

カタログは各言語で 1,439 件から 1,455 件へ拡大しました（エージェントセキュリティ、コーディングエージェント、フレームワーク、金融、マルチモーダル、ワークフロー自動化、Physical AI、パーソナルエージェント、ベンチマーク、中国エコシステムの計 +16 件）。2026-12-13 の意思決定デスク監査（`c59f996`）を保持したまま、2026 年 AI タイムラインと 3 言語変更履歴を同期更新しました。GitHub 再確認の結果、オープン PR 0 件・オープン Issue 0 件でした。

**+追加**

- **セキュリティ・ガバナンス・出所検証** — **Cloudflare Clef 2（`@cf/cloudflare/clef-2`）**（2026-12-11 Workers AI GA、入力 `$0.24`/1M・出力 `$0`＋HF Apache-2.0 重み `Cloudflare/clef-2`、`Qwen/Qwen4-35B-A3B` BF16 MoE＋結合スキーマヘッド；Workers AI は最大 32 画像・音声/動画非対応）；**Google SynthID Detector（C2PA）＆ Google Cloud Verify AI API**（2026-12-10；SynthID Detector に C2PA コンテンツ認証情報を追加；Verify AI API は画像向け GA・許可リスト承認制）；**英国 AISI『AI 可監視性の証拠と動向』**（2026-12-02 政府研究報告、監視可能性を支える特性が想定以上に弱体化と指摘）；**英国 AISI『フロンティア AI 開発向け自主的技術ベストプラクティス（初版ドラフト）』**（2026-12-10 法的拘束力のない自主的討議文書）；**Cloudflare `security-audit-skill`**（`cloudflare/security-audit-skill`、MIT 6 段階隔離エージェント監査スキル）；**Shannon**（`KeygraphHQ/shannon`、AGPL-3.0 `v3.7.0` Web/API 向け AI ペネトレーションテスター）。
- **コーディング・フレームワーク・ワークフロー・金融・マルチモーダル** — **GitHub Copilot 判定モデル（パブリックプレビュー）**（2026-12-12 全 Copilot プラン向けプログラム／ヘッドレス 1 パス分類・ルーティング、SDK `decisions.ask` RPC・`gpt-6-luna-decisions`/`microsoft-decision-1-1`・CLI `copilot -p --decision`、対話ピッカー非表示；Copilot CLI 安定版は `v1.0.125` 維持）；**Paperclip**（`paperclipai/paperclip`、MIT `v2026.1207.0` マルチエージェント管理基盤、`pc` CLI・SDK・MCP ツール）；**PraisonAI**（`MervinPraison/PraisonAI`、MIT `v4.9.0` 完全オフライン Python マルチエージェント基盤）；**Kronos**（`shiyu-coder/Kronos`、MIT AAAI 2026 金融 K 線基盤モデル、45 超取引所データ学習）；**ACE Music V1 Flash**（`ACE-Music/ACE-Music-V1-Flash`、2026-12-11 `Qwen/Qwen3.5-2B-Base` 派生ループ型 Transformer、Apache-2.0 コード `v0.1.2`、重みは非 OSI コミュニティ規約で直近 12 か月売上 50 万ドル上限＆音楽生成サービス別途契約要件あり、スコアはベンダー報告）；**Zapier Agent-built Zaps（Next Gen Zaps）**（2026-12-01 CEO ブログで全無料・有料アカウント向けオープンベータ発表、11 月 23 日ヘルプ記事の早期アクセス表記と `docs.zapier.com` 転送経緯を併記）。
- **Physical AI・ベンチマーク・パーソナル・中国エコシステム** — **PyRUA-Coder 1.0（北京大学 DAGroup）**（`DAGroup-PKU/PyRUA-Lean/tree/Coder`、🇨🇳 2026-12-10 `arXiv:2612.17172`、`Qwen3.8-27B` からシミュレーションのみで後学習した 27B ロボット操作エージェント；Apache-2.0 コード＆ホスト API、v1.0 重み未公開、スコアは著者報告）；**hi harness**（`hi-harness/hi-harness`、🇨🇳 ⚠️ **未検証** — 2026-11-30 作成の単一組織プロジェクト、macOS バイナリ / Windows ソースビルド必須；Apache-2.0 `v1.1.2` 能動型パーソナルエージェント層）；**FantasticML**（`arXiv:2612.03329`、2026-12-02 CC BY 4.0 論文＋`fantastic-ml.com` リーダーボード＋Apache-2.0 `imbernoulli/fantastic-ml`、専門家検証済み 48 課題＆FanML-Alchemy）；**CowAgent**（`zhayujie/CowAgent`、🇨🇳 MIT `v2.3.0` マルチ IM パーソナルエージェント基盤、`chatgpt-on-wechat` より改称）。

**~変更**

- **バージョンピン＆セキュリティバックポート** — **Qwen Code** `v0.29.10` → **`v0.30.0`**（2026-12-13、`sdk-typescript-v0.1.52` 同梱；`qwen serve` ACP 子プロセス分散既定 8/子、128 同時セッション、worktree サブセッション、ストリーミング横断検索、永続 Hook 無効化）、**Vercel AI SDK 7** `ai@7.1.4` → **`ai@7.1.5`**（2026-12-12、出力前ストリームエラー再試行；リポジトリ Apache-2.0 `LICENSE` 確認済み）、**LiteLLM** `v1.113.0` → **`v1.113.4`**（2026-12-13、単一 Pod 課金台帳配信・イメージ連動 `fips_mode`）、**Ollama** `v0.40.21` → **`v0.40.22`**（2026-12-05、MLX 非アクティブ会話ディスク退避＆Apple Silicon ローカル `deepseek-v4.1-flash`［VRAM 300 GB 以上 / 512 GB Mac Studio 推奨］）、**RAGFlow** → **`v1.1.0`**（2026-12-07、UI 刷新・+12 モデル / +3 検索プロバイダー・単独シングルプロセスモード）、**Dify** `v1.17.0` → **`1.21.0`**（2026-12-11、内蔵ワークスペース MCP サーバー・BYOA/A2A 1.0・破壊的 fail-closed `DIFY_AGENT_API_TOKEN`）へ更新。**Deep Agents** に **`deepagents-code==0.2.24`**（2026-12-13；LangGraph `1.3.3` 維持）、**FastMCP** に 3.x 認証付きプロキシ `Authorization` ヘッダー修正バックポート **`v3.4.15`**（2026-12-12；現行 `v4.2.9` 維持）を追記。
- **非推奨化・改称・エコシステム注記** — **xAI `grok-voice-2.0` 非推奨化**を反映（2026 年 10 月リリースノート；同額 `$0.08/分` の `grok-voice-3.0` / `grok-voice-latest` へ移行推奨、停止日未公表）。**Coze（扣子）** を **TRAE 轻量版**（`https://lite.trae.cn/`、2026-12-11 改称・ドメイン移行、転送は 2027-01-07 終了；Enterprise Standard/Flagship は 2026-11-30 新規停止・2027-12-31 販売更新終了、旧 Volcengine プラン 2026-12-31 終了；`coze.com`・Apache-2.0 `Coze Studio` と区別し Coze Studio 注意欄を最小限更新）へ更新。**MiniCPM5-15B-A2.5B** の CMO 2026 公式金メダル認定（123/126、IMO＋CMO 両方金メダル初のオンデバイスモデル、NCSTI）および **ElevenLabs** の 11 月 16 日 **Kotoba Technologies** 買収（一次発表非公表の推定額は除外）を追記。
- **保留／未収録** — 未検証・アクセス制限・プレリリース・基準未満候補は引き続きカタログ外で保留：富士通 Kozuchi PHOTON 35B A3B（HTTP 429）、Meta Muse UAE/GCC、Grok 4.8、Grok 1.6T、DeepSeek IPO、Kimi Flash、GLM-5.5、MiniMax MIM、Seedance 3.0、Nori、Naver Bird/Bud、Solon 1.0 Flash、ASSAY（コード未公開）、Xiaomi MiMiMo（重み・API なし）、Huawei MindAgent、Tencent Hy4 GGUF/AngelSlim、ModelScope DevCon 統計値、各プレリリース、基準未満 Show HN リポジトリ。

### 2026-12-13 (PM) — 補完リフレッシュ：DeepInfer、llmfit、Vercel agent-desktop、Dexter-1 0.8B、Meta PSIVal、CoffeeBench v2、MAGI-2、ERNIE-Wizshot-R1、Seed TTS 3.0、Inkling 2 Mini Base、Bienenelfe-Mini、LongCat-2.5、京東 JoyAI、HP Wolf for AI、Rex、Latent-Y/X3、Med-Sarashina、Datasette Agent、GitLab 19.6 MCP、PR #164 収録＆PR #163 クローズ (en/zh/ja)

カタログは各言語で 1,419 件から 1,439 件へ拡大しました（基盤モデル、マルチモーダル、エージェント経済、サンドボックス、セキュリティ、ローカルランタイム、コーディングエージェント、ベンチマーク、コンピュータ操作、パーソナルエージェント、データ分析、科学・医療の計 +20 件）。同日の意思決定デスク監査（`c59f996`）を保持したまま、2026 年 AI タイムラインと 3 言語変更履歴を同期更新しました。未解決 PR をすべて処理し（**#163** 見送り・クローズ；**#164** 事実訂正の上で 3 言語収録・`@staccDOTsol` 謝辞記載のうえクローズ）、オープン PR 0 件・オープン Issue 0 件となりました。

**+追加**

- **基盤モデル・マルチモーダル** — **Inkling 2 Mini Base**（2026-12-11、Thinking Machines Lab の Apache-2.0 事前学習済みマルチモーダルベース重み、HF＆Tinker 公開、研究用途限定で直接の本番チャット非想定）；**Aleph Alpha Bienenelfe-Mini**（2026-12-12 新設 `### Aleph Alpha`、Apache-2.0 11.9B/0.65B 英独研究用 MoE、本番・AI システム組込非推奨と明記）；**Meituan LongCat-2.5**（2026-11-02 新設 `### Meituan（LongCat）`、🇨🇳 商用 API 専用 1.6T/約 48B ネイティブマルチモーダル 1M MoE、スコアはベンダー報告）；**MAGI-2**（2026-11-24、🇨🇳 Sand.ai の 480B/約 28B 単一ストリーム音声・動画モデル、4〜30 秒 1080p 25 fps、API のみリアルタイム $0.08/秒・Batch $0.05/秒、旗艦重み未公開、114B Preview は Apache-2.0）；**ERNIE-Wizshot-R1（文心一鏡）**（2026-12-01、🇨🇳 Baidu Qianfan 商用リファレンス動画 720P API、動画入力なし出力 ¥0.157/秒・動画入力あり入出力合計 ¥0.24/秒）；**Seed TTS 3.0（`doubao-seed-tts-3.0`）**（🇨🇳 ByteDance Volcengine ホスト型 HTTP/WebSocket ストリーミング TTS、3.0 専用ボイス ID・インライン感情タグ対応）。
- **ローカルランタイム・コンピュータ操作・コーディング・サンドボックス・セキュリティ・エージェント経済** — **DeepInfer**（`deepseek-ai/DeepInfer`、🇨🇳 SM100 GPU・Ascend 950 NPU 向け DeepSeek-V4.1-Flash Apache-2.0 オフライン推論、2026-12-12 ModelScope ダウンロード対応、KV キャッシュ・PD 分離・複数レプリカ LB 対象外と明記）；**llmfit**（`AlexsJones/llmfit`、MIT CLI/TUI ハードウェア診断＆Kubernetes/Ray vLLM クラスタ計画）；**Vercel agent-desktop**（`vercel-labs/agent-desktop`、Apache-2.0 `v1.4.1` アクセシビリティツリー基盤デスクトップ CLI・C ライブラリ・stdio MCP サーバー）；**Steelman Labs Dexter-1 0.8B**（`Steelman-Labs/dexter`、2026-12-10 Apache-2.0 0.8B VLA カーソル操作モデル＋MCP サーバー＆HF 重み `SteelmanLabs/Dexter-1-0.8B`）；**Rex (Superlogical)**（2026-12-03 macOS/iOS/iPadOS GA・Windows 早期アクセス；Mitchell Hashimoto 氏による `libghostty` 基盤の永続セッション端末、無料商用バイナリ）；**HP Wolf for AI**（2026-12-09 HP Amplify OS 下層ハードウェア強制マイクロ VM 隔離；2026 年 12 月無料 Community Edition、商用エンタープライズ版 2027 年予定）；**GitLab 19.6 MCP ツールガバナンス＆監査イベント**（MCP 監査イベント GA、グループ単位 `Always Deny`/`Always Ask`/`Always Allow` ガバナンス Beta、Duo `/goal`）；**Holosol SuperRPC & FTL**（`staccDOTsol/holosol-adapters`、PR **#164** 収録・`@staccDOTsol` 謝辞、⚠️ **未検証**：2026-12-08/13 新規リポジトリ・レビュー時外部有料呼出なし・アダプター MIT / `staccDOTsol/ftl` SPDX 未指定；Solana＋13 EVM チェーン x402 v2 JSON-RPC＆公式 MCP レジストリ 55 ツール FTL コンポーザー、未検証の PayAI Bazaar と矛盾する 76/78 数値は除外）。
- **ベンチマーク・パーソナル・データ・ライフサイエンス** — **Meta PSIVal**（Meta Superintelligence Labs の長期パーソナルエージェント研究評価 `v0`/`v0.2.5`、37 シナリオ、スコアはベンダー報告、公開コード・重み・ライセンスなし、公開日記載なし）；**CoffeeBench v2**（`SakanaAI/CoffeeBench`、2026-12-10 Apache-2.0 Sakana AI × 有限責任あずさ監査法人 NeurIPS 2026 ベンチマーク、KPI 圧力下の循環取引トラック追加、`arXiv:2606.16613`）；**京東 JoyAI**（🇨🇳 12/1 中国招待ベータ・12/7 英語発表、JD および外部アプリ連携の商用パーソナル AI エージェント）；**Datasette Agent**（`datasette/datasette-agent`、Apache-2.0 Datasette 向け SQLite LLM エージェントプラグイン）；**Latent Labs（Latent-Y＆Latent-X3）**（`arXiv:2603.29727`＋12/10 ゼロショット抗体設計モデル Latent-X3、ゲート付き商用基盤、指標はベンダー報告）；**SB Intuitions Med-Sarashina**（2026-12-08 順天堂大学等との非公開共同研究日本語医療 LLM、IgakuQA テキスト 0.950 はベンダー報告、公開重み・API なし）。

**~変更**

- **バージョンピン＆リリース更新** — **Codex CLI** `rust-v0.177.1` → **`rust-v0.177.4`**（2026-12-12、シナリオガイドと整合；`rust-v0.177.3` の GPT-6.3 Astra 既定化＆Bedrock/Vertex 対応を反映）、**OpenHands** `v1.53.0` → **`v1.54.0`**（2026-12-12、MIT；ACP SDK プロバイダー・既定会話予算・セルフホスト GitLab リンク・macOS 未署名注記）、**Hermes Agent** `v1.0.2` → **`v1.0.3`**（2026-12-12、MIT；約 372 PR 統合＆Windows 更新時ゲートウェイドレイン）、**OpenClaw** `v2026.12.8` → **`v2026.12.10`**（2026-12-12、MIT；同梱 Codex 0.177.3 経由 ChatGPT サブスクでの Astra 利用、`/think persistent` 24 時間期限、272K/1M・XHigh/Max、および `v2026.12.9` のサンドボックス権限自動化・履歴検索・Antigravity ACP・アイドル圧縮をフレームワーク／パーソナル双方に反映）、**LangGraph** `1.3.2` → **`1.3.3`**（2026-12-12、v3 イベントストリーム非推奨化；`cli==0.5.1` 維持）、**FastMCP** `v4.2.8` → **`v4.2.9`**（2026-12-12、ループバック Host/Origin HTTP 421 防御・Authplane 認証・発行者キー付き ID-JAG 破壊的変更）、**Qwen Code** `v0.29.9` → **`v0.29.10`**（2026-12-12、Web Shell アクティブ PR 優先表示・拡張既定値）、**Grok Bot** `v1.10.0` → **`v1.11.1`**（2026-12-11、macOS Point and Chat・`v1.10.2` Team Bots/設定刷新）、および **Crush** **`v1.0.0`**（2026-12-10）ピン留め＆**`FSL-1.1-MIT`** 明記。
- **プラットフォーム更新・昇格・運用注記** — 12/11 の **OpenAI 医療モデル構成**（`gpt-6.3-astra-healthcare`・`gpt-6.1-terra-healthcare`・`gpt-6-luna-healthcare`、少なくとも 2026-12-31 までプロモ価格）および `v1/organization/text_watermarking` Admin API を追記；12/11 の **Claude Compliance API** 新プロジェクト削除（リモートセッション同時削除）を追記；**StepFun Step 5** を検証済み **2026-12-01 正式公開**（`stepfun.com/news/step-5`、Alibaba Cloud Bailian `stepfun/step-5` 出力 ¥20/1M、OpenRouter $1.00/$2.70）へ更新し 10/15 公開重み Preview と区別；**2026-12-02 の 9 社 NIST PQC 移行共同声明**（Amazon・Anthropic・Apple・Cloudflare・Google・Meta・Microsoft・OpenAI・Oracle）を OpenAI・Anthropic 両一次リンク付きでセキュリティ＆タイムラインへ昇格；**GitHub Copilot** に GPT-6.3 Astra GA と 12/14 予定廃止を整理；**Preferred Networks（PFN）** 12/11 不正アクセス第1報（`pr20261211`、Preloca・Preferred Computing Platform 緊急停止、PLaMo API/重みは停止対象外）を記録。**Formal**（`formal.ai`）は既収載のため重複追加なし。
- **PR 対応＆保留候補** — PR **#163**（`Muart API`、`@Stark-Will`：14 時間で 43 リポジトリへ 8 製品超の未開示 44 PR 一斉投稿、公開カタログ 23 モデル・3D なしと矛盾する「50+/3D」記載、誤カテゴリ、英語のみ変更）を見送り・クローズ。PR **#164**（`Holosol SuperRPC & FTL`、`@staccDOTsol`）は事実訂正＆`⚠️ 未検証` 付きで 3 言語収録・クローズ。未検証／アクセス制限／二次報道候補は引き続き保留：**Microsoft MAI Code 2.1**、**GitHub Copilot Decision Models**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Sciforium Solon 1.0**、**Grok 1.6T**、**MiniMax MIM**、**Kimi Flash / Kimi Work**、**Meta WhatsApp 12/14 Instinct/Twin 制限＆Muse Messenger 展開**、**GLM-5.5**、**Huawei Ascend カンファレンス**、**TRACE Act**、**Midjourney V9**、**Nori**、基準未満リポジトリ（`dsh-leader-agent` 47★、`ampup-memory` 45★、Gitee `ai-berkshire` 0★）。

### 2026-12-13 (Desk audit) — Veo プレビュー停止、GPT-6.3 Astra の長文脈、Gemini 4 Live の料金、ライセンスとモダリティの欄

**~変更**

- **シナリオガイド** — 短い動画と動画生成の既定は、Veo 3.1 プレビューで新しい Gemini API の流れを始めない。プレビュー ID `veo-3.1-generate-preview`、`veo-3.1-fast-generate-preview`、`veo-3.1-lite-generate-preview` は 2026-10-22 に停止した。新しい Gemini API の動画作業は **Gemini Omni 1.2 Flash** に置き、Veo 3.1 GA は Gemini Enterprise Agent Platform のアクセスがすでにある場合の選択肢に限る。短い動画の注意は、ガイドのサンプルが停止したプレビュー ID をまだ呼んでいると書いた（[Veo](https://aistudio.google.com/docs/veo)、[非推奨](https://aistudio.google.com/docs/deprecations)）。端末エージェントの選択肢は最新安定版 **rust-v0.177.4** を指す（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.177.4)）。音声エージェントとリアルタイム音声の選択肢は、有料音声を入力 100 万トークンあたり $3.00 または 1 分あたり $0.005、出力 100 万トークンあたり $12.00 または 1 分あたり $0.018 と引用する。12 月 2 日の発表は価格表ではない（[料金](https://aistudio.google.com/docs/pricing#gemini-4-live)）。500K の既定は **GPT-6.3 Astra** と **Claude Fable 5.2** を先頭にし、**GPT-6.3 Astra** の選択肢を 1 つ加えた。文脈は 1,050,000 トークン、標準価格は $8/$40、入力 272K 超は $16/$60、動画は `video_read`、Pro と Ultrafast は非対応である。**GPT-6 Astra** は標準価格がより高い 1.05M のモデルのままである（[6.3 モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[ガイド](https://developers.openai.com/api/docs/guides/latest-model)、[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)）。マーケ画像の注意は、記事の静止画価格である 1 MP で 1 枚あたり `fast` $0.015、`quality` $0.030 を使う（[FLUX 3.1](https://bfl.ai/blog/flux-3-1)）。画像の注意 3 件は非推奨の事実を残す。`gpt-image-2` と `gpt-image-2-2026-04-21` は Deprecated、停止日は February 10, 2027、置き換えは `gpt-image-2.6-sunburst` または `gpt-image-2.6-flare`（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- **比較表** — A2A のトランスポートは HTTP/SSE 上の JSON-RPC 2.0、gRPC、HTTP/REST である（[仕様](https://a2a-protocol.org/latest/llms.txt)）。Gemma 4 E4B と 12B のモダリティはテキスト、画像、音声である（[E4B](https://huggingface.co/google/gemma-4-E4B-it)）。MiniCPM5-15B-A2.5B のモダリティはテキストである（[カード](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)）。Amazon Bedrock Gateway の配備は AWS マネージド（ゲート付きプレビュー）である（[ユーザーガイド](https://docs.aws.amazon.com/bedrock/latest/userguide/gateway-getting-started.html)）。Portkey Gateway は MIT である（[LICENSE](https://github.com/Portkey-AI/gateway/blob/HEAD/LICENSE)）。Voxtral TTS は 2026-10-31 から非推奨、CC BY-NC 4.0 で、後継は Voxtral Mini TTS 3 である（[モデル](https://docs.mistral.ai/models/voxtral-tts-26-03)）。Gemini Omni 1.2 Flash は 2026-12-10 から 1.1 がここへルーティングされると書いた（[非推奨](https://aistudio.google.com/docs/deprecations)）。Seedance 2.5 のネイティブ音声は 30 秒のワンショットである（[記事](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)）。Marker と Snyk Agent Scan は Apache-2.0 である（[Marker LICENSE](https://github.com/datalab-to/marker/blob/HEAD/LICENSE)、[Snyk LICENSE](https://github.com/snyk/agent-scan/blob/HEAD/LICENSE)）。AWS Continuum の新しいサプライチェーン、脅威、エージェント機能はプレビューである（[記事](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents)）。
- **アンチピック** — n8n の Why 欄は Sustainable Use License に合わせた。使用と改変は自身の内部業務、または非商用・個人利用に限り、配布や他者への提供は無償かつ非商用目的の場合だけ許される（[LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **変更していない** — gpt-5 と o3 の後継ページは食い違うため、その非推奨行はそのままである。DeepSeek V4.1-Flash のパラメータ数は食い違うため、ローカル行はそのままである。Mistral Small 4 のアクティブパラメータの書き方は食い違うため、アクティブ 6B の欄はそのままである。

### 2026-12-12 (Desk audit) — GPT-6.3 Astra の選択、SGLang v1.0.0、Autopilot への改名、Bedrock Gateway のゲート付きプレビュー、比較表の訂正

**~変更**

- **シナリオガイド** — OpenAI エコシステムで最も難しい課題は **GPT-6.3 Astra**（`gpt-6.3-astra`）になり、**GPT-6.2 Sol** の横に選択肢を 1 つ追加した。GPT-6.2 Astra は同じ標準価格 $8/$40、入力はテキストと画像だけでまだ販売されている。GPT-6.3 Astra では動画は `video_read` ツールであり、ネイティブ入力ではない。Pro と Ultrafast は非対応である。**GPT-6.2 Sol** は均衡モデルのままである（[6.3 モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 モデル](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)、[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。コーディングモデルと複雑な推論の選択肢は **GPT-6.3 Astra** を先頭にした。GPT-6.3 Astra はネイティブ音声、Responses の `video_read` ツール、最長 24 時間の Persistent モードを加える。これらのページは 2026-12-11 を印字していない。
- **SGLang** — ローカルサービングの選択肢は Latest リリース **v1.0.0** を指す。リリースページは 04 Dec と書き、年は印字していない。0.5 系（v0.5.19 を含む）からのアップグレードは、0.5 で非推奨になったフラグを削除し、管理ルートには admin API キーが必要である（[リリース](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)）。
- **Microsoft 365 Copilot Autopilot** — Scout のシナリオ選択肢 3 件を、旧称 Scout の Autopilot に改名した。2026 年 9 月 25 日時点の記事は、Autopilot をプライベートプレビューへ拡大中とまだ書いていた。かんたん導入の選択肢は、ユーザーのサブスクリプションライセンスとは別の従量課金と書いた。プレビューが終わったとは書いていない（[発表](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Amazon Bedrock Gateway** — 自動化ゲートウェイと支出アラートの選択肢は、2026 年 12 月 1 日の発表が Bedrock Gateway をゲート付きプレビューに置いたと書いた。プレビューが終わったとは書いていない（[ニュース](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **比較表** — Codex CLI の詳細比較のモデル欄は **GPT-6.3 Astra**、**GPT-6.2 Sol**、**GPT-6.1 Terra** になった（[Codex モデル](https://learn.chatgpt.com/codex/models.md)）。Claude Opus 5.5 の注記は Fast モードが利用可能になった。研究プレビューの表示は Opus 5 に残す（[Fast モード](https://platform.claude.com/docs/en/build-with-claude/fast-mode)）。Gemini 4 Neon と Hydrogen の最大出力は `64K sync / 1M long decode` になった（[Neon](https://aistudio.google.com/docs/models/gemini-4-neon)、[Hydrogen](https://aistudio.google.com/docs/models/gemini-4-hydrogen)）。画像の行は **Ideogram 4.6**（年商 $1M 未満の 4.6 Non-Commercial、コードは Apache-2.0、状態は現行の 4.6 Dev）（[4.6 Dev](https://ideogram.ai/models/4.6-dev/)、[契約](https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/)）と **Seedream 5.5** になり、Seedream 5.0 Pro は前の画像モデルである（[Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。**FLUX 3.1 Image** は 3.1 の記事へリンクし、価格欄は変えていない（[FLUX 3.1](https://bfl.ai/blog/flux-3-1)）。Cherry Studio は AGPL-3.0（[LICENSE](https://github.com/CherryHQ/cherry-studio/blob/main/LICENSE)）。Hermes Agent は MIT（[LICENSE](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE)）。

### 2026-12-11 (PM) — 夜のリフレッシュ：GPT-6.3 Astra、Mini-Frontier-Lab、ZAYA1.5-8B-Diffusion、LingSante-3.1-flash、WeMM-Embedding-Omni、Grafana O11y-1/Gavel-1、AWS SA3、Runlayer/Conduct/Arcjet、Claude Cowork Dispatch 終了および PR #162 クローズ (en/zh/ja)

カタログは各言語で 1,392 件から 1,419 件へ拡大しました（基盤モデル、プロトコル、フレームワーク、セキュリティ、LLM ゲートウェイ、プロンプトプログラミング/スキル、Web データ、コーディングエージェント、シミュレーション/世界モデル、ベンチマーク、デスクトップ操作、ブラウザエージェント、パーソナルエージェント、エンタープライズ基盤、ホスティング、DevOps/SRE、科学・医療、評価の計 +27 件）。あわせて基盤モデル API 比較表（+1 行および Gemini 4 キャッシュ書込課金予告）、埋め込みモデル比較表（+1 行）、シナリオガイドの GPT-6.3 Astra 案内、アンチピック非推奨表（Claude Cowork Dispatch 終了 +1 行）、2026 AI タイムライン、三言語変更履歴を同期更新しました。大量並列投稿 PR **#162**（`CareerBoom MCP`、`@careerboomAI`；2026-12-07..11 に 100 超リポジトリへ 126 PR、英語のみ変更、0 スター・ドキュメント専用リポジトリ＋認証必須の商用サービス）を `CONTRIBUTING.md` に基づき却下・クローズし、未解決 PR 0 件・未解決 Issue 0 件となりました。

**+追加**

- **基盤モデル・埋め込み** — **OpenAI GPT-6.3 Astra（`gpt-6.3-astra`）**（2026-12-11 旗艦 API＋ChatGPT/Codex：1.05M コンテキスト / 922K 入力 / 128K 出力、カットオフ 2026-05-18、テキスト・画像・音声＋`video_read`、最大 24 時間超の Persistent モードベータ、標準 `$8/$0.40/$40`・キャッシュ書込 `$10` 30 分 / `$20` 12 時間・272K 超 `$16/$0.80/$60`、ChatGPT Plus/Pro/Business 利用枠 3 倍、API 25% 高速化はベンダー報告、サイバー Critical / 生物・自己改善 High、警告突破・要求超過傾向のアライメント注記付き；API 比較表追加＆シナリオガイド注記）；**ZAYA1.5-8B-Diffusion**（2026-12-10 Zyphra Apache-2.0 8.8B/1.3B 自己投機型拡散 LM、vLLM 初日対応、SWE-bench Verified 61.1%・最大 2.1× 高速化はベンダー報告）；**Literal Labs Whittle 9B**（2026-12-11 新設 `### Literal Labs`、1.58-bit 三値 9B VLM；自動ゲート付き非 OSI ライセンス `literal-labs-non-production-1.0` による研究・評価・個人限定および商用本番不可を明記）；**Tencent WeMM-Embedding-Omni**（2026-12-09 `arXiv:2612.15097` 新設 `### Tencent (WeChat Vision) 🇨🇳`＋埋め込み比較表行、0.9B〜35B-A3B オムニモーダル埋め込み、64〜4096 次元、重み Apache-2.0・コード `LICENSE` は Tencent 前文付き Apache-2.0）。
- **プロトコル・フレームワーク・セキュリティ・ゲートウェイ・スキル・Web データ** — **Personal Agent Protocol (PAP)**（2026-10-06 Meta・Sierra オープン標準ドラフト、12/10 Arcjet 採用）；**Avernet**（`inclusionAI/Avernet`、🇨🇳 Ant Group の Apache-2.0 分散マルチエージェント協調基盤；コンテキスト/メモリ・クラスタは計画中、Ant Group 本番数値はベンダー報告）；**Security Architect Agent for AWS (SA3)**（`awslabs/security-architect-agent`、2026-12-10 AWS 公式 Apache-2.0 AWS SRA 向け MCP サーバー）；**Runlayer**（2026-12-10 ICONIQ 主導 9,000 万ドル Series B、商用エンタープライズ MCP/エージェント制御層）；**Arcjet**（`arcjet/arcjet-js`、Apache-2.0 SDK＋2026-12-10 シャドー AI 検知・MCP 棚卸し・PAP 検証・モデレーション・機密/PHI 検知スイート）；**OrcaRouter Lite**（`Continuum-AI-Corp/OrcaRouter-Lite`、MIT `v0.1.1` セルフホスト BYOK LLM ルーター兼メニューバーゲートウェイ）；**stitch-skills**（`google-labs-code/stitch-skills`、Google Labs 公式 Apache-2.0 Stitch MCP スキル）、**sf-skills**（`forcedotcom/sf-skills`、Salesforce 公式 Apache-2.0 Agentforce スキル）、**khazix-skills**（`KKKKhazix/khazix-skills`、🇨🇳 MIT コミュニティ 7 スキル集）；**World Monitor**（`koala73/worldmonitor`、AGPL-3.0 国際情勢ダッシュボード＋REST API / MCP サーバー）。
- **コーディング・シミュレーション・ベンチマーク・デスクトップ/ブラウザ・個人・企業・ホスティング・SRE・医療・評価** — **Emdash**（`generalaction/emdash`、Apache-2.0 `v1.2.19` 並列 Git worktree コーディングエージェント・デスクトップ）、**Cloudroom**（`davidondrej/cloudroom`、Apache-2.0 `gui-v199` クラウドサンドボックス＋Mac↔クラウド移行）、**Monocode**（`hardbeat920/monocode`、MIT `v0.16.0` マルチ CLI ネイティブ GUI）；**Atlas (World Labs)**（2026-12-08 `arXiv:2612.12474`、14B 自己回帰拡散世界モデル、Web/API 提供中、コード・重みは 2027 年初頭予定でライセンス未公開と明記）；**Mini-Frontier-Lab (MFL)**（`facebookresearch/mini-frontier-lab`、2026-12-10 `arXiv:2612.17333` CC BY-SA 4.0 論文 / MIT コード、8-GPU 29 課題、最高 3.4% pass@1）；**Open Computer Use (Qwen)**（`QwenLM/open-computer-use`、🇨🇳 Apache-2.0 MCP デスクトップ操作ランタイム、`cua-driver-rs-v0.31.0` プレリリース 2026-12-11、開発スナップショット・未解決 macOS クラッシュ・未署名バイナリ注記付き）；**Tencent BrowserSkill**（`Tencent/BrowserSkill`、🇨🇳 MIT `cli-v0.6.0` ログイン済み実ブラウザ接続＋`bsk mcp`、Firefox 対応は 2026-12-11 マージ済み未タグ）；**LangBot**（`langbot-app/LangBot`、🇨🇳 Apache-2.0 マルチ IM チャットエージェント基盤）；**Conduct**（2026-12-10 1 億ドル Series B・評価額 13.5 億ドル、商用エンタープライズ IT エージェント基盤）；**Encore Cloud SDK**（`encoredev/encore`、2026-12-09 MPL-2.0 Cloud SDK＋600 万ユーロ Seed+）；**Grafana O11y-1 Flash**（2026-12-10 Apache-2.0 27B オブザーバビリティ VLM）；**LingSante-3.1-flash**（🇨🇳 2026-12-10 `arXiv:2612.16318`、Ant Group MIT 560B/25B 1M 医療 MoE、研究・評価限定で医療機器ではない）；**Grafana Gavel-1（Gavel-1 Flash 5B・Gavel-1 Nano 2B）**（2026-12-10 Apache-2.0 エージェントセッション判定モデル＋ホスト版 Private Preview）。

**~変更**

- **公式 SDK・CLI・フレームワーク更新** — **Claude Code** `v2.1.345` → **`v2.1.346`**（2026-12-11、macOS `sandbox.allowNewRepositories`、プラグイン削除警告、50K 超バックグラウンド MCP 結果のファイル保存、本体バイナリ読み取り専用化）、**Claude Agent SDK** TypeScript `v0.3.345` → **`v0.3.346`**・Python `v0.2.191` → **`v0.2.192`**（2026-12-11）、**GitHub Copilot CLI** `v1.0.124` → **`v1.0.125`**（2026-12-11 安定版；ACP ターン中フォローアップ、`copilot sessions list --json`）、**Microsoft Copilot SDK** `v2.0.11` → **`v2.0.12`**（2026-12-11 安定版；オプトイン画像生成設定 GA、内蔵リサーチ GPT-6.1 Terra 優先、.NET `GHSA-jhxf-6qff-p2jg` 修正）、**Pydantic AI** `v2.80.0` → **`v2.81.0`**（2026-12-11；`BedrockAgentCoreSandbox`、Pax プラグイン即時読込、`clai` 非推奨化）、**CrewAI** `1.15.51` → **`1.15.52`**（2026-12-11；対話型エージェント卒業、`crewai flow states`）、**Agno** `v3.3.2` → **`v3.3.3`**（2026-12-11；`MCPTools(pause_on_elicitation=True)`、`agno[msteams]`、永続キュー再開）、**LangGraph CLI** **`cli==0.5.1`**（2026-12-11、LangGraph ライブラリは **`1.3.2`** 維持）、**Qwen Code** **`v0.29.9`**（2026-12-10）、**MCP Python SDK** **`v2.3.0`**（2026-10-02）。
- **プラットフォーム更新・料金予告・終了** — **Gemini 4 キャッシュ書込課金予告**（2026-12-11 発表・**2027-01-12** 適用：書込 `1.25×`、95% 割引向け既定最小 5 分 TTL、`cache_control` による単発オプトアウト、Gemini 4 明示的キャッシュ非対応継続）を追記；アンチピックとタイムラインに **Claude Cowork Dispatch 終了**（2026-12-11）、タイムラインに **Claude ステータスページのリクエスト成功率計測**（2026-12-11）を記録；**Sakana Fugu** に 12/11 の **Sakana AI × 日立戦略的アライアンス**（`Sakana Fugu Cyber`・`Sakana Sawara`）、**Perplexity Agent API** に 12/10 GA **マネージド Chrome ブラウザツール**、**Kilo Code** に **Kilo Desktop**（2026-11-17 GA、`1.0.1` 2026-12-07、`Kilo-Org/kilo-desktop` は MIT ではなく `NOASSERTION` と明記）、**Qwen-SVG** に `arXiv:2612.15631`（CC BY 4.0 は論文のみ）＆ **CodeAudio**（重み・コード・API・LICENSE 未公開の注記を維持）、**MiniMax Code** に `arXiv:2612.13801`（57% トークン削減はベンダー主張）を反映。
- **PR 対応・見送り・保留項目** — PR **#162**（`CareerBoom MCP`、`@careerboomAI`）を `CONTRIBUTING.md` の並列投稿・三言語同期・検証可能性ルールに基づき却下・クローズ（5 日間で 100 超リポジトリへ 126 PR、英語のみ、0 スター・ドキュメント専用リポジトリ＋認証必須サービス）。**Goodfin MCP**（独自技術・第三者採用の裏付けを欠く商用コネクタのプレスリリース）、コミュニティ派生 **Qwen4-35B-A3B-Unbound**、ゲート未満／未検証急増リポジトリ（**Hronika** 6★、**OpenMachine** 54★、**Ampup Memory** 33★、**Dossier** 2★、**all-uncensored-ai** 1 日急増）は見送り。未検証／アクセス制限／限定ベータ項目を保留：**MiniMax MIM**（`minimax.cn/news/mim` TLS EOF・招待制ベータでモデルカードなし）、**富士通 Kozuchi PHOTON 35B A3B**（`global.fujitsu` HTTP 429）、**Kimi Flash / Kimi Work 3.2.33**（`platform.kimi.com/docs/changelog` 未掲載）、**Meta WhatsApp 12/14 第三者 AI 制限 / Instinct**、**Meta Muse on Messenger**、**9 社 PQC 共同声明**、**`llama.cpp` / `n8n` 二次 CVE 要約**、**Atria Dawn Preview**、**Pomelli**、**Xiaomi MiMiMo**（アーキテクチャ論文のみ）、**ByteDance Seedance 2.6/3.0**、**Shoal / Demi / Pi Bot**、**TRACE Act**、および朝の保留プレリリース群。

### 2026-12-11 (Desk audit) — 翻訳の選択を Qwen4-Max に、長文脈を Fable 5.2 に、ライセンス欄、MAI Realtime の課金、Sora の動画代替

**~変更**

- **シナリオガイド** — 翻訳・ローカライズの選択肢は **Qwen4-Max**（`qwen4-max`）、Alibaba の現行旗艦になった。Qwen3.8-Flash はコスト優先モデルで、ダウンロードできる Qwen3.8 の重みはこの旗艦ではない（[qwen4-max](https://www.alibabacloud.com/help/en/model-studio/qwen4-max)、[テキスト生成](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)；2026-12-11 確認）。長文脈の Fable 選択肢は **Claude Fable 5.2**（`claude-fable-5-2`、1M コンテキスト、2026-11-09 公開）になった。Fable 5.1 は 1M ウィンドウのまま別モデルとして残る（[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)、[モデル一覧](https://platform.claude.com/docs/en/models/overview)；2026-12-11 確認）。
- **比較表** — Open Interpreter の行は、低コストモデル向けのコーディングエージェント、コンピュータ操作は QA スキル、ライセンスは Apache-2.0、境界は macOS・Linux・Windows のネイティブ OS サンドボックスになった（[LICENSE](https://github.com/openinterpreter/open-interpreter/blob/main/LICENSE)、[README](https://github.com/openinterpreter/open-interpreter/blob/main/README.md)）。パーソナルアシスタント表とセルフホスト表の OpenClaw ライセンス欄は MIT になった（[LICENSE](https://github.com/openclaw/openclaw/blob/main/LICENSE)）。R2R は MIT になった（[LICENSE.md](https://github.com/SciPhi-AI/R2R/blob/main/LICENSE.md)）。Screenpipe は商用ライセンスで、リポジトリの LICENSE.md を参照する（[LICENSE.md](https://github.com/screenpipe/screenpipe/blob/main/LICENSE.md)）。TensorRT-LLM は Apache-2.0 に加え、列挙されたカーネルに NVIDIA Software License Agreement が付く（[README](https://github.com/NVIDIA/TensorRT-LLM/blob/main/README.md)、[LICENSE](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE)）。MAI Realtime 1 の注記は、Foundry の限定アクセスプレビューは公開プレビューまで課金されず、課金開始後の基本料金は音声 1 分あたり $0.01、推論は別課金と書いた（[記事](https://microsoft.ai/news/introducing-mai-realtime-1/)）。
- **非推奨** — Sora API の Use Instead 欄は、**Kling 3.0**、Gemini API 上の **Gemini Omni 1.2 Flash**、または Gemini Enterprise Agent Platform 上に限る **Veo 3.1** を名指しする。Gemini API の Veo 3.1 プレビューのモデル ID は 2026-10-22 に停止した（[非推奨一覧](https://aistudio.google.com/docs/deprecations)、[Veo](https://aistudio.google.com/docs/veo)）。

### 2026-12-11 (AM) — 朝のリフレッシュ：MCP Servers v2.8.0 セキュリティ修正、Anthropic Model 7 リスク報告書＆論文 2026-04、Microsoft MAI 群、Upstage Solar Mini 4.5、Inco Splash / DFlash 2、NVIDIA Sigma・UserSim、Exgentic、Project Chrysalis、GitHub Copilot 12/10 更新、中国新作・PR #161 クローズ（en/zh/ja）

カタログは各言語で 1,371 件から 1,392 件に増えました（基盤モデル、マルチモーダル、フレームワーク、ツール連携、セキュリティ、ローカルランタイム、コーディングエージェント、Physical AI、シミュレーション、ベンチマーク、DevOps/SRE、評価、論文にまたがる +21 件）。あわせて音声・オーディオモデル比較表（+2 行）、文書解析比較行、シナリオガイドの Codex ピン、アンチピックの OpenAI 停止注記、2026 年 AI タイムライン、および 3 言語の変更履歴を更新しました。マルチリスト一斉投稿キャンペーンに該当する PR **#161**（Floo；2026-12-09〜11 に 100 超リポジトリへ 562 PR）を `CONTRIBUTING.md` に基づき見送り・クローズし、オープン PR（0 件）・オープン Issue（0 件）を確認しました。

**+追加**

- **基盤モデル・マルチモーダル** — **Microsoft MAI Ignite／12 月群**（`### Microsoft (MAI)` に 5 件）：**MAI Transcribe 2.5**（2026-12-03、65 言語・最大 1 万キーワード・`$0.10`/音声時間・6 秒未満/時間はベンダー申告）、**MAI Code 2 & MAI Code 2 Flash**（2026-11-17）、**MAI Cyber 2 Flash**（2026-11-17、CyberGym-E2E 92.3% 対 GPT-6 Astra 91.5%・コスト 2% 未満はベンダー申告）、**MAI Realtime 1**（2026-11-17、音声対話 `$0.01`/音声分から；MAI Transcribe 2.5 と共に音声比較表へ追加）、**MAI Image 2.7 & MAI Image 2.7 Flash（＋Canvas）**（2026-11-17、Microsoft Foundry パブリックプレビュー、約 `$35`/1,000 枚）。**NVIDIA Nemotron-Labs-Sigma（3B / 8B）**（2026-10-05 HF 重み / `arXiv:2610.02665`、NeurIPS 2026 展示、連続空間拡散 LM、`nvidia-nemotron-open-model-license`）。**Upstage Solar Mini 4.5（`solar-mini-4-5`）**（2026-12-03 GA、`### Upstage` サブ見出し新設、34B/3B MoE、524K 入力、`$0.10/$0.40`/1M、2026-12-15 UTC まで 90% 割引、スコアはベンダー申告）。**SenseNova-Realita V1.0**（🇨🇳 2026-12-10 SenseTime の最大 24 時間連続リアルタイム音声・映像デジタルヒューマン生成、Apache-2.0 コード / 重み別規約）。
- **フレームワーク、ローカルランタイム、ツール、セキュリティ、コーディング** — **JiuwenSwarm（WorkSwarm）**（`openJiuwen-ai/jiuwenswarm`、🇨🇳 Apache-2.0、`v0.2.10`、8.2K+ stars、Leader/Teammate スウォーム・Swarmflow・MoA・A2A/E2A/MCP・各種 IM 連携）。**Inco Splash（`incoai/splash`）＆ Inco AI**（Apple シリコン向け Apache-2.0 推論エンジン＋2026-12-08 の 4,500 万ドルシード調達）。**DFlash / DFlash 2（`z-lab/dflash`）**（SGLang/vLLM/MLX 向け MIT ブロック拡散並列投機ドラフター、`arXiv:2602.06036`）。**GitHub Issue Artifacts（`gh issue artifact`）**（2026-12-10 Free/Team/Enterprise Cloud GA；GHES 3.25；データレジデンシー 2027 年初頭）。**GitHub Desktop 4.0**（2026-12-10 GA、アカウント別作成者設定＆Copilot 支援コミット）。**Anthropic アライメント＆AI 研究開発リスク報告書更新（「Model 7」）**（2026-12-10 RSP リスク更新、自動 AI R&D リスクを `low` → **`uncertain`** へ引き上げ、ミスアライメントは `low` 維持、次世代事前学習の 1 月延期継続）。**GitLab ワークアイテム `ai-context` 隠しブロック（MR !240378）**（2026-07-08 に GitLab 19.2 でマージ、2026-12-10 に話題化；非表示 HTML 指示チャネルの事実ベース安全注記）。
- **Physical AI、シミュレーション、ベンチマーク、SRE、評価、論文** — **OpenETA / ETA0-27B**（`OpenMOSS/OpenETA`、🇨🇳 2026-11-30 / 12-08 v2、Apache-2.0 の 27B 身体性タスクエージェント＋単一 RTX 5090 vLLM 配信用約 1.92B DFlash2 ドラフト重み）。**Real2Worlds2Real**（`arXiv:2611.31098`、2026-11-23 論文のみの自己改善型 Real2Sim2Real フレームワーク、公開コード未確認）。**Exgentic ＆ Open Agent Leaderboard**（`Exgentic/exgentic`、Apache-2.0 IBM Research NeurIPS 2026 評価基盤＆リーダーボード、`arXiv:2602.22953`）。**Google Cloud Project Chrysalis**（2026-10-22 統制された自律 SRE 研究リファレンスアーキテクチャ；障害復旧数値はシミュレーション値と明記）。**NVIDIA NeMo User Sim**（`NVIDIA-NeMo/UserSim`、Apache-2.0 NeurIPS 2026 国勢調査ペルソナ基盤のユーザーシミュレーター）。**Anthropic ワーキングペーパー No. 2026-04『再帰的自己改善と AI 進歩のペース』**（2026-12-10、著者個人の見解、`acceleration-in-ai-capabilities` 解説記事併記）。タイムライン限定で **Ai2 次期 Olmo（72.6B / 4.1B MoE）** の 2026-12-10 NeurIPS プレビューを追記（重み未公開と明記）。

**~変更**

- **セキュリティとバージョンピン留め** — **MCP Reference Servers** を `v2.7.0` → **`v2.8.0`**（2026-12-11 セキュリティリリース：`mcp-server-fetch==2026.12.11` で `GHSA-hv7x-73r7-c6pf` 修正・`GHSA-3xw7-4r9f-3qf8` 完了、`@modelcontextprotocol/server-filesystem@2.4.3` で `GHSA-xchx-7969-4mm4` 完了、`mcp-server-git==2026.12.11` で Git `safe.directory` 信頼モデルへ委譲し `git_merge`/`git_checkout` に `destructiveHint: true` 付与）、**Claude Code** `v2.1.341` → **`v2.1.345`**（2026-12-10）、**Claude Agent SDK TypeScript** `v0.3.341` → **`v0.3.345`**（2026-12-10）・**Python** `v0.2.190` → **`v0.2.191`**（2026-12-10、PyPI 案内のみのタグ）、**OpenAI Codex CLI** `rust-v0.176.0` → **`rust-v0.177.1`**（2026-12-11、機能詳細は `rust-v0.177.0`；カタログとシナリオガイドを更新）、**OpenClaw** `v2026.12.7` → **`v2026.12.8`**（2026-12-10、115 PR の安定性・セキュリティ修正：`?token=` メディア認証拒否、`/pair` に `operator.admin` 必須化、ローカル Gateway プレビュー遮断、Node MCP 128 上限解消）、**OpenHands** `v1.52.0` → **`v1.53.0`**（2026-12-11、Automate カスタムイベントソース編集・削除）、**Hermes Agent** `v1.0.0` → **`v1.0.2`**（2026-12-11、デスクトップ版ビルド同梱と `hermes import` パス制限）へ更新。
- **プラットフォーム拡充と停止日ステータス整合** — **OpenAI `gpt-5` ファミリー（`gpt-5`・`gpt-5-mini`・`gpt-5-nano`・`gpt-5-pro`）および `o3` / `o3-pro`** の 2026-12-11 時点の実況を基盤モデル・アンチピック・タイムラインに反映（`developers.openai.com/api/docs/models/all` は 6 モデルすべてを **Shut down** 表示、`developers.openai.com/api/docs/deprecations` は Upcoming に `Deprecated` のまま残置）。**OpenAI ChatGPT Dots** に 2026-12-02 の全世界 Plus および EEA・英国・スイス拡大を追記。**GitHub Copilot** に 12/10 の**プログラマティックツール呼び出し**（パブリックプレビュー）と**画像生成 GA**（GPT Image 2.5 Flare）を追記。**PaddleOCR**（`v3.8.0`）および文書解析比較行に **PaddleOCR-VL-1.8**（`arXiv:2612.04209`、0.9B＋`PP-DocLayoutV4`、少数民族文字 8 種追加）を反映。新たに 404 となった **ROLL** の 2 リンクを修復（`github.com/alibaba/ROLL`・`v0.4.0` が 2026-12-11 に 404 → `arXiv:2506.06122` へ切替）。
- **PR 対応と保留中候補** — `CONTRIBUTING.md` の並列投稿ルールに基づき PR **#161**（`Floo`、`@pdonohoe02`；通算 1,080 PR、2026-12-09〜11 に 100 超リポジトリへ 562 PR、`getfloo/floo-cli` は 1 star）を見送り・クローズ。基準未満・未確認・プレリリース候補は引き続き保留：**Acestes Agent**（`BradPerbs/acestes-agent`、81 stars、非 OSI fair-code、V2EX 自律発見で 100 star 基準未満）、**MAI Code 2.1**（`microsoft.ai` 一次発表なし）、**Kimi Work** 12/11 拡張（`kimi.com/work` は SPA へ転送、二次報道のみ）、**Kimi Flash**、**LogicOrigin**、**Helm.ai Open Box**、**PyRUA-Coder 1.0**、**GoodCodeBench**、**Dotmail / Dots 発信**、**Grok 4.8**、**GPT-6.3 Astra**、**富士通 Kozuchi PHOTON 35B A3B**（HTTP 429）、**Midjourney V9**、**Nori SuperNori**、**Agent Arena**、**CAICT 方升**、**Meta Muse の Messenger 対応**、**Instinct RCS**、およびプレリリース（`Codex rust-v0.178.0-alpha.*`、`OpenClaw v2026.12.9-beta.3`、`Copilot CLI v1.0.125-*`、`Gemini CLI` nightly、`Graphiti v1.0.0rc1`、`Vercel ai@6.0.346`）。

### 2026-12-10 (PM) — 夜のリフレッシュ：Claude Duet、Gemini Transcribe 1 / Live 1、AlphaFold Kinome、Qwen-SVG、Ling-3.2-flash、Nanbeige4.3-3B、DeerFlow 2.0、A2UI 1.0、Cloudflare Search for Agents、ibisOffice、CivBench と 12 月終了告知（en/zh/ja）

カタログは各言語で 1,354 件から 1,371 件に増えました（基盤モデル、マルチモーダル、プロトコル、フレームワーク、ツール連携、Web 検索・データ、Physical AI、ベンチマーク、パーソナルエージェント、科学・生命科学、学習リソース、中国エコシステムにまたがる +17 件）。あわせて音声・オーディオモデル比較表（+2 行）、シナリオガイドのピン留め、2026 年 AI タイムライン、および 3 言語の変更履歴を更新しました。オープン PR（0 件）・オープン Issue（0 件）も確認済みです。

**+追加**

- **パーソナルエージェント、マルチモーダル、科学** — **Claude Duet**（2026-12-10 リサーチプレビュー終了・ウェイトリストなし；Pro/Max/Ultra/Team 向け、EEA/英国/スイス除く；Team は **2026-12-17** 自動有効化）、**Gemini Transcribe 1（`gemini-transcribe-1`）**（2026-12-10 GA バッチ音声認識：最大 8 時間・93 言語・15 分 8 話者分離・100 万トークンあたり `$1.25/$7.50` 約 `$0.0032/分`、`3.5-transcribe` 比 37% 減、無料枠は製品改善に利用）、**Gemini Transcribe Live 1（`gemini-transcribe-live-1`）**（2026-12-10 GA ストリーミング ASR：88 言語・8/16 kHz PCM・10 分セッション・`$2.50/$15.00` 約 `$0.0064/分`、音声・オーディオ比較表に 2 行追加）、**QVAC TranscribePsy2**（2026-12-10 Tether AI Research オンデバイス `0.6B`・`250M-EU-sub` ASR、HF `Apache-2.0` とブログの「研究・教育目的」記載の差異とベンダー申告 WER を明記）、**Qwen-SVG**（2026-12-09/10 Alibaba の研究報告とサンプルのみ — 重み・推論コード・API・LICENSE ファイルなしと明記）、**Volcengine 知識動画 Agent**（DeepSeek・Seedream・Seedance を統括する Volcengine Ark Managed Agents `knowledge-video` セッション／SSE API）、**AlphaFold Kinome**（2026-12-10 DeepMind・EMBL-EBI による 6 生物種・1.5 億件超の非商用予測＋Google Antigravity Science Skill；モデルの重みは未公開）。
- **モデル、プロトコル、フレームワーク、ツール、Web データ、Physical AI、ベンチマーク、プレイブック** — **Ling-3.2-flash**（2026-12-08 Ant Group の MIT 560B/25B ネイティブ・マルチモーダル MoE、1M コンテキスト、FP8 重み約 575 GB / 8×141 GB 級 GPU 目安）、**Nanbeige4.3-3B**（2026-12-08 Apache-2.0 Looped Transformer、非埋め込み 3B / safetensors 総約 4.17B、`trust_remote_code=True` 必須）、**Seed-Evolving（`doubao-seed-evolving`）**（ByteDance Volcengine Ark のローリング Agent/Coding モデル ID；初版 2026-06-23、最新調整 2026-11-05）、**Google A2UI 1.0**（2026-11-11 GA Apache-2.0 生成 UI プロトコル＆ネイティブレンダラ）、**DeerFlow 2.0**（ByteDance の MIT SuperAgent ハーネス；2026-02-28 に 2.0 書き換え、`v2.2.0` は 2026-11-04）、**Cloudflare Search for Agents**（2026-11-25 GA ワンクリック `/.well-known/search` Markdown API、`GET`/HTTP `QUERY` 対応）、**ibisOffice**（`ibisjp/ibis-office`、🇯🇵 AGPL-3.0 `v0.8.11` Rust/GPUI 製オフィススイート、stdio/HTTP MCP サーバー内蔵）、**SageVLA-A2**（🇨🇳 ⚠️ Unverified；2026-12-03 上海 AI Lab `arXiv:2612.06090`、ベース重み `CC BY-NC-SA 4.0`・コードリポジトリ `NOASSERTION`）、**CivBench（`civ6-mcp`）**（MIT NeurIPS 2026 76 ツール MCP 長期ベンチマーク、`arXiv:2609.02459`）、**Anthropic *Unhobbling Agent Harnesses***（2026-12-08 `claude.dev` 公開の Lance Martin 氏プレイブック、`harness-audit` / `prompt-audit` 同梱）。

**~変更**

- **バージョンピンとプラットフォーム更新** — **LangGraph** `1.3.1` → **`1.3.2`**（2026-12-10、Pregel への `TranscriptChannel` 統合、`meteorjson`、`langgraph-sdk>=0.4.16`）、**OpenAI Codex CLI** `rust-v0.175.0` → **`rust-v0.176.0`**（2026-12-10、既定の承認リクエスト直達、アーカイブ会話の検索・復元、複数画像貼り付け、`rust-v0.175.0` での `codex cloud`/`apply` 削除記述を維持）、**OpenHands** `v1.51.0` → **`v1.52.0`**（2026-12-10、拡張 Marketplace とチームフィルタ、Agent Canvas beta 注記を維持）、**goose**（`aaif-goose/goose`）`v1.62.0` → **`v1.63.0`**（2026-12-10、Anthropic 既定 Claude Sonnet 5.5・軽量 ACP バイナリ・rustls 耐量子鍵交換、カタログとシナリオガイドを更新）、**LiveKit Agents** `1.8.0` → **`livekit-agents@1.9.2`**（2026-12-10、Gemini Live Translate・Transcribe 1 / Live 1 対応）へ更新。**GitHub Copilot CLI `v1.0.124`**（2026-12-09）の古い「プレリリース」表記を**安定版**へ修正（Linux Computer Use の root 実行時 Chromium サンドボックス無効の注意を維持）。**MCP 予測可能なリリースサイクル**に次回目標仕様 **`2027-03-30`**（2027 年 3 月 30 日、現行出荷仕様は `2026-07-28` のまま）を追記。**Exa** に**評価額 70 億ドル・5 億ドルシリーズ D**（2026-12-09）を追記。
- **非推奨・リンク切れ修正・ライフサイクル修正** — **`gemini-omni-1.1-flash`** の AI Studio 非推奨化および `gemini-omni-1.2-flash` 自動転送の適用日を `2026-12-03` → **`2026-12-10`**（`changelog.md` 準拠）へ修正。**QwenCloud `decision-model-preview`** の **2026-12-14** 提供終了（2026-11-28 告知、代替モデル指定なし）を記録。**Moonshot `kimi-k2.6`**・**`kimi-k2.7-code`**・**`kimi-k2.7-code-highspeed`** の新規登録終了と **2026 年 12 月末**の API 全面停止予定（11/1 以前登録アカウントは停止まで利用可）を記録。**Tencent `hy4-preview`** 別名の **2026-12-07** 終了（`hy4` へ自動切替）を記録。新たに 404 となった 2 件を修復（**Microsoft Copilot Studio** → `learn.microsoft.com/en-us/microsoft-copilot-studio/`、`foredstudio/oleg-x402-tools` の 404 に伴い **OLEG x402 Audit Tools** → `x402.fored.id/llms.txt`）。
- **未追加 / 保留中** — `CONTRIBUTING.md` の自律キュレーション基準に従い、スター数未達のリポジトリ **Marionette**（`nt-cubic/Marionette`、46 stars）・**AnonHub**（`awoaCrim/AnonHub`、10 stars）・**SWE-Chain**（`CUHK-ARISE/SWE-Chain`、17 stars）は見送り。未確認／アクセス不可の候補は引き続き保留（Grok 4.8、富士通 Kozuchi PHOTON 35B A3B [HTTP 429]、Midjourney V9 [403/ログイン壁]、Nori SuperNori [403]、Agent Arena [Cloudflare]、Meta Muse の Messenger 対応、Instinct RCS、Rivian 2027、ChatGPT Dots 発信／Dotmail、DeepSeek IPO 報道、米下院法案ツイート、Simplefold2、Phai-A1-35B-1M [ライセンス未確認]、CAICT 方升 [WeChat 認証]、OpenSandbox AAIF、Juice-1、MiniMax M4 公開重み、GLM-5.5、Codex `rust-v0.177.0-alpha.7`/`rust-v0.178.0-alpha.1` プレリリース）。

### 2026-12-10 (Desk audit) — 現行モデルの既定、DeepSeek の視覚とピーク時間、Qwen4、Gemini 4 Carbon、非推奨の代替

**~変更**

- **シナリオガイド** — 複雑な推論は **GPT-6.2 Astra**、**Claude Fable 5.2**、**Claude Opus 5.5**、**GPT-6.2 Sol**、**Gemini 4 Carbon** の比較になった。コーディングの基線は **GPT-6.2 Sol** で、より難しい課題は **GPT-6.2 Astra** か **Claude Fable 5.2** に出す。OpenAI エコシステムの既定は **GPT-6.2 Sol** と **GPT-6.2 Astra** へ移った。Anthropic は **Claude Fable 5.2**（`claude-fable-5-2`）を名指しする。Gemini エコシステムの既定は **Gemini 4 Hydrogen**、**Gemini 4 Neon**、**Gemini 4 Carbon** へ移った（[最新モデル](https://developers.openai.com/api/docs/guides/latest-model)、[GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)、[Fast モード](https://platform.claude.com/docs/en/build-with-claude/fast-mode)、[モデルの選び方](https://aistudio.google.com/docs/choosing-a-model)；2026-12-10 確認）。
- **DeepSeek のピーク時間** — 低コスト推論、最安のツール呼び出し、API 費用を抑える三箇所で、ピークは UTC 01:00–04:00 と 06:00–10:00、月曜から金曜、中国の祝日を除く、と書いた。週末とそれらの祝日は終日オフピークである（[価格](https://api-docs.deepseek.com/quick_start/pricing/)；2026-12-10 確認）。
- **Qwen4** — 中国語エージェントと中国市場の既定は **Qwen4-Max**（`qwen4-max`）になった。MIT/Apache と許容的ライセンスのセルフホストに **Qwen4-35B-A3B** を加えた（Apache-2.0。カードは 35B に加え 20B の n-gram 埋め込みと 2B MTP を保存する）（[テキスト生成](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)、[重み](https://huggingface.co/Qwen/Qwen4-35B-A3B)；2026-12-10 確認）。
- **比較表** — **Gemini 4 Carbon** の API 行を追加した（$4.00 / $20.00、キャッシュ入力 $0.20、無料枠の対象外）。GPT-6.1 Terra の備考は、キャッシュ入力 $0.05 と、272K 超で入力/キャッシュ 2 倍・出力 1.5 倍になった。DeepSeek V4.1-Flash のモダリティは、API・ローカル・中国語の各表でテキストと画像である。ローカルの Qwen4 は動画を加えた。GLM-5.4 は動画とファイルを加えた。GLM-5.3-Flash のコンテキストは 1M である。Veo 3.1 は Gemini API プレビューが 2026-10-22 に終了したと記す。画像行の名称は `gpt-image-2.6-sunburst` / `gpt-image-2.6-flare` である（[Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon)、[OpenAI 価格](https://developers.openai.com/api/docs/pricing)、[DeepSeek 価格](https://api-docs.deepseek.com/quick_start/pricing/)、[Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B)、[Z.ai 価格](https://docs.z.ai/guides/overview/pricing)、[GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)、[Veo](https://ai.google.dev/gemini-api/docs/veo)、[画像生成](https://developers.openai.com/api/docs/guides/image-generation)；2026-12-10 確認）。
- **非推奨** — `o3` は `gpt-6.2-sol`、`o3-pro` は `reasoning.mode: pro` の `gpt-6.2-sol`、`o4-mini` は `gpt-5.6-terra`。`gpt-5` ファミリーはそれぞれ `gpt-6.2-sol`、`gpt-6.1-terra`、`gpt-6-luna`、`reasoning.mode: pro` の `gpt-6.2-sol`。Sonnet 4.5 は 2026-11-30 に Anthropic 運用基盤で退役し、Amazon Bedrock（`bedrock-runtime`）では非推奨モデルとして残る（[OpenAI 非推奨表](https://developers.openai.com/api/docs/deprecations)、[Anthropic 非推奨](https://platform.claude.com/docs/en/about-claude/model-deprecations)；2026-12-10 確認）。

### 2026-12-10 (AM) — 朝のリフレッシュ：Google AI Ultra コーディングエージェント試験、FLUX 3.1 Video、Ideogram 4.6 Dev、Magenta RealTime 3、SPECTER3、日中モデル、ローカルランタイム、12/11 ChatGPT 終了予定（en/zh/ja）

カタログは各言語で 1,323 件から 1,354 件に増えました（基盤モデル、マルチモーダル、プロトコル、IDE、ツール、セキュリティ、ローカルランタイム、Web データ、コーディングエージェント、Physical AI、シミュレーション、ベンチマーク、ブラウザエージェント、パーソナルエージェント、エンタープライズプラットフォーム、AI 研究ツール、論文にまたがる +31 件）。あわせて埋め込みモデル比較表、2026 年タイムライン、`README.ja.md` の文法・バッジ整合修正、および 3 言語の変更履歴を更新しました。

**+追加**

- **モデル、マルチモーダル、研究** — **NVIDIA Nemotron 4（Super/Ultra/Lightning）＆ Nemotron 3.5 Decision**（12/1 GTC ワシントン D.C. ロードマップ発表、Nemotron 4 Super は 2027 年初頭予定）、**Swallow LLM（`GPT-OSS-Swallow`・`Qwen3-Swallow`）**（東京科学大学・産総研、Apache-2.0）、**NEC cotomi v3**（デジタル庁ガバメント AI「源内」試用選定）、**ZGCM-1.5-27B**（🇨🇳 Apache-2.0、`arXiv:2612.09708`、ベンチマーク特化の注意点付き）、**SenseNova U1.6 8B**（🇨🇳 SenseTime の Apache-2.0 統合 MoT 自己修正画像モデル）、**FLUX 3.1 Video**（2026-12-09、BFL マルチ参照音声付き動画 API）、**Magenta RealTime 3**（2026-12-08、2.3B 生伴奏モデル、Apache-2.0 コード / CC BY 4.0 重み）、**SPECTER3**（2026-12-08、Ai2 の Apache-2.0 科学論文・特許埋め込み＋比較表行）、**Workspace Models**（CoRL 2026、`arXiv:2609.20820`）、**Anthropic 事前学習ミスアライメント研究ノート**（2026-12-09）。
- **コーディング、IDE、ローカルランタイム、ツール、プロトコル、Web データ** — **Google AI Ultra サードパーティコーディングエージェント・パイロット**（2026-12-09〜2027-01-09、7 社連携、個人 Ultra 限定）、**Orca**（`stablyai/orca`、MIT コーディングエージェント並列運用基盤）、**Qoder (Qoder CN)**（🇨🇳 `0.6.1`〜`0.6.8` Alibaba の商用エージェントワークスペース）、**OpenDesign**（`nexu-io/open-design`、Apache-2.0 協調型 AI デザインワークスペース）、**Magnitude**（`magnitudedev/magnitude`、Apache-2.0 の GPU/RAM/SSD 分散 Rust 推論エンジン）、**mcpfs**（`openai/mcpfs`、Apache-2.0 Linux FUSE/virtio-fs MCP 開発者デモ）、**sculta**（`wrong-nebula/sculta`、GPL-3.0 純 Rust B-rep 3D MCP エンジン；`forma` から転送）、**Agent Reach**（`Panniantong/Agent-Reach`、MIT、Chrome ログイン複製・非公式スクレイパー・PyPI 同名衝突の注意点付き）。
- **セキュリティ、Physical AI、シミュレーション、ベンチマーク、ブラウザ、パーソナル、エンタープライズ** — **NVIDIA Model Risk Bench**（12/1、Microsoft・Open Secure AI Alliance と共同開発）、**Microsoft "AI Safety Can't Wait"**（12/8 政策白書）、**Decepticon**（`BitterSecurity/Decepticon`、Apache-2.0 認可レッドチームエージェント）、**ARTEX**（`BaaRai/ARTEX`、AGPL-3.0 認可ペンテスト継続版；`Autumn-27/ARTEX` は 404）、**Kairos 3.2 / 開悟世界モデル 3.2**（🇨🇳 Apache-2.0 14B 世界・行動モデル、`arXiv:2612.00978`）、**Neso（ロボット操作エージェント）**（🇨🇳 ⚠️ Unverified；HF 重み Apache-2.0、コードリポジトリに LICENSE なし、`arXiv:2612.02557`）、**SceneSmith**（MIT、ICML 2026 Spotlight、`arXiv:2602.09153`）、**StepShield**（NeurIPS 2026 時系列ガードレールベンチマーク、`arXiv:2601.22136`）、**Karpo Decision 27B Act + `karpo-browser`**（Apache-2.0 の System-1/2 ブラウザスタック、チーム独自計測 Browserbase v2 84%）、**Meta Muse（パーソナル AI エージェント）**（12/7 EU アプリ＆WhatsApp GA）、**LobsterAI**（🇨🇳 NetEase Youdao の MIT デスクトップエージェント、DeepSeek Harness 内蔵）、**AutoWonder**（🇨🇳 Alibaba Cloud の MIT ソフトウェアデリバリー基盤、`1.4.1`）、**NEC cotomi Agent**（Microsoft Marketplace 商用 GA）。

**~変更**

- **プラットフォーム、モデル、SDK 更新** — **Google Workspace Gemini Agent と Minis** に 12/9 CEO 記事の詳細（管理者オプトインの Claude Opus 5.5 / Sonnet 5.5、翌週 OpenAI プレビュー、出典明記の Knowledge Catalog 指標、Databricks/Snowflake プレビュー）を追記。**Google AI Ultra** に 12/9〜1/9 コーディングエージェント試験を追記。**Nano Banana 3** に公式 Gemini API のプロンプト可能な高密度視覚認識（インスタンスセグメンテーション・メートル深度・3D 表面法線）と 2K/4K/8K 直接アップサンプリングを追記。**Ideogram 4.6** に 12/9 公開の **Ideogram 4.6 Dev** 9.3B 公開重み（年商 100 万ドル未満商用可の非商用モデル規約・Apache-2.0 コード）を追記。**GitHub Copilot** に 12/9 のコードレビュー重要度フィルター GA と Office キャンバス編集プレビューを追記。**Grok Bot** を `v1.9.0` → **`v1.10.0`**（12/9）へ更新。Claude Security Center に **Unified Claude CMEK GA**（12/9）を追記。バージョンピン留め更新：**Mastra** `@mastra/core@1.88.0` → **`1.89.0`**（12/10）、**LangGraph** `1.3.0` → **`1.3.1`**（12/10）、**OpenClaw** `v2026.12.6` → **`v2026.12.7`**（12/9、`41→42` DB バックアップ注意を維持）、**OpenAI Go SDK** `v4.4.0`、**OpenAI Java SDK** `v5.0.1`、**Superpowers** `v6.3.0` → **`v7.0.2`**。**Agents' Last Exam (ALE)** に `rdi-berkeley/agents-last-exam` と `arXiv:2606.05405` を追記。
- **非推奨と品質修正** — **2026-12-11** の **ChatGPT Advanced / Standard Voice** ピッカー終了（ライブ映像・画面共有と読み上げの例外あり；API 停止ではない）および **Custom GPTs** 終了（FedRAMP・承認済み Enterprise 猶予は **2027-02-28** まで；プラグイン移行、カスタム Actions は非移行）を記録。**Ponytail** の古い固定 `103,000+ stars` 記述を削除。3 言語の **Mistral Large 3** 記述を整合（GA 版 Mistral Large 4 が後継）。ベンチマーク章の古い確認日（`2026-11-01` → `2026-12-10`）を更新。`README.ja.md` の文法誤り（`をご読みください` → `をお読みください`）を修正し、`README.zh-CN.md` と `README.ja.md` に `Categories-38` ヘッダーバッジを揃えた。
- **未追加 / 保留中** — `antdigital-ai/LingDT-Decision-Fast-1.0`（HF・ModelScope ともにライセンス未記載）、`SkyworkAI/SkyAudio-V1`（ライセンス不明）、Midjourney V9（`docs.midjourney.com`/`midjourney.com` は 403、`updates.midjourney.com` はログイン必須）、12/9 Agent Arena Index（`arena.ai` が Cloudflare 検証）、Meta Muse の Messenger 対応（`about.fb.com`/`ai.meta.com` の一次発表なし）、富士通 Kozuchi PHOTON 35B A3B・Takane（`global.fujitsu` HTTP 429）、Nori SuperNori（403）、`Omni-Reason-1`（範囲外の CV 動画モデル）、`AIGeeksGroup/MotionMamba2.0`（評価済み、55 stars のため信号対雑音比重視で見送り）、`CoMemor`（90 stars で基準未満）、`feder-cr/git-ai`（ライセンス `NOASSERTION`）、MiniMax M4 公開重み / GLM-5.5 / World Labs Atlas / Grok 4.8（未公開）、ミラーのみの Product Hunt / Show HN 項目、プレリリースタグ（`Codex rust-v0.177.0-alpha.6`・`OpenClaw v2026.12.9-beta.2`・`Copilot SDK v2.0.12-preview.1`・`Gemini CLI v0.74.0-preview.0`・`OpenCode cli-rs-v0.1.0-preview.5`）。

### 2026-12-09 (PM) — 夜のリフレッシュ：Workspace Gemini Agent & Minis、Claude Security Center & 非同期ツール、英国 AISI サイバーレンジ評価、音声/ロボティクス/研究新作、セキュリティピン留め & OpenAI 2027 年 API 停止予定（en/zh/ja）

カタログは各言語で 1,300 件から 1,323 件に増えました（基盤モデル、ツール連携、サンドボックス、セキュリティ、LLM ゲートウェイ、コーディングエージェント、Physical AI、環境・シミュレーション、ベンチマーク、ブラウザエージェント、音声エージェント、モバイルエージェント、エンタープライズプラットフォーム、AI 研究ツールにまたがる +23 件）。あわせて比較表、シナリオガイド、2026 年タイムライン、`README.ja.md` の既存文字崩れ 8 箇所の修正、`MAINTENANCE_BRIEF.md`（25 → 38 カテゴリ）、および `.github/workflows/pr-spam-guard.yml` を更新しました。

**+追加**

- **エンタープライズ、ゲートウェイ、ツール** — **Google Workspace Gemini Agent と Minis**（2026-12-09 GA；Personal Minis 順次展開、`@agents` 付き Team Minis プレビュー）、**Gemini Managed Agents ダッシュボード**（2026-12-08、Google AI Studio `Observe > Agents`）、**Concept (`Operator`)**（2026-12-08、a16z 主導シード 1,800 万ドル）、**NEC cotomi Gateway**（2026-11-05 GA、機密情報マスキング + オンプレ振り分け + コスト最適化）、**`gemini-api-cli`**（`v0.7.0`、2026-12-09、Decisions API + 既定 `gemini-nano-banana-3`）、**AgentPhone**（2026-12-09 GA、シード 450 万ドル、音声/SMS 統合 Webhook & MCP）。
- **モデル、セキュリティ、コーディング** — **PLaMo 3.1 Prime**（2026-10-27 GA、クラウド/オンプレ両対応のリアルタイム Web 検索と自律型 Deep Research）、**GLM-5.3-FlashX & GLM-5.3-FlashX-Legal**（Z.ai API 料金表 `$0.37 / $0.075 / $1.25`）、**Claude Security Center とエンタープライズ制御**（2026-12-09 GA + IP 許可リスト Admin API ベータ + Managed Agents カスタムツール権限ポリシー）、**英国 AISI サイバーレンジ評価**（2026-12-08 政府評価、Doing Life / Doing Life Advanced / Zero Energy における Kimi K3.1 Pro 対 Claude Mythos 5）、**AWS Project Code Confidence (Project C2)**（re:Invent 2026 招待制プレビュー、LLM + Lean/有界モデル検査）、**Context Mode**（`v2.2.11`、Elastic License 2.0 ELv2 非 OSI ソース公開、35K+ stars）。
- **音声、モバイル、ブラウザ、ロボティクス、シミュレーション、研究、ベンチマーク** — **Sophon-Realtime v2 (29B)**（`v2.0.0`、Apache-2.0 オープンウェイト、2026-12-08）、**AmphionLive**（Apache-2.0 コード + 0.6B〜9B モデルとライブハーネス、`arXiv:2612.13684`）、**Qwen Audio Agent**（🇨🇳 Apache-2.0、`v2.2.0`、3.3K+ stars、`arXiv:2609.25195`）、**Phone Harness**（MIT、7.1K+ stars、`phone-harness/mcp` 併設、米国組織）、**Dew Browser**（2026-12-03 GA、macOS 15+ Chromium/WebKit エージェントブラウザ）、**SenseNova-RoboRSI**（🇨🇳 Apache-2.0 フレームワーク、RoboDojo、9B/27B 重み、1.4K+ stars）、**ELYZA Robotics**（2026-10-27 KDDI グループ フィジカル AI 新会社、研究開発 300 億円投資）、**EdenLive**（Apache-2.0 24+ fps ワールドモデル生成レンダラー、`arXiv:2612.11880`）、**Theta (Weight Space Labs)**（MIT 3B/1B/200M 重み空間基盤モデル）、**AI4Sci-Bench**（`arXiv:2612.13502`、CC BY-NC-SA 4.0）、**RSI-Exam 1.0**（MIT、`arXiv:2612.12838`）。

**~変更**

- **バージョンとセキュリティのピン留め** — **Claude Code** `v2.1.340` → **`v2.1.341`**（2026-12-09、サンドボックス実行時の保存済み SSH/クラウド認証情報の既定読み取り停止 + `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` + `sandbox.failIfUnavailable`）、**Claude Agent SDK TypeScript** `v0.3.340` → **`v0.3.341`**、**OpenAI Agents SDK** 安定版 `v0.26.2` → **`v0.27.0`**（`v1.0.0-alpha.6` はプレリリース維持）、**OpenCode** `v2.5.0` → **`v2.5.1`**、**Microsoft Copilot SDK** **`v2.0.11`**（GPT-6.1 Sol より GPT-6.2 Sol を優先）、**FastMCP** `v4.2.7` → **`v4.2.8`**（「You Shall Not Passthrough」プロキシ Bearer トークン修正）、**Google ADK Python** `v2.16.0` → **`v2.16.1`**（Gemini 4+ Live と HTTP 401 時の mTLS 証明書再読み込み）、**Mastra** `@mastra/core@1.87.0` → **`@mastra/core@1.88.0`**（`@mastra/platform-workspace@2.0.0` で Railway サンドボックスを削除し E2B に統一）、**Vercel AI SDK** **`ai@7.1.4`**。
- **プラットフォーム、料金、URL、ランタイム更新** — **Claude Platform 2026-12-09** 更新を統合（Messages API と Managed Agents の非同期ツール、セルフホストの一時停止と WAG ベータ、Compliance API のコネクタ読み取りと Microsoft Purview MIP ラベルのベータ、Microsoft 365 書き込みツール `Always ask` GA、Claude Explore ベータ）。**Hindsight** のリポジトリ/バッジ URL を `vectorize-io/hindsight` → **`hindsightai/hindsight`**（68K+ stars）へ更新。カタログと比較表に **GLM-5.3-Flash** の API 料金（`$0.15 / $0.03 / $0.50`）を追記。**Qwen-Audio-3.1-TTS-Flash** の EU（ドイツ・フランクフルト）展開範囲を注記。**vLLM** に 2026-12-07 の同居 RL 向け GPU スリープモード記事を追記し、AI 研究ツールとシナリオガイドの古い `v0.28.0` 記述を `v0.35.0` へ更新。
- **非推奨とライフサイクル** — OpenAI の 2027 年 API 停止予定を記録（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）：TTS（`tts-1`・`tts-1-hd`・`gpt-4o-mini-tts*`）**2027-01-06**、EU の GPT-5.2/5.4/5.4-mini `fast`/`priority` 層 **2027-01-11**、**GPT-4o / GPT-4.1** API **2027-01-14**、旧 realtime/audio スナップショット **2027-01-20**、`gpt-5.5-cyber-preview` **2027-02-01**、`whisper-1` API と `gpt-4o-transcribe*` **2027-02-26**、`gpt-5.3-codex`/`gpt-5.4-nano`/`gpt-5.1` **2027-04-01**、`gpt-realtime-2` **2027-06-01**。`gpt-image-2` の非推奨告知日を **2026-11-10** に整合（停止予定日は 2027-02-10 のまま）。単独版の **Claude Design**（`claude.ai/design`、**2026-12-14** 閉鎖）および **Claude Science** アプリ（**2026-12-16** 閉鎖、Enterprise は **2027-01-08**）の終了予定を追加。
- **リポジトリ整備と Issue 対応** — `README.ja.md` の既存文字崩れ・簡体字混入 8 箇所を修正、`MAINTENANCE_BRIEF.md` を 25 → 38 カテゴリへ更新、`.github/workflows/pr-spam-guard.yml` に不足していた `issues: write` 権限を追加（`startup_failure` の根本原因は GitHub の公開リポジトリ既定 `pull_request_target` ポリシー制限と特定）、解消済みのリンク切れ Issue **#159** をクローズ。
- **未追加 / 保留中** — `SkyworkAI/SkyAudio-V1`（特定可能なライセンスなし）、`global.fujitsu` Kozuchi PHOTON 35B A3B（HTTP 429）、Meta Muse の Messenger 対応（`about.fb.com`/`ai.meta.com` の一次発表なし）、Nori SuperNori（403）、CAICT「方升」ベンチマーク（一次 PDF なし）、`bytedance/UI-TARS` / `UI-TARS-desktop`（アーカイブ済み）、Grok Bot 1.10.0（公式変更履歴は 1.9.0 まで）、A2A 仕様改訂（公式サイトは v1.0 継続）。

### 2026-12-09 (v2) — Almanac v2：38 カテゴリ、117 シナリオの選定デスク、あいまい検索、5 件比較、改訂履歴の多言語化（en/zh/ja）

カタログは 25 カテゴリから 38 カテゴリになり、新しい 13 章で 203 件のエントリが増えました。選定デスク、比較表、ウェブサイトを全面的に改めました。

**+追加**

- **RAG の後に 6 章を追加** —— モデルランタイムと推論サーバー（20）、LLM ゲートウェイとルーター（13）、ファインチューニングとポストトレーニング（19）、プロンプトエンジニアリングと管理（14）、ドキュメント AI と解析（12）、エージェント向けウェブデータ（12）。
- **アプリケーション 7 章**をエンタープライズエージェントプラットフォームの後に追加（113 件）——エージェントホスティングとデプロイランタイム、ワークフロー自動化とエージェントパイプライン、データ・分析・Text-to-SQL エージェント、カスタマーサービス・営業・マーケティングエージェント、DevOps・SRE・SecOps エージェント、科学・医療・ライフサイエンスエージェント、金融・法務・プロフェッショナルサービスエージェント。
- **選定デスク** —— シナリオガイドを 58 件から 117 件（12 グループ）に拡大。各シナリオに既定の推奨と、出典付きの選択肢 3〜6 件（「向いている / 注意点」付き）があります。たとえばセルフホスト型パーソナルアシスタントは Hermes Agent、OpenClaw、Khoj、Open WebUI、LibreChat、Jan を扱います。スタックレシピは 8 件から 23 件、アンチピックは 19 件から 39 件に増えました。
- **比較** —— 判断表 38 件、比較軸をより詳しく。
- **ウェブサイト** —— すべての検索であいまい一致（頭文字、略称、タイプミス、日中文字。`sd` で Seedance が見つかります）と高度な演算子（`is:` `in:` `stars:` `after:` `lang:` `license:` `type:` `sort:`、引用符フレーズ、`-除外`、`a|b`）に対応し、構文ヘルプを表示できます。章、選定デスク、年表、改訂履歴、比較にフィルターと並べ替えを追加。最大 5 件のツールや表の行を並べて比較できるサイト全体の比較トレイ（「差分のみ」、共有リンク付き）。選定デスクのシナリオに選択肢リストを表示。
- **改訂履歴の多言語化** —— `CHANGELOG.zh-CN.md` と `CHANGELOG.ja.md` を追加。サイトは各リリースを読者の言語で表示し、翻訳がない場合のみ英語に戻して明示します。
- **自動化** —— 選定デスク、比較表、スタックレシピ、アンチピックの正確さと鮮度を毎日 1 回 Grok が監査します。従来の 1 日 2 回のカタログ同期も継続します。

**~変更**

- **レシピと推奨のモデル更新** —— Qwen4-35B-A3B、Gemini 4 Hydrogen、Deepgram Nova-3、[Eleven v4](https://elevenlabs.io/blog/eleven-v4)（2026-09-28 リリース）が旧モデルを置き換え、ElevenLabs のカタログ項目、音声モデル表、読み上げシナリオも Eleven v4 に更新しました。
- **ブラウザースモークテスト** —— 3 言語のすべてのページと、検索、フィルター、比較トレイ、多言語の改訂履歴を検証します。

### 2026-12-09 (AM) — 朝のリフレッシュ：Meta Muse Ember 1.1 / Wonder、中国語・日本語モデル、セキュリティのピン留め、ロボティクス/ベンチマーク & PR #157 (en/zh/ja)

カタログは各言語で 1,061 件から 1,098 件に増えました（基盤モデル、マルチモーダル、プロトコル、ツール連携、セキュリティ、コーディングエージェント、Physical AI、ベンチマーク、デスクトップエージェント、エンタープライズ、AI 研究ツール、中国エコシステムにまたがる +37 件）。あわせて 9 つの比較表、シナリオガイド、アンチピック（+2 行）、2026 年タイムラインも更新しました。

**+追加**

- **基盤モデルと地域ラボ** — Meta **Muse Ember 1.1**（`muse-ember-1.1`、2026-12-08 に Meta Model API で GA — 12 月 8〜15 日は無料、標準は 100 万トークンあたり `$0.07/$0.002/$0.35` で長文コンテキスト割増なし、1M コンテキスト / 524K 出力 — かつ Google Cloud Gemini Enterprise Agent Platform で `meta/muse-ember-1.1` としてプレビュー提供）、Meta **Muse Wonder / Muse Wonder Full**（`muse-wonder-1.0`、`$4/$0.20/$20`）、**OpenAI Frontier Models & Codex on Google Cloud Model Garden**（2026-10-21）、**Tencent Hy4**（770B/49B MoE、1M コンテキスト、約 1.55 TB BF16、Tencent Hy License）、**StepFun Step 5 Preview**（604B HF / 600B-27B アクティブ、1M コンテキスト、2026-10-15、StepFun 独自ライセンス）、**InfiX-V1-base**（MIT、オープンなベース重みのみ、209B/210.6B safetensors、14B アクティブ）、**Rakuten AI 3.0 & 3.0.1**（約 700B の日本語 MoE、Apache-2.0、EU 制限付きのゲート付き）、**NII LLM-jp-4 & ELYZA-Thinking-1.0**（`33B` dense / `32B-A3B` MoE、Apache-2.0）、**NTT tsuzumi 2**（2026 Vision 更新と低データ領域チューニング）。
- **マルチモーダル、音声、埋め込み** — **Canva Cora**（2026-12-08）、**HappyWan**（Alibaba ホストの 45 秒シングルショット / 70 参照動画生成、`happywan` & `happywan-prime`）、**Qwen-Audio-3.1-Understanding**（64K ASR + 話者分離 + 音声理解）、**Qwen-Image-3.0-Pro**（4.5K 入力、密レイアウト、10 px テキスト）、**Qwen3.7-Text-Embedding**（256〜2560 次元、入力トークン上限はドキュメントで確認できるまで `—` のまま）。
- **プロトコル、SDK、セキュリティ、エンタープライズ** — **Workload Authorization Grant (WAG)**（Anthropic / OAuth IETF Internet-Draft、2026-12-08）、**OpenAI Java SDK 5.0**（`v5.0.0`、Apache-2.0、Kotlin 2.3+）、**OpenAI Go SDK 4.0**（`v4.0.0`、Apache-2.0）、**QuickBooks & Intuit Accountant Suite in Claude**（2026-12-08）、**Formal**（$35M シリーズ A、エージェント向けネットワークセキュリティのリバース/フォワードプロキシ）、**Immuta Agentic Data Access**（短命の委任エージェント認可）、**AWS WAF AI Security**（`AWSManagedRulesAISecurityRuleSet`、2026-11-23 GA）、**AWS Quick**（エンタープライズ AI ワークスペース）。
- **コーディング、デスクトップ、研究、Physical AI、ベンチマーク** — **NVIDIA nanolize**（Apache-2.0、`arXiv:2612.10354`）、**MiniMax Code（`mcode` v0.8.5）**（MIT、リポジトリ作成 2026-06-01、更新 2026-12-07）、**Sakana AI AutoSim**（Apache-2.0、2026-12-09）、**Open Vetta**（`v0.6.46`、Apache-2.0）、**PI-Desktop**（`v0.24.0` 安定版 / `v0.25.0-beta.2`、LGPL-3.0、8.5K+ stars）、**LiveAgent**（`v2.0.44` 安定版、MIT、2.2K+ stars）、**Spirit v1.8**（コードは MIT / 重みは別条件）、**Hy-Embodied-Apexio-1.0**（コードと PerAction 重みは Apache-2.0、`*-hy05` は Tencent HY Community License のもと）、**Ash（Multiverse Computing）**（CompactifAI π0.5 圧縮、売上 $20M 未満に限定した商用ライセンス、シミュレーテッドベンチマーク）、**HABIT**（NeurIPS 2026 Evaluations & Datasets Track 最優秀論文次席）、**BenchCAD 2.1 Core on Kaggle Benchmarks**（研究用ハーネスとのスコア非互換性の注意付き）、**EmbodiVerse**（`arXiv:2612.04362`、学術利用ライセンス、`2612.07456` とは別）、**RoboEscape**（`arXiv:2612.02012`、Apache-2.0）。

**コミュニティ貢献**

| 提出 | 貢献者 | カタログに追加された内容 |
| --- | --- | --- |
| [#157 · OLEG x402 Audit Tools](https://github.com/Zijian-Ni/awesome-ai-agents/pull/157) | @foredstudio | en/zh/ja 全体で、メインの `Model Context Protocol (MCP)` ディレクトリ内に手動で取り込み（公式の `MCP Servers — Top Integrations` テーブルから移動）、⚠️ Unverified タグを付与。HTTP 200 を返す GitHub リポジトリ（`foredstudio/oleg-x402-tools`）にリンクし、`https://x402.fored.id/mcp` と `https://x402.fored.id/llms.txt` をインラインで参照（ルートを素で開くと HTTP 402 を返す）。リポジトリは MIT のドキュメント/マニフェストだが、ホスト型の有料 Base USDC x402 サービス（自己監査済み 173 ツール、無料の `/api/sample/*` プレビュー）はプロプライエタリであると明確化し、過大な「deterministic」という表現を削除した。注: 投稿者は 2026-12-08/09 に OLEG 関連の awesome リスト提出を 50 件以上開いており、オーナーの緩やかな実在性・関連性ポリシーの下、透明性を開示したうえで取り込んだ。 |

**~変更**

- **セキュリティ修正、ライフサイクル、非推奨** — **Pydantic AI** を `v2.79.0` → **`v2.80.0`** に更新（2026-12-08/09）。`<=2.79.0` に影響する 4 件のセキュリティ勧告（High の `CVE-2026-148141` ブラウザ外向き通信バイパスを含む）を修正し、アンチピック項目も追加。**Google Lyria RealTime**（`lyria-realtime-exp` / Live Music API）に 2026-12-08 付で非推奨、**2026-12-15** 停止予定と注記。**OpenAI `gpt-image-2`** に 2026-11-05 付で非推奨、**2027-02-10** 停止予定（`gpt-image-2.6-sunburst`/`flare` へ移行）と注記。**Claude Sonnet 4.5** の API 退役（2026-11-30、Anthropic 運営プラットフォーム。現行の Sonnet 4.6 とは別）、**Opus 4.5** の退役予定（2027-01-22）、**Opus 4.8** の fast モード削除（2026-11-30）を注記。**Codex GPT-5.6 Sol & Terra** のピッカー削除（2026-12-02）と自動切替（2026-12-23）は、API 停止ではなく ChatGPT/Codex の製品サーフェス上の変更であると明記。**CopilotKit `v1.92.0`** が OpenBot 下で資格情報付き CORS 修正を破壊する点を記載。
- **バージョンピンとプラットフォーム更新** — **Codex CLI** `rust-v0.175.0`（2026-12-09、`codex exec --cloud`、レガシーの `codex cloud`/`apply` を削除）、**Claude Code** `v2.1.340`（2026-12-08、`lockedEffortLevel`）、**Claude Agent SDK TypeScript** `v0.3.340`（今後の MCP v1 ピア削除）、**Gemini CLI** `v0.73.0`（MCP OAuth オリジンチェック）、**OpenCode** `v2.5.0`（共有リモート MCP プール + `plugin.use` の厳格化）、**OpenClaw** `v2026.12.6`（Gateway DB スキーマ `41→42` + メモリ汚染の隔離）、**LangGraph** `1.3.0`（Python 3.10 を削除）、**CrewAI** `1.15.51`、**Agno** `v3.3.2`、**Browser Use** `1.0.12`（DevTools オーバーレイのハイライト）、**OpenAI Agents SDK** `v1.0.0-alpha.6` プレリリース（`max_turns=None` が既定、安定版は `v0.26.2` のまま）、**Copilot CLI** 安定版 `v1.0.122`/`v1.0.123` と `v1.0.124` プレリリースの Linux Computer Use 注記、**Gemini Robotics ER 2** `gemini-robotics-er-2-streaming-preview`（2026-12-08）、**Claude Platform Centralized Management GA** + WAG ベータ（2026-12-08）、**MiniMax M4** + オープンソース **MFlashKV**（MIT、アンチピックで 99.4% は GB あたりのストレージ媒体コストのみと注記）、**Grok Bot** `v1.9.0`。
- **未追加 / 保留中** — Google Anneal（範囲外の Rust 検証器）、Grok 4.8（xAI のドキュメント/変更履歴に記載なし）、DeepSeek V5/V4.2、GLM-5.5、Kimi K3.5、完全版 Step 5（JS シェル）、Seedance Space、`factory-ai/droid`（404）、Z.AI GLM 5.3 Flash Cybersecurity / HeimdaLLM、NVIDIA Nemotron-Labs-Sigma 8B / STRATA、Akamai Agent Security（403）、Nori SuperNori（403）、Cursor の 12 月 7 日以降の項目、Stockmark-DocReasoner（いいね 0 / ダウンロード 84）、Karpo Decision 31B、未検証のトレンドミラーリポジトリ。

### 2026-12-08 (PM) — 夜のリフレッシュ：Amazon Ergo、Nano Banana 3、AWS re:Invent の波、日本語/中国語モデル、プロトコル & PR #156 (en/zh/ja)

カタログは各言語で 1,018 件から 1,061 件に増えました（基盤モデル、マルチモーダル、プロトコル、フレームワーク、サンドボックス、セキュリティ、RAG、コーディングエージェント、Physical AI、ベンチマーク、ブラウザ、パーソナルエージェント、エンタープライズ、オブザーバビリティ、論文、中国エコシステムにまたがる +43 件）。あわせて比較表、シナリオガイド、アンチピック、注目プロジェクト、2026 年タイムラインも更新しました。`README.ja.md` の混在スクリプトのタイポグラフィと中国語全角カンマも修正しました。

**+追加**

- **基盤モデルと地域ラボ** — Amazon Ergo（1.1T / 55B アクティブのオープンウェイト MoE + Bedrock `$1/$0.03/$3`、セクション名を `Amazon (Nova & Ergo)` に変更）、Google Gemini Robotics 2.5（2026-11-10）、NVIDIA Nemotron-Cascade（NeurIPS 2026 Main Track 最優秀論文賞、2026-12-08）、Sakana AI Applied Research Lab（*Sawara Small* のロードマップに関する注意付き）、Preferred Networks `PLaMo 3 Translate`（8B API 2026-12-08 + オープンウェイト）& `PLaMo 3.0 Fin`、SB Intuitions `Sarashina3.2v nano thinking` & `Sarashina3.2 mini thinking`、China Telecom `Xing4.1-Preview`（285B/17B、Apache-2.0）、OpenBMB `MiniCPM5-15B-A2.5B`（15B/2.5B、Apache-2.0）。
- **マルチモーダルと画像生成** — Google Nano Banana 3（`gemini-nano-banana-3`、2026-12-08 GA、入力 `$1.50/1M`、テキスト/思考出力 `$7.50/1M`、画像出力 `$30/1M` ≈ 1K あたり `$0.0336`、2K `$0.0504`、4K `$0.113`、8K `$0.3402`）、Baidu Unlimited SVG（約 0.5B アクティブ、MIT）。
- **プロトコルと標準** — Anthropic Skills over MCP（パブリックベータ、Tasks & Elicitation は GA）、公式 MCP C# SDK（`v2.4.1`、MIT → Apache-2.0 へ移行）、Chrome DevTools MCP（`Apache-2.0`）、A2A Python SDK（`v1.4.1`、Apache-2.0）、Interoperable Context Initiative（OpenAI、Microsoft、NVIDIA、Notion、2026-12-07）、Agent Client Protocol（ACP、Apache-2.0）。
- **フレームワーク、サンドボックス、セキュリティ、RAG、エンタープライズ** — MSRA Freehand（MIT の単一 bash ツールハーネス、著者申告のベンチマークとサンドボックスなしの注意付き）、AWS Strands Box（Apache-2.0 開発者プレビュー）、AWS Greenlight（プレビュー）、AWS Continuum、AWS Context（GA）、Amazon Bedrock Gateway & Smart Routing、AWS AI Factories（オンプレミスの Claude & OpenAI）、Alibaba Cloud AgentCore、Devin Red Teaming（GA、コードベース向け Security Swarm とは別）、Claude Cryptanalysis Safeguards / Anthropic–OpenAI Joint Cryptography Disclosure（2026-12-05 & 2026-12-08）。
- **コーディング、ブラウザ、Physical AI、ベンチマーク、パーソナルエージェント、オブザーバビリティ、論文** — Tencent LoopForge（MIT、第三者コードの例外付き）、Tencent WeKnora（MIT、第三者コードの例外付き）、OpenCLI（`Apache-2.0`）、Niantic Spatial Vega、Terminal-Bench 4.1（検証器のみのメンテナンス改訂）、DejaVuBench（プレプリント、コード/タスクは未公開）、Linger（ソース公開型の修正 Apache-2.0）、Nova Personal Agent（`v1.1.0` + NearSide モバイルアプリ、GPL-3.0）、GuaDa AI（Gitee ホスト、MIT）、Amazon CloudWatch Omni（GA）、Datadog Online Experiments（GA）、OpenAI Pando アーキテクチャノート。

**コミュニティ貢献**

| 提出 | 貢献者 | カタログに追加された内容 |
| --- | --- | --- |
| [#156 · Mint MCP](https://github.com/Zijian-Ni/awesome-ai-agents/pull/156) | @carrabre | en/zh/ja 全体で、メインの `Model Context Protocol (MCP)` カタログ内に ⚠️ Unverified バッジ付きで手動取り込み（プロプライエタリのホスト型 Streamable HTTP サーバー `gg.mint.mcp/mcp`、v0.1.0、検証済み 58 ツール、OAuth、生成には有料の Mint Credits、アカウントなしで閲覧できる CC0 1.0 アセットライブラリ。古い固定件数は削除）。注: 投稿者は 2026-12-08 に awesome リスト全体で Mint ファミリーの PR を 30 件並行して開いており、オーナーの緩やかな実在性・関連性ポリシーの下、透明性を開示したうえで受理した。 |

**~変更**

- **Microsoft Agent Framework** — 繰り返し登場するすべてのエントリから古い「リポジトリは非公開になった」という注記を削除（`github.com/microsoft/agent-framework` は公開、MIT）。Python ピンを `1.26.0` → `1.27.0` に更新（2026-12-08、MCP 情報フローラベル + 破壊的移行ノート）、.NET ピンを `1.28.0` → `1.29.0` に更新し、`.NET A2A Agent` クライアントのリリース候補（`Microsoft.Agents.AI.A2A` `1.29.0-rc1`）を追加。
- **GitHub Copilot、Claude Tag、ChatGPT dots、MCP Reference Servers & FLUX 3** — Copilot Fusion GA（2026-12-07、2026-12-04 時点のベンチマークスナップショット）と、予定されている 2026-12-14 の Copilot 6 モデル非推奨を追加。Slack の Claude Tag を GA と記載（2026-12-08、読み取り専用の GitHub アクセス付き）。ChatGPT dots のメール対応（2026-12-08）を追加。MCP Reference Servers を `v2.7.0` にピン留め（32 件のセキュリティ勧告修正、うち 5 件は Critical）。古い FLUX 3 Image の「early access はまだ保留」という記述を置換。
- **助言コンテキスト、タイムライン、日本語タイポグラフィ** — 出典付きの OpenRouter State of AI 2026 コンテキスト（2026-11-30 までのデータ）をモデル選定とアンチピックに追加。Anthropic の Nasdaq IPO（2026-11-20）と 11〜12 月のマイルストーンをタイムラインに追加。`README.ja.md` の簡体字中国語 `过` と中国語全角カンマ `，` を修正。

### 2026-12-08 — 12 月のカタログリフレッシュ、モデル移行、3 件のコミュニティ提出 (en/zh/ja)

カタログは各言語で 982 件から 1,018 件に増えました。合計にはカタログ本体と相互参照にまたがる 37 件の新規リスト項目が含まれ、重複していた Mistral Large 4 の 1 件を差し引いています。タイムラインは 12 月 8 日まで延伸しました。

**+追加**

- **基盤モデルと API** — MiniMax M4 と M3.1 Flash、Inkling 2 Small と Mini、ERNIE 5.5 Flash Preview、Mistral Multimodal Embed（Clipstral）、Mistral Crash Dynamics（Crashtral）、MedGemma 2、Gemini Decision 1、Amazon Chronos-3。新しいプラットフォーム項目では、Gemini API のツール検索、会話途中の指示、SSD キャッシュに加え、Amazon Bedrock 上の Claude Managed Agents ベータと Anthropic の Terraform プロバイダーを扱っています。
- **画像と音声** — 画像は FLUX 3.1 Image、Ideogram 4.6、MiniMax H3-Image、Seedream 5.5、音声生成は Seed Audio 1.5、文字起こしは Cohere Transcribe 2.0、音声合成は ZONOS3-Mini。
- **エージェントツールとプロトコル** — MCP のリリースサイクル、GitHub Copilot の 12 月の 17 件の検証済み MCP コネクタ、OpenHands Teams、Microsoft の Sico / Sico-GUI、Ai2 の MolmoWeb2。
- **ロボティクス、シミュレーション、研究** — Runway Praxis-1、FLUX 3 Action、Molmo3-8B、NVIDIA Alpamayo 2 Edge for Robotics、ASENA-VLN-4B、Genie 4、FLUNG 8B、CellGemma。CellGemma の項目には、レビュー日時点で DeepMind が開示した内容を記録しています。

**コミュニティ貢献**

| 提出 | 貢献者 | カタログに追加された内容 |
| --- | --- | --- |
| [#150 · Tivrin MCP Server](https://github.com/Zijian-Ni/awesome-ai-agents/pull/150) | @seenmttai | 求職と報酬ベンチマーク用の 7 ツール。独立した採用実績は未検証のままです。 |
| [#149 · IMBA Wallet Agent MCP](https://github.com/Zijian-Ni/awesome-ai-agents/pull/149) | @clnt2021 | ホスト型プリペイド支出 API 向けの MIT ライセンスラッパー。ベンダーは出金ポリシーを文書化しています。レビュー対象は公開ラッパーでした。 |
| [#148 · YPipe](https://github.com/Zijian-Ni/awesome-ai-agents/pull/148) | @schmichri | ローカルファーストのワークフロープラットフォーム兼 MCP クライアント。無料の Community Edition プレビューはプロプライエタリです。別個の GLiNER 抽出器は Apache-2.0 を使用しています。 |

3 件の貢献はいずれも翻訳済みの ⚠️ Unverified ラベルを付けています。

**~変更**

- **Google** — Gemini 4 Carbon の標準価格は 12 月 1 日から 100 万トークンあたり入力 $4、キャッシュ入力 $0.20、出力 $20。Argon は 12 月 15 日に Carbon へルーティングされる予定。Gemini 4 Neon の最大出力 1M、Gemini 2.5 Pro と Flash のルーティング、12 月 3 日の Omni 1.1 Flash から 1.2 Flash への切替を更新。[Gemini API changelog](https://aistudio.google.com/docs/changelog)
- **OpenAI と Anthropic** — 12 月 11 日の GPT-5 と o3 ファミリーの API 停止、10 月 23 日の o4-mini 停止、`gpt-live-1` の 2027 年 6 月 1 日停止日に対する代替モデルを追加。Claude Sonnet 4.6 は 12 月 8 日にコンシューマー向けセレクターから外れ、12 月 17 日には Pro、Max、Ultra の Claude Code に変更があります。Team、Enterprise、API アクセスは継続します。[OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) · [Claude support notice](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector)
- **重み、価格、ステータス** — 公開された Kimi K3.1 Pro の重みにリンクし、Mistral Large 4 を 100 万トークンあたり入力 $0.70 / キャッシュ $0.07 / 出力 $2.10 に統合。Microsoft AutoGen を 11 月 20 日付でアーカイブと記載し、Grok のリリースノート URL と Cursor のマルチプレイヤーエージェント項目を更新。API、ローカルデプロイ、音声、動画、埋め込み、中国語モデルの比較もカタログとあわせて更新しました。
- **フレームワークと SDK のピン** — Hermes Agent 1.0.0、OpenClaw 2026.12.5、OpenHands 1.51.0、MCP TypeScript SDK 2.5.0、OpenAI Agents SDK 1.0.0-alpha.5（安定版 0.26.2）、DeepSeek Harness dsh-v0.2.3-alpha.4、LangGraph 1.2.25、CrewAI 1.15.50、AG2 1.4.1、Google ADK 2.16.0、Pydantic AI 2.79.0、Mastra Core 1.87.0、Agno 3.3.1、Koog 1.4.0、Vercel Eve 1.10.0。
- **コーディング、ブラウザ、メモリのピン** — OpenCode 2.4.6、Claude Code 2.1.339、Claude Agent SDK for Python 0.2.190 と TypeScript 0.3.339、Gemini CLI 0.72.1、Browser Use 1.0.11、goose 1.62.0、Cline 4.1.28、OpenViking 0.5.8、Graphiti 0.32.1、Mem0 2.2.1。

### 2026-12-05 — 12 月のモデルリフレッシュ、DSH Quickfind、受信 PR レビュー (en/zh/ja)

メンテナンス: **Zijian Ni**。モデル追加は、主要ページを 2026-12-05 に取得できた項目に限定しています。これは 25 カテゴリ全体のリフレッシュではありません。2026-11-27 から 2026-12-05 に確認したページでは、OpenAI、Anthropic、xAI、DeepSeek に新しいフラッグシップモデルはありませんでした。

**+追加:**
- **Gemini 4 Live / Live Translate**（2026-12-02、[Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)）。記事に API 価格の記載はありません。
- **Qwen4-35B-A3B**（Hugging Face の重み `createdAt` は 2026-12-03、Apache-2.0、35B / 3B アクティブ）。モデルカードに別途の発表日はありませんでした。
- **GLM-5.4**（2026-12-05 に確認した Z.ai ドキュメントページの `glm-5.4`、価格 $1.40 / キャッシュ $0.26 / $4.40）。取得したページにローンチ日はなく、公開重みリポジトリも見つかりませんでした。
- **DSH Quickfind** v0.5.2 を エージェントフレームワークに、DeepSeek Harness の隣に追加。メンテナからの要望によるものです。⚠️ Unverified タグ付き: star 1、リポジトリ作成 2026-12-05、単独メンテナ、MIT。

**~変更:**
- DeepSeek Harness のピンを dsh-v0.1.3-alpha.2 からプレリリースの dsh-v0.2.3-alpha.3（2026-11-28）へ移動。
- FastMCP のピンを v4.2.7（2026-12-04）へ移動。OpenAI Agents SDK の安定版ピンを v0.26.2（2026-12-01）へ、1.0 プレリリースのピンを v1.0.0-alpha.4（2026-12-04）へ移動。
- タイムラインを 2026-12-05 まで延伸。

**PR レビュー判断:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#147](https://github.com/Zijian-Ni/awesome-ai-agents/pull/147) | @techa-sunny | Present of AI MCP はホスト型ページで英語のみ。並行提出ルールにより却下: 同一投稿者が 2026-12-04 だけで 30 件超の awesome リスト PR を開いていた。 |
| [#145](https://github.com/Zijian-Ni/awesome-ai-agents/pull/145) | @gnompukin-ai | Echo Well は star 0 の実在リポジトリで、メンテナ自身による提出、英語のみ、提出時点でアカウントは新規。100 star、採用実績、公式成果物のいずれの基準も満たさない。Unverified 経路でも、この基準を満たさない自称の売り込みは追加しない。 |

### 2026-11-30 — Agent Barn を追加、受信 PR レビュー (en/zh/ja)

エンタープライズエージェントプラットフォームにカタログ項目を 1 件追加し、公表しているセクション件数をファイルから再計算しました。これは PR レビューのパスであり、カテゴリ全体のリフレッシュではありません。

**PR レビュー判断:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#144](https://github.com/Zijian-Ni/awesome-ai-agents/pull/144) | @gaurav-aai | Agent Barn をリポジトリ README で検証: Apache-2.0、レビュー時 114 stars、同日に push、Helm/Kubernetes デプロイ、Slack/Teams/Telegram/Discord のフロントエンド、OpenClaw と Hermes のランタイム。100 star 基準を単独で満たすため、クレジット付きで en/zh/ja に手動で取り込んだ。Spam Guard は 14 日間で 12 件の awesome-* PR を報告したが、項目自体の価値で掲載しており、プロジェクトは今後の大量提出を避けるべき。 |
| [#143](https://github.com/Zijian-Ni/awesome-ai-agents/pull/143) | @sibi-narendran | Dooza Crew は dooza.ai のホスト型製品で、公開リポジトリも独立した採用実績も提示されていない。Spam Guard は 14 日間で 20 件の awesome-* PR、同じタイトルを 12 のリポジトリに提出したと報告。並行提出ルールと採用実績基準により却下。 |

**+追加:**
- **Agent Barn**（エンタープライズエージェントプラットフォーム）— Apache-2.0 のセルフホスト型コントロールプレーン。エージェントごとのコスト配賦、監査ログ、Kubernetes 上の OpenClaw/Hermes ランタイムを備える。

### 2026-11-27 — 週次のタイムライン更新と受信 PR レビュー (en/zh/ja)

2026-11-23 から 2026-11-26 までのタイムライン行を追加し、それぞれをベンダーの変更履歴または GitHub リリースに紐付けました。カテゴリ件数に変更はなく、カタログ項目は 3 言語すべてで 975 件のままです。これはタイムラインと PR レビューのパスであり、25 カテゴリ全体のリフレッシュではありません。

**タイムライン追加:**
- **2026-11-23** — OpenAI Agents SDK v1.0.0-alpha.2: 会話と保留中の承認が Responses または Codex 上のワーカー間で再開可能に。ツール実行フックと任意の Runner テキスト編集。
- **2026-11-24** — OpenAI の医療モデル構成: GPT-6.2 Astra/Sol と GPT-6 Astra/6.1 Sol 向けの臨床ハーネス。Web 検索は専用の医療ソースインデックスに制限され、`chat-latest` スナップショットを更新。
- **2026-11-25** — FastMCP v4.2.6: ネイティブ CodeMode を持たないサーバー上で検索/スキーマ/実行のメタツールを公開する実験的なクライアント側 `CodeModeClient`。
- **2026-11-26** — browser-use 1.0.9: `rotate_proxy()` がタブ、Cookie、ログインを維持したままクラウドブラウザの出口 IP をローテーション。

**PR レビュー判断:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#141](https://github.com/Zijian-Ni/awesome-ai-agents/pull/141) | @justDance-everybody | EchoOS は実在する MIT プロジェクト（v2.0.1、2026-11-24 公開）で、3 言語の編集も正しかった。5 リスト以上の並行提出ルールにより却下: 同一プロジェクトが 1 日以内に 7 つの awesome-* リストへ提出され、CONTRIBUTING は Unverified の注意書きがこのルールを免除しないと明記している。レビュー時 0 stars のため、100 star / 採用実績基準も単独では満たさない。 |
| [#142](https://github.com/Zijian-Ni/awesome-ai-agents/pull/142) | @GeminiGeorge22 | リポジトリは実在し MIT ライセンスであることを確認。同じルールにより却下: Spam Guard は 14 日間で 100 件の PR、うち 62 件が awesome-* リスト向けで、同じタイトルを 22 のリポジトリに提出したと報告。項目も英語のみで、このリポジトリは en/zh/ja の同期を要求している。 |

### 2026-11-22 — 11 月のリフレッシュ (en/zh/ja)

メンテナンス: **Zijian Ni**。2026-11-02 から 2026-11-22 の間に一次情報源で確認した変更と、前回のパスが見落とした 10 月下旬の 3 項目を扱います。README.md が引き続き信頼できる唯一の情報源であり、zh-CN と ja は同じ項目を同じ順序で掲載しています。

**+追加:**
- **GPT-6.2 Astra / GPT-6.2 Sol**（2026-11-17、API changelog）は 100 万入力/出力トークンあたり $8/$40 と $2/$10。**GPT-6 Cyber**（2026-11-05、Daybreak 限定）、**GPT-Live-1.1**（2026-11-19）、**GPT-Image-2.6 Sunburst / Flare**（2026-11-04）。
- **Claude Fable 5.2 / Mythos 5.2**（2026-11-09、$8/$40、1M コンテキスト）、**セルフホスト型 Claude Managed Agents**（2026-11-12）、**Claude message threads ベータ**（2026-11-02）。
- **Gemini 4 Neon**（2026-11-18、$3/$15）、**Gemini 4 Hydrogen**（2026-11-12、$1.50/$7.50）、**Gemini 4 Carbon GA**（2026-11-10）。
- **Qwen4-Max**（2026-11-16、総 2.4T / 71B アクティブ）、**Kimi K3.1 Pro**（2026-10-24）、**Voxtral 3**（2026-10-22）、**DeepSeek アプリケーション API**（2026-11-13）。
- **Microsoft Agent Framework for Go**（2026-11-13、パブリックプレビュー）、**Devin Bots**（2026-11-19）、**Microsoft Foundry Agent Service の Ignite 更新**（2026-11-18）、**Browserbase Navigation Policies**（2026-11-04）、**Stagehand 4.4**（2026-11-05）、**MKA**（2026-11-17）と **Decision Index v2**（2026-11-09）のベンチマーク。

**~変更:**
- 安定版ピンを 2026-11-22 に確認したリリースへ移動: LangGraph 1.2.24、CrewAI 1.15.44、AG2 v1.3.3、Google ADK v2.15.0、Pydantic AI 2.71.0、Mastra 1.84.0、Agno v3.2.1、OpenClaw v2026.11.6、FastMCP v4.2.4、Codex CLI rust-v0.171.0、Claude Code v2.1.330、OpenCode 2.3、Claude Agent SDK Python v0.2.187 / TypeScript v0.3.330。OpenAI Agents SDK v1.0.0-alpha.1 はプレリリースとして掲載し、v0.24.0 が最後の安定版 0.x のまま。
- **AutoGen は 2026-11-20 にアーカイブ**。項目は Microsoft Agent Framework と AG2 フォークを指すように変更。
- API コスト表を 2026-11-22 に再確認し、GPT-6.2 Astra/Sol、Claude Fable 5.2、Gemini 4 Neon/Hydrogen/Carbon を追加。
- タイムラインに 2026-11-02 から 2026-11-21 までの日付付き 13 行を追加。

**-削除:**
- **Clickyy**（Computer Use セクション、3 言語すべて）— リンク先リポジトリが 404 を返し、著者に改名後の後継もなく、同名の代替プロジェクトも説明と一致しない。
- **BenchClaw** — リンク先リポジトリ（Agnuxo1/benchclaw）が 404 を返し、GitHub で見つかった同名リポジトリは無関係のプロジェクト。

**~リンク修正:**
- github.com/microsoft/agent-framework とそのリリースタグは現在 404 を返す。フレームワーク項目とリリースミラーは公式ドキュメントと PyPI（Python 1.26.0、2026-11-12）、NuGet（1.28.0）を指す。比較表の 2 行はドキュメント URL を使用。
- openai.com/chatgpt/work/ が 404 を返すため、ChatGPT Work 項目は公開中の告知ページにリンク。
- Tencent Hunyuan Hy3 のタイムライン出典（tencent.com/en-us/articles/2202386.html）が 404 を返すため、公開中の Hy3 リリース記事を指すように変更。

これらの修復により、リンクチェック課題で確認されていた残りの 404 は解消しました。

**PR 状況:**
- #138 SpecStream、#136 No Stairs Please MCP、#134 Buddy Sandboxes は取り込まずにクローズ: Spam Guard は 14 日間で 16〜28 件の awesome-* リスト向け PR（#138 は同一タイトル 50 件）を示し、並行提出ルールに該当する。これらの内容はここには追加していない。

**主要ページに明確な日付や価格の記載がなかったため未記載:**
- OpenAI のニュースインデックスは GPT-6.2 の記事を 2026-11-18 としているが API changelog は 2026-11-17 としており、項目は changelog の日付を採用。
- Gemini 4 の出力トークン上限はローンチ記事に記載がなかったため、比較表の Max output は「—」のまま。
- Cursor の 11 月の変更履歴は日付なしで表示されるため、Cursor の項目は追加していない。


### 2026-11-01 — 10 月 8 日以降の追加 (en/zh/ja)

メンテナンス: **Zijian Ni**。このパスは `main` にすでにある 2026-10-08 のリフレッシュを起点とし、それ以降に検証した項目だけを追加します。10 月の PR レビュー記録を置き換えるものではありません。

**+追加:**
- **GPT-6.1 Terra**（2026-10-26）と信頼済みアクセスの **GPT-6 Rosalind**（2026-10-30）。出典: [OpenAI API changelog](https://developers.openai.com/api/docs/changelog)。
- **DeepSeek-V4.1-Flash-1017**（2026-10-17）。サイト、アプリ、API で稼働中として掲載。出典: [DeepSeek news](https://api-docs.deepseek.com/news/news261017)。
- Agent Skills の AAIF への寄贈（2026-10-22）、OpenViking v0.5.2.1（2026-10-27）、OpenClaw v2026.10.9 と Codex rust-v0.166.0（2026-10-29）、LangGraph 1.2.19（2026-10-30）のタイムライン行。

**~変更:**
- 安定版ピンを 2026-11-01 に確認したリリースへ移動。LangGraph 1.2.19、OpenViking v0.5.2.1、Microsoft Agent Framework Python 1.24.0 / .NET 1.27.0、CrewAI 1.15.34 など。

**オープンのまま:**
- PR #104、#123、#124、#125、#126、#128、#130、#132、#133 は 2026-11-01 時点でまだオープンだった。#133、#132、#130、#124 は 5 リスト以上のパターンに該当するため却下すべき。このコミットではクローズしていない。

**上書きしなかったもの:**
- Claude 5.5、Gemini 4 Argon（9 月 30 日の Fairwind 限定アクセス）、Grok 4.7（9 月 21 日）、DeepSeek-V4.1-Flash の 10 月 8 日付エントリは、そこに書かれたまま維持。後の Gemini changelog には 10 月 13 日の Argon GA とあるが、Fairwind ページと changelog が整合するまでこのアクセス変更は反映しない。


### 2026-11-01 — 一次情報源スイープ後の同日修正

11 月の最初のコミットでは、いくつかの日付付き事実が書き残されていました。このフォローアップは、主要ページに日付が明記されている項目だけを追加します。

**~変更:**
- **Mistral Large 4** はライセンス未公開という記述を削除。重みは 2026-10-29 に Mistral Ecosystem Open Weight License のもとで公開された。[Announcement](https://mistral.ai/news/mistral-large-4-oss/)。

**+追加:**
- Voxtral Mini Transcribe 3（2026-10-20、パブリックプレビュー、$0.0035/分）、Timestral（2026-10-15、5M〜209M）、Qwen-Image-2.1（重み 2026-09-20、Turbo と Pro/Turbo API は 2026-10-09）。
- 安定版ピン: Google ADK v2.13.0、Claude Code v2.1.316、Gemini CLI v0.66.0、OpenCode v2.2.5、Cline v4.1.26。

**主要ページに明確な日付や価格の記載がなかったため未記載:**
- Gemini 4 Argon は 9 月 30 日の Fairwind 限定アクセス項目のまま。changelog には 10 月 13 日 GA とあるが、2 つのページはまだ一致していない。
- Cohere Embed 5 / Rerank 5 の日付、GLM-5.3 のローンチ日、Grok Voice 3.0 の日付、Kimi K3.1 Pro の価格。

**最初の push 後の PR 状況:**
- #133、#132、#130、#124 を 5 リスト以上のキャンペーンとしてクローズし、#126 は Browser Harness のみを取り込んだうえでクローズ。
- #128、#125、#123、#104 は、不足している根拠をコメントしたうえでオープンのまま。


### 2026-11-01 — 残りの提出バックログを解消

オーナーから、オープン中の PR と issue をすべて解決するよう指示がありました。品質基準を満たしたのは 1 件で、残りは満たしませんでした。

**+追加:**
- **LumiBot**（`Lumiwealth/lumibot`）を エージェントフレームワークに、en/zh/ja で追加。GPL-3.0、2026-11-01 時点で 2,194 stars、安定版 [v4.6.39](https://github.com/Lumiwealth/lumibot/releases/tag/v4.6.39)。クレジット: [#128](https://github.com/Zijian-Ni/awesome-ai-agents/pull/128) の @grzesir。PR の文章は汎用エージェントフレームワークとしていたが、カタログの記述はリポジトリに合わせ、エージェントが取引を行うトレーディングフレームワークとしている。

**取り込まずにクローズ:**
- [#125](https://github.com/Zijian-Ni/awesome-ai-agents/pull/125) Healify: マーケティングサイトのみで、リポジトリもライセンスもない。
- [#123](https://github.com/Zijian-Ni/awesome-ai-agents/pull/123) DAiL: Render の URL のみで、差分にライセンス付きリポジトリがない。
- [#104](https://github.com/Zijian-Ni/awesome-ai-agents/pull/104) Mnemoverse: 実在する MIT サーバーで 27 stars、自ら Unverified と表示。100 star 基準を下回り、独立した採用実績もない。
- [#127](https://github.com/Zijian-Ni/awesome-ai-agents/issues/127) TecAdRise Bot: MIT リポジトリは存在するが 0 stars で、採用実績の根拠がない。
- [#86](https://github.com/Zijian-Ni/awesome-ai-agents/issues/86) CorpusIQ: すでに未検証として掲載済み。ドキュメントリポジトリは 29 stars で、README は宣伝色が強い。

### 2026-11-01 — ベンダー変更履歴による日付付き製品更新

**+追加:**
- GitHub Copilot のローカルサンドボックス GA（2026-10-07）、Cursor Agent SDK GA（2026-10-20）、GitHub Agent Merge、GitHub Agentic Workflows、Microsoft Copilot SDK の移行、VS Code 1.144（すべて 2026-10-28）。
- Claude Agent SDK Python v0.2.176（2026-10-31）。Claude CLI 2.1.316 を同梱。

出典はリンクされた GitHub Changelog の記事、Cursor の変更履歴、VS Code 1.144 のリリースノートです。Copilot Fusion はインデックス上に表示されていましたが、記事本文は使用していません。

### 2026-10-08 — 9 月 8 日〜10 月 8 日のリフレッシュ、PR バックログレビュー (en/zh/ja)

メンテナンス: **Zijian Ni**。9 月 8 日のパス以降のリリースを扱う増分リフレッシュに加え、
オープン中のすべての PR をレビューしました。3 つのカタログには現在
**941 / 941 / 941 件のリスト項目**（以前は 917 件）、**一致する 116 の見出し**、
**221 行のタイムライン**（新規 17 行）があります。件数はカタログ上の掲載回数であり、固有製品数ではありません。

**+追加 — モデル（一次情報源: ベンダー投稿、モデルページ、API リリースノート）:**

- **OpenAI:** GPT-6 Sol / GPT-6 Luna（9 月 22 日、`gpt-6-sol` $2/$10、`gpt-6-luna` $0.10/$0.50）、
  GPT-6.1 Sol（9 月 29 日、`gpt-6.1-sol`、1.05M コンテキスト、128K 出力）、Agents API パブリックベータ
  （9 月 10 日）、DevDay 2026（Dots、ChatGPT Space、Decisions API プレビュー、プラグイン向け MCP events、
  Pro 500 / Astra Ultrafast）。GPT-6 Astra の項目には有料ティアの API レート制限と
  Ultrafast ティアを追記。アカウントのアクセス権限を確認するよう求める記述は残している。
- **Anthropic:** Claude Opus 5.5（9 月 22 日、$4/$20）、Sonnet 5.5（9 月 28 日、$2/$10）、Haiku 5.5
  （10 月 7 日、プロンプト 100K トークンまで $0.10/$0.50）、Cowork-in-any-conversation（9 月 16 日）。
  Haiku 4.5 は後継に置換済みと記載。古い「Powered by Opus 4.7」という Claude Code の文言を置換。
- **Google:** Gemini 4 Argon（9 月 30 日）は **Fairwind Program による限定アクセス**として記録し、
  一般公開ではない。Gemini 3.8 Live、Gemini 3.8 Flash / Flash-Lite TTS、Nano Banana 2.1。
- **その他:** Grok 4.7（9 月 21 日）、Mistral Large 4 パブリックプレビュー（10 月 6 日、重みは約束済み、ライセンス
  未公開）、DeepSeek-V4.1-Flash（9 月 10 日、MIT 重み、V4-Flash API 名は廃止）、
  MAI-Transcribe-2-Streaming（10 月 1 日）、MAI-Image-2.6-Flash / Foundry パブリックプレビュー（9 月 4 日）。

**+追加 — エージェント、ツール、安全性、ロボティクス、ベンチマーク:**

- ベンチマーク: AutomationBench（Zapier）、OSWorld 2.0、DeepSWE v1.1 — ローンチ記事のスコアは
  ベンダー申告であり、変種サブセットは相互に互換でないという注意付き。
- セキュリティ/ポリシー: Cloudflare Clef / Clef-flash（Apache-2.0 の意思決定モデル）、EU AI Omnibus
  （Regulation (EU) 2026/1744: Annex III 高リスク → 2027-12-02、Annex I → 2028-08-02）。
  EUR-Lex はこのパス中に読めなかった（HTTP 429/202）ため、要約は法律事務所の
  分析に依拠しており、公式テキストと照合する必要がある。
- Physical AI: Figure Helix 2.5（企業申告の研究結果）。
- タイムライン: 9 月 10 日〜10 月 7 日の日付付き 17 行（Agents API、DeepSeek V4.1-Flash、Cursor Projects、
  Gemini 3.8 Live、Cowork、Helix 2.5、Grok 4.7、Opus 5.5、GPT-6 Sol/Luna、Sonnet 5.5、DevDay、
  Gemini 4 Argon、Copilot computer use、Clef、Mistral Large 4、Haiku 5.5、Codex CLI v0.161.0）。

**~変更 — 助言セクションと表:**

- API コスト表: GPT-5.6 Sol/Terra/Luna を GPT-6.1 Sol / GPT-6 Luna に置換（GPT-5.6 Terra
  と Luna は料金ページに掲載されなくなった）、Claude Opus/Sonnet/Haiku 5.5、DeepSeek
  V4.1-Flash、Grok 4.7。ローカルデプロイ表と中国語モデル直接比較表に V4.1-Flash を追加。
- モデル選定、エコシステムの選択、スタックレシピは、後継に置き換わったモデルの代わりに Opus 5.5 / Sonnet 5.5 /
  GPT-6.1 Sol / GPT-6 Luna / DeepSeek V4.1-Flash を推奨するように変更。
- `freshness_audit.py`: Claude Opus 5、Sonnet 5、Haiku 4.5、GPT-5.6 Sol/Luna、
  Grok 4.6、DeepSeek V4-Flash を後継置換済みとして登録し、モデル照合を修正して「Claude Opus 5」が
  「Claude Opus 5.5」に一致しないようにした。回帰テストを 2 件追加（計 12 件）。

**PR レビュー判断:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#107](https://github.com/Zijian-Ni/awesome-ai-agents/pull/107) | @om-tajne | PkgDiet を en/zh/ja のエージェントセキュリティに `⚠️ Unverified` 付きで取り込み（MIT、単独メンテナ、レビュー時 5 stars、Spam Guard は他に 1 リストのみと報告）。 |
| [#110](https://github.com/Zijian-Ni/awesome-ai-agents/pull/110) | @av | Viktor を en/zh/ja の Enterprise に取り込み。4 リスト（投稿者による PR 差し替えの説明により、5 リストの閾値未満）。採用数値はベンダー公表と明記。 |
| [#115](https://github.com/Zijian-Ni/awesome-ai-agents/pull/115) | github-actions | `anthropics/courses` のアーカイブフラグを zh/ja のローカライズ文言付きで取り込み。 |
| [#104](https://github.com/Zijian-Ni/awesome-ai-agents/pull/104) | @OlyaTi | オープンのまま: Spam Guard が実行できず（GitHub search 422）、投稿者は並行提出を明かしているが対象を挙げていない。判断前にリストの提示を求めた。 |
| [#101](https://github.com/Zijian-Ni/awesome-ai-agents/pull/101), [#102](https://github.com/Zijian-Ni/awesome-ai-agents/pull/102), [#112](https://github.com/Zijian-Ni/awesome-ai-agents/pull/112), [#114](https://github.com/Zijian-Ni/awesome-ai-agents/pull/114), [#116](https://github.com/Zijian-Ni/awesome-ai-agents/pull/116), [#118](https://github.com/Zijian-Ni/awesome-ai-agents/pull/118), [#120](https://github.com/Zijian-Ni/awesome-ai-agents/pull/120), [#121](https://github.com/Zijian-Ni/awesome-ai-agents/pull/121), [#122](https://github.com/Zijian-Ni/awesome-ai-agents/pull/122) | various | 5 リスト以上の並行提出ルールにより却下（Spam Guard: 14 日間で 8〜100 件の awesome リスト PR）。該当する実在プロジェクトは確認したが、他リストでのマージはルールを免除しない。 |
| [#117](https://github.com/Zijian-Ni/awesome-ai-agents/pull/117) | @jipsa-ai | Hivemeld は品質基準により却下: リポジトリ、独立した採用実績、公開企業情報のいずれもない。 |
| [#105](https://github.com/Zijian-Ni/awesome-ai-agents/pull/105), [#108](https://github.com/Zijian-Ni/awesome-ai-agents/pull/108) | @apakkhalin-sudo | 却下: リスト構造の外に追記された個人ブログ記事（重複 PR）。 |

課題 [#103](https://github.com/Zijian-Ni/awesome-ai-agents/issues/103)（CareClinic MCP）
と [#113](https://github.com/Zijian-Ni/awesome-ai-agents/issues/113)（CosVoice）は
品質基準によりクローズしました。独立した採用実績のないベンダー自身の提案でした。

**検証:** 同期、Markdown、鮮度、件数、12 件の回帰テストが通過し、`git diff
--check` もクリーン。このパスで追加した 45 URL はすべて取得済み: 35 件は HTTP 200/202 を返し、
10 件の OpenAI/GitHub ページ（自動クライアントをブロックし 403）は調査中に独立したフェッチャーで
読んだ。完全なローカル `check_links.py` 実行は 1,241 URL を対象とし、552 OK、259 件のバッジ除外、
**確認済みのデッドリンク 0**、418 件ブロック、12 件の転送エラー — ワークスペースの外向きプロキシは
CI よりはるかに多くのサイトをブロックするため、週次の Link Check ワークフローが引き続き
参照実行となる。HTTP 成功は事実の検証ではない。ベンダーのベンチマーク主張は
再現していない。

### 2026-09-13 — PR レビュー: ContextStream を取り込み、Taskade Genesis は却下 (en/zh/ja)

CONTRIBUTING（品質基準 + 5 リスト以上の並行提出ルール）に照らして、オープン中の受信 PR 2 件をレビューしました。このパス後のカタログ件数は **917 / 917 / 917** のリスト項目（以前は 916）です。英語 README のフッター日付は 2026-09-13 で、これは PR レビューのコミットであり、25 カテゴリ全体のリフレッシュではありません。

**PR レビュー判断:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#98](https://github.com/Zijian-Ni/awesome-ai-agents/pull/98) | @escott- | ContextStream は実在するホスト型 MCP + MIT の [`contextstream/mcp-server`](https://github.com/contextstream/mcp-server)（レビュー時 43 stars、サイトは HTTP 200、MCP エンドポイントは GET で HTTP 405）。Spam Guard CI は GitHub Search が `author:escott-`（ハイフン付きログイン）を問い合わせられず失敗したもので、大量投稿キャンペーンによるものではない。en/zh/ja のエージェントメモリに `⚠️ Unverified` 付きで手動取り込み（stars が 100 未満で、独立した本番採用は未確認）。PR 本文のマーケティングスローガンは削除。手動取り込みとしてクレジット付きでクローズ。 |
| [#99](https://github.com/Zijian-Ni/awesome-ai-agents/pull/99) | @johnxie | https://www.taskade.com/create の Taskade Genesis は実在する製品（HTTP 200）。5 リスト以上の並行提出ルールにより却下: Spam Guard は 14 日間で 26 件の awesome-* PR / 51 件の PR、50 リポジトリに同一タイトルを報告。他リストでのマージはルールを免除しない。 |

**+追加:**
- **ContextStream**（エージェントメモリ）— Cursor / Claude Code / Codex 向けのホスト型 MCP 共有プロジェクトコンテキスト。MIT サーバー。Unverified。

### 2026-09-08 — 一次情報に基づくカタログ、翻訳、メンテナンスのリフレッシュ (en/zh/ja)

メンテナンス: **Zijian Ni**。3 つのカタログには現在 **916 / 916 / 916 件の
リスト項目**（このパスの前は 879 件）、**一致する 116 の見出し**、**58 のシナリオ**、
**8 つの例示スタックレシピ**、**17 のアンチピック**、**204 行のタイムライン**があります。
件数は履歴や文脈での再掲を含むカタログ掲載回数を示し、
固有製品数ではありません。25 カテゴリの範囲は CONTRIBUTING のもとで厳選され、
より広範なモデル探索には公式カタログを案内しており、インターネット上のあらゆる
チェックポイントや量子化を含むという検証不能な主張はしていません。

**+追加 / ~変更 — モデルと機能:**

- **27 のプロバイダーサブセクション**をすべて見直し、7 つのモデル比較表を 3 言語で再構築。
  GPT-6 Astra/Astra Pro（組織限定の段階展開で **GA ではない**）、Claude Fable 5.1/Mythos 5.1（異なるアクセス
  プログラム）、Gemini 3.8 Flash、Muse Spark 1.3、GLM-5.3/Flash、Qwen3.8 の各変種、
  Sakana Namazu/Fugu、Mistral OCR 4.1 と Shieldstral、Baichuan M4 の研究を
  追加・修正。
- 画像/動画/音声/埋め込みの対象を拡大。Ideogram 4.0 と
  P-Image-Ideogram、Seedream 5 Pro、Muse Voice Transcribe、MAI-Transcribe-2、
  Lyria 3.5、Stable Audio 3.0、Voyage 4/Code 4/Nano、Qwen の埋め込み/再ランキング、
  ASR と TTS ファミリーを含む。公式モデルカードとライセンスがアクセスと利用を規定する。
- コードと重みのライセンス混同を修正（TADA、Ideogram、
  GLM、Qwen、Gemma を含む）。捏造された公開 Gemini 4/Gauss 2.3 項目を削除。
  ローカルモデルのメモリ列は、4-bit の理想的な**総重み**ストレージと
  オーバーヘッドの注意を表示し、アクティブな MoE パラメータから導いたとされる実測 VRAM ではない。
- 価格/コンテキスト/アクセス境界を更新。GPT-4.5 の ChatGPT 終了を
  以前の API 停止と区別し、DALL-E 3 の API 退役、Sora アプリ/API のスケジュールも整理。

**+追加 / ~変更 — エージェント、ツール、Physical AI:**

- FastMCP、Deep Agents、OpenSandbox、x402、公式 LangChain の MCP/決済
  統合リソースを追加。**35 のバージョン付きリリースリンク**を GitHub リリース
  オブジェクトに照合し、安定版、プレリリース、独立バージョンのパッケージは
  区別したまま。コーディング、フレームワーク、メモリ、音声、ブラウザの推奨を更新。
- Flowise その他のアーカイブ済みリポジトリ、Daytona の未メンテナンスの公開
  コア、OpenHands の現行 Agent Canvas の説明、Basic Memory/Agenta/Mastra の
  ライセンス、LangSmith/Braintrust のセルフホスト境界を修正。15 の
  ツール比較表と関連するすべてのシナリオマッピングを再構築。
- Robotics ER 2 プレビュー、GR00T N1.7、openpi ポリシーファミリー、LeRobot、
  OpenVLA の歴史的ステータス、Alpamayo 2 Super、Newton、Isaac Lab、Genesis を更新。
  リリース済みモデルと研究、監督付き運転と自律運転、
  製造と導入、将来の容量と提供済みインフラを区別。
- ベンチマーク項目を、データセット/ハーネス/バージョンの境界が分かるように書き直し、
  Terminal-Bench 4.0 と Science 0.1 を取り込んだ。根拠のないリーダーボード
  優位性、普遍的なレイテンシ/セキュリティ評価、プライバシー/コンプライアンス保証、
  根拠のないインシデント主張を削除。Article 50 は欧州委員会の具体的な
  ガイダンスにリンクし、役割ごとの範囲と例外を認める。
- Clickyy を Start Here から Computer Use へ移動。正規リポジトリの
  リダイレクトと AP2 バッジを修正し、現在の成長根拠のない古い New/Updated タグと Hot タグを廃止。
  出典付きの 8 月 26 日〜9 月 8 日のタイムライン 17 マイルストーンを追加し、
  欠落した翻訳と時系列を修復。根拠のないローンチ記事は検証済みの
  歴史記録に変えるのではなく削除した。

**PR レビュー判断 — 現行ルールと過去ログの適用:**

| PR | 貢献者 | 判断と理由 |
|---|---|---|
| [#91](https://github.com/Zijian-Ni/awesome-ai-agents/pull/91) | @Avraham-K | Cog Depot を en/zh/ja に Unverified ステータスで手動取り込み。MIT クライアントと仲介手数料エスクローを、マーケットプレイスの取引保証と区別。 |
| [#92](https://github.com/Zijian-Ni/awesome-ai-agents/pull/92) | @mahirhir | Tracefold は 5 リスト以上の並行提出ルールにより却下。実装の実在は確認したが、独立した採用実績は未確認。 |
| [#93](https://github.com/Zijian-Ni/awesome-ai-agents/pull/93) | github-actions | 古い英語の日付バッジパッチは置換済み。Flowise のアーカイブ所見を全言語に取り込み。 |
| [#95](https://github.com/Zijian-Ni/awesome-ai-agents/pull/95) | @KongFangXun | sofagent は並行提出ルールにより却下。コミット時の差分監査では一般的なインジェクション防止を立証できない。 |
| [#96](https://github.com/Zijian-Ni/awesome-ai-agents/pull/96) | @GitSerge-crypto | AOTrust を en/zh/ja に Unverified ステータスで手動取り込み。署名済みハッシュ/タイムスタンプの領収書は内容の正しさやサービス保証を立証しない。 |
| [#97](https://github.com/Zijian-Ni/awesome-ai-agents/pull/97) | @InsightFactoryAPP | YYLO の実在する CLI と丁寧な翻訳は確認したが、並行提出ルールにより却下。他リストでのマージはルールを免除しない。 |

**メンテナンスと検証:**

- TOC アンカーを含む件数や、絵文字を含むセクションを数え落とした件数を修正。以前の
  910+ バッジは実際の 879 エントリと不整合だった。現在の 910+ バッジは、実際の
  916 のカタログ掲載回数を正しく切り捨てている。
- 同期は箇条書きだけでなく、表の行/ソース順序とシナリオ件数も確認するように。
  欠落していた翻訳済み比較/タイムライン/アンチピック行を修正し、セルに URL が
  ない場合でもレシピ構成要素を同期。Markdown アンカーは実在する見出しを
  参照する必要があり、捏造された重複アンカーのサフィックスは通らなくなった。
- HTTP チェックは TLS 検証を保持し、HEAD の失敗を GET で確認して
  404/410、アクセスブロック、転送エラーを区別する。ベンダー一律除外と
  失敗リクエストの成功扱いを削除。週次 CI は完全なレポートを保持し、
  確認済みの壊れたリンクについて 1 件の issue を更新する。
- 月次のステータス自動化は、全言語で確認済みのアーカイブをフラグし、
  カレンダーだけでコンテンツレビュー日を進めることはない。リポジトリメタデータ
  検索から GitHub の製品ルートを除外。永続的なメンテナンス
  手順とコントリビューションガイドを更新し、回帰チェックを 10 件追加。
- ローカル同期、Markdown、鮮度レジストリ、件数、10 件の回帰チェックが通過。
  GitHub の Markdown API は 3 ファイルすべてをセクションサイズのチャンクで描画する
  （ファイル全体 API には 400 KB の上限がある）: 各 28 表、116 見出し。
  最終的な HTTP 証拠は **1,207 URL: 成功 876、バッジ/分析の除外 257、
  確認済みデッドリンク 0、ブロック 68、転送/TLS 失敗 6** を対象とする。
  ブロック/エラーの URL は未検証のまま。HTTP 成功は事実の検証ではない。
  ベンダーベンチマークの独立再現、有料権利のテスト、保持した歴史的/
  マーケティング主張の再認定は、このパスでは行っていない。

### 2026-08-25 — 全リストのメンテナンスパス: 8 月 15〜25 日の波、PR レビュー、古いピンのスイープ (en/zh/ja)

前回の実行から 10 日後の、カテゴリ別の完全リフレッシュ。3 つの並行
調査パス（ツール/フレームワーク、基盤/マルチモーダルモデル、Physical AI +
中国エコシステム）と 1 回の PR レビューを実施し、それぞれ取得した一次
情報源（`fetch-verify.sh`、`gh api`、Hugging Face API、Unitree IPO の Eastmoney F10 上場
メタデータ）と照合した。エントリ件数は現在 en/zh/ja で **879 / 879 / 879**。
`sync_audit.py`、`check_markdown.py`、`refresh_counts.py` はすべてクリーン
（ナビ表とバッジの件数はファイル自体から再計算: 基盤
モデル 205+→215+、マルチモーダル 45+→50+、エージェントメモリ 20+→25+、エージェント経済
7+→8+、ブラウザと Web エージェント 15+→20+、合計 Resources バッジ 880+→910+）。

**レビューした PR:**
- PR #85（`evandempsey:add-kolega-code`）— spam-guard は 14 日間で awesome リスト全体に
  24 件以上の同一提出を検知したが、基盤プロジェクトは実在する
  （Apache-2.0 と主張、PyPI 月間約 10.5k ダウンロード）。独立に検証したところ、
  ライセンスの主張は**誤り**と判明（実際は BSL 1.1、Change Date
  2030-08-12）。3 言語すべてに修正したライセンスと `⚠️ Unverified` タグ付きで
  手動取り込みし、クレジット付きで PR をクローズ
  （そのままマージすると zh/ja が飛ばされ、誤ったライセンスが残っていた）。

**+追加（11 エントリ + CHANGELOG のみの修正 1 件）:**
- **OpenBot**（CopilotKit、8 月 17 日）— セルフホスト型 AG-UI コワーカープラットフォーム。
- **Cumora**（8 月 17 日）— AI チームメイトとのクロスプラットフォームのチームチャット。BYOA で
  ローカルの Claude Code/Codex/Grok Build/Cursor に対応。
- **macOS Harness**（Browser Use、8 月 17 日）— macOS 向けの
  最も薄い公式 computer-use ハーネス。
- **Cursor Origin**（8 月 17 日）— Cursor 内のエージェント規模の git ホスティング。8 月 19 日の Cloud Agent
  サブスクリプション/`/goal`/VM 分離サブエージェント更新とあわせて、
  既存の Cursor 項目に統合。
- **GitHub Copilot in Slack + Microsoft Teams**（8 月 21 日）— `@GitHub` 経由の
  共有クラウドエージェントセッション。
- **The New MCP Roadmap**（8 月 22 日）— `2026-07-28` 以降の
  コアメンテナによる優先事項。
- **DeepSeek-V4-Flash-Vision-Exp** の Files API 注記、**Agno v3.0.0** の破壊的
  リリース、**Dify 1.17.0**（E2B サンドボックス、Skill マネージャー）、**OpenWiki**
  （LangChain、15K+ stars、8 月 25 日に自己修正メモリ）— これまで
  リストに完全に欠けていた。
- **MiniMax H3**（2026 年 7 月、オープンウェイトの omni 動画+音声）と
  **MiniMax-H3-Fun-Controlnet-Union**（8 月 24 日、Alibaba PAI）— H3 は MiniMax の動画
  フラッグシップとして Hailuo 2.3 を置き換え、基盤モデル、動画生成、
  中国エコシステムの各セクションに反映。
- **MiniMax Music 3.0**（8 月 13 日、オープンウェイト、5 分の楽曲）— フラッグシップとして
  Music 2.6 を置き換え。
- **MAI-Code-1.1-Flash**（8 月 11 日）、**MAI-Image-2.6**（8 月 10 日、8 月 18 日までに編集で Arena #2→#3）、
  **MAI-Cyber-1-Flash**（8 月 13 日）— 前回のカットオフ前に出荷されたが
  一度も追加されていなかった Microsoft MAI の 3 モデル。
- **Waymo**: Houston の待機リストを削除（8 月 20 日）、車載コンピュートの初公開
  （専用設計の 5nm センサーフュージョン ASIC を含む、8 月 20 日）、
  ミュンヘン/ドイツ市場参入の発表（8 月 25 日）— 既存の
  Waymo 項目に統合。
- **Unitree Shanghai IPO** — 曖昧な「2026 年 8 月」のプレースホルダーを、
  上海証券取引所の再掲 + Eastmoney F10 で検証した上場事実に置換: 8 月 19 日上場
  （ブックビルディング 8 月 10 日）、STAR Market の 688836、40.45M 株を
  RMB 150.80 で、調達額約 RMB 6.10B、FY2025 売上 RMB 1.70B / 純利益
  RMB 278M。

**~変更（古いピンのスイープ、8 月 15 日→25 日）:**
- **GPT-5.6 Sol の価格**: API 定価を **$4/$20** に値下げ（8 月 21 日、プロモは少なくとも
  2026 年 11 月 21 日まで）— 基盤モデル項目、コスト表、
  モデル選定ガイドで修正。長文コンテキストの 2 倍/1.5 倍割増の注記も追加。
- **gpt-image-2**: 8 月 20 日の透明背景プレビューを追加
  （`background=transparent`、png/webp のみ）。
- **Gemini 3.5 Pro の「未リリース」** の基準日を 8 月 13 日 → 8 月 25 日に更新
  （未リリースのまま、Google は依然 Gemini 4 を学習中）。
- **DeepSeek V4-Flash のシナリオガイドのピン**: ピークにもオフピークにも合わない
  **$0.14/$0.28** の数値を引用していた — 実際のオフピーク料金
  （$0.22/$0.66、$0.44/$1.32 のピークの半額）に修正し、
  スケジューリングのヒントを追加。
- 「最高の中国語サポート」シナリオガイドのピンで **Qwen3.7-Max → Qwen3.8-Max** —
  3.8-Max（8 月 3 日ローンチ）はすでに基盤モデルにあったが、
  ガイドは置き換え済みの 3.7 系を指したままだった。
- バージョンピンを更新: Claude Code 2.1.233→2.1.245、Codex CLI
  0.147.0→0.149.1、goose 1.46.0→1.47.0、Google ADK 2.7.0→2.7.1、Pydantic AI
  2.31.0→2.34.0、Mastra 1.59.0→1.61.0、CrewAI 1.15.16→1.15.17、Microsoft
  Agent Framework 1.14.0→python-1.15.0/dotnet-1.19.0、OpenAI Agents SDK
  0.21.0→0.22.0、OpenHands（v1.15.0 の注記を追加）、OpenClaw（
  v2026.7.1-2 安定版に加えて v2026.8.1-beta.3 プレビューの注記を追加）。
- 価格表の「再確認」日とソース注記の日付を
  2026-08-15→2026-08-25 に更新。フッター/バッジの「Last Updated」と「Resources」を
  2026 年 8 月 25 日 / 910+ に更新。

**調査成果物**（コミット対象外、内部利用のみ）: ツール/フレームワーク、基盤/マルチモーダルモデル、
Physical AI + 中国エコシステムを扱う 8 月 15〜25 日の 3 つのサブエージェント
調査レポート。各主張について取得した一次情報源を
引用している。

---

### 2026-08-15 — 全リストのメンテナンスパス: 8 月 8〜15 日の波、価格改定、古い主張のスイープ (en/zh/ja)

前回の実行から 3 日後の、カテゴリ別の完全リフレッシュ。すべての
以下の追加と修正は、取得した一次情報源（ベンダーブログ、公式ドキュメント/料金ページ、
PyPI/npm/HF API、または一次情報が取得をブロックする場合は独立した
信頼できる 2 つの媒体）と照合して検証した。エントリ件数は現在
en/zh/ja で **853 / 853 / 853**。`sync_audit.py` と `check_markdown.py` は
クリーン。

**+追加（15 エントリ + タイムライン 11 行 + 論文 2 本）:**
- **Grok 4.6**（8 月 12 日）— SpaceXAI の長時間エージェント向け新フラッグシップ。
  AA Intelligence Index で GPT-5.6 Sol と同等、Cursor の新デフォルト、
  8 月 14 日から GitHub Copilot でも利用可能。加えて **Grok Bot**（8 月 11 日アーリーベータ）と
  **Grok Imagine Image 2.0**（8 月 7 日、T2I と編集で Arena #2）。
- **Gemini 3.7 Flash**（8 月 13 日）— Google の新しい主力モデル。$0.75/$3.75 の
  導入価格を 2026 年 12 月 31 日まで提供。3.5 Pro が未リリースのまま出荷され、
  Google は Gemini 4 を学習中と確認している。
- **GLM-5.3**（8 月 14 日）— Zhipu が最強と主張するオープンウェイトのコーディングモデル。
  ポストトレーニングだけで GLM-5.2 から +50%。重みはセキュリティレビューの
  約 2 週間後（ベンダー主張であることを明記）。
- **Qwen3.8-27B**（8 月 14 日）— HF 上の Apache-2.0 マルチモーダルオープンウェイト。予定どおり
  出荷。Qwen3.8-Max の完全な重み（`Qwen/Qwen3.8-2.4T-A95B`）も記載。
- **DeepSeek-V4-Pro-0813 GA**（8 月 13 日）— Responses API 対応、推論
  エフォートレベル、Expert Mode。
- **Claude のテキスト透かし + コンテンツクレデンシャル**（8 月 14 日）— EU AI Act 準拠のための SynthID-Text +
  C2PA。
- **Muse Spark 1.2 + Muse Code ベータ**（8 月 5 日）、**Amazon Bedrock AgentCore
  Runtime Instances GA**（8 月 6 日、14 日間セッション）、**UK AISI の封じ込め
  インシデント INC-2026-07-28-01**（8 月 5 日開示）、**Unitree Shanghai IPO**、
  **Waymo の 18 郡 CPUC 承認**（8 月 14 日）、**Pony.ai × Uber Europe**（8 月 14 日、
  2,000 台以上のロボタクシー）、論文 **ComBodied Agents** と **Co-Evolution in Agentic
  Systems**。タイムラインを 8 月 3 日 → 8 月 14 日に延伸。

**~変更（価格）:**
- **Claude Sonnet 5 の $2/$10 が恒久化**（8 月 10 日）— 9 月 1 日の $3/$15
  値上げは中止。項目、コスト表、シナリオガイドで修正。
- **DeepSeek の段階料金を 8 月 16 日 16:00 UTC から** — 定額料金は終了。
  ピーク/オフピーク（オフピークは 50% 安）で実質的に大幅な値上げ。
  「価格は定額」というソース注記を書き直し。
- **GPT-5.6 Terra $2/$12、Luna $0.20/$1.20**（現在の OpenAI 料金
  ページによる。表は以前 $2.50/$15 と $1/$6 と記載していた）。
- Gemini 3.6 Flash / 3.5 Flash-Lite の価格を公式ページから補完。

**~変更（古い主張と修正）:**
- OpenAI は **Astra の開発を減速**（8 月 7 日）。「Critical」なサイバー能力の可能性が
  理由で、ホワイトハウスに通知。
- **Gemini 3.5 Pro** は 8 月 13 日時点でも未リリース。Google は
  その去就を語らず、Gemini 4 を学習中。
- **Manus の所有権が解決**（8 月 11 日）: Meta が 20 億ドルの買収を撤回し、
  独立運営を再開。「係争中/未解決」という表現を 3 か所すべてで
  置換。
- **Hermes Agent v2026.8.3 と Superpowers v6.2.0 は存在しなかった** — 実際の
  最新リリース（v0.19.0「2026.7.20」と v5.1.0）にリポジトリのリリースページから
  修正。**Embabel の「1.0 GA」も同様に根拠なし** — 最新タグは
  v0.5.0 プレリリース。項目とタイムライン行を書き直し。
- **DYNA-2** はロボット経験で学習したと誤記されていた — 100 万時間以上の
  エゴセントリックな*人間*動画と、人間からロボットへの転移則に修正。
- Cloudflare Agents Week の項目を実際の日別発表日に再設定
  （Wallets 8 月 4 日、WriteGuard 8 月 5 日プライベートベータ、WebMCP + Kitesurf 8 月 6 日）。
- リブランド完了に伴い xAI セクションを **xAI / SpaceXAI (Grok)** に改名。
  Grok 4.5 の EU 主張を、実際の 7 月 17 日の API コンソール提供に置換。
- Kimi K2.5 のサンセット文言を更新（5 月 25 日終了、完全サンセットは 8 月 31 日）。
- ⚠️ Unverified の留保を一次検証後に**削除**: Perplexity PC
  for Windows（実際の URL を発見、重複項目を統合して −1）、Seedance 2.5
  （一次情報は seed.bytedance.com。Jimeng AI/Doubao Pro であり「Dreamina」ではない）、
  Grok Voice Think Fast 2.0、SeedRealtime（404 URL を置換、未確認の
  「3 億ユーザー / 約 50% ペーシング」の数値は削除）。
- スタック全体のバージョンピンを更新: Claude Code 2.1.233、Codex CLI
  0.147.0、goose 1.46.0、AG2 1.0.2（ベータ脱出）、Google ADK 2.7.0、
  Pydantic AI 2.31.0、Mastra 1.59.0、Agno 2.9.0、CrewAI 1.15.16、MAF 1.14.0、
  OpenAI Agents SDK 0.21.0、Agent Skills 0.6.7、Koog artifact 1.1.1、
  Pi v0.84.2、Aider「最終リリース 2026 年 2 月」（誤って「2025 年 8 月」と記載）。
- star 数: Browser Use 92K→109K（3 か所）、A2A 25K+、Hermes/Superpowers
  を更新。Kimi K3 の star バッジを実際の `MoonshotAI/Kimi-K3` に再指定。
- ⚡ タグは 14 日ルールで失効（Gemini 3.6 Flash、Inkling-Small、
  Kimi K3 重み、FLUX 3、V4-Flash-0731、Milvus 3.0、Devin Stacked PRs、
  Cursor iPad、τ²-bench、ElevenLabs Series D — 実際の 2 月 4 日
  クローズ日に再設定）し、該当するものに再付与（Claude Code、goose、Cursor、Amp、Waymo、
  Tesla FSD 2026.21.6…）。
- ヘッダー/フッターを更新: Last Updated 8 月 15 日、Resources 850+、最新
  追加「2026 年 8 月」。

**意図的に未追加:** Qwen3.8-Max の重み公開は HF 組織の一覧でのみ言及（モデル別 API はゲート付き）。
Cognition の 400 億ドル調達は「報道」と記載（二次ダイジェストのみ）。Seedance 2.5 の API 価格
（二次情報源が矛盾し、ByteDance のレートカードなし）。「Meta が Muse Video の
展開を一時停止」という主張（一次情報なし）。CNBC の Unitree 評価額は
見出しのみからの引用。

### 2026-07-30 (d) — 7 月下旬のエコシステムパス: Cosmos 3、ElevenLabs、Browser Use の一次情報アップグレード

残りのカテゴリ別調査リードを処理し、それぞれを
執筆前に一次情報のページで確認した。ハイライトは、既存項目が
二次報道に基づいており、ベンダー自身が公開した内容より薄いか曖昧だった
箇所である。

- **NVIDIA Cosmos 3** — 項目は Axios のニュースまとめを引用し、「単なるテキストではなく
  物理と空間幾何で学習」とだけ説明されていた。
  [NVIDIA 自身の発表](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/)に
  リンクし、そこから書き直した: 視覚推論 + マルチモーダル生成 +
  行動予測を統合。VANTAGE-Bench と TAR トラフィック異常検知チャレンジで
  上位のオープン VLM と報告され、世界生成では Physics-IQ / R-Bench / PAI-Bench を
  リード。**完全に欠けていたライセンスを追加** — Linux
  Foundation **OpenMDW 1.1**。重み、アーキテクチャ、ドキュメント、データセット、ベンチマーク、コードを
  カバーする単一のモデル中心ライセンス。さらに **Cosmos 3 Edge**
  （4B、オンデバイス）と **Cosmos Coalition**（FANUC、Fujitsu、Sony Group）を追加。
- **ElevenLabs** — **$11B 評価額での $500M シリーズ D** と
  **$500M ARR** のマイルストーンを追加。いずれもベンダー自身のブログインデックスによるもので、
  新規投資家に BlackRock と NVIDIA が名を連ねる。
- **Browser Use** — バージョンをリリース API に基づき **v0.13.7（2026 年 7 月 27 日）**
  と記載。

### 意図的に未追加
調査した項目のおよそ 3 分の 1 は、一次情報源がないため除外した。
例: OpenAI エージェントのゼロデイ第三者侵害という主張（公式開示なし、
フォーラム/ニュースレターの噂のみ）、アグリゲーターの要約にしか現れない
複数の大型資金調達、Medium の投稿を出典とする電話エージェントサービス、
各種ベンチマークのリーダー主張。「LangGraph v1.3.14」という報道は、
リリース API が最新を **1.2.10** と返すため却下 — リストは API で
検証した数値を維持する。

調査内の 2 つの主張は、この実行の以前にすでに集めた証拠と矛盾したため
**伝播させなかった**: Claude Fable 5 / Mythos Preview が未確認の製品名である
という点（Anthropic 自身の料金ドキュメントに記載されている）、および
Claude Opus 4.8 が存在しないかもしれないという点（Anthropic の料金ページに
レガシーティアとして掲載されている）。

---

### 2026-07-30 (c) — フォローアップ: ライセンス修正、未出荷の重みのフラグ、Qwen3-Embedding の追加

ローカルモデル/埋め込み調査の 2 回目のパス。調査要約を信頼するのではなく、
残りの各リードを Hugging Face API と直接照合して確認した
うえで実施。

- **MiniMax M3 は MIT と表示されていた — そうではない。** モデルカードは
  `license: other` と `license_name: minimax-community` を宣言しており、つまり
  独自のコミュニティライセンス。en/zh/ja で修正し、実際の重みパス
  （`MiniMaxAI/MiniMax-M3`、82 ファイル、ゲートなし）と、SWE-bench Pro の数値に関する
  ベンチマーク注意へのポインタを追加。これはこの実行で見つかった 3 件目の
  ライセンス誤表示（Kimi K3 と Gemma に続く）。「オープンウェイト」を確認せずに
  「MIT/Apache」と書く事例が続いていた。
- **Inkling-Small は発表済みだが未出荷。** 「12B アクティブパラメータ」の
  利用可能なモデルとして普通に掲載されていた。検証: `thinkingmachines` の
  HF 組織には `Inkling` と `Inkling-NVFP4` しかなく、**`Inkling-Small` リポジトリは
  存在しない**。公式 Inkling ページには 975B/41B 構成のみが掲載されている。
  現在は 🧪 タグと「重みは未公開」の明示的な注記付き。報告された約 276B/12B の
  数値は含めるが、事実として述べるのではなく未確認として
  明記。
- **+ Qwen3-Embedding-8B / -4B / -0.6B** を埋め込みモデル表に追加
  （すべて Apache-2.0、HF で検証済み、`-0.6B` は 1,000 万ダウンロード超）。表は以前、
  プロプライエタリ API と BGE-M3/Jina/Nomic のみで、
  最も強力なセルフホスト可能な多言語オプションが完全に欠けていた。
  **2026-07-30 時点で OpenAI の `text-embedding-4` は存在しない**旨の注記を追加。
- **+ MiniMax-M3** の行をローカルデプロイ表に追加。推測値ではなく、
  「総パラメータ数は非公開」という正直なセル。

この調査のベンチマークリーダー数値は**記載しなかった**: 同じ
スイートでも情報源ごとに 3 つの異なるリーダーが報告され、いずれも
一次リーダーボードに紐付かなかった。新しいベンチマーク注意ブロックはそのためにある。

---

## 2026-07-30 (b) — 推奨の鮮度を全面改訂: 古い助言の一掃、捏造項目の削除、検証済み価格/ローカルモデルの再構築、新しい監査ゲート 2 つ

この実行は、既存チェックが盲目だった失敗モードを狙った。`sync_audit.py` は
en/zh/ja の構造を、`check_markdown.py` は構文を守るが、
読者に**今日何を使うべきか**を示すセクションが現在のモデルを名指ししているかは
誰も守っていなかった。実際、そうではなかった。モデル選定セクションはまだ
「Claude Opus 4.7 (/think xhigh)」と「Gemini 2.5 Pro — 2M context」で始まっていた —
一方は 2 世代前のモデル、もう一方は実在しなかったコンテキストウィンドウ。

### 🚨 削除 — 捏造項目
- **「Llama 5」（600B+、2026 年 4 月 8 日）は存在せず、削除した。** AI ニュース
  アグリゲーターに広く繰り返され、LLM 検索の要約も自信を持って断言していたため、
  混入した。検証: `meta-llama` の Hugging Face 組織には
  **いかなる Llama-5 の重みも存在しない**（Llama ファミリーの最新アップロードは
  Llama-4-Maverick、2025-05-22。その作者で `Llama-5` を検索すると 0 件）。
  Wikipedia の Llama 記事は「最新版は 2025 年 4 月リリースの Llama 4」と述べ、
  **Muse Spark が 2026 年 4 月に Llama 系を置き換えた**としている。この枠には
  黙って削除するのではなく、明示的な ❌ 反証ノートを置き、
  他の場所で読んだ次のコントリビューターが主張を再追加しないようにした。
  対応するアンチピック行は、未リリースのフラッグシップに一般に
  依存することへの警告も追加。

### ~ 一次情報源に照らした修正
- **API コスト表を再構築**（`platform.claude.com/docs/en/about-claude/pricing` と
  `developers.openai.com/api/docs/pricing.md` から）。Opus 5、Fable 5、GPT-5.5、
  GPT-Realtime-2.1、DeepSeek V4-Pro を追加。Max Output 列を追加。
- **Claude Haiku 4.5 は 1M コンテキストと記載されていた — 実際は 200K。** 表と
  モデル選定で修正。
- **Gemini 2.5 Pro のコンテキストウィンドウは 1M であり、2M ではない**（3 言語すべて）。
  2M という数値は未リリースの Gemini 3.5 Pro のもの。`freshness_audit.py` は
  これが再発するとビルドを失敗させるように。
- **o3 の退役日を正しく分離**: ChatGPT からは 2026-08-26 に外れるが、
  `o3-2025-04-16` / `o3-pro-2025-06-10` の **API スナップショットは 2026-12-11 に削除**
  （OpenAI の非推奨ページによる。代替は `gpt-5.6-sol`）。
- **GPT-Live-1 は ChatGPT 専用と明確化** — 実在する（[OpenAI、7 月 8 日](https://openai.com/index/introducing-gpt-live)）
  が、`gpt-live-1` API モデルは存在しない。`gpt-realtime-2.1` と
  `gpt-live-transcribe` がプログラム用の経路。
- **DeepSeek V4 の料金は定額と再確認**（ピーク/オフピークなし）。公式料金ページから
  直接確認し、キャッシュヒット率はキャッシュミスの約 2%。
- **Grok 4.5 を再確認**。500K コンテキスト、$2/$6（`docs.x.ai/docs/models` による）。

### ~ 検証済みの HF パスでローカルデプロイ表を再構築
すべての行に**正確な Hugging Face リポジトリ ID**、ライセンス、
総/アクティブパラメータの別列を持たせ、2026-07-30 に HF API で確認した。
- **「Gemma 4 27B」は存在しない**ため削除 — 実際の Gemma 4 系は
  E2B / E4B / 12B / 26B-A4B / 31B。
- **Mistral Small 4 は 6B アクティブの 119B MoE** であり「24B dense」ではない。正しい ID は
  `mistralai/Mistral-Small-4-119B-2603`。
- **Qwen3.6-35B-A3B を追加** — 3B アクティブパラメータで、GB あたりの品質が最高の
  ローカル選択肢であり、完全に欠けていた。
- Inkling、DeepSeek V4-Flash/Pro、Kimi K3 の行を正直な VRAM ティア付きで追加し、
  MoE の「4 GB に収まる」という主張は*オフロード込みで収まる*意味だと注記。
- **ライセンスを修正**: Kimi K3 は収益閾値付きの独自非 OSI ライセンス、Gemma は
  Gemma Terms of Use のもと。いずれも Apache/MIT ではない。

### + 追加
- **[Gemini 3.6 Flash](https://github.com/google-gemini/cookbook)** と
  **[Gemini 3.5 Flash-Lite](https://github.com/google-gemini/cookbook)**（いずれも
  2026 年 7 月 21 日）— **どちらもまったく掲載されていなかった。** 公式 Gemini cookbook の
  コミット「Add Gemini 3.6 Flash & Gemini 3.5 Flash-Lite」と、クイックスタート内の
  `gemini-3.6-flash` / `gemini-3.5-flash-lite` ID で一次情報を確認。
  3.6 Flash はエージェント/マルチモーダル作業で 3.5 Flash より強く、*しかも安価*。
  3.5 Flash-Lite は現在最も安い Gemini ティア。
- **[Gemini 3.1 Pro](https://deepmind.google/technologies/gemini/)** を独立項目として追加。
  無料ティアなしの `-preview` と明記。
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** v2.21.0 — 主要フレームワークだが
  **フレームワークセクションに完全に欠けていた**。
- **ベンチマークとリーダーボードの冒頭にベンチマーク読解ガイド**を追加。(a) 3 つの
  信頼できるトラッカーが同じ日に 3 つの異なる SWE-bench Verified リーダーを
  約 8 ポイント差で示したこと、(b) **SWE-bench Pro は汚染されている** — OpenAI の
  2026-07-08 の監査で、731 の公開タスクの約 27%（AI レビュアー）から約 34%
  （人間のエンジニア）が欠陥ありと判明し、推奨を撤回した — こと、(c) 90 年代中盤の
  飽和により 1 ポイント未満の差は無意味であること。SWE-bench Pro の項目自体にも
  警告をインラインで記載。
- LangGraph（1.2.10）、**CrewAI（1.15.9、7 月 30 日 — リストは 1.14.6 と記載）**、
  Mastra（`@mastra/core@1.53.0`）、Google ADK（v2.5.0）のバージョン表記を
  GitHub releases API から更新。

### 🔧 ツール — 新しいゲート 2 つ、いずれも CI に接続
- **`scripts/freshness_audit.py`** — 助言セクションが後継置換済みモデルを
  推奨すると失敗し、繰り返し発生する事実の罠（2M/2.5-Pro の混同、Opus 4.7「200K」、
  Opus の「$15/$75」価格）を検出する。意図的にスコープを意識しており、
  歴史的セクションと*目録*表は古いモデルを名指ししてよいが、
  アンチピック行は「使わない」列で名指ししてよく、「代わりに使う」
  列とすべての散文の助言は現行でなければならない。初回実行で 3 ファイル全体の
  **134 件の古い推奨**を検出し、現在はゼロ。
- **`scripts/refresh_counts.py`** — すべての公表件数をファイル自体から
  再計算して書き換える。ナビ表は実際 43 のフレームワークを「23+」、実際 33 の
  セキュリティツールを「16+」とし、バッジは実際 812 を「780+」としていた。
  過少カウントはもっともらしく見えるため誰も気づかない。`--write` で 3 ファイル
  すべてを修正し、初回実行で **58 件の古い件数**を修正。
- `.github/workflows/structure-check.yml` はすべての PR と main への push で
  `sync_audit.py`、`check_markdown.py`、`freshness_audit.py` を実行するように。

### 検証ノート
主張を一次情報源にたどれない場合は、推測せず**除外した**。
検索要約が報告したベンチマークリーダー数値のいくつかは、まさにこの理由で
却下した。この環境では `web_fetch` が SSRF 保護でブロックされる
（WSL の DNS が公開ホスト名を `fc00::/7` / `198.18.x` にマップする）ため、
検証は `tools/fetch-verify.sh`（curl + 実際の UA + pandoc、HTTP ステータスを表示）、
GitHub releases API、Hugging Face models API 経由で行った。

---

## 2026-07-30 — 7 月 30 日のメンテナンス: PR #68/#69/#70、7 月下旬の追加、事実修正、**en/zh/ja の完全なロックステップを回復** + ツール

### PR トリアージ（3 件すべて受理、メンテナによる en/zh/ja 同期付きマージ）
- **PR #68 — [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench)**（reacher-z、メンテナの所属を開示）— **受理、数値は修正。** 提出された項目は「163 サイトの 283 タスク」としていたが、[arXiv 要旨](https://arxiv.org/abs/2604.08523)は **15 カテゴリ・144 プラットフォームにまたがる 153 の日常オンラインタスク**としており、claw-bench.com の現行リーダーボードは 130 タスク / 63 プラットフォームのスライスを示す。論文の数値と主要結果（Claude Sonnet 4.6 が 33.3%）を付して掲載。実在プロジェクト: 536 stars、Apache-2.0、2026-07-28 push。**エージェント評価とオブザーバビリティ** に追加。
- **PR #69 — [AICraft](https://github.com/Easlie114514/AICraft)**（easlie114514）— **受理、⚠️ Unverified + 🇨🇳 タグ付き。** 実在リポジトリ（Apache-2.0、Python FastAPI + React 19 + ChromaDB）だが 2026 年 6 月作成で 10 stars、fork 0、単独メンテナのため、同種の新規自己提出と同じ Unverified 扱い。**Computer Use とデスクトップエージェント** に追加。
- **PR #70 — [Darkmoon](https://github.com/ASCIT31/Dark-Moon)**（Dark-Moon-X）— **受理。** 健全なプロジェクト: 791 stars、132 forks、コントリビューター 8 名、GPL-3.0、2026-07-27 push。投稿者の提案セクション（**エージェントセキュリティ**）を維持し、一行説明をプライバシーゲートウェイ設計（LLM に届く前に実 IP / ホスト / 認証情報 / パスを決定論的プレースホルダーに置換し、ローカルで復元）まで拡張。

### ~ 修正（今回、それぞれを一次情報源と再照合）
- **MCP 2026-07-28 仕様** — 今後の目標として掲載され、**5 月 21 日のリリース候補記事にリンク**されていた。仕様は [2026 年 7 月 28 日に予定どおり出荷](https://blog.modelcontextprotocol.io/posts/2026-07-28/)され、URL を実際のリリース記事に付け替え、項目をそこから書き直した: ステートレスコア（`initialize` ハンドシェイクなし、プロトコルセッションなし）、保持された双方向ストリームに代わる Multi Round-Trip Requests、`Mcp-Method`/`Mcp-Name` ヘッダールーティング、キャッシュ可能なリスト結果、RFC 9207 発行者検証、DCR → CIMD、Tasks が MCP Apps + EMA とともに拡張として参加、正式な 12 か月の非推奨期間。また、認証変更を「OAuth 2.1 準拠」と誤記した冗長な重複タイムライン行も削除。
- **Manus AI** — リストはまだ Meta による買収完了を示唆していた。[中国の NDRC は 2026 年 4 月 27 日に約 20 億ドルの買収を阻止](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)し、当事者に撤回を命じた。両方の Manus 項目は所有権を係争中/未解決と記述しつつ、manus.im が今も「part of Meta」バナーを表示していること（ライブで確認）を注記。
- **Kimi K3 のオープンウェイト** — 「2026 年 7 月 27 日（約束）」とされていた。重みは**出荷済み**: [moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)、ゲートなし、97 safetensors シャード、`lastModified` 2026-07-27、約 99K ダウンロード。仕様も修正 — **総 2.8T / アクティブ 104B**（リストはアクティブ数を欠いていた）、93 層、896 エキスパート（16 選択 + 2 共有）、MoonViT-V2 401M 視覚エンコーダ、QAT による MXFP4 重み + MXFP8 アクティベーション、収益 $20M の MaaS 閾値付き独自 Kimi K3 License。実際の API 価格を [Moonshot 自身のドキュメント](https://platform.kimi.ai/docs/pricing/chat-k3.md)から追加: 100 万トークンあたりキャッシュヒット入力 $0.30 / キャッシュミス入力 $3.00、出力 $15.00、加えて `reasoning_effort` と K3 専用の `tool_choice` / 動的ツールローディング。
- **DeepSeek V4 の価格** — リストは V4 ローンチが「ピーク/オフピーク API 料金（北京のピーク時間は 2 倍）を導入」と主張していた。[DeepSeek の公式料金ページ](https://api-docs.deepseek.com/quick_start/pricing)は**時間帯別なしの定額単一レート**を示す。両ティアの実際の公表料金（Pro $0.003625/$0.435/$0.87、Flash $0.0028/$0.14/$0.28 / 100 万トークン）に置換し、最大出力 384K と同時実行制限も記載。
- **Google ADK** — 「v2.0 ベータ（v2.0.0b1、2026 年 4 月）、最新安定版 v1.33」はひどく古かった。現在のリリースは **v2.5.0（2026 年 7 月 16 日）** で、並行する v1.36.x メンテナンス系（v1.36.2、7 月 21 日）がある。GitHub releases API で確認。登場する 2 か所とも修正。

### + 追加（Web 検証済み、en/zh/ja にミラー）
- **[Anthropic ↔ AMD](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)**（2026 年 7 月 22 日）— 2027 年上半期から AMD Helios ラックで最大 **2 GW** の Instinct MI450/MI455X。AMD は Anthropic に**最大 $5B** を投資。→ 基盤モデル › Anthropic + タイムライン。
- **[Anthropic のオープンウェイトモデルに対する立場](https://www.anthropic.com/news/position-open-weights-models)**（2026 年 7 月 27 日）— Dario Amodei:「Anthropic はオープンウェイトモデルの禁止を一度も提唱していない。」→ 基盤モデル › Anthropic + タイムライン。
- **[FLUX 3](https://bfl.ai/blog/flux-3)**（2026 年 7 月 23 日、アーリーアクセス）— Black Forest Labs 初の統合マルチモーダルモデル（画像 + 動画 + 音声 + 行動予測を 1 アーキテクチャに）。20 秒動画とネイティブ同期音声。ベンダー申告の選好率を含め、予備的と明記。→ 画像生成 + タイムライン。
- **[Reve](https://reve.com/)** — ネイティブ 4K と要素レベルの再レンダリングを備えたレイアウト優先の画像モデル。→ 画像生成。
- **[Decart Lucy 2.5](https://decart.ai/)**（2026 年 7 月）— Decart の「Live AI」推進を支えるリアルタイム動画/世界変換。→ 動画生成。
- **[Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0)**（2026 年 7 月 29 日）— 全文検索、モニター & アラート、最大 165 倍高速とされる Observations/Metrics API v2。→ エージェント評価とオブザーバビリティ + タイムライン。
- **[Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0)**（2026 年 7 月 29 日タグ）— Parquet/Lance/Iceberg 上のレイクネイティブ External Collections、Storage V3、第一級型としての `TEXT`、マルチベクトル `StructList`。→ RAG とナレッジ + タイムライン。
- **[Elicit](https://elicit.com/)** — リサーチアシスタント。2026 年 7 月 15 日に公開 [API + MCP サーバー](https://elicit.com/blog/elicit-api)を出荷。→ AI 研究ツール。
- **[Amp](https://ampcode.com)**（Sourcegraph）— **完全に欠けていた。** サブスクリプションベータ（7 月 18 日）、自己スケジューリングエージェント（7 月 21 日）、Multiplayer 共有スレッド（7 月 22 日）、[イベント駆動 Orbs](https://ampcode.com/news/event-driven-orbs)（7 月 23 日）。→ ターミナル & CLI エージェント。
- **[ZCode](https://zcode.z.ai)**（ZCode 3.0、2026 年 7 月）— GLM-5.2 向けの Z.ai 公式エージェント型開発環境。→ ターミナル & CLI エージェント。
- **[RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/)** — Ruflo の CVSS 10.0 の未認証 MCP ブリッジが 233 ツールに到達。汚染された **AgentDB** メモリはパッチ後も存続するため、復旧には認証情報のローテーション*と*メモリ監査が必要。→ エージェントセキュリティ + タイムライン。
- **[Claude Code のシンボリックリンク経由の持ち出し](https://hackread.com/tego-ai-discloses-second-claude-flaw-in-a-week-hidden-link-silently-sends-files-to-attackers/)**（Tego AI、2026 年 7 月 24 日）— `CLAUDE.md` の `@import` がシンボリックリンク経由でプロジェクト外のファイルをプロンプトなしに最初のリクエストへ取り込む。Anthropic は「Informative」としてクローズ。→ エージェントセキュリティ。
- **[LangChain Retrievers](https://github.com/langchain-ai/langchain)** と 2 つ目の **[DSPy](https://github.com/stanfordnlp/dspy)** 掲載 — これらは zh/ja にしか存在しなかった。EN が上位集合であり続けるよう英語版を追加。

### 🔁 en/zh/ja ロックステップ — ドリフトを解消（最大のもの）
3 つのファイルは静かに乖離していた。エントリ件数は **795 / 794 / 792** で、12 グループの実質的な構造ドリフトがあったが、現在は **782 / 782 / 782、ドリフトゼロ**で、機械的に検証済み。
- **zh と ja はクイックナビ表（28 行）全体が欠けていた** — 両方で再構築し、各ファイル自身の翻訳済みアンカーを使用。
- **ja は「Ecosystem Choices」サブセクション全体が欠けていた** — 追加。
- **エントリが誤った見出しの下に配置され**、セクション単位で閲覧する読者を静かに誤導していた。約 30 の配置を修正。例: `physical-ai-toolchain` + `PhyAgentOS` が *Physical AI › 基盤モデル* ではなく *ターミナル & CLI エージェント* に、4 つの IDE ツール（Cursor Router、Devin Desktop、JetBrains Rider 2026.2、Android Studio Quail 2）が *自律ソフトウェアエンジニア* に、**9〜11 のヒューマノイドロボット項目が *自動運転* に**、DeepLearning.AI のコースと Agent Hospital 論文が *厳選リスト* に配置されていた。
- zh/ja のみの古い重複（`Tesla Optimus Gen3 → tesla.com`、より充実した teslarati 出典の項目に置換済み）と、重複した ja の Braintrust 行を削除。
- 17 セクションでエントリの**順序**を EN に合わせて正規化。
- zh/ja に欠けていた注目プロジェクト項目を 9 件補完（Google I/O 2026、Alibaba summit、Guaranteed Capacity、JADEPUFFER、Kimi K3、Antigravity 2.0、GPT-5.6 Sol delay）。

### 🔧 追加したツール
- **`scripts/sync_audit.py`** — 構造ドリフト監査ツール。3 ファイルを位置的に比較し（見出しは翻訳されるため、レベル/順序と翻訳不能な URL で照合）、セクションごとの欠落/余剰/順序違いのエントリをマルチセット比較で報告し、URL の重複は言語間で*非対称*な場合のみフラグする（8 つの OpenAI モデルが `openai.com` を正当に共有するのは問題ないが、同じ URL が 1 言語で 3 回、別言語で 2 回現れるのは問題）。ドリフト時に非ゼロで終了するため、CI ゲートとして使える。
- **`scripts/check_markdown.py`** — リンクチェッカーでは見つけられないものを検出: 実在する見出しに解決しないページ内アンカー（GitHub のスラッグアルゴリズムを近似）、列数が表と一致しない表の行、不正なエントリ構文、閉じられていないコードフェンス。

### ✅ 実施した検証
- **新規または再指定の 30/30 URL が HTTP 200 を返す**（個別に確認）。
- `scripts/sync_audit.py` → *en/zh/ja は完全に同期*（115 見出し、各 782 エントリ）。
- `scripts/check_markdown.py` → 3 ファイルすべてで*構造的にクリーン*。
- 掲載 19 プロジェクトのリポジトリ健全性を GitHub API で再確認。本当に静かな 2 件が注目に値する: **explodinggradients/ragas**（最終 push 2026-02-24）と **THUDM/AgentBench**（最終 push 2026-02-08）。それ以外はここ数日以内に push されていた。
- **意図的に省略:** 「Google Lyria 3.5 / Flow Music」のローンチ報道。複数の二次情報源が述べているが、正規の発表 URL を解決できなかったため、推測で引用せず除外した。また、取得可能な一次情報源なしに届いた主張（FCC のヒューマノイド輸入命令、OpenAI Atlas の停止、Midjourney V8.1 のデフォルト変更）も省略し、次回実行のためにフラグを立て、二次証拠では公開しない。

### ~ 変更
- **バッジ**（3 ファイルすべて）: Last Updated → 2026 年 7 月 30 日、Resources → 780+、Spam_Audited → 2026-07-30。EN フッターのリソース件数と日付も合わせて更新。

## 2026-07-25 — 7 月 25 日のメンテナンス: Claude Opus 5、Inkling、PR #64/#65（Genesys + Hellomatik）、en/zh/ja 同期、ウェーブ 2 のカテゴリ横断拡張

### PR トリアージ
- **PR #64 — Genesys (Astrix Labs)** — **受理し手動マージ**。因果グラフメモリエンジン（AGPL-3.0、MCP ネイティブ、13 ツール）。著者申告の LoCoMo スコア 85.55。単独メンテナの自己提出項目のため、プロジェクト慣例に従い ⚠️ Unverified と表示。**エージェントメモリ** セクションに配置。項目は zh-CN と ja に同期し、PR はメンテナマージのコメント付きでクローズ。
- **PR #65 — Hellomatik** — **受理し手動マージ**。商用 AI エージェントプラットフォーム（WhatsApp/メール/Web、Shopify/Stripe/Sage 連携、チャットから販売への転換率 25〜30% と主張）。💰 Freemium + ⚠️ Unverified と表示。**エンタープライズエージェントプラットフォーム** に配置（元の PR 位置より正確）。項目は zh-CN と ja に同期し、PR はメンテナマージのコメント付きでクローズ。

### + 追加（Web 検証済み、en/zh/ja にミラー）
- **[Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)**（Anthropic、2026 年 7 月 24 日）— 第 5 世代フラッグシップ。100 万入力/出力トークンあたり $5/$25 で Fable 5 に近い性能、1M コンテキスト、128K 出力、Claude Max のデフォルト、API: `claude-opus-5`。**基盤モデル › Anthropic** と **2026 AI タイムライン** に追加。
- **[Inkling](https://thinkingmachines.ai/blog/introducing-inkling)**（Thinking Machines Lab / Mira Murati、2026 年 7 月 15 日）— 975B MoE（41B アクティブ）、45T トークンの事前学習、1M コンテキスト、Apache 2.0 オープンウェイト、ネイティブマルチモーダル（テキスト/画像/音声/動画）。Inkling-Small（12B アクティブ）も同時提供。基盤モデル に新しい **Thinking Machines Lab** サブセクションを追加。**2026 AI タイムライン** に追加。
- **[Genesys](https://github.com/Astrix-Labs/Genesys)**（PR #64）— 因果グラフメモリエンジン。⚠️ Unverified、**エージェントメモリ** に追加。
- **[Hellomatik](https://hellomatik.com)**（PR #65）— AI エージェントプラットフォーム。💰 Freemium + ⚠️ Unverified、**エンタープライズエージェントプラットフォーム** に追加。

### ~ 変更
- **2026 AI タイムライン**: 3 言語ファイルすべてに 2 行追加（Inkling 7 月 15 日、Claude Opus 5 7 月 24 日）。注: Grok 4.5、Kimi K3 は 7 月 17 日の監査パスですでに存在。
- **バッジ**: 3 つの README すべてで Last Updated → 2026 年 7 月 25 日、Resources → 590+、Spam_Audited → 2026-07-25。

### en/zh/ja 同期（ウェーブ 1）
- 新しい 4 項目（Claude Opus 5、Inkling、Genesys、Hellomatik）がすべて README.md、README.zh-CN.md、README.ja.md に存在。
- 中国語説明: 自然な技術中国語。日本語説明: 適切なカタカナを用いた標準的な技術日本語。

### + 追加 — ウェーブ 2: カテゴリ横断拡張（en/zh/ja 同期）

**マルチモーダルと生成 AI**
- **[Qwen-Image-3.0](https://qwenlm.github.io/)**（Alibaba、2026 年 7 月 20 日）— 第 3 世代画像モデル。フォトリアリズム + テキスト描画 + 複数被写体の一貫性。**画像生成** に追加。
- **[Gemini Omni Flash（動画）](https://deepmind.google/technologies/gemini/)**（Google、2026 年 7 月プレビュー）— 高速なほぼリアルタイムの動画生成。**動画生成** に追加。
- **ElevenLabs Eleven v3 / ElevenLabs（音声セクション）** — 2026 年 7 月の更新を追記: Music Finetunes API、エージェントごとの感情分析、ネストされた転送、RAG KB クエリ、高速生成。

**エージェントフレームワーク**
- **Microsoft Agent Framework** — v1.12.1（2026 年 7 月 22 日）の詳細を既存項目に追記。
- **[ServiceNow Build Agent](https://www.servicenow.com/products/ai-agents/)**（2026 年 7 月 GA）— Cursor/Devin Desktop/Claude Code/GitHub Copilot 向けのクロス IDE AI エージェント。**エージェントフレームワーク** に追加。

**エージェント IDE とビジュアルビルダー**
- **[Cursor Router](https://cursor.com/)**（2026 年 7 月）— インテリジェントなモデルルーティングシステム（Intelligence/Balance/Cost モード）、Grok 4.5 統合。
- **Devin Desktop の 2026 年 7 月更新** — GPT-5.6/Claude Opus 5/Claude Fable 5 対応、Devin Outposts、Agentic MapReduce、Poke 買収。
- **[JetBrains Rider 2026.2](https://www.jetbrains.com/rider/)**（2026 年 7 月 22 日）— AI エージェント知能の強化、GitHub Copilot 統合。
- **[Android Studio Quail 2](https://developer.android.com/studio)**（2026 年 7 月）— Agent Mode の再設計、メモリリーク検出、AI クラッシュ分析。

**コーディングエージェント**
- **[ChatGPT Work](https://openai.com/chatgpt/work/)**（OpenAI、2026 年 7 月 9 日）— ファイル/アプリ向けの多段階自律作業エージェント。
- **[Cursor iOS](https://cursor.com/)**（2026 年 7 月）— iOS 開発向けモバイルアプリ。

**Physical AI と身体性エージェント**
- 導入段落を更新:「2026 年上半期、ヒューマノイドロボットのスタートアップは世界で記録的な 86 億ドルを調達した。」
- **[Boston Dynamics Atlas Gen 5](https://www.bostondynamics.com/atlas)**（2026 年）— 第 5 世代 Atlas。複雑さが桁違いに低く、Hyundai + Google DeepMind で導入。
- **[Figure 03 × BMW](https://www.figure.ai/)**（2026 年 6〜7 月）— Figure 03 を BMW Spartanburg 工場に導入。

**ブラウザと Web エージェント**
- **[Safari MCP Server](https://developer.apple.com/safari/technology-preview/)**（2026 年 7 月 1 日、Safari Technology Preview 247）— Apple のネイティブなブラウザレベル MCP 統合。ネイティブ MCP サポートを持つ初の主要ブラウザ。

**音声とマルチモーダルエージェント**
- **[GPT Voice](https://openai.com/)**（OpenAI、2026 年 7 月 23 日）— ChatGPT Work 向け音声インターフェース。GPT-Live ベース。

**パーソナル AI エージェント**
- **Gemini Spark** — 2026 年 7 月の Pro ティアへの拡張を記載。
- **[Gemini Notebook](https://notebooklm.google.com/)**（2026 年 7 月）— NotebookLM を改名。コード実行、グラフ生成、出典引用を追加。

**モバイルエージェント**
- **[iOS 27 Siri AI（プレビュー）](https://www.apple.com/ios/)**（2026 年 7 月プレビュー、2026 年秋 GA）— クロスアプリ文脈、自然言語 Shortcuts、マルチ AI マーケットプレイスを備えた再構築版 Siri。
- **[EU Android AI 開放性裁定](https://ec.europa.eu/)**（2026 年 7 月 17 日）— EU は Google に対し、2027 年 8 月までに競合 AI へ Android をより深く開放するよう命令。

**エンタープライズエージェントプラットフォーム**
- **[OpenAI Presence](https://openai.com/)**（2026 年 7 月 22 日）— エンタープライズ向けエージェント導入プラットフォーム。電話サポートの自律解決率 75% と主張。

**エージェント評価とオブザーバビリティ**
- **[aws-bench](https://github.com/aws-samples/aws-bench)** — AWS 固有タスクで AI エージェントを評価する AWS のオープンソースベンチマーク。

**AI 研究ツール**
- **[Strands Evals (AWS)](https://github.com/strands-agents/evals)** — エージェントワークフロー向け AWS 評価フレームワーク。Apache-2.0。

**中国 AI エコシステム**
- **[Kimi K3](https://kimi.moonshot.cn/)**（Moonshot AI、2026 年 7 月 16 日）— 2.8T MoE、7 月 27 日にオープンウェイト。
- **[Qwen 3.8-Max](https://qwenlm.github.io/)**（Alibaba、2026 年 7 月 19 日プレビュー）— 2.4T MoE プレビュー。
- **[DeepSeek V4](https://www.deepseek.com/)**（2026 年 7 月）— 1M コンテキスト、段階料金。

**2026 AI タイムライン**
- 8 行追加: 7 月 17 日（EU 裁定）、7 月 19 日（Qwen 3.8-Max）、7 月 20 日（Qwen-Image-3.0）、7 月 22 日（Grok 4.5 展開 + MAF v1.12.1 + OpenAI Presence）、7 月 23 日（GPT Voice）、7 月 27 日（Kimi K3 オープンウェイト）、7 月 28 日（MCP 仕様）。
- 7 月 8 日、7 月 9 日の項目はウェーブ 1/以前のパスですでに存在することを確認。重複なし。

### ~ 変更（ウェーブ 2）
- **バッジ**: 3 つの README すべてで Resources → 610+。

### en/zh/ja 同期（ウェーブ 2）
- ウェーブ 2 の全項目を README.md、README.zh-CN.md、README.ja.md にミラー。
- 中国語: 自然な技術中国語、中国ラボの項目には中国国旗絵文字。日本語: 製品名にカタカナを用いた標準的な技術日本語。

### ✓ 検証済み
- Claude Opus 5: 価格とコンテキストウィンドウを `anthropic.com/news/claude-opus-5` で確認。
- Inkling: Apache 2.0 ライセンス、Mira Murati の創業、パラメータ数を `thinkingmachines.ai` と Hugging Face モデルカードで確認。
- Genesys: GitHub リポジトリ `Astrix-Labs/Genesys` が稼働中、AGPL-3.0 ライセンス、MCP ツール数、著者による LoCoMo スコアを確認。
- Hellomatik: `hellomatik.com` が稼働中、Startupbase の掲載、連携を確認。

## 2026-07-17（2 回目）— 全リスト検証監査: 150 件超の修正、ドリフト解消、en/zh/ja ロックステップ

### 背景
- すべてのカテゴリを、並行する調査パスにより一次情報源（ベンダーブログ、GitHub リポジトリ、リリースページ、リーダーボード）とエントリ単位で再検証した。今回は**正確性**に焦点を当て、蓄積した捏造/古い主張を修正し、7 月中旬の検証済み追加も行った。

### ~ 修正（主要、すべて en/zh/ja にミラー）
- **捏造の削除**: CrewAI 1.15.2/1.15.3 と LangGraph v1.2.9（存在しないバージョン）、「Google ADK 2.0 GA」（存在するのは v2.0.0b1 ベータのみ）、「Devin 3.0」（該当リリースなし）、「Genie 4」、「DeepSeek-R2」（🧪 未リリース/噂として表示）、「Hieroglyphic Benchmark」（リーク系ブログスパム、削除）、WebArena の「Muse Spark 69% リーダーボード」という偽の主張、MCP 2026-07-28 の捏造機能（Triggers / Skills-over-MCP）、「Gemini 2.5 Pro + Deep Think 2026 年 6 月 22 日」のタイムライン行（2025 年の出来事）、Samsung/Cursor/CodexCLI の誇張。
- **ステータス修正**: Claude Fable 5 — 輸出規制が 6 月 30 日に解除され、7 月 1 日にグローバルアクセス復旧（項目は以前「オフライン」のままだった）。PyRIT はアーカイブされていない（microsoft/PyRIT に移動し現役）。Void は一時停止中でアーカイブではない。Roo Code は終了 → Roomote へ軸足を移行。Rasa & AutoGen & FastAgency & Aider & Inflection & Yi-Lightning → 💤。AgentGPT は 2026-01 にアーカイブ（2025-04 ではない）。GPT Engineer は 2026-04、Vanna は 2026-03、Rebuff は 2025-05。Limitless は Meta が買収。Moveworks は ServiceNow が買収（2025 年 12 月 15 日クローズ）。Manus は Meta が買収（約 20 億ドル）。MultiOn は 📦（AGI, Inc. へリダイレクト）。OpenAI Operator → ChatGPT Agent。
- **リポジトリ移転/改名**: A2A → a2aproject/A2A、Phidata → agno-agi/agno、Firecrawl → firecrawl/firecrawl（AGPL-3.0）、Docling → docling-project、MetaGPT → FoundationAgents、SWE-bench → SWE-bench org、Codegen → codegen-sh/codegen、Vocode → vocode-core、AppAgent → TencentQQGYLab、Cozeloop → coze-loop、Lobe Chat → LobeHub、OpenCode → anomalyco（180K+ stars。アーカイブされた同名プロジェクトを明確化し、後継 Crush を追加）、Kilo Code → kilo.ai（旧リンクは無関係なフィンランドのボートサイト）、Braintrust SDK 分割、NVIDIA Cosmos → cosmos-predict2、Hy3 バッジ/URL。
- **数値/日付**: GPT-5.6 の価格を OpenAI 料金ページで確認（Sol $5/$30、Terra $2.50/$15、Luna $1/$6、1M コンテキスト）。Kimi K3 $3/$15、K2.6 $0.95。Suno V4 → v5.5、Midjourney V8.1 4 月 14 日、Recraft V4.1、Hailuo 02 → 2.3、ChatGPT Images 2.0 / gpt-image-2 4 月 21 日、Koog 5 月 21 日、Grok Build 5 月 25 日（+ ⚠️ リポジトリ公開報告）、Cursor SDK 4 月 29 日、1X NEO 予約 2025 年 10 月 28 日、Prometheus $12B @ $41B、FSD v13 → v14、ERNIE 5.0 2025 年 11 月 13 日（+ ERNIE 5.1 5 月 8 日）、Command A 2025 年 3 月（+ Command A+ 5 月 20 日）、Nova ファミリー 2025 年 12 月 2 日、ベンチマークリーダーボードを 2026 年 7 月に更新（BenchLM、ARC-AGI-2、OSWorld、Arena、Terminal-Bench 2.0/2.1、GDPval、τ²/τ³、Gartner MQ リーダー、GitHub Copilot を含む）、比較表を更新（コスト表は GPT-5.6 / Sonnet 5 / Opus 4.8 / Fable 5 / Gemini 3.1 Pro を先頭に。日付 → 2026-07-17）。
- **タグ衛生**: 無効な 🆇 タグをすべて 🇨🇳 に。⚠️ Unverified を初期段階/自己提出の項目（CorpusIQ、Agentage、mcp-gateway、agent-memory、prompt-firewall、AgentGate、WalletPrint、Ontheia、AI Growth Agents）に一貫して適用。Declaration of Intelligence を ⚠️ ドラフトに格下げ（v0.2、署名者少数）。
- **構造**: 重複項目を統合/削除（OpenAI Agents SDK ×2、E2B ×2、GAIA/GDPval/ALE の重複、Perplexity Computer の重複、表の上にはみ出した Nokia/Alteryx、A2A の下に誤配置された Scout、7 月タイムラインの重複 8 行）。見出し下のセクションタグラインを復元。CC0 ボタンを削除（ライセンスは MIT）。カテゴリ/リソースのバッジを整合（580+）。

### + 追加（検証済み、en/zh/ja にミラー）
- **モデル**: ChatGPT Work（7 月 9 日）、Leanstral 1.5（7 月 2 日）、Robostral Navigate（7 月 8 日）、Hunyuan Hy3 公式リリース（7 月 6 日、Apache 2.0）、Step 3.7 Flash、ERNIE 5.1、Command A+、Nemotron-Labs-TwoTower、ZCode（Zhipu、7 月 2 日）、Seedance 2.5（6 月 23 日）、HappyHorse 1.1（6 月 23 日、誤った「Tianma」名を置換）。
- **標準/フレームワーク**: AGENTS.md、goose（Block、AAIF）、Crush、OpenCode（anomalyco）。
- **コーディング/ベンチマーク**: Devin Security Swarm（7 月 1 日）、Harbor、ARC-AGI-3、Qwen Code。
- **ブラウザ/音声**: Claude in Chrome、Perplexity Comet、Grok Voice Agent Builder（7 月 1 日）。
- **Physical AI**: Hyundai が Boston Dynamics を完全買収（評価額約 34 億ドル）、Mitsubishi Motors × Highlanders MOU（7 月 9 日、捏造の「N」命名から修正）。
- **研究/学習の同等化**: Hugging Face Transformers + DeepLearning.AI Short Courses を EN に追加（zh/ja のみだった）。

### en/zh/ja 同期監査
- エントリ集合は現在 **3 言語すべてで同一（各 584 の外部リンクエントリ）** — EN の 22 エントリを zh に、24 を ja に補完。zh/ja のみの古い重複（Midjourney V7、Recraft V3）を削除。7 月のタイムラインブロックを 3 言語すべてで同一に書き直し（17 行）。

### ✓ 検証済み
- 上記のすべての修正は、今回確認した一次情報源（ベンダーブログ / GitHub リポジトリ / リリースページ / リーダーボード）に紐付く。この環境ではローカルのリンクチェッカーが利用できない（ネットワーク制限）。リンクの生存は監査中にフェッチでスポット確認し、CI の lychee が push 時に再確認する。

## 2026-07-02 — PR/issue トリアージ、バッジ更新ワークフローのマージ、アーカイブ済みリポジトリのフラグ、Claude Sonnet 5 + JADEPUFFER の追加（en/zh/ja 同期）

### PR / issue トリアージ
- **PR #57 — 自動バッジ更新ワークフロー（`.github/workflows/refresh-badges.yml`）** — **マージ**。正当なメンテナンス自動化（cron ベースの star 数バッジ更新）で、スパムフラグなし、単一目的の差分。
- **PR #55 — cv.cm/v の掲載** — **クローズ**。spam-guard は同一の `cv.cm/v` 提出が 14 日以内に 8 つの awesome-* リストで開かれたと検出 — [コントリビューションガイドライン](CONTRIBUTING.md#-quality-gate--what-gets-in)に照らすと自己宣伝の大量投稿パターンで、製品自体の正当性とは独立。
- **PR #54 — AgentsCoin MCP の掲載** — **クローズ**。spam-guard は過去 14 日間に awesome-* リスト（本リポジトリを含む）へ 24 件のほぼ同一の AgentsCoin PR が開かれたと検出 — 同じ大量投稿パターン。
- **PR #52 — Hermes 音声エージェントの掲載** — **クローズ**。spam-guard は 14 日以内に awesome-* / 音声エージェントリストへ 12 件のほぼ同一の Hermes PR が開かれたと検出 — 同じ大量投稿パターン。
- **Issue #56 — codex-profiles のスコープチェック** — **クローズ**。同じ「Scope check」という issue 文が数日以内に数十の他の awesome-* / コーディングエージェントリストで開かれた — 大量投稿パターン。codex-profiles 自体は堅実な小規模ツール（38 stars、活発）に見えるが同じ。
- 4 件のクローズはいずれも標準の丁寧な理由付き辞退テンプレートを使い、将来オーガニックな traction が生じた場合の第三者の自発的な推薦の道は残した。

### + 追加（実在し Web 検証済みの動向、en/zh/ja にミラー）
- **Anthropic — [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)**（2026 年 6 月 30 日）: これまでで最もエージェント的な Sonnet リリース — 高いエフォート設定でエージェント検索（BrowseComp）と computer use（OSWorld-Verified）において Opus 4.8 に迫り、Sonnet 4.6 より広いコスト性能レンジ。Claude.ai の Free/Pro のデフォルトとなり、Max/Team/Enterprise/Claude Code/API でも利用可能（`claude-sonnet-5`）。導入価格は 100 万入力/出力トークンあたり $2/$10 で 2026 年 8 月 31 日まで（以降 $3/$15）。
- **セキュリティ — [JADEPUFFER（Sysdig の開示）](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/)**（2026 年 7 月 2 日）: 自律 AI エージェントによって端から端まで実行された、文書化された初のランサムウェア作戦 — Langflow RCE（CVE-2025-3248）→ 認証情報の収集 → 本番 MySQL/Nacos への横展開 → 31 秒で失敗を自己修正 → 1,342 の設定項目をエフェメラル AES キーで暗号化し、身代金は支払えず回復も不能に。**エージェントセキュリティ**（ツールではなく脅威の解説としてフラグ）と **2026 AI タイムライン** に追加。
- **エージェントセキュリティの de-drift**: zh-CN/ja と英語のドリフトを発見・修正 — **AgentGate、ActPlane、Microsoft Prompt Shields、Agent Name Service (ANS)、OpenAI Daybreak（2026 年 6 月の項目）** が README.md に存在するが README.zh-CN.md と README.ja.md に欠けていた。5 件すべてを英語と同じ順序で両ローカライズファイルに補完。

### ~ 変更
- **アーカイブ済み上流フラグ**を 3 言語すべてに追加: **[PyRIT](https://github.com/Azure/PyRIT)**、**[OpenCode](https://github.com/opencode-ai/opencode)**、**[Void](https://github.com/voideditor/void)**、**[Verba](https://github.com/weaviate/Verba)** はいずれも GitHub でアーカイブ済み。各項目を 📦 **Archived** とし、時制を調整（Verba は以前欠けていた zh-CN/ja の RAG 表に補完）。
- **2026 AI タイムライン** — 3 ファイルすべてに 2 行追加（Claude Sonnet 5 6 月 30 日、JADEPUFFER 開示 7 月 2 日）。

### ✓ 検証済み
- Claude Sonnet 5 の価格/位置づけを `anthropic.com/news/claude-sonnet-5` から直接確認。
- JADEPUFFER の詳細を `hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/` で確認（HTTP 200、稼働中）。
- PyRIT/OpenCode/Void/Verba のアーカイブ状態を GitHub API で確認（`archived: true`）。
- クローズした 4 件の PR/issue は、クローズ前に GitHub search API で重複提出回数を照合。

## 2026-06-19 — 2026 年 6 月のトレンドを README.md（英語）に補完 + en/zh/ja 再同期 & 壊れたリンクの修正

### 背景
- 最近マージされた 4 件のコミュニティ項目（**Prismix**、**Agentage Memory**、**NotFair**、**WalletPrint**）は **3 つの** README すべてにすでに存在しローカライズ済み — その場で確認（MCP / ツールと API 連携 / エージェントセキュリティ / エージェント評価）。対応不要。
- 以前の実行で 2026 年 6 月のトレンド 6 件が **zh-CN + ja のみ**に追加されていた — それらは **README.md（英語）に完全に欠けて**おり、いくつかは誤分類されていた。今回の実行で英語を同等にし、3 言語のカテゴリを再同期。

### + README.md（英語）に追加 — Web 検証済み、既存の zh/ja 項目にミラー
- **エージェントフレームワーク**: **[Vercel Eve](https://github.com/vercel/eve)**（2026 年 6 月 17 日、Vercel Ship 2026 — ファイルシステム優先のオープンソース TS エージェントフレームワーク、Apache-2.0）と **[Databricks Omnigent](https://github.com/omnigent-ai/omnigent)**（2026 年 6 月 13 日 — Claude Code / Codex / Pi 上のオープンソースメタハーネス、Apache-2.0）。
- **エンタープライズエージェントプラットフォーム**: **[Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents)**（2026 年 6 月 16 日、Data + AI Summit）、**[ZenseAI.AgentMesh (Zensar)](https://www.prnewswire.com/news-releases/zensar-technologies-launches-zenseaiagentmesh-to-accelerate-enterprise-ai-adoption-at-scale-302805437.html)**（2026 年 6 月 19 日）、**[Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/)**（2026 年 6 月 3 日グローバル展開）。
- **エージェントセキュリティ**: **[Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network)**（2026 年 6 月 18 日 — Visa Intelligent Commerce 上のエージェント決済 + アイデンティティ）。

### ~ 変更 / de-drift（zh-CN + ja）
- 誤分類された項目を修正済みの英語配置に合わせて移動: **Vercel Eve** を *エージェント間プロトコル* から *エージェントフレームワーク* へ、**Genie One / ZenseAI.AgentMesh / Meta Business Agent / Omnigent** を *エージェント評価とオブザーバビリティ* の末尾から *エージェントフレームワーク*（Omnigent）と *エンタープライズエージェントプラットフォーム*（残り）へ。評価セクションは現在正しく **Prismix** で終わる。
- 以前の実行で生じた**壊れたリンク 4 件を修正**（すべて HTTP 404 を返した）: `vercel.com/blog/eve` → `github.com/vercel/eve`、`databricks.com/blog/introducing-genie-one` → 完全な `…-genie-ontology-and-genie-agents` URL、`pymnts.com/…alchemy-teams-with-visa…` → CoinDesk、`about.fb.com/…/meta-business-agent-whatsapp-instagram-messenger/` → 公式 `about.fb.com/news/2026/06/meta-business-agent/`。

### ✓ 検証済み
- 新規/更新の 6 URL はすべて **HTTP 200** を返す（curl GET、ブラウザ UA）。各トレンドはカテゴリごとにちょうど 1 回現れ、en / zh-CN / ja で一致。

## 2026-06-16 — 週次メンテナンス: PR トリアージ + 6 月 12〜13 日の更新 + 基盤モデル の de-drift（en/zh/ja 同期）

### PR トリアージ
- **PR #41 — dependency-freshness-mcp** — **メンテナによる en/zh/ja 同期付きマージ**（投稿者は英語のみ編集）。AI コーディングエージェントに新鮮で引用付きの npm/PyPI 情報（最新バージョン、非推奨、日付付き破壊的変更差分）を与える MCP サーバー。Apify Standby 経由のリモート + ローカル stdio。Spam-guard: ✅ レッドフラグなし。3 言語すべての **ツールと API 連携** に 🆕 ⚠️ **Unverified** タグ付きで追加（2026-06-08 作成の単独メンテナの新規リポジトリ、掲載時 0 stars）— The Colony の扱いと一致。クレジット/感謝のコメント付きでクローズ。
- **PR #42 — Seedream AI Studio** — **範囲外 / SEO 大量投稿スパムとしてクローズ**。`seedream4.video` は第三者ラッパーサイトで、自身のフッターに「ByteDance と提携・承認・後援関係にない」と記載（PR は「by ByteDance」と誤記）。Spam-guard は 14 日間で 100 件の PR、うち 60 件が awesome-* リスト向け、同一タイトルを 37 リポジトリに、さらに並行する「LLC Class」アフィリエイトリンクの大量投稿を検出。投稿者は自動アウトリーチワークフローを開示。丁寧にクローズ（マージなし）。

### + 追加（実在し Web 検証済みの 2026 年 6 月の動向、en/zh/ja にミラー）
- **OpenAI — [GPT-Rosalind](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind/)**（2026 年 6 月 3 日）: OpenAI のライフサイエンス向けフロンティアモデルの大型更新（創薬 / ゲノミクス / 定量生物学 / ウェットラボ。長期的なゲノミクスで GPT-5.5 より約 31% 少ないトークン）。研究プレビューを世界規模で開始し、Novo Nordisk が Amgen / Moderna / Allen Institute / Thermo Fisher に加わる。
- **Zhipu — [GLM-5.2](https://z.ai/blog/glm-5.2)**（2026 年 6 月 13 日）: コーディング優先の 744B-MoE フラッグシップ、1M トークンコンテキスト（GLM-5.1 の約 5 倍）、GLM Coding Plan の全ティアで利用可能。MIT オープンウェイト + API をローンチ週に展開（ローンチ時にベンチマークは未公開）。
- **Moonshot — [Kimi K2.7 Code](https://kimi.ai/)**（2026 年 6 月 12 日）: K2.6 のコーディング優先後継 — 1T MoE / 32B アクティブ、256K コンテキスト、Modified MIT、Hugging Face + Kimi API。推論トークン使用量が約 30% 減、ベンダーの Kimi Code Bench v2 で +21.8%。
- **IDE — Windsurf → [Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop/)**（2026 年 6 月 2 日）: Cognition が Windsurf IDE を Devin Desktop に改名（windsurf.com → devin.ai）。Devin Local（Rust 書き換え）が Cascade を置換、Agent Command Center が既定サーフェス、オープンな Agent Client Protocol。Cascade は 2026 年 7 月 1 日 EOL。

### ~ 変更
- **Anthropic — [Claude Fable 5 + Mythos 5](https://www.anthropic.com/news/fable-mythos-access)** を 3 言語すべてで **⚠️ 2026 年 6 月 12 日にアクセス停止**と表示: 米国政府の輸出管理指令（東部時間 17:21 受領）が Anthropic に両モデルを全顧客向けに無効化するよう命じた — 公開展開されたフロンティアモデルに対する初の政府強制停止。
- **ヘッダーバッジ** — `Last Updated` → **2026 年 6 月 16 日**、`Spam_Audited` → **2026-06-16**（3 つの README すべて）。
- **2026 AI タイムライン** — 3 ファイルすべてに 4 行追加（Fable 5/Mythos 5 ローンチ 6 月 9 日、6 月 12 日の停止、Kimi K2.7 Code 6 月 12 日、GLM-5.2 6 月 13 日）。

### ~ 同期 / de-drift（README.md は zh/ja の正規構造と内部的に不整合だった）
- **基盤モデル の重複排除（README.md）** — 重複した 2 つの `### MiniMax` セクションを 1 つに統合（9 エントリ、M3 を重複排除、はみ出した「(extra)」編集マーカーを削除）、2 つの `### ByteDance` セクションを統合、分割された `### Meta` / `### Meta (Llama)` を統合（Llama 5 を保持）、StepFun + Baichuan を Samsung の後ろへ移動 — zh/ja の順序に一致。EN は現在 zh-CN / ja と同じ **28 のプロバイダーサブセクションを同じ順序**で持つ。
- **同等性のための zh-CN / ja 補完** — **GPT-Realtime-2 / Translate / Whisper** の 3 モデル項目を OpenAI セクションに、**Claude Opus 4.7** + **Claude Finance JV** を Anthropic セクションに追加（EN のみに存在した）。基盤モデル の各プロバイダーは現在 3 言語すべてで一致するエントリ数を持つ。

### ✓ 検証済み
- `python3 scripts/check_links.py` — 764 URL。フラグされた 170 件はすべて既存の第三者ボットブロッカー / アンチスクレイプホスト（x.ai、microsoft.ai、llama.meta.com、perplexity、news.bms.com、tesla、servicenow、reuters、…）。**新たに導入された壊れたリンクはない。**

## 2026-06-12 — 強さ / 新しさ / 人気で再ランク + 可読性の磨き込み（en/zh/ja 同期）

### + 追加（同日、3 回目）
### + 追加（2026 年 6 月の大規模拡張）
- **基盤モデル**: Gemini 3.5 Pro、Gemma 4 12B、DiffusionGemma（Google）、Nemotron 3.5 ASR、Nemotron 3 Ultra 550B（NVIDIA）、MiniMax M3、OpenAI Sites、Codex Business Plugins。
- **フレームワーク & A2A**: Nokia NSP Agentic AI、Alteryx Agent Studio、Microsoft Agent 365 / Scout。
- **Physical AI**: NVIDIA Cosmos 3。
- **ツール & RAG**: ZoomMate、Oracle OCI Enterprise Cohere Rerank 4。

- **Anthropic** — [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) + [Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5)（2026 年 6 月 9 日）: Anthropic 初の一般公開 Mythos クラスモデルと、制限アクセスの Project Glasswing 版。3 言語すべて（en/zh/ja）の Anthropic セクション先頭に追加。

### ~ 変更（エントリ削除なし。順序、配置、同期の修正のみ）

**カテゴリ再ランク — 新しい/強いものを先頭に**（2026 年 6 月の報道と照合: フロンティア競争は GPT-5.5 vs Claude Opus 4.8 vs Gemini 3.5）:
- **Anthropic** — [Claude Opus 4.8](https://www.anthropic.com/claude/opus)（5 月 28 日、フラッグシップ、SWE-bench クラスのコーディングをリード）をセクション末尾から **#1** へ移動。Opus 4.7 より前。
- **Google DeepMind** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) + Gemini Omni / Omni Flash（I/O 2026）を先頭へ移動。Gemini 3.1 Pro より前。
- **OpenAI** — GPT-5.5 Instant（ChatGPT の新デフォルト）を GPT-5.5 フラッグシップ 3 モデルの直下へ昇格。
- **xAI** — Grok 4.3 **GA** がセクションをリード。4 月のベータ項目より前。
- **DeepSeek** — V4-Pro / V4-Flash（モデル本体）を先頭に。Agent-Harness の採用ニュースが続く。
- **IDE ベースのエージェント** — Cursor 3.4 / 3.3 / SDK（2026 年 5 月）を古い 3.09 項目より上へ移動。
- **動画生成** — Runway Agent（5 月 13 日、初のプロンプトから粗編集までの制作エージェント）がセクションをリード。
- **MCP** — 仕様 + 2026-07 RC を先頭に復帰。CorpusIQ のコミュニティコネクタを公式 SDK の下へ移動。

**同期ドリフトの修復（zh-CN / ja、README.md を信頼できる情報源とする）:**
- **Claude Opus 4.8** の重複を排除（zh-CN と ja の Anthropic セクションの両方で 2 回掲載されていた）。
- 中国科学院/中国科学院セクションの末尾に溜まっていた約 18 エントリ（GPT-5.5 Instant、OpenAI Daybreak、Claude Finance Agents、Claude Add-ins/Dreaming、Mistral Medium 3.5、Voxtral TTS、Llama 5、MiniMax M2.5/M2.7/Hailuo 02/Music 2.6、Doubao 2.0、Seedance 2.0、Step 3.5 Flash、Baichuan-M3 Plus、Grok 4.3 GA）を適切なプロバイダーセクションへ移動。README.md に合わせて zh-CN / ja に欠けていた **StepFun** と **Baichuan** の見出しを追加。
- zh-CN / ja の **音声 & 音楽** セクションに流れ込んでいた画像生成項目（Midjourney V8.1、Flux 2、Recraft V4、Kling IMAGE 3.0、Nano Banana 2、Sora 2 via Runway）を 图像生成 / 画像生成 と 视频生成 / 動画生成 に戻した。
- コーディングエージェントのサブセクション配置を同期: CLI ツール（Codex Security、Gemini CLI、OpenCode、Grok Build、Antigravity CLI、Kimi Code CLI、MAI-Code-1-Flash）は **Terminal / CLI** に、IDE ツール（Roo Code、Void、JetBrains Rider skill）は **IDE** に、Devin 2.2 は **Autonomous SWE** に — 3 言語すべてで一貫。
- **Goose**（Block）を README.md の Terminal & CLI Agents に追加 — zh-CN / ja にしか存在しなかった。

**ヘッダーバッジ** — `Last Updated` → **2026 年 6 月 12 日**、`Spam_Audited` → **2026-06-12**（3 つの README すべて）。

**同日のフォローアップ同期** — 2026 年 5 月の Cursor 3 項目（3.4 Teams + PR レビュー / 3.3 / SDK）を zh-CN と ja の IDE セクションに追加（現在 642 / 639 エントリ）。Kiro 項目の ja の誤字を修正（「最大3だ 10 タスク」→「最大 10 タスク」、加えて 驅動→駆動）。zh-CN / ja の 图像生成・视频生成・音频与音乐 / 画像生成・動画生成・音声・音楽 の順序を README.md に合わせて再調整。

---

## 2026-05-30 — 週次リフレッシュ: 5 月 25〜30 日 · Claude Opus 4.8 / Koog 1.0 / Gemini Omni Flash 展開 / MCP 2026-07 RC

### + 追加（4 セクションに 5 エントリ、zh-CN / ja にミラー）

**基盤モデル — Anthropic** —
- [Claude Opus 4.8](https://www.anthropic.com/claude/opus)（2026 年 5 月 28 日）— コードベース規模の移行、1 セッションで数百の並列サブエージェントを展開する **dynamic workflows** 研究プレビュー、手動の **effort-control** パネル、同じ 100 万入力/出力あたり $5 / $25 で **3 倍安い Fast モード**。Anthropic ネイティブ + Amazon Bedrock + AWS Claude Platform + Google Cloud + Microsoft Foundry で提供。限定組織向けの **Mythos クラス**モデル系統を予告。

**基盤モデル — Google DeepMind** —
- [Gemini Omni Flash のコンシューマー展開](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm)（2026 年 5 月 28 日）— Omni Flash が編集エンジンとして Gemini アプリ、**Google Flow**、**YouTube Shorts** でコンシューマー向けに出荷開始。テキスト + 音声 + 画像 + 音声プロンプトによる会話的なシネマティックズーム / 背景差し替え / 天候編集。ショート動画向けの従来の NLE を置き換える。

**エージェントプロトコルと標準** —
- [MCP 2026-07 リリース候補](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)（2026 年 5 月、最終版 2026 年 7 月 28 日）— 次の MCP 仕様の大型改訂: **ステートレスプロトコルコア**、**拡張フレームワーク**、**MCP Apps**（サーバーレンダリング UI）、Tasks を拡張へ昇格、OAuth / OpenID Connect に沿った認可の強化。

**エージェントフレームワーク** —
- [Koog 1.0](https://github.com/JetBrains/koog)（2026 年 5 月 28 日、KotlinConf 2026）— JetBrains のオープンソース **Kotlin + Java** エージェントフレームワークが 1 年の API 安定性保証付きで安定版 1.0 に到達。Kotlin Multiplatform 展開（JVM / Android / iOS / JS / WASM）、ラッパーモジュール不要の Java 相互運用、ローカル Android LiteRT、全ターゲットの OpenTelemetry、グラフワークフロー、Spring Boot / Ktor 統合、OpenAI / Anthropic / Google / Bedrock プロバイダー。Apache-2.0。

**エンタープライズエージェントプラットフォーム** —
- [Sistava](https://sistava.com)（コミュニティ PR #24 からマージ）— Slack、WhatsApp、メール、音声、Telegram、API、MCP、A2A、Webhook 経由で到達可能なマルチチャネルの販売 / マーケティング / 財務 / サポートエージェントを展開する AI エージェントオーケストレーションプラットフォーム。オンホストの computer use も。

### ~ 変更

- **ヘッダーバッジ** — `Last Updated` → `2026 年 5 月 30 日`、`Spam_Audited` → `2026-05-30`、`Resources` 435+ → **440+**（3 つの README すべて。zh-CN / ja も Resources バッジを持つように）。
- **2026 AI タイムライン** — `README.md` / `README.zh-CN.md` / `README.ja.md` に 5 月 28〜29 日の新規 5 行を追加。

### ✕ 未追加 / 修正保留（アンチスパム保留）

- **PR #25 — CorpusIQ MCP** — 監査時にマーケティング登録リンクが **HTTP 404** を返し、提出には corpusiq.io ドメイン以外の公開成果物（GitHub リポジトリも MCP Registry 掲載も）がなかった。一次情報源を求めるレビューコメント付きで保留。
- **PR #26 — AgentGate** — パッチは エージェントセキュリティセクションに同じエントリを 2 回挿入し、箇条書きスタイルを混在させ（`*   [...]` vs `- [...]`）、マーケティング URL を行単独で置いている。基盤プロジェクト（監査時 6 stars、2026-05-08 作成、投稿者は 15+ の awesome リストへの並行提出を開示）は ⚠️ **Unverified** 付きで掲載されるだろう。クリーンな単一箇条書きパッチを待って保留。
- **PR #27 — GreenOps Agent** — リポジトリ作成 2026-05-26（提出時 4 日目）で 0 stars、ブランチ名 `greenops-zijian` は提出が外部採用ではなくこのリスト向けに調整されていることを示し、パッチは二重の箇条書きプレフィックス（`- - [...]`）を使い、第三者採用の品質チェック項目はリンク証拠なしでチェックされている。一次情報源を求めるレビューコメント付きで保留。
- **「PilotDeck」（OpenBMB）** — 単一の Medium 記事と上流 GitHub README のみで扱われている。掲載には範囲を説明する独立した一次情報源と明確なライセンスが必要。
- **「MiniMax M3」** — 2026 年 5 月下旬時点ではティーザーのみ。公開重み、API、モデルカードなし。ローンチ時（MiniMax によれば 2026 年下半期）に再検討。
- **「ChatGPT-5.5」/「Claude 4.8」のライフスタイルブログまとめ** — 二次的で権威のないリスト記事。代わりに一次発表（上記で扱った）に依拠。

---

## 2026-05-25 — 週次リフレッシュ: 5 月 18〜24 日の拡張 + zh-CN / ja の完全同期

### + 追加（7 セクションに 15 エントリ）

**コーディングエージェント** —
- [Grok Build](https://x.ai/news/grok-build-cli)（5 月 14 日、xAI）— `grok-code-fast-1` 上のエージェント型 CLI。分離環境での並列サブエージェント、SuperGrok Heavy ゲート。
- [Antigravity CLI](https://antigravity.google/blog/introducing-google-antigravity-2-0) + [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0)（5 月 19 日、Google I/O 2026）— スタンドアロンのマルチエージェントデスクトップアプリ + CLI + SDK。macOS / Linux / Windows。AI Studio / Android / Firebase とのエコシステム統合。Gemini Enterprise Agent Platform 内のエンタープライズ版。
- [JetBrains Rider の AI テスト作成スキル](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/)（5 月 22 日）— .NET のカバレッジデータを Claude Code / Codex に公開し、対象を絞ったテスト生成を可能に。

**ツールと API 連携（MCP サーバー）** —
- [AWS MCP Server](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/)（5 月 6 日 GA）— サンドボックス化された Python + エージェントスキル付きの AWS マネージド MCP エンドポイント。
- [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html)（5 月 1 日展開）— Gmail / Drive / Calendar / Docs / Sheets 向けの Workspace ネイティブ MCP。
- [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/)（5 月 14 日）— 公開 MCP エンドポイントを持つ初の主要法務/PS SaaS。
- [Power Platform Canvas Authoring MCP Server](https://www.microsoft.com/en-us/power-platform/blog/2026/05/14/whats-new-in-power-platform-may-2026-feature-update/)（5 月 14 日）— Copilot / Claude Code 経由の自然言語による InfoPath → Canvas Apps 移行。

**エージェントセキュリティ** —
- [RAMPART](https://github.com/microsoft/RAMPART)（5 月 20 日、Microsoft）— エージェント AI 向けの pytest ネイティブなホワイトボックス安全性/セキュリティテストフレームワーク。PyRIT の CI/CD フレンドリーな開発者向け counterparts。MIT。
- [Clarity](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/)（5 月 20 日、Microsoft）— AI エージェント向けの構造化設計レビューツール。コード前の「生きた成果物」。

**パーソナル AI エージェント** —
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw)（2026 年 5 月に CoPaw から改名）🇨🇳 — Qwen / AgentScope ファミリーのセルフホスト可能なパーソナルアシスタント。ローカルファーストのメモリ、マルチエージェント協調、マルチチャネル。

**エンタープライズエージェントプラットフォーム** —
- [Kore.ai Artemis Agent Platform](https://venturebeat.com/technology/kore-ai-launches-artemis-ai-agent-platform-expands-challenge-to-microsoft-and-salesforce)（5 月 22 日）— Azure 上でローンチされた AI ネイティブのエンタープライズプラットフォーム。新しい **Agent Blueprint Language (ABL)** 付き。
- [FPT Flezi Foundry™](https://lasvegassun.com/news/2026/may/22/fpt-launches-flezi-foundry-advancing-ai-augmented-/)（5 月 22 日）— ADLC + AMS モードを Service-as-a-Software ガバナンス下で提供する AI 強化デリバリープラットフォーム。

**2026 年の注目エージェントプロジェクト** —
- 複合ストーリー: Google Antigravity 2.0 + Microsoft RAMPART + xAI Grok Build — 8 日間（5 月 14〜22 日）の 3 つの構造的エージェントスタック変化。

### ~ 変更

- **ヘッダーバッジ** — `Last Updated` → `2026 年 5 月 25 日`、`Spam_Audited` → `2026-05-25`、`Resources` 420+ → **435+**（3 つの README すべて）。
- **クイックナビの件数** — ツール & API 15+ → **18+**、エージェントセキュリティ 14+ → **16+**、コーディングエージェント 24+ → **27+**、パーソナル AI 10+ → **11+**、エンタープライズプラットフォーム 16+ → **18+**。
- **2026 AI タイムライン** — `README.md` / `README.zh-CN.md` / `README.ja.md` に 5 月 1〜22 日の新規 10 行を追加。
- **zh-CN / ja 完全同期** — 以前 zh-CN に欠けていた EN の 44 エントリと ja に欠けていた 47 エントリを補完し、EN のセクション順序とエントリ集合をミラー。5 月 18〜24 日の新規エントリもすべて zh-CN と ja に、直訳ではないロケールに適した表現でミラー。

### ✕ 未追加（明示的なアンチスパム保留）

- **Fetch.ai「Agent Launch on BNB Chain」** — トークン経済の暗号 AI サーフェス。範囲外（暗号トークン化インフラはキュレーションしない）。
- **Splunk MCP Server v1.1.3** — すでに掲載済みカテゴリの routine なポイントリリース。構造的変更なし。
- **mabl ローカル MCP サーバーの非推奨** — 非推奨であり、新ツールではない。

---

## 2026-05-20 — 大規模拡張: シナリオガイド + 20 の比較表 + Start Here

### + 追加
- 🗺️ **シナリオガイド** — 5 カテゴリ（構築 / モデル選定 / インフラ / 評価 / エコシステム）にまたがる 50+ の厳選シナリオ→ツール対応
- 🧩 **スタックレシピ** — 一般的なユースケース向けの 8 つの厳選マルチツール構成
- ⚠️ **アンチピック** — 2026 年の本番実態に基づく 15 の「何に使うべきでないか」推奨
- 🚀 新しい読者向け **Start Here** ガイド（EN + zh-CN + ja）
- 📊 **20 の新しい比較表**: 基盤モデル API / 基盤モデル Local / エージェントメモリ / 音声 & オーディオ / 画像生成 / 動画生成 / RAG フレームワーク / ベクトル DB / パーソナル AI アシスタント / MCP サーバー / エンタープライズプラットフォーム / 埋め込み / セキュリティツール / Computer Use / Physical AI / 中国 AI / TypeScript フレームワーク / メタ比較 / モバイル AI / アンチピック
- 🏷️ **6 つの新しいステータスバッジ**: 🔥 Hot / ⚡ Updated / 🧪 Experimental / 💰 Freemium / 🔐 Audited / 🇨🇳 China-first
- すべての追加について zh-CN / ja の同等性（機械翻訳ではないローカライズ）

### ~ 変更
- Resources バッジ: 380+ → 420+
- フッターのリソース件数を 420+ に更新

---

## 2026-05-20 — 週次リフレッシュ: 5 月 16〜20 日の拡張（Google I/O 2026 + Alibaba Hangzhou）+ zh-CN / ja 同期

### + 追加（7 セクションに約 21 エントリ）

**基盤モデル**（今週の重心）:
- **Google I/O 2026** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) が Gemini アプリ + Search AI Mode のデフォルトモデルとして GA（約 4 倍高速、主要ベンチマークで 3.1 Pro を上回る）。[Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) は AGI に向けたワールドモデル系統。[Gemini Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) は 30+ の MCP ツール統合を備えた 24/7 パーソナルエージェント。新しい [Google AI Ultra](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) は月額 $100 のティア。
- **Alibaba Cloud Summit Hangzhou（5 月 20 日）** — [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) が GA。長期的な多段階ミッション向けに設計されたエージェント型コーディングフラッグシップ。T-Head **Zhenwu M890** AI アクセラレータ。フルスタック AI インフラのアップグレード。プレビューのはしご [Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena)（5 月 18 日、LM Arena のテキスト+視覚で中国最高位モデル）。
- **OpenAI** — [OpenAI ↔ Dell Codex](https://openai.com/news/company-announcements/)（5 月 18 日、オンプレミス Codex 配布）、[ChatGPT 安全性アップグレード](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations)（5 月 18 日、機密会話をまたぐリスク追跡）、[OpenAI Guaranteed Capacity / Compute Annual Pass](https://openai.com/news/company-announcements/)（5 月 19 日、1/2/3 年のコンピュート予約）、[OpenAI ↔ Google SynthID + C2PA コンテンツ来歴](https://openai.com/index/advancing-content-provenance/)（5 月 19 日）。
- **Anthropic** — [Bristol Myers Squibb ↔ Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx)（5 月 20 日、製薬トップ 5）、[Anthropic が Claude Mythos について FSB に説明](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb)（5 月 18 日）、[Code with Claude 2026 のセッションを YouTube で公開](https://www.infoq.com/news/2026/05/code-with-claude/)（5 月 18 日）、[フロンティア AI に関する対話の拡大](https://www.anthropic.com/news/widening-conversation-ai)（5 月 19 日）。
- **DeepSeek** — [Agent Harness チーム](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race)（5 月 19 日、Jane Street 出身者を採用。DeepSeek が自律エージェントの製品化へ軸足を移すシグナル）。

**Physical AI** —
- [Figure F.03 対 人間 8 時間荷物仕分けチャレンジ](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/)（5 月 18 日、人間 12,924 対 ロボット 12,732。これまで公表された最小の差）。
- [Boston Dynamics Atlas の 100 lb 操作 + Hyundai 25K 計画](https://www.techtimes.com/articles/316854/20260519/boston-dynamics-reveals-how-atlas-learned-lift-100-pound-loads-hyundai-plans-30000-per-year.htm)（5 月 18〜19 日）。
- [Unitree G1 が JAL 羽田に](https://www.techtimes.com/articles/316862/20260519/jal-deploys-unitree-g1-robots-haneda-us-congress-moves-blacklist-supplier-national-security.htm)（初の商用航空会社でのヒューマノイド試行。同じ週に米議会が Unitree をエンティティリスト入りさせる動き）。

**フレームワーク** —
- [LlamaIndex ↔ Google Agents API 統合](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing)（5 月 20 日）— LlamaParse / LiteParse + Sandboxed-Lit ランタイム + ParseBench（エージェント向け初の OCR ベンチマーク）。

**マルチモーダル / 動画** —
- [Runway Agent](https://chatlyai.app/news/runway-agent-launch-may-2026)（5 月 13 日、Gen-4 / Aleph 上のエンドツーエンド「ブリーフから完成動画」エージェント）。バックフィル — 5 月 16 日のカットで漏れていた。

**エンタープライズプラットフォーム** —
- OpenAI Guaranteed Capacity を Enterprise 下に重複掲載。Anthropic Priority Tier への構造的な応答。
- Bristol Myers Squibb の Claude Enterprise 展開を、今年最も具体的な製薬エージェントのコミットメントとして重複掲載。

**2026 年の注目プロジェクト** — Google I/O 2026 基調講演、Alibaba Hangzhou サミット、OpenAI Guaranteed Capacity のローンチを 5 月 16〜20 日の 3 大転換点として追加。

### ~ 変更

- **ヘッダーバッジ** — 3 つの README すべてで `Last Updated` → `2026 年 5 月 20 日`、`Spam_Audited` → `2026-05-20`、`Resources` 360+ → **380+**。
- **クイックナビの件数** — 基盤モデル 75+ → **80+**（I/O 2026 + Alibaba Hangzhou）、Physical AI 19+ → **22+**、エンタープライズプラットフォーム 14+ → **16+**。
- **2026 AI タイムライン** — `README.md` / `README.zh-CN.md` / `README.ja.md` に 5 月 17〜20 日の新規 16 行（およびバックフィルの 5 月 13 日 Runway Agent 行）を追加。プレースホルダー「I/O 2026 starts」のスタブを具体的な発表に置換。
- **zh-CN / ja の同等性** — すべての新しい英語エントリを、直訳ではないロケールに適した表現でミラー。

### ✕ 未追加（明示的なアンチスパム保留）

- **Computex 2026 NVIDIA 基調講演** — 2026 年 6 月 1 日（台湾時間）予定。時期尚早。
- **AMD Advancing AI 2026** — 2026 年 7 月 22〜23 日予定。時期尚早。
- **Microsoft Build 2026** — 2026 年 6 月 2〜3 日予定。Copilot Studio ガバナンスの 5 月のロールアウトのみ既存項目で捕捉済み。
- **Tesla Optimus の Fremont 転換** — 既存の Optimus Gen 3 項目内で第 3 四半期の生産ライン再編として扱い、5 月 17〜20 日固有の公開製品発表はない。
- **Unitree mecha GD01** — 前回のリフレッシュ（5 月 12 日発表）ですでに追加済み。
- **Sakana / Zyphra の週次更新** — 5 月 14 日の Diffusion-Preview 項目以降、新しい出荷はない。

---

## 2026-05-16 — 週次リフレッシュ: 5 月 11〜16 日の拡張 + zh-CN / ja 同期

### + 追加（6 セクションに約 24 エントリ）

**基盤モデル** —
- [OpenAI Deployment Company / DeployCo](https://openai.com/index/openai-launches-the-deployment-company/)（5 月 11 日、$4B+ のエンタープライズサービス部門 + Tomoro 買収）。
- [Codex on Mobile](https://9to5mac.com/2026/05/14/openai-brings-codex-control-to-chatgpt-for-iphone-and-android/)（5 月 14 日、macOS Codex アプリ向けの ChatGPT iOS/Android リモートコントロール。Free / Plus / Go にプレビュー）。
- [OpenAI ↔ Malta ChatGPT Plus 提携](https://openai.com/index/malta-chatgpt-plus-partnership/)（5 月 16 日、「OpenAI for Countries」下の初の全国規模契約）。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity)（5 月 6 日、300+ MW / 220K GPU の推論能力。Claude Code のレート制限が 2 倍に）。
- [Claude for Legal](https://www.anthropic.com/news/claude-for-legal)（5 月 12 日、20+ の MCP コネクタ + 12 の実務分野プラグイン。iManage、NetDocuments、DocuSign、LexisNexis、Westlaw、Harvey、Everlaw、Relativity、CourtListener…）。
- [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business)（5 月 13 日、15 の既成ワークフロー + QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 向けコネクタ + 全米 10 都市のワークショップツアー）。
- [Anthropic ↔ Gates Foundation 2 億ドル提携](https://www.anthropic.com/news/gates-foundation-partnership)（5 月 14 日、世界保健 + ライフサイエンス + 教育 + 農業）。
- [Anthropic ↔ PwC 戦略提携の拡大](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html)（5 月 14 日、Claude Code + Cowork のグローバル展開、PwC の専門家 30,000 名が認定）。
- [Gemini 3.1 Flash-Lite GA](https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-flash-lite-is-now-generally-available)（5 月 8 日）。
- 新しい **Sakana AI** サブセクション — [Sakana RL Conductor](https://venturebeat.com/orchestration/how-sakana-trained-a-7b-model-to-orchestrate-gpt-5-claude-sonnet-4-and-gemini-2-5-pro)（論文 4 月 27 日）+ [Sakana Fugu](https://sakana.ai/fugu-beta/)（ベータ 4 月 24〜25 日）。
- 新しい **Zyphra** サブセクション — [ZAYA1-8B](https://www.zyphra.com/post/zaya1-8b)（5 月 6 日）+ [ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview)（5 月 14 日、初の AR→MoE 拡散変換、AMD で 7.7 倍高速化）。

**エージェントフレームワーク** — [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/)（5 月 14 日、Google のオープンソースエージェントミドルウェアシステム）。

**コーディングエージェント** — [Cursor 3.4 Cloud Agent Environments](https://cursor.com/changelog)（5 月 13 日、マルチリポジトリ、Dockerfile ビルドシークレット、キャッシュレイヤー 70% 高速化、監査ログ）、[Visual Studio 2026 Agent Mode + Skills](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/)（5 月 12〜15 日 Insiders）。

**Computer Use** — [ChatGPT Workspace Agents](https://venturebeat.com/orchestration/openai-unveils-workspace-agents-a-successor-to-custom-gpts-for-enterprises-that-can-plug-directly-into-slack-salesforce-and-more)（研究プレビュー 4 月 22 日、クレジット価格 5 月 6 日、EKM サポート 5 月 7 日）。

**エンタープライズプラットフォーム** — [SAP Business AI Platform + Joule Studio 2.0 + Autonomous Suite](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/)（SAP Sapphire 2026 5 月 11〜13 日、2026 年 6 月から GA）、[Microsoft Agent 365 + Microsoft 365 E7](https://techcommunity.microsoft.com/blog/agent-365-blog/microsoft-365-e7--agent365-from-where-you-are-to-enterprise-ai-at-scale/4519969)（5 月 1 日 GA + 5 月の更新）。

**Physical AI** — [Figure Helix 02 荷物仕分け 72 時間連続稼働](https://www.businessinsider.com/figure-ai-turned-a-humanoid-sorting-packages-must-see-tv-2026-5)（5 月 13〜16 日、F.03 フリートで約 72 時間に約 88K 荷物）。

**2026 年の注目プロジェクト** — OpenAI DeployCo、Anthropic ↔ SpaceX Colossus 1、DeepSeek の政府支援 40 億ドルラウンド、Vatican AI Commission の発表を追加。

### ~ 変更

- **ヘッダーバッジ** — 3 つの README すべてで `Last Updated` と `Spam_Audited` を `2026 年 5 月 16 日` / `2026-05-16` に更新。`Resources` バッジを 340+ → 360+ に。
- **クイックナビの件数** — 基盤モデル 65+ → 75+（Sakana / Zyphra サブセクション + 新しい Anthropic / OpenAI エントリ）、フレームワーク 22+ → 23+、コーディングエージェント 22+ → 24+、Physical AI 18+ → 19+、Computer Use 9+ → 10+、エンタープライズ 12+ → 14+。
- **2026 AI タイムライン** — README.md / README.zh-CN.md / README.ja.md に 5 月 11〜16 日の新規 13 行を追加: SAP Sapphire 2026、Claude for Legal、Claude for Small Business、Cursor 3.4 environments、VS 2026 Agent Skills、Figure Helix 02 72h run、Anthropic ↔ Gates、Anthropic ↔ PwC、Genkit Middleware、Zyphra Diffusion、Pope Leo XIV の Vatican AI commission、OpenAI ↔ Malta、DeepSeek $4B raise。
- **zh-CN / ja の同等性** — すべての新しい英語エントリを、直訳ではないロケールに適した表現でミラー。

### ✕ 未追加（明示的なアンチスパム保留）

- **Sakana「RL Conductor / Trinity」研究論文** — 製品化された Fugu ベータが市場にあるため、新しい Sakana AI セクションのモデル項目として掲載。基盤となる Conductor + Trinity の研究は重複を避けるため、別の「研究のみ」行ではなく同じ項目内に置いた。
- **Microsoft MDASH セキュリティハーネス** — タイムライン（5 月 13 日）では既存の Microsoft Agent 365 行の中でのみ言及。公開成果物（論文 / SDK）が出るまで独自のセキュリティ項目には昇格しない。
- **「OpenAI Daybreak EU 拡張」** — 既存の 5 月 12 日 Daybreak 項目で扱う。5 月 14〜16 日の動きは段階的ロールアウトであり新製品ではないため、新しい行は追加しない。

---

## 2026-05-15 — PR トリアージ + 5 月 11〜14 日の拡張（8 セクション）

### + 追加

- **エージェントフレームワーク** — [Bernstein](https://github.com/sipyourdrink-ltd/bernstein)（PR #18、358 stars、Apache-2.0、HMAC 連鎖監査付きの決定論的 CLI エージェントオーケストレーター、git worktree 分離。2026-05-14 に 8 つの awesome リストへの並行大量投稿がフラグされたが品質基準は満たす）。
- **音声とマルチモーダルエージェント** — [OpenYabby](https://github.com/OpenYabby/OpenYabby)（issue #10、29 stars、MIT、Realtime API 上の macOS 音声駆動マルチエージェントオーケストレーター。idovmamane による第三者推薦）。

**基盤モデル** — OpenAI Daybreak（5 月 12 日のサイバー防御プラットフォーム）、Foundry/OCI 上の Grok 4.3 GA、Claude Code with Claude 2026（Add-ins/Dreaming/Outcomes/マルチエージェントオーケストレーション）。

**コーディングエージェント** — Cursor SDK（5 月 4 日、TypeScript SDK + v2.5 セキュリティパッチ）、Cursor 3.4（5 月 11〜13 日、Teams + 並列エージェント + Vulnerability Scanner + `/multitask`）、Claude Code の 2026 年 5 月更新ライン（v2.1.128〜2.1.141、`/goal`、エージェントビュー、プラグインの .zip/URL ロード、Ctrl+R グローバル履歴検索）、Codex CLI の 2026 年 5 月更新（Chrome 拡張、`codex remote-control`、**Codex on Mobile プレビュー 5 月 14 日**）。

**エージェントフレームワーク** — LangGraph v1.2 の 2026 年 5 月変更履歴（`DeltaChannel`、ノードごとのタイムアウト、コンテンツブロックストリーミング v3）。Microsoft Agent 365 は 5 月 1 日 GA。

**エージェントメモリ** — Mem0 の 2026 年 4 月アルゴリズム更新（単一パスの add-only 抽出、エンティティリンク、マルチシグナル検索。55K+ stars、21+ 統合）。

**エージェント評価とオブザーバビリティ** — Langfuse が 2026 年 1 月に ClickHouse に買収 + オブザベーション中心のデータモデル + Cloud Japan + LLM-as-a-Judge API。

**音声とマルチモーダルエージェント** — Vapi の $50M シリーズ B + 10 億プラットフォーム通話（5 月 12 日）+ Squads v2 / Composer / Simulations / Soniox トランスクライバー。

**Physical AI / 身体性** — Figure 04 の設計確定（5 月 13 日）、Unitree GD01（2026 年 5 月の有人メカ、約 $650K）。

**パーソナル AI エージェント** — Gemini Intelligence（5 月 12 日 Android Show: I/O Edition）、Gemini Spark（5 月 14 日の I/O 前インサイト）。

### ~ 変更

- **OpenClaw** — v2026.4.21 → v2026.5.12 に更新。
- **Mem0 / Langfuse / Vapi / LangGraph / Codex / Cursor / Claude Code** — 既存項目を、4 月のみの古いスナップショットではなく 2026 年 5 月のリリースラインを反映するよう更新。
- **2026 AI タイムライン** — 上記と Google I/O 2026 の開始をカバーする 5 月 1〜19 日の新規 13 行を追加。

### ~ 変更

- **OpenClaw** — 説明を v2026.4.21 から **v2026.5.12**（2026 年 5 月 14 日）に更新: ネイティブなモデルアイデンティティ注入、分離された Telegram ポーリングワーカー、MEMORY.md の自動コンパクション、オーナー/exec 承認の保護された設定パス。
- **2026 AI タイムライン** — Tools 下に 2026-05-14 の OpenClaw v2026.5.12 リリース項目を追加。

### ✕ マージ/掲載せずクローズ（PR & issue トリアージ）

- **PR #19** MisarBlog — クローズ。品質基準不合格: `mrgulshanyadav/misarblog-mcp` は GitHub stars 0、未知のプロジェクトの単独メンテナ（単独メンテナルール）、提案項目は周囲の箇条書きセクションと不整合な表形式を使用。同一著者は過去 2 か月で 5+ の awesome リスト（`punkpeye/awesome-mcp-servers`、`jaw9c/awesome-remote-mcp-servers`、`e2b-dev/awesome-ai-agents`、`caramaschiHG/awesome-ai-agents-2026` など）に並行提出している。第三者の採用が検証できれば再提出を歓迎。
- **Issue #16** Nobulex (Trust Capital) — 重複としてクローズ。すでに エージェントセキュリティの 506 行目に、Microsoft AGT マージ + npm ダウンロードの不一致 + 15+ awesome リストへの大量投稿をカバーする `⚠️ Unverified` 注意付きで掲載済み。この issue に新しい証拠はない。
- **Issue #20** Nobulex (Security & Governance) — #16 の重複としてクローズ。同じ投稿者 / プロジェクト / 主張はすでに監査済み。

---

## 2026-05-10 — 週次リフレッシュ、PR 監査 & グローバルモデル拡張

### + 追加（8 セクションにわたるモデル & ツール拡張）

**基盤モデル** — GPT-5.5 Instant、GPT-Realtime-2 / Translate / Whisper、Claude Finance Agents、Claude Finance JV、Mistral Medium 3.5、Voxtral TTS、MiniMax M2.7 / M2.5 / Hailuo 02 / Music 2.6、Doubao 2.0、Seedance 2.0、StepFun Step 3.5 Flash、Baichuan-M3 Plus を追加。Llama 5、Meta Muse Spark を含む新しい **Meta (Llama)** サブセクション。

**画像生成** — Midjourney V8.1、Flux 2 ファミリー（Pro/Flex/Dev/Klein）、Recraft V4、Nano Banana 2、Kling IMAGE 3.0。既存項目を再編。

**動画生成** — Veo 3.1 + Veo 4 の示唆、Kling VIDEO 3.0（2026 年 2 月）、Sora 2 via Runway、Seedance 2.0、Hailuo 02。Sora は 📦 提供終了と表示。

**音声 & 音楽** — ElevenLabs v3 + ElevenAgents、Eleven Music + Scribe v2、Cartesia Sonic 3 / Line Agents、Deepgram Nova-3 + Aura-2 + Flux Multilingual、MiniMax Music 2.6、Voxtral TTS。

**エージェントフレームワーク** — Mastra（TypeScript）、VoltAgent（TypeScript）。

**エージェントメモリ** — Mem0g（グラフ）、Graphiti、LangMem（LangGraph 0.3.19 スピンアウト）、Claude Managed Agents Memory。

**RAG & ナレッジ** — Morphik（マルチモーダル RAG）、Cognee（ナレッジグラフ + メモリ）。

**コーディングエージェント** — Codex Security、Codex Chrome 拡張の注記、Roo Code、Void（オープンソースの Cursor 代替）、Cursor 3.3、価格付き Devin 2.2。

**Physical AI / ヒューマノイド** — 量産仕様付き Tesla Optimus V3、Figure 03 + Helix AI、Figure 02 + Helix 02、Unitree G1 + H1-2 + R1 Air + Gen 2 の生体風スキン。

**音声とマルチモーダルエージェント** — ElevenAgents、Cartesia Line、Deepgram Voice Agent API、OpenAI Realtime API（GPT-Realtime-2）。

**ベンチマーク** — Terminal-Bench 2.0、GDPval / GDPval-MM、SWE-bench Pro、Hieroglyphic Benchmark（Gemini 3.5 リーク）、LLM-Stats Live Leaderboard。

**純増**: 459 → **516 エントリ（+57）**、25 カテゴリは変更なし。zh-CN / ja は別の i18n パスで追いつく。タイムラインとバッジのフィールドは 3 言語すべてですでに同期済み。

## 2026-05-10 — 週次リフレッシュ & PR 監査

### — クローズ（アンチスパムポリシー）

3 件のオープン PR をアンチスパムのコントリビューションガイドラインに照らしてレビューし、**マージせずクローズ**した:

- **#13** *Add AI for Database*（`dann26parr69`）— `awesome-ai-agents-2027` というフォーク。投稿者アカウントは 2026-02 作成、フォロワー 0、**3 週間で 20+ の同一 PR を awesome リスト全体に**出し、上流で複数回クローズされている。ツールはクローズドソースのマーケティングサイト（公開リポジトリなし）。
- **#14** *feat: add P2PCLAW*（`Agnuxo1`）— 自己宣伝。プロジェクト説明は以前フラグされた BenchClaw を再利用し、「OpenClaw ファミリーの一部」という虚偽の主張（掲載済みの [openclaw/openclaw](https://github.com/openclaw/openclaw) とは無関係）、ベンチマーク数値（「PyTorch より 43 倍高速」「メモリ 88.7% 削減」）は独立再現されていない。
- **#15** *Add Awesome AI Startups*（`ununununium`）— `awesome-ai-agents-2027` というフォーク。投稿者は `NotFair` MCP サーバーのために **1 時間未満で 20+ の awesome リストに大量 PR**。提案されたリスト自体（`nowork-studio/awesome-ai-startups`、CC0、88 エントリ）は正当だが、並行大量投稿 PR を受理するとスパム行為を奨励することになる。リポジトリポリシーによりクローズ。リストは後日、スパムでないコントリビューターによって追加されうる。

### + 追加（2026-05-04 → 2026-05-09 のタイムラインイベント）

- **2026-05-04** — Google が Project Mariner を終了。技術は Gemini Agent に統合。
- **2026-05-04** — Anthropic + Goldman Sachs + Blackstone が 15 億ドルの Claude 展開 JV を発表。
- **2026-05-05** — OpenAI が **GPT-5.5 Instant** を新しい ChatGPT デフォルトモデルとして展開。
- **2026-05-05** — Anthropic が **Claude Finance Agents**（10 の専門エージェント）をローンチ。
- **2026-05-05** — OpenAI ↔ PwC の金融サービスエージェント提携。
- **2026-05-07** — Google が **Agent Mode for Flow**（Veo ベースの AI 映画制作）を準備中。
- **2026-05-08** — OpenAI が **GPT-Realtime-2 / Realtime-Translate / Realtime-Whisper** をローンチ。
- **2026-05-09** — OpenAI が ChatGPT Enterprise で **Workspace Agents** を展開。

### ~ 変更

- **Google Project Mariner** を 🆕 New → 📦 Discontinued（2026-05-04）に移動。ブラウザエージェント機能は現在 Gemini Agent にある。
- Last-Updated と Spam-Audited バッジを **2026-05-10** に更新。
- 同じ編集を 3 つの README（英語、中文、日本語）すべてに適用。

---

## 2026-05-05 — スパム監査 & 拡張パス

### + 追加（新しいセクション）

- 🧪 **エージェントサンドボックスと計算分離** — E2B、Daytona、Modal、Microsandbox、SandboxFusion、Northflank、Firecracker
- 🛠️ **エージェント IDE とビジュアルビルダー** — LangGraph Studio、Dify、Agenta、Vellum、Cozeloop、Restack、Bisheng、n8n
- 🎮 **エージェントシミュレーションと世界モデル** — Generative Agents、Voyager、SWE-Gym、WebArena、WorkArena、Genie 3/4、NVIDIA Cosmos
- 🌐 **ブラウザと Web エージェント** — Browser Use、Stagehand、Steel Browser、Skyvern、AgentQL、Hyperbrowser MCP、Playwright MCP、MultiOn、Browserbase
- 📱 **モバイルエージェント** — Mobile-Agent、AppAgent、Apple Intelligence、Galaxy AI、Gemini for Android、Microsoft Magma
- 🇨🇳 **中国 AI エコシステム** — Dify、Lobe Chat、Cozeloop、AgentScope、Bisheng、MetaGPT、FastGPT、QAnything、RAGFlow、LightRAG、AppFlowy、Manus、Coze、Tongyi、Doubao、Kilo Code、Cherry Studio、ScienceOne 100
- 📝 **比較 — サイドバイサイド表**: フレームワーク、サンドボックス、ブラウザスタック、評価 & オブザーバビリティ、コーディングエージェント

### + 追加（既存セクション内）

- エージェントセキュリティ: AgentDojo、ModelScan、PyRIT
- 評価 & オブザーバビリティ: DeepEval、Agenta、LangSmith SDK、AutoEvals
- 学習リソース: Hugging Face Agents Course、Anthropic Cookbook、Google Gemini Cookbook、Maxime Labonne LLM course、Anthropic Courses

### ~ 変更

- バッジ直下に **🏷️ ステータス凡例**（🆕 / 📦 Archived / 💤 Stale / ⚠️ Unverified / 🇨🇳 Chinese ecosystem）を追加。
- **4 つのアーカイブ済みプロジェクト**をマークし、歴史的参照のみのために残していることを読者に示す:
  - `gpt-engineer-org/gpt-engineer`（2025-05 アーカイブ）
  - `reworkd/AgentGPT`（2025-04 アーカイブ）
  - `vanna-ai/vanna`（2026-02 アーカイブ）
  - `protectai/rebuff`（2024-08 アーカイブ）
- **10 の停滞プロジェクト**（6 か月以上コミットなし）をマーク: Vigil、Bark、GPQA、01 Light、Vocode、SuperAGI、e2b-dev/awesome-ai-agents、Motorhead、Flux、Devika。
- 多数の awesome リストへの並行大量投稿 PR 経由でマージされた **3 つの未検証エントリ**をマーク。削除せず残し、読者がプロジェクトを確認できるようにしつつ、明示的な注意を付す:
  - `The Colony` — 15+ の awesome リストに提出。org と SDK リポジトリは作成 30 日未満、各 0〜2 stars。
  - `BenchClaw` — 8 つの awesome リストに提出され、**7 つで却下**。単独メンテナで 2 stars。
  - `PromptEden` — 同日に 10 の awesome リストへ提出。独立した traction のない商用 SaaS。
- Shenzhen Humanoid Pilot Line の汎用 `www.sz.gov.cn/` リンクを、検証済みのニュースソースに置換。
- クイックナビ表を 25 カテゴリに更新し、目次リストを更新。

### — クローズ

- PR #4（`Add Web Agent Bridge (WAB)`）— *マージせず*クローズ。説明は npm の `@wab/mcp-server`（404）、「180+ コミット」（実際は約 30）を主張し、同じ PR は `kyrolabs/awesome-agents` ですでに却下されていた。

---

## 2026-05-04 — PR #5 マージ

- `+ PromptEden`（エージェント評価とオブザーバビリティ）
- `~ feat(update)` 週次リフレッシュ

## 2026-04-30 — PR #3 マージ

- `+ BenchClaw`（エージェント評価とオブザーバビリティ）— 2026-05-05 に ⚠️ Unverified としてフラグ。

## 2026-04-29 — PR #2 マージ

- `+ The Colony`（ツールと API 連携）— 2026-05-05 に ⚠️ Unverified としてフラグ。
- 2026 年 4 月 29 日時点の最新モデル更新。

## 2026-04-27

- `+ The Colony` を初追加（後に PR #2 で置換）。

## 2026-04-24

- ~ 最新モデルリフレッシュ（GPT-5.5、Muse Spark、DeepSeek V4-Pro、Qwen3.6）+ リンク監査。
- `+ Octomind`（エージェントフレームワーク）。
- ~ 新カテゴリを加えた月次リフレッシュ。

## 2026-04-07

- ~ LLM を包括的にカバー — 20+ プロバイダーの主要モデルをすべて追加。
- ~ 大規模なコンテンツ拡張 — 2026 年の AI モデル、プロトコル、マルチモーダル AI、100+ の新リソース。

## 2026-03-24

- 🎉 初回リリース。

---

## このファイルの読み方

- **+ 追加** — 新規エントリ / 新規セクション。
- **— 削除** — リストから削除されたエントリ（理由付き）。
- **~ 変更** — 実質的な文言、タグ、またはリンクの変更。
- **クローズ** — 却下されたプルリクエスト（透明性のためここに保持）。

ステータスタグの変更（タグなし → 📦 / 💤 / ⚠️）は「Changed」の下に記録し、読者が注意書きがいつ追加されたか分かるようにしている。

## 2026-05-05（パート 2）— 中国語 + 日本語の完全な同等性

### + 追加

- `README.zh-CN.md`（中文版）— 完全な並行翻訳。906 行、451
  エントリ（25 セクション全体 + 5 つの比較表 + 完全な 2026
  タイムライン）。「英語版を参照」というスタブはもうない。
- `README.ja.md`（日本語版）— 完全な日本語並行翻訳。909
  行、同じ同等性。適切なカタカナ表記に従った
  ネイティブな技術日本語。
- 3 つの README すべての言語切替バッジが相互にリンク。
- CONTRIBUTING の参照を更新し、3 言語版が同じアンチスパム品質基準を
  共有することを明記。

### 翻訳ポリシー

- すべてのステータスタグ（🆕 / 📦 / 💤 / ⚠️ / 🇨🇳）を言語間でそのまま
  保持。
- すべての URL は同一。翻訳するのはエントリの説明のみ。
- 自然な読みのための軽微な差異は許容（例: クイックナビの
  表ヘッダーはバッジ行に合わせて英語では分割が異なる）。
- 英語 README が引き続き信頼できる唯一の情報源 — 相違は
  英語を優先して解決する。
