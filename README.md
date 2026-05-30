# Sphinx-Markdown 日本語PDFおよびHTML生成環境

`sphinxdoc/sphinx-latexpdf` Dockerイメージをベースとした開発コンテナ（Dev Container）を使用して、Markdown（MyST-Parser）によるドキュメントから日本語PDFおよびHTMLをビルドする環境です。
PDFへの高品質な SVG ベクター画像の埋め込みにも対応しています。

## ディレクトリ構成

- `.devcontainer/`: 開発コンテナの設定ファイル（VS Code 連携用）
- `docs/source/`: ドキュメントのソース（Markdown、設定ファイル `conf.py`、画像など）
- `docs/build/`: ビルド生成物の出力先（`just` 実行時に生成されます）
- `Dockerfile`: 開発コンテナのイメージ定義
- `justfile`: `just` コマンド用のタスク定義
- `requirements.txt`: コンテナ内の追加 Python パッケージ

## 必要要件

- Docker Desktop がインストールされ、稼働していること
- VS Code および 「Dev Containers」拡張機能（推奨）
- タスクランナー `just` （オプション、コンテナ内に同梱されています）

## 使用方法

### 1. 開発コンテナの起動 (VS Code推奨)

1. 本プロジェクトフォルダーを VS Code で開きます。
2. 左下の `><` (リモート) ボタンをクリックするか、`F1` キーを押してコマンドパレットを開きます。
3. `Dev Containers: Reopen in Container`（コンテナで再度開く）を選択します。
4. コンテナのビルドと起動が自動的に行われます。コンテナ内には `just`、`sphinx`、`myst-parser`、`librsvg2-bin` (SVG 変換ツール) が最初からインストールされています。

### 2. コマンドラインでのビルド (just の使用)

コンテナ内のターミナルで以下の `just` コマンドを実行してビルドを行います。

*   **PDFドキュメントのビルド**:
    ```bash
    just pdf
    ```
    生成先: `docs/build/latex/sphinxmarkdownpdf.pdf`
    
*   **HTMLドキュメントのビルド**:
    ```bash
    just html
    ```
    生成先: `docs/build/html/index.html`

*   **両方ビルド**:
    ```bash
    just all
    ```

*   **ビルド生成物の削除**:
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

## SVG画像の使用方法

本環境では、Markdown ファイル内に以下のように SVG 画像を埋め込むことができます。

```markdown
![説明](images/image.svg)
```

- **HTML出力時**: SVG はそのままブラウザで表示されます。
- **PDF出力時**: `sphinx.ext.imgconverter` 拡張機能が `rsvg-convert` を内部で呼び出し、SVG を自動的に PDF 形式のベクター画像に変換してから埋め込みます。これにより解像度が劣化することなく美しく印刷・表示されます。
