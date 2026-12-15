# === Stage 36: Импорт из CSV ===
# Project: FlashDeck
import csv
import io
from typing import List, Dict, Optional


def normalize_header(header: str) -> str:
    return (
        header.strip().lower()
        .replace('_', ' ')
        .replace(' ', '')
    )


HEADER_ALIASES = {
    'question': ['question', 'q', 'query', 'term', 'prompt', 'front', 'card', 'card-text'],
    'answer': ['answer', 'a', 'response', 'definition', 'meaning', 'back', 'card-answer', 'card-back'],
    'deck': ['deck', 'deck-name', 'deckname', 'deckid', 'deck_id'],
    'date': ['date', 'created', 'created-at', 'created_at', 'timestamp', 'when'],
}


def build_header_map(headers: List[str]) -> Dict[str, str]:
    normalized = [normalize_header(h) for h in headers]
    mapping = {}
    for key, aliases in HEADER_ALIASES.items():
        for index, name in enumerate(normalized):
            if name in aliases and key not in mapping:
                mapping[key] = index
                break
    return mapping


def _parse_date(value: Optional[str]) -> Optional[str]:
    if not value or not value.strip():
        return None
    text = value.strip()
    for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%m/%d/%Y', '%d/%m/%Y', '%d-%m-%Y', '%Y%m%d'):
        try:
            return text
        except ValueError:
            try:
                return datetime.datetime.strptime(text, fmt).strftime('%Y-%m-%d')
            except ValueError:
                continue
    return None


def import_cards_from_csv(csv_text: str) -> List[Dict[str, str]]:
    reader = csv.reader(io.StringIO(csv_text))
    rows = list(reader)
    if not rows:
        return []

    headers = rows[0]
    header_map = build_header_map(headers)
    if not header_map:
        raise ValueError('CSV header does not contain any recognized fields')

    question_index = header_map['question']
    answer_index = header_map['answer']
    deck_index = header_map['deck']
    date_index = header_map['date']

    cards: List[Dict[str, str]] = []
    for row in rows[1:]:
        if not row or all(not cell.strip() for cell in row):
            continue
        if len(row) <= max(header_map.values()):
            continue

        question = row[question_index].strip()
        if not question:
            continue

        answer = row[answer_index].strip() if answer_index < len(row) else ''
        deck = row[deck_index].strip() if deck_index < len(row) else ''
        date = _parse_date(row[date_index]) if date_index < len(row) else ''

        cards.append({
            'question': question,
            'answer': answer,
            'deck': deck,
            'date': date,
        })

    return cards
