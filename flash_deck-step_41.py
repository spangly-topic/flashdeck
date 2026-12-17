# === Stage 41: Отчёт в Markdown ===
# Project: FlashDeck
def render_markdown_report(statistics, due_cards):
    """Render a Markdown report with deck statistics and due cards table."""
    lines = []
    lines.append("# FlashDeck Report")
    lines.append("")
    lines.append("| Deck | Cards | Due |")
    lines.append("|------|-------|-----|")
    for deck_name, deck_stats in statistics.items():
        lines.append(f"| {deck_name} | {deck_stats['total']} | {deck_stats['due']} |")
    lines.append("")
    lines.append("## Due Cards")
    lines.append("")
    lines.append("| Question | Answer | Deck | Due Date |")
    lines.append("|----------|--------|------|----------|")
    for card in due_cards:
        lines.append(
            f"| {card['question']} | {card['answer']} | {card['deck']} | {card['due_date']} |"
        )
    lines.append("")
    return "\n".join(lines)
