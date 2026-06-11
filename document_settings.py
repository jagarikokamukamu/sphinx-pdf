"""執筆者用ドキュメント設定モジュール。

このモジュールでは、ドキュメントのメタデータ、出力されるPDFファイル名、
およびドキュメントの物理的なレイアウト（用紙サイズや文字サイズ）を定義します。
執筆者は、ドキュメントの作成や体裁変更時にこのファイルを編集します。

Attributes:
    title (str): ドキュメントのタイトル。
    author (str): 著者名。
    version (str): ドキュメントのバージョン。
    pdf_filename (str): 出力される成果物PDFのファイル名。
    layout (str): ドキュメントのレイアウトスタイル。
        "manual" (書籍風・jsbookクラス) または "howto" (レポート風・jreportクラス) を指定します。
    paper_size (str): ページの用紙サイズ (例: "a4paper", "b5paper")。
    font_size (str): 基本となるフォントサイズ (例: "10pt", "11pt", "12pt")。
"""

title = "Sphinx Markdown PDF"
author = "jagar"
version = "0.1.0"

pdf_filename = "custom_document_name.pdf"
layout = "manual"

paper_size = "a4paper"
font_size = "10pt"
