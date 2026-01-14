# Simple agent assignment fallback
# Previously this imported `agents` from db.db; after switching to sqlite storage there is no in-memory `agents` list.
# Keep a simple default agent until a persistent agents table is added.

def assign_agent():
    # Return a default agent dictionary; later this can query the DB for least-busy agent
    return {"name": "Agent-1", "id": 1}   # simple logic
