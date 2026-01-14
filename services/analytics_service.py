from collections import Counter, defaultdict
from datetime import datetime, timedelta
from models.complaint_model import fetch_all_complaints


def complaint_count():
    return len(fetch_all_complaints())


def complaints_by_priority():
    rows = fetch_all_complaints()
    counts = Counter(r.get('priority', 'UNKNOWN') for r in rows)
    return dict(counts)


def complaints_by_agent():
    rows = fetch_all_complaints()
    counts = Counter(r.get('agent', 'Unassigned') for r in rows)
    return dict(counts)


def complaints_last_days(days=7):
    rows = fetch_all_complaints()
    today = datetime.utcnow().date()
    bucket = { (today - timedelta(days=i)).isoformat():0 for i in range(days-1, -1, -1) }

    for r in rows:
        created = r.get('created_at')
        if not created:
            continue
        try:
            if isinstance(created, str):
                dt = datetime.fromisoformat(created)
            else:
                dt = created
            day = dt.date().isoformat()
            if day in bucket:
                bucket[day] += 1
        except Exception:
            continue

    return bucket
