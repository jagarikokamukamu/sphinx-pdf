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

### 1. 開発コンテナの起動 (VS Code推奨)

1. 本プロジェクトフォルダーを VS Code で開きます。
2. 左下の `><` (リモート) ボタンをクリックするか、`F1` キーを押してコマンドパレットを開きます。
3. `Dev Containers: Reopen in Container`（コンテナで再度開く）を選択します。
4. コンテナのビルドと起動が自動的に行われます。コンテナ内には `just`、`uv`、`sphinx`、`chromium` および日本語フォントが最初からセットアップされています。

### 2. コマンドラインでのビルド (just の使用)

コンテナ内のターミナルで以下の `just` コマンドを実行してビルドを行います。

- **PDFドキュメントのビルド**:
  ```bash
  just pdf
  ```
  生成先: `docs/build/latex/sphinxmarkdownpdf.pdf`
  ※ `sphinx-build` の実行過程で、独自のローカルプラグインが自動的に SVG を PDF 変換し、LaTeX 内の参照解決を行います。
  
- **HTMLドキュメントのビルド**:
  ```bash
  just html
  ```
  生成先: `docs/build/html/index.html`

- **両方ビルド**:
  ```bash
  just all
  ```

- **ビルド生成物のクリーンアップ**:
  ```bash
  just clean
  ```

### 3. コンテナ外 (ローカル) からのワンライナー実行

VS Code 開発コンテナを立ち上げずに、ホスト側の PowerShell / ターミナルから直接 Docker を使ってビルドを行うことも可能です。

1. **Docker イメージのビルド** (初回および `requirements.txt`/`Dockerfile` 変更時):
   ```bash
   docker build -t local-sphinx-latexpdf .
   ```

2. **PDFのビルド実行**:
   ```powershell
   docker run --rm -v "${PWD}:/workspace" -w /workspace local-sphinx-latexpdf just pdf
   ```

3. **HTMLのビルド実行**:
   ```powershell
   docker run --rm -v "${PWD}:/workspace" -w /workspace local-sphinx-latexpdf just html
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
