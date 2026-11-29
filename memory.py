import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver


# SQLite database untuk menyimpan conversation memory
connection = sqlite3.connect(
    "data/chat_memory.db",
    check_same_thread=False
)

memory = SqliteSaver(connection)