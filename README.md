# Paper to Interactive Exposition

論文・修士論文・研究報告書を、数学的・科学的に正確で、インタラクティブに学べる学術ウェブサイトへ変換するための汎用プロンプト／Agent Skillです。

数学、物理、統計、機械学習、工学、実証研究などに対応する設計です。特定の論文、著者、技術スタック、章数に依存しません。実際のソースと利用可能なツールに応じて制作手順を調整します。

## 使い方

### 1. ChatGPTなどで使用する

`MASTER_PROMPT.md` を新しい会話に貼り付けるかファイルとして渡し、対象の論文を添付します。例えば次のように指示してください。

```text
添付論文を基に、インタラクティブな学術解説サイトを制作してください。
MASTER_PROMPT.md の制作手順と品質基準に従ってください。
対象読者：学部4年生・大学院生
サイト言語：英語
進め方：段階承認型（まず構成案のみ）
新規研究結果：追加しない
納品形式：GitHub Pages対応の静的サイト一式とZIP
```

一括制作の場合は「進め方：一括制作。内部で各工程を検証し、完成品を納品」と指定してください。査読・レビューのみの場合は「変更せず監査報告を作成」と指定します。

### 2. スキル対応のエージェントで使用する

`skills/paper-to-interactive-exposition/` ディレクトリ全体を、利用するエージェントが認識するスキル配置先にコピーまたは登録します。`SKILL.md` だけでなく `references/`、`templates/`、`scripts/` も一緒に置いてください。配置方法はホストによって異なります。認識されたスキルを明示的に呼び出し、論文とプロジェクト条件を渡します。

構造は YAML front matter と Markdown 本文を持つ Agent Skills 形式を採用しています。特定製品上でのインストール・自動呼び出しは未検証です。非対応の環境でも `MASTER_PROMPT.md` が利用できます。

参考：[Agent Skills specification](https://agentskills.io/specification) · [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)

### 3. GitHubで管理する

ZIPを展開し、ルートのファイルと `skills/` をリポジトリに保存します。今後の改善をコミットで管理してください。これはウェブサイトそのものではなく、ウェブサイトを制作・レビューするための再利用可能な手順集です。自動デプロイや外部サービスへのアクセスを行うものではありません。

## ファイル構成

```text
paper-to-interactive-exposition/
├── README.md
├── FIRST_PROMPT.md               # 制作開始時の短い指示
├── MASTER_PROMPT.md              # 1ファイルで利用できる完全版
├── EXAMPLES.md                   # 論文タイプ別・工程別の実行指示例
├── VERIFICATION.md
└── skills/paper-to-interactive-exposition/
    ├── SKILL.md                  # エージェント向け入口
    ├── references/               # 6分野の詳しい指針
    ├── templates/                # 設計・出典・図・監査・修正指示の雛形
    └── scripts/validate_site.py  # 静的HTML検査
```

## 制作フロー

1. 原稿・資料の調査と出典対応表
2. 教育的な全体構成と前提知識の整理
3. 数学・科学的内容設計と検証
4. 図・シミュレーションの仕様策定
5. 学術的なデザインと技術構成
6. 代表章の実装、承認、全体実装
7. 数学・教育・文章・UI/UX・技術の個別監査
8. 統合・修正・再検証
9. モジュール化された静的サイトと公開手順の納品

## 特に重視すること

- 数式・研究課題・対象モデルを説明する前に、その定義と仮定を提示する。
- 原稿由来の主張、補足証明、独立した新規結果、数値例、未解決問題を区別する。
- 実際に計算した結果と模式図を区別し、誤差や限界を明示する。
- 学術記事としての自然な文章と読みやすいデザインを優先する。
- 各修正で既存の数式・データ・リンク・操作機能を保持する。
- 実施していないテストや確認を成功として報告しない。

## 静的検査ツール

Python 3.9以上（標準ライブラリのみ）。公開用HTMLディレクトリに対して実行します。

```bash
python3 skills/paper-to-interactive-exposition/scripts/validate_site.py path/to/docs
```

重複ID、一部のローカルHTMLリンク・アセット参照・アンカーを検査します。数式の正確性、JavaScriptで生成されるリンク、CSS URL、外部URL、ブラウザ描画やアクセシビリティは別途検証が必要です。

## モバイル安定性（必須）

長い論文では、ソースを分割するだけではブラウザのメモリ負荷は減りません。設計段階から数式の段階描画、図の遅延初期化、Canvas・Workerのリソース管理、章別ページの選択肢を検討します。`skills/paper-to-interactive-exposition/references/mobile-stability.md` に具体的な設計・計測・実機検証手順をまとめています。Chromiumのモバイル表示と実機iOS Safariの確認は区別し、未実施の検証は明示します。GitHub Pagesの公開結果も別途確認します。
