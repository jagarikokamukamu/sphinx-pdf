# Sphinx-Markdown 日本語PDFおよびHTML生成環境

`sphinxdoc/sphinx-latexpdf` Docker イメージをベースにした開発コンテナ（Dev Container）を使用して、Markdown（MyST-Parser）によるドキュメントから日本語 PDF および HTML をビルドする環境です。
ヘッドレス Chromium を使用した独自のローカル変換プラグインを内蔵しており、Draw.io などの HTML 構造（`foreignObject`）や自動折り返しを含む SVG 画像をレイアウト崩れなく PDF へベクター形式のまま埋め込むことが可能です。

---

## ディレクトリ構成

- `.devcontainer/`: 開発コンテナの設定ファイル（VS Code 連携用、ロケール環境変数設定含む）
- `docs/source/`: ドキュメントのソース（Markdown、設定ファイル `conf.py`）
  - `_ext/`: ローカル拡張機能格納ディレクトリ
    - `sphinx_chromium_svg.py`: ヘッドレス Chromium を用いた独自画像変換プラグイン
  - `_static/` / `_templates/`: 静的ファイル・テンプレート用プレースホルダーディレクトリ（`.gitkeep` により Git 管理）
  - `changes.md`: デフォルト環境からの変更履歴まとめドキュメント
  - `tips.md`: 表幅・自動改ページ対策（`:class: longtable` など）を解説した執筆者向け Tips ドキュメント
- `docs/build/`: ビルド生成物の出力先（`just` 実行時に生成され、`.gitignore` により除外対象）
- `Dockerfile`: 開発コンテナのイメージ定義（ロケール環境変数 `C.UTF-8` 設定、日本語フォント `fonts-noto-cjk`、`chromium`、`fc-cache` 実行など）
- `justfile`: `just` タスクランナー用の定義ファイル
- `requirements.txt`: コンテナ内の追加 Python パッケージ（`myst-parser` 等）
- `pyproject.toml` / `uv.lock`: パッケージ管理ツール `uv` 用の設定・ロックファイル

---

## 必要要件

- Docker Desktop がインストールされ、稼働していること
- VS Code および 「Dev Containers」拡張機能（推奨）
- タスクランナー `just` （オプション、コンテナ内に同梱されています）

---

## 使用方法

本環境は、VS Code の「Dev Containers」拡張機能を使用した開発コンテナ内での利用を想定しています。

### 1. 開発コンテナの起動

1. 本プロジェクトフォルダーを VS Code で開きます。
2. コマンドパレット (`F1` キー) を開き、`Dev Containers: Reopen in Container` を選択します。
3. コンテナのビルドと起動が自動的に行われます。コンテナ内には `just`、`uv`、`sphinx`、`chromium` および日本語フォントが自動でセットアップされます。

### 2. ドキュメントのビルド

コンテナ内のターミナルで以下の `just` タスクを実行してビルドを行います。

- **PDFのビルド**:
  ```bash
  just pdf
  ```
  生成先: `docs/build/latex/sphinxmarkdownpdf.pdf`
  ※ `sphinx-build` の実行過程で、独自のローカルプラグインが自動的に SVG を PDF 変換し、LaTeX 内の参照解決を行います。
  
- **HTMLのビルド**:
  ```bash
  just html
  ```
  生成先: `docs/build/html/index.html`

- **PDFおよびHTMLの両方をビルド**:
  ```bash
  just all
  ```

- **ビルド生成物の削除（クリーンアップ）**:
  ```bash
  just clean
  ```

---

## SVG画像およびテーブルの使用方法

詳細な記述のコツやトラブルシューティングは、ソースフォルダ内の [tips.md](file:///c:/Users/jagar/workspace/sphinx-pdf/docs/source/tips.md) に体系的にまとめられています。

- **SVG 画像の使用**:
  通常通り Markdown 内に画像リンクを記述します。
  ```markdown
  ![画像名](images/image.drawio.svg)
  ```
  ローカルプラグイン `sphinx_chromium_svg` の働きにより、ヘッドレス Chromium が自動で余白を排除して正確なベクター形式の PDF を出力し、LaTeX 内へ美しく埋め込みます。

- **テーブルのレイアウト調整**:
  列数が多い、あるいは英語の長い固有名詞を含むテーブルを作成する場合は、レイアウト崩れを防ぐために明示的に `:widths:` オプションを設定するか、MyST Markdown の `list-table` 構造を活用してください。
