from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

SAMPLE_URL = "https://cctv-panda.com"
SAMPLE_KEYWORD = "熊猫体育"


@dataclass
class KeywordNote:
    keyword: str
    source_url: str
    created_at: datetime = field(default_factory=datetime.now)
    tags: List[str] = field(default_factory=list)
    importance: int = 3
    comment: Optional[str] = None

    def __post_init__(self):
        if self.importance < 1 or self.importance > 5:
            raise ValueError("importance must be between 1 and 5")

    def to_dict(self) -> dict:
        return {
            "keyword": self.keyword,
            "source_url": self.source_url,
            "created_at": self.created_at.isoformat(),
            "tags": self.tags,
            "importance": self.importance,
            "comment": self.comment,
        }


def format_note_simple(note: KeywordNote) -> str:
    return f"[{note.keyword}] from {note.source_url}"


def format_note_detail(note: KeywordNote) -> str:
    lines = [
        f"Keyword: {note.keyword}",
        f"URL:     {note.source_url}",
        f"Created: {note.created_at.strftime('%Y-%m-%d %H:%M:%S')}",
    ]
    if note.tags:
        lines.append(f"Tags:    {', '.join(note.tags)}")
    lines.append(f"Importance: {'★' * note.importance}{'☆' * (5 - note.importance)}")
    if note.comment:
        lines.append(f"Comment: {note.comment}")
    return "\n".join(lines)


def format_note_table(notes: List[KeywordNote]) -> str:
    header = f"{'Keyword':<20} {'URL':<30} {'Tags':<30} {'Imp':<5} {'Date':<20}"
    sep = "-" * len(header)
    rows = [header, sep]
    for note in notes:
        kw = note.keyword[:18]
        url = (note.source_url[:28] + "..") if len(note.source_url) > 30 else note.source_url
        tags = ", ".join(note.tags)[:28] if note.tags else "-"
        imp = str(note.importance)
        date = note.created_at.strftime("%Y-%m-%d %H:%M:%S")[:19]
        rows.append(f"{kw:<20} {url:<30} {tags:<30} {imp:<5} {date:<20}")
    return "\n".join(rows)


def generate_sample_notes() -> List[KeywordNote]:
    return [
        KeywordNote(
            keyword="熊猫体育",
            source_url=SAMPLE_URL,
            tags=["sports", "panda"],
            importance=5,
            comment="Main keyword for monitoring",
        ),
        KeywordNote(
            keyword="熊猫体育直播",
            source_url=SAMPLE_URL + "/live",
            tags=["live", "sports"],
            importance=4,
        ),
        KeywordNote(
            keyword="熊猫体育新闻",
            source_url=SAMPLE_URL + "/news",
            tags=["news", "sports"],
            importance=3,
            comment="Latest updates",
        ),
        KeywordNote(
            keyword="熊猫体育社区",
            source_url=SAMPLE_URL + "/community",
            tags=["community", "discussion"],
            importance=2,
        ),
    ]


def main():
    notes = generate_sample_notes()
    print("=== Simple Format ===")
    for n in notes:
        print(format_note_simple(n))

    print("\n=== Detail Format ===")
    for n in notes:
        print(format_note_detail(n))
        print()

    print("=== Table Format ===")
    print(format_note_table(notes))


if __name__ == "__main__":
    main()