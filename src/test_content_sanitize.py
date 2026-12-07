"""content_sanitize 回归用例。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from content_sanitize import sanitize_weekly_body


def main() -> int:
    tail = (
        "据CFTC持仓数据显示，净持仓减少。\n"
        "期货日历 | 下周重要期货数据和事件一览】 1. 周一美国假期 2. 周三EIA"
    )
    body = "【机构最新持仓】\n10月数据正常。\n" + tail
    plain, html = sanitize_weekly_body(
        body,
        "<p>【机构最新持仓】</p><p>10月数据正常。</p><p>期货日历 | 下周重要期货数据和事件一览】 1. 周一</p>",
    )
    assert "期货日历" not in plain, plain
    assert "1. 周一" not in plain, plain
    assert "10月数据正常" in plain
    assert "期货日历" not in html, html
    assert "10月数据正常" in html
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())