"""環境構築者用システム設定モジュール。

このモジュールでは、Sphinxの拡張機能（プラグイン）、MyST-Parserの機能、
HTML/LaTeX出力のテーマや内部スタイル調整用マクロなどを定義します。
システム管理者やデザイナーが、環境全体の挙動やスタイルを変更する際に編集します。

Attributes:
    language (str): ドキュメントのシステム言語。
    sphinx_extensions (list[str]): 有効化するSphinx拡張機能のリスト。
    myst_features (list[str]): MyST-Parserで有効にする機能のリスト。
    html_theme (str): HTML出力用のテーマスキン名。
    latex_document_classes (dict[str, str]): layoutとLaTeX文書クラスのマッピング。
    latex_preamble (str): LaTeXコンパイル時に注入するスタイル調整用プリアンブルマクロ。
    sphinx_latex_setup (str): Sphinx固有のLaTeX用レイアウト微調整パラメータ。
"""

language = "ja"

sphinx_extensions = [
    "myst_parser",
    "sphinx.ext.mathjax",
    "sphinx_chromium_svg",
]

myst_features = [
    "dollarmath",
    "amsmath",
    "colon_fence",
]

html_theme = "alabaster"

latex_document_classes = {
    "manual": "jsbook",
    "howto": "jreport",
}

latex_preamble = r"""
\usepackage[utf8]{inputenc}
% 英語・日本語の明朝体マクロを強制的にゴシック体（サンセリフ）に割り当て
\let\rmdefault\sfdefault
\let\mcdefault\gtdefault
"""

sphinx_latex_setup = "verbatimwrapslines=true, verbatimwithframe=false"
