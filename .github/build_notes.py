"""Render three bilingual topics from a single public DeployPop snapshot."""

from datetime import date
from html import escape
from pathlib import Path
import re
import subprocess

START = "<!-- deploypop:start -->"
END = "<!-- deploypop:end -->"
LOG = "https://github.com/deploypop/.github/blob/main/build-log/README.md"
README = Path(__file__).resolve().parent.parent / "README.md"


def topics(text):
    """The log appends level-three topics within each dated section."""
    days = {}
    for section in re.split(r"^## ", text, flags=re.M)[1:]:
        stamp, _, body = section.partition("\n")
        day = date.fromisoformat(stamp.strip())
        if day in days:
            raise ValueError("Duplicate log date")
        entries = []
        for block in re.split(r"^### ", body, flags=re.M)[1:]:
            title, _, content = block.strip().partition("\n")
            if not title.strip() or not content.strip():
                raise ValueError("Missing title or content")
            entries.append((title.strip(), content.strip()))
        if not entries:
            raise ValueError("Expected a topic under each date")
        days[day] = entries
    return days


def plain(text):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]+\)", r"\1", text)
    return " ".join(text.replace("**", "").replace(chr(96), "").split())


def cell(text):
    # Log contents are text, never active Markdown, HTML or external image URLs.
    return re.sub(r"([\\\[\]|*_~])", r"\\\1", escape(text, quote=False))


def summary(body):
    paragraph = plain(body.split("\n\n", 1)[0])
    sentences = re.findall(r"[^。！？]+[。！？]?", paragraph)
    if not sentences:
        raise ValueError("No summary available")
    lead = sentences[0]
    if len(sentences) > 1 and "](" in body.split("。", 1)[0] and len(lead) < 30:
        return sentences[1] if len(sentences[1]) <= 64 else lead
    if len(lead) < 18 and len(sentences) > 1 and len(lead + sentences[1]) <= 64:
        lead += sentences[1]
    if len(lead) <= 64:
        return lead
    # Keep a short natural clause where possible.
    cut = max(lead.rfind(mark, 20, 52) for mark in "，；。")
    return lead[:cut if cut > 0 else 50].rstrip() + "…"


def render(profile, en, zh):
    if profile.count(START) != 1 or profile.count(END) != 1 or profile.index(START) >= profile.index(END):
        raise ValueError("Expected one ordered pair of profile markers")
    english, chinese = topics(en), topics(zh)
    rows = []
    for day in sorted(english.keys() | chinese.keys(), reverse=True):
        if len(english.get(day, [])) != len(chinese.get(day, [])):
            raise ValueError("Bilingual logs out of sync")
        for (title, _), (_, body) in reversed(list(zip(english[day], chinese[day]))):
            anchor = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            if not re.fullmatch(r"[a-z0-9_-]+", anchor):
                anchor = day.isoformat()
            rows.append(f"| {day:%m/%d} | [{cell(plain(title))}]({LOG}#{anchor}) | {cell(summary(body))} |")
            if len(rows) == 3:
                break
        if len(rows) == 3:
            break
    if len(rows) < 3:
        raise ValueError("Incomplete source, keeping existing notes")
    table = "\n".join(["| 日期 | Topic | 进展 |", "| --- | --- | --- |", *rows])
    return profile.split(START)[0] + START + "\n\n" + table + "\n\n" + END + profile.split(END)[1]


if __name__ == "__main__":
    def blob(name):
        return subprocess.check_output(["git", "show", "FETCH_HEAD:build-log/" + name], encoding="utf-8")

    current = README.read_text(encoding="utf-8")
    updated = render(current, blob("README.md"), blob("README.zh-CN.md"))
    if current != updated:
        README.write_text(updated, encoding="utf-8")
