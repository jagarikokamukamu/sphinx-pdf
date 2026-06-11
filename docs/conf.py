# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# 読み込みパスの追加
sys.path.append(os.path.abspath(".."))  # プロジェクトルート (document_settings用)
sys.path.append(os.path.abspath("."))   # docs/ 直下 (system_settings用)
sys.path.append(os.path.abspath("./extensions"))  # docs/extensions (独自拡張機能用)

import document_settings
import system_settings

# --- 1. 執筆者用設定の反映 ---
project = document_settings.title
author = document_settings.author
copyright = f"2026, {document_settings.author}"
release = document_settings.version

# --- 2. 環境構築者用設定の反映 ---
language = system_settings.language
extensions = system_settings.sphinx_extensions
myst_enable_extensions = system_settings.myst_features
html_theme = system_settings.html_theme

# --- 3. パス関連設定の自動マッピング ---
templates_path = ["content/_templates"]
html_static_path = ["content/_static"]
exclude_patterns = []

# --- 4. LaTeX詳細設定の自動組み立て ---
latex_engine = "uplatex"
latex_docclass = system_settings.latex_document_classes
latex_elements = {
    "sphinxsetup": system_settings.sphinx_latex_setup,
    "papersize": document_settings.paper_size,  # 執筆者設定から自動反映
    "pointsize": document_settings.font_size,   # 執筆者設定から自動反映
    "extraclassoptions": "uplatex",
    "preamble": system_settings.latex_preamble,
}

# --- 5. 最終PDF成果物の設定マッピング ---
from typing import NamedTuple, Literal

class DocumentConfig(NamedTuple):
    source_index: str
    pdf_filename: str
    title: str
    author: str
    layout_type: Literal["manual", "howto"]

# layoutのバリデーション
layout_type = document_settings.layout
if layout_type not in ("manual", "howto"):
    raise ValueError(
        f"Invalid layout '{layout_type}' in document_settings.py. "
        "Must be either 'manual' or 'howto'."
    )

pdf_filename = document_settings.pdf_filename
latex_filename = pdf_filename.replace(".pdf", ".tex")

raw_latex_documents = [
    DocumentConfig(
        source_index="index",
        pdf_filename=latex_filename,
        title=project,
        author=author,
        layout_type=layout_type
    )
]
latex_documents = [tuple(doc) for doc in raw_latex_documents]
