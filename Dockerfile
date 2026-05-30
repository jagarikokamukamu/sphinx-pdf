FROM sphinxdoc/sphinx-latexpdf:latest

# ロケールエラーを回避するための環境変数設定
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

# 必要な基本パッケージ（curl, git, bash, fontconfig）、日本語フォント、およびヘッドレスレンダリング用の chromium をインストール
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    bash \
    fontconfig \
    fonts-noto-cjk \
    chromium \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Fontconfig のフォントマッピング設定ファイルを配置
COPY font_local.conf /etc/fonts/local.conf

# システムフォントキャッシュの更新
RUN fc-cache -fv

# just タスクランナーのインストール
RUN curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to /usr/local/bin

# uv パッケージマネージャーのインストール (公式イメージからバイナリのみをコピー)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# プロジェクトの依存関係をコピーして同期
WORKDIR /workspace
COPY pyproject.toml uv.lock ./
RUN uv sync --system --frozen
