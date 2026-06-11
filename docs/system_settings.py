# =============================================================================
#  環境構築者用システム設定 (System Settings)
# =============================================================================

# 1. システム環境設定
language = "ja"

# 2. プラグイン（拡張機能）の有効化
sphinx_extensions = [
    "myst_parser",
    "sphinx.ext.mathjax",
    "sphinx_chromium_svg",
]

# MyST-Parser で有効にする記法機能
myst_features = [
    "dollarmath",
    "amsmath",
    "colon_fence",
]

# 3. HTML出力用の見た目テーマ設定
html_theme = "alabaster"

# 4. LaTeX用の詳細なシステム・スタイル設定
latex_document_classes = {
    "manual": "jsbook",
    "howto": "jreport",
}

# LaTeXの出力スタイル（フォントマクロ等の調整）
latex_preamble = r"""
\usepackage[utf8]{inputenc}
% 英語・日本語の明朝体マクロを強制的にゴシック体（サンセリフ）に割り当て
\let\rmdefault\sfdefault
\let\mcdefault\gtdefault
"""

# Sphinx固有のLaTeXレイアウト微調整
sphinx_latex_setup = "verbatimwrapslines=true, verbatimwithframe=false"
