"""发布前修剪上游邮件正文中的无关片段（不改其他模块与格式）。"""

from __future__ import annotations

import re

# 仅去掉红框内前缀：「期货日历 | 下周重要期货数据和事件一览】 1. 」；其后日程条目保留
_FUTURES_CALENDAR_LINE_PREFIX = re.compile(
    r"期货日历\s*[|｜]\s*下周重要期货(?:数据)?和事件一览\s*[】\]]?\s*1\.\s*",
    re.IGNORECASE,
)


def strip_futures_calendar_tail(text: str) -> str:
    if not text:
        return text
    return _FUTURES_CALENDAR_LINE_PREFIX.sub("", text)


def strip_futures_calendar_tail_html(html: str) -> str:
    if not html:
        return html
    return _FUTURES_CALENDAR_LINE_PREFIX.sub("", html)


def sanitize_weekly_body(
    body_text: str, body_html: str | None
) -> tuple[str, str | None]:
    plain = strip_futures_calendar_tail(body_text)
    if body_html:
        html = strip_futures_calendar_tail_html(body_html)
        return plain, html
    return plain, None