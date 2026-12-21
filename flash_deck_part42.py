# === Stage 42: HTML-отчёт ===
# Project: FlashDeck
from html import escape
from datetime import datetime


def html_escape(value):
    return escape(str(value))


def format_report(cards):
    now = datetime.now().strftime("%Y-%m-%d")
    escaped_cards = [(html_escape(c.question), html_escape(c.answer),
                      html_escape(c.deck), html_escape(c.date)) for c in cards]
    rows = "\n".join(
        f"<tr><td>{q}</td><td>{a}</td><td>{d}</td><td>{dt}</td></tr>"
        for (q, a, d, dt) in escaped_cards
    )
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        f"  <meta charset=\"utf-8\">\n"
        "  <title>FlashDeck Report</title>\n"
        "</head>\n"
        "<body>\n"
        f"  <h1>FlashDeck Report</h1>\n"
        f"  <p>Generated: {now}</p>\n"
        f"  <table border=\"1\" cellpadding=\"5\">\n"
        "    <thead>\n"
        "      <tr>\n"
        "        <th>Question</th>\n"
        "        <th>Answer</th>\n"
        "        <th>Deck</th>\n"
        "        <th>Date</th>\n"
        "      </tr>\n"
        "    </thead>\n"
        "    <tbody>\n"
        f"      {rows}\n"
        "    </tbody>\n"
        "  </table>\n"
        "</body>\n"
        "</html>\n"
    )
