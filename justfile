# Sphinx ビルド用のディレクトリ定義
build_dir := "docs/build"
source_dir := "docs/content"
config_dir := "docs"

# 設定ファイルからPDFファイル名とLaTeX用ファイル名を動的に取得
pdf_filename := shell("python -c 'import tomllib; print(tomllib.load(open(\"docs_config.toml\", \"rb\"))[\"pdf\"][\"filename\"])'")
latex_filename := shell("python -c 'import tomllib; name=tomllib.load(open(\"docs_config.toml\", \"rb\"))[\"pdf\"][\"filename\"]; print(name.replace(\".pdf\", \".tex\"))'")

# ロケールエラーを回避するための環境変数設定
export LANG := "C.UTF-8"
export LC_ALL := "C.UTF-8"


# デフォルトレシピ：利用可能なコマンド一覧を表示
default:
    @just --list

# PDF ドキュメントをビルド
pdf:
    # 1. Sphinx で LaTeX 中間生成物と変換後の PDF 画像を出力
    sphinx-build -c {{config_dir}} -b latex {{source_dir}} {{build_dir}}/latex
    # 2. 生成された PDF 画像を使用して LaTeX をコンパイル
    cd {{build_dir}}/latex && latexmk -r latexmkjarc -pdfdvi -dvi- -ps- {{latex_filename}}
    # 3. 最終出力である PDF のみを取り出して docs/build/pdf/ に配置
    mkdir -p {{build_dir}}/pdf
    cp {{build_dir}}/latex/{{pdf_filename}} {{build_dir}}/pdf/

# HTML ドキュメントをビルド
html:
    sphinx-build -c {{config_dir}} -M singlehtml {{source_dir}} {{build_dir}}

# PDF および HTML の両方をビルド
all: pdf html

# ビルド生成物をクリーンアップ
clean:
    rm -rf {{build_dir}}
