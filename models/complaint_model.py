from db.db import add_complaint_record, get_all_complaints, get_complaints_by_user as db_get_complaints_by_user


def add_complaint(data):
    add_complaint_record(
        message=data.get("message"),
        priority=data.get("priority"),
        agent=data.get("agent"),
        username=data.get("username"),
        status=data.get("status", "open")
    )


def fetch_all_complaints():
    return get_all_complaints()


def get_complaints_by_user(username):
    return db_get_complaints_by_user(username)
