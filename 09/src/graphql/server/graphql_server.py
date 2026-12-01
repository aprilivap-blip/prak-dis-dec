import sqlite3
from pathlib import Path

import strawberry
from strawberry.asgi import GraphQL

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "departemen-sdm.db"


@strawberry.type
class SDM:
    id: int
    npp: str
    nama: str


def get_sdm():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT id, npp, nama FROM sdm")
    rows = cursor.fetchall()
    conn.close()

    return [
        SDM(
            id=row[0],
            npp=row[1],
            nama=row[2]
        )
        for row in rows
    ]


@strawberry.type
class Query:
    @strawberry.field
    def get_sdm(self) -> list[SDM]:
        return get_sdm()


schema = strawberry.Schema(query=Query)
app = GraphQL(schema)