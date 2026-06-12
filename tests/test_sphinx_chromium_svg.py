import os
import tempfile
import concurrent.futures
from pathlib import Path
import pytest
import sys

# docs/extensions をモジュールパスに追加
sys.path.append(str(Path(__file__).parent.parent / "docs" / "extensions"))

from sphinx_chromium_svg import ChromiumSvgConverter

class DummyApp:
    def __init__(self):
        self.config = {}

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <circle cx="50" cy="50" r="40" fill="red" />
</svg>"""

def test_chromium_is_available():
    # Chromiumが利用可能かチェック
    class MockConverter(ChromiumSvgConverter):
        def __init__(self):
            pass
            
    converter = MockConverter()
    assert converter.is_available() is True

def test_concurrent_conversion():
    class MockConverter(ChromiumSvgConverter):
        def __init__(self):
            pass
            
    converter = MockConverter()
    
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        num_files = 20
        svg_files = []
        
        # テスト用のSVGファイル作成
        for i in range(num_files):
            svg_path = temp_path / f"test_{i}.svg"
            svg_path.write_text(SVG_CONTENT, encoding="utf-8")
            svg_files.append(svg_path)
            
        def convert_one(svg_path):
            pdf_path = svg_path.with_suffix(".pdf")
            success = converter.convert(str(svg_path), str(pdf_path))
            return success, pdf_path

        # 10並列で同時変換
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(convert_one, svg_path) for svg_path in svg_files]
            results = [f.result() for f in concurrent.futures.as_completed(futures)]
            
        # 全て成功していることを確認
        for success, pdf_path in results:
            assert success is True
            assert pdf_path.exists()
            assert pdf_path.stat().st_size > 0
