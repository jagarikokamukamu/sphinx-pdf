# デフォルトからの変更内容まとめ

本プロジェクトにおいて、Sphinx のデフォルト設定から日本語 PDF/HTML ビルド環境の構築、および SVG 画像の埋め込み対応のために実施した変更内容をまとめます。

---

## 開発コンテナ環境の構築 (`Dockerfile` / `devcontainer.json`)

デフォルトの `sphinxdoc/sphinx-latexpdf` イメージに対し、以下の追加セットアップを実施しました。

- **日本語フォントの統合**:
  - `fonts-noto-cjk` をインストールし、`fc-cache -fv` を実行してシステムに登録しました。これにより、PDF 生成時および画像変換時の日本語文字切れや豆腐化を防止しています。
- **Chromium の導入**:
  - ヘッドレス Chromium (`chromium`) をインストールしました。Draw.io などの SVG 画像に含まれる HTML 構造（`foreignObject`）やテキストの折り返しを正確に解釈し、PDF にレンダリングするために使用します。
- **パッケージマネージャーとツールの導入**:
  - `just` タスクランナーおよび高速パッケージ管理ツール `uv` を導入し、依存関係の解決とビルドタスクの実行を自動化しました。

---

## Sphinx 設定のカスタマイズ (`conf.py`)

Markdown 記述、日本語レイアウト、およびローカルプラグイン適用のために、以下の設定変更を行いました。各変更箇所のデフォルト設定からの差分（diff）は以下の通りです。

### パス追加と拡張機能の有効化

ローカルプラグインを格納するディレクトリを検索パスに追加し、Markdown (MyST-Parser)、数式（MathJax）、および独自プラグインを有効化しました。

```diff
+ import os
+ import sys
+ sys.path.append(os.path.abspath("./_ext"))
+ 
  # -- General configuration ---------------------------------------------------
- extensions = []
+ extensions = [
+     'myst_parser',              # Markdown サポート
+     'sphinx.ext.mathjax',        # 数式（MathJax）サポート
+     'sphinx_chromium_svg',      # Chromium を使用した SVG 変換
+ ]
+ 
+ # MyST-Parser の拡張機能を有効化
+ myst_enable_extensions = [
+     'dollarmath',               # $ や $$ による数式記述
+     'amsmath',                  # LaTeX 数式環境（\begin{equation}等）
+ ]
```

### 言語の設定

言語を日本語 (`ja`) に設定しました。

```diff
  templates_path = ['_templates']
  exclude_patterns = []
  
+ # 日本語設定
+ language = 'ja'
  
  # -- Options for HTML output -------------------------------------------------
  html_theme = 'alabaster'
  html_static_path = ['_static']
```

### LaTeX 出力およびフォントゴシック体統一の設定

日本語 PDF のビルドに対応させるための uplatex エンジン、日本語ドキュメントクラスを設定し、プリアンブルで英文・和文すべてのフォントをゴシック体に統一しました。

```diff
+ # -- Options for LaTeX output ------------------------------------------------
+ # 日本語PDFのビルドには uplatex エンジンを使用
+ latex_engine = 'uplatex'
+ 
+ # 日本語向けのドキュメントクラス設定
+ latex_docclass = {
+     'manual': 'jsbook',
+     'howto': 'jreport',
+ }
+ 
+ # LaTeX 生成時の各種パラメータ設定
+ latex_elements = {
+     'papersize': 'a4paper',
+     'pointsize': '10pt',
+     # jsbook クラスに uplatex オプションを渡してエラーを回避
+     'extraclassoptions': 'uplatex',
+     'preamble': r'''
+ \usepackage[utf8]{inputenc}
+ % 英語・日本語の明朝体マクロを強制的にゴシック体（サンセリフ）に割り当て
+ \let\rmdefault\sfdefault
+ \let\mcdefault\gtdefault
+ ''',
+ }
```

---

## 独自ローカルプラグインの導入 (`sphinx_chromium_svg.py`)

SVG 画像（特に Draw.io 由来の HTML テキストを含むもの）をレイアウト崩れなく PDF に埋め込むため、Sphinx の標準画像変換パイプラインに介入する独自のプラグインを実装しました。

- **機能の統合**:
  - `sphinx.transforms.post_transforms.images.ImageConverter` クラスを継承する `ChromiumSvgConverter` を実装し、`sys.path` 経由で拡張機能 `'sphinx_chromium_svg'` として `conf.py` に追加しました。
- **変換ロジック**:
  - ビルドプロセス中に SVG 画像を検知した際、XML パースにより画像の正確なサイズを取得。
  - 余白をゼロにする CSS スタイル（`@page { size: Wpx Hpx; margin: 0; }`）を一時的に注入し、ヘッドレス Chromium の印刷機能を用いて余白のない PDF 画像（ベクター形式）を生成します。
  - 生成された PDF 画像は、Sphinx の標準処理により LaTeX ビルドプロセスに自動で引き渡されます。外部スクリプトによる LaTeX ソースコード（`.tex`）のテキスト置換は不要となりました。
  - SVG 内の `switch` ブロックに含まれる「`Text is not SVG`」の警告テキストの重複描画も自動的に回避されます。

## ビルドタスクの自動化 (`justfile`)

一連のビルド操作を簡単に行えるよう、`justfile` にタスクを定義しました。また、コンテナ内でのビルド時に発生する Python のロケールエラーを回避するため、環境変数を明示的にエクスポートする設定を追加しています。

```diff
+ # ロケールエラーを回避するための環境変数設定
+ export LANG := "C.UTF-8"
+ export LC_ALL := "C.UTF-8"
+ 
  # PDF ドキュメントをビルド
  pdf:
-     # 1. LaTeX 中間生成物および画像の出力 (PDFコンパイルはまだ行わない)
-     sphinx-build -b latex {{source_dir}} {{build_dir}}/latex
-     # 2. 中間出力された崩れたPDF画像を Chromium を用いて完璧なPDFに上書き置換
-     @just render-svgs
-     # 3. 上書きされた完璧な画像を使用して LaTeX をコンパイル
-     cd {{build_dir}}/latex && latexmk -r latexmkjarc -pdfdvi -dvi- -ps- 'sphinxmarkdownpdf.tex'
+     # 1. Sphinx で LaTeX 中間生成物と変換後の PDF 画像を出力
+     sphinx-build -b latex {{source_dir}} {{build_dir}}/latex
+     # 2. 生成された PDF 画像を使用して LaTeX をコンパイル
+     cd {{build_dir}}/latex && latexmk -r latexmkjarc -pdfdvi -dvi- -ps- 'sphinxmarkdownpdf.tex'
```

---

## コンテナ内のロケールエラー (`locale.Error`) 対策

コンテナ環境内の Python および Sphinx が OS 側のロケール設定不足により `locale.Error: unsupported locale setting` を発生させてクラッシュする問題を回避するため、システム全体のロケール環境変数を `C.UTF-8` に統一しました。

### Dockerfile への環境変数追加
```diff
  FROM sphinxdoc/sphinx-latexpdf:latest
  
+ # ロケールエラーを回避するための環境変数設定
+ ENV LANG=C.UTF-8
+ ENV LC_ALL=C.UTF-8
+ 
  # 必要な基本パッケージのインストール...
```

### devcontainer.json への環境変数追加
VS Code 経由で開発コンテナが起動された際に自動で環境変数が注入されるよう `"containerEnv"` を定義しました。
```diff
      "dockerfile": "../Dockerfile",
      "context": ".."
    },
+   "containerEnv": {
+     "LANG": "C.UTF-8",
+     "LC_ALL": "C.UTF-8"
+   },
    "customizations": {
```
