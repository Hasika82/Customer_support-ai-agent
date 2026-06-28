import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

def get_sqlite_memory():
    """
    Initializes an in-memory SQLite checkpointer for LangGraph conversation states.
    """
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    memory = SqliteSaver(conn)
    return memory