import sqlite3


class MemoryDatabase:
    def __init__(self):
        self.connection = sqlite3.connect("mei_memory.db")

        self.create_table()


    def create_table(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL
            )
        """)

        self.connection.commit()


    def save_memory(self, content: str):
        cursor = self.connection.cursor()

        cursor.execute(
            "INSERT INTO memories (content) VALUES (?)",
            (content,)
        )

        self.connection.commit()


    def get_memories(self):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT content FROM memories"
        )

        return [
            row[0]
            for row in cursor.fetchall()
        ]