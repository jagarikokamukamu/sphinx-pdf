"""Chromium を用いて SVG を PDF 画像に自動変換する Sphinx 拡張機能。

Sphinx 標準の画像変換パイプライン（`ImageConverter`）に適合し、
SVG 画像を検知した際にヘッドレス Chromium を使用して余白なしの PDF ベクター画像を出力します。
これにより、LaTeX ビルド時に SVG 画像が自動的に PDF として埋め込まれます。
"""

import os
import re
import subprocess
import xml.etree.ElementTree as ET
from sphinx.transforms.post_transforms.images import ImageConverter
from sphinx.util import logging

logger = logging.getLogger(__name__)

class ChromiumSvgConverter(ImageConverter):
    """ヘッドレス Chromium を用いて SVG から PDF へ変換を行うコンバーター。"""
    
    conversion_rules = [
        ('image/svg+xml', 'application/pdf'),
    ]

    def is_available(self) -> bool:
        """Chromium がシステムに存在し、実行可能かを確認します。

        Returns:
            bool: Chromium が利用可能であれば True、それ以外は False。
        """
        try:
            subprocess.run(
                ["chromium", "--version"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True
            )
            return True
        except Exception:
            return False

    def _get_svg_size(self, filepath: str) -> tuple[float, float]:
        """SVG ファイルから幅と高さを取得します。

        `<svg>` 要素の `width` と `height` 属性から数値部分を抽出します。

        Args:
            filepath (str): 解析対象の SVG ファイルパス。

        Returns:
            tuple[float, float]: (幅, 高さ) のピクセル単位のタプル。取得失敗時は (350.0, 170.0) を返します。
        """
        try:
            tree = ET.parse(filepath)
            root = tree.getroot()
            width_str = root.attrib.get('width', '350px')
            height_str = root.attrib.get('height', '170px')
            
            w = float(re.search(r'[\d\.]+', width_str).group())
            h = float(re.search(r'[\d\.]+', height_str).group())
            return w, h
        except Exception as e:
            logger.warning(f"Chromium SVG: SVG サイズ解析中にエラーが発生しました: {e}")
            return 350.0, 170.0

    def convert(self, _from: str, _to: str) -> bool:
        """ヘッドレス Chromium を使用して SVG を PDF にレンダリングします。

        一時的な SVG ファイルを作成し、@page スタイルによる余白ゼロ指定を注入した上で
        Chromium の PDF 印刷機能を用いて出力します。

        Args:
            _from (str): 変換元の SVG ファイルパス。
            _to (str): 変換先の PDF 出力先パス。

        Returns:
            bool: 変換が成功した場合は True、失敗した場合は False。
        """
        w, h = self._get_svg_size(_from)
        temp_svg_path = _from + ".temp.svg"
        
        try:
            with open(_from, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # 余白なしで画像サイズピッタリに PDF を印刷するための CSS スタイル
            page_style = f"\n<style>@page {{ size: {w}px {h}px; margin: 0; }} body {{ margin: 0; padding: 0; }}</style>\n"
            
            if "</svg>" in content:
                modified_content = content.replace("</svg>", f"{page_style}</svg>")
            else:
                modified_content = content + page_style
                
            with open(temp_svg_path, 'w', encoding='utf-8') as f:
                f.write(modified_content)
                
            cmd = [
                "chromium",
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                f"--print-to-pdf={_to}",
                "--no-pdf-header-footer",
                temp_svg_path
            ]
            
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            logger.info(f"Chromium SVG: 変換が完了しました: {_from} -> {_to}")
            return True
        except Exception as e:
            logger.error(f"Chromium SVG: {_from} の変換中にエラーが発生しました: {e}")
            return False
        finally:
            if os.path.exists(temp_svg_path):
                os.remove(temp_svg_path)

def setup(app):
    """Sphinx 拡張機能の初期化処理。"""
    app.add_post_transform(ChromiumSvgConverter)
    return {
        'version': '0.1.0',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
