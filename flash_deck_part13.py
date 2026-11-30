# === Stage 13: Постраничный вывод ===
# Project: FlashDeck
def paginate(query, total, page=1, per_page=10):
    try:
        page = int(page)
        per_page = int(per_page)
    except (TypeError, ValueError):
        return []

    if page < 1 or per_page < 1:
        return []

    start = (page - 1) * per_page
    end = start + per_page

    items = query[start:end]

    pages = (total + per_page - 1) // per_page
    if pages > 1:
        pages = max(1, min(pages, page + 1))

    return dict(items=items, page=page, per_page=per_page, total=total, pages=pages)


def page_range(total, page=1, per_page=10):
    try:
        page = int(page)
        per_page = int(per_page)
    except (TypeError, ValueError):
        return []

    if page < 1 or per_page < 1:
        return []

    pages = (total + per_page - 1) // per_page
    if pages > 1:
        pages = max(1, min(pages, page + 1))

    return list(range(1, pages + 1))


def build_cards(query, page=1, per_page=10):
    total = len(query)
    result = paginate(query, total, page, per_page)
    result["page_range"] = page_range(total, result["page"], result["per_page"])
    return result
