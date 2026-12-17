# === Stage 40: Миграции схемы ===
# Project: FlashDeck
from datetime import date


def migrate_001_add_due_date_to_cards(cur):
    """Add due_date column to cards table."""
    cur.execute(
        "ALTER TABLE cards ADD COLUMN due_date DATE NOT NULL DEFAULT "
        "CAST(? AS DATE)",
        (date.today().isoformat(),)
    )
    cur.execute("ALTER TABLE cards ALTER COLUMN due_date SET DEFAULT NULL")


def migrate_002_add_interval_to_reviews(cur):
    """Add interval column to reviews table."""
    cur.execute(
        "ALTER TABLE reviews ADD COLUMN interval_days INTEGER NOT NULL DEFAULT 1"
    )
    cur.execute("ALTER TABLE reviews ALTER COLUMN interval_days SET DEFAULT 1")


def migrate_003_backfill_due_date(cur):
    """Backfill due_date for cards created before migration."""
    cur.execute(
        "UPDATE cards SET due_date = created_date WHERE due_date IS NULL"
    )


def migrate_004_normalize_interval(cur):
    """Ensure interval_days is never negative."""
    cur.execute(
        "UPDATE reviews SET interval_days = ABS(interval_days) "
        "WHERE interval_days < 0"
    )


def migrate_005_add_grand_mastered(cur):
    """Add boolean flag for grand-mastered cards."""
    cur.execute(
        "ALTER TABLE cards ADD COLUMN grand_mastered BOOLEAN NOT NULL DEFAULT FALSE"
    )
    cur.execute("ALTER TABLE cards ALTER COLUMN grand_mastered SET DEFAULT FALSE")


def migrate_006_split_due_and_next(cur):
    """Split due_date into due_date and next_review_date."""
    cur.execute(
        "ALTER TABLE cards ADD COLUMN next_review_date DATE"
    )
    cur.execute(
        "UPDATE cards SET next_review_date = due_date WHERE next_review_date IS NULL"
    )
    cur.execute("ALTER TABLE cards DROP COLUMN due_date")
    cur.execute(
        "ALTER TABLE cards ALTER COLUMN next_review_date RENAME TO due_date"
    )


def migrate_007_add_stats_summary(cur):
    """Add summary statistics columns."""
    cur.execute(
        "ALTER TABLE cards ADD COLUMN total_reviews INTEGER NOT NULL DEFAULT 0"
    )
    cur.execute(
        "ALTER TABLE cards ADD COLUMN correct_reviews INTEGER NOT NULL DEFAULT 0"
    )
    cur.execute("ALTER TABLE cards ALTER COLUMN total_reviews SET DEFAULT 0")
    cur.execute("ALTER TABLE cards ALTER COLUMN correct_reviews SET DEFAULT 0")
