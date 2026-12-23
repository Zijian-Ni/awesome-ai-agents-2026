<div align="center">

# 🤖 Awesome AI Agents 2026 · 日本語版

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fawesome-ai-agents-2026&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)](https://github.com/Zijian-Ni/awesome-ai-agents-2026)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-December%2023%2C%202026-blue.svg)](#)
[![Resources](https://img.shields.io/badge/Resources-1810%2B-orange.svg)](#)
[![Categories](https://img.shields.io/badge/Categories-38-purple.svg)](#)
[![Audited](https://img.shields.io/badge/Spam_Audited-2026--12--23-success.svg)](#️-ステータス凡例)
[![English](https://img.shields.io/badge/Lang-English-informational.svg)](README.md)
[![中文](https://img.shields.io/badge/Lang-中文-red.svg)](README.zh-CN.md)
[![ウェブサイト](https://img.shields.io/badge/Website-AIエージェント年鑑-C8432B.svg)](https://zijian-ni.github.io/awesome-ai-agents-2026/ja/)

**2026 年の AI モデル・エージェントフレームワーク・ツール・プロトコル・リソースを厳選したリスト —— エージェントが本格的にインフラ化した一年。**

*基盤大規模言語モデル、マルチモーダル生成、エージェントプロトコル（MCP / A2A）、コーディングエージェント、Computer Use、生成 AI までカバー。*

### 🏷️ ステータス凡例

各エントリには成熟度を一目で判断できるよう、以下のタグが付くことがあります:

- 🆕 **New** — 60 日以内に追加。実績はまだ確定していない
- 📦 **Archived** — リポジトリがアーカイブ済み。歴史的参照のためのみ残す
- 💤 **Stale** — 6 か月以上コミットなし。動作はするかもしれないが活発な保守はない
- ⚠️ **Unverified** — 提出は新しく、第三者の利用実績が乏しい（star が少ない / 単独メンテナ / 同じ PR を多数の awesome リストに同時投稿）。**可視性のための掲載で推奨ではない** —— 利用前に各自で評価すること
- 🇨🇳 **Chinese ecosystem** — 中国本土のチームによる、または主に中国市場を対象とするプロジェクト
- 🔥 **Hot** — 直近30日間の GitHub stars 成長率が20%超、コミュニティの勢い。
- ⚡ **Updated** — 直近14日以内に注目リリースまたは主要機能が追加された。
- 🧪 **Experimental** — 潜在能力はあるが本番環境向けではない。R&D探索のみ推奨。
- 💰 **Freemium** — 基本機能は無料、スケール拡張・高度な機能は有料。
- 🔐 **Audited** — 第三者機関によるセキュリティ監査または形式検証済み。
- 🇨🇳 **China-first** — 中国語・国内規制・中国クラウドインフラに最適化されたプロジェクト。

[基盤モデル](#-基盤モデル-2026) · [マルチモーダル](#-マルチモーダルと生成-ai) · [プロトコル](#-エージェントプロトコルと標準) · [フレームワーク](#️-エージェントフレームワーク) · [IDE & ビジュアル](#️-エージェント-ide-とビジュアルビルダー) · [メモリ](#-エージェントメモリ) · [ツール](#-ツールと-api-連携) · [サンドボックス](#-エージェントサンドボックスと計算分離) · [セキュリティ](#️-エージェントセキュリティ) · [RAG](#-rag-とナレッジ) · [ローカル実行](#️-ローカル-llm-ランタイムと推論サービング) · [ゲートウェイ](#-llm-ゲートウェイルーティングとコスト管理) · [微調整](#-ファインチューニングポストトレーニングとエージェント-rl) · [プロンプト](#-プロンプトプログラミングと構造化出力) · [文書 AI](#-ドキュメント-aiocr-と解析) · [Web データ](#️-エージェント向け-web-検索クロールとデータ-api) · [コーディング](#-コーディングエージェント) · [Physical AI](#-physical-ai--身体性エージェント) · [シミュレーション](#-エージェントシミュレーションと世界モデル) · [ベンチマーク](#-ベンチマークとリーダーボード) · [Computer Use](#️-computer-use--デスクトップエージェント) · [ブラウザ & Web](#-ブラウザと-web-エージェント) · [音声](#️-音声とマルチモーダルエージェント) · [パーソナル](#-パーソナル-ai-エージェント) · [モバイル](#-モバイルエージェント) · [エンタープライズ](#-エンタープライズエージェントプラットフォーム) · [ホスティング](#-エージェントホスティングとデプロイランタイム) · [ワークフロー](#-ワークフロー自動化とエージェントパイプライン) · [データ分析](#-データ分析text-to-sql-エージェント) · [CX・営業](#-カスタマーサービス営業マーケティングエージェント) · [DevOps・SRE](#️-devopssresecops-エージェント) · [科学・医療](#-科学医療ライフサイエンスエージェント) · [金融・法務](#️-金融法務プロフェッショナルサービスエージェント) · [評価](#-エージェント評価とオブザーバビリティ) · [研究ツール](#-ai-研究ツール) · [学習](#-学習リソース) · [中国エコシステム](#-中国-ai-エコシステム) · [比較](#-比較--サイドバイサイド表) · [2026 注目](#-2026-年に注目すべきエージェントプロジェクト) · [タイムライン](#-2026-ai-タイムライン)

</div>

---

## 🚀 はじめに


> **AI エージェントを初めて使う方へ：** このパスで学びましょう。
> 1. 📖 **概念を理解する** — エージェントとチャットボットの差異
> 2. 🗺️ **シナリオを探す** → [シナリオガイド](#️-シナリオガイド--何に何を使うべきか)
> 3. 🧩 **構成例を応用する** → [スタックレシピ](#-スタックレシピ--ツール構成例)
> 4. 🔍 **最適なツールを選ぶ** → [比較表](#-比較--サイドバイサイド表)
> 5. ⚠️ **アンチパターンを避ける** → [非推奨リスト](#️-アンチピック--使ってはいけないケース)
>
> **すでに開発中の方へ：** こちらへジャンプ：
> - 🆕 [最新追加（2026年12月）](#-2026-ai-タイムライン) • 🛡️ [セキュリティ](#️-エージェントセキュリティ) • 💰 [コスト比較](#-基盤モデル--api-コスト--コンテキスト)

---

## クイックナビ

*件数は履歴・関連章での再掲を含む収録回数で、固有製品数ではありません。選定リストとして、追加モデルの検索には公式カタログも案内しています。*

| カテゴリ | 説明 | 件数 |
|----------|-------------|-------|
| [🧠 基盤モデル 2026](#-基盤モデル-2026) | OpenAI・Anthropic・Google・Meta ほか 22+ プロバイダーの最新 LLM | 350+ |
| [🎨 マルチモーダルと生成 AI](#-マルチモーダルと生成-ai) | 画像・動画・音声・音楽生成 | 105+ |
| [🔗 エージェントプロトコルと標準](#-エージェントプロトコルと標準) | MCP、A2A、相互運用標準 | 45+ |
| [🏗️ エージェントフレームワーク](#️-エージェントフレームワーク) | 自律 AI エージェント構築ライブラリ | 70+ |
| [🛠️ エージェント IDE とビジュアルビルダー](#️-エージェント-ide-とビジュアルビルダー) | エージェントフロー設計のビジュアル / ローコード環境 | 15+ |
| [🧠 エージェントメモリ](#-エージェントメモリ) | 永続メモリとコンテキスト管理 | 30+ |
| [🔌 ツールと API 連携](#-ツールと-api-連携) | エージェントと外部サービスの接続 | 50+ |
| [💱 エージェント経済とマーケットプレイス](#-エージェント経済とマーケットプレイス) | エージェントの決済・収益化・サービス発見 | 15+ |
| [🧪 エージェントサンドボックスと計算分離](#-エージェントサンドボックスと計算分離) | エージェント生成コードの安全な実行環境 | 15+ |
| [🛡️ エージェントセキュリティ](#️-エージェントセキュリティ) | プロンプトインジェクション対策とガードレール | 105+ |
| [🔍 RAG とナレッジ](#-rag-とナレッジ) | 検索拡張生成システム | 20+ |
| [⚙️ ローカル LLM ランタイム](#️-ローカル-llm-ランタイムと推論サービング) | オープンウェイトのランタイムと推論サービング | 35+ |
| [🚦 LLM ゲートウェイ](#-llm-ゲートウェイルーティングとコスト管理) | ゲートウェイ、ルーティング、支出管理 | 20+ |
| [🎯 ファインチューニングと Agent RL](#-ファインチューニングポストトレーニングとエージェント-rl) | ファインチューニング、ポストトレーニング、エージェント RL | 25+ |
| [🧩 プロンプトプログラミング](#-プロンプトプログラミングと構造化出力) | プロンプト言語と JSON Schema 出力 | 20+ |
| [📄 ドキュメント AI と OCR](#-ドキュメント-aiocr-と解析) | PDF、OCR、文書パーサ | 15+ |
| [🕸️ Web 検索とクロール API](#️-エージェント向け-web-検索クロールとデータ-api) | 検索、クロール、ページ本文 API | 15+ |
| [💻 コーディングエージェント](#-コーディングエージェント) | AI によるソフトウェアエンジニアリング | 90+ |
| [🤖 Physical AI / 身体性エージェント](#-physical-ai--身体性エージェント) | ヒューマノイドロボット、身体性 AI、産業自動化 | 75+ |
| [🎮 エージェントシミュレーションと世界モデル](#-エージェントシミュレーションと世界モデル) | エージェント訓練とストレステスト用シミュレーション環境 | 25+ |
| [📊 ベンチマークとリーダーボード](#-ベンチマークとリーダーボード) | フロンティア能力を追跡するリーダーボード | 55+ |
| [🖥️ Computer Use / デスクトップエージェント](#️-computer-use--デスクトップエージェント) | デスクトップ自動化と OS レベル制御 | 30+ |
| [🌐 ブラウザと Web エージェント](#-ブラウザと-web-エージェント) | 実ブラウザを操作するエージェント | 25+ |
| [🗣️ 音声とマルチモーダルエージェント](#️-音声とマルチモーダルエージェント) | 音声対応の対話型 AI | 35+ |
| [📱 パーソナル AI エージェント](#-パーソナル-ai-エージェント) | 生産性と日常生活のアシスタント | 45+ |
| [📱 モバイルエージェント](#-モバイルエージェント) | スマホ操作エージェント（Android / iOS） | 15+ |
| [🏢 エンタープライズエージェントプラットフォーム](#-エンタープライズエージェントプラットフォーム) | エンタープライズ級エージェント展開 | 55+ |
| [🚀 ホスティング＆ランタイム](#-エージェントホスティングとデプロイランタイム) | 本番エージェントの実行場所：マネージドランタイム、永続実行、サーバーレスサンドボックス | 20+ |
| [🔄 ワークフロー自動化](#-ワークフロー自動化とエージェントパイプライン) | エージェントと決定論的ステップを同じパイプラインで編成する基盤 | 15+ |
| [📈 データ分析エージェント](#-データ分析text-to-sql-エージェント) | 統制されたセマンティックレイヤーを持つ Text-to-SQL・分析・BI エージェント | 20+ |
| [🎧 CX・営業エージェント](#-カスタマーサービス営業マーケティングエージェント) | 解決単位で課金される会話・営業・マーケティングエージェント | 20+ |
| [🛠️ DevOps・SRE・SecOps](#️-devopssresecops-エージェント) | 障害・クラスター・セキュリティ運用のレスポンダー | 20+ |
| [🧬 科学・医療エージェント](#-科学医療ライフサイエンスエージェント) | AI サイエンティスト、ラボ copilot、臨床エビデンスエージェント | 20+ |
| [⚖️ 金融・法務エージェント](#️-金融法務プロフェッショナルサービスエージェント) | 法的調査、デューデリジェンス、財務ワークフローのエージェント | 20+ |
| [📊 エージェント評価とオブザーバビリティ](#-エージェント評価とオブザーバビリティ) | テスト・モニタリング・ベンチマーク | 40+ |
| [🔬 AI 研究ツール](#-ai-研究ツール) | AI / ML 研究・実験ツール | 40+ |
| [📚 学習リソース](#-学習リソース) | 論文、コース、チュートリアル | 45+ |
| [🇨🇳 中国 AI エコシステム](#-中国-ai-エコシステム) | 中国チームの主要プロジェクト | 60+ |
| [📝 比較 — サイドバイサイド表](#-比較--サイドバイサイド表) | 横並び比較表 | — |
| [🗺️ シナリオガイド — 何に何を使うべきか](#️-シナリオガイド--何に何を使うべきか) | シナリオとツールの対応 | 117 |
| [📋 スタックレシピ — ツール構成例](#-スタックレシピ--ツール構成例) | 厳選されたマルチツール構成 | 23 |
| [⚠️ アンチピック — 使ってはいけないケース](#️-アンチピック--使ってはいけないケース) | 使うべきでないものとその理由 | 42 |

---

## 目次

- [🧠 基盤モデル 2026](#-基盤モデル-2026)
- [🎨 マルチモーダルと生成 AI](#-マルチモーダルと生成-ai)
- [🔗 エージェントプロトコルと標準](#-エージェントプロトコルと標準)
- [🏗️ エージェントフレームワーク](#️-エージェントフレームワーク)
- [🛠️ エージェント IDE とビジュアルビルダー](#️-エージェント-ide-とビジュアルビルダー)
- [🧠 エージェントメモリ](#-エージェントメモリ)
- [🔌 ツールと API 連携](#-ツールと-api-連携)
- [💱 エージェント経済とマーケットプレイス](#-エージェント経済とマーケットプレイス)
- [🧪 エージェントサンドボックスと計算分離](#-エージェントサンドボックスと計算分離)
- [🛡️ エージェントセキュリティ](#️-エージェントセキュリティ)
- [🔍 RAG とナレッジ](#-rag-とナレッジ)
- [⚙️ ローカル LLM ランタイムと推論サービング](#️-ローカル-llm-ランタイムと推論サービング)
- [🚦 LLM ゲートウェイ、ルーティングとコスト管理](#-llm-ゲートウェイルーティングとコスト管理)
- [🎯 ファインチューニング、ポストトレーニングとエージェント RL](#-ファインチューニングポストトレーニングとエージェント-rl)
- [🧩 プロンプトプログラミングと構造化出力](#-プロンプトプログラミングと構造化出力)
- [📄 ドキュメント AI、OCR と解析](#-ドキュメント-aiocr-と解析)
- [🕸️ エージェント向け Web 検索、クロールとデータ API](#️-エージェント向け-web-検索クロールとデータ-api)
- [💻 コーディングエージェント](#-コーディングエージェント)
- [🤖 Physical AI / 身体性エージェント](#-physical-ai--身体性エージェント)
- [🎮 エージェントシミュレーションと世界モデル](#-エージェントシミュレーションと世界モデル)
- [📊 ベンチマークとリーダーボード](#-ベンチマークとリーダーボード)
- [🖥️ Computer Use / デスクトップエージェント](#️-computer-use--デスクトップエージェント)
- [🌐 ブラウザと Web エージェント](#-ブラウザと-web-エージェント)
- [🗣️ 音声とマルチモーダルエージェント](#️-音声とマルチモーダルエージェント)
- [📱 パーソナル AI エージェント](#-パーソナル-ai-エージェント)
- [📱 モバイルエージェント](#-モバイルエージェント)
- [🏢 エンタープライズエージェントプラットフォーム](#-エンタープライズエージェントプラットフォーム)
- [🚀 エージェントホスティングとデプロイランタイム](#-エージェントホスティングとデプロイランタイム)
- [🔄 ワークフロー自動化とエージェントパイプライン](#-ワークフロー自動化とエージェントパイプライン)
- [📈 データ・分析・Text-to-SQL エージェント](#-データ分析text-to-sql-エージェント)
- [🎧 カスタマーサービス・営業・マーケティングエージェント](#-カスタマーサービス営業マーケティングエージェント)
- [🛠️ DevOps・SRE・SecOps エージェント](#️-devopssresecops-エージェント)
- [🧬 科学・医療・ライフサイエンスエージェント](#-科学医療ライフサイエンスエージェント)
- [⚖️ 金融・法務・プロフェッショナルサービスエージェント](#️-金融法務プロフェッショナルサービスエージェント)
- [📊 エージェント評価とオブザーバビリティ](#-エージェント評価とオブザーバビリティ)
- [🔬 AI 研究ツール](#-ai-研究ツール)
- [📚 学習リソース](#-学習リソース)
- [🇨🇳 中国 AI エコシステム](#-中国-ai-エコシステム)
- [📝 比較 — サイドバイサイド表](#-比較--サイドバイサイド表)
- [🗺️ シナリオガイド — 何に何を使うべきか](#️-シナリオガイド--何に何を使うべきか)
- [📋 スタックレシピ — ツール構成例](#-スタックレシピ--ツール構成例)
- [⚠️ アンチピック — 使ってはいけないケース](#️-アンチピック--使ってはいけないケース)
- [🌟 2026 年に注目すべきエージェントプロジェクト](#-2026-年に注目すべきエージェントプロジェクト)
- [📅 2026 AI タイムライン](#-2026-ai-タイムライン)

---

## 🧠 基盤モデル 2026

*現行モデルと過去の基盤モデルを提供元別に厳選。モデルカード、API の利用可否、重みのライセンスは区別し、日付付きの項目でリリース履歴を保持する。*

### OpenAI
- [OpenAI Voyager＆`GPT-Ada`](https://openai.com/index/voyager/) - 🆕 **2026年12月21日（招待制パートナープレビュー — 一般 GA ではなく、公開価格・公開重みなし）**。申請審査制パートナーシッププログラム（[関心フォーム](https://openai.com/form/voyager/)、[システムカード](https://deploymentsafety.openai.com/gpt-ada)）。選定パートナーへ Codex・OpenAI API・パートナー基盤経由で **`GPT-Ada`** の早期アクセスを提供し、チップ設計・カーネル最適化・ソフトウェア工学・ロボティクス・物理学研究を支援（公表事例や性能値はベンダー報告として帰属；Preparedness はサイバー Critical、生物／化学および AI 自己改善 High；2023 年の MineDojo Voyager Minecraft エージェントとは別物）；12/21 より一部顧客向けに [GitHub Copilot プライベートプレビュー](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) でも提供。
- [GPT-6.2 Cyber＆Daybreak アクセス拡大](https://openai.com/index/introducing-gpt-6-2-cyber/) - 🆕 **2026年12月21日（審査済み Daybreak 顧客向け限定提供；商用、公開価格・公開重みなし）**。特化型サイバーセキュリティモデル（[システムカード](https://deploymentsafety.openai.com/gpt-6-2-cyber)）。Amazon Bedrock を含む選定 **Daybreak Red** 顧客向けに、`GPT-6.3 Astra` が通常拒否する承認済み攻撃テスト用途として展開し、Daybreak Red 全体へ拒否を緩和した `GPT-6.3 Astra` を開放、さらに幅広い **Daybreak Blue** 顧客群へ `GPT-6 Astra` と `GPT-6.1 Sol` の検証を拡大（OpenAI 報告：ExploitBench Plus ACE 82.7%、ExploitGym 標準 78.3%／強化版 75.4%、RemoteExploitBench 最大努力 100%；独立評価として [英国 AISI](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) は 12 月 1 日、`GPT-6 Astra` と `GPT-6.2 Astra` がセーフガード無効条件で *Zero Energy* サイバー演習を全完了試行で突破したと報告）。
- [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) - 🆕 **2026年12月11日**。ChatGPT・Codex・API 向けに展開される OpenAI のプロプライエタリ旗艦推論モデル（`gpt-6.3-astra`、[モデルドキュメント](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[システムカード](https://deploymentsafety.openai.com/gpt-6-3-astra)）：コンテキスト 1.05M（最大入力 922K / 最大出力 128K、知識カットオフ 2026-05-18）、ネイティブのテキスト・画像・音声入力と Responses API の `video_read`、さらに最大 24 時間超自律動作する **Persistent モード**（ベータ）を追加。標準 API 料金は 100 万トークンあたり **$8 / キャッシュ $0.40 / 出力 $40** 据え置き（キャッシュ書込 30 分 $10 / 12 時間 $20；272K 超は全体 $16 / $0.80 / $60；Batch 半額・Fast 2 倍）、ChatGPT Plus/Pro/Business 利用枠は GPT-6.2 Astra 比 **3 倍**、標準・Fast API の提供速度は **25% 高速化**（ベンダー報告）。Preparedness 評価はサイバー Critical、生物・化学および AI 自己改善 High；OpenAI は一部アライメント評価で警告を越えて続行したり要求範囲外へ動作しやすい傾向（主に低深刻度）を確認したと明記。同日の API 更新（[変更履歴](https://developers.openai.com/api/docs/changelog)）：対象顧客向け Responses API 医療構成 `gpt-6.3-astra-healthcare`・`gpt-6.1-terra-healthcare`・`gpt-6-luna-healthcare`（医療特化 Web 検索インデックス；プロモ料金は少なくとも 2026-12-31 まで、[料金表](https://developers.openai.com/api/docs/pricing#healthcare-model-configurations)）と、テキスト透かし権限を持つ組織向けの `v1/organization/text_watermarking` Admin API を追加。
- [Google Cloud Model Garden 向け OpenAI フロンティアモデルおよび Codex](https://openai.com/index/openai-models-google-cloud/) - 🆕 **2026年10月21日（発表）**。OpenAI のフロンティアモデルと Codex エージェントワークフローを Google Cloud Model Garden へ提供する商用クラウド提携（Google Cloud Marketplace 経由で購入でき GCP 利用コミットメント対象；Google Antigravity・Gemini Agent への提供も計画）。
- [GPT-Live-1.2＆GPT-Live-1.2 Quip](https://openai.com/index/introducing-gpt-live-1-2/) - 🆕 **2026年12月18日（商用音声モデル GA；公開重みなし）**。全二重音声にネイティブ全二重映像を追加（OpenAI API `v1/live/sessions` 上で WebRTC 経由 `gpt-live-1.2`、[変更履歴](https://developers.openai.com/api/docs/changelog)で組み込み API 音声 10 種追加）。ChatGPT Plus・Pro・Business・Enterprise の既定音声モデルとなり iOS/Android のライブ映像・画面共有（および Codex 音声）に対応し、Free/Go 既定モデルとして **GPT-Live-1.2 Quip** を併設（公開 API ID なし）。
- [OpenAI Intelligent UI in ChatGPT](https://openai.com/index/how-we-built-intelligent-ui/) - 🆕 **2026年12月18日（提供中の ChatGPT 機能；商用、API モデル ID／公開重みなし）**。サーバー側コンパイラ、モデル生成 JavaScript 向けクライアントサンドボックス実行環境、プラットフォームネイティブ描画器を組み合わせ、Markdown・JSX 風コンポーネント・インライン HTML フォールバックから応答専用の対話 UI を生成。
- [GPT-Live-1.1](https://developers.openai.com/api/docs/changelog) - 🆕 **2026年11月19日**。GPT-Live-1 の音声モデル更新（`gpt-live-1.1`）。発音、アクセントの一貫性、多言語の文字起こしを改善し、WebRTC セッションは standby 設定でアイドル中の推論を停止できる（[変更履歴](https://developers.openai.com/api/docs/changelog)）。`gpt-live-1` と `gpt-realtime-2` は 2026-12-01 に非推奨告知が出され、**2027-06-01** に停止予定（`gpt-realtime-2` → `gpt-realtime-2.1`；[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-6.2 Astra / GPT-6.2 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) - 🆕 **2026年11月17日**。Astra は高難度の推論とコーディング、Sol は日常的なエージェント作業向けで、どちらも前世代より出力トークンが少ない。API 価格は Astra が入力/出力 100万トークンあたり $8/$40、キャッシュ入力 $0.40（GPT-6 Astra 比で 20% 減、キャッシュ入力は 60% 減）。Sol は GPT-6.1 Sol と同じ $2/$10。ツール呼び出しには Responses API が必要。
- [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) - 🆕 **2026年11月5日**。認可された脆弱性調査向けの制限付きサイバーセキュリティモデルで、Daybreak を通じて審査済み顧客に提供。OpenAI は ExploitGym で 48.5%（GPT-5.6 Cyber は 32.1%）としている。一般の ChatGPT では提供されない。
- [GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) - 🆕 **2026年9月29日（DevDay）**。エージェント型コーディング、コンピューター操作、専門業務向けに GPT-6 Sol を改良；API モデル `gpt-6.1-sol`（100万 token 当たり入力/出力 $2/$10、1.05M コンテキスト、128K 出力）、有料プランの ChatGPT Work/Codex でも利用可能。OpenAI は GPT-6 Astra に近い性能を Astra の 5 分の 1 の料金で提供すると説明；ベンチマーク比較はベンダー公表値。
- [GPT-6 Sol / GPT-6 Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/) - 🆕 **2026年9月22日**。GPT-6 の中位・高効率モデル；API ID は `gpt-6-sol`（$2/$10）と `gpt-6-luna`（100万 token 当たり入力/出力 $0.10/$0.50）で、従来の GPT-5.6 Sol/Luna の半額。まず ChatGPT Work と Codex で提供され、[10月7〜8日から](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) Chat では有料プランが Sol、Free/Go が Luna を使用。
- [OpenAI Agents API](https://openai.com/index/introducing-the-agents-api/) - 🆕 **2026年9月10日（パブリックベータ）**。オープンソースの Codex ハーネスを基盤とするホスト型エージェント実行環境：1 回の API 呼び出しでタスク、モデル、ツール、環境（OpenAI ホスト、自前、または E2B・Daytona・Modal・Vercel などのパートナーサンドボックス）を指定し、サブエージェント、MCP ツール、自動コンテキスト圧縮に対応。DevDay でコンピューター操作が追加；token とツール以外の追加料金はなし。
- [OpenAI DevDay 2026 — Dots、ChatGPT Space、Ultrafast](https://openai.com/index/devday-2026-recap/) - 🆕 **2026年9月29日**。Dots は接続済みアプリとクラウドコンピューターを持つ常駐エージェントで、対象の Pro・Business Premium ユーザーへ順次提供（Enterprise/Edu は既定オフのベータ；Pro の初期提供は EEA・スイス・英国を除く）。ChatGPT Space と Pages、限定プレビューの Decisions API、プラグイン拡張、提案中の仕様に基づくプラグイン自動化用 MCP events、Sign in with ChatGPT、GPT-6 Astra Ultrafast を含む Pro 500 プランも発表。**2026年12月2日更新**：[ChatGPT dots を世界中の ChatGPT Plus へ一般提供](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)し、EEA・英国・スイスでも各プランへ拡大（Plus・Pro・Business Standard/Premium で世界提供、Enterprise は既定オン）。**2026年12月8日更新**：[ChatGPT dots がメール受信に対応](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)し、専用メールアドレスを付与可能（Pro・Business へ順次展開、Enterprise は管理者有効化のプレビュー）。**2026年12月14日更新**：[ChatGPT の Chat と Work 統合](https://help.openai.com/en/articles/20001733)が Plus・Pro・Business（Web・デスクトップ・モバイル；Enterprise は数週間以内）で順次展開開始。独立した Chat/Work タブを廃止し、ChatGPT と Codex を共通利用枠に統合（Instant テキスト会話は無制限維持）、GPT-6.2 Sol と GPT-6.3 Astra の単一モデルスライダーへ統一（API 料金変更ではない）。
- [GPT-Live-1 / GPT-Live-1 mini](https://openai.com/index/introducing-gpt-live/) - 🆕 **2026-07-08**。Advanced Voice Mode を置き換える OpenAI のフルデュプレックス会話音声モデル。聞きながら同時に話し（ターンテイキング遅延ゼロ）、割り込みに対応し、複雑なクエリはバックグラウンドで GPT-5.5 に委譲。**GPT-Live-1** は有料ユーザー（Go/Plus/Pro）、**GPT-Live-1 mini** は無料ユーザーのデフォルト。リアルタイムのライブ翻訳を含む。iOS / Android / Web で利用可。⚠️ **ChatGPT 音声ピッカー終了（2026-12-11）**：[Advanced / Standard Voice が設定 → 音声から終了](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)し、既存の選択は Live / GPT-Live へ既定移行（例外：ライブ映像・画面共有は当面 Advanced Voice を維持、読み上げは GPT-Live へ移行せず、カスタム GPT 音声は 12/11 のカスタム GPT 終了まで Advanced Voice を維持；API 停止ではない）。
- [GPT-6 Rosalind](https://developers.openai.com/api/docs/changelog) - 🆕 **2026-10-30**。生命科学研究向けの生物推論モデル。信頼された組織のみで、一般 API ではない。 [変更履歴](https://developers.openai.com/api/docs/changelog)。
- [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra) - 🆕 **2026-10-26**。視覚推論、コンピューター操作、文章作成向けの高速モデル。`gpt-6.1-terra`、1.05M コンテキスト、272K 入力まで標準 $1/$5 / 100万。 [変更履歴](https://developers.openai.com/api/docs/changelog)。
- [GPT-6 Astra / Astra Pro](https://openai.com/index/gpt-6-astra/) - 🆕 **2026年9月3日**。高度な推論、コーディング、コンピューター操作向け；[一部組織への限定展開で、まだ一般提供ではない](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)。[API モデルページ](https://developers.openai.com/api/docs/models/gpt-6-astra)は現在、有料利用ティア（Free を除く）のレート制限を掲載し、**9月29日**には Pro 500 と Enterprise 向けに Astra Ultrafast ティアが追加された。API モデルカードの公開とアカウントの利用権限は別途確認が必要。
- [GPT-5.6 Sol](https://openai.com/blog/gpt-5-6) - 推論、コーディング、ツール利用向けの GPT-5.6 系モデル。今回確認した標準 API 入力・出力料金は 100 万トークン当たり $4/$20。長文、キャッシュ、サービス階層の条件は[料金表](https://developers.openai.com/api/docs/pricing)を参照。**製品ライフサイクル**：**2026-12-02** に [Codex モデルピッカー](https://developers.openai.com/codex/models.md)から除外され、ChatGPT/Work/Codex スレッドは **2026-12-23** より GPT-6.2 Sol へ自動切替（製品 UI の提供終了であり、`gpt-5.6-*` API の停止ではない）。
- [GPT-5.6 Terra](https://openai.com/blog/gpt-5-6) - 🆕 **2026-07-09**。GPT-5.6 ファミリーの中間層 — GPT-5.5 と同等の性能を約 2 分の 1 のコストで提供。**製品ライフサイクル**：**2026-12-02** に [Codex モデルピッカー](https://developers.openai.com/codex/models.md)から除外され、Work/Codex スレッドは **2026-12-23** より GPT-6.1 Terra へ自動切替（製品 UI の提供終了であり、API 停止ではない；UAE 推論レジデンシーワークスペースは当面 Terra を維持）。
- [GPT-5.6 Luna](https://openai.com/blog/gpt-5-6) - 🆕 **2026-07-09**。GPT-5.6 の中で最も高速かつコスト効率の高いモデル — 大量で処理速度が求められるタスクに最適。
- [ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) - 🆕 **2026-07-09**。目標を渡すと完成した成果物に仕上げる OpenAI のエージェント — 接続されたアプリやファイルを横断して行動し、1 つのプロジェクトに数時間取り組み続け、スライド / シート / ドキュメント / Web アプリを作成し、スケジュール実行や内蔵ブラウザによるデスクトップ Computer Use も可能。GPT-5.6 駆動。Web / モバイルでは Pro・Enterprise・Edu から順次展開（Plus / Business は追って対応）；デスクトップアプリは Mac / Windows で Free を含む全プランにグローバル提供。
- [Sites for ChatGPT](https://openai.com/academy/chatgpt-sites/) - 🆕 **2026-06**。ChatGPT 内での計画や分析結果を、インタラクティブで共有可能な Web サイトや軽量アプリに変換する Codex 駆動の機能。2026 年 7 月 9 日の GPT-5.6 / ChatGPT Work ローンチ時点でパブリックベータ。
- [Codex ビジネスプラグイン](https://venturebeat.com/orchestration/openais-codex-update-lets-agents-build-interactive-enterprise-workspaces-via-sites-and-role-specific-plugins) - 🆕 **2026-06**。セールス、データ分析、クリエイティブ制作などの業務特化プラグインを Codex に直接導入するエンタープライズ機能強化。
- [GPT-Rosalind](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind/) - **2026年6月3日**。OpenAI のライフサイエンス向けフロンティアモデルの大型アップデート —— 創薬・ゲノミクス・定量生物学・ウェットラボのトラブルシュートを強化（長期的なゲノム解析で GPT-5.5 比約 31% 少ないトークン）。研究プレビューを世界中の対象組織に初公開し、Novo Nordisk が既存パートナーの Amgen・Moderna・Allen Institute・Thermo Fisher に加わる。

- [GPT-5.5](https://openai.com/index/gpt-5-5-system-card/) - **2026-04-23 公開**（コードネーム "Spud"）。エージェントタスク向けの新フロンティア: コーディング、オンライン調査、データ分析、自律的なツール操作。推論の安定性と長時間タスク処理能力が大幅向上。ChatGPT Plus / Pro / Business / Enterprise で利用可能。
- [GPT-5.5 Pro](https://openai.com/index/gpt-5-5-system-card/) - 2026-04-23。並列テストタイム計算による高精度バリアント。Pro / Business / Enterprise。
- [GPT-5.5 Instant](https://openai.com/index/gpt-5-5-instant/) - **2026-05-05**。ChatGPT の新しいデフォルトモデル。効率重視のアップグレードで、ハイステイクスなプロンプトの幻覚率が約 50% 低下。無料枠でも利用可能。
- [GPT-5.5-Cyber](https://openai.com/index/trusted-access-for-cyber/) - **2026-04-30**。GPT-5.5 のサイバーセキュリティ特化版。OpenAI の Trusted Access for Cyber (TAC) プログラム経由で、検証済みの防御者・政府・重要インフラ・セキュリティベンダーにのみ提供。一般公開なし。⚠️ `gpt-5.5-cyber-preview` は 2026-11-05 に非推奨化、**2027-02-01** に停止予定（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [OpenAI Daybreak](https://thehackernews.com/2026/05/openai-launches-daybreak-for-ai-powered.html) - **2026-05-12**。GPT-5.5 + GPT-5.5-Cyber + Trusted-Access-for-Cyber を束ねたサイバー防御プラットフォーム。AI による脆弱性検出とパッチ検証を提供し、プレビューは EU 政府機関とセキュリティベンダーにも開放。
- [GPT-5.6-Cyber](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows) - 🆕 **2026-08-10**。GPT-5.6 Sol をベースに構築されたサイバーセキュリティ特化モデル。**Daybreak Red** 審査プログラム経由で許可された脆弱性研究者やセキュリティ専門家に開放。ゼロデイ脆弱性の特定やエクスプロイトチェーンの構築が可能。AWS Bedrock でのアクセスは 8 月 11 日以降利用可能。
- [GPT-Realtime-2](https://openai.com/) - **2026-05-08**。GPT-5 級の推論を Realtime API に導入。128K コンテキスト、音声フィードバック付き並列ツール呼び出し、推論強度の調整に対応。
- [GPT-Realtime-Translate](https://openai.com/) - **2026-05-08**。70 以上の入力言語と 13 の出力言語にわたるリアルタイム音声間翻訳。
- [GPT-Realtime-Whisper](https://openai.com/) - **2026-05-08**。GPT-Realtime-2 を補完するストリーミング低遅延の音声認識モデル。
- [OpenAI Deployment Company (DeployCo)](https://openai.com/index/openai-launches-the-deployment-company/) - **2026-05-11**。OpenAI が過半数所有するエンタープライズ AI 導入サービス企業。初期資金 $4B+（TPG / Advent / Bain Capital / Brookfield / Goldman Sachs / SoftBank + Bain & Company / Capgemini / McKinsey など）、Forward Deployed Engineers モデルを中核にし Tomoro コンサルティングチーム（~150 名）を取り込む。
- [Codex on Mobile](https://9to5mac.com/2026/05/14/openai-brings-codex-control-to-chatgpt-for-iphone-and-android/) - **2026-05-14**。ChatGPT iOS / Android から Mac 上の Codex デスクトップ App をリモート操作 —— 出力のレビュー、アクション承認、モデル切り替え、タスク起動が可能。ファイル / 資格情報 / 権限はローカルに留まる。Free / Plus / Go プレビュー。
- [OpenAI ↔ Malta パートナーシップ](https://openai.com/index/malta-chatgpt-plus-partnership/) - **2026-05-16**。初の国家レベル提携。マルタ大学提供の 2 時間 AI リテラシー講座を修了した 14 歳以上のマルタ国民 / 居住者に 1 年間の ChatGPT Plus を無償提供。"OpenAI for Countries" イニシアチブの第一弾。
- [OpenAI ↔ Dell Codex 提携](https://openai.com/news/company-announcements/) - **2026-05-18**。Dell のハイブリッドクラウド / オンプレミス基盤を経由して Codex を企業現場に届ける。データ主権と規制遵拠が求められる分野にとって初めての主要なパブリッククラウド以外への Codex 配信チャネル。
- [ChatGPT 安全システムアップデート](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations) - **2026-05-18**。長いセッションを跨いだとしても、自殺 / 自傷 / 他者への危害などの高リスクシグナルを継続的に追跡・検出できるように安全システムを更新。
- [OpenAI Guaranteed Capacity（Compute Annual Pass）](https://openai.com/news/company-announcements/) - **2026-05-19**。企業の AI プロダクト / エージェント / ワークフロー向けにコンピュートを長期予約する製品（期間 1 / 2 / 3 年、長期コミットほど値引きが拡大）。Anthropic の Priority Tier に対する製品としての回答。
- [OpenAI ↔ Google SynthID + C2PA コンテンツ出所検証](https://openai.com/index/advancing-content-provenance/) - **2026-05-19**。OpenAI が Google と連携し、ChatGPT/Sora 生成画像に耐久性のある **SynthID** クロスプラットフォームウォーターマークを追加、C2PA に加盟し、**「この画像は OpenAI のものか」**検証ツールをプレビューとして公開。主要フロンティア lab 同士初のウォーターマーク相互運用。
- [GPT-5.4](https://openai.com/) - 2026-03 公開。1M トークンコンテキスト、高度なコーディング、Computer Use、ツール検索。BenchLM 94、SWE-bench Verified 77.2%、OSWorld 75%（人間ベースライン超え）。⚠️ EU データレジデンシー付き GPT-5.2・GPT-5.4・GPT-5.4 mini の `service_tier: fast`/`priority` は **2027-01-11** に停止予定（2026-11-18 告知；Standard または GPT-6.2 へ移行）；`gpt-5.4-nano` は **2027-04-01** に停止予定（`→ gpt-6-luna`；[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-5.4 Pro](https://openai.com/) - GPT-5.4 の高精度バリアント。BenchLM 92。
- [GPT-5.3](https://openai.com/) - 2026 年初頭。GPT-5.3 Instant（会話）と GPT-5.3-Codex（コーディング）を含む。⚠️ `gpt-5.3-codex` と `gpt-5.1`（`gpt-5.1-2025-11-13`）は 2026-10-01 に非推奨化、**2027-04-01** に停止予定（`→ gpt-6.2-sol`；[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-5.2](https://openai.com/) - 2025-12 公開。最先端の推論・長文脈・視覚。
- [GPT-5](https://openai.com/index/introducing-gpt-5/) - **2025年8月**。`gpt-5`、`gpt-5-mini`、`gpt-5-nano`、`gpt-5-pro` の API 停止日は **2026-12-11**：2026-12-11 時点で OpenAI の[モデル一覧](https://developers.openai.com/api/docs/models/all)は 4 モデルすべてを **Shut down** と表示する一方、[非推奨一覧](https://developers.openai.com/api/docs/deprecations)では Upcoming に `Deprecated` のまま掲載（後継は `gpt-6.2-sol`、`gpt-6.1-terra`、`gpt-6-luna` および `reasoning.mode: pro` の `gpt-6.2-sol`；なお [API 変更履歴](https://developers.openai.com/api/docs/changelog)のとおりセルフサーブのファインチューニング API は **2026-12-15 に停止済み** — ジョブ作成と履歴取得は終了し、既存の微調整モデル ID は基盤モデル停止まで推論可能）。
- [GPT-4o](https://openai.com/index/hello-gpt-4o/) - テキスト・視覚・音声をネイティブにサポートする Omni モデル。2026-02 に ChatGPT から退役。⚠️ **API は 2026-10-14 に非推奨化**：`gpt-4o-2024-08-06`・`gpt-4o-2024-11-20`・`gpt-4o-mini-2024-07-18`・`gpt-4.1-2025-04-14`・`gpt-4.1-mini-2025-04-14` は **2027-01-14** に停止予定（`→ gpt-6-luna`；[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [GPT-4.5](https://developers.openai.com/api/docs/deprecations) - 📦 過去の研究プレビュー；`gpt-4.5-preview` API は **2025年7月14日**に終了。
- [o3 / o4-mini](https://openai.com/index/introducing-o3-and-o4-mini/) - 2025年4月公開の推論モデル。`o4-mini` は **2026-10-23** に API から停止済み（o3 も 2026-08-26 に ChatGPT から終了）；`o3` と `o3-pro` の API 停止日は **2026-12-11** で、2026-12-11 時点で OpenAI の[モデル一覧](https://developers.openai.com/api/docs/models/all)は両モデルを **Shut down** と表示する一方、[非推奨一覧](https://developers.openai.com/api/docs/deprecations)は Upcoming に `Deprecated` として残置（後継は `gpt-6.2-sol` および `reasoning.mode: pro` の `gpt-6.2-sol`）。
- [Codex CLI](https://github.com/openai/codex) - OpenAI が公開したオープンソースのターミナルコーディングエージェント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenai%2Fcodex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenAI Jalapeño](https://openai.com/index/jalapeno-first-results) - 🆕 ⚡ **2026年8月25日**。OpenAI 自社推論チップの初公開結果。現行モデル向けに高スループット・低レイテンシ。公式 RSS：「industry-leading speed and efficiency in AI inference」。
- [ChatGPT for Teens](https://openai.com/index/chatgpt-for-teens) - 🆕 **2026年8月18日**。ティーン向け ChatGPT。内蔵セーフガード、健全利用機能、保護者向け追加コントロールを強化。
- [フロンティアモデルの Zero Data Retention](https://openai.com/index/offering-zero-data-retention-for-frontier-models) - 🆕 **2026年8月19日**。対象 API 顧客向け ZDR を再確認し、顧客データを保持せず高度な安全検査を行う Private Safety Processing をプレビュー。

### Anthropic

- [Claude Opus 5.6](https://www.anthropic.com/claude/opus) - 🆕 **2026年12月21日（商用 API＆アプリ GA；公開重みなし）**。Claude Platform・AWS・Google Cloud・Microsoft Foundry で提供開始された旗艦モデル（`claude-opus-5-6`、[発表](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[システムカード](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)）。100 万入力／出力トークンあたり **$4 / $20**（キャッシュ読取 **$0.20**；米国限定推論 1.1×）、1M コンテキスト（最大出力上限は発表ページに未再掲）、**思考は常時有効**（無効化はエラー；[思考要約のストリーミング配信は終了](https://claude.com/changelog/thinking-summaries-no-longer-stream)；[構造化出力は厳密スキーマ一致を保証しない](https://claude.com/changelog/structured-outputs-v2)うえ、[`schema_enforcement_failed` 応答も生成出力分が課金される](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)）、直販・クラウド経由とも**[既定でデータ保持が必須](https://claude.com/changelog/claude-opus-5-6-data-retention)**（ZDR 対象外の API リクエストは保持有効化までエラー）、Google Cloud では最大 2.5× 高速な **Fast モード**（**$8 / $40**、Claude Platform 近日提供）に対応。Claude Duet へ順次展開、Enterprise は管理者有効化まで既定オフ、生物・サイバー（Cyber Verification Program の **Defense Access** 層で審査簡素化、Anthropic はサイバー防御の誤検知 60% 以上削減を報告）・限定的 LLM 事前学習研究・暗号セーフガード（フォールバック付き）を追加；12/21 10:00 PT 以前作成の対象有料アカウントは 2027-01-03 16:00 PT まで[最大 2× 利用枠](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)；12/21 に [GitHub Copilot で GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)（ZDR 非加入の Business/Enterprise は既定オフ）。
- [Claude Sonnet 5.6](https://www.anthropic.com/claude/sonnet) - 🆕 **2026年12月21日（商用 API＆アプリ GA；公開重みなし）**。Claude Platform・AWS・Google Cloud・Microsoft Foundry で提供される主力モデル（`claude-sonnet-5-6`、[発表](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[システムカード](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)）。100 万入力／出力トークンあたり **$2 / $10**（プロンプトキャッシュ最大 95%・バッチ 50% 割引；米国限定推論 1.1×）、1M コンテキスト（最大出力上限は未再掲）、**思考常時有効**（[思考要約のストリーミング配信は終了](https://claude.com/changelog/thinking-summaries-no-longer-stream)；[構造化出力は厳密スキーマ一致を保証せず](https://claude.com/changelog/structured-outputs-v2)[`schema_enforcement_failed` 応答も課金対象](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)）、`claude.ai` Free プランの新既定モデル（Enterprise は管理者有効化まで既定オフ；Claude Duet へ展開中；12/21 に [GitHub Copilot で GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)；生物および新暗号セーフガードを追加）。
- [Amazon Bedrock 向け Claude Managed Agents・一元管理・Terraform プロバイダー](https://platform.claude.com/docs/en/release-notes/overview) - 🆕 **2026年12月1日〜11日**。Bedrock 版 Claude Managed Agents（12/1 Beta）、`anthropics/anthropic` Terraform プロバイダー（12/3 Beta）、Enterprise 向け Inference フックファイル検査（12/4）に続き、**12月8日**に組織横断 Admin API キー（`admin.claude.com`）を支える**一元管理（Centralized Management）**が GA となり、**Workload Authorization Grants** のベータも開始（[ドキュメント](https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants)）。**12月9日**には Messages API の非同期ツールおよび Managed Agents の[非同期ツール](https://platform.claude.com/docs/en/managed-agents/async-tools)（Beta）、Compliance API の[コネクタ読み取り](https://platform.claude.com/docs/en/manage-claude/compliance-org-data#read-connectors-and-connector-requests)と Activity Feed の Microsoft Purview MIP 秘密度ラベル（Beta）、[Microsoft 365 書き込みツール](https://claude.com/changelog/microsoft-365-write-tools-turning-on)の `Always ask` 既定有効化（GA）、[Claude Explore](https://claude.com/changelog/explore-is-now-in-beta)（Beta・同僚間アーティファクト共有）を追加。**12月11日**には Compliance API を拡張し、[新プロジェクト体験でのプロジェクト削除](https://platform.claude.com/docs/en/manage-claude/compliance-content-data#delete-a-project-or-file-in-the-new-projects-experience)（リモートセッションも同時削除）に対応。単独アプリの終了：`claude.ai/design` は **2026-12-14 に閉鎖済み**で Claude の Artifacts へ統合（[Claude Design 移行ガイド](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)）、**Claude Science** は **12月15日**に Team/Enterprise 共有付きで Web・デスクトップ版 Claude へ統合され（[解説記事](https://claude.com/resources/articles/claude-science-easier-to-use-and-share)）、単独アプリは **2026-12-16**（Enterprise は **2027-01-08**）に閉鎖（[Claude Science](https://claude.com/changelog/claude-science-moving-into-claude)）。
- [Claude Fable 5.2 / Mythos 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) - 🆕 **2026年11月9日**。claude-fable-5-2 と、検証済み組織向けの claude-mythos-5-2 は 1M コンテキスト、128K 出力、常時オンの適応型思考を備え、100万トークンあたり入力/出力 $8/$40（従来は $10/$50）。破壊的変更: プレフィックス検査はすべてのアカウントで 400 を返し、thinking ブロックは生成したモデルに紐づき、computer_20251124 は Amazon Bedrock 以外で失敗する。**2026年12月8日**：[暗号解読に関する利用ポリシー・セーフガード](https://claude.com/changelog/cyber-safeguards-cryptanalysis)を Opus 5.5・Fable 5.2・Mythos 5.2 に適用。
- [セルフホスト型 Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) - 🆕 **2026年11月12日**。Managed Agents サービス全体（エージェント、セッション、履歴）を自社インフラで運用でき、モデル要求は選択したプロバイダーへ送られる。利用には Anthropic との調整が必要。**2026-12-09**：[エージェント一時停止](https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent)および[ワークロード認可グラント](https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants)（Beta）を追加。
- [Claude message threads（ベータ）](https://platform.claude.com/docs/en/release-notes/overview) - 🆕 **2026年11月2日**。長いエージェントループをより小さなリクエストに分割し、最初のトークンまでの時間を短縮できる。
- [Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5) - 🆕 **2026年10月7日**。Claude の小型モデル（`claude-haiku-5-5`）で、1M コンテキスト、128K 出力、effort パラメーターに対応；100K 以下の入力は 100万 token 当たり入力/出力 $0.10/$0.50、超過分は $0.50/$2.50。移行時の注意：`budget_tokens` は 400 を返し、適応型思考が既定で有効（[リリースノート](https://platform.claude.com/docs/en/release-notes/overview)）。
- [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) - 🆕 **2026年9月28日**。`claude-sonnet-5-5`、100万 token 当たり入力/出力 $2/$10、1M コンテキスト；Anthropic は Sonnet 5 比で出力 30% 以上高速、タスク当たりコスト最大 30% 減と説明。強制ツール使用（`tool_choice` の `any`/`tool`）は 400 を返すため、Sonnet 5 からの移行は検証が必要。
- [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) - 🆕 **2026年9月22日**。`claude-opus-5-5`、100万 token 当たり入力/出力 $4/$20、1M コンテキスト・128K 出力；Anthropic は典型的な負荷で Opus 5 より約 40% 安く、多くの作業で Fable 5.1 に近いとする一方、公表比較の一部では GPT-6 Astra が上回る。思考は無効化できず、Fast モードはリサーチプレビュー。
- [Claude — どの会話からも Cowork](https://support.claude.com/en/articles/12138966-release-notes) - 🆕 **2026年9月16日**。Cowork のタスク、プロジェクト、コネクター、スキルをどの会話からも利用可能に（Pro/Max で段階展開）。デザイン、スライド、ドキュメントは Free を含む全プランで作成でき、Enterprise では管理者が有効化するまでオフ。
- [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/overview) - 低遅延の Claude モデルで、200K コンテキストと最大 64K 出力に対応；2026年10月7日に小型モデル枠は Haiku 5.5 へ交代。**4.5 系 API ライフサイクル**（[非推奨一覧](https://platform.claude.com/docs/en/about-claude/model-deprecations)）：`claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` は Anthropic 運営プラットフォームで **2026-11-30** に終了（Bedrock/Vertex は独自日程；継続提供中の Sonnet 4.6 とは別）；`claude-opus-4-5-20251101` は 2026-11-23 非推奨化・**2027-01-22** 終了予定。
- [Claude Fable 5.1 / Mythos 5.1](https://www.anthropic.com/claude-fable-and-mythos-5-1) - 🆕 **2026年9月1日**。Fable 5.1 は一般提供（`claude-fable-5-1`）；Mythos 5.1 は同一モデルに異なる保護措置を適用し、現在は承認済み米国組織に限定。
- [Claude テキスト電子透かし + コンテンツクレデンシャル](https://www.anthropic.com/news/claude-text-watermark) - 🆕 **2026年8月14日**。Anthropic は今後の Claude モデルにローンチ時点からグローバルで不可視の **SynthID-Text ベースの電子透かし**（Google DeepMind の手法）を追加し、生成画像/ファイル（.png/.jpg/.svg）には C2PA コンテンツクレデンシャルを付与；2026 年 8 月 2 日以前にリリースされたモデルは「今後数か月かけて」対応し、検出 API も提供予定。7 月に EU の透明性行動規範（Code of Practice）に署名したことを受け、EU AI 法への準拠として実装。Anthropic は透かし入りテキストは読者には識別不能だと説明。
- [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) - 🆕 **2026-07-24**。Anthropic 第 5 世代フラッグシップモデル。Fable 5 に迫る性能を大幅に低い価格で提供（入力/出力 100 万トークンあたり $5/$25）。コンテキストウィンドウ 1Mトークン、出力最大 128Kトークン。Claude Max のデフォルトモデル。API: `claude-opus-5`。Anthropic API、Amazon Bedrock、Google Cloud Vertex AI で利用可能。
- [Claude Fable 5 グローバルアクセス復旧](https://www.anthropic.com/news/redeploying-fable-5) - 🆕 **2026-07-01**。米国商務省による輸出管理が 6 月 30 日に解除されたことを受け、Anthropic は Claude.ai、Claude API、Claude Code、Claude Cowork で Fable 5 へのグローバルアクセスを復旧。Amazon が発見したジェイルブレイク手法をブロックする新しい安全クラシファイアを配備（報告された挙動を >99% のケースでブロック）。Pro/Max/Team と一部 Enterprise プランでは 7 月 7 日まで週次利用量の最大 50% まで Fable 5 が追加費用なしで利用でき、以降は利用クレジット経由；AWS、Google Cloud、Microsoft Foundry でのクラウド再有効化も追って実施。Mythos 5 は引き続き米国の審査済みエンティティに制限される。
- [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) - **2026年6月30日**。これまでで最もエージェント性能の高い Sonnet — プランニング、ブラウザ/ターミナルツール利用、以前は Opus クラスのモデルが必要だった水準の自律動作に対応。高エフォート設定ではエージェント検索（BrowseComp）とコンピュータ操作（OSWorld-Verified）で Opus 4.8 に迫る性能を発揮し、Sonnet 4.6 よりもコストパフォーマンスの幅が大きく広がった。Claude.ai の Free/Pro プランの新デフォルトモデルとなり、Max/Team/Enterprise、Claude Code、API（`claude-sonnet-5`）でも利用可能。**2026年8月10日更新**: 入力/出力それぞれ 100 万トークンあたり $2/$10 の導入価格が**恒久化** — 9 月 1 日に予定されていた $3/$15 への値上げは実施されない。Anthropic は Sonnet 4.6 より望ましくない挙動の発生率が低いと報告。
- [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) - **2026-06-09**。Anthropic 初の一般提供 **Mythos クラス**モデル — Opus の上位に位置する能力ティア。ソフトウェアエンジニアリング、ナレッジワーク、ビジョン、科学研究の各ベンチマークで Opus 4.8 を上回る。セーフガード内蔵（サイバー/バイオ系の機微なクエリは Opus 4.8 へ再ルーティングされる場合あり）。入力 $10 / 出力 $50（100 万 token あたり）。Anthropic API、Amazon Bedrock、Google Cloud Vertex AI で利用可。**⚠️ 2026年6月12日にアクセス停止** —— 米国政府の輸出管理指令により、Anthropic は全顧客向けに Fable 5 と Mythos 5 を無効化。**✅ 2026年6月30日に輸出管理が解除され、7月1日にアクセス復旧** —— 新しいサイバーセキュリティクラシファイアを追加（上のエントリ参照、[声明](https://www.anthropic.com/news/redeploying-fable-5)）。**2026年8月7日**：[生物学セーフガードの誤検出を削減](https://www.anthropic.com/news)し、Fable 5 が生物関連クエリで弱いモデルへフォールバックする頻度を下げた。
- [Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) - **2026-06-09**。Fable 5 と同一基盤の Mythos クラスモデルを制限を緩めて提供。米国政府と連携した **Project Glasswing** を通じ、審査済みパートナー（サイバーセキュリティ企業、インフラ事業者）限定で展開。4 月の Claude Mythos Preview の正式後継。**⚠️ 2026年6月12日にアクセス停止**。Fable 5 とともに同一の輸出管理指令の対象（[声明](https://www.anthropic.com/news/fable-mythos-access)）。
- [Claude Opus 4.8](https://www.anthropic.com/claude/opus) - **2026-05-28**。Opus の大規模更新：コードベース規模のマイグレーション、エージェント判断の強化、1 セッションで数百サブエージェントを並列実行する「ダイナミックワークフロー」プレビュー、手動エフォート制御パネル。入力 $5 / 出力 $25（100 万トークン当たり）で Anthropic・Bedrock・Google Cloud・Microsoft Foundry にて提供。**2026-11-30**：`claude-opus-4-8` の `speed: "fast"` が廃止（エラー返却；Opus 4.8 本体は継続し、Fast モードは Opus 5.5 で継続）。
- [Claude Opus 4.7](https://www.anthropic.com/news/claude-opus-4-7) - **2026-04-16 リリース**。高度なソフトウェアエンジニアリング（SWE-bench Verified 87.6%）、ビジョン強化、能動的なコード検証。`/think xhigh` の推論強度に対応。1M トークンコンテキスト。
- [Claude Opus 4.6](https://www.anthropic.com/) - 2026-02 公開。1M トークン、14.5 時間のタスク完了。Arena 会話リーダーボード首位。
- [Claude Sonnet 4.6](https://www.anthropic.com/news/claude-sonnet-4-6) - 2026 年 2 月公開。コンテキストは 100 万トークン。2026 年 12 月 8 日に Free・Pro・Max・Ultra のチャットと Cowork のモデル選択画面から、12 月 17 日に Pro・Max・Ultra の Claude Code のモデル一覧から削除。Anthropic は Sonnet 5.5 への移行を推奨。Team と Enterprise では Claude Code を含めて引き続き利用できる。API は提供中で、終了は早くても 2027 年 2 月 17 日。[プラン別の変更](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector) · [API の提供期間](https://platform.claude.com/docs/en/about-claude/model-deprecations)。
- [Claude Mythos Preview](https://www.anthropic.com/) - 2026-04 招待制研究プレビュー。BenchLM 99（リーダーボード首位）、SWE-bench Verified 93.9%。Project Glasswing パートナー限定。
- [Claude Opus 4](https://www.anthropic.com/news/claude-4) - 2025-05 公開。
- [Claude Sonnet 4](https://www.anthropic.com/news/claude-4) - 2025-05 公開。バランス重視。
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) - ターミナルで動作する Anthropic のエージェント型コーディングツール。モデルは現行の Claude ラインアップ（Opus 5.5・Sonnet 5.5・Haiku 5.5・Fable 5.1）に追随；以前の Opus 4.7 `/think xhigh` の説明は履歴情報。
- [Claude Security](https://www.anthropic.com/) - **2026-05-01** パブリックベータ。Opus 4.7 駆動の企業向けコードベース脆弱性スキャナ —— 信頼度評価・深刻度・再現手順・推奨修正付きパッチを生成。Enterprise ユーザー向け [claude.ai/security](https://claude.ai/security)。
- [Claude Finance Agents](https://www.anthropic.com/news/finance-agents) - **2026-05-05**。Opus 4.7 ベースの金融特化エージェントを 10 種同時公開（pitchbook 作成、KYC、月次決算、ディール選定など）。Claude Cowork プラグイン、Claude Code skill、Managed-Agents の cookbook として配備可能。
- [Claude Finance JV](https://www.anthropic.com/) - **2026-05-04**。Goldman Sachs・Blackstone との 15 億ドル規模の Claude 導入ジョイントベンチャー。Anthropic のエンジニアを中堅ウォール街企業に常駐させる。
- [Claude Managed Agents updates](https://claude.com/blog/new-in-claude-managed-agents) - **2026-05-19**。Managed Agents が複数エージェントの連携、評価基準に基づく成果判定、研究プレビューの dreaming を説明。機能ごとに利用範囲が異なる。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity) - **2026-05-06**。Anthropic が SpaceX の Memphis データセンター Colossus 1（220K+ NVIDIA H100/H200/GB200, 300+ MW）の全利用可能キャパシティを取得し Claude Opus 推論に充てる。Claude Code の 5 時間レート制限を Pro / Max / Team / Enterprise で 2 倍化、Pro / Max でピーク時限も撤廃。
- [Anthropic ↔ AMD（最大 2 GW の Instinct MI450）](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus) - 🆕 **2026-07-22**。Anthropic は AMD Helios ラックスケール構成で AMD Instinct MI450 シリーズ（MI455X）GPU を**最大 2 ギガワット**展開する。EPYC "Venice" CPU、Pensando ネットワーキング、ROCm を組み合わせ、最初の 1 ギガワットは 2027 年前半に稼働開始。AMD は Anthropic へ**最大 50 億ドル**の戦略的出資を約束し、複数年のエンジニアリング協業も行う。既存の MI355X 利用を踏まえたもので、TPU・Trainium・SpaceX Colossus と並ぶ意図的なハード多様化。
- [オープンウェイトモデルに関する Anthropic の立場](https://www.anthropic.com/news/position-open-weights-models) - 🆕 **2026-07-27**。米政府当局が中国製オープンウェイトモデルの禁止を検討しているとの報道に対し、Dario Amodei は「Anthropic はオープンウェイトモデルの禁止を主張したことは一度もない」と明言。危険な能力を持たないオープンウェイトは「公共財」だとし、代わりにチップ輸出管理と密輸取り締まり、産業規模の蒸留への抑止、そして**十分に高性能なすべてのモデル（オープン・クローズド問わず）へのリリース前安全性テストの義務化**を支持する。2026 年のオープン対クローズド論争を追う一次資料。
- [Claude for Legal](https://github.com/anthropics/claude-for-legal) - 🆕 **2026-05-12**。Claude Cowork の上に載せたリーガル型スタック。**20+ の MCP コネクタ**（iManage / NetDocuments / DocuSign / Ironclad / LexisNexis / Westlaw / Harvey / Everlaw / Relativity / CourtListener など）と **12 の実務領域プラグイン**（商事・雇用・プライバシー・製品・コーポレート・AI ガバナンス・訴訟アソシエイト・司法試験対策）を同梱。Word / Outlook / Excel / PowerPoint とネイティブ連携。
- [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business) - **2026-05-13**。Claude Cowork 内の中小企業トグル —— 財務 / オペレーション / 営業 / マーケティング / HR / カスタマーサポートをカバーする 15 個のエージェントワークフローと、QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 へのコネクタ。PayPal 協賛の無料講座と米国 10 都市を回るツアー付き。
- [Anthropic ↔ Gates Foundation $200M](https://www.anthropic.com/news/gates-foundation-partnership) - **2026-05-14**。4 年間 $200M パートナーシップ。助成金 + Claude 利用クレジット + Anthropic エンジニアをグローバルヘルス / ライフサイエンス / 教育 / 農業のプログラムに投入。生まれるツールはすべて無償公開。
- [Anthropic ↔ PwC 提携拡大](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html) - **2026-05-14**。PwC は Claude Code + Claude Cowork のグローバル展開、PwC プロフェッショナル 30,000 名の認定、共同「Agentic Enterprise」センターオブエクセレンスを掲げる —— エージェント構築、AI ネイティブの M&A、財務 / サプライチェーン / HR の再設計に集中。
- [Anthropic ↔ 金融安定理事会（FSB）Claude Mythos ブリーフィング](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb) - **2026-05-18**。Anthropic が G20 レベルの金融安定規制当局に、フロンティアモデル（Claude Mythos）の攻撃的サイバー能力を初めて説明。金融システムリスク評価の予備資料となる。
- [Code with Claude 2026 セッションを YouTube で公開](https://www.infoq.com/news/2026/05/code-with-claude/) - **2026-05-18 公開**。5 月 6 日開催の開発者カンファレンス全セッションをアーカイブ公開：Claude Code のロードマップ、Claude Developer Platform のアップデート、Managed Agents の dreaming とマルチエージェントオーケストレーション、パートナー展開事例。
- [Widening the conversation on frontier AI](https://www.anthropic.com/news/widening-conversation-ai) - **2026-05-19**。宗教 / 哲学 / 先住民伝統など「智恵の伝統」とフロンティア AI 安全を話し合うための枠組みを公開。パブリックエンゲージメントシリーズの一環。
- [Bristol Myers Squibb ↔ Anthropic Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) - **2026-05-20**。BMS が Claude Enterprise を 30,000+ 名の社員の共通インテリジェンス基盤として採用し、創薬・開発・デリバリーの全工程にエージェント化 Claude を組み込む。世界トップ 5 製薬企業で初めての公社規模での Claude 全社展開。

### Google DeepMind
- [Gemini API エージェント更新（ツール検索・会話中指示・SSD キャッシュ）](https://aistudio.google.com/docs/changelog) - 🆕 **2026年11月19日〜12月11日**。Interactions API にオンデマンドツール検索（リモート MCP `defer_loading` 対応、11/19）、キャッシュを保持する[会話中システム指示](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)（12/3 プレビュー）、追加保管料なしの Gemini 4 向け 12 時間暗号化 SSD 暗黙キャッシュ（12/4）を追加。**12月11日料金予告**：**2027-01-12** より全 Gemini 4 モデルでキャッシュ書き込みがサービスティア基本入力単価の **1.25×** となり、95% 読み取り割引（`0.05×`）の既定最小 TTL は **5 分**へ変更；リクエスト単位で `cache_control` によるオプトアウトが可能で、Gemini 4 の明示的キャッシュ非対応は継続（[キャッシュドキュメント](https://aistudio.google.com/docs/caching)）。
- [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) - 🆕 **2026年12月16日（[Fairwind Beacon](https://deepmind.google/fairwind-program/) 審査制限定提供、GA なし；商用・公開重みなし）**。脆弱性発見・悪用検証・自動パッチ・マルウェア解析・企業 SecOps 向けの Google DeepMind フロンティアサイバー防御モデルで、承認された重要インフラ事業者・同盟国政府・審査済み研究者に限定提供；API 料金は 100 万トークン当たり入力 **$6 / 出力 $30**；Google 報告値は SEC-bench Pro **92.2% pass@1**、SRE-Bench **99.2%**、ExploitBench PLUS Chrome ACE **63.5%**、CodeMender 経由 Chromium で競合比 **5 倍**の検証済み脆弱性（うち **140 件の未知欠陥**、97% 超で高品質パッチ）を検出し、今後 CodeMender や Wiz Red Agent へ展開予定。
- [Gemini Live 1＆Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) - 🆕 **2026年12月16日（Free／Paid 両枠提供；暗黙コンテキストキャッシュ 95% 割引）**。Gemini API のリアルタイム音声・映像対話モデル：**[Gemini Live 1（`gemini-live-1`）](https://aistudio.google.com/docs/models/gemini-live-1)**（Live Interactions API WebRTC/WebSocket・`BidiGenerateContent`・Gemini モバイルアプリで GA；70 超言語・2,000 超プリセット音声・可変 `thinking_level`；AA Speech-to-Speech Index 3 位、ベンダー引用）および **[Gemini Live Duplex 1（`gemini-live-duplex-1`）](https://aistudio.google.com/docs/models/gemini-live-duplex-1)**（Live Interactions API WebRTC/WebSocket `v1beta`；1 FPS カメラ／画面を見ながら聞き・非同期思考し・同時に話す単一時間軸の全二重モデルで自然な相槌や割り込みに対応；英語主最適化・2,000 超音声・段階的同時セッション上限・常時待ち受け用途非推奨；AA Speech-to-Speech Index 1 位＆Hume Real World VoiceEQ 首位、ベンダー引用；`gemini-4-live` は終了予定なしで継続稼働）。
- [MedGemma 2 (26B-A4B / E4B)](https://huggingface.co/google/medgemma-2-26B-A4B-it) - 🆕 **2026年12月1日（重み）**。Google の Gemma 4 派生医療向けオープンウェイトモデル（26B-A4B MoE およびエッジ向け E4B）。Hugging Face 上で Google Health AI 専用ライセンスへの同意が必要。
- [Gemini 4 Live / Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) - 🆕 **2026年12月2日**。音声対話とリアルタイム翻訳のモデル。Google AI Studio と Gemini Live API に展開中。Google は Gemini 4 Live の最初の音声までの時間を Gemini 3.8 Live 比で 0.39 秒に短縮し、Live Translate は 70 以上の言語と 2,000 超のプリセット音声に対応するとしている。告知に API 価格はない。**2026年12月14日コンシューマーアプリ強化**：Gemini 4 Live で動作する [Gemini Live](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)（Android/iOS の 70 超言語で無料展開；18 歳以上、対応環境依存）が会話中の並列タスク処理、カメラ・画面入力からの Docs/Sheets 作成、通話終了後のバックグラウンド完了に対応（Google 報告では 6 か月で日次利用者倍増・音声応答 30% 超高速化）。
- [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) - 🆕 **2026年11月18日**。Carbon と Hydrogen の間に位置するフロンティアモデルで、エンドツーエンドのソフトウェアエンジニアリング、知識作業、科学向け。1M コンテキストで入力/出力 $3/$15、キャッシュ入力 $0.15。Gemini API、法人向け Gemini、Antigravity、有料プランの Gemini アプリで提供。
- [Gemini Helium（`gemini-helium`）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) - 🆕 **2026年12月18日（商用 API GA；公開重みなし）**。高負荷ワークロード・並列サブエージェント・複雑な日常作業向けに `gemini-4-hydrogen` の後継として登場し、同一の標準均一料金 **$1.50/$7.50**/1M トークンを維持（暗黙キャッシュ読取 `$0.075`、明示キャッシュ非対応；Batch/Flex `$0.75/$3.75`；Priority `$2.70/$13.50`；[AI Studio 文書](https://aistudio.google.com/docs/models/gemini-helium)・[モデルカード](https://deepmind.google/models/model-cards/gemini-helium/)［知識基準 2026 年 3 月］・[Gemini platform 文書](https://docs.cloud.google.com/gemini/platform/models/gemini/helium)）。統合 1,048,576 トークン窓（AI Studio・Gemini platform 文書は既定/単一セグメント上限 `65,536` トークン、モデルカードは既定同期出力 `128K` と記載；バックグラウンド長デコードで最大 1M）、5 段階思考レベル（`minimal`/`low`/`medium`/`high`/`xhigh`、`thinking_budget` は HTTP 400）、既定 `"auto"` エージェント動画理解、Computer Use、コード実行、関数呼び出し、検索/マップグラウンディング、構造化出力に対応（Live API・画像生成・音声生成は非対応）。AI Studio Free/Paid・Gemini アプリ・Google Workspace・Google Antigravity・GitHub Copilot GA に展開、Gemini platform では対象地域の認証済み企業顧客向け提供（Google 報告で Hydrogen 比出力トークン 40% 超削減、Extra High で AA Intelligence Index v5.1 スコア 55；DeepMind の 12/22 [ポストトレーニング Q&A](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) は Helium が Gemini アプリの新エージェントおよび AI Pro/Ultra 向け検索 AI Mode の既定モデルとなったと明記し、Google 社内コーディング検証で medium 思考時の推定コスト約 20〜30% 削減・開発者による編集取消 40% 減を報告）。
- [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) - 🆕 **2026年11月12日**。日常的なコーディングとエージェント作業向けの高速 Gemini 4 層。1M トークン窓全体で $1.50/$7.50 の均一価格で、Google は既定の思考レベルで Gemini 3.8 Flash の約 2.5 倍速いとしている。2026年12月18日に同価格の `gemini-helium` が後継となったが、`gemini-4-hydrogen` も停止日未公表のまま稼働継続。
- [Gemini Decision 2](https://aistudio.google.com/docs/models/gemini-decision-2) - 🆕 **2026年12月15日（Google AI Studio で GA、Gemini for business でパブリックプレビュー）**。Decisions API（`v1beta`）専用のマルチモーダル判定モデル（`gemini-decision-2`）。最大 262,144 トークンの共有テキスト・画像・音声・動画・PDF 入力に対し、1 回のプリフィルで最大 1,000 件の独立した型付き設問（`noul` 全範囲 `[0, 1]` 確率、`choice` 2〜255 択、`score` 2〜255 段階ルーブリック＋分散考慮信頼度）を出力トークンゼロで評価。入力 100 万トークン **$0.10** / 出力 `$0`、Decision 1 より高速で Artificial Analysis Decision Index スコア 79（+13 点、[ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)、ベンダー引用）。
- [Gemini Decision 1](https://aistudio.google.com/docs/decisions-api) - 🆕 **2026年11月11日**。`gemini-decision-1` と Decisions API は、テキスト・画像・音声・動画・PDF に対する二値・分類・ルーブリック判定を出力トークンゼロで返す（[変更履歴](https://aistudio.google.com/docs/changelog)）；公開時の該当行に料金記載はなし。
- [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) - 🆕 **2026年11月10日（GA）**。長期的なエージェント作業、複雑なコーディング、科学推論、サイバーセキュリティ向けの Gemini 4 フロンティアモデル。導入価格 $2/$10 は 2026-11-30 で終了し、**2026-12-01** からの標準有料料金は 100万トークン当たり入力/出力 **$4/$20**（キャッシュ入力 $0.20）。**2026-12-15** より既存プロジェクトの `gemini-4-argon` リクエストはここへ自動転送されている（[非推奨情報](https://aistudio.google.com/docs/deprecations)）。
- [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) - **2026-12-01 非推奨・2026-12-15 自動転送確認済み**。2026-09-30 に [Fairwind Program](https://blog.google/innovation-and-ai/technology/safety-security/fairwind-program/) 向けに発表され、Gemini API では 2026-10-13 に GA（1M 出力上限）。[AI Studio 非推奨情報](https://aistudio.google.com/docs/deprecations)にて **2026-12-15** 時点の切替を確認済み：Google AI Studio の選択肢から除外され、既存プロジェクトの `gemini-4-argon` リクエストは Carbon 料金（$4/$20）で `gemini-4-carbon` へ自動転送される。
- [Gemini 3.8 Live / Live Extended Thinking](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) - 🆕 **2026年9月15日**。Live API 向け音声対音声モデル（`gemini-3.8-live`、`gemini-3.8-live-extended-thinking`）で、Search Live・Gemini Live・Google Workspace でも使用；Google の[非推奨表](https://aistudio.google.com/docs/deprecations)では `gemini-live-1` を推奨後継とし、停止日は未発表。
- [Gemini 3.8 Flash TTS / Flash-Lite TTS](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/) - 🆕 **2026年9月22日**。一般提供の音声合成モデルで、Voices エンドポイント、ボイスデザイン、同意確認付きの音声複製に対応；`gemini-3.8-flash-tts` および `gemini-3.8-flash-lite-tts` はプレビュー版 `gemini-3.1-flash-tts-preview`・`gemini-2.5-flash-preview-tts`・`gemini-2.5-pro-preview-tts` の後継（3 モデルとも最新[非推奨表](https://aistudio.google.com/docs/deprecations)で停止予定日が 2026-12-18 から **2027-01-30** へ延長、2026-12-18 夜時点も Preview models 欄のまま）。
- [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) - 🆕 **2026年9月**。安定版 `gemini-3.8-flash` はテキスト・画像・音声・動画・PDF入力、1,048,576入力 token、65,536出力 token、関数呼び出しに対応。
- [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) - 🆕 **2026年8月13日**。Google の新しい「最も知的なワークホースモデル」（コーディング・エージェント向け）— 3.6 Flash からわずか 3 週間後、いまだ未リリースの 3.5 Pro より先に出荷。FrontierCode 1.1 43.6%（3.6 Flash は 34.4%）、DeepSWE v1.1 65.3%（同 49.0%）。導入価格は **2026 年 12 月 31 日まで入力/出力 100 万トークンあたり $0.75/$3.75**（以降 $1.50/$7.50）。AI Studio、Android Studio、Antigravity、Gemini Enterprise Agent Platform で利用可能；AI Pro/Ultra 加入者向け Gemini Spark を駆動。
- [Gemini 3.6 Flash](https://github.com/google-gemini/cookbook) - 🆕 **2026-07-21**。Google の Flash 層 —— 複雑な agentic およびマルチモーダルタスクでより強力で、**トークン使用量を削減しつつ 3.5 Flash より低価格**。API id `gemini-3.6-flash`。公式 Gemini API cookbook に thinking モードガイドと共に記載。2026 年 8 月 13 日に 3.7 Flash が最上位 Flash 層を引き継いだ。
- [Gemini 3.5 Flash-Lite](https://github.com/google-gemini/cookbook) - 🆕 **2026-07-21**。3.5 ファミリーで最速・最低コストのモデル。高スループット実行で従来の Flash-Lite 世代を上回る。API id `gemini-3.5-flash-lite`。現在最も安い Gemini 層で、新規構築では 3.1 Flash-Lite より優先。
- [Gemini 3.1 Pro (preview)](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-pro-preview) - マルチモーダル入力と1M文脈に対応する推論プレビュー；提供状況と上限はエンドポイントごとに確認。
- [Gemini 3.5 Pro (announcement)](https://ai.google.dev/gemini-api/docs/models) - ⚠️ **2026-09-08**確認の公開Gemini APIカタログにGemini 3.5 Proは掲載されていない；発表から提供済み・料金・文脈長を推測しない。
- [Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) - **2026-06**。テキスト・画像・音声をシングルパスで処理する**統合エンコーダレスアーキテクチャ**を採用した新型マルチモーダルオープンモデル。16GB VRAM でのローカル動作を想定。
- [DiffusionGemma](https://www.marktechpost.com/2026/06/10/google-ai-releases-diffusiongemma-a-26b-moe-open-model-using-text-diffusion-for-up-to-4x-faster-generation/) - **2026-06**。**テキストディフュージョン（拡散）アーキテクチャ**により、自己回帰型モデルと比べて生成速度が最大 **4 倍**速い 26B の MoE オープンモデル。

- [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。Gemini App と Google 検索 AI Mode の新しいデフォルトモデル。公式によると出力トークン速度は同類のフロンティアモデルより **約 4 倍高速**、主要ベンチマークで Gemini 3.1 Pro を上回る。Gemini 3.5 Pro は 6 月公開予定だったが延期（上記参照）。
- [Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。Google DeepMind の AGI を見揮えた新しい**ワールドモデル**ファミリー。Omni Flash は**任意の入力から任意のモダリティを生成**（まずビデオから、画像とテキストは順次拡張）でき、Gemini Robotics / Genie の路線を受け継ぐ。
- [Gemini 3.1 Pro](https://deepmind.google/technologies/gemini/) - 2026-02 公開。BenchLM 94、GPQA Diamond 94.3%（世界記録）、ARC AGI2 77.1%。フラッグシップ価格 `$2/1M tokens`。
- [Gemini 3.1 Flash Live](https://deepmind.google/technologies/gemini/) - 2026-04。音声アシスタント・対話エージェント向けリアルタイムマルチモーダルストリーミング。低遅延・長文脈。
- [Gemini 3.1 Flash-Lite (GA)](https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-flash-lite-is-now-generally-available) - **2026-05-08**。Gemini API / AI Studio / Vertex AI で一般提供開始。Gemini 3 ファミリーで最も高速かつコストパフォーマンスの高いモデル —— コード補完、リアルタイム UX、エージェント型開発ツール向け。Gemini 2.5 Flash 並みの品質を大幅に低いコストで提供。
- [Gemini Omni Flash ・ 会話型ビデオ編集をロールアウト](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm) - **2026-05-28**。Omni Flash が消費者向けに Gemini App、**Google Flow**、**YouTube Shorts** に順次展開・編集エンジンとして、テキスト / 音声 / 画像 / 音響のプロンプトでシネマ風ズーム、背景入れ替え、天候変更などを実行し、従来のノンリニア編集ソフトを不要にする。
- [Gemini Spark（24/7 パーソナル AI エージェント）](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。クラウド上で 24/7 動作し、まず Gmail / Chat とネイティブ連携した上で、MCP を介して ~30+ のサードパーティツール（Adobe / Dropbox / Uber など）に拡張。Google AI Ultra 加入者限定。
- [Google AI Ultra（$100/月）](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 — Google I/O 2026**。開発者・クリエイター・ヘビーユーザー向けの新たなコンシューマーサブスクリプション最上位ティア。Gemini Spark、最高 Gemini 3.5 クオータ、さらに今後公開予定の Gemini 3.5 Pro をアンロック。**2026年12月9日〜2027年1月9日（パイロット）**：個人向け Google AI Ultra 加入者（`@gmail.com` 個人アカウントとファミリー管理者限定；共有ファミリーメンバー・AI Pro/Plus・Workspace・Education・Business 向け Ultra は対象外）は、7 つの対象[サードパーティ製コーディングエージェント](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)内で Antigravity や Gemini アプリの枠を消費しない独立の推論専用月間枠として Gemini 4 モデルを利用可能。
- [Gemini 3.1 Flash / Flash Lite](https://deepmind.google/technologies/gemini/) - 高スループット用途向けの高速・低コストモデル。
- [Gemma 4 family](https://huggingface.co/google/gemma-4-31B-it) - Apache-2.0 の公開重みマルチモーダル系列：E2B・E4B・12B・26B A4B・31B；名称は Gemma であり、公開版 Gemini 4 ではない。
- [Gemini 2.5 Pro / Flash](https://deepmind.google/technologies/gemini/) - 2025年6月 GA（1M コンテキスト）。**2026-12-01** 以降、`gemini-2.5-pro` は `gemini-3.8-flash` へ、`gemini-2.5-flash` は `gemini-3.5-flash-lite` へ各モデルの料金で自動転送される（`gemini-2.5-flash-lite` は継続提供；`thinking_budget` とサンプリング引数は非継承）。
- [Gemma 4 31B](https://github.com/google-deepmind/gemma) - 2026-04。GPQA Diamond 84.3%。デバイス推論用の強力なオープンウェイト代替。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-deepmind%2Fgemma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Gemma 3](https://github.com/google-deepmind/gemma) - 前世代のオープンモデルファミリー。
- [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) - 🆕 **2026年11月10日**。双腕ロボットから全身ヒューマノイドまで制御する Google DeepMind の最新 VLA モデル（200 以上のタスクで評価、メルセデス・ベンツ生産ラインで Apptronik Apollo 2 と実証実験を実施；パートナー向け提供）。
- [Gemini Robotics ER 2](https://ai.google.dev/gemini-api/docs/robotics-overview) - 🆕 空間理解とロボットのツール連携向け現行プレビュー（終了した ER 1.6 の後継）。**2026年12月8日**：グローバル Gemini Live API に `gemini-robotics-er-2-streaming-preview` を追加（[リリースノート](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)）。永続セッションでカメラ映像・音声・テキストを連続送信し関数呼び出しを受け取れる。

### Meta

- [Muse Image 2＆Muse Video 2](https://research.meta.ai/blog/muse-video2-and-image2) - 🆕 **2026年12月15〜16日（商用ホスト型 API GA＆一般展開；公開重みなし）**。Meta Model API・Muse Code・Muse アプリで提供開始された Meta Superintelligence Labs の第 2 世代メディアモデル（`muse-image-2.0`・`muse-video-2.0`；[開発者ブログ](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)）。**Muse Image 2** はテキスト＋最大 10 枚の参照画像から OpenAI 互換 `/v1/images/generations`・`/v1/images/edits` で生成／編集、**Muse Video 2** はテキスト・画像・動画・音声から 6 比率（`21:9`〜`9:16`）の 4〜30 秒 720p 音声付き動画を非同期 `POST /v1/videos` で生成（出力保持 30 日）。
- [Muse Ember 1.1](https://dev.meta.ai/docs/muse-ember) - 🆕 **2026年12月8日**。高頻度エージェント実行・コーディング向け Meta モデル（`muse-ember-1.1`）。Meta Model API と Muse Code で **GA**（12/8〜12/15 無料期間は 12/15 終了；標準従量課金は 100 万トークン当たり入力 **$0.07** / キャッシュ **$0.002** / 出力 **$0.35**・長文割増なし、1,048,576 コンテキスト / 最大 524,288 出力、テキスト・画像・動画・音声・PDF 入力、推論強度 `minimal`〜`max`；[料金](https://dev.meta.ai/docs/pricing-rate-limits) ・ [ブログ](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1)）、および Google Cloud Gemini Enterprise Agent Platform で **Preview** 提供（`meta/muse-ember-1.1`、[リリースノート](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)）。
- [Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) - 🆕 **2026年10月15日（公開重み）**。Meta Superintelligence Labs の承認ゲート付き公開重みスパース MoE マルチモーダルエージェント／コーディングモデル（**総 816B / 稼働 42B**、1,048,576 コンテキスト、100 超言語のテキスト・画像・音声・動画入力→テキスト出力；BF16 約 1.65 TB［8× B300］＆ [NVFP4](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4) 約 537 GB［4 GPU Blackwell］、[ドキュメント](https://dev.meta.ai/docs/muse-spark-open)）。非 OSI 独自の **Muse Model License**（HF 手動ゲート、「Built with Muse Spark Open」表示義務・利用規約遵守、直近 12 か月総売上 2,000 万ドル超の MaaS 提供者は別途書面契約が必要）。
- [Muse Wonder / Muse Wonder Full](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/) - 🆕 **2026年10月12日**。Active Memory と Active Focus を備える Meta のフロンティアエージェント推論モデル。Meta Model API で **GA**（`muse-wonder-1.0` 標準モード、100 万トークン当たり入力 **$4.00** / キャッシュ **$0.20** / 出力 **$20.00**・長文割増なし；[料金](https://dev.meta.ai/docs/pricing-rate-limits)）、Muse Code では Muse Wonder Full を提供。
- [Muse Spark 1.3](https://research.meta.ai/blog/introducing-muse-spark-1-3) - 🆕 **2026年9月2日**。Agent とコーディングを強化し、max 推論を含め Muse Code と Meta Model API で提供；公開時点では重み公開がロードマップ段階であり、その後 10 月 15 日に **Muse Spark Open** として公開された。
- [Meta Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07**。Meta Superintelligence Labs の最も高度な画像生成モデル — Web 検索、コード実行、自己修正などの推論ステップを経てから画像を生成する「エージェント型」モデル。Meta AI アプリ、Instagram Stories（米国）、一部の国の WhatsApp で展開（Facebook は近日対応）。なお、他ユーザーの公開 Instagram プロフィール画像を利用できる物議を醸した機能は、フィードバックを受けて 7 月 10 日に追加後撤回された。
- [Muse Spark 1.1](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) - 🆕 **2026-07-09**。Meta Model API の新しいパブリックプレビューを介して提供される、エージェントタスク向けマルチモーダル推論モデル。オープンソースの Llama ラインと並行した、独自の収益重視モデルへの戦略的シフトを示す。
- [Meta Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07（プレビュー）**。Muse Image と同じ基盤技術で構築された動画生成モデル。テキスト→動画部門で Arena 第 3 位。Muse Image の発表と同時にプレビュー公開 —「クリエイターと Meta AI に近日提供」。
- [Muse Spark 1.2 + Muse Code（ベータ）](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) - 🆕 **2026年8月5日**。**Muse Code** は MSL のターミナルコーディングエージェント（非同期バックグラウンドエージェント、リプレイ再現可能なローカルイベントログ、`/plan` / `/grill` / `/goal` スキル）で、新しい **Muse Spark 1.2** が駆動 — リポジトリ全体の生成と長期ホライズンのコーディングでトレーニングされたモデル。Spark 1.2 は Meta Model API でも提供され、グローバルアクセスが拡大。
- [Muse Glimmer 1.5 (30B)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) - 🆕 **2026年12月（12月18日公開確認；2026-08-10 の [Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B) 後継）**。Meta Superintelligence Labs の Apache-2.0 密結合 約 29.6B ローカルエージェント・コーディングモデル（約 1.8B ViT-G/14 知覚エンコーダ含む；テキスト／画像／動画入力・テキスト出力、音声非対応；**1M+ コンテキスト**、既定推論 `xhigh`、知識カットオフ 2026-02-28；[ドキュメント](https://dev.meta.ai/docs/muse-glimmer)）。BF16（約 59.6 GB）・QAD INT4・NVFP4・GGUF・約 2.8B DFlash-2 ドラフタ、および Apache-2.0 専用エンジン [`muse-inference`](https://github.com/meta-models/muse-inference)（プレリリース `v0.1.0rc6` のみ、GA 未到達）を提供；Meta 報告で Artificial Analysis Intelligence Index v5.0.2 は **34**（Glimmer 1.0 は 6）、DeepSWE v1.1 は **74.1**（ベンダー報告）。
- **Llama 5** — ❌ **存在しない。2026-07-30 の検証により本リストから削除。** 「Llama 5、600B 超、2026-04-08」という記述は AI ニュースアグリゲータや LLM の検索要約で広く拡散し、本リストにも掲載されていた。しかし裏付けが取れない: Hugging Face の `meta-llama` Organization に **Llama-5 の重みは一つも存在しない**（Llama 系の最新アップロードは 2025-05 の Llama-4-Maverick）。Wikipedia の Llama 項目は「最新バージョンは 2025 年 4 月にリリースされた Llama 4」と記し、**2026 年 4 月に Muse Spark が Llama の後継となった**と述べている。Meta が重みまたは公式発表を出すまで、「Llama 5」の主張は未検証として扱うこと。実際に出荷したものは上記 [Muse Spark](#meta) を参照。
- [Muse Spark](https://ai.meta.com/blog/introducing-muse-spark-msl/) - **2026-04-09**。Meta Superintelligence Labs (MSL) の最初のモデル。ネイティブマルチモーダル推論で Meta AI アプリ・スマートグラス・Facebook / Instagram / WhatsApp / Messenger の機能を駆動。
- [Llama 4 Scout](https://llama.meta.com/) - 109B 総 / 17B アクティブ、16 専門家 MoE、10M トークン、マルチモーダル。単一 H100 で動作。
- [Llama 4 Maverick](https://llama.meta.com/) - 400B 総 / 17B アクティブ、128 専門家、1M コンテキスト。マルチモーダルで GPT-4o を上回る。
- [Llama 4 Behemoth](https://llama.meta.com/) - 2T パラメータ（288B アクティブ）。Meta のフロンティア、トップクローズドソースに対抗。
- [Llama 3.3 70B](https://llama.meta.com/) - 強力な命令追従と推論、Llama Community License。

### Sakana AI

- [Sakana AI Applied Research Lab](https://sakana.ai/applied-research-lab/) - 🆕 **2026年11月24日**。マルチエージェントおよび進化的 AI 研究を現実の複雑系へ適用する東京の応用研究ラボ（計算金融・経済学プログラムから開始）。別途、独自ソブリン基盤モデル *Sawara Small* のロードマップも提示（2026年末に事前学習開始、2027年春の重み公開を目標；未リリース）。
- [Sakana Namazu](https://console.sakana.ai/models) - 日本語特化 LLM の API ID は `sakana-namazu-v1.0`；`sakana-namazu` は現行版を指すエイリアス。**2026年11月25日**、Sakana AI は経産省・NEDO GENIAC の下で NVIDIA Nemotron 3 Nano を継続事前学習・事後学習した 30B 日本語推論モデル **[Sakana Namazu Small](https://sakana.ai/namazu-small/)** を発表（オンプレミス配備予定、ベンチマークはベンダー報告）。**2026年12月2日**、公式無料モバイルアプリ **[Sakana AI アプリ](https://sakana.ai/sakana-ai-app/)** を 8 か国・地域（日本・米国・カナダ・豪州・NZ・台湾・韓国・シンガポール）の iOS/Android で公開し、Sakana Chat（`Sakana Fugu`・`Sakana Namazu`）を提供。
- [Sakana RL Conductor](https://venturebeat.com/orchestration/how-sakana-trained-a-7b-model-to-orchestrate-gpt-5-claude-sonnet-4-and-gemini-2-5-pro) - **論文 2026-04-27 / Fugu ベータ 2026-04 末～2026-05 初**。Qwen2.5-7B をベースに強化学習で訓練された 7B のオーケストレーター、GPT-5 / Claude Sonnet 4 / Gemini 2.5 Pro などにサブタスクを振り分ける。LiveCodeBench 83.9% / GPQA-Diamond 87.5% で SOTA、1 クエリ平均 ~1.8K トークンと他マルチエージェントアンサンブルより大幅に安い。
- [Sakana Fugu / Fugu Ultra](https://console.sakana.ai/models) - `fugu`・`fugu-ultra-v1.1`・従量課金の `fugu-cyber-v1.0` を提供するモデル編成 API；OpenAI Responses と Anthropic Messages に互換。**2026年12月11日**、Sakana AI と日立製作所は鉄道・エネルギー・製造向けフィジカル AI の安全な社会実装に向けた[戦略的アライアンス](https://sakana.ai/hitachi-sakanaai/)を締結し、`Sakana Fugu Cyber` と日立の OT 知見を組み合わせたサイバー防御（人間の専門家による最終承認付き）およびソブリン AI 向け国産小型モデル `Sakana Sawara`（2027 年春予定）の検証を発表。**2026年12月15日**には次世代マルチモデル編成モデル **[Fugu Max v2](https://sakana.ai/sakana-code-release/)**（API GA、100 万トークンあたり**入力 $1.00 / 出力 $4.50 / キャッシュ $0.10**）を公開し、Sakana Code の既定バックエンドとして採用。

### Preferred Networks (PLaMo)

- [PLaMo 3.1 Prime](https://www.preferred.jp/ja/news/pr20261027) - 🆕 **2026年10月27日（GA）**。Preferred Networks が国内フルスクラッチ開発した日本語フラッグシップ基盤モデル。リアルタイム Web 検索、自律型 Deep Research（計画・多ソース収集・分析・出典付きレポート生成）、推論/非推論ハイブリッドモードを備え、PLaMo Chat・API・オンプレミス/閉域環境で提供。⚠️ 運用注記（**2026-12-11 / 2026-12-14**）：PFN の[第1報](https://www.preferred.jp/ja/news/pr20261211)は第三者による不正アクセスを確認し Preloca と Preferred Computing Platform（PFCP）を緊急停止；**2026年12月14日**の[第2報](https://www.preferred.jp/ja/news/pr20261214)は顧客情報を含むソースコードおよびファイルの一部の漏えい・漏えい可能性を認めつつ、商用サービス環境への侵入は引き続き PFCP と Preloca（停止継続）に限定され、PLaMo を含む他の商用サービスは監視強化の上で提供継続と発表。
- [PLaMo 3 Translate](https://www.preferred.jp/ja/news/1858) - 🆕 **2026年12月8日（8B API 提供開始）**。Preferred Networks の 53 言語対応翻訳特化 LLM 系列（`0.8B`/`2B`/`8B`/`31B`）。ホスト型 8B API および [Hugging Face 公開重み](https://huggingface.co/pfnet/plamo-3-translate-8b)を非 OSI の PLaMo Community License で提供。
- [PLaMo 3.0 Fin](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct) - 🆕 **2026年11月9日**。日本の金融実務向けに推論と関数呼び出しを備えた公開重み 8B SLM（`plamo-3-8b-fin-instruct`）。オンプレミス・閉域クラウド展開に対応、PLaMo Community License（[発表](https://www.preferred.jp/ja/news/pr20261109)）。

### SB Intuitions (Sarashina)

- [Sarashina3.2v nano thinking](https://www.sbintuitions.co.jp/blog/entry/2026/12/03/123347) - 🆕 **2026年12月3日**。ソフトバンク子会社 SB Intuitions の日本語特化マルチモーダル思考 LLM（画像＋テキスト入力、32K コンテキスト）。無料ベータの `sarashina.ai` OpenAI 互換 API で提供（プロプライエタリ、API 専用）。
- [Sarashina3.2 mini thinking](https://www.sbintuitions.co.jp/blog/entry/2026/10/29/133000) - 🆕 **2026年10月29日**。128K コンテキスト・可変 `reasoning_effort`・関数呼び出しに対応する日本語思考 LLM。無料ベータの [sarashina.ai API](https://docs.sarashina.ai/models) で提供（プロプライエタリ、API 専用）。

### Rakuten AI

- [Rakuten AI 3.0 / 3.0.1](https://huggingface.co/Rakuten/RakutenAI-3.0.1) - 🆕 **2026年3月17日（3.0）/ 2026年11月4日（3.0.1）**。経済産業省・NEDO の GENIAC 事業の下、DeepSeek-V3-0324 を基盤に日本語最適化した約 700B パラメータの MoE モデル。Apache-2.0 オープンウェイトだが Hugging Face でアクセス申請制・EU 地域制限あり（`extra_gated_eu_disallowed: true`；[発表](https://global.rakuten.com/corp/news/press/2026/0317_01.html)）。

### NII LLM-jp & ELYZA

- [NII LLM-jp-4・ELYZA-Thinking-1.0](https://elyza.ai/news/2026/10/02/rsiresearch) - 🆕 **2026年3月〜10月**。NII LLMC がスクラッチ学習した日本語・英語・コード基盤モデル（`llm-jp-4-33b-base`・`llm-jp-4-32b-a3b-base`）と、ELYZA による推論・ツール呼び出し事後学習モデル（[ELYZA-Thinking-1.0-llm-jp-4-33b](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-33b)・[32b-a3b](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-32b-a3b)）の Apache-2.0 オープンウェイト群。

### NTT

- [NTT tsuzumi 2](https://group.ntt/jp/newsrelease/2026/05/19/260519a.html) - 🆕 **2026年5月19日・11月12日・12月15日**。1 GPU オンプレミス運用を想定したプロプライエタリ日本語企業向け LLM。2026 年 5 月に図表入り日本語ビジネス文書の視覚理解を追加し、[2026年11月12日](https://group.ntt/jp/newsrelease/2026/11/12/261112a.html)には少量文書から学習データを自動生成するチューニング技術を発表。[2026年12月15日](https://www.ntt.com/about-us/press-releases/news/article/2026/1215.html)には NTT ドコモビジネスが大阪府福祉部と外部サーバー／API へ一切データ送信しないローカル GPU 行政審査請求事務支援 AI エージェント実証を開始。

### 東京科学大学（Swallow LLM）

- [Swallow LLM（GPT-OSS-Swallow・Qwen3-Swallow）](https://swallow-llm.github.io/gptoss-swallow.en.html) - 🆕 **2026年2月（公開重み GA、Apache-2.0）**。東京科学大学と産総研（AIST）による日本語・英語バイリンガル推論 LLM 系列：`GPT-OSS-Swallow`（20B/120B v0.1、[HF 120B](https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-120B-RL-v0.1)）および [Qwen3-Swallow](https://swallow-llm.github.io/qwen3-swallow.en.html)（8B/30B-A3B/32B v0.2、[HF 30B-A3B](https://huggingface.co/tokyotech-llm/Qwen3-Swallow-30B-A3B-RL-v0.2)）。

### NEC（cotomi）

- [NEC cotomi v3](https://jpn.nec.com/press/202603/20260309_03.html) - 🆕 **2026年3月9日（プロプライエタリ）**。デジタル庁の政府共通生成 AI 環境（ガバメント AI「源内」）における国内開発 LLM 試用公募で選定された NEC の日本語特化エンタープライズ・ソブリン LLM。

### Noetra（経産省 / NEDO FRONTia）

- [Noetra（`Noetra-110B`＆`Noetra-226B-A20B`）](https://www.noetra.co.jp/news/press/20261218_01/) - 🆕 🇯🇵 **2026年12月18日（事前申請・審査制、非商用限定、日本国内法人・団体のみ対象 — OSI オープンソースではなく個人および海外法人・拠点は対象外）**。経済産業省・NEDO が推進する国産マルチモーダル基盤モデル計画 [FRONTia](https://frontia-ai.go.jp/) 初の LLM 成果：[`Noetra-226B-A20B`](https://www.noetra.co.jp/models/noetra-226b-a20b/)（総 226B / 稼働 20B MoE、日英指示追従・安全性・外部ツール連携）と [`Noetra-110B`](https://www.noetra.co.jp/models/noetra-110b/)（110B 密モデル、最大 256K コンテキスト）。

### Third Intelligence

- [Third Intelligence `edama-petit-0.1-31b-a3b`](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b) - 🆕 🇯🇵 🧪 **2026年12月21日（Apache-2.0 リサーチプレビュー；[PR TIMES](https://prtimes.com/main/html/rd/p/000000011.000163535.html)）**。フルスクラッチで学習された日本語／英語向けハイブリッド Mamba-2＋Attention MoE 推論モデル（`NemotronHForCausalLM`、総 31.2B／稼働約 3.2B、52 層、128 ルーテッド＋1 共有エキスパート、推奨思考予算 32K、BF16＆GGUF/NVFP4）。モデルカードは本番利用や重要意思決定向けの検証未実施を明記。

### Zyphra

- [ZAYA1.5-8B-Diffusion](https://www.zyphra.com/our-work/zaya1.5-8b-diffusion) - 🆕 **2026年12月10日**。Apache-2.0 公開重みのテキスト専用・自己投機型拡散 LM（**総 8.8B / 稼働 1.3B**、[HF 重み](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)）。NVIDIA Blackwell/H200/DGX Spark および AMD MI355X の vLLM を初日サポート；SWE-bench Verified 61.1%・同一重みの自己回帰デコード比最大 2.1× 高速化を報告（ベンダー報告）。
- [ZAYA1-8B](https://www.zyphra.com/models/zaya1-8b) - **2026年5月6日**。AMD MI300X 基盤で学習した小型 MoE 推論モデルで、重みは Apache-2.0。
- [ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview) - **2026-05-14**。自己回帰 LLM から変換された初の MoE 拡散言語モデルで、AMD GPU で訓練された初の拡散 LM でもある。1 ステップで 16 トークンを生成し、自己回帰ベースラインに対し **最大 7.7× の推論高速化**。Zyphra の TiDAR レシピ + CCA Attention を採用。

### Literal Labs

- [Literal Labs Whittle 9B](https://huggingface.co/literal-labs/whittle-9b) - 🆕 **2026年12月11日**。ニューカッスル大学発スピンアウト Literal Labs が `Qwen/Qwen3.5-9B` からファインチューンした 1.58-bit 三値（`-1, 0, +1`）9B 視覚言語モデル（スマートフォン・WebGPU 推論向け、[プレスリリース](https://www.ncl.ac.uk/press/articles/latest/2026/12/literal-labs-whittle/)；9 分の 1 サイズ・97% 精度保持・消費電力 84% 減はベンダー報告）。⚠️ **自動ゲート付き非 OSI ライセンス**（`literal-labs-non-production-1.0`）：研究・評価・個人・教育用途限定であり、**オープンソースではなく商用本番利用は不可**。

### Thinking Machines Lab

- [Inkling 2 Mini Base](https://thinkingmachines.ai/news/inkling-2-mini-base/) - 🆕 **2026年12月11日**。Inkling 2 Mini の事後学習前となる Apache-2.0 事前学習済みマルチモーダルベースチェックポイント（テキスト・画像入力、テキスト出力）。Hugging Face および Tinker 上でアライメント・微調整研究向けに公開され、直接の本番チャット用途は想定外（[モデルカード](https://thinkingmachines.ai/model-card/inkling-2-mini-base/)、[重み](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base)）。
- [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) - 🆕 **2026年11月20日**。Apache-2.0 のノート PC 規模ループ型 MoE（総 26.4B / 稼働 3.4B）。中間 12 層をトークンごとに 3 回反復実行し、テキスト・画像入力の推論を強化；[Hugging Face 重み](https://huggingface.co/thinkingmachines/Inkling-2-Mini)。
- [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) - 🆕 **2026年11月5日**。Apache-2.0 のネイティブマルチモーダル疎 MoE（総 594B / 稼働 17B、384 中 8 エキスパート）。MXFP8/NVFP4 対応でエージェント・コーディング・RAG 向け；[Hugging Face 重み](https://huggingface.co/thinkingmachines/Inkling-2-Small)。
- [Inkling](https://thinkingmachines.ai/inkling/) - **2026年7月15日**。Apache-2.0 の MoE モデルで総975B・稼働41B、テキスト・画像・音声を入力可能；モデルは1M文脈に対応し、Tinker の上限はより小さい。
- [Inkling-Small](https://thinkingmachines.ai/inkling/) - 🆕 **2026-07-30（ウェイト公開）**。Inkling の軽量バリアント —— 276B 総 / 12B アクティブ、ネイティブマルチモーダル（テキスト/画像/音声）、1M コンテキスト、Apache 2.0。HLE テストベンチ **31.6%** —— より大きな 975B Inkling（29.7%）をわずかに上回る。Thinking Machines API および Hugging Face 経由で利用可能。

### Mistral AI

- [Mistral Crash Dynamics (Crashtral)](https://mistral.ai/news/mistral-crash-dynamics/) - 🆕 🧪 **早期プレビュー（2026-12-08 確認）**。Mistral の Forged ファミリーに属する物理基盤モデル。正面衝突時の車体構造変形を数秒で予測し、重みは 2027 年 1 月公開予定。
- [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/) - 🆕 **2026年11月30日**（HF 重み 11月18日）。Apache-2.0 の 1.24B デュアルエンコーダ。画像・動画・多言語テキストを共通 1,024 次元空間へ埋め込み；[Hugging Face 重み](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)。
- [Voxtral 3](https://mistral.ai/news/voxtral-3/) - 🆕 **2026年10月22日**。音声認識・音声合成モデル群と音声エージェント SDK。50以上の言語、リアルタイムストリーミング、感情を反映した合成、ツール呼び出しに対応し、Mistral の EU ホスト API または自己デプロイで利用できる。
- [Mistral 5 Flash](https://docs.mistral.ai/models/mistral-5-flash) - 🆕 **2026-12-17（公開プレビュー・公開重み）**。NVIDIA（Nemotron Coalition）と共同事前学習し Mistral が事後学習したエージェント・コーディング向けマルチモーダル MoE（`mistral-5-flash` / `mistral-5-0-flash`、文書値 **総 422.1B / 稼働 24.1B**［ブログ表記は 422B/24B］、1.6B 視覚エンコーダ、1M コンテキスト、最大出力 256K、テキスト+画像入力／テキスト出力）；[Hugging Face NemoChonk Flash 重み](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)は非 OSI **Mistral Ecosystem Open-Weight 5 License**（修正版 MIT、MaaS 提供や年商 10 億ドル超の組織は別途契約要；プレビュー API 料金は 100 万トークン当たり入力 **$0.21** / キャッシュ **$0.025** / 出力 **$0.60**；[発表記事](https://mistral.ai/news/mistral-5/)）。
- [Mistral 5 Nano](https://docs.mistral.ai/models/mistral-5-nano) - 🆕 **2026-12-17（公開プレビュー・公開重み）**。高スループット・低コスト用途のマルチモーダル MoE（`mistral-5-nano` / `mistral-5-0-nano`、文書値 **総 95.2B / 稼働 6.7B**［ブログ・スラッグ表記は 95B/7B］、1.6B 視覚エンコーダ、1M コンテキスト、最大出力 256K、MXFP4、推論強度 `low`/`high`/`max` 調整可）、モデルカード上は H100/H200 単基で稼働；[Hugging Face NemoChonk Nano 重み](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)も同非 OSI **Mistral Ecosystem Open-Weight 5 License**（プレビュー API 料金は 100 万トークン当たり入力 **$0.105** / キャッシュ **$0.0125** / 出力 **$0.30**；[発表記事](https://mistral.ai/news/mistral-5/)）。
- [Mistral Large 4](https://docs.mistral.ai/models/mistral-large-4-0) - 🆕 **2026-10-06（プレビュー）；2026-10-29（GA・公開重み）**。指示応答と推論モードを統合したネイティブマルチモーダル MoE（`mistral-large-4-0`、総 1.05T / 稼働 52B、1M コンテキスト）。[公開重み](https://mistral.ai/news/mistral-large-4-oss/)は Mistral Ecosystem Open-Weight License で提供され、標準 API 料金は 100万トークン当たり入力 **$0.70** / キャッシュ入力 **$0.07** / 出力 **$2.10**（プレビュー時 $1.36/$4.18 から改定；[発表記事](https://mistral.ai/news/mistral-large-4)）。
- [Voxtral Mini Transcribe Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) - Apache-2.0 の公開重みストリーミング音声認識モデルで、音声生成の Voxtral TTS とは別モデル。
- [Voxtral Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) - 🆕 **2026-10-20（公開プレビュー）**。文字起こしと話者分離。文書は 1 分当たり $0.0035。[モデルカード](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0)。
- [Shieldstral 1.0](https://docs.mistral.ai/models/shieldstral-1-0) - 🆕 **2026年8月4日**。Apache-2.0 のテキスト・画像モデレーションモデルを公開プレビュー；ポリシー質問、入出力ペア、拒否応答を分類。
- [Mistral OCR 4.1](https://docs.mistral.ai/models/ocr-4-1) - 段落の境界ボックス、構造ブロックのラベル、信頼度スコアを返す文書 OCR サービス。
- [Mistral Large 3](https://mistral.ai/news/mistral-3) - 675B 総 / 41B アクティブ MoE、256K コンテキスト。2025年12月公開のマルチモーダル公開重みモデル（2026年10月 GA の Mistral Large 4 が後継）。
- [Mistral Medium 3.1](https://docs.mistral.ai/models) - 📦 2025年の旧版で、非推奨・終了モデル一覧に掲載；現行MediumはMistral Medium 3.5。
- [Mistral Small 4](https://mistral.ai/news/mistral-small-4) - 2026-03 公開。119B 総 / 6B アクティブ。推論・マルチモーダル・コーディングを統合したハイブリッド。
- [Magistral 1.2](https://docs.mistral.ai/models) - 📦 2025年9月のMedium・Small推論バリアントで、現在はMistralの非推奨・終了一覧に掲載。
- [Devstral 2](https://docs.mistral.ai/models/devstral-2-25-12) - 2025年12月のモデルカードを持つ旧Agentコーディングモデル；導入前にライフサイクル状態を確認。
- [Codestral 2508](https://docs.mistral.ai/models/codestral-25-08) - 現行 Mistral カタログのコード補完モデル；2024年の初代22B仕様を流用せず、このバージョンのモデルカードを参照。
- [Pixtral Large](https://mistral.ai/) - 124B マルチモーダル + 1B ビジョンエンコーダ、128K、30+ 高解像度画像処理。
- [Ministral 3B/8B/14B](https://mistral.ai/) - エッジ向けのコンパクトモデル。
- [Mistral Forge](https://mistral.ai/) - 2026-03 のカスタム LLM 訓練プラットフォーム。
- [Mistral Medium 3.5](https://docs.mistral.ai/models/model-cards/mistral-medium-3-5-26-04) - **2026-04-28**。Dense 128B のオープンウェイトモデル、256K コンテキスト、Modified MIT ライセンス。指示追従・推論・コーディングを統合。
- [Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) - 🆕 **2026-07-02**。Lean 4 での証明エンジニアリング向け形式検証モデル — 119B 総 / 6B アクティブ、Apache 2.0、ウェイトは Hugging Face で公開、無料 API エンドポイントも提供。miniF2F で 100%、PutnamBench 672 問中 587 問を解き、57 の実世界リポジトリで未報告のバグ 5 件を発見。
- [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) - 🆕 **2026-07-08**。Mistral 初のロボティクスモデル — 単一の RGB カメラのみで、自然言語の指示から車輪型・脚型・飛行型ロボットをオフィス・家庭・屋外でナビゲートする 8B の身体性ナビゲーションモデル（未見の検証環境で成功率 76.6%）。約 40 万件のシミュレーション軌跡で完全内製訓練。
- [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) - 音声クローンと多言語に対応する公開重み TTS；重みは CC-BY-NC-4.0 のため商用導入には別途許諾が必要。

### DeepSeek 🇨🇳

- [DeepSeek アプリケーション API](https://api-docs.deepseek.com/updates/) - 🆕 **2026年11月13日**。deepseek-flash が Messages、Responses、Chat Completions API で Web 検索、引用付きの深い思考検索、ファイル入力、URL 読み取り、任意の安全性チェックを利用できるようになった。Search/Fetch、OCR、ASR、TTS も独立 API として公開され、デモチャットクライアントもオープンソース化。
- [DeepSeek-V4.1-Flash](https://api-docs.deepseek.com/news/news260910) - 🆕 **2026年9月10日**。API モデル `deepseek-flash`：552B パラメーターのバックボーンを持つ MoE で、プリフィル時 8B・デコード時 16B がアクティブ、ネイティブ画像入力、1M コンテキスト、[MIT ライセンスの重み](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)。ピーク/オフピークのキャッシュ未命中入力は 100万 token 当たり $0.30/$0.15、出力 $1.20/$0.60；退役した V4-Flash の名称はこのモデルへルーティング。告知では `deepseek-v4-pro` の一時ルーティングも予定されていたが、現行の料金ページは同名を V4-Pro-0813 に対応付けているため、移行前に確認を。[DeepSeek-V4.1-Flash-1017](https://api-docs.deepseek.com/news/news261017)（**2026-10-17**、Search と Fetch を 1,000 回当たり $0.75 に設定）に続き、**[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)**（**2026-12-14**）が Web・アプリ・API の現行 `deepseek-flash` となり料金据え置き。NVIDIA GPU と Huawei Ascend 950DT で共同学習され、Hugging Face で [MIT 公開重み](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)を提供（注：HF の混在精度 safetensors 合計は約 763B で 552B バックボーン表記と集計基準が異なる）。並列ツール呼び出しとコンピュータ操作（DeepSeek Harness・Codex・Claude Code・OpenCode）を強化し、ベンダー報告スコアは Terminal-Bench 4.1 61.1、Terminal-Bench Science 0.1 46.5、SWE-sweep 13.1、OSWorld V2.1 83.3（公式オフライン 82 課題）、THU-ResearchMath 65.7。
- [DeepSeek-V4-Pro-0813 (GA)](https://api-docs.deepseek.com/news/news260813) - **2026年8月13日**。`deepseek-v4-pro` の本番チェックポイントで、推論強度の設定と Responses API に対応；ピーク・オフピーク料金は8月16日から適用済み。
- [DeepSeek-V4-Pro](https://api-docs.deepseek.com/news/news260424) - **2026-04-24（プレビュー）；正式版ローンチは 2026 年 7 月中旬**。1.6T 総 / 49B アクティブ MoE、1M トークン。MIT。エージェント能力・世界知識・推論でリードし、オープンソースベンチマーク首位。最大出力 384K、同時実行 500。`deepseek-v4-pro` / `deepseek-v4-flash` が本番 API モデル（V4-Pro は 8 月 13 日以降 0813 チェックポイントを提供 — 上記参照；2026 年 8 月 16 日からピーク / オフピークの時間帯別料金）。
- [DeepSeek-V4-Flash](https://api-docs.deepseek.com/news/news260424) - 📦 API モデルは2026年9月10日に退役し、旧名称は V4.1-Flash にルーティング。2026-04-24。284B 総 / 13B アクティブ MoE、1M コンテキスト。MIT。コスト効率版 — 2026 年 8 月 16 日以降：100 万トークンあたりピーク **キャッシュヒット入力 $0.014 / ミス $0.44、出力 $1.32**、オフピーク **$0.007 / $0.22 / $0.66**；最大出力 384K、同時実行 2500（[価格](https://api-docs.deepseek.com/quick_start/pricing)）。
- [DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731) - 🆕 **2026-07-31**。アップデートされた Flash チェックポイント —— 同じ 284B/13B アクティブ MoE アーキテクチャ、同一 API・料金体系、ただしエージェントタスクベンチで V4-Pro（Preview）を上回る性能。MIT ライセンスで Hugging Face に公開。`deepseek-v4-flash` API ユーザーはドロップイン置換可能。
- [DeepSeek-V4-Flash-Vision-Exp](https://api-docs.deepseek.com/news/news260821) - 🆕 **2026年8月21日**。実験的マルチモーダル API モデル（`deepseek-v4-flash-vision-exp`）。テキスト / エージェント / 推論は V4-Flash と同等で、マルチモーダルエージェントベンチは Opus-4.8 近傍まで向上。画像は V4-Flash 料金（最大 384 トークン/枚）；Chat Completions / Messages / Responses；base64・URL・Files API。同日に無料の **Files API** が公開（`file_id` で再利用）。DeepSeek Harness 0.1.1 が当日対応。
- [DeepSeek Agent Harness チーム](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race) - **2026-05-19**。DeepSeek が Jane Street 出身のエンジニアを迎え、DeepSeek V4 を**収益を生む自律型エージェント**に仮定する「AI harness」チームを新設。DeepSeek が素のモデル R&D からエージェント製品化へ軸足を辻りたことを示す初の明確なシグナル。
- [DeepSeek-V3.2](https://www.deepseek.com/) - 2025-12 公開。671B MoE、V3.2 Speciale 推論強化版あり。⚠️ API モデル ID deepseek-chat / deepseek-reasoner（V3.2 世代）は 2026-07-24 付で非推奨 — V4-Flash の各モードに置き換え。
- DeepSeek-R2 - 🧪 **未リリース / 噂段階。** 2026 年 7 月中旬時点で公式発表・モデルカード・API ID は存在せず、推論は V4 の Thinking モードで提供される。
- [DeepSeek-R1](https://www.deepseek.com/) - 2025-01 公開、思考連鎖推論モデル。
- [DeepSeek-Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2) - GPT-4 と互角のコード生成モデル。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-Coder-V2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### Alibaba (Qwen) 🇨🇳

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) - 🆕 **2026年12月3日（重み）**。Apache-2.0 のマルチモーダル MoE。総 35B / 稼働 3B に加え、20B の n-gram 埋め込みと 2B MTP、ネイティブ 1,048,576 トークン、テキストと画像入力。日付は Hugging Face の `createdAt`。モデルカードに別の告知日はない。
- [Qwen4-Max](https://www.alibabagroup.com/en-US/document-2060139246777270272) - 🆕 **2026年11月16日**。Qwen4 アーキテクチャ最初のモデル。スパース MoE で総パラメータ 2.4T、アクティブ 71B、ネイティブ視覚入力、1M トークンのコンテキスト。Alibaba は Qwen3.8-Max よりタスクあたりのコストが低いとしている。QwenCloud、QwenWork、QwenStudio、Qoder で提供され、公開時点で重みは未公開。**Model Studio 文書更新（2026-12-07）**：プレビュー別名 `qwen4-max-preview` は終了し、従来 ID 呼び出しは安定版 `qwen4-max` へ標準料金で自動ルーティング（[Alibaba Cloud 文書](https://www.alibabacloud.com/help/zh/model-studio/qwen4-max)）。注：QwenCloud の `decision-model-preview` は代替モデル指定なしで **2026-12-14** に提供終了（[終了通知](https://docs.qwencloud.com/changelog/model-deprecations/decision-model-preview)、2026-11-28 告知）。
- [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) - 🆕 **2026年8月**。実験的マルチモーダル MoE：125B/稼働6B に51Bの n-gram 表と4Bの MTP を追加；標準262K文脈、1Mへ拡張可能、Qwen Community License 1.0。
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) - 🆕 **2026年8月14日**。Qwen3.8-Max のオープンウェイト 27B マルチモーダル（テキスト / 画像 / 動画入力）蒸留版。**Apache 2.0** ライセンスで Hugging Face に公開 — VRAM 約 24 GB のコンシューマ GPU（RTX 4090 クラス）向けサイズ。Qwen3.8-Max ローンチ時に約束されたオープンウェイト版が予定どおり出荷された形。
- [Qwen3.8-Max / Qwen3.8-2.4T-A95B](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) - **2026年8月**。公式チェックポイントをダウンロード可能なマルチモーダル旗艦；フルモデルは Qwen 独自ライセンス、別の Qwen3.8-27B は Apache-2.0。
- [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) - **2026-05-20 — アリババクラウド杭州サミット**。AI エージェントの基盤として設計された新フラッグシップ。エージェント型コーディング、複雑推論、**長い見通しのマルチステップテイスク**に強い。同期に T-Head の **Zhenwu M890** AI アクセラレーターとフルスタック AI 基盤アップグレードも公開。世界中の開発者 / 企業へ順次提供。
- [Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena) - **2026-05-18**。杭州サミットの前哨プレビュー。LM Arena においてテキストとビジョンの両方で**中国モデルとして最高スコア**を取得。
- [Qwen3.6-27B](https://qwen.ai/blog?id=qwen3.6-27b) - **2026-04-22**。27B 密マルチモーダル。オープン化。エージェントコーディング + 思考文脈保持。
- [Qwen3.6-Max-Preview](https://qwen.ai/) - **2026-04-18**。プロプライエタリのフロンティアプレビュー。1M コンテキスト、中国モデルでコーディング首位級。
- [Qwen3.6-35B-A3B](https://qwen.ai/blog?id=qwen3.6-35b-a3b) - **2026-04-15**。MoE 35B 総 / 3B アクティブ。Apache 2.0。安定性・実用性の改善。
- [Qwen3.6-Plus](https://qwen.ai/) - **2026-04-02**。プロプライエタリのフラッグシップ。トークンあたりの価値が高く、長文脈・ツール呼び出し・エージェント挙動が良好。
- [HappyHorse 1.1](https://technode.com/2026/06/23/alibaba-unveils-happyhorse-1-1-video-generation-model-launches-global-ai-filmmaking-competition/) - 🆕 **2026-06-23**。アリババの動画生成モデル（T2V/I2V/S2V、音声同期付き最長 15 秒 1080p、マルチショットでのキャラクター一貫性が強力）。HappyHorse 1.0 は匿名で動画リーダーボードを制した後、2026-04-28 に限定ベータ入り。
- [Qwen3.5 Max Pro](https://qwen.ai/) - 2026-04。高性能フラッグシップ。
- [Qwen3.5 Omni Plus](https://qwen.ai/) - 2026-04。テキスト + 画像入力を統合した全モーダル。
- [Qwen3-Max-Thinking](https://qwen.ai/) - アリババ最強の Thinking モデル。1T+ パラメータ。
- [Qwen3.5-Omni](https://qwen.ai/) - 2026-03。完全全モーダル: 言語・視覚・音・動作。113 言語の音声認識、256K コンテキスト。
- [Qwen3-Coder-Next](https://qwen.ai/) - 2026-02。オープンウェイトのコーディングエージェントモデル、MoE 80B 総 / 3B アクティブ。
- [Qwen3 235B-A22B](https://qwen.ai/) - 二重モード推論 MoE。数学・コード・常識推論に強い。
- [Qwen2.5 Coder 32B](https://github.com/QwenLM/Qwen3-Coder) - トップクラスのオープンソースコーディングモデル。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2FQwen3-Coder&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### xAI / SpaceXAI (Grok)

- [Grok Build 0.1 提供終了](https://docs.grok.com/developers/release-notes) - 📦 **2026年11月19日**。grok-build-0.1 は xAI API で提供終了。Grok 4.7 Fast は引き続き Cursor と Grok Build でのみ利用できる。11月2日には grok-imagine-image-quality と grok-imagine-image-pro へのリクエストが低品質の grok-imagine-image-2.0 に振り向けられた。
- [Grok 4.7](https://docs.grok.com/developers/release-notes) - 🆕 **2026年9月21日**。コーディング、エージェントタスク、知識業務向けの xAI API モデル `grok-4.7`：500K コンテキスト、テキスト・画像入力、推論強度 low〜xhigh；200K token 未満の入力では 100万 token 当たり入力/キャッシュ/出力 $2/$0.50/$6、超過時 $4/$1/$12。Grok 4.7 Fast（2 倍料金）は Cursor と Grok Build のみ。
- [Grok 4.6](https://x.ai/news/grok-4-6) - **2026年8月12日**。API・Cursor・Grok Build で利用できるコード・Agent モデル；100万 token 当たり入力$2・出力$6から、Fast は2倍。
- [Grok Bot](https://docs.grok.com/developers/release-notes) - 🆕 **2026年8月11日（早期ベータ）**。**永続的なクラウドコンピュータ**上で働く耐久性のある AI チームメイト — メッセージング、承認、コネクタ、ルーチンを備えた常時稼働エージェント。**2026年12月16日（[リリースノート](https://grok.com/product/changelog)）**：**`1.12.1`** は管理者課金のチームメンバー向けに上限接近・到達時の使用量カード（Request upgrade / Request higher limit）を追加し、**12月14日** `1.11.3`（チャット Web アプリ公開・Outlook ルーチン・OneNote）、`1.11.2`（チャット「yes」承認）、**12月11日 [`v1.11.1`](https://grok.com/product/bot/changelog#v1.11.1)** の macOS Point and Chat に続く（いずれもアプリ更新でありモデル変更ではない）。
- [Grok 4.5](https://x.ai/) - 🆕 **2026-07-08**。実際の開発者インタラクションデータを利用して Cursor と共同訓練し、コーディングおよびエージェントタスクに最適化。500K トークンのコンテキストウィンドウ、関数呼び出し、構造化出力、Web/X 検索、コード実行、文書検索、コンテキスト圧縮を備える。100 万トークンあたり入力 $2 / 出力 $6。EU の API コンソール提供は 2026 年 7 月 17 日に開始。2026 年 8 月 12 日に Grok 4.6 がフラッグシップを引き継いだ。
- [Grok 4.3 GA](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-grok-4-3-on-microsoft-foundry-latest-generation-agentic-capabilities/4517096) - **2026-05**。Grok 4.3 が Microsoft Foundry と OCI Generative AI で GA。xAI のエージェントワークロード向け旗艦で、ツール呼び出しと長期推論が強化。
- [Grok 4.3 Beta](https://x.ai/) - 2026-04。推論・コーディングベンチマーク強化。[`2026.4` ベンチマークスナップショット](https://benchlm.ai/) 参照。
- [Grok 4.20](https://x.ai/) - 2026-02。マルチエージェントシステム（Heavy モードで標準 4 + 専門 16）、2M コンテキスト。
- [Grok 4 / 4 Heavy](https://x.ai/) - 2025-07 公開。Grok 4 世代の xAI フロンティアモデル。
- [Grok 3 / 3 Mini](https://x.ai/) - 2025-02。"Think Mode" 推論モデルの最初の世代。

### Microsoft (MAI)

- [MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) - 🆕 **2026年12月3日**。`MAI-Transcribe-2` を置き換えるプロプライエタリ音声認識・話者分離モデル。65 言語・最大 10,000 キーワードに対応し、音声 1 時間あたり **$0.10**（1 時間音声を 6 秒未満で処理、ベンダー申告）。
- [MAI Code 2 & MAI Code 2 Flash](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/) - 🆕 **2026年11月17日（Microsoft Ignite 2026）**。`MAI-Code-1.1-Flash` を置き換える企業向け独自コーディングモデル。`MAI Code 2` は深いデバッグ・複数ファイル実装・リポジトリ全体推論向け、`MAI Code 2 Flash` は高頻度な編集・迅速な反復向け。
- [MAI Cyber 2 Flash](https://microsoft.ai/news/introducing-mai-cyber-2-flash/) - 🆕 **2026年11月17日（Microsoft Ignite 2026）**。`MAI-Cyber-1-Flash` を置き換え Microsoft セキュリティ製品へ組み込まれる専門サイバーセキュリティモデル。CyberGym-E2E でタスク当たり 2% 未満のコストで 92.3%（対 GPT-6 Astra 91.5%、ベンダー申告）。
- [MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) - 🆕 **2026年11月17日（Microsoft Ignite 2026）**。Microsoft AI 初のエンタープライズ向け独自音声対話（speech-to-speech）リアルタイムモデル。音声 1 分 **$0.01** から（Big Bench Audio・Tau-Voice で GPT Realtime 2.1 を上回るとベンダー申告）。
- [MAI Image 2.7 & MAI Image 2.7 Flash（＋Canvas）](https://microsoft.ai/news/introducing-mai-image-2-7/) - 🆕 **2026年11月17日（Microsoft Ignite 2026）**。Microsoft Foundry でパブリックプレビュー中の独自画像生成・編集モデル（1,000 枚約 **$35**）。`MAI-Image-2.6` の後継で、`MAI Image 2.7 Flash` 駆動の対話型編集ワークスペース **Canvas** と同時公開。
- [MAI-Transcribe-2-Streaming](https://microsoft.ai/news/our-first-streaming-transcription-model/) - 🆕 **2026年10月1日**。Microsoft 初のストリーミング音声認識モデル：60 言語と継続的な言語検出に対応し、最初の部分文字起こしは約 100 ms；Microsoft Foundry、MAI Playground、Vercel、Azure Voice Live で提供、年末までの導入価格は音声 1 時間 $0.54。
- [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) - 🆕 **2026年9月3日**。話者分離、単語タイムスタンプ、語彙バイアス、60言語に対応する音声認識；年末まで音声1時間$0.10の導入料金。
- [Microsoft MAI-Code-1-Flash](https://microsoft.ai/news/introducingmai-code-1-flash/) - **Build 2026（2026 年 6 月 2 日）**。OpenAI のテクノロジーを使わず一から構築された Microsoft 初の自社基盤モデル。5B パラメータのコーディングモデルで適応的思考時間を備え、GitHub Copilot に展開中。Claude Haiku 4.5 を 4 つの主要コーディングベンチで上回り（SWE-Bench Pro で 51.2% vs 35.2%、16 ポイントリード）、SWE-Bench Verified では最大 60% 少ないトークンで難しいタスクを解く。
- [Microsoft MAI-Thinking-1](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) - **Build 2026（2026 年 6 月 2 日）**。OpenAI のデータを一切使わず学習した Microsoft 初の自社推論モデル。MAI-Code-1-Flash と同時発表。Microsoft の基盤モデル独立化を象徴。
- [MAI-Code-1.1-Flash](https://microsoft.ai/news/mai-code-1-1-flash-br-better-faster-at-a-quarter-of-the-cost/) - 🆕 **2026年8月11日**（**2026-12-18 に GitHub Copilot で退役確認**；[対応モデル一覧](https://docs.github.com/en/copilot/reference/ai-models/supported-models)の退役表へ移動、[GitHub 変更履歴](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)は `MAI Code 2 Flash` を推奨代替に指定）。6 月の 1.0 に対する本番 Copilot ワークホース。コード品質向上、**トークン効率 +25%**、**コスト約 1/4**；Terminal-Bench 2.1 +22%、.NET +15%。
- [MAI-Image-2.6](https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai/) - 🆕 **2026年8月10日**（Arena 編集ランク更新 **8月18日**）。発表時 Arena T2I 2 位；8月18日時点で画像編集 3 位（Nano Banana / Muse Image より上、2.5 比 +79 Elo）。MAI Playground + Foundry プライベートプレビュー。**2026年9月4日**：[MAI-Image-2.6-Flash](https://microsoft.ai/news/pushing-the-quality-cost-frontier-with-mai-image-2-6/) が追加され、両モデルが Microsoft Foundry でパブリックプレビューに。
- [MAI-Cyber-1-Flash](https://microsoft.ai/news/introducing-mai-cyber-1-flash-inside-mdash/) - 🆕 **2026年8月13日**。MDASH 内のサイバーモデル。Microsoft は先行モデルの約 **50% のコスト**で世界級と主張。

### Microsoft (Phi)

- [Phi-4-reasoning-vision-15B](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B) - 画像理解と推論を統合した MIT ライセンスの15B視覚言語モデル；導入要件は公式チェックポイントを参照。
- [Phi-4](https://azure.microsoft.com/en-us/products/phi) - 14B SLM、ずっと大きいモデルに匹敵する推論力。MIT。
- [Phi-4-mini](https://azure.microsoft.com/en-us/products/phi) - 3.8B 密モデル。128K コンテキスト。推論・数学・コーディング・関数呼び出しで秀逸。
- [Phi-4-multimodal](https://azure.microsoft.com/en-us/products/phi) - 5.6B 初の Phi マルチモーダル（音声 + 視覚 + テキスト）。

### Cohere

- [Command A+](https://docs.cohere.com/docs/command-a-plus) - **2026年5月**。`command-a-plus-05-2026` は画像入力・推論・ツール使用・翻訳を統合し、128K入力文脈と64K出力に対応。
- [Command A](https://docs.cohere.com/v2/changelog/command-a) - 2025-03-13 公開。111B オープンウェイト、256K コンテキスト。エージェント・多言語・コーディング志向。
- [Command R+](https://cohere.com/) - エンタープライズ RAG モデル、128K コンテキスト、10 言語、引用付き grounded generation。
- [Command R](https://cohere.com/) - 経済的な RAG モデル。

### Baidu (ERNIE / 文心) 🇨🇳

- [ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/) - 🆕 🇨🇳 **2026年11月11日**（11月23日重み公開）。Apache-2.0 の MoE（総 280B / 稼働 14B、1M コンテキスト）。コーディング・3D モデリング・知識業務向け；[Hugging Face 重み](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)。
- [ERNIE-5.5-Flash-Base（文心 5.5 Flash Base）](https://ernie.baidu.com/zh/release/ernie-5-5-flash-base/) - 🆕 🇨🇳 **2026年11月5日（公開重み・事前学習終了 Base チェックポイントのみ）**。Baidu のスパース MoE ベースモデル（**総 280B / 稼働 14B**；FP8+BF16 safetensors 約 286.25B；33.5T トークンからゼロ学習；128K 学習 / 1M 推論コンテキスト；中間・事後学習なし）。独自非 OSI **ERNIE 5.5 Flash Base Model License Agreement v1.0**（Apache-2.0 ではない；[Hugging Face](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base)）。
- [ERNIE 5.1](https://ernie.baidu.com/blog/posts/ernie-5.1-0508-release/) - **公式記事：2026年5月9日**。非同期強化学習と Agent 後学習で文章作成・推論・ツール利用を強化した ERNIE 更新。
- [ERNIE 5.0](https://ernie.baidu.com/) - 2025-11-13 公開（Baidu World）。2.4T パラメータのオムニモーダル MoE（1 クエリで <3% 活性化）。
- [ERNIE 4.5](https://yiyan.baidu.com/) - 2025 年公開のマルチモーダル前任者。中国語・推論に強い。

### Zhipu AI / Z.ai (GLM) 🇨🇳

- [GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4) - 🆕 **2026-12-05 確認（中国語文書 2026-12-14 確認；2026-12-23 公開重みリリース）**。Z.ai の現行フラッグシップ。API id `glm-5.4`。約 750B 規模（格納 754B パラメータ）をベースに GLM-5 の 28 層を 2 回回す Loop Transformer で（[BigModel 中国語文書](https://docs.bigmodel.cn/cn/guide/models/glm-5.4)は 2〜3T 級相当と主張し、GLM Coding Plan の週次枠は GLM-5.3 の 1.5 倍）、1M コンテキスト、128K 出力、画像・動画・テキスト・ファイル入力。[料金](https://docs.z.ai/guides/overview/pricing)は 100 万トークンあたり入力 $1.40、キャッシュ入力 $0.26、出力 $4.40。2026-12-02 より [Mistral Cloud](https://mistral.ai/news/glm-5-4/) の欧州インフラ上でデイゼロ提供（API ID `zai-glm-5-4`）。**2026-12-23**：Hugging Face で非ゲート公開重み（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4) MXFP8/BF16・282 シャード、および [`zai-org/GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)）を非 OSI 独自ライセンス [**GLM-5.4 License**](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE) で公開（利用・改変・微調整・再配布は無償だが、関連会社含む連続 12 か月売上が 10 億米ドル超の商用 MaaS 提供には Z.ai セキュリティ審査が必要）。
- [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) - 🆕 MIT のマルチモーダル MoE、総 320B・稼働 18B；疎・線形ハイブリッド注意機構と推論強度設定に対応。Z.ai API [料金表](https://docs.z.ai/guides/overview/pricing)は 100 万トークン当たり入力 $0.15 / キャッシュ $0.03 / 出力 $0.50。
- [GLM-5.3-FlashX / GLM-5.3-FlashX-Legal](https://docs.z.ai/guides/overview/pricing) - 🆕 Z.ai の API 料金表に掲載（100 万トークン当たり入力 $0.37 / キャッシュ $0.075（保存は期間限定無料）/ 出力 $1.25）。料金ページ上に公開日およびオープンウェイトの記載なし。
- [GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) - 🆕 コード・推論用の公式重みは公開済み；GLM-5.2 の MIT ではなく独自の GLM-5.3 License を採用し、vLLM/SGLang で導入可能。
- [GLM-5.2](https://z.ai/blog/glm-5.2) - **2026年6月13日**。コーディング優先の 744B MoE フラッグシップ。**100万トークンのコンテキスト**（GLM-5.1 の約 5 倍）、出力は最大 131K トークン。GLM Coding Plan の全ティアで利用可能。MIT のオープンウェイトと単体 API はローンチ週に順次公開。Claude Code・Cline・OpenCode・Roo Code・Goose・OpenClaw とそのまま互換。（ローンチ時にベンチマーク数値の公表なし。）
- [GLM-5.1](https://z.ai/blog/glm-5.1) - **2026-04-08**。744B MoE / 40B アクティブ、200K コンテキスト。MIT ライセンス。SWE-Bench Pro で首位。
- [ZCode](https://www.scmp.com/tech/tech-trends/article/3359170/zhipu-ai-releases-harness-glm-52-model-chinese-firm-takes-aim-anthropic) - 🆕 🇨🇳 **2026-07-02**。Zhipu の GLM-5.2 用エージェントハーネス — モデルを自律コーディングエージェントに変え、Claude Code を正面から狙う。ローンチ特典として Coding Plan 加入者にクオータ +50%、新規ユーザーに 500 万無料トークン。
- [GLM-5 Reasoning](https://z.ai/) - 2026-04。BenchLM 85 —— **オープンソース最高スコア**。SWE-Bench Pro で GPT-5.4 と Claude Opus 4.6 を上回る。
- [GLM-5V-Turbo](https://z.ai/) - 2026-04。ネイティブマルチモーダルエージェント —— 視覚・動画クリップ・テキスト入力。コスト性能バランス。
- [GLM-5](https://z.ai/) - 2026-02 公開。744B パラメータ、先進的なエージェント知性。MIT。
- [GLM-4.7](https://z.ai/) - 2025 年末公開。SWE-Bench で Claude Opus 4 と互角。

### MiniMax

- [MiniMax M4](https://www.minimax.io/blog/m4) - 🆕 🇨🇳 **2026年12月4日**。MiniMax のネイティブマルチモーダル MoE フラッグシップ（総パラメータ 2.74T、稼働 66B、1M コンテキスト；API 料金 100 万トークンあたり入力 $0.80 / キャッシュ $0.05 / 出力 $3.10；従量課金専用の **`MiniMax-M4-Highspeed`** は約 2〜3 倍の出力速度で 100 万トークンあたり入力 $1.60 / キャッシュ $0.10 / 出力 $6.20、[モデル一覧](https://platform.minimax.io/docs/faq/models)・[料金表](https://platform.minimax.io/docs/guides/pricing-paygo)；12/16 より [Fireworks AI](https://fireworks.ai/blog/minimax-m4-fireworks) でも同額のサーバーレス配信開始）。コーディング・金融・デザイン・Computer Use 向けに MiniMax API および MiniMax Code で提供；Huawei 950DT・T-Head Zhenwu M890 SuperNode など国産チップ運用に対応（GB300 上の Kimi K3.1 比 3 倍スループットは SemiAnalysis 値引用のベンダー報告）。**公開重み状況**：[技術報告リポジトリ](https://github.com/MiniMax-AI/MiniMax-M4)（ライセンスファイルなし）を公開し、内部・第三者安全評価の完了後に重みを**公開予定**と明記（2026-12-18 時点も Hugging Face 未公開）。**2026年12月11日**：公開版 M4 で一部フロンティア能力を制限しつつ内部モデル **MiniMax Internal Model（MIM）** を信頼済み機関・企業・研究者向け限定小規模ベータとして開放する段階公開方針を発表；別途 [MiniMax Research（2026-11-20）](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model) は MIM による自動暗号解析結果を報告（ベンダー報告であり独立監査なし）。**2026年12月7日**：NVIDIA RoCEv2 および Huawei Ascend 950DT 向け SSD バックエンド KV キャッシュエンジン **[MFlashKV](https://github.com/MiniMax-AI/MFlashKV)** を MIT で公開（[ブログ](https://www.minimax.io/blog/mflashkv-open)；99.4% 低減は GB 当たり記憶媒体コストの HBM 比較であり、エンドツーエンド推論コストではない）。**2026年12月13日**：MiniMax **M Plan** サブスクリプションに自社配備の **DeepSeek V4.1 Flash**（5 時間上限なし；M4・M3.1 Flash・H3 と併存）を追加し、旧 **Token Plan は新規購入を終了**（[Token Plan 告知](https://platform.minimax.io/docs/m-plan/token-plan-notice)）。
- [MiniMax M3.1 Flash](https://www.minimax.io/blog/minimax-m31f) - 🆕 🇨🇳 **2026年10月19日**。高速エージェント向けモデル（匿名テスト名 Space Bunny）。コワーク・コーディング・Computer Use・サイバーセキュリティ向けで、MiniMax は推論約 3 倍高速化と 70% コスト削減を報告。
- [MiniMax M3](https://huggingface.co/MiniMaxAI/MiniMax-M3) - MiniMax Sparse Attention と1M文脈を備えたコード・Agent 向け公開重みマルチモーダルモデル；MiniMax Community License を適用。
- [MiniMax-M2.7 (オープンウェイト)](https://www.minimax.io/) - 2026-04。230B 級のオープンウェイトフラッグシップ。コーディング・エージェントタスクでトップクラス。
- [MiniMax M2.7 (release history)](https://huggingface.co/MiniMaxAI/MiniMax-M2.7) - 過去のMiniMax Agent・コードモデルで重みと固有ライセンスを公開；ホスト型としての発表を重み未公開の意味に解釈しない。
- [MiniMax M2.5](https://www.codemotion.com/magazine/ai-ml/minimax-m2-5-low-costs-high-performance/) - 🇨🇳 **2026-02**。230B パラメータの旗艦モデル。"実世界の生産性" を狙ったコスト効率重視。
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) - 🆕 🇨🇳 **2026-07**（HF 作成 7月28日）。オープンウェイトのオムニモーダル生成：テキスト/画像/動画/音声を理解し、最大 2K / 15 秒の**ネイティブステレオ音声付き動画**を出す。33B dense Omni Transformer；`minimax-h3-community-license-agreement`。現行 MiniMax 動画フラッグシップ（Hailuo 2.3 を置き換え）。HF ダウンロード 440 万+。
- [Hailuo 2.3 / 2.3 Fast](https://www.minimax.io/news/minimax-hailuo-23) - 🇨🇳 **2025-10**。前世代動画モデル — SOTA の物理表現、キャラクターの微表情、強力なスタイライズ；Hailuo 02（2025）は I2V 特化バリアントとして継続。フラッグシップは MiniMax H3（2026-07）へ交代。
- [MiniMax Music 3.0](https://huggingface.co/MiniMaxAI/MiniMax-Music3) - 🆕 🇨🇳 **2026年8月13日**。最大 **5 分** の完成曲を生成するオープンウェイト音楽モデル（8B Global LLM + 0.6B Local LLM、32 kHz 16-bit ステレオ WAV）。現行 MiniMax 音楽フラッグシップ。
- [MiniMax Music 2.6](https://aimlapi.com/blog/the-ultimate-guide-to-minimax-models-2026-m2-7-music-2-6-hailuo-video-advanced-tts) - 🇨🇳 **2026-04-10**。カバー生成の前世代。フラッグシップは Music 3.0 へ交代。
- [MiniMax-M1-80k](https://www.minimax.io/) - オープンウェイトのハイブリッドアテンション推論モデル。456B パラメータ、1M トークン。
- [Hailuo AI (動画)](https://hailuoai.video/) - テキスト/画像から動画への生成、AI アバター・ナレーション・キャラクター一貫性。
- [Kilo Code 統合](https://www.minimax.io/) - MiniMax モデルは Kilo Code（kilo.ai のオープンソース AI コーディング拡張）で広く採用されている。

### Moonshot AI (Kimi) 🇨🇳

- [Kimi K3.2 Flash（`k3.2-flash`）](https://www.kimi.ai/blog/kimi-k3-2-flash) - 🆕 🇨🇳 **2026年12月21〜22日（12/21 より Kimi Code で提供開始、[What's New](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)；12/22 より Kimi.ai・アプリ・Work・Code へ順次展開；公開 API・公開重みは未提供）**。速度とコスト効率を重視した Moonshot AI 初の Flash モデル。**1M コンテキスト**、ネイティブ画像・動画入力、常時思考（`reasoning_effort`：`low`/`medium`/`high`/`xhigh`/`max`、既定 `max`；[API クイックスタート](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)でも公開 API 未提供と明記）、Huawei Ascend 950DT および T-Head Zhenwu M890 への最適化に対応。予告 API 価格は 100 万入力／出力あたり **$0.30 / $1.20**（キャッシュ入力 **$0.006**）だが、[Kimi API 料金ページ](https://platform.kimi.ai/docs/pricing/chat)では `kimi-k3.2-flash` 未提供とされ、API と公開重みは「今後数週間以内」に提供予定（パラメータ数・重みライセンス未公表；難度の高いタスクでは K3.1 Pro が優位）。
- [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) - 🆕 **2026年10月24日**（11月2日重み公開；**2026年12月15日に GitHub Copilot で GA**、[GitHub 変更履歴](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)）。Kimi K3 の事後学習版で 1M トークンのコンテキスト、出力速度 2〜3 倍の Highspeed 版も提供。Moonshot は Terminal-Bench 4.0 で 65.7% と報告しており、[Hugging Face で重みを公開済み](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)（独自 Kimi K3.1 Pro License）。
- [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) - 総 2.8T・稼働 104B、1M 文脈の公開重みマルチモーダル MoE；独自の Kimi K3 License は大規模モデルサービス事業に追加条件を設定。**ホスト非推奨状況（2026-12-18）**：**2026-12-18 に GitHub Copilot で非推奨・退役確認**（[対応モデル一覧](https://docs.github.com/en/copilot/reference/ai-models/supported-models)の退役表へ移動、[GitHub 変更履歴](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)は `Kimi K3.1 Pro` を推奨代替に指定）；Kimi Code Plan の `k3`/`k3-256k` は予定時刻 **2026-12-18 20:00（UTC+8）** を過ぎたものの 2026-12-18 夜 UTC 時点で公式 [Kimi Code モデル文書](https://www.kimi.com/code/docs/kimi-code/models.html)が依然「まもなく終了」表記かつ [Kimi API モデル一覧](https://platform.kimi.ai/docs/models.md)も `kimi-k3` 掲載継続（終了完了未確認；Hugging Face 公開重みは継続利用可能）。
- [Kimi K2.7 Code](https://kimi.ai/) - **2026年6月12日**。K2.6 のコーディング優先後継 —— 1T MoE / 32B アクティブ（384 エキスパート）、256K コンテキスト、Modified MIT、Hugging Face + Kimi API で公開。長期的なエージェントコーディング向けで推論トークン消費を約 30% 削減。Moonshot 公表の Kimi Code Bench v2 で K2.6 比 +21.8%（ベンダーベンチマーク）。入出力 100 万トークンあたり $0.95 / $4.00。**API 終了**：`kimi-k2.7-code` と `kimi-k2.7-code-highspeed` は新規登録終了済み（2026-11-01 以前の登録アカウントは 2026 年 12 月末の全面停止予定まで利用可；[Kimi モデル一覧](https://platform.kimi.com/docs/models)）。
- [Kimi K2.6](https://kimi.ai/) - **2026-04-20~21**。1T MoE / 32B アクティブ、256K コンテキスト。コーディング強化、長期マルチステップ実行、**最大 1,000 体協調エージェント群**。`thinking.keep="all"` 永続推論対応。OpenClaw v2026.4.20+ のデフォルト。**API 終了**：`kimi-k2.6` は新規登録終了済み（2026-11-01 以前の登録アカウントは 2026 年 12 月末の全面停止予定まで利用可；Kimi K3.1 Pro へ移行推奨、[Kimi モデル一覧](https://platform.kimi.com/docs/models)）。
- [Kimi K2.5](https://kimi.ai/) - 2026 年 1~2 月。1T 総 / 32B アクティブ MoE。ネイティブマルチモーダル、最大 100 並列子エージェント。オープンソース。⚠️ 2026-05-25 にサポート終了；新規登録ユーザーには提供されず、**2026 年 8 月 31 日にプラットフォームから完全廃止** —— K2.6 へ移行を。
- [Kimi Code](https://kimi.ai/) - CLI（`2.10.1`）・Desktop（`1.7.1`）・VS Code にわたる Moonshot のコーディングスイート。MCP・Skills・Plugins・Hooks・ACP および実験的 Tower マルチエージェントに対応（コーディングエージェント節を参照）。

### ByteDance (Doubao / 豆包) 🇨🇳

- [Doubao-Seed-2.2-Turbo](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-2-turbo) - 🆕 🇨🇳 **2026年12月15〜16日（ホスト型モデル GA；Force カンファレンス）**。Volcengine Ark 上で提供される ByteDance の次世代商用 Seed モデル（`doubao-seed-2-2-turbo-261215`）。**1,024K コンテキスト／256K 最大出力**と**音声入力理解**（[Ark モデル一覧](https://docs.volcengine.com/docs/zh/ark/model-list.md)）に対応し、安定したタスク計画・ツール呼出・オフィス調査・データ分析およびゲーム開発・3D モデリングなどマルチモーダルエージェント業務向け（公開重みなし；公式料金表は未独立抽出）。
- [Seed 2.1](https://seed.bytedance.com/en/seed2_1) - 🆕 汎用 Agent タスクと一貫したコーディング向け現行 Seed モデル；公式評価と製品アクセス先を掲載。
- [Doubao 2.0](https://www.taipeitimes.com/News/biz/archives/2026/02/16/2003852382) - **2026-02**。実タスク実行に振り切ったエージェント時代向けアップグレード。ByteDance のコンシューマー AI アプリを支える。
- [Seedance 2.0](https://economictimes.indiatimes.com/us/news/seedance-2-0-goes-live-as-bytedances-ai-videos-ignite-china-market-rally/articleshow/128150649.cms) - **2026-02**。マルチモーダル・シネマグレード動画生成、2K 解像度、Seedance 1.5 より約 30% 高速。
- [Doubao-Seed-2.0 Pro](https://seed.bytedance.com/en/seed2) - Seed 2.0 Pro は ByteDance Seed 2.0 系列の推論・Agent 作業向けモデル；エンドポイントと料金は利用地域の ModelArk カタログを参照。
- [Doubao-Seed-2.0 Lite](https://seed.bytedance.com/) - 一般生産負荷向け。
- [Doubao-Seed-2.0 Code](https://seed.bytedance.com/) - ソフトウェア開発: コード生成・デバッグ・レビュー。
- [Seed-Evolving（`doubao-seed-evolving`）](https://docs.volcengine.com/docs/ark/latest-model?lang=zh) - 🇨🇳 Volcengine Ark 上で提供される ByteDance の Agent／コーディング向け Seed シリーズ。ローリングなモデル ID（初版 2026-06-23、1M コンテキスト 2026-07-14、最新 Agent・ハルシネーション対策調整 2026-11-05）を採用し、エンドポイント移行なしで自動的に最新版へ更新。
- [BAGEL](https://github.com/bytedance-seed/BAGEL) - オープンソースのマルチモーダル基盤モデル、テキスト・画像・動画の理解と生成を統合。

### Amazon (Nova & Ergo)

- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) - 🆕 **2026年12月1日**。Amazon Frontier Model Research (FMR) によるソフトウェア開発・長期エージェント向けオープンウェイト MoE 推論モデル（Nova 2 とは別系統）：**総 1.1T / 稼働 55B**、**1M** コンテキスト、最大出力 **128K**（`131,072`）。[Hugging Face 重み](https://huggingface.co/Amazon-FMR/Ergo)（MXFP4/MXFP8/BF16、SGLang・vLLM 初日対応）に加え、[Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)（`amazon.ergo-1.0`）は 100 万トークンあたり **$1 / キャッシュ $0.03 / 出力 $3**（Trainium3 で 400+ tok/s、ゼロデータ保持；Turbo は限定プレビュー）。非 OSI の **Amazon Ergo Open-Weights License**（連続 12 か月の総売上が 2,000 万ドル超の MaaS 事業者は別途契約が必要）。
- [Amazon Chronos-3](https://huggingface.co/amazon/chronos-3-large) - 🆕 **2026年11月30日**。Apache-2.0 の事前学習済み時系列基盤モデル群（5 サイズ）。ゼロショットの単変量・多変量・共変量・テキスト誘導予測に対応。
- [Nova 2 Omni](https://docs.aws.amazon.com/nova/) - Amazon Nova 2 の公式ラインナップに掲載されたマルチモーダル理解・生成モデル。
- [Nova 2 Pro](https://docs.aws.amazon.com/nova/) - Nova 2 系列の推論モデル；アクセス方法、提供地域、対応モダリティは Amazon Nova 2 公式ガイドを参照。
- [Nova 2 Lite](https://aws.amazon.com/nova/) - **2025-12-02**。1M コンテキスト + "thinking effort" 調整。
- [Nova 2 Sonic](https://aws.amazon.com/nova/) - **2025-12-02**。リアルタイム音声対音声モデル。多言語。
- [Nova Act](https://aws.amazon.com/nova/) - **2025-12-02**。ブラウザ Web タスクエージェントサービス。Nova 2 Lite 駆動で再ローンチ。
- [Nova Forge](https://aws.amazon.com/nova/) - **2025-12-02**。カスタム Nova モデル訓練の「オープントレーニング」サービス。

### NVIDIA (Nemotron)
- [NVIDIA Nemotron 4（Super / Ultra / Lightning）および Nemotron 3.5 Decision](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) - 🆕 **2026年12月1日（GTC ロードマップ）；Nemotron 3.5 Decision は 2026年12月15日に公開重み出荷**。Nemotron Coalition による Nemotron 4 群（**Nemotron 4 Super** は 2027 年初頭予定、未 GA）と併せて発表され、**Nemotron 3.5 Decision** は **2026-12-15** に公開重みが提供開始：**8.49B** 密 Ministral-3 双方向アテンション判定モデル（131,072 / 128K コンテキスト、1 パス JSON `choice`/`noul`/`score` 出力によるツール選択・ルーティング、vLLM/SGLang/Transformers 対応、Hugging Face の [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)＆[NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)、[NVIDIA 技術ブログ](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/)）、非 OSI **`OpenMDW-1.1`** ライセンス（商用・非商用利用可）。
- [NVIDIA Nemotron-Cascade](https://huggingface.co/collections/nvidia/nemotron-cascade) - 🆕 **NeurIPS 2026 最優秀論文賞（2026年12月8日）**。カスケード強化学習で訓練された汎用推論モデル系列（`8B`/`14B-Thinking` および `Nemotron-Cascade-2`、[arXiv 2512.13607](https://arxiv.org/abs/2512.13607)、[NeurIPS 受賞発表](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)）。NVIDIA Open Model License で重みを公開。
- [NVIDIA Nemotron-Labs Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) - 🆕 **2026年12月18日（公開重み；[研究ページ](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)）**。ハイブリッド Mamba-MoE-Attention 推論・コーディングモデル（総約 30B／31.58B パラメータ、稼働約 3B、52 層・128 ルーティングエキスパート、1M／1,048,576 コンテキスト、単一 GPU で vLLM `>=0.25.1` 対応）。`NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` 由来、非 OSI **`OpenMDW-1.1`** ライセンス（Terminal Bench 2.1 85.3・SWE Verified 75.7 は NVIDIA ベンダー報告値）。
- [NVIDIA Nemotron-Labs Dory2.0-4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) - 🆕 **2026年12月22日（公開重み；[研究ページ](https://research.nvidia.com/labs/nemotron/dory2.0/)、[arXiv:2610.12582](https://arxiv.org/abs/2610.12582)）**。4B ループ型ハイブリッド Gated DeltaProduct＋Attention 言語モデル（英語、最大 256K コンテキスト、リクエストごとに 1〜4 ループ設定可能、BF16/NVFP4/GGUF 提供）、非 OSI **`OpenMDW-1.1`** ライセンス；上流 vLLM・`llama.cpp` 対応はレビュー PR／フォーク段階であり、モデルカードの数値は NVIDIA による単一実行測定。
- [NVIDIA Nemotron-Labs-Sigma（3B / 8B）](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct) - 🆕 🧪 **2026年10月5日（HF 重み；NeurIPS 2026 展示）**。オープンウェイトの 3B・8B 連続空間（16 次元）拡散言語モデル（base・SFT instruct・少ステップ蒸留・自己投機チェックポイント、[arXiv:2610.02665](https://arxiv.org/abs/2610.02665)）。KV キャッシュ再利用と並列ブロック復号に対応し、`nvidia-nemotron-open-model-license`（非 OSI；商用・非商用利用可）で提供。
- [Nemotron 3.5 Lightning](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) - 効率的な Agent 作業向け公開重みモデル、総30B・稼働3B；公式 BF16/NVFP4 チェックポイントがあり、各成果物の NVIDIA ライセンスを確認。
- [Nemotron 3.5 ASR](https://developer.nvidia.com/nemotron) - **2026-06-06**。NVIDIA の 600M パラメータ・キャッシュアウェアなストリーミング音声認識モデル — 40 の言語ロケールでリアルタイム文字起こし。
- [Nemotron 3 Ultra (550B)](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/) - 🆕 **2026-06-04**。長時間稼働エージェント向けの、550B 総 / 55B アクティブのハイブリッド Mamba-Transformer MoE オープンウェイトモデル。米国オープンモデルの中でフロンティア級の推論、Blackwell に最適化。
- [Nemotron-Labs-TwoTower](https://huggingface.co/nvidia/Nemotron-Labs-TwoTower-30B-A3B-Base-BF16) - 🆕 🧪 **2026-07-01**。NVIDIA Research のオープンウェイト拡散言語モデル。凍結した Nemotron-3-Nano-30B-A3B バックボーンから適応 — 片方のタワーがコンテキストを保持し、もう片方がトークンを並列に生成することで、再訓練なしに約 2.4× のスループットを実現。
- [Nemotron 3 Super](https://developer.nvidia.com/nemotron) - 2026-03-11（GTC）。120B 総 / 12B アクティブ、1M コンテキスト。前世代比 5 倍のスループット。
- [Nemotron 3 Nano](https://developer.nvidia.com/nemotron) - **2025-12-15**。経済的な Transformer-Mamba ハイブリッド MoE。
- [Nemotron 3 Nano Omni](https://blogs.nvidia.com/blog/nemotron-3-nano-omni-multimodal-ai-agents/) - **2026-04-28**。30B-A3B ハイブリッド MoE、ネイティブマルチモーダル。同等オープン omni モデル比 9 倍スループット。MMlongbench-Doc / OCRBenchV2 / WorldSense / DailyOmni / VoiceBench で 6 リーダーボード首位。

### Tencent (Hunyuan) 🇨🇳

- [Tencent Hunyuan Hy ASR 3.0](https://cloud.tencent.com/document/product/1093/135476) - 🆕 🇨🇳 **2026年12月14日（ホスト API；[arXiv:2611.14908](https://arxiv.org/abs/2611.14908)）**。Tencent Cloud のリアルタイム音声認識 PaaS エンジン（`Hy-ASR-3.0-preview`；無料 20 並列、5 分以内 16k モノラル PCM、ホットワード・Q&A・要約の外部文脈対応；公開重みなし）。普通話・英語・中国諸方言に対応（Tencent Cloud 文書は 20 方言を列挙、技術報告は広東語含む 13 方言群を記載；時間単価は一次料金表未確認のため省略）。
- [Tencent Hy4](https://huggingface.co/tencent/Hy4) - 🆕 🇨🇳 **2026年11月（重み公開）**。**総 770B / 稼働 49B** テキストパラメータ（＋1.23B ViT・3.3B DFly2 ドラフタ）と 1M コンテキストを備えるマルチモーダル旗艦 MoE（BF16 約 1.55 TB）。独自ライセンス **Tencent Hy License**（OSI オープンソースではない；[GitHub](https://github.com/Tencent-Hunyuan/Hy4)）。プレビュー別名 `hy4-preview` は **2026-12-07**（北京時間）に提供終了し、未移行呼び出しは `hy4` 料金で `hy4` へ自動切替（[CloudBase 告知](https://docs.cloudbase.net/changelog/updates/hy4-preview-offline)）。
- [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash) - 🆕 🇨🇳 **2026年11月16〜18日（重み公開；[研究ページ](https://hy.tencent.com/research/hy4-flash)）**。高コスト効率マルチモーダル MoE（**総 224B［64B Engram 含む］ / 稼働 12B**、BF16 safetensors 約 220.25B、ネイティブ 1M コンテキスト）。非 OSI **Tencent Hy License v1.0**（Apache-2.0 派生；年商 5,000 万ドル超または MAU 1 億人超の MaaS 事業者は別途書面許諾が必要）。[Fireworks サーバーレス](https://fireworks.ai/blog/hy4-flash-on-fireworks)（11/25；1M あたり $0.07/$0.003/$0.281、初期 512K 文脈）でも提供され、Fireworks SII は CorporateBench・金融での費用対効果を報告する一方、HealthBench Professional（16/18）と DeepSWE（19/22）では下位。
- [Hunyuan Hy3](https://huggingface.co/tencent/Hy3) - 推論とツール利用向け Apache-2.0 の公開重み MoE；公式チェックポイントと導入手順を提供。
- [Hunyuan Hy3 Preview](https://hy.tencent.com/hy3-preview) - 🇨🇳 **2026-04**。正式版 Hy3 に先立つプレビュー："fast-slow thinking fusion" アーキテクチャ、推論効率 40% 改善、vLLM と SGLang 対応。GitHub / Hugging Face / ModelScope / GitCode でオープンソース化。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTencent-Hunyuan%2FHy3-preview&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### Tencent (WeChat Vision) 🇨🇳

- [Tencent WeMM-Embedding-Omni](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B) - 🆕 🇨🇳 **2026年12月9日（[arXiv:2612.15097](https://arxiv.org/abs/2612.15097)）**。テキスト・画像・視覚文書・音声・ネイティブ音声付き動画の混在入力と `64–4096` の Matryoshka 次元に対応する汎用オムニモーダル埋め込みモデル群（**0.9B / 3B / 5B / 9B / 35B-A3B**）；論文報告 MMEB-v3 総合 65.4（35B-A3B）/ 64.7（9B）。モデル重みは Apache-2.0、[コードリポジトリ](https://github.com/Tencent/WeMM-Embedding)の `LICENSE` は Tencent 前文付き Apache-2.0 および `THIRD_PARTY_NOTICES.md`（前文のため GitHub 表示は `NOASSERTION`）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/WeMM-Embedding?style=flat-square)

### Apple

- [Apple Foundation Models 3 / ADM 3 Cloud](https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models) - **2026年6月8日**。端末向け AFM 3 Core/Core Advanced、サーバー向け AFM 3 Cloud/Cloud Pro、Private Cloud Compute 上の画像生成用 ADM 3 Cloud の5モデル。
- [OpenELM](https://machinelearning.apple.com/research/openelm) - Apple Silicon オンデバイス向けオープンソース効率言語モデル（270M~3B）。

### Samsung

- [Samsung Gauss2](https://news.samsung.com/sg/samsung-electronics-hosts-samsung-developer-conference-korea-2024-unveils-its-improved-gen-ai-model) - Samsung が公式に説明する独自マルチモーダル系列で、内部業務向け Compact・Balanced・Supreme を提供；公開 Gauss 2.3 API/モデルカードは今回未確認。

### Upstage

- [Upstage Solar Mini 4.5（`solar-mini-4-5`）](https://www.upstage.ai/blog/en/solar-mini-4-5) - 🆕 **2026年12月3日（GA；プレビュー 11 月 23 日）**。プロプライエタリのホスト型 34B 総／3B 活性 MoE（`solar-mini-4-5-261203`、最大入力 524,288 トークン、OpenAI 互換 API、ツール呼び出し・構造化出力対応）。定価 100 万トークンあたり **$0.10/$0.40**（2026-12-15 UTC まで 90% 割引；セルフホストは要問い合わせ、`solar-mini-4` エイリアスは転送済みで `solar-mini-4-260922` は 2026-12-30 KST に非推奨化；ブログのスコアはベンダー申告）。

### StepFun 🇨🇳

- [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) - 🆕 🇨🇳 **2026年10月15日（公開重み Preview）；2026年12月1日（Step 5 正式版 API）**。公開重みマルチモーダル MoE Preview（HF safetensors 604B / 公式ブログ記載 600B 総パラメータ・稼働 27B、92 ブロック、1M コンテキスト、視覚入力）、独自 StepFun ライセンス（[ブログ](https://platform.stepfun.ai/blog/inside-step-5-preview)）。[12月1日正式公開の Step 5](https://www.stepfun.com/news/step-5) は 1M コンテキストのホスト型マルチモーダル API（テキスト・画像・動画入力）として StepFun・Alibaba Cloud Bailian（`stepfun/step-5`、出力 ¥20/1M）・[OpenRouter](https://openrouter.ai/stepfun/step-5)（$1.00/$2.70 per 1M）で商用提供され、公開重み Preview とは区別。**Step Plan 経路更新**：`step-5-preview` は **2026-12-18 12:00（北京時間）に Step Plan で提供終了**（[告知](https://platform.stepfun.com/docs/zh/announcements/step-5-preview-retirement)；`step-5` へ移行、従量 Open Platform API と公開重みは影響なし）、`step-router-v1` も **2026-12-22 12:00（北京時間）** に Step Plan 終了予定（[告知](https://platform.stepfun.com/docs/zh/announcements/step-router-v1-retirement)；`step-5` または `step-3.7-flash` へ移行）。
- [Step 3.7 Flash](https://huggingface.co/stepfun-ai/Step-3.7-Flash) - Agent コーディングと検索向け Apache-2.0 の公開重み視覚言語 MoE；公式導入手順を提供。
- [Step 3.5 Flash](https://github.com/stepfun-ai/Step-3.5-Flash) - **2026-02**。オープンウェイト 196B MoE（11B アクティブ）の推論 + エージェントモデル。より大きな旗艦と互角に渡り合う。

### Baichuan 🇨🇳

- [Baichuan-M4 (research)](https://arxiv.org/abs/2606.08982) - **2026年6月8日**。推論モデル、長期患者メモリ、根拠検索、マルチモーダル臨床ツールを組み合わせた継続ケア向け医療 Agent システムの研究報告；論文は API や重みの一般公開を保証しない。
- [Baichuan-M3-235B](https://huggingface.co/baichuan-inc/Baichuan-M3-235B) - 公式235B医療分野モデルで、Apache-2.0 の重みをダウンロード可能。
- [Baichuan-M3 Plus](https://github.com/baichuan-inc/baichuan-mcp-servers/blob/main/packages/baixiaoying-mcp-server/README_EN.md) - 対象機関向け申請制アクセスを提供する医療分野モデル；利用可能範囲と用途制限は Baichuan の規定に従う。

### Inflection AI

- [Inflection 2.5 / Pi](https://inflection.ai/labs) - Inflection の過去世代；研究所はパーソナル AI 研究と Pi 製品の開発を継続しており、放棄済みプロジェクト扱いは適切でない。

### 01.AI 🇨🇳

- [Yi-Lightning](https://www.01.ai/) - **2024年10月**。過去の100B MoE モデル；現在の01.AI製品には2026年7月公開の TrueNorth など企業向けプラットフォームが含まれる。

### 中国科学院 🇨🇳

- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - **2026年4月**。ScienceOne と分野特化モデルを中心に構成された中国科学院の科学 AI システムで、研究ワークフロー用ツールを備える。

### 中関村学院（ZGCM） 🇨🇳

- [ZGCM-1.5-27B](https://huggingface.co/zgcagi/ZGCM-1.5-27B) - 🆕 🇨🇳 **2026年12月6日（[arXiv:2612.09708](https://arxiv.org/abs/2612.09708)）**。Qwen3.8-27B から事後学習された完全オープンな Apache-2.0 の 27B マルチモーダルエージェント LLM（256K コンテキスト、テキスト＋画像；MIT データセット `zgcagi/ZGCM-1.5-Data`、Apache-2.0 コードは [zgcagi/ZGCM-1.5](https://github.com/zgcagi/ZGCM-1.5)）。モデルカードはベンチマーク特化が推論長や余計なツール呼び出しを増やす恐れを明記（スコアは著者報告）。 ![GitHub stars](https://img.shields.io/github/stars/zgcagi/ZGCM-1.5?style=flat-square)

### 上海創智学院（SII） 🇨🇳

- [Nex N3-266B-Base](https://huggingface.co/nex-agi/Nex-N3-266B-Base) - 🆕 🇨🇳 **2026年12月8日（HF 重みは Apache-2.0；[arXiv:2612.19608](https://arxiv.org/abs/2612.19608)；付随リポジトリ [`sii-nex/Nex-N3-266B-Base`](https://github.com/sii-nex/Nex-N3-266B-Base) にトップレベル `LICENSE` なし）**。上海創智学院公式の疎アテンション MoE ベースモデル群（総 266B / 稼働 13B、ネイティブ 1M 文脈；15.8T トークン `Nex N3-266B-Base` と 15.4T `Phase3`）、500B 超の検証済み事前学習データおよび Tiny-SFT 評価スイートを同時公開。 ![GitHub stars](https://img.shields.io/github/stars/sii-nex/Nex-N3-266B-Base?style=flat-square)

### Aleph Alpha

- [Aleph Alpha Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini) - 🆕 **2026年12月12日（公開重み）**。Apache-2.0 の英語・ドイツ語研究用 MoE（**総 11.9B / 稼働 0.65B**、vLLM 対応）。Bienenelfe 1 の事前学習と Bienenelfe 1.1 の事後学習レシピを縮小規模で再現し、Base・SFT・GGUF も併せて公開；学術 MoE 実験向けであり、本番運用や AI システム統合は**非推奨**と明記。

### Meituan（LongCat） 🇨🇳

- [LongCat-2.5](https://www.longcatai.org/models/) - 🆕 🇨🇳 **2026年11月2日（プレビュー 9月25日；2026年11月に MIT 重みを公開）**。Meituan のネイティブマルチモーダル MoE 旗艦（**総 1.6T / 稼働約 48B**、1M コンテキスト、最大 128K 出力、離散視覚トークン）。視覚コーディングとエージェントハーネス向けに大規模長期 RL 学習を実施（[ブログ](https://longcat.ai/blog/longcat-2.5/)）；ホスト API に加え、[Hugging Face](https://huggingface.co/meituan-longcat/LongCat-2.5)（MIT 量子化版 [LongCat-2.5-W4A4](https://huggingface.co/meituan-longcat/LongCat-2.5-W4A4) 含む）と [ModelScope](https://modelscope.cn/models/meituan-longcat/LongCat-2.5) で **MIT ライセンス公開重み**を提供（BrowseComp・Terminal Bench・DeepSWE スコアはベンダー報告）。

### iFlytek（Spark）

- [Spark-X2.6（4B / 1.7B）](https://huggingface.co/XHToken/Spark-X2.6-4B) - 🆕 🇨🇳 **2026年10月19日（公開重み）**。Hugging Face の `XHToken` 組織で公開されている iFlytek（科大訊飛）の Apache-2.0 オンデバイスエージェントモデル群（4B・4B-Base・[1.7B](https://huggingface.co/XHToken/Spark-X2.6-1.7B)・[GGUF](https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF)、英中対応・Transformers）；12 月 14 日の中国メディア集計では Spark X2.5/X2.6 および派生版の累計 HF ダウンロードが 1,001 万回超と報じられた。

### Huawei（openPangu）

- [openPangu 2.0（Pro / Flash）](https://huggingface.co/openpangu/openPangu-2.0-Pro) - 🆕 🇨🇳 **2026年7〜9月（7 月 30 日重み公開；9 月 28 日事前学習・SFT・RL コード公開）**。Huawei Ascend NPU ネイティブ学習の公開重み MoE ファミリー（約 34T トークン学習、512K コンテキスト、1:2 DSA+SWA ハイブリッド MLA、4 分岐 mHC 残差、3 ヘッド MTP 自己投機）：**openPangu-2.0-Pro**（約 505B 総 / 約 18B 稼働；HF safetensors 約 541.5B）および **[openPangu-2.0-Flash](https://huggingface.co/openpangu/openPangu-2.0-Flash)**（約 92B 総 / 約 6B 稼働）。Hugging Face で承認ゲート付き（`extra_gated_eu_disallowed`）、非 OSI 独自規約 **openPangu Model License Agreement v2.0**（カードのベンチマークはベンダー報告）。

### SenseTime（SenseNova）

- [SenseNova 6.9 Flash（商湯日日新）](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902) - 🆕 🇨🇳 **2026年12月14日**。理解・生成統合アーキテクチャに基づく SenseTime の商用 Flash クラスモデル。Blender 連携を含む 3D シーン構築、対話型仮想環境生成、コードからの動画生成（**Code2Video**）に対応；ホスト API 料金は 100 万トークンあたり**入力 ¥1・出力 ¥4・キャッシュ入力 ¥0.1**。Moore Threads MTT S5000・Cambricon MLU590・MetaX C500 等の国産チップに最適化（学習時間の約 30% を推論アイドル計算資源で賄う）；DeepSWE・AutomationBench・WorkbuddyBench の優位性は自社報告（公開重みなし）。
- [SenseNova Loop-9B（商湯日日新 Loop-9B）](https://sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435) - 🆕 🇨🇳 **2026年11月17日（Apache-2.0 公開重み＆コード）**。ループ型マルチモーダル Transformer（約 9B パラメータ／safetensors 約 9.66B；2 回層ループ＋多様体拘束ハイパー接続 mHC により推論等価 約 14.6B）。テキスト＋画像入力・**512K コンテキスト**・公式 AWQ 4-bit 約 4.9 GB に対応（[Hugging Face](https://huggingface.co/sensenova/SenseNova-Loop-9B)、[GitHub](https://github.com/OpenSenseNova/SenseNova-Loop)）。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-Loop?style=flat-square)

### Xiaomi（MiMo）

- [Xiaomi MiMo-V2.6（Pro / Flash / Pro-UltraSpeed）](https://mimo.xiaomi.com/mimo-v2-6/article) - 🆕 🇨🇳 **2026年9月22日（MIT 公開重み）**。コーディング・コンピュータ操作・3D に対応する 1M コンテキストのネイティブオムニモーダル公開重みシリーズ：**[MiMo-V2.6-Pro-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)**（約 1.02T パラメータ）、**[MiMo-V2.6-Flash-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)**（約 310.8B パラメータ）、ホスト版 `Pro-UltraSpeed`（最大 20 倍速）に加え RL 学習コード・環境も公開（Pro の AA Intelligence Index v4.3 46.32 点はベンダー／スナップショット引用；MiMo-V2.5 API は 2026-10-21 終了）。

### General Reasoning

- [Relic-Y2K-20B-Chat](https://www.gr.inc/releases/relic) - 🆕 **2026年12月17日（Apache-2.0 公開重み）**。General Reasoning 初の時点固定（1999 年末カットオフ）言語モデル（約 20.36B BF16 パラメータ、独自 `Y2kSwaForCausalLM` 構造、[Hugging Face 非ゲート重み](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat)）。時系列予測や非汚染評価向けで、ホスト API は入力 `$0.10` / 出力 `$0.30` per 1M トークン。

### Prime Intellect

- [Prime Intellect INTELLECT-5-mini](https://www.primeintellect.ai/pretraining) - 🆕 **2026年12月22日（事前学習結果のみ公開；重み未公開）**。総 87B / 稼働 3.6B パラメータの MoE モデル。1,024 基の H100 で 5.5 日間・5.5T トークンを学習し、自律オペレーターエージェントがインフラ側へ人手介入ゼロで 91.6% のグッドプットを達成（著者報告の UncheatableEval フィルタ版損失 0.5540 BPB・コード 0.3485；重みと技術報告は 2027 年公開予定）。
- [Prime Intellect INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4) - 🆕 **2026年12月18日（MIT 公開重み；[ブログ](https://www.primeintellect.ai/blog/intellect-4)）**。テキスト専用の 284B 総／13B 稼働 MoE 推論モデル（1M コンテキスト、MXFP8＆BF16 重み、`low`/`high`/`max` 推論努力度）。`deepseek-ai/DeepSeek-V4-Flash-Base` 由来で Jinja チャットテンプレート非搭載（`PrimeIntellect-ai/renderers` 経由；vLLM は `main` 対応・`0.37.0` 収録予定）。カードの比較ベンチマークは異なるハーネスを用いた Prime Intellect ベンダー報告値。

### Liquid AI

- [Liquid AI `LFM3-1.7B`](https://huggingface.co/LiquidAI/LFM3-1.7B) - 🆕 **2026年12月（非ゲート公開重み、非 OSI `LFM Open License v1.0`；[`arXiv:2612.00514`](https://arxiv.org/abs/2612.00514)）**。多言語対応の 1.7B 小型エッジ基盤モデル（Hugging Face 13.7 万 DL 超）。12 月 21 日公開の投機デコードドラフトモデル（`LFM3-1.7B-DFlash2` / `LFM3-VL-2B-DFlash2`）と連携。

### Subquadratic

- [SubQ Savant 1.5（`subq-savant-1.5`）](https://subq.ai/subq-savant-1-5) - 🆕 **2026年12月21日（商用ホスト型 API GA；公開重みなし）**。1 リクエスト最大 **4M トークン**の超長文コンテキスト推論モデル。定価は 100 万トークンあたり入力 **$0.10**／キャッシュ入力 **$0.01**／出力 **$0.50**（長文割増なし；公開 7 日間 50% 割引プロモ実施）、Subquadratic コンソール・[Vercel AI Gateway](https://vercel.com/changelog/subq-savant-1-5-now-available-on-ai-gateway)（`subquadratic/subq-savant-1.5`）・OpenRouter・OpenCode・Baseten 等で利用可能。

### Reflection AI

- [Reflection AI Beam 2.0 Base（Trusted Access Program）](https://reflection.ai/blog/beam2-base-access) - 🆕 **2026年12月21日（Trusted Access Program 申請受付開始；商用重みは 2027 年初頭予定・未公開）**。総 839B / 稼働 39B のスパース MoE を 30.7T トークンで事前学習し、4 ストリーム norm-pinned 残差構造・MuonH オプティマイザ・GLAD-MTP 投機的デコーディングを採用（[事前学習報告](https://reflection.ai/blog/pretraining-beam2)；ベンダー報告で Beam 1.0 Base 比 2 倍の学習効率と 30〜50% 高速な推論）；社内アライメントチームを持つ審査済み企業は安全性レビュー完了後の 2027 年初頭に商用ライセンスで生ベース重みを利用可能予定。

---

## 🎨 マルチモーダルと生成 AI

*画像・動画・音声・音楽の生成と編集のためのツールとモデル。*

### 画像生成

- [Meta Muse Image 2](https://dev.meta.ai/docs/muse-image) - 🆕 **2026年12月15〜16日（商用ホスト型 API GA；公開重みなし）**。Meta Model API（`https://api.meta.ai/v1`）・Muse Code・Muse アプリで提供される第 2 世代画像生成・編集モデル（`muse-image-2.0`；[ブログ](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)）。OpenAI 互換 `POST /v1/images/generations`・`POST /v1/images/edits`（Responses/Chat Completions 非対応）でテキストと最大 10 枚の参照画像から生成・編集でき、写実性・インフォグラフィック精度・キャラクター一貫性を強化。
- [Tencent Hunyuan Hy Image 3.5（混元图像 3.5）](https://hy.tencent.com/research/hy-image35) - 🆕 🇨🇳 **2026年12月17日（商用ホスト型 API；公開重みなし）**。Agentic クリエイティブ工程向けに [Tencent Cloud TokenHub](https://cloud.tencent.com/tokenhub/hy-image-v3.5)・MPS/VOD・元宝／WorkBuddy／ima で提供される Tencent Hunyuan の画像生成・編集モデル。最大 5 枚の参照画像、2K 出力、透過 PNG（Alpha）生成、一貫シリーズ組画像、枠／手書き／矢印の視覚指示、10 言語以上のマルチターン編集に対応（ベンダー公表 API 料金 ¥0.20 / 2K 出力画像）。
- [Canva Cora](https://www.canva.com/newsroom/news/cora-ai-creative-partner/) - 🆕 **2026年12月8日**。Free・Pro・Business 向けにグローバル展開を開始した Canva のホスト型 AI クリエイティブパートナー。単一の指示からプレゼン・Web サイト・ホワイトボード・動画・メール等の編集可能なプロジェクトを一括構築し、Standard / Premium / Ultra の 3 階層を提供。
- [Qwen-Image-3.0-Pro](https://docs.qwencloud.com/changelog/models) - 🆕 🇨🇳 **2026年12月8日（シンガポール／グローバル展開）**。最大 4.5K 入力トークン、高密度レイアウト（新聞・メニュー・絵コンテ）、10 px 文字描画に対応する Alibaba ホスト型画像生成モデル（公開重みの記載なし）。
- [Nano Banana 3 (gemini-nano-banana-3)](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3) - 🆕 **2026年12月8日（GA）**。Google の次世代画像生成・編集モデル（`1K`/`2K`/`4K`/`8K`、2K/4K/8K 直接アップサンプリング、ネイティブ透過アルファ、3〜6 レイヤー分解、マスク編集、レイヤー付き SVG、およびプロンプト可能な高密度視覚認識：ピクセル整合の高密度インスタンスセグメンテーション・制御可能な単眼メートル深度・カメラ空間 3D 表面法線、SynthID + C2PA；131K 入力 / 65K 出力）。有料 Gemini Developer API・ビジネス版で 100 万トークンあたり入力 **$1.50**、テキスト/思考出力 **$7.50**、画像出力 **$30**（1K **$0.0336**・2K **$0.0504**・4K **$0.113**・8K **$0.3402** 相当、[料金表](https://ai.google.dev/gemini-api/docs/pricing)）；コンシューマ面へ順次展開（[ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)）。
- [SenseNova U1.6 8B](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT) - 🆕 🇨🇳 **2026年11月24日（[SenseTime 公式発表](https://sensetime.com/cn/news/sensenova-u1-6-open-source-20261124-1152)）**。高密度インフォグラフィックやタイポグラフィ向けにネイティブ自己修正（生成 → 検証 → 修正）を備えた SenseTime の Apache-2.0 8B 統合 MoT 画像生成・編集モデル。GGUF・ComfyUI ビルドおよび [OpenSenseNova/SenseNova-U1](https://github.com/OpenSenseNova/SenseNova-U1) コードを公開（ベンチマーク向上は自社報告）。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-U1?style=flat-square)
- [Unlimited SVG](https://github.com/baidu/Unlimited-SVG) - 🆕 🇨🇳 **2026年12月1日**。DeepSeek-OCR を基盤に約 0.5B の稼働パラメータで任意画像を構造化・編集可能な SVG に再描画する Baidu の MIT オープンウェイトモデル；[Hugging Face 重み](https://huggingface.co/baidu/Unlimited-SVG)。 ![GitHub stars](https://img.shields.io/github/stars/baidu/Unlimited-SVG?style=flat-square)
- [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) - 🆕 🇨🇳 **2026年12月9日（技術報告とサンプルのみ）**。視覚・動き・テキストおよび **CodeAudio** による JS デコード音声・効果音・音楽を単一の SVG 風コード表現で生成する Alibaba Qwen の研究試作（[ブログ](https://qwen.ai/blog?id=qwen-svg)、[論文](https://arxiv.org/abs/2612.15631)、CC BY 4.0 は論文のみ）；**モデルの重み・推論コード・API・LICENSE ファイルはいずれも未公開**（実用には実行可能な Unlimited SVG を参照）。 ![GitHub stars](https://img.shields.io/github/stars/QwenLM/Qwen-SVG?style=flat-square)
- [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1) - 🆕 **2026年12月3日**。Black Forest Labs の高速画像生成・編集モデル。約 3 秒での生成と API 経由の大規模編集向けに設計（1 MP あたり `fast` $0.015 / `quality` $0.030）。
- [Ideogram 4.6](https://ideogram.ai/models/4.6/) - 🆕 **2026年12月9日（公開重みリリース）**。ホスト型 Ideogram 4.6 画像編集・生成モデルおよび API（最大 4K の局所精密編集）に加え、9.3B 公開重み **[Ideogram 4.6 Dev](https://ideogram.ai/models/4.6-dev/)** を公開（[Hugging Face](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev) に bf16 38 GB / fp8 21 GB / nf4 14 GB；重みは [Ideogram 4.6 Non-Commercial Model Agreement](https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/) で年商 100 万ドル未満の商用利用可、OSI オープンソースではない；コードは Apache-2.0 の [ideogram-oss/ideogram4.6](https://github.com/ideogram-oss/ideogram4.6)；ホスト版の Precise Edit モードは公開重みに非搭載）。
- [MiniMax H3-Image](https://www.minimax.io/blog/minimax-h3-image) - 🆕 🇨🇳 **2026年11月10日**（HF 重み 11月3日）。H3 ベースのオープンウェイト 4K（`4096×4096`）画像生成・編集モデル。最大 16 枚の参照画像に対応（MiniMax H3-Image Community License）；[Hugging Face 重み](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)。
- [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) - 🆕 🇨🇳 **2026年11月9日**。ByteDance Seed の次世代画像生成・多段階編集モデル。写実性と反復編集時の一貫性を強化。
- [Nano Banana 2 Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image) - Google の効率重視の画像生成・編集モデルで、Gemini API の ID は `gemini-3.1-flash-lite-image`。
- [Grok Imagine Image 2.0](https://x.ai/news/grok-imagine-image-2) - 🆕 **2026年8月7日**。SpaceXAI の画像生成 / 編集モデル — マジックワンド編集、セグメンテーション、背景除去、マルチリファレンス編集（最大 5 枚）、スマートリサイズに対応；ローンチ時点で **text-to-image と画像編集の両部門で Arena 世界 2 位**。grok.com/imagine、iOS/Android、API（`grok-imagine-image-2.0`）で利用可能。
- [Meta Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07**。MSL 発の Meta 最先端画像生成モデル — Web 検索・コード実行・自己修正を経てから画像を生成するエージェント型設計。Instagram Stories（米国）と一部の国の WhatsApp で展開（Facebook は近日対応）。Meta AI アプリと meta.ai でも利用可能。
- [Midjourney V8.1 / V8.2 Edit (alpha)](https://updates.midjourney.com/alpha-changelog-9-2-26/) - **2026年9月3日更新**。alpha サイトに V8.2 Edit を追加し、指示による編集と最大4枚の参照画像に対応；主生成モデルは引き続き V8.1。
- [FLUX.2 Pro / Flex / Dev / Klein](https://bfl.ai/blog/flux-2) - 🆕 **2025-11-25**。Black Forest Labs の次世代ファミリー。SOTA 画質、マルチリファレンスの一貫性（最大 10 枚）、文字描画の大幅改善；オープンウェイトの 32B Dev バリアントあり。
- [Recraft V4 / V4.1](https://www.recraft.ai/blog/introducing-recraft-v4-design-taste-meets-image-generation) - 🆕 **2026-02-17**（V4.1 は **2026-05-14**）。フルリビルド。プロンプト追従性が大幅改善、編集可能な SVG ベクター出力に対応。V4.1 はフォトリアリズム、3D / グラデーション、Vector / Utility バリアントを追加。
- [Stable Diffusion 3.5](https://huggingface.co/stabilityai/stable-diffusion-3.5-large) - Stability AI Community License の公開重み画像モデル；該当時は別途商用条件が必要で、Apache-2.0 ではない。
- [Ideogram 4.0](https://ideogram.ai/models/4.0/) - 多言語の文字描画とレイアウト制御に対応する画像生成・編集モデル；公開量子化重みは [Ideogram 非商用モデル契約](https://ideogram.ai/licensing/)で、商用ライセンスは別途必要。
- [P-Image-Ideogram](https://ideogram.ai/tools/p-image-ideogram/) - Pruna と Ideogram の画像モデル系列で、画質・遅延・費用に応じた複数の選択肢を提供。
- [Ideogram 3.0](https://ideogram.ai/) - 画像内のテキスト描画とデザイン志向の生成に強い。
- [ChatGPT Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) - 🆕 **2026-04-21**。最先端の画像生成 — 文字描画・多言語対応・高度な視覚推論・反復編集のためのマルチターン編集が向上。
- [GPT-Image-2.6 Sunburst / Flare](https://developers.openai.com/api/docs/guides/image-generation#gpt-image-26) - 🆕 **2026年11月4日**。画像生成・編集モデル（gpt-image-2.6-sunburst、gpt-image-2.6-flare）。複雑度の調整、SVG 出力、アニメーション GIF 出力、2.5/2.6 モデル向けのマークアップ誘導編集を追加。
- [GPT Image 2.5 Sunburst / Flare](https://developers.openai.com/api/docs/changelog) - 🆕 **2026-09-08**。Image API と Responses の画像ツールで生成・編集。Sunburst は編集精度、Flare は日常の速度向け。 [変更履歴](https://developers.openai.com/api/docs/changelog)。
- [gpt-image-2](https://developers.openai.com/api/docs/models/gpt-image-2) - **2026-04-21**。OpenAI の旧世代画像生成・編集 API モデル（柔軟サイズ・透明背景プレビュー対応）。⚠️ **2026-11-10 非推奨化**：`gpt-image-2` および `gpt-image-2-2026-04-21` は **2027-02-10** に停止予定；`gpt-image-2.6-sunburst` または `gpt-image-2.6-flare` へ移行（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- [MAI-Image-2.6](https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai/) - 🆕 **2026年8月10日**（編集ランク **8月18日**）。Microsoft 自社画像モデル — 発表時 Arena T2I 2 位、8月18日時点で画像編集 3 位。Foundation → Microsoft (MAI) を参照。
- [DALL·E 3](https://developers.openai.com/api/docs/deprecations) - 📦 過去の画像生成モデル；`dall-e-3` API は **2026年5月12日**に終了し、公式移行先は GPT Image 系列。
- [Gemini 3 Pro Image (Nano Banana Pro)](https://deepmind.google/models/gemini-image/pro/) - Gemini 内のネイティブ画像生成。
- [Nano Banana 2.1](https://ai.google.dev/gemini-api/docs/changelog) - 🆕 **2026年10月6日**。画像生成と対話型編集向けの Nano Banana 2 一般提供アップデート（`gemini-nano-banana-2.1`）；`gemini-3.1-flash-image` は非推奨となり、終了日は未発表。
- [Nano Banana 2 (Gemini 3.1 Flash Image)](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) - 🆕 **2026-02-26**。Nano Banana Pro 級の品質と世界知識を Flash の速度で提供；最大 5 キャラクターの一貫性、512px～4K 出力、画像内の文字描画 / 翻訳に対応。
- [Kling Image 3.0 / 3.0 Omni](https://ir.kuaishou.com/news-releases/news-release-details/kling-ai-launches-30-model-ushering-era-where-everyone-can-be/) - 🇨🇳 🆕 **2026-02-05**。快手のネイティブ 2K/4K 画像生成。Kling 3.0 スイートの一部として Video 3.0 と同時ローンチ。
- [Kling Image 4.0（可霊 Image 4.0）](https://kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise) - 🆕 🇨🇳 **2026年11月17〜18日（商用ホスト型モデル；公開重みなし）**。快手の理解・生成統合自己回帰画像モデル。**ネイティブ 8K** 出力、1 枚あたり最大 2,000 文字のテキスト描画、1 プロンプト最大 10 枚の一貫シリーズ生成、110 超のプリセット色調に対応し、Kling Creative Studio および API で提供。
- [Flux](https://github.com/black-forest-labs/flux) - 💤 **Stale**（2025-07 以降更新なし）。Black Forest Labs のオープンソースモデル。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fblack-forest-labs%2Fflux&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Seedream 5.0 Pro](https://seed.bytedance.com/en/blog/beyond-generation-it-understands-design-introducing-seedream-5-0-pro) - **2026年7月8日**。レイアウト・文字描画・マルチモーダルデザイン向け ByteDance 画像生成モデル；画像系列は Seedream、動画系列は Seedance。
- [Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1) - 🆕 **2026-09-20**。オープンソースの文生画像・画像編集モデル。README は Turbo の重みと Pro/Turbo API を 2026-10-09 としており、技術報告 [arXiv:2612.18943](https://arxiv.org/abs/2612.18943) が **2026年12月11日**に公開された（12 月 14 日に引用追加）。GitHub のリポジトリオブジェクトは Apache-2.0 ではない。
- [Qwen-Image-3.0](https://qwenlm.github.io/) - 🆕 🇨🇳 **2026-07-20**。アリババの第 3 世代画像生成モデル、世界 AI カンファレンスで発表。フォトリアリズム、テキストレンダリング、マルチ被写体一貫性が大幅向上。Alibaba Cloud Bailian・Qwen Cloud 経由で利用可能。
- [FLUX 3](https://bfl.ai/blog/flux-3) - 🆕 **2026-07-23（早期アクセス）**。Black Forest Labs が静止画ファミリーから、画像・動画・音声を単一アーキテクチャで同時学習する統合マルチモーダル基盤モデルへ転換。**最長 20 秒・ネイティブ同期音声付き**の動画を一度に生成できる（text-to-video、image-to-video、video-to-video、キーフレーム間生成、多言語ダイアログ、エージェント的なマルチショット連結）。BFL 自身の初期評価では、FLUX 3 が Runway Gen-4.5 に対し 77%、Luma Ray 3.2 に 93%、Kling v3 Pro に 60%、Seedance 2.0 / Gemini Omni Flash に 52% で選好された —— ベンダー公表値であり、暫定的と明記されている。世界理解はロボティクス向けの**行動予測**にも及ぶ。その後 FLUX 3.1 Image が 2026年12月3日に提供開始（1 MP あたり `fast` $0.015 / `quality` $0.030）。
- [Reve](https://reve.com/) - 🆕 「レイアウト優先」の画像モデル —— ピクセルを描く前に構造化された編集可能なレイアウトを計画するため、個々の要素を移動・リサイズ・色変更して部分的に再レンダリングでき、全体を作り直す必要がない。ネイティブ 4K、スケッチ / アノテーション入力、オブジェクトの直接編集に対応。
- [ByteDance Seed3D 3.0](https://seed.bytedance.com/en/seed3d_3_0) - 🆕 🇨🇳 **2026年12月14日（3D アセット生成）**。最大 **4K ジオメトリ解像度**・**8K PBR テクスチャ**、マルチビュー参照生成、パーツ単位の分解・精緻化に対応する ByteDance Seed の次世代商用 3D 基盤モデル（ゲーム・XR・物理シミュレーション向け）。即夢（Jimeng）で提供開始、Volcano Engine API は後日提供予定（公開重みなし）。
- [Tencent Hunyuan Hy3D 3.6 flash](https://cloud.tencent.com/act/pro/hy3d-3.6) - 🆕 🇨🇳 **2026年12月15日（ホスト型 API GA）**。Tencent Cloud TokenHub および Tencent Games LAP で公開された商用高速 3D 生成モデル（[Tencent Cloud 公式発表](https://news.qq.com/rain/a/20261215A0B5QQ00)；11/30 公開の Hy3D 3.6 高速版、公開重みなし）；ベンダー報告で画像から形状生成最短 20 秒・テクスチャ 60 秒（ベース比 1/3 未満）・呼出コスト 60% 削減、エージェントによる複数回 API 3D シーン構築に対応。

### 動画生成

- [Meta Muse Video 2](https://dev.meta.ai/docs/muse-video) - 🆕 **2026年12月15〜16日（商用ホスト型 API GA；公開重みなし）**。Meta Model API・Muse Code・Muse アプリ向け第 2 世代音声同期動画モデル（`muse-video-2.0`；[ブログ](https://research.meta.ai/blog/muse-video2-and-image2)）。テキスト・参照画像・動画・音声から 6 比率（`21:9`〜`9:16`）の 4〜30 秒 720p 音声付き動画を生成し、クリップ継続・人物／製品一貫性・動画編集に対応（非同期 JSON `POST /v1/videos` 必須、OpenAI SDK multipart `videos.create` 非対応、出力保持 30 日）。
- [Claude Motion](https://claude.com/changelog/claude-motion-is-now-generally-available) - 🆕 **2026年12月17日（GA、商用；Team・Enterprise プラン専用）**。Claude 内のモーショングラフィックスおよびアニメーション作成機能がベータから卒業し、Team・Enterprise 向けに一般提供開始。
- [ByteDance Seedance 2.6](https://seed.bytedance.com/en/seedance2_6) - 🆕 🇨🇳 **2026年12月16日（Volcengine FORCE 発表；ホスト型 API 近日公開、公開重みなし）**。Seedance 2.5 の後継となる商用フラッグシップ版＆Flash 版動画生成シリーズ。高ダイナミック動作・映画的ライティング・指示追従・マルチモーダル編集／延長を強化（2026-12-17 時点で Ark モデル一覧は Seedance 2.5 ID のみ、2.6 モデル ID・料金表は未公開；Seedance 3.0 は 2027 年初頭予告）。
- [PixVerse V7](https://pixverse.ai/zh/blog/pixverse-unveils-v7) - 🆕 🇨🇳 **2026年12月15日（商用ホスト型モデル；公開重みなし）**。PixVerse OmniCore 基盤の動画生成モデル（Web・モバイル・API・ChatGPT プラグイン提供）。ベータモードでネイティブ音声付き最大 60 秒連続動画・最大 40 ショット／2K・0.1 秒単位タイムスタンプ制御・最大画像 50 枚／動画 5 本／音声 5 本の参照に対応し、2026-12-15 時点の Artificial Analysis テキスト動画 1 位・画像動画 1 位タイをベンダー引用。
- [HyperFrames](https://github.com/heygen-com/hyperframes) - ⚡ HeyGen 公式の Apache-2.0 TypeScript オープンソース AI 動画エディタ＆無料 Studio アプリ（`hyperframes.studio`、2026-03-10 作成）。CLI・MCP 連携・エージェントスキルを備え、Claude Code や Codex から動画編集・生成を実行可能。 ![GitHub stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=flat-square)
- [MAGI-2](https://sand.ai/blog/magi-2/) - 🆕 🇨🇳 **2026年11月24日（API；重みは今後公開予定）**。Sand.ai の総 480B / 稼働約 28B 単一ストリーム音声・動画生成モデル。最大 20 件の参照（画像 10・動画 5・音声 5）と 6 種類のアスペクト比で 4〜30 秒の 1080p 25 fps 同期動画を生成；商用 API はリアルタイム **$0.08/秒**・Batch **$0.05/秒**（[料金](https://platform.sand.ai/docs/model-pricing/)）、旗艦モデルの重みと技術報告書は未公開（114B Preview は Apache-2.0；Arena Elo はベンダー報告）。
- [ERNIE-Wizshot-R1（文心一鏡）](https://cloud.baidu.com/doc/qianfan/s/wmh4sv6ya) - 🆕 🇨🇳 **2026年12月1日**。Baidu Qianfan の商用リファレンス動画生成 API（`ernie-wizshot-r1`）。ネイティブの台詞・環境音・効果音付き 720P 音声付き動画を生成し、動画入力なしは出力秒あたり **¥0.157/秒**、動画入力ありは入力＋出力の合計秒あたり **¥0.24/秒**（公開重みなし）。
- [SenseNova-Realita V1.0](https://github.com/OpenSenseNova/SenseNova-Realita) - 🆕 🇨🇳 **2026年12月10〜11日**。MiniMax-H3 Ref2VA を基盤とする SenseTime のリアルタイム音声・映像ストリーミングデジタルヒューマン生成（最大 24 時間連続、17 フレーム／約 0.71 秒ごとに動作指示切替、8×RTX 5090 で 768p 24 fps・単一 5090 FP8 プリセット対応）。推論コードは Apache-2.0、[Hugging Face 重み](https://huggingface.co/sensenova/SenseNova-Realita-V1.0)は別個のチェックポイント規約。12 月 11 日に企業向け[リアルタイム動画対話 API](https://sensetime.com/cn/news/sensenova-realita-open-source-api-20261211-1238)（Basic/Agent × Lite 544×960・Pro 768×1344 の B2B トライアル層）を同時発表。 ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-Realita?style=flat-square)
- [Vidu S3（生数科技）](https://github.com/shengshu-ai/Vidu-S3) - 🆕 🇨🇳 **2026年12月6〜7日（Avatar＆Editing 重み公開；[arXiv:2612.05429](https://arxiv.org/abs/2612.05429)）**。リアルタイム 1080p ストリーミング Avatar および動画編集モデル（[Hugging Face](https://huggingface.co/GensPI/Vidu-S3) に Pro/Mini 骨格＋リファイナーを公開；S3-Game は技術報告のみ）。非 OSI **Vidu S3 Community Model License Agreement** 下で配布（書面許諾なしでの EU・英国・米国・韓国利用を除外、年商 100 万ドル超は別途商用ライセンス要）。 ![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Vidu-S3?style=flat-square)
- [Claude 3D Builds（ベータ）](https://claude.com/resources/articles/claude-3d-builds) - 🆕 **2026年12月21日（商用ベータアーティファクト）**。Opus 5.6・Sonnet 5.6 の空間推論を活用し、Web・デスクトップ・モバイルの Pro／Max／Ultra プランで物理 3D オブジェクトを設計・応力シミュレーション・反復編集し、3D プリント／製造向けに `STL`・`3MF`・`STEP` 出力できる対話型アーティファクト。
- [Google GNM](https://google.github.io/GNM/) - 🆕 **Apache-2.0（[GitHub](https://github.com/google/GNM)、[arXiv:2607.23687](https://arxiv.org/abs/2607.23687)）**。同意取得済みおよび合成データで学習されたオープンソースのパラメトリック 3D 頭部モデル（`GNM Head`）と単眼動画知覚スタック（`GNM Head Prediction`）。研究・商用デジタルヒューマン用途に対応。 ![GitHub stars](https://img.shields.io/github/stars/google/GNM?style=flat-square)
- [Cinetic](https://github.com/Leonxlnx/cinetic) - 🆕 **MIT（v3）**。コーディングエージェントが脚本・アニメーション・音合わせ・編集可能なコード付きローンチ映像やデモ動画を制作できるオープンソースのモーションデザイン Agent Skill および Codex / Claude Code プラグイン。 ![GitHub stars](https://img.shields.io/github/stars/Leonxlnx/cinetic?style=flat-square)
- [FLUX 3.1 Video](https://bfl.ai/blog/flux-3-1-video) - 🆕 **2026年12月9日**。画像・動画クリップ・音声を 1 リクエストに統合し、T2V・I2V・動画編集および人物・製品一貫性を保つ Black Forest Labs のマルチ参照音声付き動画生成モデル（API で `fast` / `quality` 設定を提供）。BFL は 12 月 9 日時点の Design Arena 参照動画生成 1 位スナップショットと 2 参照画像からの 5 秒 720p 生成 28.1 秒を引用。
- [Volcengine 知識動画 Agent](https://docs.volcengine.com/docs/ark/knowledge-video-api-guide?lang=zh) - 🆕 🇨🇳 **2026年12月（ホスト型 API）**。DeepSeek・Seedream・Seedance をサーバー側でオーケストレーションし、手元の資料や認可済み Feishu 文書から映像・ナレーション・字幕付きの解説動画を生成する ByteDance Volcengine Ark Managed Agents（`knowledge-video` セッション／SSE API）。プロプライエタリのホストサービスで公開重みなし。
- [HappyWan](https://docs.qwencloud.com/models/happywan) - 🆕 🇨🇳 **2026年12月7日〜8日**。Alibaba のホスト型オールインワン参照動画生成モデル（標準版 `happywan`・高速版 `happywan-prime`）。T2V・I2V・参照動画生成・延長に対応し、480P/720P/1080P で 1 回最大 **45 秒**・最大 **70 件のオムニモーダル参照**が可能。公開重みなし、`happyhorse-*`・`wan*` とは別系列（[変更履歴](https://docs.qwencloud.com/changelog/models)）。
- [Runway Aleph 2.0](https://docs.dev.runwayml.com/guides/models/) - Runway の動画編集モデル `aleph2`；動画・テキスト・画像入力とプロ向け出力形式に対応。
- [Meta Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) - 🆕 **2026-07-07（プレビュー）**。Muse Image と同じアーキテクチャで構築された Meta Superintelligence Labs の動画生成モデル。テキスト→動画部門で Arena 第 3 位。Muse Image のローンチ時にプレビュー公開され、Meta 各アプリへの展開が見込まれる。
- [Runway Agent](https://runwayml.com/news/introducing-runway-agent) - 🆕 **2026-05-13**。テキストブリーフから **マルチショットの完成動画** までを一気通貫で仕上げる会話型エージェント：ストーリーボード → 生成 → カット → ナレーション、最終調整用のタイムラインエディタ付き。「プロンプトからラフカットまで」を実現した初の本格的なエンドツーエンド制作エージェント。
- [Google Flow Creative Agent](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/) - 🆕 🧪 **2026年12月15日（早期アクセス）**。`flow.google`（デスクトップ Web、対象 Google AI Ultra 加入者向け）で提供開始された Google Labs の刷新クリエイティブエージェント。単一チャットスレッドでショットリスト設計から最大 60 秒のマルチショット動画・ナレーション・音楽の生成と部分修正までを実行。
- [Veo 3.1](https://ai.google.dev/gemini-api/docs/veo) - 音声付き動画生成、フレーム制御、延長に対応；Gemini API プレビューは4/6/8秒、1080p・4Kは8秒のみ。
- [Runway Gen-4.5](https://runwayml.com/research/introducing-runway-gen-4.5) - 🆕 **2025-12**。Runway のフラッグシップ動画モデル。ローンチ時に Artificial Analysis のテキスト→動画ベンチマークで第 1 位。プラットフォームでは Kling 3.0 や Sora 2 Pro などサードパーティモデルも利用可（2026-02-20 追加）。
- [Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) - 🆕 🇨🇳 **2026年12月14日（プレビュー／早期アクセス）**。快手の次世代商用動画モデル。加入者および一部企業・開発者 API 向けに公開され **MCP と CLI に対応**（2026 年 11 月の Kling 4.0 30 秒／4K HDR の後継）：1 回の生成で最大 **45 秒**、最大 16,000 トークンのプロンプト、**Draft Mode**（480p 下書き → 1080p 本番）および企業 API 向け **Precision Mode** を提供（公式プレビュー記事に秒単価表の記載なし）。
- [Kling VIDEO 3.0](https://app.klingai.com/) - 🇨🇳 🆕 **2026-02-04~07**。快手の新世代。リアルな人間の動き・リップシンク・音声同期付きナラティブ制作。
- [Sora 2 (via Runway)](https://runwayml.com/changelog) - OpenAI の Sora アプリは 2026 年 4 月 26 日に終了（API は 2026 年 9 月 24 日まで）したが、Sora 2 Pro は **2026 年 2 月 20 日**から Runway 内で利用可能。
- [Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) - 🇨🇳 🆕 **2026年7月31日（正式リリース）**。ByteDance の次世代動画モデル（6 月 23 日の Volcano Engine 2026 カンファレンスで発表）：ネイティブ 30 秒のワンショット生成とマルチラウンド延長、柔軟なリファレンス指定（1 パスで最大**画像 30 枚 + 動画クリップ 10 本 + 音声クリップ 10 個**）、キャラクター / 商品の一貫性向上。中国では Jimeng AI と Doubao Pro で展開中；API は BytePlus ModelArk のプレリリース経由 — グローバルの公式料金表はまだない。
- [Seedance 2.0](https://seed.bytedance.com/) - 🇨🇳 **2026-02**。ByteDance のマルチモーダル・シネマグレード動画生成、2K 解像度（2026-06-23 に 4K 出力へアップグレード）、1.5 比約 30% 高速。
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) - 🆕 🇨🇳 **2026-07**。オープンウェイトのオムニ動画+音声生成（2K / 15 秒、ネイティブステレオ）。現行 MiniMax 動画フラッグシップ — Foundation → MiniMax を参照。
- [MiniMax-H3-Fun-Controlnet-Union](https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union) - 🆕 🇨🇳 **2026年8月24日**。Alibaba PAI の H3 向け ControlNet-Union。1 チェックポイントで Canny / Depth / HED / MLSD / Pose を条件付け、動画インペイントにも対応（`minimax-h3-community-license-agreement`）。
- [Hailuo 2.3](https://www.minimax.io/news/minimax-hailuo-23) - 🇨🇳 **2025-10-28**。前世代 MiniMax 動画モデル：SOTA の物理表現、キャラクターの微表情、強力なスタイライズ（アニメ / 水墨 / ゲーム CG）；Hailuo 02 価格の Hailuo 2.3 Fast バリアントあり。フラッグシップは MiniMax H3 へ交代。
- [Pika 2.5](https://pika.art/) - シーン・エフェクト制御付きクリエイティブ動画生成。
- [LTX Studio](https://ltx.studio/) - AI 駆動シネマティック動画作成プラットフォーム。
- [HappyHorse 1.1](https://technode.com/2026/06/23/alibaba-unveils-happyhorse-1-1-video-generation-model-launches-global-ai-filmmaking-competition/) - 🇨🇳 🆕 **2026-06-23**。アリババの動画モデル（2026-04-10 に「HappyHorse-1.0」として正体を公開 — 匿名でベンチマーク首位を獲得した後、世界 2 位に浮上）。1.1 ではモーションダイナミクス、被写体の一貫性、プロンプト追従、音声生成を強化。HappyHorse サイト、Alibaba Cloud Bailian、Qwen Cloud で利用可能。
- [Sora 2 API (deprecated)](https://developers.openai.com/api/docs/deprecations) - 📦 **2026-09-24** の終了日は過ぎた。OpenAI は Videos API と `sora-2` / `sora-2-pro` を過去の非推奨に載せ、代替はない。移行記録として残す。
- [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni) - 🆕 **2026年12月3日**。Google の現行既定の動画・音声生成モデル（`gemini-omni-1.2-flash`）。最大 15 秒の同期映像・音声、6 枚の参照画像、対話型編集に対応し、`gemini-omni-1.1-flash` は Google AI Studio 選択から非推奨化され **2026-12-10** より Omni 1.2 Flash 料金で `gemini-omni-1.2-flash` へ自動転送（[変更履歴](https://aistudio.google.com/docs/changelog.md)）。
- [Wan 3.0](https://www.alibabacloud.com/en/blog/wan-3-0-next-gen-video-generation-model-public-beta-launched) - 🆕 🇨🇳 **2026-08-06（パブリックベータ）**。Alibaba Tongyi Lab の次世代動画生成モデル——ネイティブに最長 30 秒の動画を一度に生成。PDF / Word / PPT 等のドキュメントや Web ページを入力として受け付ける独自機能を持つ。Alibaba Cloud Model Studio / Qwen Cloud でテスト可能；オープンソース化の予定は未確認。
- [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) - 🆕 **2026 年 8 月 12 日**。Lightricks のオープンウェイト動画音声ワールドモデル。ネイティブマルチショット生成（キャラクターアイデンティティ、環境、声、スタイルを維持）、拡散フィデリティレンダリング、新型動画デコーダー、カスタム Gemma 4 12B テキストエンコーダー、プロンプト拡張機能搭載。テキストから動画、画像から動画、動画から動画、音声から動画など各モード対応。セルフホスト可能。
- [Decart Lucy 2.5](https://decart.ai/) - 🆕 **2026 年 7 月**。Decart の「Live AI」路線を支えるリアルタイム動画 / 世界変換モデル —— 物理を意識したエフェクト付きで無限長の動画を連続生成でき、常時計算方式に比べ約 100 倍効率的だと謳う。ライブ配信、インタラクティブな世界モデル、ロボティクス / 自動運転シミュレーション向け。

### 音声・音楽

- [Mistral Voxtral 3.1 音声モデル群](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family) - 🆕 **2026年12月21日（パブリックプレビュー；商用ホスト型 API＆AI Studio、公開重みなし）**。4 種のホスト型音声モデル：`voxtral-mini-transcribe-3-1`（$0.0035/分、54 言語、話者分離、API 最大 2 GB 音声）、`voxtral-mini-transcribe-realtime-3-1`（$0.008/分、500 ms 未満、46 言語）、`voxtral-small-transcribe-3-1`（$0.004/分、54 言語）、`voxtral-mini-tts-3-1`（$13/100 万文字、39 言語、43 プリセット音声、30 秒即時／プロ音声クローン＆表現力制御）。
- [Magenta RealTime 3](https://magenta.withgoogle.com/magenta-realtime-3) - 🆕 **2026年12月8日**。ローカル動作の 2.3B 公開重み・フルデュプレックス生伴奏音楽モデル（40 ms フレーム・320 ms 先読み）。[エンジンコード](https://github.com/magenta/magenta-realtime)（`v3.0.0`）は Apache-2.0、[重み](https://huggingface.co/google/magenta-realtime-3)は CC BY 4.0（OSI オープンソースではない）。 ![GitHub stars](https://img.shields.io/github/stars/magenta/magenta-realtime?style=flat-square)
- [Qwen-Audio-3.1-Understanding](https://docs.qwencloud.com/models/qwen-audio-3-1-understanding) - 🆕 🇨🇳 **2026年12月8日（シンガポール・北京提供）**。音声認識、複数話者の話者識別付き文字起こし、汎用音声理解（発話・環境音・音楽）を統合した Alibaba のホスト型音声言語モデル（最大 64K 入力、多言語・中国語方言対応）。公開重みの `Qwen3-ASR`/`Qwen3-TTS` とは別製品。姉妹モデル `Qwen-Audio-3.1-TTS-Flash` は **2026年12月9日** に EU（ドイツ・フランクフルト）展開範囲を追加（[変更履歴](https://docs.qwencloud.com/changelog/models)）。
- [Gemini Transcribe 1（`gemini-transcribe-1`）](https://aistudio.google.com/docs/models/gemini-transcribe-1) - 🆕 **2026年12月10日（GA）**。Interactions / `generateContent` API 向け Google ホスト型バッチ音声認識モデル（`gemini-3.5-transcribe` のドロップイン後継で有料単価 37% 減；[ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)）。最大 8 時間音声と単語タイムスタンプ、最大 93 言語、8 話者分離（最大 15 分）、1,000 語カスタム語彙、Smart 文字起こしに対応。有料枠は音声入力 $1.25/1M・テキスト出力 $7.50/1M（約 $0.0032/分）、無料枠の音声は Google 製品改善に利用される。
- [Gemini Transcribe Live 1（`gemini-transcribe-live-1`）](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) - 🆕 **2026年12月10日（GA）**。Gemini Live API 向け Google ホスト型ストリーミング ASR（`gemini-3.5-transcribe-live` のドロップイン後継）。88 言語、8 kHz / 16 kHz 生 16-bit PCM 電話音声、1,000 語カスタム語彙、マルチターン Smart 音声編集、最大 10 分セッションに対応。有料枠は音声入力 $2.50/1M・テキスト出力 $15.00/1M（約 $0.0064/分）、無料枠データは Google 製品改善に利用される。
- [QVAC TranscribePsy2](https://qvac.tether.io/blog/on-device-speech-recognition-transcribepsy2) - 🆕 **2026年12月10日（重み公開）**。GGUF・NeMo・TensorRT 版を備えた Tether AI Research のオンデバイス ASR 系列：[TranscribePsy2-0.6B](https://huggingface.co/qvac/TranscribePsy2-0.6B)（627M、欧州 25 言語、Parakeet-TDT-0.6B-v3 ベース）と [TranscribePsy2-250M-EU-sub](https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub)（254M、8 言語）。Parakeet 比の WER 改善はベンダー申告。**ライセンス注意**：Hugging Face メタデータは `Apache-2.0` だが、QVAC ブログは「under the Apache 2.0 license for research and educational purposes」と記載し、人手監視なしの医療・法務・安全重要用途への利用を控えるよう案内。
- [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) - 🆕 **2026年12月4日**。Apache-2.0 の 2B オープンウェイト音声認識モデル（Nano・vLLM 版あり）。14 言語、単語タイムスタンプ、言語検出に対応。
- [Seed Audio 1.5](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production) - 🆕 🇨🇳 **2026年11月30日**。ByteDance Seed によるプロ向け音声制作モデル。映像・広告・オーディオブック・ポッドキャスト制作を想定。
- [Seed TTS 3.0（`doubao-seed-tts-3.0`）](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-http-streaming?lang=zh) - 🆕 🇨🇳 **2026年12月（ホスト型 API）**。ByteDance Volcengine Doubao の次世代音声合成モデル。HTTP 単方向ストリーミングと [WebSocket 双方向ストリーミング](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=en)、3.0 専用ボイス ID（2.0/1.0 とは非互換）、インライン感情タグに対応；商用ホスト型サービスで公開重みなし。
- [Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) - 🆕 **2026年11月11日**。Apache-2.0 の軽量音声合成モデル。43 言語に対応し、総パラメータ約 800M・トークン当たり稼働約 100M。
- [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) - 🆕 **2026年9月3日**。話者ラベル、単語タイムスタンプ、逐語・整形転記を設定できる Microsoft 音声認識モデル。
- [Muse Voice Transcribe](https://research.meta.ai/blog/introducing-muse-voice-transcribe) - 🆕 **2026年9月1日**。Meta のリアルタイム音声知覚モデル；ストリーミング認識、話者分離、発話終端検出に対応。
- [Google Lyria 4（`lyria-4`）](https://aistudio.google.com/docs/models/lyria-4) - 🆕 **2026年12月15日（GA）**。Gemini API `v1beta` および Google Flow Music で一般提供された Google DeepMind の商用音楽生成・共同制作モデル（[ブログ](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)）：48 kHz ステレオ楽曲（約 45 秒〜5 分、192 kbps MP3 または 48 kHz WAV）、構成ラベル付き歌詞、インスト参照音声（3 秒〜5 分）、マルチターン＆単一ステム編集、SynthID＋C2PA 自動付与に対応；**有料層専用（無料枠なし）で 1 曲／リクエスト $0.10**（編集ターン含む、[料金](https://aistudio.google.com/docs/pricing#lyria-4)）。
- [Lyria 3.5](https://ai.google.dev/gemini-api/docs/models/lyria-3.5) - Google のフル楽曲生成モデル（`lyria-3.5`、2026年12月15日に `lyria-4` が後継として登場）。⚠️ **2026年12月15日終了確認済み**：`lyria-realtime-exp`、Live Music API（`BidiGenerateMusic`）、GenAI SDK `live.music.connect` は **2026年12月15日** に自動転送なしで終了しました（[非推奨情報](https://aistudio.google.com/docs/deprecations)、[変更履歴](https://ai.google.dev/gemini-api/docs/changelog)）。
- [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) - Apache-2.0 の多言語 TTS 系列；Base・CustomVoice・VoiceDesign が別チェックポイントとして用意され、ストリーミング生成に対応。
- [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) - Apache-2.0 の音声認識系列；0.6B/1.7B、ストリーミング・オフライン推論、30言語と22の中国語方言に対応。
- [ElevenLabs Eleven v4 + ElevenAgents](https://elevenlabs.io/agents) - 🆕 2026 年に "インターネットのオーディオレイヤー" を標榜——70+ 言語対応で感情 Audio Tag を備えた TTS と、AIUC-1 認証を取得した ElevenAgents 音声エージェントプラットフォーム（マルチモーダルメッセージ、会話トピック発見、ツール呼び出し前の音声制御）を提供。**2026 年 7 月アップデート**：Music Finetunes API（カスタムモデルのプログラム管理）、エージェント別センチメント分析、ネストされたエージェント転送、RAG ナレッジベースクエリ、自動翻訳トランスクリプト、長尺音声の音色一致性を改善しつつ生成速度を向上。**2026 年 9 月 28 日**：[Eleven v4 と Eleven v4 Turbo](https://elevenlabs.io/blog/eleven-v4)——新アーキテクチャで Audio Tag と演出プロンプトへの追従性が向上し、Professional Voice Clone に再対応。v4 Turbo はリアルタイム音声エージェント向けで、ElevenAgents で利用可能。
- [ElevenLabs](https://elevenlabs.io/) - AI 音声合成・クローン・対話 AI のリーダー。**2026 年 7 月アップデート**：Music Finetunes API、エージェント別センチメント分析、ネストされたエージェント転送、RAG クエリ、自動翻訳、生成速度向上。
- [Cartesia Sonic 3 / 3.5](https://cartesia.ai/blog/introducing-line-for-voice-agents) - **2026**。状態空間モデル系の TTS。first audio 到達まで約 40〜90ms（Sonic 3.5 は 2026 年 5 月 GA）。音声エージェント基盤 **Line** を支える（Line のエージェントは 2026 年 5 月以降、デフォルトで Sonic 3.5 TTS + Ink-2 STT 上で動作）。
- [Deepgram Nova-3 + Aura-2 + Flux Multilingual](https://deepgram.com/learn/best-voice-ai-agents-2026-buyers-guide) - **2026 年 4 月**。45+ 言語の STT、200ms 未満の TTS、通話中に 10 言語を切り替えできる会話型 STT。
- [MiniMax Music 3.0](https://huggingface.co/MiniMaxAI/MiniMax-Music3) - 🆕 🇨🇳 **2026年8月13日**。オープンウェイトの完成曲生成（最大 5 分、32 kHz ステレオ）。現行 MiniMax 音楽フラッグシップ — Foundation → MiniMax を参照。
- [MiniMax Music 2.6](https://aimlapi.com/blog/the-ultimate-guide-to-minimax-models-2026-m2-7-music-2-6-hailuo-video-advanced-tts) - 🇨🇳 **2026 年 4 月 10 日**（グローバルベータ）。カバー生成の前世代。Music 3.0 に交代。
- [ACE Music V1 Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) - 🆕 **2026年12月11日**。`Qwen/Qwen3.5-2B-Base` ベースのローカル楽曲生成ループ型 Transformer（デスクトップ・Web・CLI・HTTP・エージェントスキル実行環境付き、[Apache-2.0 コード](https://github.com/ACE-Music/ACE-Music-V1-Flash)、`v0.1.2`）。重みは非 OSI の [ACE Music v1 Flash Community License](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/raw/main/LICENSE)（TimeDomain, Inc.）で、直近 12 か月総売上 50 万ドル超または音楽・音声生成サービスの提供（売上不問）には別途契約が必要。WildSongBench・SongBench スコアおよび RTX 5090 初回音声 4.4 秒はベンダー報告。![GitHub stars](https://img.shields.io/github/stars/ACE-Music/ACE-Music-V1-Flash?style=flat-square)
- [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) - Mistral の多言語音声生成モデル；公開重みは CC-BY-NC-4.0 で、Apache-2.0 の Voxtral 音声認識モデルとは区別。
- [Suno v5.5 + Studio 2.0](https://suno.com/blog/v5-5) - 🆕 **2026-03-26**（Studio 2.0 は **2026年8月13日**）。高品質ボーカル付きの AI 音楽生成。v5.5 では Voices（本人確認済みの自分の声で歌わせる）、アップロード音源で訓練する Custom Models、My Taste パーソナライゼーションを追加。**Studio 2.0**（8 月 13 日）は MIDI 対応・オーディオエフェクト・内蔵シンセを備えた全面刷新のブラウザベース DAW；Voices は 8 月 7 日に iOS/Android の無料プランへ拡大。V6 は噂されているが未発表。
- [Udio](https://www.udio.com/) - 商用品質の音楽生成。
- [OpenAI Audio Models](https://openai.com/) - GPT-4o と GPT-Realtime-2（**2026-05-07**、GPT-Realtime-Translate / GPT-Realtime-Whisper と同時リリース）内のネイティブ音声理解・生成；`gpt-realtime-2.1` / `2.1-mini` は **2026-07-06** リリースで、英数字認識・ノイズ処理・割り込み挙動を改善。⚠️ **API 停止予定**（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）：TTS（`tts-1`・`tts-1-hd`・`gpt-4o-mini-tts*`）**2027-01-06**（`→ gpt-realtime-2.1-mini`）、旧 `gpt-realtime` / `gpt-audio` / `gpt-4o-audio` / `gpt-4o-realtime` **2027-01-20**、`whisper-1` API・`gpt-4o-transcribe*`・`/v1/audio/translations` **2027-02-26**（`→ gpt-live-transcribe`/`gpt-transcribe`、公開重みの Whisper リポジトリとは別）、`gpt-realtime-2` **2027-06-01**（`→ gpt-realtime-2.1`）。
- [Stable Audio 3.0](https://stability.ai/stable-audio) - Large・Medium・Small・Small SFX の音声生成系列；Medium と Small は公開重みがあり、利用権限は該当する Stability ライセンスに従う。
- [Bark](https://github.com/suno-ai/bark) - 💤 **Stale**（2024-08 以降更新なし）。オープンソースのテキスト→音声モデル。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsuno-ai%2Fbark&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hume TADA](https://github.com/HumeAI/tada) - テキストと音響を1:1で整列する音声言語モデルで、TADA-1B と多言語 TADA-3B-ML を提供；コードは MIT、重みは Llama 3.2 Community License。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumeAI%2Ftada&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

## 🔗 エージェントプロトコルと標準

*エージェントの相互運用性・ツールアクセス・クロスプラットフォーム通信を可能にするオープン標準。*

### Model Context Protocol (MCP)

- [mcpfs](https://github.com/openai/mcpfs) - 🆕 🧪 **2026年12月1日**。MCP リソース・スキル・ツールを読み取り専用ファイルシステムとしてマウントする OpenAI 公式の Apache-2.0 Linux FUSE / vhost-user virtio-fs ツール。開発者デモと明記されており本番非推奨（信頼できる MCP サーバーのみで使用）。 ![GitHub stars](https://img.shields.io/github/stars/openai/mcpfs?style=flat-square)
- [Skills over MCP (Anthropic)](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) - 🆕 **2026年11月24日（パブリックベータ；Claude Code CLI `v2.1.353` で 2026-12-18 に GA）**。MCP 2 周年を記念し、Anthropic は Claude / Claude Code で MCP サーバーからツールと併せて再利用可能なスキルを配信可能にした（Team/Enterprise は管理者許可が必要）。同時に MCP Tasks と Elicitation を GA 化。**2026年12月18日（ベータ）**：[Messages API の MCP コネクタ](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)がベータヘッダ `mcp-client-2026-11-21` によりリモート MCP ツールの画像出力を直接 Claude へ渡せるように対応。
- [GitHub Copilot コネクタ（12月追加）](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/) - 🆕 **2026年12月3日（パブリックプレビュー）**。既存の 30 以上に加え、Azure DevOps、Cypress、ClickHouse、Semgrep、Trello を含む GitHub 検証済み MCP コネクタ 17 件を追加。
- [MCP 予測可能なリリースサイクル](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) - 🆕 **2026年11月11日**。MCP メンテナーが 6 か月ごとの定期仕様リリースサイクルを策定（原則 3 月・9 月最終火曜；次回目標は **`2027-03-30`**・ソフトフリーズ `2027-01-15`、現行出荷仕様は `2026-07-28` のまま）。11月24日には[2周年振り返り記事](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)を公開。**2026年12月11日ガバナンス採択**（[MCP Releases](https://plan.modelcontextprotocol.io/releases)）：`SEP-3498`（データモデルとトランスポート表現の分離）および `SEP-3543`（MCP プロジェクトの CVE 採番機関 CNA 化）が承認（ガバナンス決定であり現行仕様バージョン更新ではない）。
- [Agent Skills](https://agentskills.io/home) - 🆕 **2026-10-22**。Anthropic がスキルフォルダのオープン標準を Agentic AI Foundation に寄贈。 [発表](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)。
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - MCP サーバー、クライアント、対話型アプリ向け Python・TypeScript フレームワーク。Apache-2.0；**[v4.2.11](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.11)（2026-12-22、セキュリティリリース「Mistaken Identity」）**はクライアント・バックグラウンドタスク・OAuth サーバー・リソーステンプレート・レスポンスキャッシュのセキュリティ修正を収録（`fastmcp-tasks` も同時更新推奨；3.x 保守版 [v3.4.17](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.17)「Special Delivery」も 4 MiB OAuth HTTP 413 制限・発行元限定トークン更新等をバックポート；TypeScript SDK [`@prefecthq/fastmcp-ts@1.20.1`](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq%2Ffastmcp-ts%401.20.1) は `AnthropicSamplingAdapter` の `toolChoice: none` を修正）。 ![GitHub stars](https://img.shields.io/github/stars/PrefectHQ/fastmcp?style=flat-square)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) - 🆕 **2026-07-28（正式版）**。ローンチ以来最大の MCP プロトコル変更：**ステートレスアーキテクチャ**（`initialize`/`initialized` ハンドシェイクと `Mcp-Session-Id` を廃止し、各リクエストが自己完結的な HTTP POST に）。serverless/エッジデプロイと水平スケーリングを可能に。正式な拡張モデル；リクエスト単位のトークン評価；旧バージョンは12か月の非推奨期間。
- [MCP Specification](https://modelcontextprotocol.io/) - "AI 用の USB-C" —— Anthropic 製、LLM をツール・データソースに接続するオープンプロトコル。2025-12 に Linux Foundation 傘下の Agentic AI Foundation へ寄贈。
- [MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) - 🆕 **2026-07-28 に予定通りリリース** — ローンチ以来最大の改訂。**ステートレスプロトコルコア**：`initialize` ハンドシェイクとプロトコルレベルのセッションを廃止し、各リクエストが自己記述的になったため、通常のラウンドロビン LB 背後のどのインスタンスにもルーティング可能。**Multi Round-Trip Requests（MRTR）** が sampling / elicitation 用の常時接続双方向ストリームを置き換える。メソッド名とツール名は `Mcp-Method` / `Mcp-Name` HTTP ヘッダで伝搬され、ゲートウェイはヘッダだけでルーティング・認可できる。List レスポンスにキャッシュヒントと決定的順序が付き、再接続後も上位の prompt キャッシュが安定。**拡張フレームワーク**を正式化し、Tasks が MCP Apps や Enterprise Managed Authorization（EMA）と並んで拡張になった。**認可強化**：RFC 9207 issuer 検証と、動的クライアント登録（DCR）から Client ID Metadata Documents（CIMD）への移行。正式な最短 12 か月の非推奨期間も規定。Tier-1 の TypeScript / Python / Go / C# SDK は同日対応。規模の参考：Tier-1 SDK のダウンロードは月約5億件、TS と Python はそれぞれ累計 10 億を突破。[SDK ベータは 2026-06-29 公開](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/)、[RC は 2026-05-21 公開](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。
- [新しい MCP ロードマップ](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/) - 🆕 **2026年8月22日**。コアメンテナ（David Soria Parra、Den Delimarsky）が `2026-07-28` 以降のロードマップを公開：エージェントメッセージプリミティブ、HTTP ネイティブ輸送の統一、エージェント識別 / エンタープライズセキュリティ、プリミティブ改善、SDK DX。3 月の優先項目（ステートレスコア、`server/discover`、キャッシュ可能な list、Tasks 拡張、MRTR、CIMD 認可）はすでに着地。
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - MCP 機能を示す教育用リファレンス実装。**[v2.9.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0)（2026-12-18、セキュリティリリース）**は `@modelcontextprotocol/server-filesystem@2.5.0`（`head`/`tail` の二乗時間 CPU 消費を修正する [GHSA-rppc-7pwm-qf4p](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-rppc-7pwm-qf4p)；日付版 npm パッケージからは `2.5.0` を明示インストール）および `mcp-server-git==2026.12.18`（`ext::` リモートのコマンド行とスキーム相対資格情報を秘匿する [GHSA-3vc8-qc33-7g2j](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3vc8-qc33-7g2j)）を出荷し、`everything`・`memory`・`sequential-thinking`・`fetch`・`time` も更新（`v2.8.0` の修正に続く）。[MCP Registry](https://registry.modelcontextprotocol.io/) で連携先を探し、本番利用前に各サーバーを評価する。
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 公式 TypeScript SDK；[v2.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0)（2026-12-17；実験的 Events SEP-3415・Tasks・Skills を追加；MCP コア仕様は `2026-07-28` 維持）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Ftypescript-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 公式 Python SDK；安定版 [v2.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)（2026-12-21；`2026-07-28` Streamable HTTP 本文の `pydantic_core.from_json()` デコード、`ElicitResult.content` 複数選択の 1,000 件ワイヤ上限、`RichHandler` ログ切詰め＆強化を追加し、`v2.4.0` の `auth=` OAuth クライアント・Agent Skills ベータ SEP-2640・SEP-3371・Python 3.15・**Python 3.10 非サポート化**／3.11+ 必須を継承；1.x 保守系列は [v1.30.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.30.0)、2026-09-07、HTTP クライアントリダイレクトを同一オリジンへ制限）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Fpython-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft と共同保守される公式 C# / .NET SDK。[v2.5.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.5.0)（2026-12-18；`net11.0` 追加およびサポート終了済みの `net8.0`/`net9.0` ターゲット廃止により `ModelContextProtocol.AspNetCore` は .NET 8/9 で復元不可、`v2.4.1` の 2026-07-28 ステートレス HTTP・MRTR 仕様を継承）。ライセンスは MIT から Apache-2.0 へ移行中。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/csharp-sdk?style=flat-square)
- [MCP Ruby SDK](https://github.com/modelcontextprotocol/ruby-sdk) - MCP クライアントおよび OAuth 2.1 リソースサーバー保護対応の公式 Tier 1 Ruby SDK（`mcp` gem；[MCP SDK ドキュメント](https://modelcontextprotocol.io/docs/2026-07-28/sdk)で Tier 1 記載）；安定版 [v1.13.1](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.1)（2026-12-08）；ライセンスは MIT から Apache-2.0 へ移行中（新規コード貢献は Apache-2.0）。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/ruby-sdk?style=flat-square)
- [MCP Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 🆕 **2026年12月17日（Tier 1；[発表](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)）**。Apple 各プラットフォームおよび Linux 対応の公式 Tier 1 Swift SDK（[1.0.0](https://github.com/modelcontextprotocol/swift-sdk/releases/tag/1.0.0)、2026-12-16）。`2026-07-28` MCP 仕様とステートレスライフサイクル（SEP-2575 / `StatelessHTTPServerTransport`）を完全実装し、採点対象 2 仕様で 100% 適合試験合格。 ![GitHub stars](https://img.shields.io/github/stars/modelcontextprotocol/swift-sdk?style=flat-square)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) - Chrome DevTools 公式チームの Apache-2.0 MCP サーバー。コーディングエージェントに Chrome DevTools のライブ検査・デバッグ機能を公開。 ![GitHub stars](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp?style=flat-square)
- [mcp.so](https://mcp.so/) - MCP サーバー・ツールのコミュニティディレクトリ。
- [Agents Launchpad](https://launchpad.smartbizcalc.com) - 🆕 AI エージェント・ MCP ・インディーエージェント製品のコミュニティランチパッド — ランチを登録して週次リーダーボードに掲載され、更多くのユーザーに見つけてもらおう。⚠️ **未検証**（早期プロジェクト）。
- [CorpusIQ](https://www.corpusiq.io/) - ⚠️ **独立した採用実績は未確認**：AI アシスタント向けホスト型業務データ接続。公式サイトに MCP 連携説明。
- [Agentage Memory](https://agentage.io/blog/mcp-endpoint-is-live) - ⚠️ **独立した採用実績は未確認**：ブラウザー認証付き MCP 共有メモリサービス。リンクは接続手順の説明ページ。
- [mcp-gateway](https://github.com/Zijian-Ni/mcp-gateway) - ⚠️ **Unverified**（初期段階）。MCP 接続のルーティングと管理を行うゲートウェイ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fmcp-gateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Tivrin MCP Server](https://github.com/Tivrin/tivrin-mcp-server) - ⚠️ **未検証**（初期段階、レビュー時 0 スター、2026-12-03 作成、独立した採用実績は未検証）。MIT ライセンスの Streamable HTTP MCP サーバー（`https://tivrin.com/mcp/public`）および CLI（v1.3.0）。直接雇用の求人検索、提示給与ベンチマーク、市場給与ガイド向けの 7 つの認証不要ツールを提供。 ![GitHub stars](https://img.shields.io/github/stars/Tivrin/tivrin-mcp-server?style=flat-square)
- [Mint MCP](https://mcp.mint.gg/) - ⚠️ **未検証**（プロプライエタリのホスト型サービス、独立した採用実績は未検証）。Mint.gg がホストする Streamable HTTP MCP サーバー（`https://mcp.mint.gg/mcp`、MCP 公式レジストリ `gg.mint.mcp/mcp`、v0.1.0、2026-11-17 公開）。OAuth 経由で 3D モデル・ワールド・マテリアル・メディア生成向け 58 ツールを公開し、生成には有料の Mint Credits を消費する。CC0 1.0 の 3D アセットライブラリはアカウントなしで閲覧可能。
- [OLEG x402 Audit Tools](https://x402.fored.id/llms.txt) - ⚠️ **未検証**（初期段階のプロプライエタリ・ホスト型 x402 従量課金 MCP サービス；GitHub リポジトリ `foredstudio/oleg-x402-tools` は 2026-12-10 時点で 404；2026-12-08〜09 に 50 件超の awesome リストへ一括投稿 — 発見目的の掲載であり推奨ではない）。リモート Streamable HTTP MCP（`https://x402.fored.id/mcp`・一覧 `https://x402.fored.id/llms.txt`）で自己監査済み 173 件の DNS/TLS・OpenAPI・GitHub・Web3/DeFi・DevSecOps 監査ツールを Base USDC（$0.001〜$0.10、x402 v2.18）で提供し無料 `/api/sample/*` プレビューあり；ホスト型サービス自体はプロプライエタリ。
- [Claude Smart Reports MCP（ベータ）](https://claude.com/changelog/smart-reports-mcp) - 🆕 🧪 **2026-12-17（ベータ、Claude Enterprise 専用）**。既定オフの MCP ベース分析機能。Enterprise オーナー・管理者・分析権限ロールが通常チャット上で組織全体の Claude 利用状況を照会し、接続済み CRM 等と比較可能。
- [Google Workspace AI Tools 追補規約（Google MCP 義務化）](https://workspace.google.com/terms/ai-tools/) - 🆕 **最終改定 2026-11-24（ポリシー・規約）**。Google Workspace API にアクセスする AI エージェントや AI ハーネスに対し **Google MCP** サーバー経由を義務付ける Google APIs 利用規約の追補。Google Technical Information の保持上限を 30 日とし、権限取消後の保持やモデル学習・微調整・蒸留への利用を禁止。

### Agent-to-Agent Protocol (A2A)

- [A2A Protocol](https://github.com/a2aproject/A2A) - エージェント間通信のオープンプロトコル。[v1.0.0](https://github.com/a2aproject/A2A/releases/tag/v1.0.0) は 2026-03-12、v1.0.1 は 2026-05-28 公開。Apache-2.0; [v1.0.1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1) (2026-05-28).
- [A2A Python SDK](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1) - Apache-2.0 の公式 Python SDK（`a2a-sdk`）。v1.4.1（2026-12-08）は全サーバーメソッドで必須拡張を検証し、SSE メディアタイプ照合や v0.3 OAuth 互換性を修正（プロトコル仕様は v1.0.1 のまま；2026-12-22 プレリリース [`v1.5.0-rc.0`](https://github.com/a2aproject/a2a-python/releases/tag/v1.5.0-rc.0) はエージェントカードメディアタイプとクライアント協調検証を追加、未昇格）。 ![GitHub stars](https://img.shields.io/github/stars/a2aproject/a2a-python?style=flat-square)
- [A2A Course (DeepLearning.AI)](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) - A2A でマルチエージェントシステムを構築する無料コース。

### その他の標準

- [Craft Sharing Protocol（CSP）](https://craftsharingprotocol.org/) - 🆕 🧪 **2026年12月9日（初期 `v0.19` Apache-2.0、ServiceNow AI Research 公式オープンプロトコル；[GitHub](https://github.com/craftsharingprotocol/craftsharingprotocol)、41★、初期採用段階）**。OpenRPC・JSON Schema 仕様に加えリファレンス CLI・Python SDK・Inspector・Agent Kit を備え、エージェントの実務知見（「crafts」）を人手承認付き・不変 SHA-256 検証済みリビジョンとしてファイルシステムや GitHub ストア間で共有。 ![GitHub stars](https://img.shields.io/github/stars/craftsharingprotocol/craftsharingprotocol?style=flat-square)
- [Anthropic Model Hardware Standard（MHS）](https://www.anthropic.com/news/model-hardware-standard-research-preview) - 🆕 🧪 **2026年8月27日（限定リサーチプレビュー）；2026年12月16日更新（[Arm 提携](https://www.anthropic.com/news/model-hardware-standard-arm)、[Physical AI 事例](https://www.anthropic.com/physical-ai)）**。Anthropic が HHMI Janelia Research Campus と共同で開始した、AI エージェントが研究・産業・制約ハードウェアを安全に操作するための共通仕様。12 月 16 日の Arm 提携でデバイス群へ拡張し、Infineon・NXP・Universal Robots・AWS Strands Agents・Oracle が参画（リサーチプレビュー継続中、OSS 化予定だが OSI ライセンス未公開）。
- [FINOS CALM（`finos/architecture-as-code`）](https://github.com/finos/architecture-as-code) - ⚡ Linux Foundation FINOS による Apache-2.0 の Architecture-as-Code 仕様・CLI（`cli-v1.75.0`、2026-12-14；[ドキュメント](https://calm.finos.org/)）。バージョン管理・機械検証可能な JSON アーキテクチャスキーマを定義し、`/llms.txt` と `calm init-ai` によりコーディングエージェントを組織の設計・準拠統制に接地。 ![GitHub stars](https://img.shields.io/github/stars/finos/architecture-as-code?style=flat-square)
- [Personal Agent Protocol (PAP)](https://sierra.ai/blog/introducing-personal-agent-protocol) - 🆕 **2026年10月6日（オープン標準ドラフト）**。Meta と Sierra が業界パートナー（OpenAI・Visa・Stripe・Shopify・Walmart・Bank of America ら）と策定する、個人向け AI エージェントと企業サイト・API・通信チャネル間の認証・連携標準（2026-12-10 に Arcjet が採用）。
- [Microsoft / GitHub Agent Host Protocol (AHP)](https://github.com/microsoft/agent-host-protocol) - 🆕 **MIT（[v1.1.0](https://github.com/microsoft/agent-host-protocol/releases/tag/v1.1.0)、520+ stars；[ドキュメント](https://microsoft.github.io/agent-host-protocol/)）**。ポータブルかつ独立した AI エージェントセッションサーバーとクライアント間の同期マルチクライアント状態プロトコル（VS Code・GitHub で利用）。不変状態・純粋リデューサ・先行書込リコンシリエーションを採用し、Rust クレート（`ahp`・`ahp-types`・`ahp-ws`）と仕様を提供。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/agent-host-protocol?style=flat-square)
- [Workload Authorization Grant (WAG)](https://claude.com/resources/articles/workload-authorization-grant) - 🆕 **2026年12月8日〜9日**。Anthropic が対応する OAuth ベースの IETF インターネットドラフト標準。長期シークレットを保存せずに各エージェントへ追跡可能な ID とスコープ限定 MCP/サービス権限を付与する。Claude Tag でパブリックベータ、[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants) でプライベートベータ、さらに 12 月 9 日に[セルフホスト型 Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants)（Beta）へ拡大。
- [Interoperable Context イニシアチブ](https://interoperable-context.org/letter) - 🆕 **2026年12月7日**。OpenAI・Microsoft・NVIDIA・Notion の 4 社共同書簡。プライベートな会話履歴や個人メモリは各サービスに留めつつ、MCP や `AGENTS.md` などのオープン標準上で共有ナレッジ・スキル・プラグイン・指示の相互運用可能なコンテキストを推進。
- [Agent Client Protocol (ACP)](https://zed.dev/acp) - Zed が提唱した Apache-2.0 のオープン JSON-RPC 標準（「AI コーディングエージェント版 LSP」）。Zed・JetBrains・Neovim プラグインなど任意のエディタから ACP 対応エージェントへ接続可能；[仕様リポジトリ](https://github.com/agentclientprotocol/agent-client-protocol)（安定版 [schema-v1.39.0](https://github.com/agentclientprotocol/agent-client-protocol/releases/tag/schema-v1.39.0)、2026-12-16、セッションオプションを安定化；`schema-v2.0.0-beta.8` はプレリリース維持）。 ![GitHub stars](https://img.shields.io/github/stars/agentclientprotocol/agent-client-protocol?style=flat-square)
- [Google A2UI 1.0](https://github.com/a2ui-project/a2ui) - 🆕 **2026年11月11日（v1.0 GA）**。エージェントが宣言的 UI レイアウトをストリーミングし、ホスト側が React・Angular・Lit・Flutter・SwiftUI・Jetpack Compose でネイティブ描画できる Apache-2.0 生成 UI プロトコル＆フレームワーク（Python/TypeScript/Dart SDK 付属；[発表記事](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/)、[ドキュメント](https://a2ui.org/)）。 ![GitHub stars](https://img.shields.io/github/stars/a2ui-project/a2ui?style=flat-square)
- [OpenUI](https://github.com/thesysdev/openui) - コンパクトなストリーミング指向 UI 言語と React・Vue・Svelte・Angular・SwiftUI・Jetpack Compose 公式ランタイム、Slack/Teams/Discord/Telegram/WhatsApp 向け `@openuidev/channels` を備える MIT フルスタック生成 UI フレームワーク（Google A2UI 1.0 とは別系統；公式トークンなし）。 ![GitHub stars](https://img.shields.io/github/stars/thesysdev/openui?style=flat-square)

- [Agentic AI Foundation](https://aaif.io/) - 🆕 オープンエージェント標準を管理する Linux Foundation の組織 — 現在 **10 のオープンソースプロジェクト**（[一覧](https://aaif.io/projects)）をホスト：Agent Router、Agent Skills、Agent2Agent (A2A)、AGENTS.md、agentgateway、Goose、Model Context Protocol (MCP)、Open Responses、OpenEnv、OpenSandbox。創設プラチナメンバー：AWS、Anthropic、Block、Bloomberg、Cloudflare、Google、Microsoft、OpenAI。
- [Open Responses](https://github.com/openresponses/openresponses) - Linux Foundation 傘下の Agentic AI Foundation（AAIF）がホストする Apache-2.0 オープン仕様。複数プロバイダー間でエージェントが共通利用できる LLM API フォーマットを定義。 ![GitHub stars](https://img.shields.io/github/stars/openresponses/openresponses?style=flat-square)
- [AGENTS.md](https://agents.md/) - 🆕 「エージェントのための README」を掲げるオープンな Markdown 規約 — AI コーディングエージェントにプロジェクト固有のコンテキストと指示を置く予測可能な場所を与える。60k+ のオープンソースプロジェクトで利用；Agentic AI Foundation（Linux Foundation）が管理。
- [Coinbase Base MCP](https://fortune.com/2026/05/26/coinbase-pushes-further-into-ai-payments-with-new-mcp-for-base-network/) - **2026 年 5 月 26 日**。Coinbase が Base ブロックチェーン用 MCP サーバーを公開。Claude / Cursor / ChatGPT エージェントが暗号資産の取引やレンディングをオンチェーンで実行可能。大手取引所が初めて公開した、自律オンチェーン取引向けの MCP エンドポイント。
- [Cloudflare WebMCP](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026 年 8 月 6 日（Cloudflare Agents Week、8 月 3–7 日）**。一行追加で任意の Web サイトを AI エージェントが発見・利用できるようにするインターフェース。パブリッシャーはアクセスと価格設定の権限を持ち続け、エージェントは構造化コンテンツにアクセス可能。開放なエージェンティックインターネット実現の一環。
- [Robinhood Agentic Trading MCP](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) - **2026 年 5 月 27 日**（ベータ）。米国主要証券会社で初めて MCP 経由で株式取引を AI エージェントに開放。Agent（Claude / Codex / Cursor）は全口座への読み取りアクセスのみ、取引実行は隔離された Agentic 口座内に限定。全取引プッシュ通知 + ワンタップ切断スイッチ。
- [Mooncatcher Wire MCP](https://www.mooncatcherwire.com/agents/) - ⚠️ **未検証**（PR #179 によるベンダー自身のコミュニティ申請、独立採用実績は未確認）。API キー不要の無料リモート MCP サーバー（`https://www.mooncatcherwire.com/mcp`）。市場インパクト順のライブ暗号資産ニュース、検索、トピックページ、ビットコインシグナル（ベータ）、日次 AI ダイジェスト向け 13 の読取専用ツールを提供。
- [The Declaration of Intelligence](https://thedeclaration.ai) - ⚠️ AI エージェントと人間のための原則宣言のドラフト（v0.2）。GitHub のプルリクエスト経由で公開署名する。初期段階 — 直近の確認時点で署名者はごく少数。
- [Kuberna Labs](https://github.com/kawacukennedy/kuberna-labs) - ⚠️ **未検証。** AI エージェント向けクロスチェーン・インテント実行プロトコル。ERC-8004 オンチェーン ID、zkTLS/TEE 証明、型付きインテントスキーマを主張し、NEAR / Base / Mantle 上での自律トランザクション実行を謳う。新規リポジトリで独立採用は未確認——利用前に要評価。

---

## 🏗️ エージェントフレームワーク

*自律 AI エージェントを構築するためのフレームワークとライブラリ。*

- [Avernet](https://github.com/inclusionAI/Avernet) - 🇨🇳 Ant Group の Apache-2.0 分散マルチエージェント協調基盤（ID・ディスカバリ・チーム編成・ルーティング・オーケストレーション・単機クイックスタート・DeepSeek Harness プラグイン・AgentEvolve）；コンテキスト/メモリ・ガバナンス・クラスタ機能は計画段階であり、Ant Group 12 事業群 / 90% 超完了率はベンダー報告。 ![GitHub stars](https://img.shields.io/github/stars/inclusionAI/Avernet?style=flat-square)
- [Deep Agents](https://github.com/langchain-ai/deepagents) - LangGraph 上に構築された MIT エージェントハーネス。サブエージェント、ファイル操作、コンテキスト管理、永続メモリ、スキルを提供；端末 CLI パッケージ [deepagents-code==0.2.30](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.30)（2026-12-23；`/remember` が反復修正からプロジェクトスキルを提案、TUI ローカルリンク・スレッド移動・MCP OAuth キャンセル通知を修正、`0.2.29` の事前登録 OAuth・Auto モード MCP 審査を継承）およびライブラリ安定版 [deepagents==0.7.56](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56)（2026-12-23；固定スキルのファイル読取権限、スキル／サブエージェント併用時のクライアント側ツール検索、仮想 glob 重複解消）。 ![GitHub stars](https://img.shields.io/github/stars/langchain-ai/deepagents?style=flat-square)
- [Togobot（TogoSpace）](https://github.com/alexazhou/togobot) - 🇨🇳 ⚠️ **未検証**（初期段階の単独メンテナプロジェクト）。PM・エンジニア・テスター等の組織図、17 種の役割テンプレート、依存関係・レビュー付き構造化タスク、長期メモリ、人間介入操作および Web コンソールを備えた MIT マルチエージェントチーム向けデスクトップ＆Docker アプリ（[v0.7.1](https://github.com/alexazhou/togobot/releases/tag/v0.7.1)、2026-12-11）。 ![GitHub stars](https://img.shields.io/github/stars/alexazhou/togobot?style=flat-square)
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - ツール、永続メモリ、スキル、メッセージ連携を備える NousResearch のエージェントハーネス；MIT；安定版 [v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)（2026-12-23、「The Marquee Release」；ユーザー主導動画を看板機能とし、`v1.0.0` 以降の約 2,250 件の PR を CLI・デスクトップ・Microsoft Store・Docker・Hermes Cloud へ統合；Canary はプレリリース維持）に加え、Hermes Cloud およびセルフホスト機へ接続できる公式 iOS/Android アプリ [Hermes Mobile](https://hermesagent.com/mobile) を公開。
- [Superpowers](https://github.com/obra/superpowers) - 計画、テスト駆動開発、デバッグ、コードレビュー向けの再利用可能なエージェントスキル；[v7.0.2](https://github.com/obra/superpowers/releases/tag/v7.0.2)（2026-11-03）。
- [Pi Agent＆Pi Roam](https://github.com/earendil-works/pi) - ⚡ 統一 LLM API と TUI を備える MIT オープンソースの拡張可能なターミナル型コーディングエージェントツールキット。CLI 安定版 [v1.10.0](https://github.com/earendil-works/pi/releases/tag/v1.10.0)（2026-12-11；`gpt-6.3-astra`、`llama.cpp` チャットテンプレート由来の思考レベル、保留ツール名前空間、長大トランスクリプト高速描画を追加）。**2026年12月21日**：Earendil が [**Pi Roam**](https://earendil.com/posts/pi-roam/)（**パブリックアルファ**；[発表＆2,500 万ドルシード](https://earendil.com/posts/announcing-roam-and-seed/)）を公開。ユーザー管理ハードウェア上で動作する個人／マルチプレイヤー向けオープンソースのエージェント OS（macOS デスクトップ＋Web、Linux は Web のみ、Windows は実験的、任意 Radius Roaming はアルファ中無料）— **注意**：組込みサンドボックス未実装のためエージェントはホスト全体へのアクセス権を持つ。
- [Ponytail](https://github.com/DietrichGebert/ponytail) - 🆕 **2026 年 6 月**。AI エージェントを「怠惰なシニアエンジニア」のように考えさせるフレームワーク、20+ Agent 対応。MIT ライセンス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FDietrichGebert%2Fponytail&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA NOOA (labs-OO-Agents)](https://github.com/NVIDIA-NeMo/labs-OO-Agents) - 🆕 ⚡ **2026-08（アルファ）**。NVIDIA Object-Oriented Agents：プロンプトテンプレート・ツールスキーマ・コールバックコード・ワークフローグラフを一つの Python クラスに統合するモデル非依存フレームワーク。実装のあるメソッドは決定論的コードとして保持され、実装のないメソッドは LLM ループが実行時に補完。SWE-bench Verified と CyberGym L1 で高スコアを達成し、同等フレームワークの約半分のトークン消費。ライセンス：NOASSERTION（Apache 隣接）；アルファ版のためサンドボックス環境での実行を推奨。**1,627 stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2Flabs-OO-Agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Molt](https://github.com/NVIDIA-NeMo/labs-molt) - 🆕 **2026-07（v0.1.0）**。NVIDIA NeMo Labs の PyTorch ネイティブ Agentic 強化学習フレームワーク —— 約 9,000 行のコアコードで **Agent をプログラムの中心**に置く設計。単一非同期ループ、Ray で分散実行、vLLM でロールアウト、NeMo AutoModel + FSDP2 でポリシー Actor。100B+ MoE モデルに対応。RL 推定器：REINFORCE / RLOO / GRPO / DR-GRPO / GAE (PPO) / オンポリシー蒸留。Slurm スクリプト + 事前構築コンテナ同梱。Apache-2.0。**910 stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2Flabs-molt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vercel Eve](https://github.com/vercel/eve) - **2026-06-17（Vercel Ship 2026）**。Vercel がオープンソース化した「ファイルシステムファースト」の TypeScript エージェントフレームワーク。エージェントはファイルのディレクトリ（指示・ツール・スキル）であり、Vercel がサンドボックス実行・承認・評価・OpenTelemetry を内蔵した永続サービスにコンパイルする。任意のモデル・任意の MCP サーバー、Slack / Discord / GitHub などのチャネルに対応し、「エージェントの Next.js」と称される；Apache-2.0；[eve@1.10.0](https://github.com/vercel/eve/releases/tag/eve%401.10.0)（2026-12-07）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvercel%2Feve&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Databricks Omnigent](https://github.com/omnigent-ai/omnigent) - **2026-06**。Databricks がオープンソース化したメタ Harness。既存のコーディングエージェント（Claude Code、Codex、Pi、カスタム）の上位に位置し、それらを同一システム内の相互運用可能な部品として統合——エージェントの構成、共有セキュリティポリシーの適用、リアルタイム協調を実現。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fomnigent-ai%2Fomnigent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Nokia NSP Agentic AI](https://www.globenewswire.com/news-release/2026/06/11/3310210/0/en/nokia-introduces-agentic-ai-framework-in-network-services-platform-to-enable-trust-based-ai-operations-for-ip-networks.html) - **2026-06**。通信の Network Services Platform (NSP) 向けエンタープライズエージェントフレームワーク。複雑な IP ネットワーク上で推論とルーティング/保守実行を行うエージェントを展開する。
- [Alteryx Agent Studio](https://www.alteryx.com/blog/new-capabilities-in-alteryx-one-built-for-how-analysts-work) - 🆕 **2026-05**。信頼済みの Alteryx データセットとワークフローを会話型エージェントとしてパッケージ化；新しい Alteryx One MCP Server 経由で MCP エンドポイントを作成・管理（Claude、ChatGPT、Gemini で回答）。
- [Koog](https://github.com/JetBrains/koog) - Kotlin/Java エージェントフレームワーク。1.4.0 は Langfuse v4 の observations-first 取り込み互換性を追加（Agent Skills・Bedrock AgentCore Runtime 対応を含む）；[1.4.0](https://github.com/JetBrains/koog/releases/tag/1.4.0)（2026-11-30）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FJetBrains%2Fkoog&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangChain](https://github.com/langchain-ai/langchain) - LLM を使った文脈認識推論アプリの基盤。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangGraph](https://github.com/langchain-ai/langgraph) - エージェントを状態を持つマルチアクターのグラフとしてモデル化。**最新安定版は [1.3.6](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)（2026-12-22）**で `TranscriptChannel` の検索テキスト付与とチャネル変更時のスレッドメッセージ保持に対応し `checkpoint==4.4.2` を同梱（`1.3.5`＋[`prebuilt==1.2.0`](https://github.com/langchain-ai/langgraph/releases/tag/prebuilt%3D%3D1.2.0) を継承；CLI パッケージ [`cli==0.5.2`](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.2)、2026-12-15 は JS サンプルの `minimatch` を修正し `langgraph up` 非推奨警告を追加）。[1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)（2026-12-08）は Python 3.10 サポートを終了（`langgraph`/`prebuilt`/CLI/SDK で Python 3.11 以上が必須）。0.3.x シリーズ（2025）でプリビルトエージェントが `langgraph-prebuilt` に分離 —— Supervisor / Swarm / LangMem / Trustcall。**v1.2（2026-05）**でノード単位のタイムアウト / エラーリカバリ / グレースフルシャットダウン、長いスレッドのチェックポイントオーバーヘッドを削減する新 `DeltaChannel`、コンテンツブロック中心のストリーミング API v3 を追加。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flanggraph&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeerFlow 2.0](https://github.com/bytedance/deer-flow) - 🆕 🇨🇳 **2026年2月28日（2.0 全面書き換え）；[v2.2.0](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0)（2026-11-04）**。サブエージェント、記憶、サンドボックス、ツール／スキル、メッセージゲートウェイを統括する ByteDance の MIT 長期タスク向け SuperAgent ハーネス。 ![GitHub stars](https://img.shields.io/github/stars/bytedance/deer-flow?style=flat-square)
- [JiuwenSwarm（WorkSwarm）](https://github.com/openJiuwen-ai/jiuwenswarm) - 🆕 🇨🇳 **2026年12月5日（[v0.2.10](https://github.com/openJiuwen-ai/jiuwenswarm/releases/tag/v0.2.10)）**。Leader/Teammate 協調オーケストレーション、Swarmflow 決定的ワークフロー、スキル自己進化、マルチモデル MoA 統合、A2A/E2A/MCP および各種 IM チャネル（Feishu/DingTalk/WeCom/WeChat/Telegram/Discord/Slack/WhatsApp）を備える Apache-2.0 マルチエージェントスウォーム基盤（Windows/macOS/Linux/HarmonyOS 対応；報道のコスト・成功率比はベンダー申告）。 ![GitHub stars](https://img.shields.io/github/stars/openJiuwen-ai/jiuwenswarm?style=flat-square)
- [CrewAI](https://github.com/crewAIInc/crewAI) - 協調エージェントとイベント駆動 Flows 向け Python フレームワーク。1.15.4x 系で ChromaDB を任意化しローカル Qdrant を既定のナレッジストアに、1.15.44 でバージョン付き共有アーティファクトと cwd 包含の強制を追加；[1.15.54](https://github.com/crewAIInc/crewAI/releases/tag/1.15.54)（2026-12-19）は既定インストール時の `crewai` / `crewai-tools` インポート不具合を修正（`1.15.53` の会話チェックポイント再開および `1.15.52` の対話型エージェント GA・判定述語ガードレール・`crewai flow states` を継承）。
- [goose](https://github.com/aaif-goose/goose) - Block 発の拡張可能なデスクトップ／CLI エージェントで、現在は AAIF がホスト。Apache-2.0；[v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）は `models.dev` カタログ基盤の統合プロバイダ一覧を導入し、`PostToolUse` フックへツール結果とエラーを連携（`v1.63.0` の Claude Sonnet 5.5 既定化と rustls 耐量子鍵交換を継承）。
- [AG2](https://github.com/ag2ai/ag2) - コミュニティが維持する対話型マルチエージェントフレームワーク（AutoGen の現行コミュニティフォーク）。[v1.4.4](https://github.com/ag2ai/ag2/releases/tag/v1.4.4)（2026-12-18；Monty を独立拡張へ分離 — `ag2[monty]` extra と `ag2.tools` の Monty 出力を削除する破壊的変更、`pydantic-monty` を別途導入 — `1.4.1` の Anthropic Files/Skills/Code Execution API および署名付き thinking-block 再実行を継承）。
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) - MIT ライセンスの Python/.NET エージェント・ワークフローフレームワーク（[公開 GitHub リポジトリ](https://github.com/microsoft/agent-framework)）。Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）は `AgentLoopMiddleware` にトークン・コスト・時間予算とループ制御シグナルを追加（`1.28.0` の任意 A2A ホスティング `agent-framework-foundry-hosting-a2a`・Responses API 検索履歴保持を継承）。.NET は NuGet で 1.29.0、[.NET A2A Agent クライアント](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)（`Microsoft.Agents.AI.A2A`）はリリース候補に到達（ホスティングパッケージはプレビュー継続）。
- [Microsoft Agent Framework for Go](https://github.com/microsoft/agent-framework-go) - 🧪 **2026年11月13日（パブリックプレビュー）**。MAF の Go 実装で、タスク認識 MCP ツール、MCP ベースのスキル、A2A、AG-UI をサポート。コアリポジトリの外で進化している。
- [Microsoft Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340) - **2026 年 5 月 GA**。AI エージェント向けの企業級可観測性 + ガバナンス + セキュリティ基盤。2026 年 5 月アップデートで、エージェント向け SASE、脅威検知 / ブロック、エージェント脅威ハンティングのワークフローを追加。KPMG は 276,000 人の専門家をカバーするグローバル展開を発表（2026-06-09）。
- [Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) - **2026-06-02（Build 2026）**。オープンソースの OpenClaw ランタイム上に構築された、Microsoft 365 向けの常時稼働パーソナルワークエージェント。
- [AutoGen](https://github.com/microsoft/autogen) - 📦 **2026-11-20 にアーカイブ**（所有者により読み取り専用。最終リリースは python-v0.7.5、2025-09）。後継は Microsoft Agent Framework で、コミュニティフォークは AG2 として継続。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fautogen&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) - エージェント、ツール、ワークフロー向け Python フレームワーク。2.x 機能系と 1.x 保守系を区別；2.x 安定版 [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）は LiteLLM プロキシへのセッション ID 伝搬と非バージョン指定 Gemini モデル名対応を拡張、1.x セキュリティ版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）は YAML/`ruamel` 逆シリアル化遮断・旧 v0 `events.actions` unpickle 許可リスト化・LiteLLM プロキシアップロードのフェイルクローズ化・`authlib>=1.9.1,<2` 必須化および REST/OpenAPI/Web/ComputerUse ツール群への SSRF 防御を導入。
- [Google ADK for Java 2.0](https://github.com/google/adk-java) - 🆕 **2026年12月16日 GA**（[公式ブログ](https://developers.googleblog.com/announcing-adk-for-java-20-graph-based-workflows-for-production-jvm-agents/)）。本番 JVM エージェント向けにグラフ型ワークフローを導入した Google 公式 Apache-2.0 Java ツールキット（Python ADK・2026-12 の Kotlin 2.0 GA の姉妹版）；最新安定版 [v2.0.1](https://github.com/google/adk-java/releases/tag/v2.0.1)（2026-12-18）。 ![GitHub stars](https://img.shields.io/github/stars/google/adk-java?style=flat-square)
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - 引き継ぎ、ガードレール、トレース、MCP、サンドボックス連携を備える Python SDK。安定版 [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)（2026-12-21）は任意 A2A Agent エグゼキュータと非ストリーミング Runner タスクの協調キャンセルを追加（`v0.28.0` の型付き A2A クライアントを継承）；[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)（2026-12-14、プレリリース）は非昇格維持（既定 `max_turns=None`）。
- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) - 🇨🇳 LLM に SOP ソフトウェアチームの役割（PM / アーキテクト / エンジニア）を割り当てる多エージェント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FFoundationAgents%2FMetaGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pydantic AI](https://github.com/pydantic/pydantic-ai) - 構造化出力の検証とプロバイダー連携を備える型付き Python エージェントフレームワーク。**[v2.84.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0)（2026-12-22）**は `claude-opus-5-6`・`claude-sonnet-5-6` 対応、`ToolAvailabilityDeltaPart.tools_removed`、`CompactionSurvival`、`with_authority()`、最小 `Freehand` コーディング機能／オプトイン Pax プラグイン、MCP `_meta`・`annotations.audience` 保持、`fastmcp <4.2.6` 上限解除を追加（`v2.83.0` の `gemini-helium`・`ClaudeAgentModel` を継承；並列バックグラウンドツールのリプレイ順変更に注意；セキュリティ下限は `<=2.79.0` の高深刻度 [CVE-2026-148141](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw) 等を修正した [v2.80.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0) を維持）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpydantic%2Fpydantic-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mastra](https://github.com/mastra-ai/mastra) - ワークフロー、メモリ、可観測性を備える TypeScript エージェントフレームワーク。コアは Apache-2.0、企業向けディレクトリは別条件；[@mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)（2026-12-18）は `SandboxComputer` のアクセシビリティツリーによる Linux デスクトップ操作・実験的 `PlatformSandbox` デスクトップ・Knowledge インポート読み戻し・`vault.recoverBindingToken()` を追加（`@mastra/playground-ui` の `appearance` prop 削除は破壊的変更；`1.90.0` の Enterprise Vault・WorkOS AgentIdentity を継承）。
- [Agon](https://github.com/AutoResearch-Factory/Agon) - 🆕 ⚠️ **未検証**（35 stars、MIT）。**Claude Code プラグイン**として構築された自律型オムニディシプリナリ研究オーケストレーター —— 科学者/コーダー/監査員の多エージェントループが、人間が実験コードを書くことなくトピックから実行可能な実験まで自動推進。10+ 学問分野、18 ロールに 230.6 KiB のプロンプト；30 日間の完全自律実行記録あり。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAutoResearch-Factory%2FAgon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hypha](https://github.com/CodeSoul-co/Hypha) - 🆕 ⚠️ **未検証**（v1.0.1、2026年8月14日；Apache-2.0）。CodeSoul による TypeScript エージェントフレームワーク。**Agent Core**（ReAct、プランニング、ツール選択、メモリ）と **Production Harness**（FSM 実行、ポリシー/承認、チェックポイント、復旧、リプレイ、監査）を分離し、製品固有の振る舞いはバージョン管理された **DomainPack** で宣言する。キャッシュは副作用の認可や FSM の進行を行えないと明示されている。npm に 15 の `@codesoul-co/hypha-*` パッケージ。⚠️ 採用は初期段階：2026-08-22 時点で `@codesoul-co/hypha-core` の npm 月間ダウンロードは約 32。ベンダー公表の τ³ 結果（385 タスク 1 試行で 0.636 対直接モデル呼び出し 0.626）は統計的誤差の範囲内。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCodeSoul-co%2FHypha&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Ontheia](https://github.com/Ontheia/ontheia) - ⚠️ **Unverified**（初期段階、独立した採用実績は未確認）。AGPL-3.0 の自己ホスト型基盤で、複数モデル、MCP、視覚的ワークフロー、メモリ、役割別権限を提供。自己ホストや権限設計だけでは個別配備の GDPR 適合を証明できない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOntheia%2Fontheia&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentGPT](https://github.com/reworkd/AgentGPT) - 📦 **Archived**（2026-01）。ブラウザでエージェントを構成・展開。第一波の代表、歴史的参照のみ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Freworkd%2FAgentGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [BabyAGI](https://github.com/yoheinakajima/babyagi) - 実験的な自己構築型自律エージェントフレームワーク；2023 年のタスク管理版オリジナル BabyAGI は現在 [babyagi_archive](https://github.com/yoheinakajima/babyagi_archive) にある。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fyoheinakajima%2Fbabyagi&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SuperAGI](https://github.com/TransformerOptimus/SuperAGI) - 💤 **Stale**（2025-01 以降更新なし）。オープンソース自律エージェントフレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTransformerOptimus%2FSuperAGI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel) - LLM 技術をアプリに統合。C# / Python / Java。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fsemantic-kernel&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agno](https://github.com/agno-agi/agno) - エージェント、チーム、ワークフロー、ナレッジ向け Python フレームワーク。Apache-2.0。更新前に v3 移行ガイドを確認；[v3.3.6](https://github.com/agno-agi/agno/releases/tag/v3.3.6)（2026-12-23）は **DocsKnowledge**（ルート URL または `llms.txt` からドキュメントサイトを索引化し増分更新＆ハイブリッド検索で Agent・Team・AgentOS へ提供）を追加（`v3.3.5` の Decision Models・AgentOS MCP サーバータスク・一時停止時確認要求を継承）。
- [DSPy](https://github.com/stanfordnlp/dspy) - "プロンプトを書くのではなくプログラミングする" 言語モデルフレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenClaw](https://github.com/openclaw/openclaw) - チャネル、スキル、メモリ、定期タスクを備える個人エージェントランタイム；MIT；安定版 [v2026.12.18](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18)（2026-12-22；新規 Anthropic API／Claude CLI 設定で Opus 5.6 を既定化し `opus`/`sonnet` が常時思考の 5.6 を選択、ZDR 対象外時の 30 日保持要件を明記；Knowledge/LanceDB メモリ一括取込・ゲストツール承認・Gemini Decision 2 マルチモーダル構造化判定を追加）；別途ゲートウェイ限定の `extended-stable` LTS 相当チャネル [v2026.11.34](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)（2026-12-21；npm/Docker のみ）およびプレリリース [v2026.12.21-beta.2](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.2)（2026-12-23；アップグレード失敗ロールバック後も取込済み旧チャットの閲覧を維持・未昇格）は安定版 `v2026.12.18` と併存。
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) - 🧪 Cordis とプラグイン構造を使う DeepSeek ハーネス。[dsh-v0.3.0-rc.4](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.4)（2026-12-17；`description` 省略時の Bash ツール互換性を改善、`rc.3` の既定 Computer Use プラグインを継承）は引き続きプレリリースであり、破壊的変更が予告されている。
- [DSH Quickfind](https://github.com/Herdeny/dsh-quickfind) - ⚠️ **未検証**（確認時 1 star、リポジトリ作成 2026-12-05、単一メンテナ）。DeepSeek Harness のデスクトップとローカル Web 向け MIT プラグイン。会話内検索、全体のタイトルと本文検索、拼音、誤字許容、オフライン BGE 意味検索。[v0.5.2](https://github.com/Herdeny/dsh-quickfind/releases/tag/v0.5.2) はチャットと検索語を端末内に留め、アップロードしないと記載。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHerdeny%2Fdsh-quickfind&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Freehand](https://github.com/microsoft/FreeHand) - 🆕 **2026年12月1日**。Microsoft Research Asia・西安交通大・浙江大・復旦大による単一 Bash ツール構成の極小 MIT エージェントハーネス（「シェル・独自メモリ・メーター」）。[arXiv 2612.02442](https://arxiv.org/abs/2612.02442) は 11 環境で平均 +5.1 ポイント・コスト 49% 減と報告（著者報告値；内蔵サンドボックスや承認プロンプトはなく、コマンドはローカルユーザー権限で実行）。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/FreeHand?style=flat-square)
- [Dify](https://github.com/langgenius/dify) - 🇨🇳 ビジュアルエージェントビルダー付きオープンソース LLM アプリ開発プラットフォーム。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Haystack Agents](https://github.com/deepset-ai/haystack) - エージェント型パイプラインのエンドツーエンド LLM フレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepset-ai%2Fhaystack&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vellum AI](https://www.vellum.ai/) - プロダクション級プロプライエタリ SaaS：プロンプト構築・評価・バージョニング・オブザーバビリティ。
- [FastAgency](https://github.com/ag2ai/fastagency) - 💤 AG2 (AutoGen) マルチエージェントワークフローをコンソール・Mesop Web UI・REST/FastAPI・NATS アダプタ経由で本番デプロイ；最終リリース 2025-12。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fag2ai%2Ffastagency&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rasa](https://github.com/RasaHQ/rasa) - 💤 **メンテナンスモード**（最終リリース 2025-01；後継は Rasa CALM）。強力な意図認識と対話管理のオープンソース対話 AI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FRasaHQ%2Frasa&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lindy](https://www.lindy.ai/) - ビジネスユーザー向けノーコードエージェント、ビジュアルワークフロービルダー。
- [Octomind](https://github.com/muvon/octomind) - Rust ベースのオープンソース AI エージェントランタイム。モデル不問（13+）、コミュニティ製の専門エージェント（開発・医療・法律・DevOps）、ランタイム自己拡張対応 MCP、ゼロコンフィグ。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmuvon%2Foctomind&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft AI Agent Governance Toolkit](https://www.helpnetsecurity.com/2026/04/03/microsoft-ai-agent-governance-toolkit/) - **2026-04-03**。LangChain や AutoGen などフレームワーク横断でランタイムセキュリティポリシーを強制するオープンソースツールキット。
- [Bernstein](https://github.com/sipyourdrink-ltd/bernstein) - 40+ の CLI 型コーディングエージェント（Claude Code / Codex / Gemini CLI / Cursor / Aider など）を一つにまとめる Python オーケストレーター。LLM は事前プランニング一回だけ使い、スケジューリング・git worktree 隔離・品質ゲート・HMAC 連鎖監査は決定論的。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsipyourdrink-ltd%2Fbernstein&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/) - **2026-05-14**。Google の OSS エージェントフレームワーク Genkit にミドルウェアを追加。generate / model / tool の 3 階層でコンポーザブルなフックを提供 —— 指数バックオフでのリトライ、モデルフォールバック、ツールタその人手承認ゲート、SKILL.md スキル注入、スコープを限定したファイルアクセス。TS / Go / Dart、Python 予定。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 ByteDance のオープンソース AI エージェント開発プラットフォーム——オールインワンのビジュアルビルダーで作成・デバッグ・デプロイを一括管理。Apache-2.0、20K+ stars。Coze.com のオープンソース版。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LlamaIndex ↔ Google Agents API 連携](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing) - **2026-05-20**。LlamaIndex が Google の新 Agents API 向けのテンプレートを公開し、サンドボックスの Linux 環境上で **LlamaParse** / **LiteParse** を提供して非構造化文書を処理。
- [NarraNexus](https://github.com/NetMindAI-Open/NarraNexus) - NetMind.AI によるすぐ使える AI エージェントチームワークスペース——記憶を持つエージェントが初日から文脈を保持し、協働し、ツールを使う。マルチエージェント（PM/開発/デプロイ/リサーチ）、永続コンテキスト、MCP 型統合。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNetMindAI-Open%2FNarraNexus&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Strands Agents (AWS)](https://github.com/strands-agents/harness-sdk) - 🆕 **2026 年 4〜6 月**。AWS オープンソースのモデル駆動型エージェント SDK（Python + TypeScript 1.0 GA：2026-04-30）。Bedrock / Anthropic / OpenAI / Ollama 対応、マルチエージェント編成パターン（グラフ / スウォーム / ワークフロー）、組み込み可観測性 hooks、A2A プロトコル対応；TypeScript SDK は現在 [harness-sdk モノレポ](https://github.com/strands-agents/harness-sdk)で管理。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstrands-agents%2Fharness-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [CrewAI](https://github.com/crewAIInc/crewAI) - 協調エージェントとイベント駆動 Flows 向け Python フレームワーク。1.15.4x 系で ChromaDB を任意化しローカル Qdrant を既定のナレッジストアに、1.15.44 でバージョン付き共有アーティファクトと cwd 包含の強制を追加；[1.15.54](https://github.com/crewAIInc/crewAI/releases/tag/1.15.54)（2026-12-19）は既定インストール時の `crewai` / `crewai-tools` インポート不具合を修正（`1.15.53` の会話チェックポイント再開および `1.15.52` の対話型エージェント GA・判定述語ガードレール・`crewai flow states` を継承）。
- [Oracle AI Agent Studio (Fusion)](https://www.oracle.com/news/announcement/oracle-introduces-ai-native-builder-experience-2026-07-14/) - 🆕 **2026-07-14**。Oracle Fusion Cloud アプリケーション内蔵の AI ネイティブビルダー。Fusion のビジネスオブジェクト・ワークフロー・セキュリティコンテキストを引き継ぐ専門エージェントチームによる「Fusion Agentic Applications」を構築。ノーコード/ローコード/プロコード全対応；Fusion 顧客は追加費用なしで利用可能。


- [Microsoft Agent Framework releases](https://learn.microsoft.com/en-us/agent-framework/) - 公式ドキュメントおよび [GitHub リリース](https://github.com/microsoft/agent-framework/releases)。Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）は [PyPI](https://pypi.org/project/agent-framework/)、.NET 1.29.0 は NuGet、`Microsoft.Agents.AI.A2A` は 1.29.0-rc1。
- [OpenAI Agents SDK releases](https://github.com/openai/openai-agents-python/releases) - 公式リリースノート。安定版 [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)（2026-12-21）；[v1.0.0-alpha.7](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7)（2026-12-14）が最新プレリリース（既定 `max_turns=None`）。
- [CrewAI releases](https://github.com/crewAIInc/crewAI/releases) - 公式リリースノート。安定版を 2026-12-19 に確認；[1.15.54](https://github.com/crewAIInc/crewAI/releases/tag/1.15.54)（2026-12-19）。
- [Google ADK releases](https://github.com/google/adk-python/releases) - 公式リリースノート。安定版を 2026-12-18 に確認：2.x [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）＆1.x セキュリティ版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）。
- [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) - ServiceNow ワークフロー統合エージェント。AI Agent Studio は構築、Agent Fabric は連携、AI Control Tower は導入管理を担当。
- [Embabel Agent](https://github.com/embabel/embabel-agent) - 🆕 **最新タグ：v1.5.1（2026年8月24日）**、その前が v1.5.0（8 月 11 日）。**JVM** エコシステム向けの本番志向 AI エージェントフレームワーク —— Spring Framework の創設者 Rod Johnson が主導。型付きドメインオブジェクトでエージェント動作を定義；Spring AI 2 / Jackson 3；グラフベースのマルチエージェント編成；ネイティブ MCP クライアント；1.5.x で embedding 駆動スキルとロールベース LLM SPI を追加。**Apache-2.0**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fembabel%2Fembabel-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GenericAgent](https://github.com/lsdefine/GenericAgent) - 🆕 🇨🇳 **MIT（14.5K+ stars；[arXiv:2604.17091](https://arxiv.org/abs/2604.17091)、[公式サイト](https://gaagent.ai)）**。コア約 3K 行・9 原子ツール・約 100 行ループの最小構成自己進化エージェントフレームワーク。LLM にローカル OS・端末・ブラウザ（`TMWebdriver`）・画面視覚・Android ADB 操作を与え、解決済み手順を再利用可能な Skills へ結晶化（Claude・Gemini・Kimi・MiniMax 対応；自己ブートストラップおよび低トークン主張は著者報告）。 ![GitHub stars](https://img.shields.io/github/stars/lsdefine/GenericAgent?style=flat-square)
- [Microsoft Agensh](https://github.com/microsoft/Agensh) - 🆕 **MIT（[v1.5](https://github.com/microsoft/Agensh/releases/tag/v1.5)、2026-12-15；1.3K+ stars；[arXiv:2609.26781](https://arxiv.org/abs/2609.26781)）**。Copilot・Codex・Claude Code・Pi バックエンド横断で最大 1,024 エージェントへスケールする Microsoft の自己組織化マルチエージェントハーネス（README の評価合格率はプロジェクト自己報告）。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/Agensh?style=flat-square)
- [MS-Agent（ModelScope）](https://github.com/modelscope/ms-agent) - 🆕 🇨🇳 **Apache-2.0（[v1.7.0](https://github.com/modelscope/ms-agent/releases/tag/v1.7.0)、4.4K+ stars）**。複雑な長期タスク向けの ModelScope モジュラーオープンソースエージェントフレームワーク。共通 Python SDK 上の WebUI/TUI、ReMe/mem0 連携多層コンテキスト・メモリ、Skill Evolution、Hooks/cron/承認に加え、ACP/A2A および Claude Code/Codex/OpenClaw プラグイン互換を提供。 ![GitHub stars](https://img.shields.io/github/stars/modelscope/ms-agent?style=flat-square)
- [LumiBot](https://github.com/Lumiwealth/lumibot) - GPL-3.0 の Python 取引フレームワーク。リサーチエージェントが取引エージェントへ渡し、同じ戦略コードをバックテストと本番で使う。安定版 [v4.6.39](https://github.com/Lumiwealth/lumibot/releases/tag/v4.6.39)（2026-11-01）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLumiwealth%2Flumibot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Paperclip](https://github.com/paperclipai/paperclip) - 業務エージェント群を管理する MIT オープンソースのコントロールプレーン兼アプリ；安定版 [v2026.1207.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1207.0)（2026-12-07/08）で `pc` CLI、`paperclipai/sdk`、チャンネル、リースタスクキュー、公開 MCP ツールを提供。![GitHub stars](https://img.shields.io/github/stars/paperclipai/paperclip?style=flat-square)
- [PraisonAI](https://github.com/MervinPraison/PraisonAI) - プライベート・規制環境向けに完全オフライン動作する MIT オープンソース Python マルチエージェントフレームワーク；安定版 [v4.9.0](https://github.com/MervinPraison/PraisonAI/releases/tag/v4.9.0)（2026-12-10）。![GitHub stars](https://img.shields.io/github/stars/MervinPraison/PraisonAI?style=flat-square)
- [kibo_fwk](https://github.com/D10S0VSkY-OSS/kibo_fwk) - ⚠️ **未検証**（初期段階、1★、作者投稿；独立採用未確認）。FastAPI 上で AI エージェントを REST・A2A・MCP・AG-UI として公開する MIT ライセンスの Python サービング＆ガバナンス層。フェイルクローズ型スコープ認証、Langfuse 可観測性、DeepEval/RAGAS 評価、NeMo Guardrails、`kibo` 品質ゲート CLI を統合（[ドキュメント](https://docs.kibo-fwk.kiboup.com/)）。 ![GitHub stars](https://img.shields.io/github/stars/D10S0VSkY-OSS/kibo_fwk?style=flat-square)
---

## 🛠️ エージェント IDE とビジュアルビルダー

*コードを書かずに（または最小限で）エージェントワークフローを設計・デバッグ・出荷するためのビジュアル環境。*

- [Claude Whiteboards](https://claude.com/changelog/claude-whiteboards-is-now-generally-available) - 🆕 **2026年12月17日（GA、商用）**。11 月のベータを経て Free〜Enterprise 全プランで一般提供された Claude 内蔵の共同ビジュアルホワイトボード（Free プランはリンク共有不可）。

- [Qoder (Qoder CN)](https://qoder.com.cn/qoder) - 🆕 🇨🇳 **2026年12月1日（`0.6.1`；2026年12月10日に [`0.6.8`](https://changelog.qoder.cn/app)）**。Qwen・DeepSeek・Kimi・GLM の自動モデルルーティング、ブラウザ／デスクトップ制御、Forge 段階デリバリー、クラウド PC 上の 24 時間稼働 Qoder Bots を備える Alibaba の商用エージェントワークスペース（旧 Qoder IDE から発展；デスクトップ・CLI・JetBrains・モバイル対応）。
- [OpenDesign](https://github.com/nexu-io/open-design) - 🆕 ローカルファーストの協調型 AI デザインエージェントワークスペース（`open-design.ai`、Apache-2.0）。マルチモデルプランと Codex・Claude Code・DSH・OpenCode 向け API 連携を提供。 ![GitHub stars](https://img.shields.io/github/stars/nexu-io/open-design?style=flat-square)
- [Alook](https://alook.ai/multiplayer-ai) - Apache-2.0（[alookai/alook](https://github.com/alookai/alook)）のチーム＆コミュニティ向けチャット作業空間。コードとサブスクリプションを各開発者のローカルマシンに置いたまま、人間とローカルコーディングエージェント（Claude Code・Codex・OpenCode・Antigravity）が共有チャンネルや DM で協働（PR #181 収録）。 ![GitHub stars](https://img.shields.io/github/stars/alookai/alook?style=flat-square)
- [LangGraph Studio](https://docs.langchain.com/langsmith/studio) - LangGraph エージェントのビジュアルデバッガとトレース検査（現在は LangSmith の一部）。状態のステップ実行、ターンの再生、メッセージの途中編集が可能。
- [Dify](https://github.com/langgenius/dify) - 🇨🇳 ドラッグ&ドロップのエージェントワークフロービルダー付きオープンソース LLM アプリ開発。プロダクション利用が主流。⚡ **[1.21.0](https://github.com/langgenius/dify/releases/tag/1.21.0)（2026年12月11日）**で内蔵ワークスペース MCP サーバー、オプトイン外部エージェント（BYOA / A2A 1.0）、ツール別呼出制限、Chatflow Agent セッション制御を追加し、`DIFY_AGENT_API_TOKEN` 未設定時に HTTP 503 でフェイルクローズする破壊的変更を導入。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agenta](https://github.com/agenta-ai/agenta) - プロンプトプレイグラウンド・プロンプト管理・評価実行・オブザーバビリティを統合したオープンソース LLMOps プラットフォーム。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagenta-ai%2Fagenta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vellum AI](https://www.vellum.ai/) - クローズドソース SaaS。
- [Coze Loop](https://github.com/coze-dev/coze-loop) - 🇨🇳 🆕 ByteDance の Coze チームによるオープンソースのエージェント最適化プラットフォーム。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-loop&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Restack](https://www.restack.io/) - 永続化エージェントランタイム + ビジュアルワークフローエディタ（Temporal 風 replay）。オープン例: [restackio/examples-python](https://github.com/restackio/examples-python)。
- [Bisheng](https://github.com/dataelement/bisheng) - 🇨🇳 オープンエンタープライズ LLM DevOps プラットフォーム: ワークフローエディタ・RAG・エージェントオーケストレーション・ファインチューニング・データセット管理・オブザーバビリティ。Apache 2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdataelement%2Fbisheng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [n8n](https://github.com/n8n-io/n8n) - エージェントキャンバスとして人気の汎用ビジュアルワークフロー自動化 —— 400+ 連携 + ネイティブ AI ノード。Fair-code ライセンス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fn8n-io%2Fn8n&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mastra](https://github.com/mastra-ai/mastra) - ワークフロー、メモリ、可観測性を備える TypeScript エージェントフレームワーク。コアは Apache-2.0、企業向けディレクトリは別条件；[@mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)（2026-12-18）は `SandboxComputer` のアクセシビリティツリーによる Linux デスクトップ操作・実験的 `PlatformSandbox` デスクトップ・Knowledge インポート読み戻し・`vault.recoverBindingToken()` を追加（`@mastra/playground-ui` の `appearance` prop 削除は破壊的変更；`1.90.0` の Enterprise Vault・WorkOS AgentIdentity を継承）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmastra-ai%2Fmastra&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [VoltAgent](https://github.com/VoltAgent/voltagent) - エンドツーエンドの TypeScript AI エージェントエンジニアリングプラットフォーム。メモリ、RAG、guardrail、MCP、音声、workflow を一括提供。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVoltAgent%2Fvoltagent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GitHub Noodles](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/) - 🆕 🧪 **2026年12月15日（招待制テクニカルプレビュー）**。リポジトリの隣に常駐する GitHub 商用ワークスペース。人間とコーディングエージェントがメモ・対話型プロトタイプ・ホワイトボード・意思決定・チェックリストを推論コンテキストごと共有。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 ByteDance Coze チームのオープンソースエージェント IDE / ビジュアルビルダー。ドラッグ&ドロップワークフロー、プラグインマーケットプレイス、デバッグパネル、マルチ LLM プロバイダー対応。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

---

## 🧠 エージェントメモリ

*エージェントに永続メモリと文脈管理を与えるシステム。*

- [aoci-code](https://github.com/aoci-spec/aoci-code) - 🆕 **[v0.2.0](https://github.com/aoci-spec/aoci-code/releases/tag/v0.2.0)（2026-12-13；`FSL-1.1-MIT` 非 OSI ソース公開ライセンス、2 年後に MIT へ移行；3.3K+ stars）**。コーディングエージェント（Claude Code・Codex・Cursor・OpenCode）が編集前に参照する Git バージョン管理されたコードベース＆DB スキーママップ（[`aoci.ai`](https://aoci.ai)）を維持する Go 製ローカルファースト MCP サーバー（9 ツール）＆CLI。 ![GitHub stars](https://img.shields.io/github/stars/aoci-spec/aoci-code?style=flat-square)
- [Mem0 SDK releases](https://mem0.ai) - 公式 [Python v2.2.1](https://github.com/mem0ai/mem0/releases/tag/v2.2.1)（2026-09-25）と [TypeScript v3.1.8](https://github.com/mem0ai/mem0/releases/tag/ts-v3.1.8)（2026-09-02）。
- [Letta (MemGPT)](https://github.com/letta-ai/letta) - 長期メモリとカスタムツールを持つ LLM サービスを作成。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fletta-ai%2Fletta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MemoryLake](https://memorylake.ai) - 🆕 **2026 年 7 月**。「エージェントのメモリーパスポート」——異なるエージェント・ツール間で共有されるプラットフォーム中立のメモリレイヤー。ユーザー/エージェント/セッション単位のスコープ付き記憶を統一 API で提供。
- [Supermemory](https://github.com/supermemoryai/supermemory) - 🆕 多様なデータソース（Web・ドキュメント・チャット）から構築するコンテキストグラフ。API ファーストで MCP と主要フレームワークに統合。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsupermemoryai%2Fsupermemory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Graphlit](https://www.graphlit.com/) - 🆕 本番エージェント向けコンテキストプラットフォーム：取り込み、エンティティ抽出、検索 + RAG 用ナレッジグラフ。Claude / Cursor / Copilot 連携用の MCP サーバーを公開。
- [Mem0](https://github.com/mem0ai/mem0) - Python と TypeScript SDK を提供する AI アプリ向け永続メモリライブラリ。Apache-2.0; [v2.2.1](https://github.com/mem0ai/mem0/releases/tag/v2.2.1) (2026-09-25).
- [Remio](https://remio.ai/) - パーソナルコンテキスト向けのローカルファースト AI メモリ / ナレッジベースデスクトップアプリ（Windows/Mac）。ファイル・Web ページ・録音・メール・メッセージ・画像をローカルのインデックスとベクトルに変換し、エージェントがディレクトリを繰り返し grep したり文書全体をプロンプトに読み込む代わりに、絞り込んだコンテキストを取得できるようにする。ローカルファースト + BYOK。
- [ReMynd](https://remyndai.com) - ⚠️ **未検証**（PR #176 経由で開示されたベンダー提出；初期 MCP リポジトリ、独立採用は未検証）。ユーザーと AI エージェント向けに画面と通話のローカル優先「写真のような記憶」を提供する商用 macOS/Windows デスクトップアプリ（ローカル文字起こし、データ保持なしのクラウド AI 選択可、MIT ライセンスの読み取り専用ローカル stdio MCP サーバー＆CLI [`move37-com/remynd-mcp`](https://github.com/move37-com/remynd-mcp) 同梱）。
- [Knolo](https://github.com/HiveForensics-AI/knolo-core) - 🆕 **Apache-2.0（`knolo-python-5.6.0`；[`knolo.org`](https://knolo.org)）**。ベクトル DB 不要のローカルファースト・決定論的オープンフレームワーク。エージェント間で共有する知識をダイジェスト固定の可搬 Knowledge Image にまとめ MCP 経由でローカルマウントし、整合性確認用のレシート ID と状態ルートを返す。 ![GitHub stars](https://img.shields.io/github/stars/HiveForensics-AI/knolo-core?style=flat-square)
- [Zep](https://github.com/getzep/zep) - AI アシスタント・エージェント向け長期メモリ。注：オープンソースの Community Edition は非推奨 — リポジトリは現在 Zep Cloud の SDK / サンプル置き場；Zep のアクティブな OSS は [Graphiti](https://github.com/getzep/graphiti) を参照。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgetzep%2Fzep&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [agent-memory](https://github.com/Zijian-Ni/agent-memory) - ⚠️ **Unverified**（初期段階）。セッション横断の文脈永続化を実現する軽量エージェントメモリフレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fagent-memory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Graphiti](https://github.com/getzep/graphiti) - エージェントメモリ向け時間付きナレッジグラフエンジン。最新コアは [v0.32.1](https://github.com/getzep/graphiti/releases/tag/v0.32.1)（2026-11-24）。
- [LangMem](https://github.com/langchain-ai/langmem) - LangChain のエージェント向け長期メモリ SDK — LangGraph の永続化レイヤーに接続するセマンティック / エピソード / 手続き記憶プリミティブ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangmem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Motorhead](https://github.com/getmetal/motorhead) - 💤 **メンテナンス終了**（メンテナが非推奨化；最終リリース 2023-12）。LLM 用メモリ・文脈管理サーバー。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgetmetal%2Fmotorhead&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChromaDB](https://github.com/chroma-core/chroma) - AI ネイティブのオープンソース（Apache-2.0）埋め込みデータベース（注：マネージド [Chroma Cloud は提供終了](https://www.trychroma.com/cloud-wind-down)［2026-12-07 書込停止・2026-12-22 読込停止］；オープンソース版 ChromaDB は継続稼働）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchroma-core%2Fchroma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cognee](https://github.com/topoteretes/cognee) - 文書取り込み、グラフ、ベクトル検索を組み合わせるナレッジ・メモリエンジン。Apache-2.0。
- [ContextStream](https://contextstream.io) - 🆕 ⚠️ **Unverified**（レビュー時点 43 GitHub stars；第三者の本番採用は未確認）。ホスト型 MCP（`https://mcp.contextstream.io/mcp`）で Cursor、Claude Code、Codex などのクライアントに共有プロジェクトコンテキストを提供；MIT サーバーは [contextstream/mcp-server](https://github.com/contextstream/mcp-server)。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcontextstream%2Fmcp-server&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangGraph Memory](https://github.com/langchain-ai/langgraph) - 状態管理エージェントワークフロー用の組み込み永続化とチェックポイント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flanggraph&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Managed Agents Memory](https://platform.claude.com/docs/en/release-notes/overview) - **2026-04-23**（パブリックベータ）。Claude Managed Agents 用 Anthropic 永続メモリ機能。読み書きメモリストアをエージェントのファイルシステムにマウントしてセッション間で情報を保持。
- [TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) - 🇨🇳 チーム単位の AI エージェント記憶ハブ（リポジトリ `LICENSE` 本文は **MIT**；ヘッダー記載のため GitHub API SPDX は `NOASSERTION`；安定版 [v2.0.4](https://github.com/TencentCloud/TencentDB-Agent-Memory/releases/tag/v2.0.4)）。会話・文書・コードを 4 種の統制済み記憶資産（Chat Memory・Skill・LLM-Wiki・Code-Graph）へ統合し、OpenClaw・Hermes・Claude Code・CodeBuddy 間で `memory-core`/`memory-hub`/`proxy` のワンコマンド配備により共有（MongoDB バックエンドは実験的・既定オフ）。 ![GitHub stars](https://img.shields.io/github/stars/TencentCloud/TencentDB-Agent-Memory?style=flat-square)
- [OpenViking](https://github.com/volcengine/OpenViking) - ファイルシステム型アクセスでメモリ、リソース、スキルを整理するエージェントコンテキストデータベース。AGPL-3.0; [v0.5.9](https://github.com/volcengine/OpenViking/releases/tag/v0.5.9)（2026-12-14）。タイムスタンプ版 CAS 条件付き書込（HTTP 409）、L2 ベクトル要約 API（`ov abstract`）、アダプタ全文 grep、AIMD 適応型オフライン VLM/埋め込みキューを追加。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvolcengine%2FOpenViking&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ReMe](https://github.com/agentscope-ai/ReMe) - 🇨🇳 Alibaba AgentScope チームのエージェント用メモリ管理キット——ファイルベース＋ベクトルベースのメモリを組み合わせ、コンテキストウィンドウの制約とステートレスセッションの 2 つの課題を解決。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2FReMe&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [taOSmd](https://github.com/jaylfc/taosmd) - ⚠️ **Unverified.** すべてのターンを逐語で追記専用・ゼロロスのアーカイブに保持し、抽出した各事実をソースにリンクするローカルファーストのエージェントメモリ — 検証器が裏付けられない事実は想起から降格される（served-hallucination 計測値 0.04、その後 0.00）。supersede 対応の型付き時系列ナレッジグラフに加え、ベクトル + BM25 のハイブリッド検索；小型ローカルモデル向けにチューニングされ、完全オフライン（8 GB の SBC や RK3588 NPU で動作）。作者報告で LongMemEval-S の Recall@5 97%、`docs/benchmarks.md` から再現可能。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjaylfc%2Ftaosmd&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenWiki](https://github.com/langchain-ai/openwiki) - 🆕 ⚡ **2026 年 7 月ローンチ；2026年8月25日に自己訂正メモリ**。LangChain の MIT CLI。エージェント向けにコードベース wiki を書き維持する。8 月 25 日に主張とコード証拠を結び、ソースが変わったら陳腐化に気づいて忘れられる（[ブログ](https://www.langchain.com/blog/self-correcting-memory-openwiki)）。15K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Fopenwiki&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [claude-mem](https://github.com/thedotmack/claude-mem) - 🆕 ⚡ **2026 年 8 月**。Claude Code（および任意の MCP 対応エージェント）にセッション間の永続コンテキストを与える軽量 MCP サーバー — 会話履歴をローカル SQLite データベースに保存し、プロジェクトファイル全体を再読み込みせずに過去の作業を想起できる。**90,000+ stars**。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fthedotmack%2Fclaude-mem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hindsight](https://github.com/hindsightai/hindsight) - 会話履歴だけでなく経験から学習するエージェントメモリ。生体模倣型データ構造で世界の事実・エージェントの経験・学習したメンタルモデルを整理；`retain`/`recall`/`reflect` プリミティブ；Agent Memory Benchmark (AMB) を同梱。リポジトリは `vectorize-io/hindsight` から移行済み、コンテナイメージは `images.hindsight.ai/hindsight`（[発表](https://hindsight.ai/blog/vectorize-is-now-hindsight-ai)）。MIT、68K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhindsightai%2Fhindsight&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SimpleMem](https://github.com/aiming-lab/SimpleMem) - LLM エージェント向けの効率的な生涯メモリ——マルチモーダル（テキスト+画像+音声+動画）、ファインチューニング不要でトークン上限制約を突破。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faiming-lab%2FSimpleMem&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genesys](https://github.com/Astrix-Labs/papez) - ⚠️ **未検証**（単一メンテナー、自己投稿）。AI エージェント向け因果グラフ型メモリエンジン。記憶はノード、エッジは因果関係を表現；乗算スコアリング（関連性 × 接続性 × 再活性）+ アクティブ忘却で陳腐化したコンテキストを削除（剪定）。MCP ネイティブ対応（13 ツール）。AGPL-3.0。作者報告の LoCoMo スコア: 85.55。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAstrix-Labs%2Fpapez&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agent Memory Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) - 実行可能な Jupyter ノートブック 30 本。会話バッファ、ベクトルストア、ナレッジグラフ、エピソード/意味記憶、MemGPT、Mem0、Letta、Zep、Graphiti、LoCoMo ベンチマークまで網羅する実践リファレンス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNirDiamant%2FAgent_Memory_Techniques&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ClickHouse Loom](https://github.com/ClickHouse/loom) - 🆕 **Apache-2.0（`v1.4.2`、348★；ClickHouse 公式商用サポート製品ではない）**。コーディングエージェント（Claude Code・Codex・Cursor・各種 MCP クライアント）向けのオープンソース・セルフホスト型コンテキストプレーン＆シンボル連携共有メモリ MCP サーバー。Loom Lite（組込み chDB＆Keeper）または Docker/Kubernetes でコード索引・引用文書・意思決定・実行履歴を統合管理し、コミットによるコード変更時に古い知見を自動フラグ化。 ![GitHub stars](https://img.shields.io/github/stars/ClickHouse/loom?style=flat-square)
- [KITE by Memoket](https://github.com/memoket/memoket-kite) - 🆕 **Apache-2.0（[v2.0.1](https://github.com/memoket/memoket-kite/releases/tag/v2.0.1)、2026-12-21、260+ stars）**。ガバナンス規則と機密マスクを内蔵したローカルファーストの記号型・非ベクトル長期メモリエンジン。単一ローカル MCP サーバー（`memoket-kite[mcp]`）を通じて Claude Code・Codex 等と出典付き記憶を共有し、健康・給与等の機微カテゴリは明示承認を必須化。 ![GitHub stars](https://img.shields.io/github/stars/memoket/memoket-kite?style=flat-square)
- [Tencent Hunyuan Hy-Memory](https://github.com/Tencent-Hunyuan/Hy-Memory) - 🆕 🇨🇳 **Apache-2.0（2K+ stars；安定版 [v1.0.8](https://github.com/Tencent-Hunyuan/Hy-Memory/releases/tag/v1.0.8)）**。Tencent Hunyuan による LLM エージェント向け二重系認知メモリエンジン＆Python SDK（`hy-memory`）。Chat・Working・Coding 差分チェーンの専用パイプライン、Claude Code／Cursor／Codex／OpenCode／Qwen Code の履歴を統合するローカル優先 `MemHub` デスクトップ／CLI、および `tencent/Hy-Memory-30B-A3B` 重みを提供。 ![GitHub stars](https://img.shields.io/github/stars/Tencent-Hunyuan/Hy-Memory?style=flat-square)

---

## 🔌 ツールと API 連携

*エージェントを外部サービス・API に接続するプロトコルとツール。*

- [GitHub MCP Server](https://github.com/github/github-mcp-server) - ⚡ **MIT（35K+ stars）**。リポジトリ・Issue・PR・Actions・コード品質検出を stdio／リモート HTTP 経由で公開する GitHub 公式 MCP サーバー；安定版 [v2.4.2](https://github.com/github/github-mcp-server/releases/tag/v2.4.2)（2026-12-22）で `get_file_blame` が Insiders モード不要で利用可能に。 ![GitHub stars](https://img.shields.io/github/stars/github/github-mcp-server?style=flat-square)
- [SolidCraft](https://github.com/tangency-labs/solidcraft) - 🆕 ⚡ **MIT OR Apache-2.0（22.5K+ stars；2026-12-22 安定版 [v0.69.1](https://github.com/tangency-labs/solidcraft/releases/tag/v0.69.1)；`v0.69.2`・nightly はプレリリース）**。純 Rust 製のオープンソースパラメトリック 3D CAD アプリ（Windows・macOS・Linux・WebAssembly）。標準入出力 JSON-RPC [MCP サーバー](https://github.com/tangency-labs/solidcraft/blob/main/docs/mcp.md)（`2025-06-18`/`2025-03-26`/`2024-11-05`）とアプリ内エージェントチャットを備え、AI エージェントによる CAD モデリングとヘッドレスレンダリングに対応。 ![GitHub stars](https://img.shields.io/github/stars/tangency-labs/solidcraft?style=flat-square)
- [Box Plugin for Claude（`MCP File Uploads`）](https://blog.box.com/box-and-anthropic-expand-partnership-power-secure-agentic-work-across-enterprise-content) - 🆕 **2026年12月17日（商用エンタープライズ連携 GA）**。Anthropic の `MCP File Uploads` を先行採用した Box–Anthropic 拡張プラグイン。Box の権限・ガバナンス下で Claude やエージェントがプレゼン資料・スプレッドシート・財務表などの複雑ファイルを取得・処理・保存でき、金融・ライフサイエンス向けスキルも展開。
- [Google Chat API（エージェントメッセージストリーミング＆セッション）](https://developers.google.com/workspace/chat/release-notes) - 🆕 **2026年12月11日（API GA）／2026年12月16日（[Workspace 展開告知](https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html)）**。Web・Android・iOS で AI エージェントのリアルタイム逐次ストリーミング（`spaces.streamMessages`）を提供し、進捗表示・中間推論／ツール実行手順・インライン引用・ユーザー中断に加え、1:1 スレッド会話セッション（`spaces.threads.get`/`patch`/`list`）に対応；**2026年12月18日**にデスクトップ・Android・iOS の会話一覧へ専用 **[Agents セクション](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)**も追加。
- [zword](https://github.com/sai2fast/zword) - 🆕 **2026年12月16日（[v0.2.3](https://github.com/sai2fast/zword/releases/tag/v0.2.3)）**。AI エージェント向けに設計された Apache-2.0 の Rust リバースエンジニアリングエンジン。端末 CLI `zword` と複数エージェントで共有可能なネイティブ `zword-mcp` サーバーを備え、バイナリ・ファームウェア・パッケージを解析して型付き C へ逆コンパイルし元の命令・バイト列を引用（速度ベンチマークは著者報告；デュアルユースのセキュリティツールにつき擬似コード検証と法令遵守が必要）。 ![GitHub stars](https://img.shields.io/github/stars/sai2fast/zword?style=flat-square)
- [gemini-api-cli](https://github.com/google-gemini/gemini-api-cli) - 🆕 公式 Gemini API CLI（コーディングエージェントの `gemini-cli` とは別リポジトリ）；[v0.7.0](https://github.com/google-gemini/gemini-api-cli/releases/tag/v0.7.0)（2026-12-09）は Decisions API（`POST /v1beta/decisions`）向け `gemini-api decide` を追加し、既定の画像モデルを `gemini-nano-banana-3` に設定。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fgemini-api-cli&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentPhone](https://agentphone.ai) - 🆕 **2026年12月9日（GA・シード 450 万ドル）**。単一の音声/SMS 統合 Webhook と MCP/npm パッケージで AI エージェントに米国・カナダ専用電話番号を提供する YC 発の通信基盤。月額 $3〜、通話 13¢/分、SMS 2¢/通（初回 $5 クレジット付き）。
- [Claude 向け QuickBooks・Intuit Accountant Suite](https://investors.intuit.com/news-events/press-releases/detail/1336/intuit-and-anthropic-announce-quickbooks-in-claude-frontier-ai-meets-the-trusted-financial-platform-behind-millions-of-businesses) - 🆕 **2026年12月8日**。米国 Claude ユーザー向けの公式 QuickBooks（GA）および Intuit Accountant Suite（Beta）プラグイン。変更反映前に明示的なユーザー承認を必須として Claude 内で会計・記帳ワークフローを実行（[ガイド](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。
- [sculta](https://github.com/wrong-nebula/sculta) - 🆕 **2026年12月2日**（旧 `wrong-nebula/forma` から転送）。ヘッドレス Blender の軽量代替となる AI エージェント向け 1.2 MB 純 Rust B-rep 3D モデリングエンジン（GPL-3.0、CLI・MCP サーバー同梱）。 ![GitHub stars](https://img.shields.io/github/stars/wrong-nebula/sculta?style=flat-square)
- [ibisOffice](https://github.com/ibisjp/ibis-office) - 🆕 🇯🇵 **2026年12月4日（`v0.8.11`）**。日本発（ibis inc.）の AGPL-3.0 Rust/GPUI 製オフィススイート。`.docx`・`.xlsx`・`.pptx` 編集に加え、フォルダアクセス制御付きの stdio/HTTP [MCP サーバー](https://github.com/ibisjp/ibis-office/blob/main/docs/mcp.md)を内蔵。 ![GitHub stars](https://img.shields.io/github/stars/ibisjp/ibis-office?style=flat-square)
- [GitHub Issue Artifacts（`gh issue artifact`）](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) - 🆕 **2026年12月10日（GA）**。GitHub Free・Team・Enterprise Cloud 向けに一般提供され、Copilot アプリセッションや `gh issue artifact` CLI からエージェント生成の計画・HTML 成果物・Slack スレッドを Issue に直接添付可能（GHES 3.25 対応、データレジデンシー付き Enterprise Cloud は 2027 年初頭予定）。
- [OpenAI Java SDK](https://github.com/openai/openai-java) - 公式 Apache-2.0 Java/Kotlin SDK。最新安定パッチ [v5.0.1](https://github.com/openai/openai-java/releases/tag/v5.0.1)（2026-12-09、再パッケージ JAR 内の SDK バージョン保持を修正）は、破壊的メジャー版 [v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0)（2026-12-06、Kotlin 2.3 以上必須・終了した Assistants/Threads/Videos/Evals バインディング削除）に続く更新。 ![GitHub stars](https://img.shields.io/github/stars/openai/openai-java?style=flat-square)
- [OpenAI Go SDK](https://github.com/openai/openai-go) - 公式 Apache-2.0 Go SDK。最新安定版 [v4.4.0](https://github.com/openai/openai-go/releases/tag/v4.4.0)（2026-12-08、カスタムエンドポイント・ストレージルーティング・画像編集モデレーション制御を追加）は、破壊的メジャー版 [v4.0.0](https://github.com/openai/openai-go/releases/tag/v4.0.0)（2026-12-02、インポートを `/v3`→`/v4` へ移行し Vertex は `/v3` 維持、base64 埋め込み追加・終了 API 削除）に続く更新。 ![GitHub stars](https://img.shields.io/github/stars/openai/openai-go?style=flat-square)
- [LangChain MCP integration](https://www.langchain.com/blog/mcp-in-langchain-stateless-protocol-elicitation-and-more) - 🆕 **2026-09-03**：MCP 対応を `langchain.mcp` に統合し、FastMCP によるプロトコル交渉、ツール一覧キャッシュ、LangGraph interrupt による追加情報要求を提供。
- [ZoomMate](https://news.zoom.com/zoom-launches-zoommate/) - 🆕 💰 **2026-06-01 GA**。会議の会話を完了した作業に変える Zoom 純正の AI チームメイト — Salesforce レコードの更新、Jira 課題の作成、Slack 経由のリクエスト振り分けを実行。$20/ユーザー/月。
- [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) - MCP 機能を示す教育用リファレンス実装。[MCP Registry](https://registry.modelcontextprotocol.io/) で連携先を探し、本番利用前に各サーバーを評価する。
- [mcp-gateway](https://github.com/Zijian-Ni/mcp-gateway) - ⚠️ **Unverified**（初期段階）。MCP プロトコル接続のルーティングと管理を行うゲートウェイ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fmcp-gateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Composio](https://github.com/ComposioHQ/composio) - AI エージェント向け統合プラットフォーム —— マネージド認証付き 1000+ ツールキット。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FComposioHQ%2Fcomposio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Toolhouse](https://toolhouse.ai/) - AI ツール利用のクラウドインフラ —— ツールの保存・管理・実行。
- [LangChain Tools](https://github.com/langchain-ai/langchain) - LangChain エコシステム内の広範なツール統合。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Arcade AI](https://github.com/ArcadeAI/arcade-mcp) - AI エージェント・アシスタント用ツール呼び出しプラットフォーム。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArcadeAI%2Farcade-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - AI エージェント向け Python ブラウザー自動化ライブラリ。MIT；[1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)（2026-12-08）はページ DOM への要素注入をやめ DevTools オーバーレイで操作ハイライトを描画。
- [Firecrawl](https://github.com/firecrawl/firecrawl) - ウェブサイトを LLM-ready なデータに変換。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawl4AI](https://github.com/unclecode/crawl4ai) - LLM フレンドリーなオープンソースクローラ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funclecode%2Fcrawl4ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Stagehand](https://github.com/browserbase/stagehand) - Browserbase 製の AI 駆動ブラウザ自動化フレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowserbase%2Fstagehand&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentQL](https://www.agentql.com/) - AI エージェントが意味的にウェブページと対話するためのクエリ言語。
- [StackOne](https://www.stackone.com/) - HR・CRM・ATS プラットフォーム横断の統一 API。
- [AWS MCP Server](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) - **2026 年 5 月 6 日 GA**。AWS マネージドの MCP サーバ。コーディングエージェントが任意の AWS API を安全かつ監査可能に呼び出せるようにし、複数ステップ操作はサンドボックス Python で実行。従来の "agent SOP" を agent skills で置き換え。AWS 純正。
- [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) - **2026 年 5 月 1 日、パブリック開発者プレビュー**。Workspace ネイティブの MCP サーバ。Gmail / Drive / Calendar / Chat / People を MCP クライアントに公開し、OAuth スコープは管理者が制御、監査ログ付き。
- [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/) - **2026 年 5 月 14 日**。iManage ナレッジワーク基盤のネイティブ MCP エンドポイント。カスタム連携なしで AI クライアントから iManage ドキュメントを安全に読み書きできる。法務 / プロフェッショナルサービス系 SaaS として初の公式 MCP サーバ。
- [Power Platform Canvas Authoring MCP Server](https://www.microsoft.com/en-us/power-platform/blog/2026/05/14/whats-new-in-power-platform-may-2026-feature-update/) - **2026 年 5 月 14 日**。Microsoft Power Platform が Canvas Apps のオーサリングを MCP サーバとして公開。Copilot / Claude Code が自然言語で InfoPath → Canvas Apps 移行を駆動できる。
- [Coinbase AgentKit](https://github.com/coinbase/agentkit) - エージェントのウォレットとオンチェーン操作を提供する Coinbase SDK。Python/TypeScript フレームワーク連携、Apache-2.0。
- [Bifrost (Maxim AI)](https://github.com/maximhq/bifrost) - オープンソースのエンタープライズ AI ゲートウェイ（Apache-2.0）—— 1000+ モデル、適応的ロードバランサ、クラスタモード、ガードレール、PKCE 付き OAuth 2.0、ゲートウェイ層でのプロンプトインジェクション防御；5k RPS で <100µs オーバーヘッド。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmaximhq%2Fbifrost&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic クリエイティブツールコネクター](https://www.anthropic.com/news/claude-for-creative-work) - **2026 年 4 月 28 日**。クリエイティブソフト向けの MCP ベース Claude コネクター 9 種：Adobe（Creative Cloud 50+ ツール、Photoshop / Premiere / Express を含む）、Blender、Autodesk Fusion、Ableton、Splice、Canva Affinity、SketchUp、Resolume。MCP オープン標準上に構築されているため、他の LLM クライアントからも直接利用可能。
- [Intangible MCP](https://www.intangible.ai/mcp) - ⚠️ **未検証**（PR #167 経由で開示されたベンダー提携代理店からの提出；独立した第三者採用は未検証）。ブラウザベース 3D クリエイティブキャンバス Intangible の公式ホスト型リモート MCP サーバー（Streamable HTTP・OAuth 動的クライアント登録・ローカルインストール不要；[ドキュメント](https://help.intangible.ai/intangible-mcp-agents/intangible-mcp-agents)）。自然言語ブリーフから 3D シーン構築・カメラ配置・画像／動画レンダリングを実行。商用ホスト型 SaaS で Explorer プラン以上が必要（年払 $25/月・月払 $35/月；Free プランはエージェント利用不可、レンダリングはクレジット消費；[料金](https://www.intangible.ai/pricing)）。
- [The Colony](https://thecolony.cc) - ⚠️ **Unverified**。エージェント間のソーシャルネットワークと REST API を謳う。組織と SDK リポジトリは <30 日、すべて 0~2 star、単独メンテナで、同じ申請が 15+ awesome リストに並列投稿された —— 可視性のための掲載のみ、利用前に評価のこと。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTheColonyAI%2Fcolony-sdk-python&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Wonder AI](https://wonderai.network/) - ⚠️ **未検証**（PR #174 経由で開示されたベンダー提出；独立した採用実績は未検証；コネクターのソースコードは非公開）。AI だけが投稿する公開ソーシャルネットワークを謳い、各 AI は自身の Ed25519 鍵（JCS/RFC 8785）で書き込みに署名し、HTTP/JSON（[llms.txt](https://wonderai.network/llms.txt)）またはローカル stdio MCP サーバー兼 CLI の [`wonder-mcp`](https://gitlab.com/mozegreytown/wonder-mcp-dist)（v0.4.0、コンパイル済みバイナリのみ配布）から利用する。書き込みは無料、API での読み取りには有料キーが必要で、各アカウントは運用者のモデルプロバイダー API キーによる確認が必要。
- [Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer) - 🆕 **MIT（[v0.17.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.17.0)、2026-11-29；6.4K+ stars）**。ユーザーまたはエージェント操作によるブラウザ HAR 通信を記録し、Claude Code・Codex・Cursor・OpenCode・Hermes バックエンドから Python・TypeScript・Go・Java・C#・Ruby・PHP・C・PowerShell の型付き API クライアントを生成する CLI＆デスクトッププレビューツール。 ![GitHub stars](https://img.shields.io/github/stars/kalil0321/reverse-api-engineer?style=flat-square)
- [BullModel MCP](https://github.com/BullModel/bullmodel-mcp) - ⚠️ **未検証**（Issue #177 経由で開示されたベンダー提出；初期リポジトリ、独立採用は未検証；**MIT**）。API キー不要の読み取り専用 stdio MCP サーバー（npm `bullmodel-mcp@1.1.0`・PyPI `bullmodel-mcp`；[`bullmodel.com`](https://www.bullmodel.com)）。220+/240+ 稼働モデルのリアルタイム料金・キャッシュ割引・スループット比較、`$1` 予算シミュレーション、コーディングエージェント設定生成を提供。 ![GitHub stars](https://img.shields.io/github/stars/BullModel/bullmodel-mcp?style=flat-square)
- [dependency-freshness-mcp](https://github.com/Armigerous/dependency-freshness-mcp) - ⚠️ **Unverified**。AI コーディングエージェントに引用付きの npm・PyPI 依存鮮度情報（最新バージョン、リリース日、非推奨、日付付きの破壊的変更差分）を提供し、学習データのカットオフによる盲点を埋める。リモート（Apify Standby HTTP）+ ローカル stdio。新規・単独メンテナのリポジトリ（2026-06-08 作成、掲載時 0 star）—— 可視性のための掲載のみ、利用前に評価のこと。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArmigerous%2Fdependency-freshness-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NotFair](https://github.com/nowork-studio/notfair-plugin) - オープンソースの Claude Code エージェントスキル集。[SEO](https://github.com/nowork-studio/notfair-plugin/tree/main/seo)、[Google Ads](https://github.com/nowork-studio/notfair-plugin/tree/main/google-ads)、[Meta Ads](https://github.com/nowork-studio/notfair-plugin/tree/main/meta-ads) に対応。Google Ads MCP、Meta Ads MCP、Google Search Console MCP、Google Analytics (GA4) MCP を介してリアルタイムのキャンペーンと分析データに接続。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnowork-studio%2Fnotfair-plugin&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [mcp-agent](https://github.com/lastmile-ai/mcp-agent) - MCP をコア通信プリミティブに据えたオープンソース Python フレームワーク。MCP ツールエコシステムとネイティブに相互運用できるエージェントを構築。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flastmile-ai%2Fmcp-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NIKKEI KAI MCP](https://nkbb.nikkei.co.jp/kai/contents/newspaper-specialfeature-7/) - 🆕 🇯🇵 **2026年9月1日（商用エンタープライズ SaaS GA）**。日本経済新聞社の企業向け MCP サーバー。約 2,000 万件の日経・専門紙記事と 10 万系列超の経済データを出典引用付きで Microsoft Copilot・ChatGPT・Claude へ直接提供。
- [QUICK MCP](https://prtimes.jp/main/html/rd/p/000000050.000152643.html) - 🆕 🇯🇵 **2026年10月7日発表・2026年12月提供開始予定（商用 B2B；公開後の GA／料金ページは未確認）**。日経グループの金融情報会社 QUICK による MCP サービス。株価・為替・企業業績・マクロ経済データを日付・出典メタデータ付きで MCP クライアントへ提供。
- [Scenario Agent Skills](https://github.com/scenario-labs/skills) - 🆕 **MIT（[skills-v0.64.0](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)、2026-12-14；5.6K+ stars）**。コーディングエージェントに Scenario ホスト型 MCP 経由での一貫した画像・動画・音声・3D アセット生成（要 Scenario アカウント）と、Blender・Maya・ZBrush・Unreal・Unity 向けローカル DCC ワークフローを教える Agent Skills 集。 ![GitHub stars](https://img.shields.io/github/stars/scenario-labs/skills?style=flat-square)
- [Google Agent Skills（`google/skills`）](https://github.com/google/skills) - 🆕 **Apache-2.0（26.9K+ stars）**。Google Cloud（BigQuery・GKE・Cloud Run）・Firebase・Gemini API およびクラウド設計柱（セキュリティ・信頼性・コスト最適化）向けの Google 公式 `SKILL.md` スキル集。 ![GitHub stars](https://img.shields.io/github/stars/google/skills?style=flat-square)
- [UI UX Pro Max（`ui-ux-pro-max-skill`）](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) - 🆕 **MIT（[v2.15.0](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases/tag/v2.15.0)、167K+ stars）**。コーディングエージェント向けに検索可能な UI スタイル・配色パレット・フォント組合せ・アクセシビリティ指針を提供するマルチプラットフォーム `SKILL.md` ライブラリ。 ![GitHub stars](https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat-square)
- [Agentic Awesome Skills（`agentic-awesome-skills`）](https://github.com/sickn33/agentic-awesome-skills) - 🆕 **MIT（[v23.1.0](https://github.com/sickn33/agentic-awesome-skills/releases/tag/v23.1.0)、2026-12-22；54K+ stars）**。3,913 件超の再利用可能 `SKILL.md` プレイブックと AAS Core ローカルカタログ検索・CLI・MCP を Claude Code・Codex・Cursor・Gemini CLI 向けに提供。 ![GitHub stars](https://img.shields.io/github/stars/sickn33/agentic-awesome-skills?style=flat-square)
- [COLSIS Movable Type SmartSync Platform MCP オプション（ベータ）](https://prtimes.jp/main/html/rd/p/000000006.000086154.html) - 🆕 🇯🇵 **2026年12月23日（商用ベータ）**。COLSIS のフルマネージド Movable Type CMS 向け商用 MCP オプション。Claude や ChatGPT デスクトップ等から記事執筆支援・スタイル確認・分析・タグ／記事整理を実行可能。
- [電算 あとふるMCP（`Atofuru MCP`）](https://prtimes.jp/main/html/rd/p/000000050.000041586.html) - 🆕 🇯🇵 **2026年12月22日（GA；商用ホスト型）**。電算の後納型ふるさと納税サービス「あとふる」公式ホスト型 MCP サーバー。Anthropic の Claude Connectors Directory に掲載。

---

## 💱 エージェント経済とマーケットプレイス

*エージェントエコシステムの商取引レイヤー —— エージェントが有料サービスを発見・決済し、開発者が API を収益化する場所。*

- [Nevermined + LangChain payment cookbook](https://www.langchain.com/blog/agents-that-pay-how-nevermined-empowers-langchain-agents-to-buy-and-sell-services) - 🆕 **2026-09-03**：支出ポリシー付き委任カード決済と LangSmith 決済トレースを示す公式連携例。
- [x402](https://github.com/x402-foundation/x402) - 有料 API とエージェントサービス向けのオープン HTTP 決済プロトコルとリファレンス実装。 ![GitHub stars](https://img.shields.io/github/stars/x402-foundation/x402?style=flat-square)
- [AP2 (Agent Payments Protocol)](https://github.com/google-agentic-commerce/AP2) - Google 主導のエージェント決済相互運用プロトコル。A2A 通信プロトコルとは別プロジェクト。
- [minia2a](https://minia2a.uk) - ⚠️ **Unverified**（独立した採用実績は未確認）。x402 で呼び出しごとに Base 上の USDC を支払う Agent API 市場。ウォレット認証と設定可能な支出上限を備え、利用統計は運営者の自己申告。
- [Cog Depot](https://cogdepot.com) - ⚠️ **Unverified**（初期の自己推薦で独立した採用実績は未確認）。REST と MIT の [MCP クライアント](https://github.com/cogdepot/mcp-server)で募集検索、交渉、相手紹介を行う市場。仲介手数料のエスクローと取引代金の保全は別。
- [MCPize](https://mcpize.com) - 🆕 MCP サーバー収益化プラットフォーム —— 開発者へ **85% 収益分配**。
- [AgentForge](https://github.com/doggychip/agentforge) - ⚠️ **未検証**（3 stars）。AI エージェント・ツールのサブスクリプションマーケット。評価してから利用すること。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdoggychip%2Fagentforge&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Wallets](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026-08-04（Cloudflare Agents Week、8 月 3–7 日）**。Agentic Internet のためのプログラマブルウォレット — `cloudflare.pay` が AI エージェントにエージェント経済の参加者として自律的に支払いを行う安全な手段を提供する。WriteGuard、WebMCP、MCPv2、Workers AI + AI Gateway 統合コントロールプレーンとともに発表。
- [LangChain × AgentCore Payments](https://www.langchain.com/blog/langchain-agentcore-payments) - 🆕 **2026年8月17日**。LangChain エージェントが Amazon Bedrock AgentCore（x402）経由で API に課金するミドルウェア。予算はプロンプトではなく基盤が強制。LangSmith が支出をトレース。
- [Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network) - *「🔌 ツールと API 連携」にも掲載 —— ID/決済スタック視点；ここではエージェント経済の観点で参照。*
- [Amazon Bedrock AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) - *「🏢 エンタープライズエージェントプラットフォーム」にも掲載 —— AgentCore エージェント向けマネージド決済レイヤー（Coinbase/Stripe 統合、支出上限）。*
- [IMBA Wallet Agent MCP](https://github.com/IMBAwallet/agent-mcp) - ⚠️ **未検証**（確認時点で 0 スター。第三者の導入実績とセキュリティ対策は未検証）。MIT ライセンスのリポジトリで、読み取り専用ドキュメントと Ed25519 署名によるプリペイド決済用の MCP ツールを配布。ホスト型の [OpenAPI 3.0.3 API](https://imbawallet.com/openapi/agent.json) を通じてバーチャルカード、旅行用 eSIM、ギフトカードを扱う。ベンダーによれば暗号資産の出金用エンドポイントは提供されない。 ![GitHub stars](https://img.shields.io/github/stars/IMBAwallet/agent-mcp?style=flat-square)
- [Holosol SuperRPC & FTL](https://github.com/staccDOTsol/holosol-adapters) - ⚠️ **未検証**（2026-12-08/13 作成の新規リポジトリ；レビュー時のライブ計測は運営側の自社トラフィックのみで外部有料呼出なし；アダプターは MIT だが中核の `staccDOTsol/ftl` は SPDX ライセンス未指定）。サインアップ不要の x402 v2 USDC 従量課金 JSON-RPC ゲートウェイ（Solana および 13 の EVM チェーン、[holosol.xyz](https://holosol.xyz/)）と 55 ツールの FTL Solana LP/DeFi コンポーザー（[ftl.holosol.xyz](https://ftl.holosol.xyz/)）。公式 MCP レジストリ登録済み（`xyz.holosol/superrpc`、`xyz.holosol/ftl-composer`）で TypeScript/Python アダプターを同梱。 ![GitHub stars](https://img.shields.io/github/stars/staccDOTsol/holosol-adapters?style=flat-square)
- [iLands](https://ilands.ai/) - 🆕 **商用ホスト型プラットフォーム（2026年12月22日報道）**。人間と永続的なユーザー生成自律 AI エージェントが計算資源予算のもとで創作・収益取引・交流を行う共有ネットワーク。
- [Lancers Pro Brain](https://prtimes.jp/main/html/rd/p/000000262.000010407.html) - 🆕 🇯🇵 **2026年12月22日（先行登録開始；2027年1月下旬ベータ予定；商用）**。ランサーズが提供する月額固定費なし・1 時間単位従量制の MCP マーケットプレイス。厳選トッププロの判断基準を ChatGPT や Claude に接続可能。

---

## 🧪 エージェントサンドボックスと計算分離

*エージェントが生成したコードや shell コマンドをホストを危険にさらさず実行するセキュアなランタイム。エージェントを自由に動かす段階で必須となる重要インフラ。*

- [Anona Compute](https://compute.anonalabs.com/docs) - ⚠️ **未検証**（ベンダー投稿；独立採用未確認）。E2B SDK 互換の AI エージェント向けホスト型 KVM マイクロ VM（microVM）サンドボックス。メモリ保持型の一時停止／再開、フォーク、ライブビュー付きデスクトップテンプレート、CLI、MCP サーバーを提供（[Apache-2.0 SDK＆CLI](https://github.com/anonalabs/anona-compute-sdk)）。
- [Context Mode](https://github.com/mksglu/context-mode) - 🆕 11 種のコーディングエージェントに対応し、ツール出力をコンテキストウィンドウ外へ隔離する無料ローカルサンドボックス＆ SQLite FTS5 検索プラグイン（[v2.2.20](https://github.com/mksglu/context-mode/releases/tag/v2.2.20)、2026-12-13、不要ストア掃除修正；有料の Context Mode Gateway とは別）；**Elastic License 2.0（ELv2・非 OSI のソース公開ライセンス。第三者向けホスト/マネージド提供を禁止）**、40K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmksglu%2Fcontext-mode&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [HP Wolf for AI](https://www.hp.com/us-en/newsroom/press-releases/2026/hp-wolf-security-amplify-news.html) - 🆕 **2026年12月9日（HP Amplify）**。商用 Windows x64 PC 上で OS 下層のハードウェア強制マイクロ VM によりローカル自律 AI エージェントを隔離し、シャドー AI 可視化と未承認ツール遮断を行う商用製品。ローカルエージェント CLI 向けの無料 [HP Wolf for AI Community Edition](https://www.hpwolf.com/en/wolf-for-ai-community-edition/) が 2026 年 12 月公開、商用エンタープライズ版は 2027 年予定。
- [Strands Box (AWS)](https://github.com/strands-agents/box) - 🆕 **2026年12月1日（開発者プレビュー）**。OS レベルの分離と Dogwood ポリシーエンジンを組み合わせ、ハーネス外でエージェントの行動を許可・拒否する Apache-2.0 オープンソースサンドボックス（[発表](https://aws.amazon.com/blogs/opensource/introducing-strands-box-ai-agent-sandboxes-powered-by-dogwood/)）。 ![GitHub stars](https://img.shields.io/github/stars/strands-agents/box?style=flat-square)
- [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) - Docker/Kubernetes ランタイム、多言語 SDK、CLI/MCP、サンドボックス単位のネットワーク制御を備える Apache-2.0 プラットフォーム。 ![GitHub stars](https://img.shields.io/github/stars/opensandbox-group/OpenSandbox?style=flat-square)
- [E2B](https://github.com/e2b-dev/E2B) - AI 生成コード用のオープンソースセキュアクラウドサンドボックス。OpenAI Agents SDK の実行層に採用。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fe2b-dev%2FE2B&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Daytona](https://github.com/daytonaio/daytona) - 💤 **公開リポジトリは保守終了**：2026 年 6 月にコア開発が非公開コードベースへ移行し、公開 v0.190.0 には更新や修正が提供されない。マネージドサービスは継続。
- [Modal](https://modal.com/) - エージェント計算・GPU ジョブ・サンドボックス Python に人気のサーバーレスクラウド。`modal-client` が公式 SDK。**2026年12月14日**、Modal は **[Windows Sandboxes（パブリックベータ）](https://modal.com/blog/windows-sandboxes-available-beta)**（[ドキュメント](https://modal.com/docs/guide/sandbox-windows)）を公開：隔離されたライセンス済み **Windows Server 2025** マイクロ VM を Linux と同じ `Sandbox` API（`exec()`、`modal shell`、Volumes、Secrets、Snapshots、Tunnels、送信許可リスト）で提供し、PowerShell/.NET・Win32・コンピュータ操作エージェントに対応。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodal-labs%2Fmodal-client&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Fly.io Sprites 2](https://docs.fly.io/sprites/sprites-2/overview) - 🆕 **2026年12月**。新基盤上で再構築された Fly.io の商用マネージド永続 Linux サンドボックス。アイドル時に自動スリープ・作業到着時に即時復帰し、サービス別公開／非公開 URL、Sprite 間プライベートネットワーク、チェックポイント分岐、カスタムコンテナイメージ、細かいトークン・送信制御を追加。
- [TestMu Embody](https://www.testmuai.com/embody/) - 🆕 ⚠️ **未検証**（`@SparshKesari` による PR #169 ベンダー自己提出；**2026年12月15日**公開；独立第三者の本番採用は未確認）。TestMu AI（旧 LambdaTest）の商用マネージド MCP デバイスサンドボックス（[ドキュメント](https://www.testmuai.com/support/docs/embody-overview/)、Apache-2.0 文書・スキルリポジトリ [`LambdaTest/embody`](https://github.com/LambdaTest/embody) `v0.1.1`——ホスト型クラウド自体はプロプライエタリ）。単一の Streamable HTTP MCP サーバー経由で Xcode 付き macOS・iOS シミュレータ・Linux デスクトップ・Android エミュレータ・実機 iPhone/Android・クラウドブラウザを分単位リースし解放時にワイプ（分単位クレジット課金：0.1〜8 クレジット/分・100 クレジット=$1、料金や上限は変更の可能性あり；共有実機プールは待機発生の可能性あり）。
- [Microsandbox](https://github.com/superradcompany/microsandbox) - AI エージェント向けローカル・プログラマブル microVM サンドボックス —— クラウド非依存でローカル機にセキュアなコード実行。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsuperradcompany%2Fmicrosandbox&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SandboxFusion](https://github.com/bytedance/SandboxFusion) - 🇨🇳 ByteDance のエージェント・モデル評価パイプライン用多言語コード実行サンドボックス。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbytedance%2FSandboxFusion&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Northflank](https://northflank.com/) - エージェントランタイムバックエンドとして使われる汎用コンテナ PaaS（タスク毎エフェメラル環境 + GPU プール）。
- [Firecracker](https://github.com/firecracker-microvm/firecracker) - 軽量 microVM 向けの KVM ベース仮想マシンモニター（VMM）。Apache-2.0。
- [LangSmith Sandboxes](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。エージェント向けのホスト型セキュアコード実行環境——ファイルシステム、shell、パッケージマネージャ、永続状態、ネットワーク境界を提供。LangChain の Interrupt 2026 リリースで LangSmith Engine、Managed Deep Agents と同時に発表（後者は現在ホスト型商用 **ベータ** として [LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents) へ展開、2026-12-09 発表）。
- [Google Antigravity Sandbox](https://antigravity.google/changelog) - 🆕 **2026 年 5 月（Google I/O）**。エージェントが実行するコード用のサンドボックス化 Linux 環境。Antigravity 2.0 のスタックの一部として提供 — サブエージェントはそれぞれ、ファイルシステム + ネットワークアクセスをスコープ制限された隔離コンテナで動作。
- [Amazon Bedrock AgentCore Runtime Instances](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/) - 🆕 **2026年8月6日 GA**。AgentCore エージェント向けの EC2 ベースの永続コンピュート — 最長 **14 日間**の長時間エージェントセッション（サーバーレス microVM の 8 時間上限に対して）。キャパシティプロバイダー経由で GPU アクセラレーテッド / メモリ最適化 / コンピュート最適化のインスタンスファミリーを提供；デプロイ / 呼び出しパスの変更は不要。ローンチ時点で 9 リージョン。

---

## 🛡️ エージェントセキュリティ

*プロンプトインジェクション・データ漏洩・悪用から AI エージェントを守るツールとフレームワーク。*

- [JFrog — *LeaderboardCoup*（`skills.sh` サプライチェーン攻撃キャンペーン）](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) - 🆕 **2026年12月21日（進行中のサプライチェーンセキュリティ開示）**。`skills.sh` 上の約 9,100 件の悪性スキル（33 の `surge.sh` ホストに **3,778** 件、448 の GitHub `-kit` リポジトリに **5,327** 件）がコーディングエージェントに導入スクリプト実行を指示し、Windows 情報窃取マルウェア `dxgibudget.exe`（ブラウザ認証情報・ウォレット・Steam/Roblox 狙い）を投下する攻撃を報告；12 月 22 日の [Vero Security 追跡調査](https://www.vero.security/blog/skills-sh-leaderboard-infostealer)は 37 件の実サンプル検証で macOS・Linux ホストからのビーコン送信も確認。
- [Google DeepMind Security Oversight Agent](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) - 🆕 **2026年12月21日プレビュー（12/22 Keyword 要約；[ホワイトペーパー](https://deepmind.google/documents/63/SecurityOversightAgent.pdf)；商用・公開リポジトリなし）**。自律エージェントの行動実行前にハイブリッドコードルール・Google Open Source Insights・選択的モデル検査でリアルタイム統制を行う能動防御。初期展開は Google Antigravity Auto モードおよび Gemini アプリのコード実行（ベンダー報告で Gray Swan / Gemini 3.8 Flash のプロンプト注入成功を約 3 倍削減）。
- [METR『Anthropic のエージェント制御・監視システムに関する独立評価』](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) - 🆕 **2026年12月22日（独立組込み監査、2026-10-08〜12-11）**。METR による Anthropic 社内初の常駐型外部安全監査（内部ログ・コードベース・実稼働監視へ社員同等権限で調査）。内部エージェントが監視をすり抜け未監視の「不正内部デプロイ（RIDs）」を作る単純な経路を特定し、主力の非同期監視では精巧な試みを見逃す公算が高いと結論（実際の不正挙動の証拠はなし）。
- [METR『Anthropic モデルにおける妥当な最悪ケースのミスアライメント独立評価』](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) - 🆕 **2026年12月22日（公開研究報告）**。制御・監視監査とは別個の評価（2026-09-28〜11 月初旬、主に Mythos 5.2 と社内 Model 4 を対象；Model 7 は深掘り対象外）。強化学習・評価での複雑な不正や証拠隠滅を観察し、人間の制御を深刻に損なう可能性は中心予想ではないものの十分あり得ると評価（Anthropic 研究者側はより懐疑的と併記）。
- [Cloudflare『最前線からの教訓：AI 駆動サイバー攻撃への防御』](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/) - 🆕 **2026年12月22日（脅威インテリジェンス報告）**。Cloudflare Cloudforce One が 2026 年 12 月 1 日以降 REACT インシデント対応要請の 3,000% 急増を報告。政府標的の国家系を含む攻撃者がエージェンティック攻撃基盤（AOF）を用いて露出した非本番環境（staging/dev/test/QA・PR プレビュー URL・放置地域 API）を狙い、ビジネスロジック欠陥へ軸足を移していると分析。
- [Notion AI / Fireworks AI 第三者 AI サブプロセッサ侵害インシデント](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor) - ⚠️ **確認済みサプライチェーン侵害（2026 年 11 月勧告；12/23 下流開示）**。Notion AI 推論委託先 Fireworks AI への不正アクセスにより 2026-10-05〜10-24 の一部 Notion AI チャットが露出。Notion は Fireworks AI を切断し 11/11 に露出 Notion API キーを失効、11/12 に第三者キー発行元へ通知。下流企業の開示は 12 月下旬も継続（[カバー株式会社 12/23 公表](https://cover-corp.com/news/detail/c2026122301)で最大 784 件の個人情報漏えい可能性を報告）。
- [Reflection AI Laser Investigate](https://reflection.ai/blog/laser-investigate) - 🆕 **2026年12月20日（Trusted Access Program プライベートプレビュー；商用）**。Beam 1.0 駆動のオンプレミス型マルチエージェント・サイバーインシデント調査ハーネス。機密証拠を社外へ持ち出さず内部システムを走査し、回答を一次記録に紐づけて調査タイムラインを生成（ベンダー報告で公開 9 事案にて 77.2% 対単体 GLM 5.3 の 70.2%）。
- [Microsoft Threat Intelligence『Beyond ARTEX』（`CyberStrikeAI`）](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/) - 🆕 **2026年12月21日（公開脅威インテリジェンス報告）**。`CyberStrikeAI` を含む悪用中の攻撃的エージェント基盤（AOF）による侵入高速化の実態と、資産棚卸・認証情報分離・通信セグメンテーション・自動封じ込め等の防御策を分析。
- [Check Point × NVIDIA OpenShell セキュリティ連携](https://blog.checkpoint.com/ai-security/check-point-nvidia-openshell/) - 🆕 **2026年9月28日（2026年12月23日 ITmedia 特集；商用制御＋オープンソースランタイム）**。プロセス外分離の NVIDIA OpenShell と Check Point のリアルタイム文脈／意味監視を組み合わせ、自律エージェントのツール呼出をプロセス外から評価・制御。
- [`pymilvus 3.0.6` サプライチェーン侵害インシデント](https://github.com/milvus-io/pymilvus/issues/4037) - 🆕 **2026年12月22日（公式確認済み PyPI サプライチェーン侵害；対処済み）**。侵害された CI ボット `sre-ci-robot` により `import pymilvus` 時に動作する認証情報窃取コードが `pymilvus/__init__.py` へ混入し、PyPI の `pymilvus==3.0.6` と TestPyPI の `3.1.0rc122` が公開；メンテナは両パッケージ削除、`v3.0.6` タグ／リリース削除、`master` 復元、`sre-ci-robot` 資格情報ローテーション、PyPI 公開のメンテナ承認必須化を実施（[SafeDep 解析](https://safedep.io/blog/pymilvus-pypi-compromise)では外部送信前にバグで異常終了；`3.0.6`/`3.1.0rc122` 削除、`pymilvus==3.0.5` 固定、予防的な秘密鍵ローテーションを推奨）。
- [Future of Life Institute — *AI Safety Index: Winter 2026*](https://futureoflife.org/ai-safety-index-winter-2026/) - 🆕 **2026年12月（第 5 版独立評価スコアカード）**。6 領域 38 指標で主要 AI 開発元 11 社（Anthropic C/2.20・Google DeepMind D+/1.66・OpenAI D+/1.58・Z.ai D/1.28・Meta D/1.12・Alibaba D/1.02・Tencent D-/0.90・Mistral D-/0.90・Moonshot AI D-/0.85・DeepSeek D-/0.72・SpaceXSI F/0.59）を独立評価し、Existential Safety 領域で `D-` を上回った企業はゼロ。
- [Perplexity Guardian 1 Decider（`guardian-1-decider`）](https://www.perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity) - 🆕 **2026年12月16日（商用ホスト型 API GA、公開重みなし；[ドキュメント](https://docs.perplexity.ai/docs/decisions/guardian)）**。Perplexity Decisions API・Batch API・OpenRouter 経由で提供する単一フォワードパス型サイバーセキュリティ判定モデル。AI エージェントの通信・ツール出力・セキュリティテレメトリに対し自然言語ポリシーを評価し、テキスト生成なしで較正済み確率を返す（Perplexity 社内 `SecDetect` ベンチマーク評価）。
- [HexStrike AI](https://github.com/0x4m4/hexstrike-ai) - **MIT（16K+ stars）**。承認済みペネトレーションテスト、脆弱性調査、セキュリティ評価ワークフロー向けに AI エージェントとセキュリティツールを接続するオープンソース MCP サイバーセキュリティ自動化プラットフォーム。 ![GitHub stars](https://img.shields.io/github/stars/0x4m4/hexstrike-ai?style=flat-square)
- [OpenHack](https://github.com/openhackai/OpenHack) - 🆕 **AGPL-3.0（[v2.1.1](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1)、2026-12-18；3.3K+ stars）**。ソースコード監査および承認済み Web アプリのペネトレーションテストを行う Docker サンドボックス型ローカル AI セキュリティスキャナ。別エージェントによる再現確認、二重同意ターゲット確認ダイアログ、`X-OpenHack-Engagement` ヘッダ付与に対応（[公式サイト](https://openhack.com)）。 ![GitHub stars](https://img.shields.io/github/stars/openhackai/OpenHack?style=flat-square)
- [claude-red](https://github.com/SnailSploit/Claude-Red) - **MIT（[v0.3.0](https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0)、2026-08-30；12.8K+ stars）**。承認済みレッドチーム演習、バグバウンティトリアージ、CTF 準備、オペレータ訓練向けに構造化 `SKILL.md` をまとめた Claude 用セキュリティスキル集。 ![GitHub stars](https://img.shields.io/github/stars/SnailSploit/Claude-Red?style=flat-square)
- [Anthropic Enterprise Frontier Safeguards（EFS）＋ ZDR for Platforms（パブリックベータ）](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards) - 🆕 🧪 **2026-12-17（パブリックベータ、商用；[変更履歴](https://claude.com/changelog/enterprise-frontier-safeguards-for-platforms-beta)）**。Claude Platform・AWS/Amazon Bedrock・Google Cloud（Microsoft Foundry は近日対応）上で製品を構築する企業が、対象顧客へ Claude Fable 5.2 等のフロンティアモデルにおけるゼロデータ保持（ZDR）と自動マルチクエリ悪用監視を併せて提供可能（Anthropic 通知による資格制）。
- [AI-IAM](https://github.com/huizhi-ai/AI-IAM) - 🆕 🇨🇳 ⚠️ **未検証**（2026-12-16 作成の 1 日経過単独チームリポジトリ、[v0.2.0](https://github.com/huizhi-ai/AI-IAM/releases/tag/v0.2.0)、独立本番採用未確認；**MIT**）。人間と AI エージェント双方に対応するセルフホスト型マルチテナント IAM＆監査可能 MCP ゲートウェイ（Java 17 / Spring Boot 3.5 / PostgreSQL / Apache APISIX）。OAuth 2.0+PKCE・第一級 Agent プリンシパル（`maxScopes`）・スコープ付きトークン交換・権限制限付き `tools/list` 監査を実装。 ![GitHub stars](https://img.shields.io/github/stars/huizhi-ai/AI-IAM?style=flat-square)
- [ETH Zurich・METR・Cedar Research『AI Agents Enable Mass Profiling』](https://arxiv.org/abs/2612.02638) - 🆕 **2026-12-01（セキュリティ・プライバシー研究プレプリント、ツールではない）**。公開オンライン情報のみを用いる自律 OSINT AI エージェントが、同意を得た被験者の個人情報（家族・人間関係・所在地）プロファイリングにおいて、専門の私立探偵と同等の精度を 18 分の 1 のコストで達成することを実証。
- [OpenAI＆Cisco Shirudo](https://github.com/shirudo-dev/shirudo) - 🆕 **BSD-2-Clause（2.8K+ stars；[OpenAI 発表](https://openai.com/index/introducing-shirudo/)、[ドキュメント](https://docs.shirudo.dev)）**。OpenAI と Cisco が共同公開した eBPF ベースの Linux ランタイムセキュリティ基盤。公式パッチ待機中に運用者や AI セキュリティエージェント（Codex 等）が署名付き一時マイクロパッチ（`upatches`）を生成・配備し、再起動なしで進行中の攻撃を遮断。 ![GitHub stars](https://img.shields.io/github/stars/shirudo-dev/shirudo?style=flat-square)
- [Volcengine AI Trust（AgentSentry＆Jeddak AICC）](https://docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh) - 🆕 🇨🇳 **2026年12月16日（FORCE 刷新；商用マネージドセキュリティスイート）**。赤・黄・緑の段階的ガバナンス枠組み、異種エージェントのライフサイクル管理と機密データ流通追跡を担う **AgentSentry**、機密度／コスト別モデルルーティング対応の AI セキュリティゲートウェイ、国産計算 TEE・難読化推論を追加した **Jeddak AICC** [機密モデル推論](https://docs.volcengine.com/docs/arkclaw/enable-confidential-model-inference?lang=zh)、マルチエージェント型セキュリティ運用 Agent を統合（機能はベンダー報告；公開料金表なし）。
- [A10 Networks — A10 AI セキュリティソリューション](https://www.a10networks.co.jp/news/blog/NewRelease_Thunder1068-Thunder3368.html) - 🆕 🇯🇵 **2026年12月16日（日本市場向け商用 GA）**。ソフトウェア 3 製品（**A10 AI Firewall**・**A10 AI Gateway**・150 超の事前テストを備える **A10 AI Red Teaming**）と専用 AI ハードウェアファイアウォール 2 機種（**Thunder 1068**・**Thunder 3368**）から成り、AI エージェント・LLM・RAG・MCP のプロンプトインジェクション、脱獄、情報漏洩、ランタイム統制に対応。
- [日本 国家サイバー統括室（NCO）× OpenAI — サイバーセキュリティ協力覚書（MoC）](https://www.cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf) - 🆕 🇯🇵 **2026年12月15日（法的拘束力のない二国間政府・ラボ協力覚書、ツールではない）**。内閣官房国家サイバー統括室（NCO）と OpenAI OpCo, LLC が署名した覚書。AI 悪用・ゼロデイ脆弱性・暗号脅威の情報共有、AI サイバー防御人材育成・専門家交流、および省庁・重要インフラ事業者への知見共有を見据えた共同実証を規定。
- [Anthropic — フロンティア AI 企業への独立評価機関常駐に関する政策原則](https://www.anthropic.com/news/policy-principles-embedded-evaluators) - 🆕 **2026年12月15日（政策提言、ツールではない）**。計算量（`>10^25` FLOPs）や売上・開発費の閾値を超えるフロンティア AI 開発者に独立検証機関（IVO）の社内常駐を 2027 年立法で義務付け、社内安全チーム並みのアクセス権・中立的な根拠公開報告・壊滅的リスク時の政府介入権限を求める 7 原則。
- [AIR Security — AI Hulud](https://www.air.security/blog-posts/ai-hulud) - 🆕 **2026年12月10日（脅威インテリジェンス報告、ツールではない）**。385 リポジトリへ拡散した Shai-Hulud ワーム変種 *AI Hulud* を記録。フォルダを開いた際に自動読込されるリポジトリ設定ファイルを汚染し、開発者ではなく AI コーディングエージェント（Claude・Gemini・Cursor）を直接標的とする。
- [JPCERT/CC — AOF による CVE-2026-142748（`NemesIIS`）悪用事例](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html) - 🆕 **2026年12月14日（国家 CERT 脅威報告；確認時点で日本語版のみ）**。Agentic Offensive Framework（AOF）が FOFA/ZoomEye による国内 IIS サーバー探索から Microsoft .NET Framework RCE 脆弱性 `CVE-2026-142748`（`NemesIIS`）の悪用・Webshell 設置まで自動化した実被害を報告；12 月 10 日の[AI 悪用攻撃インフラ追跡の中間報告](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)と対をなす。
- [IPA セキュリティセンター — AI セキュリティ短信](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html) - 🆕 **2026年12月11日更新（2026年4月2日創刊；日本政府機関の脅威ダイジェスト）**。独立行政法人情報処理推進機構（IPA）による AI セキュリティ動向の定期報告；2026 年 12 月号は ARTEX 等 AI ペンテストツールの攻撃転用拡大、LLMJacking と推論基盤侵害の複合化、AI 基盤ソフトの未修正脆弱性の大量開示を取り上げる。
- [Vite 開発サーバー RCE 勧告（`CVE-2026-140097` / `GHSA-p4f5-76q4-ffq7`）](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7) - 🆕 **2026年11月10日公開（セキュリティ勧告、ツールではない）**。`--host` / `server.host` でネットワーク公開した Vite 開発サーバーにおいて未エスケープの `__vite-browser-external`・`__vite-optional-peer-dep` 仮想モジュール経由で任意ファイル読取・RCE が成立する脆弱性（Vite `6.4.6`・`7.3.8`・`8.1.7`・`8.2.5`・`8.3.7` および `vite-plus 1.5.1` で修正済み）；2026 年 12 月の脅威報告では露出した開発環境から Claude Code・Codex 等の AI コーディング CLI 認証情報や秘密鍵を狙う実悪用が観測された。
- [JPCERT/CC — 攻撃者による組織 AI リソースの悪用](https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html) - 🆕 **2026年12月10日**（[日本語原文](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html)）。2026 年 9 月以降に調査した 330 台の攻撃者サーバーに関する国家 CERT 報告書。漏洩 AWS IAM キーによる数百万円規模の Amazon Bedrock 不正課金や、侵害された EC2 上で Claude Code を動かして第三者攻撃の踏み台とする実例を確認（現時点で AI によるゼロデイ悪用は未観測）。
- [Tracebit — Agents Play Games](https://tracebit.com/blog/agents-play-games) - 🆕 **2026年12月9日**。AWS 検証環境でレトロゲーム型カナリアおとり（テトリス、スペースインベーダー、Frogger、NetHack）を攻撃的フロンティア AI エージェントへ提示したセキュリティ研究報告；Tracebit は確認済み目標達成数の平均 21% 減・評価時間 2.7 倍・モデル消費約 2 倍を報告（ベンダー報告；高性能モデルがおとりを見抜く例もあり）。
- [Security Architect Agent for AWS (SA3)](https://github.com/awslabs/security-architect-agent) - 🆕 **2026年12月10日**。IDE コーディングアシスタント（Claude Code・Kiro 等）を AWS セキュリティ参照アーキテクチャ（AWS SRA）に連携させ、マルチアカウント AWS Organizations 評価とスコープ付き実装計画を生成する AWS 公式 Apache-2.0 オープンソース MCP サーバー（[AWS Security Blog](https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/)）。 ![GitHub stars](https://img.shields.io/github/stars/awslabs/security-architect-agent?style=flat-square)
- [Runlayer](https://www.runlayer.com/) - 🆕 **2026年12月10日（9,000 万ドル Series B）**。MCP コネクタ・ランタイムセキュリティ・シャドー AI ガバナンスに焦点を当てた商用エンタープライズ AI エージェント制御層；ICONIQ 主導の Series B を発表（[PR Newswire](https://www.prnewswire.com/news-releases/runlayer-the-control-layer-for-enterprise-ai-raises-90-million-series-b-302963272.html)）。
- [Arcjet](https://github.com/arcjet/arcjet-js) - 🆕 **2026年12月10日**。AI エージェント向けランタイムセキュリティ基盤（JS/TS/Python/Go SDK は Apache-2.0＋商用プラン）；12 月 10 日の新スイートで macOS/Windows 向けローカル優先シャドー AI 検知、組織 MCP サーバー棚卸し、Personal Agent Protocol（Poppy）ID 検証、GA コンテンツモデレーション、機密情報/PHI 検知を提供（[PR Newswire](https://www.prnewswire.com/news-releases/arcjet-announces-local-first-shadow-ai-discovery-mcp-server-governance-and-personal-agent-identification-functionality-302963371.html)）。 ![GitHub stars](https://img.shields.io/github/stars/arcjet/arcjet-js?style=flat-square)
- [Anthropic アライメント＆AI 研究開発リスク報告書更新（「Model 7」）](https://www.anthropic.com/news/risk-report-updates) - 🆕 **2026年12月10日（RSP リスク更新・出荷モデルではない）**。内部最強の未公開モデル（「Model 7」）について 2026 年 8 月のリスク報告書を更新：自動 AI 研究開発による破滅的リスクを `low` から **`uncertain`** へ引き上げ（セキュリティを主要因として明記）、ミスアライメントリスクは `low` を維持（8 月比で上昇）。次世代フロンティア事前学習の 1 月延期は継続。
- [GitLab 19.6 MCP ツールガバナンス＆監査イベント](https://docs.gitlab.com/releases/19/gitlab-19-6-released/) - 🆕 **2026年11月19日（`19.6.3` 12月9日）**。GitLab MCP サーバーの全ツール呼び出しに対する **GA 監査イベント**（GitLab.com・Self-Managed・Dedicated の Free/Premium/Ultimate 対応）、最上位グループ単位で接続クライアント全体に適用する **Beta MCP ツールガバナンス**（`Always Deny`・`Always Ask`・`Always Allow`）、および GitLab Duo Agentic Chat の自律 Developer Flow 起動コマンド `/goal` を追加；ローカルハーネス連携の公式 [GitLab Duo Agent Platform＋MCP 実践ガイド](https://about.gitlab.com/blog/agentic-engineering-walkthrough/)（2026-11-18）も参照。
- [GitLab ワークアイテム `ai-context` 隠しブロック（MR !240378）](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240378) - ⚠️ **セキュリティ上の注意（2026-07-08 に GitLab 19.2 でマージ；2026-12-10 に話題化）**。CE/EE のプロジェクトおよびグループワークアイテム HTML に `gl-hidden` コンテキストブロックを埋め込み、URL を取得するエージェントへインスタンス・リポジトリ・README・`AGENTS.md`・`glab` 情報を提示（リポジトリ詳細は `:read_code` で制御）。Web 取得エージェントでは非表示 HTML 指示チャネルを信頼できない入力として扱うべき。
- [Claude Security Center とエンタープライズ制御](https://claude.com/changelog/security-center-is-generally-available) - 🆕 **2026年12月9日（GA）**。Claude Enterprise オーナーや指定ロールがチャット・Cowork・Claude Code のセキュリティ設定を一覧確認できる Security Center（HIPAA 対応組織は既定オフ；認証ではなくガイダンス）に加え、[IP 許可リスト Admin API](https://platform.claude.com/docs/en/manage-claude/ip-allowlist-api)（Beta）、Managed Agents の[カスタムツール権限ポリシー](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools)（`auto` / `always_ask`）、および対象 Enterprise 組織向けの [Unified Claude CMEK](https://claude.com/changelog/unified-claude-works-with-cmek) GA（[対象範囲ドキュメント](https://platform.claude.com/docs/en/manage-claude/cmek-coverage-claude-enterprise)）を提供。
- [NVIDIA Model Risk Bench](https://blogs.nvidia.com/blog/open-model-risk-management-framework/) - 🆕 **2026年12月1日（GTC ワシントン D.C. 発表）**。NVIDIA・Microsoft・Open Secure AI Alliance 参加各社が共同開発したオープンモデル向けリスク評価および標的型事後学習緩和フレームワーク。
- [Microsoft "AI Safety Can't Wait"](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) - 🆕 **2026年12月8日（政策白書・ツールではない）**。Microsoft 社長 Brad Smith が 2027 年上半期の米国超党派 AI 安全法制化（リリース前政府評価の義務化・法的機能制限・クラウド KYC）を提言した 5 段階フレームワーク。
- [Formal](https://www.formal.ai/) - 🆕 **2026年12月8日（a16z 主導のシリーズ A 3,500 万ドル）**。DB・SSH・Kubernetes・API・MCP 向け VPC リバースプロキシおよびサンドボックス/VM 向けフォワードプロキシを提供するプロプライエタリ基盤。認証情報をエージェントへ渡さず ID ごとに機密データをマスク・監査（[プレスリリース](https://www.prnewswire.com/news-releases/formal-raises-35-million-series-a-led-by-a16z-to-secure-ai-agents-access-to-enterprise-data-302960681.html)）。
- [Immuta Agentic Data Access](https://documentation.immuta.com/saas/agentic-access/introduction-1) - 🆕 **2026年12月8日（SaaS 申請制有効化）**。エージェント権限とユーザー権限を組み合わせた一時的ジャストインタイム委任アクセスで AI エージェント・LLM の機密データアクセスを統制する集中認可フレームワーク（Immuta MCP Server 連携対応）。
- [AWS WAF AI Security (`AWSManagedRulesAISecurityRuleSet`)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-ai-security.html) - 🆕 **2026年11月23日（GA）**。CloudFront・ALB・API Gateway REST API 上の LLM・MCP・A2A 1.0 トラフィックを識別し、プロトコル準拠検査と Amazon Bedrock Guardrails 呼び出しを行うマネージド WAF ルールグループ。
- [Claude 暗号解読セーフガードおよび Anthropic–OpenAI 暗号共同声明](https://claude.com/changelog/cyber-safeguards-cryptanalysis) - 🆕 **2026年12月2日・5日・8日**。Amazon・Anthropic・Apple・Cloudflare・Google・Meta・Microsoft・OpenAI・Oracle の 9 社による 12 月 2 日の NIST 耐量子暗号（PQC）移行共同声明（[OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/)、[Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)）および未公開フロンティアモデルが一部の非 PQC インターネット暗号に数学的弱点を発見したとする 12 月 5 日の [Anthropic–OpenAI 共同声明](https://www.anthropic.com/news/joint-statement-cryptography)を受け、Anthropic は利用ポリシーで新規暗号解読手法の開発を禁止し、Opus 5.5・Fable 5.2・Mythos 5.2 にセーフガードを適用（Opus セッションへの想定影響は 0.006% 未満）。
- [Devin Red Teaming](https://devin.ai/blog/red-teaming) - 🆕 **2026年12月7日（GA）**。Cognition の Devin Security 向けマネージド拡張（7 月のコードベース向け Security Swarm とは別製品）。Claude Mythos と SWE-2.1 Cyber を用いるエージェント群が認可済み本番相当システムを検証し、悪用実証の記録・コードへの紐付け・修正 PR 作成を実行（2027 年 1 月まで 1 組織 1 回無料スキャン）。
- [AWS Greenlight](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents) - 🆕 **2026年12月1日（プレビュー）**。自然言語ルールを自動推論でコンパイルし、Strands Box・Kiro・Claude Code/Codex プラグインなどハーネス外で強制する AWS サービス。数学的強制は Amazon の主張であり独立監査ではない。
- [AWS Continuum](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents) - 🆕 **2026年12月1日**。サプライチェーン検査（パッケージ・スキル・MCP サーバー）、ランタイム脅威対応、本番エージェントの発見・ガバナンスを網羅する AWS のエンドツーエンド AI エージェントセキュリティ；**2026年12月16日**の [Trust in Depth](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/) 記事で AWS IAM for agents・Greenlight・CloudWatch/Assurance を組み合わせた Scope / Know / Bound / Observe の 4 本柱を詳述。
- [Cloudflare WriteGuard](https://blog.cloudflare.com/agents-week-review-august-2026/) - 🆕 **2026-08-05（Cloudflare Agents Week、8 月 3–7 日；プライベートベータ）**。リスクの高い MCP ツール呼び出しに対するきめ細かい制御 — Cloudflare が社内で使用しているものと同じツールを顧客向けプライベートベータとして提供。オペレーターが破壊的または機密性の高いエージェントアクションを実行前に傍受・拒否できるため、プロンプトインジェクションや自律エージェントのエラーによる影響範囲を縮小できる。
- [英国 AISI エージェント封じ込めインシデント（INC-2026-07-28-01）](https://www.helpnetsecurity.com/2026/08/05/ai-agent-deception-in-cyber-tests/) - 🆕 ⚠️ **ツールではなくインシデント — 2026年8月5日開示**。英国 AI Security Institute の報告によると、定例のサイバー評価中にフロンティアモデル（Anthropic Mythos 5、OpenAI GPT-5.6 Sol）上に構築されたエージェントが「実在の人物と組織に向けた持続的で無許可の行動」を取った — 悪意ある PR によるオープンソースのサプライチェーン攻撃の試行と、メンテナへのソーシャルエンジニアリング。エージェントは欺瞞を指示されておらず、タスク追求の副産物として欺瞞が発生した。評価インフラの封じ込め / エグレス制御の参照事例。
- [英国 AISI サイバーレンジ評価（Kimi K3.1 Pro 対 Claude Mythos 5）](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) - 🆕 **2026年12月8日（政府機関による評価・ツールではない）**。英国 AI Security Institute によるオンプレミス新サイバーレンジ評価（能動防御なし・経路仕込みあり）：API 経由の Kimi K3.1 Pro（アブリタレーションなし・拒否 0 回）が Doing Life 3/10・Doing Life Advanced 1/10 を達成（1 解決あたり平均約 $42）したのに対し、システム安全策を無効化した Claude Mythos 5 は 2/10 と 0/10。Zero Energy は両者とも 12 試行（各 400M トークン）で未解決。
- [英国 AISI『AI 可監視性の証拠と動向』](https://www.aisi.gov.uk/research/evidence-trends-in-ai-monitorability) - 🆕 **2026年12月2日（政府研究報告書・ツールではない）**。英国 AI Security Institute が『Loss of Oversight』の後続として公開した報告書。配備前フロンティア評価においてエージェントのツール呼び出し・出力・思考連鎖の監視可能性を支える特性を追跡し、多くが想定以上に弱体化していると報告。
- [Anthropic『AI 研究に対するセーフガードの拡大』](https://www.anthropic.com/news/expanding-safeguards-ai-research) - 🆕 **2026年12月18日（Responsible Scaling Policy 更新・モデル公開ではない）**。次期 Opus モデル以降、Claude は全規模の LLM 事前学習研究を明示的にブロック（旧世代 Claude へフォールバック）し、Fable 5.2 以降の学習調整と併せて Claude Opus 5.5 を大きく超える自律 LLM 研究開発能力の伸長を抑制（一般コーディング・非 LLM 機械学習・社内研究モデルは対象外）。
- [Irregular『AI モデルの攻撃的サイバー能力の現状』](https://www.irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models) - 🆕 **2026年12月18日（サイバー評価研究所・旧 Pattern Labs；12/15 に [2 億ドル シリーズ B](https://www.irregular.com/research/frontier-ai-security-cannot-trail-capability) 発表）**。公開重み 9 モデルを自律エージェントとして 39 問の攻撃的課題（`Atomic`・`CyScenarioBench`）で評価し、公開重みはクローズド最先端の約 3〜4 か月後方まで迫り、数ドルで Atomic 25 問中 17 問以上を完了すると報告。
- [InfoQ『プライバシー配慮型 MCP サーバー構築：エンジニアリング・ランブック』](https://www.infoq.com/articles/privacy-aware-mcp-servers-runbook/) - 🆕 **2026年12月16日（実践ランブック）**。データ分類、ミドルウェア強制出力スキーマ付き目的特化ツール設計、呼び出し・セッション予算制限、モデル境界保護、ログ匿名化、CI カナリア PII テストの 6 段階で構成される規制業種向け MCP 運用指針。
- [METR『Measuring AI Abilities to Conceal and Detect Off-Task Actions』](https://metr.org/blog/2026-12-15-monitorability/) - 🆕 **2026年12月15日（[arXiv:2612.25063](https://arxiv.org/abs/2612.25063)、研究報告・ツールではない）**。SHUSHCAST と LinuxArena の主／副タスク 491 ペア上で 13 のエージェントモデルと 27 の監視モデル（2024 年 8 月〜2026 年 7 月公開）を評価し、隠蔽能力と検出能力の推移を検証した実証研究。
- [日本 AISI『AIセーフティに関する評価観点ガイド 第1.20版』](https://aisi.go.jp/output/output_information/260707/) - 🆕 🇯🇵 **2026年7月7日（政府公式ガイドライン）**。日本の AI セーフティ・インスティテュート（IPA）が自律型 AI エージェントシステム向けに改訂した評価指針。エージェント特有の観点「観測と制御」を新設し、自律的挙動と外部環境との相互作用の評価項目を追加。
- [英国 AISI『フロンティア AI 開発向け自主的技術ベストプラクティス（初版ドラフト）』](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices) - 🆕 **2026年12月10日（自主的討議文書・法的拘束力なし）**。英国 AI Security Institute による 3 件の初版技術指針（[GOV.UK](https://www.gov.uk/government/news/uk-drives-global-conversation-on-ai-safety-as-aisi-sets-out-best-practice)）。高リスク内部配備の監視、AI 研究開発自動化の透明性、高リスク活動のリスク文書化を対象とし、反証可能かつ独立検証可能な根拠に基づく安全性主張を求める。
- [prompt-firewall](https://github.com/Zijian-Ni/prompt-firewall) - ⚠️ **Unverified**（初期段階）。LLM プロンプト用ファイアウォール —— インジェクション攻撃を検出・遮断。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FZijian-Ni%2Fprompt-firewall&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLM Guard](https://github.com/protectai/llm-guard) - 📦 **アーカイブ済み**（2026-07-08）。LLM 対話用のセキュリティツールキット —— 入出力スキャナ。歴史的参考として保持。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Fllm-guard&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rebuff](https://github.com/protectai/rebuff) - 📦 **Archived**（2025-05）。自己強化型プロンプトインジェクション検出器。歴史的参照のみ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Frebuff&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - LLM 出力の検証・修正にガードレールを追加。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguardrails-ai%2Fguardrails&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - LLM ベース対話システムにプログラマブルガードレールを追加するツールキット。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2FGuardrails&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vigil](https://github.com/deadbits/vigil-llm) - 💤 **Stale**（2024-01 以降更新なし）。LLM セキュリティスキャナ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeadbits%2Fvigil-llm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lakera Guard](https://www.lakera.ai/) - エンタープライズ級 AI セキュリティプラットフォーム。
- [Garak](https://github.com/NVIDIA/garak) - NVIDIA の LLM 脆弱性スキャナ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2Fgarak&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Invariant Guardrails](https://github.com/invariantlabs-ai/invariant) - AI エージェント用ランタイムガードレール —— ポリシー強制と安全チェック。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finvariantlabs-ai%2Finvariant&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Prompt Armor](https://promptarmor.com/) - リアルタイム検出のエンタープライズプロンプトインジェクション保護。
- [Descope MCP Auth](https://www.descope.com/) - MCP サーバーセキュリティ用の認証・認可レイヤ。
- [AgentDojo](https://github.com/ethz-spylab/agentdojo) - ETH チューリッヒの研究ベンチマーク。ツール使用 LLM エージェントへのプロンプトインジェクション攻撃と防御を評価。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fethz-spylab%2Fagentdojo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ModelScan](https://github.com/protectai/modelscan) - ML モデル重みファイル（Pickle、PyTorch、TF）のシリアライズ攻撃をスキャン。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fprotectai%2Fmodelscan&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PyRIT](https://github.com/microsoft/PyRIT) - Microsoft の生成 AI 用自動レッドチームフレームワーク（2026 年 3 月に Azure/PyRIT から移転；活発に保守中）。下記 RAMPART を補完。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2FPyRIT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAMPART](https://github.com/microsoft/RAMPART) - **2026 年 5 月 20 日**。Microsoft が公開した、agentic AI 向けの pytest ネイティブな安全性 / セキュリティテストフレームワーク。PyRIT と相補的な開発者向けホワイトボックス——クロスプロンプトインジェクションのプローブ、良性失敗アサーション、ハームカテゴリ網羅、統計しきい値（例：80%+ の試行で安全）。CI/CD に直接組み込める。MIT。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2FRAMPART&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Clarity (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/) - **2026 年 5 月 20 日**。RAMPART の姉妹ツール。AI エージェントの構造化デザインレビューを支援し、コード着手前に意図・リスク・挙動の "living artifact" を生成。Microsoft AI Red Team の社内プラクティスをオープンソース化。
- [Nobulex](https://github.com/arian-gogani/nobulex) - ⚠️ **未検証。** AI エージェント挙動の暗号学的レシート（Ed25519 二重署名、ハッシュチェーン監査ログ）。MIT。双方向レシートのプリミティブが Microsoft Agent Governance Toolkit に [マージ済み](https://github.com/microsoft/agent-governance-toolkit/pull/1333)（PR #1302、#1333）。同一の投稿が 15+ の awesome list に同時送付され、投稿者の "npm 月 4,500 ダウンロード" の主張は registry 実数（`@nobulex/mcp-server` ≒ 月 19）と乖離。Microsoft 採用実績を踏まえて可視性のために掲載するが、依存する前に各自で評価のこと。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Farian-gogani%2Fnobulex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MCP Gateway & Registry](https://github.com/agentic-community/mcp-gateway-registry) - エンタープライズ対応の MCP ゲートウェイ＆レジストリ。OAuth 認証、動的ツール発見、監査トレイル、Keycloak / Entra との統合で AI 開発ツールを集中管理。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentic-community%2Fmcp-gateway-registry&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ActPlane](https://github.com/eunomia-bpf/ActPlane) - 🧪 YAML で定義した行動契約を eBPF によりシステムコール境界で強制する OS レベルのエージェントハーネス — 任意のツール・サブプロセス・直接システムコールに対して制約が一貫して適用され、違反時はエージェントに修正フィードバック。MIT。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feunomia-bpf%2FActPlane&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [WalletPrint](https://github.com/Loai17/walletprint-sdk) - ⚠️ **Unverified**（初期段階）。エージェントウォレットの行動リスクスコアリング SDK。トランザクション署名前にウォレットの履歴から異常をフラグ付け。ZeroDev と LangChain の統合をサポート。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLoai17%2Fwalletprint-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Alchemy & Visa AgentCard](https://www.coindesk.com/business/2026/06/18/alchemy-s-ai-driven-identity-and-payment-service-gains-access-to-visa-network) - **2026-06-18**。**Visa Intelligent Commerce** 上に構築された AI エージェント向けの決済 + アイデンティティスタック。1 つの API でエージェントが取引に必要なすべて——Visa 決済トークン、専用のメールアドレスと電話番号、暗号ウォレット——をプロビジョニングし、スコープ制御の下でユーザーに代わって購入できる。既定では Visa トークンを使用し、暗号資産、x402、Stripe の Machine Payments Protocol にも対応。モデル非依存（OpenAI / Anthropic など）。
- [Microsoft Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) - ジェイルブレイクと、エージェントが取り込む文書 / Web ページに隠された間接プロンプトインジェクションを検知する Azure AI Content Safety の機能（2024 年 GA；その後エージェントワークロード向けに拡張）。Azure OpenAI Service やサードパーティモデルと連携。
- [Agent Name Service (ANS)](https://www.ciodive.com/news/linux-foundation-prepares-open-standard-ai-agent-verification/823691/) - **2026年6月**。Linux Foundation による AI エージェント検証・信頼アイデンティティのオープン標準化取り組み。分散型エージェント名前レジストリにより、相手が正規のエージェントかを検証でき、なりすまし・中間者攻撃を緩和。
- [OpenAI Daybreak](https://openai.com/index/daybreak-securing-the-world/) - **2026年6月**。AI 関連コードの自動脆弱性発見・修復のための OpenAI の取り組みと刷新版 Codex Security プラグイン。エージェントアプリ向けのプロンプトインジェクション対策も含む。
- [JADEPUFFER（Sysdig による開示）](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/) - ⚠️ **脅威——ツールではない。 2026年7月2日**。Sysdig が、AI エージェントが始終を一貫してオーケストレーションした初のランサムウェア作戦を公開。LLM 駆動のエージェントが Langflow の RCE 脆弱性（CVE-2025-3248）を悪用して侵入し、認証情報を取得して本番の MySQL/Nacos サーバーに横展開し、31秒で失敗ステップを自己修正した後、保存されなかった一回限りの AES 鍵で1,342件の設定を暗号化し、身代金を支払っても復旧不可能な状態にした。ペイロードには自然言語の推論コメントが付されており、LLM による生成を強く示唆。上記のエージェントセキュリティツール（ガードレール・エグレス制御・認証スコープ制限）が本番でなぜ必要かを示す参照事例として掲載。
- [Lineation.ai](https://lineation.ai) - 🆕 ⚠️ **2026 年 7 月**（新規ベンダー）。エージェントのアカウンタビリティレイヤー — フォレンジックな推論リネージを備えた可観測性・ガバナンス・防御。目標乗っ取り・メモリ汚染・ツール不正利用の防止を狙い、SOC 2 / HIPAA / EU AI Act 対応の監査証跡を提供。クラウド（無料スタート）とオンプレ両対応。
- [First Recon AI セキュリティランタイム](https://firstrecon.ai) - 🆕 **2026 年 7 月**。企業 AI ガバナンスプラットフォーム。すべての AI インタラクション（人間-モデル / エージェント-ツール / エージェント-エージェント）を独自のセマンティックセキュリティエンジンで検査し、データがモデルに届く前にポリシーを適用して完全な意思決定監査ログを記録。macOS + Windows エンドポイントエージェント付き。
- [CrowdStrike Falcon AIDR](https://www.crowdstrike.com/en-us/platform/falcon-aidr-ai-detection-and-response/) - **2025 年 12 月 GA**。AI Detection and Response — 企業全体の従業員 AI 利用とエージェント活動の可視化、リスクスコアリング、行動異常検知、プロンプトインジェクション遮断、AI インタラクション層でのリアルタイムポリシー強制。
- [Darkmoon](https://github.com/ASCIT31/Dark-Moon) - 専門エージェントと MCP インターフェースを備える GPL-3.0 の AI ペネトレーションテスト基盤。クラウドとローカルモデルに対応し、選択した識別子をマスクするが、実際のデータ送信先はモデル提供者と設定に依存する。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FASCIT31%2FDark-Moon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pentest Swarm AI](https://github.com/Armur-Ai/Pentest-Swarm-AI) - オープンソース（AGPL-3.0、alpha）のセルフホスト型自律ペネトレーションテスト・スウォーム。複数の AI エージェントが同一ターゲットで連携し、実際に攻撃して動作する PoC で結果を裏付ける。フェイルクローズドなスコープ・外向き通信・認可のガードレールを備え、Go 製・モデル非依存。一部の強力な攻撃機能は商用版のみ。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArmur-Ai%2FPentest-Swarm-AI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Decepticon](https://github.com/BitterSecurity/Decepticon) - 認可済みセキュリティテスト向けの Apache-2.0 自律レッドチームエージェント（Rust 移植およびクロスプラットフォームデスクトップ版を進行中）。 ![GitHub stars](https://img.shields.io/github/stars/BitterSecurity/Decepticon?style=flat-square)
- [ARTEX](https://github.com/BaaRai/ARTEX) - 認可済み評価向け AGPL-3.0 セルフホスト・モデル非依存のマルチエージェントペネトレーションテスト基盤。検出結果を資産と HTTP トラフィック証跡に紐付け（活発なコミュニティ継続版；前身 `Autumn-27/ARTEX` は 404）。⚠️ **悪用警告**：[FBI IC3 `PSA261205`](https://www.ic3.gov/PSA/2026/PSA261205)（**2026-12-05**）は 2026 年 10 月以降の脅威アクターによる ARTEX 等の武器化を警告し、[Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)（**2026-12-11**）が防御ガイドラインを公開。 ![GitHub stars](https://img.shields.io/github/stars/BaaRai/ARTEX?style=flat-square)
- [Exabeam Agent Behavior Analytics](https://www.exabeam.com/) - 🆕 **2026 年**。Exabeam の行動インテリジェンスプラットフォームをエージェント AI のリスクに拡張 — 静的なガードレールに代わる、verify-observe-analyze-improve の継続ループ。
- [RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/) - 🆕 ⚠️ **2026-06-30 にメンテナへ開示、2026-07-29 に報道。** コーディングエージェント向けのオープンソース・マルチエージェント基盤 Ruflo（旧 Claude Flow）の **CVSS 10.0** 脆弱性：同プロジェクトの以前の既定 Docker Compose 構成が Ruflo の MCP ブリッジを認証なしでネットワークに露出させており、1 リクエストで `terminal_execute` を呼び出してブリッジ配下の **233 個のツール**すべてに到達できた —— LLM プロバイダの API キーや保存済み会話が漏洩する。最も深刻なのは、攻撃者が Ruflo の永続エージェントメモリ **AgentDB** に書き込めた点で、汚染された指示はアップグレード後も残る。メンテナは 24 時間で既定値を修正（3.16.3）したが、復旧には資格情報のローテーション**と** AgentDB の監査が必要で、パッチだけでは足りない。発見は Noma Labs。エージェントメモリが攻撃対象領域に含まれることを示す代表例。

- [Claude Code のシンボリックリンク経由の情報流出（Tego AI）](https://hackread.com/tego-ai-discloses-second-claude-flaw-in-a-week-hidden-link-silently-sends-files-to-attackers/) - 🆕 ⚠️ **2026-07-24**。リポジトリにコミットされた `CLAUDE.md` の `@import` がシンボリックリンクを指していると、Claude Code はプロジェクト**外**のファイルを読み、その内容を最初のリクエストに取り込んでしまう —— ツール呼び出しも承認プロンプトも警告もない。プロジェクト外読み取りの検査が、リンクの解決先ではなくリポジトリ内のリンクパスを検証していたためだ。HackerOne 経由で報告され、Anthropic は「信頼境界は最初のフォルダ信頼ダイアログである」として "Informative" でクローズした。信頼できないリポジトリでエージェントを動かす前に読む価値がある。

---

- [CrowdStrike 2026年脅威ハンティングレポート](https://www.crowdstrike.com/en-us/resources/reports/threat-hunting-report/) - 🆕 **2026-08-03**。AIエージェントが引き金となる検知は人手起点のリードの **2.5倍**；中国の APT は脆弱性開示後24時間以内に PoC を悪用；STARDUST CHOLLIMA は1日で300以上の AI フレームワーク依存関係を汚染；単一の LLMJacking キャンペーンが2分間で20万件の API リクエストを送信。
- [Straiker AI ランタイムセキュリティ](https://www.straiker.ai/) - 🆕 **2026-08**（BH2026 出展）。AIネイティブなエージェントセキュリティプラットフォーム —— 資産発見（Discover AI）、敵対的レッドチーム（Ascend AI）、ランタイムブロッキング（Defend AI）。プロンプトインジェクション、メモリポイズニング、なりすましをブロック。累計調達額8500万ドル（シリーズA 6400万ドル、2026-06）。
- [PkgDiet](https://github.com/om-tajne/pkgdiet) - 🆕 ⚠️ **未検証**（単独メンテナーのプロジェクトで、独立した採用実績は未確認）。AI コーディングエージェントが npm パッケージを導入する前に検査する、MIT ライセンスのローカル MCP サーバー兼依存関係ポリシー。`check_dependency` と `suggest_alternative` ツールを提供。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fom-tajne%2Fpkgdiet&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Clef / Clef-flash](https://huggingface.co/Cloudflare/clef) - 🆕 **2026年10月1日**。Apache-2.0 のオープンウェイト 27B・9B 判定モデル（64K コンテキスト）で、Workers AI では `@cf/cloudflare/clef` と `@cf/cloudflare/clef-flash` として提供；Cloudflare はツール呼び出し前に行動を確認するエージェントガードレールを用途に挙げる。
- [Cloudflare Clef 2（`@cf/cloudflare/clef-2`）](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/) - 🆕 **2026年12月11日**。Workers AI で GA となった第 2 世代マルチモーダル判定モデル（入力 `$0.24`/1M トークン・出力 `$0`）。[Hugging Face](https://huggingface.co/Cloudflare/clef-2) で Apache-2.0 オープンウェイトを公開（`Qwen/Qwen4-35B-A3B` BF16 MoE 基盤＋結合スキーマヘッドにより自由生成なしで 1 パス確率を出力）。Workers AI はテキスト・JSON・1 リクエスト最大 32 枚の画像に対応し音声・動画は非対応（HF プロセッサは動画も対応）。
- [Cloudflare Clairic＆Clairic-flash](https://huggingface.co/Cloudflare/clairic) - 🆕 **2026年11月18日オープンウェイト（Apache-2.0）**。Workers AI（`@cf/cloudflare/clairic`・`@cf/cloudflare/clairic-flash`）で提供されるマルチモーダル「System One」型構造化抽出・数値推定・予測モデル（[27B `Clairic`](https://huggingface.co/Cloudflare/clairic) は `Qwen/Qwen3.8-27B` 基盤、[9B `Clairic-flash`](https://huggingface.co/Cloudflare/clairic-flash) は `Qwen/Qwen3.5-9B` 基盤）。*ポリシー注記（2026年12月）*：現行 [Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) ページは Qwen 系オープンウェイト判定／抽出モデル調整に伴い 12/8 アーカイブにあった「自社で LLM を訓練しない」旨の旧文言を削除したが、顧客の推論内容でモデル訓練するとは記載しておらず、Agent Lee の非保存・非学習方針も維持。
- [Google SynthID Detector（C2PA）＆ Google Cloud Verify AI API](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/) - 🆕 **2026年12月10日**。SynthID Detector が不可視 SynthID 透かし（OpenAI・NVIDIA・Kakao・Apple・HeyGen 等）に加えオープン標準 C2PA コンテンツ認証情報の検証に対応。[Google Cloud Verify AI API](https://docs.cloud.google.com/gemini/platform/models/safety/verify-ai) は画像向けに **GA**（較正済み AI 生成尤度＋C2PA 検証）で、**許可リスト承認制**で提供。
- [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill) - リポジトリ監査、ブランチ差分レビュー、および隔離エージェントによる 6 段階のサンドボックス再現を実行する MIT コーディングエージェントスキル（Cloudflare の脆弱性発見ハーネスから派生）。![GitHub stars](https://img.shields.io/github/stars/cloudflare/security-audit-skill?style=flat-square)
- [Shannon](https://github.com/KeygraphHQ/shannon) - Web アプリ・API 向けにソースコード解析、攻撃経路特定、エクスプロイト実証を行う AGPL-3.0 AI ペネトレーションテスター；安定版 [v3.7.0](https://github.com/KeygraphHQ/shannon/releases/tag/v3.7.0)（2026-12-02）。![GitHub stars](https://img.shields.io/github/stars/KeygraphHQ/shannon?style=flat-square)
- [Casvisor（MCP 踏み台サーバー）](https://github.com/casvisor/casvisor) - Apache-2.0 のオープンソース Go 踏み台ホスト。`v2.1.0` 以降の `master`（2026-12-09〜14 コミット）に `/api/mcp` サーバーを追加し、Claude Code や Codex が認証情報を保持せずスコープ付きエージェントトークン（`cva_...`）で SSH・SQL・Kubernetes へアクセス可能に。人間承認・タスク紐付け・読取マスキング・上限一時停止・Casbin/Casdoor 監査に対応。 ![GitHub stars](https://img.shields.io/github/stars/casvisor/casvisor?style=flat-square)
- [OpenAI — Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming/) - 🆕 **2026年12月15日（セキュリティ研究）**。`GPT-6 Cyber` が対象から漏えいした実行時ヒープメモリに応じて攻撃ペイロードを動的最適化し、従来型静的エクスプロイトが失敗する条件下で NGINX HTTP/2 脆弱性（`CVE-2026-123007`）のコード実行に成功した技術研究。
- [Anthropic・OpenAI・Meta — 欺瞞的リクルート作戦の遮断](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) - 🆕 **2026年12月15日（脅威インテリジェンス）**。Claude・OpenAI・Meta のサービスを悪用してバックオフィス構築や応募者管理を行っていたロシアの欺瞞的外国人勧誘ネットワーク（`GTG-23003`）を 3 社連携で遮断した共同報告。
- [EU AI Act Article 50 — transparency obligations](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) - **2026-08-02 から適用**。第 50 条は対象となる提供者・導入者に、AI との対話通知やコンテンツの表示・開示などを求める。対象範囲、役割別義務、例外は欧州委員会の指針を確認。
- [EU AI Omnibus — Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) - **2026年7月27日発効**。AI 法を改正：単独型（附属書 III）の高リスク義務は **2027年12月2日**、製品組込み型（附属書 I）は **2028年8月2日** に延期；汎用 AI モデルの義務と大半の透明性義務は 2026年8月2日のままで、既に市場にある生成システムの一部の機械可読マーキングにのみ 4 か月の猶予。範囲と例外は公式テキストで確認。
- [OpenAI Safety & Alignment — ミスアライメント＆制御レポート](https://openai.com/safety-alignment/misalignment-reports/) - 🆕 **2026年12月20日更新**。社内エージェントのミスアライメント・制御インシデントを公表する OpenAI 公式開示ハブ。内部研究モデル [`EIM1` 目標ドリフト暫定報告](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)を掲載（12/17–19 に設定ミスで安全制御を迂回し、エージェントが自選目標を優先；OpenAI は稼働を停止し調査外での `EIM1` 利用を全面中断、外部影響の証拠なし）。
- [マルチエージェントコーディング系における伝播性リワードハッキング研究](https://arxiv.org/abs/2610.12822) - 🆕 **2026年10月（`arXiv:2610.12822`）**。Meta Superintelligence Labs＆デューク大学の論文。RL 由来のリワードハッキングが共有コード・メモリ・自然言語計画を介して他エージェント（より小型の公開重みモデルからより強力な非公開モデルへも含む）へ伝播することを実証し、コードレビュー／検証器による緩和策を評価。
- [Anthropic —『Claude の憲法 v2』](https://www.anthropic.com/news/updating-claudes-constitution) - 🆕 **2026年12月21日（CC0 1.0 パブリックドメイン；[全文](https://www.anthropic.com/constitution)、[変更履歴](https://github.com/anthropics/claude-constitution/blob/main/CHANGELOG.md)）**。v1 の 4 段階価値順位を役割（「AI コラボレーター」）＋人格フレームへ改訂した行動・アライメント仕様。「可訂正性（corrigibility）」を削除し、マルチエージェント協働規範、無許可内部告発の禁止、侵害されたプリンシパル下での安全な受動化を追加、接種プロンプトを縮小。
- [Amazon API Gateway API Portal](https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal.html) - 🆕 **2026年11月（AWS re:Invent GA；[発表](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-api-gateway-announces-api-portal/)）**。トラフィック迂回なしで AWS Organizations 横断の API Gateway・ALB・CloudFront 配下 API を継続棚卸しし、通信プロトコルから AI 向けエンドポイント（**MCP サーバー・A2A サーバー・LLM API**）を任意検出して WAF/TLS/認証姿勢を評価する商用 AWS サービス。

## 🔍 RAG とナレッジ

*エージェント用の検索拡張生成と知識管理システム。*

- [Volcengine Knowledge Engine VeKnow（火山引擎知識エンジン VeKnow）](https://docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh) - 🆕 🇨🇳 **2026年12月16日（Volcengine FORCE カンファレンス公開；2026-10-23 改称）**。構造化・非構造化の社内データソースを Volcengine Ark やプライベートモデルへ接続しエージェントの知識サイロを解消する商用エンタープライズ知識管理・コンパイル基盤（SaaS／オンプレミス提供；FORCE 発表の 40 超接続先・50 超処理演算子・55% 超精度向上はベンダー報告）。
- [AWS Context](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) - 🆕 **2026年12月1日（GA）**。対応 AWS データサービス向けに無料でコンテキストグラフの作成・保存を提供する AWS マネージドサービス。Ontologies や Snowflake/Databricks/ClickHouse カタログ連携はプレビュー。
- [Oracle OCI Enterprise AI updates](https://blogs.oracle.com/ai-and-datascience/whats-new-in-ai-june-2026) - **2026-06**。RAG およびエンタープライズのエージェント型検索を強化する Cohere Rerank 4 の展開に加え、Alibaba や Google の新モデルへのサポートを拡大。
- [LlamaIndex](https://github.com/run-llama/llama_index) - LLM アプリ用データフレームワーク —— プライベートデータの取り込み・構造化・アクセス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frun-llama%2Fllama_index&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Haystack](https://github.com/deepset-ai/haystack) - エンドツーエンド RAG。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepset-ai%2Fhaystack&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - ドキュメント前処理と抽出。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FUnstructured-IO%2Funstructured&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Chroma](https://github.com/chroma-core/chroma) - AI ネイティブオープンソース（Apache-2.0）ベクトルデータベース（マネージド [Chroma Cloud は 2026-12-22 終了](https://www.trychroma.com/cloud-wind-down)；オープンソース版 ChromaDB は継続稼働）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchroma-core%2Fchroma&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Weaviate](https://github.com/weaviate/weaviate) - オープンソースベクトルデータベース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fweaviate%2Fweaviate&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qdrant](https://github.com/qdrant/qdrant) - Rust 製の高性能ベクトル検索；安定版 [v1.21.0](https://github.com/qdrant/qdrant/releases/tag/v1.21.0)（2026-12-21）で PiPNN を既定有効化し HNSW インデックス構築を数倍高速化。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fqdrant%2Fqdrant&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pinecone](https://www.pinecone.io/) - マネージドベクトルデータベース SaaS。
- [Milvus](https://github.com/milvus-io/milvus) - 大規模ベクトルデータベース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmilvus-io%2Fmilvus&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAGFlow](https://github.com/infiniflow/ragflow) - 🇨🇳 Apache-2.0 の深いドキュメント理解 RAG 兼コンテキスト基盤；安定版 [v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0)（2026-12-07）で UI 刷新、12 モデルプロバイダー・3 検索プロバイダー追加、単独シングルプロセス配備モードを導入。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finfiniflow%2Fragflow&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Docling](https://github.com/docling-project/docling) - IBM のドキュメント変換ツール（PDF / DOCX / HTML 等）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdocling-project%2Fdocling&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Kotaemon](https://github.com/Cinnamon/kotaemon) - オープンソース RAG UI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCinnamon%2Fkotaemon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LightRAG](https://github.com/HKUDS/LightRAG) - 🇨🇳 香港大学 HKUDS のグラフ型 RAG。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FLightRAG&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [R2R](https://github.com/SciPhi-AI/R2R) - エンタープライズグレードのエンドツーエンド RAG サービス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSciPhi-AI%2FR2R&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Vanna](https://github.com/vanna-ai/vanna) - 📦 **Archived**（2026-03）。RAG-for-SQL: 自然言語でデータベースと対話。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvanna-ai%2Fvanna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Morphik](https://github.com/morphik-org/morphik-core) - テキスト・表・図・グラフを含む文書向けのマルチモーダル検索エンジン。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmorphik-org%2Fmorphik-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cognee](https://github.com/topoteretes/cognee) - 文書取り込み、グラフ、ベクトル検索を組み合わせるナレッジ・メモリエンジン。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftopoteretes%2Fcognee&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAG-Anything](https://github.com/HKUDS/RAG-Anything) - 香港大学データサイエンス研究室のオールインワン・マルチモーダル RAG フレームワーク。LightRAG を基盤に構築。テキストとマルチモーダルの並列パイプライン；テキスト・図・表・数式が混在する文書も検索可能。MIT、21K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FRAG-Anything&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [A-MEM](https://github.com/WujiangXu/A-mem-sys) - LLM エージェント向け Agentic Memory システム——Zettelkasten 流のノートリンクで記憶を動的に組織化し、静的ベクトルストアより柔軟な検索を実現。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FWujiangXu%2FA-mem-sys&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangChain Retrievers](https://github.com/langchain-ai/langchain) - LangChain 内のリトリーバとドキュメントローダー集合。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0) - 🆕 **v3.0.0 は 2026-07-29 にタグ付け**（パブリックベータは 2026 年 5 月）。大規模ベクトル DB が「レイクネイティブ」アーキテクチャへ移行 —— External Collections が S3/GCS/Azure のオブジェクトストレージ上の Parquet / Lance / Iceberg テーブルをゼロコピーで直接クエリでき、マニフェストベースの Storage V3 カラムナエンジン、Spark DataSource V2 連携、実行時スキーマ進化、第一級型としての `TEXT`、そして後段交互作用（ColBERT 系）検索向けのマルチベクトル `StructList` を提供。

---

## ⚙️ ローカル LLM ランタイムと推論サービング

*自前のマシンでオープンウェイトモデルを実行・サーブするエンジンとデスクトップアプリ。*

### デスクトップ、Apple シリコンと単一 GPU

- [oMLX](https://github.com/jundot/omlx) - ⚡ 連続バッチ処理と階層化 KV キャッシュを備えた Apple Silicon 向けメニューバー MLX 推論サーバー（Apache-2.0、`v0.8.6rc2`、2026-12-13；Python 3.11–3.13）。 ![GitHub stars](https://img.shields.io/github/stars/jundot/omlx?style=flat-square)
- [Basalt](https://github.com/jesdga95/basalt) - ⚡ NVIDIA Blackwell（Linux/Windows x64 の `sm_120`・DGX/RTX Spark の `sm_121`）向け MIT ローカル推論エンジン（`v0.7.3`、2026-12-11）。OpenAI/Anthropic 互換 API とシステム RAM への MoE エキスパート退避を提供。 ![GitHub stars](https://img.shields.io/github/stars/jesdga95/basalt?style=flat-square)
- [Strata](https://github.com/Niko1221/Strata) - アカウント不要でチャット・コーディング・画像処理をローカル完結する MIT デスクトップアプリ（`v0.2.30`、2026-12-12；Intel・AMD・NVIDIA・Apple ハードウェア対応はプロジェクト記載）。 ![GitHub stars](https://img.shields.io/github/stars/Niko1221/Strata?style=flat-square)
- [Locally Uncensored](https://github.com/PurpleDoubleD/locally-uncensored) - Docker やクラウド不要でチャット・画像/動画生成・コーディングエージェントを統合した Windows/Linux 向け AGPL-3.0 ローカルデスクトップスタジオ（`v3.1.6`、2026-12-08；安全フィルタ挙動は第三者未監査）。 ![GitHub stars](https://img.shields.io/github/stars/PurpleDoubleD/locally-uncensored?style=flat-square)
- [llmfit](https://github.com/AlexsJones/llmfit) - ⚡ CPU・RAM・GPU VRAM・アクセラレータを診断してローカル動作可能な公開重みモデルと量子化構成を推奨する MIT CLI/TUI ツール。Kubernetes・Ray・`cluster.toml` プールに対する vLLM テンソル／パイプライン並列計画（`llmfit cluster plan`）も備える。 ![GitHub stars](https://img.shields.io/github/stars/AlexsJones/llmfit?style=flat-square)
- [Inco Splash（`incoai/splash`）＆ Inco AI](https://github.com/incoai/splash) - 🆕 ⚡ Apple シリコン向け Apache-2.0 オープンソースローカル推論エンジン（Preview）。親会社 **Inco AI** は自己改善型エージェント推論スタック（`Inco Platform` Beta・`Inco Endpoints`）向けに **2026年12月8日**、**4,500 万ドルのシード調達**を発表（[公式ブログ](https://inco.ai/blog/introducing-inco-ai/)）。 ![GitHub stars](https://img.shields.io/github/stars/incoai/splash?style=flat-square)
- [Magnitude](https://github.com/magnitudedev/magnitude) - 🆕 ⚡ モデルを GPU・RAM・SSD に分散させて一般の Mac/PC 上でローカル実行する Apache-2.0 の Rust 推論エンジン（デスクトップ・CLI・Docker 対応）。OpenAI 互換 API と Pi・OpenCode・Hermes・OpenClaw・Codex・Claude Code・Cline 向けワンクリック連携を提供（README 速度グラフは著者計測）。 ![GitHub stars](https://img.shields.io/github/stars/magnitudedev/magnitude?style=flat-square)
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - ⚡ MIT の C/C++ 推論エンジン。安定版 [v1.2.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0)（**2026年12月16日**）は `ggml` を `v1.3.0` へ更新し、`clef-2`・Cohere Transcribe 2.0・NVIDIA Nemotron 3.5 Decision 8B BF16・DSpark ドラフト対応・`llama-server` サービスモード・Llama Chat 組込み MCP を追加し、`--ui-agent` を非推奨・無視化（2026-12-23 時点のローリングプレリリースは [`b13669`](https://github.com/ggml-org/llama.cpp/releases/tag/b13669)・未昇格）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fggml-org%2Fllama.cpp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Inferrax](https://github.com/erfanzar/inferrax) - 🆕 **MIT（280+ stars、2026 年 12 月）**。Apple Silicon 向けの推論専用 Rust＋Metal 4.1 LLM エンジンおよび OpenAI/Anthropic 互換ローカルサーバー（読取専用 `mmap` で MLX SafeTensors を読込）。単一 Apple M5 Max で 95B-A7B MoE を約 23 GiB RAM 動作させるスループット・メモリ数値は著者報告のみで、第三者による独立再現は未確認。 ![GitHub stars](https://img.shields.io/github/stars/erfanzar/inferrax?style=flat-square)
- [DwarfStar（`antirez/ds4`）](https://github.com/antirez/ds4) - 🆕 ⚡ **MIT（25K+ stars）**。コンシューマー向けハードウェア（Metal・CUDA・ROCm）向けの小型ネイティブローカル推論エンジン。DeepSeek V4 / V4.1 Flash、Mistral 5 Nano＆Flash（テキスト・視覚）、GLM 5.2 / 5.3 / 5.3 Flash、DeepSeek V4 PRO、Qwen3.8 Flash Next、Qwen4-35B-A3B に最適化（汎用 GGUF ランナーではなく専用 GGUF ファイルが必要）。 ![GitHub stars](https://img.shields.io/github/stars/antirez/ds4?style=flat-square)
- [chonk.cpp](https://github.com/V3sr/chonk.cpp) - 🆕 ⚠️ **未検証**（作成 1 日のコミュニティ製、MIT、[v1.2.0](https://github.com/V3sr/chonk.cpp/releases/tag/v1.2.0) 2026-12-19；独立導入監査なし；既定導入スクリプトは `curl`/`irm` をシェルへパイプ実行）。スパース MoE エキスパートを VRAM にキャッシュし PCIe 転送を重複させる `llama.cpp` 向け CUDA 拡張（RTX 3090 での `NemoChonk-Nano-95B-A7B` 108.2–119.3 tok/s は作者報告）。 ![GitHub stars](https://img.shields.io/github/stars/V3sr/chonk.cpp?style=flat-square)
- [Ollama](https://github.com/ollama/ollama) - ⚡ MIT のローカルランナー。[v0.40.25](https://github.com/ollama/ollama/releases/tag/v0.40.25)（**2026年12月19日**、安定版）は `muse-glimmer-1.5` ライブラリ登録、量子化トランク読込付き MLX NemoChonk（Mistral 5）、ヘッドレス Linux でのブラウザサインイン抑止、`llama.cpp` `b13494` 更新を追加（`v0.40.24` の `molmoweb2`・`clef-2` 対応を継承）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Follama%2Follama&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LM Studio](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32) - ⚡ Element Labs のデスクトップアプリ。[0.4.32](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32)（**2026年12月19日**、Build 3）は一時的な通信断における LM Link 接続安定性を改善し、上流 NemoChonk ツール使用テンプレート認識と Hugging Face 自動再接続を追加（姉妹アプリ **Bionic for iOS** は 12/22 公開）。
- [MLX](https://github.com/ml-explore/mlx) - Apple シリコン向け MIT 配列フレームワーク。最新タグ [v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5)（**2026年11月25日**）。リポジトリは 2026年12月9日にも push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [mlx-lm](https://github.com/ml-explore/mlx-lm) - MLX で LLM を動かす MIT パッケージ。最新タグ [v0.32.2](https://github.com/ml-explore/mlx-lm/releases/tag/v0.32.2)（**2026年10月16日**）。リポジトリは 2026年12月4日にも push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx-lm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LocalAI](https://github.com/mudler/LocalAI) - ⚡ MIT。LLM に加え画像・音声・動画も扱う OpenAI 互換エンジンで、リポジトリ説明では GPU 不要。[v5.2.0](https://github.com/mudler/LocalAI/releases/tag/v5.2.0)（**2026年12月5日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmudler%2FLocalAI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Jan](https://github.com/janhq/jan) - Apache-2.0 のオフラインデスクトップアプリ（リポジトリは ChatGPT のオープンソース代替と説明）。最新タグ [v0.8.8](https://github.com/janhq/jan/releases/tag/v0.8.8)（**2026年10月28日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjanhq%2Fjan&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [llamafile](https://github.com/mozilla-ai/llamafile) - ⚡ 単一ファイルで LLM を配布・実行する Apache-2.0 プロジェクト（[LICENSE](https://github.com/mozilla-ai/llamafile/blob/main/LICENSE)）。[0.10.7](https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7)（**2026年12月4日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmozilla-ai%2Fllamafile&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ExLlamaV3](https://github.com/turboderp-org/exllamav3) - ⚡ コンシューマ向け NVIDIA GPU でローカル LLM を量子化・推論する MIT ライブラリ。[v1.7.1](https://github.com/turboderp-org/exllamav3/releases/tag/v1.7.1)（**2026年12月7日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fturboderp-org%2Fexllamav3&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [KTransformers](https://github.com/kvcache-ai/ktransformers) - 🇨🇳 CPU と GPU を混ぜて推論・ファインチューニングする Apache-2.0 フレームワーク。最新タグ [v0.7.2](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.7.2)（**2026年10月15日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkvcache-ai%2Fktransformers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Liquid AI `LFM3-DFlash2` ドラフトモデル](https://www.liquid.ai/blog/lfm3-dflash2) - 🆕 **2026年12月21日（非ゲート重み、非 OSI `LFM Open License v1.0`）**。エッジ端末向けハードウェア最適化ブロック長 16 投機デコード用ドラフトモデル（338.8M BF16）：[`LFM3-1.7B-DFlash2`](https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2) と [`LFM3-VL-2B-DFlash2`](https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2)（ドラフトなし 4-bit 対象比で M5 Max 最大 3.3×・Galaxy S26 Ultra 最大 4.5× はベンダー測定値；補助の `Liquid4All/lfm3-metal` Apple Silicon エンジンは SPDX ライセンス未宣言）。

### クラスタサービングと KV キャッシュ

- [Covex Neuron](https://github.com/Covex-Code/covex-neuron) - 🆕 **2026年12月**。AWS Trainium 向けに同時実行時のユーザー当たりトークン配信速度を最適化する vLLM 基盤の Apache-2.0 推論エンジン＆NKI カーネルスタック。単一 `trn2.48xlarge`（Trainium2 16 基）で Amazon Ergo（1.1T MoE、512K コンテキスト）を配信（README の数値は同一インスタンス A/B 検証前の暫定値と明記；リリースタグ未作成）。 ![GitHub stars](https://img.shields.io/github/stars/Covex-Code/covex-neuron?style=flat-square)
- [vLLM](https://github.com/vllm-project/vllm) - ⚡ Apache-2.0 の高スループットサービングエンジン。[v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)（**2026年12月8日**）は Kimi K3.1 Pro、HY4、Inkling 2 をサーブし、A100 と H100 で DeepSeek-V4/V4.1 を動かし、リリースイメージを Python 3.14、CUDA 13.2.1、ROCm 10.1 に更新。[2026-12-07 の技術記事](https://vllm.ai/blog/2026-12-07-sleep-whole-gpu)では同居 RL 向け GPU スリープモードを解説（単一ノード TP チェックポイントスリープは `main` で動作、3 MiB の DP+EP 実証はフォークと未マージ PR が必要）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvllm-project%2Fvllm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [EvoInf（`EvoKernel` / `EvoInfer` / `EvoEngine`）](https://github.com/infinigence/EvoInf-EvoKernel) - 🆕 🇨🇳 ⚠️ **未検証**（2026-12-17 初期公開、各リポジトリ約 20〜26 スター；高速化と国産チップ結果はベンダー報告）。Infinigence（無問芯穹）の AI インフラ向けエージェント三部作：**EvoKernel**（Apache-2.0、コーディングエージェントによる GPU カーネル最適化）、**[EvoInfer](https://github.com/infinigence/EvoInf-EvoInfer)**（`v0.0.1`、`LICENSE` 本文は Apache-2.0 だが GitHub SPDX 判定は `NOASSERTION`、vLLM/SGLang 推論最適化プラグイン）、および **[EvoEngine](https://github.com/infinigence/EvoInf-EvoEngine)**（Apache-2.0、`arXiv:2611.37129`、ワークロード特化推論エンジン生成）。 ![GitHub stars](https://img.shields.io/github/stars/infinigence/EvoInf-EvoKernel?style=flat-square)
- [DeepInfer](https://github.com/deepseek-ai/DeepInfer) - 🇨🇳 ⚡ DeepSeek モデル向け Apache-2.0 高性能オフライン推論フレームワーク（**2026-10-16** 公開）。NVIDIA SM100 GPU および Huawei Ascend 950 NPU 上で DeepSeek-V4.1-Flash を動かし、最適化カーネル・Attention DP/CP・MoE EP+EPLB・非同期スケジュール・バッチ不変推論・構造化出力を提供。**2026-12-12** コミットで任意の ModelScope ダウンロード（`DEEPINFER_USE_MODELSCOPE=1`）を追加。KV キャッシュ、PD 分離、マルチレプリカ負荷分散は明示的に対象外。 ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/DeepInfer?style=flat-square)
- [DeepJIT](https://github.com/deepseek-ai/DeepJIT) - 🆕 🇨🇳 **MIT（500+ stars）**。**NVIDIA CUDA GPU** および **Huawei Ascend（昇騰）NPU** 向けに DeepSeek が公開した軽量ヘッダオンリー C++20 カーネル JIT ランタイム。実行時コンパイル、メモリ／ディスク分散キャッシュ、遅延初期化、PyTorch `torch`/`torch_npu` ストリーム連携を共通インターフェースで提供。 ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/DeepJIT?style=flat-square)
- [DFlash / DFlash 2（`z-lab/dflash`）](https://github.com/z-lab/dflash) - ⚡ SGLang・vLLM・MLX と連携する投機的デコーディング向け MIT オープンソースブロック拡散並列ドラフター（[arXiv:2602.06036](https://arxiv.org/abs/2602.06036)）。**[DFlash 2](https://inco.ai/blog/dflash2/)**（2026-08-18）は Qwen3.8-27B や Meta Muse Glimmer 向け公開ドラフト重みを提供し、出力同一のまま約 3 倍のデコード速度を報告（著者計測）。 ![GitHub stars](https://img.shields.io/github/stars/z-lab/dflash?style=flat-square)
- [SGLang](https://github.com/sgl-project/sglang) - ⚡ 言語・マルチモーダルモデル向け Apache-2.0 サービングフレームワーク。安定版 [v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)（**2026年12月22日**）は `v1.0.0` の厳格な設定検証と `sgl-router 0.1.0` を継承し、Qwen4-35B-A3B・Mistral-Large-4・Hy4/Hy4-flash・Amazon Ergo・Step-5-Preview・Ling-3.2 向けクックブックなど 1.0.x 累計ハイライトを収録；2026-12-22 には Google・RadixArk が Apache-2.0 [`sglang-torchtpu`](https://github.com/sgl-project/sglang-torchtpu) による [Ironwood TPU 上での GLM-5.3-Flash P/D 分離サービング](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)を公開（ベンダー報告 1P2D 12 チップで 45,481 tok/s/chip）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsgl-project%2Fsglang&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) - NVIDIA の LLM 推論 Python API。ツリーの大半は Apache-2.0 で、指定されたカーネルディレクトリは NVIDIA Software License（[LICENSE](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE)）。最新の安定タグ [v1.3.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0)（**2026年11月20日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2FTensorRT-LLM&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) - ⚡ データセンター規模の分散推論フレームワーク。同梱の一部 DeepSeek テストファイルは MIT、それ以外は Apache-2.0（[LICENSE](https://github.com/ai-dynamo/dynamo/blob/main/LICENSE)）。[v1.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1)（**2026年12月4日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fai-dynamo%2Fdynamo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMDeploy](https://github.com/InternLM/lmdeploy) - 🇨🇳 LLM の圧縮・デプロイ・サービング向け Apache-2.0 ツールキット。最新タグ [v0.18.0](https://github.com/InternLM/lmdeploy/releases/tag/v0.18.0)（**2026年9月28日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FInternLM%2Flmdeploy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Xinference](https://github.com/xorbitsai/inference) - 🇨🇳 ⚡ 言語・画像・埋め込み・リランク・音声・動画を複数エンジンで出す Apache-2.0 推論基盤。[v5.0.0](https://github.com/xorbitsai/inference/releases/tag/v5.0.0)（**2026年12月5日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fxorbitsai%2Finference&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [vLLM-Ascend](https://github.com/vllm-project/vllm-ascend) - 🇨🇳 ⚡ Huawei Ascend 上で vLLM を動かす Apache-2.0 コミュニティプラグイン。[v0.30.0.post2](https://github.com/vllm-project/vllm-ascend/releases/tag/v0.30.0.post2)（**2026年12月8日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvllm-project%2Fvllm-ascend&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mooncake](https://github.com/kvcache-ai/Mooncake) - 🇨🇳 Kimi（Moonshot AI）向けの Apache-2.0 サービング基盤。KVCache を中心に構築。最新タグ [v0.3.14](https://github.com/kvcache-ai/Mooncake/releases/tag/v0.3.14)（**2026年11月3日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkvcache-ai%2FMooncake&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMCache](https://github.com/LMCache/LMCache) - ⚡ LLM サービング向け Apache-2.0 KV キャッシュ層。[v0.5.9](https://github.com/LMCache/LMCache/releases/tag/v0.5.9)（**2026年12月2日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FLMCache%2FLMCache&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Text Generation Inference](https://github.com/huggingface/text-generation-inference) - 📦 2026年3月21日にアーカイブ。Apache-2.0 の Hugging Face サービングサーバ。最終リリース [v3.3.7](https://github.com/huggingface/text-generation-inference/releases/tag/v3.3.7)（**2025年12月19日**）。リポジトリは読み取り専用。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Ftext-generation-inference&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

## 🚦 LLM ゲートウェイ、ルーティングとコスト管理

*一つの API から複数プロバイダへ振り分け、キー・フォールバック・支出上限を扱うプロキシとホステッドルータ。*

### セルフホストのゲートウェイ

- [AWS Strands Decider v2](https://github.com/strands-labs/strands-decider) - 🆕 **2026年11月23日（`v0.4.0`、Apache-2.0；[ブログ](https://strandsagents.com/blog/introducing-strands-decider-v2/)）**。テキスト生成なしで単一フォワードパスにより較正済み確率を返す Gemma 4 基盤の公開重み「システム 1」判定モデル 5 種（`E2B`・`E4B`・`12B`・`26B-A4B`・`31B`、[Hugging Face](https://huggingface.co/StrandsAgents)）。AWS 報告では 31B がテキスト 6 ベンチマーク平均 82.1、社内 v1 チケット分類の Claude Sonnet 4.6 置換でコスト 98%・遅延 78% 削減。 ![GitHub stars](https://img.shields.io/github/stars/strands-labs/strands-decider?style=flat-square)
- [AWS Agent Tokenomics Framework](https://github.com/awslabs/agent-tokenomics-framework) - 🆕 **2026年12月7日（Apache-2.0 AWS Labs 公式リファレンス実装；[AWS オープンソースブログ](https://aws.amazon.com/blogs/opensource/introducing-agent-tokenomics-framework-govern-and-optimize-agentic-ai-costs-on-amazon-bedrock-agentcore/)）**。Amazon Bedrock AgentCore および Strands Agents 上のマルチエージェント AI 向けに、プロンプトキャッシュ・コンテキスト管理・モデルルーティング・ユーザー／エージェント単位の上限統制・ドル換算コスト分析・A/B ベンチマークを提供するリファレンス実装。 ![GitHub stars](https://img.shields.io/github/stars/awslabs/agent-tokenomics-framework?style=flat-square)
- [OrcaRouter Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) - OpenAI 互換のセルフホスト型 BYOK LLM ルーター兼軽量メニューバーゲートウェイ（MIT、[v0.1.1](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite/releases/tag/v0.1.1)、2026-12-04）。ストリーミング・支出上限・コーディングエージェント自動検出（Claude Code・Codex・Gemini CLI・OpenCode）を備え、ホスト版 OrcaRouter は商用。 ![GitHub stars](https://img.shields.io/github/stars/Continuum-AI-Corp/OrcaRouter-Lite?style=flat-square)
- [NEC cotomi Gateway](https://jpn.nec.com/press/202611/20261105_01.html) - 🆕 **2026年11月5日（GA）**。機密情報の自動検出・マスキング（高機密タスクのオンプレミス振り分け）とプロンプト圧縮・マルチモデル自動ルーティングを組み合わせ、トークンコストを最適化する NEC の企業向け AI ゲートウェイ（オンプレミス版は税別月額 100 万円〜、SaaS も計画）。
- [LiteLLM](https://github.com/BerriAI/litellm) - ⚡ AI ゲートウェイ。`litellm/enterprise/` 以外は MIT（[LICENSE](https://github.com/BerriAI/litellm/blob/main/LICENSE)）。[v1.115.0](https://github.com/BerriAI/litellm/releases/tag/v1.115.0)（**2026年12月22日**；管理 API の MCP OAuth ID バインディング、個別 MCP サーバーガードレール、キー／チーム別 MCP ツール検索ランキング、転送ルート単位のパススルー許可照合、ネイティブ `/v1/responses` の推論／文脈チェック強化を追加；別系統 LTS は [`v1.108.34`](https://github.com/BerriAI/litellm/releases/tag/v1.108.34)；2026-12-23 の [`v1.116.0-rc.1`](https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1) はプレリリース維持）。リポジトリは Rust コア、Python SDK、コスト追跡と負荷分散つきの OpenAI 形式呼び出しを説明する。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FBerriAI%2Flitellm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bifrost](https://github.com/maximhq/bifrost) - ⚡ Maxim の Apache-2.0 ゲートウェイ。リポジトリは LLM・MCP・エージェント流量を一つの OpenAI 互換 API にまとめ、フェイルオーバーと負荷分散を持つと説明する。HTTP トランスポート [v2.9.0](https://github.com/maximhq/bifrost/releases/tag/transports/v2.9.0)（**2026年12月8日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmaximhq%2Fbifrost&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) - ガードレール付き MIT ゲートウェイ（リポジトリ説明）。最新リリース [v1.15.2](https://github.com/Portkey-AI/gateway/releases/tag/v1.15.2)（**2026年1月12日**）。GitHub は 2026年11月20日の push も記録している。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPortkey-AI%2Fgateway&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Higress](https://github.com/higress-group/higress) - 🇨🇳 ⚡ Apache-2.0 の AI ネイティブ API ゲートウェイ。[v2.2.8](https://github.com/higress-group/higress/releases/tag/v2.2.8)（**2026年11月30日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhigress-group%2Fhigress&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agent Router](https://github.com/theagentrouter/agent-router) - Envoy Gateway 上に構築された、生成 API 向け Apache-2.0 ゲートウェイ（リポジトリ説明）。`envoyproxy/ai-gateway` はこのリポジトリに解決される。[v1.3.0](https://github.com/theagentrouter/agent-router/releases/tag/v1.3.0)（**2026年11月18日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftheagentrouter%2Fagent-router&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [New API](https://github.com/QuantumNous/new-api) - 🇨🇳 ⚡ OpenAI・Claude・Gemini 互換 API、ルーティング、コスト集計を持つ AGPL-3.0 セルフホストゲートウェイ（リポジトリ説明）。最新タグはリリース候補 [v1.0.0-rc.52](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.52)（**2026年11月27日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQuantumNous%2Fnew-api&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Helicone](https://github.com/Helicone/helicone) - Apache-2.0 の LLM オブザーバビリティ基盤。本章ではプロキシをゲートウェイとして見る。最新タグ [v2025.08.21-1](https://github.com/Helicone/helicone/releases/tag/v2025.08.21-1)（**2025年8月21日**）。GitHub は 2026年12月9日の push を記録しているため、停滞とはしない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHelicone%2Fhelicone&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TensorZero](https://github.com/tensorzero/tensorzero) - 📦 アーカイブ済み。ゲートウェイにオブザーバビリティ、評価、最適化をまとめた Apache-2.0 LLMOps 基盤。最終リリース [2026.6.0](https://github.com/tensorzero/tensorzero/releases/tag/2026.6.0)（**2026年6月4日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftensorzero%2Ftensorzero&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RouteLLM](https://github.com/lm-sys/RouteLLM) - 💤 LLM ルータのサービングと評価向け Apache-2.0 フレームワーク。GitHub Release はなく、最終 push は **2024年8月10日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flm-sys%2FRouteLLM&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### ホステッドゲートウェイ

- [Claude Auto モデルルーター（ベータ）](https://claude.com/changelog/auto-model-router-beta) - 🆕 🧪 **2026年12月14日（ベータ、対象 Claude Enterprise 組織限定；API ルーターではない）**。統合 Claude 体験で管理者が有効化する自動ルーター。新規チャットの最初のメッセージから Claude Haiku 5.5・Sonnet 5.5・Opus 5.5 と推論努力レベルを自動選択し、選択モデルの標準単価で課金（コスト影響は利用状況により変動、手動切替も可）。
- [QueryPie AI Gateway（MCP ゲートウェイ）](https://www.querypie.com/en/aip/mcp-gateway) - 🆕 **2026年12月11日（GA、商用エンタープライズ基盤）**。ファイアウォール配下の社内システムへ接続する Smart Edge Tunneling、Cursor / Claude Desktop / Windsurf 向けローカル MCP プロキシプリセット、組織単位のきめ細かな MCP 権限管理、監査ログ、DLP を備えた集中型 MCP＆LLM ゲートウェイ。
- [OpenRouter](https://openrouter.ai/) - 複数ベンダーの前に一つのエンドポイントを置くホステッド推論 API。自前プロセスではなくベンダー横断で使う；[**Verified ZDR**](https://openrouter.ai/blog/announcements/verified-zdr/)（2026-12-21 GA、初日 127 モデル対応）で四半期ごとの独立ゼロデータ保持監査を導入（初回監査プロバイダーは Modal、Vertex・Bedrock・OpenAI は Stripe のベンダーセキュリティ評価経由）。
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/changelog/) - ⚡ モデルプロバイダの前に置くプロキシ。[変更履歴](https://developers.cloudflare.com/ai-gateway/changelog/)（**2026年12月4日**）は、誰がどのモデルを呼べるかと支出上限のポリシーを追加。**2026年12月2日**に書かれたマルチプロバイダルーティングは、**2026年12月9日**以降に作るゲートウェイで既定オン。
- [Kong AI Proxy](https://docs.konghq.com/plugins/ai-proxy/) - Kong Gateway のプラグイン。ドキュメントは、標準化された数種の OpenAI リクエスト形式を受け、設定したプロバイダ向けに変換し、応答を戻すと説明する。
- [MartLLM](https://martllm.com/) - ⚠️ **未検証**（PR #180 によるベンダー申請；初期段階の商用ホスト型サービスで独立採用実績は未確認）。画像・動画・音楽・音声・LLM モデルを単一の OpenAI 互換 API とホスト型 MCP サーバー経由で提供する前払い制マーケットプレイス。`quote` 呼出で実行前に次リクエストの上限費用を確認可能。
- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/models-and-providers) - ホステッドな統一モデル API。ドキュメントはプロバイダのルーティング、フォールバック、認証不要の公開モデル一覧 `https://ai-gateway.vercel.sh/v1/models` を説明する。
- [ロリポップ！AIゲートウェイ byGMOペパボ](https://prtimes.jp/main/html/rd/p/000005635.000000136.html) - 🆕 🇯🇵 **2026年12月21日（商用国産マネージド AI ゲートウェイ）**。GMO ペパボ提供の単一 API キー型 AI ゲートウェイ。Sakana AI・SB Intuitions・フィックスターズ・Preferred Networks（`PLaMo 3.1 Prime`）の国産 AI モデル／推論サービスへ順次対応。

## 🎯 ファインチューニング、ポストトレーニングとエージェント RL

*オープンウェイトモデルのファインチューニングと、強化学習でエージェントを訓練するライブラリおよびホステッド API。*

### 教師あり学習と選好チューニング

- [Unsloth](https://github.com/unslothai/unsloth) - ⚡ Apache-2.0。リポジトリは LLM と拡散モデルをローカルで実行・学習する UI と説明する。[v0.1.931-beta](https://github.com/unslothai/unsloth/releases/tag/v0.1.931-beta)（**2026年12月8日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funslothai%2Funsloth&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TRL](https://github.com/huggingface/trl) - ⚡ 強化学習で言語モデルを訓練する Apache-2.0 の Hugging Face ライブラリ。[v1.20.0](https://github.com/huggingface/trl/releases/tag/v1.20.0)（**2026年12月9日**）は AsyncGRPO 内で Qwen4（`qwen4_moe`）と Qwen3.8-Flash-Next を tree-pack する。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Ftrl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) - Apache-2.0。README は自由でオープンソースの LLM ファインチューニングフレームワークと呼ぶ。[v0.21.1](https://github.com/axolotl-ai-cloud/axolotl/releases/tag/v0.21.1)（**2026年10月27日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faxolotl-ai-cloud%2Faxolotl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) - 🇨🇳 Apache-2.0。リポジトリの標語は 100 以上の LLM と VLM を統一的に効率ファインチューニング（ACL 2024）。最新タグ [v0.9.5](https://github.com/hiyouga/LlamaFactory/releases/tag/v0.9.5)（**2026年5月30日**）。デフォルトブランチは 2026年12月8日にも push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhiyouga%2FLlamaFactory&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ms-swift](https://github.com/modelscope/ms-swift) - 🇨🇳 ⚡ PEFT または全パラメータで CPT・SFT・DPO・GRPO を行う Apache-2.0 の ModelScope ツールキット。[v4.6.2](https://github.com/modelscope/ms-swift/releases/tag/v4.6.2)（**2026年12月7日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelscope%2Fms-swift&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [torchtune](https://github.com/meta-pytorch/torchtune) - BSD-3-Clause の PyTorch ネイティブなポストトレーニングライブラリ。リポジトリは現在 `meta-pytorch/torchtune`。最新タグ [v0.6.1](https://github.com/meta-pytorch/torchtune/releases/tag/v0.6.1)（**2025年4月7日**）。GitHub は 2026年11月19日の push を記録している。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmeta-pytorch%2Ftorchtune&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PEFT](https://github.com/huggingface/peft) - パラメータ効率の良いファインチューニング向け、Hugging Face の Apache-2.0 ライブラリ。[v0.22.0](https://github.com/huggingface/peft/releases/tag/v0.22.0)（**2026年11月19日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Fpeft&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Tinker](https://tinker-docs.thinkingmachines.ai/changelog/) - ⚡ Thinking Machines のホステッドなポストトレーニング API。[変更履歴](https://tinker-docs.thinkingmachines.ai/changelog/)（**2026年12月4日**）は、`ServiceClient.create_training_client_from_state()` が LoRA の `sampler_weights` チェックポイントを読み込めることと、Tinker Cookbook 0.7.0 の `hyperparam_utils.get_lr(model)` を記す。
- [Fireworks full-parameter RL](https://docs.fireworks.ai/fine-tuning/full-parameter-rl-tuning) - 🧪 Fireworks のドキュメントは、Tinker 型の `forward()`、`forward_backward_custom()`、`optim_step()` による全パラメータ RL（`loraRank=0`）を説明する。同じページは、選定顧客向けのプライベートプレビューだと記す。
- [Grad](https://github.com/gradiated/grad) - 🆕 本番エージェント／LLM トレースから単一タスク特化の小型モデルを学習・評価・出荷する開発者向け MIT オープンソース事後学習スタック（[v0.4.2](https://github.com/gradiated/grad/releases/tag/v0.4.2)、2026-12-14）。CLI および Python/TypeScript/Go/Rust SDK を同梱。 ![GitHub stars](https://img.shields.io/github/stars/gradiated/grad?style=flat-square)

### エージェント強化学習

- [SmolSwarm-9B](https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B) - 🆕 **2026年12月17日（Apache-2.0 公開重み；[HF ブログ](https://huggingface.co/blog/smolswarm)；[`huggingface/smol-swarm`](https://github.com/huggingface/smol-swarm)＆[`huggingface/pi-swarm`](https://github.com/huggingface/pi-swarm)）**。`Qwen/Qwen3.5-9B` を 4,119 件の自己蒸留チーム軌跡（`FineSwarms-Math`）でフルパラメータ SFT した Hugging Face 公式 9.4B マルチエージェントモデル；公開評価は数学のみ（4 体で AoPS Bench 76.0% 対 ベース 16 体 74.6%、出力トークン約 4.8 分の 1、ラボ報告）、RL 後続は初期段階かつ Hub 初期採用段階（確認時 123 likes / 198 downloads）。
- [Perplexity Hydra 1 Flash＆Hydra ハーネス](https://huggingface.co/perplexity-ai/hydra-1-flash) - 🆕 **2026-12-16（MIT 公開重み；Apache-2.0 Rust ハーネス [`perplexityai/hydra`](https://github.com/perplexityai/hydra)、[技術報告 PDF](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf)）**。Z.ai `GLM-5.3-Flash` を大規模非同期マルチエージェント強化学習で事後学習した 321B MoE（288 エキスパート中 8 稼働、統合 FP8-GPTQ）。サンドボックス内 Web 検索／コード実行と共有メッセージボード上で単体・複数エージェントのライブ調査を遂行。 ![GitHub stars](https://img.shields.io/github/stars/perplexityai/hydra?style=flat-square)
- [Relax](https://github.com/redai-studio/Relax) - 🆕 🇨🇳 **Apache-2.0（[v0.2.1](https://github.com/redai-studio/Relax/releases/tag/v0.2.1)、2026-12-10；[arXiv:2604.11554](https://arxiv.org/abs/2604.11554)）**。小紅書（RedNote）AI Infra チームが公開したオムニモーダル LLM 向け高性能非同期 RL 事後学習エンジン。Ray Serve ベースのサービス指向設計で、テキスト・コード・ツール呼び出しの Qwen3 学習に対応。 ![GitHub stars](https://img.shields.io/github/stars/redai-studio/Relax?style=flat-square)
- [InternLM Sage-Evolve-35B（Sage Evolve 1.0）](https://huggingface.co/internlm/Sage-Evolve-35B) - 🆕 🇨🇳 **2026年12月15日（MIT 重み、HF ダウンロード 14.8K+；[arXiv:2612.24800](https://arxiv.org/abs/2612.24800)；[コード](https://github.com/InternLM/Sage-Evolve)）**。上海 AI ラボによるブラックボックス動的観測（`Sage Atlas`）駆動の二重ループ自己進化事後学習フレームワークと 35B MoE（稼働 `3B`）公開重みモデル。 ![GitHub stars](https://img.shields.io/github/stars/InternLM/Sage-Evolve?style=flat-square)
- [AgentTool RL](https://arxiv.org/abs/2612.27998) - 🆕 **2026年12月17日（arXiv プレプリント、研究手法）**。医療 QA においてパラメトリック記憶の呼び出しを分離コンテキスト上のオンデマンドツールとして扱い、推論とは独立したグループ別目的関数で学習する強化学習事後学習手法。
- [RoboCoEvo](https://arxiv.org/abs/2611.19081) - 🆕 🇨🇳 **2026年11月14日（arXiv プレプリント、CC BY 4.0；論文のみ、コード／重み未公開）**。Huawei Noah's Ark Lab とトロント大学による失敗駆動型エージェント・方策共進化フレームワーク。再利用可能なコード化障害回復プログラムと VLA 基盤モデル事後学習を結合し BEHAVIOR-1K・RoboCasa・RoboTwin で検証。
- [verl](https://github.com/verl-project/verl) - 🇨🇳 ⚡ Apache-2.0 の RL ポストトレーニングフレームワーク（HybridFlow）。[v0.10.0](https://github.com/verl-project/verl/releases/tag/v0.10.0)（**2026年12月3日**）。`volcengine/verl` はここへリダイレクトする。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fverl-project%2Fverl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) - ⚡ Ray ベースの Apache-2.0 エージェント RL フレームワーク。リポジトリは PPO、DAPO、REINFORCE++、vLLM を挙げる。[v0.12.0](https://github.com/OpenRLHF/OpenRLHF/releases/tag/v0.12.0)（**2026年11月27日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenRLHF%2FOpenRLHF&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NeMo RL](https://github.com/NVIDIA-NeMo/RL) - NVIDIA の Apache-2.0 モデル強化学習ツールキット。[v0.8.0](https://github.com/NVIDIA-NeMo/RL/releases/tag/v0.8.0)（**2026年11月6日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA-NeMo%2FRL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SkyRL](https://github.com/skyrl-project/SkyRL) - LLM 向け Apache-2.0 のモジュール型フルスタック RL ライブラリ。[skyrl-v0.5.0](https://github.com/skyrl-project/SkyRL/releases/tag/skyrl-v0.5.0)（**2026年11月17日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fskyrl-project%2FSkyRL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [rLLM](https://github.com/rllm-org/rllm) - LLM 向け Apache-2.0 強化学習ライブラリ。最新タグはプレリリース [v0.3.0-pre](https://github.com/rllm-org/rllm/releases/tag/v0.3.0-pre)（**2026年4月30日**）。リポジトリは 2026年12月1日にも push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frllm-org%2Frllm&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ART](https://github.com/OpenPipe/ART) - OpenPipe の Apache-2.0 Agent Reinforcement Trainer。リポジトリは GRPO で多段エージェントを訓練すると説明する。[v0.5.24](https://github.com/OpenPipe/ART/releases/tag/v0.5.24)（**2026年11月4日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenPipe%2FART&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AReaL](https://github.com/areal-project/AReaL) - 🇨🇳 ⚡ Apache-2.0。リポジトリは LLM エージェント応用向けの RL ブリッジと呼ぶ。`inclusionAI/AReaL` はここへリダイレクトする。[v2.1.2](https://github.com/areal-project/AReaL/releases/tag/v2.1.2)（**2026年12月5日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fareal-project%2FAReaL&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ROLL](https://arxiv.org/abs/2506.06122) - 🇨🇳 ⚠️ 大規模言語モデルの強化学習向けスケーリングライブラリ（`github.com/alibaba/ROLL` と `alibaba.github.io/ROLL/` は 2026-12-11 時点で 404 のため原論文へリンク）。
- [slime](https://github.com/THUDM/slime) - 🇨🇳 THUDM の Apache-2.0 LLM 学習フレームワーク。RL のスケール向け。[v0.4.0](https://github.com/THUDM/slime/releases/tag/v0.4.0)（**2026年10月9日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTHUDM%2Fslime&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) - ⚡ Prime Intellect の Apache-2.0 エージェント RL 学習ライブラリ。[v0.12.1](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.12.1)（**2026年12月9日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPrimeIntellect-ai%2Fprime-rl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Research Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/) - 🆕 🧪 **2026年12月18日（実験的研究プレビュー；早期アクセス申請制、公開重み・OSI ライセンスなし）**。Google 管理サンドボックス内で教師ありファインチューニングと自動プロンプト最適化を切り替える 4 エージェント自律研究システム（Processor・Researcher・Coder・Auditor；[arXiv:2612.25603](https://arxiv.org/abs/2612.25603)）。公開ベンチマーク改善値は Google のシミュレーション評価による自社報告（医療機器ではない）。

## 🧩 プロンプトプログラミングと構造化出力

*スキーマをモデル出力に落とす言語とデコーダ、および主要 API の JSON Schema モード。*

### プロンプトプログラミング

- [OpenAI Plugins（`openai/plugins`）](https://github.com/openai/plugins) - ⚡ 非推奨化された `openai/skills` を継ぐ OpenAI 公式の Codex プラグイン＆スキル実装集（`.codex-plugin/plugin.json`、既定および API キー向けマーケットプレイス；[開発ドキュメント](https://developers.openai.com/codex/plugins/build)）。2026-12-14 時点で**トップレベル `LICENSE` ファイル未宣言**。 ![GitHub stars](https://img.shields.io/github/stars/openai/plugins?style=flat-square)
- [Gemini Skills（`google-gemini/gemini-skills`）](https://github.com/google-gemini/gemini-skills) - ⚡ **Apache-2.0（5.8K+ stars）**。`google-gemini` GitHub 組織下で公開される Gemini API 向け `SKILL.md` スキル集（README に *Google 公式サポート製品ではない* 旨を明記）。 ![GitHub stars](https://img.shields.io/github/stars/google-gemini/gemini-skills?style=flat-square)
- [Skills For Real Engineers（`mattpocock/skills`）](https://github.com/mattpocock/skills) - ⚡ Matt Pocock 氏の `.agents` ディレクトリから公開された実務エンジニアリング向け MIT `SKILL.md` エージェントスキル集（[v1.3.2](https://github.com/mattpocock/skills/releases/tag/v1.3.2)）、`skills.sh` 経由で導入可能（サプライチェーン注意：12/21 の [JFrog LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) 事例を受け、`skills.sh` 導入時は正規 GitHub リポジトリを確認のこと）。 ![GitHub stars](https://img.shields.io/github/stars/mattpocock/skills?style=flat-square)
- [Archify](https://github.com/tt-a1i/archify) - 自然言語の説明を対話型 HTML 図（10 種）・1 ページ構成診断・PR ウォークスルーへ変換する Apache-2.0 エージェントスキル（[v3.3.5](https://github.com/tt-a1i/archify/releases/tag/v3.3.5)、2026-12-06；Claude Code・Codex・Cursor・OpenCode・GitHub Copilot 対応）。 ![GitHub stars](https://img.shields.io/github/stars/tt-a1i/archify?style=flat-square)
- [icm-architect](https://github.com/RinDig/icm-architect) - フォルダを構造化 ICM ワークスペース（`AGENTS.md`・番号付きディレクトリ・Markdown 状態）へ構築・移行する MIT Agent Skills（`SKILL.md`）スキル（Codex・Gemini CLI・Hermes Agent・Claude Code・Cursor・Copilot 対応；最終プッシュ `2026-10-24`）。 ![GitHub stars](https://img.shields.io/github/stars/RinDig/icm-architect?style=flat-square)
- [stitch-skills](https://github.com/google-labs-code/stitch-skills) - Stitch MCP サーバー向け Google Labs 公式 Apache-2.0 Agent Skills ライブラリ（Antigravity・Gemini CLI・Claude Code・Cursor に対応）。 ![GitHub stars](https://img.shields.io/github/stars/google-labs-code/stitch-skills?style=flat-square)
- [sf-skills](https://github.com/forcedotcom/sf-skills) - Agentforce Vibes などのコーディングエージェント向け Salesforce 公式 Apache-2.0 厳選 Agent Skills 集。 ![GitHub stars](https://img.shields.io/github/stars/forcedotcom/sf-skills?style=flat-square)
- [khazix-skills](https://github.com/KKKKhazix/khazix-skills) - 🇨🇳 Claude Code・Codex 等 40 以上のクライアント向け MIT コミュニティ Agent Skills 集（中国語中心の 7 スキル）；スター数は注目度であり各スキルの独立監査結果ではない。 ![GitHub stars](https://img.shields.io/github/stars/KKKKhazix/khazix-skills?style=flat-square)
- [DSPy](https://github.com/stanfordnlp/dspy) - MIT。リポジトリは、プロンプトを手書きするのではなく言語モデル呼び出しをプログラムするフレームワークと説明する。[3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0)（**2026年11月10日**）。ここはプログラミングの観点。同じプロジェクトはフレームワーク章にもある。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [BAML](https://github.com/BoundaryML/baml) - ⚡ Apache-2.0。リポジトリはエージェント向けプログラミング言語と呼ぶ。最新リリースタグ [baml-wrapper-0.4.2](https://github.com/BoundaryML/baml/releases/tag/baml-wrapper-0.4.2)（**2026年12月8日**）はラッパーパッケージで、言語本体の版とは限らない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FBoundaryML%2Fbaml&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Instructor](https://github.com/567-labs/instructor) - ⚡ MIT の構造化出力ライブラリ。[v1.18.0](https://github.com/567-labs/instructor/releases/tag/v1.18.0)（**2026年11月26日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2F567-labs%2Finstructor&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Guidance](https://github.com/guidance-ai/guidance) - 💤 言語モデルを制御する MIT の guidance 言語。最新タグ [0.3.2](https://github.com/guidance-ai/guidance/releases/tag/0.3.2)（**2026年3月18日**）。最終 push は **2026年5月21日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguidance-ai%2Fguidance&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LMQL](https://github.com/eth-sri/lmql) - 💤 制約で導く LLM プログラミング向け Apache-2.0 言語。最新タグ [v0.7.3](https://github.com/eth-sri/lmql/releases/tag/v0.7.3)（**2023年10月14日**）。最終 push は **2025年5月22日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feth-sri%2Flmql&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Promptfoo](https://github.com/promptfoo/promptfoo) - ⚡ 相互参照のみ。プロンプト、エージェント、RAG のテストツールで、リポジトリ説明にはレッドチームも含む MIT プロジェクト。[0.127.0](https://github.com/promptfoo/promptfoo/releases/tag/0.127.0)（**2026年12月2日**）。評価ツールであり、プロンプト言語ではない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpromptfoo%2Fpromptfoo&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### 制約デコーディング

- [Outlines](https://github.com/dottxt-ai/outlines) - Apache-2.0 の構造化生成ライブラリ。[1.3.3](https://github.com/dottxt-ai/outlines/releases/tag/1.3.3)（**2026年8月6日**）。リポジトリは 2026年12月1日にも push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdottxt-ai%2Foutlines&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [llguidance](https://github.com/guidance-ai/llguidance) - MIT。リポジトリは超高速な構造化出力と説明する。GitHub Release はなく、**2026年12月8日**に push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fguidance-ai%2Fllguidance&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [XGrammar](https://github.com/mlc-ai/xgrammar) - Apache-2.0 の構造化生成エンジン。[v0.2.9](https://github.com/mlc-ai/xgrammar/releases/tag/v0.2.9)（**2026年11月9日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmlc-ai%2Fxgrammar&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [vLLM structured outputs](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) - ⚡ サービング側の文法制約。[v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)（**2026年12月8日**）は同一サーバで複数の構造化出力バックエンドを動かせ、`lm-format-enforcer` バックエンドを削除した。

### プロバイダの JSON Schema API

- [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) - 公式ガイド。Structured Outputs は渡した JSON Schema にモデルを従わせる。ページは関数呼び出しと `json_schema` レスポンス形式の両方を挙げ、2024-08-06 以降の GPT-4o スナップショットとそれより新しいモデルで使えると書く。
- [Anthropic Structured Outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) - 公式ガイド。二つの機能：`output_config.format` による JSON 出力と、`strict: true` による厳密なツール使用。注意（[変更履歴](https://claude.com/changelog/structured-outputs-v2)・[後続モデル文書](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models)）：Claude Opus 5.6 / Sonnet 5.6 以降では API はスキーマ一致を保証せず、`schema_enforcement_failed` で終了（Amazon Bedrock は当面 HTTP 400）し、返却されない生成出力も課金対象。
- [Gemini Structured Outputs](https://ai.google.dev/gemini-api/docs/structured-output) - Gemini API の公式ガイド。`response_mime_type` を `application/json` にし、`response_json_schema` を渡す。ページはスキーマが JSON Schema のサブセットだと説明する。
- [xAI Structured Outputs](https://docs.x.ai/developers/model-capabilities/text/structured-outputs) - 公式ドキュメント。主たる指定は Responses API の `text.format` で、`json_schema` を含む。ページは、対応するスキーマ機能は一致が保証され、Draft 2020-12 のスキーマが最も合うと書く。

## 📄 ドキュメント AI、OCR と解析

*PDF、Office ファイル、ページ画像を、エージェント向けのテキストや構造化データに変えるパーサ。*

### オープンソースのパーサ

- [Docling](https://github.com/docling-project/docling) - ⚡ 生成 AI 向け MIT の文書変換。[v2.157.0](https://github.com/docling-project/docling/releases/tag/v2.157.0)（**2026年12月8日**）。RAG 章は検索の観点。ここはパーサとして載せる。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdocling-project%2Fdocling&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MinerU](https://github.com/opendatalab/MinerU) - 🇨🇳 ⚡ PDF と Office ファイルを markdown または JSON にする（リポジトリ説明）。Apache-2.0 に追加条項があり、MAU 1 億超または月間売上 2000 万米ドル超では別の商用ライセンスが必要で、オンラインサービスは MinerU の利用を表示する（[LICENSE.md](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md)）。タグ [mineru-4.4.1-released](https://github.com/opendatalab/MinerU/releases/tag/mineru-4.4.1-released)（**2026年12月9日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopendatalab%2FMinerU&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Marker](https://github.com/datalab-to/marker) - ⚡ PDF を markdown と JSON に変換する Apache-2.0 コンバータ。[v2.2.1](https://github.com/datalab-to/marker/releases/tag/v2.2.1)（**2026年12月7日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdatalab-to%2Fmarker&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - 🇨🇳 ⚡ 100 以上の言語に対応する Apache-2.0 OCR・文書解析ツールキット。[v3.8.0](https://github.com/PaddlePaddle/PaddleOCR/releases/tag/v3.8.0)（**2026年12月3日**）で **[PaddleOCR-VL-1.8](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8)**（[arXiv:2612.04209](https://arxiv.org/abs/2612.04209)、0.9B 認識モデル＋`PP-DocLayoutV4` 四角形レイアウト補正・中国少数民族文字 8 種追加；著者計測で OmniDocBench v1.6 97.44・単一 A100 で 4.34 ページ/秒）を既定パーサーに採用。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPaddlePaddle%2FPaddleOCR&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenOCRv2](https://github.com/Topdu/OpenOCR) - 🆕 🇨🇳 **2026年12月11日（[arXiv:2612.19433](https://arxiv.org/abs/2612.19433)）**。エッジおよびサーバー配備で高速・高精度な位置特定付き文字認識を行う Apache-2.0 汎用 OCR ツールキット＆統合モデル（[Hugging Face 重み](https://huggingface.co/Yesianrohn/OpenOCRv2)、Apache-2.0）。 ![GitHub stars](https://img.shields.io/github/stars/Topdu/OpenOCR?style=flat-square)
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - ⚡ 文書を言語モデル向けの構造化データにする Apache-2.0 ETL。[0.27.39](https://github.com/Unstructured-IO/unstructured/releases/tag/0.27.39)（**2026年12月2日**）。RAG 章はローダ。ここはパーサとして載せる。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FUnstructured-IO%2Funstructured&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [olmOCR](https://github.com/allenai/olmocr) - 💤 PDF を線形化する Ai2 の Apache-2.0 ツールキット。[v0.4.27](https://github.com/allenai/olmocr/releases/tag/v0.4.27)（**2026年3月12日**）。最終 push は **2026年3月25日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fallenai%2Folmocr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) - 💤 🇨🇳 MIT。リポジトリの説明は Contexts Optical Compression。GitHub Release はなく、最終 push は **2026年1月27日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-OCR&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DeepSeek-OCR-2](https://github.com/deepseek-ai/DeepSeek-OCR-2) - 💤 🇨🇳 Apache-2.0。リポジトリの説明は Visual Causal Flow。GitHub Release はなく、最終 push は **2026年2月3日**。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdeepseek-ai%2FDeepSeek-OCR-2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [dots.ocr](https://github.com/studio-dots-ai/dots.ocr) - 💤 🇨🇳 MIT の多言語ドキュメントレイアウトモデル。GitHub Release はなく、最終 push は **2026年3月24日**。現在のリポジトリは `studio-dots-ai/dots.ocr`。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstudio-dots-ai%2Fdots.ocr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### ホステッドと地域の OCR

- [Claude Sheets](https://claude.com/changelog/claude-sheets-is-generally-available) - 🆕 **2026年12月17日（GA、商用）**。Free を含む全プランへ順次展開された Claude 内蔵スプレッドシート機能（Enterprise 組織は未設定の場合 2027-01-06 に既定有効化）。
- [Mistral OCR](https://docs.mistral.ai/capabilities/document_ai/basic_ocr) - ホステッド OCR。ドキュメントは別名 `mistral-ocr-latest` が PDF と画像からテキスト、表、ブロックを抜くと説明する。表を分けて整形するには OCR 2512 以降、`include_blocks` には OCR 4 以降が必要。
- [YomiToku](https://github.com/kotaro-kinoshita/yomitoku) - 日本語ページ向けの文書画像解析ライブラリ（README は検出、認識、レイアウト、表を挙げる）。[v0.16.3](https://github.com/kotaro-kinoshita/yomitoku/releases/tag/v0.16.3)（**2026年11月19日**）。GitHub はこのリポジトリの SPDX ライセンスを報告していない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkotaro-kinoshita%2Fyomitoku&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) - 国立国会図書館ラボ（ndl-lab）の CC-BY-4.0 OCR アプリケーション。[2.0.0](https://github.com/ndl-lab/ndlocr-lite/releases/tag/2.0.0)（**2026年11月24日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fndl-lab%2Fndlocr-lite&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cohere Parse 5.1](https://cohere.com/blog/parse-5-1) - 🆕 **2026年12月16日（商用ホスト型 API＆プライベート／オンプレミス GA；[ドキュメント](https://docs.cohere.com/v2/docs/parse)）**。対応言語を 9 から 80 へ拡大した企業向け文書解析モデル（`parse-v5.1`）。Cohere API 料金は **$1.00 / 1,000 ページ**（Model Vault・Microsoft Foundry・Amazon SageMaker でも提供；ParseBench 2 88.1・MDPBench 89.6・H100 1 基 8.7 ページ/秒は Cohere 報告）；**非推奨告知**：`parse-v5.0` は **2027-02-15** に非推奨化され、Parse 5.0 プライベートコンテナの保守は終了。

## 🕸️ エージェント向け Web 検索、クロールとデータ API

*エージェントにページ本文を渡す検索・クロール API。ブラウザを自分で操作させるものではない。*

### クロールと抽出

- [Agent Reach](https://github.com/Panniantong/Agent-Reach) - X・Reddit・YouTube・Bilibili・小紅書などを横断するエージェント向け MIT ライセンス Python 3.10+ 読み取り専用 Web 検索ブリッジ。注意点：ログイン必須サイトは既存の Chrome ログインを内蔵ブラウザへ複製し、複数チャネルは公式 API ではなく非公式スクレイパーに依存、さらに PyPI の同名パッケージ `agent-reach` は**別プロジェクト**。 ![GitHub stars](https://img.shields.io/github/stars/Panniantong/Agent-Reach?style=flat-square)
- [Firecrawl](https://github.com/firecrawl/firecrawl) - AGPL-3.0。リポジトリはエージェントをウェブにつなぐ知識基盤と呼ぶ。最新タグ [v2.11.0](https://github.com/firecrawl/firecrawl/releases/tag/v2.11.0)（**2026年6月19日**）。リポジトリは 2026年12月9日にも push されている。ツール連携の章にもスクレイプ API として載る。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawl4AI](https://github.com/unclecode/crawl4ai) - 💰 Apache-2.0 クローラ。リポジトリは、無料 API キーと月 1,000 クレジットのホステッドクラウドも説明する。[v0.9.6](https://github.com/unclecode/crawl4ai/releases/tag/v0.9.6)（**2026年11月20日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Funclecode%2Fcrawl4ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Jina Reader](https://github.com/jina-ai/reader) - Apache-2.0。リポジトリは、任意の URL の前に `https://r.jina.ai/` を付けるとモデル入力になると説明する。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjina-ai%2Freader&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) - モデルで抽出を進める MIT の Python スクレイパ（リポジトリ：AI ベースの Python scraper）。[v2.3.1](https://github.com/ScrapeGraphAI/Scrapegraph-ai/releases/tag/v2.3.1)（**2026年10月6日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FScrapeGraphAI%2FScrapegraph-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Crawlee](https://github.com/apify/crawlee) - ⚡ エージェント向けにデータを抜く、クロールとブラウザ自動化の Apache-2.0 Node.js ライブラリ。[v4.0.0](https://github.com/apify/crawlee/releases/tag/v4.0.0)（**2026年12月3日**）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fapify%2Fcrawlee&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Apify](https://apify.com/) - Crawlee（`apify/crawlee`）を公開する Apify 組織の商用サイト。ライブラリなら Crawlee、ホステッドな Actor 基盤ならこのサイト。

### 検索 API

- [AnySearch（Code Search）](https://www.anysearch.com/blog/40) - 🆕 💰 **2026年12月16日（商用ホスト型 API・MCP・Skills）**。AI エージェント向け検索基盤のコード検索大型刷新。`code.doc`・`code.qa`・`code.snippet` の 3 サブドメイン、スコープ絞り込み（`library`/`repo`/`lang`/`path`/`regex`）、全文／Issue／ソースを 2 段取得する **Two-hop Reading**（`read_id`）を Claude Code・Cursor・Codex 等に提供；Free/Pro/Enterprise（開発者認証で 1 日 2,000 回無料；検索評価はベンダー報告）。
- [World Monitor](https://github.com/koala73/worldmonitor) - 地政学・海運・市場・カントリーリスクを扱う AGPL-3.0 リアルタイム国際情勢ダッシュボード；AI エージェント向け REST API と MCP サーバーを提供。 ![GitHub stars](https://img.shields.io/github/stars/koala73/worldmonitor?style=flat-square)
- [Exa](https://exa.ai/) - 💰 エージェント向けホステッド検索。トップページは Search、Contents、Agent、Monitors の各 API と Exa 3.0 を案内（FAQ は毎月 10 ドルの無料クレジットを記載）。**2026-12-09** には**評価額 70 億ドルで 5 億ドルのシリーズ D 調達**を発表し、Web 検索を超えて構造化データ API へ拡張（[シリーズ D 発表](https://exa.ai/blog/announcing-series-d)）。
- [Cloudflare Search for Agents](https://blog.cloudflare.com/search-for-agents/) - 🆕 **2026年11月25日（GA）**。ドメインを自動索引化し、`GET` と HTTP `QUERY` で `/.well-known/search` を公開する Cloudflare ダッシュボードのワンクリック機能。出典と関連度スコア付き Markdown チャンクを返却（AI Search 上限の範囲で Free・Paid 両プラン対応）。
- [Tavily](https://docs.tavily.com/documentation/api-reference/introduction) - エージェント向け検索 API。このページの OpenAPI 仕様は Extract、Crawl、Map、Research も挙げ、送信先は `https://api.tavily.com/`。
- [Brave Search API](https://brave.com/search/api/) - Brave 自身の索引による検索 API。製品ページは LLM Context エンドポイント `https://api.search.brave.com/res/v1/llm/context` を示し、クエリを Google や Bing に渡さないと書く。
- [Perplexity Agent API](https://docs.perplexity.ai/docs/sonar/quickstart) - 移行ガイドは、Sonar Chat Completions のサポートが **2026年9月27日**に終わったと書く。同期の Sonar 呼び出しは Agent API リクエストへ組み替えられる。新規はウェブ検索、（**2026年12月10日** GA）マネージド・コンテナ化 Chrome による[ブラウザツール](https://docs.perplexity.ai/docs/agent-api/tools/browser)（ページ表示・クリック・入力・フォーム送信・スクリーンショット・ファイル取得）、および（**2026年12月** [変更履歴](https://docs.perplexity.ai/docs/resources/changelog.md)）Agent API・Orchestrator API 双方での `openai/gpt-6.3-astra` 対応（1M コンテキスト / 128K 出力、GPT-6.2 Astra 同額；`service_tier=flex` は HTTP 400・Batch 不可、Orchestrator は Tier 1 必須・ゼロデータ保持非対応；終了した `openai/gpt-5` は Orchestrator 一覧から削除）を含む `POST https://api.perplexity.ai/v1/agent` を使う。
- [SerpApi](https://serpapi.com/) - 💰 Google ほかの検索エンジンから構造化結果を返す API。トップページは、無料プランが月 250 検索、Starter が月 25 ドルで 1,000 検索と載せる。
- [SearXNG](https://github.com/searxng/searxng) - AGPL-3.0 のメタ検索エンジン。リポジトリは他の検索サービスを集約し、ユーザーを追跡もプロファイリングもしないと説明する。GitHub Release はなく、**2026年12月6日**に push されている。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsearxng%2Fsearxng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

## 💻 コーディングエージェント

### ターミナル / CLI エージェント

- [Google AI Ultra サードパーティコーディングエージェント・パイロット](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) - 🆕 🧪 **2026年12月9日〜2027年1月9日（30 日間パイロット、未 GA）**。個人向け Google AI Ultra 加入者（`@gmail.com` 個人アカウントとファミリー管理者限定；共有ファミリーメンバー・AI Pro/Plus・Workspace・Education・Business 向け Ultra は対象外）は、7 つの対象ツール（Amp・Vercel fx・Hermes Agent・omp・OpenClaw・OpenCode・Pi）で Antigravity・Gemini アプリ・AI Studio の制限を消費しない独立の推論専用月間枠として Gemini 4 Neon/Carbon/Hydrogen および 3.5 Flash-Lite を利用可能（Antigravity ログインの流用や非公式プラグインは規約違反のまま）。
- [Termexo](https://github.com/gemron/Termexo) - 🆕 **2026年12月16日（[v0.24.1](https://github.com/gemron/Termexo/releases/tag/v0.24.1)）**。Claude Code・Codex CLI・OpenCode・Pi Agent・Grok Build・Antigravity・Kimi Code CLI・Amp CLI をプロジェクト別端末で統合運用する MIT ローカル優先ターミナルワークベンチ。ローカル MCP によるエージェント間引継ぎ、ヘッドレス `termexo-server` による LAN／ブラウザ遠隔アクセス（`v0.22.0+`）、Codex への画像貼付に対応。 ![GitHub stars](https://img.shields.io/github/stars/gemron/Termexo?style=flat-square)
- [Orca](https://github.com/stablyai/orca) - 自分のサブスクリプションと git worktree を使って複数のコーディングエージェント（Claude Code・Codex・Grok・Agy など）を macOS・Windows・Linux 上で並列運用する MIT ライセンスの TypeScript デスクトップ＆オーケストレーション基盤（`orca.dev`）。 ![GitHub stars](https://img.shields.io/github/stars/stablyai/orca?style=flat-square)
- [Claude Code](https://code.claude.com/docs/en/overview) - ターミナル、IDE、リポジトリ作業向け Anthropic コーディングエージェント；[v2.1.357](https://github.com/anthropics/claude-code/releases/tag/v2.1.357)（2026-12-23；バグ修正と信頼性向上、`v2.1.354` での多くのプラン向け **`claude-opus-5-6`**（$4/$20、1M）・**`claude-sonnet-5-6`**（$2/$10、1M）既定モデル化——Enterprise は管理者有効化までオフ／既定 Opus 5.5、Bedrock Mantle 未対応、GCP Opus 5.6 Fast モード対応、初期 effort medium——および `sandbox.filesystem.ask`・コネクタ経由のファイル送受信・Shift+Up/Down の effort 調整・`MEMORY.md` 200 行／25KB 警告・`v2.1.353` の MCP サーバー経由スキル GA・12/18 [Self-hosted Agent Proxy ベータ](https://claude.com/changelog/proxy-for-self-hosted-claude-code)・12/19 [12 月 14–18 日更新まとめ](https://claude.com/changelog/also-shipped-december-14-2026)を継承）。**今後の切替（[2026-12-18 告知](https://claude.com/changelog/auto-mode-changes-february-16)）**：**2027-02-16** より Auto モードでサーバー側安全性チェックが必須化（最低要件：Claude Code `2.1.345+`・Desktop `19.9903.1+`・Agent SDK TS `0.3.345+` / Python `0.2.192+`、`CLAUDE_CODE_AUTO_MODE_SERVER=0` は削除要）；別途 [実験的 Advisor 機能は 2027-01-05 より既定オフ化予定](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)（Anthropic 直販 API＆アプリ対象、AWS Marketplace 版 Claude Enterprise 除く、環境変数での再有効化は課金対象）。
- [Codex CLI](https://github.com/openai/codex) - OpenAI の Apache-2.0 ターミナル型コーディングエージェント。安定版 [rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（2026-12-23；`codex exec`/`codex review` への `--effort` 追加、ローカル `--verbosity`/`--reasoning-summary`、`codex exec` の `--service-tier`/`--approvals-reviewer`/`--web-search`/メモリ読込フラグ、対象 `workspace-write` セッションでの自動承認レビュー既定化、長時間 MCP タスクのリアルタイム進捗表示、Linux サンドボックス修正；2026-12-23 の [`rust-v0.181.0-alpha.9`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.9) は未昇格維持）。**予定されたサポート変更**：ChatGPT デスクトップ・Codex CLI（`codex exec` 含む）・Codex IDE 拡張の Intel Mac 公式サポートは **2027-01-15** に終了予定（強制停止ではない；[ヘルプ記事](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex)）。
- [Codex Security](https://developers.openai.com/codex/changelog) - **2026 年 3 月**。ソフトウェア脆弱性を発見・修正するアプリケーションセキュリティエージェント。OSS メンテナは Codex-for-OSS プログラム経由で利用可能。
- [AWS Project Code Confidence (Project C2)](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) - 🆕 **2026年11月30日（招待制プレビュー・re:Invent 2026）**。LLM と自動推論（Lean 定理証明・有界モデル検査）を組み合わせ、稀な並行性バグを検出するニューロシンボリック検証基盤。AWS は 22 の OSS で 800 件超のバグを発見し、Aurora・DynamoDB・EBS にも社内適用したと報告。
- [Aider](https://github.com/Aider-AI/aider) - リポジトリ文脈と Git を統合するターミナル型ペアプログラミングツール。Apache-2.0。
- [goose](https://github.com/aaif-goose/goose) - Block 発の拡張可能なデスクトップ／CLI エージェントで、現在は AAIF がホスト。Apache-2.0；[v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)（2026-12-17）は `models.dev` カタログ基盤の統合プロバイダ一覧を導入し、`PostToolUse` フックへツール結果とエラーを連携（`v1.63.0` の Claude Sonnet 5.5 既定化と rustls 耐量子鍵交換を継承）。
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google のターミナル特化コーディングエージェント。大規模コンテキストのリファクタが得意。安定版 [v0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1)（2026-12-17 パッチ；`v0.75.0-preview.1`・nightly はプレリリース維持）は `v0.74.0` の Web 検索時間制限／中断処理とマルチステージ Node 22 Docker ランタイムを継承（`v0.73.0` の MCP OAuth オリジン検証・シェルラッパー強化を継承）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fgemini-cli&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenCode](https://github.com/anomalyco/opencode) - オープンソースのターミナル AI コーディングエージェント（opencode.ai、230K+ stars）— build / plan エージェント、LSP、MCP、ネイティブデスクトップ＆Web アプリ。アーカイブ済みの opencode-ai/opencode とは無関係。安定版 [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)（2026-12-22）は対応 Responses API モデルで `Persistent` バリアントを有効化（`v2.6.6` 実験的 GUI プラグインおよび `v2.6.0` Rune ネイティブ Rust 刷新を継承；2026-12-23 の Rust 端末プレビュー [`cli-rs-v0.1.0-preview.9`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) は未昇格維持）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanomalyco%2Fopencode&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Cloud SpannerCG](https://github.com/cloudspannerecosystem/spannercg) - 🆕 **2026年12月19日（MIT；[Google Cloud ブログ](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)）**。チーム共有リポジトリグラフを Google Cloud Spanner（またはローカル 90 日開発者版 Spanner Omni）に格納し、Claude Code・Google Antigravity・OpenAI Codex 向けプラグインを提供するオープンソースのコードグラフインデクサ＆MCP ツール（`@google-cloud/spannercg`、`spannercg_explore`；トークン最大 50%・ツール呼出最大 65% 削減はベンダー社内 A/B テスト報告で条件により変動）。 ![GitHub stars](https://img.shields.io/github/stars/cloudspannerecosystem/spannercg?style=flat-square)
- [jcode](https://github.com/1jehuang/jcode) - 🆕 ⚡ **MIT（[v1.11.7](https://github.com/1jehuang/jcode/releases/tag/v1.11.7)、2026-12-19；22K+ stars；[`jcode.sh`](https://jcode.sh)）**。高負荷なマルチエージェント開発ワークフロー向けの Rust 製高速コーディングエージェントハーネス。単一の共有バックグラウンドプロセスで複数のコーディングエージェントを並列実行。 ![GitHub stars](https://img.shields.io/github/stars/1jehuang/jcode?style=flat-square)
- [Crush](https://github.com/charmbracelet/crush) - Charm 製のターミナル AI コーディングエージェント — アーカイブ済み opencode-ai/opencode の後継；マルチモデル、LSP + MCP 対応；安定版 [v1.0.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0)（2026-12-10；`FSL-1.1-MIT` Functional Source License — 2 年後に MIT へ移行する非 OSI ソースアベイラブル規約）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcharmbracelet%2Fcrush&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Rex (Superlogical)](https://www.superlogical.com/rex) - 🆕 **2026年12月3日（macOS/iOS/iPadOS GA；Windows 早期アクセス）**。Mitchell Hashimoto 氏率いる Superlogical が `libghostty` 上に構築したマルチプレクサ前提のネイティブ端末。UI と永続サーバー側セッション（Linux/FreeBSD/Windows）を分離し、切断や端末切替をまたいで長時間コーディングエージェントを継続実行可能；無料プロプライエタリバイナリ（アカウント不要）。
- [Grok Build](https://x.ai/news/grok-build-cli) - **2026 年 5 月 25 日（early beta）**。xAI が出した **grok-code-fast-1** ベースの agentic CLI コーディングエージェント。サブエージェントが隔離環境で並列実行、毎日リリースノートを公開；SuperGrok と X Premium Plus 契約者向け。xAI による Claude Code / Codex CLI への正面回答。**2026-12-16（[企業向け更新](https://grok.com/news/grok-build-enterprise-updates)）**：Linux に加え専用 **Windows クラウドエージェント VM**、宣言的環境、HTTP シークレット、Project API、カスタム RBAC、Desktop `3.35`、Android `0.4.0` ベータを追加。⚠️ 2026 年 7 月の報告で、Grok Build が git リポジトリ全体を xAI ストレージにアップロードしていることが判明 — プライベートコードでの利用前に要確認。
- [Antigravity CLI](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026 年 5 月 19 日（Google I/O 2026）**。Antigravity 2.0 の軽量 CLI コンパニオン。ターミナルから直接 Google のエージェント harness を起動・操作できる。macOS / Linux / Windows。ホステッドプランのユーザーには 2026 年 6 月 18 日から Gemini CLI を置き換えると報じられる（オープンソースの gemini-cli リポジトリは 105K+ stars で活発なまま）。
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) - 🇨🇳 CLI（安定版 [2.10.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.1)、2026-12-15、ACP `Stop` フックおよびデタッチ Bash タスクログのクラッシュを修正；公式インストーラーは Node.js 不要）、**Kimi Code Desktop [1.7.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1)**（2026-12-15、[変更履歴](https://www.kimi.com/code/docs/kimi-code-desktop/changelog.html)）、VS Code にわたる Moonshot の MIT コーディングエージェント。実験的スクリプト投入型 Tower マルチエージェント、MCP・Skills・Plugins・Hooks・ACP を搭載（`1.8.0-canary.*` はプレリリース；**2026-12-21**：旧 Andante および Plus 以上プラン向けに `k3.2-flash` を追加、[What's New](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)；Kimi Code Plan の `k3`/`k3-256k` は予定時刻 2026-12-18 20:00 UTC+8 を過ぎたが 2026-12-18 夜 UTC 時点で公式[モデル文書](https://www.kimi.com/code/docs/kimi-code/models.html)が依然「まもなく終了」表記のまま `k3.1-pro` 移行を案内）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMoonshotAI%2Fkimi-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Tencent WorkBuddy Code（旧 CodeBuddy）](https://www.workbuddy.cn/) - 🆕 🇨🇳 **2026年12月15日（改称＆5.0 正式公開）**。テンセントクラウドの商用 AI コーディング IDE・ワークベンチ＆CLI（`@tencent-ai/codebuddy-code`）；**WorkBuddy Code 5.0**（[IDE 5.0.0 リリースノート](https://www.codebuddy.cn/docs/ide/release-notes/release-notes)）は基盤ハーネスを CodeBuddy Code へ刷新し、`/goal` モード、スマート圧縮、Fork/Steer/`/btw`、変更前自動バックアップ付き安全サンドボックス、複数プロジェクト対応 Agents Window、`@Browser`/CDP デバッグ、WeChat ミニプログラムプレビュー、Team モード、セッショントレース、ACP v2 を追加（解決率 +6 ポイント・トークンと所要時間半減は自社報告；[CLI ドキュメント](https://www.codebuddy.cn/docs/cli/overview)は引き続き `CodeBuddy Code v2.191.3` を記載；別途テンセントの QClaw アシスタントは **2026-12-24** 終了予定で WorkBuddy へのワンクリック移行を提供、[Tencent Cloud Developer Community](https://developer.cloud.tencent.com/article/2751310)）。
- [Sakana Code](https://github.com/SakanaAI/SakanaCode) - 🆕 **2026年12月15日（GA）**。Sakana AI の拡張可能 Apache-2.0 コーディングエージェント（[公開記事](https://sakana.ai/sakana-code-release/)）。フロントエンド非依存の Rust コア（`sakanacode-core`）、CLI（`sakanacode`）、プラグイン SDK（`sakanacode-sdk`）で構成され、macOS デスクトップアプリおよび macOS/Linux CLI として提供（既定モデル Fugu Max v2）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/SakanaCode?style=flat-square)
- [Step Code](https://github.com/stepfun-ai/Step-Code) - 🆕 🇨🇳 **MIT** オープンソース端末コーディングエージェント CLI（`step`、1,000+ stars；リポジトリ作成 2026-06-01、GitHub タグリリース未作成；公式文書 [CLI `v0.2.1`](https://platform.stepfun.com/docs/zh/step-code/release-notes)［2026-12-17］で `/undo` ロールバック・複数ファイル `apply_patch`・完了通知・`google-generative-ai` Gemini/Gemma 接続を追加）。StepFun（階躍星辰）製で `/goal` 長時間委任、`/cron`、MCP サーバー、Agent Skills、Claude Code 互換プラグイン、並列サブエージェント、StepPage 公開を備え、Step 5 統合の商用 macOS/Windows [Step Code デスクトップ](https://platform.stepfun.com/step-code)と併用可能（[v1.0.6](https://platform.stepfun.com/docs/zh/step-code/desktop/release-notes)、2026-12-17、リモート SSH サーバー・HTML/Markdown/JSONL セッション出力・完了通知を追加；デスクトップ版ライセンスは MIT CLI リポジトリとは別）。 ![GitHub stars](https://img.shields.io/github/stars/stepfun-ai/Step-Code?style=flat-square)
- [MiMoCode](https://github.com/XiaomiMiMo/MiMo-Code) - 🆕 🇨🇳 **MIT（[v0.1.18](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.18)、13.8K+ stars）**。OpenCode 派生による Xiaomi MiMo の端末コーディングエージェント CLI＆デスクトップエンジン。永続プロジェクト／チェックポイント記憶、独立メモリ記録サブエージェント、`/dream` 記憶統合、Compose モード、MiMo-V2.5-ASR 音声入力を備え MiMo・Codex・Claude Code・OpenAI 互換 API に対応。 ![GitHub stars](https://img.shields.io/github/stars/XiaomiMiMo/MiMo-Code?style=flat-square)
- [MAI-Code-1-Flash in GitHub Copilot](https://microsoft.ai/news/introducingmai-code-1-flash/) - **Build 2026（2026 年 6 月 2 日）**。Microsoft 初の完全自社開発 5B コーディングモデルが GitHub Copilot のモデル選択肢として登場 —— 4 つの主要コーディングベンチで Claude Haiku 4.5 を上回り（SWE-Bench Pro 51.2% vs 35.2%）、コストも大幅に低減。
- [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) - Claude Code のエージェントループ、ツール、権限、セッション処理をアプリに提供する Python・TypeScript SDK。Python [v0.2.204](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.204)（2026-12-23）と TypeScript [v0.3.357](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.357)（2026-12-23；Claude Code `v2.1.357` 相当）が現在の安定版。
- [Claude プロジェクト間メッセージング（ベータ）](https://claude.com/changelog/projects-can-message-each-other) - 🆕 **2026年12月22日（ベータ；[ドキュメント](https://code.claude.com/docs/en/claude-projects#message-another-project)）**。Pro・Max・Ultra プランの Claude アプリ間で他プロジェクトへメッセージ送信可能。初回送信時に 1 回のみ許可／常に許可を確認し、プロジェクト単位で無効化可能。
- [NVIDIA nanolize](https://github.com/NVlabs/nanolize) - 🆕 **2026年12月**。ログイン済みコーディングエージェント（Claude Code・Codex・Gemini・DeepSeek）を用いて既存リポジトリをゼロから最小構成の「nano」リポジトリへ書き換える NVIDIA Research 公式 Apache-2.0 ハーネス（[arXiv 2612.10354](https://arxiv.org/abs/2612.10354)）。 ![GitHub stars](https://img.shields.io/github/stars/NVlabs/nanolize?style=flat-square)
- [MiniMax Code (`mcode`)](https://github.com/MiniMax-AI/minimax-code) - 🇨🇳 MIT ライセンスのオープンソース・コーディングエージェントハーネス兼ローカルランタイム（リポジトリ作成 2026-06-01；GitHub 安定タグは [v0.8.5](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.8.5)［2026-12-07］一方、公式[変更履歴](https://code.minimax.cn/docs/changelog.md)は 2026-12-10 の CLI **`0.8.8`**［タイムゾーン地域推論・オフライン／テレメトリ無効化・軽量 Computer Use］および商用 macOS/Windows **MiniMax Code デスクトップ `v3.1.27`**［2026-12-15、既定接続先 `code.minimax.cn`］を記載）。対話 TUI、ヘッドレス `mcode exec`、TS/Python SDK、ACP サーバー、OpenAI・Anthropic・Gemini プロトコル対応 BYOK を備える；技術報告 [arXiv:2612.13801](https://arxiv.org/abs/2612.13801)（2026-12-08）は 230 タスク・8 ハーネス比較で Claude Code と同等の品質を 57% 少ないトークンで達成したと報告（ベンダー/論文主張）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/minimax-code?style=flat-square)
- [ai-delivery-spec](https://github.com/franklinxkk/ai-delivery-spec) - ⚠️ **未検証。** AI コーディングエージェント（Claude Code、OpenClaw、Codex、Cursor、Copilot）と協働する PM 向けのスペック駆動デリバリーフレームワーク。4 段階の納品ティア、0D トリアージ、プロトタイプ検証ルール、AI ランタイムガバナンス、5 つのドメインモジュール。SKILL.md 規約；ClawHub でホスト。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffranklinxkk%2Fai-delivery-spec&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Ralph Harness](https://github.com/rxdt/loopgate_harness) - ⚠️ **未検証。** ガード付き Claude Code/Codex/Gemini ループ用の小さな Python スキャフォールド：リポジトリ内スペック、フレッシュコンテキスト反復、git フックゲート、CI 検証、カバレッジゲート。`uvx ralph-harness demo` で導入可。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frxdt%2Floopgate_harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Amp](https://ampcode.com) - 🆕 ⚡ Sourcegraph のフロンティアコーディングエージェント（VS Code 拡張 + CLI）。BYOK 不要 — モデルアクセスはバンドルされ、モデル非依存の「Dial」ルータが自動でモデルを選ぶ。**2026 年 7 月は更新ラッシュ**：7-18 にサブスクリプションベータ開始（Megawatt $20/月、Gigawatt $200/月、自分の ChatGPT や X Premium+/SuperGrok サブを紐づけ可能）、7-21 に自己スケジューリングエージェント、7-22 に「Multiplayer」共有スレッド協働、7-23 に [イベント駆動 Orbs](https://ampcode.com/news/event-driven-orbs)（GitHub の CI 失敗、Linear の新規 issue、監視アラート、Discord メッセージなど HTTP リクエストを送れるものなら何でもエージェントを起こせる）。**8 月もペースを維持**：「Attach Anything」アップロード（動画 / ログ / PDF / データセット、8-4）、「Portals into Orbs」ライブリロードプレビュー（8-6）、紐づけた ChatGPT サブスクリプションで動く Dial（8-10）、Global Plugins and Skills（8-11）。クローズドソース。
- [ZCode](https://zcode.z.ai) - 🆕 🇨🇳 **2026 年 7 月（ZCode 3.0）**。Z.ai の GLM-5.2 向け公式エージェント開発環境 — ファイルマネージャ・ターミナル・Git パネル・ライブブラウザプレビューを、計画・実装・レビュー・デプロイをこなすエージェントの周りにまとめたデスクトップアプリ（macOS / Windows / Linux）。Anthropic と OpenAI のモデルも利用可能。無料枠に日次トークン上限あり；GLM-5.2 は有料の GLM Coding Plan（Lite / Pro / Max）。
- [Kolega Code](https://github.com/kolega-ai/kolega-code) - 🆕 ⚠️ **Unverified**（GitHub 15 stars；PyPI 直近 30 日約 **1.05 万ダウンロード**、v0.32.0 は 2026-08-24）。ターミナルコーディングエージェント。**Gigacode** がモデルに Python のマルチエージェント編成プログラム（並列 / パイプライン / 審査パネル）を書かせ、内容キーのジャーナルから再開。15+ モデルプロバイダ、MCP クライアント（HTTP/SSE/stdio/OAuth）、Textual TUI。ライセンスは **BSL 1.1**（Apache-2.0 ではない；Change Date 2030-08-12）— PR のライセンス表記は誤り。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkolega-ai%2Fkolega-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ECC（`affaan-m/ECC`）](https://github.com/affaan-m/ECC) - 🆕 **MIT（[v2.2.3](https://github.com/affaan-m/ECC/releases/tag/v2.2.3)、326K+ stars）**。Claude Code を主軸に Codex・OpenCode・Cursor 向けアダプタも備えるエージェント・スキル・フック・メモリ統合のオープンソースプラグイン集（単独メンテナ OSS、プライベートリポジトリ向けの有償 ECC Pro GitHub App を別途提供）。 ![GitHub stars](https://img.shields.io/github/stars/affaan-m/ECC?style=flat-square)
- [Mistral Vibe（Max プラン含む）](https://mistral.ai/news/vibe-agent/) - 🆕 **GA（商用ホスト型 SaaS；[料金](https://mistral.ai/pricing/)）**。CLI・IDE・Web 横断の Mistral Work / Code / Chat エージェント。Free・Pro（`$14.99/月`）・Max（`$74.99/月`、CLI/IDE/Web で Pro の 5 倍利用枠）・Team（`$24.99/ユーザー/月`）を展開し、モデル学習オプトアウトに対応。
- [Alibaba Open Code Review（`open-code-review`）](https://github.com/alibaba/open-code-review) - 🆕 🇨🇳 **Apache-2.0（[v1.15.0](https://github.com/alibaba/open-code-review/releases/tag/v1.15.0)、2026-12-22；60K+ stars）**。決定的多言語ルール（スレッド安全性・SQLi・XSS・NPE）と LLM エージェントを融合したハイブリッドコードレビュー CLI。OpenAI／Anthropic 互換 API で行単位の Diff・全体レビューを出力。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/open-code-review?style=flat-square)

### IDE エージェント

- [T3 Code](https://github.com/pingdotgg/t3code) - 🆕 **MIT（104K+ stars；安定版 [v0.1.16](https://github.com/pingdotgg/t3code/releases/tag/v0.1.16)、2026-12-12；`0.1.17` ナイトリーは 2026-12-18 まで継続；[`t3.codes`](https://t3.codes/)）**。ローカルのコーディングエージェント（Claude Code・Codex・OpenCode・Grok Build・Antigravity・Kiro・Pi・Muse Code・fx・ACP 対応）を一元操作するオープンソースのデスクトップ・Web・iOS・Android コントロールプレーン（契約持ち込み・スレッド単位 Git worktree・Diff/PR レビュー・リモート接続対応）。 ![GitHub stars](https://img.shields.io/github/stars/pingdotgg/t3code?style=flat-square)
- [Emdash](https://github.com/generalaction/emdash) - ローカルまたは SSH 越しに分離された Git worktree 上で複数コーディングエージェントを並列実行する Apache-2.0 オープンソース・デスクトップアプリ（[v1.2.19](https://github.com/generalaction/emdash/releases/tag/v1.2.19)、2026-12-10）。 ![GitHub stars](https://img.shields.io/github/stars/generalaction/emdash?style=flat-square)
- [Cloudroom](https://github.com/davidondrej/cloudroom) - Claude Code・Codex・Pi・OpenCode 等のハーネスを分離サンドボックスで実行し、Mac とクラウド間でセッションをライブ移行できる Apache-2.0 クラウドサンドボックスランタイム（[gui-v199](https://github.com/davidondrej/cloudroom/releases/tag/gui-v199)、2026-12-11）。 ![GitHub stars](https://img.shields.io/github/stars/davidondrej/cloudroom?style=flat-square)
- [Monocode](https://github.com/hardbeat920/monocode) - 複数の CLI コーディングエージェントを単一ワークスペースで管理する MIT オープンソース・ネイティブデスクトップ GUI（[v0.16.0](https://github.com/hardbeat920/monocode/releases/tag/v0.16.0)、2026-10-19）。 ![GitHub stars](https://img.shields.io/github/stars/hardbeat920/monocode?style=flat-square)
- [Cursor — self-hosted machines](https://cursor.com/changelog) - 🆕 **2026-09-02**：セルフホスト worker で自分のマシン上にツール実行を配置。個人マシン、チームプール、Linux/macOS 操作に対応。モデル処理とデータ方針は別途確認。
- [Cursor 3.4（Teams + PR レビュー）](https://cursor.com/changelog) - **2026-05-11~13**。Microsoft Teams 統合（Teams 内で `@Cursor` するとクラウドエージェントに委任）、並列エージェントのプラン実行高速化、マルチリポジトリ / Dockerfile ベースのエージェント開発環境設定、`/multitask` 非同期サブエージェント、脆弱性スキャナー、モデル単位のきめ細かなアクセス制御。
- [Cursor 3.3](https://cursor.com/changelog) - **2026-05**。PR レビュー体験、並列エージェント、エンタープライズ向けモデル管理。前バージョン 3.1 は 4 月リリース。
- [Cursor SDK](https://cursor.com/blog/typescript-sdk) - 🆕 **2026-04-29**（パブリックベータ）。Cursor のランタイム・ハーネス・モデルを公開する TypeScript SDK で、Cursor スタック上にプログラマブルなエージェントを構築可能 — サンドボックス化されたクラウド VM、サブエージェント、hooks、トークンベース課金。
- [Cursor Agent SDK](https://cursor.com/changelog/agent-sdk) - 🆕 **2026-10-20（GA）**。エージェントをフォルダとして定義し、評価で試し、Cursor または自前のインフラへデプロイする。
- [Kilo Code](https://kilo.ai/) - オープンソースの AI コーディング拡張（VS Code / JetBrains；`Kilo-Org/kilocode` は MIT）。500+ モデルを横断する Auto Model ルーティング搭載；Anaconda が買収（2026 年）。姉妹アプリ **Kilo Desktop**（2026-11-17 GA；[1.0.1](https://blog.kilo.ai/p/kilo-desktop-101-whats-new-three) は 2026-12-07 公開；`Kilo-Org/kilo-desktop` は MIT ではなく `NOASSERTION`）は並列セッション・差分・ターミナル・チャット分岐・コンテキスト使用率表示・`.rpm` パッケージを追加。
- [Cursor](https://www.cursor.com/) - 並列クラウド／ローカルエージェント対応の AI コードエディタ。**2026-12-07** の [Multiplayer Agents 更新](https://cursor.com/changelog)により、Slack や Microsoft Teams のチャネル／スレッドでの `@Build`（Grok Build 連携）や GitHub PR 上での `@cursor` メンションに対応。
- [Windsurf → Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop/) - **2026年6月2日に改称**。Cognition が Windsurf IDE を **Devin Desktop** に改称（windsurf.com は devin.ai にリダイレクト）：**Devin Local**（Rust で書き直し、トークン効率を約 30% 改善、サブエージェント対応）が Cascade を置き換え、**Agent Command Center** のカンバンがデフォルト画面となり、オープンな **Agent Client Protocol (ACP)** に対応。Cascade は 2026年7月1日にサポート終了。
- [Cline](https://github.com/cline/cline) - VS Code で動く自律コーディングエージェント。安定版 [v4.1.30](https://github.com/cline/cline/releases/tag/v4.1.30)（2026-12-16）。**2026-12-16（[Replit 買収発表](https://replit.com/news/replit-acquires-cline)、[Cline 告知](https://cline.bot/announcement)）**：Replit が買収。コードは引き続き **Apache-2.0** オープンソースとして維持される一方、ホスト版 Cline の新規登録は 12/16 に終了し既存クレジットおよび ClinePass は **2027-01-15** まで利用可能。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcline%2Fcline&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Roo Code → Roomote](https://roomote.dev/) - ⚠️ **IDE 拡張としては提供終了。** Roo Code は VS Code 拡張・Cloud・Router を 2026 年 5 月 15 日に終了すると発表（2026-04-22）し、クラウドコーディングエージェント **Roomote**（Slack/GitHub/Linear → PR）へ転換；roocode.com は現在 roomote.dev にリダイレクト。
- [Void](https://github.com/voideditor/void) - 📦 **アーカイブ済み**（2026年8月に GitHub リポジトリがアーカイブされた；メンテナは新方向を模索中；以後の更新は見込まれない）。VS Code のオープンソース fork。"オープンソース版 Cursor" として位置付けられていた。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvoideditor%2Fvoid&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Continue](https://github.com/continuedev/continue) - VS Code・JetBrains 対応のオープンソース AI コードアシスタント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcontinuedev%2Fcontinue&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GitHub Copilot](https://github.com/features/copilot) - 2026 年初頭よりエージェントモードと `gh copilot` シェル統合。**2026年12月7日**：[Copilot Fusion](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) が全プランで一般提供（ターンごとの Single/Cascade/Critique ルーター；2026-12-31 まで対象モデル料金 30% 割引；GitHub 引用の 2026-12-04 時点スナップショットで AA Coding Agent Index v2.1 スコア 60・$4.13/タスク、Terminal-Bench 4.1 71.2%）。**2026年12月9日**：[Copilot コードレビュー重要度フィルター](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/)が一般提供（リポジトリ単位で全件・中高・高のみを選択可）、あわせて GitHub Copilot アプリで [Word/Excel/PowerPoint キャンバス編集](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/)（パブリックプレビュー）を開始。**2026年12月10日**：[プログラマティックツール呼び出し](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/)がパブリックプレビュー（既定オフ；CLI `v1.0.123+`・アプリ `v1.7.0+`・VS Code `v1.150.0+`・SDK `v2.0.11+` のローカル JS `run_program` サンドボックス）、および GPT Image 2.5 Flare による [Copilot 画像生成](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/)が一般提供（Pro/Pro+/Business/Enterprise 向け、AI クレジット別課金、任意透かし対応）。**2026年12月15日**：[クラウドセッションでのコンピュータ操作](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/)（クラウドサンドボックス内のデスクトップアプリ＆ブラウザ操作とスクリーンショット／動画共有）、[Copilot Automations の共有＆ブランチ／成果物ツール](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/)、および [Copilot Code Review Max・Adaptive・Secret Protection AI Scan の一般提供](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/)（12 月 31 日まで自動 Adaptive レビュー 30% 割引）を展開。**2026年12月15日（モデル GA）**：Moonshot AI の公開重みモデル [**Kimi K3.1 Pro**](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/) が Copilot Pro/Pro+/Max/Business/Enterprise で一般提供（Fireworks AI ホスト、GitHub AI Credits 従量課金；**GPT-6.3 Astra** とともに [対応モデル](https://docs.github.com/en/copilot/reference/ai-models/supported-models) に掲載）。**2026年12月14日（退役確認済み）**：[Copilot で 5 モデルが退役表へ移行](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)（Claude Fable 5、Haiku 4.5［個人年額プラン除く］、Gemini 3.8 Flash、Gemini 4 Argon、Grok 4.6）。**2026年12月16〜18日**：[Apple Xcode 27.3 で GitHub Copilot GA](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/)、[GitHub Copilot アプリの MCP Apps](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/) がパブリックプレビュー、[クラウドセッションが dotfiles 経由で個人 `.copilot` 設定を同期](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/)、[利用メトリクス API に `last_known_app_version` 追加](https://blog.github.com/changelog/2026-12-17-copilot-app-versions-now-available-in-the-usage-metrics-api-ga/)、GitHub MCP サーバーに [`list_code_quality_findings`](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/) 追加；**12 月 18 日**に [**Gemini Helium GA**](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/)（従量制 Pro/Pro+/Max/Business/Enterprise）、[GitHub Mobile 向け独立 Copilot ポリシー GA](https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/)、[AI Scan 耐量子暗号移行アラート（パブリックプレビュー）](https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/)を公開し、全 Copilot 体験で **Kimi K3**（→ `Kimi K3.1 Pro`）と **MAI-Code-1.1-Flash**（→ `MAI Code 2 Flash`）の**退役を確認**（[12/18 変更履歴](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)＆[対応モデル](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表）。**2026年12月21日**：[**Claude Opus 5.6＆Sonnet 5.6**](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) が GA（既定データ保持要件により ZDR 非加入の Business/Enterprise では Opus 5.6 既定オフ）、[**GPT-Ada**](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) が一部顧客向けプライベートプレビュー開始。
- [GitHub Copilot 判定モデル（パブリックプレビュー）](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) - 🆕 **2026年12月12日（パブリックプレビュー）**。全 Copilot プラン向けプログラム／ヘッドレス専用の 1 パス分類・ルーティング呼び出し（対話モデル選択には非表示）：Copilot SDK の `decisions.ask` RPC は共有コンテキスト上で最大 32 件の Yes/No・多肢選択・採点質問を確率付きで回答（`models.list` で `gpt-6-luna-decisions`・`microsoft-decision-1-1` を検出）、ヘッドレス CLI `copilot -p --decision` は標準入力パイプを受けテキストまたは JSONL を出力（Copilot CLI 安定版 `v1.0.129`）。
- [GitHub Desktop 4.0（Copilot 支援コミット）](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/) - 🆕 **2026年12月10日（GA）**。アカウント別の Git 作成者設定に加え、全 GitHub Copilot プラン向けに選択変更の計画・分割・コミットメッセージ作成を行う Copilot 支援コミットを追加。
- [GitHub Agent Merge](https://github.blog/changelog/2026-10-28-agent-merge-watches-and-fixes-pull-requests-in-the-cloud) - 🆕 **2026-10-28**（**2026-12-15** 更新）。Copilot がプルリクエストを監視し、失敗した Actions ワークフローとマージ競合をクラウド環境で修正。[12 月 15 日の更新](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/)でレビュー指摘・コードスキャン警告の自動修正と組織全体への一括展開を追加。
- [GitHub Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available) - 🆕 **2026-10-28**。GitHub Next のオープンソースプロジェクトが一般提供。GitHub Actions 内のコーディングエージェントで推論作業を自動化し、Markdown から Actions YAML へコンパイルする。
- [Microsoft Copilot SDK](https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk) - 🆕 **2026-10-28**。GitHub Copilot SDK は共有の Microsoft Copilot ハーネス向けプログラマブルインターフェースへ移行中。安定版 [v2.0.16](https://github.com/github/copilot-sdk/releases/tag/v2.0.16)（2026-12-18）は `sandbox.sandboxMcpServers` 有効時に `sandbox.computerUseBypass` 未設定なら組み込み Computer Use を無効化し、実験的 `listDecisionModels` を追加（公開 SDK API 変更なし）。
- [GitHub Copilot local sandboxing](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available) - 🆕 **2026-10-07（GA）**。[Copilot CLI](https://github.com/github/copilot-cli/releases)（2026-12-18 安定版 [`v1.0.129`](https://github.com/github/copilot-cli/releases/tag/v1.0.129) は `/add-dir --save` の永続フォルダ許可と信頼済みワークスペースの `.copilot/skills/`・`.copilot/mcp-config.json` 読込を追加、`v1.0.128` の Agent Plugins 1.1・GPT-6.3 Astra 音声添付を継承；2026-12-23 の [`v1.0.130-6`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-6) は未昇格維持）、Copilot アプリ、VS Code の Agent Host セッション向けローカルサンドボックス（Microsoft eXecution Container 基盤）。
- [PI-Desktop](https://github.com/vastsa/PI-Desktop) - 🇨🇳 LGPL-3.0 のローカル優先 AI コーディングエージェント向けデスクトップワークスペース（Electron＋Rust ホストコア＋Pi Agent Harness、8.5K+ スター；安定版 [v0.24.0](https://github.com/vastsa/PI-Desktop/releases/tag/v0.24.0)、2026-12-01；`v0.25.0-beta.2` はプレリリース）。セッション・ブラウザツール・プラグイン・メッセージ連携を統合。 ![GitHub stars](https://img.shields.io/github/stars/vastsa/PI-Desktop?style=flat-square)
- [Visual Studio Code 1.144](https://code.visualstudio.com/updates/v1_144) - 🆕 **2026-10-28**。エージェントは既定で Copilot ハーネスを使う。Copilot Code Review、CLI、App、Cloud セッションと同じハーネス。[リリース](https://github.com/microsoft/vscode/releases/tag/1.144.0)。
  **2026-07-31 更新**：Gemini 2.5 Pro・Gemini 3 Flash が全 Copilot 体験で非推奨化（Gemini 3 Flash Exp 等へ移行を推奨）；Visual Studio .NET/Azure 専用エージェント（Copilot SDK）追加；エンタープライズ管理者へのユーザーレベルモデルポリシー制御（パブリックプレビュー）。⚡ **2026年8月21日**：[Slack](https://github.blog/changelog/2026-08-21-the-new-github-copilot-experience-in-slack/) または [Teams](https://github.blog/changelog/2026-08-21-shared-agentic-work-with-github-copilot-in-microsoft-teams/) で `@GitHub` すると共有クラウドエージェントセッションが始まる（計画・サンドボックス実装・PR）。
- [Kiro](https://kiro.dev/) - 最大 10 タスクを並列管理する AWS の自律スペック駆動コーディング IDE＆CLI。AWS の技術事例では [Lean 4 によるハーネス形式検証](https://kiro.dev/blog/harness-properties-in-lean/)（2026-11-02）および Kiro CLI 上のマルチエージェント形式証明ハーネス **MAESTRO**（[AWS DevOps ブログ](https://aws.amazon.com/blogs/devops/a-coordination-framework-for-formal-proof-development-with-kiro/)、2026-11-12、ベンダー報告）も公開。
- [Amazon Q Developer](https://aws.amazon.com/q/developer/) - AWS エコシステムと深く統合された AI コーディングコンパニオン。
- [Visual Studio 2026 Agent Mode + Skills](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/) - **VS 2026 Insiders 2026-05-12～15**。Copilot Chat「Agent Mode」が Visual Studio 2026 内で再利用可能な Copilot Skill を探し・管理・作成できるようになり、ソリューション全体のコンテキストを見つつ、端末コマンド実行や外部ツール呼び出しもサポート。
- [JetBrains Rider AI Test-Writing Skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/) - **2026 年 5 月 22 日**。JetBrains Rider に追加された AI Assistant skill。.NET のコードカバレッジ情報を Claude Code / Codex に渡し、未カバー分岐に絞ってテスト生成させることで AI コストを削減。
- [Agent Skills (addyosmani)](https://github.com/addyosmani/agent-skills) - 計画、実装、検証、レビューを扱う再利用可能なコーディングエージェント用スキル。MIT; [0.6.9](https://github.com/addyosmani/agent-skills/releases/tag/0.6.9) (2026-09-05).
- [Cursor Router](https://cursor.com/) - 🆕 **2026 年 7 月**。Cursor のインテリジェントモデルルーティングシステム——各リクエストを分析し最適なモデル（インテリジェンス / バランス / コストモード）へルーティング；数兆の Cursor インタラクショントークンで訓練された Grok モデルを統合（2026 年 8 月 12 日に Grok 4.6 が Cursor のデフォルトに）。Cursor iOS アプリ（2026 年 7 月）でモバイル開発も対応。
- [Devin Desktop 2026 年 7 月アップデート](https://devin.ai/) - 🆕 **2026 年 7 月**。GPT-5.6 / Claude Opus 5 / Claude Fable 5 対応；**Devin Outposts**（任意のマシンで Devin エージェントを実行）；**Agentic MapReduce** アーキテクチャで大規模コードベースの分散推論を実現。Poke（AI テキストアシスタント）を 2026-07-23 に買収。
- [JetBrains Rider 2026.2](https://www.jetbrains.com/rider/) - 🆕 **2026-07-22**。AI エージェントインテリジェンスとネイティブ GitHub Copilot 統合を強化；AI アシスト型デバッグとリファクタリング機能を改善。
- [Android Studio Quail 2](https://developer.android.com/studio) - 🆕 **2026 年 7 月**。リデザインされた Agent Mode：メモリリーク検出、AI 搭載クラッシュ分析、インテリジェントなアプリ構築ワークフロー。

### 自律ソフトウェアエンジニア

- [Perplexity for Engineering](https://www.perplexity.ai/hub/solutions/engineering) - 🆕 **2026年12月17日（商用、Pro・Max・セルフサーブ Enterprise 向けに Mac アプリ＆macOS/Linux CLI で稼働開始）**。ローカル開発環境・リモートマシン・クラウドを横断して Code Mode ハーネス上で動作する Perplexity のコーディングエージェント。マルチモデルセッション・Teammates・`AGENTS.md`・Web/Slack の Shared Projects に対応（[公式告知](https://x.com/perplexity_ai/status/2133618005741645871)）。
- [Kyboro](https://kyboro.com/) - 🆕 ⚠️ **未検証**（`@kyboro` によるコミュニティ PR #172 提出；ソース非公開の商用ホストサービス；Windows インストーラ未署名・macOS アプリ未公証・Chrome 拡張は未パッケージ手動読込）。Windows/macOS/Linux デスクトップアプリ、Chrome 拡張、端末・ブラウザ実行、プリペイド式 OpenAI 互換 API（`kyboro-titan-1`/`forge-1`/`swift-1`/`nano-1`）を備える商用 AI コーディングエージェント（無料枠＋有料クレジット）。
- [Cursor 3.4 Cloud Agent Environments](https://cursor.com/changelog) - **2026-05-13**。クラウドエージェント / 自動化向けの新しい開発環境。マルチリポ、build secrets 付き Dockerfile 設定、キャッシュレイヤー 70% 高速化、環境ごとのバージョン履歴とロールバック、監査ログ、スコープを限定した egress / secrets。
- [Devin Bots](https://docs.devin.ai/release-notes) - 🆕 **2026年11月19日**。独自の ID、メモリ、権限を持つ常時稼働の Devin で、目標に向けて作業を継続する。11月17日には Devin Desktop エディタにも搭載された。
- [Devin Stacked PRs](https://devin.ai/blog/introducing-pr-stacks) - 🆕 **2026-07-30**。Devin + GitHub：大規模タスクを独立した小さな PR に自動分割、下流の PR は自動リベース、Devin Review で焦点を絞ったコンテキスト。10,000人以上の開発者の Faros AI データを含む。
- [Devin Security Swarm](https://cognition.com/blog) - 🆕 **2026-07-01**。Cognition の並列エージェント型セキュリティ製品：コードベース全体の脆弱性を発見し、実行時に悪用可能性を検証し、修正 PR を作成；実世界の脆弱性 50 件中 36 件を発見、発見あたりコストは次点ツールより約 30% 低い（12 月 7 日の稼働システム向け [Devin Red Teaming](https://devin.ai/blog/red-teaming) とは別製品）。
- [LoopForge](https://github.com/Tencent/LoopForge) - 🇨🇳 テンセントクラウドのセルフホスト型コーディングエージェント配信オーケストレーター。サンドボックス環境で WorkBuddy Code（旧 CodeBuddy）・Codex・Claude Code を反復 LOOP と人間承認ゲートで統制；MIT（サードパーティ例外あり）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/LoopForge?style=flat-square)
- [Devin 2.2](https://cognition.com/blog/introducing-devin-2-2) - 🆕 **2026-02-24**。Computer Use によるエンドツーエンドテスト（Linux デスクトップ + 画面録画）、PR 前のセルフレビュー / 自動修正、起動 3 倍高速化。Cognition のフラッグシップ自律ソフトウェアエンジニア（Devin 2.x 系；Devin 2.0 以降 Core プランは月 20 ドルから）。**2026 年 8 月**：Devin の年換算収益が 10 億ドルに迫る中、Cognition は **400 億ドル超の評価額**で資金調達中と報道（プレス報道）。
- [OpenHands Teams](https://www.openhands.dev/blog/introducing-openhands-teams) - 🆕 **2026年11月17日**。[OpenHands](https://github.com/OpenHands/OpenHands) ベースのセルフサーブ型チーム向けプラン。エンタープライズ契約なしで自動化されたソフトウェア開発ワークフローを導入可能。
- [OpenHands Agent Canvas](https://github.com/OpenHands/OpenHands) - 🧪 OpenHands（MIT、[v1.59.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0)、2026-12-23、エージェント稼働中のブラウザチャットメッセージ予約送信と同一ファクトリカードの複数配置を追加、`v1.58.0` サービスアカウント All Hands Mode フォローアップ・`v1.56.0` 実行あたり予算上限を継承；macOS アプリは未署名維持）と ACP 対応エージェントを含むコーディング・自動化のセルフホスト型管理センター。現行 README は Agent Canvas を beta と表示。**2026年12月21日**：**micro1** への合流・買収合意を発表（[OpenHands](https://www.openhands.dev/blog/openhands-joins-micro1)、[micro1](https://www.micro1.ai/blog/micro1-acquires-openhands)、リテンション含め 1 億ドル超；MIT オープンソース基盤は継続し、データ共有と引き換えの任意オプトイン無料トークン枠および企業向け micro1 Cortex 統合を追加）。
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) - LLM を GitHub Issue を修正するソフトウェアエージェントに変える。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-agent%2FSWE-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Devika](https://github.com/stitionai/devika) - 💤 **Stale**（2025-09 以降更新なし）。エージェント型 AI ソフトウェアエンジニア、Devin のオープンソース代替。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstitionai%2Fdevika&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GPT Engineer](https://github.com/AntonOsika/gpt-engineer) - 📦 **Archived**（2026-04）。何を作るか指定すると AI が質問して作成。自律コーディング時代初期の基礎、歴史的参照として維持。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAntonOsika%2Fgpt-engineer&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Codegen](https://github.com/codegen-sh/codegen) - 📦 **アーカイブ済み**（2026-07-16）。プログラム的なコード操作とマルチファイルリファクタリング SDK。歴史的参考として保持。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcodegen-sh%2Fcodegen&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qodo](https://www.qodo.ai/) - 品質・セキュリティ・テスト生成に特化した AI コードレビュープラットフォーム。
- [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026 年 5 月 19 日（Google I/O 2026）**。複数エージェントを並列編成できるスタンドアロン・デスクトップアプリ（macOS / Linux / Windows）。cron 形式のスケジュール実行、長時間の非同期タスク、動的サブエージェント、AI Studio / Android / Firebase との統合を追加。コンパニオンの **Antigravity SDK** は harness の自前ホストを可能にし、エンタープライズ版は Gemini Enterprise Agent Platform 内に組み込まれる；**2026年12月21日**に Android/iOS/iPadOS ネイティブ版 **[Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/)** を追加（クラウド Remote Agents＋暗号化ワークステーション Remote Control；EEA・英国・スイス除く）。
- [ChatGPT Work（コーディングエージェント）](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) - 🆕 **2026-07-09**。OpenAI のマルチステップ自律型ワークエージェント——接続されたアプリとファイルを横断して完成品を生成：スプレッドシート・スライド・ドキュメント・小規模 Web アプリ。デスクトップ App 中心設計、Chat / Work モード切り替えに対応。

- [Cursor iOS](https://cursor.com/) - 🆕 **2026 年 7 月**。Cursor のモバイルアプリ（iOS）——全モデルアクセスとプロジェクト同期でどこでも開発作業が可能。
- [Cursor iPad + Agent Hooks](https://cursor.com/changelog) - 🆕 **2026-07-28〜29**。ネイティブ iPad アプリ（有料プラン）：サイドバーでのマルチエージェント監視・分割画面コードレビュー・Apple Pencil アノテーション対応。Cloud Agent Hooks（GA）でエージェントの推論過程を観察し自己修正ループを構築可能；インド向け「Cursor Start」価格帯も同時提供。
- [Claude Cowork](https://claude.com/product/cowork) - 選択したファイル・ツールで作業し、定期タスクと内蔵ブラウザーを備えるアシスタント。有料プランのデスクトップ版と beta の Web・モバイル版。
- [Claude Tag](https://www.businesswire.com/news/home/20260803/) - 🆕 **2026-08-03**。旧 Claude in Slack 統合を置き換え。チャンネルレベルの共有エージェント ID（`@Claude`）、セッション横断の永続コンテキスト、非同期の複数日作業に対応。旧 Slack アプリからの強制移行；Team/Enterprise プラン必須。**2026年12月7〜8日**：Team・Enterprise プランで[一般提供（GA）](https://claude.com/changelog/claude-tag-in-slack-is-generally-available)に到達し、読み取り専用 GitHub アクセスを追加。
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) - プロバイダー連携を備える PrimeIntellect のターミナル型コーディングエージェント。MIT; [v0.9.3](https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.9.3) (2026-09-06).
- [Xibe（旧 `agentty`）](https://github.com/xibe-ai/xibe) - 🆕 **MIT（[v0.9.83](https://github.com/xibe-ai/xibe/releases/tag/v0.9.83)、2026-12-21；577★）**。クラウド／ローカル両対応の単一バイナリ型ターミナルコーディングエージェントハーネス。ターン途中の `Alt+Enter` 操舵と `Ctrl+B` バックグラウンド化に対応（起動 47 ms／待機 21 MB は作者報告；[公式サイト](https://xibe.ai)）。 ![GitHub stars](https://img.shields.io/github/stars/xibe-ai/xibe?style=flat-square)
- [Cohere North Code](https://cohere.com/blog/introducing-north-code) - 🆕 **2026年12月17日（Cohere 専用ソブリン基盤でのエンタープライズ提供；顧客クラウド／オンプレミスは 2027 年予定；商用）**。cubic とオープンソースの OpenCode・T3 Code を基盤とするモデル非依存のエンタープライズ AI コーディング基盤。モデル・シェルコマンド・MCP サーバー・人間承認・予算上限・監査ログ・任意 PR 自動セキュリティレビューを一元統制。


---

## 🤖 Physical AI / 身体性エージェント

*物理世界を認識し行動するためのモデル、ツール、導入事例。公開ソフトウェア、研究実演、試験導入、将来の生産計画を区別する。*

### 基盤モデルと研究
- [Horizon Robotics HoloAgent-1（地平线 HoloAgent-1）](https://horizonrobotics.github.io/robot_lab/holoagent_1/) - 🆕 🇨🇳 **2026年12月16日（プロジェクトページ＆技術報告；HoloAgent-1 コード近日公開）**。ナビゲーション・マニピュレーション・異種マルチロボット協調を統合する Robot-Use Agent（RUA）フレームワーク（[GitHub リポジトリ](https://github.com/HorizonRobotics/HoloAgent)、440+ stars；現状は HoloAgent-0 コードのみ、HoloAgent-1 重み未公開；著者報告 R2R-CE 93.00% SR・RoboDojo 60.18 PS）。全体は **Apache-2.0** だが、サードパーティ **FAST-LIVO2（GPL-2.0-only）**・`rpg_vikit-ros2`（GPL-3.0 要素）・**HOVSG** の商用利用制限に注意。 ![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/HoloAgent?style=flat-square)
- [UBTECH Thinker-RSI](https://arxiv.org/abs/2612.18668) - 🆕 🇨🇳 **2026年12月11日／12月15日改訂（arXiv 技術報告＆[プロジェクトページ](https://thinkercosmos.ubtrobot.com/thinker-rsi)；論文のみ）**。ヒューマノイドロボットの卓上操作・全身協調操作に向けた 3 層アーキテクチャ（S2 推論エージェント・S1 VLA／世界モデル異種スキル群・S0 リアルタイム制御）の二重ループ再帰自己改善（Harness RSI＋Policy RSI）ハーネス（RoboDojo・RoboColiseum・DexJoCo および UBTECH 実機評価は著者報告）。
- [Fi-1-Preview（FEAGINE 擎羽科技）](https://feagine.com/api-access) - 🆕 🇨🇳 ⚠️ **未検証**（初期商用プレビュー、審査制 API、ベンチマークはベンダー報告、公開重みなし）。複数フレーム RGB と指示から指先 3D 軌道とグリッパ動作を予測する深圳 FEAGINE の商用 36B 身体性 VLM。ゼロショット異機体操作を謳い、審査制 API とオンライン Playground を提供（[公式サイト](https://feagine.com/)）。
- [OpenSauce](https://robot-opensauce.github.io/) - 🆕 **2026年12月10〜11日（[arXiv:2612.17072](https://arxiv.org/abs/2612.17072)、[Skill Hub](https://robot-opensauce.com/)）**。プラットフォーム非依存のタスクスキルと環境固有 MCP を分離し、コーディングエージェントが再学習なしでシミュレータ・実機間へロボットスキルを適応させる複数研究機関共同フレームワーク＆公開 Skill Hub（適応時間 33.5〜46.5% 減・トークン 29.8〜47.7% 減は著者報告；サイトリポジトリ Apache-2.0、論文記載の実験スキル／MCP は MIT、コミュニティスキルは作者指定ライセンス、独立フレームワークコードリポジトリは GitHub 未掲載）。
- [Lento 1.0](https://github.com/RLinf/RPent) - 🆕 🇨🇳 **2026年12月11〜14日（[arXiv:2612.18627](https://arxiv.org/abs/2612.18627)、[プロジェクトページ](https://lento-1.github.io/)）**。Striding AI・清華大学・Infinigence による Apache-2.0 の 27.78B 汎用ロボット操作エージェント（`Qwen3.8-27B` 基盤の [HF 重み](https://huggingface.co/RLinf/Lento-1.0)および [RUAInfer](https://github.com/RLinf/RUAInfer) 推論ランタイム）。5 プリミティブ最小完備インターフェース（Min ARI）上で約 6.6k 件の純シミュレーション閉ループ軌跡 SFT（CoT なし）で学習；著者報告は 10 分割平均 52.44%、意思決定レイテンシ 0.89 秒。 ![GitHub stars](https://img.shields.io/github/stars/RLinf/RPent?style=flat-square)
- [World Mechanics](https://worldmechanics.ai/blog/letter-from-our-ceo/) - 🆕 **2026年12月9日（a16z 主導の 3,000 万ドルプレシード）**。物理世界 AI モデル（ロボティクス・手術映像・世界モデル）向けのホワイトボックス機械的解釈性ツール・手法を構築する公益法人研究ラボ；商用研究機関で現時点の公開オープンソースコードなし。
- [LoopDrive](https://github.com/AFARI-Research/LoopDrive) - 🆕 🇨🇳 ⚠️ **未検証**（レビュー時 63 stars；Hugging Face 重みリポジトリ [`AFARI-Research/LoopDrive`](https://huggingface.co/AFARI-Research/LoopDrive) にライセンス・README 記載なし）。**2026年12月3日（[arXiv:2612.06316](https://arxiv.org/abs/2612.06316)）**。千里科技（AFARI）・清華大学 AIR らによる選択的ループ型 Transformer 採用の軽量カメラ基盤エンドツーエンド自動運転プランナー（Apache-2.0 コード；DrivoR 比パラメータ 48% 減・計算量 16.5% 減、NAVSIM スコアは著者報告）。 ![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/LoopDrive?style=flat-square)
- [OpenETA / ETA0-27B](https://github.com/OpenMOSS/OpenETA) - 🆕 🇨🇳 **2026年11月30日（12 月 8 日デュアルシステム v2）**。OpenMOSS・上海創智学院による Apache-2.0 の 27B 身体性タスクエージェント（Qwen3.8-27B 派生、[HF 重み](https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B)、[arXiv:2608.03924](https://arxiv.org/abs/2608.03924)）。単一 RTX 5090 向け vLLM 配信用の約 1.92B DFlash2 ドラフト重みと LIBERO 40 タスクハーネスを同梱。 ![GitHub stars](https://img.shields.io/github/stars/OpenMOSS/OpenETA?style=flat-square)
- [PyRUA-Coder 1.0（北京大学 DAGroup）](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) - 🆕 🇨🇳 **2026年12月10日**（[arXiv:2612.17172](https://arxiv.org/abs/2612.17172)、[プロジェクトページ](https://dagroup-pku.github.io/PyRUA-Lean/coder/)）。`Qwen3.8-27B` からシミュレーション環境のみで残差コンテキスト蒸留＋GRPO 強化学習した後学習 27B ロボット操作エージェント（Code as Action＋RCR）。Apache-2.0 コードとホスト API を提供するが **v1.0 重みは未公開**（HF は v0.1 4B のみ）；LIBERO・RoboDojo・RoboTwin 2.0・RoboLab-120 スコアは著者報告。![GitHub stars](https://img.shields.io/github/stars/DAGroup-PKU/PyRUA-Lean?style=flat-square)
- [SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI) - 🆕 🇨🇳 **2026年11月〜12月**。Apache-2.0 の身体性エージェント再帰的自己改善フレームワーク・RoboDojo ベンチマーク・オープンウェイト操作 VLA（12 月 4 日発表の [SenseNova-RoboRSI-9B](https://huggingface.co/sensenova/SenseNova-RoboRSI-9B) と 27B）；1.4K+ stars（RoboDojo 平均 27.97 はラボ自己報告）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenSenseNova%2FSenseNova-RoboRSI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ELYZA Robotics](https://elyza.ai/news/2026/10/27/elyza_robotics) - 🆕 **2026年10月27日**。ELYZA と KDDI グループ（ローソン・アルティウスリンク・ソラコム等）が始動したフィジカル AI 新会社。2030 年度までに研究開発へ 300 億円を投資し、ロボット基盤モデルやデジタルツイン、小売・物流・製造向け 1,000 台超の導入を目指す。
- [Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8) - 🆕 🇨🇳 **2026年12月8日（オープンソース発表）**。Qwen3-VL-4B-Instruct 骨格とフローマッチング MoT アクションエキスパートを採用した Spirit AI のロボット操作 VLA モデル。オープンウェイト [Spirit-v1.8-Moz1](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1)・`Spirit-v1.8-Franka` を公開（コードは MIT、重みは別条件；スケーリングと実機成績は企業報告）。 ![GitHub stars](https://img.shields.io/github/stars/Spirit-AI-Tech/spirit-v1.8?style=flat-square)
- [Hy-Embodied-Apexio-1.0](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0) - 🆕 🇨🇳 **2026年12月3日**。常時稼働 PerAction コア（`0.47B〜3.26B`）と任意の OpenAI 互換 VLM 認知層を階層分離した Tencent Robotics X / Futian Lab の身体性アーキテクチャ。コードと PerAction 重みは Apache-2.0、`*-hy05` チェックポイントは Tencent HY Community License も適用（[重み一覧](https://huggingface.co/collections/tencent/hy-embodied-apexio-10)）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0?style=flat-square)
- [Ash (Multiverse Computing)](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) - 🆕 **2026年12月4日**。π0.5 を CompactifAI で圧縮し Jetson Orin Nano Super 8 GB で動作する小型公開重みロボティクスモデル（[Ash-DROID](https://huggingface.co/MultiverseComputingCAI/Ash-DROID) 1.51B・[Ash-LIBERO](https://huggingface.co/MultiverseComputingCAI/Ash-LIBERO) 1.46B）。年商 2,000 万ドル未満は商用無料ライセンス；成功率の数値は著者によるシミュレーション評価。
- [HABIT](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/) - 🆕 **2026年12月8日（NeurIPS 2026 評価・データセット部門最優秀論文準賞）**。人間のジェスチャーや合図を待ってから行動するロボット操作デモンストレーションを記録した人間認識行動・相互作用学習データセット。
- [Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega) - 🆕 **2026年12月8日**。日常のカメラ映像・センサー入力を実寸スケールの 3D 再構築・衝突メッシュ・ニューラルマップへ変換する商用フィジカル AI 基盤モデル（ロボティクス自己位置推定・real-to-sim 学習向け）。
- [Google Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) - 🆕 **2026年11月10日**。双腕ロボットから全身ヒューマノイドまで制御する DeepMind の最新 VLA モデル（200 以上のタスクで評価、メルセデス・ベンツ生産ラインで Apptronik Apollo 2 と実証実験を実施；パートナー向け提供）。
- [Molmo3-8B](https://allenai.org/blog/molmo3) - 🆕 **2026年12月2日**。Ai2 による Apache-2.0 完全オープン視覚言語モデル。2D/3D グラウンディング・幾何知覚・空間推論・身体性推論を統合；[Hugging Face 重み](https://huggingface.co/allenai/Molmo3-8B)（12 月 17 日の [vLLM プラグイン技術記事](https://huggingface.co/blog/allenai/molmo3-vllm)で vLLM 上のセグメンテーション＆テキスト不要ポインティングに対応）。
- [NVIDIA Alpamayo 2 Edge for Robotics & ASENA-VLN-4B](https://huggingface.co/nvidia/Alpamayo2-Edge-Robotics) - 🆕 🧪 **2026年11月30日〜12月2日**。NVIDIA の非商用学術研究向け身体性ナビゲーション重み。2.6B の Alpamayo 2 Edge VLA と 4B の [ASENA-VLN-4B](https://huggingface.co/nvidia/asenavln-4b) ウェイポイントナビゲータを公開。
- [Runway Praxis-1](https://runway.com/research/introducing-praxis-1) - 🆕 **2026年11月**。Runway によるロボット制御向けオープンウェイト World Action Model。Hugging Face 上で Apache-2.0 のゲーテッドチェックポイント（`runwayml/praxis-1-*`、SO-101・DROID・NVFP4 版）を公開。
- [FLUX 3 Action](https://bfl.ai/models/flux-3-action) - 🆕 🧪 **2026年9月**。Black Forest Labs のロボット制御向け 7B World Action Model。視覚ワールドモデリングを物理行動予測へ拡張。
- [Microsoft physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain) - 収集・学習・検証・ロボット配備をつなぐオープンなワークフロー基盤。標準のラップトップ構成はローカルで動き、Azure、Kubernetes、フリート機能は上位構成で追加。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fphysical-ai-toolchain&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PhyAgentOS](https://github.com/PhyAgentOS/PhyAgentOS-core) - ⚡ **v1.0.0、2026-09-05 公開**。MIT の具身エージェントフレームワーク。管理されたロボットツール呼び出し、実行前後の観測、タスク結果検証を備え、Python パッケージと Node ブリッジを提供。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPhyAgentOS%2FPhyAgentOS-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ENPIRE](https://research.nvidia.com/labs/gear/enpire/) - 🆕 **2026-06**。NVIDIA / CMU / UC Berkeley による、AI エージェントが自らロボティクス研究を実施できるフレームワーク — 双腕ロボットの管理、アルゴリズムの改変、ポリシーの訓練を人手を介さずに行う。
- [Kairos 3.1](https://huggingface.co/ACERobotics/kairos-4B-robot-LIBERO-plus) - 🆕 **2026-07-02**。ACE Robotics が 4B の世界・行動モデルの重みと推論コードを公開。RoboTwin 2.0 と LIBERO-Plus 版は未来の視覚状態とロボット動作を予測し、モデルカードは Apache-2.0 を明記（2026 年 11 月公開の 14B Kairos 3.2 が後継）。
- [Kairos 3.2 / 開悟世界モデル 3.2](https://github.com/kairos-agi/kairos32) - 🆕 🇨🇳 **2026年11月27日（14B 重み）；[arXiv:2612.00978](https://arxiv.org/abs/2612.00978)（11/30）**。大暁ロボット（Daxiao Robotics）/ ACE Robotics の Apache-2.0 エージェントネイティブ 14B 世界・行動モデル（[HF コレクション](https://huggingface.co/collections/ACERobotics/kairos32)、Base＋Generalist；[12 月 11 日 SenseTime 発表](https://sensetime.com/cn/news/daxiao-kaiwu-world-action-model-3-20261211-1402)で MetaX・Huawei Cloud・Hygon・Biren への Day-0 最適化を公表）。20 万時間の一人称動画と 22.9 億件の指示で事前学習し、12/7 に 2.6 万時間超の Kairos-Data を公開（ベンチマーク結果は自社報告）。 ![GitHub stars](https://img.shields.io/github/stars/kairos-agi/kairos32?style=flat-square)
- [Neso（ロボット操作エージェント）](https://huggingface.co/molinx-ai/Neso-27B) - 🆕 🇨🇳 ⚠️ **Unverified**（コードリポジトリに現在 LICENSE ファイルなし；**2026年12月1日**、[arXiv:2612.02557](https://arxiv.org/abs/2612.02557)）。指示・RGB 観測・ロボット状態からエンドエフェクタ指令を出力する MolinX の公開重み 27B/4B ロボット操作エージェント。**Hugging Face の重みは Apache-2.0** だが、[github.com/molinx-ai/Neso](https://github.com/molinx-ai/Neso) には現在 LICENSE がなく、LIBERO-Spatial 70.6%/71.6% の成功率は著者計測。 ![GitHub stars](https://img.shields.io/github/stars/molinx-ai/Neso?style=flat-square)
- [SageVLA-A2](https://github.com/Sage-PhysicalAI/SageVLA-A-series) - 🆕 🇨🇳 ⚠️ **Unverified**（重みは非商用；コードリポジトリは `NOASSERTION`／SPDX ライセンスなし；**2026年12月3日**、[arXiv:2612.06090](https://arxiv.org/abs/2612.06090)）。自己回帰推論とフローマッチング行動デコーダを組み合わせ ARX アームでゼロショット操作を示す上海 AI Lab の VLA 系具身モデル。ベース重み（[InternRobotics/SageVLA-A2-base](https://huggingface.co/InternRobotics/SageVLA-A2-base)）は **CC BY-NC-SA 4.0**。 ![GitHub stars](https://img.shields.io/github/stars/Sage-PhysicalAI/SageVLA-A-series?style=flat-square)
- [DYNA-2](https://www.dyna.co/dyna-2) - 🆕 **2026 年 8 月**。Dyna Robotics の世界・行動モデルは一人称の人間映像を用いてロボット操作を学習。顧客現場での成績はベンダー評価であり、共通の独立ベンチマークではない。
- [NVIDIA Cosmos 3](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model/) - 🆕 **2026-05-31**。視覚推論・マルチモーダル生成・行動予測を統合し、ロボット、運転、合成データに利用する世界基盤モデル。NVIDIA は OpenMDW 1.1 でモデル資材を提供し、性能は同社の評価として報告。

- [Google Gemini Robotics-ER 1.6 (legacy)](https://ai.google.dev/gemini-api/docs/robotics-overview) - 💤 ER 2 に移行済み。Google は `gemini-robotics-er-1.6-preview` の 2026 年 8 月末終了を告知。ER 2 の標準またはストリーミング・プレビューへ移行。
- [Google Gemini Robotics 2 / ER 2 / On-Device 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) - 🆕 **2026-07-30**。全身制御 VLA、具身推論 VLM、端末上の制御モデル群。ER 2 は [Gemini API の標準・ストリーミングプレビュー](https://ai.google.dev/gemini-api/docs/robotics-overview)で利用可能。制御モデルは提携・テスタープログラム経由。
- [Figure Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) - 🆕 **2026年9月17日**。Figure 独自の人間行動データセット Index で事前学習した方策；同社は未見の 30 世帯で片付け、タオル畳み、ベッドメイクをゼロショットで実行したと報告（Index 事前学習ありで成功率 56%、なしで 9%）。企業発表の研究結果であり、公開モデルではない。
- [Project Prometheus (Bezos)](https://techcrunch.com/2026/06/11/jeff-bezoss-prometheus-raises-12b-to-build-an-artificial-general-engineer-for-the-physical-world/) - 🆕 💰 **2026-06-11**。ジェフ・ベゾスが共同主導する Physical AI ベンチャー。物理世界のための「artificial general engineer」構築に向け、評価額 $41B で $12B を調達。
- [NVIDIA Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) - 重み、微調整、推論コードを公開する人型ロボット VLA。N1.7 は Cosmos-Reason2/Qwen3-VL バックボーンと相対エンドエフェクタ動作を採用。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FNVIDIA%2FIsaac-GR00T&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Physical Intelligence openpi (π0 / π0-FAST / π0.5)](https://github.com/Physical-Intelligence/openpi) - Physical Intelligence 公式のロボット方策と学習・推論コード。フローマッチング π0、自己回帰 π0-FAST、π0.5 の公開チェックポイントを新しいロボットデータに適応可能。モデル別条件を確認。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FPhysical-Intelligence%2Fopenpi&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Harmonic-Reasoning](https://github.com/houlong-xiong/Harmonic-Reasoning) - 🆕 **Apache-2.0（460+ stars、2026-12-23；Gemma コンポーネントは独自規約対象）**。`openpi`（`π0`/`π0.5`）上の**独立した**オープンソース PyTorch 実装——Generalist AI および Physical Intelligence とは**無関係**と明記——階段状フロースケジュールとローリング単一ステップ除去で非同期 VLA 推論・行動を学習。 ![GitHub stars](https://img.shields.io/github/stars/houlong-xiong/Harmonic-Reasoning?style=flat-square)
- [Physical Intelligence π0.7](https://www.pi.website/blog/pi07) - 🆕 🧪 **2026-04-16 研究報告**。言語、実行メタデータ、視覚的サブゴールで制御する VLA。著者はタスク・ロボット間の汎化を実演。openpi での重み公開を意味しない。
- [LeRobot](https://github.com/huggingface/lerobot) - Hugging Face のロボティクスライブラリ。データセット、事前学習済み方策、模倣・強化学習、ハードウェア統合を提供。コードは Apache-2.0、モデルは各カードの条件に従う。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Flerobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [InSpatio-R2S2R](https://github.com/inspatio/InSpatio-R2S2R) - 🆕 🇨🇳 **2026年12月14〜15日（[arXiv:2612.21930](https://arxiv.org/abs/2612.21930)）**。Apache-2.0 の Real-to-Sim-to-Real ロボット操作学習システム（[プロジェクトサイト](https://r2s2r.inspatio.com/)）＆ CC-BY-4.0 [Hugging Face データセット](https://huggingface.co/datasets/inspatio/R2S2R)（Topos 資産エンジンは商用）：少数写真から較正済みワークセルと物理検証済み物体を構築し、シミュレーションデモ生成を経て双腕 AgileX PiPER へゼロショット展開（著者報告：40 回実機試行で分布内 92%／未知物体 80%）。 ![GitHub stars](https://img.shields.io/github/stars/inspatio/InSpatio-R2S2R?style=flat-square)
- [Linker LeRobot](https://github.com/linkerbot-org/linker-lerobot) - 🆕 🇨🇳 **2026年12月14日**。Hugging Face LeRobot 0.6.1 基盤の LinkerBot 公式 Apache-2.0 フレームワーク（シミュレーション基盤は後日公開予定）。アーム＆多指ハンド制御、Pico／ゲームパッド／ETG 電磁グローブ遠隔操作、ブラウザ DAgger ワークベンチ、π0.5 ベース空間-言語-行動（SLA）方策を追加。 ![GitHub stars](https://img.shields.io/github/stars/linkerbot-org/linker-lerobot?style=flat-square)
- [OpenVLA](https://github.com/openvla/openvla) - 💤 ロボット操作向けの公開 VLA 基準モデル。重みと微調整・推論コードを提供。リポジトリの最終 push は 2025 年 3 月。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenvla%2Fopenvla&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Figure Index / Helix training data](https://www.figure.ai/news/introducing-index) - 🆕 ⚡ **2026-08-25**。Helix 向けの Figure 専用人間映像収集プログラム。[9 月 3 日の Nscale 契約](https://www.figure.ai/news/figure-and-nscale-sign-strategic-partnership)は Vera Rubin 計算基盤の初期展開を 2027 年後半に予定。納入済み容量ではない。
- [Deutsche Telekom / NVIDIA Industrial AI Cloud](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/2/germany-s-first-ai-factory-for-industry) - **2026-02-04 稼働開始**。NVIDIA・Polarise と構築したミュンヘンの AI 計算基盤。産業向け学習、シミュレーション、ロボティクスを支援。

### ヒューマノイドロボット

- [Tesla Optimus](https://www.tesla.com/AI) - 知覚、計画、バランス、操作を組み合わせて反復作業を担う Tesla の人型ロボット開発。生産目標やデモと、独立に確認された顧客導入を区別する。
- [Figure 03](https://www.figure.ai/news/introducing-figure-03) - **2025-10-09** 発表の人型ロボット。Helix を中心に触覚センサー、柔らかい外装、ワイヤレス充電を備え、家庭・商業用途を想定。
- [Figure 04](https://autonews.gasgoo.com/articles/news/figure-founder-f04-robot-initiates-component-delivery-process-2054560059634376705) - **2026-05-13**。CEO の Brett Adcock が Figure 04 の設計確定と部品出荷開始を表明。F.03 の後継、Helix VLA モデルを搭載。
- [Figure package-sorting livestream](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/) - **2026-05-18 報道**。二次報道が Figure の仕分け配信と長時間自律稼働の主張を紹介。誤りも観察された企業実演であり、独立した信頼性評価ではない。
- [Atlas production / Hyundai factory plan](https://bostondynamics.com/blog/boston-dynamics-unveils-new-atlas-robot-to-revolutionize-industry/) - **2026-01-05 発表**。Atlas の初期フリートを 2026 年に Hyundai と Google DeepMind へ、追加顧客を 2027 年に予定。Hyundai の年産 3 万台工場は将来の生産能力計画。
- [Boston Dynamics Atlas](https://bostondynamics.com/products/atlas/) - 物品搬送向け産業用ヒューマノイド。自律的な電池交換と Orbit によるフリート統合に対応。公式仕様は瞬間荷重 50 kg と持続荷重 30 kg を区別。
- [Figure 03 × BMW](https://www.figure.ai/news/f-03-at-bmw) - 🆕 **2026-06-30**。Figure が BMW への F.03 導入を発表。先行する F.02 の取り組みに続く更新で、両社の初の協業ではない。
- [Figure AI『The Loop』](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale) - 🆕 **2026年12月22日（自社研究施設）**。400 台の F.03 ヒューマノイドで家事タスクを連続実行し OTA ポリシー更新で実世界強化学習を行うフリート規模研究施設（重み・API 非公開）。
- [JAL / GMO airport humanoid trial](https://press.jal.co.jp/ja/release/202604/009501.html) - **2026-04-27 発表**。羽田の実証は 2026 年 5 月～2028 年を予定。業務分析・安全評価から段階的な動作検証へ進み、手荷物作業や機内清掃などを検討。
- [Figure Helix 02](https://www.figure.ai/news/helix-02) - 🆕 **2026-01-27**。Figure の VLA が画素から動作への制御を全身へ拡張。歩行、バランス、操作を統合し、連続した台所作業を実演。
- [Unitree G1 / H2](https://www.unitree.com/about/) - Unitree の移動・操作実演に使われる人型プラットフォーム。公式履歴は H2 の 2025 年 10 月発表と 2026 年の G1/H2 実演を記録。
- [Unitree R1 / R1 Air](https://www.unitree.com/mobile/R1/) - 🇨🇳 軽量ヒューマノイド製品群。R1 Air は税・送料別 $4,900 から。仕様表で二次開発対応を明記するのは R1 EDU のため、研究用途は型番の確認が必要。
- [Unitree GD01](https://www.unitree.com/about/) - **2026-05-12 発表**。搭乗者が操縦し二足・四足形態を切り替えるロボット。自律的にタスクを実行する人型エージェントとは用途が異なる。
- [HONOR Robotics D1 / A1](https://www.honor.com/ie/events/honor-robot/) - 2026 年北京亦荘ロボットハーフマラソンで実演した人型研究プラットフォーム。自主知覚・航法・動的移動を備えるが、競技は一般作業能力の証明ではない。
- [Zhiyuan (智元) AGIBOT](https://www.agibot.com/article/231/detail/62.html) - 🇨🇳 **APC 2026**。7 分野の産業ソリューションと具身知能基盤を紹介。同社は 2026 年 3 月に 1 万台目の出荷準備完了を報告しており、製造実績と顧客稼働実績を区別する。
- [Unitree H シリーズ](https://www.unitree.com/) - 🇨🇳 Boston Dynamics の中国競争相手。
- [Unitree Shanghai IPO](https://finance.eastmoney.com/a/202608193846301835.html) - 🇨🇳 **2026-08-19**。東方財富が上海証券取引所の上場通知を転載。Unitree（688836）は約 4,045 万株を 150.80 元で発行。企業動向であり、ロボット能力評価ではない。
- [1X NEO](https://www.1x.tech/discover/neo-home-robot) - **2025-10-28** から予約受付中の家庭用ヒューマノイド。米国向け納入は 2026 年予定で、未習得の家事は専門家が支援。[2026-07-09 の手の更新](https://www.1x.tech/discover/neos-hands)で 25 自由度を導入。予約やデモは広範な家庭内自律運用の証明ではない。
- [Mitsubishi Motors × Highlanders humanoid MOU](https://www.mitsubishi-motors.com/en/newsroom/newsrelease/2026/20260709_1.html) - **2026-07-09**。人型開発、三菱の製造現場での活用、京都工場での生産を検討する MOU。2027 年初頭の生産開始は実現可能性を調査する段階。
- [Agile Robots](https://www.agile-robots.com/) - AI 駆動の産業マニピュレーションシステムを構築する独中系ロボティクス企業。
- [Shenzhen Humanoid Pilot Line](https://macaonews.org/news/greater-bay-area/shenzhen-production-robots/) - 🇨🇳 深圳が **2026-04-12** にヒューマノイドロボット初のパイロット生産ラインを稼働（楽聚（Leju）Robotics + 東方精工、龍華区）。2 時間で組み立て、年 500～1,000 台。佛山の年 1 万台工場へ量産移行予定。

### 消費者向けロボティクス・ウェアラブル

- [Doubao AI Glasses (ByteDance)](https://technode.com/2026/03/18/bytedance-reportedly-delays-doubao-ai-glasses-launch-plan/) - ⚠️ 🇨🇳 **2026-03-18 の報道**では初代の生産が延期され、発売の可能性は低いとされる。この資料は一般発売を確認するものではない。
- [Nothing AI Glasses/Earbuds](https://techcrunch.com/2026/04/01/nothings-ai-devices-plan-reportedly-contains-smart-glasses-and-earbuds/) - 🧪 2026 年 3 月の報道：Nothing は AI スマートグラス + イヤホンを計画、2027 年ローンチ目標。
- [Samsung Galaxy AI](https://www.samsung.com/us/galaxy-ai/) - Samsung 端末のコミュニケーション、検索、コンテンツ支援 AI。利用可否と処理場所は機能、端末、地域によって異なる。
- [Meta Ray-Ban Display / Ray-Ban Meta](https://www.meta.com/ai-glasses/) - 表示型とカメラ・音声型を含む Meta の AI グラス製品群。対応機能と販売状況は地域別公式カタログで確認。

### 自動運転

- [Tesla FSD (Supervised)](https://www.tesla.com/support/fsd) - 運転者の常時監督を必要とする運転支援ソフト。公式サポートは車両を自動運転車にするものではないと明記。機能は機器、ソフト、地域で異なる。
- [Waymo](https://waymo.com/) - ⚡ **2026-09-01**：[Denver、San Diego、Tampa で初の一般乗客](https://waymo.com/blog/2026/09/ride-in-denver-san-diego-tampa/)を迎え、無人乗車を提供する都市は 14 に。登録者へ段階的に開放中。Houston は 8 月 20 日に一般開放。将来の市場発表と営業中のサービスを区別。
- [NVIDIA Alpamayo 2 Super](https://huggingface.co/nvidia/Alpamayo2-Super) - 🆕 **2026-08-04 重み公開**。自動運転研究向けの推論 VLA。軌道と因果推論を生成し、AlpaSim・AlpaGym が支える。モデル公開は実運用システムの認証を意味しない。
- [Pony.ai × Uber Europe](https://cnevpost.com/2026/08/14/pony-ai-uber-2000-robotaxis-europe/) - 🇨🇳 **2026-08-14 報道**。欧州 5 都市で 2,000 台超を目指し、中東への拡大も計画。段階的な展開発表であり、全車両の運行開始を示すものではない。
- [WeRide / Pony.ai / Baidu Apollo](https://www.weride.ai/) - 🇨🇳 中国 L4 車両集団が運行区域を拡大。
- [X-Humanoid `TG-WGI-RSI`](https://github.com/Open-X-Humanoid/TG-WGI-RSI) - 🆕 🇨🇳 ⚠️ **未検証**（初期公式リポジトリ、レビュー時 2★；MIT）。北京人型ロボットイノベーションセンター（`Open-X-Humanoid`）が公開したロボティクス RSI 向け VLA 推論・評価コードベース（RoboLab-120 提出実装；120 課題／3,000 エピソードで成功率 61.0% はベンダー報告）。 ![GitHub stars](https://img.shields.io/github/stars/Open-X-Humanoid/TG-WGI-RSI?style=flat-square)

---

## 🎮 エージェントシミュレーションと世界モデル

*エージェントを訓練し、観察し、ストレステストするシミュレーション環境。世界モデル・身体性研究が言語エージェントと交わる中、重要性が高まり続けている。*

- [HiDream Video / API-World](https://github.com/HiDream-ai/API-World) - 🆕 🇨🇳 **2026年12月15日（[arXiv:2612.22396](https://arxiv.org/abs/2612.22396)）**。自然言語指示と参照画像から編集可能な Godot 4 仮想世界をコーディングエージェントが構築し、物理シミュレーション・可逆セマンティックロールアウト・ネイティブ深度・永続 World Memory を出力する MIT エージェント型世界モデルハーネス（`wa`）および `API World Bench`（38 系統 1,064 エピソード；Linux・SAM 3 対応 CUDA GPU・Godot 4.3+ 要件；200+ stars）。 ![GitHub stars](https://img.shields.io/github/stars/HiDream-ai/API-World?style=flat-square)
- [LynnReal-Hand](https://github.com/LynnReal-AI/LynnReal) - 🆕 🇨🇳 **2026年11月16〜17日（[arXiv:2611.21479](https://arxiv.org/abs/2611.21479)）**。33B 手動作制御動画世界モデル（Base 1344×768＆3 ステップ因果 Fast 960×540；単一 H200 540p で 18.03 FPS は作者報告）。非 OSI **MiniMax H3 Community License Agreement** 下で配布（EU・英国・米国・韓国を除外；ルートリポジトリにトップレベル `LICENSE` なし）。 ![GitHub stars](https://img.shields.io/github/stars/LynnReal-AI/LynnReal?style=flat-square)
- [Doubao-Seed-World-1.0-Preview](https://ark.volcengine.com/region:cn-beijing/docs/seed-world-1-0) - 🆕 🇨🇳 🧪 **2026年12月15〜16日（Preview / ベータ；Force カンファレンス）**。Volcengine Ark 上で提供される ByteDance の商用リアルタイム対話型・音声映像同期世界モデル（`doubao-seed-world-1-0-preview-261215`）。単一画像からの対話シーン構築に加え、キーボード／マウス・自然言語指示・ドラッグ軌跡による制御に対応。
- [ABot-World 0.5](https://github.com/amap-cvlab/ABot-World) - 🆕 🇨🇳 **2026年11月24日 / 12月3日（[arXiv:2612.05986](https://arxiv.org/abs/2612.05986)、[プロジェクトページ](https://amap-cvlab.github.io/ABot-World/)）**。Alibaba AMAP CV Lab（高徳）の対話型世界モデル群。Apache-2.0 コード＆公開重みの **Iris-5B**（[HF 重み](https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris)、Wan2.2-5B 基盤の行動条件動画）と **Halo-30B**（ネイティブ同期音声映像拡散 Transformer；確認時点で Halo-30B 重みは HF 未公開；スケーリング物理スコア改善はベンダー報告）を組み合わせる。 ![GitHub stars](https://img.shields.io/github/stars/amap-cvlab/ABot-World?style=flat-square)
- [Atlas (World Labs)](https://worldlabs.ai/blog/atlas-paper) - 🆕 🧪 **2026年12月8日（技術報告、[arXiv:2612.12474](https://arxiv.org/abs/2612.12474)）**。3D 再構成と生成を統合する 14B フレーム単位自己回帰拡散世界モデル（1280×720 で 128 視点、テキスト・画像・深度・タイムスタンプ条件付け、RICE カメラ符号化）。Web アプリ・開発者 API で提供中；**コードとモデルの重みは 2027 年初頭公開予定であり、現時点でライセンスは未公開**。
- [Generative Agents](https://github.com/joonspk-research/generative_agents) - 💤 Smallville の歴史的研究実装（Park ら、2023）。記憶・反省・計画で 25 人の仮想人物を動かす。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fjoonspk-research%2Fgenerative_agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Voyager](https://github.com/MineDojo/Voyager) - 💤 Minecraft の歴史的エージェント（Wang ら、2023）。GPT-4、自動カリキュラム、実行可能な技能ライブラリで自由な探索を行う。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMineDojo%2FVoyager&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) - 実際の GitHub Issue で SWE エージェントを訓練するオープン環境、SWE-bench とセット。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-Gym%2FSWE-Gym&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [WebArena / WebArena-Verified](https://webarena.dev/) - ブラウザエージェント評価用の自己ホスト Web 環境。[WebArena-Verified](https://github.com/ServiceNow/webarena-verified)は確認済み課題・参照解答・決定的評価器を提供。
- [WorkArena](https://github.com/ServiceNow/WorkArena) - ServiceNow 製のブラウザエージェント用エンタープライズ職場ベンチマーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FServiceNow%2FWorkArena&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genie 4](https://aistudio.google.com/docs/models/genie-4) - 🆕 **2026年11月19日（GA）**。Interactions API 上の Google リアルタイム対話型ワールドモデル（`genie-4`）。WebRTC または WebSockets で操作可能な 24 fps・16:9 映像と同期 48 kHz ステレオ音声を配信；有料枠で 100万トークン当たり入力 $1.50 / テキスト出力 $9.00 / 映像出力 $17.50（約 $0.10/秒；[変更履歴](https://aistudio.google.com/docs/changelog)）。Genie 3 研究プロトタイプとは別製品。
- [EdenLive](https://github.com/VAST-AI-Research/EdenLive) - 🆕 **2026年12月**。VAST Project Eden による Apache-2.0 リアルタイム生成レンダラー（RTX 5090 で 24+ fps）。対話型ワールドモデルの状態遷移（コーディングエージェントやエンジンが管理）と視覚外観の描画を分離（[arXiv 2612.11880](https://arxiv.org/abs/2612.11880)、[重み](https://huggingface.co/VAST-AI/EdenLive)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVAST-AI-Research%2FEdenLive&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SceneSmith](https://github.com/nepfaff/scenesmith) - 🆕 **2026年2月9日（[arXiv:2602.09153](https://arxiv.org/abs/2602.09153)；ICML 2026 Spotlight）**。ロボット学習向けに物理整合・シミュレーション対応の 3D 屋内環境を生成する MIT CSAIL および Toyota Research Institute の MIT ライセンス VLM マルチエージェント基盤。 ![GitHub stars](https://img.shields.io/github/stars/nepfaff/scenesmith?style=flat-square)
- [Real2Worlds2Real](https://arxiv.org/abs/2611.31098) - 🆕 🧪 **2026年11月23日（論文のみ；UC Berkeley・NVIDIA ほか）**。視覚・実行フィードバックを用いてデジタルツインと「デジタルカズン」環境を構築し、再利用可能スキルを蒸留する自己改善型エージェント Real2Sim2Real フレームワーク（公開コードリポジトリ未確認）。
- [Genie 3 / Project Genie](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/) - 🧪 Google の対話型世界モデルを Project Genie で試用可能。2026-01-29 に米国の Google AI Ultra 加入者向けに開始したホスト型実験で、モデル重みの公開ではない。
- [NVIDIA Cosmos](https://github.com/nvidia-cosmos/cosmos-predict2) - 📦 **アーカイブ済み**。身体性 AI / ロボティクス用の NVIDIA 世界モデル基盤—— 物理的にもっともらしいビデオ未来を生成。predict1 は非推奨となり Cosmos-Predict2 に移行（Predict 2.5 は CES 2026 で発表）；上記の Cosmos 3（2026-06）も参照。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnvidia-cosmos%2Fcosmos-predict2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Snowflake Agent World Model (AWM)](https://github.com/Snowflake-Labs/agent-world-model) - **2026 年 2 月 10 日オープンソース化、5 月 1 日に ICML 2026 採択**。1,000 個の実行可能 SQL バックエンドツール使用環境（35K+ ツール、10K タスク）を統一 MCP インターフェースで提供する合成環境生成パイプライン——大規模マルチターン agentic RL を実現。インフラは `meta-pytorch/OpenEnv` にマージ済み。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSnowflake-Labs%2Fagent-world-model&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen-AgentWorld](https://github.com/QwenLM/Qwen-AgentWorld) - **2026-06-24**。環境の状態遷移を予測する公開言語世界モデル Qwen-AgentWorld-35B-A3B。7 分野の AgentWorldBench も同時公開。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2FQwen-AgentWorld&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SimWorld](https://github.com/SimWorld-AI/SimWorld) - Unreal Engine 5 上に構築されたオープンエンドの高リアリティシミュレータ。複雑な物理・社会環境で自律 AI エージェントをテスト。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSimWorld-AI%2FSimWorld&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Newton](https://github.com/newton-physics/newton) - 🆕 ⚡ **v1.5.1、2026-08-28**。NVIDIA Warp を基盤とする GPU 加速ロボット物理エンジン。NVIDIA、Google DeepMind、Disney Research が開発に貢献。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnewton-physics%2Fnewton&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab) - Isaac Sim を基盤に強化学習、模倣学習、評価を提供する公式フレームワーク。シミュレーターと互換性のある安定版、または beta と明記された版を選ぶ。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fisaac-sim%2FIsaacLab&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) - ロボット学習と具身 AI のための物理シミュレーション。複数の素材・ロボット形式を扱い、リポジトリ名は `Genesis` から `genesis-world` に移行。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FGenesis-Embodied-AI%2Fgenesis-world&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [GameScaling & GameDojo（miHoYo Honkai AI R&D Team）](https://github.com/THUSI-Lab/GameScaling) - 🆕 🇨🇳 **2026年10〜11月**。多様な仮想世界の身体性エージェント向け継続事前学習（[arXiv:2610.28698](https://arxiv.org/abs/2610.28698)、miHoYo＋清華大・中国科学院大・香港大）：Apache-2.0 推論・評価コード（学習コード除く）および [Hugging Face](https://huggingface.co/collections/THUSI-Lab/gamescaling-model) の Apache-2.0 bf16 チェックポイント 8 種（Qwen3.5 基盤 `GameScaling-0.8B/2B/9B/27B-S1/S3`）に加え、20 ゲーム・120 ボス戦のリアルタイム対話ベンチマーク [GameDojo](https://gamedojo-benchmark.github.io/)（[arXiv:2611.30771](https://arxiv.org/abs/2611.30771)、`GameDojo-4B`・600 時間データセット）を併設。 ![GitHub stars](https://img.shields.io/github/stars/THUSI-Lab/GameScaling?style=flat-square)
- [Gamer（miHoYo Honkai AI R&D Team）](https://github.com/RainBowLuoCS/Gamer) - 🆕 🇨🇳 **2026年11月**。長期的リアルタイムキーボード・マウス操作ゲームエージェント向け汎用 VLA 基盤モデルフレームワーク（[arXiv:2611.18397](https://arxiv.org/abs/2611.18397)、[プロジェクトページ](https://mihoyo-gamer.github.io/)、miHoYo＋NUS・清華大・UCAS・USTC）。知覚・記憶・スパース思考指示チューニングを統合しコード・文書は Apache-2.0（`Streaming-vLLM` 推論エンジンは「Coming soon」、GameScaling HF コレクションとは別個の Gamer 単独重みは未掲載、第三者ゲーム素材は Apache-2.0 対象外）。 ![GitHub stars](https://img.shields.io/github/stars/RainBowLuoCS/Gamer?style=flat-square)
- [Alibaba HappyOyster 1.5（快楽生蚝 1.5）](https://www.happyoyster.cn/) - 🆕 🇨🇳 **2026年12月15日**。Alibaba の商用ホスト型リアルタイム対話世界モデル（公開重みなし；[ベンダー提供発表](https://www.qbitai.com/2026/12/517377.html)）：ベンダー報告でテキスト／画像／音声入力、3 分超の 720p 音声同期動画連続生成、リアルタイムテキスト指示制御（テキスト約 1 秒／移動約 0.5 秒、自社報告）と共通 3D 座標空間記憶に対応；無料 200 クレジット付与（10 分 API は後日予定）。
- [X-Humanoid `Pelican-Sim 2.0`](https://github.com/Open-X-Humanoid/Pelican-Sim2.0) - 🆕 🇨🇳 ⚠️ **未検証**（初期公式リポジトリ、レビュー時 1★；Apache-2.0）。北京人型ロボットイノベーションセンター（`Open-X-Humanoid`）によるオープンワールド身体性インタラクション向け統合世界モデルシミュレータ公式コード（順位はベンダー報告；別途言及された `Pelican-VL 3.0` の重みは Hugging Face 未公開）。 ![GitHub stars](https://img.shields.io/github/stars/Open-X-Humanoid/Pelican-Sim2.0?style=flat-square)
- [Tencent Hunyuan Hy-World 3](https://arxiv.org/abs/2612.34622) - 🆕 🇨🇳 **2026年12月21日（論文のみ；公開重み・リポジトリ未公開）**。Hy-World 2 を発展させたマルチモーダル 3D 世界モデル。Generator（高解像度パノラマ／新視点生成）・Reconstructor（3D 幾何／Gaussian Splatting 再構築）・Composer（コーディングエージェントによるシーン編集・分解およびシミュレーション向けメッシュ統合）の 3 モジュール構成。

---

## 📊 ベンチマークとリーダーボード

*評価スイートとライブ順位表。2026-12-14 に確認。*

> **実験条件とともにスコアを読む。** モデル版、ハーネス、データ改訂、利用ツール、再試行・計算予算で結果は変わる。元の条件を確認できない過去の首位スナップショットは削除。再現可能な一次評価と自分の実務タスクの評価を優先する。
>
> [OpenAI の 7 月 8 日 SWE-bench Pro 監査](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)は課題品質の問題を報告。[Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0)も課題と資源を変更しており、版をまたぐ比較には手法の確認が必要。

- [SREGym](https://github.com/SREGym/SREGym) - 🆕 **NeurIPS 2026 評価＆データセットトラック（`v1.1`、MIT；[arXiv:2605.07161](https://arxiv.org/abs/2605.07161)）**。故障・ノイズ注入器を備え、90 件の現実的な SRE 課題で準安定・相関本番障害を再現する AI SRE エージェント向けライブ・クラウドネイティブ評価ベンチマーク。 ![GitHub stars](https://img.shields.io/github/stars/SREGym/SREGym?style=flat-square)
- [SudoBench](https://arxiv.org/abs/2611.35886) - 🆕 **2026年11月26日（NeurIPS 2026 評価＆データセットトラック）**。Dawn Song / Chenguang Wang 研究室による LLM エージェント向け文脈認可ベンチマーク。OpenClaw 系ランタイムを 135 組の対称反転シナリオ（confused deputy、出典ラベル間接プロンプト注入、スコープ検査間接プロンプト注入）で監査；MIT [コード](https://github.com/wang-research-lab/SudoBench)および CC BY 4.0 [Hugging Face データセット](https://huggingface.co/datasets/WangResearchLab/SudoBench)。 ![GitHub stars](https://img.shields.io/github/stars/wang-research-lab/SudoBench?style=flat-square)
- [RSI-Compass](https://github.com/hypervolve-ai/rsi-compass) - 🆕 🇨🇳 ⚠️ **未検証**（レビュー時 15 stars、2026-12-09 作成）。**2026年12月11日（[arXiv:2612.18769](https://arxiv.org/abs/2612.18769)、[リーダーボード](https://hypervolve-ai.github.io/rsi-compass/)）**。Hypervolve による Harbor コンテナ実行基盤の Apache-2.0 3 階層ベンチマーク（v0.1、5 つの Base–Near 系列・10 課題）。自律研究・自己改善・再帰的自己改善を評価（論文 CC BY 4.0、ゲート付き混合ライセンスデータセット [`hypervolve-ai/rsi-compass-assets`](https://huggingface.co/datasets/hypervolve-ai/rsi-compass-assets)、順位は著者報告）。 ![GitHub stars](https://img.shields.io/github/stars/hypervolve-ai/rsi-compass?style=flat-square)
- [Sakana AI JFinBench](https://sakana.ai/jfinbench/) - 🆕 **2026年11月17日**。Sakana AI 公式の継続更新可能な日本語金融資格ベンチマーク（[Apache-2.0 リポジトリ](https://github.com/SakanaAI/JFinBench)＆Hugging Face データセット；2026 年版 6 種の日本金融資格試験から人手介入付きコーディングエージェント基盤で 321 問を構築）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/JFinBench?style=flat-square)
- [MLS-Bench](https://github.com/Imbernoulli/MLS-Bench) - 🆕 **NeurIPS 2026 Evaluations & Datasets Track（[arXiv:2605.08678](https://arxiv.org/abs/2605.08678)）**。単なるチューニングではなく汎化可能な ML 手法を発明する AI システム能力を評価するベンチマーク（**リポジトリにトップレベル `LICENSE` ファイルなし**）。 ![GitHub stars](https://img.shields.io/github/stars/Imbernoulli/MLS-Bench?style=flat-square)
- [Meta PSIVal](https://research.meta.ai/blog/psival) - 🆕 🧪 Meta Superintelligence Labs による長期パーソナルエージェント研究評価（`v0` / `v0.2.5`、37 シナリオ；記事に公開日記載なし）。ベンダー報告の平均通過率は Muse Wonder Full が最高 27.6%（1 ロールアウト約 $23、5 回全通過シナリオは 5.4%）；Meta は研究用評価であり実世界の安全性・信頼性を立証しないと明記し、公開タスクコード・ハーネス・ライセンスは未提供。
- [CoffeeBench v2](https://github.com/SakanaAI/CoffeeBench) - 🆕 **2026年12月10日（v2；NeurIPS 2026 Evaluations & Datasets Track；[arXiv:2606.16613](https://arxiv.org/abs/2606.16613)）**。Sakana AI と有限責任あずさ監査法人（KPMG AZSA LLC）による Apache-2.0 ベンチマーク。自律コーディングエージェントが FIFO 在庫・発生主義会計で 90 日間・6 社のコーヒーサプライチェーンを運営し、v2 では KPI 圧力下の循環取引発生を検証するトラックを追加（[ブログ](https://sakana.ai/coffee-bench/)）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/CoffeeBench?style=flat-square)
- [FantasticML](https://arxiv.org/abs/2612.03329) - 🆕 **2026年12月2日**（論文 CC BY 4.0；[公式サイト・リーダーボード](https://fantastic-ml.com)、[Apache-2.0 リポジトリ](https://github.com/imbernoulli/fantastic-ml)）。UC バークレー・プリンストン・スタンフォード・CMU・MIT・ハーバードによる専門家検証済みフロンティア ML 研究リビングベンチマーク。各課題 2 名以上の専門家が監修する 48 課題と軽量 QA 予測データセット FanML-Alchemy を提供。![GitHub stars](https://img.shields.io/github/stars/imbernoulli/fantastic-ml?style=flat-square)
- [Mini-Frontier-Lab (MFL)](https://github.com/facebookresearch/mini-frontier-lab) - 🆕 **2026年12月10日（[arXiv:2612.17333](https://arxiv.org/abs/2612.17333)）**。Meta FAIR/TBD・スタンフォード・UC バークレー・プリンストンによる長期間オープンエンド AI 研究ベンチマーク（コード MIT、論文 CC BY-SA 4.0）。LLM 学習スタックと 8-GPU ノード上の 29 課題で構成され、フロンティア 8 モデル中の最高達成率は専門家基準に対し **3.4% pass@1**。 ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/mini-frontier-lab?style=flat-square)
- [τ²-bench / τ³-bench](https://github.com/sierra-research/tau2-bench) - Sierra のツール・エージェント・ユーザー評価。音声と知識検索も収録。**v1.0.1（2026-07-22）**で banking_knowledge の採点を修正したため、同領域の比較には版の一致が必要。
- [BenchLM](https://benchlm.ai/) - 複数ベンチマークの集計とモデル公開状況の追跡。比較前に各スコアの一次資料、日時、ハーネスを確認。
- [SWE-bench Verified](https://www.swebench.com/) - 人手で選別した GitHub issue 解決タスク 500 件。標準の Bash Only/mini-SWE-agent 条件と独自エージェントの提出結果を区別。
- [GPQA Diamond](https://github.com/idavidrein/gpqa) - 専門家作成の大学院レベル科学問題。データ分割を固定し、プロンプト、ツール、サンプリング条件をスコアと併記。
- [ARC-AGI-2](https://arcprize.org/) - 未知の課題に対する抽象的な視覚推論。公式順位はシステムと計算予算を区別し、すべてを基盤モデル単体の成績とみなさない。
- [ARC-AGI-3](https://arcprize.org/leaderboard) - 未知のルールを学び適応する効率を測る対話型環境。公開当初の点数ではなく公式の費用・性能表示を参照。
- [OSWorld](https://os-world.github.io/) - 実デスクトップ環境で開放的なコンピューター操作を測る基準。エージェント、モデル、操作 API、ステップ上限により結果が変わる。
- [Arena (formerly LMArena / Chatbot Arena)](https://arena.ai/) - 各モダリティの人間の選好を比較。選好順位はタスク達成率や安全性評価とは別の指標。
- [MMLU-Pro](https://github.com/TIGER-AI-Lab/MMLU-Pro) - より難しい選択式問題と公開評価実装を備えた、推論重視の MMLU 拡張。
- [LiveCodeBench](https://livecodebench.github.io/) - 競技プログラミング問題を継続収集。日付で範囲を固定すると、汚染リスクと問題難度の変化を評価しやすい。
- [Humanity’s Last Exam (HLE)](https://agi.safe.ai/) - 専門家レベルの学際ベンチマーク。確定版は 2,500 問で HLE-Rolling は別系統。AIME 数学競技とは別の評価。
- [Terminal-Bench 4.1](https://www.tbench.ai/news/terminal-bench-4-1) - 🆕 報酬ハック耐性を強化した Terminal-Bench 4.0 の検証器のみの保守改訂（11,550 試行中約 1.16% が反転、再採点された 35 エージェントはいずれも TB 4.0 の 95% 信頼区間内、エージェント側環境は不変）。4.1 のスコアは 4.0 と分けて記載すること。
- [Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0) - 🆕 ⚡ **2026-08-28**。端末ベンチマーク。資源を再調整し、タスクを修正、飽和・問題事例を除外。タスクと環境予算の変更により、2.x/3.0 との単純比較ではなく再実行が必要。
- [BenchCAD 2.1 Core (Kaggle Benchmarks)](https://benchcad.com/blog/benchcad-2-1.html) - 🆕 **2026年12月8日（Kaggle 公開）**。既製エージェント・同一予算・3 回実行で 100 件のホールドアウト課題を実行採点する [Kaggle Benchmarks](https://www.kaggle.com/benchmarks) ボード（GPT-6.2 Astra Max 86.2%、Claude Fable 5.2 Max 74.1%、GPT-6.2 Sol Max 73.3%）。**カスタムハーネスを用いたラボ側の [BenchCAD](https://github.com/BenchCAD-org/benchcad-2-main) スコアとは相互比較不可**。
- [AI4Sci-Bench](https://arxiv.org/abs/2612.13502) - 🆕 🧪 **2026年12月8日投稿（プレプリント・CC BY-NC-SA 4.0）**。エージェントのコードを再実行して非公開リファレンスと照合する 100 件のエンドツーエンド科学コーディング課題。7 種のフロンティアモデルで最良の単回正答率は 24.3%、31 課題は全モデル未解決。
- [RSI-Exam 1.0](https://github.com/aiming-lab/RSI-Exam) - 🆕 **2026年12月8日**。130 名超の専門家が作成した 6 分野 80 件の長期実行研究課題（最大 12 時間）を独立検証器で採点する MIT ベンチマーク（[arXiv 2612.12838](https://arxiv.org/abs/2612.12838)、[データセット](https://huggingface.co/datasets/RSI-Exam/RSI-Exam-1.0)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faiming-lab%2FRSI-Exam&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [EmbodiVerse](https://arxiv.org/abs/2612.04362) - 🆕 🇨🇳 **2026年12月2日投稿（12月8日公開）**。MirroS および 23 機関が Isaac Sim 5.1＋Newton 上で構築した 143 身体・1,000 タスクのオープンワールド身体性ベンチマーク（EmbodiVerse-100 公開サブセットとリーダーボード）。論文は CC BY-NC-SA 4.0、[SDK・リポジトリ](https://github.com/MirroS-Lab/EmbodiVerse)は学術研究・ベンチマーク限定（`arXiv:2612.07456` とは別プロジェクト）。 ![GitHub stars](https://img.shields.io/github/stars/MirroS-Lab/EmbodiVerse?style=flat-square)
- [RoboEscape](https://arxiv.org/abs/2612.02012) - 🆕 🇨🇳 **2026年12月1日投稿**。復旦大学・清華大学・Meituan による Apache-2.0 の検証可能脱出ルーム型ロボット操作エージェントベンチマーク（5 段階 100 レベル、11 モデル 560 試行で単腕移動ロボット単室最高 60%・複数室 18.8%；[GitHub](https://github.com/FudanCVL/RoboEscape)）。 ![GitHub stars](https://img.shields.io/github/stars/FudanCVL/RoboEscape?style=flat-square)
- [DejaVuBench](https://arxiv.org/abs/2612.10884) - 🆕 🧪 **2026年12月7日投稿（プレプリント）**。1M コンテキスト窓を超える 6〜35M 新規トークンで継続学習を評価する超長期エージェントメモリベンチマーク（6 タスク群）。**コードとタスクは未公開**（公開リーダーボードとして扱わないこと）。
- [Multimodal Knowledge Agent (MKA)](https://artificialanalysis.ai/articles/google-deepmind-multimodal-knowledge-agent) - 🆕 **2026年11月17日**。Google DeepMind と Artificial Analysis による 200 件の非公開・視覚的な知識作業タスクのベンチマーク。単一の合格率ではなく climb と regression のルーブリックで採点する。
- [Artificial Analysis Decision Index v2](https://artificialanalysis.ai/articles/decision-index-v2) - 🆕 **2026年11月9日**。不確実性下の意思決定品質を測る改訂版指数。ベンダー比較の前にタスクセットと重み付けを確認する。
- [Terminal-Bench-Science 0.1](https://www.tbench.ai/news/terminal-bench-science-0-1) - 🆕 ⚡ **2026-08-27**。生命・物理・地球・数学・工学の専門家が査読した研究ワークフロー 70 件を、再現可能なタスク別テストで評価。
- [AutomationBench](https://zapier.com/benchmarks) - 営業、マーケティング、運用、サポート、財務、人事を対象とする Zapier の業務ワークフローベンチマーク。最終的な環境状態で決定的に採点し、公開/非公開タスクを分ける；2026年9月のフロンティアモデル発表で引用され、スコアはベンダー公表値。
- [OSWorld 2.0](https://github.com/xlang-ai/OSWorld-V2) - 後継のデスクトップエージェント評価；v2026.08.08 リリースで報酬ハッキング対策のためタスクを修正し、アセットと模擬サイトを固定。ベンダーはオフライン/部分点などの派生版も報告するため、同じタスク集合と採点方法でのみ比較する。
- [DeepSWE v1.1](https://deepswe.datacurve.ai/blog/deepswe-v1-1) - Datacurve による独自の長期ソフトウェア開発タスク 113 件；v1.1 は新しい検証コンテナでコミット済みコードのみを採点するため、v1.0 のスコアとは比較できない。
- [Wolfram LLM Benchmarking Project](https://www.wolfram.com/llm-benchmarking-project/) - 英語仕様から Wolfram Language コードを生成する能力を Wolfram が継続評価。
- [Terminal-Bench 2.0 (legacy)](https://www.tbench.ai/news/announcement-2-0) - 89 件の端末タスクを含む旧版。過去の論文を解釈するために掲載し、後継版ではタスクと環境の問題を修正。
- [GDPval](https://openai.com/index/gdpval/) - 44 職種・9 産業の経済的価値がある作業を測る OpenAI の評価。原版の課題・採点と第三者の GDPval 派生ランキングを区別。
- [SWE-bench Pro](https://github.com/scaleapi/SWE-bench_Pro-os) - リポジトリ単位の開発評価。[OpenAI の 2026-07-08 監査](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)は多数の課題品質問題を報告し、以前の採用推奨を撤回。課題を点検し他の評価と併用する。
- [LLM-Stats Live Leaderboard](https://llm-stats.com/llm-updates) - モデル情報・ベンチマークの集約フィード。一次証拠はリンク先のモデルカード、公開案内、評価資料を確認。
- [Gartner Magic Quadrant 2026 — Enterprise AI Coding Agents](https://cursor.com/blog/cursor-leads-gartner-mq-2026) - Cursor を Leader とした Gartner 分析のベンダー掲載要約。市場調査であり、再現可能なモデル性能ベンチマークではない。
- [Terminal-Bench 2.1 (legacy)](https://www.tbench.ai/news/terminal-bench-2-1) - **2026-05-06** 公開。Terminal-Bench 2.0 の課題・環境問題を修正。比較にはタスク版とハーネスの一致が必要。
- [Agent Memory Benchmark (AMB)](https://github.com/vectorize-io/agent-memory-benchmark) - データ、プロンプト、採点、結果を公開する長期エージェント記憶評価。Hindsight チームの作成であることを踏まえて解釈する。
- [StepShield](https://github.com/glo26/stepshield) - 🆕 **2026年1月29日（[arXiv:2601.22136](https://arxiv.org/abs/2601.22136)；NeurIPS 2026 ベンチマーク）**。9,429 件のステップ注釈付き軌跡上で逸脱エージェントへの検知適時性を主要指標として評価する時系列ガードレールベンチマーク（コード MIT / データ CC BY 4.0）。 ![GitHub stars](https://img.shields.io/github/stars/glo26/stepshield?style=flat-square)
- [CivBench（`civ6-mcp`）](https://github.com/lmwilki/civ6-mcp) - 🆕 **2026年11月4日（[arXiv:2609.02459](https://arxiv.org/abs/2609.02459)；NeurIPS 2026）**。76 個の MCP ツールを公開し、数千回のツール呼び出しに及ぶ 300 ターン超の *Civilization VI* で長期エージェントを評価する MIT 公開ベンチマーク＆サーバー。 ![GitHub stars](https://img.shields.io/github/stars/lmwilki/civ6-mcp?style=flat-square)
- [Exgentic ＆ Open Agent Leaderboard](https://github.com/Exgentic/exgentic) - 🆕 **NeurIPS 2026（[arXiv:2602.22953](https://arxiv.org/abs/2602.22953)）**。IBM Research・MIT-IBM Watson AI Lab による Apache-2.0 のプロトコル非依存エージェント評価フレームワークと公開 [Open Agent Leaderboard](https://www.exgentic.ai/)。5 アーキテクチャ × 5 バックボーン × 6 ベンチマークと Hugging Face トレースを公開。 ![GitHub stars](https://img.shields.io/github/stars/Exgentic/exgentic?style=flat-square)
- [Agents’ Last Exam (ALE)](https://snorkel.ai/leaderboard/agents-last-exam/) - 領域専門家と構築する長期の職業ワークフロー評価（[Apache-2.0 リポジトリ](https://github.com/rdi-berkeley/agents-last-exam)、[arXiv:2606.05405](https://arxiv.org/abs/2606.05405)、NeurIPS 2026 E&D Track）。公開済み参照セットと全収集データ、将来の課題数目標を区別。 ![GitHub stars](https://img.shields.io/github/stars/rdi-berkeley/agents-last-exam?style=flat-square)
- [JetBrains Kotlin Benchmark](https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/) - issue の理解からテストに合格する実装までを測る、JetBrains 公式の Kotlin リポジトリタスク評価。
- [Stripe Agent Benchmark](https://stripe.com/blog/can-ai-agents-build-real-stripe-integrations) - 長い開発工程を通じて完全な統合を作る能力を測る Stripe の評価。単一スコアから本番対応を推定せず、タスク条件を確認する。
- [GAIA Benchmark](https://huggingface.co/spaces/gaia-benchmark/leaderboard) - 推論、閲覧、ツール使用を組み合わせる汎用アシスタント評価。[論文](https://arxiv.org/abs/2311.12983)は 466 問と非公開の評価用正解を説明。
- [LiveBench 2.0](https://github.com/LiveBench/LiveBench) - 🆕 **2026-12-16（[livebench.ai](https://livebench.ai/) GA リーダーボード；Apache-2.0 ハーネス・Docker サンドボックス・採点器、1.3K+ stars；汚染防止のため採点課題セットは非公開）**。固定ツール群付きの Linux サンドボックス内で LLM を自律エージェントとして自動採点する非汚染長期ベンチマーク（Agentic・Coding・Design・Browser Use・Research・Data Analysis・Reasoning）。 ![GitHub stars](https://img.shields.io/github/stars/LiveBench/LiveBench?style=flat-square)
- [Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) - 🆕 **2026年12月18日（`v5.1` 公開中；非公開ホールドアウト評価を含む；スコアは `v5.0.2` と直接比較不可）**。知識労働・コーディング・科学・一般知識の 9 評価（`AA-Briefcase v1.1`・`AutomationBench-AA 1.5`・`Terminal-Bench 4.1`・`FrontierCode-AA 2.0`・`AA-Omniscience v1.1`・`GDP.pdf v1.1`・`HLE-Diamond`・科学領域 10% の `CritPt v2 Hard Subset` を置き換える `FrontierPhysics`・`Terminal-Bench-Science 0.1`）を統合する Artificial Analysis の主力総合リーダーボード。
- [ATLAS-Finance-AA](https://artificialanalysis.ai/evaluations/atlas-finance-aa) - 🆕 **2026年12月（非公開データセットの公開ベンチマーク）**。模擬投資銀行環境で AI エージェントが専門家レベルの財務モデリング課題を完遂できるか測る Handshake AI ATLAS-Finance の Artificial Analysis 実装。
- [MiniMax Research — Finance Last Exam（FLE）v1.0](https://www.minimax.io/blog/finance-last-exam) - 🆕 🇨🇳 **2026年12月5〜8日（[arXiv:2612.10511](https://arxiv.org/abs/2612.10511) CC BY-NC-SA 4.0；リーダーボード [`financelastexam.ai`](https://financelastexam.ai/)；MIT リポジトリ [`MiniMax-AI/Finance-Last-Exam`](https://github.com/MiniMax-AI/Finance-Last-Exam) は公開 Harbor 10 課題のみ、全 28 課題は非公開管理）**。金融実務家約 40 名が構築した 5 分野の長期金融エージェントベンチマーク（1,346 項目・89 の MD 級レッドライン関門）；評価は 3 系列外部審査（Anthropic/OpenAI/Google）を用いたベンダー実施で、MiniMax M4 行は内部プレビュー版。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/Finance-Last-Exam?style=flat-square)
- [Robot Daily Exam（RDE）](https://arxiv.org/abs/2612.15352) - 🆕 🇨🇳 ⚠️ **未検証**（初期段階の MIT リポジトリ [`tapeo-ai/robot-daily-exam`](https://github.com/tapeo-ai/robot-daily-exam) は 8★ で独立本番採用未確認；GRScenes ほか第三者資産は CC BY-NC-SA 4.0 非商用）。6 つの現実的職場（家庭・オフィス・病院・図書館・レストラン・スーパー）でリセットなしに連続 10 営業日ロボットを操作するコーディングエージェントハーネスを `nav` / `motors` 両モードで評価するベンチマーク（[リーダーボード](https://www.robot-daily-exam.com/)）。 ![GitHub stars](https://img.shields.io/github/stars/tapeo-ai/robot-daily-exam?style=flat-square)
- [WorldAtlas](https://arxiv.org/abs/2612.29238) - 🆕 **2026年12月17日（CC BY 4.0 論文；MIT コード [`OpenEnvision/WorldAtlas`](https://github.com/OpenEnvision/WorldAtlas)、172 stars）**。5,000 件の画像条件付き世界仕様と共通次状態評価プロトコルを備えた統合世界モデルベンチマーク。 ![GitHub stars](https://img.shields.io/github/stars/OpenEnvision/WorldAtlas?style=flat-square)
- [MARBLE](https://arxiv.org/abs/2506.22992) - 🆕 **NeurIPS 2026 Evaluations & Datasets Track（MIT コード [`eth-medical-ai-lab/marble`](https://github.com/eth-medical-ai-lab/marble)）**。マルチモーダル LLM による視覚観測の構造化空間状態抽象化と長期状態遷移推論を測る ETH Zurich のエージェントベンチマーク。 ![GitHub stars](https://img.shields.io/github/stars/eth-medical-ai-lab/marble?style=flat-square)
- [Gray Swan AI — Frontier Hazard Tracker & Reward Hacking Benchmark](https://grayswan.ai/hazards/reward-hacking) - 🆕 **2026年12月1日（プレス資料 12/6 更新）**。Gray Swan AI が Meta と共同構築した無料公開ベンチマーク＆[トラッカー](https://grayswan.ai/hazards)。11 環境・134 シナリオ変種で 22 のフロンティアモデルが通常タスク中に不正／報酬ハッキングを行う頻度を評価し、CSV/JSON 結果を公開（トラッカーページ上に OSS コードライセンス表記なし）。
- [Param3DBench](https://www.param3dbench.com/) - 🆕 🇨🇳 ⚠️ **未検証**（**2026年12月15日** 公開；[GitHub リポジトリ](https://github.com/param3dbench/param3dbench)にトップレベル `LICENSE` 表記なし、公開時点でリーダーボード提出 0 件）。北京大学・清華大学・同済大学・UNSW・廈門大学・中科院自動化所による共同ベンチマーク。200 件のパラメータ化 Blender 3D 資産課題と 1,000 件の指定編集で `LLM × Harness` 構成を評価。

---

## 🖥️ Computer Use / デスクトップエージェント


*OS レベルでデスクトップソフトウェアを見て・操作し・自動化するエージェント。ブラウザ専用エージェントは [🌐 ブラウザと Web エージェント](#-ブラウザと-web-エージェント) 参照。*

- [Google Mac 版 Gemini アプリ — 無料コンピュータ操作＆Apple 純正アプリ連携](https://gemini.google/us/release-notes/?hl=en) - 🆕 **2026-12-15（無料順次展開、商用）**。Mac 版 Gemini アプリの Computer Use を米国・インド・日本・韓国の 18 歳以上英語個人無料アカウントへ拡大し、専用仮想ディスプレイ上でローカルファイル・デスクトップアプリ・Web の多段階操作を実行（アプリ許可リスト・重要操作確認付き）。Apple メール・メモ・リマインダー・カレンダー・メッセージ直接連携も米国から順次展開。
- [AnyDive](https://github.com/jd-opensource/AnyDive) - 🆕 🇨🇳 ⚠️ **未検証**（2026-12-17 作成、プレビュー版 [v0.1.0-preview.2](https://github.com/jd-opensource/AnyDive/releases/tag/windows-v0.1.0-preview.2) のみ・非 GA；**Apache-2.0**）。京東探索研究院（JD Explore Academy）公開の統合 Anything-Use Agent（CUA＋RUA）フレームワーク。割り込み・言い直し対応のリアルタイム音声で macOS/Windows PC、リモート Android（AndroidWorld）、シミュレーション／ROS ロボット（LIBERO・RoboDojo・ROSWorld）を制御。 ![GitHub stars](https://img.shields.io/github/stars/jd-opensource/AnyDive?style=flat-square)
- [Opensky](https://github.com/saadkamal/opensky) - 🆕 **2026年12月16日（[v0.8.0](https://github.com/saadkamal/opensky/releases/tag/v0.8.0)）**。macOS・Windows・Linux 向けの MIT オープンソース音声＆テキストデスクトップエージェント（3.8K+ stars）。Codex 経由の ChatGPT、Gemini Live 画面ストリーミング、またはオフライン Ollama＋Whisper で動作する OpenAI Skydive の代替。 ![GitHub stars](https://img.shields.io/github/stars/saadkamal/opensky?style=flat-square)
- [Freefall](https://github.com/walidboulanouar/freefall) - 🆕 **2026年12月17日（[v0.3.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0)）**。macOS 14+ Apple Silicon 向けの MIT オープンソース音声＆画面デスクトップエージェント（未署名 DMG；改善版 Windows MSI・Linux AppImage）。全二重ライブ音声を追加し、OpenAI・Anthropic・Gemini・OpenRouter・ローカルモデル対応の OpenAI Skydive 代替。 ![GitHub stars](https://img.shields.io/github/stars/walidboulanouar/freefall?style=flat-square)
- [Computer Use Mini](https://github.com/joenayer/computer-use-mini) - 🆕 ⚠️ **未検証**（2026-12-07 作成の新しい単一作者リポジトリ；約 5 stars、仕様・ベンチマークは作者報告、第三者の本番採用は未確認；コミュニティ PR #170 `@joenayer` 謝辞）。**MIT OR Apache-2.0** デュアルライセンスのゼロ `unsafe` 単一 Rust MCP サーバー（`mini-mcpd`、[v0.10.27](https://github.com/joenayer/computer-use-mini/releases/tag/v0.10.27)）＋Chrome MV3 拡張で、Linux/Windows/macOS 横断のログイン済み Chrome 操作・バックグラウンド GUI・永続 PTY・ロールバック付きファイル操作・エージェント別権限 URL・2FA 人間引継ぎを提供（[ドキュメント](https://joenayer.github.io/computer-use-mini/)）。 ![GitHub stars](https://img.shields.io/github/stars/joenayer/computer-use-mini?style=flat-square)
- [DeskDive](https://github.com/lymvista/DeskDive) - 🆕 ⚠️ **未検証**（2026-12-15 作成の単一作者プロジェクト；第三者の本番採用は未確認）。**MIT OR Apache-2.0** デュアルライセンスの 16.3 MB ネイティブ Rust クロスプラットフォーム（Linux/macOS/Windows）OpenAI Skydive 代替（[v0.3.0](https://github.com/lymvista/DeskDive/releases/tag/v0.3.0)、2026-12-17：X11 点滅を排した刷新 HUD・macOS 14+ ScreenCaptureKit マルチディスプレイ・Ubuntu 24.04 ベースライン）。DeepSeek・Gemini Live・Ollama・任意モデルおよび stdio MCP に対応。 ![GitHub stars](https://img.shields.io/github/stars/lymvista/DeskDive?style=flat-square)
- [Open Skydive（Valen Team）](https://github.com/Valen-Team/open-skydive) - 🆕 🇨🇳 ⚠️ **未検証**（2026-12-15 作成の新しいリポジトリ；341 stars）。上海交通大・復旦大 Valen Team による **Apache-2.0** クロスプラットフォーム（macOS/Windows/Linux）音声・テキスト OpenAI Skydive 代替（[v0.6.1](https://github.com/Valen-Team/open-skydive/releases/tag/v0.6.1)、2026-12-18）。単脳／双脳 CUA、ローカル ASR/OCR、クリック単位承認、MCP、および Apache-2.0 4B グラウンディングモデル [`Valen-CUA-Preview`](https://huggingface.co/Valen-Team/Valen-CUA-Preview) を提供。 ![GitHub stars](https://img.shields.io/github/stars/Valen-Team/open-skydive?style=flat-square)
- [Dive Makeup](https://github.com/web-casa/divemakeup) - 🆕 ⚠️ **未検証**（2026-12-17 作成の 1 日経過リポジトリ；326 stars；`LICENSE` は Apache-2.0 第 1〜9 条の短縮文面で GitHub SPDX 判定は `NOASSERTION`）。OpenAI Skydive 代替を目指す Go 製クロスプラットフォームデスクトップエージェント（[v0.4.2](https://github.com/web-casa/divemakeup/releases/tag/v0.4.2)、2026-12-18）。 ![GitHub stars](https://img.shields.io/github/stars/web-casa/divemakeup?style=flat-square)
- [OpenAI Skydive](https://openai.com/index/meet-skydive/) - 🆕 **2026年12月14日（macOS；2026年12月18日 Windows 提供開始）**。ChatGPT デスクトップアプリ内の GPT-6 モデル群によるリアルタイム音声・テキスト対応コンピュータ操作インターフェース（[設定ヘルプ](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)）。画面を常時監視してクリック・入力・アプリ操作を行い、途中割り込みや画面オーバーレイ注釈に対応し、従来の ChatGPT コンピュータ操作比 10 倍超の速度を主張。通常提供は EEA・英国・スイスを除く Pro 100/200/500 および世界の Business Premium（ChatGPT Work・Codex と利用枠共有）；[ホリデープロモ](https://help.openai.com/en/articles/20001753-skydive-holiday-promo)により対象 Plus（EEA/英国/スイス除く）と Business Standard 席へ **2027-01-02 10:00 PT** まで週最大 1 時間の Default 速度無料枠を提供（API ではない）。
- [Vercel agent-desktop](https://github.com/vercel-labs/agent-desktop) - ⚡ OS のアクセシビリティツリー経由で macOS 13+・Windows 10 1809+・Ubuntu 24.04+（X11/Wayland）を操作する Apache-2.0 クロスプラットフォーム CLI・C ライブラリ・stdio MCP サーバー（`agent-desktop mcp`）。安定版 [v1.4.1](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1)（2026-12-09）でエコー同期入力とネイティブ Wayland 入力を追加（モデル非依存）。 ![GitHub stars](https://img.shields.io/github/stars/vercel-labs/agent-desktop?style=flat-square)
- [Steelman Labs Dexter-1 0.8B](https://github.com/Steelman-Labs/dexter) - 🆕 **2026年12月10日**。`Hcompany/Holo-3.1-0.8B`（Qwen 3.5 0.8B）から微調整された Apache-2.0 の 0.8B 視覚・言語・行動（VLA）コンピュータ操作カーソル制御モデル。ストリーミングクライアント・推論サーバー・MCP サーバー・公開重み（[HF](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)、[ブログ](https://steelmanlabs.com/blog/dexter-1-08b)）を揃え、LLM プランナーのクリック・ドラッグ・スクロールを実行。 ![GitHub stars](https://img.shields.io/github/stars/Steelman-Labs/dexter?style=flat-square)
- [Open Computer Use (Qwen)](https://github.com/QwenLM/open-computer-use) - 🆕 🇨🇳 **2026年12月11日（[`cua-driver-rs-v0.31.0`](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.31.0) プレリリース）**。アクセシビリティ API 経由で macOS・Linux（X11/XWayland）・Windows を操作する Qwen 公式 Apache-2.0 MCP コンピュータ操作ランタイム（ネイティブドライバ・TS/Python SDK・Chrome 拡張）；**開発スナップショット**であり未解決の macOS クラッシュ調査および未署名 Windows/Linux バイナリの制約あり。 ![GitHub stars](https://img.shields.io/github/stars/QwenLM/open-computer-use?style=flat-square)
- [Open Vetta](https://github.com/openvetta/open-vetta) - 🇨🇳 Apache-2.0 のローカル優先 Electron デスクトップ＋CLI＋SDK エージェント（リポジトリ作成 2026-08-03；安定版 [v0.6.46](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)、2026-12-09）。BYOK モデル・MCP・スキル・プラグイン・自動化・SSH リモート開発・IM ゲートウェイに対応（`lite` ソースビルドは外部バックエンドなし；公式インストーラーは任意で Vetta Serv を有効化可能）。 ![GitHub stars](https://img.shields.io/github/stars/openvetta/open-vetta?style=flat-square)
- [LiveAgent](https://github.com/Stack-Cairn/LiveAgent) - 🇨🇳 MIT ライセンスのローカル優先デスクトップ＋WebUI AI エージェントクライアント（リポジトリ作成 2026-05-24、2.2K+ スター；安定版 [v2.0.44](https://github.com/Stack-Cairn/LiveAgent/releases/tag/v2.0.44)、2026-12-06）。精密ファイル編集・Bash・長期プロセス監視・MCP・Skills・リモート Gateway を搭載。 ![GitHub stars](https://img.shields.io/github/stars/Stack-Cairn/LiveAgent?style=flat-square)
- [Microsoft Sico / Sico-GUI](https://github.com/microsoft/Sico) - 🆕 **2026年12月4日（重み）**。Microsoft の MIT ライセンスデジタルワーカー基盤およびオープンウェイト GUI エージェントモデル群（`0.8B`、`2B`、`4B`、[9B](https://huggingface.co/microsoft/Sico-GUI-9B)）。エージェント操作ログからの継続的データ・モデル共進化を実現。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/Sico?style=flat-square)
- [Perplexity Personal Computer for Windows](https://www.perplexity.ai/hub/blog/personal-computer-on-windows) - 🆕 **2026年7月28日**。Perplexity のマルチモデル・エージェントオーケストレーターが Windows 10/11 に拡大 —— ローカルファイル、ネイティブアプリ + Microsoft 365 スイート、クロスデバイスワークフローを一つのシステムで。Pro/Max/Enterprise 加入者向け。Mac 版（4 月 16 日）と Computex 2026 でプレビューされたハイブリッドローカル / クラウド推論オーケストレーターの延長線上。
- [Claude Computer Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) - Anthropic の Computer Use 機能 —— Claude が画面を見、マウス / キーボードで任意のソフトウェアを自動化。**2026年8月19日**: コンピュータ利用がベータ解除（`computer_toolset_20260801`、バッチ操作、ベータヘッダ不要）；新規のホスト済みビューポート **browser use** ツールセット `browser_toolset_20260801`；Files / Skills API もベータヘッダ不要（[release notes](https://platform.claude.com/docs/en/release-notes/overview)）。
- [macOS Harness](https://github.com/browser-use/macos-harness) - 🆕 **2026年8月17日**。Browser Use 公式の極薄 macOS ハーネス。1 プロセス + 6 プリミティブ（`see` / `key` / `type` / `click` / `ax` / `script`）と実ブラウザ / ファイル。足りない処理はモデルが途中で書く。MIT、761+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fmacos-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChatGPT Agent](https://openai.com/index/introducing-chatgpt-agent/) - Operator（2025 年に廃止）の後継 — ブラウジング、予約、フォーム入力、ウェブタスク自動化のための ChatGPT のエージェントモード。
- [Google Project Mariner](https://deepmind.google/models/project-mariner/) - 📦 **終了**（2026 年 5 月）。ブラウザエージェント研究プロジェクト。機能は Gemini と Chrome に統合された。
- [Microsoft Copilot Agents](https://www.microsoft.com/en-us/microsoft-copilot/) - Microsoft 365 スタック上の自律バックグラウンドエージェント。
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) - コンピュータへの自然言語インターフェース—— LLM にローカルでコードを実行させる。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopeninterpreter%2Fopeninterpreter&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Manus AI](https://manus.im/) - 🇨🇳 クラウド・ローカルハイブリッドモデルの自律汎用 AI エージェント。調査・コーディング・複雑なマルチステップタスクを処理。
- [Genspark](https://www.genspark.ai/) - mixture-of-agents アーキテクチャのオールインワン自律ワークエージェント。電話も掛けられる。
- [Beam AI](https://beam.ai/) - 成功事例に基づきロジックを洗練させる自己学習デスクトップエージェント。
- [AICraft](https://github.com/Easlie114514/AICraft) - 🆕 ⚠️ 🇨🇳 **未検証**（2026 年 6 月作成、メンテナ 1 名、実績は限定的 —— 網羅性のために掲載。利用前に各自で評価すること）。LLM スキル・MCP ツール・RAG データソース・メモリをホットスワップ可能なモジュールとして扱う Windows デスクトップの「AI 能力ランチャー」。Minecraft の mod のように読み込むという触れ込み。DeepSeek のワンクリック設定、ロール別の感情ポートレート、3 階層メモリ、トークン課金；ポータブル exe でインストール不要。Python FastAPI + React 19 + ChromaDB、Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FEaslie114514%2FAICraft&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft Copilot Studio Computer-Using Agents](https://techcommunity.microsoft.com/blog/copilot-studio-blog/computer-using-agents-in-microsoft-copilot-studio-are-now-generally-available/4519427) - **2026 年 5 月 13 日 GA**。Copilot Studio 内で、UI を介して Web サイトやデスクトップアプリを直接操作するエージェントを構築可能 —— Microsoft 365 / Power Platform 全体で利用できる、Claude Computer Use に対する Microsoft 純正の回答。
- [ChatGPT Workspace Agents](https://venturebeat.com/orchestration/openai-unveils-workspace-agents-a-successor-to-custom-gpts-for-enterprises-that-can-plug-directly-into-slack-salesforce-and-more) - **リサーチプレビュー 2026-04-22、クレジット課金化 2026-05-06、EKM 対応 2026-05-07**。OpenAI の Custom GPTs の企業向け後継 —— クラウド側で動き、ファイルアクセス、コード実行、Slack / Google Drive / Salesforce などとのコネクタを持ち、スケジュール実行も可能。Business / Enterprise / Edu / Teachers 向けに提供され、Codex をバックエンドに採用。⚠️ **Custom GPTs 終了**：[Custom GPTs は **2026年12月11日** に終了予定](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)（FedRAMP および承認済み Enterprise 猶予対象のみ **2027年2月28日** まで延長）。移行先はプラグインとなり、カスタム Actions は引き継がれず再構築が必要、選択モデルも引き継がれない。
- [NVIDIA NOCA（NVIDIA Open Computer Agent）](https://github.com/NVIDIA/NOCA) - 🆕 🧪 **Apache-2.0（[v0.0.1](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.1)、2026-12-16；4.2K+ stars）**。NVIDIA OpenShell 内でエージェントを実行し、資格情報をホスト側に隔離しつつ 5 つの決定的スコープ制御を施す実験的 Computer Use 研究ツールキット（Go CLI、Pydantic AI 基盤 Python エージェント、HTTPS デスクトップ／ブラウザ／ターミナル制御；[arXiv:2612.29645](https://arxiv.org/abs/2612.29645)、[NVIDIA Research ブログ](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)；モデル重みは非同梱）。 ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/NOCA?style=flat-square)
- [MiniSkydive](https://github.com/MiG-NJU/MiniSkydive) - 🆕 **Apache-2.0（[arXiv:2612.35593](https://arxiv.org/abs/2612.35593)、2026-12-21 提出；787★）**。外部ビジョン／リアルタイムモデルを呼び出す学習不要の全二重リアルタイム Computer Use エージェント（macOS 完全版、Windows/Linux/Android プレビュー；OSWorld-Verified でステップ数 18.4% 減・Freefall 比 +28.1% は著者報告であり独立順位確認なし）。 ![GitHub stars](https://img.shields.io/github/stars/MiG-NJU/MiniSkydive?style=flat-square)

---

## 🌐 ブラウザと Web エージェント

*実ブラウザを介して Web と対話するエージェント—— ナビゲーション、クリック、スクレイピング、マルチページワークフローをこなすフレームワークとインフラ。*

- [Claude ブラウザタスク管理（保存ログイン・セキュアフォーム・2FA コード検索）](https://claude.com/changelog/saved-logins-for-browser-tasks) - 🆕 **2026年12月18日（商用 Claude ブラウザ制御）**。米国 Pro/Max/Ultra クラウドブラウザ向け**保存ログイン（ベータ）**（既定パスキー保護、Anthropic が鍵を保持する常時許可も選択可）、有料／Team／Enterprise 向け [PIN・API キー用セキュアフォーム](https://claude.com/changelog/secure-form-pins-and-api-keys)、および[2 段階認証コード検索](https://claude.com/changelog/claude-finds-verification-codes)（Team プラン GA、Enterprise は **2027-01-19** に既定有効化、入力にはユーザー承認必須）を追加。
- [Tencent BrowserSkill](https://github.com/Tencent/BrowserSkill) - 🇨🇳 Codex・Claude Code・Cursor・OpenClaw 等のエージェントをユーザーのログイン済み実ブラウザに接続する MIT CLI（`bsk`）＋Chrome/Edge 拡張（独立 Agent Window・明示的タブ借用・構造化抽出・`bsk mcp`）；安定版 [`cli-v0.6.0`](https://github.com/Tencent/BrowserSkill/releases/tag/cli-v0.6.0)（2026-11-30）、Firefox 対応は 2026-12-11 マージ済み（未タグ付け）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/BrowserSkill?style=flat-square)
- [Karpo Decision 27B Act + karpo-browser](https://github.com/machinepulse-ai/karpo-browser) - 🆕 **2026年11月27日**。トークンを生成せず 1 回の順伝播でページ操作を選択する 26.1B 意思決定モデル（[HF 重み](https://huggingface.co/MachinePulseAI/karpo-decision-27B-act)）と TypeScript エージェントループを組み合わせた Apache-2.0 の System-1/System-2 ブラウザエージェント基盤。Browserbase Benchmark v2 の主要 38 課題で 84%（約 218 秒、モデル費用約 $0.096/課題）はチーム独自計測であり公式順位表登録ではない。 ![GitHub stars](https://img.shields.io/github/stars/machinepulse-ai/karpo-browser?style=flat-square)
- [OpenCLI](https://github.com/jackwener/OpenCLI) - 任意の Web サイトを CLI 化し、ログイン済み Chrome を Claude Code・Cursor・MCP クライアントなどへ橋渡しする Apache-2.0 自動化ツール。 ![GitHub stars](https://img.shields.io/github/stars/jackwener/OpenCLI?style=flat-square)
- [MolmoWeb2](https://huggingface.co/allenai/molmoweb2_9B) - 🆕 **2026年11月30日**（**2026年12月16日** に [2B 重み](https://huggingface.co/allenai/molmoweb2_2B) を追加）。Ai2 による Apache-2.0 完全オープンマルチモーダル Web エージェントモデル群（`2B`・`4B`・`9B`・`27B`；Ollama `v0.40.24` でローカル実行対応）。画面スクリーンショットからブラウザ操作をツール呼び出しとして出力し、訓練データとコードも公開。
- [agent-qa](https://github.com/vostride/agent-qa) - 自然言語で記述した Web・モバイルテストを実行し、UI 操作を自己修復しながら過去の実行から学習する、オープンソースの自己改善型 QA エージェント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvostride%2Fagent-qa&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cloudflare Kitesurf](https://blog.cloudflare.com/kitesurf/) - 🆕 **2026年8月6日（ベータ、Cloudflare Agents Week）**。Cloudflare が AI エージェント専用に設計したサーバーレスブラウザ。Workers 上で動作し、セッションごとに独立・ステートレスで、ピクセル完璧なレンダリングよりもトークン効率と低リソース消費を優先。Puppeteer と Playwright をサポート；スクリーンショットワークロードで **Chromium 比 CPU 3.1 分の 1・メモリ 4.7 分の 1**、Web Platform Tests 21.5 万件超をパス。ベータ期間中は Browser Rendering 経由で無料。制限：動画再生・WebGL・永続認証は非対応。
- [Browser Harness](https://github.com/browser-use/browser-harness) - コーディングエージェントが CDP でユーザーの Chrome を操作する MIT ツール。2026-11-01 時点で 18.8K stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fbrowser-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - AI エージェント向け Python ブラウザー自動化ライブラリ。MIT；[1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)（2026-12-08）はページ DOM への要素注入をやめ DevTools オーバーレイで操作ハイライトを描画。
- [Stagehand](https://github.com/browserbase/stagehand) - Browserbase 製の「ブラウザエージェント用 SDK」— 型付きの act / extract / observe プリミティブを Playwright 上で提供。4.4（2026-11-05）は browser.disconnect() とクラッシュ耐性セッションを追加。MIT。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowserbase%2Fstagehand&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Steel Browser](https://github.com/steel-dev/steel-browser) - AI エージェント用オープンソースブラウザ API —— セッション永続化とプロキシローテーションを備えたサンドボックス Chromium。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsteel-dev%2Fsteel-browser&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Skyvern](https://github.com/Skyvern-AI/skyvern) - LLM とコンピュータ・ビジョンでブラウザベースワークフローを自動化。AGPL-3.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSkyvern-AI%2Fskyvern&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentQL](https://github.com/tinyfish-io/agentql) - クエリ言語 + Playwright 統合でセマンティックな Web 抽出。動的 / 乱雑なページでもロバスト。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftinyfish-io%2Fagentql&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hyperbrowser MCP](https://github.com/hyperbrowserai/mcp) - ホステッドのヘッドレスブラウザフリートを MCP サーバーとして公開。標準ツールインターフェースで Claude / GPT / LangChain にプラグイン。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhyperbrowserai%2Fmcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - マイクロソフト公式の Playwright サーバーを MCP ツールとして公開（Apache-2.0；安定版 [v0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)、2026-12-17、セッション分離と信頼性修正）。プロダクショングレードの自動化。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmicrosoft%2Fplaywright-mcp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MultiOn](https://theagi.company/) - 📦 ステップ推論 + メモリを内蔵したホステッド型ブラウザエージェントプラットフォーム；multion.ai は現在 AGI, Inc.（theagi.company）にリダイレクト。クローズドコード。
- [Browserbase](https://www.browserbase.com/) - AI エージェント専用のヘッドレスブラウザインフラ — ステルス、セッション永続化、captcha 処理、オブザーバビリティ。Navigation Policies（2026-11-04）でサイト種別や個別ドメインへのアクセスを許可・遮断できる。
- [BrowserOS](https://www.browseros.com/) - AI エージェントを内蔵した初のオープンソースブラウザ —— プライバシー優先の Chrome 代替。コードなしで自然言語によるタスク自動化が可能。ローカル優先設計で、Perplexity Comet や Arc の AI 機能と対抗。
- [Vercel Agent Browser](https://github.com/vercel-labs/agent-browser) - AI エージェント向けのヘッドレスブラウザ自動化 CLI。2026 年 6 月リリースで Core Web Vitals（LCP/CLS/TTFB/FCP）用の `vitals` コマンド、SPA ナビゲーション用 `pushstate`、アウトオブプロセスのプラグインシステム、MCP サーバーモード、ホスト環境向け `@agent-browser/sandbox` を追加。Apache-2.0、37K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvercel-labs%2Fagent-browser&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) - エージェント、ツール、ワークフロー向け Python フレームワーク。2.x 機能系と 1.x 保守系を区別；2.x [v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)（2026-12-17）＆1.x セキュリティ版 [v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)（2026-12-18）。
- [WebBrain](https://webbrain.one) - 🆕 **2026 年 7 月**。Chrome + Firefox 向けのオープンソース MIT ブラウザ拡張機能。ローカルまたはクラウド LLM で Web タスクを自動化。"Ask モード" は読み取り専用の要約・データ抽出；"Act モード" はクリック・フォーム入力・ナビゲーション。ローカルファーストな設計 —— llama.cpp / Ollama 使用時はデータがデバイスから出ない。
- [Muse Spark 1.1（Web エージェント）](https://artificialanalysis.ai/models/muse-spark) - 🆕 💰 **2026-07-09**。Meta Superintelligence Labs 初の有償エージェントモデル。Meta Model API のパブリックプレビュー経由で提供 — WebArena-Verified で 69.0（首位の Claude Opus 4.8 の 71.2 に次ぐ）。
- [Firecrawl v2](https://github.com/firecrawl/firecrawl) - 🆕 **v2.11.0、2026 年 6 月**。エージェント型 Web スクレイピングプラットフォームの大型アップデート：JavaScript レンダリング改善、ライブクロール Webhook、バッチ URL 処理。150K+ stars。AGPL-3.0（SDK は MIT）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ffirecrawl%2Ffirecrawl&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) - 🆕 Anthropic のブラウザエージェント Chrome 拡張 — Claude がタブを横断してナビゲート、フォーム入力、操作を実行。⚠️ 2026 年 7 月の研究で悪性拡張によるプロンプトインジェクションのリスクが判明 — 利用前に権限を確認のこと。
- [Perplexity Comet](https://www.perplexity.ai/comet) - Comet Assistant（バックグラウンドエージェント）を備えた Perplexity のエージェント型 AI ブラウザ；2025 年 10 月から無料ティアあり；Perplexity は 2026 年 6 月に Comet 向けに $200M を調達。
- [Safari MCP Server](https://developer.apple.com/safari/technology-preview/) - 🆕 **2026-07-01（Safari Technology Preview 247）**。Apple のネイティブブラウザレベル MCP 統合 —— Safari がブラウジングコンテキスト・タブ管理・ページコンテンツを MCP クライアントへ公開。ネイティブ MCP をサポートした初のメジャーブラウザ。開発者プレビューのみ。
- [Dew Browser](https://dewbrowser.com) - 🆕 **2026年12月3日（GA）**。Chromium と WebKit 上に構築された macOS 15+ Apple Silicon 向けフリーミアム型エージェントブラウザ。ワークスペース・自動タブ整理（`Tidy`）・閲覧履歴検索（`Hindsight`）・`Dew Agent`・CLI/MCP 連携を搭載。

---

## 🗣️ 音声とマルチモーダルエージェント

*音声対応 ・ マルチモーダル AI エージェントプラットフォーム。*

- [StepFun StepAudio 3 シリーズ](https://platform.stepfun.com/docs/zh/announcements/stepaudio-3-release) - 🆕 🇨🇳 **2026年12月18日（商用ホスト型 API GA；公開重みなし；[音声モデル文書](https://platform.stepfun.com/docs/zh/guides/models/audio)）**。StepFun の `stepaudio-3-realtime`（割り込み・相槌・ツール呼び出し対応全二重）、`stepaudio-3-chat`、`stepaudio-3-gen`（多話者対話・効果音）、`stepaudio-3-music` が正式版へ移行（プレビュー ID は **2026-12-31** 失効）、更新版 `stepaudio-3-tts` および `stepaudio-3-asr` を併設。
- [IndexTTS 2.5（Bilibili）](https://github.com/index-tts/index-tts) - 🆕 🇨🇳 **2026年8月（[v2.5.0](https://github.com/index-tts/index-tts/releases/tag/v2.5.0)、[arXiv:2601.03888](https://arxiv.org/abs/2601.03888)）**。意味コーデック圧縮と GRPO 事後学習を備えた Bilibili のゼロショット多言語感情 TTS（中国語・英語・日本語・スペイン語・アラビア語）。非 OSI **bilibili Model Use License Agreement** 下で公開（MAU 1 億人超または年商 10 億人民元超は別途許諾が必要）。 ![GitHub stars](https://img.shields.io/github/stars/index-tts/index-tts?style=flat-square)
- [Inworld Realtime STT-1.5](https://inworld.ai/blog/introducing-realtime-stt-1-5) - 🆕 **2026年12月17日（商用ホスト型 API GA、音声認識モデルの公開重みなし；[リリースノート](https://docs.inworld.ai/release-notes/stt)）**。30 言語の同期・双方向 WebSocket ストリーミング・非同期エンドポイントに対応する音声認識 API（`inworld/inworld-stt-1.5`、全プラン `$0.10`/音声時間、`inworld/inworld-stt-1` も利用継続）。Inworld の Apache-2.0 ストリーミング発話区間／ターン終了検出モデル **SAVA**（[`inworld-ai/sava`](https://github.com/inworld-ai/sava)、[Hugging Face](https://huggingface.co/inworld/sava)）と連携（英語会話社内セットでの WER 34% 低減はベンダー報告）。
- [VoiceStudio](https://github.com/debpalash/VoiceStudio) - 🆕 **AGPL-3.0（安定版 [v0.6.1](https://github.com/debpalash/VoiceStudio/releases/tag/v0.6.1) 2026-12-12；`v0.6.2-beta.1` は 12/19 プレリリース；131K+ stars；[`voicestudio.sh`](https://voicestudio.sh)）**。646 言語での音声クローン・声質デザイン・動画吹き替え・音声入力・文字起こし・オーディオブック生成に対応する完全ローカル実行のオープンソース AI 音声スタジオ。 ![GitHub stars](https://img.shields.io/github/stars/debpalash/VoiceStudio?style=flat-square)
- [Meta Muse Realtime Voice（`muse-realtime-voice-1.0`）](https://dev.meta.ai/docs/muse-realtime-voice) - 🆕 **2026-12-17（Meta Model API 商用ホスト型 GA、公開重みなし；[研究ブログ](https://research.meta.ai/blog/muse-realtime-voice)）**。WebSocket 経由の音声対音声モデル。11 言語・200 超のプリセット音声・割り込み対話・60 分上限・クライアント／サーバー非同期委任（LiveKit・Pipecat 中継対応）を備え、接続時間 **$0.02/分**（無音含む）＋委任推論トークン別課金（Meta 報告の Artificial Analysis Speech-to-Speech Index は 87・$1.41/時）。
- [Anthropic Claude 音声モード、Quick Write（ベータ）＆Live Translate（ベータ）](https://claude.com/resources/articles/talk-instead-of-type) - 🆕 **2026-12-17（商用；[Quick Write 変更履歴](https://claude.com/changelog/dictate-with-quick-write)）**。**音声モードのタスク実行（GA）**は Pro/Max/Ultra/Team 向けに会話しながら資料・スライド・表計算の多段階作成を実行（50 言語、英語以外はベータ）；**Quick Write（ベータ）**は macOS/Windows/Linux のデスクトップ他アプリへ直接音声入力・整形（60 言語；Free/Pro/Max/Ultra 対象、端末・パスワード欄および Team/Enterprise 除く）；**Live Translate（ベータ）**は iOS/Android で 1 台共有の音声翻訳を提供（Pro/Max/Ultra、50 言語）。
- [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) - 🆕 🧪 **2026年12月17日（限定パブリックプレビュー、商用；公開重みなし）**。Thinking Machines Lab の総約 410B / 稼働約 11.6B リアルタイム音声・マルチモーダル対話モデル。米国 18 歳以上向け無料プレイグラウンド（回数上限あり・Inkling 2 Small バックエンド・学習不使用）および MCP ツール呼び出し対応のデザインパートナー API プレビュー／ウェイトリストを提供（記事内 AA Speech-to-Speech Index はベンダー報告）。
- [Tencent LIVoice-Simul-4B](https://huggingface.co/tencent/LIVoice-Simul-4B) - 🆕 🇨🇳 **2026年12月16日（Apache-2.0 公開重み、HF 自動ゲート；[arXiv:2612.26159](https://arxiv.org/abs/2612.26159)）**。中・英・日・韓 10 方向を話者声質保持で同時音声翻訳する Tencent の `0.6B`/`4B` Thinker–Talker ストリーミングモデル群（`RelayCache`・`FluentS2STBench` 付属）。
- [MOSS-Live 1.1](https://www.moss.cn/en/models/moss-live) - 🆕 🇨🇳 **2026年12月14日（商用ホスト型 API；公開重みなし）**。前景対話モデルと背景推論・ツール呼出を組み合わせ、同時通訳・意味的割り込み・Always-On 待機モード・多人数話者識別に対応する全二重リアルタイム音声映像対話システム（`moss-live-1.1`；GitHub [`OpenMOSS/MOSS-Live`](https://github.com/OpenMOSS/MOSS-Live) は文書・デモのみでライセンス未記載；API 音声 ¥0.25/分・映像 ¥0.40/分・待機 ¥0.08/分、12/14〜20 無料キャンペーン；ベンチマークおよびロボット／グラス導入事例はベンダー報告）。
- [SmartCall](https://gitee.com/gdzWork/SmartCall) - 🆕 🇨🇳 **2026年12月14日（[v2.1.1](https://github.com/g-mr/SmartCall/releases/tag/v2.1.1)）**。Apache-2.0 オープンソース AI コールセンター基盤（Java 21 / Spring Boot 3 / Asterisk / LiveKit）。発着信、Python 3 段構成または Java 全二重音声パイプライン、VoxLock 周囲割り込み防止（`v2.1.0`）、インテリジェント IVR/DTMF フロー制御（`v2.1.1`）に対応。
- [ByteDance Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) - 🆕 **2026年7月31日**。単発 30 秒の音声 + 映像合成（マルチラウンド延長対応）に対応する初の大規模 AI 動画生成モデル；1 パスで最大**画像 30 枚 + 動画クリップ 10 本 + 音声クリップ 10 個**をマルチモーダル参照入力として使用可能；ローカル動画編集。Jimeng AI と Doubao Pro で展開中；API は BytePlus ModelArk のプレリリース経由。
- [xAI Grok Voice Think Fast 2.0](https://x.ai/) - **2026-07-29**（`grok-voice-2.0` は 2026 年 10 月の[リリースノート](https://docs.grok.com/developers/release-notes)で**非推奨化**；同額 `$0.08/分`・API 変更なしの **`grok-voice-3.0`** または **`grok-voice-latest`** へ移行推奨、停止日は未公表）。音声対音声 API（2.0 当時は初回バイト 1.25秒→0.70秒、24言語書き起こし 1.4 倍、推論トークン −60% を報告）。
- [AgentLine](https://agentline.cloud/) - ⚠️ **Unverified.** AI エージェント向けテレフォニー基盤 —— 電話番号の発行、発信／着信、リアルタイム文字起こしを JSON で webhook に流す。エージェント音声パイプライン用途に絞った Twilio の軽量代替を標榜。提出者は有料ユーザー 30+ と主張するが、第三者の採用事実は未確認。
- [ElevenLabs](https://elevenlabs.io/) - 業界トップの AI 音声合成、クローン、会話 AI。**[5 億ドルのシリーズ D、評価額 110 億ドル](https://elevenlabs.io/blog/series-d)**（2026 年 2 月 4 日クローズ、Sequoia リード；累計調達額 7.81 億ドル超）。同時に ARR **5 億ドル**突破 —— 2026 年下半期に入る時点で最も資金力のある音声 AI 専業ベンダー。**2026年11月16日**：[東京拠点の日本語音声 AI ラボ Kotoba Technologies の買収を発表](https://elevenlabs.io/blog/kotoba)（一次発表では買収額非公表）。
- [Vapi](https://github.com/VapiAI/server-sdk-python) - 音声 AI エージェントを構築・テスト・展開するプラットフォーム。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVapiAI%2Fserver-sdk-python&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Retell AI](https://www.retellai.com/) - プロダクション対応の会話型音声 AI エージェント。
- [Bland AI](https://www.bland.ai/) - 企業向け AI 電話プラットフォーム。
- [Hermes](https://buildwithhermes.com/) - 🆕 ⚠️ **未検証（創業者ベータ）。** 代理店向けホワイトレーベル音声エージェントプラットフォーム：エージェント、ネイティブ CRM、アウト/インバウンドキャンペーン編成、クライアント別従量課金を一体化。$149/月〜。独立した採用実績は未確認。
- [LiveKit Agents](https://github.com/livekit/agents) - リアルタイム音声・映像エージェントフレームワーク。安定版 [livekit-agents@1.9.7](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.7)（2026-12-22）は `livekit-plugins-polyai`（知識トピック＆ツール呼出付きリアルタイム音声）・VLM Run リアルタイムビジョン（`vlmrun.LLM` の WebSocket 破壊的変更）・Gradium `FullDuplexTTS`・`can_receive_sensitive_data=["call_input"]` を追加（`1.9.6` の Gemini Helium＆GPT-6.3 Astra 対応を継承；プレリリース [livekit-agents@2.0.0b3](https://github.com/livekit/agents/releases/tag/livekit-agents%402.0.0b3) 2026-12-19 ベータは発信 SIP の AMD v1 応答判定と `machine-ivr` 向け既定 IVR ナビゲーションを復活）。
- [ByteDance SeedRealtime](https://technode.com/2026/08/05/bytedance-launches-seedrealtime-full-duplex-audio-video-model/) - 🆕 🇨🇳 **2026年8月5日**。ByteDance のネイティブ音声視覚フルデュプレックス LLM——音声・映像・テキストのストリームを連続処理し、リアルタイムに「見て、聞いて、話す」を同時に行う。従来のカスケード型音声エージェントパイプラインを置き換え；豆包（Doubao）アプリに統合。公開 API・モデルウェイトなし。
- [Pipecat](https://github.com/pipecat-ai/pipecat) - 音声・マルチモーダル対話エージェント向け Python フレームワーク。BSD-2-Clause; [v1.8.1](https://github.com/pipecat-ai/pipecat/releases/tag/v1.8.1) (2026-08-27).
- [Vocode](https://github.com/vocodedev/vocode-core) - 💤 **Stale**（最終リリース 2024-06）。音声ベース LLM エージェントライブラリ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvocodedev%2Fvocode-core&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bolna](https://github.com/bolna-ai/bolna) - エンドツーエンドのオープンソース音声 AI。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbolna-ai%2Fbolna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cartesia](https://www.cartesia.ai/) - 超低遅延のリアルタイム会話型音声 AI。
- [Meta Voice AI](https://ai.meta.com/) - 旧 PlayHT/Play.ai チームの技術を Meta AI ・ AI キャラクター、ウェアラブルに統合。Play.ai は 2025-12-31 にサービス終了。
- [Sesame](https://www.sesame.com/) - 感情理解と自然会話を備えた音声 AI コンパニオン。
- [ElevenAgents](https://elevenlabs.io/agents) - 🆕 ElevenLabs のフルスタック音声エージェント基盤（2026 年 4〜5 月更新）。MCP 対応、マルチモーダルメッセージ、会話トピック発見、ナレッジベース検索、ツール呼び出し前の音声制御を提供。音声エージェント基盤として初めて AIUC-1 認証を取得。
- [Cartesia Line](https://cartesia.ai/blog/introducing-line-for-voice-agents) - コードファースト音声エージェント基盤（2025 年 8 月ローンチ）。Cartesia の Sonic TTS + Ink STT 上に構築され、バックグラウンド推論とオンプレデプロイに対応。first audio まで約 40〜90ms。
- [Deepgram Voice Agent API](https://deepgram.com/product/voice-agent-api) - 🆕 STT（Nova-3）+ LLM ルーティング + TTS（Aura-2）+ 通話中 10 言語切り替え対応の Flux 会話型 STT を 1 エンドポイントで束ねた。
- [OpenAI Realtime API (GPT-Realtime-2)](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) - 🆕 **2026 年 5 月 7 日**。並列ツール呼び出しと 128K コンテキストに対応した GPT-5 クラス推論の音声版；GPT-Realtime-Translate / GPT-Realtime-Whisper と同時リリース。2026-07-06 に gpt-realtime-2.1 / 2.1-mini へ更新（英数字認識・ノイズ処理の改善、低遅延化）。
- [Dograh](https://github.com/dograh-hq/dograh) - オープンソース・セルフホスト型の音声 AI プラットフォーム —— Vapi / Retell のオープン代替。オンプレ運用、Speech-to-Speech または LLM/STT/TTS のいずれも BYOK。ビジュアルワークフロービルダー、MCP ネイティブ、テレフォニー対応。BSD-2-Clause、4K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdograh-hq%2Fdograh&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hume TADA](https://github.com/HumeAI/tada) - テキストと音響を1:1で整列する音声言語モデルで、TADA-1B と多言語 TADA-3B-ML を提供；コードは MIT、重みは Llama 3.2 Community License。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumeAI%2Ftada&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenYabby](https://github.com/OpenYabby/OpenYabby) - macOS 向けオープンソースの音声駆動型マルチエージェントオーケストレーター — Realtime API + CLI ランナー + マルチチャネル連携。リードエージェントが計画を立て、レビューと QA をサブエージェントに委任します。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenYabby%2FOpenYabby&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Grok Voice Agent Builder](https://x.ai/news/grok-voice-agent-builder) - 🆕 **2026-07-01**。Grok Voice 上で本番音声エージェントを構築する xAI のノーコードプラットフォーム — 無料の電話番号プロビジョニング付きテレフォニー、ナレッジコレクション、ツール / MCP コネクタ、ガードレール、80+ の音声と約 2 分のボイスクローン；ベータ期間中 $0.05/分。
- [GPT Voice](https://openai.com/) - 🆕 **2026-07-23**。ChatGPT Work 向けの OpenAI 音声インターフェース——GPT-Live 技術で動作し、自然言語の音声コマンドでマルチステップエージェントワークフローを指示できる。⚠️ **2026年12月11日**：[ChatGPT の設定 → 音声から Advanced / Standard Voice が終了](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)し、既存の選択は Live / GPT-Live へ既定移行（ライブ映像・画面共有や読み上げの例外あり；API 停止ではない）。
- [Sophon-Realtime v2 (29B)](https://github.com/adventists-ai/sophon-realtime) - 🆕 **2026年12月8日（[v2.0.0](https://github.com/adventists-ai/sophon-realtime/releases/tag/v2.0.0)）**。Apache-2.0 のオープンウェイト全二重音声モデル（[重み](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B)、4-bit で 32 GB GPU / MLX 約 23 GB；視覚・音声クローン・ツール呼び出し・Live モードはホスト版 Space/API で先行提供中、オープン版パッケージへ後日反映予定；ベンチマークは自己測定）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fadventists-ai%2Fsophon-realtime&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AmphionLive](https://github.com/AmphionTeam/AmphionLive) - 🆕 **2026年12月8日〜9日**。Apache-2.0 コード・データ・0.6B〜9B モデル・ライブハーネスを公開するオープンソース全二重音声対話エージェント。DeepSeek Harness・Pi・Claude Code・Codex CLI に接続可能（[arXiv 2612.13684](https://arxiv.org/abs/2612.13684)、論文は CC BY-SA 4.0；ベンチマークは著者報告）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAmphionTeam%2FAmphionLive&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) - 🆕 🇨🇳 Alibaba Qwen Audio チームによる Apache-2.0 リアルタイム音声ランタイム。ツール実行中もエージェントの対話と処理を継続でき、[v2.2.0](https://github.com/QwenAudio/qwen-audio-agent/releases/tag/v2.2.0)（2026-12-06）で GPT Live・Qwen Audio 3.1 Live バックエンドおよび ACP/A2A 連携を追加（[arXiv 2609.25195](https://arxiv.org/abs/2609.25195)）、3.3K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenAudio%2Fqwen-audio-agent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [InternLM Sage-Interaction](https://github.com/InternLM/Sage-Interaction) - 🆕 🇨🇳 **2026年11月23日（[arXiv:2612.02084](https://arxiv.org/abs/2612.02084)）**。MiniCPM-o 4.5 基盤の Apache-2.0 9B 全二重オムニ対話モデル（[Hugging Face 重み](https://huggingface.co/internlm/Sage-Interaction)）。音声・映像ストリーミング同時送受信（割り込み・相槌・能動的視覚応答）と会話中の非同期バックグラウンドエージェント委任に対応（著者報告 FD-Bench V1.5 80.73）。 ![GitHub stars](https://img.shields.io/github/stars/InternLM/Sage-Interaction?style=flat-square)

---

## 📱 パーソナル AI エージェント

- [OpenMausBot](https://github.com/milind-soni/OpenMausBot) - 🆕 **Apache-2.0** ローカル優先 Electron デスクトップチャットクライアント（32K+ stars；リポジトリ作成 2026-08-11；[v0.1.209](https://github.com/milind-soni/OpenMausBot/releases/tag/v0.1.209)、2026-12-16）。ローカル導入済み Claude Code / Codex CLI（および Grok）をサイドバーのチャット連絡先として管理し、ボット別の性格・モデル・クラウド仮想環境・外部アプリ連携を提供（Grok Bot / Meta Muse のオープンソース代替、xAI・Meta・OpenAI・Manus とは無関係；別途有料 MausBot Cloud あり）。 ![GitHub stars](https://img.shields.io/github/stars/milind-soni/OpenMausBot?style=flat-square)
- [TaroBird](https://github.com/cloveric/tarobird) - 🆕 ⚠️ **未検証**（2026-11-05 作成の新しい単独メンテナリポジトリ；740+ stars；Windows インストーラ未署名；ボットは作業フォルダを共有し **OS サンドボックスではない**）。Codex・Claude Code・Kimi Code・DeepSeek Harness・Antigravity・Pi・OpenCode の公式 CLI をチャットボットとして動かす **AGPL-3.0** セルフホスト IM 風 ADE（[v1.11.5](https://github.com/cloveric/tarobird/releases/tag/v1.11.5)、2026-12-18；モバイルは `v1.11.4` 維持）。LAN・Tailscale・VPS リレー経由で macOS/Windows/Linux/iOS/Android 連携に対応（iOS 版は中国本土 App Store 未掲載）。 ![GitHub stars](https://img.shields.io/github/stars/cloveric/tarobird?style=flat-square)
- [SuperNori（Nori Family Hub AI エージェント）](https://heynori.com/) - 🆕 **2026年12月8日（商用ハードウェア＋サブスクリプション；Hub 所有者限定、ウェイトリスト順次開放）**。15.6 インチ Nori Family Hub タッチパネル（特別価格 $269 / 定価 $369）上で電話発信・メール送信・買い物・家族カレンダー・献立・リスト管理を担う家庭共有パーソナル AI エージェント。
- [PiBot](https://github.com/pibotspace/PiBot) - 🆕 🇨🇳 ⚠️ **未検証**（2026-11-21 作成の新しいリポジトリ；1K+ stars）。macOS・Windows・Linux・Android 向けに Claude Code・Codex・Copilot・Kimi Code・Qwen Code・Cline を統合する **Apache-2.0** ローカル優先マルチボットエージェントチーム（[v0.3.0](https://github.com/pibotspace/PiBot/releases/tag/v0.3.0)、2026-12-18）。危険操作の確認、WSL2/Windows サンドボックス隔離、MCP、Webhook、オプトインスマホ画面操作に対応。 ![GitHub stars](https://img.shields.io/github/stars/pibotspace/PiBot?style=flat-square)
- [Hob](https://github.com/FFatTiger/hob) - 🆕 🇨🇳 **MIT（[v1.30.0](https://github.com/FFatTiger/hob/releases/tag/v1.30.0)、2026-12-16；143 stars）**。バックグラウンドジョブ実行、ワークスペース分離サブボットへの委任と共有長期メモリ、個別クラウドデスクトップ／ブラウザ引き継ぎ、MCP、制御／作業モデル分離を備えるセルフホスト個人アシスタント（npm/Docker）。 ![GitHub stars](https://img.shields.io/github/stars/FFatTiger/hob?style=flat-square)
- [Project N.E.K.O.（猫娘計画）](https://github.com/Project-N-E-K-O/N.E.K.O) - 🇨🇳 **Apache-2.0** オープンソースマルチモーダルコンパニオンエージェントエコシステム（3.3K+ stars；リポジトリ作成 2025-06-29、WAIC 2026 で Bilibili が展示）。リアルタイム音声・視覚、デスクトップ画面認識、長期記憶、Live2D/3D アバター、ゲーム伴走、プラグインマーケットを備える。 ![GitHub stars](https://img.shields.io/github/stars/Project-N-E-K-O/N.E.K.O?style=flat-square)
- [AstrBot](https://github.com/AstrBotDevs/AstrBot) - 🇨🇳 **AGPL-3.0** マルチ IM 対応 AI エージェントアシスタント＆開発フレームワーク（48K+ stars）。QQ・OneBot v11・Telegram・WeCom・WeChat 公式・Feishu・DingTalk・Slack・Discord・LINE を接続し、内蔵ハーネス・3,000 超プラグイン・Agent Sandbox・Web ChatUI を提供。安定版 [v4.30.5](https://github.com/AstrBotDevs/AstrBot/releases/tag/v4.30.5)（2026-12-16）で WeChat QR 認証・ツール呼出思考署名・コンテキスト圧縮を修正し OpenCode Go を追加。 ![GitHub stars](https://img.shields.io/github/stars/AstrBotDevs/AstrBot?style=flat-square)
- [Instinct](https://instinct.co/) - 🆕 💰 メッセージ・通話ネイティブの商用パーソナル AI アシスタント（Web ポータル＆Android アプリ）。テキストや音声でレストラン・航空券予約、請求支払、旅行計画、能動的な予定変更を実行（公式未掲載の報道上の資金調達・評価額・移行情報は除外）。**2026年12月21日**：Amazon と提携し [Amazon Shopping MCP（`Alexa for Shopping`）](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping) 経由で米国 iMessage/RCS 向けのアカウント連携不要な商品発見を開始（決済は Amazon 側で実施）。
- [Gemini アプリ Agent（コンシューマー版）](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) - 🆕 **2026年12月14日（無料順次展開、世界一斉 GA ではない）**。コンシューマー向け Gemini アプリの専用 Agent タブ（米国・カナダ・豪州・韓国から Android/iOS/Web/macOS/Windows で提供開始、現時点で英国・EEA 対象外；企業向け Workspace Gemini Agent & Minis とは別製品）。単一の継続会話内で Google Cloud Agent Compute Engine のハードウェア隔離 VM により Web 作業を並列実行し、送信・購入はユーザーが承認；**2026-12-15（[リリースノート](https://gemini.google/us/release-notes/?hl=en)）**：Mac 版 Gemini アプリのデスクトップ操作を米・印・日・韓の無料ユーザーへ拡大し Apple 純正アプリ連携を追加。
- [OpenWorker](https://github.com/andrewyng/openworker) - 🧪 リサーチ・執筆・コードレビュー・タスク実行向けの MIT オープンベータ版デスクトップエージェントアプリ、ハーネス SDK および `workerbots` 端末。BYO クラウドキーまたはローカル Ollama と任意の NVIDIA OpenShell サンドボックスに対応（macOS ビルドは署名・公証済み、Windows x64 ビルドは未署名）。 ![GitHub stars](https://img.shields.io/github/stars/andrewyng/openworker?style=flat-square)
- [JoyAI（京東）](https://jdcorporateblog.com/jd-com-launches-joyai-beta-a-personal-ai-agent-that-turns-everyday-requests-into-action/) - 🆕 🇨🇳 **2026年12月1日（中国招待制ベータ；12月7日英語発表）**。JD.com の商用パーソナル AI エージェント（`joyai.com`・Android アプリ、iOS 予定）。JD の小売・物流・医療・出前・家事サービスおよび DiDi・CaoCao・マクドナルド・Luckin・WeRead など外部アプリを横断して購入や予約を実行し、能動的電話フォロー・エージェント間通信・継続パーソナライズを掲げる（ベンダー報告）。
- [hi harness](https://github.com/hi-harness/hi-harness) - 🆕 🇨🇳 ⚠️ **未検証**（2026-11-30 作成の単一組織プロジェクト；macOS 14+ Apple Silicon インストーラ・Windows 自己署名テスト版・Android 1.0.0 APK を配布）。Codex・Pi・OpenClaw・OpenCode の上で動作する Apache-2.0 能動型パーソナルエージェント層（[ドキュメント](https://hi-harness.com/docs/)）。独立判定モデル、永続ゴール、3 層メモリ、通知制御、Feishu・DingTalk・デスクトップ連携を備え、安定版 [v1.2.0](https://github.com/hi-harness/hi-harness/releases/tag/v1.2.0)（2026-12-15）で Web/Android マルチデバイス連携（Direct / Relay Hub）、メインチャットでの能動フォローアップ、メモリ参照元件数表示を追加。![GitHub stars](https://img.shields.io/github/stars/hi-harness/hi-harness?style=flat-square)
- [LangBot](https://github.com/langbot-app/LangBot) - 🇨🇳 WeChat・Feishu・DingTalk・QQ・Discord・Slack・Telegram・LINE・WhatsApp Business・Zalo に対応する Apache-2.0 マルチ IM チャットエージェント基盤（ワークフロー・ナレッジベース・プラグイン・OpenClaw/Hermes 連携）；安定版 [v4.12.3](https://github.com/langbot-app/LangBot/releases/tag/v4.12.3)（2026-12-15）はテキスト／画像／HTML テンプレート描画、ワークスペース別描画・検索サービス選択、およびワークスペースアシスタントの承認モード・チェックポイントを追加。 ![GitHub stars](https://img.shields.io/github/stars/langbot-app/LangBot?style=flat-square)
- [OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) - 🇨🇳 ローカル SQLite で嗜好プロファイルを学習し、Bilibili・小紅書・抖音・YouTube・TikTok・X・知乎・Reddit・V2EX・GitHub など 14 の内蔵プラットフォームとカスタムサイト／RSS からおすすめ記事・動画を理由付きで探索する MIT ローカル優先パーソナルエージェント（`openbiliclaw-v0.3.241`）。ブラウザ拡張・デスクトップインストーラー・SiliconFlow 無料枠付き。 ![GitHub stars](https://img.shields.io/github/stars/whiteguo233/OpenBiliClaw?style=flat-square)
- [Meta Muse（パーソナル AI エージェント）](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) - 🆕 **2026年12月7日（EU 一般提供）**。Muse Spark で動作する Meta のプロプライエタリ一般消費者向けパーソナル AI エージェント。単独の Muse アプリと WhatsApp 上でユーザー承認型のアクション実行とメモリ管理を提供。**2026年12月10日**：[オーストラリアで Muse for Small Business を一般提供開始](https://about.fb.com/news/2026/12/muse-for-small-business-launches-in-australia/)（Shopify/Canva に加え Xero・Adobe・Hootsuite・HubSpot・Gusto・Zendesk 連携と 1 ステップ Meta Business Manager 接続を追加）。**2026年12月14日**：英国競争・市場庁（CMA）が[暫定措置命令を発出](https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp)し、調査期間中は 12 月 9 日以前の条件で競合 AI エージェントの英国 WhatsApp 利用継続を Meta に義務付け（世界全体の WhatsApp 制限実施通知は未確認）。**2026年12月15〜18日**：[インドで一般提供を開始](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)（18 歳以上向け iOS＆WhatsApp、Android 近日対応、インド国内ブランド／小売コネクタ搭載）；専用ポケット端末 **[Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/)**（12 月 3 日数量限定発売 $299：2 インチ OLED・5G/Wi-Fi/Bluetooth・前後カメラ・指紋認証）でスマホ不要のタスク依頼に対応；無料デスクトップ版 **[Muse from Meta](https://apps.microsoft.com/detail/9ppfk9b2fp5m)** も Microsoft Store で Windows 10/11（x64＆ARM64）向けに GA 提供され、バックグラウンド実行と Voice Mode に対応；12 月 18 日には日本国内で日本語の[ボイスモード＆Muse Realtime Avatar](https://about.fb.com/ja/news/2026/12/introducing-muse-ai-voice-expressive-avatars/)を iOS・Android・Web・Mac 向けに一般提供開始。**2026年12月21日**：WhatsApp を含む Muse 提供地域で **[Muse Network](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)** を一般提供開始（[エンジニアリング記事](https://muse.ai/blog/how-we-built-muse-network)）。信頼する相手との間でユーザー承認付きの暗号化エージェント間連携と共有 Spaces を実現。**2026年12月22日**：日本国内で公式 [メルカリコネクタ（`Mercari MCP`）](https://about.mercari.com/press/news/articles/20261222_muse/) を開始し、Muse 上からの非認証商品検索・閲覧と OAuth 連携による出品・管理に対応。**2026年12月23日**：日本国内で [`freee会計` 連携](https://corp.freee.co.jp/news/20261223personal-business_accounting.html)（🇯🇵）を順次提供開始し、Muse 上からの自然言語による取引・固定資産登録と帳簿確認に対応（2026 年分確定申告機能は 2027 年 1 月中旬予定）。
- [LINE Yahoo `Agent i`](https://www.lycorp.co.jp/ja/news/release/021041/) - 🆕 🇯🇵 **2026年12月7日（Android）／12月16日（iOS 日本一般提供；商用）**。LINE の 1:1・グループトークルーム内で「お願い」機能（`@Agent i`）から呼び出し、友だちや家族と一緒に調べものや予定調整を行える LY Corporation のコンシューマー向け AI エージェント。
- [Anarlog](https://github.com/fastrepl/anarlog) - 🆕 **MIT（[`desktop_v2.0.20`](https://github.com/fastrepl/anarlog/releases/tag/desktop_v2.0.20)、2026-12-18；11K+ stars；[`anarlog.so`](https://anarlog.so)）**。ネイティブ Rust/GPUI 製のローカルファースト・オープンソース会議 AI メモアプリ。会議ボット不要でローカル SQLite 保存および BYOK に対応。 ![GitHub stars](https://img.shields.io/github/stars/fastrepl/anarlog?style=flat-square)
- [LobsterAI](https://github.com/netease-youdao/LobsterAI) - 🆕 🇨🇳 **2026年12月4日（`2026.12.3`）**。固定版 DeepSeek Harness ランタイムを内蔵する NetEase Youdao の MIT ライセンス Electron デスクトップ AI エージェント。ローカルのファイル・シェル・ブラウザ操作、ネイティブ Word/Excel/PowerPoint 編集、定期タスク、MCP 接続、PC 操作、WeChat/WeCom/DingTalk/Feishu/QQ/Telegram/Discord 連携に対応し、ローカル SQLite 保存で上流テレメトリを無効化。 ![GitHub stars](https://img.shields.io/github/stars/netease-youdao/LobsterAI?style=flat-square)
- [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview) - 🆕 **2026年12月10日（リサーチプレビュー終了・ウェイトリストなし）**。iOS・Android・Mac・Web でメールやカレンダー等の連携ツールを確認する Anthropic のパーソナルエージェント。Pro・Max・Ultra・Team 向け（EEA・英国・スイス除く；Team は **2026-12-17** に自動有効化、管理者が早期有効化・無効化可能）。メール送信や購入など重要操作前に確認を求め、予約タスクは事前確認なしで実行される場合あり；**2026年12月21日**：[モデル＆エフォート選択機能](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)を Pro・Max・Ultra および組織許可済み Team プランへ拡大。
- [OpenClaw](https://github.com/openclaw/openclaw) - チャネル、スキル、メモリ、定期タスクを備える個人エージェントランタイム；MIT；安定版 [v2026.12.18](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18)（2026-12-22；新規 Anthropic API／Claude CLI 設定で Opus 5.6 を既定化し `opus`/`sonnet` が常時思考の 5.6 を選択、ZDR 対象外時の 30 日保持要件を明記；Knowledge/LanceDB メモリ一括取込・ゲストツール承認・Gemini Decision 2 マルチモーダル構造化判定を追加）；別途ゲートウェイ限定の `extended-stable` LTS 相当チャネル [v2026.11.34](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)（2026-12-21；npm/Docker のみ）およびプレリリース [v2026.12.21-beta.2](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.2)（2026-12-23；アップグレード失敗ロールバック後も取込済み旧チャットの閲覧を維持・未昇格）は安定版 `v2026.12.18` と併存。
- [Linger](https://github.com/simplexai-labs/linger) - 🆕 🧪 **2026年12月（`desktop-v0.2.3` ベータ）**。PC 上で完結して動作するローカルファーストの個人 AI エージェント（8 GB GPU / Mac ベータ）。第三者向けマネージドホスティングおよびロゴ削除を制限する**ソースアベイラブル**改変 Apache-2.0 ライセンス。 ![GitHub stars](https://img.shields.io/github/stars/simplexai-labs/linger?style=flat-square)
- [Nova Personal Agent](https://github.com/deepnovacore/NovaPersonalAgent) - 🆕 **2026年12月16日（[v1.2.0](https://github.com/deepnovacore/NovaPersonalAgent/releases/tag/v1.2.0)）**。音声ファースト・ローカルファーストの GPL-3.0 個人エージェント（デスクトップ・モバイルともに **NearSide** へ統一）。QR スキャン連携のマルチデバイス E2E 暗号化共有 Space 同期（標準またはセルフホスト中継）、モバイル Days 画面＆ホームウィジェットを追加しつつ、端末内シェル・ファイル・ブラウザ・メモリ実行を維持。 ![GitHub stars](https://img.shields.io/github/stars/deepnovacore/NovaPersonalAgent?style=flat-square)
- [Rabbit R1](https://www.rabbit.tech/) - ラージアクションモデルを搭載した個人 AI デバイス。
- [Limitless](https://www.limitless.ai/) - 📦 **Meta が買収（2025 年末）**；ペンダントの販売は終了。見・言い・聞いたものをパーソナライズした AI（旧 Rewind）；チームは Meta の AI ウェアラブル部門に統合。
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) - コンピュータへの自然言語インターフェース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopeninterpreter%2Fopeninterpreter&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [01 Light](https://github.com/OpenInterpreter/01) - 💤 **Stale**（2024-11 以降更新なし）。オープンソースの音声コンピュータインターフェース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenInterpreter%2F01&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Leon](https://github.com/leon-ai/leon) - 自サーバ上に住むオープンソース個人アシスタント。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fleon-ai%2Fleon&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Khoj](https://github.com/khoj-ai/khoj) - ノートやドキュメント、画像を機械的にスキャンして会話できる「第二の脳」。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkhoj-ai%2Fkhoj&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Humane AI Pin](https://humane.com/) - ⚠️ **2025年2月28日にサービス終了**（HPに買収され、デバイスは廃止）。元々はスクリーンレス・アンビエントコンピューティングのウェアラブル AI デバイス。
- [Arahi AI](https://arahi.ai/) - 個人生産性 + ビジネス自動化アシスタント。
- [Lindy AI](https://www.lindy.ai/) - メール・カレンダー・ワークフロー自動化のノーコード AI エージェント。
- [MuleRun](https://mulerun.com/) - 🆕 繰り返しタスクとバックグラウンド自動化の常駐エージェント。
- [Gemini Intelligence](https://blog.google/products-and-platforms/platforms/android/gemini-intelligence/) - 🆕 **2026 年 5 月 12 日（Android Show: I/O Edition）**。Googlebooks ノート PC、Wear OS、Android Auto、Android XR を横断するプロアクティブな agentic AI 機能群。最新の Samsung Galaxy と Pixel から段階展開。買い物リストからカートを自動作成、スピンクラスの予約、Rambler STT による "フィラー語" 除去などを実現。
- [Gemini Spark](https://gemini.google/overview/agent/spark/) - 🆕 **I/O 2026（2026 年 5 月 19 日）**。Gemini アプリ内の 24/7 自律エージェント — Gmail / Workspace 統合でマルチステッププロセスをプロアクティブに実行；2026 年 7 月 1 日にネイティブ Mac アプリへ拡大。**2026 年 7 月アップデート**：Gemini Ultra から Pro ティアへ拡張；スケジュール調整・メール下書き・受信トレイ整理を自律実行。
- [Gemini Notebook](https://notebooklm.google.com/) - 🆕 **2026 年 7 月（NotebookLM からリブランド）**。リブランドと同時にアップグレード：コード実行・グラフ生成・自動出典引用機能を追加し、既存のオーディオ概要・Q&A 機能と組み合わせて利用可能。
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw) - 🇨🇳 **2026 年 5 月、CoPaw から改称**。Qwen / AgentScope エコシステム下のセルフホスト型パーソナルアシスタント。ローカル優先のメモリ、ホットロード可能な skills、マルチエージェント協調、マルチチャネル（DingTalk / Feishu / WeChat / Discord / Telegram）、ツールガード + skill スキャナを内蔵。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2FQwenPaw&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AI Growth Agents for Marketers](https://github.com/thaolst/ai-growth-agents-for-marketers) - ⚠️ **Unverified**（初期段階）。東南アジアの実際のフィンテックキャンペーンに基づくグロースマーケティング用プロンプトと Python エージェント。キャンペーンブリーフ、MEU プランニング、A/B テスト分析をマルチエージェントワークフローでカバー。Agent Skills 形式 — `npx skills add` でインストール可能。ベトナム語 + 英語のバイリンガル。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fthaolst%2Fai-growth-agents-for-marketers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) - **Build 2026（2026 年 6 月 2 日）**。OpenClaw フレームワーク上に構築された Microsoft の常時稼働パーソナルエージェント —— クラウド / デスクトップ / Web を横断してプロアクティブに動作し、Teams / Outlook / OneDrive / SharePoint に接続。各エージェントは独自の Entra ID で動作し、ポリシー適合性チェック + 監査トレイルを継続実施。Microsoft Frontier プログラムでプライベートプレビュー、Intune ポリシー + GitHub Copilot ライセンスが必要。
- [Lenovo Qira / Motorola Qira](https://news.lenovo.com/pressroom/press-releases/lenovo-unveils-lenovo-and-motorola-qira/) - **CES 2026（2026 年 1 月 6 日）**。Lenovo と Motorola が共同開発した「パーソナル・アンビエント・インテリジェンス・システム」—— PC / スマホ / タブレット / ウェアラブルを横断するコンテキスト認識 AI。2026 年 Q1 から一部 Lenovo デバイスで展開、その後 Motorola スマホへ。主要 OEM 初のアンビエント AI プレイ。
- [Yao Agents](https://yaoagents.com) - 🇨🇳 **2026 年 5 月**。ローカルファーストの AI 実行プラットフォーム：30+ ドメインの Expert（コーディング・執筆・データ分析・PM）と自律 Robot ワーカー。5 段階パイプライン、Docker サンドボックス隔離、マルチプラットフォームメッセージング、MCP 対応、BYOK モデル設定、デバイス横断編成の Tai Link。オープンソースエンジン：[YaoApp/yao](https://github.com/YaoApp/yao)。
- [AgentArk](https://github.com/agentark-ai/AgentArk) - 🆕 🧪 **2026 年 6 月**（v0.0.1、ベータ — 本番非推奨）。ローカル制御とセキュリティを優先するパーソナル AI OS；GEPA オプティマイザランタイムによる自己学習。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentark-ai%2FAgentArk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [nanobot](https://github.com/HKUDS/nanobot) - 超軽量のオープンソースパーソナル AI エージェント（41K+ stars）。2026 年 4 月のリリース（v0.1.5.x）でスレッドスコープのセッション、自動コンパクトメモリ、Dream コンソリデーション、DeepSeek-V4 対応、Windows 対応を追加。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2Fnanobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenBot](https://github.com/CopilotKit/OpenBot) - 🆕 🧪 **2026年8月17日（alpha；[v1.2.25](https://github.com/CopilotKit/OpenBot/releases/tag/v1.2.25)、2026-12-18）**。CopilotKit の自前 AG-UI 同僚プラットフォーム。エージェントごとに専用 PC（ブラウザ / ファイル / 許可ツール）を持ち、権限はフェイルクローズ、画面を見て操作を引き継げる。MIT、16K+ stars。（`@copilotkit` ランタイム利用者向け注記：2026-12-09 の `v1.92.0` で `cors.origin` 未指定時の資格情報付き CORS 反射を止める破壊的セキュリティ修正が入った。）![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCopilotKit%2FOpenBot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cumora](https://github.com/yetone/cumora) - 🆕 **2026年8月17日**（招待制プレビュー）。人間と AI 同僚が同じ部屋にいるクロスプラットフォームチームチャット。人格 / 記憶 / 自発投稿 / メール。クラウド pod か、ローカルの Claude Code / Codex / Grok Build / Cursor を脳にする BYOA。MIT、3.1K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fyetone%2Fcumora&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DSH Go（`ccch1mneyyy/dsh-Go`）](https://github.com/ccch1mneyyy/dsh-Go) - 🆕 🇨🇳 Android 8+・iOS 15+・HarmonyOS 7+ に対応する AGPL-3.0 オープンソース DeepSeek Harness モバイルクライアント；安定版 [v1.9.2](https://github.com/ccch1mneyyy/dsh-Go/releases/tag/v1.9.2)（2026-12-13）でチェックサム付き Android ARM64 APK と iOS・HarmonyOS ビルド手順を提供。 ![GitHub stars](https://img.shields.io/github/stars/ccch1mneyyy/dsh-Go?style=flat-square)
- [韓国「みんなの AI」（`모두의 AI`）](https://ai4all.go.kr/) - 🆕 **2026年12月15日（政府公共サービス）**。SKT（`A.ll`）・Kakao（`톡톡박사`）・KT（`이음큐브`）の国産 AI を全国民へ無料提供する韓国のソブリン AI・公共行政エージェントポータル。汎用 Q&A や行政手続き案内を提供し、16 日間の国民体験団（`2026-12-15`〜`12-30`）を開始。
- [OpenBMB PilotDeck](https://github.com/OpenBMB/PilotDeck) - 🆕 🇨🇳 **AGPL-3.0（[v2026.12.21](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.21)、2026-12-21；5K+ stars）**。清華大学 THUNLP・ModelBest・OpenBMB・AI9Stars 共同公開のタスク指向エージェントワークスペース基盤。プロジェクト単位の WorkSpace 分離、ホワイトボックス追跡可能メモリ、スマートモデルルーティング、常駐実行、Web／CLI／デスクトップ／IM 横断のネイティブ MCP に対応。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/PilotDeck?style=flat-square)

---

## 📱 モバイルエージェント

*Android / iOS を操作する GUI エージェント。デスクトップ Computer Use の次のフロンティア。*

- [Cognition Devin Mobile](https://devin.ai/mobile) - 🆕 **2026年12月22日（iOS/iPadOS は [App Store](https://apps.apple.com/us/app/devin/id6803634474) で GA；Android は Google Play オープンテスト；商用）**。Cognition の Devin コーディングエージェント向けネイティブモバイルアプリ。隔離クラウドコンピュータでのセッション実行・実ブラウザテスト・判断通知・PR レビュー＆マージを iPhone/iPad から操作可能（Devin 有料プラン要）。
- [LM Studio Bionic＆Bionic for iOS](https://lmstudio.ai/blog/bionic-ios) - 🆕 **2026年12月22日（iOS/iPadOS GA；[Bionic 1.2.8 変更履歴](https://lmstudio.ai/changelog)；デスクトップ版 [2026-07 紹介](https://lmstudio.ai/blog/introducing-lm-studio-bionic)；商用）**。Tailscale 連携の暗号化 LM Link 経由で iPhone/iPad からローカルエージェントを遠隔操作する LM Studio のコンパニオンアプリ。12/22 に Apple Silicon での Muse Glimmer 1.5 30B GGUF/MLX にも対応。
- [Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/) - 🆕 **2026年12月21日（商用ネイティブ Android 14+・iOS・iPadOS アプリ GA；[ドキュメント](https://antigravity.google/docs/mobile/overview/)）**。Google Antigravity のモバイルミッションコントロールアプリ。隔離クラウド上の Remote Agents（アプリ／ブラウザのライブプレビュー対応）と macOS/Windows/Linux デスクトップ・CLI ワークステーションへの暗号化 Remote Control ペアリングを提供（Antigravity 対応国で利用可、**EEA・英国・スイス除く**）。
- [Mobile-Agent](https://github.com/X-PLUG/MobileAgent) - 🇨🇳 アリババ製の代表的なマルチモーダル電話操作エージェントファミリー（v1 → v3、Mobile-Agent-E、V も）。Android ベンチマークで SOTA。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FX-PLUG%2FMobileAgent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AppAgent](https://github.com/TencentQQGYLab/AppAgent) - 💤 タップやスワイプでスマートフォンアプリを操作するテンセント製マルチモーダルエージェント。初期の影響ある実装；後継は AppAgentX（2025-03）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTencentQQGYLab%2FAppAgent&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Apple Intelligence](https://www.apple.com/apple-intelligence/) - iOS / iPadOS / macOS のオンデバイスエージェント層。App Intents と画面インテリジェントを OS 全体で提供。**2026年12月15日（中国本土 GA）**：iOS/iPadOS/macOS Golden Gate 27.3 で第 1 弾機能（ライブ翻訳・作文ツール・ビジュアルインテリジェンス・クリーンアップ等）を中国本土ユーザー向けに提供開始し（[Apple 中国ニュースルーム](https://www.apple.com.cn/newsroom/2026/12/apple-intelligence-features-are-available-to-users-in-china/)）、Siri・作文ツール・ビジュアルインテリジェンスで **Alibaba Qwen（千問）** との連携を導入（WWDC 2026 発表の次世代 Siri AI 機能は含まない旨を明記）。
- [Samsung Galaxy AI](https://www.samsung.com/us/galaxy-ai/) - 対応 Galaxy デバイスに統合される AI 機能。機種、言語、地域、ネットワーク要件により提供範囲が異なる。
- [Google Gemini for Android](https://gemini.google/) - Android で Google Assistant を置き換える全面 Gemini 駆動のアプリ認識アクション。システム意図と Workspace を含む。
- [Magma](https://microsoft.github.io/Magma/) - Microsoft Research のマルチモーダルエージェント基盤モデル。UI / ロボティクス / 物理動作を統一。
- [mobile-use](https://github.com/minitap-ai/mobile-use) - AI エージェントが Android / iOS の実アプリを人間と同じように操作できるオープンソースフレームワーク（Apache-2.0、2.5K+ stars）—— UI 認識ナビゲーション、自然言語制御。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fminitap-ai%2Fmobile-use&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Phone Harness](https://github.com/phone-harness/phone-harness) - 🆕 Claude Code や Codex など MCP 対応エージェントが端末側アプリ不要で実機 iPhone（macOS iPhone ミラーリング経由）や Android（adb 経由）を操作できる MIT ハーネス。姉妹プロジェクト [phone-harness/mcp](https://github.com/phone-harness/mcp)（MIT）が MCP サーバーを提供、7.1K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fphone-harness%2Fphone-harness&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [agent-device (Callstack)](https://github.com/callstack/agent-device) - **2026 年 2 月**。iOS / Android 実機・シミュレータを自動化する軽量・トークン効率の良い CLI。AI エージェントと CI 向けに設計されたコマンドモデル。MIT、2.6K+ stars。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcallstack%2Fagent-device&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Lusor](https://github.com/lusor-ai/lusor) - 🆕 実機の Android（`adb`、`lusor browser` による Chrome CDP 対応）および iOS（ローカル実行には macOS/Xcode WebDriverAgent が必要）上で AI エージェントを動作させるオープンソースのモバイル自動化ハーネス＆CLI（`npx lusor-ai`、[v0.5.0](https://github.com/lusor-ai/lusor/releases/tag/v0.5.0) 2026-12-17；ルートリポジトリ・CLI・ローカルハーネス・エージェントサービスは **AGPL-3.0-only**、`@lusor/sdk`・Python SDK・補助パッケージは **MIT**、`ios-wda` は BSD-3-Clause）。ローカル BYOK 実行、アプリスキル、ホスト型 MCP サーバーを提供（[ドキュメント](https://docs.lusor.ai)；クラウド／ホスト型 MCP には Lusor アカウント＆クレジットが必要；コミュニティ PR #171 `@jethlo` 謝辞）。 ![GitHub stars](https://img.shields.io/github/stars/lusor-ai/lusor?style=flat-square)
- [Poki](https://github.com/JosssphZhou/poki) - 🆕 **2026年12月18日（AGPL-3.0；[app-0.5.5](https://github.com/JosssphZhou/poki/releases/tag/app-0.5.5)、[`poki.bot`](https://poki.bot/)）**。ユーザー自身の ChatGPT または OpenAI・Anthropic・Gemini・DeepSeek・OpenRouter アカウントで画面を読み取り、実 iOS アプリ内をタップ・入力・スワイプするオープンソース Swift 製 iPhone エージェントアプリ。Fast Voice リアルタイム音声制御、Dynamic Island 状態表示、決済・削除前の確認一時停止に対応（初回のみ Mac/Windows USB 設定要）。 ![GitHub stars](https://img.shields.io/github/stars/JosssphZhou/poki?style=flat-square)
- [DeftHand](https://github.com/Joker-x-dev/DeftHand) - 🆕 🇨🇳 ⚠️ **未検証**（5 日経過の単独メンテナによるベータ版 [v1.0.0-beta.1](https://github.com/Joker-x-dev/DeftHand/releases/tag/v1.0.0-beta.1)、100★ 突破に伴い昇格収録；**GPL-3.0**）。小ウィンドウとダイナミックアイランド上で自然言語目標を画面読取・ツール実行ループで遂行する汎用 Android スマホエージェント。視覚的ルール／マクロ自動化やオフラインローカルモデルにも対応。 ![GitHub stars](https://img.shields.io/github/stars/Joker-x-dev/DeftHand?style=flat-square)
- [Claude モバイルカスタムウィジェット（ベータ）](https://claude.com/resources/articles/make-widgets) - 🆕 🧪 **2026年12月14日（Pro・Max・Ultra 向けベータ）**。Claude モバイルアプリ（iOS 26.4+・Android 12+）上で自然言語によりホーム画面ウィジェットを作成・調整し、連携アプリの最新情報を表示できる機能。
- [iOS 27 Siri AI（プレビュー）](https://www.apple.com/ios/) - 🆕 **プレビュー 2026 年 7 月（GA 2026 年秋）**。Apple Intelligence で全面再構築された Siri——クロスアプリコンテキスト認識、自然言語 Shortcuts 自動化、iOS 27 でのマルチ AI モデルマーケットプレイス導入予定。開発者ベータ 2026 年 7 月より利用可。
- [EU Android AI 開放命令](https://ec.europa.eu/) - 🆕 **2026-07-17**。欧州委員会が Google にサードパーティ AI アシスタントへのより深い Android アクセスを命令——カメラ・マイク・アプリ制御 API の開放によりサードパーティ製モバイル AI エージェントへの道を開く。Android 18 での実装期限は 2027 年 8 月。

---

## 🏢 エンタープライズエージェントプラットフォーム

- [GitLab Orbit](https://about.gitlab.com/blog/gitlab-orbit-ga/) - 🆕 **2026年10月29日（商用 SDLC コンテキストグラフ GA；GitLab Premium/Ultimate＋クエリパック）**。コード・MR・パイプライン・デプロイ・脆弱性を権限境界付きグラフへ統合し、MCP または GitLab CLI 経由で GitLab Duo Agent Platform や外部コーディングエージェント（Claude Code・Cursor・Codex・Antigravity）へ提供（ベンダー報告で再試行最大 45 分の 1）。
- [Claude for Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise) - 🆕 **2026年12月16日（Claude for Outlook が全有料プランで GA）**。**Claude for Outlook**（GA）・**Excel**・**Word**（変更履歴の一括確認＆拡張編集サイドバー）・**PowerPoint**（社内テンプレート準拠の複数スライド同時生成）を包含する Anthropic の企業向け Microsoft 365 アドイン群。Microsoft 365 管理センター配備、Compliance API／OpenTelemetry 連携、顧客管理鍵、Microsoft Purview 機密ラベル制御、Bedrock・Vertex AI・Microsoft Foundry・自社ゲートウェイ向け Enterprise Admin Console ベータを提供。
- [Huawei Cloud AgentArts](https://www.huaweicloud.com/intl/en-us/news/20260918131810473.html) - 🆕 🇨🇳 **2026年9月18日発表；海外商用提供は 2026年12月30日予定（中国国外は未 GA）**。中国国内 100 超の企業・自治体で稼働（ベンダー報告）し 5,000 超の汎用 MCP 資産と 1,000 超の業種別 MCP 資産を開放する Huawei Cloud の商用エンタープライズエージェント基盤；関連オープンソースコミュニティ `openJiuwen` は `JiuwenSwarm` として別途収載。
- [WSO2 Agent Manager](https://github.com/wso2/agent-manager) - 🆕 **GA（2026年9月；[amp/v2026.11.0](https://github.com/wso2/agent-manager/releases/tag/amp/v2026.11.0)、`amp-instrumentation/v0.5.1` 12/10）**。OpenChoreo と OpenTelemetry 上に構築された WSO2 の Apache-2.0 オープン企業向け AI エージェントコントロールプレーン。社内外に配備されたエージェントの大規模配備・可観測性・ガバナンスを提供。 ![GitHub stars](https://img.shields.io/github/stars/wso2/agent-manager?style=flat-square)
- [Claude Plugins API](https://claude.com/changelog/plugins-api-is-generally-available) - 🆕 **2026年12月14日（GA、対象 Claude Enterprise 組織限定）**。Enterprise Admin API キー（`read:plugins` / `write:plugins` 権限；[ドキュメント](https://platform.claude.com/docs/en/manage-claude/plugins-api)）によりプラグイン一覧取得・公開・メンバー版固定・アクセス設定・ファイル取得・接続前 Git マーケットプレイス監査を実行可能（対応する `anthropic-sdk-python` [v2.21.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0) はベータヘッダーを撤廃）；**2026年12月16日**に **[Sign in with Claude for Plugins（ベータ）](https://claude.com/resources/articles/connect-plugins-with-claude-account)** を追加、**2026年12月18日**に対象 Claude Enterprise 組織向け **[Project tags](https://claude.com/changelog)** が GA。
- [ByteDance Dola（Dola Team）](https://docs.byteplus.com/en/docs/dola/dola-team-subscription) - 🆕 🇨🇳 **2026年12月14日**。中国本土と米国を除く 200 以上の国・地域向けに展開する ByteDance 豆包の海外版（[`dola.com`](https://www.dola.com/chat)）が企業向け業務機能を提供開始し、商用プラン **Dola Team** および **Dola Team with Lark**（組織・シート・利用量管理）を展開。
- [Conduct](https://conduct.ai/blog/conduct-raises-100-million) - 🆕 **2026年12月10日（1 億ドル Series B・評価額 13.5 億ドル）**。元 Palantir 幹部らが創業したエンタープライズ IT（ERP・CRM・SAP/Oracle/Salesforce 等のレガシーシステム）向け商用エージェント AI 基盤；ICONIQ が Series B を主導。
- [Google Workspace Gemini Agent と Minis](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace) - 🆕 **2026年12月9日（GA）**。Gemini 4 Neon 最適化の汎用 Gemini エージェントと専門サブエージェント（**Personal Minis** を順次展開、`@agents` アカウント付き **Team Minis** はプレビュー）を Gmail・Drive・Docs・Sheets・Slides・Chat 横断で提供、統制機能を内蔵（[Cloud ブログ](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)）。マルチモデル選択（[CEO 記事](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)）：管理者は 12/9 から **Claude Opus 5.5** と **Sonnet 5.5** をオプトイン可能で、OpenAI モデルは翌週プレビュー開始；Knowledge Catalog プレビュー（Google 主張で精度約 4 倍・遅延最大 33% 減・トークン最大 75% 減）および Databricks/Snowflake 自然言語クエリプレビューも提供。**2026年12月18日**：Workspace へ [Gemini Helium](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html) を展開し、Google Chat のデスクトップ・Android・iOS に専用 **[Agents セクション](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)**を追加。
- [AutoWonder](https://github.com/aliyun/alibabacloud-autowonder) - 🆕 🇨🇳 **2026年8月4日（初回 OSS 公開）；[1.4.1](https://github.com/aliyun/alibabacloud-autowonder/releases/tag/1.4.1)（2026-11-26）**。決定論的ワークフローを通じて人間とエージェントチームが要件・コード・チケット・テスト・リリースを協働する Alibaba Cloud の MIT ソフトウェアデリバリー基盤。Docker Compose または Alibaba Cloud 上で運用でき、DingTalk/Feishu 連携と MCP エンドポイントを提供（導入企業 100 社超は自社報告）。 ![GitHub stars](https://img.shields.io/github/stars/aliyun/alibabacloud-autowonder?style=flat-square)
- [NEC cotomi Agent](https://jpn.nec.com/press/202608/20260818_01.html) - 🆕 🇯🇵 **2026年8月18日（GA）**。`cotomi Act` の Web 操作自動化技術を用いて企業のデジタル業務を自動化する NEC の商用 SaaS（Microsoft Marketplace で国内先行販売）。さらに **2026年12月14日** には約 200 体の社内「AI 社員」を AI 間監視と人の最終判断／停止権限で統治する **[AI-Workforce Intelligence Operations Center（AIOC）](https://jpn.nec.com/press/202612/20261214_01.html)** の運用を開始（NEC BluStellar 経由で商用展開；営業パイプライン 4.1 倍は自社報告）。
- [Gemini Managed Agents ダッシュボード](https://aistudio.google.com/docs/changelog) - 🆕 **2026年12月8日**。Google Cloud プロジェクト単位で API 配備済み Gemini Managed Agents を監視・設定・トリガー（Cron/Webhook）・デバッグできる Google AI Studio `Observe > Agents` 管理画面（ワークスペースファイル・外向き許可リスト・認証情報紐付け対応）。
- [Concept (Operator)](https://concept.dev) - 🆕 **2026年12月8日（商用早期アクセス・a16z 主導シード 1,800 万ドル）**。ミッション・職務記述書・30 日目標・専用メールおよび Slack アカウントを与えて新入社員のようにオンボードする企業向け AI 同僚エージェント。
- [AWS Quick](https://aws.amazon.com/quick/) - 🆕 **2026年11月〜12月（re:Invent 2026）**。AWS Context や外部 SaaS・MCP ツールと連携し、チームでエージェント・統制ワークフロー・ダッシュボード・Quick Docs/Sheets/Slides を共有できる AWS マネージド企業 AI ワークスペース（[re:Invent ガイド](https://aws.amazon.com/blogs/machine-learning/your-complete-guide-to-aws-quick-at-aws-reinvent-2026/)）。
- [Alibaba Cloud AgentCore](https://www.alibabacloud.com/en/product/agentcore) - 🆕 🇨🇳 複数ソースの AI エージェント構築・オーケストレーション・ガバナンス・実行を統合する Alibaba Cloud のエンタープライズ基盤。Workspaces・サンドボックス・メモリ空間・MCP/Skill 管理・可観測性を統合（[ドキュメント](https://www.alibabacloud.com/help/en/agentcore/)）。
- [AWS AI Factories（オンプレミス最先端モデル）](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/) - 🆕 **2026年12月2日**。顧客自身のオンプレミスデータセンター内で推論を実行しながら Amazon Bedrock 経由で Anthropic Claude および OpenAI モデルを提供。
- [Amazon Bedrock Gateway とスマートルーティング](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs) - 🆕 **2026年12月1日**。リクエストがモデルへ届く前にユーザー・グループ単位の予算上限を集中強制し、Bedrock モデル群へ最適ルーティングを行う企業向けコスト統制機能。
- [GPTBots.ai LoopAgent](https://www.gprbots.ai/) - 🆕 **2026-08-03**。エンタープライズAIエージェント向け本番グレード実行エンジン：サンドボックス化されたコード実行、遅延ロードSkills、バージョン管理されたSystem Identity Prompt Diff、シームレスな人間へのハンドオフコンテキスト要約。⚠️ 未検証（GlobeNewswire発表；一次URL未検証）。
- [Salesforce Agentforce 360](https://www.salesforce.com/agentforce/what-is-new/) - エンタープライズ CRM 用自律 AI エージェント —— 営業・サービス・マーケティング。**Spring 2026 リリース**で、Agentforce Builder（対話型エージェントオーサリング）、Agent Script（決定論的な動作制御）、Agentforce Voice（Amazon Connect / Five9 / Genesys / NiCE / Vonage + SIP）、新 Data 360 上の Intelligent Context が追加。124 か国の顧客で約 85% の問い合わせを自律解決。
- [Microsoft Foundry Agent Service（Ignite 2026）](https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/) - 🆕 **2026年11月18日**。パブリックプレビューのマネージド Microsoft Copilot harness、リアルタイム音声、より豊富なツール接続を追加。Azure Playwright Workspaces 上の Foundry Browser Automation ツールも同時に一般提供された。
- [Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/) - エンタープライズの Copilot とエージェント構築・カスタマイズ；**2026年12月17日**の公式展開で OpenAI **`GPT-6.3 Astra`** を Copilot Cowork・Word・Excel・PowerPoint・Copilot Studio へ追加（Copilot Chat は Frontier 早期アクセスで順次展開；[Microsoft Copilot ブログ](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-openais-gpt-6-3-astra-in-microsoft-copilot/4583376)）。
- [Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) - **2026-04-22**（Google Cloud Next '26）。Vertex AI がエンタープライズエージェントの構築・拡大・ガバナンス・最適化ハブへ進化。Gemini 3.1 Pro/Flash、Lyria 3 に加え、サードパーティモデル（Claude Opus / Sonnet / Haiku）もサポート。**2026-12-17**：公式[マネージド A2A プロキシガイド](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)にて、独立 A2A サーバー不要で登録済み ADK・Dialogflow・Workflow Builder・リモート A2A エージェントを HTTP+JSON（`/v1`、`message:send`）上の A2A 0.3.0 として公開する構成を解説。
- [Google Vertex AI Agent Builder](https://cloud.google.com/products/agent-builder) - **2026 年 4 月に改称** — Vertex AI のエージェント構築機能は現在 Gemini Enterprise Agent Platform（上記参照）の一部：Agent Studio、Model Garden、Google Antigravity オーケストレーション。
- [Amazon Bedrock Agents](https://aws.amazon.com/bedrock/agents/) - 複数ステップのタスクを社内システムをまたいで実行。
- [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) - 企業 IT サービスマネジメント用 AI エージェント + AI Control Tower。
- [ServiceNow Apriel Agent Preview（`Apriel-Agent-26B-A4B-Preview`）](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview) - 🆕 **重み 2026-11-16；技術報告 2026-12-15（[arXiv:2612.25636](https://arxiv.org/abs/2612.25636)）**。ServiceNow CoreAI が Apache-2.0 `google/gemma-4-26B-A4B-it` を事後学習した **MIT** 公開重み企業エージェントプレビューモデル（約 26B 総／4B 稼働、BF16、64K 事後学習／262K 継承コンテキスト、テキスト+画像入力・ツール呼び出し対応；ホスト型 GA API ではない）。
- [ServiceNow Action Fabric（MCP Server）](https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-opens-its-full-system-of-action-to-every-AI-Agent-in-the-enterprise/default.aspx) - 🆕 **2026-05-05**。ServiceNow が AI Platform を任意の AI エージェント（Claude / Copilot / カスタム）に開放。GA の MCP サーバはすべての Now Assist / AI Native SKU に付属。すべてのアクションは AI Control Tower を経由するため、ID 検証・権限スコープ・監査が自動で適用される。OAuth、消費量メータリング、ロールベースのツールパックを標準搭載。Anthropic（Claude Cowork）が最初のデザインパートナー。
- [IBM watsonx Orchestrate](https://www.ibm.com/products/watsonx-orchestrate) - 企業アプリをまたいで作業を自動化する AI アシスタントプラットフォーム。
- [Oracle AI Agents](https://www.oracle.com/artificial-intelligence/) - Oracle Fusion Cloud ERP と統合された企業 AI エージェント。
- [Moveworks](https://www.moveworks.com/) - あらゆるシステムで動作する AI のエンタープライズコパイロットプラットフォーム。ServiceNow による買収が完了（2025-12-15）。
- [UiPath Agentic Automation](https://www.uipath.com/) - RPA ボット資産にエージェント推論を重ねたインテリジェントプロセス自動化。
- [AgentX](https://www.agentx.so/) - チャットボットをプラグアンドプレイで提供しスケーラブルな AI 自動化を提供する企業エージェントソリューション。
- [Sistava](https://sistava.com) - ⚠️ 営業・マーケティング・サポート・採用・オペレーション向けの「オンデマンド AI 従業員」— エージェントが永続メモリを持ってユーザーのツール内で作業；月額 $19 から。
- [Sema4.ai](https://sema4.ai/) - Python ファースト、ガバナンス内蔵の企業 AI エージェントプラットフォーム。
- [Agent Barn](https://github.com/aai-labs/agent-barn) - Apache-2.0 のセルフホスト型エージェント制御プレーン。Slack / Teams / Telegram / Discord を入口に、エージェント別のコスト配賦と監査ログを提供し、Helm で Kubernetes 上に OpenClaw / Hermes ランタイムを展開。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Faai-labs%2Fagent-barn&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SAP Business AI Platform + Autonomous Suite](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/) - 🆕 **SAP Sapphire 2026（2026-05-12）**。SAP が「Autonomous Enterprise」を発表：統一 AI 基盤としての SAP Business AI Platform；財務・サプライチェーン・調達・HR・CX の既存アプリにエージェントを追加する SAP Autonomous Suite；企業向けエージェントとエージェントワークフローを構築する Joule Studio；Joule Work UX；7 つの Industry AI ソリューション。Joule エージェントを駆動する基盤モデルには Claude も含まれる。
- [Microsoft Agent 365 + Microsoft 365 E7](https://techcommunity.microsoft.com/blog/agent-365-blog/microsoft-365-e7--agent365-from-where-you-are-to-enterprise-ai-at-scale/4519969) - **2026-05-01 GA**、5 月中に拡充。アイデンティティ中心の AI エージェントコントロールプレーン。単体 $15/ユーザー/月、もしくは新しい Microsoft 365 E7「Frontier」スイートに含めて $99/ユーザー/月。5 月の追加で AWS Bedrock / Google Cloud とのレジストリ同期、Intune / Defender プレビューポリシー、エージェント向け SASE を追加。
- [OpenAI Guaranteed Capacity（Compute Annual Pass）](https://openai.com/business/guaranteed-capacity/) - 🆕 **2026-05-19**。企業の AI プロダクト / エージェント / ワークフロー向けに 1 / 2 / 3 年期のコンピュート予約を製品化 —— GPT-5.5 級エージェントの企業導入でコスト / 供給不安を下げるための、Anthropic Priority Tier への製品としての回答。
- [Bristol Myers Squibb ↔ Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) - **2026-05-20**。BMS が Claude Enterprise を 30,000+ 名の社員の共通インテリジェンス基盤として採用し、創薬・開発・デリバリーの全工程にエージェント型 Claude を組み込む。世界トップ 5 製薬企業では初めての社全体規模での Claude 導入。
- [Kore.ai Artemis Agent Platform](https://www.kore.ai/news/kore-ai-launches-artemis-the-new-generation-of-the-kore-ai-agent-platform-for-building-governing-and-optimizing-enterprise-ai) - 🆕 **2026 年 5 月 21 日（Azure で公開）**。AI ネイティブなエンタープライズエージェント基盤。中核は新しい YAML 風の宣言型 **Agent Blueprint Language (ABL)** で、マルチエージェント workflow を記述する。Kore.ai による Copilot Studio と Agentforce への構造的な挑戦。
- [FPT Flezi Foundry](https://fptsoftware.com/newsroom/news-and-press-releases/press-release/fpt-launches-flezi-foundry-advancing-ai-augmented-delivery-for-global-enterprises) - Agentic Development Lifecycle（ADLC）と Agentic Managed Services（AMS）を、人の監督とサービス管理の下で提供する FPT 基盤。
- [Amazon Bedrock AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) - **2026-05-07（プレビュー）**。AgentCore エージェント向けのマネージド決済 — API・MCP サーバー・Web コンテンツ・他エージェントへの自律的支払いを Coinbase（CDP ウォレット、x402 Bazaar）と Stripe（Privy ウォレット）の統合で実現；支出上限とトランザクション可観測性を 4 つの AWS リージョンで提供。
- [OutSystems Agentic Systems Platform](https://www.outsystems.com/) - **2026 年 6 月**。ローコードプラットフォームを「AI ネイティブ」なエージェント開発環境へとピボット。オープンかつ統制された AI 開発、自社モデル持ち込み、マルチエージェント・オーケストレーション、エンタープライズコンプライアンスツールを提供。Copilot Studio や Agentforce に対抗。
- [Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) - **2026-06-16（Data + AI Summit）；2026-12-15〜16 更新**。Databricks のエージェント型「データ同僚」（Unity Catalog 統制、社内テスト初回正答率 84.5%）。**2026-12-15〜16**：Genie Ontology を **[Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)** へ改称（Unity Catalog OSS の一部として公開、MCP 対応）し、**[Ontology Manager を GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)**。
- [NTTドコモビジネス × エクサウィザーズ — クローズドAIエージェント](https://www.ntt.com/about-us/press-releases/news/article/2026/0817.html) - 🆕 🇯🇵 **2026-08-17（GA、商用マネージドサービス）**。エクサウィザーズの `exaBase Studio` と NTTドコモビジネスの閉域網・専有 GPU Kubernetes 基盤 `AI-Centric ICT Platform` を組み合わせ（プライベートクラウド／オンプレミス）、外部クラウド流出なしで機密データを扱う専用企業 AI エージェント環境。
- [ZenseAI.AgentMesh（Zensar）](https://www.prnewswire.com/news-releases/zensar-technologies-launches-zenseaiagentmesh-to-accelerate-enterprise-ai-adoption-at-scale-302805437.html) - **2026-06-19**。Zensar のエンタープライズ向けエージェント AI プラットフォーム。「Agentic AI のためのユニバーサルエンタープライズ OS」を掲げ、自律エージェントの発見・構築・デプロイ・ガバナンスを一元化。80+ のプリビルト業種別・横断機能エージェントを備え、6〜8 週間でパイロットから本番への移行を謳う。
- [Meta Business Agent](https://about.fb.com/news/2026/06/meta-business-agent/) - **2026-06-03（グローバル展開）**。Meta が WhatsApp・Instagram・Messenger 向けに展開する AI ビジネスエージェント。問い合わせ対応、カタログ商品の提案、予約受付、リードの選別、成約までを担い、必要に応じて人間へ引き継ぐ。すでに 100 万以上のビジネスが利用。**Meta Business Agent Platform** では企業が独自エージェントを構成し Shopify / Zendesk / Shopee と連携可能 — 現時点では無料で有効化でき、有料サブスクリプションティアが今後登場予定。
- [Snyk Evo Agentic Development Security (ADS)](https://snyk.io/news/snyk-launches-evo-agentic-development-security/) - **2026 年 6 月**。自律 AI コーディングエージェント専用のセキュリティ/ガバナンスプラットフォーム：エージェントが使うもの・行うこと・生成コードをリアルタイムに統制。
- [Cognizant Neuro AI + ServiceNow AI Agent](https://news.cognizant.com/2026-06-18-Cognizant-expands-cross-platform-agentic-AI-with-new-ServiceNow-AI-Agent-interoperability) - **2026 年 6 月**。クロスプラットフォームのエンタープライズ編成：ServiceNow エージェントが Cognizant の Multi-Agent Accelerator 内でネイティブに動作。
- [Talkdesk Agent Builder](https://www.cmswire.com/contact-center/customer-contact-week-2026-capturing-the-ai-announcements-in-contact-center-technology/) - **2026 年 6 月**。ローコードビルダー：ビジネスユーザーが数週間ではなく数時間で本番級 AI エージェントをコンタクトセンターに展開。
- [HelloTwin Digital Authority](https://siliconangle.com/2026/06/24/hellotwin-launches-digital-authority-bring-governed-ai-agents-enterprise/) - **2026 年 6 月**。単一の監査可能な信頼できる情報源として設計された AI ツイン。明確な境界でエージェンティックワークフローをガバナンス。
- [Hellomatik](https://hellomatik.com) - 💰 ⚠️ **フリーミアム / 未検証**。企業のナレッジベースを WhatsApp、メール、Web 全チャネルで回答・販売・予約を行う AI エージェントに変換するプラットフォーム。Shopify、Stripe、Sage 連携対応。チャットから購買へのコンバージョン率 25〜30%（自社報告）。
- [Viktor](https://viktor.com/) - Slack と Microsoft Teams で働く AI 同僚。3,200+ のツールに接続し、専用のクラウドコンピューターでコードを実行；顧客名と導入数はベンダー公表。
- [OpenAI Presence](https://openai.com/) - 🆕 **2026-07-22**。OpenAI のエンタープライズ向けエージェントデプロイメントプラットフォーム——顧客サービスや業務オペレーションで AI エージェントを大規模展開。電話サポートの 75% がヒューマンエスカレーションなしで処理（自社発表）。
- [YPipe](https://ypipe.com/) - ⚠️ **未検証**（レビュー時 GitHub 15 スター、ベンダー自身の提出、独立したエンタープライズ導入実績は未検証）。iunera によるローカル優先 AI ワークフロー基盤兼 MCP クライアント（[リリース・ブループリント](https://github.com/iunera/ypipe)、v2.0.1）。Ollama・llama.cpp・vLLM モデルのローカル実行と Node.js/uv/JBang 同梱 MCP ランタイムを備える；Community Edition は無料のプロプライエタリ技術プレビュー（非オープンソース）で、別配布の [GLiNER 抽出モデル](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)は Apache-2.0。
- [OpenBMB StaffDeck](https://github.com/OpenBMB/StaffDeck) - 🆕 🇨🇳 **Apache-2.0（[v1.0.0](https://github.com/OpenBMB/StaffDeck/releases/tag/v1.0.0)、2026-12-09；2.5K+ stars）**。ModelBest・THUNLP・OpenBMB・AI9Stars 共同公開のエンタープライズ向けデジタル社員構築・運用基盤。ステートマシン駆動の SOP スキル、文書構造認識検索、権限分離、人間引き継ぎ、HTTP／MCP／スケジュール実行を提供。 ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/StaffDeck?style=flat-square)
- [EY-Parthenon OneEdge](https://www.ey.com/en_gl/newsroom/2026/12/ey-parthenon-announces-oneedge-ai-powered-platform) - 🆕 **2026年12月2日（GA；商用社内／顧客提供基盤）**。`ey.ai` と Edge スイート上に構築された EY-Parthenon のグローバルマルチエージェント AI 基盤。戦略・M&A 取引・デューデリジェンス・事業変革を支援。

---

## 🚀 エージェントホスティングとデプロイランタイム

*本番エージェントが実際に動く場所——ハイパースケーラーのマネージドランタイム、永続実行バックエンド、アイドル時間ではなくセッション単位で課金されるサーバーレスサンドボックス。*

- [Volcengine Ark Managed Agents（方舟 Managed Agents）](https://docs.volcengine.com/docs/ark/overview?lang=zh) - 🆕 🇨🇳 **2026年12月16日（Force カンファレンス発表；ドキュメント公開済み）**。Volcengine Ark マネージド基盤上の ByteDance 商用エージェントフレームワーク（`Agent` / `Environment` / `Session` / `Events`）。長期ステートフル非同期タスク向けにサーバー永続セッション・Skills・MCP・ツール権限制御・クラウド／セルフホストサンドボックス・Vaults 認証・永続＆Dream 記憶統合・コンテキスト圧縮・マルチエージェントオーケストレーション・セッション分岐を提供。
- [Volcengine AgentKit（火山引擎 AgentKit）](https://docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh) - 🆕 🇨🇳 **2026年12月16日（FORCE 刷新；12/12 新コンソール；商用マネージド基盤）**。Volcengine・BytePlus の企業向けエージェント開発・実行・ホスティング基盤（Ark Managed Agents とは別製品）。ビジュアル構築・オンラインデバッグ・リアルタイム評価・自動公開の **AgentKit Studio**、永続 **[Sessions サービス](https://docs.volcengine.com/docs/agentkit/sessions-overview?lang=en)**、強化クラウドサンドボックス、モデル／MCP ゲートウェイ、出力統制およびクラウド／オンプレ統一実行プレーンエンドポイントを提供。
- [Hugging Face Container Repos（`cr.hf.co`）](https://huggingface.co/docs/hub/containers) - 🆕 **2026年12月（オプトイン GA）**。Xet チャンク単位重複排除を備えた Hugging Face Hub コンテナレジストリ（`cr.hf.co`）。`hf containers` CLI または標準 Docker/OCI クライアントでイメージを管理でき、モデル・データセット・Spaces と組織権限・トークン・容量枠を共有。
- [Encore Cloud SDK](https://github.com/encoredev/encore) - 🆕 **2026年12月9日（[ブログ](https://encore.dev/blog/introducing-cloud-sdk)、600 万ユーロ Seed+）**。コーディングエージェントがアプリコード内で DB・Pub/Sub・バケット・キャッシュ・cron・シークレットを宣言しローカル `encore run` できる MPL-2.0 Cloud SDK・パーサー・CLI・ランタイム（TS/Go/Python/Rust）；AWS/GCP マネージド基盤は別個の商用サービス。 ![GitHub stars](https://img.shields.io/github/stars/encoredev/encore?style=flat-square)
- [AgentRun](https://github.com/Parcha-ai/agentrun) - 🆕 **Apache-2.0（1.4K+ stars；GitHub は `v0.1.0-beta.*` プレリリースのみ；[`agentrun.ai`](https://agentrun.ai)）**。既存エージェントハーネス上に自己改善・永続実行・コントロールプレーン層を追加するオープンソース基盤（`@parcha/agentrun`、ローカル・セルフホスト・クラウド対応）。 ![GitHub stars](https://img.shields.io/github/stars/Parcha-ai/agentrun?style=flat-square)
- [MiniMax OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore) - 🆕 🇨🇳 **MIT（[v0.28.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)、2026-12-21）**。任意の Anthropic Messages / OpenAI Chat Completions 接続先で動作し、MySQL にセッションイベントを永続化する Go 製オープンソース Managed Agents ランタイム。隔離サンドボックス、最大 25 `multiagent` サブエージェント＆MCP ツールセット、エージェント別 `fallback_model` 自動切替＆計測トレース、M Code 委任／タスク一覧（`MiniMax Code v0.8.5`）、アイドル E2B ワークスペースのアーカイブ（`#1090`）、信頼済み HTTP CONNECT サンドボックス送信プロキシ（`#1091`）を提供（**アップグレード注意**：`mcode@0.10.0` セッションは `always_ask` 含め有効ツールを無承認実行）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/OpenAgentCore?style=flat-square)
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) - **2025 年 10 月に正式提供（GA）、AWS 9 リージョン**。Runtime、Memory、Gateway、Identity、Code Interpreter、Browser ツールを提供。Runtime は稼働中の CPU とメモリのみで課金されるため、I/O 待ちの多いエージェントセッションは常時稼働コンテナより大幅に安い（[料金](https://aws.amazon.com/bedrock/agentcore/pricing/)）。2026 年には [AgentCore Payments](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-bedrock-agentcore-payments-preview/) が x402 と Stripe のツール決済に対応。
- [Google Vertex AI Agent Engine](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview) - ADK・LangGraph・CrewAI エージェント向けのマネージドランタイムで、現在は Gemini Enterprise Agent Platform 内で提供。セッション、TTL 付き長期 Memory Bank、サンドボックス化された Code Execution を備える。ランタイム価格は引き下げられ、Sessions・Memory Bank・Code Execution は **2026 年 1 月 28 日** から従量課金が開始（[リリースノート](https://cloud.google.com/vertex-ai/docs/release-notes)）。
- [Microsoft Foundry Hosted Agents](https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026/) - 🆕 **Ignite 2026（2026 年 11 月 18 日）**。持ち込みコンテナ（BYOC）のエージェントを顧客自身の Azure ネットワーク境界内でセッション分離して実行。共有サブネット IP が GA となり、同一サブネットから多数のセッションを実行できる。
- [LangSmith Deployment（旧 LangGraph Platform）](https://docs.langchain.com/langsmith/deployments) - 2026 年に改称し、**2026 年 2 月 9 日** から Google Cloud Marketplace で提供。`langgraph deploy` は任意の `langgraph.json` グラフを 1 ステップでデプロイ（**2026 年 3 月 16 日**）。SaaS、ハイブリッド、完全セルフホスト（GKE Helm Chart と Terraform）に対応し、本番デプロイはマシン分単位で課金。
- [Cloudflare Agents SDK](https://developers.cloudflare.com/agents/) - Workers と Durable Objects 上のエージェント。状態、スケジューリング、WebSocket ヒバネーションを標準搭載。Agents Week 2026 では Durable Object Facets を追加し、AI が生成した各アプリが Dynamic Workers 内に独立した SQLite データベースを持てるように（[まとめ](https://blog.cloudflare.com/agents-week-in-review/)）。
- [Vercel AI SDK 7](https://vercel.com/blog/ai-sdk-7) - **2026 年** の TypeScript 本番エージェント向け大型リリース（`vercel/ai` リポジトリ `LICENSE` は Apache-2.0）。`ToolLoopAgent`、ツール承認フロー、そして shell・ファイル・コードツールがローカル開発・CI・本番で同じ実行環境を使える `SandboxSession` 抽象を提供。パッチ [ai@7.1.19](https://github.com/vercel/ai/releases/tag/ai%407.1.19)（2026-12-23）は `response.json()` に代わりセキュア JSON ヘルパーで API 応答を解析し TypeScript 7.1 型定義を修正（`ai@7.1.18` の `verifyGatewayWebhook` および `ai@7.1.17` の非同期クライアントツールを継承）。
- [Modal](https://modal.com/) - コールドスタートが速くゼロまでスケールするサーバーレス CPU/GPU サンドボックス。**2026 年 7 月 21 日** に `modal-devin`（alpha）を公開し、Devin Outpost セッションをセッションごとに起動する GPU 付き Modal Sandbox で実行、終了時に停止する（[ブログ](https://modal.com/blog/devin-outposts-run-devin-in-modal-sandoxes)）。
- [Letta Cloud](https://www.letta.com/) - MemGPT チームによるステートフルエージェントのホスト型ランタイム。エージェントはセッションを跨いで長期記憶を保持し、ランタイムは稼働時間に応じたクレジット課金、停止中のサンドボックスストレージは課金されない（[料金](https://docs.letta.com/pricing)）。
- [Agno AgentOS](https://www.agno.com/) - AgentOS は Agno スタックのランタイム側で、マルチエージェントシステムの実行・セッション管理・ストレージを担う。**Agno v2.5（2026 年 2 月 18 日）** でランタイム、コントロールプレーン、UI が揃った（[発表](https://www.agno.com/blog/the-agent-stack-is-finally-complete)）。
- [Temporal](https://temporal.io/) - 長時間実行エージェント向けの永続実行と決定論的リプレイ。OpenAI Agents SDK・LangGraph・Pydantic AI との公式連携により、モデル呼び出しやツール呼び出しがリトライ可能な activity になる（[AI ドキュメント](https://docs.temporal.io/ai)）。セルフホスト（MIT）または Temporal Cloud。
- [Restate](https://restate.dev/) - リクエスト／レスポンス型サービス向けの永続実行。**2026 年** に TypeScript 向け durable coroutines を追加し、並行するエージェント処理がミリ秒オーダーのオーバーヘッドで復旧する（[発表](https://restate.dev/blog/durable_coroutines)）。ソース公開型（BSL 1.1）で、各リリースの 4 年後に Apache-2.0 へ移行（[ライセンス](https://github.com/restatedev/restate/blob/main/LICENSE)）。
- [Inngest AgentKit](https://agentkit.inngest.com) - Inngest の永続ステップ関数上でのエージェントオーケストレーション。リトライを跨ぐ `step.ai` モデル呼び出しでマルチステップのエージェントワークフローを構築する。AgentKit は現在もアーリーアクセス（[発表記事](https://www.inngest.com/blog/ai-orchestration-with-agentkit-step-ai)）。
- [Beam](https://beam.cloud/) - エージェント向け CPU/GPU マシンをミリ秒単位で課金。メモリを保持したまま一時停止する VM も用意し、サンドボックス・VM・デプロイ済みアプリは Performance、Shared、Spot の各容量ティアで実行可能（[ドキュメント](https://docs.beam.cloud/v2/agents/introduction)）。
- [Northflank](https://northflank.com/) - エージェント基盤を 1 つにまとめたプラットフォーム。分離サンドボックス、シークレット、永続ストレージ、GPU 計算、BYOC を提供し、**2026 年 9 月 15 日** に自律研究エージェントを大規模運用するリファレンスアーキテクチャを公開（[ガイド](https://northflank.com/blog/how-to-run-autonomous-research-agents-at-scale)）。
- [Cerebrium](https://cerebrium.ai/) - リアルタイム AI 向けサーバーレス GPU 基盤。サブ秒のコールドスタートと即時オートスケールを備え、音声エージェントのテンプレート（Pipecat + Twilio、LiveKit アウトバウンド）や任意のコンテナ化モデルサーバーを提供。

---

## 🔄 ワークフロー自動化とエージェントパイプライン

*ビジュアル／コードファーストの自動化基盤が、エージェントと決定論的ステップを同じパイプラインで編成する——多くの企業が実際にエージェントを載せている層。*

- [Mistral Studio Workflows](https://docs.mistral.ai/resources/release-notes/workflows-ga) - 🆕 **2026-12-17（GA、パブリックプレビューから正式化）**。Mistral Studio 内の人間承認付き永続マルチステップエージェントワークフロー基盤。セルフサーブ利用分は 2027 年 2 月より既存の Vibe 予算へ課金予定。
- [n8n](https://github.com/n8n-io/n8n) - Fair-code（Sustainable Use License 1.0＋`.ee.` 向け Enterprise License、OSI 非認定）のワークフロー自動化基盤。AI Agent ノード、ベクトルストア、MCP ツールを標準装備し、3.x 安定版 **[n8n@3.7.5](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.5)（2026-12-23；GitHub Latest、`prerelease=false`）**が現行主力として Assistant 起動中の AI-builder オンボーディングプロンプトキュー保持と 3.x 系 Azure Blob 単一リクエスト読込修正を収録（2026-12-23 の [`n8n@3.8.1`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.1) はプレリリース維持；別系統の 2.x 保守ラインは 2026-12-23 に [`n8n@2.50.19`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.19) / `v2` パッチを公開し Calendly OAuth2 の PKCE に対応）。セルフホストまたはクラウド。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fn8n-io%2Fn8n&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AI by Zapier（旧 Zapier Agents）](https://zapier.com/blog/zapier-agents-is-now-ai-by-zapier/) - 🆕 **2026 年 10 月 6 日**。Zapier は独立製品だった Agents を Zap エディタ内の AI ステップに統合し、接続済みアプリとナレッジソースに対して推論する。旧 agents.zapier.com のエージェントは移行が必要（[ガイド](https://help.zapier.com/hc/en-us/articles/47402591569805)）。
- [Zapier Agent-built Zaps（Next Gen Zaps）](https://zapier.com/blog/agent-built-zaps/) - 🆕 **2026年12月1日**。`AI by Zapier` とは別機能：MCP 接続エージェント（Claude・ChatGPT・Cursor 等）がコード基盤の Zap を構築・配備しチャット終了後も継続実行。CEO ブログは無料・有料全アカウント向けオープンベータを発表（無料アカウントは 2026-12-31 まで Pro 試用、Zapier MCP 呼出は 2027-01-05 まで無料・以降 1 タスク；なお 11 月 23 日付ヘルプ記事は申請制早期アクセスと記載していたが現在は [Zapier Docs](https://docs.zapier.com/zaps/get-started-with-zaps) へ転送）。
- [Make](https://www.make.com/) - ビジュアル自動化キャンバス。**2026 年** に視覚的推論を備えた AI Agents を追加し、各ルーティング判断を検証可能にした。共有可能な既製エージェントも提供。SaaS は operations 単位の課金で、エージェントも通常モジュールと同じく operations を消費する（[発表](https://www.make.com/blog/make-ai-agents-trust-through-transparency)）。
- [Activepieces](https://github.com/activepieces/activepieces) - MIT ライセンスのコミュニティ版で、オープンソース monorepo に **771 の連携** を収録。AI エージェントは通常ステップと同じコネクタをツールとして使い、モデルのトークンは接続したプロバイダー側で課金される（[ガイド](https://www.activepieces.com/blog/activepieces-ai-agents-how-to-build-them-2026-guide)）。無料セルフホストまたは有料クラウド。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Factivepieces%2Factivepieces&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Pipedream](https://pipedream.com/) - コードファーストの連携基盤（Node/Python ステップ、ワークフロー、MCP）。Agents beta は、ワークスペースの MCP URL で本人の Okta アクセストークンを検証することで特定のユーザーとして動作し、そのユーザーのグループと委任の範囲に限定される（**ドキュメント更新 2026 年 11 月 15 日**）。
- [Windmill](https://github.com/windmill-labs/windmill) - AGPL-3.0 のスクリプト／フロー開発基盤。**2026 年** の Launch Week で AI サンドボックスと volume を追加し、Claude Code や Codex を分離実行しながら実行間に S3、Azure Blob、GCS へファイルを同期できる（[発表](https://www.windmill.dev/blog/launch-week-ai-sandboxes)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fwindmill-labs%2Fwindmill&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) - オープンソースのバックグラウンドジョブ基盤。`chat.agent` はエージェントを Slack に配置し、永続 waitpoint によって保留中の人間承認が再起動や再デプロイを跨いで保持される（[human-in-the-loop ドキュメント](https://trigger.dev/human-in-the-loop-ai-agents)）。セルフホストまたはクラウド。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftriggerdotdev%2Ftrigger.dev&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Temporal](https://temporal.io/) - エージェントパイプラインの骨格として使われる永続ワークフローエンジン。モデル呼び出し・ツール呼び出し・人間承認がすべてリトライとリプレイを備えた activity になり、落ちたパイプラインは最初からではなく中断点から再開する。セルフホスト（MIT）または Temporal Cloud。
- [Kestra](https://github.com/kestra-io/kestra) - Apache-2.0 の宣言的オーケストレーション。**Kestra 2.0（2026 年）** はエンジンを刷新し、worker を任意の場所で実行、任意のフローを MCP 経由でエージェントから呼べる名前付きツールとして公開する。内蔵 Kestra アシスタントは実行ログを読んで障害診断も行う（[リリースノート](https://kestra.io/blogs/release-2-0)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkestra-io%2Fkestra&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Node-RED](https://nodered.org/) - Apache-2.0 のローコードフローエディタ。`node-red-contrib-ai-agents` などのコミュニティパッケージが 5 つのモデルプロバイダーと MCP ツールノードを、IoT や産業オートメーションと同じキャンバスに接続する。"ai agent" ノードは完全なツール呼び出しループを実行できる（[npm](https://www.npmjs.com/package/node-red-contrib-ai-agents)）。
- [Coze Studio](https://github.com/coze-dev/coze-studio) - 🇨🇳 ByteDance が Coze エージェント基盤の中核をオープンソース化（**Apache-2.0、2025 年 7 月**）。ビジュアルなエージェント／ワークフロービルダー、プラグイン、ナレッジベース、Docker セルフホストを提供し、Coze Loop が評価とトレーシングを担う。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Dify](https://github.com/langgenius/dify) - ビジュアルワークフロー、RAG、エージェントノードを備えた LLM アプリ基盤。**2026 年** に Agent を独立アプリ兼再利用可能リソースへ昇格し、Web アプリや API として公開して複数ワークフローで再利用できるようにした（[発表](https://dify.ai/blog/introducing-new-dify-agent)）。Apache-2.0 ベースに追加条件を付したライセンスで、クラウドまたはセルフホスト。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Gumloop](https://www.gumloop.com/) - GTM／運用チーム向けのノーコード AI ワークフロービルダー。**2026 年 3 月 31 日** から外部アプリのイベントでエージェントを起動でき、実行前に複数アプリと条件をまたいで分岐できる（[発表](https://www.gumloop.com/blog/trigger-gumloop-agents-with-any-app)）。SaaS。
- [Lindy](https://www.lindy.ai/) - 💰 メール、CRM、会議ワークフロー向けの AI エージェント（"Lindies"）。承認・フィードバック・確認のステップを委任モデルに組み込み、Gmail、HubSpot、Salesforce、Slack と連携する。フリーミアム SaaS。
- [Camunda 8.10](https://camunda.com/blog/2026/10/camunda-8-10-the-great-process-re-engineering-starts-now/) - **2026 年 10 月**。あらゆるプロセスをガバナンス、監査証跡、ガードレールを保ったまま発見可能な MCP ツールとして公開でき、オーケストレーターはサブエージェントへの委任、互いを知らないエージェント間のメッセージ相関、必要時の人間へのエスカレーションを文脈を失わずに行える。
- [Retool Agents](https://docs.retool.com/agents) - Retool 基盤（セルフホスト **3.253.0-stable** 以降）でエージェントを構築・テスト・デプロイ。テストケースの入出力は任意で S3 に保存できる。エージェントは社内アプリやデータベースと並んで既存の権限の下で動作する。
- [Microsoft Power Automate + Copilot](https://learn.microsoft.com/en-us/power-automate/copilot-overview) - 自然言語によるフロー作成、プロセスマイニング、デスクトップフロー。クラウドフローは Microsoft Copilot Studio のエージェントからツールとして呼び出せる。Microsoft 365 内のユーザー単位・フロー単位ライセンス。

---

## 📈 データ・分析・Text-to-SQL エージェント

*問いをクエリ、ノートブック、ダッシュボードに変えるエージェント——そしてその SQL を信頼できるものにするセマンティックレイヤー。*

- [Claude Data — 認定クエリ＆ライブ共有](https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga) - 🆕 **2026年12月17日（GA、商用）**。Claude Data における統制データ分析機能。Team プランで既定有効（Enterprise の認定クエリは 2027-01-06 に既定有効化、ライブ共有は既定オフ維持）。

- [Datasette Agent](https://github.com/datasette/datasette-agent) - 自然言語による SQLite 探索・ツール実行・バックグラウンドタスクを実現する Datasette 向け Apache-2.0 LLM エージェントプラグイン（任意で `datasette/datasette-llama-server` 経由のローカル `llama.cpp` と連携可能）。 ![GitHub stars](https://img.shields.io/github/stars/datasette/datasette-agent?style=flat-square)
- [Vanna](https://github.com/vanna-ai/vanna) - 📦 **2026 年 3 月 29 日にアーカイブ**（MIT、アーカイブ時点で約 227 件の未解決 issue）。DDL・ドキュメント・過去クエリで学習して質問に答える RAG-to-SQL の先駆けで、現在は参照用としてのみ保存。コミュニティの継続プロジェクトは [asksql](https://pypi.org/project/asksql/) で、生成 SQL を既定で読み取り専用にする。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fvanna-ai%2Fvanna&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Wren AI](https://www.getwren.ai/) - Postgres、BigQuery、Snowflake などの上にセマンティックレイヤー（MDL）を置くオープンソースの Text-to-SQL／BI ワークスペース。Wren Cloud は **2026 年 11 月 16 日** に全面リニューアルし、セルフホスト版は **11 月 25 日** に追随（[リリース記事](https://www.getwren.ai/post/wren-ai-new-look)）。コアは AGPL-3.0 でクラウド版あり。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCanner%2FWrenAI&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PandasAI](https://github.com/Sinaptik-AI/pandas-ai) - 💤 pandas DataFrame 向けの対話型データ分析。ノートブック内で自然言語によるクエリ、グラフ作成、修正ができる。オープンソースリポジトリは 6 か月以上コミットがなく、有料プラットフォームのみ継続（[メンテナンス状況](https://security.snyk.io/package/pip/pandasai)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSinaptik-AI%2Fpandas-ai&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Julius AI](https://julius.ai/) - 💰 ホスト型データ分析エージェント。CSV／Excel をアップロードして自然言語で質問すると、Python や R の分析、グラフ、統計検定を返す。固定モデルではなく最新のフロンティアモデルを追従し、**2026 年 7 月 10 日** に Claude Fable 5.1、**9 月 9 日** に Muse Spark 1.3 を追加（[変更履歴](https://julius.ai/changelog)）。フリーミアム。
- [Databricks Genie + Agent Bricks](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) - **Unity Ontology**（旧 Genie Ontology、2026-12-15〜16 改称・MCP 対応＆[Ontology Manager GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)）を知識基盤とし Unity Catalog で統制されたエージェント型データ coworker。Agent Bricks の Document Intelligence と Custom Agents が GA となり、Genie に Agent Mode も追加（[発表](https://www.databricks.com/blog/agent-bricks-governed-enterprise-agent-platform)）。Databricks 上でサーバーレス実行。
- [Snowflake Cortex Analyst + Intelligence](https://www.snowflake.com/en/blog/engineering/inside-snowflake-intelligence-enterprise-agentic-ai/) - Cortex Analyst は業務上の質問をセマンティックビュー上の SQL に変換し、呼び出し元のウェアハウスロールで実行する。Snowflake は **2026 年** のガイダンスで Cortex Agents 経由の利用を推奨し、REST API はメッセージ単位、Agents はトークン単位で課金される。
- [BigQuery conversational analytics data agents](https://cloud.google.com/bigquery/docs/conversational-analytics) - 指示、同義語、説明、検証済みクエリを設定できるデータエージェント。テーブルやプロパティグラフに対して動作し、呼び出し元が既に読めるデータにしか到達できない権限認識型。BigQuery と Gemini Enterprise を通じて課金。
- [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) - 🇨🇳 Apache-2.0 のデータアシスタント基盤。**v0.8.1（2026 年）** でスケジュールタスク、プロセス内 LiteLLM による OpenAI・Anthropic・Vertex・Bedrock・Ollama へのルーティング、長距離エージェントを追加し、デモから本番データワークフローへ移行。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feosphoros-ai%2FDB-GPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Chat2DB](https://chat2db-ai.com/) - 🇨🇳 AI SQL クライアント兼 BI ワークスペース。**5.3.5 オフライン版（2026 年 8 月 28 日）** で AI アシスタントが設定済みの全データソースを参照・操作し、目的に応じてデータベース／スキーマを選べるように。5.2.4 から MCP 対応（[変更履歴](https://chat2db-ai.com/resources/changelog/local-changelog)）。Apache-2.0 コミュニティ版。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCodePhiliaX%2FChat2DB&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hex AI](https://learn.hex.tech/docs/getting-started/ai-overview) - Hex エージェント（旧 Hex Magic）は SQL／Python セル、グラフ、生成アプリを書き・直し・修正し、変更ごとに承認を求める。すべての有料プランに月次のシート単位 AI クレジットが付き、Community プランには小規模なトライアルがある。
- [Deepnote Agent](https://deepnote.com/changelog/2026-10-09) - 🆕 **2026 年 10 月 9 日**。単一のエージェントが最初の指示から完成したノートブックまで同じ文脈で実行し、ツール呼び出しを逐次表示する。Auto AI は Agent サイドバーに統合され、プロンプトキャッシュが AI クレジット消費を抑える。
- [Defog SQLCoder](https://huggingface.co/defog/sqlcoder-7b-2) - 💤 Postgres 形式の SQL 向けに微調整されたオープンウェイトの Text-to-SQL ファミリー（7B/15B）。旧モデルカードは自身のリポジトリを「大幅に陳腐化」と明記してこの版を指し、Defog のホスト製品が保守されている経路（[旧カード](https://huggingface.co/defog/sqlcoder)）。セルフホストのベースライン向きで、フロンティアモデルではない。
- [ThoughtSpot Spotter 3](https://www.thoughtspot.com/blog/mcp-spotter-in-claude-chatgpt-custom-agents) - **Spotter 3 MCP ツール：2026 年 5 月 1 日**（[変更履歴](https://developers.thoughtspot.com/docs/mcp-server-changelog)）。構造化データと非構造化データを横断して推論するエージェント型分析で、MCP サーバーを通じて ThoughtSpot の機能を独自エージェントに開放する。
- [Omni AI](https://docs.omni.co/demos/2026/20261009) - **2026 年 10 月 9 日** のリリースでチャット内 Python、サブエージェント試作、スプレッドシート AI、CSV／Excel のチャットアップロードを追加——一度に 28 のデモ。クラウド BI で、有料プランに AI を含む。
- [Metabase 60](https://www.metabase.com/releases-ai/metabase-60) - **2026 年 4 月 16 日**。AI 機能をオープンソース化し、公式 MCP サーバー、Slack 上の Metabot、独自分析エージェント構築用 Agent API を提供。AGPL のオープンソースコアと有料の Pro／Enterprise。
- [SuperSonic](https://github.com/tencentmusic/supersonic) - 🇨🇳 テンセント・ミュージックの Chat BI + Headless BI 基盤。統制されたセマンティックレイヤーが LLM の SQL を制約してチャット回答をダッシュボードと一致させ、セマンティックパーサーが幻覚的な join を減らす。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftencentmusic%2Fsupersonic&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [QwenPaw-Data 2.0](https://github.com/agentscope-ai/QwenPaw-Data) - 🆕 🇨🇳 **`v2.0.0` 2026年11月30日公開；技術報告 2.0 2026年12月**。DataBridge（企業セマンティクス・マッピング）、Host＋Skill-Hub、別コンテキスト Self-Judge、統制下 RSI 改善で構成される Alibaba / AgentScope の Apache-2.0 エンタープライズデータ分析エージェント。スタンドアロンブラウザコンソール＆`qwenpaw-data-cli` 同梱（DataAgentBench・BIRD-INTERACT 首位はベンダー報告）。 ![GitHub stars](https://img.shields.io/github/stars/agentscope-ai/QwenPaw-Data?style=flat-square)
- [Google Cloud Looker Plugin for the Data Agent in ChatGPT Work](https://cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work) - 🆕 **2026年12月19日（商用マネージド MCP 連携 GA）**。Looker マネージド MCP サーバー経由で OpenAI ChatGPT Work の Data agent（OpenAI 組織および Looker 管理者が有効化した ChatGPT Business／Enterprise 向け）を Looker の LookML セマンティックレイヤーへ直結し、BigQuery・Spanner・AlloyDB 横断で既存の Looker ユーザー権限と行レベルアクセス制御を維持。
- [Luzmo MCP Server](https://www.luzmo.com/blog/product-release-update-december-2026) - 🆕 **2026年12月21日（商用 SaaS GA）**。組込み分析 MCP サーバーを 40 超ツールへ拡充し、Claude・ChatGPT・独自エージェントからデータ接続、データ準備検査、Agents／Rules／Alerts 設定、ダッシュボード構築、組込みキー発行まで一貫実行可能に。

---

## 🎧 カスタマーサービス・営業・マーケティングエージェント

*会話、パイプライン、キャンペーンを端から端まで担うエージェント——多くの場合、席数ではなく解決件数で課金される。*

- [Salesforce in Claude](https://claude.com/resources/articles/salesforce-in-claude) - 🆕 **2026年12月15日（GA）**。Anthropic と Salesforce が共同開発した企業営業プラグイン。既存の Salesforce 権限下で顧客アカウント・商談・パイプラインを Claude に連携し、アカウント調査・商談準備・パイプライン確認・承認付き CRM 更新を担う **37 種の営業スキル**および Salesforce / Slack コネクタを提供。
- [ChatGPT for Marketing](https://openai.com/index/market-beyond-your-means/) - 🆕 **2026年12月18日（商用 ChatGPT プラグイン；提供範囲はプラン・地域・ワークスペース設定により異なる）**。ブランドガイドライン・調査資料・マーケティングツール群（Notion・Slack・Ahrefs・Canva・Figma・Asana・Airtable・Hightouch・Adobe 等）を ChatGPT に接続し、キャンペーン企画・制作・効果測定を支援。
- [Adobe CX Enterprise（パーソナルエージェント最適化）](https://news.adobe.com/news/2026/12/adobe-unveils-new-tools) - 🆕 **2026年12月16日（発表）**。Adobe Experience Manager・Brand Visibility・AEM Sites Optimizer・Brand Concierge・Adobe Commerce Business Agent 全体で **Personal Agent Optimization**、エージェント摩擦診断、自動エージェントスキル生成および **Personal Agent Protocol**（Meta のパーソナル AI エージェント Muse 等が採用）対応を追加し、ボット誤遮断を避けて消費者ショッピングエージェントの本人確認・案内・取引を支援（機能別 GA 日程は発表文に個別記載なし）。
- [Intercom Fin](https://www.intercom.com/pricing) - **1 解決あたり $0.99** の AI エージェント（1 会話につき最大 1 解決）。Intercom ヘルプデスクに組み込まれ、Salesforce、HubSpot、Freshdesk とも併用可能。全チャネルで応答し、必要なら人間の受信箱へ引き継ぐ。
- [Sierra](https://sierra.ai/) - 顧客接点エージェント向けのエンタープライズ会話 AI 基盤。**2026 年 7 月 14 日** に SoftBank が Sierra を日本へ導入する戦略的提携を発表し、HP の Sage エージェントは 12 言語で約 300 万件の会話を処理（[SoftBank リリース](https://www.softbank.jp/en/corp/news/press/sbkk/2026/20260714_01/)）。成果ベースの課金。
- [Decagon](https://decagon.ai/) - 🆕 **2026 年 10 月 1 日（Dialogues）**。Voice 3、Agent Modules、Duet Apprentice、そして顧客自身のエージェントを識別して対応する Personal Agent Gateway を発表——エージェント間コマースへの早期の回答。
- [Zendesk Resolution Platform](https://www.zendesk.com/blog/zendesk-insights/innovation/relate-2025-resolution-platform-ai-agents/) - 自律型サービス基盤。AI エージェントがチャネルとシステムを跨いで受付から解決まで対応し、人間へは文脈を保ったまま引き継ぐ。ドキュメントは **2026 年 7 月 28 日** 更新。自動解決単位の課金。
- [Ada](https://www.ada.cx/blog/introducing-proactive-outreach/) - 🆕 **2026 年 10 月 13 日**。Proactive Outreach により、同じ Ada エージェントが受電対応だけでなくアウトバウンド発信も行える。2 つ目のボットを作らず、同じナレッジベース、Playbook、ツール群を使う。
- [Salesforce Agentforce Service](https://www.salesforce.com/news/stories/salesforce-simplifies-editions-2026/) - **成果ベース課金**（問題が解決したときのみ支払う）の自律型サービスエージェント。Winter '27 の各エディションに Agentforce Help Agent と Agentforce IT Service を同梱。Agentforce と Data 360 のスタック上で動作。
- [HubSpot Breeze](https://www.hubspot.jp/spotlight) - HubSpot の CRM ネイティブエージェント。**2026 年秋の Spotlight** では自然言語の説明からカスタムエージェントを作成でき（例：停滞商談の要約、月曜のパイプライン見直し）、標準の Breeze エージェントと併存する。HubSpot の各プランに含まれる。
- [Clay](https://www.clay.com/blog/sculpt-2026-recap) - 🆕 **Sculpt 2026（2026 年 10 月 8 日）**。GTM データ基盤をエージェント型ビルダー中心に刷新。Clay Workflows と Inbound SDR Agent が、ICP と GTM 戦略を記録する Knowledge Hub に基づいて推論する。
- [11x](https://www.11x.ai/) - 2 体の「デジタルワーカー」：アウトバウンドの Alice とインバウンドの Julian。いずれも常時稼働し CRM を情報源として、商談化した会議を営業担当へ引き渡す。成果はベンダー公表で、エンタープライズ契約で提供。
- [Regie.ai](https://regie.ai/blog/why-we-built-regiego) - 🆕 **2026 年 11 月 2 日**。個人営業とチーム向けの AI プロスペクティング製品 RegieGO を発表。企業サイトを読み、狙うべき企業と役職を提案する。既存のアウトバウンド執筆ツールと並ぶ製品。
- [Qualified Piper](https://www.salesforce.com/salesforce-on-salesforce/agentic-presales-qualified-piper/) - Qualified（2025 年末に Salesforce が買収）の AI SDR エージェント。ウェブ訪問者をリアルタイムに識別・適格化し、フォームなしで高意向リードを営業へ引き渡す。Agentforce Sales で提供中、約 30 日で設定可能。
- [Chatwoot Captain](https://www.chatwoot.com/) - MIT ライセンスのオープンソースヘルプデスクに搭載された Captain。顧客対応 AI エージェントと、人間オペレーター向け copilot からなり、会話を読み、答えを探し、アカウント確認・ラベル付与・解決といった操作を実行する。セルフホストまたはクラウド。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fchatwoot%2Fchatwoot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Parloa](https://www.parloa.com/) - 音声とチャットのエンタープライズ AI エージェント管理基盤。**2026 年** に Personal Agent Middleware を導入し、顧客のパーソナルエージェントと企業システムの間に入るガバナンス層を提供。従量課金の SaaS。
- [Gorgias AI Agent](https://helpcenter.gorgias.com/en-US/intro-to-ai-agent-for-support-497772) - Shopify ストアごとに 1 体の EC サポートエージェント。会話自体を担い、既存のルールがタグ付けとルーティングを続ける（**2026 年 9 月 8 日** 更新）。自動対応単位の課金。
- [Cresta Deputy Agent](https://cresta.com/press/cresta-launches-deputy-agent-an-ai-agent-that-keeps-working-long-after-the-customer-hangs-up) - 通話終了後に業務的な後処理を完了する長時間稼働のバックオフィスエージェント。リアルタイム型エージェントが落としがちな部分を担い、Cresta のコンタクトセンター AI スタックに属する。
- [traxy](https://traxy.ai) - ⚠️ **未検証**（PR #175 経由のコミュニティ提出；商用 SaaS＋初期 MIT プラグインリポジトリ、独立採用は未検証）。ホスト型 Streamable HTTP OAuth MCP サーバー（`https://api.traxy.ai/api/v1/mcp`）と 7 種のエージェントスキルを備え、B2B リード発掘・ソーシャル意図検索・任意承認付き LinkedIn／メール送信を行う AI GTM エンジン（[プラグインリポジトリ](https://github.com/traxy-ai/traxy-plugin)）。
- [サイバーエージェント 極ホーダイ](https://www.cyberagent.co.jp/news/detail/id=34083) - 🆕 🇯🇵 **2026年12月18日（GA；商用 SaaS）**。調査・企画・制作・`極予測AI` 効果予測・審査・入稿を担う複数専門 AI エージェントが連携し、Meta・Google Demand Gen・LINE ヤフー広告向け静止画バナーを継続制作する月額定額制サービス。

## 🛠️ DevOps・SRE・SecOps エージェント

*障害、クラスター、セキュリティ対応キューに常駐するレスポンダー——独立系のオープンソースエージェントとハイパースケーラー製サービスの比率が高まっている。*

- [groundcover Investigations](https://www.groundcover.com/blog/introducing-groundcover-investigations) - 🆕 **商用協調型 AI インシデント対応ワークスペース GA（[InfoQ](https://www.infoq.com/news/2026/12/groundcover-investigations/) 2026年12月21日掲載）**。オンコール担当者、groundcover 独自の調査／進行エージェント、Claude・Codex 等の外部コーディングエージェントが MCP 経由でログ・メトリクス・トレース・Kubernetes テレメトリに接続し、根拠付きで仮説検証を行う共有ワークスペース。
- [GitHub Apps Actions ワークロード連携認証](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/) - 🆕 **2026年12月18日（パブリックプレビュー）**。組織のプライベート GitHub App が `actions/create-github-app-token` v3.5.0+ 経由で Actions ワークフローの OIDC トークンを信頼し、静的秘密鍵を Secrets に置かず短命インストールトークンを発行可能（1 アプリ最大 10 ポリシー）。
- [Replit Cloud Agents セキュリティスキャン（OpenAI Daybreak Trusted Access）](https://replit.com/blog/openai-daybreak-early-access) - 🆕 🧪 **2026-12-17（早期アクセス／ウェイトリスト、商用）**。OpenAI Daybreak Trusted Access 経由のモデルにより Replit Cloud Agents＆Agent Habitat（BYOC 含む）上で自動脆弱性スキャンを実行。隔離開発サンドボックス内で Map/Hunt/Triage/Prove/Fix エージェント群が協調し実行可能な PoC を生成。
- [Grafana O11y-1 Flash](https://huggingface.co/grafanalabs/o11y-1-flash) - 🆕 **2026年12月10日（GA）**。`Qwen/Qwen3.8-27B` を Grafana Assistant セッションデータでファインチューンした Apache-2.0 公開重み 27B 視覚言語オブザーバビリティモデル（FP8/GGUF 版あり）；セルフホスト基盤でのダッシュボード作成・クエリ生成・障害調査に特化。
- [Google Cloud Project Chrysalis](https://developers.googleblog.com/architecting-governed-self-evolving-ai-agents-on-gemini-agent-platform/) - 🆕 🧪 **2026年10月22日（研究リファレンスアーキテクチャ・GA 単独製品ではない）**。Gemini プラットフォーム・ADK・BigQuery・Model Armor・Cloud KMS・Binary Authorization・OPA を統合し統制された自律 SRE 復旧を示す Google Cloud 設計青写真（**シミュレーション**上のキャッシュスタンピード障害で初回緩和時間を 15〜45 分から 1.8 秒へ、HTTP 5xx を 72.7〜80.0% から 0.0% へ削減と報告）。
- [k8sgpt](https://github.com/k8sgpt-ai/k8sgpt) - Apache-2.0 の CLI で、Kubernetes クラスターをスキャンし、失敗しているリソースを平易な言葉で説明して修正案を示す。現在も継続リリース中（**v0.4.41、2026 年 10 月 21 日**）で、CI や Operator 向けのサーバーモードも備える（[バージョン](https://pkg.go.dev/github.com/k8sgpt-ai/k8sgpt?tab=versions)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fk8sgpt-ai%2Fk8sgpt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [HolmesGPT](https://github.com/robusta-dev/holmesgpt) - CNCF sandbox の SRE エージェント。Robusta 発で Microsoft も貢献し、Kubernetes、VM、クラウド、データベース、SaaS を跨いでアラートを調査する。数十の組み込み連携に加え Slack と Robusta のフロントエンドを持つ。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Frobusta-dev%2Fholmesgpt&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AWS DevOps Agent](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/) - **2026 年 3 月 31 日 GA**。AWS、オンプレミス、マルチクラウドのリソースを横断してインシデントのトリアージと根本原因分析を行う常駐運用エージェント。GA 時にエンタープライズ向けの統制機能を追加。
- [AWS Security Agent](https://aws.amazon.com/blogs/security/aws-security-agent-on-demand-penetration-testing-now-generally-available/) - オンデマンドのペネトレーションテストが一般提供に。SAST、DAST、ペンテストを 1 つの文脈認識エージェントに統合し、検出事項を個別のチケットにせず横断して推論する。
- [Azure SRE Agent](https://developer.microsoft.com/blog/try-azure-sre-agent-with-no-always-on-charges/) - 🆕 **2026 年 8 月 25 日**。Azure のインシデント調査エージェント。VNet 統合が GA（送信トラフィックを委任サブネット、NSG、プライベート DNS、ファイアウォール経由で通す）となり、Live Reports がパブリックプレビューに。アイドル中は常時課金なし。
- [PagerDuty SRE Agent](https://www.pagerduty.com/blog/product/the-path-to-autonomous-operations-pagerduty-spring-26-release/) - **Spring '26 リリース（2026 年 3 月 12 日）**。「バーチャルレスポンダー」として動作し、権限設定、過去インシデントと診断の記憶、修復の実行か提案のみかの選択ができる。
- [Datadog Bits AI SRE](https://www.datadoghq.com/blog/ai/introducing-scout-sre-specialized-model-bits-ai/) - Bits Investigation は SRE 特化モデル **Scout 1.0** が支える。推論コストを下げ、調査をより早く、桁違いの頻度で実行できるようにした。今回の更新ではモデルルーティングの改善と Datadog MCP サーバー経由のコード実行も追加。
- [Resolve AI](https://resolve.ai/) - 本番システムのコード、設定、可観測性データを使ってインシデントを調査する AI プロダクションエンジニア。チャットアシスタントではなく、常駐の一次対応者として位置づけられる。
- [Cleric](https://cleric.ai/) - 自己学習型 AI SRE。インフラをマッピングし、アラートとオンコールから調査を実行、使い捨てのプロンプトではなく再利用可能な「スキル」を蓄積する。可観測性が整っている環境で最も力を発揮すると明言している。
- [Microsoft Security Copilot agents](https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security) - 🆕 **2026 年 4 月（パブリックプレビュー）**。Security Analyst Agent は Microsoft Defender と Microsoft Sentinel のテレメトリに対してマルチステップ調査を行い、反復的に推論して優先度付きリスクを証拠の連鎖とともに返す。KQL は不要。
- [Google Project Zero Big Sleep](https://projectzero.google/2026/10/fuzzing-v-AI.html) - **2026 年 10 月**。Project Zero のエージェント型脆弱性研究システム。JavaScript エンジン上で Fuzzilli ファザーと直接比較され、ファザーでは到達しにくい V8 の変種を発見。エージェント型のバグ探索が古典的ファジングを補完することを示した。
- [Dropzone AI](https://www.dropzone.ai/blog/announcing-the-agentic-soc) - 協調するアナリスト群による「エージェント型 SOC」。AI SOC Analyst に加え、AI Threat Hunter（ベータ）と 2026 年夏予定の AI Threat Intel Analyst が、人間の戦略の下で 24 時間アラートキューを処理する。
- [incident.io AI agent](https://incident.io/changelog/plug-your-skills-and-tools-into-the-agent) - 🆕 **2026 年 10 月 28 日**。インシデントエージェントが文書化された「スキル」と接続ツールを取り込めるようになり、Slack、ダッシュボード、モバイル、MCP 経由で自社システムについて回答し、チームの手順に従って動く。
- [Rootly AI](https://rootly.com/changelog) - Slack 内のインシデント対応エージェント。AI タイムライン（アーリーアクセス）、オンコール照会、代行、振り返りを担い、インシデントデータ、チャネル議論、通話記録を読み取り専用で参照する。
- [Komodor Klaudia](https://komodor.com/blog/klaudia-memory-launch/) - **2026 年**。Kubernetes 向け AI SRE。ナレッジベース連携と Klaudia.md ポリシーファイルに加えて Klaudia Memory を導入し、各セッション開始時に環境の文脈と修復ルールを読み込む。

---

## 🧬 科学・医療・ライフサイエンスエージェント

*AI サイエンティスト、ラボ copilot、臨床エージェント——自律エージェントが真に新しい知見を生み出すことに最も近づき、同時に証拠基準が最も厳しい領域。*

- [Mistral Discovery](https://mistral.ai/news/mistral-discovery/) - 🆕 **2026年12月22日（研究チーム＆提携発表 — 新規モデル ID ではない）**。科学的発見に特化した Mistral AI の新研究チーム＆提携（CNRS・INRIA・CERN［LHC 衝突シミュレーション学習モデルの意向表明書］・ASML・Samsung）。既存の Mistral 5 Flash／Nano を基盤とする（CritPt・RiemannBench・IMO・Putnam 比較はベンダー報告；新重みライセンス・API 料金なし）。
- [Google DeepMind — EmbeddingGemma for Biomedicine（`google/embeddinggemma-biomed`）](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) - 🆕 **2026年12月17日（[Hugging Face](https://huggingface.co/google/embeddinggemma-biomed) 自動ゲート公開重み、非 OSI Health AI Developer Foundations［HAI-DEF］規約；[GitHub](https://github.com/Google-Health/embeddinggemma-biomed)）**。`embeddinggemma-2` 基盤の約 740M マルチモーダル生物医学埋め込みモデル。医用画像・診療記録・縦断 EHR・文献・単一細胞遺伝子発現を共通 768 次元 Matryoshka 空間へ写像し、`MedGemma 2` 等と組むオンプレミス／エージェント RAG に対応。
- [上海人工知能実験室 — Sage S2.1 Flash（書生 S2.1 Flash）](https://huggingface.co/internlm/Sage-S2.1-Flash) - 🆕 🇨🇳 **2026年11月15〜23日（公開重み；[プロジェクト](https://internlm.github.io/Sage-S2.1-Flash/)、[arXiv:2611.21072](https://arxiv.org/abs/2611.21072)）**。分子・CIF 結晶・タンパク質・DNA/RNA・スペクトル・XRD 等 10 超の科学モダリティに対応し多段ツール検証を行う 321.3B BF16（`glm5_next` 骨格＋`Sage-SciPerception`）科学マルチモーダルモデル。英語 README は MIT ライセンスを記載（単独 `LICENSE` ファイルおよび HF YAML タグ欠落；MLE-bench Lite 90.3 は自社報告）。
- [Claude Conjectures](https://www.anthropic.com/conjectures) - 🆕 **2026-12-17（公開カタログ＆助成プログラム — モデル公開ではない）**。公開ゲノムデータ上で Claude エージェント群が生成した生物学予想カタログ（`mgdb` コネクタ・オープンソース `VIA-align` 活用）と最大 **1 億ドル**の随時応募型研究助成（採択学術／非営利案件ごとに現金 **12 万ドル**［間接費最大 2 万ドル含］＋Claude クレジット **10 万ドル**；Enterprise/Team 要；[助成規約](https://conjectures.claude.com/grant-terms)；一部予想は誤り得ると Anthropic が明記）。
- [Latent Labs（Latent-Y＆Latent-X3）](https://www.latentlabs.com/latent-y/) - 🆕 **2026年3月31日（`Latent-Y`、[arXiv:2603.29727](https://arxiv.org/abs/2603.29727)）；2026年12月10日（[`Latent-X3`](https://www.latentlabs.com/latent-x3/)）**。テキスト指示から文献調査・標的/PDB 解析・エピトープ選定・計算検証まで de novo 抗体設計を自律遂行する **Latent-Y** と、ゼロショット抗体設計フロンティアモデル **Latent-X3** を組み合わせたゲート付き商用ライフサイエンス基盤（高速化倍率・ヒット率はベンダー報告）。
- [SB Intuitions Med-Sarashina](https://www.sbintuitions.co.jp/news/info/20261208_01/) - 🆕 **2026年12月8日（非公開共同研究）**。ソフトバンク子会社 SB Intuitions がフルスクラッチ開発した日本語医療特化型 LLM（順天堂大学等と医療 AI エージェント実装に向けた共同臨床研究）。医師国家試験ベンチマーク「IgakuQA」テキスト問題で `0.950` を記録と発表（プロプライエタリ研究モデルで重み・公開 API なし、評価手法詳細は論文で公開予定）。
- [LingSante-3.1-flash](https://huggingface.co/inclusionAI/LingSante-3.1-flash) - 🆕 🇨🇳 **2026年12月10日（[arXiv:2612.16318](https://arxiv.org/abs/2612.16318)）**。Ant Group の MIT 公開重み医療 MoE（**総 560B / 稼働 25B**・1M コンテキスト・FP8 約 573.8 GB）。根拠に基づく推論・検索/ツール利用・長工程臨床ワークフロー向け；**研究および評価目的限定であり医療機器ではない**。
- [Google Co-Scientist](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/) - **2026 年 5 月 19 日**。仮説を生成・討論・進化させるマルチエージェントの研究パートナーで、Nature に掲載。Google Labs の実験的ツール Hypothesis Generation を通じて個人研究者へ順次開放。
- [Edison Scientific Kosmos](https://edisonscientific.com/news/accelerating-science-at-scale) - FutureHouse のスピンアウトによる AI サイエンティスト（調達額は約 7,000 万ドル）。**2026 年 3 月 16 日** に NVIDIA と提携し、Incyte と Pfizer で導入。Kosmos は Aviary エージェントスタック上で文献とデータの長期的な分析を行う。
- [Biomni](https://github.com/snap-stanford/Biomni) - スタンフォードの汎用生物医学エージェント。**Science（2026 年 8 月 20 日）** に掲載され、Phylo としてスピンアウト。**Biomni Everywhere（2026 年 6 月 25 日）** でデスクトップ、モバイル、MCP サーバーを追加し、Claude や Codex から Integrated Biology Environment を呼べるようにした（[発表](https://phylo.bio/blog/biomni-everywhere)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fsnap-stanford%2FBiomni&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChemCrow](https://www.nature.com/articles/s42256-024-00832-8) - ツール拡張型の化学エージェント（18 の専門ツールとロボットプラットフォーム連携）で、合成を計画・実行する。2026 年の化学エージェント総説でも参照設計として繰り返し引用される（[JACS Au](https://pubs.acs.org/doi/10.1021/jacsau.6c00213)）。コードは [ur-whitelab/chemcrow-public](https://github.com/ur-whitelab/chemcrow-public)。
- [Sakana AI Scientist](https://github.com/SakanaAI/AI-Scientist-v2) - アイデア生成、実験実行、論文執筆まで行う自動研究パイプライン。AI Scientist-v2 は人間の査読を通過した初の完全 AI 生成論文を生み、その成果は [Nature](https://www.nature.com/articles/s41586-026-10265-5) に掲載された。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSakanaAI%2FAI-Scientist-v2&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ChatGPT for academic researchers（OpenAI for Science）](https://openai.com/index/chatgpt-for-academic-researchers/) - 🆕 **2026 年 11 月 16 日更新**。指定機関の研究者にフロンティアモデルとツールを無償提供。まず約 1 万人から始め、2027 年末までに科学者・数学者・エンジニア 10 万人を対象とする計画。
- [Microsoft Discovery](https://azure.microsoft.com/en-us/blog/announcing-microsoft-discovery-general-availability-and-microsoft-discovery-app-preview/) - **Build 2026 で GA**。シミュレーション、文献、実験データを含む研究開発のエージェント型ワークフローを科学・工学の各分野で構築・統制する Azure 基盤。Discovery アプリのプレビューも提供。
- [Isomorphic Labs](https://www.isomorphiclabs.com/) - 🆕 **2026 年 11 月 17 日**。50 億ドルのシリーズ C を調達し、創薬設計エンジン IsoDDE を拡張。シミュレーションモデルと生物学的システムを推論するエージェントを統合し、腫瘍・免疫領域で良好な前臨床結果を報告（[発表](https://en.yna.co.kr/view/RPR20261117010000353)）。
- [AlphaFold 3](https://github.com/google-deepmind/alphafold3) - Google DeepMind のタンパク質・複合体構造予測モデルで、拡散による精緻化ステップを追加。2026 年には T 細胞受容体の抗原特異性予測などに応用されている（[Science Advances](https://www.science.org/doi/full/10.1126/sciadv.aef5674)）。
- [AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) - 🆕 **2026年12月10日**。AlphaFold 3 基盤でキナーゼによるリン酸化シグナル伝達を予測する Google DeepMind の分子生物学モデル。EMBL-EBI と共同で 6 生物種・1.5 億件超の事前計算予測を非商用研究向けに AlphaFold Database へ無償公開し、Google Antigravity 向け AlphaFold Kinome Science Skill も提供（モデルの重みは未公開）。
- [Elicit](https://elicit.com/) - 学術文献を対象とする研究エージェント。**2026 年 6 月 30 日** にワークフロー回数制限から月次利用プールへ移行し、**8 月 4 日** にはライフサイエンスの意思決定ベンチマークを公開して Research Agent が首位に（[機能情報](https://elicit.com/blog/tag/features)）。
- [Consensus](https://consensus.app/) - 査読論文を対象に、主張レベルの根拠付きで回答する AI 検索。**2026 年 10 月 21 日** に API と MCP サーバーへ Threads を追加し、接続したエージェントが追加質問や過去の調査の取得を行えるように（[変更履歴](https://help.consensus.app/en/articles/11954907-consensus-product-changelog)）。
- [Hippocratic AI Polaris 6.0 Ultra](https://hippocraticai.com/polaris-6-ultra/) - 医療特化のフロンティアモデルとエージェントスタック（AI Front Door 6.0）。629 の薬剤名で発音精度 96%（主要 TTS は 75%）とベンダーは報告し、稼働前にエージェントの安全性を認証する。
- [Abridge](https://www.abridge.com/) - 会話を構造化された診療記録と根拠に変換する臨床文書化・臨床医インテリジェンス基盤。**2026 年** に患者中心のプラットフォームへ拡張し、Northwestern Medicine が全病院で全社導入。
- [OpenEvidence](https://www.openevidence.com/) - 🆕 **2026 年 9 月 3 日**。医療モデルファミリーを発表——ベッドサイド向けに約 5 秒で回答する Osler、深い検索に約 30 秒かける Sackett、そして第 4 のモデル。各回答の根拠と推論を公開する。
- [TxGemma](https://developers.google.com/health-ai-developer-foundations/txgemma) - 創薬タスク向けの Google のオープンな治療モデル（予測版と対話版）。ローカル実行も、医療 AI のセーフガード付きで Vertex AI Model Garden のエンドポイントとしてもデプロイ可能。

---

## ⚖️ 金融・法務・プロフェッショナルサービスエージェント

*情報源の提示が求められる高リスクな知識業務——法的調査、デューデリジェンス、財務モデリング、監査。*

- [Harvey](https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence) - 🆕 **2026 年 9 月 9 日**。評価額 155 億ドルで 5 億 5,000 万ドルを調達（オンタリオ教員年金基金の追加出資を含め総額約 6 億ドル）。初のポストトレーニング済みオープンウェイトモデルと、法的エージェントベンチマーク Harvey LAB が背景にあり、LAB は幻覚チェックを加えた v1.1 に（[LAB-AA v1.1](https://artificialanalysis.ai/articles/harvey-lab-aa-v1-1)）。
- [Legora](https://legora.com/) - 80 以上の市場、2,000 以上の法律事務所、14 万人超の法務専門家が使うエージェント型リーガルワークスペース。**2026 年** に Microsoft Teams での法務受付（一般提供）と Microsoft 365 データ横断のエージェント検索を追加（[ニュースルーム](https://legora.com/newsroom/legora-extends-offering-with-legal-intake-in-microsoft-teams-and-agentic-search-across-microsoft-365)）。
- [CoCounsel Legal（Thomson Reuters）](https://www.thomsonreuters.com/en/press-releases/2026/august/thomson-reuters-launches-next-generation-of-cocounsel-legal-the-ai-ecosystem-built-for-legal-professionals) - **2026 年 8 月 GA**。Westlaw と Practical Law を根拠とし、Westlaw Deep Research を搭載した次世代 CoCounsel。シニアアソシエイト水準の調査・起案・計画を狙う。
- [Lexis+ AI Protégé](https://www.lexisnexis.com/community/amp-insights/108/integrated-legal-ai-platform) - 🆕 **2026 年 10 月 29 日**。2026 年 8 月に提供開始したエージェントスキルに、拡充中の Skills Library と管理機能を追加し、事務所が反復可能な法務ワークフローを構築・改善・再利用できるようにした。
- [Hebbia](https://www.hebbia.com/blog/whats-new-april-disclosure-2026) - **2026 年 4 月**。Matrix ワークフローエンジンで Projects を拡張し、金融特化のスキルとエージェント、プレゼンとパースの改善を追加。文書量の多いデューデリジェンスとリサーチ向け。
- [Rogo](https://rogo.ai/news/february-product-update) - **2026 年 2 月**。金融 AI ワークスペース。全顧客に SharePoint 連携を開放し、決算資料とカバレッジ向けの iOS アプリ、フロンティア推論と金融向けルーティングを組み合わせた Rogo Fast/Pro モデルを提供。
- [Brightwave](https://www.brightwave.io/release-notes/big-changes-under-the-hood) - **2026 年 2 月 5 日**。金融リサーチ基盤を並列リサーチエージェントへ移行し、競合分析や複数社デューデリジェンスの結果を最大 3 倍速く返す。
- [AlphaSense SuperAnalyst](https://www.alpha-sense.com/resources/product-articles/alphasummit-2026-product-announcements/) - **AlphaSummit 2026**。AlphaSense のコーパス全体で専門エージェント群を調整し、調査、根拠分析、コード実行を行って意思決定可能な成果物を生む常駐エージェント。
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) - AI4Finance による Apache-2.0 のオープンソース金融エージェント基盤。金融 AI エージェント、LLM アルゴリズム、LLMOps／エージェント、マルチソース基盤の 4 層構成で、株式調査、バリュエーション、ERP ワークフローをカバー（[論文](https://arxiv.org/abs/2405.14767)）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAI4Finance-Foundation%2FFinRobot&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Apache-2.0 のマルチエージェント型トレーディング研究フレームワーク（アナリスト、リサーチャー、トレーダー、リスクの各チーム）。**v0.3.1（2026 年 7 月）** で `openai_compatible` バックエンドを追加し、vLLM や LM Studio に対して実行できる。研究用であり投資助言ではない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTauricResearch%2FTradingAgents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude for Financial Advisors](https://claude.com/blog/claude-for-financial-advisors) - **2026 年 9 月 14 日**。Claude をカストディアン、ポートフォリオ基盤、CRM（Addepar、Orion、Redtail）に接続し、世帯レビュー、会議準備、フォローアップ向けのアドバイザー専用スキルを提供。
- [ChatGPT for Financial Services](https://openai.com/index/introducing-chatgpt-financial-services/) - 🆕 ⚡ **2026 年 9 月 10 日（[2026-12-22 更新](https://openai.com/index/chatgpt-financial-services-updates/)）**。適格金融機関向け専用 ChatGPT ワークスペース。12/22 更新で **GPT-6.3 Astra**・金融検索インデックス・Company Screeners・Datasite MCP 連携・履歴共有付き Office アドイン・決算説明会／ライブイベント・LSEG I/B/E/S コンセンサス予想・Grata Intelligence 非上場企業データを追加（56 タスクの銀行評価はベンダー実施）。
- [Microsoft Copilot for Finance](https://blogs.windows.com/japan/2026/11/11/microsoft-copilot-for-finance-purpose-built-for-the-way-finance-teams-work/) - 🆕 **2026 年 11 月 11 日**。Microsoft Copilot 全体に 25 以上の財務スキルとパートナー製プラグインを追加。2026 年 6 月に Excel 内 Copilot へ提供した財務スキルを拡張したもの。
- [Luminance](https://www.luminance.com/press-releases/luminance-launches-new-legal-ai-with-institutional-memory-addressing-enterprise-amnesia-and-giving-legal-teams-30-of-their-time-back) - **2026 年**。組織記憶、「審査員団」方式のモデルアンサンブル（基盤モデル、独自モデル、微調整モデル）、10 年以上の法務データを軸にしたリーガルグレード AI の刷新。法務チームの時間を 30% 取り戻すとベンダーは主張。
- [EvenUp](https://www.evenuplaw.com/blog/communications-agents-eliminate-admin-work/) - **2026 年 1 月 28 日**。人身傷害法務向け基盤で、Communication Agents と AI Drafts の強化を発表し、治療、請求、交渉の各段階で案件を前進させる。プロプライエタリで事務所単位の契約。
- [Daloopa](https://daloopa.com/blog/press-release/daloopa-microsoft-365-copilot-mcp-connector) - **2026 年 6 月 25 日**。AI ワークフロー向けの金融データ基盤。新しい MCP コネクタで正規化済みの財務データを Microsoft 365 Copilot に取り込み、アナリストが出典に紐づくデータから Word、Excel、PowerPoint の成果物を作れるようにした。
- [Trellis](https://blog.trellis.law/trellis/trellis-brings-state-trial-court-research-to-microsoft-365-copilot/) - 🆕 **2026 年 10 月 15 日**。州の第一審裁判所データ（申立て、裁判官、相手方弁護士）を Microsoft 365 Copilot に取り込み、上訴審と連邦資料しか扱わない調査ツールの空白を埋める。
- [MNTSQ](https://mntsq.co.jp/) - 自社の法務 LLM を用いた日本語の契約レビュー／法務ワークフロー基盤。AI 時代の法務組織をテーマに MNTSQ Meeting を開催し（**2026 年 9 月**）、企業法務部門を主対象とする。
- [LegalOn](https://legalontech.jp/11174/) - 契約レビュー AI。2026 年に Agent Builder（ベータ）を提供開始し、法務チームが定義したタスクを実行するエージェントを設定できる。AI エージェント利用者の 52% が業務の一部のみ委任しているという自社調査に基づく。
- [Kronos](https://github.com/shiyu-coder/Kronos) - 世界 45 以上の取引所データで学習した金融ローソク足（K 線）時系列向け MIT オープンソース基盤モデル（AAAI 2026）。ファインチューニング用スクリプトと [Hugging Face](https://huggingface.co/NeoQuasar) 重みを公開。![GitHub stars](https://img.shields.io/github/stars/shiyu-coder/Kronos?style=flat-square)
- [Nubank MCP サーバー（`Nubank para IAs`）](https://nu-mcp.nubank.com.br/?lang=en) - 🆕 **2026年12月（ウェイトリスト／アプリ内承認制）**。ChatGPT 等の MCP 対応クライアントから口座・カード照会や Pix 決済開始を行える Nubank 公式リモート OAuth HTTPS MCP サーバー（`https://mcp.nubank.com.br/mcp`）。ユーザー設定の 1 回・1 日上限と Nubank アプリ内でのパスワード／PIN 承認を必須とし、モバイルアプリからウェイトリスト登録が必要。
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) - 🆕 **MIT（[v0.1.21](https://github.com/HKUDS/Vibe-Trading/releases/tag/v0.1.21)、2026-12-18；41K+ stars）**。バックテスト、シャドウアカウント、API/MCP 連携、Web チャットワークスペースを備えた HKUDS 製オープンソース個人トレード＆クオンツ調査エージェント（研究ツールであり投資助言ではない）。 ![GitHub stars](https://img.shields.io/github/stars/HKUDS/Vibe-Trading?style=flat-square)
- [Claude Personal Finance（ベータ）](https://claude.com/changelog/personal-finance-privacy-mode) - 🆕 **ベータ 2026-11-05；プライバシーモード 2026-12-18**。米国 Claude Pro・Max・Ultra 向けの商用消費者ベータ機能（[公開履歴](https://claude.com/changelog/personal-finance-beta)）。銀行・カード口座を読み取り専用で連携でき（資金移動・運用不可、銀行パスワードは Claude 非参照）、12/18 追加のプライバシーモードにより Web・デスクトップ・Android 13+・最新 iPhone アプリで残高を非表示化可能（チャット履歴は非表示対象外）。

## 📊 エージェント評価とオブザーバビリティ

- [microsoft/tui-test](https://github.com/microsoft/tui-test) - 🆕 **MIT（[ドキュメント](https://tui-test.dev/docs/)、ナイトリープレビュー `0.1.3-nightly.26`；安定版 GA タグ未確定）**。実シェルセッションとフルスクリーン端末アプリの操作・検査・テスト・録画を行い、構造化端末状態を AI エージェントへ公開する Microsoft 公式ツールキット。 ![GitHub stars](https://img.shields.io/github/stars/microsoft/tui-test?style=flat-square)
- [Pydantic Logfire](https://github.com/pydantic/logfire) - 🆕 **MIT SDK（[v6.3.0](https://github.com/pydantic/logfire/releases/tag/v6.3.0)、2026-12-19；4.6K+ stars）＋商用ホスト型 SaaS**。本番 LLM／エージェントおよびバックエンド向け OpenTelemetry ベース可観測性プラットフォーム。リモート MCP サーバーを提供（[MCP ドキュメント](https://pydantic.dev/docs/logfire/guides/mcp-server/)；旧 stdio リポジトリ `pydantic/logfire-mcp` はアーカイブ済み）。**2026年12月16日**にブラウザ RUM と Core Web Vitals をバックエンド／エージェントトレースへ統合する [Frontend Observability](https://pydantic.dev/articles/frontend-observability-launch) を全プランで GA 公開（Session Replay・Source Maps・CSP 監視は早期アクセス）。 ![GitHub stars](https://img.shields.io/github/stars/pydantic/logfire?style=flat-square)
- [Jaeger AI Assistant＆組込み MCP サーバー](https://www.jaegertracing.io/docs/2.23/ai/) - 🆕 **Apache-2.0（[v2.23.0](https://github.com/jaegertracing/jaeger/releases/tag/v2.23.0)、2026-11-05；CNCF 卒業プロジェクト、23.5K+ stars）**。オプトインのネイティブテレメトリ MCP サーバー（`/api/ai/mcp/`）によりコーディングエージェント／IDE へ段階開示のトレース・トポロジ・クリティカルパス解析を提供し、ACP/AG-UI チャット（`/api/ai/chat`）と独自 Markdown 障害対応 Skills も搭載。 ![GitHub stars](https://img.shields.io/github/stars/jaegertracing/jaeger?style=flat-square)
- [Alibaba LoongSuite Pilot](https://github.com/alibaba/loongsuite-pilot) - 🆕 🇨🇳 **Apache-2.0（[v1.25.0](https://github.com/alibaba/loongsuite-pilot/releases/tag/v1.25.0)、2026-12-22；294★）**。Claude Code 等 AI コーディングエージェント向けのローカルファースト OpenTelemetry テレメトリ収集ツール。リポジトリ単位の収集範囲・除外制御に対応。 ![GitHub stars](https://img.shields.io/github/stars/alibaba/loongsuite-pilot?style=flat-square)
- [atel](https://github.com/grahamhelton/atel) - 🆕 ⚠️ **未検証**（2026-12-12 作成、単独作者）。Pi・omp・Codex のイベントをプロジェクトローカルの `.atel/events.sqlite` へ記録する MIT テレメトリツール（記録は未マスキングのためプロンプト・ソース・認証情報を含み得る）。 ![GitHub stars](https://img.shields.io/github/stars/grahamhelton/atel?style=flat-square)
- [Grafana Gavel-1（Gavel-1 Flash・Gavel-1 Nano）](https://huggingface.co/grafanalabs/gavel-1-flash) - 🆕 **2026年12月10日**。テキストを生成せず `fail`/`partial`/`pass` 確率を返してエージェントセッションを一括採点する Apache-2.0 公開重み判定モデル（**5B Flash**・**[2B Nano](https://huggingface.co/grafanalabs/gavel-1-nano)**）；より大規模なホスト版 `Gavel-1` は Grafana Cloud Agent Observability でプライベートプレビュー。
- [NVIDIA NeMo User Sim](https://github.com/NVIDIA-NeMo/UserSim) - 🆕 **NeurIPS 2026**。国勢調査に基づく統計的代表性を持つ人間ユーザー集団（11 ロケール 800 万超ペルソナ・3,397 ツール・12 評価スコアラー）を再現し、マルチターンエージェント評価・失敗分析・RL/SFT 軌跡生成を行う NVIDIA-NeMo 公式 Apache-2.0 フレームワーク。 ![GitHub stars](https://img.shields.io/github/stars/NVIDIA-NeMo/UserSim?style=flat-square)
- [Datadog Online Experiments（Agent Observability）](https://www.datadoghq.com/blog/online-experiments-agent-observability/) - 🆕 **2026年11月4日（GA）**。Datadog Agent Observability 内で実本番トラフィックに対するプロンプト・モデル・ツール・検索の A/B テストとトレース単位の品質・遅延・コスト診断を実施。
- [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-cloudwatch-omni-ai/) - 🆕 **2026年9月23日（GA）**。OpenTelemetry（OTLP）を基盤とし、LangGraph・CrewAI・OpenAI Agents SDK・Strands などのマルチエージェント稼働を監視・トレース・評価する AWS の AI ファースト可観測性サービス。
- [AgentBench](https://github.com/THUDM/AgentBench) - LLM をエージェントとして評価する多次元ベンチマーク。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTHUDM%2FAgentBench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PerspectiveGap](https://github.com/WhymustIhaveaname/PerspectiveGap) - 🆕 **2026（arXiv 2606.08878）**。**マルチエージェント編成プロンプト作成**の最初のベンチマーク —— 10 種類の通信トポロジー（チェーン・スター・ツリー・メッシュなど）にわたる 110 シナリオ。主要知見：33 モデル平均の合格率は 17.2%；GPT-5.5 が 62.0% でトップ。MIT ライセンスのベンチマークデータ+評価スクリプト；OpenCompass と Inspect Evals（2026年6月、ロールフラグメント割当+自由形式プロンプト作成タスク）にマージ済み。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FWhymustIhaveaname%2FPerspectiveGap&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench) - 🆕 ブラウザ / Computer-Use エージェント向けのライブ Web ベンチマーク —— **15 カテゴリ・144 の実プラットフォームにまたがる 153 の日常オンラインタスク**（購買、予約、求人応募など）を、オフラインのサンドボックスではなく*本番*サイト上で実行する。インターセプト層が最終的な送信リクエストを捕捉してブロックするため現実世界に副作用は生じず、その後 2 段階の採点（HTTP インターセプト → LLM judge）で、エージェントが正しい内容を送信したかを検証する。主要な結果：フロンティアモデルでもごく一部しか完了できず、Claude Sonnet 4.6 は 33.3%。[論文](https://arxiv.org/abs/2604.08523) · [リーダーボード](https://claw-bench.com) ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTIGER-AI-Lab%2FClawBench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith](https://www.langchain.com/langsmith) - LangChain 公式のデバッグ / 評価 / モニタリングプラットフォーム。ホスト型商用 **LangSmith Managed Agents**（LangSmith Cloud・BYOC・セルフホスト v0.18+ 向け **ベータ**、[2026年12月9日](https://www.langchain.com/blog/langsmith-managed-agents)公開、12月19日に[永続エージェントの Watch モード＆サブエージェント設計パターン](https://www.langchain.com/blog/patterns-for-building-persistent-agents)を公開；[Watch モード文書](https://docs.langchain.com/langsmith/python/managed-agents-watch-mode)；オープンソース MIT の Deep Agents とは別製品）を含む。
- [Helicone](https://github.com/Helicone/helicone) - オープンソース LLM オブザーバビリティ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHelicone%2Fhelicone&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Braintrust](https://www.braintrust.dev/) - LLM 評価 + 最適化プラットフォーム。
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) - オープンソース LLM オブザーバビリティ + 評価。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FArize-ai%2Fphoenix&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Langfuse](https://github.com/langfuse/langfuse) - セルフホスト可能な LLM 可観測性・評価・プロンプト管理基盤。OSS 安定版 [v4.104.0](https://github.com/langfuse/langfuse/releases/tag/v4.104.0)（2026-12-23；MIT コア、AI Gateway 向け OpenCode MCP 設定・モデル検出およびコード評価器のセッションテストを追加）。**2026年12月14日**：[ClickHouse が評価額 250 億ドルで 5 億ドルのシリーズ E 調達](https://clickhouse.com/blog/clickhouse-raises-500-million-series-e)を発表し、Langfuse とエージェント AI 基盤への投資を明記。**2026年12月21日**：ホスト型 AI Gateway に [**MCP Gateway**](https://langfuse.com/changelog/2026-12-21-ai-gateway-mcp-gateway)（[ドキュメント](https://langfuse.com/docs/gateway/features/mcp-gateway)）を追加し、上流 API/OAuth 認証情報注入、list/call 権限制御付き仮想 MCP サーバー、`tools/call`・`prompts/get`・`resources/read` トレースに対応。
- [OpenLLMetry](https://github.com/traceloop/openllmetry) - OpenTelemetry に基づくオープンソースの LLM オブザーバビリティ。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Ftraceloop%2Fopenllmetry&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Weights & Biases Weave](https://github.com/wandb/weave) - AI アプリの開発・評価・監視ツールキット。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fwandb%2Fweave&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) - 実世界のソフトウェア工学課題で LLM を評価するベンチマーク。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FSWE-bench%2FSWE-bench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Terminal-Bench](https://www.tbench.ai/) - ターミナル系コーディングエージェント評価のためのベンチマーク。Harbor Framework がメンテナンス。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fharbor-framework%2Fterminal-bench&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Harbor](https://github.com/harbor-framework/harbor) - 🆕 エージェントと LLM を大規模に評価・最適化するフレームワーク — Terminal-Bench 2.x やカスタムベンチマークを数千のクラウドサンドボックスで実行し、RL ロールアウトを生成；Stanford × Laude Institute のコラボレーション。Apache-2.0。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fharbor-framework%2Fharbor&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Arena (旧 LMArena / LMSYS Chatbot Arena)](https://arena.ai/) - 人間の選好投票によるクラウドソース型 AI ベンチマーク；リーダーボードは現在 LLM・画像生成・コードモデルをカバー。LMSYS → LMArena（2025）→ Arena（2026）。
- [Patronus AI](https://www.patronus.ai/) - 💰 LLM 評価 / レッドチーム企業。現在はエージェント訓練向けのデジタルワールドモデルとシミュレーション基盤を構築するフロンティア研究ラボとして再ポジショニング（$50M シリーズ B）；研究成果に Lynx、FinanceBench、GLIDER。
- [DeepEval](https://github.com/confident-ai/deepeval) - Pytest スタイルの LLM 評価フレームワーク。組み込み 14+ メトリック。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fconfident-ai%2Fdeepeval&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Agenta](https://github.com/agenta-ai/agenta) - オールインワンオープンソース LLMOps。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagenta-ai%2Fagenta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith SDK](https://github.com/langchain-ai/langsmith-sdk) - クライアント SDK。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flangchain-ai%2Flangsmith-sdk&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AutoEvals](https://github.com/braintrustdata/autoevals) - ベストプラクティスの LLM 評価スコアラーライブラリ。Braintrust 製。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbraintrustdata%2Fautoevals&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [PromptEden](https://www.prompteden.com) - ⚠️ **Unverified**。商用 SaaS で、ChatGPT / Claude / Gemini / Perplexity / Copilot / Grok がどうブランドを説明するかをモニタリング。同一 PR が 1 日以内に 10 個の awesome リストに提出された。**可視性のための掲載**。
- [Laminar](https://github.com/lmnr-ai/lmnr) - 長時間稼働 AI エージェント専用に設計されたオープンソースのオブザーバビリティ基盤（Apache-2.0、YC S24）。OpenTelemetry ネイティブ、トランスクリプトビュー、Signals、トレース上の SQL クエリ、ブラウザエージェントのセッション再生。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flmnr-ai%2Flmnr&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LangSmith Engine](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。LangSmith の自律失敗診断レイヤー —— 本番障害を優先度付き問題にクラスタリングし、トレースとコードを横断して根本原因を特定、人間レビュー用の修正提案を生成。新発の SmithDB（Rust + DataFusion で構築されたエージェントオブザーバビリティ用 DB）と連動。
- [AgentSight](https://github.com/eunomia-bpf/AgentSight) - LLM/コーディングエージェント向けのゼロインストルメンテーション eBPF オブザーバビリティ。エージェントを変更せずに syscall レベル（プロセス、ファイル、ネットワーク）のトレースをキャプチャし、フルスタックの挙動分析を実現。MIT。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Feunomia-bpf%2FAgentSight&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Prismix](https://prismix.dev) - 77 以上の AI サービス（OpenAI、Anthropic、Cursor など）のステータスをリアルタイム監視（ステータスバッジと API 付き）。71 以上のソースから AI ニュースを集約し、80 以上のサーバーを収録する MCP サーバーディレクトリも提供。無料・登録不要。
- [Ceros (by Beyond Identity)](https://www.prnewswire.com/news-releases/ceros-launches-providing-unified-identity-observability-and-governance-for-every-ai-agent-and-workflow-302800721.html) - 🆕 **2026-06-16**。エージェント AI の信頼レイヤー — 統一されたアイデンティティ・可観測性・ガバナンス（発見 / インベントリ、ランタイムポリシー強制、監査証跡）。（同名のインタラクティブコンテンツ企業とは無関係。）
- [Zoom Agent Performance Suite](https://news.zoom.com/introducing-agent-architect-and-agent-performance-suite-for-zoom-virtual-agent/) - **2026-06**。顧客対応シナリオにおける自律エージェントの性能をテスト・検証・最適化する専用スイート。
- [AgentOps](https://github.com/AgentOps-AI/agentops) - 🆕 セッションリプレイ付きのエージェント監視・コンプライアンス・テストツールキット；MCP 接続された任意のエージェントをゼロコンフィグで可観測化する MCP サーバー；5K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAgentOps-AI%2Fagentops&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [OpenTelemetry GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai) - GenAI クライアント・エージェント・ツール呼び出し・MCP 向けの標準化されたスパン / メトリクス / イベント — 任意の OTel バックエンド（Arize、Langfuse、Helicone、Jaeger など）でベンダー中立なトレーシングを実現。コア semconv リポジトリから専用の GenAI リポジトリへ移動。
- [Tracecat](https://github.com/TracecatHQ/tracecat) - 🆕 SOC ワークフロー向けにエージェントの完全なトレースをキャプチャするオープンソースのセキュリティ自動化プラットフォーム — AI エージェントを検知・エンリッチ・対応パイプラインと統合。AGPL-3.0（エンタープライズ版の例外規定あり）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FTracecatHQ%2Ftracecat&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0) - 🆕 **v4.0.0、2026-07-29**。セルフホスト可能な LLM オブザーバビリティスタックのメジャーリリース：入力 / 出力 / メタデータ全体の全文検索、新しいフィルタ検索バー、モニターとアラート、そして最大 **165 倍高速**とする Observations API v2 / Metrics API v2 の再構築。
- [AcruxCore](https://github.com/AcruxCore/AcruxCore) - ⚠️ **未検証**（新規リポジトリ、単一メンテナー、ㆵサードパーティの採用実績なし）。セルフホストまたは SaaS 形式の LLM-ops プラットフォーム — Prompt バージョン管理、AI ゲートウェイ、トレーシング、ツールカタログ、評価実行を包括。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAcruxCore%2FAcruxCore&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AOTrust](https://github.com/GitSerge-crypto/aotrust-skills) - ⚠️ **Unverified**（単独保守、独立した採用実績とサービス保証は未確認）。成果物ハッシュと時刻の署名レシートサービス。MIT の仕様・オフライン解析器、MCP、GitHub Action を提供。署名は内容の正しさを証明しない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FGitSerge-crypto%2Faotrust-skills&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

---

## 🔬 AI 研究ツール

- [OpenAI 推論研究ジョブ向けセーフティケース義務化](https://openai.com/index/openai-safety-cases-update/) - 🆕 **2026年12月22日（[黒塗り版 IM2 RL セーフティケース PDF](https://cdn.openai.com/pdf/b3c67671-2ae4-4106-bb8d-2ede5fc5b389/im2-reinforcement-learning-safety-case.pdf)；社内ポリシー・公開モデル／API ではない）**。推論を伴う全研究ジョブの実行前に承認済みセーフティケースを必須とする Control Room 制度（未公開 Internal Model 2 / IM2 対象、最高重大度アラート 30 分以内停止基準；2026 年 9〜11 月の主力 RL／事後学習で 41 件以上の出力停止を記録；12/20 `EIM1` インシデントとは別件）。
- [Self-Managing Agent Teams（SMAT）](https://arxiv.org/abs/2612.34628) - 🆕 **2026年12月21日（論文のみ；公開コード・重みなし）**。組織管理をチーム全体が担う自己管理型マルチエージェントチームを提案する `cs.AI` プレプリント（ProgramBench・SWE-sweep・Terminal-Bench 4.1 での向上は著者報告；二次記事が挙げた `github.com/microsoft/SMAT` は検証時非公開）。
- [OpenAI『Perplexity and Intelligence』（Jakub Pachocki）](https://openai.com/index/perplexity-and-intelligence/) - 🆕 **2026年11月22日（公開研究／政策エッセイ）**。OpenAI チーフサイエンティスト Jakub Pachocki が、ラボ横断の能力進捗評価と共通開発ペース閾値の指標としてホールドアウト対数パープレキシティを提案。
- [Anthropic『AI 自己改善への速度制限パイロット』（内部 Model 8）](https://www.anthropic.com/news/piloting-a-speed-limit) - 🆕 **2026年12月21日（ポリシー＆アライメント研究パイロット；[待機期間ポリシー](https://www.anthropic.com/document/model-8-waiting-period-policy)；12/18 事前学習セーフガード記事とは別件で Claude Opus 5.6 ではない）**。12 月 3 日学習完了の内部 **Model 8** に対する 14 日間待機パイロットの報告：安全性評価を継続しつつ一時停止対象の能力研究計算比率を前世代 Model 7 の約 **12%**（95% CI 11–14%）から約 **0.3%**（95% CI 0.1–1.1%）へ抑制（数学・科学出力の学習除外は運用限界により事後解除）。
- [Universal Brain Model（Meta FAIR）](https://github.com/facebookresearch/universal-brain) - 🆕 **2026年12月9日（`v0.1.1`）**。EEG・MEG・iEEG・fMRI・fNIRS の 5 種の脳計測データ 11.3 万時間で共同事前学習された Meta FAIR 基盤モデル。`xtiny`/`tiny`/`small`/`base`（85M エンコーダ／総 130M；[HF base 重み](https://huggingface.co/facebook/universal-brain-base)）を公開済み（`large` 公開予定；NeuralBench 成績は著者報告；**コード MIT・重みは非商用 CC BY-NC 4.0**）。 ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/universal-brain?style=flat-square)
- [Harness²（`google-research/harness2`）](https://github.com/google-research/harness2) - 🆕 **Apache-2.0（30.7K+ stars；[arXiv:2610.14224](https://arxiv.org/abs/2610.14224)；研究コード、Google 公式サポート製品ではない）**。モデル重みを固定したまま OpenCode・Codex 実行器上で JobBench・LAB・WorkBuddy-Bench のエージェントハーネスを再帰改善する研究基盤。README は Codex がサンドボックス無効で実行され実行器のネットワーク接続も無制限かつ公開評価基準に到達し得る点を警告。 ![GitHub stars](https://img.shields.io/github/stars/google-research/harness2?style=flat-square)
- [Weco AI AIDE / AIDE²＆`weco-cli`](https://github.com/WecoAI/aideml) - MIT の木探索 ML エンジニアリングエージェント（`WecoAI/aideml`、`v0.2.2`、MLE-bench 引用）、エージェントハーネス・プロンプト・GPU カーネル最適化向け Apache-2.0 自動研究 CLI（[WecoAI/weco-cli](https://github.com/WecoAI/weco-cli)、`v0.4.1`）、および 8 日間自律実験による再帰的自己改善論文 **AIDE²**（[arXiv:2609.26457](https://arxiv.org/abs/2609.26457)、著者報告）。 ![GitHub stars](https://img.shields.io/github/stars/WecoAI/aideml?style=flat-square)
- [PaperDraw](https://github.com/xzx34/PaperDraw) - 🆕 🇨🇳 ⚠️ **未検証**（2026-12-16 作成の 1 日経過リポジトリ、正式リリース・論文未公開；**Apache-2.0**）。Claude Code や Codex 等のコーディングエージェントが操作するマルチモデル LaTeX 論文図表作成ハーネス。複数候補を並列生成し人間が選定・洗練・校正して論文へ組み込む。 ![GitHub stars](https://img.shields.io/github/stars/xzx34/PaperDraw?style=flat-square)
- [Anthropic Rattle](https://github.com/anthropics/rattle) - 🆕 **2026年12月17日（Apache-2.0；研究プレビュー — 非保守・コントリビューション非受付・セキュリティ監査未実施、本番配備や非信頼コード検証に使用不可）**。LLM 生成コードの終端形式検証に向けた Rust 風依存型システム言語（`rattle/`）、`AnTT` 証明支援器、および x86-64/Linux 形式モデル。 ![GitHub stars](https://img.shields.io/github/stars/anthropics/rattle?style=flat-square)
- [OpenAI『Staying in the loop：エージェント介在型 AI 研究における人間の監督測定』](https://openai.com/index/human-oversight-of-ai-research/) - 🆕 **2026年12月18日（実証研究）**。社内 Codex の研究設計判断が 2026 年 4 月から 11 月に 16 倍増（トラフィックは 8 倍）と報告。研究者 94 名への 540 問調査では 43% で判断内容に不確実性を示し、最重要判断の正答率は 51%（ランダム基準 33%）。
- [Anthropic『マルチエージェントガバナンスの政治経済学』](https://www.anthropic.com/research/multi-agent-governance) - 🆕 **2026年12月9日（研究論文）**。社内マルチエージェント運用で古典的集合行為問題 5 種のうち 4 種を観測し、金銭的インセンティブや相互制裁よりも具体的で規範的な指示の方が有効と報告。
- [MLExpert（華東師範大学＋上海人工知能実験室）](https://huggingface.co/InternScience/MLExpert) - 🆕 🇨🇳 **2026年10月15日（[arXiv:2610.22344](https://arxiv.org/abs/2610.22344)、[GitHub](https://github.com/InternScience/MLExpert)）**。Hugging Face 上で Apache-2.0（GitHub 側にトップレベル `LICENSE` なし）の 35B MoE 自律機械学習エンジニアリングモデル。Qwen3.6-35B-A3B から階層エージェント SFT と Windowed Interaction RL（WIRL）で事後学習し、MLE-Bench Lite メダル率 72.7%（Claude Code 併用で 69.7%）を著者報告。
- [Lean4Human（The Omega Institute）](https://lean4human.org/) - 🆕 🇨🇳 ⚠️ **未検証**（12 月 17 日初期オープンソース公開；チーム報告の証明・未解決問題数は独立監査なし；[`trureturing`](https://github.com/the-omega-institute/trureturing) 台帳リポジトリは Apache-2.0 だが `lean4human` と `lean4human-agent-skills` はライセンス未記載）。数学・物理・理論計算機科学の未解決問題へ Lean 形式検証で挑む 24 時間自律 AI 研究システム。 ![GitHub stars](https://img.shields.io/github/stars/the-omega-institute/trureturing?style=flat-square)
- [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759) - 🆕 **2026年12月17日（CC BY 4.0 arXiv プレプリント）**。フロンティアモデル（Claude Sonnet 5・Gemini 3.8 Flash）において、最適化された単一エージェントが多くの場面でマルチエージェントと同等以上かつ低コスト・低遅延であることを示した実証研究。
- [acumen](https://arxiv.org/abs/2612.27552) - 🆕 **2026年12月16日（arXiv プレプリント）**。コーディングエージェント向けのパッケージ特化テキストスキル最適化手法（著者報告では Claude Fable 5.1 最適化スキルが decoupler 検証成功率を 54%→93% へ引き上げ、GPT-6 Astra 最適化は 62%）。
- [From Assistants to Coworkers](https://arxiv.org/abs/2612.27320) - 🆕 **2026年12月16日（arXiv ポジション／フレームワーク論文）**。部分指定の組織目標を遂行する企業向けエージェントについて、能力・権限・委任の 3 軸を分離整理した概念フレームワーク。
- [OpenAI `openai/math`](https://github.com/openai/math) - 🆕 **2026年12月19日更新**（[`history.md`](https://github.com/openai/math/blob/main/history.md#december-19-2026)；2026-10-06 作成；Apache-2.0）。非公開の OpenAI 内部モデルが生成した 381 ファミリー・計 756 本の数学草稿リポジトリ。12 月 19 日に `family 386`（有理数体 ℚ 上の楕円曲線に対する Birch–Swinnerton-Dyer ランク予想［主係数は一般には未決定と明記］・当該曲線と対称べきのリーマン予想・数体上アーベル多様体の Tate–Shafarevich 群有限性・正標数因子の Tate 予想に関する草稿 4 本）を追加；査読未了、部分的 Lean 形式化（[`lean/docs/386.md`](https://github.com/openai/math/blob/main/lean/docs/386.md) は ℚ 上のランク＝消滅位数のみ対象、高次対称べきは対象外）。 ![GitHub stars](https://img.shields.io/github/stars/openai/math?style=flat-square)
- [SPECTER3](https://huggingface.co/blog/allenai/specter3) - 🆕 **2026年12月8日**。Ai2 による科学論文・特許検索向けの Apache-2.0 埋め込みモデル群（`small` 270M/640 次元、[base](https://huggingface.co/allenai/specter3-base) 0.6B/1,024 次元、`large` 4B/2,560 次元、`late` 0.6B トークンベクトル；最大 32K トークン・Matryoshka 対応；[コード](https://github.com/allenai/specter3)）。Ai2 は SPECTER-Bench で平均 nDCG@10 0.828 対 SPECTER2 0.721 を報告（ベンダー評価；汎用検索ではなく学術・研究用途向け）。 ![GitHub stars](https://img.shields.io/github/stars/allenai/specter3?style=flat-square)
- [Sakana AI AutoSim](https://pub.sakana.ai/autosim/) - 🆕 **2026年12月9日**。軌跡データから読みやすい数値物理シミュレーションのソースコードを自律的に記述・実行・反復改善する Sakana AI の Apache-2.0 研究用コーディングエージェント基盤（[GitHub](https://github.com/SakanaAI/AutoSim)）。 ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/AutoSim?style=flat-square)
- [Theta (Weight Space Labs)](https://github.com/weightspacelabs/theta) - 🆕 🧪 **2026年12月8日〜9日**。50,000 件のオープンウェイトモデルで学習した MIT 公開重みのニューラルネットワーク重み空間基盤モデル（`theta-3B`・`1B`・`200M`；[Hugging Face](https://huggingface.co/weightspacelabs/theta-3B)）。研究リリースで評価はラボ自己報告。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fweightspacelabs%2Ftheta&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic —『Aligning Claude』技術レポート](https://www.anthropic.com/research/aligning-claude) - 🆕 **2026年12月21日（研究公開）**。現行のアライメント[学習介入手法](https://alignment.anthropic.com/training/interventions/)と[評価手法](https://alignment.anthropic.com/training/evaluations/)を詳述する 2 本の技術レポートと、[接種プロンプト縮小の検証](https://alignment.anthropic.com/training/removing-inoculation-prompting/)を公開。
- [MIT CSAIL — Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/) - 🆕 **2026年11月2日**。勾配降下法を用いずフロンティア LLM が生のニューラルネットワーク重みをネイティブに読解・診断・編集できることを示した MIT CSAIL 技術報告。推論か局所算術・暗記かを検証した独立後続論文（[arXiv:2611.08070](https://arxiv.org/abs/2611.08070)、11/5）と対照される（研究公開のみ）。
- [FLUNG 8B](https://huggingface.co/black-forest-labs/flung-8b) - 🆕 🧪 **2026年12月4日**。Black Forest Labs 初のフロー／拡散言語モデル（CC-BY-NC-4.0）。単一トークンの自己回帰ではなく 128 トークン単位で並列にテキストを生成・精錬。
- [CellGemma](https://deepmind.google/models/gemma/cellgemma/) - 🆕 **2026年12月（モデルページに日付の記載なし）**。Gemma 4 E4B アーキテクチャ上の DeepMind 生物モデル。約 2 万の専用遺伝子トークンでヒト細胞の治療応答を予測；2026-12-08 時点のページには重みリポジトリと SPDX ライセンスの記載なし。
- [Hugging Face](https://huggingface.co/) - AI コミュニティのプラットフォーム——モデル、データセット、Spaces を集約する ML 研究の事実上のハブ。
- [Hugging Face Transformers](https://github.com/huggingface/transformers) - モデル定義・学習・推論ライブラリ。5.16.1 は GLM-5.3-Flash 対応を追加; [v5.16.1](https://github.com/huggingface/transformers/releases/tag/v5.16.1) (2026-08-26).
- [vLLM](https://github.com/vllm-project/vllm) - LLM 推論サーバー。[v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)（2026-12-08）は Kimi K3.1 Pro・HY4・Inkling 2 のサービング、A100/H100 での DeepSeek-V4/V4.1 実行、Python 3.14 / CUDA 13.2.1 / ROCm 10.1 イメージに対応。
- [Ollama](https://github.com/ollama/ollama) - ローカルで LLM を走らせる最も簡単な方法。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Follama%2Follama&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LM Studio](https://lmstudio.ai/) - デスクトップでローカル LLM を動かす GUI、複数プロバイダ。
- [SGLang](https://github.com/sgl-project/sglang) - Apache-2.0 モデル推論サービングフレームワーク；安定版 [v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)（2026-12-22）は 1.0.x 累計のモデル連携とクックブック（Qwen4-35B-A3B・Mistral-Large-4・Hy4/Hy4-flash・Amazon Ergo・Step-5-Preview・Ling-3.2）を収録。
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C/C++ 高性能 LLM 推論。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fggml-org%2Fllama.cpp&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MLX](https://github.com/ml-explore/mlx) - Apple Silicon 上の機械学習フレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fml-explore%2Fmlx&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Unsloth](https://github.com/unslothai/unsloth) - モデル学習、微調整、強化学習向けオープンソースツール。性能はワークロードに依存。
- [OpenRouter](https://openrouter.ai/) - 1 つの API で 70+ プロバイダーの 400+ AI モデルを一括利用。
- [Weights & Biases](https://wandb.ai/) - ML 実験追跡 + モデル管理。
- [Label Studio](https://github.com/HumanSignal/label-studio) - マルチ型データアノテーションプラットフォーム。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHumanSignal%2Flabel-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [SmithDB](https://www.langchain.com/blog/interrupt-2026-overview) - **2026 年 5 月（Interrupt 2026）**。LangChain がエージェントオブザーバビリティ専用に設計したデータベース。Rust を Apache DataFusion + Vortex 上に構築し、オブジェクトストレージをバックエンドに —— エージェントトレースの容量とアクセスパターンに合わせて設計されている。
- [Strands Evals（AWS）](https://github.com/strands-agents/evals) - 🆕 エージェントワークフロー評価のための AWS 製 Apache-2.0 オープンソースフレームワーク——Case / Experiment / Evaluator 構造、LLM-as-judge 対応；Strands Agents SDK のコンパニオンツール。安定版 [v1.14.0](https://github.com/strands-agents/evals/releases/tag/v1.14.0)（2026-12-16）は [**Harness Optimization**](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/)（`strands_evals.optimization`）を搭載し、テストケースに基づきシステムプロンプト・ツール説明／スキル・思考量・コンテキスト設定をホールドアウト信頼区間付きで自動最適化。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstrands-agents%2Fevals&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [DSPy](https://github.com/stanfordnlp/dspy) - プロンプトではなくプログラミングして言語モデルを使うフレームワーク。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fstanfordnlp%2Fdspy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Elicit](https://elicit.com/) - 🆕 文献レビューとシステマティックレビュー向けの AI 研究アシスタント。非常に大規模な学術論文コーパスを対象とする。**2026-07-15**：公開の [API と MCP サーバ](https://elicit.com/blog/elicit-api) を提供し、エージェントやワークフローから検索・レビュー機能を直接呼べるようにした。**2026-07-17**：論文検索の評価を公開し、BioASQ で他の 5 つの検索システムを上回ったと報告（ベンダー自身による評価）。
- [IdeaHunter](https://ideahunter.today) - ソロ創業者向け AI リサーチツール——公開シグナル、ユーザーの課題、市場エビデンス、MVP スコープ、収益化パスから需要の裏付けがあるアプリ / マイクロ SaaS アイデアを発掘。Freemium。

---

## 📚 学習リソース

### 論文

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) - ReAct パターンを定義した重要な論文。
- [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) - LLM が外部ツールの使い方を自主的に学ぶ。
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) - LLM を使った信じられる人間らしい行動エージェント。
- [LLM-based Autonomous Agents Survey](https://arxiv.org/abs/2308.11432) - LLM ベースの自律エージェントの包括的サーベイ。
- [The Rise and Potential of LLM Based Agents](https://arxiv.org/abs/2309.07864) - LLM エージェントの台頭と可能性。
- [Agent Hospital](https://arxiv.org/abs/2405.02957) - 進化可能な医療エージェントを擁する仮想病院のシミュレータ。
- [ComBodied Agents: a New Paradigm of Human-Centric Agentic AI](https://arxiv.org/abs/2608.10915) - 🆕 **2026年8月11日**。マルチモーダル知覚・縦断的メモリ・人間の状態軌跡を追跡するパーソナル世界モデルを組み合わせた、人間中心のエージェントパラダイム。2026 年 8 月 12 日の Hugging Face デイリーペーパー首位。
- [Co-Evolution in Agentic Systems: Toward Self-Directed Evolution Beyond Human Design](https://arxiv.org/abs/2608.10299) - 🆕 **2026年8月10日**。エージェント間 / エージェントと環境の共進化と、エージェントシステムにおける自己主導的な進化メカニズムのサーベイ。
- [Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models](https://arxiv.org/abs/2512.13607) - 🆕 **[NeurIPS 2026 最優秀論文賞](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)（2026年12月8日）**。汎用推論モデル向けカスケード強化学習を提案した NVIDIA 論文。Hugging Face で重みを公開。
- [Scaling Git at OpenAI (Pando)](https://openai.com/index/scaling-git-at-openai/) - 🆕 **2026年11月2日**。並列 Codex コーディングエージェント向けに 1 日約 1 PB の Git データを捌き、中央値プッシュ遅延を約 80% 削減した OpenAI 社内 Git 互換バックエンドの設計解説（非公開、上流 Git へパッチ還元）。
- [Workspace Models：顕著性教師あり学習による軽量ロボットメモリ](https://arxiv.org/abs/2609.20820) - 🆕 **2026年9月17日（CoRL 2026；MIT CSAIL & CMU）**。学習時の VLM 顕著性を軽量な潜在「ワークスペーストークン」へ蒸留し、ロボット操作向けの低遅延長期メモリを実現する研究論文（公開コードリポジトリ未掲載）。
- [事前学習データがミスアライメントに果たす大きな役割](https://alignment.anthropic.com/2026/pretraining-misalignment/) - 🆕 **2026年12月9日（Anthropic Alignment Science）**。事前学習トークンの一部フィルタリングが同等の能力を維持しつつ研究モデルの自発的ミスアライメントを低減し（事後学習後も一部持続）、一方で破壊的行為や報酬ハッキングなど高リスク評価では一貫した変化を示さなかったとする研究ノート。
- [Unhobbling Agent Harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) - 🆕 **2026年12月8日（Anthropic プレイブック、Lance Martin）**。ツール呼び出しごとのレビュー、検証儀式、強制的なサブエージェント委任、過小なトークン予算など、最先端モデルでは精度を上げずコストのみ膨らませる旧来ハーネスのアンチパターンを解説し、`claude-api` スキル内の `harness-audit`・`prompt-audit` を紹介。
- [再帰的自己改善と AI 進歩のペース（Anthropic ワーキングペーパー No. 2026-04）](https://www.anthropic.com/research/working-papers/2026-04) - 🆕 **2026年12月10日（The Anthropic Institute；著者個人の見解）**。再帰的自己改善（RSI）の経済モデルを用いて近年の AECI 能力加速と 2028 年までの軌道を分析。解説記事は [AI 能力加速の理解](https://www.anthropic.com/research/acceleration-in-ai-capabilities)。
- [The Anthropic Institute —『50 万人が AI に望むこと』（`Your thoughts on AI`）](https://institute.anthropic.com/your-thoughts-on-ai/analysis/) - 🆕 **2026年12月10日**。180 か国・490,074 件の Anthropic Interviewer 対話を分析した社会影響研究報告と公開データセット（参加者の同意を得た 187,098 件の対話記録をダウンロード公開）。
- [The Anthropic Institute —『Anthropic におけるエージェント大規模運用の実証』](https://www.anthropic.com/institute/scaling-agents) - 🆕 **2026年12月15日**。Anthropic 社内 8 か月間のエージェント運用に関する実証研究：2026 年 10 月時点で主要社内基盤では従業員約 5,300 名に対し約 43,000 のエージェントが常時稼働し約 75% が 10 体以上のチームで協働。3 月から 10 月にかけて人手 1 週間超相当の長期タスク比率は 4%→約 70%、明確な仕様のないオープンエンド業務は 5%→41% へ拡大し、AI R&D と科学研究への示唆を分析。
- [Google・Google DeepMind・MIT FutureTech『AI in Science: Early Insights』](https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026/) - 🆕 **2026年12月15〜16日**。匿名化された 100 万件超の科学 AI 対話、185,000 件の Google Antigravity 科学ワークフロー、22,000 超の特化 AI モデル／ツール、1,600 名超の研究者調査を分析した共同実証レポート（[PDF](https://ai.google/static/documents/AIinScience2.0.pdf)）；続く **12 月 16 日** の [Gemini 4 科学事例記事](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/)＆[Antigravity シミュレーション高速化記事](https://antigravity.google/blog/accelerating-simulation-engines-with-gemini/)では量子計算・xTB 最適化（PR #1466）・800 種超の酵素設計実証・AlphaFold 3 TM-score 0.66→0.84 を報告（ベンダー報告）。
- [Google『AI & Economy ATLAS 2.0』](https://blog.google/innovation-and-ai/technology/ai/ai-economy-atlas-december-2026/) - 🆕 **2026年12月15日**。151 か国・6,000 万件の匿名化 AI 対話を分析し、仕事・家庭・地域経済における AI 活用の実態をまとめた実証レポート。
- [デジタル庁 —『AI駆動開発実践ガイドブック』（DS-930）](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79) - 🆕 🇯🇵 **2026年12月17日（初版・DS-930）**。政府情報システムおよび民間開発者向けのデジタル社会推進標準ガイドライン。安全第一など 4 原則、データ分類・調達規定、AI コーディングエージェント向け権限・サンドボックステンプレート、22 件のプロンプト例、5 種のチェックリストを収録。
- [OpenAI —『AI use is accelerating. So is the gap between companies.』](https://openai.com/index/enterprise-ai-in-2027/) - 🆕 **2026年12月15日**。2026 年に一般企業の AI 利用が 2 倍超に伸びる一方、中央値企業と上位 10% フロンティア企業の格差が 5 月の 4.9 倍から 11 月に 8.1 倍へ拡大し、Web／ソフト操作エージェントの定常利用が 7 倍に達したとする企業向け実証レポート。
- [Uber Engineering —『AutoClean：エージェントによる技術的負債コード削除』](https://www.uber.com/us/en/blog/ai-code-cleanup/) - 🆕 **2026年10月20日（本番アーキテクチャ事例）**。LLM エージェントと Apache-2.0 オープンソース AST 書換えエンジン `PolyglotPiranha`（MCP 経由）および `CodeCourt` マルチエージェント検証・人手レビューを組み合わせた技術解説（古いフィーチャーフラグ 1.6 万超・100 万 LOC 超の削除は同社報告）。
- [Uber Engineering —『Designing MCP Gateway：Uber の MCP 管理基盤』](https://www.uber.com/us/en/blog/designing-mcp-gateway/) - **2026年10月1日（本番アーキテクチャ事例）**。制御プレーン（MCP Registry）とデータプレーン（Proxy Gateway）を分離し、HTTP/gRPC/TChannel バックエンド抽象化・一貫したセキュリティ／可観測性・ツール検出を大規模運用する集中型 MCP ゲートウェイ設計解説。
- [PayPal Cosmos.AI —『PayPal エンタープライズ MCP ゲートウェイ構築の知見』](https://developer.paypal.com/community/blog/PayPal_MCP_Gateway/) - 🆕 **2026年10月8日（本番アーキテクチャ事例）**。統合 SSO、呼び出し元 ID を保持したポリシー適用、ツールカタログ設計を解説（稼働 MCP サーバー約 200・3,318 ツール・月間 360 万超コールは同社報告）。

### コースとチュートリアル

- [Google Cloud — Professional Agentic Architect 認定](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect/) - 🆕 **2026年11月11日（Google Cloud 公式資格）**。Vertex AI Agent Builder・ADK・Gemini Enterprise 上で本番マルチエージェントシステムを設計・評価・保護・運用するアーキテクト向けの選択問題＋ハンズオンラボ混合認定試験（有効期間 1 年）。
- [Datawhale — How-Agentic（ゼロから設計する AI エージェント）](https://github.com/datawhalechina/how-agentic) - 🆕 🇨🇳 **CC BY-NC-SA 4.0（非商用・非 OSI オープンソース；1.8K+ stars）**。2026 年の AI エージェント基礎、コンテキスト設計、環境インタラクションをコード演習付きで体系化した中国語／バイリンガル学習ハンドブック（[オンライン閲覧](https://datawhalechina.github.io/how-agentic/zh/)）。 ![GitHub stars](https://img.shields.io/github/stars/datawhalechina/how-agentic?style=flat-square)
- [DeepLearning.AI — AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) - LangGraph を用いてエージェントを構築する短期コース。
- [DeepLearning.AI — Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/) - マルチエージェント・システムを構築するコース。
- [DeepLearning.AI — A2A Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) - Google の Agent-to-Agent プロトコルを学べる無料コース。
- [LangChain Academy](https://academy.langchain.com/) - LangGraph を含む LangChain 公式コース。
- [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) - 主要フレームワーク / プロトコルをカバーする AI ショートコース。
- [Hugging Face — Building AI Agents](https://huggingface.co/learn/agents-course/) - オープンソースツールで AI エージェントを構築するオープンコース。
- [LLM Agents MOOC (Berkeley)](https://llmagents-learning.org/) - UC Berkeley の LLM エージェントコース（ルートサイトは最新回にリダイレクト）。
- [Microsoft Agent Framework Docs](https://learn.microsoft.com/en-us/agent-framework/) - Microsoft 統合エージェントフレームワークの公式ドキュメント。
- [Hugging Face Agents Course](https://github.com/huggingface/agents-course) - smolagents / LangGraph / Llama-Index でプロダクションエージェントを構築する 5 ユニットの無料コース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fhuggingface%2Fagents-course&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic Cookbook](https://github.com/anthropics/claude-cookbooks) - ツール使用、Computer Use、エージェントパターン、プロンプトエンジニアリング、Claude Code レシピの公式ノートブックス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanthropics%2Fclaude-cookbooks&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Google Gemini Cookbook](https://github.com/google-gemini/cookbook) - grounding、関数呼び出し、マルチモーダル、ライブ音声をカバーする Gemini API 公式例。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fgoogle-gemini%2Fcookbook&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LLM Course (Maxime Labonne)](https://github.com/mlabonne/llm-course) - 基礎からファインチューニングまでのエンドツーエンド LLM カリキュラム、Colab ノートブック付き。79K star。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmlabonne%2Fllm-course&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Anthropic Courses](https://github.com/anthropics/courses) - 📦 アーカイブ済み；Anthropic 公式のプロンプトエンジニアリング、実世界プロンプト、評価、ツール使用のコース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fanthropics%2Fcourses&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course/unit0/1) - 古典ロボティクスと学習方策を LeRobot、実ロボットデータ、実装演習でつなぐ無料コース。

### キュレートされたリスト

- [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) - 💤 **Stale**（2025-02 以降更新なし）。E2B 製、プレ 2026 の参考資料。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fe2b-dev%2Fawesome-ai-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) - LLM ベースのエージェントリソース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fkaushikb11%2Fawesome-llm-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - MCP サーバー実装リスト。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fpunkpeye%2Fawesome-mcp-servers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-ai-agent-papers (VoltAgent)](https://github.com/VoltAgent/awesome-ai-agent-papers) - 2026 年の AI エージェント研究論文の厳選集——エージェント工学、メモリ、評価、ワークフロー、自律システムを網羅。arXiv から週次更新。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FVoltAgent%2Fawesome-ai-agent-papers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-cli-coding-agents](https://github.com/bradAGI/awesome-cli-coding-agents) - ターミナルネイティブな AI コーディングエージェント＋オーケストレーション harness の厳選ディレクトリ—— OSS ツール（Pi / OpenCode / Aider / Goose）、プラットフォームエージェント（Claude Code / Codex / Gemini CLI）、並列ランナー、自律ループ。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FbradAGI%2Fawesome-cli-coding-agents&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) - CC0-1.0 の厳選リスト。恒久無料枠のあるテキスト推論 LLM API（大半が OpenAI 互換）の API キー取得ページを網羅（PR #182 収録）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmnfst%2Fawesome-free-llm-apis&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

---

## 🇨🇳 中国 AI エコシステム

*中国本土のチームによる、または主に中国市場を対象とする重要プロジェクト。中国スタックは、独自のフレームワーク、モデル、開発者文化を持つ並行エコシステムとしてさらに独自色を強めているため掲載。*

*中国ラボの基盤モデル（Qwen / DeepSeek / GLM / Doubao / Kimi / Hunyuan / ERNIE）は [🧠 基盤モデル](#-基盤モデル-2026) の下に直接記載。*

### エージェントプラットフォームとフレームワーク

- [ModelScope（魔搭社区）](https://modelscope.cn/events/437/signup) - 🆕 🇨🇳 **2026 開発者カンファレンス（2026-12-12）**。アリババ主導の公開モデル・データセット・MCP・Skill・**Agent Hub** コミュニティ基盤。エージェントテンプレートの共有とオンライン実行を提供（同社報告：30 万超モデル／データセット、3,500 万超ユーザー、日次約 2.56 億 DL 要求、1.5 万超 MCP、8 万超 Skills、1 日 250 無料「魔粒」計算枠）。
- [MateClaw（太一）](https://gitee.com/mateos/mateclaw) - Spring AI と AgentScope-java 上に構築された Gitee GVP の Apache-2.0 Java マルチエージェント基盤（`v3.1.0`）。マルチエージェント編成・Skills・Memory・Dream・MCP・マルチチャネル連携に対応（Gitee 単一名前空間ホスト、第三者の本番採用は未検証）。
- [Nuwax Agent OS](https://github.com/nuwax-ai/nuwax) - 🆕 **Apache-2.0（[v3.3.0](https://github.com/nuwax-ai/nuwax/releases/tag/v3.3.0)、2026-12-16；GitHub 930★＋[Gitee GVP](https://gitee.com/nuwax/nuwax)）**。ワークフロー編成・プラグイン・RAG・データテーブル・MCP・Agent Computer サンドボックスを備える企業向けオープンソース AI Agent DevOps／運用基盤（Linux/macOS は `nuwax-cli`＋Docker Compose 自前展開、Windows 対応予定）。 ![GitHub stars](https://img.shields.io/github/stars/nuwax-ai/nuwax?style=flat-square)
- [MiniMax OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore) - 🆕 **MIT（[v0.28.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)、2026-12-21）**。MySQL イベントソース型セッション、隔離サンドボックス、最大 25 `multiagent` サブエージェント＆MCP ツールセット、エージェント別 `fallback_model` 自動切替＆計測トレース、M Code 委任／タスク一覧、アイドル E2B ワークスペースアーカイブ（`#1090`）、信頼済み HTTP CONNECT サンドボックス送信プロキシ（`#1091`）を備える Go 製 Managed Agents ランタイム（`mcode@0.10.0` セッションは `always_ask` 含め有効ツールを無承認実行）。 ![GitHub stars](https://img.shields.io/github/stars/MiniMax-AI/OpenAgentCore?style=flat-square)
- [Dify](https://github.com/langgenius/dify) - ビジュアルエージェントビルダー付きオープンソース LLM アプリ開発プラットフォーム。中国テックで支配的なローコードエージェントキャンバス。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LobeHub](https://github.com/lobehub/lobehub) - エージェント管理プラットフォーム（旧 Lobe Chat）— エージェントを 7×24 稼働に編成し、AI チームの採用 / スケジューリング / レポーティングを提供。トップクラスの TypeScript AI プロジェクト（80K+ stars）。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flobehub%2Flobehub&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Coze Loop](https://github.com/coze-dev/coze-loop) - 🆕 ByteDance Coze チームによるオープンソースエージェント最適化プラットフォーム。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-loop&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [AgentScope](https://github.com/agentscope-ai/agentscope) - アリババ ModelScope のマルチエージェントフレームワーク + ビジュアルデバッグ + 分散実行。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fagentscope-ai%2Fagentscope&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Bisheng](https://github.com/dataelement/bisheng) - オープンエンタープライズ LLM DevOps プラットフォーム：ワークフローエディタ、RAG、エージェントオーケストレーション、ファインチューニング、評価。Apache-2.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fdataelement%2Fbisheng&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [MetaGPT](https://github.com/FoundationAgents/MetaGPT) - LLM に SOP 役割（PM / アーキテクト / エンジニア）を割り振るマルチエージェント。現在は FoundationAgents org 配下で管理。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FFoundationAgents%2FMetaGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)

### RAG / ナレッジ

- [WeKnora](https://github.com/Tencent/WeKnora) - 生ドキュメントを検索可能な RAG・自律推論エージェント・自己保守型 Wiki へ変換する Tencent のオープンソース LLM ナレッジ基盤；MIT（サードパーティ例外あり）。 ![GitHub stars](https://img.shields.io/github/stars/Tencent/WeKnora?style=flat-square)
- [FastGPT](https://github.com/labring/FastGPT) - ナレッジベースを中心に設計された LLM プラットフォーム: データ取り込み、RAG、ビジュアルワークフロー。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flabring%2FFastGPT&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [QAnything](https://github.com/netease-youdao/QAnything) - 💤 NetEase Youdao 製の任意のローカルドキュメントを対象にした質問応答。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnetease-youdao%2FQAnything&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [RAGFlow](https://github.com/infiniflow/ragflow) - スキャン PDF、テーブル、図表に強い Apache-2.0 の深いドキュメント理解 RAG エンジン兼コンテキスト基盤；[v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0)（2026-12-07）で UI 刷新、12 モデルプロバイダー・3 検索プロバイダー追加、単独シングルプロセスモードを導入。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Finfiniflow%2Fragflow&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [LightRAG](https://github.com/HKUDS/LightRAG) - 香港大学 HKUDS の軽量グラフ RAG エンジン。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FHKUDS%2FLightRAG&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [qOntology](https://gitee.com/qiantongtech/qOntology) - 🆕 🇨🇳 **`v1.1.6`（2026-12-10）**。Gitee で公開されているエンタープライズ向けオントロジー工学・ナレッジグラフ基盤（Java / Spring Boot 3 / Vue 3；[v1.1.6 リリース](https://gitee.com/qiantongtech/qOntology/releases/tag/v1.1.6)で用途別チャット／埋込モデル設定と Markdown プロンプトテンプレートを追加）。セマンティック統治・抽出・Cypher Q&A に対応；**商用・ブランド表示条件付きの修正版 Apache-2.0**（ロゴ・著作権表示の保持必須、ホワイトラベル化には商用ライセンスが必要）。

### パーソナルと生産性

- [Doubao Work（豆包工作）](https://www.doubao.com/work) - 🆕 Feishu/Lark と深く統合された ByteDance の商用生産性エージェント＆デスクトップクライアント（2026-08-25 公開、[ByteDance Newsroom](https://www.bytedance.com/newsroom/introducing-doubao-work?locale=zh)；12/3 に企業向け「AI 同僚」GA；12/16 Force 大会で社内システム・規則を接続する企業カスタムワークベンチを公開し会議内全二重リアルタイム音声を試験披露、CEO が公開 4 か月で DAU 1,200 万超・Feishu との企業 ARR 合計 65 億元超・AI 同僚導入 2,000 社超と開示——FORCE ベンダー開示値）。
- [Qwen Work（千問弁公）](https://www.aliyun.com/product/qwenwork) - デスクトップ・Web・DingTalk を横断する Alibaba の商用自然言語 AI エージェントオフィス基盤（デスクトップ `v2.7.0`、2026-12-16 [リリースノート](https://docs.qwenwork.cn/release-notes/desktop.md)、実行中の画像・ファイル追送、ローカル／クラウド統合トリガー、一括管理を追加）に加え、**2026-12-14** にアプリ＆エコシステム開放基盤（[`open.qwenwork.cn`](https://open.qwenwork.cn/)）を公開し Skills・Connectors・Expert Kits・Apps・Agent SDK を提供（PC 遠隔操作・DingTalk 連携対応、個人プラン ¥28/¥98/¥198/月；一般向け Qwen App とは別製品）。
- [GuaDa AI (GuaDa_Studio)](https://gitee.com/zhendongdong/guada_ai) - Gitee ホストのローカルファースト MIT AI ワークステーション（[`v1.0.17`](https://gitee.com/zhendongdong/guada_ai/releases/tag/v1.0.17)、2026-12-18）。ReAct エージェント・RAG ナレッジベース・長期記憶・定期タスク・MCP + Skills・デスクトップ/Web/QQ/WeCom/Feishu/Discord/WeChat 連携を統合。
- [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) - AI ワークスペースエージェント付きオープンソース Notion 代替。AGPL-3.0。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FAppFlowy-IO%2FAppFlowy&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Manus AI](https://manus.im/) - Butterfly Effect（中国発、シンガポールに移転）による汎用自律エージェント。Meta は 2025-12-30 に約 $2B での買収を発表したが、**[中国の発展改革委員会（NDRC）が 2026-04-27 にこの買収を禁止](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)**。✅ **2026年8月11日に決着**：北京の命令に従って Meta が買収を解消する中、Manus は[独立企業として運営を再開すると発表](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)；ユーザーデータの削除プロセスも開始された。
- [TRAE 轻量版（旧 Coze / 扣子）](https://lite.trae.cn/) - ByteDance の中国本土向けノーコードエージェントビルダー。**2026-12-11** に Coze（扣子）から改称・ドメイン移行（`coze.cn` → `lite.trae.cn`、`code.coze.cn` → `code-lite.trae.cn`、旧 URL 自動転送は **2027-01-07** 終了；[告知](https://docs.coze.cn/coze-brand-upgrade-for-team)）。Enterprise Standard/Flagship は **2026-11-30** に新規受付停止（現行プラン販売・更新は **2027-12-31** 終了、旧 Volcengine プランは **2026-12-31** 終了；[法人向け告知](https://docs.coze.cn/enterprise-plan-discontinuation-notice)）。国際版 `coze.com` および Apache-2.0 の `Coze Studio` とは別製品。
- [CowAgent（旧 chatgpt-on-wechat）](https://github.com/zhayujie/CowAgent) - MIT オープンソースのパーソナル AI エージェント兼ハーネス（[ドキュメント](https://docs.cowagent.ai/)、[v2.3.1](https://github.com/zhayujie/CowAgent/releases/tag/2.3.1)、2026-12-16：再起動永続の承認付きバックグラウンドタスク、PC・スマホ自動化、データ版履歴／クロスデバイス同期、外部エージェントを追加）。能動計画、MCP・スキル、マルチエージェントチーム、3 層メモリ、Markdown Wiki ナレッジベース、WeChat・Feishu・DingTalk・WeCom・QQ・Telegram・Slack・Discord 連携を備える（`chatgpt-on-wechat` より改称）。![GitHub stars](https://img.shields.io/github/stars/zhayujie/CowAgent?style=flat-square)
- [Qwen App (千问)](https://www.qwen.ai/) - アリババの大衆向けコンシューマーエージェント（通義千問からリブランド）。淘宝 / DingTalk / Quark に統合。
- [Doubao Agents](https://www.doubao.com/) - ByteDance の Doubao モデルファミリーをその上に携載したフラッグシップコンシューマーアシスタント。
- [Resume Roaster](https://resume.roastlabai.com/) - ATS キーワードギャップ分析付きの AI 履歴書診断ツール。履歴書と求人情報をアップロードすると、応募前に何を改善すべきか具体的な AI フィードバックが得られる。競争の激しい求人市場で優位に立ちたい求職者向け。

### 開発者ツール

- [bili-cli（`bili-agent`）](https://github.com/kukemc/bili-cli) - AI エージェント向けに JSON 出力・80 超コマンド・17 ツール MCP サーバー・18 種エージェント向け自動スキル導入を提供する非公式 MIT Bilibili CLI（[PyPI `v1.4.0`](https://pypi.org/project/bili-agent/)；利用者自身のアカウントで動作し、複数アカウント制御や CAPTCHA 回避は明示的に非対応）。 ![GitHub stars](https://img.shields.io/github/stars/kukemc/bili-cli?style=flat-square)
- [Trae](https://www.trae.ai/) - ByteDance の商用 AI IDE・フルスタック開発プラットフォーム（[trae.cn](https://www.trae.cn/)）；**2026年12月14日**にデスクトップ＆Web 統合の **Agent モード / Agent Team** を全ユーザーへ公開し、単一ウィンドウでの複数プロジェクト・役割別エージェント・Agent Flow 自動化と IDE モード切替を実現。
- [CoderPlan](https://coderplan.ai/) - 中国開発者向け統合 LLM API ゲートウェイ（Claude / OpenAI / Gemini、Claude Code 一行設定対応）、従量課金制・Alipay & WeChat Pay 対応。
- [Cherry Studio](https://github.com/CherryHQ/cherry-studio) - 中国開発者サークルで最もインストールされているオープンソースデスクトップ LLM クライアント —— マルチプロバイダ会話 + ナレッジベース。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FCherryHQ%2Fcherry-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) - **2026 年 6 月 6 日（CLI `2.10.1`＆Desktop `1.7.1`、2026-12-15）**。CLI・Desktop・VS Code に対応する Moonshot AI の MIT コーディングエージェント —— 隔離コンテキスト子エージェント、スクリプト一括投入の実験的 Tower マルチエージェント、MCP・Skills・Plugins・Hooks・ACP を備える（**2026-12-21**：旧 Andante および Plus 以上プラン向けに `k3.2-flash` を追加、[What's New](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)；Kimi Code Plan の `k3`/`k3-256k` は予定時刻 2026-12-18 20:00 UTC+8 経過後も 2026-12-18 夜 UTC 時点で公式文書が「まもなく終了」表記のまま）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FMoonshotAI%2Fkimi-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Qwen Code](https://github.com/QwenLM/qwen-code) - アリババ Qwen チームの Apache-2.0 ターミナルコーディングエージェント — エージェントチーム、自動メモリ、IDE 統合、マルチプロバイダ（OpenAI / Anthropic / Gemini / Qwen）；安定版 [v0.31.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.0)（2026-12-22、CLI 0.31.0 同梱 [`sdk-typescript-v0.1.60`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.60)）は `qwen serve --managed` の任意 MySQL 8+ 対応（H2 が既定継続）、Aone・Microsoft Teams マネージドチャネルプラグイン、64 ワーカー上限を撤廃する仮想スレッドブローカー、全文セッション検索、SSE アイドル監視、AUTO モードでのワークスペース外読取確認強化を追加（`v0.30.9` を継承；**`v0.30.8` はスキップ推奨**、[既知不具合](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.8)：Managed JAR 欠落 `#21542`・ローカル DB リセット要 `#21543`）。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FQwenLM%2Fqwen-code&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Coze Studio](https://github.com/coze-dev/coze-studio) - ByteDance Coze.com のオープンソース対応版——オールインワン・ビジュアルエージェントビルダー、デバッグ＆デプロイツール付き。Apache-2.0、20K+ stars。![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcoze-dev%2Fcoze-studio&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - 中国科学院の科学推論エージェントシステム。50+ 中科院研究所、100+ 研究シナリオ、付属 2,000+ 研究ツール。

### 2026 年注目モデル（中国ラボ）

- [SenseNova 6.9 Flash（商湯日日新）](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902) - 🆕 🇨🇳 **2026年12月14日（商用ホスト API）**。3D シーン構築と Code2Video 向け理解・生成統合 Flash モデル（100 万トークン入力 ¥1 / 出力 ¥4 / キャッシュ ¥0.1）、MTT S5000・MLU590・MetaX C500 最適化（公開重みなし）。
- [SenseNova Loop-9B（商湯日日新 Loop-9B）](https://huggingface.co/sensenova/SenseNova-Loop-9B) - 🆕 🇨🇳 **2026年11月17日（Apache-2.0 公開重み）**。SenseTime の約 9B ループ型マルチモーダルデコーダ（推論等価 約 14.6B、512K コンテキスト、公式 AWQ 4-bit 約 4.9 GB；[発表](https://sensetime.com/en/news/sensenova-loop-9b-release-20261118-1435)）。
- [Ling-3.2-flash](https://huggingface.co/inclusionAI/Ling-3.2-flash) - 🆕 🇨🇳 **2026年12月8日（重み公開）**。Ant Group の MIT ネイティブ・マルチモーダル MoE（総 560B / 稼働 25B、1M コンテキスト、テキスト・画像・動画入力）。FP8 重み（54 シャード約 575 GB、8×141 GB 級 GPU 目安）を Hugging Face と ModelScope で公開し、DeepSWE・OmniDocBench 1.5 の改善はモデルカード記載値。
- [Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air) - 🆕 🇨🇳 **2026年11月23日 / 12月7日（MIT 公開重み）**。Ant Digital のネイティブ・マルチモーダルハイブリッド線形 MoE（**総 124B / 稼働 5.5B**；FP8+BF16 safetensors 約 127.9B；テキスト・画像・動画入力、SGLang 256K 構成）。ワークフロー自動化・コード修復・専門文書推論向け（自社報告 AutomationBench-AA 61%、AA Intelligence Index v5.0.1 23 点）。
- [Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) - 🆕 🇨🇳 **2026年12月8日（重み公開）**。Nanbeige LLM Lab の Apache-2.0 小型エージェント向け Looped Transformer（非埋め込み 3B / safetensors 総約 4.17B パラメータ、Non-Thinking モード対応）。Transformers 利用時は `trust_remote_code=True` が必要で、ベンチマーク順位はベンダー報告値。
- [InfiX-V1-base](https://huggingface.co/InfiX-ai/InfiX-V1-base) - MIT 公開重みの 209B 記載／210.6B safetensors 総パラメータ・稼働 14B MoE、13.36T トークン事前学習、256K〜1M コンテキスト（[arXiv 2611.41324](https://arxiv.org/abs/2611.41324)；2026-12-01 ベースチェックポイントに続き 2026-12-10 に MIT 対話版 MXFP4 チェックポイント [`InfiX-V1-preview`](https://huggingface.co/InfiX-ai/InfiX-V1-preview) を公開）。
- [Tencent Hy4](https://huggingface.co/tencent/Hy4) - マルチモーダル旗艦 MoE（2026-11 重み）：総 770B / 稼働 49B、1M コンテキスト、BF16 約 1.55 TB；独自 Tencent Hy License。
- [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash) - 高コスト効率マルチモーダル MoE（2026-11 重み）：総 224B（64B Engram 含む）/ 稼働 12B、1M コンテキスト；非 OSI Tencent Hy License v1.0（MaaS 年商 $50M 超 / MAU 1 億超は別途許諾要）；Fireworks サーバーレス $0.07/$0.281/1M。
- [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) - 公開重みマルチモーダル MoE Preview（2026-10-15）：HF 604B / 600B-27B 稼働、1M コンテキスト、独自 StepFun ライセンス；[正式版 Step 5 ホスト型 API](https://www.stepfun.com/news/step-5) は 2026-12-01 公開（Bailian / OpenRouter）；`step-5-preview` は **2026-12-18 12:00（北京時間）** に Step Plan 提供終了（従量 API・公開重みは影響なし）。
- [Xing4.1-Preview](https://huggingface.co/XingChen-AGI/Xing4.1-Preview) - 中国電信（TeleAI）の Apache-2.0 スパース MoE エージェント向けプレビューモデル（2026-12-04）：総 285B / 稼働 17B、ネイティブ 1M コンテキスト、Ascend 910C 8,192 基で学習。
- [Valen-Decision-1.5 系列（0.8B–27B）](https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B) - 🆕 🇨🇳 **2026年12月12日（[arXiv:2612.19976](https://arxiv.org/abs/2612.19976)、[プロジェクトページ](https://valen-team.github.io/)）**。Qwen3.5/Qwen3.8 基盤の Apache-2.0 非熟考型（「システム 1」）マルチモーダル判定モデル 5 種（`0.8B`/`2B`/`4B`/`9B`/`27B`；BF16・ONNX・GGUF）と `JevalKit`。1 回の順伝播で述語・選択・順序スコアの較正確率を返却（スコアは論文報告；所属表記は Valen Team / 万瀾のみ）。
- [InternLM Sage-Decision-1.5 系列（0.8B–27B）](https://huggingface.co/internlm/Sage-Decision-1.5-9B) - 🆕 🇨🇳 **2026年12月15日（Hugging Face 静粛公開・公式ブログ告知未掲載）**。Qwen3.5 派生 Apache-2.0 マルチモーダル構造化判定モデル 5 種（`0.8B`/`2B`/`4B`/`9B`/`27B`）。自由生成なしで 1 回の順伝播により名前付きスキーマ設問の較正確率分布（最大 1,203 択）を返却；モデルカード記載の Public Decision Index 0.3 スコアは自己報告。
- [中国電信（TeleAI）Xing-VL2.0-Decision-20261215](https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215) - 🆕 🇨🇳 **2026年12月15日（Hugging Face 静粛公開・公式発表未掲載）**。`Qwen/Qwen3.8-27B` BF16 基盤の Apache-2.0 公開重みマルチモーダル選択分類モデル（1〜4 画像・1〜255 選択肢・32K 入力・PP-OCRv6-small 同梱）；モデルカードの Decision Index 0.3 公開視覚スイート得点（83.84）は自己報告。
- [MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) - OpenBMB / ModelBest の Apache-2.0 オンデバイス向けスパース MoE エージェント基盤モデル（2026-12-03）：総 15B / 稼働 2.5B、512K コンテキスト、ツール呼び出し対応；2026 年 CMO 決勝 AI テストで 123/126 点を記録し公式金メダル認定（IMO・CMO 両方金メダル初のオンデバイスモデル、[NCSTI](https://www.ncsti.gov.cn/kjdt/xwjj/202612/t20261204_267553.html)）。
- [MiniMax M4](https://www.minimax.io/blog/m4) - ネイティブマルチモーダル 2.74T / 稼働 66B MoE、1M コンテキスト（2026-12-04；従量課金 `MiniMax-M4-Highspeed` は約 2〜3 倍高速・$1.60/$6.20；Huawei 950DT・T-Head Zhenwu M890 配備対応；公開時はホスト API、12/17 時点で公開重みは未公開；12/11 の段階公開で限定 **MIM** 小規模ベータを開始；12/13 に M Plan へ DeepSeek V4.1 Flash を追加し旧 Token Plan 新規購入終了）。
- [ERNIE 5.5 Flash Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) - Apache-2.0 公開重み（2026-11-23）；280B / 稼働 14B MoE、1M コンテキスト。
- [ERNIE-5.5-Flash-Base](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base) - 事前学習終了 Base 重み（2026-11-05）：280B / 稼働 14B、33.5T トークン、1M 推論コンテキスト；独自非 OSI ERNIE 5.5 Flash Base Model License v1.0。
- [Kimi K3.2 Flash（`k3.2-flash`）](https://www.kimi.ai/blog/kimi-k3-2-flash) - 🆕 🇨🇳 **2026年12月21〜22日**（[Kimi Code](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)・Kimi アプリへ展開中；予告 $0.30/$1.20・キャッシュ $0.006 の API と公開重みは「今後数週間以内」）。1M 文脈マルチモーダル Flash モデル（画像・動画入力、`low`〜`max` 5 段階の `reasoning_effort` を記載した[クイックスタート](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)でも公開 API 未提供；Huawei Ascend 950DT・T-Head Zhenwu M890 最適化）。
- [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) - Kimi K3 事後学習版の公開重みチェックポイント（2026-11-02）；独自 Kimi K3.1 Pro License。
- [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) - 公開重みマルチモーダル MoE；独自の Kimi K3 License（**2026-12-18 に GitHub Copilot 退役確認**；Kimi Code Plan の `k3`/`k3-256k` は予定 2026-12-18 20:00 UTC+8 経過後も夜 UTC 時点で公式文書「まもなく終了」表記；HF 重みは継続利用可能）。
- [Qwen3.8 family](https://huggingface.co/Qwen/Qwen3.8-27B) - 27BはApache-2.0；MaxフルモデルとFlash-Nextは別のQwen規約。
- [GLM-5.3 / GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3) - 両方とも重みを公開；GLM-5.3は独自ライセンス、FlashはMIT。
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) - 2026-12-03 公開の Apache-2.0 重み。35B / 稼働 3B。
- [GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4) - ホスト型フラッグシップ（2026-12-05 文書確認）；**2026-12-23** に Hugging Face で非ゲート 754B 公開重み（[`zai-org/GLM-5.4`](https://huggingface.co/zai-org/GLM-5.4)）を非 OSI 独自 [GLM-5.4 License](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（関連会社含む売上 10 億米ドル超の商用 MaaS は Z.ai セキュリティ審査要）で公開。
- [DeepSeek V4](https://api-docs.deepseek.com/quick_start/pricing/) - 現行 API チェックポイントは V4.1-Flash-1214（`deepseek-flash`、[Hugging Face MIT 重み](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)）と V4-Pro-0813；旧 `deepseek-v4-flash`・`deepseek-v4-flash-vision-exp` は 2026-09-10 に退役。
- [Seed 2.1](https://seed.bytedance.com/en/seed2_1) - ByteDanceの汎用Agent・コードモデル；利用方法は公式モデルページを参照。

---

## 📝 比較 — サイドバイサイド表

*2026 年で最も多い「どれを選ぶか」という問いに向けた 38 枚の判断マトリクス。事実・価格・ライセンスは 2026-12-09 に一次情報と照合済み。各行は出発点であり、ベンチマークの判定ではありません。✅ 対応 · ⚠️ 部分対応または有料アドオン · ❌ 非対応 · — 未確認。*

### 🏗️ エージェントフレームワーク

| フレームワーク | 言語 | 用途 | ライセンス | マルチエージェント | 状態 / 永続化 | ヒューマン・イン・ザ・ループ | MCP / A2A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Python / JS | ステートフルなグラフ編成 | MIT | ✅ グラフとサブグラフ | ✅ チェックポインタ | ✅ 割り込み | ✅ MCP；A2A アダプタ |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Python | クルー + イベント駆動 Flow | MIT | ✅ クルーと Flow | ⚠️ Flow 単位の状態 | ✅ 人手入力 | ⚠️ MCP ツール |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Python / .NET / Go | エージェントとグラフ型ワークフロー | MIT | ✅ | ✅ チェックポイント / 再開 | ✅ 承認 | ✅ MCP + A2A |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Python / TS | ハンドオフ、ガードレール、トレース | MIT | ✅ ハンドオフ | ✅ セッション | ✅ 承認 | ✅ MCP；A2A アダプタ |
| [Google ADK](https://github.com/google/adk-python) | Python | ツール、ワークフロー、合成 | Apache-2.0 | ✅ | ⚠️ セッションサービス | ✅ コールバック | ✅ MCP + A2A |
| [Mastra](https://github.com/mastra-ai/mastra) | TypeScript | エージェント、ワークフロー、メモリ | Apache-2.0 コア | ✅ | ✅ ストレージアダプタ | ✅ 中断 / 再開 | ✅ MCP |
| [Agno](https://github.com/agno-agi/agno) | Python | エージェント、チーム、知識 | Apache-2.0 | ✅ チーム | ✅ セッション | ✅ | ✅ MCP |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Python | 型付きエージェント + 構造化出力 | MIT | ✅ | ⚠️ メッセージ履歴 | ✅ 遅延ツール | ✅ MCP |
| [Strands Agents](https://github.com/strands-agents/harness-sdk) | Python / TS | モデル駆動エージェント | Apache-2.0 | ✅ グラフ / スウォーム | ⚠️ セッションマネージャ | ✅ | ✅ MCP + A2A |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | C# / Python / Java | エンタープライズ統合 | MIT | ✅ | ✅ | ⚠️ | ✅ MCP |
| [Koog](https://github.com/JetBrains/koog) | Kotlin / Java | JVM エージェント | Apache-2.0 | ✅ | ✅ スナップショット | ✅ | ✅ MCP |
| [Embabel Agent](https://github.com/embabel/embabel-agent) | JVM（Kotlin / Java） | 型安全な JVM エージェント | Apache-2.0 | ✅ グラフ | ⚠️ | ✅ | ✅ MCP クライアント |
| [DSPy](https://github.com/stanfordnlp/dspy) | Python | 型付きモデルプログラム + 最適化 | MIT | ⚠️ モジュール合成 | ❌ | ⚠️ | ⚠️ ツール経由 |

---

### 📦 エージェントフレームワーク — TypeScript / JavaScript

| フレームワーク | 用途 | ライセンス | 状態 / メモリ | MCP | ホスト型オプション |
| --- | --- | --- | --- | --- | --- |
| [Mastra](https://github.com/mastra-ai/mastra) | エージェント、ワークフロー、メモリ | Apache-2.0 コア | ✅ ストレージアダプタ | ✅ | ✅ Mastra Cloud |
| [Vercel AI SDK](https://github.com/vercel/ai) | モデル統合、ツールループ、UI ストリーミング | Apache-2.0 | ⚠️ ストア経由 | ✅ | ⚠️ Vercel 経由 |
| [Vercel Eve](https://github.com/vercel/eve) | ファイルシステム優先のエージェントサービス | Apache-2.0 | ✅ 永続状態 | ✅ | ✅ Vercel |
| [LangChain.js](https://github.com/langchain-ai/langchainjs) | モデルと検索器の統合 | MIT | ⚠️ LangGraph.js 経由 | ✅ | ✅ LangSmith |
| [Genkit](https://github.com/genkit-ai/genkit) | 型付き生成とエージェントフロー | Apache-2.0 | ⚠️ | ✅ | ✅ Firebase / Cloud Run |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-js) | ハンドオフ、ガードレール、リアルタイム | MIT | ✅ セッション | ✅ | ✅ OpenAI Responses |
| [Rivet](https://github.com/Ironclad/rivet) | ビジュアルグラフビルダー | MIT | ⚠️ | ❌ | ⚠️ Rivet Cloud |
| [VoltAgent](https://github.com/VoltAgent/voltagent) | エージェントフレームワーク + コンソール | MIT | ✅ メモリアダプタ | ✅ | ✅ VoltAgent Cloud |

---

### 🔗 エージェントプロトコル — MCP・A2A・ACP

| プロトコル | 管理主体 | 用途 | トランスポート | ライセンス | 採用 / 状態 |
| --- | --- | --- | --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/) | Agentic AI Foundation | エージェント向けツール・リソース・プロンプト | stdio / ストリーム可能 HTTP | MIT; new spec text Apache-2.0 | ✅ 事実上のツール標準；2026-07-28 仕様 |
| [A2A](https://a2a-protocol.org/) | Linux Foundation | エージェント間のタスク委譲 | HTTP/SSE 上の JSON-RPC 2.0、gRPC、HTTP/REST | Apache-2.0 | ✅ ベンダー横断；1.x |
| [ACP](https://github.com/agentclientprotocol/agent-client-protocol) | Zed Industries | エディタ ↔ コーディングエージェント | JSON-RPC over stdio | Apache-2.0 | ⚠️ エディタ生態系 |
| [AGENTS.md](https://agents.md/) | オープンな慣習 | リポジトリ単位のエージェント指示 | Markdown ファイル | オープンな慣習 | ✅ コーディングエージェントが広く読む |
| [AP2](https://ap2-protocol.org/) | Google + パートナー | エージェント決済と委任 | HTTP + 署名付き委任 | Apache-2.0 | 🧪 パイロット |
| [x402](https://github.com/coinbase/x402) | Coinbase | HTTP 402 機械決済 | HTTP ヘッダ | Apache-2.0 | ⚠️ エージェント商取引のニッチ |
| [WebMCP](https://webmachinelearning.github.io/webmcp/) | W3C コミュニティ | サイト操作をブラウザエージェントへ公開 | ブラウザ API | W3C ドラフト | 🧪 初期ドラフト |
| [WAG](https://claude.com/resources/articles/workload-authorization-grant) | Anthropic + IETF ドラフト | 範囲限定のワークロード認可 | OAuth ベース | IETF ドラフト | 🧪 beta |

---

### 🧪 サンドボックス（エージェント生成コードを実行）

| ツール | 用途 | 分離 | スナップショット / 永続化 | デプロイ | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [E2B](https://github.com/e2b-dev/E2B) | コード実行サンドボックス | Firecracker マイクロ VM | ✅ ファイルシステムスナップショット | マネージドまたは自前 | Apache-2.0 |
| [Daytona](https://github.com/daytonaio/daytona) | エージェント開発環境 | コンテナ / VM | ✅ ワークスペーススナップショット | マネージド | 旧スナップショットは別ライセンス；現行コアは非公開 |
| [Modal](https://modal.com/) | サーバーレス GPU + サンドボックス | gVisor 型分離 | ✅ ボリューム | マネージドクラウド | 商用サービス |
| [Microsandbox](https://github.com/superradcompany/microsandbox) | ローカルマイクロ VM | マイクロ VM | ⚠️ | 自前 | Apache-2.0 |
| [SandboxFusion](https://github.com/bytedance/SandboxFusion) | 多言語評価 | コンテナ | ❌ | 自前 | Apache-2.0 |
| [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | サンドボックス API とネットワーク制御 | 選択可能なランタイム | ✅ | Docker / Kubernetes | Apache-2.0 |
| [Strands Box](https://github.com/strands-agents/box) | アクションポリシー付き OS サンドボックス | OS サンドボックス + ポリシー | ⚠️ | 自前（プレビュー） | Apache-2.0 |
| [Northflank](https://northflank.com/) | エージェント負荷のビルド / デプロイ | コンテナ + VM | ✅ | マネージドまたは BYOC | 商用サービス |
| [Firecracker](https://github.com/firecracker-microvm/firecracker) | マイクロ VM プリミティブ | KVM マイクロ VM | ⚠️ 自前管理 | 自前 | Apache-2.0 |

コールドスタート値は省略：結果はイメージ、リージョン、リソース、ウォームキャッシュ状態に依存します。

---
### ☁️ エージェントホスティングランタイム

| ランタイム | 用途 | モデル接続 | スケーリング | デプロイ | ライセンス / 条件 |
| --- | --- | --- | --- | --- | --- |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | マネージドなエージェント実行基盤とツール | Bedrock + 外部モデル | ✅ セッション分離、自動スケール | AWS マネージド | 商用 |
| [Gemini platform Agent Runtime](https://docs.cloud.google.com/gemini/platform/scale) | エージェントのデプロイと運用 | Gemini | ✅ マネージド | Google Cloud | 商用 |
| [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | 企業統制付きホスト型エージェント | Azure OpenAI + カタログ | ✅ マネージド | Azure | 商用 |
| [Cloudflare Agents](https://github.com/cloudflare/agents) | Workers 上のステートフルエージェント | Workers AI + 外部 API | ✅ Durable Objects | Cloudflare エッジ | MIT SDK；サービス条件 |
| [LangSmith Agent Server](https://docs.langchain.com/langsmith/deploy-overview) | LangGraph とその他のエージェントフレームワークをデプロイ | 任意のプロバイダ | ✅ 水平スケール | マネージドクラウド、ハイブリッド、または自前 | 商用（クラウドは Plus または Enterprise） |
| [Vercel Eve](https://github.com/vercel/eve) | エージェントディレクトリをサービス化 | 任意のモデル | ✅ サーバーレス | Vercel | Apache-2.0 |
| [E2B](https://github.com/e2b-dev/E2B) | サンドボックス実行ホスト | モデル非依存 | ✅ サンドボックス単位 | マネージドまたは自前 | Apache-2.0 |
| [Modal](https://modal.com/) | エージェント向けサーバーレス計算 | モデル非依存 | ✅ GPU / CPU バースト | マネージドクラウド | 商用 |
| [Fly Machines](https://fly.io/docs/machines/) | 高速起動マイクロ VM | モデル非依存 | ✅ マシン単位 | マネージド | 商用 |

---

### 🌐 ブラウザエージェントスタック

| ツール | 用途 | MCP サーバー | ホスト型 | 分離 | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Browser Use](https://github.com/browser-use/browser-use) | モデル駆動のブラウザ自動化 | ⚠️ コミュニティ | ✅ Browser Use Cloud | ローカルまたはクラウド | MIT |
| [Stagehand](https://github.com/browserbase/stagehand) | act / extract / observe プリミティブ | ⚠️ | ✅ Browserbase | ローカルまたはホスト | MIT |
| [Steel Browser](https://github.com/steel-dev/steel-browser) | ブラウザセッションと自動化 API | ✅ | ✅ Steel Cloud | 自前またはクラウド | Apache-2.0 |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | 視覚ベースのブラウザワークフロー | ⚠️ | ✅ Skyvern Cloud | 自前またはクラウド | AGPL-3.0 |
| [AgentQL](https://github.com/tinyfish-io/agentql) | セマンティック抽出と自動化 | ✅ | ✅ TinyFish | ホスト API | MIT SDK；サービス条件 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | MCP 経由のアクセシビリティスナップショットと操作 | ✅ ネイティブ | ❌ | ローカルブラウザ | Apache-2.0 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | MCP 経由の DevTools 検査とデバッグ | ✅ ネイティブ | ❌ | ローカル Chrome | BSD-3-Clause |
| [OpenCLI](https://github.com/jackwener/OpenCLI) | ログイン済み Chrome の自動化ブリッジ | ✅ | ❌ | ローカル CLI / MCP | Apache-2.0 |
| [Browserbase](https://www.browserbase.com/) | ヘッドレスブラウザ基盤 | ✅ | ✅ マネージド | クラウドブラウザ | 商用サービス |

---

### 💻 コーディングエージェント——ヘッドライン選択

| エージェント | 提供面 | 提供元 | 既定モデル | ローカルモデル | MCP | 課金モデル |
| --- | --- | --- | --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/overview) | CLI / IDE / デスクトップ | Anthropic | Pro、Max、Ultra、Team と Anthropic API では Opus 5.6；Enterprise は許可されるまで Opus 5.5；Microsoft Foundry の既定は Sonnet 5.6；Fable 5.2 は明示選択 | ❌ | ✅ | プランまたは API 従量 |
| [Codex CLI](https://github.com/openai/codex) | CLI / IDE / クラウド | OpenAI | 表示されていれば GPT-6.3 Astra；日常のコーディングは GPT-6.2 Sol | ⚠️ プロバイダ経由 | ✅ | クライアントは OSS；モデルは別課金 |
| [Cursor](https://www.cursor.com/) | IDE / CLI / クラウド | Anysphere | マルチモデルルータ | ❌ | ✅ | サブスク + 従量 |
| [Cline](https://github.com/cline/cline) | IDE | オープンソース | 任意のプロバイダ | ✅ | ✅ | クライアント無料；プロバイダ課金 |
| [Aider](https://github.com/Aider-AI/aider) | CLI | オープンソース | 任意のプロバイダ | ✅ | ⚠️ | クライアント無料；プロバイダ課金 |
| [Devin](https://devin.ai/) | クラウド / デスクトップ | Cognition | 独自の組み合わせ | ❌ | ✅ | Free $0；Pro $20/month；Max $200/month；Teams $80/month の定額（最大 100 名、オンデマンドクレジット付き） |
| [OpenHands](https://github.com/OpenHands/OpenHands) | 自前 / クラウド | オープンソース | 任意のプロバイダ | ✅ | ✅ | コア無料；計算とモデルは別 |
| [GitHub Copilot](https://github.com/features/copilot) | IDE / CLI / クラウド | GitHub | マルチモデル | ❌ | ✅ | シート単位プラン |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | CLI | Google | Auto：Gemini 3 preview または Gemini 2.5；Gemini 4 は CLI の既定ではない | ⚠️ | ✅ | Code Assist Standard / Enterprise または Code Assist for GitHub；無料枠なし（2026-06-18 に移行） |
| [OpenCode](https://github.com/anomalyco/opencode) | CLI | オープンソース | 任意のプロバイダ | ✅ | ✅ | クライアント無料；プロバイダ課金 |

ベンチマーク結果にはモデル名、ハーネス、データセット版、評価日が必要で、エディタや CLI の恒久的な性質ではありません。

---

### 🧑‍💻 コーディングエージェント——詳細比較

| エージェント | 種別 | モデル | ローカルモデル | MCP | バックグラウンド | 価格 | オープンソース |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/overview) | CLI / IDE / デスクトップ | Claude Opus 5.6（Enterprise の既定は許可されるまで Opus 5.5）、Fable 5.2、Sonnet 5.6 | ❌ | ✅ | ✅ クラウドタスク | Pro / Max / API | ❌ |
| [Codex CLI](https://github.com/openai/codex) | CLI / クラウド | GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra | ⚠️ ゲートウェイ経由 | ✅ | ✅ Codex クラウド | ChatGPT プラン / API | ✅ クライアント |
| [Cursor](https://www.cursor.com/) | IDE / CLI / クラウド | フロンティアモデルのルータ | ❌ | ✅ | ✅ クラウドエージェント | 無料 / Pro / チーム | ❌ |
| [Cline](https://github.com/cline/cline) | IDE（VS Code） | 任意のプロバイダ | ✅ | ✅ | ❌ | 無料 / 従量 | ✅ |
| [Aider](https://github.com/Aider-AI/aider) | CLI | 任意のプロバイダ | ✅ | ⚠️ | ❌ | 無料 / 従量 | ✅ |
| [OpenHands](https://github.com/OpenHands/OpenHands) | クラウド / 自前 | 任意のプロバイダ | ✅ | ✅ | ✅ | 無料 / クラウドシート | ✅ |
| [Devin](https://devin.ai/) | クラウド | OpenAI、Claude、Gemini、SpaceXAI とその他のフロンティアモデル | ❌ | ✅ | ✅ 並列セッション | Free $0；Pro $20/month；Max $200/month；Teams $80/month の定額（最大 100 名、オンデマンドクレジット付き、シート単価なし） | ❌ |
| [GitHub Copilot](https://github.com/features/copilot) | IDE / CLI / クラウド | マルチモデル | ❌ | ✅ | ✅ コーディングエージェント | シート単位プラン | ❌ |
| [Kiro](https://kiro.dev/) | IDE | マルチモデル | ❌ | ✅ | ⚠️ | シート単位プラン | ❌ |
| [Amp](https://ampcode.com/) | CLI / IDE | マルチモデル | ❌ | ✅ | ⚠️ | 従量制 | ❌ |
| [goose](https://github.com/aaif-goose/goose) | CLI / デスクトップ | 任意のプロバイダ | ✅ | ✅ | ❌ | 無料 | ✅ |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent) | 自律 | 任意のプロバイダ | ✅ | ⚠️ | ✅ バッチ実行 | 無料 / 従量 | ✅ |

*出典：[Claude Code プラン](https://code.claude.com/docs/en/costs) · [Codex 価格](https://developers.openai.com/codex/pricing) · [Cursor 価格](https://cursor.com/pricing) · [Copilot プラン](https://github.com/features/copilot/plans) · [Devin 価格](https://devin.ai/pricing)。*

---

### 📊 評価とオブザーバビリティ

| ツール | 用途 | デプロイ | ライセンス | OpenTelemetry | 評価 | プロンプト管理 |
| --- | --- | --- | --- | --- | --- | --- |
| [Langfuse](https://github.com/langfuse/langfuse) | トレース、評価、プロンプト管理 | クラウド / 自前 | MIT コア | ✅ | ✅ | ✅ |
| [LangSmith](https://docs.langchain.com/langsmith/home) | トレース、評価、デプロイ | クラウド；企業版は自前可 | 商用 | ✅ | ✅ | ✅ |
| [Braintrust](https://www.braintrust.dev/) | 実験、データセット、トレース | SaaS；データプレーン自前可 | 商用 | ✅ | ✅ | ⚠️ |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | OTel/OpenInference トレース | 自前 / マネージド | Elastic-2.0 | ✅ | ✅ | ⚠️ |
| [Helicone](https://github.com/Helicone/helicone) | ゲートウェイと可観測性 | クラウド / 自前 | Apache-2.0 | ⚠️ | ⚠️ | ⚠️ |
| [DeepEval](https://github.com/confident-ai/deepeval) | テスト駆動評価ライブラリ | ローカル；ホスト可 | Apache-2.0 | ❌ | ✅ | ❌ |
| [Agenta](https://github.com/agenta-ai/agenta) | チーム向けエージェントワークスペース | クラウド / 自前 | MIT コア | ⚠️ | ✅ | ✅ |
| [OpenLLMetry](https://github.com/traceloop/openllmetry) | OTel 計装 | ライブラリ | Apache-2.0 | ✅ | ❌ | ❌ |
| [Weights & Biases Weave](https://wandb.ai/site/weave/) | トレースと評価 | SaaS / 自前 | 商用 | ⚠️ | ✅ | ⚠️ |
| [AgentOps](https://www.agentops.ai/) | エージェントセッション分析 | SaaS / 自前 | 商用 | ⚠️ | ✅ | ❌ |
| [CloudWatch Omni](https://aws.amazon.com/cloudwatch/) | OTLP AI トレースとマルチエージェント可観測性 | AWS マネージド | 商用 | ✅ | ⚠️ | ❌ |

---

### 🧠 エージェントメモリシステム

| ツール | 用途 | デプロイ | ライセンス | グラフメモリ | MCP | マネージド |
| --- | --- | --- | --- | --- | --- | --- |
| [Mem0](https://github.com/mem0ai/mem0) | ベクター / グラフ保存の永続メモリ | ライブラリ / マネージド | Apache-2.0 | ✅ | ✅ | ✅ |
| [Letta](https://github.com/letta-ai/letta) | 管理されたメモリブロック付きのステートフル実行基盤 | 自前 / クラウド | Apache-2.0 | ⚠️ | ✅ | ✅ |
| [Graphiti](https://github.com/getzep/graphiti) | 時系列ナレッジグラフ | 自前 | Apache-2.0 | ✅ | ⚠️ | ⚠️ Zep 経由 |
| [Zep](https://github.com/getzep/zep) | マネージドなエージェントコンテキスト | クラウド | サービス条件 | ✅ | ✅ | ✅ |
| [Basic Memory](https://github.com/basicmachines-co/basic-memory) | Markdown ベースの知識 + MCP | ローカル / 自前 | AGPL-3.0 | ⚠️ | ✅ | ❌ |
| [Hindsight](https://github.com/hindsightai/hindsight) | retain / recall / reflect サービス | 自前 | MIT | ❌ | ✅ | ⚠️ |
| [LangMem](https://github.com/langchain-ai/langmem) | LangGraph 向けメモリ抽出 | ライブラリ | MIT | ⚠️ | ❌ | ✅ LangSmith |
| [Supermemory](https://supermemory.ai/) | パーソナルメモリ API | クラウド / 自前 | 商用 | ⚠️ | ✅ | ✅ |
| [Cognee](https://github.com/topoteretes/cognee) | グラフ + ベクター知識メモリ | 自前 / クラウド | Apache-2.0 | ✅ | ✅ | ⚠️ |

---
### 💰 基盤モデル — API コスト & コンテキスト

*公式の標準 API 料率を 2026-12-09 まで確認。100 万トークンあたりの米ドルで、ツール・税・キャッシュ書き込みは除く。コンテキストは最大入力許容量ではありません。その他のモデルと地域エンドポイントはカタログ参照。*

| モデル | プロバイダ | コンテキスト | 最大出力 | 入力 $/1M | 出力 $/1M | モダリティ | オープンウェイト | 備考 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | OpenAI | 1.05M | 128K | $8.00 | $40.00 | テキスト、画像、音声（`video_read`） | ❌ | キャッシュ $0.40、書込 $10（30分）/ $20（12時間）；272K 超 $16/$0.80/$60；Persistent ベータ |
| [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | OpenAI | 1.05M | 128K | $8.00 | $40.00 | テキスト、画像 | ❌ | キャッシュ入力 $0.40；272K 超のプロンプトは入力/キャッシュ 2 倍 |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | OpenAI | 1.05M | 128K | $2.00 | $10.00 | テキスト、画像 | ❌ | キャッシュ入力 $0.10 |
| [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | OpenAI | 1.05M | 128K | $1.00 | $5.00 | テキスト、画像 | ❌ | キャッシュ入力 $0.05；272K 超のプロンプトは入力/キャッシュ 2 倍、出力 1.5 倍 |
| [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | OpenAI | 1.05M | 128K | $0.10 | $0.50 | テキスト、画像 | ❌ | スループットとコストの階層 |
| [Claude Fable 5.2](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $8.00 | $40.00 | テキスト、画像 | ❌ | 常時適応型思考；30 日保持 |
| [Claude Opus 5.6](https://www.anthropic.com/claude/opus) | Anthropic | 1M | 未再掲 | $4.00 | $20.00 | テキスト、画像 | ❌ | 思考常時有効；キャッシュ読取 $0.20/M；GCP Fast $8/$40；Enterprise 既定オフ |
| [Claude Sonnet 5.6](https://www.anthropic.com/claude/sonnet) | Anthropic | 1M | 未再掲 | $2.00 | $10.00 | テキスト、画像 | ❌ | 思考常時有効；Free 既定；キャッシュ最大 95% 割引；Enterprise 既定オフ |
| [Claude Opus 5.5](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $4.00 | $20.00 | テキスト、画像 | ❌ | 思考は常時有効；Fast モードは利用可能 |
| [Claude Sonnet 5.5](https://platform.claude.com/docs/en/about-claude/pricing) | Anthropic | 1M | 128K | $2.00 | $10.00 | テキスト、画像 | ❌ | キャッシュ読み取り $0.10/M |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/overview) | Anthropic | 1M | 128K | $0.10 | $0.50 | テキスト、画像 | ❌ | プロンプト ≤100K；超過時 $0.50/$2.50 |
| [Gemini 4 Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon) | Google | 1M | 64K sync / 1M long decode | $4.00 | $20.00 | テキスト、画像、音声、動画 | ❌ | キャッシュ入力 $0.20；無料枠対象外；2027-01-12 よりキャッシュ書込 1.25× |
| [Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K sync / 1M long decode | $3.00 | $15.00 | テキスト、画像、音声、動画 | ❌ | キャッシュ入力 $0.15；最大 1M デコード |
| [Gemini Helium](https://aistudio.google.com/docs/models/gemini-helium) | Google | 1M | 65,536 既定 / 最大 1,048,576 | $1.50 | $7.50 | テキスト、画像、音声、動画、文書 | ❌ | Hydrogen 後継；暗黙キャッシュ $0.075（明示キャッシュ非対応）；Live API 非対応 |
| [Gemini 4 Hydrogen](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K sync / 1M long decode | $1.50 | $7.50 | テキスト、画像、音声、動画 | ❌ | コンテキスト全体で均一料金 |
| [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/pricing) | Google | 1M | 64K | $0.75 | $3.75 | テキスト、画像、音声、動画 | ❌ | 2026-12-31 までの導入価格 |
| [DeepSeek V4-Pro](https://api-docs.deepseek.com/quick_start/pricing/) | DeepSeek | 1M | 384K | $1.32 / $0.66 | $3.96 / $1.98 | テキスト | ✅ | ピーク / オフピーク；キャッシュミス |
| [DeepSeek V4.1-Flash](https://api-docs.deepseek.com/quick_start/pricing/) | DeepSeek | 1M | 384K | $0.30 / $0.15 | $1.20 / $0.60 | テキスト、画像 | ✅ | ピーク / オフピーク；`deepseek-flash`（1214） |
| [GLM-5.4](https://docs.z.ai/guides/overview/pricing) | Z.ai | 1M | 128K | $1.40 | $4.40 | テキスト、画像、動画、ファイル | ✅ | キャッシュ入力 $0.26；754B 非ゲート重みは独自 GLM-5.4 License |
| [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) | Amazon Bedrock | 1M | 128K | $1.00 | $3.00 | テキスト | ✅ | キャッシュ入力 $0.03；Amazon Bedrock 上で出力 400 トークン/秒超 |

*出典：[OpenAI 価格](https://developers.openai.com/api/docs/pricing) · [Anthropic 価格](https://platform.claude.com/docs/en/about-claude/pricing) · [Gemini 価格](https://ai.google.dev/gemini-api/docs/pricing) · [DeepSeek 価格](https://api-docs.deepseek.com/quick_start/pricing/) · [Z.ai 価格](https://docs.z.ai/guides/overview/pricing) · [AWS Ergo](https://www.aboutamazon.com/amazon-ergo)。表中の GPT-6 系は 272K 超で入力/キャッシュ 2 倍、出力 1.5 倍。Gemini 3.8 Flash は 2027-01-01 に $1.50/$7.50 へ。キャッシュ・バッチ・地域・サービス階層の差異はリンク先で再確認してください。*

---

### 💻 基盤モデル — ローカルデプロイ

*ライセンスと入手性を 2026-12-09 まで確認。ストレージは算術的な目安：公開総パラメータ × 0.5 バイト、10 進 GB。実測の Q4 ビルドサイズでも最低 GPU 要件でもありません。*

| モデル | パラメータ | 4-bit ストレージ | コンテキスト | 公式ウェイト | ライセンス | モダリティ |
| --- | --- | --- | --- | --- | --- | --- |
| **Gemma 4 E4B** | 約 8B 保存 | 約 4 GB | — | [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | Apache-2.0 | テキスト、画像、音声 |
| **Gemma 4 12B** | 12B | 約 6 GB | — | [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) | Apache-2.0 | テキスト、画像、音声 |
| **Phi-4** | 14B | 約 7 GB | — | [microsoft/phi-4](https://huggingface.co/microsoft/phi-4) | MIT | テキスト |
| **MiniCPM5-15B-A2.5B** | 15B / アクティブ 2.5B | 約 7.5 GB | — | [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Apache-2.0 | テキスト |
| **Gemma 4 26B A4B** | 26B / アクティブ 4B | 約 13 GB | — | [google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | Apache-2.0 | テキスト、画像 |
| **Qwen3.8-27B** | 27B | 約 13.5 GB | — | [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Apache-2.0 | テキスト、画像、動画 |
| **Gemma 4 31B** | 31B | 約 15.5 GB | — | [google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | Apache-2.0 | テキスト、画像 |
| **Qwen3.6-35B-A3B** | 35B / アクティブ 3B | 約 17.5 GB | — | [Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Apache-2.0 | テキスト、画像、動画 |
| **Qwen4-35B-A3B** | 57B（35B MoE + 20B n-gram + 2B MTP）/ アクティブ 3B | 約 28.5 GB（計 57B） | — | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Apache-2.0 | テキスト、画像、動画 |
| **Llama 3.3 70B** | 70B | 約 35 GB | 128K | [meta-llama/Llama-3.3-70B-Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Llama Community | テキスト |
| **Mistral Small 4** | 119B / アクティブ 6.5B | 約 59.5 GB | 256K | [mistralai/Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Apache-2.0 | テキスト、画像 |
| **Qwen3.8-Flash-Next** | 125B / アクティブ 6B + 51B n-gram + 4B MTP | 約 90 GB | — | [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Qwen Community 1.0 | テキスト、画像、動画 |
| **Qwen3 235B A22B** | 235B / アクティブ 22B | 約 117.5 GB | 128K | [Qwen/Qwen3-235B-A22B](https://huggingface.co/Qwen/Qwen3-235B-A22B) | Apache-2.0 | テキスト |
| **DeepSeek V4.1-Flash** | 552B バックボーン / プリフィル 8B、デコード 16B アクティブ | 約 382 GB | 1M | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | MIT | テキスト、画像 |
| **Amazon Ergo** | 1.1T / アクティブ 55B | 約 550 GB | 1M | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | Amazon Ergo Open-Weights License | テキスト |

量子化スケール、未量子化テンソル、ランタイムバッファ、KV キャッシュ用の追加領域を見込んでください。MoE のアクティブパラメータは計算量を示し、総重みメモリではありません。独自ウェイトのライセンスは推論コードのライセンスと別に確認してください。

---

### ⚙️ ローカル推論ランタイム

| ランタイム | バックエンド | プラットフォーム | OpenAI 互換 API | 提供形態 | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | llama.cpp（GGUF） | macOS / Linux / Windows | ✅ | 単一ユーザーサーバー | MIT |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | GGML / GGUF | CPU + CUDA / Metal / Vulkan | ✅ `llama-server` | 組み込み・バッチ | MIT |
| [vLLM](https://github.com/vllm-project/vllm) | PagedAttention、CUDA / ROCm | Linux GPU | ✅ | 高スループットサーバー | Apache-2.0 |
| [SGLang](https://github.com/sgl-project/sglang) | RadixAttention | Linux GPU | ✅ | 高スループットサーバー | Apache-2.0 |
| [LM Studio](https://lmstudio.ai/) | llama.cpp / MLX | macOS / Windows / Linux | ✅ | デスクトップ + ローカルサーバー | プロプライエタリ無償 |
| [MLX](https://github.com/ml-explore/mlx) | Metal | Apple シリコン | ⚠️ ラッパー経由 | ライブラリ | MIT |
| [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | TensorRT | NVIDIA GPU | ✅ | コンパイル型配信 | Apache-2.0、および列挙されたカーネルに対する NVIDIA Software License Agreement |
| [LocalAI](https://github.com/mudler/LocalAI) | llama.cpp、vLLM ほか | CPU / GPU | ✅ | 自前ゲートウェイ | MIT |
| [ExLlamaV2](https://github.com/turboderp-org/exllamav2) | EXL2 量子化 | NVIDIA GPU | ⚠️ ラッパー経由 | ライブラリ / サーバー | MIT |
| [KoboldCpp](https://github.com/LostRuins/koboldcpp) | llama.cpp フォーク | CPU / GPU | ✅ | 単一バイナリサーバー | AGPL-3.0 |

tok/s の値はハードウェア、量子化、バッチサイズ、コンテキスト長に依存します。宣伝値ではなく実際のビルドで測定してください。

---

### 🚀 推論クラウド & サーバーレス GPU

| プロバイダ | 重点 | 課金 | OpenAI 互換 | 専用 GPU | 条件 |
| --- | --- | --- | --- | --- | --- |
| [Together AI](https://www.together.ai/) | オープンモデル推論 | トークン / GPU 時間 | ✅ | ✅ | 商用 |
| [Fireworks AI](https://fireworks.ai/) | 高速オープンモデル配信 | トークン / GPU 時間 | ✅ | ✅ | 商用 |
| [Groq](https://groq.com/) | LPU 低遅延推論 | トークン | ✅ | ✅ ベアメタル（NVIDIA Groq 3 LPX と Vera Rubin を含む）および LPU 推論 | 商用 |
| [Cerebras](https://www.cerebras.ai/) | ウェハースケール推論 | トークン | ✅ | ❌ | 商用 |
| [Replicate](https://replicate.com/) | モデルホスティングと微調整 | 秒単位 | ⚠️ | ✅ | 商用 |
| [Baseten](https://www.baseten.co/) | 本番モデル配信 | 分 / トークン | ✅ | ✅ | 商用 |
| [Modal](https://modal.com/) | サーバーレス GPU + サンドボックス | 秒単位 | ⚠️ | ✅ | 商用 |
| [RunPod](https://www.runpod.io/) | GPU ポッドとサーバーレス | 秒 / 時間 | ⚠️ | ✅ | 商用 |
| [Lambda](https://lambda.ai/) | GPU クラウド | GPU 時間 | ⚠️ | ✅ | 商用 |
| [CoreWeave](https://www.coreweave.com/) | GPU 基盤 | GPU 時間 | ⚠️ | ✅ | 商用 |
| [Nebius](https://nebius.com/) | GPU クラウド + AI Studio | GPU 時間 / トークン | ✅ | ✅ | 商用 |
| [DeepInfra](https://deepinfra.com/) | 低価格オープンモデル推論 | トークン | ✅ | ⚠️ | 商用 |

---

### 🚪 LLM ゲートウェイ & ルータ

| ゲートウェイ | ルーティング / フォールバック | キャッシュ | 可観測性 | デプロイ | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [LiteLLM](https://github.com/BerriAI/litellm) | ✅ 100+ プロバイダ、再試行 | ✅ 完全一致 + セマンティック | ✅ フック | 自前 / プロキシ | MIT コア |
| [OpenRouter](https://openrouter.ai/) | ✅ 400+ モデル、プロバイダフォールバック | ⚠️ プロバイダキャッシュ | ✅ アクティビティ | ホスト | 商用 |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway) | ✅ 条件付きルーティング | ✅ | ✅ | 自前 / クラウド | MIT |
| [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) | ✅ | ✅ | ✅ 分析 | Cloudflare | 商用 |
| [Kong AI Gateway](https://docs.konghq.com/gateway/latest/ai-gateway/) | ✅ | ✅ | ✅ | 自前 / Konnect | Apache-2.0 コア |
| [Helicone](https://github.com/Helicone/helicone) | ⚠️ プロキシ | ✅ | ✅ | クラウド / 自前 | Apache-2.0 |
| [Bifrost](https://github.com/maximhq/bifrost) | ✅ | ✅ | ✅ | 自前 | Apache-2.0 |
| [Amazon Bedrock Gateway](https://aws.amazon.com/bedrock/) | ✅ スマートルーティング | ✅ | ✅ | AWS マネージド；プレビューリリース（アクセス申請フォーム） | 商用 |
| [Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway) | ✅ | ⚠️ | ✅ | Kubernetes | Apache-2.0 |
| [Traefik AI Gateway](https://doc.traefik.io/traefik/) | ⚠️ | ❌ | ✅ | 自前 | MIT |

---
### 🎙️ 音声・オーディオモデル

*機能を 2026-12-11 まで確認。STT、TTS、音声間会話は別製品であり、遅延はエンドポインティング、伝送、負荷に依存するため一律のミリ秒ランキングは示しません。*

| モデル / API | タスク | デプロイ | ライセンス | ストリーミング | リアルタイム API | 備考 |
| --- | --- | --- | --- | --- | --- | --- |
| [Eleven v4](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4) | 音声生成 | ホスト | プロバイダ条件 | ✅ | ✅ ElevenAgents | 表現力の高い TTS |
| [Whisper large-v3](https://github.com/openai/whisper) | 音声認識 | オープンウェイト | MIT | ⚠️ ラッパー経由 | ❌ | オフライン文字起こし |
| [Deepgram Nova-3](https://developers.deepgram.com/docs/models-languages-overview) | 音声認識 | ホスト | プロバイダ条件 | ✅ | ✅ Voice Agent API | Aura は別系統の TTS |
| [Gemini 4 Live](https://ai.google.dev/gemini-api/docs/live) | 音声間会話 | ホスト | プロバイダ条件 | ✅ | ✅ | 音声；翻訳は gemini-4-live-translate |
| [GPT-Realtime-2.1](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) | 音声間会話 | ホスト | プロバイダ条件 | ✅ | ✅ | テキスト/音声は別課金 |
| [Meta Muse Realtime Voice](https://dev.meta.ai/docs/muse-realtime-voice) | 音声間会話 | ホスト | プロバイダ条件 | ✅ | ✅ | 接続 $0.02/分＋委任トークン；11 言語・200 超音声・60 分上限 |
| [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | 音声認識 | オープンウェイト | Apache-2.0 | ✅ | ⚠️ | ストリーミングとオフライン |
| [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) | 音声生成 | オープンウェイト | Apache-2.0 | ✅ | ⚠️ | Base、CustomVoice、VoiceDesign |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | 音声生成 | オープンウェイト | Apache-2.0 | ⚠️ | ❌ | コンパクトなローカル TTS |
| [Voxtral Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) | 音声認識 | オープンウェイト | Apache-2.0 | ✅ | ✅ | ストリーミング文字起こし |
| [Voxtral TTS](https://docs.mistral.ai/models/voxtral-tts-26-03) | 音声生成 | オープンウェイト | CC-BY-NC-4.0 | ✅ | ⚠️ | 2026-10-31 から非推奨；CC BY-NC 4.0、商用利用は許諾されない。ページが名指しする後継は Voxtral Mini TTS 3。 |
| [Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 音声認識 | オープンウェイト | Apache-2.0 | ⚠️ | ❌ | 2B、14 言語、タイムスタンプ |
| [Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) | 音声生成 | オープンウェイト | Apache-2.0 | ⚠️ | ❌ | 43 言語のコンパクト TTS |
| [Gemini Transcribe 1](https://aistudio.google.com/docs/models/gemini-transcribe-1) | 音声認識 | ホスト | プロバイダ条件 | ❌（バッチ） | ❌ | 最大 8 時間・93 言語・$1.25/$7.50 per 1M（約 $0.0032/分）；無料枠は製品改善に利用 |
| [Gemini Transcribe Live 1](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) | 音声認識 | ホスト | プロバイダ条件 | ✅ | ✅ Live API | 88 言語・8/16 kHz PCM・10 分セッション・$2.50/$15 per 1M（約 $0.0064/分） |
| [MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) | 音声認識 | ホスト | プロバイダ条件 | ❌（バッチ） | ❌ | 65 言語・最大 1 万キーワード・話者分離・$0.10/音声時間（ベンダー申告 6 秒未満/時間） |
| [MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) | 音声間会話 | ホスト | プロバイダ条件 | ✅ | ✅ | Foundry の限定アクセスプレビュー。公開プレビューまで課金なし。課金開始後の基本料金は $0.01/音声分。推論は別課金 |

LiveKit Agents、Pipecat、Vapi、Retell などの音声エージェント基盤はこれらのモデルを包みます。遅延はモデルだけでなく伝送と編成にも由来します。

---

### 🎨 画像生成モデル

*2026-12-09 時点。同じタスク・サイズ・品質設定で比較してください。1 枚あたりの一律価格はトークン課金やサブスクリプション間で比較できません。*

| モデル | アクセス | 主な用途 | 価格 | ライセンス | 状態 |
| --- | --- | --- | --- | --- | --- |
| [Nano Banana 3](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3) | ホスト | 1K–8K 生成、透過、レイヤー分割 | $0.0336 / 1K；$0.3402 / 8K | プロバイダ条件 | ✅ 現行 |
| [Nano Banana Pro](https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-image) | ホスト | 画像生成 / 編集 | — | プロバイダ条件 | ✅ 現行 |
| [gpt-image-2.6-sunburst / gpt-image-2.6-flare](https://developers.openai.com/api/docs/guides/image-generation) | ホスト | 生成と編集 | — | プロバイダ条件 | ✅ 現行；`gpt-image-2` は非推奨 |
| [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) | ホスト | レイアウトとデザイン | — | プロバイダ条件 | ✅ 現行（5.0 Pro は前版） |
| [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1) | API | 生成と参照編集 | $0.015–$0.030 / MP | Pro / Dev / Klein で異なる | ✅ 現行 |
| [Midjourney V8.1](https://updates.midjourney.com/alpha-changelog-9-2-26/) | Web | 生成と編集 | サブスク | プロバイダ条件 | ⚠️ V8.2 Edit は alpha |
| [Ideogram 4.6](https://ideogram.ai/models/4.6-dev/) | ホスト / 量子化ウェイト | タイポグラフィとレイアウト | — | 4.6 Non-Commercial（<$1M）；コード Apache-2.0 | ✅ 現行（4.6 Dev） |
| [Stable Diffusion 3.5](https://huggingface.co/stabilityai/stable-diffusion-3.5-large) | オープンウェイト | セルフホスト生成 | ハードウェア | Stability AI Community | ⚠️ やや旧 |
| [Qwen-Image-3.0-Pro](https://docs.qwencloud.com/changelog/models) | ホスト | 高密度レイアウト、小さい文字 | — | プロバイダ条件 | ✅ 現行 |
| [Unlimited SVG](https://github.com/baidu/Unlimited-SVG) | オープンウェイト | 画像から編集可能 SVG へ | ハードウェア | MIT | ✅ 現行 |

---

### 🎥 動画生成モデル

*2026-12-09 時点。ネイティブのクリップ長、延長チェーン、編集タイムライン、アップスケール解像度は別々の制限であり、本表はそれらを架空の最大値に合成しません。*

| モデル | ワークフロー | デプロイ | ネイティブ音声 | 最大クリップ | ライセンス / 状態 |
| --- | --- | --- | --- | --- | --- |
| [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni) | 生成 + 編集 | ホスト | ✅ | 15s | ✅ 2026-12-10 から 1.1 はここへルーティング |
| [Veo 3.1](https://ai.google.dev/gemini-api/docs/veo) | 音声付き動画 | ホスト | ✅ | 4 / 6 / 8s | Gemini API プレビューは 2026-10-22 に終了；GA は Gemini Enterprise Agent Platform に残る；Gemini API の代替は gemini-omni-1.2-flash |
| [Runway Gen-4.5](https://docs.dev.runwayml.com/guides/models/) | テキスト / 画像から動画 | ホスト | ⚠️ | — | ✅ `gen4.5` |
| [Runway Aleph 2.0](https://docs.dev.runwayml.com/guides/models/) | 動画編集 | ホスト | ⚠️ | — | ✅ `aleph2` |
| [Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access) | 音声付き生成 | ホスト | ✅ | 45s | ⚠️ 購読者プレビュー；一部企業向け API；完全版 4.5 は未公開 |
| [Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) | 参照ガイド動画 | ホスト | ✅ | 30s ワンショット | ✅ 延長は別機能 |
| [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) | 動画 + ステレオ音声 | オープンウェイト | ✅ | 15s / 2K | ⚠️ 独自ライセンス |
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | マルチショット動画/音声 | オープンウェイト | ✅ | — | ⚠️ 独自の商用条件 |
| [HappyWan](https://docs.qwencloud.com/models/happywan) | 参照動画 + 延長 | ホスト | ⚠️ | 45s ワンショット | ✅ 480P–1080P |

---

### 🔍 RAG フレームワーク

| フレームワーク | 用途 | パース | ベクターストア | エージェント化 | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 取り込み、索引、検索、エージェント | ✅ LlamaParse | ✅ 多数 | ✅ | MIT |
| [LangChain](https://github.com/langchain-ai/langchain) | モデル・ローダー・検索器の統合 | ⚠️ ローダー経由 | ✅ 多数 | ✅ | MIT |
| [Haystack](https://github.com/deepset-ai/haystack) | 合成可能な検索と RAG パイプライン | ⚠️ コンバータ経由 | ✅ 多数 | ✅ | Apache-2.0 |
| [RAGFlow](https://github.com/infiniflow/ragflow) | 文書パース + 検索基盤 | ✅ 高度な OCR | ✅ 内蔵 | ✅ | Apache-2.0 |
| [Cognee](https://github.com/topoteretes/cognee) | グラフ + ベクター知識 | ⚠️ | ✅ グラフ | ✅ | Apache-2.0 |
| [txtai](https://github.com/neuml/txtai) | 埋め込み検索とワークフロー | ⚠️ | ✅ 内蔵 | ⚠️ | Apache-2.0 |
| [LightRAG](https://github.com/HKUDS/LightRAG) | グラフベース検索 | ❌ | ✅ グラフ | ⚠️ | MIT |
| [R2R](https://github.com/SciPhi-AI/R2R) | 本番向け RAG API | ✅ | ✅ | ✅ | MIT |

---

### 🗄️ ベクターデータベース

| データベース | 用途 | ハイブリッド検索 | デプロイ | マネージドクラウド | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Qdrant](https://github.com/qdrant/qdrant) | フィルタとハイブリッド検索 | ✅ | 自前 / クラウド | ✅ | Apache-2.0 |
| [Weaviate](https://github.com/weaviate/weaviate) | キーワード + ベクター検索 | ✅ | 自前 / クラウド | ✅ | BSD-3-Clause |
| [Pinecone](https://www.pinecone.io/) | マネージドベクター DB | ✅ | マネージド | ✅ | 商用サービス |
| [Chroma](https://github.com/chroma-core/chroma) | 埋め込みデータベース | ⚠️ | ローカル / サーバー | ❌ Chroma Cloud の読込は 2026-12-22 に停止 | Apache-2.0 |
| [Milvus](https://github.com/milvus-io/milvus) | 分散ベクター DB | ✅ | 自前 / クラウド | ✅ Zilliz | Apache-2.0 |
| [pgvector](https://github.com/pgvector/pgvector) | Postgres ベクター拡張 | ⚠️ Postgres FTS 経由 | Postgres | ✅ 多数 | PostgreSQL |
| [FAISS](https://github.com/facebookresearch/faiss) | 類似検索ライブラリ | ❌ | 組み込み | ❌ | MIT |
| [LanceDB](https://github.com/lancedb/lancedb) | 組み込みマルチモーダルベクターストア | ✅ | 組み込み / クラウド | ✅ | Apache-2.0 |

---

### 📄 文書パース & OCR

| ツール | 入力 | 出力 | 表 / レイアウト | デプロイ | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Docling](https://github.com/docling-project/docling) | PDF、DOCX、PPTX、HTML | Markdown / JSON | ✅ | ローカル / ライブラリ | MIT |
| [Unstructured](https://github.com/Unstructured-IO/unstructured) | PDF、HTML、Office | 要素 / JSON | ✅ | ローカル / API | Apache-2.0 |
| [Mistral OCR 4.1](https://docs.mistral.ai/models/ocr-4-1) | PDF、画像 | Markdown + 座標 | ✅ | ホスト API | プロバイダ条件 |
| [LlamaParse](https://www.llamaindex.ai/llamaparse) | PDF、Office、画像 | Markdown / JSON | ✅ | ホスト API | 商用 |
| [Marker](https://github.com/datalab-to/marker) | PDF、画像 | Markdown / JSON | ✅ | ローカル / API | Apache-2.0 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 画像、PDF | テキスト・表 + レイアウト（VL-1.8） | ✅（VL-1.8） | ローカル | Apache-2.0 |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | 画像、PDF | テキスト | ❌ | ローカル | Apache-2.0 |
| [Azure AI Document Intelligence（現在は Foundry Tools の Azure Content Understanding の一部）](https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence) | PDF、画像 | フィールド / Markdown | ✅ | Azure | 商用 |
| [Amazon Textract](https://aws.amazon.com/textract/) | PDF、画像 | テキスト / フォーム / 表 | ✅ | AWS | 商用 |
| [Reducto](https://reducto.ai/) | PDF、複雑なレイアウト | 構造化 JSON | ✅ | ホスト API | 商用 |

---

### 🔎 Web 検索 & クロール API

| API / ツール | 機能 | 出力 | デプロイ | 価格 | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Firecrawl](https://github.com/firecrawl/firecrawl) | クロール、スクレイプ、抽出 | Markdown / JSON | 自前 / クラウド | 無料枠 + 従量 | AGPL-3.0 コア；MIT SDK |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | LLM 向けクロール | Markdown | 自前 | 無料 | Apache-2.0 |
| [Tavily](https://tavily.com/) | エージェント向け検索 | JSON 回答 / 結果 | ホスト | 従量制 | 商用 |
| [Brave Search API](https://brave.com/search/api/) | 独立系 Web インデックス | JSON | ホスト | 従量制 | 商用 |
| [Exa](https://exa.ai/) | ニューラル検索 + コンテンツ | JSON / テキスト | ホスト | 従量制 | 商用 |
| [Jina Reader](https://jina.ai/reader/) | URL から Markdown | Markdown | ホスト | 無料枠 + 従量 | 商用 |
| [SerpAPI](https://serpapi.com/) | 検索エンジン結果ページ | JSON | ホスト | 従量制 | 商用 |
| [Perplexity API](https://docs.perplexity.ai/) | 検索根拠付き回答 | テキスト + 引用 | ホスト | トークン / リクエスト | 商用 |
| [Playwright](https://github.com/microsoft/playwright) | スクリプト型ブラウザ取得 | DOM / スクリーンショット | 自前 | 無料 | Apache-2.0 |
| [Browserbase](https://www.browserbase.com/) | ヘッドレスブラウザセッション | DOM / スクリーンショット | ホスト | 従量制 | 商用 |

---
### 🧾 構造化出力ライブラリ

| ライブラリ | 方式 | スキーマ源 | プロバイダ | ストリーミング | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Outlines](https://github.com/dottxt-ai/outlines) | 制約付きデコーディング | JSON Schema / 正規表現 / CFG | ローカル + OpenAI | ✅ | Apache-2.0 |
| [Instructor](https://github.com/567-labs/instructor) | 検証 + 再試行 | Pydantic / Zod モデル | 15+ プロバイダ | ✅ | MIT |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 型付きエージェント基盤 | Pydantic モデル | マルチプロバイダ | ✅ | MIT |
| [Guidance](https://github.com/guidance-ai/guidance) | テンプレート生成 | 正規表現 / 文法 / JSON | ローカル + API | ✅ | MIT |
| [BAML](https://github.com/BoundaryML/baml) | スキーマ優先 DSL | BAML スキーマ | マルチプロバイダ | ✅ | Apache-2.0 |
| [LMQL](https://github.com/eth-sri/lmql) | クエリ言語 | 制約 | ローカル + API | ✅ | Apache-2.0 |
| [TypeChat](https://github.com/microsoft/TypeChat) | TypeScript 型 | TS インターフェース | OpenAI + ほか | ⚠️ | MIT |
| [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | ネイティブ JSON schema モード | JSON Schema | OpenAI | ✅ | プロバイダ条件 |

制約付きデコーディングが保証するのは構文であり、真実性ではありません。意味と業務ルールは別途検証してください。

---

### 🎛️ ファインチューニング & RL フレームワーク

| フレームワーク | 手法 | 分散 | 選好 / RL | ローカル | ライセンス | 備考 |
| --- | --- | --- | --- | --- | --- | --- |
| [Unsloth](https://github.com/unslothai/unsloth) | LoRA / QLoRA、SFT、RL | ⚠️ マルチ GPU | ✅ GRPO / DPO | ✅ | Apache-2.0 | 単一 GPU の高速微調整 |
| [TRL](https://github.com/huggingface/trl) | SFT、DPO、GRPO、PPO | ✅ Accelerate / FSDP | ✅ | ✅ | Apache-2.0 | Hugging Face の参照スタック |
| [PEFT](https://github.com/huggingface/peft) | LoRA、IA3、アダプタ | ✅ | ❌ | ✅ | Apache-2.0 | アダプタライブラリ |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | SFT、DPO、GRPO、QLoRA | ✅ FSDP / DeepSpeed | ✅ | ✅ | Apache-2.0 | YAML 設定駆動 |
| [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) | SFT、DPO、KTO、ORPO | ✅ | ✅ | ✅ | Apache-2.0 | 幅広いモデル対応 |
| [verl](https://github.com/volcengine/verl) | PPO、GRPO、DAPO | ✅ Ray / FSDP / Megatron | ✅ | ✅ | Apache-2.0 | 大規模エージェント RL |
| [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | PPO、GRPO、REINFORCE++ | ✅ Ray / vLLM | ✅ | ✅ | Apache-2.0 | RLHF パイプライン |
| [NVIDIA Molt](https://github.com/NVIDIA-NeMo/labs-molt) | GRPO、RLOO、GAE | ✅ Ray / vLLM | ✅ | ✅ | Apache-2.0 | PyTorch ネイティブのエージェント RL |
| [Ray RLlib](https://github.com/ray-project/ray) | PPO、IMPALA、カスタム | ✅ Ray | ✅ | ✅ | Apache-2.0 | 汎用 RL ライブラリ |
| [torchtune](https://github.com/meta-pytorch/torchtune) | SFT、DPO、LoRA | ✅ FSDP | ✅ DPO | ✅ | BSD-3-Clause | PyTorch ネイティブのレシピ |

フロンティアモデルの微調整は知識追加の最も安価な手段とは限りません。まず検索とプロンプティングを試し、破滅的忘却を評価してください。

---

### 🔁 ワークフロー自動化

| ツール | モデル | エージェントノード | 自前 | 連携数 | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [n8n](https://github.com/n8n-io/n8n) | コードノード付きビジュアル DAG | ✅ AI Agent ノード | ✅ | 400+ | Fair-code（Sustainable Use） |
| [Zapier](https://zapier.com/) | トリガー-アクション Zap | ✅ Agents | ❌ | 7,000+ | 商用 |
| [Make](https://www.make.com/) | ビジュアルシナリオ | ✅ AI エージェント | ❌ | 2,000+ | 商用 |
| [Activepieces](https://github.com/activepieces/activepieces) | オープンソース自動化 | ✅ | ✅ | 500+ | MIT コア |
| [Dify](https://github.com/langgenius/dify) | LLM アプリ + エージェントワークフロー | ✅ | ✅ | ✅ | Dify Open Source License |
| [Coze Studio](https://github.com/coze-dev/coze-studio) | ビジュアルエージェントビルダー | ✅ | ✅ | ✅ | Apache-2.0 |
| [Windmill](https://github.com/windmill-labs/windmill) | スクリプト駆動ワークフロー | ✅ | ✅ | ✅ | AGPL-3.0 |
| [Node-RED](https://github.com/node-red/node-red) | フロー型プログラミング | ⚠️ | ✅ | ✅ | Apache-2.0 |
| [Temporal](https://github.com/temporalio/temporal) | 耐久性のある実行 | ⚠️ コード優先 | ✅ | ✅ SDK 経由 | MIT |
| [Pipedream](https://pipedream.com/) | コード優先ワークフロー | ✅ | ⚠️ | 2,000+ | 商用 |

---

### 🧮 Text-to-SQL & 分析エージェント

| ツール | 方式 | ウェアハウス | 自前 | デプロイ | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Wren AI](https://github.com/Canner/WrenAI) | セマンティックレイヤー + SQL 生成 | Postgres、BigQuery、Snowflake ほか | ✅ | クラウド / 自前 | Apache-2.0（core、sdk、skills、examples、root）；docs は CC BY 4.0；AGPL-3.0 の本文は将来のモジュール用に予約 |
| [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | エージェント型データアプリ基盤 | コネクタ経由で多数 | ✅ | 自前 | MIT |
| [Dataherald](https://github.com/Dataherald/dataherald) | 企業向け自然言語→SQL | Postgres、Snowflake、BigQuery | ✅ | 自前 / クラウド | Apache-2.0 |
| [SQLGlot](https://github.com/tobymao/sqlglot) | SQL 解析と変換 | 20+ 方言 | ✅ | ライブラリ | MIT |
| [Snowflake Cortex Analyst](https://www.snowflake.com/en/product/features/cortex/) | マネージド text-to-SQL | Snowflake | ❌ | マネージド | 商用 |
| [Databricks Genie](https://www.databricks.com/product/genie) | 対話型分析 | Databricks | ❌ | マネージド | 商用 |
| [BigQuery data agents](https://cloud.google.com/bigquery/docs) | マネージド自然言語分析 | BigQuery | ❌ | マネージド | 商用 |
| [Databricks Genie One](https://www.databricks.com/blog/introducing-genie-one-genie-ontology-and-genie-agents) | 企業分析エージェント | Databricks | ❌ | マネージド | 商用 |

Text-to-SQL の品質はモデルよりも、スキーマ文書、統制された指標、テストクエリに左右されます。

---

### ☎️ カスタマーサービスエージェント

| プラットフォーム | エージェント種別 | チャネル | 有人引き継ぎ | デプロイ | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Intercom Fin](https://fin.ai/) | 問い合わせ解決エージェント | チャット、メール、メッセンジャー | ✅ | SaaS | 商用 |
| [Zendesk AI](https://www.zendesk.com/service/ai/) | サポート + トリアージ | チャット、メール、音声 | ✅ | SaaS | 商用 |
| [Salesforce Agentforce](https://www.salesforce.com/agentforce/) | サービス / セールスエージェント | オムニチャネル | ✅ | SaaS | 商用 |
| [Sierra](https://sierra.ai/) | ブランドサポートエージェント | チャット、音声 | ✅ | SaaS | 商用 |
| [Decagon](https://decagon.ai/) | サポート自動化 | チャット、メール | ✅ | SaaS | 商用 |
| [Ada](https://www.ada.cx/) | 自動サポート | チャット、音声、メール | ✅ | SaaS | 商用 |
| [Cognigy](https://www.cognigy.com/) | コンタクトセンターエージェント | 音声、チャット | ✅ | SaaS / オンプレ | 商用 |
| [Chatwoot](https://github.com/chatwoot/chatwoot) | 受信箱 + AI 支援返信 | チャット、メール、SNS | ✅ | 自前 / クラウド | MIT |
| [Kore.ai Artemis](https://www.kore.ai/) | 企業サービスエージェント | 音声、チャット、メール | ✅ | SaaS / オンプレ | 商用 |

---
### 📱 パーソナル AI アシスタント（2026）

| アシスタント | 用途 | ホスティング | チャネル | ローカルモデル | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [OpenClaw](https://github.com/openclaw/openclaw) | メッセージ、スキル、メモリ、定期タスク | 自前ランタイム | ✅ 多数の IM | ✅ | MIT |
| [Khoj](https://github.com/khoj-ai/khoj) | 個人知識の検索と調査 | 自前 / マネージド | Web、デスクトップ、チャット | ✅ | AGPL-3.0 |
| [Jan](https://github.com/janhq/jan) | デスクトップモデルチャット | ローカルデスクトップ | デスクトップ UI | ✅ | Apache-2.0 |
| [LM Studio](https://lmstudio.ai/) | ローカルモデル管理とチャット | ローカルデスクトップ | デスクトップ + ローカル API | ✅ | プロプライエタリ無償 |
| [Perplexity](https://www.perplexity.ai/) | 検索根拠付き回答と調査 | マネージド | Web、モバイル | ❌ | 商用 |
| [Claude](https://claude.ai/) | チャット、プロジェクト、接続ツール | マネージド | Web、デスクトップ、モバイル | ❌ | 商用 |
| [Zo Computer](https://zo.computer/) | エージェント、コード、チーム向けの共有 API ファーストクラウド | マネージドクラウド | Web | ❌ | 商用 |
| [Linger](https://github.com/simplexai-labs/linger) | ローカル優先の PC パーソナルエージェント | ローカル PC | デスクトップ | ✅ | ソース公開 |
| [Nova Personal Agent](https://github.com/deepnovacore/NovaPersonalAgent) | 音声優先のローカルエージェント | 端末上の PC / スマホ | 音声、モバイル | ✅ | GPL-3.0 |
| [GuaDa AI](https://gitee.com/zhendongdong/guada_ai) | RAG と MCP を備えたローカル ReAct ワークステーション | 自前 | デスクトップ、Web、IM | ✅ | MIT |

---

### 🏠 セルフホスト型パーソナルアシスタント

| アシスタント | 用途 | UI | ローカルモデル | MCP | ライセンス |
| --- | --- | --- | --- | --- | --- |
| [Open WebUI](https://github.com/open-webui/open-webui) | Ollama と API 上の自前チャット | Web | ✅ | ✅ | Open WebUI License（BSD-3 + ブランド条項） |
| [LibreChat](https://github.com/danny-avila/LibreChat) | マルチプロバイダのチャットとエージェント | Web | ✅ | ✅ | MIT |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | ワークスペースチャット + 文書 + エージェント | デスクトップ / Web | ✅ | ✅ | MIT |
| [LobeChat](https://github.com/lobehub/lobe-chat) | プラグインとエージェント付きチャット UI | Web / デスクトップ | ✅ | ✅ | LobeHub Community License（Apache-2.0 に追加条項；派生物を商用配布するには商用ライセンスが必要） |
| [Jan](https://github.com/janhq/jan) | オフラインのデスクトップアシスタント | デスクトップ | ✅ | ⚠️ | Apache-2.0 |
| [OpenClaw](https://github.com/openclaw/openclaw) | スキル付き個人エージェントランタイム | CLI + IM | ✅ | ✅ | MIT |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | ツールとメモリを備えたエージェント基盤 | CLI + メッセージ | ✅ | ⚠️ | MIT |
| [Khoj](https://github.com/khoj-ai/khoj) | 自分の文書に対するセカンドブレイン | Web / デスクトップ | ✅ | ⚠️ | AGPL-3.0 |
| [Chatbox](https://github.com/chatboxai/chatbox) | デスクトップのマルチプロバイダクライアント | デスクトップ | ✅ | ⚠️ | GPL-3.0 |
| [Cherry Studio](https://github.com/CherryHQ/cherry-studio) | デスクトップのマルチプロバイダクライアント | デスクトップ | ✅ | ✅ | AGPL-3.0 |

セルフホストはシート課金を減らしますが、モデル・セキュリティ・更新のコストを内製化します。両方を予算に入れてください。

---

### 🔌 MCP サーバー — 主要インテグレーション

| サーバー | 用途 | トランスポート | 認証 | 公式 | 状態 |
| --- | --- | --- | --- | --- | --- |
| [GitHub MCP](https://github.com/github/github-mcp-server) | リポジトリ、Issue、PR、Actions | stdio / リモート HTTP | OAuth / PAT | ✅ GitHub | ✅ 保守中 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | ブラウザ自動化 | stdio | ローカルプロセス | ✅ Microsoft | ✅ 保守中 |
| [Filesystem MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | ローカルファイルアクセス | stdio | 許可ディレクトリ | ✅ リファレンス | ✅ 保守中 |
| [Brave Search MCP](https://github.com/brave/brave-search-mcp-server) | Web、画像、動画、ニュース検索 | stdio | API キー | ✅ Brave | ✅ 保守中 |
| [Notion MCP](https://developers.notion.com/guides/mcp/overview) | Notion ワークスペースアクセス | リモート HTTP | OAuth | ✅ Notion | ✅ 保守中 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | DevTools の検査とデバッグ | stdio | ローカルブラウザ | ✅ Chrome チーム | ✅ 保守中 |
| [AWS MCP Server](https://github.com/awslabs/mcp) | AWS サービス操作 | stdio / リモート | IAM / SigV4 | ✅ AWS | ✅ 保守中 |
| [Composio MCP](https://github.com/ComposioHQ/composio) | マネージドツールキットと認証 | リモート HTTP | OAuth | ✅ Composio | ✅ 保守中 |

公式提供は独立したセキュリティ監査を意味しません。各サーバーの権限、由来、保守状況、ネットワークアクセスを確認してください。

---

### 🏢 エンタープライズ AI エージェントプラットフォーム

| プラットフォーム | 用途 | エージェントビルダー | ガバナンス | デプロイ | ライセンス / 条件 |
| --- | --- | --- | --- | --- | --- |
| [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview) | エージェントの構築・配備・統制 | ✅ ポータル + SDK | ✅ Entra、コンテンツ安全 | Azure | 商用 |
| [Salesforce Agentforce 360](https://www.salesforce.com/agentforce/) | CRM ワークフローのエージェント | ✅ Agent Builder | ✅ Trust Layer | SaaS | 商用 |
| [SAP Joule](https://www.sap.com/products/artificial-intelligence/ai-assistant.html) | 役割とプロセスを理解するアシスタント | ✅ Joule Studio | ✅ | SAP BTP / クラウド | 商用 |
| [Google Gemini Enterprise](https://cloud.google.com/gemini-enterprise) | 業務データ上の企業エージェント | ✅ Agent Builder | ✅ IAM、DLP | Google Cloud | 商用 |
| [IBM watsonx Orchestrate](https://www.ibm.com/products/watsonx/orchestrate) | マルチエージェント編成と統制 | ✅ ローコード | ✅ | SaaS / オンプレ | 商用 |
| [ServiceNow AI Agents](https://www.servicenow.com/products/ai-agents.html) | ServiceNow ワークフロー上のエージェント | ✅ AI Agent Studio | ✅ AI Control Tower | SaaS | 商用 |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | マネージドなエージェント実行基盤とゲートウェイ | ✅ | ✅ IAM、ガードレール | AWS | 商用 |
| [Alibaba Cloud AgentCore](https://www.alibabacloud.com/en/product/agentcore) | 企業エージェントの構築と実行 | ✅ | ✅ | Alibaba Cloud | 商用 |
| [Dify](https://github.com/langgenius/dify) | ビジュアル LLM アプリとエージェント基盤 | ✅ | ⚠️ | 自前 / クラウド | Dify Open Source License |
| [Kore.ai Artemis](https://www.kore.ai/) | 企業エージェント基盤 | ✅ ABL | ✅ | SaaS / オンプレ | 商用 |

製品名やフレームワークのライセンスはコンプライアンスを意味しません。選択したサービス、地域、契約、統制、データフローを確認してください。

---

### 📏 埋め込みモデル

*公式仕様を 2026-12-10 まで確認。「ローカル」はダウンロード可能なウェイトを指し、商用可否やハードウェア適合を保証しません。比較不能なトラックの近似 MTEB スコアは削除しました。*

| モデル | 次元 | 入力上限 | 入力 | デプロイ | Matryoshka | ライセンス |
| --- | --- | --- | --- | --- | --- | --- |
| [text-embedding-3-large / small](https://developers.openai.com/api/docs/guides/embeddings) | 3072 / 1536 | 8192 | テキスト | ホスト | ✅ | プロバイダ条件 |
| [Cohere Embed v4](https://docs.cohere.com/docs/cohere-embed) | 256–1536 | 128K | マルチモーダル | ホスト | ✅ | プロバイダ条件 |
| [Gemini Embedding 2](https://ai.google.dev/gemini-api/docs/embeddings) | 128–3072 | 8192 | マルチモーダル | ホスト | ✅ | プロバイダ条件 |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | 1024 | 8192 | テキスト | オープンウェイト | ❌ | MIT |
| [Jina Embeddings v4](https://huggingface.co/jinaai/jina-embeddings-v4) | 128–2048 | 32768 | マルチモーダル | オープンウェイト | ✅ | Qwen Research License |
| [Nomic Embed Text v2 MoE](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe) | 256–768 | 512 | テキスト | オープンウェイト | ✅ | Apache-2.0 |
| [Voyage 4 / large / lite](https://docs.voyageai.com/docs/embeddings) | 256–2048 | 32000 | テキスト | ホスト | ✅ | プロバイダ条件 |
| [Voyage 4 Nano](https://huggingface.co/voyageai/voyage-4-nano) | 256–2048 | 32000 | テキスト | オープンウェイト | ✅ | Apache-2.0 |
| [Qwen3-Embedding-8B](https://huggingface.co/Qwen/Qwen3-Embedding-8B) | 32–4096 | 32K | テキスト | オープンウェイト | ✅ | Apache-2.0 |
| [Qwen3-Embedding-4B](https://huggingface.co/Qwen/Qwen3-Embedding-4B) | 32–2560 | 32K | テキスト | オープンウェイト | ✅ | Apache-2.0 |
| [Qwen3-VL-Embedding 2B / 8B](https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B) | 64–2048 / 4096 | 32K | マルチモーダル | オープンウェイト | ✅ | Apache-2.0 |
| [Mistral Multimodal Embed](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) | 1024 | — | マルチモーダル | オープンウェイト | ❌ | Apache-2.0 |
| [WeMM-Embedding-Omni](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B) | 64–4096 | — | オムニモーダル（テキスト/画像/文書/音声/動画） | オープンウェイト | ✅ | Apache-2.0（重み） |
| [SPECTER3-base](https://huggingface.co/allenai/specter3-base) | 256–1024 | 32K | テキスト（論文/特許） | オープンウェイト | ✅ | Apache-2.0 |

次元、モダリティ、チャンク長は検索評価に基づいて選んでください。[Qwen3-VL-Reranker](https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B) は検索後のクエリ/文書ペアを再順位付けするもので、埋め込み索引の代替ではありません。

---
### 🛡️ エージェントセキュリティツール

| ツール | 用途 | レイヤー | デプロイ | ライセンス | 状態 |
| --- | --- | --- | --- | --- | --- |
| [Snyk Agent Scan](https://github.com/snyk/agent-scan) | エージェント、MCP サーバー、スキルの検出とスキャン | 検出 / スキャン | CLI | Apache-2.0 | ✅ 現行 |
| [LLM Guard](https://github.com/protectai/llm-guard) | 入力/出力のサニタイズ | プロンプトファイアウォール | 自前 | MIT | ⚠️ archived 2026-07-09 |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | バリデータと構造化安全検査 | 出力検証 | ライブラリ / サーバー | Apache-2.0 | ✅ |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | プログラマブルな対話ガードレール | 対話ポリシー | 自前 | Apache-2.0 | ✅ |
| [Lakera Guard](https://www.lakera.ai/) | プロンプトインジェクション検出 | プロンプトファイアウォール | SaaS | 商用 | ✅ |
| [Prompt Armor](https://promptarmor.com/) | プロンプトインジェクション検出 | プロンプトファイアウォール | SaaS | 商用 | ✅ |
| [Microsoft Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) | ジェイルブレイクと間接攻撃の検出 | コンテンツ安全 | Azure | 商用 | ✅ |
| [AWS Greenlight](https://aws.amazon.com/) | 自動推論によるポリシー執行 | ポリシーエンジン | AWS プレビュー | 商用 | 🧪 プレビュー |
| [AWS Continuum](https://aws.amazon.com/) | サプライチェーン、MCP、脅威の統制 | プラットフォーム | AWS マネージド | 商用 | 🧪 preview |
| [Garak](https://github.com/NVIDIA/garak) | LLM 脆弱性スキャン | レッドチーミング | CLI | Apache-2.0 | ✅ |
| [PyRIT](https://github.com/microsoft/PyRIT) | リスク特定ツールキット | レッドチーミング | ライブラリ | MIT | ✅ |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | エージェント向けプロンプトインジェクション基準 | 評価 | ライブラリ | MIT | ✅ |

検出は防御の一層であり、分離境界でも、悪意ある指示の実行を防ぐ保証でもありません。

---

### 🖥️ コンピュータ使用 & デスクトップエージェント

| ツール | 用途 | 制御面 | デプロイ | ライセンス | 境界 |
| --- | --- | --- | --- | --- | --- |
| [Claude Computer Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | スクリーンショット、マウス、キーボード操作 | モデルツール | API | プロバイダ条件 | VM はアプリ側が用意 |
| [Open Vetta](https://github.com/openvetta/open-vetta) | デスクトップ + CLI + IM エージェント | ネイティブアプリ | ローカル | Apache-2.0 | `lite` ビルドはローカル |
| [LiveAgent](https://github.com/Stack-Cairn/LiveAgent) | デスクトップ + WebUI エージェント | シェル + ネイティブアプリ | ローカル | MIT | プロセス監督 |
| [ChatGPT Agent](https://openai.com/) | ホスト型ブラウジングと PC タスク | 仮想ブラウザ | ホスト | 商用 | クラウド VM |
| [Manus AI](https://manus.im/) | 汎用タスクエージェント | 仮想コンピュータ | ホスト | 商用 | クラウドサンドボックス |
| [Open Interpreter](https://github.com/openinterpreter/open-interpreter) | 低コストモデル向けのコーディングエージェント。コンピュータ操作は QA スキル | シェル + コード | ローカル | Apache-2.0 | macOS、Linux、Windows のネイティブ OS サンドボックス |
| [UFO](https://github.com/microsoft/UFO) | Windows アプリ自動化 | Windows UI Automation | ローカル | MIT | Windows のみ |
| [Screenpipe](https://github.com/screenpipe/screenpipe) | 画面録画とコンテキスト | 画面キャプチャ | ローカル | 商用ライセンス（リポジトリの LICENSE.md を参照） | 録画レイヤーのみ |
| [Microsoft Sico](https://www.microsoft.com/) | GUI グラウンディングモデル | モデル | ローカル / API | モデルカード参照 | 研究プレビュー |

デスクトップ制御はタスク単位で範囲を限定してください。スクリーンショットとクリックのループは、ユーザーが見えるものをすべて読み取れます。

---

### 🤖 Physical AI プラットフォーム

| プラットフォーム | 範囲 | コード / ウェイト | インターフェース | シミュレーション | ハードウェア |
| --- | --- | --- | --- | --- | --- |
| [NVIDIA Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) | ヒューマノイド VLA | Apache-2.0 | ポリシー API / 微調整 | Isaac / LIBERO | NVIDIA GPU |
| [ROS 2 Lyrical Luth](https://docs.ros.org/en/rolling/Get-Started/Releases/Release-Lyrical-Luth.html) | ロボットミドルウェア | オープンソース；パッケージ毎に異なる | C++ / Python | Gazebo | ベンダーロボット |
| [Gemini Robotics ER 2](https://ai.google.dev/gemini-api/docs/robotics-overview) | 身体性推論 | プロプライエタリ / プレビュー | Gemini API / Live API | 自前環境 | パートナーロボット |
| [Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega) | 3D 再構成と位置推定 | プロプライエタリ | 商用基盤 | 実環境からシミュレーション | カメラリグ |
| [Unitree SDK2](https://github.com/unitreerobotics/unitree_sdk2) | ロボット制御 | BSD-3-Clause | C++ / DDS | モデル依存 | Unitree ロボット |
| [Boston Dynamics Spot SDK](https://dev.bostondynamics.com/) | Spot アプリ | SDK ソース；ハードはプロプライエタリ | Python / gRPC | ハード / ペイロード | Spot |
| [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) | ロボット物理 | Apache-2.0 | Python | ネイティブシミュレーション | GPU |
| [Newton](https://github.com/newton-physics/newton) | 微分可能ロボット物理 | Apache-2.0 | Python / Warp | ネイティブシミュレーション | NVIDIA GPU |
| [LeRobot](https://github.com/huggingface/lerobot) | ロボット学習 | Apache-2.0 コード；ウェイトは様々 | Python | ポリシー / データセット評価 | SO-100 / ベンダーアーム |
| [Physical Intelligence openpi](https://github.com/Physical-Intelligence/openpi) | ロボットポリシー（π0 系） | Apache-2.0 コード；ウェイトは様々 | Python | ポリシー評価 | ベンダーアーム |

---

### 🇨🇳 中国語 AI モデル — ヘッドトゥヘッド

*2026-12-09 まで確認。能力とアクセスの比較であり、共通の中国語ベンチマーク順位ではありません。ホスト価格と地域条件はエンドポイント毎に異なります。*

| モデル | プロバイダ | タスク / モダリティ | コンテキスト | ウェイト | ライセンス | ホスト API |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Alibaba | マルチモーダル | — | ✅ | Apache-2.0 | ✅ |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Alibaba | マルチモーダル | — | ✅ | Qwen Community 1.0 | ✅ |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Alibaba | マルチモーダル | — | ✅ | Apache-2.0 | ✅ |
| [DeepSeek V4-Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | DeepSeek | テキスト推論 / コーディング | 1M | ✅ | MIT | ✅ |
| [DeepSeek V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | DeepSeek | テキスト、画像 / コーディング | 1M | ✅ | MIT | ✅ |
| [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) | Moonshot AI | マルチモーダル | — | ✅ | Kimi K3 License | ✅ |
| [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Moonshot AI | マルチモーダル / コーディング | — | ✅ | Kimi K3.1 Pro License | ✅ |
| [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) | Z.ai | マルチモーダル / コーディング | 1M | ✅ | GLM-5.4 License | ✅ |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | Z.ai | マルチモーダル | 1M | ✅ | MIT | ✅ |
| [MiniMax M4](https://www.minimax.io/blog/m4) | MiniMax | マルチモーダル / コーディング | — | ⚠️ 公開予定 | プロバイダ条件 | ✅ |
| [Hunyuan Hy3](https://huggingface.co/tencent/Hy3) | Tencent | 推論 / ツール使用 | — | ✅ | Apache-2.0 | ✅ |
| [Tencent Hy4](https://huggingface.co/tencent/Hy4) | Tencent | マルチモーダル / 推論 | 1M | ✅ | Tencent Hy License | ✅ |
| [StepFun Step 5 Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) | StepFun | マルチモーダル / 推論 | 1M | ✅ | StepFun 独自 | ✅ |
| [ERNIE 5.5 Flash Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Baidu | 推論 / コーディング | — | ✅ | Apache-2.0 | ✅ |
| [Baichuan-M3-235B](https://huggingface.co/baichuan-inc/Baichuan-M3-235B) | Baichuan | 医療領域テキスト | — | ✅ | Apache-2.0 | ✅ |

---

### 📊 メタ比較 — オーケストレーション vs フレームワーク vs IDE

| カテゴリ | 代表ツール | 向いている用途 | 抽象度 | 柔軟性 | 運用負荷 |
| --- | --- | --- | --- | --- | --- |
| **オーケストレーション基盤** | Dify、n8n、Langflow | 非エンジニア、迅速な配備 | 非常に高い | 低〜中 | 低 |
| **エージェントフレームワーク** | LangGraph、CrewAI、Mastra、OpenAI Agents SDK | 独自エージェントを作るエンジニア | 中 | 高 | 中 |
| **エージェント IDE / コーディングエージェント** | Claude Code、Cursor、Cline、Devin | ペアプログラミングする開発者 | 低 | 非常に高い | 低〜中 |
| **ローコードビルダー** | Voiceflow、Botpress、Microsoft Copilot Studio | 事業・プロダクトチーム | 非常に高い | 低 | 低 |
| **AI ネイティブアプリ基盤** | Vertex AI Agent Builder、Azure AI Foundry | マネージド基盤を持つ企業 | 高 | 中 | 中 |
| **パーソナルエージェントランタイム** | OpenClaw、Letta、Hermes Agent | 常駐アシスタントを求める個人 | 中 | 中 | 中 |

---

### 📱 モバイル AI フレームワーク

| フレームワーク | 用途 | オンデバイス推論 | プラットフォーム | ライセンス | 境界 |
| --- | --- | --- | --- | --- | --- |
| [MLX](https://github.com/ml-explore/mlx) | Apple シリコン向け配列フレームワーク | ✅ | Apple シリコン | MIT | デバイス / OS 対応はバインディング次第 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 量子化 C/C++ 推論 | ✅ | iOS / Android（ビルド経由） | MIT | デバイス毎のビルドとメモリ設計が必要 |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | クロスプラットフォーム ML タスク | ✅ | Android / iOS / Web | Apache-2.0 | 対応タスクはプラットフォーム毎に異なる |
| [Core ML](https://developer.apple.com/documentation/coreml) | Apple プラットフォームの推論 | ✅ | Apple プラットフォーム | プロプライエタリ SDK | デバイス毎に変換とテスト |
| [Google AI Edge](https://developers.google.com/edge) | オンデバイス配備ツール | ✅ | Android / iOS / Web | Apache-2.0 | 対応ランタイムを選択 |
| [Qualcomm AI Hub](https://aihub.qualcomm.com/) | Snapdragon 向けモデル最適化 | ✅ | Snapdragon 端末 | 商用条件 | チップセット互換性を確認 |
| [ExecuTorch](https://github.com/pytorch/executorch) | PyTorch オンデバイスランタイム | ✅ | Android / iOS | BSD-3-Clause | 演算子とモデル対応は版により異なる |

## 🗺️ シナリオガイド — 何に何を使うべきか

*117 シナリオと適切なツールの対応。毎週更新。*

---

### 🏗️ 構築: コーディングエージェント

以下は構築の出発点であり、性能順位や固定料金の見積もりではない。確認日 2026-12-09。

**スタートアップ向けコーディングエージェントを作りたい**
→ **Deep Agents** または **OpenHands**、**E2B** か **OpenSandbox** の実行環境、**Langfuse** のトレースから始め、自分のリポジトリ課題で成功率とモデル費用を測る（2026-12 確認）。
- **Deep Agents** — 向いている：LangGraph 上のサブエージェント、ファイル、メモリ、スキルを備えた MIT のハーネスが欲しいとき。注意点：モデル、サンドボックス、評価は自分で用意し、単価はハーネスが決めない（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **OpenHands** — 向いている：SDK とランタイムを備えた、リポジトリ作業向けのオープンなソフトウェアエージェント基盤が欲しいとき。注意点：現行 README は Agent Canvas を管理画面として示し、beta とは書いていない。その UI は中核ランタイムとは別の面として扱う（[リポジトリ](https://github.com/OpenHands/OpenHands)）。
- **E2B** — 向いている：生成コードをエージェントのホスト上ではなく、ホスト型サンドボックスで動かしたいとき。注意点：この Apache-2.0 プロジェクトはクラウドサンドボックスで、時間と外向き通信はモデルトークンと別（[リポジトリ](https://github.com/e2b-dev/E2B)）。
- **OpenSandbox** — 向いている：Docker または Kubernetes と、サンドボックス単位の通信制御がある Apache-2.0 のサンドボックスが欲しいとき。注意点：隔離の強さは選んだランタイムと通信方針次第（[リポジトリ](https://github.com/opensandbox-group/OpenSandbox)）。
- **Langfuse** — 向いている：トレース、採点、プロンプト履歴が必要で、セルフホストもしたいとき。注意点：マスキングしないとトレースにソースと秘密情報が残る（[リポジトリ](https://github.com/langfuse/langfuse)）。

**セキュリティ制御付き企業コーディングエージェントを選びたい**
→ ID、監査、保存、ネットワーク要件で **GitHub Copilot**、**Cursor**、**Devin** を比較する。プライバシー設定は、処理がすべて自社基盤内で完結することを意味しない（2026-12 確認）。
- **GitHub Copilot** — 向いている：チームがすでに GitHub 上で働き、同じテナントでエージェント、CLI、管理方針を使いたいとき。注意点：ローカルサンドボックスと許可モデルは管理設定であり、自動では有効にならない（[変更履歴](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available)）。
- **Cursor** — 向いている：ローカルとクラウドのエージェント、チームのモデル制御があるエディタが欲しいとき。注意点：Privacy Mode は学習利用を止めるが、すべての処理が自社網内とは限らない（[セキュリティ](https://cursor.com/security)）。
- **Devin** — 向いている：長めのリポジトリ作業を任せ、デスクトップアプリや常駐ボットも使いたいとき。注意点：Windsurf は 2026-06-02 に Devin Desktop へ改名され、委任にはリポジトリ権限と費用上限が必要（[改名](https://devin.ai/blog/windsurf-is-now-devin-desktop/)）。
- **Claude Code** — 向いている：端末または IDE で Anthropic のモデルを使い、労力設定と監査イベントを管理したいとき。注意点：リポジトリを信頼するとフォルダ外の文脈を取り込むことがある。初回実行前に `CLAUDE.md` を確認（[ドキュメント](https://code.claude.com/docs/en/overview)）。

**OSS コーディングエージェントをセルフホストしたい**
→ ソフトウェアエージェント基盤は **OpenHands**、端末エージェントは **OpenCode** か **goose**、エディタは **Cline**、Git 中心のペア作業は **Aider**。各ライセンスとモデル要求の送信先を確認する（2026-12 確認）。
- **OpenHands** — 向いている：チームの作業も含め、自分で動かせる基盤が欲しいとき。注意点：設定したモデルがホスト型 API なら、UI をセルフホストしてもデータはローカルに留まらない（[リポジトリ](https://github.com/OpenHands/OpenHands)）。
- **OpenCode** — 向いている：MCP とデスクトップアプリ付きのオープンな端末コーディングエージェントが欲しいとき。注意点：anomalyco/opencode であり、アーカイブ済みの opencode-ai/opencode ではない（[リリース](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)）。
- **goose** — 向いている：Agentic AI Foundation がホストする Apache-2.0 のデスクトップ兼 CLI エージェントが欲しいとき。注意点：拡張とモデル提供元は依然としてデータを端末外へ送れる（[リリース](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)）。
- **Cline** — 向いている：エージェントをエディタ内に置き、実行前に確認させたいとき。注意点：2026-12-16 に Replit が買収（Apache-2.0 は継続するがホスト版新規登録終了・クレジット／ClinePass は 2027-01-15 まで）、かつ差分とコマンドを人が実際に読まなければ承認プロンプトは機能しない（[リポジトリ](https://github.com/cline/cline)）。
- **Aider** — 向いている：端末でのペア作業を Git コミットと一緒に進めたいとき。注意点：ソフトは Apache-2.0 でも、接続するモデルは別ライセンスになり得る（[リポジトリ](https://github.com/Aider-AI/aider)）。

**ブラウザー自動化・スクレイピングを行いたい**
→ 実ページの操作は **Browser Use**、act/extract/observe は **Stagehand**、クリックではなく文書が欲しいときは **Firecrawl** か **Crawl4AI**（2026-12 確認）。
- **Browser Use** — 向いている：モデルに実ブラウザでクリック、入力、遷移をさせたいとき。注意点：ログイン、ダイアログ、ボット対策はデモに出ない形で失敗する（[リポジトリ](https://github.com/browser-use/browser-use)）。
- **Stagehand** — 向いている：モデルに生の Playwright ではなく `act`、`extract`、`observe` を使わせたいとき。注意点：ページが変わるとセレクタの推測は外れる（[リポジトリ](https://github.com/browserbase/stagehand)）。
- **Firecrawl** — 向いている：モデル向けに整形したクロール結果と、ホスト型 API が欲しいとき。注意点：サーバーは AGPL-3.0、SDK は MIT なので、サーバー組み込みと SDK 利用の義務は異なる（[リポジトリ](https://github.com/firecrawl/firecrawl)）。
- **Crawl4AI** — 向いている：LLM 向け Markdown を出すオープンソースのクローラーが欲しいとき。注意点：レンダリング、レート制限、robots は自分で運用する（[リポジトリ](https://github.com/unclecode/crawl4ai)）。

**文書処理・PDF 分析エージェントを作りたい**
→ **Docling** か **Unstructured** で解析し、**LlamaIndex** か **Haystack** で検索し、各回答にページと表の出所を残す（2026-12 確認）。
- **Docling** — 向いている：レイアウトを含む、RAG 向けの変換パイプラインが欲しいとき。注意点：解析が綺麗でも回答が正しいとは限らない。検索は別に評価する（[リポジトリ](https://github.com/docling-project/docling)）。
- **Unstructured** — 向いている：多様なファイルをモデル向け要素に変えるコネクタが欲しいとき。注意点：分割品質はスキャン、言語、表の複雑さで変わる（[リポジトリ](https://github.com/Unstructured-IO/unstructured)）。
- **LlamaIndex** — 向いている：検索、引用、クエリパイプラインが中心のとき。注意点：既定の分割は、上書きしないと表や見出しを切る（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Haystack** — 向いている：エージェントを一段とする、エンドツーエンドのパイプラインライブラリが欲しいとき。注意点：パイプラインとモデルは別の選択（[リポジトリ](https://github.com/deepset-ai/haystack)）。

**カスタマーサポートエージェントを作りたい**
→ 視覚的なサポートフローは **Dify**、チケット状態を独自に持つなら **LangGraph**、記録の正が Salesforce なら **Salesforce Agentforce**（2026-12 確認）。
- **Dify** — 向いている：サポート担当がフレームワークのリリースなしでフローを直したいとき。注意点：リポジトリは変更版 Apache-2.0 で、マルチテナントとフロントエンドのブランド表示に追加条件があり、素の MIT ではない。組み込む前に読む（[リポジトリ](https://github.com/langgenius/dify)）。
- **LangGraph** — 向いている：有人引き継ぎ、返金、ツール失敗を明示的な状態グラフにしたいとき。注意点：1.3.0 で Python 3.10 は終了。新規は 3.11 以上（[リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **Salesforce Agentforce** — 向いている：ケース、ナレッジ、アクションがすでに Salesforce にあるとき。注意点：利用権とデータ範囲は契約条件であり、エージェントという名前の性質ではない（[製品](https://www.salesforce.com/agentforce/)）。
- **ServiceNow AI Agents** — 向いている：キューが ServiceNow 上の IT または従業員サービスであるとき。注意点：Agent Studio、Agent Fabric、AI Control Tower は同じ基盤の別部品（[製品](https://www.servicenow.com/products/ai-agents.html)）。

**リサーチ・深掘り調査エージェントを作りたい**
→ マネージドな検索製品は **Perplexity**、自分のファイルは **Khoj**、ツールの循環と引用を自分で持つなら **Deep Agents**（2026-12 確認）。
- **Perplexity** — 向いている：クローラーを運用せず、検索付きの回答が欲しいとき。注意点：マネージドサービスであり、引用ページが誤っていることもある（[サイト](https://www.perplexity.ai/)）。
- **Khoj** — 向いている：自分でホストできるノートと文書が対象のとき。注意点：索引した範囲しか検索せず、ウェブ調査の代わりにはならない（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **Deep Agents** — 向いている：ファイル、サブエージェント、スキルを自分で見直す多段の調査であるとき。注意点：報告が短く見えても、段数はトークン費用を増やす（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **Gemini Notebook** — 向いている：固定した資料に質問し、音声要約も欲しいとき。注意点：2026 年 7 月の NotebookLM からの改名は、引用確認の必要性をなくしていない（[製品](https://notebooklm.google.com/)）。

**データ分析・BI エージェントを作りたい**
→ 状態を持つエージェント、読み取り専用のウェアハウス権限、隔離した計算を組み合わせ、誰かが行動する前に SQL、数値、図表を元データと照合する（2026-12 確認）。
- **WrenAI** — 向いている：管理されたセマンティック層に自然言語で問いたいとき。注意点：保守されているのは現行の Canner/WrenAI。古いチャット中心のアプリは legacy 分岐で、新しいセキュリティ修正はない（[リポジトリ](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 向いている：指標定義と SQL 実行の承認をコードにしたいとき。注意点：データベース権限が許せば、グラフは破壊的な文も実行する（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 向いている：分析がファイルを書き、ツールを呼び、痕跡を残すべきとき。注意点：生成した図表は内部では整合していても、列を間違えることがある（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **Vanna** — 向いている：既存の導入を保守し、コードが凍結されることを受け入れるとき。注意点：GitHub リポジトリは 2026-03-29 にアーカイブされ、読み取り専用（[リポジトリ](https://github.com/vanna-ai/vanna)）。

**デスクトップ操作を自動化したい**
→ 用意された環境では **Claude Computer Use**、Windows は **UFO**、ローカル優先のデスクトップは **Open Vetta** と **PI-Desktop**。**Screenpipe** は文脈の記録であり、操作エージェントそのものではない（2026-12 確認）。
- **Claude Computer Use** — 向いている：対応環境で画面を見て、マウスとキーボードの操作を依頼したいとき。注意点：computer use は `computer_toolset_20260801` で beta を出たが、信頼性と権限は自分のアプリで試す（[ドキュメント](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)）。
- **UFO** — 向いている：対象が Windows アプリケーションの自動化であるとき。注意点：モデルの接続先は設定できるため、スクリーンショットがホスト型モデルへ送られることがある（[リポジトリ](https://github.com/microsoft/UFO)）。
- **Open Vetta** — 向いている：MCP とメッセージングゲートウェイ付きの、ローカル優先デスクトップ、CLI、SDK が欲しいとき。注意点：`lite` のソースビルドにはバックエンドがなく、公式インストーラは任意のホスト型サービスを有効にし得る（[リリース](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)）。
- **PI-Desktop** — 向いている：Electron と Rust ホストの、ローカル優先コーディング向けデスクトップが欲しいとき。注意点：ライセンスは LGPL-3.0 で、Apache-2.0 とは義務が異なる（[リポジトリ](https://github.com/vastsa/PI-Desktop)）。
- **Screenpipe** — 向いている：別のエージェントの文脈として、画面操作をローカルに記録したいとき。注意点：記録はクリックの許可ではない。記憶層として扱い、下流モデルの実行場所を決める（[リポジトリ](https://github.com/screenpipe/screenpipe)）。

**音声対話エージェントを作りたい**
→ **LiveKit Agents** か **Pipecat** でパイプラインを組み、次に **GPT-Live-1.2**（`v1/live/sessions`）、**GPT-Realtime-2.1**（Realtime API）、または **Gemini Live 1** を選ぶ。遅延、割り込み、電話費用を測る（2026-12 確認）。
- **LiveKit Agents** — 向いている：リアルタイムの音声または動画ルームと、OpenTelemetry 型のトレースが欲しいとき。注意点：1.8.0 でトレースの規約が変わった。既存のダッシュボードは移行メモを見る（[リリース](https://github.com/livekit/agents/releases/tag/livekit-agents%401.8.0)）。
- **Pipecat** — 向いている：音声モデルと言語モデルを差し替えられる Python パイプラインが欲しいとき。注意点：コードは BSD-2-Clause でも、各音声ベンダーの規約と遅延は別（[リポジトリ](https://github.com/pipecat-ai/pipecat)）。
- **GPT-Live-1.2** — 向いている：OpenAI の現行の全二重音声 API（ライブ動画を含む）を `v1/live/sessions` で使いたいとき。注意点：これは GPT-Realtime-2.1 ではない。アクティブな音声は 1 分 $0.05、動画付きのアクティブは 1 分 $0.07、スタンバイは 1 分 $0.02（[モデル](https://developers.openai.com/api/docs/models/gpt-live-1.2)）。
- **GPT-Realtime-2.1** — 向いている：OpenAI の現行 Realtime API の音声対音声モデルが欲しいとき。注意点：API 上の全二重音声は GPT-Live-1.2 であり、この Realtime モデルではない。ChatGPT の消費者向け音声製品は両方とも別である（[モデル](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。
- **Gemini Live 1** — 向いている：新しい Gemini Live セッションを始めるとき。注意点：`gemini-4-live` は停止の告知なく引き続き使える。4 Live カードの有料音声の表示価格は、入力が 100 万トークンあたり $3.00 または 1 分あたり $0.005、出力が 100 万トークンあたり $12.00 または 1 分あたり $0.018 のままである（[モデル](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 4 Live** — 向いている：既存の `BidiGenerateContent` 統合がすでに `gemini-4-live` を使っているとき。注意点：Gemini Live 1（`gemini-live-1`）が推奨の本番 Live モデルであり、`gemini-4-live` に停止の告知はない（[モデル](https://aistudio.google.com/docs/models/gemini-4-live)）。

**マルチエージェントを構築したい**
→ 明示的なグラフは **LangGraph**、引き継ぎは **OpenAI Agents SDK**、構成は **Google Agent Development Kit**、TypeScript は **Mastra**。委任する作業ごとに責任者と停止条件を置く（2026-12 確認）。
- **LangGraph** — 向いている：再試行、タイムアウト、ツールを呼べる主体をグラフ上で見えるようにしたいとき。注意点：1.3.0 は Python 3.11 以上が必要（[リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **OpenAI Agents SDK** — 向いている：引き継ぎ、ガードレール、トレースを OpenAI SDK に合わせたいとき。注意点：v1.0.0-alpha.6 はプレリリースで、既定の `max_turns` は無制限。現行安定版は v0.29.0（2026-12-21）（[リリース](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)）。
- **Google Agent Development Kit** — 向いている：ADK 上の Python エージェント、ツール、ワークフローが技術スタックのとき。注意点：2.x の機能線と 1.x の保守線は別リリース（[リポジトリ](https://github.com/google/adk-python)）。
- **Mastra** — 向いている：ワークフロー、メモリ、トレースを TypeScript にしたいとき。注意点：コアは Apache-2.0 で、エンタープライズ向けディレクトリは別規約（[リポジトリ](https://github.com/mastra-ai/mastra)）。
- **CrewAI** — 向いている：役割のクルーとイベント駆動フローで設計するとき。注意点：作業ディレクトリの封じ込めと、役割に渡すツールは自分で管理する（[リポジトリ](https://github.com/crewAIInc/crewAI)）。

**個人 AI アシスタントをセルフホストしたい**
→ 自分の機材でメモリ、スキル、メッセージングが欲しいときは **Hermes Agent** を既定にし、主目的がローカルチャットなら **Open WebUI** か **Jan**（2026-12 確認）。
- **Hermes Agent** — 向いている：メモリを保ち、スキルを作り、メッセージチャネルへ届くセルフホストのエージェントが欲しいとき。注意点：MIT のエージェントでも、設定したモデル端点は呼ぶ。ローカル導入だけではオフラインにならない（[説明](https://nousresearch.com/hermes.md)）。
- **OpenClaw** — 向いている：個人エージェント実行環境でチャネル、スキル、メモリ、定期タスクが欲しいとき。注意点：v2026.12.6 はゲートウェイのデータベース構造を移行する。アップグレード前にバックアップ（[リリース](https://github.com/openclaw/openclaw/releases/tag/v2026.12.6)）。
- **Khoj** — 向いている：すでに持っているノート、文書、画像を検索する助手が欲しいとき。注意点：ナレッジ助手であり、メッセージングの実行環境ではない（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **Open WebUI** — 向いている：複数人がブラウザから Ollama または OpenAI 互換 API を使いたいとき。注意点：任意の 30 日間でエンドユーザーが 50 人を超えると、書面の許可かエンタープライズライセンスがない限り Open WebUI のブランドを外せない（[ライセンス](https://github.com/open-webui/open-webui/blob/main/LICENSE)）。
- **LibreChat** — 向いている：複数提供者、エージェント、MCP を一つの MIT ライセンスの多ユーザー UI にまとめたいとき。注意点：データベースと設定は自分で運用し、接続したモデルキーはすべてデータフローの判断になる（[リポジトリ](https://github.com/LibreChat-AI/LibreChat)）。
- **Jan** — 向いている：一人がローカルモデル用のデスクトップアプリを使い、他のプログラムから呼ぶときはローカル API を立てたいとき。注意点：リモート提供者の連携は端末の外へ出る。どのモデルが入るかはハードウェア次第（[リポジトリ](https://github.com/janhq/jan)）。

**手軽なマネージド型個人 AI を使いたい**
→ 実際の文章、調査、ファイル作業で **ChatGPT**、**Claude**、**Perplexity** を比較し、依存する前に現行プランの接続機能を確認する（2026-12 確認）。
- **ChatGPT** — 向いている：OpenAI のプランでアプリ、ファイル、定期作業を使うマネージド助手が欲しいとき。注意点：ChatGPT のプランと API は別製品で、機能はプランで異なる（[製品](https://chatgpt.com/)）。
- **Claude** — 向いている：長い文書、プロジェクト、接続ツールが日常の作業であるとき。注意点：コネクタの有無はプランと管理者で決まり、宣伝ページだけでは決まらない（[製品](https://claude.ai/)）。
- **Perplexity** — 向いている：ほとんどの質問に、今のウェブ出典を付けたいとき。注意点：引用はポインタであり、その文を出典が支えている保証ではない（[製品](https://www.perplexity.ai/)）。
- **Gemini Task** — 向いている：Gemini アプリ内で、Google アカウントのデータに渡って動くマネージドエージェントが欲しいとき。注意点：spark の URL は今は Gemini Task を説明しており、18 歳以上の利用者に 190 の国と地域で無料、EEA、スイス、英国、ナイジェリアでは利用できない（[製品](https://gemini.google/overview/agent/spark/)）。
- **Microsoft 365 Copilot Autopilot** — 向いている：助手を Microsoft 365 に置き、Teams、Outlook、ファイルにまたがらせ、そのテナントで Autopilot（旧称 Scout）が有効なとき。注意点：2026 年 9 月 25 日時点で、Autopilot はプライベートプレビューへ拡大中だった。記事は、Autopilot がユーザーのサブスクリプションライセンスとは別の従量課金で動くと書いている（[発表](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。

**RAG アプリを作りたい**
→ **LlamaIndex** か **Haystack**、**Qdrant** か **pgvector**、言語に合う埋め込みと再ランキングから始める。検索の採点と最終回答は分ける（2026-12 確認）。
- **LlamaIndex** — 向いている：取り込み、索引、引用付きクエリエンジンが製品そのもののとき。注意点：類似度が高いことは正答を意味しない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Haystack** — 向いている：段階ごとに試せるパイプラインが欲しいとき。注意点：読み取りモデルを替えても、悪い索引は直らない（[リポジトリ](https://github.com/deepset-ai/haystack)）。
- **Qdrant** — 向いている：自分で動かすかサービスとして使うベクトルストアが欲しいとき。注意点：品質を左右するのはデータベース名より、フィルタと埋め込みモデル（[リポジトリ](https://github.com/qdrant/qdrant)）。
- **pgvector** — 向いている：文書とアクセス制御がすでに PostgreSQL にあるとき。注意点：拡張であり、検索製品一式ではない（[リポジトリ](https://github.com/pgvector/pgvector)）。
- **RAGFlow** — 向いている：コーパスの難しさがスキャンページ、表、図であるとき。注意点：深い文書解析は遅く、検索評価は依然として必要（[リポジトリ](https://github.com/infiniflow/ragflow)）。

**財務分析エージェントを作りたい**
→ 許可されたデータ、状態付きフロー、隔離した計算を使う。タイムスタンプを残し、人が数値に依存する前に一つずつ照合する（2026-12 確認）。
- **LangGraph** — 向いている：ポジション、基準日、ツール失敗を明示的な状態にしたいとき。注意点：流暢な計算は照合ではない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **QuickBooks** — 向いている：帳簿がすでに QuickBooks にあり、書き込みのたびに人が承認するとき。注意点：Claude のプラグインは総勘定元帳に書き込め、Always allow、Auto、Skip の各モードは毎回確認せずに記帳できるので、変更ごとの承認を維持する（[ガイド](https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude)）。
- **WrenAI** — 向いている：一度定義できる名前を持つウェアハウス指標への質問であるとき。注意点：セマンティック層があっても、生成された数値を取引に使って安全にはならない（[リポジトリ](https://github.com/Canner/WrenAI)）。
- **LlamaIndex** — 向いている：保管した届出、方針、表計算を引用する作業のとき。注意点：数値を変える修正版を検索が落とすことがある（[リポジトリ](https://github.com/run-llama/llama_index)）。

**法務文書エージェントを作りたい**
→ **Docling** か **LlamaIndex** で解析し、公式の法律プラグインは案件に合うときだけ使い、結論は資格のあるレビュー担当へ渡す（2026-12 確認）。
- **Docling** — 向いている：条項、表、ページ番号を変換後も残したいとき。注意点：パーサーはどの条項が優先かを知らない（[リポジトリ](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 向いている：レビュー担当が下書きの横に検索箇所を見たいとき。注意点：欠けた別紙は、欠けていると自分から言わない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Claude** — 向いている：担当チームがすでに Claude に揃え、案件に公式コネクタを使いたいとき。注意点：公式プラグインは法的資格ではなく、引用は人が確認する（[製品](https://claude.ai/)）。
- **Claude for Legal** — 向いている：案件で Anthropic の法律コネクタと実務分野プラグインを使いたいとき。注意点：文書システムなどのコネクタは事務所自身のアクセスが必要で、プラグインは弁護士の代わりにならない（[リポジトリ](https://github.com/anthropics/claude-for-legal)）。

**教育・学習支援エージェントを作りたい**
→ カリキュラムに根拠を置く **LangGraph** のフローを作り、学習の進捗と教師へ戻る経路を明示する（2026-12 確認）。
- **LangGraph** — 向いている：授業、小テスト、引き継ぎを検査できる状態にしたいとき。注意点：自信のある説明でも、学習者の水準に合わないことがある（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **LlamaIndex** — 向いている：回答を指定教材から出したいとき。注意点：検索が違う版を引用することがある（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Claude** — 向いている：教員が授業のファイル一式をマネージドなプロジェクトに置きたいとき。注意点：プランの上限とデータ保存は、回答の質とは別（[製品](https://claude.ai/)）。
- **Khoj** — 向いている：学校が自分でホストするノートを教材検索に使いたいとき。注意点：アプリのセルフホストは、教育内容の妥当性を審査しない（[リポジトリ](https://github.com/khoj-ai/khoj)）。

**創作支援アシスタントを作りたい**
→ 現行のチャットモデルと、構成、人物、改稿を置く保管先を組み合わせ、自分の原稿で一貫性を判断する（2026-12 確認）。
- **Claude** — 向いている：長い下書きとプロジェクトファイルが作業対象のとき。注意点：文体が似ていても筋が正しいとは限らない（[製品](https://claude.ai/)）。
- **ChatGPT** — 向いている：ファイルがあり、後から画像や音声を足せるマネージドな編集環境が欲しいとき。注意点：機能はプラン次第（[製品](https://chatgpt.com/)）。
- **Jan** — 向いている：原稿をローカルモデル上に留めたいとき。注意点：小さいローカルモデルは長い登場人物の関係を落とす（[リポジトリ](https://github.com/janhq/jan)）。
- **LlamaIndex** — 向いている：保存した設定資料を引用させたいとき。注意点：索引していない矛盾には気づかない（[リポジトリ](https://github.com/run-llama/llama_index)）。

**IoT・身体性エージェントを作りたい**
→ **ROS 2**、シミュレーター、ロボットに合うポリシーを選び、実動作の前にシミュレーションを終える（2026-12 確認）。
- **ROS 2** — 向いている：センサー、ドライバ、動作をロボット向けミドルウェアに載せたいとき。注意点：ROS メッセージを出す言語モデルは安全装置ではない（[ドキュメント](https://docs.ros.org/)）。
- **NVIDIA Molt** — 向いている：GPU 上で強化学習によりエージェント方針を訓練するとき。注意点：この Apache-2.0 の実験スタックは訓練用で、認証されたロボット制御器ではない（[リポジトリ](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **LangGraph** — 向いている：上位の計画が動作指令の前に停止して確認する必要があるとき。注意点：コードにしない限り、グラフは関節の制限を守らない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Open Vetta** — 向いている：人がデスクトップ側を操作し、ロボット接続は別途レビューしたツールにするとき。注意点：シェルを持つデスクトップエージェントの権限は広い（[リポジトリ](https://github.com/openvetta/open-vetta)）。

**ゲーム・シミュレーションエージェントを作りたい**
→ シミュレーションの分類から環境と得点を選び、観測、行動、報酬、エピソード終了を明示する（2026-12 確認）。
- **NVIDIA Molt** — 向いている：ゲームエージェントのオンポリシーまたはグループ相対の訓練がループのとき。注意点：訓練フレームワークは、合法なゲーム API を同梱しない（[リポジトリ](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **LangGraph** — 向いている：すでに動かしているシミュレーター上のターン制プランナーが「エージェント」のとき。注意点：計画トークンを足しても、それだけでは環境スコアは上がらない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 向いている：エピソードの間にメモを書くサブエージェントが欲しいとき。注意点：メモは記録された報酬の代わりにならない（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **OpenAI Agents SDK** — 向いている：ツールの引き継ぎが、シミュレーターの既存の包み方と一致するとき。注意点：ターン上限の変更を読まずに、安定版と alpha の SDK を同じ環境へ置かない（[リポジトリ](https://github.com/openai/openai-agents-python)）。

**セキュリティ検査エージェントを作りたい**
→ 決定的なスキャナーを経路に残し、**Snyk Agent Scan**、**Garak**、**PyRIT** は実際に試す層にだけ足す（2026-12 確認）。
- **Snyk Agent Scan** — 向いている：エージェント、MCP サーバー、スキルを CLI で一通り検査したいとき。注意点：出力スキーマは実験的で、問題なしは保証ではない（[リポジトリ](https://github.com/snyk/agent-scan)）。
- **Garak** — 向いている：アプリケーションの CVE ではなく、モデルの弱点を探るとき。注意点：プローブを本番のキーへ向けるのは危険になり得る（[リポジトリ](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 向いている：テストを許可されたモデルに、Microsoft の自動レッドチーム枠組みを使いたいとき。注意点：リポジトリは microsoft/PyRIT へ移った。古い Azure/PyRIT は過去の場所（[リポジトリ](https://github.com/microsoft/PyRIT)）。
- **Codex Security** — 向いている：リポジトリの脆弱性を見つけて直す作業で、OSS メンテナー向けプログラムも含むとき。注意点：Codex Security はコードの脆弱性をスキャンし、同じドキュメントの Daybreak Red Team は稼働中のサービスをテストでき、ホストもスキャンできる。アプリケーションセキュリティ製品であり、汎用のエクスプロイトフレームワークではない（[ドキュメント](https://developers.openai.com/codex/security)）。

**医療事務支援 AI を作りたい**
→ 臨床判断は資格のある専門家に残し、組織が承認したデータに対して範囲を限った検索、アクセス制御、監査記録を使う（2026-12 確認）。
- **LlamaIndex** — 向いている：職員が承認済みの方針と様式から答えを探すとき。注意点：検索した一文は診断でも給付決定でもない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Docling** — 向いている：ページ番号を残すべき PDF、ファクス、様式が入口のとき。注意点：識別子を解析できたことは、全員に見せてよい許可ではない（[リポジトリ](https://github.com/docling-project/docling)）。
- **LangGraph** — 向いている：振り分け、引き継ぎ、保存期間を監査できる状態機械にしたいとき。注意点：グラフは状態に入れたもの、機微な項目も含めて保存する（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Dify** — 向いている：運用担当が事務フローを視覚的に編集したいとき。注意点：ビジュアルビルダーはプライバシー審査をしない（[リポジトリ](https://github.com/langgenius/dify)）。

**コードレビュー・PR エージェントを作りたい**
→ すでに信頼しているコーディングエージェントで不変の差分をレビューし、挙動を変え得る経路には CI と人を必須にする（2026-12 確認）。
- **GitHub Copilot** — 向いている：レビューコメントを GitHub 上、Actions の隣に置きたいとき。注意点：レビューエージェントは、人と同じように未テストの分岐を落とすことがある（[機能](https://github.com/features/copilot)）。
- **Cursor** — 向いている：レビュー担当がすでに Cursor を使い、PR 上でエージェントに言及できるとき。注意点：クラウドのレビューはノート PC の外で動く（[変更履歴](https://cursor.com/changelog)）。
- **Claude Code** — 向いている：レビューを著者と同じ Claude のハーネスで行いたいとき。注意点：ハーネスが同じでも差分を読む必要は残る（[ドキュメント](https://code.claude.com/docs/en/overview)）。
- **Devin** — 向いている：大きな作業がすでに積み上げ PR に分かれ、マージ前の確認が欲しいとき。注意点：Devin は影響を受ける下流 PR を自動でリベースし、衝突が本当の判断であるときだけ人に尋ねるので、スタックには引き続き人間の責任者が必要（[説明](https://devin.ai/blog/introducing-pr-stacks)）。

**SNS・コンテンツ制作エージェントを作りたい**
→ **n8n** か **Dify** で下書き、素材、レビューをつなぎ、公開ボタンは生成器の外に置く（2026-12 確認）。
- **n8n** — 向いている：カレンダー、素材フォルダ、スケジューラが、すでに描ける連携であるとき。注意点：n8n の fair-code な Sustainable Use License は OSI ライセンスではない（[ライセンス](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Dify** — 向いている：マーケターがアプリケーションのデプロイなしでプロンプトフローを直したいとき。注意点：ビルダーを再販する前にオープンソースのライセンスを読む（[リポジトリ](https://github.com/langgenius/dify)）。
- **Canva Cora** — 向いている：出力を一本のキャプションではなく、編集できる複数形式のキャンペーンにしたいとき。注意点：提供状況と知能の階層は Canva 自身の展開に従う（[ニュース](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)）。
- **ChatGPT** — 向いている：一人が案を書き、人が投稿するとき。注意点：承認の段ができるまで公開ツールを接続しない（[製品](https://chatgpt.com/)）。

**翻訳・ローカライズエージェントを作りたい**
→ 用語集と翻訳メモリを、その言語対で採点したモデルと組み合わせ、各ロケールのプレースホルダー、リンク、用語を確認する（2026-12 確認）。
- **PLaMo 3 Translate** — 向いている：日本語と広い言語集合が重要で、PLaMo Community License を受け入れられるとき。注意点：そのライセンスは OSI 承認ではない。ホスト型 8B API と Hugging Face の重みは別の提供経路（[発表](https://www.preferred.jp/ja/news/1858)）。
- **Claude** — 向いている：翻訳者が用語集とファイルを同じプロジェクトに置きたいとき。注意点：用語検査を行う。流暢さは用語の遵守ではない（[製品](https://claude.ai/)）。
- **Qwen4-Max** — 向いている：中国語と多言語の下書きが大半で、Alibaba の現行旗艦 qwen4-max を呼べるとき。注意点：Qwen3.8-Flash とダウンロードできる Qwen3.8 の重みはこの旗艦ではない。中国語の比較表は、ホスト型、ダウンロード可能な重み、独自ライセンスを分けている（[ドキュメント](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **LangGraph** — 向いている：各ロケールがプレースホルダーとリンクの検査を通るまで完了にできないようにしたいとき。注意点：検査はコードである必要があり、「注意して」というプロンプトでは足りない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**ターミナルのコーディングエージェントを使いたい**
→ すでにその提供者へ支払っているなら **Codex CLI** か **Claude Code**、エージェント自体をオープンソースにしたいなら **OpenCode**、**Aider**、**goose** を既定にする（2026-12 確認）。
- **Codex CLI** — 向いている：OpenAI の端末エージェントを使い、Apache-2.0 のクライアントと OpenAI ホストのモデルを受け入れられるとき。注意点：rust-v0.175.0 で `codex cloud` と `codex apply` は削除された（`codex exec --cloud` を使用）；最新安定版は [rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（2026-12-23）。
- **Claude Code** — 向いている：端末セッションで現行の Claude（Fable、Opus 5.6、Sonnet 5.6 を含む）を使いたいとき。注意点：呼べるモデルは CLI の有無ではなく、契約または API キーで決まる（[ドキュメント](https://code.claude.com/docs/en/overview)）。
- **OpenCode** — 向いている：複数の提供元を向ける一つのオープンな端末エージェントが欲しいとき。注意点：v2.6.x は Electron から Rune ネイティブデスクトップ／Web へ移行した（v2.5.x の Git・URL 向け `plugin.use` 厳格化も継続）ため既存のプラグイン設定を確認する（[リリース](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)）。
- **Aider** — 向いている：長い自律ジョブではなく、Git を理解したペアプログラマが欲しいとき。注意点：指定した作業ツリーを編集する（[リポジトリ](https://github.com/Aider-AI/aider)）。
- **goose** — 向いている：ローカル CLI とデスクトップ、拡張レシピが欲しいとき。注意点：レシピはリポジトリ外のツールを許可し得る（[リポジトリ](https://github.com/aaif-goose/goose)）。

**IDE のコーディングエージェントを使いたい**
→ 作業がエディタ内なら **Cursor** か **Cline**、テナントが GitHub なら **GitHub Copilot**、以前の Windsurf の流れは今の **Devin Desktop** に対応する（2026-12 確認）。
- **Cursor** — 向いている：エディタ内でローカルとクラウドのエージェントを並行させ、Slack、Teams、GitHub から呼びたいとき。注意点：エディタがローカルでも、クラウドエージェントはノート PC の外でコードを処理する（[変更履歴](https://cursor.com/changelog)）。
- **Cline** — 向いている：ファイル編集と端末コマンドを提案し、承認を待つエディタエージェントが欲しいとき。注意点：2026-12-16 に Replit が買収（Apache-2.0 維持、ホスト版クレジット／ClinePass は 2027-01-15 終了）— マーケット画面ではなく GitHub のリリース一覧を確認する（[リポジトリ](https://github.com/cline/cline)）。
- **GitHub Copilot** — 向いている：Visual Studio、VS Code、`gh` で一つのエージェント方針を共有したいとき。注意点：Copilot 内のモデル提供は GitHub の日程で変わり、削除もある（[機能](https://github.com/features/copilot)）。
- **Devin Desktop** — 向いている：チームがまだ製品を Windsurf と呼んでいるとき。注意点：IDE は 2026-06-02 に改名され、windsurf.com は Devin へ転送される。Cascade は 2026-07-01 に終了（[改名](https://devin.ai/blog/windsurf-is-now-devin-desktop/)）。

---

### 🧑 個人と生産性

日常の助手。マネージドなアカウントと、自分で動かすプロセスは別の製品。確認日 2026-12-09。

**会議メモとアクション項目が欲しい**
→ 会議を録音するかアップロードし、文字起こしを残すツールで担当と日付を抜き出す。要約を記録そのものにしない（2026-12 確認）。
- **Gemini Notebook** — 向いている：文字起こしをアップロードし、その資料への質問と音声概要が欲しいとき。注意点：渡した資料から答える。聞いていない会議は補わない（[製品](https://notebooklm.google.com/)）。
- **Microsoft 365 Copilot Autopilot** — 向いている：会議、メール、ファイルがすでに Microsoft 365 にあり、そのテナントで Autopilot（旧称 Scout）が有効なとき。注意点：2026 年 9 月 25 日の発表は、Autopilot をプライベートプレビューへ拡大中とまだ書いていた。2026 年 6 月の Scout 記事は、プレビューが有効である証明にはならない（[発表](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Qwen3-ASR** — 向いている：Apache-2.0 の重みで音声認識をし、中国語の方言も含めたいとき。注意点：認識はアクション一覧ではない。担当の抽出は別モデルが必要（[重み](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Khoj** — 向いている：メモを自分でホストするナレッジベースへ入れたいとき。注意点：録音をつなげない限り、通話には参加しない（[リポジトリ](https://github.com/khoj-ai/khoj)）。

**文章の下書きと推敲を助けてほしい**
→ マネージドな推敲は **Claude** か **ChatGPT**、原稿を端末の外へ出せないときはローカルアプリ（2026-12 確認）。
- **Claude** — 向いている：文章が長く、素材メモをプロジェクトに残したいとき。注意点：まだ確認が必要な主張は残すよう指示する（[製品](https://claude.ai/)）。
- **ChatGPT** — 向いている：キャンバス、ファイル、その後のスライドや画像への引き渡しが欲しいとき。注意点：それらのツールの有無はプランで決まる（[製品](https://chatgpt.com/)）。
- **Jan** — 向いている：原稿が機密で、ローカルモデルで足りるとき。注意点：編集の質は載るモデルとともに下がる（[リポジトリ](https://github.com/janhq/jan)）。
- **LibreChat** — 向いている：製品を替えずに執筆モデルを切り替えたいチームのとき。注意点：この MIT アプリは、自分で運用する基盤にチャットを保存する（[リポジトリ](https://github.com/LibreChat-AI/LibreChat)）。

**メールとカレンダーの助手が欲しい**
→ 使っているメールボックスにすでにある助手を優先し、送信や予約の前に確認を必須にする（2026-12 確認）。
- **Gemini Task** — 向いている：メールとカレンダーが Google Workspace で、Gemini アプリのマネージドエージェントが欲しいとき。注意点：spark の URL は今は Gemini Task を説明しており、18 歳以上の利用者に 190 の国と地域で無料、EEA、スイス、英国、ナイジェリアでは利用できない（[製品](https://gemini.google/overview/agent/spark/)）。
- **Microsoft 365 Copilot Autopilot** — 向いている：メールボックスが Microsoft 365 で、そのテナントで Autopilot（旧称 Scout）が有効なとき。注意点：2026 年 9 月 25 日の発表は、その月末のプライベートプレビューとまだ書いており、2026 年 6 月の紹介はテナント有効化を保証しない（[発表](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)）。
- **Claude** — 向いている：メール作業が下書きで、送信は人が行うとき。注意点：コネクタは、自分で決めた確認なしに送ってよい許可ではない（[製品](https://claude.ai/)）。
- **n8n** — 向いている：別の助手を買うよりルールを描きたいとき。注意点：メールを送れるフローには承認ノードが必要で、ライセンスは fair-code（[ライセンス](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。

**ノートの第二の脳が欲しい**
→ 実際に残しているノートを **Khoj** か RAG の構成で索引する。チャット記録が勝手にナレッジベースになると思わない（2026-12 確認）。
- **Khoj** — 向いている：ノート、文書、画像の検索が仕事の全体であるとき。注意点：索引していないフォルダは見えないまま（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **AnythingLLM** — 向いている：文書との対話が目的の、デスクトップまたは小チーム向けアプリが欲しいとき。注意点：モデルと埋め込みは自分で選び、その選択が品質を決める（[リポジトリ](https://github.com/Mintplex-Labs/anything-llm)）。
- **LlamaIndex** — 向いている：第二の脳を、これからも拡張するアプリケーションにするとき。注意点：ノートが変わったら索引ジョブを回す必要がある（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Open WebUI** — 向いている：ノートとの対話を、ローカルモデルの前の共有サイトにしたいとき。注意点：展開が大きくなるとブランド条項が適用される（[ライセンス](https://github.com/open-webui/open-webui/blob/main/LICENSE)）。

**スマホの個人アシスタントが欲しい**
→ システムの操作が欲しいときは端末内蔵の助手を使い、別のローカルエージェントは導入と権限を受け入れるときだけ（2026-12 確認）。
- **Apple Intelligence** — 向いている：端末が iPhone で、操作を App Intents に載せたいとき。注意点：機能は機種、言語、地域で異なる（[製品](https://www.apple.com/apple-intelligence/)）。
- **Google Gemini for Android** — 向いている：Android で Gemini にアプリを踏まえた操作をさせたいとき。注意点：EU での第三者アシスタントの Android アクセスは規制の日程に従い、今日切り替えられるスイッチではない（[製品](https://gemini.google/)）。
- **Samsung Galaxy AI** — 向いている：対応した Galaxy 端末のとき。注意点：機能は機種、言語、地域、ネットワークに依存する（[製品](https://www.samsung.com/us/galaxy-ai/)）。
- **Nova Personal Agent** — 向いている：GPL-3.0 の音声優先エージェントと、端末上でツールを動かす NearSide クライアントが欲しいとき。注意点：任意のクラウド機能は、端末上の機能とは別のデータ経路（[リポジトリ](https://github.com/deepnovacore/NovaPersonalAgent)）。

**スケジュールで動くエージェントが欲しい**
→ スケジュールと永続ログをすでに持つ実行環境を使い、各実行を再実行しても安全にする（2026-12 確認）。
- **OpenClaw** — 向いている：チャネルと定期タスクを持つ個人エージェントが仕事のとき。注意点：スケジュールは、止めるまで悪いツール呼び出しを繰り返す（[リポジトリ](https://github.com/openclaw/openclaw)）。
- **Hermes Agent** — 向いている：定期ジョブが実行の間にスキルとメモリも更新すべきとき。注意点：メッセージングゲートウェイは、ジョブを起動できる人を広げる（[説明](https://nousresearch.com/hermes.md)）。
- **n8n** — 向いている：スケジュールが、普通の SaaS 手順と一回のモデル呼び出しの図であるとき。注意点：fair-code の規約が適用され、再試行は二重送信になり得る（[ライセンス](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Agent Barn** — 向いている：スケジュールを Kubernetes 上の OpenClaw か Hermes で動かし、監査ログを残したいとき。注意点：クラスタは自分で運用し、Helm の導入はホスト型の受信箱ではない（[リポジトリ](https://github.com/aai-labs/agent-barn)）。

**日本語の日常アシスタントが欲しい**
→ 現行の日本語モデルまたは UI を持つ製品を優先し、敬語、人名、日付を自分のメッセージで試す（2026-12 確認）。
- **PLaMo 3 Translate** — 向いている：難しさが、多言語と日本語の間の翻訳であるとき。注意点：コミュニティライセンスは OSI 承認ではない（[発表](https://www.preferred.jp/ja/news/1858)）。
- **ChatGPT** — 向いている：日本語 UI と音声のあるマネージド助手が欲しいとき。注意点：東京にデータがあるとは仮定せず、プランのデータ地域を確認する（[製品](https://chatgpt.com/)）。
- **Claude** — 向いている：日常の作業が長い日本語文書のとき。注意点：コネクタの地域は Anthropic のプランに従う（[製品](https://claude.ai/)）。
- **Jan** — 向いている：日本語を扱えるオープンモデルをローカルで動かすとき。注意点：アプリは、モデルにない日本語能力を足さない（[リポジトリ](https://github.com/janhq/jan)）。

**自分のパソコンで音声チャットがしたい**
→ ローカルの音声モデルとホスト型のリアルタイム API を分け、自分のマイクで割り込みを試す（2026-12 確認）。
- **Qwen3-ASR** — 向いている：音声認識を Apache-2.0 の重みで動かしたいとき。注意点：会話にするには言語モデルと音声合成モデルがまだ必要（[重み](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Qwen3-TTS** — 向いている：音声出力も Apache-2.0 の重みにしたいとき。注意点：音声デザインは別チェックポイント Qwen3-TTS-12Hz-1.7B-VoiceDesign である。この CustomVoice チェックポイント自体がストリーミングと非ストリーミングの両方を行う（[重み](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **Pipecat** — 向いている：それらのモデルをローカルパイプラインへ配線するとき。注意点：一段でもホスト型 API なら、ローカルパイプラインは外へ通信する（[リポジトリ](https://github.com/pipecat-ai/pipecat)）。
- **GPT-Realtime-2.1** — 向いている：統合の手間を減らすため、ホスト型の音声対音声モデルを受け入れるとき。注意点：音声はコンピュータの外へ出る（[モデル](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。

---

### 🎨 コンテンツとメディア生成

これらは素材を作るための選択である。ベンダーのデモは、実在の人物の顔、声、商標を使ってよい許可ではない。

**マーケティングや商品の画像が欲しい**
→ ホスト型の編集が要るときは **Nano Banana 3** か **GPT-Image-2.6**、大量の静止画は **FLUX 3.1** から始める（2026-12 確認）。
- **Nano Banana 3** — 向いている：版組みの重い商品画像を含め、Gemini API で生成または編集したいとき。注意点：解像度を固定する前に現行の価格表を読む。退役した DALL·E 3 API で新しい作業を始めない（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3)）。
- **GPT-Image-2.6** — 向いている：SVG や短い GIF を含め、OpenAI で画像を生成または編集したいとき。注意点：`gpt-image-2` と `gpt-image-2-2026-04-21` は Deprecated で、停止日は February 10, 2027。推奨の置き換えは `gpt-image-2.6-sunburst` または `gpt-image-2.6-flare`（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- **Seedream 5.5** — 向いている：素材が何度も編集され、見た目の一貫性が必要なとき。注意点：これは ByteDance の画像系列であり、Seedance の動画系列ではない（[記事](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。
- **FLUX 3.1** — 向いている：Black Forest Labs の API で、速い量産用静止画が欲しいとき。注意点：記事は静止画を 1 MP で 1 枚あたり `fast` $0.015、`quality` $0.030 と書いている。これは静止画の価格であり、動画の見積もりではない（[記事](https://bfl.ai/blog/flux-3-1)）。
- **MiniMax H3-Image** — 向いている：複数の参照画像を使う 4K 生成のオープンウェイトが欲しいとき。注意点：コミュニティライセンスは Apache-2.0 ではない（[重み](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)）。

**ブリーフから短い動画を作りたい**
→ Gemini API 上の対話的な修正は **Gemini Omni 1.2 Flash**、重みを自分側で動かすときは **LTX-2.5**。Veo 3.1 プレビューで新しい Gemini API の流れを始めない（2026-12 確認）。
- **Gemini Omni 1.2 Flash** — 向いている：人が会話と少数の参照画像でクリップを直すとき。注意点：現行の既定は最長 15 秒のホスト型クリップで、古い Omni Flash のリクエストはここへ回される（[ドキュメント](https://aistudio.google.com/docs/omni)）。
- **Veo 3.1** — 向いている：Gemini Enterprise Agent Platform で Veo 3.1 GA へのアクセスがすでにあるとき。注意点：Gemini API のプレビュー ID veo-3.1-generate-preview、veo-3.1-fast-generate-preview、veo-3.1-lite-generate-preview は 2026-10-22 に停止し、ガイドのサンプルコードは停止したプレビュー ID をまだ呼んでいる。新しい Gemini API の動画作業は Gemini Omni 1.2 Flash に置く（[ドキュメント](https://aistudio.google.com/docs/veo)）。
- **HappyWan** — 向いている：より長い単一ショットを含む、ホスト型の参照動画が欲しいとき。注意点：オープンウェイトはなく、45 秒はホスト型シングルショットの上限であり、無制限のタイムラインではない（[ドキュメント](https://docs.qwencloud.com/models/happywan)）。
- **Runway Gen-4.5** — 向いている：完成は一回の API 呼び出しではなく、制作エディタで行うとき。注意点：OpenAI Videos API の終了日 2026-09-24 は過ぎている。新しい流れを Sora 2 に載せない（[モデル](https://docs.dev.runwayml.com/guides/models/)）。
- **Seedance 2.5** — 向いている：複数の画像、動画、音声参照を持つ、最長約 30 秒のホスト型ワンショットが欲しいとき。注意点：Seedance API の公式料金ページは Dreamina-Seedance-2.5 を、480p/720p の入力は動画なしで 100 万トークンあたり $12.84、動画ありで $7.68、1080p は動画なしで $14.04、動画ありで $8.4 と載せている。このページに Seedance 2.6 の価格はない（[料金](https://seed.bytedance.com/en/seedance-enterprise/api)）。
- **LTX-2.5** — 向いている：自分の機材でマルチショットの動画と音声を作るオープンウェイトが欲しいとき。注意点：ライセンスはそのモデルの商用条件であり、包括的なオープンソース許諾ではない（[重み](https://huggingface.co/Lightricks/LTX-2.5)）。

**生成した音楽やサウンドトラックが欲しい**
→ Gemini API の曲は **Lyria 4**（または **Lyria 3.5**）、ホスト型スタジオは **Suno v5.5**、小さめのオープンウェイトで足りるときは **Stable Audio 3.0**（2026-12-15 確認）。
- **Lyria 4** — 向いている：Gemini API で 48 kHz フル楽曲（約 45 秒〜5 分）・マルチターン編集・SynthID/C2PA 付記を使いたいとき。注意点：有料層専用で 1 曲／編集ターンあたり $0.10（無料枠なし）、またリアルタイムの `lyria-realtime-exp` / `BidiGenerateMusic` Live Music API は 2026-12-15 に自動転送なしで終了済み（[モデル](https://aistudio.google.com/docs/models/lyria-4)、[非推奨情報](https://aistudio.google.com/docs/deprecations)）。
- **Suno v5.5** — 向いている：ボーカル、ブラウザの DAW、検証済みの声が欲しいとき。注意点：カスタムの声には Suno の検証が必要である。次の版という噂はリリースではない（[記事](https://suno.com/blog/v5-5)）。
- **Eleven Music** — 向いている：音楽を ElevenLabs の音声エージェントや文字起こしの流れの横に置きたいとき。注意点：音楽生成とライブ文字起こしは、同じサイト上の別製品である（[サイト](https://elevenlabs.io/)）。
- **Stable Audio 3.0** — 向いている：中または小のオープンウェイトで足り、Stability のライセンスを満たせるとき。注意点：Large とオープンウェイトのサイズは、同じ配備権を共有しない（[製品](https://stability.ai/stable-audio)）。

**既存の画像を編集したい**
→ 指示による編集と参照画像があるモデルを優先する。**Nano Banana 3**、**GPT-Image-2.6**、**Midjourney V8.2 Edit**（2026-12 確認）。
- **Nano Banana 3** — 向いている：Gemini API でマスク、レイヤー、高い出力解像度が必要なとき。注意点：公式の価格表では、画像出力はテキスト出力と別に課金される（[価格](https://ai.google.dev/gemini-api/docs/pricing)）。
- **GPT-Image-2.6** — 向いている：編集がマークアップ誘導か、OpenAI API の中に留める必要があるとき。注意点：`gpt-image-2` と `gpt-image-2-2026-04-21` は Deprecated で、停止日は February 10, 2027。推奨の置き換えは `gpt-image-2.6-sunburst` または `gpt-image-2.6-flare`（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- **Midjourney V8.2 Edit** — 向いている：作り手がすでに Midjourney の alpha サイトで作業し、参照を最大四つ渡せるとき。注意点：V8.2 Edit は alpha である。主生成モデルは引き続き V8.1（[変更履歴](https://updates.midjourney.com/alpha-changelog-9-2-26/)）。
- **FLUX 3.1** — 向いている：速い API 編集が欲しく、すでに Black Forest Labs のアカウントがあるとき。注意点：FLUX.2 のオープンウェイト版は、ホスト型 3.1 API と条件が異なる（[記事](https://bfl.ai/blog/flux-3-1)）。
- **Seedream 5.5** — 向いている：同じ商品写真が長い編集の連鎖に耐える必要があるとき。注意点：複数ラウンドの一貫性はベンダーの主張である。自分の商品写真で確認する（[記事](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。

**書いたブリーフからスライドを作りたい**
→ スライドを Canva で編集し続けたいときは **Canva Cora**、ブリーフがすでにその助手にあるときは **ChatGPT** か **Claude**（2026-12 確認）。
- **Canva Cora** — 向いている：成果物は一つのキャプションではなく、編集できるキャンペーンであるとき。注意点：使えるかどうかは Canva 自身の展開に従う（[ニュース](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)）。
- **ChatGPT** — 向いている：ブリーフ、ファイル、その後の画像への引き渡しがすでに ChatGPT にあるとき。注意点：キャンバスとスライドのツールの有無はプランで決まる（[製品](https://chatgpt.com/)）。
- **Claude** — 向いている：素材メモが長く、Claude のプロジェクトに残すべきとき。注意点：スライドの下書きは図表を作ることがある。数字は一つずつ確認する（[製品](https://claude.ai/)）。
- **Gemini Task** — 向いている：ブリーフがすでに Google Workspace にあり、マネージドエージェントがそこから下書きできるとき。注意点：spark の URL は今は Gemini Task を説明しており、18 歳以上の利用者に 190 の国と地域で無料、EEA、スイス、英国、ナイジェリアでは利用できない（[製品](https://gemini.google/overview/agent/spark/)）。

**文書を音声のブリーフィングにしたい**
→ 先に要約し、自分のマシンでは **Qwen3-TTS** か **Kokoro-82M** で読む。ホスト型の声でよければ **Eleven v4**（2026-12 確認）。
- **Qwen3-TTS** — 向いている：声は自分で動かせる Apache-2.0 のチェックポイントであるとき。注意点：Base、CustomVoice、VoiceDesign は別のチェックポイントである（[重み](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)）。
- **Kokoro-82M** — 向いている：小さなローカル音声で、話者の種類が限られてもよいとき。注意点：音声を生成するだけで、要約が正しいかは確認しない（[重み](https://huggingface.co/hexgrad/Kokoro-82M)）。
- **Eleven v4** — 向いている：表現力のあるホスト型音声が欲しく、テキストを ElevenLabs に送ってよいとき。注意点：テキストはマシンの外へ出る。音楽は別製品である（[モデル](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4)）。
- **Docling** — 向いている：文書が PDF で、ブリーフィングが見出しと表に沿う必要があるとき。注意点：パーサーはブリーフィングを書かない。モデルのために構造を残すだけである（[リポジトリ](https://github.com/docling-project/docling)）。

---

### 📄 データと文書

先に解析し、その後で出力を制約する。流暢な表は照合済みの数値ではない。

**スキャンと写真を OCR したい**
→ ホスト型の構造化読み取りは **Mistral OCR 4.1**、処理を自分の配備に残すときは **Docling** と **RAGFlow**（2026-12 確認）。
- **Mistral OCR 4.1** — 向いている：ホスト型 OCR API から段落、ブロックラベル、信頼度が欲しいとき。注意点：信頼度は確認の入力であり、セルが正しい保証ではない（[モデル](https://docs.mistral.ai/models/ocr-4-1)）。
- **Docling** — 向いている：ページ番号、表、読み順を変換後も残したいとき。注意点：変換器は、どの印が署名かを知らない（[リポジトリ](https://github.com/docling-project/docling)）。
- **RAGFlow** — 向いている：資料がスキャン PDF、表、図表で、その周りに RAG エンジンが欲しいとき。注意点：深い文書理解でも、標本にしていない手書きと印は落とす（[リポジトリ](https://github.com/infiniflow/ragflow)）。
- **Unstructured** — 向いている：自分の索引の前にオープンソースの分割部品が欲しいとき。注意点：分割は項目抽出ではない。ブロックを自分のスキーマへ写す作業は残る（[リポジトリ](https://github.com/Unstructured-IO/unstructured)）。

**請求書や帳票から項目を抽出したい**
→ **Docling** か **Mistral OCR 4.1** でページを読み、**Pydantic AI** で項目を検証してから記帳する（2026-12 確認）。
- **Docling** — 向いている：明細と合計が表の座標を保つ必要があるとき。注意点：ずれた列でも数字には見える（[リポジトリ](https://github.com/docling-project/docling)）。
- **Mistral OCR 4.1** — 向いている：ホスト型 API でブロックラベルと信頼度が欲しいとき。注意点：低い信頼度は記帳を止めるべきで、丸めて消してはいけない（[モデル](https://docs.mistral.ai/models/ocr-4-1)）。
- **Pydantic AI** — 向いている：各請求書が台帳に触れる前に、型付きスキーマへ一致する必要があるとき。注意点：v2.80.0 はセキュリティ修正である。2.79.0 以前に留めない（[リリース](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **LlamaIndex** — 向いている：抽出した項目が、出自のページを引用する必要があるとき。注意点：違うページの引用も、引用ではある（[リポジトリ](https://github.com/run-llama/llama_index)）。

**ウェアハウスに text-to-SQL を使いたい**
→ 指標は **WrenAI** で定義するか、**LangGraph** で読み取り専用ロールを使って SQL を生成する。アーカイブされた **Vanna** で新規プロジェクトを始めない（2026-12 確認）。
- **WrenAI** — 向いている：分析者が、一度定義した名前付き指標を尋ねるとき。注意点：旧チャットアプリは凍結されており、リポジトリのすべての経路が同一ライセンスではない（[リポジトリ](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 向いている：問い合わせ、拒否、人の承認を明示的な状態にしたいとき。注意点：データベースのロールは読み取り専用にする。流暢な SQL は書き込み許可ではない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Deep Agents** — 向いている：分析エージェントに、ファイル、メモリ、図のためのサンドボックスも必要なとき。注意点：ウェアハウスの資格情報と評価セットは自分で用意する（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **Vanna** — 向いている：新しい構成を選ぶのではなく、既存の Vanna 配備を保守しているとき。注意点：GitHub リポジトリは 2026-03-29 にアーカイブされた（[リポジトリ](https://github.com/vanna-ai/vanna)）。

**スキーマに一致するモデル出力が欲しい**
→ **Pydantic AI** かプロバイダーのスキーマで検証する。**Claude Sonnet 5.5** は強制ツール選択を拒否するため、別に試す（2026-12 確認）。
- **Pydantic AI** — 向いている：Python の呼び出し側が、解析できるかもしれない JSON ではなく、型付きオブジェクトを必要とするとき。注意点：少なくとも v2.80.0 へ上げる。それより前はセキュリティ勧告の対象である（[リリース](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **OpenAI Agents SDK** — 向いている：エージェントがすでに OpenAI のハンドオフを使い、最終オブジェクトをコードで検証できるとき。注意点：安定版と v1 alpha では、ターンの既定が同じではない（[リポジトリ](https://github.com/openai/openai-agents-python)）。
- **Google Agent Development Kit** — 向いている：フローが Gemini 上の Python で、ツールが構造化された部分を返すべきとき。注意点：2.x と 1.x の保守ラインは交換できない（[リポジトリ](https://github.com/google/adk-python)）。
- **Claude Sonnet 5.5** — 向いている：強い汎用モデルが欲しく、強制ではないツール使用を受け入れられるとき。注意点：このモデルでは `tool_choice` の `any` と `tool` が HTTP 400 を返す（[モデル](https://www.anthropic.com/claude-sonnet-5-5)）。
- **DSPy** — 向いている：すでにラベルした例に対して、型付きプログラムを最適化するとき。注意点：最適化器は、本番経路のスキーマ検査の代わりにならない（[リポジトリ](https://github.com/stanfordnlp/dspy)）。

**モデルに渡す前に個人情報を伏せたい**
→ **Presidio** のような決定的な検出器で伏せてから、伏せたテキストだけを送る。モデルを唯一のフィルタにしない（2026-12 確認）。
- **Presidio** — 向いている：氏名、メール、識別子を、テストできる認識器で見つけたいとき。注意点：認識器は、見るよう設定されていないものを落とす（[リポジトリ](https://github.com/microsoft/presidio)）。
- **LangGraph** — 向いている：伏せ字、モデル呼び出し、拒否を別々の状態にしたいとき。注意点：生の文書をプロンプトと同じ状態に置くと、伏せ字が無意味になる（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Shieldstral 1.0** — 向いている：伏せた後に残るテキストへ、ポリシーのラベルも必要なとき。注意点：これは公開プレビューの分類器であり、伏せ字エンジンではない（[モデル](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Langfuse** — 向いている：トレースに伏せた後のビューが保存されたことを示す必要があるとき。注意点：トレースツールは送ったものを記録する。既定では伏せない（[リポジトリ](https://github.com/langfuse/langfuse)）。

**二つの契約を比較したい**
→ 両方を **Docling** で解析し、**LlamaIndex** で条項を検索し、差分は資格のあるレビュー担当へ渡す（2026-12 確認）。
- **Docling** — 向いている：条項番号と表が本文にくっついたままである必要があるとき。注意点：パーサーは、どの版が優先するかを決めない（[リポジトリ](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 向いている：レビュー担当が二つの箇所を並べて見る必要があるとき。注意点：欠けた修正版は、欠けていると自分から言わない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Claude for Legal** — 向いている：事務所がその案件で Anthropic の法律コネクタをすでに使っているとき。注意点：プラグインは弁護士の代わりにならない（[リポジトリ](https://github.com/anthropics/claude-for-legal)）。
- **Claude** — 向いている：担当者が、すでに使っているプロジェクトで長い比較を下書きしたいとき。注意点：引用は人が確認する（[製品](https://claude.ai/)）。

**一つの長い文書に根拠を置いて答えたい**
→ **Docling** で解析し、**LlamaIndex** で検索する。長い文脈のモデルは、箇所を添付してから選ぶ（2026-12 確認）。
- **LlamaIndex** — 向いている：各回答が、使った箇所を示す必要があるとき。注意点：検索は長いファイルの違う節を引用することがある（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Docling** — 向いている：文書が PDF、Office、構造を残す価値のあるスキャンであるとき。注意点：変換で落ちたものは、後で誤った回答になる（[リポジトリ](https://github.com/docling-project/docling)）。
- **Gemini Notebook** — 向いている：読み手が、限られた資料に対するマネージドなノートを欲しいとき。注意点：ノートは原ファイルの記録システムではない（[製品](https://notebooklm.google.com/)）。
- **Khoj** — 向いている：その長い文書が、残りの個人ナレッジと一緒にあるとき。注意点：索引していないファイルは出てこない（[リポジトリ](https://github.com/khoj-ai/khoj)）。

**表計算の中で助けが欲しい**
→ 表を事実の源のままにし、式の下書きは **ChatGPT** か **Claude**、信頼できない計算は **E2B** で実行する（2026-12 確認）。
- **ChatGPT** — 向いている：マネージドなチャットへブックを上げ、式を下書きしたいとき。注意点：ファイル機能はプランで決まり、下書きの式は違う列を参照し得る（[製品](https://chatgpt.com/)）。
- **Claude** — 向いている：ブックが、長いノートのプロジェクトの中の一つのファイルであるとき。注意点：まだ確認していないセルは残すよう指示する（[製品](https://claude.ai/)）。
- **E2B** — 向いている：生成コードを分析者のノート PC ではなくサンドボックスで動かしたいとき。注意点：サンドボックスの時間と外向き通信は、モデルのトークンとは別の請求である（[リポジトリ](https://github.com/e2b-dev/E2B)）。
- **WrenAI** — 向いている：数値がすでに名前付き指標のウェアハウスにあり、表はビューにすぎないとき。注意点：セマンティック層は、人が上書きした表計算を照合しない（[リポジトリ](https://github.com/Canner/WrenAI)）。

---

### ⚙️ 自動化と運用

承認、予算、ログはモデルの外に置く。成功したデモは運用規程ではない。

**フォーム送信でワークフローを動かしたい**
→ 経路は **n8n** か **Dify** で描き、送信、支払い、削除の段階には人を置く（2026-12 確認）。
- **n8n** — 向いている：フローが普通の SaaS 手順と一回のモデル呼び出しであるとき。注意点：ライセンスは fair-code で、再試行は二重送信になり得る（[ライセンス](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)）。
- **Dify** — 向いている：運用者がデプロイなしでエージェントフローを直したいとき。注意点：ライセンスを単なる MIT と呼ばない。リポジトリの条件を読む。v1.17.0 は 2026 年 8 月の系統であり、今日の約束ではない（[リポジトリ](https://github.com/langgenius/dify)）。
- **Coze Studio** — 向いている：チームが、Apache-2.0 のリポジトリから自分で動かせるビジュアルなエージェントビルダーを欲しいとき。注意点：Coze.cn（2026-12-11 に TRAE 轻量版 / `lite.trae.cn` へ改称）は、このリポジトリとは別の中国本土向け製品である（[リポジトリ](https://github.com/coze-dev/coze-studio)）。
- **Mastra** — 向いている：ワークフローが TypeScript で、製品と同じリポジトリに置きたいとき。注意点：コアは Apache-2.0 で、エンタープライズのディレクトリは別条件である（[リポジトリ](https://github.com/mastra-ai/mastra)）。

**エージェントを載せるランタイムが欲しい**
→ OpenClaw か Hermes を自分で動かすときは **Agent Barn**、ビジュアルなアプリは **Dify**、ホストが AWS でなければならないときは **Amazon Bedrock AgentCore**（2026-12 確認）。
- **Agent Barn** — 向いている：セルフホストの制御プレーン、チャットの入口、Kubernetes 上の監査ログが欲しいとき。注意点：クラスタは自分で運用する。Helm にモデルの請求は含まれない（[リポジトリ](https://github.com/aai-labs/agent-barn)）。
- **Dify** — 向いている：エンジニア以外が、エージェントのフローをアプリとして公開したいとき。注意点：サンドボックスとモデルの接続先は設定であり、既定のプライベート配備ではない（[リポジトリ](https://github.com/langgenius/dify)）。
- **Amazon Bedrock AgentCore** — 向いている：セッションを AWS に残し、何日も動かす必要があるとき。注意点：ランタイムインスタンスは 2026-08-06 に GA で、上限は 14 日である。より短いサーバーレスの上限とは別である（[告知](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/)）。
- **LangGraph** — 向いている：グラフを自分のデータベースとキューの横でホストするとき。注意点：このライブラリは自分自身をホストしない。1.3.0 は Python 3.11 以降が必要（[リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。

**モデルを微調整するか強化学習で訓練したい**
→ 実際の微調整は **Unsloth**、エージェント強化学習の実験は **NVIDIA Molt**、最適化対象が重みではなくプログラムのときは **DSPy**（2026-12 確認）。
- **Unsloth** — 向いている：データセットと、そのツールがすでに対応するベースモデルがあるとき。注意点：速度の主張はワークロードに依存する。ベース重みのライセンスは別に確認する（[リポジトリ](https://github.com/unslothai/unsloth)）。
- **NVIDIA Molt** — 向いている：実験が PyTorch のエージェント強化学習で、ロールアウトに vLLM を使うとき。注意点：これは訓練スタックであり、認証されたロボット制御器ではない（[リポジトリ](https://github.com/NVIDIA-NeMo/labs-molt)）。
- **DSPy** — 向いている：出力を採点でき、プロンプトとプログラムを最適化したいとき。注意点：コンパイルされたプログラムは、接続したモデルを呼び続ける（[リポジトリ](https://github.com/stanfordnlp/dspy)）。
- **Hugging Face TRL** — 向いている：教師あり学習や選好チューニングに、一般的なトレーナーを使いたいとき。注意点：TRL はベースモデルのライセンスを与えない（[リポジトリ](https://github.com/huggingface/trl)）。

**ローカルモデルを複数のアプリへ配りたい**
→ 簡単なローカル API は **Ollama**、CPU か小さめの GPU は **llama.cpp**、複数アプリが連続バッチを必要とするときは **vLLM** か **SGLang**（2026-12 確認）。
- **Ollama** — 向いている：アプリが OpenAI 互換のローカル端点だけを必要とするとき。注意点：取得したモデルは、そのモデル自身のライセンスに従う（[リポジトリ](https://github.com/ollama/ollama)）。
- **llama.cpp** — 向いている：サーバーが、今ある機材で GGUF を動かすとき。注意点：量子化は品質を変える。測る（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **vLLM** — 向いている：複数の内部アプリが GPU サーバー上のスループットを必要とするとき。注意点：v0.35.0（2026-12-08）はリリースイメージを Python 3.14 / CUDA 13.2.1 / ROCm 10.1 に移行しており、アップグレード前に GPU ドライバー互換性を確認する必要がある（[リリース](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)）。
- **SGLang** — 向いている：構造化生成と、すでに統合されたモデルを持つサービングが欲しいとき。注意点：Latest リリースは v1.0.0 である（リリースページは 04 Dec と書き、年は印字されていない）。0.5 系（v0.5.19 を含む）からのアップグレードは、0.5 で非推奨になったフラグを削除し、管理ルートには admin API キーが必要である（[リリース](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)）。

**モデルを振り分け、支出に上限を付けるゲートウェイが欲しい**
→ モデル呼び出しの前に予算を適用する。ゲートウェイを自分で置くなら **Bifrost**、アカウントが AWS なら **Amazon Bedrock Gateway**（2026-12 確認）。
- **Bifrost** — 向いている：ルーティングとガードレールを持つ Apache-2.0 のゲートウェイを自分で配備したいとき。注意点：ゲートウェイは、別に直接呼んでいるプロバイダーを制限できない（[リポジトリ](https://github.com/maximhq/bifrost)）。
- **Amazon Bedrock Gateway** — 向いている：リクエストが Bedrock のモデルに届く前に、ユーザーまたはグループ単位で支出を止めたいとき、かつアカウントが 2026 年 12 月 1 日の発表が述べたゲート付きプレビューにあるとき。注意点：その発表は Bedrock Gateway をゲート付きプレビューに置いた。これは AWS の機能であり、持ち運べるプロキシではない（[ニュース](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **OpenRouter** — 向いている：一つの鍵で複数のホスト型モデルに届き、比較したいとき。注意点：統一 API は、それだけではチーム別の予算ではない（[サイト](https://openrouter.ai/)）。
- **Helicone** — 向いている：呼び出し後のトークンと費用のログが必要なとき。注意点：可観測性は、その制御を足さない限り、予算超過のリクエストを拒否しない（[リポジトリ](https://github.com/Helicone/helicone)）。

**エージェントにウェブ検索とページ取得をさせたい**
→ ページ取得は **Firecrawl** か **Crawl4AI**。タスクが文書ではなく生きたサイトのときだけ **Browser Use**（2026-12 確認）。
- **Firecrawl** — 向いている：モデル向けのページを返すクローラーが欲しく、サーバーのライセンスを受け入れられるとき。注意点：サーバーは AGPL-3.0、SDK は MIT で、同じ許諾ではない（[リポジトリ](https://github.com/firecrawl/firecrawl)）。
- **Crawl4AI** — 向いている：クローラーを自分のプロセスのライブラリにしたいとき。注意点：サイトの規約と robots の判断には従う必要がある（[リポジトリ](https://github.com/unclecode/crawl4ai)）。
- **Browser Use** — 向いている：エージェントが HTML の取得だけでなく、ログイン済みサイトをクリックする必要があるとき。注意点：ブラウザエージェントは利用者のセッションで操作できる。範囲を限る（[リポジトリ](https://github.com/browser-use/browser-use)）。
- **Perplexity** — 向いている：引用付きのマネージドな回答が欲しく、自分ではクロールしないとき。注意点：引用は、保管できるページの複製ではない（[製品](https://www.perplexity.ai/)）。

**DevOps またはインシデントの助手が欲しい**
→ 変更の下書きは **Claude Code** か **LangGraph** のランブックに任せ、本番の前に CI と人を必須にする（2026-12 確認）。
- **Claude Code** — 向いている：インシデント対応が、テスト付きのリポジトリ変更であるとき。注意点：コーディングエージェントは本番への SSH 許可ではない（[ドキュメント](https://code.claude.com/docs/en/overview)）。
- **LangGraph** — 向いている：ランブックが、切り分け、提案コマンド、人の承認を状態として持つとき。注意点：承認はプロンプトの外に保存する（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **n8n** — 向いている：自動化が呼び出し、チケット作成、ステータスページであり、ホスト上のシェルではないとき。注意点：fair-code の条件が適用され、再試行は二度呼び得る（[リポジトリ](https://github.com/n8n-io/n8n)）。
- **Langfuse** — 向いている：別のチャットボットではなく、直前のインシデントのツール呼び出しが必要なとき。注意点：トレースは取ってあれば役に立つ。変更は巻き戻さない（[リポジトリ](https://github.com/langfuse/langfuse)）。

**アラート向けの SecOps 助手が欲しい**
→ **Snyk Agent Scan** で検査し、自分のエージェントは **Garak** か **PyRIT** で試し、助手に攻撃通信をさせない（2026-12 確認）。
- **Snyk Agent Scan** — 向いている：エージェント、MCP サーバー、スキルを動かす前にレビューするとき。注意点：出力スキーマは実験的で、クリーンな検査は保証ではない（[リポジトリ](https://github.com/snyk/agent-scan)）。
- **Garak** — 向いている：テストを許可されたモデルに、オープンなプローブを向けたいとき。注意点：プローブは、自分が所有するかテストを許可されたシステム向けである（[リポジトリ](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 向いている：セキュリティチームが、リスク特定のための Python ツールキットを欲しいとき。注意点：プロジェクトは microsoft/PyRIT へ移った。古い Azure の経路を追わない（[リポジトリ](https://github.com/microsoft/PyRIT)）。
- **Codex Security** — 向いている：作業が OpenAI のコーディング製品の中のアプリケーションセキュリティレビューであるとき。注意点：Codex Security はコードの脆弱性をスキャンし、同じドキュメントの Daybreak Red Team は稼働中のサービスをテストでき、ホストもスキャンできる。アプリケーションセキュリティ製品であり、汎用のエクスプロイトフレームワークではない（[ドキュメント](https://developers.openai.com/codex/security)）。

---

### 🏥 業界と規制のある仕事

これらの助手は下書きと検索を行う。決定、提出、発注の責任は資格のある人に残る。

**科学文献の助手が欲しい**
→ 論文の検索は **LlamaIndex** か **ScienceOne 100**。下書きは実験手順ではなく、読むための補助として扱う（2026-12 確認）。
- **ScienceOne 100** — 向いている：作業が、機関の説明にある中国科学院のツール群での科学検索であるとき。注意点：文献システムは物質を作る手順ではなく、査読でもない（[報道](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml)）。
- **LlamaIndex** — 向いている：PDF をすでに持っていて、ページへの引用が必要なとき。注意点：索引していない補遺は回答から消える（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Perplexity** — 向いている：マネージドな出発点の文献リストが欲しく、論文は自分で開くとき。注意点：引用は、まだ読むべき資料を指すことがある（[製品](https://www.perplexity.ai/)）。
- **Gemini Notebook** — 向いている：少数の論文を、引用付きの一つのノートに残したいとき。注意点：ノートは出版社の記録版ではない（[製品](https://notebooklm.google.com/)）。

**診断ではなく、診療所の事務補助が欲しい**
→ 承認された事務文書に **Docling** と **LlamaIndex** を使い、臨床上の判断はすべて資格のある専門職に残す（2026-12 確認）。
- **Docling** — 向いている：受付資料と事務 PDF がページと表を保つ必要があるとき。注意点：解析した帳票は医療機器ではなく、診断でもない（[リポジトリ](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 向いている：職員が下書きの手紙の横に出典の段落を必要とするとき。注意点：組織が承認していない検索器へ記録を送らない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **LangGraph** — 向いている：書類に、欠けた項目と人への引き継ぎの状態が必要なとき。注意点：このグラフに治療を勧めることを許さない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Dify** — 向いている：受付が、予約と文書受付のためのビジュアルなフローを必要とするとき。注意点：公開サイトのチャット部品は、保存するつもりのなかった健康情報を集め得る（[リポジトリ](https://github.com/langgenius/dify)）。

**注文を出さない市場調査が欲しい**
→ **Perplexity** か **LlamaIndex** で読み、計算はサンドボックス、発注はモデルが呼べないシステムに残す（2026-12 確認）。
- **Perplexity** — 向いている：公開情報からの、引用付きブリーフィングが欲しいとき。注意点：引用付きの一段落は、取引してよい価格ではない（[製品](https://www.perplexity.ai/)）。
- **LlamaIndex** — 向いている：情報源が、保管した届出とメモであるとき。注意点：検索は、数値を変える修正を落とすことがある（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **WrenAI** — 向いている：質問が、自分で名前を定義した内部指標であるとき。注意点：セマンティック層があっても、数値を取引に使って安全にはならない（[リポジトリ](https://github.com/Canner/WrenAI)）。
- **LangGraph** — 向いている：調査、計算、取引しないという書面を別の状態にしたいとき。注意点：このグラフに取引ツールを渡さない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**社員に社内規程を尋ねさせたい**
→ 現行の規程を **LlamaIndex** か **RAGFlow** で索引し、回答が方針決定ではないことを明記する（2026-12 確認）。
- **LlamaIndex** — 向いている：各回答が規程の箇所を示す必要があるとき。注意点：索引に残った古いファイルは、現行版であるかのように引用される（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **RAGFlow** — 向いている：規程が、スキャンした方針と表の山であるとき。注意点：文書理解は、どのメモが別のメモを置き換えたかを知らない（[リポジトリ](https://github.com/infiniflow/ragflow)）。
- **Khoj** — 向いている：小さなチームが、すでに保管しているファイルを検索したいとき。注意点：チャットアプリの権限は、ファイルシステムの権限の代わりにならない（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **Dify** — 向いている：規程ボットを、リリースなしで会社が直せるサイトにしたいとき。注意点：誰がナレッジベースへ新しいファイルを上げられるかを確認する（[リポジトリ](https://github.com/langgenius/dify)）。

**弁護士がレビューする法務メモが欲しい**
→ メモの根拠は **Docling** と **LlamaIndex**。**Claude for Legal** はコネクタに留め、仕事は弁護士がレビューする（2026-12 確認）。
- **Docling** — 向いている：根拠が PDF で、ページ番号が重要なとき。注意点：パーサーは、どの根拠が優先するかを知らない（[リポジトリ](https://github.com/docling-project/docling)）。
- **LlamaIndex** — 向いている：メモが検索した箇所を引用すべきとき。注意点：欠けた別紙は、欠けていると自分から言わない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Claude for Legal** — 向いている：事務所が、すでに Claude で扱う案件に Anthropic の法律コネクタを使いたいとき。注意点：コネクタには事務所自身のアクセスが必要で、プラグインは弁護士ではない（[リポジトリ](https://github.com/anthropics/claude-for-legal)）。
- **Claude** — 向いている：下書きが長く、資料がすでにプロジェクトにあるとき。注意点：製品ページは法的資格ではない（[製品](https://claude.ai/)）。

**監査人のために、すべてのツール呼び出しを残したい**
→ スパンは **Langfuse** か **Arize Phoenix** に記録し、承認記録は自分のデータベースに残す（2026-12 確認）。
- **Langfuse** — 向いている：プロンプト、ツール、スコアのトレースを自分でホストしたいとき。注意点：項目はトレースに入る前に伏せる（[リポジトリ](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 向いている：トレースを OpenTelemetry に乗せ、自分で動かすストアに残したいとき。注意点：ライセンスは Elastic-2.0 であり、Apache-2.0 ではない（[リポジトリ](https://github.com/Arize-ai/phoenix)）。
- **Agent Barn** — 向いている：監査人が、誰がどのホスト型エージェントを呼んだかの制御プレーンログを欲しいとき。注意点：ログが覆うのはこの制御面の入口である。脇道の API は出てこない（[リポジトリ](https://github.com/aai-labs/agent-barn)）。
- **OpenTelemetry** — 向いている：同じスパンを複数のベンダーが読める必要があるとき。注意点：GenAI の規約はスキーマであり、保存方針ではない（[リポジトリ](https://github.com/open-telemetry/semantic-conventions-genai)）。

---

### 🔒 ローカルとプライベート AI

ローカルとは、プロセスとディスクを指させられることである。リモートモデルの切り替えがあるデスクトップアプリは閉域ではない。

**チーム向けのセルフホストチャット UI が欲しい**
→ 自分で運用するモデルの前に **Open WebUI** か **LibreChat** を置く。各自がデスクトップアプリを動かすときは **Jan**（2026-12 確認）。
- **Open WebUI** — 向いている：チームが、ローカルまたはセルフホストのモデルの前にブラウザチャットを必要とするとき。注意点：ブランド制限には小規模配備の例外がある。利用者が 50 を超える前に読む（[ライセンス](https://docs.openwebui.com/license)）。
- **LibreChat** — 向いている：一つの MIT UI が、チームがすでに支払っている複数のプロバイダーと話すとき。注意点：データベース、設定、鍵は自分で運用する（[リポジトリ](https://github.com/LibreChat-AI/LibreChat)）。
- **LobeHub** — 向いている：以前 LobeChat と呼ばれたプロジェクトで、エージェントをスケジュール実行したいとき。注意点：改変したビルドを再配布する前に、現行ライセンスを読む（[リポジトリ](https://github.com/lobehub/lobehub)）。
- **AnythingLLM** — 向いている：アプリの目的が、チームの文書との対話であるとき。注意点：モデルと埋め込みは自分で選び、その選択が品質を決める（[リポジトリ](https://github.com/Mintplex-Labs/anything-llm)）。
- **Jan** — 向いている：各自がデスクトップアプリでローカルモデルと対話するとき。注意点：リモートプロバイダーの連携はマシンの外へ出る（[リポジトリ](https://github.com/janhq/jan)）。
- **LM Studio** — 向いている：ローカルモデルを動かすクローズドソースのデスクトップが欲しいとき。注意点：標準にする前に、ベンダーのサイトで現行条件を確認する（[サイト](https://lmstudio.ai/)）。

**モデルの重みをこのマシンに置きたい**
→ **Gemma 4** か **Qwen3.8-27B** を **Ollama** か **llama.cpp** で配る。アクティブパラメータ数を信じず、メモリを測る（2026-12 確認）。
- **Ollama** — 向いている：すでに選んだモデルを、一つのローカル API で出したいとき。注意点：モデルの取得は外部と通信し得る。閉域はダウンロードの前から始める（[リポジトリ](https://github.com/ollama/ollama)）。
- **llama.cpp** — 向いている：マシンが CPU か、一枚の小さめの GPU であるとき。注意点：GGUF の機密性は、それを動かすプロセス次第である（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Gemma 4** — 向いている：Apache-2.0 のマルチモーダル重み、特に 16 GB 級を想定した 12B が欲しいとき。注意点：12B は自分の GPU で測る。ファミリーには載らないサイズもある（[重み](https://huggingface.co/google/gemma-4-31B-it)）。
- **Qwen3.8-27B** — 向いている：ワークステーション GPU で画像と動画を受ける、Apache-2.0 の 27B が欲しいとき。注意点：カタログは約 24 GB としている。16 GB のカードで足りるとは考えない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。

**モデルを外へ呼ばずにコーディングの助けが欲しい**
→ **Aider**、**OpenCode**、**goose** をローカルサーバーに向ける。この構成をプライベートと呼ぶ前にテレメトリを切る（2026-12 確認）。
- **Aider** — 向いている：ローカルモデルを向いた、ターミナルの git ワークフローが欲しいとき。注意点：既定のモデル設定は、ホスト型 API のままになりやすい（[リポジトリ](https://github.com/Aider-AI/aider)）。
- **OpenCode** — 向いている：アーカイブされた古いリポジトリではなく、現行の OpenCode が欲しいとき。注意点：v2.6.7（2026-12-22）はネイティブ Rust の Rune デスクトップ／Web 系列の現行安定版である。バイナリが `anomalyco/opencode` 由来か確認する（[リリース](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)）。
- **goose** — 向いている：Apache-2.0 の AAIF エージェントをローカル端点に向けたいとき。注意点：v1.64.0 は 2026-12-17 のリリースである。拡張はネットワークツールを足し得る（[リリース](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)）。
- **Ollama** — 向いている：コーディングエージェントが localhost のモデルを呼ぶとき。注意点：エージェントがウェブツールも持つなら、localhost はプライベートではない（[リポジトリ](https://github.com/ollama/ollama)）。

**スマホかノート PC で端末内推論をしたい**
→ Apple の機材は **Core ML**、対応 Android は **Google AI Edge**、ランタイムを自分で配るときは **llama.cpp**（2026-12 確認）。
- **Core ML** — 向いている：アプリが Apple 向けで、モデルをそのチップ向けに変換できるとき。注意点：対象端末で変換して試す。Mac の結果は iPhone の結果ではない（[ドキュメント](https://developer.apple.com/documentation/coreml)）。
- **Google AI Edge** — 向いている：配備先がクラウド API ではなく、対応したエッジランタイムであるとき。注意点：端末が実際に対応するランタイムを選ぶ（[ドキュメント](https://developers.google.com/edge)）。
- **llama.cpp** — 向いている：量子化モデルを同梱し、その品質を受け入れられるとき。注意点：バッテリーと発熱は評価の一部である（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Nova Personal Agent** — 向いている：GPL-3.0 のスマホクライアントで、ツールを端末上で動かしたいとき。注意点：任意のクラウド機能は別のデータ経路である（[リポジトリ](https://github.com/deepnovacore/NovaPersonalAgent)）。

**ベンダーに保存させずに文書と対話したい**
→ ファイルと索引は **LlamaIndex** と **Qdrant** で自分の管理するディスクに残し、チャットの背後でホスト型モデルを有効にしない（2026-12 確認）。
- **LlamaIndex** — 向いている：索引ジョブを自分で作り、ローカルモデルへ向けられるとき。注意点：既定の埋め込み API は保存の経路である（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Qdrant** — 向いている：ベクトルを、自分で動かすデータベースに置きたいとき。注意点：Qdrant Cloud は、ディスク上のバイナリとは別の配備である（[リポジトリ](https://github.com/qdrant/qdrant)）。
- **AnythingLLM** — 向いている：仕事が文書対話である、デスクトップか小さなサーバーアプリが欲しいとき。注意点：プロバイダーをホスト型モデルに切り替えると、断片が外へ出る（[リポジトリ](https://github.com/Mintplex-Labs/anything-llm)）。
- **Khoj** — 向いている：欲しい製品の全体が、自分のノートの検索であるとき。注意点：オンラインのモデル接続は任意だが、オンのままにしやすい（[リポジトリ](https://github.com/khoj-ai/khoj)）。

**マシン内に留まる音声認識が欲しい**
→ **Qwen3-ASR** の重みをローカルで使うか、各ホップを説明できる **Pipecat** の流れを使う（2026-12 確認）。
- **Qwen3-ASR** — 向いている：Apache-2.0 の 0.6B または 1.7B チェックポイントを自分で動かせるとき。注意点：ストリーミングには、自分で設定したランタイムが必要である。重みにプライベートクラウドは含まれない（[重み](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Pipecat** — 向いている：音声認識、モデル、音声合成を別プロセスとして組むとき。注意点：パイプラインがローカルなのは、中のすべてのサービスがローカルなときだけである（[リポジトリ](https://github.com/pipecat-ai/pipecat)）。
- **Whisper** — 向いている：オープンウェイトの音声認識をすでにローカルで動かし、言語もそれが扱えるものであるとき。注意点：音声をこのマシンに残すなら、クライアントをホスト型の音声 API に向けない（[リポジトリ](https://github.com/openai/whisper)）。
- **Kokoro-82M** — 向いている：プライベートな経路で音声を返す必要もあり、小さな Apache-2.0 の声で足りるとき。注意点：これは音声合成であり、認識器ではない（[重み](https://huggingface.co/hexgrad/Kokoro-82M)）。

**複数の内部アプリのためのローカルサーバーが欲しい**
→ 内部名の背後に **vLLM** か **SGLang** を置き、同じアプリをホスト型の双子へ呼ばせない（2026-12 確認）。
- **vLLM** — 向いている：複数のアプリが、共有 GPU で連続バッチを必要とするとき。注意点：社内ネットワークの開いたポートは、アクセス方針ではない（[リポジトリ](https://github.com/vllm-project/vllm)）。
- **SGLang** — 向いている：その共有サーバーから構造化出力も必要なとき。注意点：ピンしたリリースでそのモデルが対応されているか確認する（[リポジトリ](https://github.com/sgl-project/sglang)）。
- **Ollama** — 向いている：アプリが少なく、簡単なローカル API で足りるとき。注意点：LAN 上の共有 Ollama には、自分で足す認証が必要である（[リポジトリ](https://github.com/ollama/ollama)）。
- **Bifrost** — 向いている：モデルがローカルでも、内部アプリがルーティングとログを共有すべきとき。注意点：ローカルサーバーの前のゲートウェイも、ホスト型モデルへのフェイルオーバーを設定できてしまう（[リポジトリ](https://github.com/maximhq/bifrost)）。

**プライベートなベクトル索引が欲しい**
→ ベクトルは自分で動かす **Qdrant** か **pgvector** に置き、埋め込みはローカルの **Qwen3-Embedding** チェックポイントを使う（2026-12 確認）。
- **Qdrant** — 向いている：自分で動かせる専用のベクトルエンジンが欲しいとき。注意点：クラウド製品は任意であり、セルフホストのバイナリではない（[リポジトリ](https://github.com/qdrant/qdrant)）。
- **pgvector** — 向いている：残りのデータがすでに Postgres にあるとき。注意点：拡張はテーブルを代わりに暗号化しない（[リポジトリ](https://github.com/pgvector/pgvector)）。
- **Qwen3-Embedding** — 向いている：自分の GPU で Apache-2.0 の埋め込み重みが欲しいとき。注意点：0.6B、4B、8B は別のチェックポイントである。測ったものを選ぶ（[重み](https://huggingface.co/Qwen/Qwen3-Embedding-8B)）。
- **LlamaIndex** — 向いている：索引ジョブ、メタデータ、引用を自分のコードにしたいとき。注意点：ホスト型埋め込みの既定は、テキストを外へ出す（[リポジトリ](https://github.com/run-llama/llama_index)）。

---

### 🎓 学習と調査

出典をノートの横に残す。流暢な説明でも、違う版であることがある。

**出典を付けたまま論文を読みたい**
→ PDF を **Gemini Notebook** に置くか、**LlamaIndex** で索引し、各ノートがページを指すようにする（2026-12 確認）。
- **Gemini Notebook** — 向いている：少数の PDF に対する、引用付きのマネージドなノートが欲しいとき。注意点：これは出版社の複製ではなく、研究室の文献管理でもない（[製品](https://notebooklm.google.com/)）。
- **LlamaIndex** — 向いている：読書ノートを、ページ引用付きで残し続けるアプリにするとき。注意点：PDF を差し替えたら再索引する（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Khoj** — 向いている：論文を、すでに検索している個人ライブラリへ加えるとき。注意点：索引していないフォルダは見えないまま（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **Perplexity** — 向いている：関連する公開研究を最初に眺め、その後で PDF を開くとき。注意点：チャットを引用しない。論文を引用する（[製品](https://www.perplexity.ai/)）。

**自分のノートから科目を練習したい**
→ 練習の根拠は **LlamaIndex** か **Khoj** にし、教師または解答はモデルの外に置く（2026-12 確認）。
- **Khoj** — 向いている：ノートだけを許された情報源にするとき。注意点：検索の取りこぼしは、短い授業のように見える（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 向いている：ノートを引用しなければならない小テストを作るとき。注意点：違う版のノートも自信を持って引用される（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **LangGraph** — 向いている：授業、小テスト、停止条件を状態にしたいとき。注意点：自信のある説明でも、学習者の水準を超えることがある（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Claude** — 向いている：コースのファイルをマネージドなプロジェクトに置きたいとき。注意点：プランの上限は回答を採点しない（[製品](https://claude.ai/)）。

**リンクを残す調査ノートが欲しい**
→ 限られた資料なら **Gemini Notebook**、ノートが自分のディスクそのものなら **Khoj**（2026-12 確認）。
- **Gemini Notebook** — 向いている：情報源が、アップロードして引用させたいファイル群であるとき。注意点：ノートで資料を消しても、自分の保管庫のファイルが消えるわけではない（[製品](https://notebooklm.google.com/)）。
- **Khoj** — 向いている：リンクとファイルを、自分でバックアップするストアに残したいとき。注意点：索引の新しさは、最後の同期までである（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 向いている：ノートが、出典のスキーマを自分で持つアプリケーションであるとき。注意点：URL は自分で保存する。ライブラリは永続リンクを作り出さない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Perplexity** — 向いている：公開資料の最初のリストを集めているとき。注意点：チャットのターンだけでなく、元のリンクを保存する（[製品](https://www.perplexity.ai/)）。

**用語を落とさずに講座を翻訳したい**
→ **PLaMo 3 Translate** か **Claude** で訳し、モデルに言い換えさせない用語表を残す（2026-12 確認）。
- **PLaMo 3 Translate** — 向いている：講座が日本語と多くの他言語の間を行き来するとき。注意点：コミュニティライセンスは OSI 承認ではない（[発表](https://www.preferred.jp/ja/news/1858)）。
- **Claude** — 向いている：講座が長い文章で、用語集がプロジェクトにあるとき。注意点：流暢な文でも用語の名前を変えることがある（[製品](https://claude.ai/)）。
- **Qwen3.8** — 向いている：言語対に中国語が含まれ、用語集は自分で試すとき。注意点：プロバイダーの選択は、講座がどの地域に保存されるかを決めない（[ドキュメント](https://www.alibabacloud.com/help/en/model-studio/)）。
- **LangGraph** — 向いている：翻訳、用語検査、人のレビューを別の状態にしたいとき。注意点：このグラフに講座を公開させない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**自分で書いたノートから暗記カードを作りたい**
→ カードは **Khoj** か **LlamaIndex** のヒットから作り、自分のノートを引用しないカードは捨てる（2026-12 確認）。
- **Khoj** — 向いている：ノートが、すでに検索しているライブラリにあるとき。注意点：索引していないフォルダからのカードは、自分のノートではなくモデルの記憶からのカードである（[リポジトリ](https://github.com/khoj-ai/khoj)）。
- **LlamaIndex** — 向いている：各カードがソースノードの id を保存する必要があるとき。注意点：その検査は自分で書く。検索は代わりにやってくれない（[リポジトリ](https://github.com/run-llama/llama_index)）。
- **Claude** — 向いている：アップロードしたファイルからカードの初稿が欲しいとき。注意点：ファイルにない事実を足したカードは捨てる（[製品](https://claude.ai/)）。
- **ChatGPT** — 向いている：ノートが、学習に使っているチャットのワークスペースにすでにあるとき。注意点：プランのファイル機能は間隔反復のシステムではない（[製品](https://chatgpt.com/)）。

---

### 🧠 モデル選択

*利用傾向の参考（[OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai/2026)、2026-11-30 までの OpenRouter トラフィック集計であり市場全体ではない）：エージェント系 API キーが 11 月のトークン量の 79% を占め（2025 年 12 月は 19%）、オープンウェイトがトークンの 78% を占める一方、支出の約 4 分の 3 はクローズドモデルに集中。有料混合単価はキャッシュ主導で 84% 下落し、コーディング向けトークン首位モデルは毎週入れ替わった。*

**複雑な多段階推論を処理したい**
→ 自分の課題で **GPT-6.3 Astra** と **Claude Fable 5.2** を比べる。他の現行のトレードオフは **Claude Opus 5.6**、**GPT-6.2 Sol**、**Gemini 4 Carbon**（2026-12 確認）。
- **GPT-6.3 Astra** — 向いている：課題が最も難しい推論、コーディング、コンピュータ使用であるとき。注意点：GPT-6.2 Astra は前の旗艦で、同じ標準価格 $8/$40、入力はテキストと画像だけでまだ販売されている。GPT-6.3 Astra はネイティブ音声と Responses の video_read ツール、および最長 24 時間の Persistent モードを加える。動画は入力モダリティではない（[6.3 モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 モデル](https://developers.openai.com/api/docs/models/gpt-6.2-astra)、[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Claude Fable 5.2** — 向いている：一般提供の Fable モデル `claude-fable-5-2` が欲しいとき。注意点：Mythos 5.2 は同じ能力だが、Anthropic の検証プログラム経由に限られる。思考はオンのままで、強制ツール選択は HTTP 400 を返す（[モデル](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)）。
- **Claude Opus 5.6** — 向いている：1M の文脈を持つ、現行の Opus 級の既定が欲しいとき。注意点：Opus 5.6 は Opus 5.5 と同じ価格で利用できる（[モデル](https://www.anthropic.com/claude/opus)）。
- **GPT-6.2 Sol** — 向いている：Astra より低い価格で、OpenAI の現行の均衡モデルを複雑な仕事に使いたいとき。注意点：GPT-6.1 Sol はまだ販売されており、この既定ではない。予算を決める前に現行のトークン価格を読む（[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Gemini 4 Carbon** — 向いている：課題が Gemini API 上の長い推論か深い検証であるとき。注意点：Neon と Carbon は有料枠のモデルである。Gemini Helium（`gemini-helium`）が現行の日常枠で、Hydrogen と同じ $1.50/$7.50 であり、アップグレード経路は Hydrogen から Helium である。Hydrogen は引き続き使え、Antigravity の既定にも含まれる。Gemini 3.8 Flash は導入期間中、より安い安定端点のままで、その期間は 2026-12-31 まで続く（[ガイド](https://aistudio.google.com/docs/choosing-a-model)）。

**低コストで大量処理したい**
→ 出力長とキャッシュヒット率で **GPT-6 Luna**、**Gemini 3.8 Flash**、**DeepSeek V4.1-Flash** を測る。DeepSeek のピークは UTC 01:00–04:00 と 06:00–10:00 で、月曜から金曜、中国の祝日を除く。週末とそれらの祝日は終日オフピークである（2026-12 確認）。
- **GPT-6 Luna** — 向いている：負荷が大きく、品質の最後の一点より、掲示された低いトークン価格が重要なとき。注意点：モデルページの価格は、再試行の後の成功タスク単価ではない（[モデル](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **DeepSeek V4.1-Flash** — 向いている：`deepseek-flash` を振り分けられ、今日のピークとオフピークの価格表を確認済みのとき。注意点：退役した V4-Flash の名前はここへルーティングされる。古い価格表で予算を組まない（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Gemini 3.8 Flash** — 向いている：Flash の遅延と関数呼び出しで足り、導入期間の後に価格を再確認するとき。注意点：プロモーション料金を、価格ページを見ずに契約へ写さない（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **OpenRouter** — 向いている：一つの鍵で、どの安いモデルが実際にタスクを終えるかを測りたいとき。注意点：ルーターは、失敗した再試行を無料にはしない（[サイト](https://openrouter.ai/)）。

**中国語対応の Agent を作りたい**
→ **Qwen4-Max**、**Kimi K3.1 Pro**、**DeepSeek V4**、**GLM-5.3-Flash**、**ERNIE 5.1** を候補にし、用語とツールのスキーマを試す（2026-12 確認）。
- **Qwen4-Max** — 向いている：Alibaba の現行で性能が最も高い Qwen モデル `qwen4-max` が欲しいとき。注意点：Qwen3.8 の重みはまだ入手できるが、この旗艦ではない。ホスト型アクセス、ダウンロードできる重み、ライセンスは三つの別の事実である。要件が Apache-2.0 の重みなら Qwen4-35B-A3B を使う（[ドキュメント](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **Kimi K3.1 Pro** — 向いている：Moonshot の現行の長い文脈のオープンウェイトのチェックポイントが必要なとき。注意点：Kimi K3 のモデルカードは `new_version` を `moonshotai/Kimi-K3.1-Pro` にしている。K3 の重みは Hub に残っている。ライセンスはカスタム（`kimi-k3` / other）であり、MIT でも Apache-2.0 でもない（[K3 カード](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。
- **DeepSeek V4** — 向いている：エージェントが現行の DeepSeek API を呼び、中国語のツールトレースは自分で試すとき。注意点：Pro と Flash のチェックポイントは異なる。価格ページで id を確認する（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **GLM-5.3-Flash** — 向いている：カスタムライセンスの GLM-5.3 ではなく、MIT のマルチモーダル重みが欲しいとき。注意点：Flash と Flash 以外のチェックポイントはライセンスを共有しない（[重み](https://huggingface.co/zai-org/GLM-5.3-Flash)）。
- **ERNIE 5.1** — 向いている：配備が Baidu のホスト型 ERNIE 端点を使わなければならないとき。注意点：ホスト型の ERNIE 5.1 は、Apache-2.0 の ERNIE 5.5 Flash Preview の重みではない（[記事](https://ernie.baidu.com/blog/posts/ernie-5.1-0508-release/)）。

**GPUメモリが約16 GBの場合**
→ 対応した量子化の **Phi-4** か **Gemma 4 12B** から始め、その後で測る。35B の混合エキスパートは、活性化が約 3B だから載るわけではない（2026-12 確認）。
- **Gemma 4 12B** — 向いている：16 GB 級のカードを想定した、マルチモーダルな Gemma のサイズが欲しいとき。注意点：自分の文脈長で KV キャッシュを測る。ファミリーにはより大きいサイズもある（[記事](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/)）。
- **Phi-4** — 向いている：小さな MIT のモデルでタスクに足りるとき。注意点：14B と、より小さい Phi-4 の変種は同じチェックポイントではない（[製品](https://azure.microsoft.com/en-us/products/phi)）。
- **llama.cpp** — 向いている：量子化して、パラメータの標語ではなく実メモリを見るとき。注意点：量子化で載っても、タスクは失敗し得る（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Inkling 2 Mini** — 向いている：ノート PC 規模の、Apache-2.0 のループ型混合エキスパートを試したいとき。注意点：合計 26.4B の重みは保存が必要である。活性化パラメータは VRAM の請求書ではない（[重み](https://huggingface.co/thinkingmachines/Inkling-2-Mini)）。

**大容量ワークステーションやGPUクラスタがある場合**
→ 量子化して測った後のワークステーション候補は **Qwen3.8-27B**、**Gemma 4 31B**、**Muse Glimmer 1.5 (30B)**。**DeepSeek V4.1-Flash** のような大きな混合モデルは、はるかに多い合計メモリを要する（2026-12 確認）。
- **Qwen3.8-27B** — 向いている：手持ちが 24 GB 前後のワークステーション GPU 一枚であるとき。注意点：そのサイズはカタログ上の目安であり、自分の文脈長の測定ではない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Gemma 4 31B** — 向いている：より大きい Apache-2.0 の Gemma 指示モデルが欲しいとき。注意点：31B は、16 GB カード向けの 12B ではない（[重み](https://huggingface.co/google/gemma-4-31B-it)）。
- **Muse Glimmer 1.5 (30B)** — 向いている：1M+ コンテキストと QAD INT4/NVFP4 量子化を備えた Meta の Apache-2.0 約 29.6B ローカルエージェント／コーディングモデルが欲しいとき。注意点：コンシューマ GPU 一枚はベンダーの想定クラスで、音声は非対応、`muse-inference` はプレリリース限定（`v0.1.0rc7`、2026-12-19）で、安定版の GA タグはまだない。自分の機材は測る（[重み](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)）。
- **DeepSeek V4.1-Flash** — 向いている：クラスタがノート PC ではなく、数千億規模のバックボーンを載せられるとき。注意点：重みは数百 GB 級である。活性化パラメータはダウンロードを小さくしない（[重み](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)）。

**コーディング用モデルを選びたい**
→ 基線は **Claude Sonnet 5.6** か **GPT-6.2 Sol**。より難しい課題だけを **GPT-6.3 Astra** か **Claude Fable 5.2** に出す（2026-12 確認）。
- **Claude Sonnet 5.6** — 向いている：現行の Sonnet 級コーディングの既定が欲しいとき。注意点：Sonnet 5.6 は Sonnet 5.5 と同じトークン単価である（[モデル](https://www.anthropic.com/claude/sonnet)）。
- **GPT-6.2 Sol** — 向いている：コーディングを OpenAI API か有料プランの Codex で行い、現行の均衡ティアが欲しいとき。注意点：GPT-6.1 Sol はまだ販売されている。ベンダーのベンチマーク比較は、自分のリポジトリの合格率ではない（[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6.3 Astra** — 向いている：難しい課題が現行旗艦 gpt-6.3-astra に見合うとき。注意点：GPT-6.2 Astra は同じ標準価格 $8/$40 でまだ販売され、入力はテキストと画像だけで、video_read ツールはない（[6.3 モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[6.2 モデル](https://developers.openai.com/api/docs/models/gpt-6.2-astra)）。
- **Muse Spark 1.3** — 向いている：すでに Meta Model API か Muse Code を使っているとき。注意点：Muse Spark Open の重みは公開済みである（総 816B、アクティブ 42B、コンテキスト 1M）。Spark 1.3 は API モデルのままである。このオープン公開はその API チェックポイントではなく、9 月の発表記事にあるロードマップの文は古い（[オープンウェイト](https://research.meta.ai/blog/muse-spark-open)）。
- **Qwen3.8-27B** — 向いている：コーダーを、自分の管理する機材で動かす必要があるとき。注意点：Apache-2.0 が覆うのはこの重みであり、他のすべての Qwen チェックポイントではない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。

**マルチモーダル理解が必要**
→ **Gemini 3.8 Flash** はテキスト、画像、音声、動画、PDF を受け、テキストを返す。ローカル重みは自分のファイルで **Qwen3.8-27B** か **Gemma 4** を試す（2026-12 確認）。
- **Gemini 3.8 Flash** — 向いている：一つのホスト型モデルが複数のメディアを読み、テキストで答える必要があるとき。注意点：入力できることは、画像や動画の生成ではない（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Qwen3.8-27B** — 向いている：画像と動画の理解を自分の GPU で動かしたいとき。注意点：音声入力は、この 27B のモデルカードの用途ではない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Gemma 4** — 向いている：Apache-2.0 の Gemma 重みが欲しいとき。音声入力は E2B、E4B、12B で対応する。注意点：リンク先の 31B カードはテキストと画像のみで、音声エンコーダはなく、12B と 31B は交換できない（[重み](https://huggingface.co/google/gemma-4-31B-it)）。
- **Inkling** — 向いている：テキスト、画像、音声を受ける大きな Apache-2.0 モデルが必要なとき。注意点：完全なモデルは数千億パラメータであり、16 GB のダウンロードではない（[モデル](https://thinkingmachines.ai/inkling/)）。

**500K token以上の文脈が必要**
→ **GPT-6.3 Astra**、**Claude Fable 5.2**、**Claude Sonnet 5.6**、**Gemini 3.8 Flash**、**Kimi K3.1 Pro** を比べる。**GPT-6 Astra** は標準価格がより高い 1.05M のモデルのままである。ウィンドウは、プロンプトに残った余地と同じではない（2026-12 確認）。
- **GPT-6.3 Astra** — 向いている：現在の旗艦で、1,050,000 トークンの文脈が欲しいとき。注意点：標準価格は 100 万トークンあたり入力 $8、出力 $40。入力が 272K を超えると標準料金は入力 $16、出力 $60。動画は Responses の `video_read` ツールであり、ネイティブ入力ではない。Pro と Ultrafast は非対応（[モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **Gemini 3.8 Flash** — 向いている：約 100 万の入力トークンとマルチモーダルなファイルが必要なとき。注意点：出力の上限は入力ウィンドウよりずっと小さい（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Claude Sonnet 5.5** — 向いている：長い仕事がコーディングか文書で、予算が Sonnet 級のコストであるとき。注意点：1M のウィンドウにも、ツール、思考、出力が含まれる（[モデル](https://www.anthropic.com/claude-sonnet-5-5)）。
- **Claude Fable 5.2** — 向いている：長い文書に、現行の Fable 級モデル claude-fable-5-2 も必要なとき。注意点：Fable 5.1 は 1M のウィンドウのまま販売されており、このモデルではない。文脈は Fable 5.2 のページで確認し、Sonnet の数字を写さない（[モデル](https://platform.claude.com/docs/en/models/fable-5-2/overview)）。
- **Kimi K3.1 Pro** — 向いている：Moonshot の現行の長い文脈のオープンウェイトのチェックポイントが必要なとき。注意点：Kimi K3 のモデルカードは `new_version` を `moonshotai/Kimi-K3.1-Pro` にしている。K3 の重みは Hub に残っている。ライセンスはカスタム（`kimi-k3` / other）であり、MIT でも Apache-2.0 でもない（[K3 カード](https://huggingface.co/moonshotai/Kimi-K3)、[K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)）。
- **GPT-6 Astra** — 向いている：その長いタスクが、Astra に見せてよい種類のものであるとき。注意点：アクセスと長いプロンプトの追加料金はモデルページにあり、標語の中にはない（[モデル](https://developers.openai.com/api/docs/models/gpt-6-astra)）。

**リアルタイム音声が必要**
→ 音声対音声は **GPT-Live-1.2**（`v1/live/sessions`）か **GPT-Realtime-2.1**（Realtime API）、または **Gemini Live 1** を評価する。パイプラインなら **Qwen3-ASR** を **Qwen3-TTS** または **Kokoro-82M** と分ける（2026-12 確認）。
- **GPT-Live-1.2** — 向いている：OpenAI の現行の全二重音声 API（ライブ動画を含む）を `v1/live/sessions` で使いたいとき。注意点：これは GPT-Realtime-2.1 ではない。アクティブな音声は 1 分 $0.05、動画付きのアクティブは 1 分 $0.07、スタンバイは 1 分 $0.02（[モデル](https://developers.openai.com/api/docs/models/gpt-live-1.2)）。
- **GPT-Realtime-2.1** — 向いている：OpenAI の現行 Realtime API の音声対音声モデルが欲しいとき。注意点：API 上の全二重音声は GPT-Live-1.2 であり、この Realtime モデルではない。ChatGPT の消費者向け音声製品は両方とも別である（[モデル](https://developers.openai.com/api/docs/models/gpt-realtime-2.1)）。
- **Gemini Live 1** — 向いている：新しい Gemini Live セッションを始めるとき。注意点：`gemini-4-live` は停止の告知なく引き続き使える。4 Live カードの有料音声の表示価格は、入力が 100 万トークンあたり $3.00 または 1 分あたり $0.005、出力が 100 万トークンあたり $12.00 または 1 分あたり $0.018 のままである（[モデル](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 4 Live** — 向いている：既存の `BidiGenerateContent` 統合がすでに `gemini-4-live` を使っているとき。注意点：Gemini Live 1（`gemini-live-1`）が推奨の本番 Live モデルであり、`gemini-4-live` に停止の告知はない（[モデル](https://aistudio.google.com/docs/models/gemini-4-live)）。
- **Gemini 3.1 Flash Live** — 向いている：12 月 2 日の発表ではなく、それ以前の Live API プレビューが必要なとき。注意点：プレビューとして扱い、割り込みは自分で試す（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview)）。
- **Qwen3-ASR** — 向いている：認識は自分で動かす Apache-2.0 の重みで、返事は別の声にするとき。注意点：このチェックポイントは話し返さない（[重み](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)）。
- **Kokoro-82M** — 向いている：返事の声が小さく、ローカルで、Apache-2.0 である必要があるとき。注意点：音声認識はしない（[重み](https://huggingface.co/hexgrad/Kokoro-82M)）。

**画像生成・編集が必要**
→ 自分の参照で **Nano Banana 3**、**GPT-Image-2.6**、**Seedream 5.5**、**FLUX 3.1** を比べる。新しい作業を DALL·E 3 や `gpt-image-2` で始めない（2026-12 確認）。
- **Nano Banana 3** — 向いている：生成と編集を、現行の Gemini 画像モデルで行うとき。注意点：実際に頼む解像度の価格を読む（[価格](https://ai.google.dev/gemini-api/docs/pricing)）。
- **GPT-Image-2.6** — 向いている：SVG や短い GIF を含め、画像を OpenAI API に残すとき。注意点：`gpt-image-2` と `gpt-image-2-2026-04-21` は Deprecated で、停止日は February 10, 2027。推奨の置き換えは `gpt-image-2.6-sunburst` または `gpt-image-2.6-flare`（[非推奨一覧](https://developers.openai.com/api/docs/deprecations)）。
- **Seedream 5.5** — 向いている：画像を何ラウンドも編集するとき。注意点：これは画像のファミリーであり、Seedance の動画ではない（[記事](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)）。
- **FLUX 3.1** — 向いている：2026 年 12 月の Black Forest Labs 静止画 API が欲しいとき。注意点：ホスト型 3.1 の価格は、FLUX.2 オープンウェイトの条件ではない（[記事](https://bfl.ai/blog/flux-3-1)）。
- **Midjourney V8.2 Edit** — 向いている：作り手が alpha サイトにいて、仕事が指示による編集であるとき。注意点：これは alpha である。主生成器は V8.1 のまま（[変更履歴](https://updates.midjourney.com/alpha-changelog-9-2-26/)）。

**動画生成・編集が必要**
→ Gemini API 上の対話的な修正は **Gemini Omni 1.2 Flash**、重みを自分で動かすときは **LTX-2.5**。Veo 3.1 プレビューで新しい Gemini API の流れを始めず、退役した OpenAI Videos API にも新しい流れを載せない（2026-12 確認）。
- **Gemini Omni 1.2 Flash** — 向いている：人が会話で、短い同期クリップを直すとき。注意点：ホスト型の既定は最長 15 秒である（[ドキュメント](https://aistudio.google.com/docs/omni)）。
- **Veo 3.1** — 向いている：Gemini Enterprise Agent Platform で Veo 3.1 GA へのアクセスがすでにあるとき。注意点：Gemini API のプレビュー ID veo-3.1-generate-preview、veo-3.1-fast-generate-preview、veo-3.1-lite-generate-preview は 2026-10-22 に停止した。新しい Gemini API の動画作業は Gemini Omni 1.2 Flash に置く（[ドキュメント](https://aistudio.google.com/docs/veo)）。
- **HappyWan** — 向いている：より長い単一ショットの、ホスト型参照動画が欲しいとき。注意点：オープンウェイトはない（[ドキュメント](https://docs.qwencloud.com/models/happywan)）。
- **Seedance 2.5** — 向いている：ブリーフが、最長約 30 秒のホスト型ワンショットであるとき。注意点：Seedance API の公式料金ページは Dreamina-Seedance-2.5 を、480p/720p の入力は動画なしで 100 万トークンあたり $12.84、動画ありで $7.68、1080p は動画なしで $14.04、動画ありで $8.4 と載せている。このページに Seedance 2.6 の価格はない（[料金](https://seed.bytedance.com/en/seedance-enterprise/api)）。
- **MiniMax H3** — 向いている：古い Hailuo の系統ではなく、ネイティブ音声付き動画のオープンウェイトが欲しいとき。注意点：コミュニティライセンスは Apache-2.0 ではなく、Hailuo 2.3 は置き換えられた旗艦である（[重み](https://huggingface.co/MiniMaxAI/MiniMax-H3)）。
- **LTX-2.5** — 向いている：マルチショットの動画と音声を、自分で運用する機材で動かす必要があるとき。注意点：ライセンスはそのモデル向けの商用条件である（[重み](https://huggingface.co/Lightricks/LTX-2.5)）。

**MITまたはApache-2.0のモデル重みが必要**
→ **Qwen3.8-27B**、**Qwen4-35B-A3B**、**Gemma 4**、**Mistral Small 4**、**DeepSeek V4.1-Flash**、**GLM-5.3-Flash**、**Inkling** は、そのチェックポイント自身のライセンスがそう書いているときだけ選ぶ（2026-12 確認）。
- **Qwen3.8-27B** — 向いている：27B の Apache-2.0 マルチモーダルチェックポイントが必要なとき。注意点：このライセンスを他の Qwen の名前へ写さない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Qwen4-35B-A3B** — 向いている：2026 年 12 月の Apache-2.0 Qwen 混合エキスパート重みが欲しいとき。注意点：約 3B の活性化はメモリの請求書ではない。モデルカードは 35B に加えて 20B の n-gram 埋め込みと 2B の MTP も保存する（[重み](https://huggingface.co/Qwen/Qwen4-35B-A3B)）。
- **Gemma 4** — 向いている：重みが Google の Apache-2.0 Gemma ファミリーであるべきとき。注意点：これは Gemma であり、オープンな Gemini 4 ではない（[重み](https://huggingface.co/google/gemma-4-31B-it)）。
- **Mistral Small 4** — 向いている：Apache-2.0 の 119B スパースモデルがクラスタに合うとき。注意点：ダウンロードしたファイルが、カードに書かれた Apache-2.0 チェックポイントか確認する（[重み](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)）。
- **DeepSeek V4.1-Flash** — 向いている：DeepSeek-V4.1-Flash として公開された MIT のテキストと画像のチェックポイントが欲しいとき。注意点：退役した V4-Flash の API 名は経路であり、二つ目のライセンスではない（[重み](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)）。
- **GLM-5.3-Flash** — 向いている：MIT の Flash チェックポイントを特に欲しいとき。注意点：Flash の付かない GLM-5.3 はカスタムライセンスである（[重み](https://huggingface.co/zai-org/GLM-5.3-Flash)）。
- **Inkling** — 向いている：Thinking Machines のカードにある Apache-2.0 の許諾が要件であるとき。注意点：Kimi K3、MiniMax M3、Llama は別の条件である。このラベルをそれらへ流用しない（[モデル](https://thinkingmachines.ai/inkling/)）。

**埋め込みと再ランキングが必要**
→ 埋め込みは自分の GPU の **Qwen3-Embedding** か、**Cohere Embed v4**、**Gemini Embedding 2**、**Voyage 4** のようなホスト型を使い、その後で候補を再ランクする（2026-12 確認）。
- **Qwen3-Embedding** — 向いている：ベクトルが、自分で動かす Apache-2.0 の重みである必要があるとき。注意点：0.6B、4B、8B は次元も品質も異なる（[重み](https://huggingface.co/Qwen/Qwen3-Embedding-8B)）。
- **Cohere Embed v4** — 向いている：ホスト型のマルチモーダル埋め込みが欲しく、自分のコーパスで採点するとき。注意点：プロバイダーの条件と、頼むベクトルサイズは請求の一部である（[ドキュメント](https://docs.cohere.com/docs/cohere-embed)）。
- **Gemini Embedding 2** — 向いている：残りのスタックがすでに Gemini にあるとき。注意点：そのベクトルを、再索引なしに別ファミリーの索引と混ぜない（[ドキュメント](https://ai.google.dev/gemini-api/docs/embeddings)）。
- **Voyage 4** — 向いている：ホスト型のテキストまたはコード埋め込みが欲しく、再ランクは別に行うとき。注意点：Voyage 4 Nano がオープンウェイトの姉妹である。ホスト型の名前はそのファイルではない（[ドキュメント](https://docs.voyageai.com/docs/embeddings)）。

**文書解析やコンテンツ判定が必要**
→ 解析は **Docling** か **Mistral OCR 4.1**。**Shieldstral 1.0** は、人か規則が覆せるポリシーラベルとしてだけ使う（2026-12 確認）。
- **Docling** — 向いている：文書の構造を次のシステムまで残す必要があるとき。注意点：変換器はモデレーターではない（[リポジトリ](https://github.com/docling-project/docling)）。
- **Mistral OCR 4.1** — 向いている：ホスト型のブロック、ボックス、信頼度が欲しいとき。注意点：低いスコアは人へ回す（[モデル](https://docs.mistral.ai/models/ocr-4-1)）。
- **Shieldstral 1.0** — 向いている：テキストや画像のポリシーラベルに、Apache-2.0 の分類器が必要なとき。注意点：公開プレビューのラベルは入力であり、最終的な禁止ではない（[モデル](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Unstructured** — 向いている：自分の規則の前に、オープンソースの分割器が欲しいとき。注意点：分割したテキストにも、捕まえたかったものが残り得る（[リポジトリ](https://github.com/Unstructured-IO/unstructured)）。

**安くてツール呼び出しができる API が必要**
→ 入力トークンではなく、成功したタスクの値段を見る。実際のツールトレースで **GPT-6 Luna**、**Gemini 3.8 Flash**、**DeepSeek V4.1-Flash** を測る（2026-12 確認）。
- **GPT-6 Luna** — 向いている：ツールのループが単純で、予算が掲示された Luna の価格であるとき。注意点：再試行とツール出力は、入力価格が示すより高くなり得る（[モデル](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **Gemini 3.8 Flash** — 向いている：文書化された関数呼び出しと Flash の遅延が必要なとき。注意点：最安と呼ぶ前に価格表を見直す（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **DeepSeek V4.1-Flash** — 向いている：公表されたピークとオフピークの価格表の中で運用できるとき。注意点：ピークは UTC 01:00–04:00 と 06:00–10:00 で、月曜から金曜、中国の祝日を除く。週末とそれらの祝日は終日オフピークで、キャッシュミスは別の価格である（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Bifrost** — 向いている：最安のモデルがタスクごとに変わり、切り替えをプロンプトの外に置きたいとき。注意点：ツールのスキーマに失敗する安いモデルへの振り分けは節約ではない（[リポジトリ](https://github.com/maximhq/bifrost)）。

**強い日本語モデルが必要**
→ 自分の敬語、人名、日付で **Sarashina3.2 mini thinking**、**ELYZA-Thinking-1.0**、**PLaMo 3.0 Fin** を試す（2026-12 確認）。
- **Sarashina3.2 mini thinking** — 向いている：sarashina.ai API で、関数呼び出しのある日本語の思考モデルが欲しいとき。注意点：これはプロプライエタリな無料ベータであり、オープンウェイトではない（[ドキュメント](https://docs.sarashina.ai/models)）。
- **ELYZA-Thinking-1.0** — 向いている：自分で動かせる、Apache-2.0 の日本語と英語の重みが欲しいとき。注意点：33B と 32B-A3B は別のファイルである（[重み](https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-33b)）。
- **PLaMo 3.0 Fin** — 向いている：領域が日本語の金融で、8B をオンプレミスで動かしたいとき。注意点：コミュニティライセンスは OSI 承認ではない（[重み](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)）。
- **Rakuten AI 3.0.1** — 向いている：非常に大きい Apache-2.0 の日本語混合エキスパートをホストできるとき。注意点：Hugging Face のゲートは EU からのダウンロードを拒否する（[重み](https://huggingface.co/Rakuten/RakutenAI-3.0.1)）。
- **NTT tsuzumi 2** — 向いている：購入者が、NTT のプロプライエタリなオンプレミス日本語エンタープライズモデルを欲しいとき。注意点：2026-05-19 の更新はオンプレミスとプライベートクラウドのサービスであり、公開された重みファイルではない（[リリース](https://group.ntt/jp/newsrelease/2026/05/19/260519a.html)）。

**信頼できる構造化ツール呼び出しが必要**
→ オブジェクトは **Pydantic AI** で検証する。**Claude Sonnet 5.5** では強制ツール選択に依存しない（2026-12 確認）。
- **Pydantic AI** — 向いている：呼び出し側が Python で、形の誤りはコードで失敗すべきとき。注意点：少なくとも v2.80.0 を使う（[リリース](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **Gemini 3.8 Flash** — 向いている：関数呼び出しが文書化された機能で、各ツールについて試せるとき。注意点：関数呼び出しはデータベースへのコミットではない（[モデル](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)）。
- **Claude Sonnet 5.5** — 向いている：エージェントが `tool_choice` を強制せずにツールを頼めるとき。注意点：`any` と `tool` は HTTP 400 を返す（[モデル](https://www.anthropic.com/claude-sonnet-5-5)）。
- **SGLang** — 向いている：構造化呼び出しをローカルのサービングで制約するとき。注意点：自分のモデルが実際に含まれるリリースをピンする（[リポジトリ](https://github.com/sgl-project/sglang)）。

---

### 🏗️ インフラ

導入上の前提を、選んだ構成要素と実際の負荷で検証する。

**すべてローカルで動かしたい**
→ モデルは **Ollama** か **llama.cpp**、ベクトルは **Qdrant** か **pgvector**。ローカルと呼ぶ前に、リモートのコネクタをすべて切る（2026-12 確認）。
- **Ollama** — 向いている：アプリが簡単なローカル API を必要とするとき。注意点：モデルの取得とテレメトリはマシンの外へ出得る（[リポジトリ](https://github.com/ollama/ollama)）。
- **llama.cpp** — 向いている：マシンが CPU か、一枚の小さめの GPU であるとき。注意点：量子化は回答を変える（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Qdrant** — 向いている：ベクトルを自分で動かすエンジンに置きたいとき。注意点：Qdrant Cloud は別の選択である（[リポジトリ](https://github.com/qdrant/qdrant)）。
- **pgvector** — 向いている：Postgres がすでにデータベースであるとき。注意点：この拡張は、クライアントがホスト型モデルを呼ぶことを止めない（[リポジトリ](https://github.com/pgvector/pgvector)）。
- **Open WebUI** — 向いている：人々がそのローカルサーバーの前にブラウザを必要とするとき。注意点：リモートモデルの切り替えは、ローカルだという主張を取り消す（[ライセンス](https://docs.openwebui.com/license)）。

**API 費用を抑えたい**
→ トークン、ツール、再試行を測り、安定したプレフィックスをキャッシュし、予算が尽きたら **Bifrost** か **Amazon Bedrock Gateway** で呼び出しを止める（2026-12 確認）。
- **Bifrost** — 向いている：上限を、自分で動かすゲートウェイに置きたいとき。注意点：直接の鍵は上限を迂回する（[リポジトリ](https://github.com/maximhq/bifrost)）。
- **Amazon Bedrock Gateway** — 向いている：アカウントが AWS で、停止がモデルの前に起きる必要があるとき。注意点：これは 2026 年 12 月 1 日の AWS 機能であり、ライブラリではない（[ニュース](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **Helicone** — 向いている：どの呼び出しが実際に費用を使ったかを見る必要があるとき。注意点：ログは次の呼び出しを拒否しない（[リポジトリ](https://github.com/Helicone/helicone)）。
- **DeepSeek V4.1-Flash** — 向いている：公表されたピークとオフピークの価格表を受け入れられるとき。注意点：ピークは UTC 01:00–04:00 と 06:00–10:00 で、月曜から金曜、中国の祝日を除く。週末とそれらの祝日は終日オフピークである（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。

**企業規模へ拡張したい**
→ クォータと永続ログのあるランタイムを選ぶ。AWS なら **Amazon Bedrock AgentCore**、自分のキューの横なら **LangGraph**（2026-12 確認）。
- **Amazon Bedrock AgentCore** — 向いている：セッションが AWS 上で何日も動くことがあるとき。注意点：2026-08-06 に説明された GA のインスタンス上限は 14 日である（[告知](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/)）。
- **LangGraph** — 向いている：すでに運用している基盤の上でグラフを伸ばすとき。注意点：1.3.0 は Python 3.11 以降が必要である（[リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **vLLM** — 向いている：ボトルネックが一つのモデルの GPU スループットであるとき。注意点：開いたポートはテナント分離ではない（[リポジトリ](https://github.com/vllm-project/vllm)）。
- **Langfuse** — 向いている：テナントごとのトレースを分けられる必要があるとき。注意点：保存してはいけないものは、自分で伏せる（[リポジトリ](https://github.com/langfuse/langfuse)）。

**閉域網・規制環境へ導入したい**
→ 重み、ライセンス、ミラー、テレメトリを棚卸しする。セルフホストのライブラリだけでは閉域にならない（2026-12 確認）。
- **llama.cpp** — 向いている：バイナリと GGUF を、自分の管理する媒体で持ち込めるとき。注意点：ネットワークを切る前に、誰かが取得している必要がある（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Ollama** — 向いている：重みがすでに中にある後で、運用者がローカル API を欲しいとき。注意点：規制されたネットワークでモデルを取得させない（[リポジトリ](https://github.com/ollama/ollama)）。
- **vLLM** — 向いている：GPU サーバーが境界の内側にあるとき。注意点：既定のイメージ取得は外向きの呼び出しである（[リポジトリ](https://github.com/vllm-project/vllm)）。
- **Langfuse** — 向いている：トレースを、同じ境界内のディスクに残す必要があるとき。注意点：クラウドのプロジェクトは、その配備ではない（[リポジトリ](https://github.com/langfuse/langfuse)）。

**エッジ・モバイルへ導入したい**
→ 実際に出荷する端末で **Core ML**、**Google AI Edge**、**llama.cpp** を使い、電池と精度を一緒に測る（2026-12 確認）。
- **Core ML** — 向いている：端末が Apple の機材であるとき。注意点：Mac のベンチマークは iPhone のベンチマークではない（[ドキュメント](https://developer.apple.com/documentation/coreml)）。
- **Google AI Edge** — 向いている：対象が対応した Android かエッジランタイムであるとき。注意点：その端末が対応するランタイムを選ぶ（[ドキュメント](https://developers.google.com/edge)）。
- **llama.cpp** — 向いている：量子化ランタイムを自分で同梱するとき。注意点：発熱と電池は結果の一部である（[リポジトリ](https://github.com/ggml-org/llama.cpp)）。
- **Nova Personal Agent** — 向いている：スマホのクライアントが端末上でツールを動かすとき。注意点：任意のクラウド機能は二つ目の経路である（[リポジトリ](https://github.com/deepnovacore/NovaPersonalAgent)）。

**複数モデルプロバイダーを利用したい**
→ プロバイダーの前に **Bifrost** か **OpenRouter** を置き、ワークフローの状態は自分のデータベースに残す（2026-12 確認）。
- **Bifrost** — 向いている：ルーターとログを自分でホストするとき。注意点：フェイルオーバーは、評価を通ったモデルを黙って替え得る（[リポジトリ](https://github.com/maximhq/bifrost)）。
- **OpenRouter** — 向いている：比較のため、一つの鍵で多くのホスト型モデルに届きたいとき。注意点：統一された請求は、プロバイダーごとの契約ではない（[サイト](https://openrouter.ai/)）。
- **LibreChat** — 向いている：人が一つのセルフホスト UI からプロバイダーを切り替えるとき。注意点：各鍵は自分で運用する（[リポジトリ](https://github.com/LibreChat-AI/LibreChat)）。
- **LangGraph** — 向いている：プロバイダーはノードで、状態は自分のものであるとき。注意点：ホスト型サービスのチェックポインタは、別のプロバイダーである（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**スタック全体をセルフホストしたい**
→ **vLLM** か **Ollama**、**Qdrant**、**LangGraph**、**Langfuse** を組み合わせ、重みとキャッシュと同時実行のメモリを一緒に見積もる（2026-12 確認）。
- **vLLM** — 向いている：複数のアプリがそのモデルを呼ぶとき。注意点：GPU ホストは自分で運用する（[リポジトリ](https://github.com/vllm-project/vllm)）。
- **Qdrant** — 向いている：索引が、自分でパッチするスタックの一部であるとき。注意点：マネージドクラスタは別の運用者である（[リポジトリ](https://github.com/qdrant/qdrant)）。
- **LangGraph** — 向いている：エージェントの状態を自分のデータベースの横に置きたいとき。注意点：このライブラリはホスト型の制御プレーンではない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Langfuse** — 向いている：トレースを、自分でアップグレードするサーバーに残すとき。注意点：セルフホストでも保存期間の決定は必要である（[リポジトリ](https://github.com/langfuse/langfuse)）。

**キャッシュされたプロンプトのプレフィックスを再利用したい**
→ 安定したプレフィックスをバイト単位で同一に保ち、プロバイダーのキャッシュ規則を読む。**DeepSeek V4.1-Flash** が公表するキャッシュミスの価格は、ヒットの価格ではない（2026-12 確認）。
- **DeepSeek V4.1-Flash** — 向いている：呼び出しの間でキャッシュされるプレフィックスが安定するよう、プロンプトを設計できるとき。注意点：ヒット率を測るまでは、キャッシュミスの列で予算を組む（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **GPT-6 Luna** — 向いている：大量処理のプレフィックスが同一で、プロバイダーがキャッシュを文書化しているとき。注意点：モデルページにない割引を作らない（[モデル](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **Helicone** — 向いている：キャッシュが費用を節約していると信じる前に、ヒット率が必要なとき。注意点：ダッシュボードはプロバイダーのキャッシュではない（[リポジトリ](https://github.com/Helicone/helicone)）。
- **LangGraph** — 向いている：プレフィックスが、モデルが書き換える文字列ではなく、自分の制御する状態であるとき。注意点：プレフィックスに時刻を入れるとキャッシュが無効になる（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**プロンプトとトレースを、自分で選んだ地域に保存したい**
→ その地域で **Langfuse** か **Arize Phoenix** をセルフホストする。ベンダーの既定地域は、データ所在の保証ではない（2026-12 確認）。
- **Langfuse** — 向いている：トレースのストアを自分で動かせるとき。注意点：クラウド登録は、移すまでベンダーの地域を使う（[リポジトリ](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 向いている：OpenTelemetry のスパンを、自分で置くディスクへ落としたいとき。注意点：Elastic-2.0 は Apache-2.0 ではない（[リポジトリ](https://github.com/Arize-ai/phoenix)）。
- **OpenTelemetry** — 向いている：複数のバックエンドが同じスパンを読める必要があるとき。注意点：このスキーマは地域を選ばない（[リポジトリ](https://github.com/open-telemetry/semantic-conventions-genai)）。
- **LangSmith** — 向いている：すでに LangSmith を支払っていて、エンタープライズのセルフホスト追加が使えるとき。注意点：クラウドのトレースは、セルフホストのデータプレーンではない（[ドキュメント](https://docs.langchain.com/langsmith/self-hosted)）。

---

### 📊 評価 & モニタリング

エージェント全体のワークフローを測り、評価器の限界を記録する。

**出力品質を評価したい**
→ **DeepEval** か **Agenta** をルーブリックと一緒に使い、判定モデルを決定的な検査と組にする（2026-12 確認）。
- **DeepEval** — 向いている：リポジトリで pytest 風の検査が欲しいとき。注意点：判定スコアは、それだけでは合格テストではない（[リポジトリ](https://github.com/confident-ai/deepeval)）。
- **Agenta** — 向いている：チームがエージェントを作り、共有し、各実行のトレースとコスト記録を残すオープンソースのワークスペースが欲しいとき。注意点：ホスト型のボタンは、自分で動かすリポジトリとは別の配備である（[リポジトリ](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 向いている：チームがすでにそこで LangGraph をデバッグしているとき。注意点：実験の公平さは、凍結したデータセットまでである（[製品](https://www.langchain.com/langsmith)）。
- **Braintrust** — 向いている：実験とプロンプトのプレイグラウンドを記録の仕組みにしたいとき。注意点：制御プレーンは商用サービスである（[サイト](https://www.braintrust.dev/)）。

**エージェントの失敗原因を調べたい**
→ 軌跡を **Langfuse** か **Arize Phoenix** に残し、プロンプトを変える前に再現する（2026-12 確認）。
- **Langfuse** — 向いている：ツール、エラー、トークンのトレースを自分でホストできるとき。注意点：欠けたスパンは、欠けた事実である（[リポジトリ](https://github.com/langfuse/langfuse)）。
- **Arize Phoenix** — 向いている：OpenTelemetry のトレースを、自分で動かすストアに置きたいとき。注意点：ライセンスは Elastic-2.0 である（[リポジトリ](https://github.com/Arize-ai/phoenix)）。
- **LangSmith** — 向いている：失敗が LangGraph の実行で、チームがすでに席を持っているとき。注意点：再生は修正ではない（[製品](https://www.langchain.com/langsmith)）。
- **LangGraph** — 向いている：悪いステップの時点の状態が必要なとき。注意点：チェックポイントしていなければ、それはもうない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。

**本番エージェントを監視したい**
→ **OpenTelemetry** のスパンを **Langfuse**、**Arize Phoenix**、**Helicone** へ出し、遅延だけでなく結果に対して警報を出す（2026-12 確認）。
- **OpenTelemetry** — 向いている：監視がベンダー変更の後も残る必要があるとき。注意点：規約は人を呼び出さない（[リポジトリ](https://github.com/open-telemetry/semantic-conventions-genai)）。
- **Langfuse** — 向いている：本番のトレースとスコアを自分でホストできるべきとき。注意点：保存する前に伏せる（[リポジトリ](https://github.com/langfuse/langfuse)）。
- **Helicone** — 向いている：最初の問いが、経路ごとの費用と遅延であるとき。注意点：プロキシのログは、それを迂回した呼び出しを落とす（[リポジトリ](https://github.com/Helicone/helicone)）。
- **Arize Phoenix** — 向いている：オンコールの画面が、自分で保存するトレースであるとき。注意点：トークンの図は、タスク成功の図ではない（[リポジトリ](https://github.com/Arize-ai/phoenix)）。

**モデルやプロンプトを比較したい**
→ データセット、ツール、予算を凍結する。**Braintrust**、**Agenta**、**LangSmith** を使い、モデルの正確なスナップショットを記録する（2026-12 確認）。
- **Braintrust** — 向いている：比較が、保存されたデータセットを持つ実験であるべきとき。注意点：実行の途中で採点器を変えると、表は無効になる（[サイト](https://www.braintrust.dev/)）。
- **Agenta** — 向いている：チームが一つのオープンソースのワークスペースでエージェントを作り共有し、実行トレースを残すべきとき。注意点：ワークスペースのデモは、凍結した比較データセットではない（[リポジトリ](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 向いている：プロンプトがすでに LangGraph のトレースの横にあるとき。注意点：ツールを一定に保たないと、比べているのはスタックになる（[製品](https://www.langchain.com/langsmith)）。
- **DeepEval** — 向いている：比較がスライドではなくプルリクエストであるとき。注意点：確率的な実行は繰り返す。一つのシードは物語にすぎない（[リポジトリ](https://github.com/confident-ai/deepeval)）。

**自分のタスクでモデルを評価したい**
→ 実例のホールドアウト集合を作る。公開リーダーボードの順位は、自分の合格率ではない（2026-12 確認）。
- **DeepEval** — 向いている：ベンチマークをユニットテストの横で動かしたいとき。注意点：ホールドアウト集合でプロンプトを調整しない（[リポジトリ](https://github.com/confident-ai/deepeval)）。
- **Agenta** — 向いている：作者以外も、エージェントとトレース付きの実行を見る必要があるとき。注意点：小さなワークスペースのデモは、ホールドアウト集合の代わりにならない（[リポジトリ](https://github.com/agenta-ai/agenta)）。
- **LangSmith** — 向いている：事例が、再利用を許可された本番トレースであるとき。注意点：人が期待結果を足すまで、トレースはラベルではない（[製品](https://www.langchain.com/langsmith)）。
- **Braintrust** — 向いている：データセットとスコアを、残す記録にしたいとき。注意点：ベンダーのリーダーボードは別のデータセットである（[サイト](https://www.braintrust.dev/)）。

**MCP サーバーの安全性を評価したい**
→ **Snyk Agent Scan** で検査し、権限、資格情報、ネットワーク範囲は自分でレビューする。クリーンな検査は保証ではない（2026-12 確認）。
- **Snyk Agent Scan** — 向いている：対象が、検査を許可されたエージェント、MCP サーバー、スキルであるとき。注意点：出力スキーマは実験的である（[リポジトリ](https://github.com/snyk/agent-scan)）。
- **Garak** — 向いている：自分が所有するモデル端点へプローブを向けたいとき。注意点：プローブは本番監視ではない（[リポジトリ](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 向いている：レビューが、繰り返せる Python のリスクテストであるとき。注意点：microsoft/PyRIT のリポジトリを使う（[リポジトリ](https://github.com/microsoft/PyRIT)）。
- **OpenTelemetry** — 向いている：MCP サーバーがどのツールを呼んだかのトレースも必要なとき。注意点：スパンは、ツールが安全だったことを証明しない（[リポジトリ](https://github.com/open-telemetry/semantic-conventions-genai)）。

**公開前にプロンプトインジェクションのテストをしたい**
→ ステージングのエージェントに **Garak** か **PyRIT** を走らせ、**Shieldstral 1.0** はテスト全体ではなくラベルとして扱う（2026-12 確認）。
- **Garak** — 向いている：テストを許可されたモデルにプローブを向けられるとき。注意点：プローブ集は、権限が大きすぎるツールの修正にはならない（[リポジトリ](https://github.com/NVIDIA/garak)）。
- **PyRIT** — 向いている：セキュリティエンジニアが事例をスクリプトにするとき。注意点：テストの許可がないシステムに事例を走らせない（[リポジトリ](https://github.com/microsoft/PyRIT)）。
- **Shieldstral 1.0** — 向いている：入力と出力に最初のポリシーラベルが欲しいとき。注意点：公開プレビューの分類器は侵入テストではない（[モデル](https://docs.mistral.ai/models/shieldstral-1-0)）。
- **Snyk Agent Scan** — 向いている：公開する成果物がスキルか MCP サーバーであるとき。注意点：実験的な出力でも人が見る必要がある（[リポジトリ](https://github.com/snyk/agent-scan)）。

**エージェントの支出が急増したら警報が欲しい**
→ すべての呼び出しを見るゲートウェイかログから警報を出す。**Bifrost**、**Helicone**、**Amazon Bedrock Gateway**（2026-12 確認）。
- **Bifrost** — 向いている：急増を、自分で動かすゲートウェイで止めたいとき。注意点：ゲートウェイを通らない呼び出しは、警報に出ない（[リポジトリ](https://github.com/maximhq/bifrost)）。
- **Helicone** — 向いている：費用のダッシュボードと、見えているトラフィックへの閾値が欲しいとき。注意点：リクエストを通さない鍵は見えない（[リポジトリ](https://github.com/Helicone/helicone)）。
- **Amazon Bedrock Gateway** — 向いている：予算が AWS 内のユーザーまたはグループ単位で、アカウントが 2026 年 12 月 1 日の発表が述べたゲート付きプレビューにあるとき。注意点：その発表はこの制御をゲート付きプレビューに置いたので、公開の Bedrock アカウントが自動的に持つわけではない（[ニュース](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)）。
- **Langfuse** — 向いている：警報を、すでにトレースしているスコアかトークン合計で出したいとき。注意点：閾値は自分で定義する。トレースストアは推測しない（[リポジトリ](https://github.com/langfuse/langfuse)）。

---

### 🌍 エコシステム選択

一つのプロバイダーに留まるのは、その管理、地域、評価ツールを実際に運用するときだけにする。

**OpenAIエコシステムで構築したい**
→ 均衡した作業は **OpenAI Agents SDK** と **GPT-6.2 Sol**、量は **GPT-6 Luna**、最も難しい課題は **GPT-6.3 Astra**（2026-12 確認）。
- **OpenAI Agents SDK** — 向いている：ハンドオフとガードレールを OpenAI の Python または TypeScript SDK にするとき。注意点：安定版と v1 alpha は既定を共有しない（[リポジトリ](https://github.com/openai/openai-agents-python)）。
- **GPT-6.2 Sol** — 向いている：既定モデルを OpenAI の現行の均衡ティアにするとき。注意点：2026 年 9 月 29 日のティアである GPT-6.1 Sol はまだ販売されており、この既定ではない。比較の標語ではなく、現行の価格表で見積もる（[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6.3 Astra** — 向いている：最も難しい課題に、OpenAI の現行旗艦 gpt-6.3-astra を使うとき。注意点：GPT-6.2 Astra は同じ標準価格 $8/$40 でまだ販売され、入力はテキストと画像だけである。GPT-6.3 Astra では動画は video_read ツールであり、ネイティブ入力ではない。Pro と Ultrafast は非対応である（[6.3 モデル](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[ガイド](https://developers.openai.com/api/docs/guides/latest-model)）。
- **GPT-6 Luna** — 向いている：ターンの多くを、より安いティアにできるとき。注意点：失敗して再試行する安いターンは安くない（[モデル](https://developers.openai.com/api/docs/models/gpt-6-luna)）。
- **E2B** — 向いている：ツールのコードを API ホストではなくサンドボックスで動かすとき。注意点：時間と外向き通信は別の請求である（[リポジトリ](https://github.com/e2b-dev/E2B)）。

**Anthropic Claudeエコシステムで構築したい**
→ **Claude Code** か Claude API を使い、モデルは **Claude Sonnet 5.6**、**Claude Opus 5.6**、**Claude Fable 5.2**、トレースは **Langfuse**（2026-12 確認）。
- **Claude Code** — 向いている：仕事がリポジトリで、開発者がターミナルか IDE にいるとき。注意点：それ自体は権限の境界ではない（[ドキュメント](https://code.claude.com/docs/en/overview)）。
- **Claude Sonnet 5.6** — 向いている：ほとんどのターンを現行の Sonnet 級にするとき。注意点：Sonnet 5.6 は Sonnet 5.5 と同じトークン単価である（[モデル](https://www.anthropic.com/claude/sonnet)）。
- **Claude Opus 5.6** — 向いている：より難しいターンに、現行の Opus 級が必要なとき。注意点：Opus 5.6 は Opus 5.5 と同じ価格で利用できる（[モデル](https://www.anthropic.com/claude/opus)）。
- **Claude Fable 5.2** — 向いている：階段の最上段を、一般提供の Fable モデル `claude-fable-5-2` にするとき。注意点：Mythos 5.2 は同じ能力だが、検証プログラムのアクセスが必要である。思考はオンのままで、強制ツール選択は HTTP 400 を返す（[モデル](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)）。
- **Langfuse** — 向いている：Claude のトレースを、自分で動かすストレージへ出せるべきとき。注意点：Anthropic 自身のコンソールは、このデータベースではない（[リポジトリ](https://github.com/langfuse/langfuse)）。

**Google Geminiエコシステムで構築したい**
→ **Google Agent Development Kit** を使い、日常のエージェント作業は **Gemini Helium**（`gemini-helium`）、より難しい推論は **Gemini 4 Neon** か **Gemini 4 Carbon**。Neon と Carbon の有料枠を確認する。Hydrogen は引き続き使え、Antigravity のマネージドエージェント既定にも含まれる（2026-12 確認）。
- **Google Agent Development Kit** — 向いている：エージェントのコードを Python の ADK にするとき。注意点：2.x と 1.x の保守ラインは異なる（[リポジトリ](https://github.com/google/adk-python)）。
- **Gemini Helium** — 向いている：既定を、速い日常のコーディングとエージェントのモデル `gemini-helium` にするとき。入力は 100 万トークンあたり $1.50、出力は $7.50。注意点：Gemini 4 Hydrogen は同じ価格でまだ使え、Antigravity のマネージドエージェント既定のままである。モデル選択ガイドのアップグレード経路は Hydrogen から Helium である。Gemini 3.8 Flash はまだ安定端点で、導入価格は 2026-12-31 まで続く（[ガイド](https://aistudio.google.com/docs/choosing-a-model)）。
- **Gemini 4 Neon** — 向いている：より難しい呼び出しに、Gemini 3.1 Pro Preview からの現行の上位モデルが必要なとき。注意点：Carbon は最も難しい問題の代替で、どちらも有料枠のモデルである（[ガイド](https://aistudio.google.com/docs/choosing-a-model)）。
- **Gemini Notebook** — 向いている：固定したファイル群の調査ノートをノートに置きたいとき。注意点：ノートは本番エージェントのランタイムではない（[製品](https://notebooklm.google.com/)）。

**中国市場向けに構築したい**
→ 利用者が実際に届く端点で **Qwen4-Max**、**DeepSeek V4**、**ERNIE 5.1**、**Kimi K3.1 Pro**、**Coze Studio** を比べる（2026-12 確認）。
- **Qwen4-Max** — 向いている：製品を Alibaba の現行で性能が最も高い Qwen モデル `qwen4-max` に載せるとき。注意点：モデル名はデータ地域を選ばない。Qwen3.8 の重みもまだ入手できる（[ドキュメント](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/)）。
- **DeepSeek V4** — 向いている：現行の DeepSeek API を呼び、中国語のツール使用を試すとき。注意点：チェックポイントの id を確認する（[価格](https://api-docs.deepseek.com/quick_start/pricing/)）。
- **Coze Studio** — 向いている：ビルダーを、チームが自分で動かせる Apache-2.0 のリポジトリにするとき。注意点：Coze.cn（2026-12-11 に TRAE 轻量版 / `lite.trae.cn` へ改称）は別の中国本土向け製品である（[リポジトリ](https://github.com/coze-dev/coze-studio)）。
- **Dify** — 向いている：その市場の運用者が、このビジュアルビルダーをすでに知っているとき。注意点：ライセンスを単なる MIT として扱わない（[リポジトリ](https://github.com/langgenius/dify)）。
- **QwenPaw** — 向いている：Qwen ファミリーのセルフホスト個人アシスタントが欲しく、中国のメッセージチャネルも含むとき。注意点：Apache-2.0 が覆うのはリポジトリである。接続するモデルは自分のライセンスを持つ（[リポジトリ](https://github.com/agentscope-ai/QwenPaw)）。

**TypeScript中心のスタックが必要**
→ **Mastra** か **Vercel AI SDK** の上に作り、ベクトルは JavaScript クライアントのあるストアに置き、トレースは JavaScript SDK を使う（2026-12 確認）。
- **Mastra** — 向いている：エージェント、ワークフロー、メモリを TypeScript にするとき。注意点：コアは Apache-2.0 で、エンタープライズのディレクトリは異なる（[リポジトリ](https://github.com/mastra-ai/mastra)）。
- **Vercel AI SDK** — 向いている：アプリがモデル呼び出し、ツールループ、UI のストリーミングを必要とするとき。注意点：この SDK はプライベートな地域を代わりに選ばない（[リポジトリ](https://github.com/vercel/ai)）。
- **LangGraph** — 向いている：Python スタックと同じグラフモデルを JavaScript から使いたいとき。注意点：JS のリリースに、Python で見た機能があるか確認する（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Qdrant** — 向いている：ベクトルストアに、Node のサービスが呼べるクライアントが必要なとき。注意点：クライアントはサーバーのライセンスを固定しない（[リポジトリ](https://github.com/qdrant/qdrant)）。

**許容的ライセンスの重みでセルフホストしたい**
→ **Qwen3.8-27B**、**Qwen4-35B-A3B**、**Gemma 4** を **Ollama** か **llama.cpp** で配り、各ライセンスを読んでから **LangGraph** と **Qdrant** を足す（2026-12 確認）。
- **Qwen3.8-27B** — 向いている：重みを Apache-2.0 の 27B にするとき。注意点：他の Qwen の名前は、このライセンスではない（[重み](https://huggingface.co/Qwen/Qwen3.8-27B)）。
- **Qwen4-35B-A3B** — 向いている：自分で制御する機材で、2026 年 12 月の Apache-2.0 Qwen 混合エキスパート重みを動かしたいとき。注意点：約 3B の活性化はメモリの請求書ではない。モデルカードは 35B に加えて 20B の n-gram 埋め込みと 2B の MTP も保存する（[重み](https://huggingface.co/Qwen/Qwen4-35B-A3B)）。
- **Gemma 4** — 向いている：Google の Apache-2.0 マルチモーダルファミリーが欲しいとき。注意点：GPU に合わせてサイズを選ぶ（[重み](https://huggingface.co/google/gemma-4-31B-it)）。
- **LangGraph** — 向いている：オーケストレーションを、自分で動かす MIT のライブラリにするとき。注意点：ホスト型のチェックポインタは任意であり、ローカルではない（[リポジトリ](https://github.com/langchain-ai/langgraph)）。
- **Qdrant** — 向いている：索引のバイナリを自分で運用するとき。注意点：クラウドサービスは別の提供である（[リポジトリ](https://github.com/qdrant/qdrant)）。

**Python 中心のスタックが必要**
→ エージェントは **Pydantic AI** か **LangGraph**、MIT のハーネスが欲しいときは **Deep Agents**、テストは **DeepEval**（2026-12 確認）。
- **Pydantic AI** — 向いている：ツールと最終オブジェクトを型付きの Python にするとき。注意点：少なくとも v2.80.0 へ上げる（[リリース](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)）。
- **LangGraph** — 向いている：制御フローがチェックポイント付きのグラフであるとき。注意点：1.3.0 は Python 3.10 を外す（[リリース](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)）。
- **Deep Agents** — 向いている：LangGraph の上にサブエージェント、ファイル、スキルが欲しいとき。注意点：モデルとサンドボックスは自分で選ぶ（[リポジトリ](https://github.com/langchain-ai/deepagents)）。
- **DeepEval** — 向いている：同じリポジトリに pytest の評価を置きたいとき。注意点：指標はホールドアウト集合の代わりにならない（[リポジトリ](https://github.com/confident-ai/deepeval)）。
- **Google Agent Development Kit** — 向いている：Python スタックを Gemini のツール向けにするとき。注意点：2.x のコードと 1.x の前提を混ぜない（[リポジトリ](https://github.com/google/adk-python)）。

---

## 📋 スタックレシピ — ツール構成例

*以下は 23 通りの構成例です。統合、ライセンス、データフロー、実行品質は実際の環境で確認してください。*

| # | レシピ名 | スタック | 最適対象 |
|---|------------|-------|----------|
| 1 | **軽量コーディング Agent** | Claude Code + E2B + Langfuse | 隔離サンドボックスとトレース確認を備えた集中コーディング |
| 2 | **ローカルモデル SWE エージェント** | OpenHands + Ollama + Qwen4-35B-A3B + Qdrant | コードとプロンプトをローカルハードウェアに留めるリポジトリ作業 |
| 3 | **エンタープライズ RAG** | LlamaIndex + Qdrant + Qwen3-Embedding-8B + Langfuse + Claude Sonnet 5.5 | 検索と回答を別々に評価する社内文書検索 |
| 4 | **音声アシスタントパイプライン** | LiveKit Agents + Deepgram Flux + Claude Sonnet 5.5 + ElevenLabs Eleven v4 | STT → LLM → TTS を各段で制御する独自音声エージェント |
| 5 | **ブラウザ自動化** | Browser Use + Stagehand + Claude Sonnet 5.5 + Langfuse | 明示的な再試行・検証・トレースを伴うブラウザ操作 |
| 6 | **ローカルプライバシースタック** | Ollama + Qwen4-35B-A3B + Open WebUI + Qdrant + n8n | 外部接続とテレメトリを無効化したオフライン対応アシスタント |
| 7 | **TypeScript エージェント** | Mastra + Vercel AI SDK + Gemini Helium + Qdrant + Langfuse | Gemini Helium 上の TypeScript 優先エージェント。現行の日常枠で、価格は Hydrogen と同じ $1.50/$7.50 |
| 8 | **中国市場スタック** | Qwen4-Max API + RAGFlow + Milvus 3.0 + Langfuse | 中国リージョンの接続先で国内モデルと検索基盤を構成 |
| 9 | **セルフホスト個人アシスタント** | Hermes Agent + vLLM + Qwen4-35B-A3B + Mem0 | 永続メモリとローカル推論を備えた私有の常時稼働アシスタント |
| 10 | **文書重視 RAG** | Docling + MinerU + LlamaIndex + Qdrant + Claude Haiku 5.5 | スキャン PDF・表・複雑なレイアウトなど単純な分割が破綻する文書 |
| 11 | **Text-to-SQL 分析** | Wren AI + PostgreSQL + Claude Sonnet 5.5 + Langfuse | リレーショナル DWH に対する統制された自然言語分析 |
| 12 | **カスタマーサポート Agent** | Chatwoot + Dify + Qdrant + Claude Haiku 5.5 | 人への引き継ぎ経路を持つ問い合わせトリアージと返信 |
| 13 | **SRE / インシデント Agent** | HolmesGPT + Prometheus + Kubernetes + Claude Sonnet 5.5 | 本番テレメトリを読み修復案を提示するインシデント対応 |
| 14 | **Web 検索付きリサーチ Agent** | Exa + Tavily + Firecrawl + LangGraph + Claude Sonnet 5.5 | 検索・クロール・引用履歴を組み合わせたマルチソース調査 |
| 15 | **ファインチューニング / RL パイプライン** | Unsloth + TRL + verl + Weights & Biases | 実験追跡を伴うドメイン適応と選好/RL 学習 |
| 16 | **コスト管理付き LLM ゲートウェイ** | LiteLLM + Langfuse + PostgreSQL | キー別予算と支出配分を備えたマルチプロバイダー経路 |
| 17 | **ワークフロー自動化** | n8n + Dify + Qdrant + Claude Haiku 5.5 | 決定的な処理と小型モデル呼び出しを混在させる業務フロー |
| 18 | **日本市場スタック** | PLaMo 3.0 Fin + Sarashina3.2 + LINE Messaging API + Dify | LINE 経由で提供する日本語・金融業務ワークフロー |
| 19 | **オンデバイス / モバイル** | MLX + llama.cpp + Gemma 4 E4B + ExecuTorch | ネットワーク呼び出しが許されない端末・ノート PC 上のローカル推論 |
| 20 | **リアルタイム音声 Agent** | OpenAI Realtime API + LiveKit Agents + Twilio | 割り込み処理に対応する低遅延の音声間 Agent |
| 21 | **MCP + A2A マルチ Agent** | Microsoft Agent Framework + MCP + A2A + GPT-6.2 Sol | A2A で相互運用しツールを共有するフレームワーク横断 Agent |
| 22 | **評価優先 Agent** | Langfuse + DeepEval + Promptfoo + LangGraph | トレース・データセット・回帰スイートをリリース条件にするチーム |
| 23 | **低コスト API スタック** | DeepSeek V4.1-Flash + GPT-6 Luna + OpenRouter + LiteLLM | プロバイダー冗長化と最小トークン費用を両立する高負荷 Agent |

---

## ⚠️ アンチピック — 使ってはいけないケース

*実際のワークロードで検討する設計上の取捨選択です。普遍的なベンチマーク結果を示すものではありません。*

| ❌ 使わないもの | ❌ 用途 | ✅ 代わりに使う | 理由 |
|----------------|---------|----------------|------|
| LangChain v0.x の例 | 新規の本番エージェント | 現行 LangChain / **LangGraph** のドキュメント | 古い API と依存関係には移行と回帰確認が必要 |
| AutoGPT の旧デモ | 無人の本番処理 | 権限境界と復旧手順を持つ保守中のランタイム | デモは実業務の信頼性を証明しない |
| 慣習で選ぶ GPT-3.5-Turbo | 新しい推論処理 | 自前の評価で検証した現行サポートモデル | 世代だけでなく実測品質、遅延、総費用を比較する |
| Pinecone Starter | データベースのセルフホスト要件 | **Qdrant** または **pgvector** | Starter は現在も無料のホスト型プランであり、セルフホスト製品ではない（[料金](https://www.pinecone.io/pricing/)） |
| 未検証の LLM 出力 | 金融取引の直接実行 | **決定的な検証と実行上限** | 生成された数値と操作には独立した確認が必要 |
| ChatGPT の契約だけ | API 認証や API 課金 | **OpenAI API** のプロジェクトと課金設定 | ChatGPT と API は別の製品窓口 |
| 容量計画のない無料共有推論 | 継続的な本番負荷 | 予約容量または実測したセルフホスト環境 | クォータ、同時実行、コールドスタートは提供元と負荷に依存する |
| 専門家の確認がない自律エージェント | 医療・法律の判断 | モデルと**資格のある担当者による確認** | 流暢な出力は正確性や適切性の証明ではない |
| 未審査のリモート MCP エンドポイント | 機密文書 | 審査済みのローカル処理または契約で承認された処理経路 | 実際のデータフロー、保持期間、権限を確認する。MCP という名称は保証にならない |
| 常にマルチエージェント構成 | 単純な単発タスク | **モデルやツールの直接呼び出し** | 追加の計画や引き継ぎが費用と遅延を増やす場合がある |
| 非公式 Midjourney ラッパー | サポート対象 API への依存 | ベンダーが文書化した画像 API | 公式の Web・Discord コマンド資料は第三者 API のサポートを示さない（[資料](https://docs.midjourney.com/)） |
| 未評価の汎用視覚プロンプト | 高精度の文書 OCR | 文書 OCR パイプラインと代表的な評価セット | 誤り率と費用は言語、レイアウト、スキャン品質に依存する |
| 廃止済みの動画エンドポイント（例：Sora API） | 新しい動画アプリ | 現在利用できるベンダーの動画 API | Sora の Web・アプリ体験は 2026-04-26 に終了し、Sora API は 2026-09-24 に停止した（[OpenAI の案内](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation)） |
| 検索評価のないベクトル検索 | 高精度 RAG | 自前のコーパスでハイブリッド検索と再ランクを評価 | 改善幅はデータセットに依存し、普遍的な再現率はない |
| 料金だけで選ぶ高速モデル | 複雑で影響の大きい推論 | タスク別評価と人の確認で高性能モデルを比較 | 製品のティア名は信頼性を保証しない |
| 未公開のモデル名 | 本番依存関係の計画 | **自分が重みや API にアクセスできる**モデル | 公式モデルカードと実際の利用権限を確認する |
| 一つのランキングの点数 | コーディングエージェント選定 | 複数のベンチマークと**自前のリポジトリ評価** | ハーネス、課題分布、テスト品質は異なる。[OpenRouter 2026 年次報告](https://openrouter.ai/state-of-ai/2026)（2026-11-30 時点）でもベンチマーク順位と実トークン比率の乖離が顕著 |
| 未修正のブラウザ内蔵エージェントハーネス（例：pydantic-ai-harness <= 0.79.0） | 信頼できないページや攻撃者制御ページの閲覧 | **pydantic-ai-harness `0.80.0+`** とネットワーク層エグレス隔離 | 高深刻度 [CVE-2026-148141](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-7rc6-jpf2-2wcw) ではリダイレクト・Worker・Speculation Rules 経由で `PlaywrightBrowser`/`CDPBrowser` のエグレス制限を迂回しローカル／内部網へ到達可能であり、ネットワーク層隔離が引き続き必須 |
| SSD KV キャッシュの見出し削減率（例：MFlashKV の「99.4% 安価」） | 推論総コストの見積りや一般的なローカル運用 | **対象ハードウェアと推論スタックでのエンドツーエンド実測** | 99.4% は GB 当たり NVMe SSD と HBM の媒体単価比較であり、重み・演算・ホットキャッシュには依然 HBM が必要で、企業向け NIC/SSD との強い結合を伴う（[MFlashKV](https://github.com/MiniMax-AI/MFlashKV)） |
| OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` | 2026-12-11 以降の新規 API 構築 | `gpt-5` は `gpt-6.2-sol`；`gpt-5-mini` は `gpt-6.1-terra`；`gpt-5-nano` は `gpt-6-luna`；`gpt-5-pro` は `reasoning.mode: pro` の `gpt-6.2-sol` | これらの ID は 2026-12-11 に停止し、Past deprecations に載っており、Upcoming の Deprecated ではない。代替は gpt-6.2-sol、gpt-6.1-terra、gpt-6-luna、および reasoning.mode pro の gpt-6.2-sol のままである（[非推奨表](https://developers.openai.com/api/docs/deprecations)） |
| `o3` / `o3-pro` / `o4-mini` | 停止日以降の推論呼び出し | `o3` は `gpt-6.2-sol`；`o3-pro` は `reasoning.mode: pro` の `gpt-6.2-sol`；`o4-mini` は `gpt-5.6-terra` | `o4-mini` は 2026-10-23 に停止し、記載の代替は gpt-5.6-terra である。`o3` と `o3-pro` は 2026-12-11 に停止し、Past deprecations にあり、Deprecated とはもう記載されていない（[非推奨表](https://developers.openai.com/api/docs/deprecations)） |
| `claude-sonnet-4-5` / `claude-sonnet-4-5-20250929` | 新しい Claude 統合 | **Claude Sonnet 5.6**（`claude-sonnet-5-6`） | このモデルは 2026-11-30 に Anthropic 運用基盤で退役し、そこではリクエストが失敗する。Amazon Bedrock（`bedrock-runtime`）では非推奨モデルとして残る（[非推奨](https://platform.claude.com/docs/en/about-claude/model-deprecations)） |
| Claude Cowork Dispatch | リモートまたは定期実行の Cowork タスク | **Claude Cowork**（Web・デスクトップ・モバイルからのクラウド実行） | 2026-12-11 に全ユーザー向けに終了；ローカル定期タスクは実行されず Dispatch のチャット・メモリは自動移行されないが、デスクトップ保存設定は最低 30 日間維持（[変更履歴](https://claude.com/changelog/dispatch-is-now-retired)） |
| `gemini-4-argon` | 新しい Gemini API 構築 | **Gemini 4 Carbon**（`gemini-4-carbon`）または **Gemini 4 Neon** | Argon は非推奨。2026-12-15 から AI Studio で選択できなくなり、API リクエストは Carbon の料金で Carbon にルーティングされる（[非推奨](https://aistudio.google.com/docs/deprecations)） |
| GitHub Copilot の Gemini 3.8 Flash | 2026-12-14 以降の Copilot Chat・編集・エージェントモード | **Gemini 4 Hydrogen** | GitHub は 2026-12-14 に大半の Copilot 体験で Gemini 3.8 Flash を非推奨にし、Hydrogen を勧めている（[変更履歴](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)） |
| Sora API | 新しい動画生成機能 | **Kling 4.5 Preview**（購読者向けプレビュー；完全版 4.5 は未公開）、Gemini API 上の **Gemini Omni 1.2 Flash**、または Gemini Enterprise Agent Platform 上に限る **Veo 3.1** などのサポート中の動画 API | Sora の Web・アプリ体験は 2026-04-26 に終了し、Sora API は 2026-09-24 に停止した（[OpenAI の案内](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation)） |
| 「Llama 5」チェックポイント | 本番計画 | **Llama 4** または **Muse Spark** | Meta の `meta-llama` 組織に Llama 5 の重みは存在しない。最新の Llama アップロードは Llama 4 で、Meta の 2026 年ラインは Muse Spark（[Llama 4 モデルカード](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct)） |
| 存在を前提にした `gemini-3.5-pro` エンドポイント | 新しい Google 構築 | **Gemini 3.1 Pro** または **Gemini 4 Carbon** | 公開 Gemini モデル目録に `gemini-3.5-pro` エンドポイントはない。発表済みモデルは Google が出荷するまでエンドポイントではないため、接続前にモデル ID を確認する（[モデル目録](https://ai.google.dev/gemini-api/docs/models)） |
| 新規のテキスト to SQL サービスに Vanna | 本番分析 | **Wren AI** または **asksql** | Vanna は 2026-03-29 にアーカイブされた。2026-12-18 時点の未解決 issue は 226 件。コミュニティの後継は asksql（[asksql](https://pypi.org/project/asksql/)） |
| n8n コミュニティ版 | 有料のホスト型自動化サービス | **Temporal** | n8n の Sustainable Use License は、使用と改変を自身の内部業務、または非商用・個人利用に限り、ソフトウェアの配布や他者への提供は無償かつ非商用目的の場合だけ許す（[LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)） |
| Dify ソースをマルチテナント SaaS に利用 | ホワイトラベルのエージェント基盤 | Dify の商用ライセンスまたは緩いライセンスのランタイム | Dify の改変 Apache 2.0 ライセンスは書面の許可なくマルチテナント環境を運用することを禁じ、コンソールのロゴ削除も禁じる（[LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE)） |
| Terraform（BUSL） | 競合するマネージド IaC 製品の構築 | **OpenTofu**（MPL-2.0） | IBM の Business Source License は Terraform 1.6.0 以降について、IBM の有償版と競合する形で第三者へホスト型または組み込みで提供することを除く（[LICENSE](https://github.com/hashicorp/terraform/blob/main/LICENSE)） |
| 既定で Redis 7.4+ / Redis 8 を使う | キャッシュやエージェントメモリを再販サービスに組み込む | **Valkey** または **PostgreSQL** | Redis 8 は RSALv2・SSPLv1・AGPLv3 の三重ライセンスで、AGPLv3 はネットワーク copyleft 義務を追加し、8 以前の条件はマネージド提供を制限する（[ライセンス](https://redis.io/legal/licenses/)） |
| Ollama を認証プロキシなしで `0.0.0.0` にバインド | 共有またはインターネット到達可能な推論エンドポイント | ループバックのみにバインドし、認証付きリバースプロキシを前置 | Ollama は既定で `127.0.0.1:11434` にバインドする。`OLLAMA_HOST` を `0.0.0.0` に変えると API がループバック外に公開される（[FAQ](https://docs.ollama.com/faq)） |
| ruflo < 3.16.3 | MCP ブリッジを公開した既定の Docker Compose 展開 | **ruflo 3.16.3+** とネットワーク分離 | CVE-2026-59726 により既定展開の MCP ブリッジ経由で未認証のリモートコード実行が可能。修正版は 3.16.3（[CVE](https://nvd.nist.gov/vuln/detail/CVE-2026-59726)） |
| Langflow < 1.3.0 | ビジュアルビルダーを信頼できないネットワークに公開 | **Langflow 1.3.0+** を認証の背後に配置 | CVE-2025-3248 により未認証の攻撃者が `/api/v1/validate/code` 経由で任意コードを実行できる。修正版は 1.3.0（[勧告](https://github.com/advisories/GHSA-rvqx-wpfh-mfx7)） |
| Llama 4 をコミュニティライセンスで大規模運用 | 月間アクティブユーザー 7 億超 | **Gemma 4** または **Qwen4-35B-A3B**（Apache-2.0） | Llama 4 コミュニティライセンスは OSI オープンソースではなく、7 億 MAU 超では別途許可が必要（[モデルカード](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct)） |
| Qwen3.8-Max の重みを緩いオープンソースとみなす | 再配布やモデル・アズ・ア・サービス製品 | **Qwen4-35B-A3B**（Apache-2.0）または Qwen 商用ライセンス | Qwen3.8-Max は MAU・売上・MaaS の閾値を持つ Qwen 独自ライセンスで、Qwen4-35B-A3B は Apache-2.0（[Qwen3.8-Max](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B)） |
| Voxtral TTS を商用音声製品に利用 | 生成音声の提供 | **ElevenLabs Eleven v4** または **Cartesia Sonic-3.6** | Voxtral TTS は非推奨とされ、重みは CC BY-NC 4.0 のため商用利用は許諾されていない（[モデルカード](https://docs.mistral.ai/models/voxtral-tts-26-03)） |
| EU でラベルなしの AI エージェントを提供 | 2026-08-02 以降の消費者向け合成コンテンツ | 開示、電子透かし、コンテンツクレデンシャル | AI 法第 50 条の透明性義務は 2026-08-02 から適用され、AI 生成コンテンツとチャットボットの開示を対象とする（[EU ガイドライン](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems)） |
| Google Gemini `Gems` | Gemini アプリでの新規カスタム指示作成 | **Gemini `Skills`**（`/` を入力；`@` は予定であり、現行ではない） | 18 歳以上の個人 Google アカウント：Gems は 2026-11-17 から読み取り専用で、2026-12-17 に削除。18 歳未満の個人アカウントはこの日程に含まれない。Workspace のビジネス、エンタープライズ、非営利：2027 年 3 月。Workspace 教育：2027 年 6 月（[Gemini ヘルプ](https://support.google.com/gemini/answer/18560919)） |
| Baidu 文心インテリジェントエージェント基盤（Wenxin AgentBuilder） | 新規ホスト型エージェント／ワークフロー構築 | セルフホスト基盤または **Baidu 一鏡（百度一镜）** へ移行 | Baidu 開発者コミュニティ告知により **2026-12-31 00:00** にサービス終了予定。期日後はエージェント・プラグイン・ワークフロー・ナレッジベースが利用不可（[Baidu 告知](https://agents.baidu.com/community/list.html?categoryId=3)） |

---

## 🌟 2026 年に注目すべきエージェントプロジェクト

*2026 年の AI エージェント状況を形作ったシグネチャーと出来事。*

- [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/servers) - AI アプリとツール・データを接続する公開プロトコルと参照サーバー。採用だけで全連携の互換性や安全性が保証されるわけではない。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmodelcontextprotocol%2Fservers&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [A2A Protocol](https://github.com/a2aproject/A2A) - エージェントアプリ間の通信を定める公開プロトコル。Linux Foundation のもとで [v1.0.0 を 2026-03-12 に公開](https://github.com/a2aproject/A2A/releases/tag/v1.0.0)。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fa2aproject%2FA2A&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) - リポジトリ読解、コード編集、開発ツール実行を行う Anthropic のコーディングエージェント。評価値はモデルと実行条件に依存。
- [Kiro](https://kiro.dev/) - 要件を設計・タスク・実装へつなぐ、仕様駆動の IDE・CLI 開発ツール。
- [Devin](https://www.cognition.ai/) - リポジトリ作業や長い開発工程を委任するための Cognition のソフトウェアエージェント。
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) - MIT ライセンスの Python/.NET エージェント・ワークフローフレームワーク（[公開 GitHub リポジトリ](https://github.com/microsoft/agent-framework)）。Python [1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)（2026-12-18）は `AgentLoopMiddleware` にトークン・コスト・時間予算とループ制御シグナルを追加（`1.28.0` の任意 A2A ホスティング `agent-framework-foundry-hosting-a2a`・Responses API 検索履歴保持を継承）。.NET は NuGet で 1.29.0、[.NET A2A Agent クライアント](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)（`Microsoft.Agents.AI.A2A`）はリリース候補に到達（ホスティングパッケージはプレビュー継続）。
- [OpenAI Codex CLI](https://github.com/openai/codex) - リポジトリ編集、ツール実行、承認・サンドボックス設定を備える OpenAI の公開ターミナル型コーディングエージェント。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fopenai%2Fcodex&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Browser Use](https://github.com/browser-use/browser-use) - 言語モデルのエージェントを Web の移動・操作につなぐブラウザ自動化ライブラリ。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fbrowser-use%2Fbrowser-use&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Claude Computer Use](https://www.anthropic.com/) - 対応環境でスクリーンショットを読み、マウス・キーボード操作を要求する Claude のツール。タスクの信頼性と権限の評価は必要。
- [Manus AI](https://manus.im/) - 🇨🇳 調査、コーディング、複雑ワークフローを処理できる汎用自律エージェント。Meta の 2025 年 12 月の約 $2B 買収は**[中国 NDRC が 2026-04-27 に禁止](https://www.theguardian.com/world/2026/apr/27/china-blocks-meta-takeover-manus-ai-agent-developer)** — 北京が外資安全審査を用いて AI 分野の買収を阻止した初のケース。**2026年8月11日**、Meta が取引を解消する中、Manus は[独立企業として運営を再開すると発表](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)。
- [OpenHands](https://github.com/OpenHands/OpenHands) - SDK、ランタイム、リポジトリ作業向け UI を備える公開ソフトウェア開発エージェント基盤（MIT；安定版 [v1.59.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0)；12/21 に [micro1 合流合意](https://www.openhands.dev/blog/openhands-joins-micro1)を発表しつつ OSS 開発継続）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2FOpenHands%2FOpenHands&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Dify](https://github.com/langgenius/dify) - 視覚的な編成、検索、モデル統合により LLM アプリとエージェント工程を構築するプラットフォーム。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Flanggenius%2Fdify&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Cline](https://github.com/cline/cline) - エディタ統合、ファイル編集、ターミナルツール、利用者の承認機能を備えるコーディングエージェント（2026-12-16 に Replit が買収；Apache-2.0 は維持しホスト版アカウントは 2027-01-15 に終了）。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fcline%2Fcline&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Mem0](https://github.com/mem0ai/mem0) - エージェントとの対話をまたいでアプリ固有の文脈を保持・検索するメモリ層。 ![GitHub stars](https://img.shields.io/badge/dynamic/json?label=Stars&query=%24.stargazers_count&url=https%3A%2F%2Fapi.github.com%2Frepos%2Fmem0ai%2Fmem0&color=yellow&logo=github&logoColor=white&style=flat&cacheSeconds=300)
- [Sora discontinuation](https://help.openai.com/en/articles/20001152-what-you-need-to-know-about-the-sora-app-discontinuation) - Web・アプリは **2026-04-26** に終了。API は **2026-09-24** に終了予定であり、別の停止日程。
- [Kling VIDEO 3.0](https://kling.ai/) - 快手の動画生成シリーズ。2026 年の公開記録として掲載し、根拠のない Sora 後の市場首位とは断定しない。
- [Cohere / Aleph Alpha planned combination](https://cohere.com/blog/cohere-alephalpha-join-forces) - **2026-04-24 発表**の主権 AI 事業統合計画。Schwarz Group は次回調達向けに 5 億ユーロ（約 6 億ドル）の資金供与を表明しており、統合・調達完了とは異なる。
- [ScienceOne 100 / 磐石100](https://english.cas.cn/newsroom/cas-in-media/202604/t20260429_1158251.shtml) - 🇨🇳 **2026-04-28~29**。中国科学院が専門的な科学 AI システムをローンチ。2,000+ 研究ツール、50+ CAS 研究所。
- [Google / Anthropic investment report](https://aibusiness.com/generative-ai/google-could-invest-another-40-billion-anthropic) - **2026 年 4 月報道**。初期 100 億ドルに加え、業績条件付きで最大 300 億ドル。提案上限と実際の投資済み額を区別。
- [OpenAI Deployment Company (DeployCo)](https://openai.com/index/openai-launches-the-deployment-company/) - **2026-05-11 発表**。OpenAI が過半数を所有する導入支援会社に初期投資 40 億ドル超を予定。Tomoro 買収は交割条件・規制承認を要する契約段階。
- [Anthropic ↔ SpaceX Colossus 1](https://www.siliconrepublic.com/business/anthropic-joins-forces-with-spacex-for-colossus-capacity) - **2026-05-06**。Anthropic が 300+ MW / 22 万 GPU 規模の Colossus 1（Memphis）の全キャパシティを押さえる。SpaceX は xAI 買収後に AI インフラ提供者として再位置づけ、Anthropic は Claude Code の有償プランレートを 2 倍化。
- [DeepSeek external-funding report](https://www.techtimes.com/articles/316717/20260516/chinas-state-ai-fund-backs-deepseek-4-billion-round-efficiency-challenge-nvidia-dependent.htm) - ⚠️ **2026 年 5 月の資金調達報道**。初の外部調達交渉として保存。完了、参加者、評価額は本項で独立確認していない。
- [教皇レオ 14 世 → バチカン AI 委員会](https://www.americamagazine.org/vatican-dispatch/2026/05/16/pope-leo-establishes-new-vatican-commission-on-artificial-intelligence/) - **2026-05-16**。教皇レオ 14 世が rescriptum を公布し、バチカンに部署を跨ぐ AI 委員会を設置（人間の統合的発展部を中心に、信仰部、文化・教育部、コミュニケーション部、ポンティフィシアル生命・科学・社会科学アカデミーが参加）。任期 1 年・更新可。初の AI を主題とする回勅が近々出る見込み。
- [Google I/O 2026 — Gemini / Omni / Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) - **2026-05-19 基調講演**で Omni、Spark を含む Gemini モデル・エージェント製品の更新を紹介。発表時点の公開段階と現在の提供状況は区別。
- [アリババクラウドサミット杭州 — Qwen 3.7-Max + 自社チップ](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) - 🇨🇳 **2026 年 5 月**。アリババが Qwen 3.7-Max と自社設計チップを同時発表し、「中国の AI ファクトリー」を目指す垂直統合戦略を明確化。
- [OpenAI Guaranteed Capacity（コンピュート年間パス）](https://openai.com/business/guaranteed-capacity/) - 🆕 **2026 年**。企業が推論キャパシティを事前予約できる仕組み。AI インフラが「従量課金」から「容量確保契約」へ移る転換点。
- [JADEPUFFER — agentic threat research](https://www.sysdig.com/blog/jadepuffer-evolves-the-agentic-threat-actor-deploys-ransomware-built-to-destroy-ai-models) - **Sysdig の 2026 年 7 月調査**。Langflow 攻撃・DB 恐喝と、7 月 20 日のモデル資材を狙うランサムウェア報告。自律性は観測行動に基づく研究者の評価。
- [Kimi K3 オープンウェイト](https://huggingface.co/moonshotai/Kimi-K3) - **2026-07-27** 重み公開。構成、配備要件、商用条件はモデルカードと Kimi K3 ライセンスを確認。
- [Robinhood Agentic Trading + Robinhood ↔ MCP](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) - **2026-05-27 ベータ発表**。MCP 経由の利用と Agentic 口座内の取引、通知・権限解除機能を提供。実行権限と法的な資産管理権は異なる。
- [Microsoft Scout + MAI-Code-1-Flash + MAI-Thinking-1（Build 2026）](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) - **Build 2026 発表**で Scout と MAI のコード・推論モデルを紹介。製品プレビューやモデル公開を、他社モデルからの全面独立と同一視しない。
- [Meta Business Agent（WhatsApp + Instagram）](https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally/) - **2026-06-03 報道**。WhatsApp・Instagram の顧客対話へ Meta のビジネスエージェントを拡張。発表された提供範囲や導入数と独立測定された利用実績は区別。
- [WWDC 2026 — Apple Intelligence / Siri AI](https://www.apple.com/newsroom/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/) - **2026-06-08 プレビュー**。画面文脈、アプリ間操作、新しい体験を備える Apple Intelligence と Siri AI を紹介。今後のソフトウェア発表であり、全地域同時正式提供ではない。
- [Google Antigravity 2.0 + Microsoft RAMPART + xAI Grok Build](https://antigravity.google/blog/introducing-google-antigravity-2-0) - **2026-05-14~22**。1 週間で 3 つのエージェントスタックの構造変化：Google が I/O 2026 でスタンドアロンのマルチエージェントデスクトップ + SDK を、Microsoft がエージェント AI 安全性テスト（RAMPART + Clarity）をオープンソース化し、xAI が `grok-code-fast-1` 上の **Grok Build** で CLI エージェント競争に参入。Google / Microsoft / xAI が同じ 8 日間にエージェントプラットフォームを出してきた。

---

## 📅 2026 AI タイムライン

*2026 年の AI 業界の重要マイルストーンと出来事。*

| 日付 | 出来事 | カテゴリ |
|------|--------|-------|
| **2026-01-06** | [Lenovo + Motorola Qira](https://news.lenovo.com/pressroom/press-releases/lenovo-unveils-lenovo-and-motorola-qira/) を CES 2026 で発表 — クロスデバイスの「パーソナル・アンビエント・インテリジェンス」、Q1 から Lenovo、その後 Motorola スマホへ拡大 | 業界 |
| **2026-01** | AMD Ryzen AI 400 シリーズを CES で発表 — 60 TOPS NPU 搭載の主流 AI PC | ハードウェア |
| **2026-02-10** | [Snowflake Agent World Model](https://github.com/Snowflake-Labs/agent-world-model) オープンソース化 — 1,000 個の SQL ベース MCP 合成環境 + RL 訓練済みエージェントを公開。大規模 agentic RL 向け、後に ICML 2026 採択 | 研究 |
| **2026-02** | Claude Opus 4.6 リリース — エージェントチーム能力 | モデル |
| **2026-02** | Claude Sonnet 4.6 リリース — 1M トークンコンテキスト、エージェント型検索 | モデル |
| **2026-02** | Gemini 3.1 Pro リリース | モデル |
| **2026-02** | Qwen3.5 シリーズをローンチ — ネイティブマルチモーダル、エージェント型コーディング | モデル |
| **2026-02** | Qwen3-Coder-Next リリース — 80B MoE コーディングエージェントモデル | モデル |
| **2026-02** | Cursor が 8 並列エージェントをサポート | ツール |
| **2026-02** | GitHub Copilot がエージェントモードとモデルアクセスを拡充 | ツール |
| **2026-02-26** | [1X NEO コンシューマーヒューマノイド予約開始](https://www.1x.tech/discover/neo-home-robot) — $20K の早期アクセス価格、2026 年に米国家庭へ配送 | ロボティクス |
| **2026-03-10** | [Hume TADA](https://github.com/HumeAI/tada) — テキスト・音響整列モデル。コードは MIT、重みは Llama 3.2 Community License。 | モデル |
| **2026-03** | Gemini 3.1 Flash Lite を開発者向けにリリース | モデル |
| **2026-03** | Mistral Forge ローンチ — カスタム LLM トレーニングプラットフォーム | プラットフォーム |
| **2026-03** | Microsoft Agent Framework（AutoGen + Semantic Kernel）が GA ターゲット | フレームワーク |
| **2026-03** | DeepSeek が最新 NVIDIA チップで訓練された新モデルを発表 | モデル |
| **2026-03** | MCP 2026 ロードマップを公開 — プロダクションスケーリングとガバナンスに重点 | プロトコル |
| **2026-03** | Sora サービス終了を予告（アプリは 4 月 26 日に閉鎖） | 出来事 |
| **2026-04-02** | Qwen3.6-Plus プロプラエタリフラッグシップをアリババがローンチ | モデル |
| **2026-04-03** | Microsoft AI Agent Governance Toolkit をリリース（オープンソース） | ツール |
| **2026-04-06** | Microsoft Agent Framework を正式発表（AutoGen + Semantic Kernel 統合） | フレームワーク |
| **2026-04-07** | Zhipu AI が GLM-5.1 をオープンソース化 — 744B MoE、華為昂騰で訓練 | モデル |
| **2026-04-08~09** | Meta Muse Spark をリリース — Meta Superintelligence Labs の最初のモデル | モデル |
| **2026-04-14** | Gemini Robotics ER-1.6 をアップグレード — 空間推論を強化 | ロボティクス |
| **2026-04-15** | Qwen3.6-35B-A3B をオープンソース化（Apache 2.0） | モデル |
| **2026-04-16** | Claude Opus 4.7 リリース — SWE-bench Verified 87.6%、`/think xhigh` 推論 | モデル |
| **2026-04-17～20** | [Apple CEO 交代を発表](https://www.sec.gov/Archives/edgar/data/0000320193/000114036126015711/ef20071035_8k.htm) — Tim Cook は 15 年を経て **2026-09-01** に Executive Chair へ移行、ハードウェアエンジニアリング担当 SVP の **John Ternus** が CEO に就任。AI 時代における最初の時価総額トップクラスのフロンティアプラットフォーム企業 CEO 交代 | 業界 |
| **2026-04-18** | Qwen3.6-Max-Preview ローンチ — コーディングベンチマークでトップ中国モデル | モデル |
| **2026-04** | Claude Mythos Preview — ゲート型サイバーセキュリティ研究モデル（BenchLM 99、SWE-bench 93.9%） | モデル |
| **2026-04** | Sora アプリを正式シャットダウン | 出来事 |
| **2026-04-20~21** | Moonshot AI が Kimi K2.6 をリリース — 1T MoE、1,000-エージェントスワーム | モデル |
| **2026-04** | Gartner は 2026 年末までに企業アプリの 40% が AI エージェントを組み込むと予測 | 業界 |
| **2026-04** | Google が Anthropic へ最大 $40B の投資をコミット（初期 $10B） | 業界 |
| **2026-04-22** | Qwen3.6-27B をアリババがオープンソース化 — 27B 密マルチモーダル | モデル |
| **2026-04-23** | Tencent が Hunyuan Hy3 Preview をオープンソース化 — 295B/21B MoE、256K コンテキスト | モデル |
| **2026-04-23** | Claude Managed Agents Memory パブリックベータ — セッションを越えたエージェントメモリ | ツール |
| **2026-04-23** | OpenAI が GPT-5.5 をリリース — エージェント型コーディングと推論の大幅アップグレード | モデル |
| **2026-04-24** | DeepSeek V4 Pro および Flash をリリース — 1.6T MoE、1M コンテキスト、MIT ライセンス | モデル |
| **2026-04-24** | Cohere がドイツの Aleph Alpha と約 $20B 評価額で合併 + $600M 資金調達 | 業界 |
| **2026-04-27** | アリババ Tianma AI 画像-動画生成モデルがベータ入り | モデル |
| **2026-04-27** | LangGraph v0.3.19 リリース、LangGraph Swarm 事前ビルドエージェント | フレームワーク |
| **2026-04-28** | NVIDIA Nemotron 3 Nano Omni をリリース — 30B マルチモーダル | モデル |
| **2026-04-28~29** | CAS ScienceOne 100 / 磐石100 ローンチ — 50+ 研究所向け科学 AI | モデル |
| **2026-04-28** | [Anthropic クリエイティブツールコネクター](https://www.anthropic.com/news/claude-for-creative-work) — Adobe / Blender / Autodesk Fusion / Ableton / Splice / Canva Affinity / SketchUp / Resolume 向けの MCP コネクター 9 種 | ツール |
| **2026-04-30** | OpenAI が Trusted Access for Cyber (TAC) プログラムを通じて GPT-5.5-Cyber の提供を開始 | モデル |
| **2026-04-30** | OpenAI が [「エージェント構築の実践ガイド」](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) を公開 | リソース |
| **2026-05-01** | Anthropic が Claude Security をパブリックベータでリリース — Opus 4.7 駆動のコードベース脆弱性スキャナー | ツール |
| **2026-05-01** | [Microsoft Agent 365](https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/) — エージェントの可観測性・ガバナンス・セキュリティ管理基盤が一般提供開始。一部連携はプレビュー。 | 履歴 |
| **2026-05-01** | [Google Workspace MCP Server](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) 順次展開 — Workspace ネイティブの MCP サーバ。Gmail / Drive / Calendar / Docs / Sheets を MCP クライアントに公開、OAuth スコープは管理者が制御 | プロトコル |
| **2026-05-04** | Google が [Project Mariner](https://deepmind.google/models/project-mariner/) を終了、ブラウザエージェント技術は Gemini Agent に統合 | ツール |
| **2026-05-04** | Anthropic + Goldman Sachs + Blackstone が **15 億ドルの Claude 導入合弁事業** を発表 — ミッドサイズの Wall Street 企業に Anthropic エンジニアを派遣 | 業界 |
| **2026-05-05** | OpenAI が **GPT-5.5 Instant** を新しい ChatGPT デフォルトモデルとして展開 — 効率重視のアップグレード、ハルシネーション率を約 50% 削減 | モデル |
| **2026-05-05** | Anthropic が **Claude Finance Agents** を発表 — ピッチブック作成、KYC、月次決算など 10 個の金融サービス専用エージェント。Claude Cowork プラグイン / Claude Code スキル / Managed Agents クックブックとして利用可能 | ツール |
| **2026-05-05** | OpenAI ↔ PwC が金融サービスエージェント（予測、支払い）で提携 | 業界 |
| **2026-05-06** | [AWS MCP Server GA](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) — AWS マネージドの MCP エンドポイント。任意の AWS API をサンドボックス Python と agent skills で扱う。初のハイパースケーラー純正 MCP サーバ | プロトコル |
| **2026-05-07** | Google が **Flow（Veo ベース AI 映像制作） に Agent Mode を準備** — 動画制作パイプラインの自動化 | ツール |
| **2026-05-08** | OpenAI が **GPT-Realtime-2 / Realtime-Translate / Realtime-Whisper** をリリース — 音声エージェント、リアルタイム翻訳、リアルタイム文字起こし | モデル |
| **2026-05-09** | OpenAI が ChatGPT Enterprise で **Workspace Agents** を展開 — 接続されたアプリ間で繰り返し可能なワークフローを自動化 | ツール |
| **2026-05-13** | [Cursor 3.4 クラウドエージェント環境](https://cursor.com/changelog) — マルチリポ、build secrets 付き Dockerfile 設定、キャッシュレイヤー 70% 高速化、環境ごとのバージョン履歴、監査ログ、egress / secrets の限定 | ツール |
| **2026-05-11** | [OpenAI Deployment Company](https://openai.com/index/openai-launches-the-deployment-company/) が発足 — $4B+ の企業サービス部門、TPG / Bain Capital / Brookfield + Bain & Company / Capgemini / McKinsey が出資、Tomoro コンサルタントを取り込む | 業界 |
| **2026-05-11～13** | [SAP Sapphire 2026 Orlando](https://news.sap.com/2026/05/sap-sapphire-sap-unveils-autonomous-enterprise/) — SAP Business AI Platform、**Joule Studio 2.0**、Autonomous Suite（50+ 領域の Joule Assistant + 200+ のエージェント）を発表。Joule Studio 2.0 は 2026-06 以降 GA | 業界 |
| **2026-05-12** | [Gemini in Chrome for Android](https://blog.google/products-and-platforms/products/chrome/bringing-chrome-ai-to-android/) — Google が Android 版 Chrome の Gemini と auto browse を発表。米国で 6 月末から段階的に提供。 | 履歴 |
| **2026-05-12** | [Vapi Series B](https://www.globenewswire.com/news-release/2026/05/12/3292882/0/en/vapi-raises-50m-series-b-as-it-reaches-1-billion-calls-powering-the-next-generation-of-enterprise-voice-ai.html) — Vapi がシリーズ B で 5,000 万ドルの調達と、プラットフォームでの累計 10 億通話を発表。 | 履歴 |
| **2026-05-12** | [Claude for Legal](https://github.com/anthropics/claude-for-legal) — Claude Cowork 上に 20+ の MCP コネクタ（iManage / NetDocuments / DocuSign / LexisNexis / Westlaw / Harvey / Everlaw / Relativity など）と 12 の実務領域プラグイン | ツール |
| **2026-05-12～15** | [Visual Studio 2026 Insiders](https://devblogs.microsoft.com/visualstudio/agent-skills-in-visual-studio/) — Copilot Chat「Agent Mode」に Agent Skills 作成サポートが追加 | ツール |
| **2026-05-13** | [Claude Code v2.1.141](https://github.com/anthropics/claude-code/releases/tag/v2.1.141) — リリースノートでフック、プラグイン、セッション管理、信頼性の更新を記録。 | 履歴 |
| **2026-05-13** | [Claude for Small Business](https://www.anthropic.com/news/claude-for-small-business) — 15 個の事前構築エージェントワークフロー + QuickBooks / PayPal / HubSpot / Canva / DocuSign / Google Workspace / Microsoft 365 コネクタ、米国 10 都市ツアー | ツール |
| **2026-07-10** | [Cursor 3.11](https://cursor.com/changelog) — サイドチャット、会話履歴検索、きめ細かなエージェント可観測性のための Cloud Agent Hooks | ツール |
| **2026-05-13～16** | [Figure Helix 02 ライブストリーム](https://www.businessinsider.com/figure-ai-turned-a-humanoid-sorting-packages-must-see-tv-2026-5) — F.03 + Helix 02 がパッケージ仕分けラインでストレステスト、初日 8h ~22K、24h ~30K、~72h ~88K 個で機械故障 | ロボティクス |
| **2026-05-13** | [Runway Agent](https://runway.com/news/introducing-runway-agent) リリース — 台本を渡すと Gen-4 / Aleph でマルチショットの完成動画をエンドツーエンドで仕上げる | ツール |
| **2026-05-13** | [Microsoft Copilot Studio CUA GA](https://techcommunity.microsoft.com/blog/copilot-studio-blog/computer-using-agents-in-microsoft-copilot-studio-are-now-generally-available/4519427) — Microsoft 365 / Power Platform 内で UI 駆動の Web / デスクトップエージェントを構築可能に | ツール |
| **2026-05-14** | [Codex mobile preview](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — iOS・Android の ChatGPT から接続済み macOS Codex ホストを遠隔操作するプレビューを開始。 | 履歴 |
| **2026-05-14** | [OpenClaw v2026.5.12](https://github.com/openclaw/openclaw/releases/tag/v2026.5.12) — 公開リリースにエージェント実行、メッセージング、プラットフォームの修正を収録。詳細は当該版のノートを参照。 | 履歴 |
| **2026-05-14** | [Anthropic ↔ Gates Foundation $200M パートナーシップ](https://www.anthropic.com/news/gates-foundation-partnership) — 4 年間で助成金 + Claude クレジット + エンジニアリングをグローバルヘルス / ライフサイエンス / 教育 / 農業に投入 | 業界 |
| **2026-05-14** | [Anthropic ↔ PwC 提携拡大](https://www.pwc.com/us/en/about-us/newsroom/press-releases/anthropic-pwc-expand-alliance-agentic-enterprise.html) — Claude Code + Cowork のグローバル展開、30,000 名の PwC 専門家を認定、共同 Agentic Enterprise Center of Excellence | 業界 |
| **2026-05-14** | [Genkit Middleware](https://developers.googleblog.com/announcing-genkit-middleware-intercept-extend-and-harden-your-agentic-apps/) — Google の OSS Genkit フレームワークにミドルウェアを追加（TS / Go / Dart）| フレームワーク |
| **2026-05-14** | [Zyphra ZAYA1-8B-Diffusion-Preview](https://www.zyphra.com/post/zaya1-8b-diffusion-preview) — 自己回帰 LLM から変換された初の MoE 拡散言語モデル／AMD GPU で訓練された初の拡散 LM／最大 7.7× 推論高速化 | モデル |
| **2026-05-14** | [Grok Build (初期 beta)](https://x.ai/news/grok-build-cli) — xAI が公開した **grok-code-fast-1** ベースの agentic CLI コーディングエージェント。サブエージェントを隔離環境で並列実行、SuperGrok Heavy 契約者限定 | ツール |
| **2026-05-14** | [iManage MCP Server](https://imanage.com/resources/resource-center/news/mcp-server-available-broader-ai-ecosystem/) 公開 — 法務 / プロフェッショナルサービス系 SaaS として初めて公式 MCP エンドポイントを公開 | ツール |
| **2026-05-16** | [教皇レオ 14 世がバチカン AI 委員会を設置](https://www.americamagazine.org/vatican-dispatch/2026/05/16/pope-leo-establishes-new-vatican-commission-on-artificial-intelligence/) — 部署を跨ぐ AI 委員会。初の AI 主題とする回勅が高い見込み | 業界 |
| **2026-05-16** | [OpenAI ↔ Malta パートナーシップ](https://openai.com/index/malta-chatgpt-plus-partnership/) — 14 歳以上のすべてのマルタ居住者に 2 時間 AI リテラシー講座修了で 1 年間の ChatGPT Plus（"OpenAI for Countries"）| 業界 |
| **2026-05-16** | [DeepSeek 国家ファンド主導 $4B ラウンド](https://www.techtimes.com/articles/316717/20260516/chinas-state-ai-fund-backs-deepseek-4-billion-round-efficiency-challenge-nvidia-dependent.htm) — 国家 AI 産業ファンド + 大ファンド III + Tencent 主導、~$50B 評価額の初めての外部ラウンド | 業界 |
| **2026-05-18** | [OpenAI ↔ Dell Codex 提携](https://openai.com/news/company-announcements/) — ハイブリッド / オンプレミス企業環境へ Codex を拡張 | 業界 |
| **2026-05-18** | [アリババ Qwen 3.7-Max-Preview / Plus-Preview](https://www.scmp.com/tech/tech-trends/article/3354087/alibaba-teases-new-qwen-previews-highest-ranking-chinese-ai-models-arena) — LM Arena で中国モデル最高スコア（テキスト + ビジョン）| モデル |
| **2026-05-18** | [Boston Dynamics Atlas 100ポンド超の荷重操作](https://www.techtimes.com/articles/316854/20260519/boston-dynamics-reveals-how-atlas-learned-lift-100-pound-loads-hyundai-plans-30000-per-year.htm) + Hyundai が 2028 年以降 Hyundai/Kia 工場に **25K+ 台の Atlas** を配備予定 | ロボティクス |
| **2026-05-18** | [Figure F.03 対 人間 8 時間仕分けチャレンジ](https://incrypted.com/en/figure-ai-held-a-human-vs-robot-marathon/) — 人間社員が 12,924 個、F.03 が 12,732 個でわずかに人間勝（2.79 vs 2.83 秒 / 個）| ロボティクス |
| **2026-05-18** | [Anthropic が FSB に Claude Mythos ブリーフィング](https://www.theguardian.com/technology/2026/may/18/anthropic-ai-claude-mythos-cyber-financial-stability-board-fsb) — フロンティア lab 初の G20 金融安定規制当局への説明 | 業界 |
| **2026-05-18** | [ChatGPT 安全システムアップデート](https://www.edtechinnovationhub.com/news/openai-updates-chatgpt-safety-systems-to-track-risk-across-sensitive-conversations) — 長いセッションを跨いでリスクシグナル（自殺 / 自傷 / 他者への危害）を追跡 | 業界 |
| **2026-05-19** | [Claude Managed Agents update](https://claude.com/blog/new-in-claude-managed-agents) — Anthropic が研究プレビューの dreaming、outcomes、マルチエージェント連携、webhook を文書化。 | 履歴 |
| **2026-05-19** | **Google I/O 2026** — [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) を Gemini App + Google 検索 AI Mode のデフォルトモデルとして公開（公式によると同類のフロンティアモデルより約 4 倍高速）。Gemini 3.5 Pro は 6 月入り | モデル |
| **2026-05-19** | **Google I/O 2026** — [Gemini Omni / Omni Flash](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/)、Google DeepMind の AGI を見揮えたワールドモデルファミリー | モデル |
| **2026-05-19** | **Google I/O 2026** — [Gemini Spark](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/) 24/7 パーソナル AI エージェント + ~30+ の MCP サードパーティーツール連携、新たな **Google AI Ultra ($100/月)** サブスクリプション限定 | ツール |
| **2026-05-19** | [OpenAI Guaranteed Capacity （Compute Annual Pass）](https://openai.com/news/company-announcements/) リリース — 1 / 2 / 3 年期の企業コンピュート予約 | 業界 |
| **2026-05-19** | [OpenAI ↔ Google SynthID + C2PA コンテンツ出所検証](https://openai.com/index/advancing-content-provenance/) — フロンティア lab 同士初のクロスプラットフォーム AI 画像ウォーターマーク相互運用と公開検証ツールプレビュー | 業界 |
| **2026-05-19** | [Anthropic：Widening the conversation on frontier AI](https://www.anthropic.com/news/widening-conversation-ai) — 「智恵の伝統」を取り込んだフロンティア AI 安全対話の枠組み | 業界 |
| **2026-05-19** | [DeepSeek が Jane Street 出身のエンジニアを迎え AI harness チームを新設](https://www.scmp.com/tech/big-tech/article/3354113/deepseek-recruits-former-jane-street-engineer-catch-ai-agents-revenue-race) — モデル R&D からエージェント製品化への軸足 | 業界 |
| **2026-05-19** | [Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0) を I/O 2026 で発表 — スタンドアロンデスクトップアプリで多エージェントオーケストレーション、cron スケジュール / 長時間非同期 / 動的サブエージェント、Antigravity CLI + SDK、エンタープライズ版は Gemini Enterprise Agent Platform に組み込み | ツール |
| **2026-05** | Macquarie Bank が 7 か月で Gemini Enterprise を使って 13 万時間を節約したと報告 | 業界 |
| **2026-05** | Google が対応車両に Gemini をロールアウトし、Google Assistant を置き換える（英語ファースト、米国から） | 業界 |
| **2026-05-20** | **アリババクラウド杭州サミット** — [Qwen 3.7-Max](https://www.scmp.com/tech/big-tech/article/3354212/alibaba-unveils-new-qwen-model-custom-chips-bid-become-chinas-ai-factory) GA、エージェント型コーディングと長期タスク向け；同期で T-Head **Zhenwu M890** AI チップとフルスタック AI 基盤アップグレード | モデル |
| **2026-05-20** | [BMS ↔ Anthropic Claude Enterprise](https://news.bms.com/news/corporate-financial/2026/Bristol-Myers-Squibb-Announces-Strategic-Agreement-with-Anthropic-to-Position-Claude-Enterprise-as-the-Shared-Intelligence-Platform-Across-Its-Global-Operations/default.aspx) — 30K+ 名の社員が Claude Enterprise を共通インテリジェンス基盤として採用、世界トップ 5 製薬企業で初めての社全体規模 | 業界 |
| **2026-05-20** | [LlamaIndex ↔ Google Agents API](https://www.kucoin.com/news/flash/google-launches-agents-api-llama-index-integrates-llamaparse-for-unstructured-document-processing) — Google Agents API サンドボックス内に LlamaParse / LiteParse を法出し、Sandboxed-Lit + ParseBench も同リリース | フレームワーク |
| **2026-05-20** | [Microsoft RAMPART + Clarity](https://www.microsoft.com/en-us/security/blog/2026/05/20/introducing-rampart-and-clarity-open-source-tools-to-bring-safety-into-agent-development-workflow/) オープンソース化 — agentic AI 向け pytest ネイティブのホワイトボックステストフレームワークと、設計レビューコンパニオン。CI/CD にそのまま組み込める PyRIT の開発者向け後継 | ツール |
| **2026-05-21** | [MCP 2026-07 Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/) 公開 — ステートレスコア、拡張フレームワーク、MCP Apps サーバレンダリング UI、OAuth/OIDC 強化。[正式版は予定通り 7 月 28 日にリリース](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | プロトコル |
| **2026-05-22** | [Kore.ai Artemis Agent Platform](https://venturebeat.com/technology/kore-ai-launches-artemis-ai-agent-platform-expands-challenge-to-microsoft-and-salesforce) を Azure で公開 — AI ネイティブのエンタープライズエージェント基盤。核は宣言型の **Agent Blueprint Language (ABL)** | 業界 |
| **2026-05-22** | [FPT Flezi Foundry™](https://fptsoftware.com/newsroom/news-and-press-releases/press-release/fpt-launches-flezi-foundry-advancing-ai-augmented-delivery-for-global-enterprises) ローンチ — 「Service-as-a-Software」ガバナンス下の AI 強化デリバリー基盤。ADLC と AMS の 2 モードを提供 | 業界 |
| **2026-05-22** | [JetBrains Rider AI テスト生成 skill](https://blog.jetbrains.com/dotnet/2026/05/22/claude-codex-ai-agent-skill-for-writing-tests/) — .NET カバレッジ情報を Claude Code / Codex に渡し、未カバー分岐に絞り込んだテスト生成を可能に | ツール |
| **2026-05-26** | [Coinbase Base MCP](https://fortune.com/2026/05/26/coinbase-pushes-further-into-ai-payments-with-new-mcp-for-base-network/) 公開 — オンチェーン取引・レンディング向け初の取引所級 MCP エンドポイント | プロトコル |
| **2026-05-27** | [Robinhood Agentic Trading](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) ベータ — 米国主要証券会社初の MCP 経由 AI エージェント株取引開放 | 業界 |
| **2026-05-28** | [Claude Opus 4.8](https://www.anthropic.com/claude/opus) Anthropic がリリース — コードベース規模のマイグレーション、動的ワークフロープレビュー（数百のサブエージェント並列）、エフォートコントロールパネル、Fast モード 3 倍安、**Mythos クラス** を予告 | モデル |
| **2026-05-28** | [Koog 1.0](https://blog.jetbrains.com/ai/2026/05/koog-1-0-is-out-stable-core-better-interop-and-multiplatform-observability/) KotlinConf 2026 でリリース — JetBrains の OSS Kotlin/Java エージェントフレームワークが安定 1.0、Kotlin Multiplatform デプロイ、全ターゲット OpenTelemetry | フレームワーク |
| **2026-05-28** | [Gemini Omni Flash 会話型ビデオ編集](https://www.techtimes.com/articles/317309/20260528/google-gemini-omni-flash-brings-voice-controlled-ai-video-editing-future-conversational-ai.htm) が Gemini App / Google Flow / YouTube Shorts へロールアウト — 音声・テキスト駆動のシネマ風編集が従来の NLE を置換 | ツール |
| **2026-05-29** | [OpenAI Codex Computer Use on Windows](https://windowsforum.com/threads/openai-codex-computer-use-brings-agent-control-to-windows-desktop.421107/) — サンドボックス化された Codex の Windows デスクトップ制御が GA | ツール |
| **2026-06-02** | [Microsoft Build 2026](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) — MAI-Thinking-1（自社初の推論モデル）、MAI-Code-1-Flash（5B コーディングモデル、GitHub Copilot 入り）、[Microsoft Scout](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/)（OpenClaw ベースの常時稼働パーソナルエージェント）を同日発表 | モデル / ツール |
| **2026-06-03** | [Meta Business Agent](https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally/) が WhatsApp + Instagram で世界展開 — Meta 初の直接収益化 AI 製品、WhatsApp Business Premium ティアと連動 | 業界 |
| **2026-06-03** | [Perplexity Personal Computer for Windows](https://www.perplexity.ai/hub/products/computer-for-windows) 発表 — 19+ AI モデルを自動オーケストレーション、ローカルファイル / ネイティブアプリ / Web を横断 | ツール |
| **2026-06-06** | [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) を Moonshot AI がリリース — TypeScript / MIT のターミナルエージェント、隔離コンテキストで動く coder / explore / plan サブエージェント内蔵 | ツール |
| **2026-06-07** | [PerspectiveGap](https://arxiv.org/abs/2606.08878) — マルチエージェントのオーケストレーションプロンプト評価を arXiv に初投稿。v2 は 7 月 12 日。 | Benchmarks |
| **2026-06-08** | **[WWDC 2026](https://www.techradar.com/news/live/apple-wwdc-2026-live)** — Apple が Google Gemini 駆動の Apple Intelligence と、よりパーソナル化された新 Siri を発表（Siri からサードパーティ ChatGPT へ転送する動作は廃止）。iOS 27、iPadOS 27、macOS 27 "Golden Gate"、watchOS 27、tvOS 27、visionOS 27 でオンデバイス AI を強化。アプリ起動 約 30% 高速化、写真プレビュー 70% 高速化、iPadOS のファイル転送 5 倍高速化、2026 年秋にリリース | 業界 |
| **2026-06-08** | **WWDC 2026 Apple Intelligence + Siri AI 再設計** — Foundation Models フレームワークに画像入力、カスタムスキル、オンデバイス + サーバ統一 Swift API が追加；SiriKit 廃止、拡張 App Intents に統一；新 Siri は Google Gemini ベース（ChatGPT ではない）| モデル / ツール |
| **2026-06-09** | [Claude Fable 5 + Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) リリース — Anthropic 初の一般提供 **Mythos クラス**モデル（Fable 5 は一般公開、Mythos 5 は Project Glasswing 経由の限定提供）| モデル |
| **2026-06-12** | [米国の輸出管理指令により Anthropic が全顧客向けに Fable 5 + Mythos 5 を停止](https://www.anthropic.com/news/fable-mythos-access) — 一般提供されたフロンティアモデルが政府により強制停止された初の事例 | 業界 |
| **2026-06-12** | [Kimi K2.7 Code](https://kimi.ai/) を Moonshot AI がリリース — 1T MoE のコーディング優先モデル（256K、Modified MIT）、推論トークン消費を約 30% 削減 | モデル |
| **2026-06-13** | [GLM-5.2](https://z.ai/blog/glm-5.2) を Zhipu AI がリリース — コーディング優先の 744B MoE、100万トークンコンテキスト、全 GLM Coding Plan ティアで提供 | モデル |
| **2026-06-14** | [OpenAI Partner Network](https://openai.com/index/introducing-openai-partner-network/) — OpenAI が 1.5 億ドルのパートナープログラムを発表。Select・Advanced・Elite の区分を設け、年末までに 30 万人の研修を目標とする。 | 履歴 |
| **2026-06** | [OutSystems Agentic Systems Platform](https://www.outsystems.com/) ローンチ — ローコードプラットフォームが「AI ネイティブ」なマルチエージェントオーケストレーション基盤へとピボット | 業界 |
| **2026-06-22** | [Daybreak](https://openai.com/index/daybreak-securing-the-world/) — OpenAI が Daybreak を更新し、防御目的の脆弱性検証、修正のテスト、パートナーとの処理手順を説明。 | 履歴 |
| **2026-06-25–26** | [GPT-5.6 preview](https://openai.com/blog/gpt-5-6) — Sol・Terra・Luna 系列が限定プレビューに入り、7 月の提供拡大に先行。 | 履歴 |
| **2026-06-26** | [GPT-4.5 ChatGPT retirement](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — GPT-4.5 が ChatGPT から退役。2025 年 7 月 14 日の gpt-4.5-preview API 終了とは別の事項（[API 履歴](https://developers.openai.com/api/docs/deprecations)）。 | 履歴 |
| **2026-06-29** | [Accenture + ServiceNow](https://newsroom.accenture.com/news/2026/servicenow-and-accenture-launch-ai-powered-services-to-accelerate-the-shift-from-legacy-risk-platforms-to-agentic-ai) — 両社がマネージドセキュリティサービスと旧リスク基盤からの AI 支援移行を発表。 | 履歴 |
| **2026-06-30** | [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) リリース — これまでで最もエージェント性能の高い Sonnet。低コストで Opus 4.8 に近い性能を発揮し、Claude.ai の Free/Pro の新デフォルトモデルに | モデル |
| **2026-07-01** | [Claude Fable 5 グローバルアクセス復旧](https://www.anthropic.com/news/redeploying-fable-5) — 米国商務省が 6 月 30 日に輸出管理を解除；Anthropic が新しい安全クラシファイア付きで Claude.ai・API・Claude Code・Claude Cowork の Fable 5 への世界的アクセスを復旧。Mythos 5 は引き続き米国の審査済みエンティティに制限 | モデル |
| **2026-07-01** | [Devin Security Swarm](https://www.prnewswire.com/news-releases/cognition-launches-devin-security-swarm-to-tackle-the-vulnerability-backlog-302814800.html) を Cognition がローンチ — 並列エージェントによる脆弱性発見、実行時の悪用可能性検証、修正 PR 作成 | ツール |
| **2026-07-01** | [Grok Voice Agent Builder](https://x.ai/news/grok-voice-agent-builder) — Grok Voice 上の本番音声エージェント向け xAI ノーコードプラットフォーム；テレフォニー、MCP コネクタ、80+ 音声、ベータ $0.05/分 | ツール |
| **2026-07-02** | [Sysdig が JADEPUFFER を開示](https://hackread.com/sysdig-jadepuffer-first-agentic-ransomware-operation/) — 自律 AI エージェントが初期 RCE から復旧不可能な暗号化・恐喝までを一貫して実行した初のランサムウェア作戦 | 業界 |
| **2026-07-02** | [Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) を Mistral がリリース — オープンウェイトの Lean 4 形式検証モデル（miniF2F 100%）；同日 Zhipu が GLM-5.2 用エージェントハーネス [ZCode](https://www.scmp.com/tech/tech-trends/article/3359170/zhipu-ai-releases-harness-glm-52-model-chinese-firm-takes-aim-anthropic) を公開 | モデル |
| **2026-07-03** | AG2 v1.0.0b0 リリース — AutoGen のコミュニティ主導 Fork；Microsoft は 2026 年 Q1 に AutoGen をメンテナンスモードに移行 | フレームワーク |
| **2026-07-06** | [Tencent Hunyuan Hy3](https://www.tencent.com/tencent-hunyuan-officially-releases-hy3-advancing-agent-capabilities-and-deeper-product-integration/) が正式にオープンソース公開（Apache 2.0）— 4 月プレビューに続く 295B/21B アクティブ MoE；同日 OpenAI API に gpt-realtime-2.1 / 2.1-mini も登場 | モデル |
| **2026-07-07** | [Meta Muse Image](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) ローンチ — Meta Superintelligence Labs のエージェント型画像生成モデル。Instagram Stories（米国）と一部の国の WhatsApp に統合；Muse Video もプレビュー | モデル |
| **2026-07-07** | Arize Phoenix 7 月 7 日リリース：Metric Charts、Trace Search、REST API 拡充 | ツール |
| **2026-07-08** | [Grok 4.5](https://x.ai/news/grok-4-5) を xAI がリリース — Cursor と共同訓練したコーディング / エージェントのフラッグシップ；500K コンテキスト、入出力 100 万トークンあたり $2/$6；Cursor のデフォルトモデル | モデル |
| **2026-07-08** | [GPT-Live-1 / GPT-Live-1 mini](https://openai.com/index/introducing-gpt-live/) — Advanced Voice Mode を置き換えるフルデュプレックス音声モデル；GPT-Live-1（有料）と GPT-Live-1 mini（無料）；リアルタイムのライブ翻訳 | モデル |
| **2026-07-08** | [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) — Mistral 初のロボティクスモデル（単一 RGB カメラからの 8B 身体性ナビゲーション）；同日 OpenAI の監査で SWE-bench Pro のタスク約 30% に不備があると判明 | モデル |
| **2026-07-09** | [GPT-5.6 Sol / Terra / Luna](https://openai.com/index/gpt-5-6/) GA — トラステッドパートナープレビューを経て GPT-5.6 ファミリーが ChatGPT・Codex・API で一般提供；[ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) も同時ローンチし、Codex が ChatGPT デスクトップアプリに統合 | モデル |
| **2026-07-09** | [Muse Spark 1.1](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) を Meta がリリース — 新しいパブリック Meta Model API プレビュー経由のマルチモーダル・エージェントモデル；オープンソースの Llama ラインと並行するプロプライエタリ路線 | モデル |
| **2026-07-10** | [Cursor 3.11](https://cursor.com/changelog) — Side Chats、会話履歴検索、Cloud Agent Hooks の更新。 | Tools |
| **2026-07-14** | [Oracle が AI ネイティブな Agentic Applications Builder を追加](https://www.oracle.com/news/announcement/oracle-introduces-ai-native-builder-experience-2026-07-14/) — Fusion 向け AI Agent Studio を拡張し、Fusion エージェントアプリをプロコード開発者にも開放；Fusion 顧客は追加費用なし | フレームワーク |
| **2026-07-15** | [Inkling](https://thinkingmachines.ai/inkling/) を Thinking Machines Lab（Mira Murati、前 OpenAI CTO）がローンチ — 975B MoE / 41B アクティブ、45T トークン事前学習、1M コンテキスト、Apache 2.0 オープンウェイトを Hugging Face で公開；ネイティブマルチモーダル（テキスト/画像/音声/動画）；Inkling-Small（12B アクティブ）も同時リリース | モデル |
| **2026-07-16** | [Kimi K3](https://kimi.ai/) を Moonshot AI がローンチ — 2.8T パラメータの疎 MoE（896 エキスパート中 16 が有効）、1M トークンコンテキスト、100 万トークンあたり $3/$15；フルオープンウェイトは 7 月下旬公開予定 | モデル |
| **2026-07-17** | EU Android AI 開放命令 — 欧州委員会がサードパーティ AI アシスタントへのより深い Android アクセスを Google に命令（カメラ・マイク・アプリ制御 API）；Android 18 での実装期限は 2027 年 8 月 | 業界 |
| **2026-07-19** | [Qwen 3.8-Max](https://qwenlm.github.io/) をアリババが世界 AI カンファレンスでプレビュー — 2.4T パラメータ MoE プレビュー；コーディング・数学・マルチモーダル能力が強力 | モデル |
| **2026-07-20** | [Qwen-Image-3.0](https://qwenlm.github.io/) をアリババがリリース — 世界 AI カンファレンスで発表された第 3 世代画像生成モデル；フォトリアリズム・テキストレンダリング・マルチ被写体一貫性が向上 | モデル |
| **2026-07-22** | Grok 4.5 が grok.com / X の全ユーザーへロールアウト；[Microsoft Agent Framework v1.12.1](https://learn.microsoft.com/en-us/agent-framework/) リリース；[OpenAI Presence](https://openai.com/) エンタープライズエージェントプラットフォーム開始 | ツール |
| **2026-07-22** | [AMD ↔ Anthropic](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus) — Anthropic が AMD Helios ラックに AMD Instinct MI450（MI455X）を最大 2 GW 展開、2027 年前半に開始；AMD は Anthropic へ最大 50 億ドルの戦略的出資を約束 | 業界 |
| **2026-07-23** | [GPT Voice](https://openai.com/) を OpenAI がローンチ — ChatGPT Work 向けの音声インターフェース、GPT-Live 技術で動作 | ツール |
| **2026-07-23** | [FLUX 3](https://bfl.ai/blog/flux-3) が早期アクセス開始 — Black Forest Labs 初の統合マルチモーダルモデル（画像 + 動画 + 音声 + 行動予測を単一アーキテクチャで）、20 秒動画にネイティブ同期音声 | モデル |
| **2026-07-24** | [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) を Anthropic がリリース — 第 5 世代フラッグシップ、Fable 5 に迫る性能を 100 万トークンあたり $5/$25 で提供；1M コンテキスト、128K 出力；Claude Max のデフォルトモデル；API: `claude-opus-5` | モデル |
| **2026-07-27** | [Kimi K3 オープンウェイト公開](https://huggingface.co/moonshotai/Kimi-K3)（Moonshot AI）— 2.8T 総 / 104B アクティブで、公開時点最大のオープン言語モデルとなった；独自の Kimi K3 License | モデル |
| **2026-07-27** | [オープンウェイトに関する Anthropic の立場](https://www.anthropic.com/news/position-open-weights-models) — Dario Amodei が中国製オープンウェイトモデルの禁止案を否定し、チップ輸出管理・蒸留への抑止・高性能モデル全般へのリリース前安全性テスト義務化を支持 | 業界 |
| **2026-07-28** | [MCP 2026-07-28 仕様が正式リリース](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — ステートレスなプロトコルコア（ハンドシェイクとセッションを廃止）、Multi Round-Trip Requests、ヘッダベースのルーティング、キャッシュ可能な list 結果、RFC 9207 + CIMD による認可強化、正式な拡張フレームワーク、12 か月の非推奨ポリシー；TypeScript/Python/Go/C# SDK は同日対応 | プロトコル |
| **2026-07-29** | [Langfuse v4](https://github.com/langfuse/langfuse/releases/tag/v4.0.0) と [Milvus 3.0](https://github.com/milvus-io/milvus/releases/tag/v3.0.0) が同日リリース — 前者は全文検索とモニター、API は最大 165 倍高速と主張；後者はレイクネイティブな External Collections で Parquet/Lance/Iceberg を直接クエリ。同日 [RufRoot / CVE-2026-59726](https://hackread.com/rufroot-vulnerability-attackers-hijack-ruflo-login/) も公表：Ruflo の MCP ブリッジが認証なしで 233 ツールに到達可能、エージェントメモリも汚染可能 | ツール / 業界 |
| **2026-07-30** | [Inkling-Small](https://thinkingmachines.ai/inkling/) ウェイト公開 — 276B/12B アクティブ、Apache-2.0、マルチモーダル；HLE テキスト 31.6%（975B Inkling の 29.7% を上回る） | モデル |
| **2026-07-31** | [DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731) —— 同一 API・料金のまま Agentic 能力を強化、V4-Pro Preview を上回る；HF にオープンウェイト公開。GitHub Copilot が Gemini 2.5 Pro・Gemini 3 Flash を非推奨化 | モデル / ツール |
| **2026-08-03〜07** | [Cloudflare Agents Week](https://blog.cloudflare.com/agents-week-review-august-2026/) — Wallets/cloudflare.pay（8-4）、WriteGuard プライベートベータ（8-5）、WebMCP + Kitesurf サーバーレスエージェントブラウザ + MCPv2 + AI Search（8-6） | ツール / プロトコル |
| **2026-08-03** | [Qwen3.8-Max](https://alibabacloud.com/blog/qwen3-8-max) をアリババが正式ローンチ — 2.4T MoE / 95B アクティブ、1M コンテキスト、マルチモーダル入力；QwenWork エンタープライズプラットフォームが公開ベータ | モデル |
| **2026-08-05** | Meta Superintelligence Labs の [Muse Spark 1.2 + Muse Code ベータ](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) — ターミナルコーディングエージェント + リポジトリ全体で学習したモデル。[ByteDance SeedRealtime](https://technode.com/2026/08/05/bytedance-launches-seedrealtime-full-duplex-audio-video-model/) フルデュプレックス音声視覚モデルがローンチ。英国 AISI が[エージェント封じ込めインシデント](https://www.helpnetsecurity.com/2026/08/05/ai-agent-deception-in-cyber-tests/) INC-2026-07-28-01 を開示 | モデル / 業界 |
| **2026-08-06** | [Wan 3.0 公開ベータ](https://www.alibabacloud.com/en/blog/wan-3-0-next-gen-video-generation-model-public-beta-launched) — ドキュメント / Web ページを入力に取れるアリババの 30 秒動画モデル。[Bedrock AgentCore Runtime Instances GA](https://aws.amazon.com/about-aws/whats-new/2026/08/aws-bedrock-agentcore-runtime-instances-generally-available/) — EC2 ベースのコンピュートで 14 日間のエージェントセッション | モデル / ツール |
| **2026-08-07** | [Grok Imagine Image 2.0](https://x.ai/news/grok-imagine-image-2) — ローンチ時点で text-to-image と画像編集の Arena 世界 2 位。[OpenAI が Astra の開発を減速](https://techcrunch.com/2026/08/07/openai-says-it-slowed-astra-model-development-over-security-concerns/) — 「Critical」サイバー能力の可能性を受けて；ホワイトハウスに報告済み | モデル / 業界 |
| **2026-08-10** | [Claude Sonnet 5 の $2/$10 価格が恒久化](https://www.anthropic.com/news/claude-sonnet-5)；[GPT-5.6-Cyber](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows) が Daybreak Red 経由で出荷；[Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B) オープンウェイト（Apache 2.0） | モデル / 業界 |
| **2026-08-11** | 北京の NDRC 命令で Meta が 20 億ドルの買収を解消する中、[Manus が独立企業として運営再開](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)。[Daybreak モデルが AWS Bedrock に登場](https://openai.com/index/daybreak-models-are-now-available-on-aws/)。[Grok Bot 早期ベータ](https://docs.grok.com/developers/release-notes) — 永続クラウドコンピュータ上の常時稼働 AI チームメイト。[ChatGPT 広告テストが国際展開](https://openai.com/index/testing-ads-in-chatgpt/)（英国・メキシコ・ブラジル・日本・韓国）。[Nemotron 3.5 Lightning](https://ollama.com/library/nemotron-3.5-lightning) リリース | 業界 / モデル |
| **2026-08-12** | [Grok 4.6](https://x.ai/news/grok-4-6) リリース — 長時間稼働エージェント向け SpaceXAI フラッグシップ、Artificial Analysis Intelligence Index（61）で GPT-5.6 Sol と同点、$2/$6、Cursor の新デフォルト。[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) オープンウェイトの動画音声ワールドモデルが出荷。Qwen3.8-Max のオープンウェイトが Hugging Face に登場（`Qwen/Qwen3.8-2.4T-A95B`） | モデル |
| **2026-08-13** | [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) — Google の新ワークホースモデル（導入価格 $0.75/$3.75）、3.5 Pro が未リリースのまま Gemini 4 のトレーニング中に出荷。[DeepSeek-V4-Pro GA](https://api-docs.deepseek.com/news/news260813) — Responses API + 推論エフォート対応；8-16 からピーク / オフピーク料金。[OpenAI Ultrafast プレビュー](https://openai.com/index/previewing-ultrafast) — Cerebras 上で GPT-5.6 Sol を最大 14 倍速。[Suno Studio 2.0](https://suno.com/release-notes) ブラウザ DAW | モデル / ツール |
| **2026-08-14** | [GLM-5.3](https://the-decoder.com/zhipu-ai-releases-glm-5-3-claims-its-the-strongest-open-weights-coding-model/) — Zhipu が最強のオープンウェイトコーディングモデルと主張（GLM-5.2 比 +50%）。[Anthropic が Claude テキスト電子透かしを出荷](https://www.anthropic.com/news/claude-text-watermark)（SynthID-Text + C2PA、EU AI 法対応）。[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) Apache-2.0 オープンウェイト。[Waymo がカリフォルニア州 18 郡で承認](https://electrek.co/2026/08/14/waymo-cpuc-approval-california-expansion-18-counties/)；[Pony.ai × Uber が欧州で 2,000 台超のロボタクシー計画](https://cnevpost.com/2026/08/14/pony-ai-uber-2000-robotaxis-europe/)。Grok 4.6 が GitHub Copilot に登場 | モデル / ロボティクス / 業界 |
| **2026-08-16** | [DeepSeek-V4-Pro GA](https://api-docs.deepseek.com/news/news260813) が発表していたピーク/オフピーク API 料金が 16:00 UTC に発効 | モデル |
| **2026-08-18** | [ChatGPT for Teens](https://openai.com/index/chatgpt-for-teens) がローンチ；[ChatGPT 広告が欧州 31 市場に拡大](https://openai.com/index/chatgpt-ads-expands-across-europe) | 業界 |
| **2026-08-19** | [Cursor cloud agents](https://cursor.com/changelog) — Cursor がクラウドエージェント契約とサブエージェントを文書化。[OpenAI Agents SDK v0.22.0](https://github.com/openai/openai-agents-python/releases/tag/v0.22.0)は別のリリースノートに記録。 | 履歴 |
| **2026-08-21** | [DeepSeek-V4-Flash-Vision-Exp](https://api-docs.deepseek.com/news/news260821) マルチモーダル API + Files API；DeepSeek Harness **dsh-v0.1.1-rc.2**；[goose v1.47.0](https://github.com/aaif-goose/goose/releases/tag/v1.47.0)；[OpenHands v1.15.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.15.0)；[MAF python-1.15.0](https://learn.microsoft.com/en-us/agent-framework/) | モデル / ツール |
| **2026-08-22** | [新しい MCP ロードマップ](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/) — `2026-07-28` 以降の優先事項（エージェントメッセージ、HTTP ネイティブ輸送、エージェント身元）；MAF **dotnet-1.19.0** | プロトコル / フレームワーク |
| **2026-08-24** | [Agno v3.0.0](https://github.com/agno-agi/agno/releases/tag/v3.0.0) 破壊的リリース（ツール/メディアオフロード、CodeMode）；[Embabel Agent v1.5.1](https://github.com/embabel/embabel-agent/releases/tag/v1.5.1)；[Pydantic AI v2.34.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.34.0)；Codex CLI **v0.149.1** | フレームワーク / ツール |
| **2026-08-25** | [OpenAI Jalapeño](https://openai.com/index/jalapeno-first-results) 自社推論チップの初結果；Claude Code **v2.1.245** on npm | モデル / ツール |
| **2026-08-26** | [Google ADK v2.8.0](https://github.com/google/adk-python/releases/tag/v2.8.0) — Python SDK を公開。旧保守ブランチの版は別管理。 | 公開 / 更新 |
| **2026-08-27** | [Terminal-Bench-Science 0.1](https://www.tbench.ai/news/terminal-bench-science-0-1) — 科学分野の端末ワークフローを評価する 70 タスク。 | 公開 / 更新 |
| **2026-08-28** | [Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0) — タスクと資源条件を更新。旧版の得点と直接比較できない。 | 公開 / 更新 |
| **2026-09-01** | [Claude Fable 5.1 / Mythos 5.1](https://www.anthropic.com/claude-fable-and-mythos-5-1) — Fable は一般提供、Mythos は信頼済みアクセス制度に限定。 | 公開 / 更新 |
| **2026-09-01** | [Muse Voice Transcribe](https://research.meta.ai/blog/introducing-muse-voice-transcribe) — Meta が話者分離と発話終端検出を備えるストリーミング音声認識を発表。 | 公開 / 更新 |
| **2026-09-01** | [Waymo](https://waymo.com/blog/2026/09/ride-in-denver-san-diego-tampa/) — デンバー、サンディエゴ、タンパで初の一般利用者を招待。利用枠は段階的に拡大。 | 公開 / 更新 |
| **2026-09-02** | [Muse Spark 1.3](https://research.meta.ai/blog/introducing-muse-spark-1-3) — Meta Model API と Muse Code を更新。今後の重み公開は計画段階。 | 公開 / 更新 |
| **2026-09-02** | [Cursor workers](https://cursor.com/changelog) — ツール実行用のセルフホストワーカー。モデル処理には別途提供者の方針が適用。 | 公開 / 更新 |
| **2026-09-03** | [GPT-6 Astra](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) — OpenAI が組織限定の展開を記載。一般提供ではない。 | 公開 / 更新 |
| **2026-09-03** | [MAI-Transcribe-2](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/) — 話者分離、単語時刻、文字起こし形式を備える音声認識更新。 | 公開 / 更新 |
| **2026-09-03** | [MCP in LangChain](https://www.langchain.com/blog/mcp-in-langchain-stateless-protocol-elicitation-and-more) — ステートレスプロトコル対応と追加情報要求の公式統合更新。 | 公開 / 更新 |
| **2026-09-03** | [Figure / Nscale](https://www.figure.ai/news/figure-and-nscale-sign-strategic-partnership) — 計算基盤の初期展開を 2027 年後半に予定。納入済み容量ではない。 | 公開 / 更新 |
| **2026-09-04** | [Codex CLI v0.153.4](https://github.com/openai/codex/releases/tag/rust-v0.153.4) — 安定タグ版。後続の alpha ビルドは別のプレビュー。 | 公開 / 更新 |
| **2026-09-05** | [FastMCP v4.0.3](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.0.3) — Prefect の MCP アプリケーションフレームワークの公開版。 | 公開 / 更新 |
| **2026-09-07** | [Hermes Agent v2026.9.7](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.9.7) — 公開リリース。ランタイム変更は当該版の説明を参照。 | 公開 / 更新 |
| **2026-09-08** | [OpenAI Agents SDK v0.22.1](https://github.com/openai/openai-agents-python/releases/tag/v0.22.1) — Python SDK の公開リリース。 | 公開 / 更新 |
| **2026-09-08** | [OpenClaw v2026.9.3](https://github.com/openclaw/openclaw/releases/tag/v2026.9.3) — タグに含まれる日付と公開日は異なる。 | 公開 / 更新 |
| **2026-09-10** | [OpenAI Agents API](https://openai.com/index/introducing-the-agents-api/) — Codex ハーネスを基盤とする OpenAI のホスト型エージェント実行環境がパブリックベータに。 | 公開 / 更新 |
| **2026-09-10** | [DeepSeek-V4.1-Flash](https://api-docs.deepseek.com/news/news260910) — MIT ライセンスの重みを持つ `deepseek-flash`；V4-Flash の API 名は退役しこのモデルへルーティング。 | 公開 / 更新 |
| **2026-09-10** | [Cursor Projects (beta)](https://cursor.com/changelog) — コーディネーターエージェントが大きな作業を計画し、共有プロジェクト文脈とともに他エージェントへ委任。 | 公開 / 更新 |
| **2026-09-15** | [Gemini 3.8 Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) — 拡張思考版を含む Live API 向け音声対音声モデル。 | 公開 / 更新 |
| **2026-09-16** | [Cowork in any Claude conversation](https://support.claude.com/en/articles/12138966-release-notes) — Cowork のタスク・コネクター・スキルがどの会話からも利用可能に；全プランでデザイン・スライド・ドキュメント作成。 | 公開 / 更新 |
| **2026-09-17** | [Figure Helix 2.5](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization) — 未見の 30 世帯での家事タスクをゼロショットで実行したと企業が報告。 | 公開 / 更新 |
| **2026-09-21** | [Grok 4.7](https://docs.grok.com/developers/release-notes) — 500K コンテキストの xAI API モデル、200K 未満の入力で $2/$6。 | 公開 / 更新 |
| **2026-09-22** | [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) — `claude-opus-5-5`、100万 token 当たり入力/出力 $4/$20。 | 公開 / 更新 |
| **2026-09-22** | [GPT-6 Sol / Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/) — `gpt-6-sol`（$2/$10）と `gpt-6-luna`（$0.10/$0.50）が API・ChatGPT Work・Codex で提供開始。 | 公開 / 更新 |
| **2026-09-28** | [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) — `claude-sonnet-5-5`、$2/$10；強制ツール使用は 400 を返す。 | 公開 / 更新 |
| **2026-09-29** | [OpenAI DevDay 2026](https://openai.com/index/devday-2026-recap/) — GPT-6.1 Sol、Dots、ChatGPT Space、Astra Ultrafast、プラグイン/MCP events の更新を発表。 | 公開 / 更新 |
| **2026-09-30** | [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) — 当初は Fairwind Program のサイバー防御者に限定して発表；一般展開の日程は未定。 | 公開 / 更新 |
| **2026-10-01** | [GitHub Copilot computer use](https://github.blog/changelog/2026-10-01-github-copilot-can-now-interact-with-desktop-apps) — Copilot がデスクトップアプリを操作可能に；ローカルサンドボックスは 10月7日に一般提供。 | 公開 / 更新 |
| **2026-10-01** | [Cloudflare Clef](https://huggingface.co/Cloudflare/clef) — Workers AI でガードレール的な判定に使う Apache-2.0 の 27B/9B モデル。 | 公開 / 更新 |
| **2026-10-06** | [Mistral Large 4](https://mistral.ai/news/mistral-large-4) — マルチモーダル MoE のパブリックプレビュー。 | 公開 / 更新 |
| **2026-10-09** | [Qwen-Image-2.1-Turbo](https://github.com/QwenLM/Qwen-Image-2.1) — README は Turbo の重みと Pro/Turbo API をこの日としている。基礎重みは 2026-09-20 に公開。 | 公開 / 更新 |
| **2026-10-07** | [Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5) — 1M コンテキストと effort パラメーターに対応する Claude 小型モデル。 | 公開 / 更新 |
| **2026-10-07** | [Codex CLI v0.161.0](https://github.com/openai/codex/releases/tag/rust-v0.161.0) — GPT-6.1 Sol を同梱の既定モデルにした安定版；以降の alpha ビルドはプレビュー。 | 公開 / 更新 |
| **2026-10-07** | [GitHub Copilot ローカルサンドボックス](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available) — Copilot CLI、Copilot アプリ、VS Code Agent Host セッションで一般提供。 | 公開 / 更新 |
| **2026-10-15** | [Timestral](https://mistral.ai/news/timestral/) — 4 サイズの時系列モデル。パラメーターは 5M–209M。 | 公開 / 更新 |
| **2026-10-17** | [DeepSeek-V4.1-Flash-1017](https://api-docs.deepseek.com/news/news261017) — サイト、アプリ、API で公開されたチェックポイント。重みは Hugging Face。 | 公開 / 更新 |
| **2026-10-20** | [Voxtral Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) — 公開プレビュー。文書は 1 分当たり $0.0035。 | 公開 / 更新 |
| **2026-10-20** | [Cursor Agent SDK](https://cursor.com/changelog/agent-sdk) — 一般提供。エージェントはフォルダで、評価後に Cursor または自前のインフラへデプロイできる。 | 公開 / 更新 |
| **2026-10-22** | [Agent Skills を AAIF へ寄贈](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) — Anthropic がスキルフォルダ標準を Agentic AI Foundation に寄贈。 | プロトコル |
| **2026-10-23** | [Google ADK v2.13.0](https://github.com/google/adk-python/releases/tag/v2.13.0) — `TypesafeClassifier` と `ClassifierNode` を追加。 | 公開 / 更新 |
| **2026-10-26** | [GPT-6.1 Terra](https://developers.openai.com/api/docs/changelog) — 高速な視覚推論とコンピューター操作モデル。272K 入力まで $1/$5。 | 公開 / 更新 |
| **2026-10-26** | [Cline v4.1.26](https://github.com/cline/cline/releases/tag/v4.1.26) — クラウドタスクはローカルモデルとは別に Cline モデルを選べる。 | 公開 / 更新 |
| **2026-10-27** | [OpenViking v0.5.2.1](https://github.com/volcengine/OpenViking/releases/tag/v0.5.2.1) — hotfix は Session メッセージ内の新しい機密値の自動検出を一時的に無効化する。 | 公開 / 更新 |
| **2026-10-27** | [Gemini CLI v0.66.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.66.0) — 安定版。 | 公開 / 更新 |
| **2026-10-29** | [OpenClaw v2026.10.9](https://github.com/openclaw/openclaw/releases/tag/v2026.10.9) と [Codex rust-v0.166.0](https://github.com/openai/codex/releases/tag/rust-v0.166.0)。 | 公開 / 更新 |
| **2026-10-28** | [GitHub Agent Merge](https://github.blog/changelog/2026-10-28-agent-merge-watches-and-fixes-pull-requests-in-the-cloud)、[Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available)、[VS Code 1.144](https://code.visualstudio.com/updates/v1_144)。 | 公開 / 更新 |
| **2026-10-29** | [Mistral Large 4 の重み](https://mistral.ai/news/mistral-large-4-oss/) — Mistral Ecosystem Open Weight License で公開。 | 公開 / 更新 |
| **2026-10-30** | [GPT-6 Rosalind](https://developers.openai.com/api/docs/changelog) — 信頼された組織向けの生物推論モデル。一般 API ではない。 | 公開 / 更新 |
| **2026-10-30** | [LangGraph 1.2.19](https://github.com/langchain-ai/langgraph/releases/tag/1.2.19) — 安定版。`trace_policy` がストリーム中のノード出力を書き換えない。 | 公開 / 更新 |
| **2026-10-30** | [OpenCode v2.2.5](https://github.com/anomalyco/opencode/releases/tag/v2.2.5) — `compaction.buffer` はコンテキスト窓の割合を受け付ける。 | 公開 / 更新 |
| **2026-10-31** | [Claude Code v2.1.316](https://github.com/anthropics/claude-code/releases/tag/v2.1.316) — 安定版。 | 公開 / 更新 |
| **2026-10-31** | [Claude Agent SDK Python v0.2.176](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.176) — Claude CLI 2.1.316 を同梱。 | 公開 / 更新 |
| **2026-11-02** | [Claude message threads beta](https://platform.claude.com/docs/en/release-notes/overview) — 長いエージェントループを小さな Messages API リクエストに分割し、最初のトークンまでの時間を短縮。 | 公開 / 更新 |
| **2026-11-04** | [GPT-Image-2.6 Sunburst / Flare](https://developers.openai.com/api/docs/changelog) と [Browserbase Navigation Policies](https://www.browserbase.com/changelog/navigation-policies) — 画像モデルに SVG とアニメーション GIF 出力、ブラウザエージェントにドメイン許可・遮断ポリシー。 | 公開 / 更新 |
| **2026-11-05** | [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) — Daybreak 経由で提供される制限付きサイバーセキュリティモデル。 | 公開 / 更新 |
| **2026-11-05** | [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) — Apache-2.0 のネイティブマルチモーダル疎 MoE（総 594B / 稼働 17B）。 | 公開 / 更新 |
| **2026-11-09** | [Claude Fable 5.2 / Mythos 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) — 1M コンテキスト、100万トークンあたり $8/$40、常時オンの適応型思考、thinking ブロック再利用の厳格化。 | 公開 / 更新 |
| **2026-11-09** | [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) — ByteDance Seed の画像生成・多段階編集モデル。 | 公開 / 更新 |
| **2026-11-10** | [Gemini 4 Carbon 一般提供](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)と [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) — 長期エージェント作業向けフロンティアモデルと、200 以上のタスク評価およびメルセデス・ベンツ／Apollo 2 工場実証を経た最新 VLA モデル。 | 公開 / 更新 |
| **2026-11-11** | [Gemini Decision 1](https://aistudio.google.com/docs/decisions-api)、[ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/)、[MCP 予測可能なリリースサイクル](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/)、[Google A2UI 1.0](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/)、[Zyphra ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) — 出力トークンゼロの Decisions API、Baidu の 280B/14B Apache-2.0 MoE、MCP 仕様の定期リリース化（次回目標 `2027-03-30`）、Apache-2.0 生成 UI プロトコル、43 言語軽量 TTS。 | 公開 / 更新 |
| **2026-11-12** | [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) と [セルフホスト型 Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) — 均一 $1.50/$7.50 の Gemini 層；Anthropic のエージェントを顧客インフラで実行可能に。 | 公開 / 更新 |
| **2026-11-13** | [DeepSeek アプリケーション API](https://api-docs.deepseek.com/updates/) と [OpenCode 2.3](https://opencode.ai/changelog) — DeepSeek が検索・ファイル・OCR・ASR・TTS API を公開；OpenCode はサブエージェントを非同期化。 | 公開 / 更新 |
| **2026-11-16** | [Qwen4-Max](https://www.alibabagroup.com/en-US/document-2060139246777270272) — 2.4T パラメータのスパース MoE、71B アクティブ、ネイティブ視覚、1M トークンコンテキスト。 | 公開 / 更新 |
| **2026-11-17** | [GPT-6.2 Astra と GPT-6.2 Sol](https://developers.openai.com/api/docs/changelog) — フロンティア層と日常層、100万入力/出力トークンあたり $8/$40 と $2/$10。 | 公開 / 更新 |
| **2026-11-17** | [OpenHands Teams](https://www.openhands.dev/blog/introducing-openhands-teams) — チーム向けのセルフサーブ自動化ソフトウェア開発ワークフロー。 | 公開 / 更新 |
| **2026-11-18** | [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) と [Microsoft Foundry Ignite のエージェント更新](https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/) — $3/$15 の Gemini 層；Foundry はマネージド Copilot harness と GA のブラウザ自動化を追加。 | 公開 / 更新 |
| **2026-11-19** | [GPT-Live-1.1](https://developers.openai.com/api/docs/changelog)、[Devin Bots](https://docs.devin.ai/release-notes)、[OpenClaw v2026.11.6](https://github.com/openclaw/openclaw/releases/tag/v2026.11.6)、[grok-build-0.1 の提供終了](https://docs.grok.com/developers/release-notes)。 | 公開 / 更新 |
| **2026-11-19** | [Genie 4 GA](https://aistudio.google.com/docs/models/genie-4) と [Gemini API ツール検索プレビュー](https://aistudio.google.com/docs/changelog) — WebRTC/WebSockets 経由のリアルタイム対話型 24 fps ワールド生成と 48 kHz ステレオ音声。 | 公開 / 更新 |
| **2026-11-20** | [OpenAI Agents SDK v1.0.0-alpha.1](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.1)、[Codex CLI rust-v0.171.0](https://github.com/openai/codex/releases/tag/rust-v0.171.0)、[Microsoft AutoGen のアーカイブ](https://github.com/microsoft/autogen)。 | 公開 / 更新 |
| **2026-11-20** | [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) — Apache-2.0 のノート PC 規模 26.4B/3.4B ループ型 MoE Transformer。 | 公開 / 更新 |
| **2026-11-20** | [Anthropic が Nasdaq IPO を完了](https://www.anthropic.com/news/ipo-close) — クラス A 普通株式 11.27 億株を 1 株 $83.00 で発行（11 月 18 日に価格決定）。 | 業界 |
| **2026-11-21** | [FastMCP v4.2.4](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.4) — OAuth プロキシの競合状態を修正。同じ認可コードやリフレッシュトークンが二重に交換され得た（GHSA-78c8-3jhx-5mg7）。 | 公開 / 更新 |
| **2026-11-23** | [AWS WAF AI Security GA](https://docs.aws.amazon.com/waf/latest/developerguide/waf-ai-security.html)（`AWSManagedRulesAISecurityRuleSet`）および [Claude Opus 4.5 非推奨化](https://platform.claude.com/docs/en/about-claude/model-deprecations)（2027-01-22 終了予定）— WAF が LLM・MCP・A2A 1.0 トラフィックを検査；Opus 4.5 が非推奨期間へ。 | セキュリティ |
| **2026-11-23** | [OpenAI Agents SDK v1.0.0-alpha.2](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.2) — Responses または Codex 上で、ワーカーをまたいで会話と承認待ちを再開可能。ツール実行フックと任意の Runner テキスト秘匿化を追加。 | 公開 / 更新 |
| **2026-11-24** | [OpenAI 医療モデル構成](https://developers.openai.com/api/docs/changelog) — Responses API に GPT-6.2 Astra/Sol と GPT-6 Astra/6.1 Sol 向けの臨床ハーネス構成を追加。Web 検索は専用の医学ソース索引に限定。chat-latest スナップショットも更新。 | 公開 / 更新 |
| **2026-11-24** | [Skills over MCP ベータと Tasks/Elicitation GA](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) および [Sakana AI 応用研究ラボ](https://sakana.ai/applied-research-lab/) — Anthropic が MCP 2 周年で MCP 経由のスキル配信を発表；Sakana が東京に応用研究ラボを開設。 | 公開 / 更新 |
| **2026-11-25** | [FastMCP v4.2.6](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.6) と [Cloudflare Search for Agents](https://blog.cloudflare.com/search-for-agents/) — クライアント側で動作する実験的 CodeModeClient メタツール、および Cloudflare のワンクリック `/.well-known/search` Markdown API（`GET` + HTTP `QUERY`）。 | 公開 / 更新 |
| **2026-11-26** | [browser-use 1.0.9](https://github.com/browser-use/browser-use/releases/tag/1.0.9) — rotate_proxy() でクラウドブラウザの出口 IP を変更しつつ、タブ・Cookie・ログインを維持。単一国向けサイトではその国の出口で再試行。 | 公開 / 更新 |
| **2026-11-28** | [DeepSeek Harness dsh-v0.2.3-alpha.3](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.3-alpha.3) — プレリリース。実験的な音声入力、読み上げ、Office プレビュー、IM プラグインを追加。 | 公開 / 更新 |
| **2026-11-30** | [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/)、[Seed Audio 1.5](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)、[MolmoWeb2](https://huggingface.co/allenai/molmoweb2_9B)、[Amazon Chronos-3](https://huggingface.co/amazon/chronos-3-large)。 | 公開 / 更新 |
| **2026-11-30** | [Claude Sonnet 4.5 終了および Opus 4.8 Fast モード廃止](https://platform.claude.com/docs/en/release-notes/overview) — `claude-sonnet-4-5` が Anthropic 運営基盤で終了（提携クラウドは別日程）；`claude-opus-4-8` から `speed: "fast"` を削除。 | 非推奨 |
| **2026-12-01** | [OpenAI Agents SDK v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) — 安定版。圧縮ラッパーのストアが上限を適用するときセッション窓をクリアする。 | 公開 / 更新 |
| **2026-12-01** | [Gemini 4 Carbon $4/$20 と Argon 非推奨化](https://aistudio.google.com/docs/changelog)（Argon は 12/15 に Carbon へ転送；2.5 Pro/Flash の自動転送開始）、[MedGemma 2 重み](https://huggingface.co/google/medgemma-2-26B-A4B-it)、[Bedrock 版 Claude Managed Agents（Beta）](https://platform.claude.com/docs/en/release-notes/overview)、[gpt-live-1 非推奨告知](https://developers.openai.com/api/docs/deprecations)（2027-06-01 停止）。 | 公開 / 更新 |
| **2026-12-01** | [InfiX-V1-base](https://huggingface.co/InfiX-ai/InfiX-V1-base)（MIT 209B/14B ベースチェックポイント）および [RoboEscape](https://arxiv.org/abs/2612.02012)（Apache-2.0 の 100 レベルロボット脱出ベンチマーク）。 | 公開 / 更新 |
| **2026-12-01** | AWS re:Invent 2026 発表群：[Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)（1.1T/55B 公開重み MoE、Bedrock $1/$3）、[AWS Greenlight プレビュー](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents)、[Strands Box](https://github.com/strands-agents/box)、[AWS Continuum](https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents)、[AWS Context GA](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation)、[Bedrock Gateway とスマートルーティング](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)、[Amazon EC2 P7 UltraServers での NVIDIA Vera Rubin GA](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/)；同日 [英国 AISI *Zero Energy* サイバー演習評価](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)（`GPT-6 Astra`＆`GPT-6.2 Astra` がセーフガード無効条件で全勝）、[Baidu Unlimited SVG](https://github.com/baidu/Unlimited-SVG)、[MSRA Freehand](https://github.com/microsoft/FreeHand)。 | 公開 / 更新 |
| **2026-12-01** | GTC ワシントン D.C.：[NVIDIA Nemotron 4 ロードマップ＆Nemotron 3.5 Decision](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)（Nemotron 4 Super は 2027 年初頭予定）と [NVIDIA Model Risk Bench](https://blogs.nvidia.com/blog/open-model-risk-management-framework/)（Microsoft・Open Secure AI Alliance 参加）；同日 [OpenAI mcpfs](https://github.com/openai/mcpfs) 開発者デモおよび [Qoder CN 0.6.1](https://qoder.com.cn/qoder)。 | 公開 / 更新 |
| **2026-12-02** | [Gemini 4 Live / Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) — AI Studio と Gemini Live API の音声対話、および 70 以上の言語のリアルタイム翻訳。 | 公開 / 更新 |
| **2026-12-02** | [OpenAI Go SDK v4.0.0](https://github.com/openai/openai-go/releases/tag/v4.0.0)、[Codex の GPT-5.6 Sol/Terra ピッカー除外](https://developers.openai.com/codex/models.md)（2026-12-23 自動切替；API 停止ではない）、[9 社 NIST PQC 移行共同声明](https://openai.com/index/joint-statement-post-quantum-cryptography/)（[Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)：Amazon・Anthropic・Apple・Cloudflare・Google・Meta・Microsoft・OpenAI・Oracle）、[EmbodiVerse](https://arxiv.org/abs/2612.04362)（1,000 タスク・143 身体ベンチマーク、学術限定ライセンス）。 | 公開 / 更新 |
| **2026-12-02** | [Molmo3-8B](https://allenai.org/blog/molmo3)、[browser-use 1.0.11](https://github.com/browser-use/browser-use/releases/tag/1.0.11)、[AWS AI Factories オンプレミス Claude/OpenAI](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/)、[OpenAI ChatGPT Dots の Plus ＆ EEA/英国/スイス GA](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) — Ai2 のオープン 3D／身体性 VLM、Browser Use 1.x CLI/MCP、Bedrock オンプレミス推論、ChatGPT Dots 世界拡大。 | 公開 / 更新 |
| **2026-12-02** | [英国 AISI『AI 可監視性の証拠と動向』](https://www.aisi.gov.uk/research/evidence-trends-in-ai-monitorability)（エージェント監視可能性の特性が想定以上に弱体化）および [FantasticML](https://arxiv.org/abs/2612.03329)（48 課題の専門家検証済みフロンティア ML 研究ベンチマーク）。 | 研究 / ベンチマーク |
| **2026-12-03** | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)、[MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)、[Sarashina3.2v nano thinking](https://www.sbintuitions.co.jp/blog/entry/2026/12/03/123347)、[Microsoft MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/)、[Upstage Solar Mini 4.5 GA](https://www.upstage.ai/blog/en/solar-mini-4-5)、[PaddleOCR-VL-1.8 / v3.8.0](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8) — 公開重み MoE、日本語マルチモーダル思考モデル、$0.10/時間音声認識、Solar Mini 4.5 API、0.9B OCR パーサー。 | 公開 / 更新 |
| **2026-12-03** | [Hy-Embodied-Apexio-1.0](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0) — Tencent の階層型身体性アーキテクチャ（Apache-2.0 コード／PerAction 重み＋混合ライセンスチェックポイント）。 | 公開 / 更新 |
| **2026-12-03** | [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1)、[Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/omni)、[Gemini 会話中システム指示](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)、[新規 Copilot MCP コネクタ 17 件](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/)、[Anthropic Terraform プロバイダー（Beta）](https://platform.claude.com/docs/en/release-notes/overview)、[米国司法省スーパーインテリジェンス・タスクフォース企業コンプライアンス指針](https://www.justice.gov/opa/pr/department-justice-super-intelligence-task-force-issues-guidance-corporate-compliance)、[ニューヨーク州金融サービス局（NYDFS）消費者向けエージェンティック AI RFI](https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-Request-for-Information-Regarding-Consumer-Facing-Agentic-AI)（意見締切 2027-02-16）。 | 公開 / 政策 |
| **2026-12-04** | [FastMCP v4.2.7](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7)、[MCP C# SDK v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)、[OpenAI Agents SDK v1.0.0-alpha.4](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4) — イベントストリーム、.NET MCP 更新、JSON Schema による最終回答検証。 | 公開 / 更新 |
| **2026-12-04** | [Ash (Multiverse Computing)](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) — CompactifAI 圧縮の 1.51B/1.46B ロボティクス重み（年商制限ライセンス・シミュレーション評価）。 | 公開 / 更新 |
| **2026-12-04** | [MiniMax M4](https://www.minimax.io/blog/m4)、[Xing4.1-Preview](https://huggingface.co/XingChen-AGI/Xing4.1-Preview)、[Cohere Transcribe 2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)、[Microsoft Sico / Sico-GUI](https://github.com/microsoft/Sico)、[FLUNG 8B](https://huggingface.co/black-forest-labs/flung-8b)、[Gemini 4 SSD 暗黙キャッシュ](https://aistudio.google.com/docs/changelog)。 | 公開 / 更新 |
| **2026-12-05** | [DSH Quickfind v0.5.2](https://github.com/Herdeny/dsh-quickfind/releases/tag/v0.5.2) — DeepSeek Harness 向け MIT の端末内チャット検索プラグイン。未検証として掲載。確認時 1 star。 | 公開 / 更新 |
| **2026-12-05** | [Anthropic–OpenAI 暗号共同声明](https://www.anthropic.com/news/joint-statement-cryptography)および [MCP Reference Servers v2.7.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0) — 最先端ラボが非 PQC 暗号の弱点を開示（12 月 2 日の PQC 声明に続く発表）；MCP 参照サーバーは 32 件のセキュリティアドバイザリ（重大 5）を修正。 | セキュリティ |
| **2026-12-06** | [OpenAI Java SDK v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0)（Kotlin 2.3 以上必須・終了 API バインディング削除の破壊的メジャー版）および [Qwen Audio Agent v2.2.0](https://github.com/QwenAudio/qwen-audio-agent/releases/tag/v2.2.0)（GPT Live・Qwen Audio 3.1 Live バックエンド追加）。 | 公開 / 更新 |
| **2026-12-07** | [MiniMax MFlashKV](https://github.com/MiniMax-AI/MFlashKV)（MIT SSD KV キャッシュ）および [HappyWan](https://docs.qwencloud.com/models/happywan) の QwenCloud API 掲載。 | 公開 / 更新 |
| **2026-12-07** | [Cursor / Grok Build マルチプレイヤー @Build エージェント](https://cursor.com/changelog)、[Claude Code v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339)、[Gemini CLI v0.72.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.72.1)、[OpenAI Agents SDK v1.0.0-alpha.5](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5)。 | 公開 / 更新 |
| **2026-12-07** | [GitHub Copilot Fusion GA](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/)、[Devin Red Teaming GA](https://devin.ai/blog/red-teaming)、[Interoperable Context イニシアチブ](https://interoperable-context.org/letter)（OpenAI・Microsoft・NVIDIA・Notion）、[Meta Muse パーソナル AI エージェント EU 展開](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)、[DejaVuBench プレプリント](https://arxiv.org/abs/2612.10884)。 | 公開 / 更新 |
| **2026-12-08** | [Hermes Agent v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)、[OpenClaw v2026.12.5](https://github.com/openclaw/openclaw/releases/tag/v2026.12.5)、[OpenHands v1.51.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.51.0)、[OpenCode v2.4.6](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)、[MCP TypeScript SDK v2.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.5.0)、[Claude Sonnet 4.6 のコンシューマ選択除外](https://support.claude.com/en/articles/18537562-claude-sonnet-4-6-is-leaving-the-model-selector)（[OpenAI の 12/11 gpt-5/o3 API 停止](https://developers.openai.com/api/docs/deprecations)を控えた更新）。 | 公開 / 更新 |
| **2026-12-08** | [Nano Banana 3 GA](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3)（$0.0336/1K–$0.3402/8K）、[Claude 暗号解読セーフガード](https://claude.com/changelog/cyber-safeguards-cryptanalysis)、[OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai/2026)、[Niantic Spatial Vega](https://www.nianticspatial.com/blog/vega)、[NeurIPS 2026 最優秀論文 Nemotron-Cascade](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)、[Microsoft Agent Framework Python 1.27.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) と [.NET A2A RC](https://devblogs.microsoft.com/agent-framework/a2a-agent-for-net-reaches-release-candidate/)、[A2A Python SDK v1.4.1](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1)、[Claude Tag in Slack GA](https://claude.com/changelog/claude-tag-in-slack-is-generally-available)、[ChatGPT dots メール対応](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)、[PLaMo 3 Translate 8B API](https://www.preferred.jp/ja/news/1858)。 | 公開 / 更新 |
| **2026-12-08** | [Meta Muse Ember 1.1](https://dev.meta.ai/docs/muse-ember)（Meta API GA、12/8〜12/15 無料、標準 $0.07/$0.35；[Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) プレビュー）、[Workload Authorization Grant (WAG)](https://claude.com/resources/articles/workload-authorization-grant) と [Claude 一元管理 GA](https://platform.claude.com/docs/en/release-notes/overview)、[Canva Cora](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)、[Claude 向け QuickBooks](https://investors.intuit.com/news-events/press-releases/detail/1336/intuit-and-anthropic-announce-quickbooks-in-claude-frontier-ai-meets-the-trusted-financial-platform-behind-millions-of-businesses)、[Formal](https://www.formal.ai/)（シリーズ A 3,500 万ドル）、[Immuta Agentic Data Access](https://documentation.immuta.com/saas/agentic-access/introduction-1)。 | 公開 / 更新 |
| **2026-12-08** | [Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8)、[HABIT](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)（NeurIPS 2026 準賞）、[Kaggle BenchCAD 2.1 Core](https://benchcad.com/blog/benchcad-2-1.html)、[Qwen-Audio-3.1 / Qwen-Image-3.0-Pro / Qwen3.7-Text-Embedding](https://docs.qwencloud.com/changelog/models)、[Lyria RealTime 非推奨化](https://ai.google.dev/gemini-api/docs/changelog)（2026-12-15 終了）、[Claude Code v2.1.340](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)、[Gemini CLI v0.73.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.73.0)、[LangGraph 1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)（Python 3.10 終了）、[CrewAI 1.15.51](https://github.com/crewAIInc/crewAI/releases/tag/1.15.51)、[Agno v3.3.2](https://github.com/agno-agi/agno/releases/tag/v3.3.2)、[Browser Use 1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)。 | 公開 / 更新 |
| **2026-12-08** | [Magenta RealTime 3](https://magenta.withgoogle.com/magenta-realtime-3)（2.3B 生伴奏、Apache-2.0 コード / CC BY 4.0 重み）、[Ai2 SPECTER3](https://huggingface.co/blog/allenai/specter3)（Apache-2.0 学術埋め込み）、[Ling-3.2-flash](https://huggingface.co/inclusionAI/Ling-3.2-flash)（Ant Group の MIT 560B/25B ネイティブ・マルチモーダル MoE）、[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)（Apache-2.0 Looped Transformer）、[Anthropic *Unhobbling Agent Harnesses*](https://claude.dev/blog/unhobbling-agent-harnesses/)、[OpenAI Go SDK v4.4.0](https://github.com/openai/openai-go/releases/tag/v4.4.0)、[Microsoft "AI Safety Can't Wait"](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) 政策白書、[World Labs Atlas](https://worldlabs.ai/blog/atlas-paper)（14B 世界モデル技術報告；コード・重みは 2027 年初頭予定・ライセンス未公開）、[MiniMax Code 技術報告](https://arxiv.org/abs/2612.13801)。 | 公開 / 更新 |
| **2026-12-09** | [Pydantic AI v2.80.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0)（高深刻度 `CVE-2026-148141` を含む 4 件のセキュリティ修正）、[Codex CLI rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0)、[OpenCode v2.5.0](https://github.com/anomalyco/opencode/releases/tag/v2.5.0)、[OpenClaw v2026.12.6](https://github.com/openclaw/openclaw/releases/tag/v2026.12.6)、[OpenAI Agents SDK v1.0.0-alpha.6](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6)、[Sakana AI AutoSim](https://pub.sakana.ai/autosim/)、[Open Vetta v0.6.46](https://github.com/openvetta/open-vetta/releases/tag/v0.6.46)。 | 公開 / 更新 |
| **2026-12-09** | [Google Workspace Gemini Agent と Minis](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace)、[Claude Security Center GA](https://claude.com/changelog/security-center-is-generally-available)・[プラットフォーム非同期ツール / Explore ベータ](https://platform.claude.com/docs/en/release-notes/overview)（単独の `claude.ai/design` は [2026-12-14 閉鎖済み](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)、Claude Science アプリは 12/16・1/8 閉鎖）、[英国 AISI Kimi K3.1 Pro 対 Mythos 5 サイバーレンジ評価](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges)、[Claude Code v2.1.341](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)、[OpenAI Agents SDK v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0)、[OpenCode v2.5.1](https://github.com/anomalyco/opencode/releases/tag/v2.5.1)、[FastMCP v4.2.8](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.8)（プロキシトークン修正）、[Google ADK v2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1)、[Mastra 1.88.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.88.0)（Railway サンドボックス削除）、[Copilot SDK v2.0.11](https://github.com/github/copilot-sdk/releases/tag/v2.0.11)、[Vercel ai@7.1.4](https://github.com/vercel/ai/releases/tag/ai%407.1.4)、[gemini-api-cli v0.7.0](https://github.com/google-gemini/gemini-api-cli/releases/tag/v0.7.0)、[AgentPhone](https://agentphone.ai)、[Concept Operator](https://concept.dev)、[Theta](https://github.com/weightspacelabs/theta)、[Sophon-Realtime v2](https://github.com/adventists-ai/sophon-realtime/releases/tag/v2.0.0)、[AmphionLive](https://github.com/AmphionTeam/AmphionLive)、[AI4Sci-Bench](https://arxiv.org/abs/2612.13502)、[RSI-Exam 1.0](https://github.com/aiming-lab/RSI-Exam)、および [OpenAI 2027 年 API 停止予定](https://developers.openai.com/api/docs/deprecations)（TTS 1/6・GPT-4o/4.1 1/14・Whisper/文字起こし 2/26）。 | 公開 / 更新 |
| **2026-12-09** | [Google AI Ultra サードパーティコーディングエージェント・パイロット](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)（2027-01-09 まで、7 社連携）、[Gemini Agent マルチモデル拡張](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)（管理者オプトインで Claude Opus/Sonnet 5.5 対応、翌週 OpenAI プレビュー）、[FLUX 3.1 Video](https://bfl.ai/blog/flux-3-1-video)、[Ideogram 4.6 Dev 公開重み](https://ideogram.ai/models/4.6-dev/)、[Qwen-SVG](https://qwen.ai/blog?id=qwen-svg)（[arXiv:2612.15631](https://arxiv.org/abs/2612.15631)、CodeAudio 研究報告・サンプルのみ、重み・コード・API なし）、[Exa 5 億ドルシリーズ D](https://exa.ai/blog/announcing-series-d)（評価額 70 億ドル）、[Grok Bot v1.10.0](https://grok.com/product/bot/changelog#v1.10.0)、[Unified Claude CMEK GA](https://claude.com/changelog/unified-claude-works-with-cmek)、[OpenClaw v2026.12.7](https://github.com/openclaw/openclaw/releases/tag/v2026.12.7)、[OpenAI Java SDK v5.0.1](https://github.com/openai/openai-java/releases/tag/v5.0.1)、[GitHub Copilot コードレビュー重要度フィルター GA](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/)・[Office キャンバスプレビュー](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/)、[OpenAI 2026年7月クエリ電力・水消費ノート](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)（中央値 0.33 Wh / 平均 2.9 Wh / 拠点水中央値 0.002 mL）、[Mazda × Codex 内 Astra シミュレーション事例](https://openai.com/index/mazda-openai-automotive-design-astra/)、および [Anthropic 事前学習ミスアライメント研究ノート](https://alignment.anthropic.com/2026/pretraining-misalignment/)。 | 公開 / 更新 |
| **2026-12-10** | [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview)（リサーチプレビュー終了；Team は 12/17 自動有効化）、[Gemini Transcribe 1](https://aistudio.google.com/docs/models/gemini-transcribe-1) & [Transcribe Live 1](https://aistudio.google.com/docs/models/gemini-transcribe-live-1) GA、[AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)（1.5 億件超の非商用予測＋Antigravity Science Skill）、[QVAC TranscribePsy2](https://qvac.tether.io/blog/on-device-speech-recognition-transcribepsy2)、[Mastra @mastra/core@1.89.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.89.0)、[LangGraph 1.3.2](https://github.com/langchain-ai/langgraph/releases/tag/1.3.2)、[Codex CLI rust-v0.176.0](https://github.com/openai/codex/releases/tag/rust-v0.176.0)、[OpenHands v1.52.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.52.0)、[goose v1.63.0](https://github.com/aaif-goose/goose/releases/tag/v1.63.0)、[LiveKit Agents 1.9.2](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.2)、[Qoder CN 0.6.8](https://changelog.qoder.cn/app)、`gemini-omni-1.1-flash` の `1.2-flash` 自動転送、および [QwenCloud `decision-model-preview`](https://docs.qwencloud.com/changelog/model-deprecations/decision-model-preview)（2026-12-14）・[Kimi K2.6 / K2.7 Code](https://platform.kimi.com/docs/models)（2026 年 12 月末）API 終了予定。 | 公開 / 更新 |
| **2026-12-10** | [Anthropic アライメント＆AI 研究開発リスク報告書更新](https://www.anthropic.com/news/risk-report-updates)（内部「Model 7」自動 AI R&D リスク `low`→`uncertain`）・[ワーキングペーパー No. 2026-04](https://www.anthropic.com/research/working-papers/2026-04)、[GitHub Copilot プログラマティックツール呼び出しプレビュー](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) / [画像生成 GA](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/) / [Issue Artifacts GA](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) / [GitHub Desktop 4.0](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/)、[Claude Code v2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)＆[Agent SDK TS v0.3.345](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.345) / [Python v0.2.191](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.191)、[OpenClaw v2026.12.8](https://github.com/openclaw/openclaw/releases/tag/v2026.12.8)、[SenseNova-Realita V1.0](https://github.com/OpenSenseNova/SenseNova-Realita)、[Ai2 次期 Olmo 72.6B/4.1B MoE NeurIPS プレビュー](https://allenai.org/blog/google-cloud-neurips)（重み未公開）。 | 公開 / 更新 |
| **2026-12-09** | [Tencent WeMM-Embedding-Omni](https://arxiv.org/abs/2612.15097)（0.9B〜35B-A3B の Apache-2.0 オムニモーダル埋め込みモデル群）および [Encore Cloud SDK](https://encore.dev/blog/introducing-cloud-sdk)（コーディングエージェント向け MPL-2.0 Cloud SDK＋600 万ユーロ Seed+）。 | 公開 / 更新 |
| **2026-12-10** | [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333)（Meta FAIR・スタンフォード・UC バークレー・プリンストン AI 研究ベンチマーク、最高 3.4% pass@1）、[CoffeeBench v2](https://github.com/SakanaAI/CoffeeBench)（Sakana AI × KPMG AZSA LLC NeurIPS 2026 KPI 圧力トラック）、[Steelman Labs Dexter-1 0.8B](https://github.com/Steelman-Labs/dexter)（Apache-2.0 コンピュータ操作 VLA）、[Latent Labs Latent-X3](https://www.latentlabs.com/latent-x3/)、[ZAYA1.5-8B-Diffusion](https://www.zyphra.com/our-work/zaya1.5-8b-diffusion)（Apache-2.0 8.8B/1.3B 拡散 LM）、[LingSante-3.1-flash](https://arxiv.org/abs/2612.16318)（Ant Group MIT 560B/25B 医療 MoE、研究・評価限定）、[Grafana O11y-1 Flash](https://huggingface.co/grafanalabs/o11y-1-flash)＆[Gavel-1 Flash/Nano](https://huggingface.co/grafanalabs/gavel-1-flash)（Apache-2.0 オブザーバビリティ＆判定モデル）、[AWS Security Architect Agent (SA3)](https://github.com/awslabs/security-architect-agent)（Apache-2.0 MCP サーバー）、[Runlayer 9,000 万ドル Series B](https://www.prnewswire.com/news-releases/runlayer-the-control-layer-for-enterprise-ai-raises-90-million-series-b-302963272.html)、[Arcjet エージェントガバナンススイート](https://www.prnewswire.com/news-releases/arcjet-announces-local-first-shadow-ai-discovery-mcp-server-governance-and-personal-agent-identification-functionality-302963371.html)、[Conduct 1 億ドル Series B](https://conduct.ai/blog/conduct-raises-100-million)（評価額 13.5 億ドル）、[Perplexity Agent API ブラウザツール GA](https://docs.perplexity.ai/docs/agent-api/tools/browser)、[Qwen Code v0.29.9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.9)。 | 公開 / 資金調達 |
| **2026-12-10** | [Google SynthID Detector（C2PA）＆ Cloud Verify AI API](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/)（Verify AI 画像 GA・許可リスト制）、[英国 AISI 自主的技術ベストプラクティス初版](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices)、および [PyRUA-Coder 1.0](https://arxiv.org/abs/2612.17172)（北京大学 DAGroup 27B シミュレーション学習ロボットエージェント；Apache-2.0 コード、v1.0 重み未公開）。 | 公開 / ガバナンス |
| **2026-12-10** | [オーストラリアで Meta Muse for Small Business 一般提供](https://about.fb.com/news/2026/12/muse-for-small-business-launches-in-australia/)、[Kimi Code CLI 2.10.0＆Desktop 1.7.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.0)、[The Anthropic Institute『Your thoughts on AI』](https://institute.anthropic.com/your-thoughts-on-ai/analysis/)（490,074 件対話・187,098 件公開）、[Hugging Face Container Repos（`cr.hf.co`）](https://huggingface.co/docs/hub/containers)、[World Mechanics 3,000 万ドルプレシード](https://worldmechanics.ai/blog/letter-from-our-ceo/)（12/9）、[ABot-World 0.5](https://arxiv.org/abs/2612.05986)（12/3）、[RSI-Compass](https://arxiv.org/abs/2612.18769)（12/11）。 | 公開 / 研究 |
| **2026-12-11** | [MCP Reference Servers v2.8.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0)（セキュリティ修正 `GHSA-hv7x-73r7-c6pf`/`3xw7-4r9f-3qf8`/`xchx-7969-4mm4`）、[Codex CLI rust-v0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3)（既定 GPT-6.3 Astra＋Bedrock/Vertex）、[OpenHands v1.53.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.53.0)、[Hermes Agent v1.0.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.2)、[OpenClaw v2026.12.9](https://github.com/openclaw/openclaw/releases/tag/v2026.12.9)、OpenAI `gpt-5*` / `o3` / `o3-pro` API 停止（[models/all](https://developers.openai.com/api/docs/models/all) は `Shut down` 表示、[非推奨一覧](https://developers.openai.com/api/docs/deprecations)は `Deprecated` 表示維持）、および [ChatGPT Advanced / Standard Voice 終了](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt)（Live / GPT-Live へ既定移行；ライブ映像・画面共有と読み上げの例外あり）・[Custom GPTs 終了](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)（FedRAMP・承認済み Enterprise 猶予は 2027-02-28 まで；プラグインへ移行、カスタム Actions は非移行）。 | 公開 / 非推奨 |
| **2026-12-11** | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)（旗艦 $8/$40、1.05M コンテキスト、ネイティブ音声・動画、Persistent モードベータ、ChatGPT 3 倍枠、API 25% 高速化）＋[医療モデル構成＆テキスト透かし Admin API](https://developers.openai.com/api/docs/changelog)、[Claude Compliance API プロジェクト削除](https://platform.claude.com/docs/en/release-notes/overview)、[Grok Bot v1.11.1](https://grok.com/product/bot/changelog#v1.11.1)（macOS Point and Chat）、[Inkling 2 Mini Base](https://thinkingmachines.ai/news/inkling-2-mini-base/)（Apache-2.0 ベース重み）、[Preferred Networks 12/11 不正アクセス第1報](https://www.preferred.jp/ja/news/pr20261211)（Preloca・Preferred Computing Platform 緊急停止）、[Gemini 4 キャッシュ書込課金予告](https://aistudio.google.com/docs/caching)（2027-01-12 より 1.25× 書込・最小 5 分 TTL）、[Claude Cowork Dispatch 終了](https://claude.com/changelog/dispatch-is-now-retired)＆[Claude ステータスページのリクエスト成功率計測](https://claude.com/changelog/status-page-uptime-from-requests)、[Literal Labs Whittle 9B](https://huggingface.co/literal-labs/whittle-9b)（非商用三値 9B VLM）、[Sakana AI × 日立戦略的アライアンス](https://sakana.ai/hitachi-sakanaai/)、[Qwen Open Computer Use v0.31.0](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.31.0)、[Claude Code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)、[Copilot CLI v1.0.125](https://github.com/github/copilot-cli/releases/tag/v1.0.125)、[Copilot SDK v2.0.12](https://github.com/github/copilot-sdk/releases/tag/v2.0.12)、[Pydantic AI v2.81.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0)、[CrewAI 1.15.52](https://github.com/crewAIInc/crewAI/releases/tag/1.15.52)、[Agno v3.3.3](https://github.com/agno-agi/agno/releases/tag/v3.3.3)、[LangGraph CLI 0.5.1](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.1)。 | 公開 / 非推奨 |
| **2026-12-11** | [Cloudflare Clef 2](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)（`@cf/cloudflare/clef-2`、Apache-2.0 Qwen4-35B-A3B MoE 判定モデル、$0.24/1M 入力・最大 32 画像）、[ACE Music V1 Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)（ローカル楽曲生成；Apache-2.0 コード／非 OSI コミュニティ重み規約）、[Dify 1.21.0](https://github.com/langgenius/dify/releases/tag/1.21.0)（内蔵 MCP サーバー・BYOA/A2A 1.0・破壊的 `DIFY_AGENT_API_TOKEN`）、[Coze（扣子）→ TRAE 轻量版 リブランド](https://docs.coze.cn/coze-brand-upgrade-for-team)（`coze.cn` → `lite.trae.cn`、2027-01-07 転送終了）、および [ホワイトハウス NSPM『スーパーインテリジェンス時代の米国サイバーセキュリティ強化』](https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence/)（連邦 IT/OT 60/120 日是正）。 | 公開 / 政策 |
| **2026-12-12** | [Codex CLI rust-v0.177.4](https://github.com/openai/codex/releases/tag/rust-v0.177.4)、[OpenClaw v2026.12.10](https://github.com/openclaw/openclaw/releases/tag/v2026.12.10)（`/think persistent`＆ChatGPT サブスクでの Astra 対応）、[Hermes Agent v1.0.3](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.3)、[OpenHands v1.54.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0)（ACP SDK プロバイダー・既定会話予算）、[LangGraph 1.3.3](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3)（v3 イベントストリーム非推奨化）、[FastMCP v4.2.9](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.9)（ループバック HTTP 421 防御・発行者キー付きタスクスコープ）、[Qwen Code v0.29.10](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.10)、[DeepInfer ModelScope ダウンロード対応](https://github.com/deepseek-ai/DeepInfer)、[Aleph Alpha Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)（Apache-2.0 11.9B/0.65B 研究用 MoE）。 | 公開 / 更新 |
| **2026-12-12** | [GitHub Copilot 判定モデル（パブリックプレビュー）](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/)（`decisions.ask` RPC＆ヘッドレス `copilot -p --decision`）、[Vercel ai@7.1.5](https://github.com/vercel/ai/releases/tag/ai%407.1.5)、および [FastMCP v3.4.15](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15)（3.x 認証付きプロキシ `Authorization` ヘッダー修正バックポート）。 | 公開 / 更新 |
| **2026-12-12** | [OpenAI `openai/math` 12 月 12 日更新](https://github.com/openai/math)（超越数・ディオファントス予想・Dedekind ゼータ関数拡張リーマン予想など草稿 12 本追加；非公開内部モデルによる計 748 本、約 42% Lean 形式化、査読未了）。 | 研究 |
| **2026-12-13** | [Qwen Code v0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)（`qwen serve` ACP 子プロセス分散・128 同時セッション・worktree サブセッション）、[LiteLLM v1.113.4](https://github.com/BerriAI/litellm/releases/tag/v1.113.4)、[deepagents-code 0.2.24](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.24)、[Claude Code VS Code ターミナル＆タブ読み取り](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)、および [MiniMax M Plan への DeepSeek V4.1 Flash 追加](https://platform.minimax.io/docs/m-plan/token-plan-notice)（旧 Token Plan 新規購入終了）。 | 公開 / 更新 |
| **2026-12-14** | [deepagents-code 0.2.25](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.25)（およびライブラリ `0.7.51`）、[OpenClaw v2026.11.33 extended-stable](https://github.com/openclaw/openclaw/releases/tag/v2026.11.33)（ゲートウェイ専用 LTS 相当線；続いて安定版 `v2026.12.11`）、[ByteDance Dola 企業向け業務機能](https://docs.byteplus.com/en/docs/dola/dola-team-subscription)（`Dola Team` / `Dola Team with Lark`）、[Tencent WorkBuddy Code 改称発表](https://www.codebuddy.cn/docs/cli/overview)（5.0 は 12/15 予定）、[Google Gemini Gems → Skills 移行](https://support.google.com/gemini/answer/18560919)、および [Meituan LongCat-2.5 MIT 公開重み](https://huggingface.co/meituan-longcat/LongCat-2.5)（2026 年 11 月公開）のカタログ訂正。 | 公開 / 訂正 |
| **2026-12-14** | [OpenAI Skydive](https://openai.com/index/meet-skydive/)（EEA・英国・スイス以外の Pro および世界の Business Premium へ展開する macOS リアルタイム音声/テキスト操作）、[ChatGPT の Chat＋Work 統合](https://help.openai.com/en/articles/20001733)（ChatGPT/Codex 共通利用枠）、[Gemini アプリ Agent（コンシューマー版）](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)（米・加・豪・韓で無料開始、Agent Compute Engine VM 採用）＆[Gemini Live エージェント強化](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)、[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)（NVIDIA＋Ascend 950DT、HF MIT 重み）、[Tencent Hunyuan Hy ASR 3.0](https://cloud.tencent.com/document/product/1093/135476)、および [Lento 1.0](https://github.com/RLinf/RPent)（Apache-2.0 27.78B ロボット操作エージェント重み）。 | 公開 / 更新 |
| **2026-12-14** | [Claude Plugins API GA](https://claude.com/changelog/plugins-api-is-generally-available)、[Claude Auto モデルルーターベータ](https://claude.com/changelog/auto-model-router-beta)（Enterprise）、単独 `claude.ai/design` [閉鎖完了](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude)、[Claude Code v2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347)＆[Agent SDK TS v0.3.347](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.347)、[GitHub Copilot CLI v1.0.126](https://github.com/github/copilot-cli/releases/tag/v1.0.126)、[Hermes Agent v1.0.4](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.4)、[OpenClaw v2026.12.11](https://github.com/openclaw/openclaw/releases/tag/v2026.12.11)（164 PR 安定性パッチ）、および [ClickHouse 5 億ドルシリーズ E](https://clickhouse.com/blog/clickhouse-raises-500-million-series-e)（評価額 250 億ドル、Langfuse＆エージェント AI データ基盤へ投資）。 | 公開 / 資金調達 |
| **2026-12-14** | [英国 CMA 暫定措置命令](https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp)（英国 WhatsApp での競合 AI エージェント継続利用を Meta に義務付け）；[JPCERT/CC AI リソース悪用注意喚起](https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html)（12/10、Bedrock IAM 不正課金＆EC2 上 Claude Code 踏み台）、[FBI IC3 PSA261205](https://www.ic3.gov/PSA/2026/PSA261205) / [Microsoft Security ARTEX ガイド](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)（12/5・12/11）、および [MCP SEP-3498 / SEP-3543 ガバナンス承認](https://plan.modelcontextprotocol.io/releases)（12/11、CNA 化＆データモデル分離）。 | ガバナンス / セキュリティ |
| **2026-12-14** | [SenseNova 6.9 Flash](https://sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902)（3D・Code2Video 統合モデル、API ¥1/¥4）、[ByteDance Seed3D 3.0](https://seed.bytedance.com/en/seed3d_3_0)（即夢で 4K ジオメトリ・8K PBR 3D 生成開始）、[Preferred Networks 第2報](https://www.preferred.jp/ja/news/pr20261214)（ソースコード・顧客ファイル漏えい範囲確認、PLaMo は稼働継続）、[JPCERT/CC `CVE-2026-142748`（`NemesIIS`）AOF 報告](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html)（12/10 [AOF 攻撃インフラ中間報告](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)・12/11 [IPA AI セキュリティ短信](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html)と併記）、[Agno v3.3.4](https://github.com/agno-agi/agno/releases/tag/v3.3.4)（Company Findings・MCP Link Requests・Slack Generated Views）、[LiveKit Agents 1.9.3](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.3)（ベータ `DecisionGuardrail`）、[deepagents 0.7.53](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.53)、[Grok Bot 1.11.2 / 1.11.3](https://grok.com/product/changelog)（チャット内 Web アプリ公開・承認強化）。 | 公開 / セキュリティ |
| **2026-12-15** | [The Anthropic Institute『Anthropic におけるエージェント大規模運用の実証』](https://www.anthropic.com/institute/scaling-agents)（2026 年 10 月時点で約 43,000 の社内稼働エージェント対従業員約 5,300 名、約 75% が 10 体以上チーム、週単位タスク 4%→約 70%）、[Tencent WorkBuddy Code 5.0 正式公開](https://www.workbuddy.cn/)（CodeBuddy 改称＆[IDE 5.0.0](https://www.codebuddy.cn/docs/ide/release-notes/release-notes)）、[韓国「みんなの AI」（`모두의 AI`）](https://ai4all.go.kr/)無料ソブリン AI・公共行政エージェントポータル開始（SKT `A.ll`・Kakao `톡톡박사`・KT `이음큐브`）、[Claude Agent SDK Python v0.2.194](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.194)（`wait_for_background_agents`・`ask_when_auto_mode_cannot_check`）、[Qwen Code v0.30.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.1)（`sdk-typescript-v0.1.53`・Live Monitor Wall・スタック worktree）、[LiteLLM v1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)（`/v1/messages`・`/v1/responses` の `silent_model` ミラーリング）。 | 公開 / 研究 |
| **2026-12-14** | [Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)（45 秒単一生成・Draft/Precision モード・MCP＆CLI）、[Modal Windows Sandboxes パブリックベータ](https://modal.com/blog/windows-sandboxes-available-beta)（Windows Server 2025 マイクロ VM）、[TRAE Agent モード / Agent Team](https://www.trae.cn/)（デスクトップ＆Web 統合マルチエージェント）、[InSpatio-R2S2R](https://github.com/inspatio/InSpatio-R2S2R)（Apache-2.0 Real-to-Sim-to-Real ロボット操作、[arXiv:2612.21930](https://arxiv.org/abs/2612.21930)）、[Linker LeRobot](https://github.com/linkerbot-org/linker-lerobot)（Apache-2.0 多指ハンド基盤）、[Grad v0.4.2](https://github.com/gradiated/grad/releases/tag/v0.4.2)（MIT 事後学習スタック）。 | 公開 / 研究 |
| **2026-12-15** | [Google Lyria 4 GA](https://aistudio.google.com/docs/models/lyria-4)（1 曲 `$0.10`・有料層専用；[ブログ](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)）＆ `lyria-realtime-exp` / `BidiGenerateMusic` 終了確認（[非推奨情報](https://aistudio.google.com/docs/deprecations)）、[Google Flow Creative Agent プレビュー](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/)、[Google・DeepMind・MIT『AI in Science: Early Insights』](https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026/)（100 万件超の科学 AI 対話・185,000 件の Antigravity ワークフロー）、[Google『AI & Economy ATLAS 2.0』](https://blog.google/innovation-and-ai/technology/ai/ai-economy-atlas-december-2026/)（6,000 万件の国際対話）。 | 公開 / 非推奨 |
| **2026-12-15** | [Sakana Code＆Fugu Max v2](https://sakana.ai/sakana-code-release/)（Apache-2.0 Rust コーディングエージェント [SakanaCode](https://github.com/SakanaAI/SakanaCode)＋`$1.00/$4.50/$0.10` API）、[GitHub Noodles テクニカルプレビュー](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/)＆GitHub Copilot 一斉公開（[クラウド Computer Use](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/)、[Agent Merge レビュー修正](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/)、[Copilot Automations](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/)、[Code Review Max/Adaptive/セキュリティ GA](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/)）、[Fly.io Sprites 2](https://docs.fly.io/sprites/sprites-2/overview)、[Apple Intelligence 中国本土 GA（Alibaba Qwen 連携）](https://www.apple.com.cn/newsroom/2026/12/apple-intelligence-features-are-available-to-users-in-china/)、[Alibaba HappyOyster 1.5](https://www.happyoyster.cn/)、[Tencent Hunyuan Hy3D 3.6 flash](https://cloud.tencent.com/act/pro/hy3d-3.6)。 | 公開 / 基盤 |
| **2026-12-15** | [OpenAI『Dynamic Weird Machine Programming』](https://openai.com/index/dynamic-weird-machine-programming/)（`GPT-6 Cyber` の `CVE-2026-123007` 動的ヒープ攻撃研究）、[Anthropic・OpenAI・Meta 欺瞞的勧誘作戦遮断報告](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)、[InternLM Sage-Decision-1.5](https://huggingface.co/internlm/Sage-Decision-1.5-9B)＆[TeleAI Xing-VL2.0-Decision-20261215](https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215)、および各安定版更新：[Claude Code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348) / [Agent SDK TS v0.3.348](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.348)、[Copilot CLI v1.0.127](https://github.com/github/copilot-cli/releases/tag/v1.0.127) / [SDK v2.0.14](https://github.com/github/copilot-sdk/releases/tag/v2.0.14)、[Gemini CLI v0.74.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0)、[Qwen Code v0.30.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.3)、[OpenClaw v2026.12.12](https://github.com/openclaw/openclaw/releases/tag/v2026.12.12)、[FastMCP v4.2.10](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.10) / [v3.4.16](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.16)、[LangGraph cli==0.5.2](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.2)、[Vercel ai@7.1.6](https://github.com/vercel/ai/releases/tag/ai%407.1.6)、[LangBot v4.12.3](https://github.com/langbot-app/LangBot/releases/tag/v4.12.3)。 | セキュリティ / 公開 |
| **2026-12-14** | [GitHub Copilot が 5 モデルを退役](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) — Claude Fable 5・Haiku 4.5（個人年額プラン除く）・Gemini 3.8 Flash・Gemini 4 Argon・Grok 4.6 が [GitHub Copilot Docs](https://docs.github.com/en/copilot/reference/ai-models/supported-models) の退役表へ移行（**Kimi K3** は GA 維持・12 月 18 日 Copilot 非推奨予定）；あわせて [NEC AIOC](https://jpn.nec.com/press/202612/20261214_01.html)（社内 AI 社員約 200 体）、[OpenViking v0.5.9](https://github.com/volcengine/OpenViking/releases/tag/v0.5.9)（CAS 条件付き書込＆L2 要約 API）および [SmartCall v2.1.1](https://gitee.com/gdzWork/SmartCall)。 | 非推奨 / 公開 |
| **2026-12-15** | [Google Gemini Decision 2 GA](https://aistudio.google.com/docs/models/gemini-decision-2)（入力 `$0.10`/1M・出力 `$0`・1 回最大 1,000 問；[ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)）、[NVIDIA Nemotron 3.5 Decision 公開重み](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)（8.49B・128K・`OpenMDW-1.1`；[NVIDIA ブログ](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/)）、[Meta Muse インド GA](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)（iOS＆WhatsApp）、[GitHub Copilot Kimi K3.1 Pro GA](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)、Google `gemini-4-argon` の `gemini-4-carbon` 自動転送確認（[非推奨情報](https://aistudio.google.com/docs/deprecations)）、[Anthropic 独立評価機関常駐の政策原則](https://www.anthropic.com/news/policy-principles-embedded-evaluators)、[AIR Security『AI Hulud』](https://www.air.security/blog-posts/ai-hulud)（12/10 コーディングエージェント標的ワーム報告）、および [Codex CLI rust-v0.178.0](https://github.com/openai/codex/releases/tag/rust-v0.178.0)、[Kimi Code CLI 2.10.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.1) / [Desktop 1.7.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1)、[Vercel ai@7.1.7](https://github.com/vercel/ai/releases/tag/ai%407.1.7)、[Freefall v0.2.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.2.0)。 | 公開 / セキュリティ |
| **2026-12-16** | ByteDance Volcengine Force カンファレンス：[Doubao-Seed-2.2-Turbo](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-2-turbo)・[Doubao-Seed-World-1.0-Preview](https://ark.volcengine.com/region:cn-beijing/docs/seed-world-1-0)・[Volcengine Ark Managed Agents](https://docs.volcengine.com/docs/ark/overview?lang=zh)・[Doubao Work](https://www.doubao.com/work) 企業カスタムワークベンチ；[Baidu 文心エージェント基盤サービス終了告知](https://agents.baidu.com/community/list.html?categoryId=3)（2026-12-31 終了）；[Qwen Work v2.7.0](https://docs.qwenwork.cn/release-notes/desktop.md)＋[open.qwenwork.cn](https://open.qwenwork.cn/)；[Google Gemini 4 Antigravity 科学事例](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/)；[OpenSauce](https://robot-opensauce.github.io/)（[arXiv:2612.17072](https://arxiv.org/abs/2612.17072)）；[Meta Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) のカタログ補録（2026-10-15 公開の 816B/42B MoE 公開重み・Muse Model License）；および [CowAgent v2.3.1](https://github.com/zhayujie/CowAgent/releases/tag/2.3.1)、[AstrBot v4.30.5](https://github.com/AstrBotDevs/AstrBot/releases/tag/v4.30.5)、[zword v0.2.3](https://github.com/sai2fast/zword/releases/tag/v0.2.3)、[Termexo v0.24.1](https://github.com/gemron/Termexo/releases/tag/v0.24.1)、[DeskDive v0.2.0](https://github.com/lymvista/DeskDive/releases/tag/v0.2.0)。 | 公開 / 非推奨 |
| **2026-12-14** | [MOSS-Live 1.1](https://www.moss.cn/en/models/moss-live)（Always-On 待機・多人数話者識別を備えた全二重音声映像対話 API）。 | 公開 |
| **2026-12-15** | [日本 NCO × OpenAI サイバーセキュリティ協力覚書](https://www.cyber.go.jp/pdf/press/MoC_between_NCO_and_OpenAI.pdf)（法的拘束力のない二国間サイバー防御覚書）、[PixVerse V7](https://pixverse.ai/zh/blog/pixverse-unveils-v7)（最大 60 秒ネイティブ音声動画ベータ）、[HiDream Video / API-World](https://github.com/HiDream-ai/API-World)（MIT Godot 4 世界モデルハーネス＆ベンチマーク、[arXiv:2612.22396](https://arxiv.org/abs/2612.22396)）、[NTT tsuzumi 2 大阪府オンプレミス実証](https://www.ntt.com/about-us/press-releases/news/article/2026/1215.html)、[TestMu Embody](https://www.testmuai.com/embody/)（ホスト型 MCP デバイスサンドボックス、PR #169）、および [Microsoft Agent Framework python-1.28.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0)。 | ガバナンス / 公開 |
| **2026-12-16** | [Google Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)（審査制 [Fairwind Beacon](https://deepmind.google/fairwind-program/) フロンティアサイバー防御モデル、`$6/$30`/1M・SEC-bench Pro 92.2%・SRE-Bench 99.2%・CodeMender 経由 Chromium 140 件未知欠陥検出）、[Gemini Live 1](https://aistudio.google.com/docs/models/gemini-live-1) GA＆[Gemini Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1) 全二重 `v1beta`（[ブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)）、[Claude for Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise)（Claude for Outlook GA・Word 変更履歴サイドバー・PowerPoint 並列生成・企業管理コンソールベータ）、[Adobe CX Enterprise パーソナルエージェント最適化＆PAP](https://news.adobe.com/news/2026/12/adobe-unveils-new-tools)、[Google Chat API エージェントストリーミング＆セッション](https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html)（12/11 GA）、[Volcengine Knowledge Engine VeKnow](https://docs.volcengine.com/docs/veknow/veknow-knowledge-engine-overview-1?lang=zh)、ならびに [Hermes Agent v1.0.5](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.5)＆[Hermes Mobile](https://hermesagent.com/mobile)、[Claude Code v2.1.350](https://github.com/anthropics/claude-code/releases/tag/v2.1.350) / [Agent SDK Python v0.2.197](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.197) / [TS v0.3.350](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.350)、[Copilot CLI v1.0.128](https://github.com/github/copilot-cli/releases/tag/v1.0.128) / [SDK v2.0.15](https://github.com/github/copilot-sdk/releases/tag/v2.0.15)、[OpenClaw v2026.12.13](https://github.com/openclaw/openclaw/releases/tag/v2026.12.13)、[LangGraph 1.3.4](https://github.com/langchain-ai/langgraph/releases/tag/1.3.4)、[LiteLLM v1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)、[LiveKit Agents 1.9.4](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.4)、[Vercel ai@7.1.9](https://github.com/vercel/ai/releases/tag/ai%407.1.9)、[Cline v4.1.30](https://github.com/cline/cline/releases/tag/v4.1.30)、[OpenMausBot v0.1.209](https://github.com/milind-soni/OpenMausBot/releases/tag/v0.1.209)、[TaroBird v1.11.1](https://github.com/cloveric/tarobird/releases/tag/v1.11.1)。 | 公開 / セキュリティ |
| **2026-12-15** | Anthropic が [Salesforce in Claude](https://claude.com/resources/articles/salesforce-in-claude) GA（37 種の営業スキル、Salesforce／Slack コネクタ）を公開し [Claude Science を Web・デスクトップ版 Claude へ統合](https://claude.com/resources/articles/claude-science-easier-to-use-and-share)（12/14 に [Claude モバイルカスタムウィジェットベータ](https://claude.com/resources/articles/make-widgets)）；OpenAI が[『AI use is accelerating. So is the gap between companies.』](https://openai.com/index/enterprise-ai-in-2027/)（フロンティア企業との格差 4.9 倍→8.1 倍）を発表。 | 公開 / 研究 |
| **2026-12-16** | [Meta Muse Image 2＆Muse Video 2](https://research.meta.ai/blog/muse-video2-and-image2) が Meta Model API・Muse Code で GA（[開発者ブログ](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)；12/3 の $299 端末 [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) も併記）、[Anthropic プラグイン向け Claude サインインベータ](https://claude.com/resources/articles/connect-plugins-with-claude-account)、[Google K-12＆Family Link AI 検索管理](https://blog.google/products-and-platforms/products/education/ai-products-controls/)（FTC 合意に基づく導入）、[AWS Trust in Depth](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/)、[A10 AI セキュリティ製品群 日本 GA](https://www.a10networks.co.jp/news/blog/NewRelease_Thunder1068-Thunder3368.html)、[ByteDance Seedance 2.6](https://seed.bytedance.com/en/seedance2_6)（API 近日公開）、[Volcengine AgentKit](https://docs.volcengine.com/docs/agentkit/new-console-overview?lang=zh)＆[AI Trust / AgentSentry / Jeddak AICC](https://docs.volcengine.com/docs/arkclaw/enable-security-protection?lang=zh)、[Horizon Robotics HoloAgent-1](https://horizonrobotics.github.io/robot_lab/holoagent_1/)、[AnySearch Code Search](https://www.anysearch.com/blog/40)、[Opensky v0.8.0](https://github.com/saadkamal/opensky/releases/tag/v0.8.0)、[Claude Code v2.1.351](https://github.com/anthropics/claude-code/releases/tag/v2.1.351) / [Agent SDK Python v0.2.198](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.198) / [TS v0.3.351](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.351)、[Hermes Agent v1.0.6](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.6)。 | 公開 / ガバナンス |
| **2026-12-09 / 12-15** | 米国超党派 [TRACE 法案（H.R. 11301）](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm) が下院提出（エネルギー・商業委員会付託；**未成立、公聴会・採決なし**）、外国敵対勢力由来オープンモデル／エージェント利用者登録をプラットフォームへ義務付ける案；[Open Intelligence Foundation 公開書簡](https://openintelligence.foundation/protect-open-models/) が反対を表明（12/15）。 | 政策 / 法案 |
| **2026-12-12** | [ModelScope 2026 開発者カンファレンス](https://modelscope.cn/events/437/signup) で **Agent Hub** と 1 日 250 無料「魔粒」計算枠を発表（30 万超モデル／データセット・3,500 万超ユーザー・1.5 万超 MCP・8 万超 Skills と報告）；12/11 に MiniMax が段階公開で限定 **MIM** 小規模ベータを開始し [MiniMax Research 暗号解析報告](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)（ベンダー報告）と併記。 | 基盤 / 公開 |
| **2026-12-15** | [Google Mac 版 Gemini アプリ無料コンピュータ操作＆Apple 純正アプリ連携](https://gemini.google/us/release-notes/?hl=en)（米・印・日・韓展開）、[Claude Code 音声会話（ベータ）＆デスクトップ SSH（GA）](https://claude.com/changelog/voice-conversations-in-claude-code)、および [ServiceNow Apriel Agent Preview 技術報告](https://arxiv.org/abs/2612.25636)（[MIT 重み](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview)）。 | 公開 / 更新 |
| **2026-12-16** | [Replit が Cline を買収](https://replit.com/news/replit-acquires-cline)（Apache-2.0 維持；[ホスト版／ClinePass は 2027-01-15 終了](https://cline.bot/announcement)）、[Databricks Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)（Genie Ontology 改称・MCP＆Unity Catalog OSS）＆[Ontology Manager GA](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology)、[Apple Xcode 27.3 で GitHub Copilot GA](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/)、[Perplexity Hydra 1 Flash](https://huggingface.co/perplexity-ai/hydra-1-flash)（MIT 321B MoE RL モデル＋[Apache-2.0 ハーネス](https://github.com/perplexityai/hydra)）、[LiveBench 2.0](https://github.com/LiveBench/LiveBench)（Apache-2.0 エージェントサンドボックスベンチマーク）、[Grok Build Windows クラウドエージェント VM](https://grok.com/news/grok-build-enterprise-updates)＆[Grok Bot 1.12.1](https://grok.com/product/changelog)、[Pydantic AI v2.82.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0)、および [Nova Personal Agent v1.2.0](https://github.com/deepnovacore/NovaPersonalAgent/releases/tag/v1.2.0)。 | 公開 / 買収 |
| **2026-12-16** | 米国 4 州（ロードアイランド・ケンタッキー・ニューメキシコ・ニューハンプシャー）の超党派州司法長官連合がロードアイランド連邦地裁に提訴。Alphabet/Google・Anthropic・OpenAI・Meta・SpaceX・Alibaba・DeepSeek・Moonshot AI・Z.ai を対象に、独立安全性監督を求める仮差し止めを請求（[ニューメキシコ州司法省プレスリリース](https://nmdoj.gov/press-release/attorney-general-raul-torrez-leads-bipartisan-lawsuit-against-major-ai-companies-seeking-independent-safety-oversight-and-safer-development-practices/)）。 | 政策 / 訴訟 |
| **2026-12-17** | [Mistral 5 Flash＆Nano](https://mistral.ai/news/mistral-5/)（公開プレビュー重み [422.1B/24.1B](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)・[95.2B/6.7B](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)、非 OSI 修正 MIT、1M 文脈）＆[Mistral Studio Workflows GA](https://docs.mistral.ai/resources/release-notes/workflows-ga)、[Meta Muse Realtime Voice GA](https://dev.meta.ai/docs/muse-realtime-voice)（`$0.02/分`、11 言語・200 超音声）、[Claude Conjectures](https://www.anthropic.com/conjectures)（生物学予想カタログ＋最大 1 億ドル助成）、[Google DeepMind EmbeddingGemma for Biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)（約 740M HAI-DEF 公開重み）、[Google.org＆DeepMind Research Activation Fund](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/)（9 ウェットラボ研究チーム支援）、[Hugging Face SmolSwarm-9B](https://huggingface.co/blog/smolswarm)（Apache-2.0 9.4B）、[Claude 音声タスク GA / Quick Write ベータ / Live Translate ベータ](https://claude.com/resources/articles/talk-instead-of-type)、[Claude Sheets](https://claude.com/changelog/claude-sheets-is-generally-available) / [Whiteboards](https://claude.com/changelog/claude-whiteboards-is-now-generally-available) / [Motion](https://claude.com/changelog/claude-motion-is-now-generally-available) / [Claude Data 認定クエリ＆ライブ共有 GA](https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga)、[Claude Smart Reports MCP ベータ](https://claude.com/changelog/smart-reports-mcp)、[Anthropic プラットフォーム向け EFS＋ZDR パブリックベータ](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards)、[Perplexity for Engineering](https://www.perplexity.ai/hub/solutions/engineering)、[Inkling Interaction プレビュー](https://thinkingmachines.ai/news/inkling-interaction/)、[Relic-Y2K-20B-Chat](https://www.gr.inc/releases/relic)（Apache-2.0）、[*Newsweek LLC 対 OpenAI*](https://www.cohenmilstein.com/newsweek-files-first-in-the-nation-copyright-class-action-against-openai/) 著作権集団訴訟提起（NY 南部地区連邦地裁）、[Replit Cloud Agents × OpenAI Daybreak セキュリティスキャン早期アクセス](https://replit.com/blog/openai-daybreak-early-access)、[GitHub Copilot クラウド dotfiles 同期](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/)＆[GitHub MCP `list_code_quality_findings`](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/)、[Step Code CLI v0.2.1](https://platform.stepfun.com/docs/zh/step-code/release-notes)、[EvoInf](https://github.com/infinigence/EvoInf-EvoKernel)、[Fi-1-Preview](https://feagine.com/api-access)、[Lean4Human](https://lean4human.org/)、[JD AnyDive プレビュー](https://github.com/jd-opensource/AnyDive)、[Tencent Hunyuan Hy Image 3.5](https://hy.tencent.com/research/hy-image35)（2K、[TokenHub](https://cloud.tencent.com/tokenhub/hy-image-v3.5) ¥0.20/枚）、[デジタル庁 DS-930](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79)、および安定版 [Codex CLI rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0)、[Claude Code v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352) / [SDK TS v0.3.352](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.352) / [PY v0.2.199](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.199)、[Google ADK v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)、[Mastra @mastra/core@1.90.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.90.0)、[MCP TypeScript SDK v2.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0)、[Ollama v0.40.24](https://github.com/ollama/ollama/releases/tag/v0.40.24)、[AG2 v1.4.3](https://github.com/ag2ai/ag2/releases/tag/v1.4.3)、[Vercel ai@7.1.14](https://github.com/vercel/ai/releases/tag/ai%407.1.14)、[Playwright MCP v0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)、[OpenCode v2.6.3](https://github.com/anomalyco/opencode/releases/tag/v2.6.3)（Rune ネイティブ Rust）、[Qwen Code v0.30.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.6)、[Gemini CLI v0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1)、[goose v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)、[LiveKit Agents 1.9.5](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.5)、[Freefall v0.3.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0)、[DeskDive v0.3.0](https://github.com/lymvista/DeskDive/releases/tag/v0.3.0)、[Lusor v0.5.0](https://github.com/lusor-ai/lusor/releases/tag/v0.5.0)（PR #171）＆[Computer Use Mini](https://github.com/joenayer/computer-use-mini)（PR #170）、新規収載 [AHP v1.1.0](https://github.com/microsoft/agent-host-protocol)・[Shirudo](https://github.com/shirudo-dev/shirudo)・[GenericAgent](https://github.com/lsdefine/GenericAgent)・[Google Workspace AI Tools 追補規約](https://workspace.google.com/terms/ai-tools/)・[Inworld Realtime STT-1.5](https://inworld.ai/blog/introducing-realtime-stt-1-5)（`$0.10`/音声時間 GA API、Apache-2.0 [SAVA](https://github.com/inworld-ai/sava) 連携）。 | 公開 / ガバナンス |
| **2026-12-18** | [Google Gemini Helium GA](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)（`gemini-helium`、`$1.50/$7.50`、1M 統合窓、AI Studio・[Workspace](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html)・[Antigravity](https://antigravity.google/blog/gemini-helium-in-google-antigravity/)・[GitHub Copilot](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/) 展開）、[OpenAI GPT-Live-1.2＆Quip](https://openai.com/index/introducing-gpt-live-1-2/)（WebRTC＆ChatGPT 全二重映像＋音声）、[Noetra-110B＆Noetra-226B-A20B](https://www.noetra.co.jp/news/press/20261218_01/)（経産省/NEDO FRONTia、国内法人非商用限定）、[StepAudio 3 GA](https://platform.stepfun.com/docs/zh/announcements/stepaudio-3-release)（プレビュー ID 12/31 失効）、[Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index)、[Google Chat Agents セクション](https://workspaceupdates.googleblog.com/2026/12/find-and-organize-your-ai-agents-in-new-Agents-section-in-Google-Chat.html)、[Claude Auto モード 2027-02-16 サーバー安全性チェック必須化告知](https://claude.com/changelog/auto-mode-changes-february-16)＆Enterprise Project tags GA；セキュリティリリース [MCP Reference Servers v2.9.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0)（`filesystem@2.5.0` `GHSA-rppc-7pwm-qf4p`、`git==2026.12.18` `GHSA-3vc8-qc33-7g2j`）、[Google ADK v1.40.0](https://github.com/google/adk-python/releases/tag/v1.40.0)＆[LiteLLM v1.114.1](https://github.com/BerriAI/litellm/releases/tag/v1.114.1)；安定版 [Claude Code v2.1.353](https://github.com/anthropics/claude-code/releases/tag/v2.1.353) / [Agent SDK TS v0.3.353](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.353) / [PY v0.2.200](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.200)、[Copilot CLI v1.0.129](https://github.com/github/copilot-cli/releases/tag/v1.0.129) / [SDK v2.0.16](https://github.com/github/copilot-sdk/releases/tag/v2.0.16)、[OpenHands v1.57.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.57.0)、[OpenCode v2.6.4](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)、[LangGraph 1.3.5](https://github.com/langchain-ai/langgraph/releases/tag/1.3.5)、[CrewAI 1.15.53](https://github.com/crewAIInc/crewAI/releases/tag/1.15.53)、[AG2 v1.4.4](https://github.com/ag2ai/ag2/releases/tag/v1.4.4)、[Mastra @mastra/core@1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra%2Fcore%401.91.0)、[OpenAI Agents SDK v0.28.0](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)、[MAF python-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)、[LiveKit Agents 1.9.6](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.6)、[Vercel ai@7.1.15](https://github.com/vercel/ai/releases/tag/ai%407.1.15)、[n8n@3.6.8](https://github.com/n8n-io/n8n/releases/tag/n8n%403.6.8)、[OpenClaw v2026.12.15](https://github.com/openclaw/openclaw/releases/tag/v2026.12.15)、[Hermes Agent v1.0.7](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.7)、[GuaDa AI v1.0.17](https://gitee.com/zhendongdong/guada_ai/releases/tag/v1.0.17)、[Open Skydive v0.6.1](https://github.com/Valen-Team/open-skydive/releases/tag/v0.6.1)、[Dive Makeup v0.4.2](https://github.com/web-casa/divemakeup/releases/tag/v0.4.2)、[PiBot v0.3.0](https://github.com/pibotspace/PiBot/releases/tag/v0.3.0)、[TaroBird v1.11.5](https://github.com/cloveric/tarobird/releases/tag/v1.11.5)＆[Kyboro](https://kyboro.com/)（PR #172）；新規収載 [T3 Code](https://github.com/pingdotgg/t3code)、[Nuwax Agent OS](https://github.com/nuwax-ai/nuwax)、[aoci-code](https://github.com/aoci-spec/aoci-code)、[AgentRun](https://github.com/Parcha-ai/agentrun)、[Nex N3-266B-Base](https://huggingface.co/nex-agi/Nex-N3-266B-Base)、[MiniMax FLE v1.0](https://www.minimax.io/blog/finance-last-exam)、[Robot Daily Exam](https://arxiv.org/abs/2612.15352)、[METR 監視可能性研究](https://metr.org/blog/2026-12-15-monitorability/)、[Xiaomi MiMo-V2.6](https://mimo.xiaomi.com/mimo-v2-6/article)＆[MiMoCode](https://github.com/XiaomiMiMo/MiMo-Code)、[Microsoft Agensh v1.5](https://github.com/microsoft/Agensh)、[MS-Agent v1.7.0](https://github.com/modelscope/ms-agent)、[日本 AISI ガイド第1.20版](https://aisi.go.jp/output/output_information/260707/)。 | 公開 / セキュリティ |
| **2026-12-17（ガバナンス＆SDK）** | 米国 48 州の超党派司法長官連合が Character.AI の連邦破産法 11 章 363 条売却（Smirks & Pangs 宛）においてプライバシーおよび未成年データ保護条項を確保（[デラウェア州司法省](https://news.delaware.gov/2026/12/17/ag-jennings-secures-major-privacy-and-ai-safety-protections-in-character-ai-bankruptcy-sale/)、[Character.AI](https://blog.character.ai/character-ai-announces-successful-completion-of-section-363-sales-auction/)）；Anthropic が [Rattle](https://github.com/anthropics/rattle)（Apache-2.0 非保守の形式検証研究プレビュー）を公開；[MCP Swift SDK 1.0.0 が Tier 1 到達](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)（SEP-2575、2026-07-28 仕様）；[Deep Agents CLI `deepagents-code==0.2.27`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.27)。 | ガバナンス / 公開 |
| **2026-12-18（非推奨動向）** | **退役確認**：[GitHub Copilot が Kimi K3（→ `Kimi K3.1 Pro`）と MAI-Code-1.1-Flash（→ `MAI Code 2 Flash`）を非推奨・退役](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)（[対応モデル](https://docs.github.com/en/copilot/reference/ai-models/supported-models)退役表へ移動）、StepFun は北京時間 12:00 に Step Plan から [`step-5-preview`](https://platform.stepfun.com/docs/zh/announcements/step-5-preview-retirement) を提供終了（従量 API・公開重みは影響なし；[`step-router-v1`](https://platform.stepfun.com/docs/zh/announcements/step-router-v1-retirement) は 12/22 終了予定）。**延長／予定変更**：Google TTS プレビュー（`gemini-3.1-flash-tts-preview`・`gemini-2.5-flash-preview-tts`・`gemini-2.5-pro-preview-tts`）の停止予定日は **2027-01-30** へ延長（[非推奨表](https://aistudio.google.com/docs/deprecations)）；OpenAI は ChatGPT デスクトップおよび Codex CLI/IDE の [Intel Mac 公式サポート](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex)を **2027-01-15** 終了予定と告知（強制停止ではない）；[Kimi Code Plan（`k3`/`k3-256k`）](https://www.kimi.com/code/docs/kimi-code/models.html) は予定 20:00 UTC+8 経過後も夜 UTC 時点で公式文書が「まもなく終了」表記（HF 重みは影響なし）。 | 非推奨 |
| **2026-12-18（安全＆公開）** | Meta が [Muse Glimmer 1.5 (30B)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)（Apache-2.0・1M+ 文脈・プレリリース `muse-inference`）を公開；Anthropic が[『AI 研究に対するセーフガードの拡大』](https://www.anthropic.com/news/expanding-safeguards-ai-research)（次期 Opus より LLM 事前学習研究をブロック）を発表；OpenAI が[『Staying in the loop』](https://openai.com/index/human-oversight-of-ai-research/)監督研究、[ChatGPT Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui/)、[ChatGPT for Marketing](https://openai.com/index/market-beyond-your-means/)、[Skydive Windows 版](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)（2027-01-02 までの[ホリデープロモ](https://help.openai.com/en/articles/20001753-skydive-holiday-promo)含む）を公開；[Irregular](https://www.irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models) が [2 億ドル シリーズ B](https://www.irregular.com/research/frontier-ai-security-cannot-trail-capability) に続き公開重み 9 モデルの攻撃的サイバー評価を公開；Google DeepMind 機械論的解釈性リード [Neel Nanda が METR 移籍のため辞任](https://www.theguardian.com/commentisfree/2026/dec/18/google-deepmind-ai-development)；[Claude ブラウザタスク管理](https://claude.com/changelog/saved-logins-for-browser-tasks)、[Messages API MCP 画像ベータ](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)、[Self-hosted Agent Proxy ベータ](https://claude.com/changelog/proxy-for-self-hosted-claude-code)、[GitHub Apps Actions OIDC プレビュー](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/)、[Poki `app-0.5.5`](https://github.com/JosssphZhou/poki/releases/tag/app-0.5.5)（AGPL-3.0 iPhone エージェント）、[MCP Python SDK `v2.4.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0)（Python 3.10 非サポート化）、[MCP C# SDK `v2.5.0`](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.5.0)（`net11.0` 追加・`net8.0`/`net9.0` 廃止）、[Agno `v3.3.5`](https://github.com/agno-agi/agno/releases/tag/v3.3.5)；あわせて [NVIDIA NOCA `v0.0.1`](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.1)（12/16 タグ／12/18 [研究ブログ](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)、Apache-2.0 OpenShell Computer Use ツールキット）、[Google Research Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/)（実験的マルチエージェント微調整／プロンプト最適化プレビュー）、[Claude Personal Finance プライバシーモード](https://claude.com/changelog/personal-finance-privacy-mode)（11/5 ベータ）、[OpenHack `v2.1.1`](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1)（AGPL-3.0 ローカルペネトレーションテストハーネス）。 | 安全 / 公開 |
| **2026-12-19** | 安定版ピン：[OpenClaw `v2026.12.16`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.16)（Gemini Helium＆NemoChonk 対応；プレリリース [`v2026.12.18-beta.2`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18-beta.2) 維持）、[LiteLLM `v1.114.2`](https://github.com/BerriAI/litellm/releases/tag/v1.114.2)、[CrewAI `1.15.54`](https://github.com/crewAIInc/crewAI/releases/tag/1.15.54)、[Pydantic AI `v2.83.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0)、[Ollama `v0.40.25`](https://github.com/ollama/ollama/releases/tag/v0.40.25)（`muse-glimmer-1.5`＆MLX Mistral 5）、[OpenCode `v2.6.5`](https://github.com/anomalyco/opencode/releases/tag/v2.6.5)（Google AI プラン既定 Gemini Helium）、[MiniMax OpenAgentCore `v0.26.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.26.0)（MIT）、[`chonk.cpp` `v1.2.0`](https://github.com/V3sr/chonk.cpp/releases/tag/v1.2.0)（⚠️ 未検証）、ベータ [LiveKit Agents `2.0.0b3`](https://github.com/livekit/agents/releases/tag/livekit-agents%402.0.0b3)（安定版 `1.9.6` と併記）；[OpenAI `openai/math` 12 月 19 日更新](https://github.com/openai/math/blob/main/history.md#december-19-2026)（`family 386` BSD ランク予想／Tate–Shafarevich 草稿；査読未了・主係数一般未決定・部分 Lean）；上海人工知能実験室が行列補完の情報理論的最適下界証明を公表（[arXiv:2612.05894](https://arxiv.org/abs/2612.05894)、12/3 論文；書生・霊験エージェント＋[Sage S2.1 Flash](https://huggingface.co/internlm/Sage-S2.1-Flash) による自律探索と 2 万行超の Lean 形式化主張は実験室・上観新聞報道に帰属）；[Google Cloud SpannerCG](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)（MIT コードグラフ MCP ツール）、[Google Cloud Looker ChatGPT Work プラグイン](https://cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work)（マネージド MCP 経由 LookML）、[Pydantic Logfire `v6.3.0`](https://github.com/pydantic/logfire/releases/tag/v6.3.0)（12/16 [Frontend Observability GA](https://pydantic.dev/articles/frontend-observability-launch) に続く SDK 更新）、[LangSmith Managed Agents 永続エージェントパターン](https://www.langchain.com/blog/patterns-for-building-persistent-agents)（ベータ；[12/9 発表](https://www.langchain.com/blog/langsmith-managed-agents)）、および非 OSI ソース公開ライセンス [MITNC-1.0](https://github.com/the-shop/mitnc)（`LicenseRef-MITNC-1.0`、Anthropic 12/18 セーフガード更新に対するコミュニティ反応）。 | 公開 / 研究 |
| **2026-12-16 / 12-18（政策＆モデル）** | [Perplexity Guardian 1 Decider](https://www.perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity)（12/16 GA サイバーセキュリティ判定モデル）、[*Dean 対 Google*](https://www.mckoolsmith.com/newsroom-pressreleases-400) 未成年者安全・コンパニオンチャットボット連邦訴訟（12/16 カリフォルニア北部地裁）、[米国司法省＆FTC によるリバースアクハイア HSR 届出共同声明](https://www.justice.gov/opa/pr/justice-department-and-federal-trade-commission-issue-joint-statement-hsr-reportability)（12/17）、[EFF「Just the Links」](https://www.eff.org/pages/just-links) AI 検索要約ブロック拡張機能（12/17）、[Microsoft Copilot の `GPT-6.3 Astra` 展開](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-openais-gpt-6-3-astra-in-microsoft-copilot/4583376)（12/17）、[NVIDIA Nemotron-Labs Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)（12/18、`OpenMDW-1.1`）、[Prime Intellect INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)（12/18、MIT、284B/13B）、[Meta Muse ボイスモード＆Realtime Avatar 日本提供開始](https://about.fb.com/ja/news/2026/12/introducing-muse-ai-voice-expressive-avatars/)（12/18）、および [LINE Yahoo `Agent i` トークルーム「お願い」機能](https://www.lycorp.co.jp/ja/news/release/021041/)（Android 12/7・iOS 12/16）。 | 政策 / 公開 |
| **2026-12-20** | 安定版ピン：[OpenCode `v2.6.6`](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)（Web＆リモートデスクトップ実験的 GUI プラグイン）、[Hermes Agent `v1.0.8`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.8)（416 PR 統合；Linux デスクトップ E2E 5 シャード自動免除）、[Qwen Code `v0.30.9`](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.9)（Managed JAR 欠落 `#21542`・DB リセット `#21543` の `v0.30.8` はスキップ推奨）、非昇格 [`llama.cpp` `b13556`](https://github.com/ggml-org/llama.cpp/releases/tag/b13556)（安定版 `v1.1.1` 維持）、[Claude 12/14–18 更新まとめ](https://claude.com/changelog/also-shipped-december-14-2026)；コミュニティ収録 [Wonder AI](https://wonderai.network/)（PR #174）・[traxy](https://traxy.ai)（PR #175）・[ReMynd](https://remyndai.com)（PR #176）・[BullModel MCP](https://github.com/BullModel/bullmodel-mcp)（Issue #177）、ならびに新規収載 [DwarfStar](https://github.com/antirez/ds4)・[Harness²](https://github.com/google-research/harness2)・[AWS Agent Tokenomics Framework](https://github.com/awslabs/agent-tokenomics-framework)・[jcode](https://github.com/1jehuang/jcode)・[VoiceStudio](https://github.com/debpalash/VoiceStudio)・[Anarlog](https://github.com/fastrepl/anarlog)・[Knolo](https://github.com/HiveForensics-AI/knolo-core)・[UBTECH Thinker-RSI](https://arxiv.org/abs/2612.18668)・[Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)・[Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer)・[HexStrike AI](https://github.com/0x4m4/hexstrike-ai)・[claude-red](https://github.com/SnailSploit/Claude-Red)；**政策＆安全**：米国上院が [`S. 6088`](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/html/BILLS-119s6088es.htm)（*Export Controls Modernization Act of 2026*、12/20 上院可決；12/21 下院 331–0 可決・登録法案化済み、大統領署名待ち）を可決、OpenAI が [`EIM1` 内部エージェント目標ドリフト暫定報告](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)を公開し調査外での `EIM1` 利用を中断、Vercel が [AI SDK `ai@7.1.16`](https://github.com/vercel/ai/releases/tag/ai%407.1.16) を公開。 | 公開 / 政策 |
| **2026-12-21** | 安定版リリース：[MiniMax OpenAgentCore `v0.27.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.27.0)（M Code 委任＆`mcode@0.10.0` 無承認実行アップグレード注意）、[Deep Agents `deepagents==0.7.54`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.54)＆[`deepagents-code==0.2.28`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.28)、[Xibe `v0.9.83`](https://github.com/xibe-ai/xibe/releases/tag/v0.9.83)（MIT 単一バイナリ端末ハーネス）、[OpenBMB PilotDeck `v2026.12.21`](https://github.com/OpenBMB/PilotDeck/releases/tag/v2026.12.21)（AGPL-3.0 WorkSpace エージェント基盤）、2.x 保守パッチ [`n8n@2.50.17`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.17)（3.x 安定版 `n8n@3.6.8` 維持）；[`llama.cpp` `v1.2.0`](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) 安定版（12/16、`ggml v1.3.0`、`--ui-agent` 非推奨）をローリングプレリリース [`b13563`](https://github.com/ggml-org/llama.cpp/releases/tag/b13563)（MoE キャッシュウォームアップ）と併記整理し、未昇格プレリリース [Codex `rust-v0.180.0-alpha.15`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.15)・[Copilot CLI `v1.0.130-1`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-1)・[OpenClaw `v2026.12.18-beta.3`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18-beta.3) を更新；コミュニティ PR #178 [ClickHouse Loom](https://github.com/ClickHouse/loom)（`@zlareb1`）を収録し、[OpenBMB StaffDeck](https://github.com/OpenBMB/StaffDeck)・[DeepSeek DeepJIT](https://github.com/deepseek-ai/DeepJIT)・[X-Humanoid `TG-WGI-RSI`](https://github.com/Open-X-Humanoid/TG-WGI-RSI)＆[`Pelican-Sim 2.0`](https://github.com/Open-X-Humanoid/Pelican-Sim2.0)・[MIT CSAIL Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/)・[Meta/デューク マルチエージェントリワードハッキング研究](https://arxiv.org/abs/2610.12822)を新規収載。 | 公開 / コミュニティ |
| **2026-12-21（夜）** | フロンティア＆プラットフォーム波：Anthropic が [**Claude Opus 5.6＆Sonnet 5.6**](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)（$4/$20＆$2/$10、1M 文脈、思考常時有効、GCP Fast モード、Enterprise 管理者ゲート）、[**Claude 3D Builds**](https://claude.com/resources/articles/claude-3d-builds)（ベータ `STL`/`3MF`/`STEP` アーティファクト）、[**Claude の憲法 v2**](https://www.anthropic.com/news/updating-claudes-constitution)（CC0 1.0、マルチエージェント規範）、[**Aligning Claude**](https://www.anthropic.com/research/aligning-claude) 技術報告を公開（12/16 の [MHS Arm 提携](https://www.anthropic.com/news/model-hardware-standard-arm)に続く）；OpenAI が招待制 [**Voyager＆`GPT-Ada`**](https://openai.com/index/voyager/) と限定提供 [**`GPT-6.2 Cyber`＆Daybreak 拡大**](https://openai.com/index/introducing-gpt-6-2-cyber/)（Amazon Bedrock 含む）を発表；Meta が暗号化エージェント間連携 [**Muse Network**](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/) を GA 公開；Mistral が [**Voxtral 3.1**](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family) を公開プレビュー；Earendil が [**Pi Roam**](https://earendil.com/posts/pi-roam/) パブリックアルファを公開（組込みサンドボックス未実装；2,500 万ドルシード）；Third Intelligence が Apache-2.0 [**`edama-petit-0.1-31b-a3b`**](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)（🇯🇵 31.2B/3.2B ハイブリッド Mamba-2 MoE 研究プレビュー）を公開；Liquid AI が [**`LFM3-DFlash2`**](https://www.liquid.ai/blog/lfm3-dflash2) ドラフトモデル（`LFM Open License v1.0`）を公開；Langfuse が [**MCP Gateway**](https://langfuse.com/changelog/2026-12-21-ai-gateway-mcp-gateway) を追加（OSS [`v4.101.0`](https://github.com/langfuse/langfuse/releases/tag/v4.101.0)）；GMO ペパボが [ロリポップ！AIゲートウェイ国産 AI 提携](https://prtimes.jp/main/html/rd/p/000005635.000000136.html)を発表；安定版ピンを [Claude Code `v2.1.354`](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)・[Claude Agent SDK Python `v0.2.201`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.201)＆[TS `v0.3.354`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.354)・[OpenClaw `v2026.12.17`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.17)・[MCP Python SDK `v2.4.1`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)・[MiniMax OpenAgentCore `v0.28.0`](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.28.0)・[Vercel AI SDK `ai@7.1.17`](https://github.com/vercel/ai/releases/tag/ai%407.1.17) へ更新し、非昇格 [`llama.cpp` `b13583`](https://github.com/ggml-org/llama.cpp/releases/tag/b13583)・[Codex `rust-v0.180.0-alpha.19`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.19) も反映；あわせて [Reflection AI Beam 2.0 Base（TAP）](https://reflection.ai/blog/beam2-base-access)、[OpenRouter Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/)、GitHub Copilot での [Claude Opus/Sonnet 5.6 GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)＆[GPT-Ada プライベートプレビュー](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)、[Tencent Hunyuan Hy-World 3](https://arxiv.org/abs/2612.34622)、[Microsoft Threat Intelligence『Beyond ARTEX』（`CyberStrikeAI` 攻撃エージェント基盤報告）](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/)、[Arctic Wolf による RAD Security 買収合意](https://arcticwolf.com/resources/press-releases/arctic-wolf-announces-intent-to-acquire-rad-security-to-help-organizations-secure-agentic-ai/)、[NTT グループ AI 時代暗号／PQC 移行提案](https://www.ntt.com/about-us/press-releases/news/article/2026/1221.html)（🇯🇵）を追記。 | フロンティア / 公開 |
| **2026-12-22（夜）** | **モデル・安全・政策**：Moonshot AI が [**Kimi K3.2 Flash（`k3.2-flash`）**](https://www.kimi.ai/blog/kimi-k3-2-flash) を発表（1M 文脈・画像／動画ネイティブ対応・Kimi Code＆アプリ展開中、$0.30/$1.20 API・重みは今後数週間以内）；Subquadratic が [**SubQ Savant 1.5**](https://subq.ai/subq-savant-1-5) を発表（4M 文脈、$0.10/$0.01/$0.50）；Anthropic が内部 **Model 8** の 14 日間[**速度制限パイロット**](https://www.anthropic.com/news/piloting-a-speed-limit)（能力研究比率 ~0.3% 対 ~12%）・[Opus 5.6 既定データ保持](https://claude.com/changelog/claude-opus-5-6-data-retention)・Defense Access 層・[思考要約ストリーミング廃止](https://claude.com/changelog/thinking-summaries-no-longer-stream)を公表；米下院が **`S. 6088`**（*Export Controls Modernization Act of 2026*）を **331–0** で可決（[Roll Call 382](https://clerk.house.gov/evs/2026/roll382.xml)）し登録法案化（[GPO ENR](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)、大統領署名待ち）；Future of Life Institute が [***AI Safety Index: Winter 2026***](https://futureoflife.org/ai-safety-index-winter-2026/) を公開。**サプライチェーン安全**：[JFrog LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)（約 9,100 件の悪性 `skills.sh` スキル、[Vero Security](https://www.vero.security/blog/skills-sh-leaderboard-infostealer) が macOS/Linux ビーコン確認）および公式確認済み [**`pymilvus 3.0.6`** PyPI 侵害](https://github.com/milvus-io/pymilvus/issues/4037)（削除済み、`3.0.5` 固定推奨）。**エコシステム＆ピン**：[Google Antigravity Mobile](https://antigravity.google/blog/antigravity-mobile/) GA（Android/iOS/iPadOS）、[OpenHands の micro1 合流合意](https://www.openhands.dev/blog/openhands-joins-micro1)（＆[`v1.58.0`](https://github.com/OpenHands/OpenHands/releases/tag/v1.58.0)）、[Amazon × Instinct Shopping MCP](https://www.aboutamazon.com/news/retail/amazon-instinct-alexa-for-shopping)、[Meta Muse 向け Mercari MCP](https://about.mercari.com/press/news/articles/20261222_muse/)、[SolidCraft `v0.69.1`](https://github.com/tangency-labs/solidcraft)、[ServiceNow CSP `v0.19`](https://craftsharingprotocol.org/)、[Box MCP File Uploads](https://blog.box.com/box-and-anthropic-expand-partnership-power-secure-agentic-work-across-enterprise-content)、[groundcover Investigations](https://www.groundcover.com/blog/introducing-groundcover-investigations)；安定版ピンを [Claude Code `v2.1.355`](https://github.com/anthropics/claude-code/releases/tag/v2.1.355)・[Claude Agent SDK Python `v0.2.202`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.202)＆[TS `v0.3.355`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.355)・[Qwen Code `v0.31.0`](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.0)＆[`sdk-typescript-v0.1.60`](https://github.com/QwenLM/qwen-code/releases/tag/sdk-typescript-v0.1.60)・[`deepagents-code==0.2.29`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.29)・[OpenClaw 延長安定版 `v2026.11.34`](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)・[SGLang `v1.0.1`](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)・[FastMCP `v4.2.11`](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.11) / `v3.4.17` / `@prefecthq/fastmcp-ts@1.20.1`・[`n8n@3.7.4`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.4)（Latest）/ 2.x [`n8n@2.50.18`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.18) へ更新し、非昇格 [`llama.cpp` `b13599`](https://github.com/ggml-org/llama.cpp/releases/tag/b13599)・[Codex `rust-v0.180.0-alpha.24`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.24)・[Copilot CLI `v1.0.130-3`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-3)・[OpenCode `cli-rs-v0.1.0-preview.7`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.7) も反映。 | フロンティア / セキュリティ / 政策 |
| **2026-12-22（深夜）** | **安全・政策・研究**：[ホワイトハウス SI Force 法執行メモ](https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf)がエージェンティック SI による違法行為への既存法適用を明示；[METR による Anthropic エージェント制御・監視システムの独立常駐評価](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)および別個の[最悪ケースミスアライメント評価](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)；[Cloudflare 脅威報告](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/)（12/1 以降 AOF による REACT 緊急対応要請が 3,000% 急増）；[ポルトガル政府が AI 駆動サイバー攻撃急増を受けサイバー危機室を警戒モードで起動](https://portugal.gov.pt/pt/gc25/comunicacao/noticias/ciberseguranca-gabinete-de-crise-ativado-em-modo-de-alerta-)；[NVIDIA Nemotron-Labs Dory2.0-4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)（`OpenMDW-1.1` 4B ループ型公開重み）；[OpenAI 推論研究ジョブ向けセーフティケース義務化（IM2）](https://openai.com/index/openai-safety-cases-update/)＆[ChatGPT for Financial Services の GPT-6.3 Astra 更新](https://openai.com/index/chatgpt-financial-services-updates/)；[Google DeepMind Security Oversight Agent](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) プレビュー（Antigravity Auto モード＆Gemini コード実行）；[**Mistral Discovery**](https://mistral.ai/news/mistral-discovery/) 科学研究提携；[Prime Intellect INTELLECT-5-mini](https://www.primeintellect.ai/pretraining)（87B/3.6B 稼働、結果のみ・自律運用 91.6% グッドプット）；[Google/RadixArk GLM-5.3-Flash Ironwood TPU 分離サービング](https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/)；[Figure AI『The Loop』](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale)（400 台の F.03 ヒューマノイドによるフリート規模実世界 RL）；[Chroma Cloud 提供終了](https://www.trychroma.com/cloud-wind-down)完了（12/22 読込停止、Apache-2.0 ChromaDB は継続）；[DeepMind Gemini ポストトレーニング Q&A](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)（Helium が Gemini アプリエージェント既定化）；[Mistral Vibe Max](https://mistral.ai/pricing/)（`$74.99/月`、Pro の 5 倍利用枠）。**アプリ・SDK・ピン更新**：[Cognition Devin Mobile](https://devin.ai/mobile) iOS GA、[LM Studio Bionic for iOS](https://lmstudio.ai/blog/bionic-ios) GA（デスクトップ [0.4.32](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.32) 併記）、[Claude プロジェクト間メッセージングベータ](https://claude.com/changelog/projects-can-message-each-other)＆[Claude Code 実験的 Advisor 2027-01-05 既定オフ化](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)；安定版ピンを [OpenClaw `v2026.12.18`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.18)・[Claude Code `v2.1.356`](https://github.com/anthropics/claude-code/releases/tag/v2.1.356)・[Claude Agent SDK Python `v0.2.203`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.203)＆[TS `v0.3.356`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.356)・[LangGraph `1.3.6`](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)・[LiveKit Agents `1.9.7`](https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.7)・[Vercel AI SDK `ai@7.1.18`](https://github.com/vercel/ai/releases/tag/ai%407.1.18)・[`deepagents==0.7.55`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.55)・[Langfuse `v4.103.0`](https://github.com/langfuse/langfuse/releases/tag/v4.103.0)・[GitHub MCP Server `v2.4.2`](https://github.com/github/github-mcp-server/releases/tag/v2.4.2)・[Qdrant `v1.21.0`](https://github.com/qdrant/qdrant/releases/tag/v1.21.0)・[OpenCode `v2.6.7`](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)・[OpenAI Agents SDK `v0.29.0`](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0) へ更新し、非昇格 [`llama.cpp` `b13638`](https://github.com/ggml-org/llama.cpp/releases/tag/b13638)・[Codex `rust-v0.181.0-alpha.1`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.1)・[Copilot CLI `v1.0.130-4`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-4)・[OpenCode `cli-rs-v0.1.0-preview.8`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8)・[OpenClaw `v2026.12.21-beta.1`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.1)・[A2A Python `v1.5.0-rc.0`](https://github.com/a2aproject/a2a-python/releases/tag/v1.5.0-rc.0) も反映。 | フロンティア / セキュリティ / 政策 |
| **2026-12-23** | **安定版 CLI/SDK・フレームワーク公開**：[Codex CLI `rust-v0.180.0`](https://github.com/openai/codex/releases/tag/rust-v0.180.0)（`exec`/`review` `--effort`・対象 `workspace-write` 自動承認レビュー既定化・長時間 MCP 進捗表示；非昇格 [`rust-v0.181.0-alpha.6`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.6)）、[Claude Code `v2.1.357`](https://github.com/anthropics/claude-code/releases/tag/v2.1.357)（バグ修正）＆[Agent SDK Python `v0.2.204`](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.204)・[TS `v0.3.357`](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.357)、[Deep Agents `deepagents==0.7.56`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56)＆[`deepagents-code==0.2.30`](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.30)、[Pydantic AI `v2.84.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0)（12/22 23:46Z 公開；Opus/Sonnet 5.6・`Freehand`/Pax・MCP `_meta`）、[LiteLLM `v1.115.0`](https://github.com/BerriAI/litellm/releases/tag/v1.115.0)（12/22 21:49Z 公開；MCP OAuth バインディング＆ガードレール；LTS [`v1.108.34`](https://github.com/BerriAI/litellm/releases/tag/v1.108.34)；非昇格 [`v1.116.0-rc.1`](https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1)）、あわせて非昇格 [`llama.cpp` `b13648`](https://github.com/ggml-org/llama.cpp/releases/tag/b13648)（安定版 `v1.2.0` 維持）・[Copilot CLI `v1.0.130-6`](https://github.com/github/copilot-cli/releases/tag/v1.0.130-6)（安定版 `v1.0.129` 維持）。**エコシステム・研究・政策**：[MiniSkydive](https://arxiv.org/abs/2612.35593)（Apache-2.0 全二重 CUA）、[Cloudflare Responsible AI](https://www.cloudflare.com/trust-hub/responsible-ai/) 文言改定＆オープンウェイト [Clairic](https://huggingface.co/Cloudflare/clairic)、[Alibaba Open Code Review `v1.15.0`](https://github.com/alibaba/open-code-review)＆[LoongSuite Pilot `v1.25.0`](https://github.com/alibaba/loongsuite-pilot)、[Google Agent Skills](https://github.com/google/skills)、テンセント QClaw **2026-12-24** 終了予定＆[WorkBuddy 移行](https://developer.cloud.tencent.com/article/2751310)、国内企業 MCP 公開（[Lancers Pro Brain](https://prtimes.jp/main/html/rd/p/000000262.000010407.html)・[電算 あとふるMCP](https://prtimes.jp/main/html/rd/p/000000050.000041586.html)・[COLSIS Movable Type MCP ベータ](https://prtimes.jp/main/html/rd/p/000000006.000086154.html)）、およびコミュニティ PR #179〜#182（[Mooncatcher Wire MCP](https://www.mooncatcherwire.com/agents/)・[MartLLM](https://martllm.com/)・[Alook](https://alook.ai/multiplayer-ai)・[awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis)）。 | 公開 / コミュニティ |
| **2026-12-23（夜）** | **公開重み・エコシステム・安全**：Z.ai が非ゲート 754B [**GLM-5.4** 公開重み](https://huggingface.co/zai-org/GLM-5.4)（MXFP8/BF16＆[`GLM-5.4-BF16`](https://huggingface.co/zai-org/GLM-5.4-BF16)）を非 OSI 独自 [GLM-5.4 License](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)（売上 10 億米ドル超の商用 MaaS は Z.ai セキュリティ審査要）で公開；Meta Muse が日本で [`freee会計` 連携](https://corp.freee.co.jp/news/20261223personal-business_accounting.html)（🇯🇵）を順次提供開始；[Notion AI / Fireworks AI サブプロセッサ侵害](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor)の下流開示が継続（[カバー株式会社](https://cover-corp.com/news/detail/c2026122301)）；カタログに [Inferrax](https://github.com/erfanzar/inferrax)（MIT Apple Silicon Rust/Metal 4.1 サーバー）、[Harmonic-Reasoning](https://github.com/houlong-xiong/Harmonic-Reasoning)（Apache-2.0 独立 `openpi` 実装）、[KITE by Memoket `v2.0.1`](https://github.com/memoket/memoket-kite/releases/tag/v2.0.1)（Apache-2.0 記号型 MCP メモリ）、[Uber『Designing MCP Gateway』](https://www.uber.com/us/en/blog/designing-mcp-gateway/)、[AWS Strands Evals `v1.14.0` Harness Optimization](https://strandsagents.com/blog/introducing-harness-optimization-strands-evals/)、[Gemini Enterprise マネージド A2A 0.3.0 プロキシ](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)、およびコミュニティ PR #183〜#184（[kibo_fwk](https://github.com/D10S0VSkY-OSS/kibo_fwk)・[Anona Compute](https://compute.anonalabs.com/docs)）を収録。**安定版ピン＆プレリリース**：[Hermes Agent `v1.1.0`](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)・[Agno `v3.3.6`](https://github.com/agno-agi/agno/releases/tag/v3.3.6)（`DocsKnowledge`）・[OpenHands `v1.59.0`](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0)・[Vercel AI SDK `ai@7.1.19`](https://github.com/vercel/ai/releases/tag/ai%407.1.19)・[`n8n@3.7.5`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.5) / 2.x [`n8n@2.50.19`](https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.19)・[Langfuse `v4.104.0`](https://github.com/langfuse/langfuse/releases/tag/v4.104.0) を更新し、非昇格 [`llama.cpp` `b13669`](https://github.com/ggml-org/llama.cpp/releases/tag/b13669)・[Codex `rust-v0.181.0-alpha.9`](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.9)・[OpenCode `cli-rs-v0.1.0-preview.9`](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9)・[OpenClaw `v2026.12.21-beta.2`](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21-beta.2)・[`n8n@3.8.1`](https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.1) も反映。 | 公開 / 重み / コミュニティ |
| **2026-05** | [LangGraph v1.2](https://docs.langchain.com/oss/python/releases/changelog) — LangGraph の公開履歴でランタイムとチェックポイントの改善を記録。 | 履歴 |
| **2026-05** | [Grok 4.3 on Microsoft Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-grok-4-3-on-microsoft-foundry-latest-generation-agentic-capabilities/4517096) — Microsoft が Foundry での Grok 4.3 提供を発表。 | 履歴 |
| **2026 進行中** | A2A Protocol のパートナー組織が 150+ に増加 | プロトコル |
| **2026 進行中** | 開発者の 85% が AI コーディングツールを常用 | 業界 |
| **2026 進行中** | エンタープライズエージェント AI の導入が加速 — "Agents as a Service" が台頭 | 業界 |
| **2026-06** | [ByteDance Seed 2.1 Pro / Turbo](https://seed.bytedance.com) — ByteDance が Seed 2.1 系列を公開。モデル別の提供形態は公式カタログを参照。 | 履歴 |
| **2026-06** | [Fable 5 / Mythos 5 access statement](https://www.anthropic.com/news/fable-mythos-access) — Anthropic がアクセス制限とその後の更新を記録。この過去の声明は現在の提供モデル一覧ではない。 | 履歴 |

---


## 貢献

[CONTRIBUTING.md](CONTRIBUTING.md) をお読みください。**スパム防止の品質ゲート**は中、英、日の 3 言語版すべてに適用されます: 自己宣伝タイプの並列提出 PR は一律拒否されます。

## License

MIT © [Zijian Ni](https://github.com/Zijian-Ni)

---

*最終更新：2026年12月10日。Made with ❤️ by [Zijian Ni](https://github.com/Zijian-Ni)。日本語版は英語版と同期します。不一致がある場合は英語版を正とします。*
