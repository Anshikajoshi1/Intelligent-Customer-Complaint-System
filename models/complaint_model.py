from db.db import add_complaint_record, get_all_complaints


def add_complaint(data):
    add_complaint_record(
        message=data.get("message"),
        priority=data.get("priority"),
        agent=data.get("agent"),
        username=data.get("username")
    )


def fetch_all_complaints():
    return get_all_complaints()
