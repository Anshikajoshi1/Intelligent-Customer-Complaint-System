from db.db import complaints

def add_complaint(data):
    complaints.append(data)

def get_all_complaints():
    return complaints
