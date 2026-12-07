"""发布前修剪上游邮件正文中的无关尾部（不改其他模块与格式）。"""

from __future__ import annotations

import re

# 最后一个模块尾部常带的「期货日历」及后续编号列表
_FUTURES_CALENDAR = re.compile(
    r"[【\[]?\s*期货日历\s*[|｜]\s*下周重要期货(?:数据)?和事件一览\s*[】\]]?\s*"
    r"(?:\d+\.\s*[^\n【]*)*",
    re.IGNORECASE,
)

_FUTURES_CALENDAR_HEAD = re.compile(
    r"[【\[]?\s*期货日历\s*[|｜]\s*下周重要期货(?:数据)?和事件一览\s*[】\]]?",
    re.IGNORECASE,
)


def strip_futures_calendar_tail(text: str) -> str:
    if not text:
        return text
    m = _FUTURES_CALENDAR.search(text)
    if m:
        return text[: m.start()].rstrip()
    m2 = _FUTURES_CALENDAR_HEAD.search(text)
    if m2:
        return text[: m2.start()].rstrip()
    return text


def _strip_html_trailing_breaks(fragment: str) -> str:
    return re.sub(r"(?:<br\s*/?>\s*)+$", "", fragment, flags=re.IGNORECASE).rstrip()


def strip_futures_calendar_tail_html(html: str) -> str:
    if not html:
        return html
    m = _FUTURES_CALENDAR_HEAD.search(html)
    if not m:
        return html
    return _strip_html_trailing_breaks(html[: m.start()])


def sanitize_weekly_body(
    body_text: str, body_html: str | None
) -> tuple[str, str | None]:
    plain = strip_futures_calendar_tail(body_text)
    if body_html:
        html = strip_futures_calendar_tail_html(body_html)
        return plain, html
    return plain, None