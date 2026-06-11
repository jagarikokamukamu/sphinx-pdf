# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
import tomllib

# -- Project information -----------------------------------------------------
# 共通設定ファイルの読み込み
config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../docs_config.toml"))
with open(config_path, "rb") as f:
    config = tomllib.load(f)

project = config["project"]["title"]
copyright = f"2026, {config['project']['author']}"
author = config["project"]["author"]
release = config["project"]["version"]

# layoutのバリデーション
layout_type = config["pdf"]["layout"]
if layout_type not in ("manual", "howto"):
    raise ValueError(
        f"Invalid layout_type '{layout_type}' in docs_config.toml. "
        "Must be either 'manual' or 'howto'."
    )

sys.path.append(os.path.abspath("./extensions"))

# -- General configuration ---------------------------------------------------
extensions = [
    "myst_parser",  # Markdown サポート
    "sphinx.ext.mathjax",  # 数式（MathJax）サポート
    "sphinx_chromium_svg",  # Chromium を使用した SVG 変換
]

# MyST-Parser の拡張機能を有効化
myst_enable_extensions = [
    "dollarmath",  # $ や $$ による数式記述
    "amsmath",  # LaTeX 数式環境（\begin{equation}等）
    "colon_fence",  # コロンを使用したコードブロック
]

templates_path = ["content/_templates"]
exclude_patterns = []

# 日本語設定
language = "ja"

# -- Options for HTML output -------------------------------------------------
html_theme = "alabaster"
html_static_path = ["content/_static"]

# -- Options for LaTeX output ------------------------------------------------
# 日本語PDFのビルドには uplatex エンジンを使用
latex_engine = "uplatex"

# 日本語向けのドキュメントクラス設定
latex_docclass = {
    "manual": "jsbook",
    "howto": "jreport",
}

# LaTeX 生成時の各種パラメータ設定
latex_elements = {
    'sphinxsetup': 'verbatimwrapslines=true, verbatimwithframe=false',
    "papersize": "a4paper",
    "pointsize": "10pt",
    # jsbook クラスに uplatex オプションを渡してエラーを回避
    "extraclassoptions": "uplatex",
    "preamble": r"""
\usepackage[utf8]{inputenc}
% 英語・日本語の明朝体マクロを強制的にゴシック体（サンセリフ）に割り当て
\let\rmdefault\sfdefault
\let\mcdefault\gtdefault
""",
}

# -- Options for PDF document output -----------------------------------------
from typing import NamedTuple, Literal

class DocumentConfig(NamedTuple):
    source_index: str
    pdf_filename: str
    title: str
    author: str
    layout_type: Literal["manual", "howto"]

# PDF出力ファイル名（拡張子を .tex に変換）
pdf_filename = config["pdf"]["filename"]
latex_filename = pdf_filename.replace(".pdf", ".tex")

# 開発時は NamedTuple を使って型安全に定義
raw_latex_documents = [
    DocumentConfig(
        source_index="index",
        pdf_filename=latex_filename,
        title=project,
        author=author,
        layout_type=layout_type
    )
]

# Sphinx (pickle) のシリアライズエラーを回避するため、純粋なタプルのリストに変換して設定
latex_documents = [tuple(doc) for doc in raw_latex_documents]


