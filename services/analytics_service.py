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


def complaints_by_agent_priority():
    """Return mapping of agent -> {HIGH: n, MEDIUM: n, LOW: n} """
    rows = fetch_all_complaints()
    result = {}
    for r in rows:
        agent = r.get('agent') or 'Unassigned'
        priority = r.get('priority') or 'LOW'
        if agent not in result:
            result[agent] = {'HIGH':0,'MEDIUM':0,'LOW':0}
        if priority not in ('HIGH','MEDIUM','LOW'):
            # normalize unexpected values
            priority = 'LOW'
        result[agent][priority] += 1
    return result


def recent_complaints(limit=10):
    """Return the most recent `limit` complaints (list of dicts)"""
    rows = fetch_all_complaints()
    return rows[:limit]


def top_submitters(n=5):
    """Return a list of (username, count) for top submitters"""
    rows = fetch_all_complaints()
    counts = Counter(r.get('username') or 'anonymous' for r in rows)
    most = counts.most_common(n)
    return most


def top_agents_by_workload(n=5):
    """Return a sorted list of (agent, count) by assigned complaints"""
    rows = fetch_all_complaints()
    counts = Counter(r.get('agent') or 'Unassigned' for r in rows)
    return counts.most_common(n)
