#!/usr/bin/env python3
"""구글 뉴스 키워드 모니터 — 키워드별 최신 뉴스를 모아 언론사·제목·링크 표로 만들고 지난 실행과 비교해 새 기사만 표시합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
