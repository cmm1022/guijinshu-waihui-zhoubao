"""content_sanitize 回归用例。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from content_sanitize import sanitize_weekly_body


def main() -> int:
    body = (
        "【本周关注】\n"
        "期货日历 | 下周重要期货数据和事件一览】 1. 12月8日待定，中国公布11月贸易帐数据\n"
        "12月9日01:00，EIA公布月度短期能源展望报告\n"
        "12月10日3:00，美联储FOMC公布利率决议和经济预期摘要\n"
    )
    plain, html = sanitize_weekly_body(
        body,
        "<p>期货日历 | 下周重要期货数据和事件一览】 1. 12月8日待定，中国公布11月贸易帐数据<br>"
        "12月9日01:00，EIA公布月度短期能源展望报告</p>",
    )
    assert "期货日历" not in plain
    assert "12月8日待定，中国公布11月贸易帐数据" in plain
    assert "12月9日01:00" in plain
    assert "【本周关注】" in plain
    assert "期货日历" not in html
    assert "12月8日待定" in html
    assert "12月9日01:00" in html
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())