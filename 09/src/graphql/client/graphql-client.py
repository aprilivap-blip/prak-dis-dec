import asyncio

from gql import gql, Client
from gql.transport.aiohttp import AIOHTTPTransport


async def main():
    transport = AIOHTTPTransport(
        url="http://localhost:8000/graphql"
    )

    query = gql("""
    query {
        getSdm {
            id
            npp
            nama
        }
    }
""")

    async with Client(
        transport=transport,
        fetch_schema_from_transport=False,
    ) as session:
        result = await session.execute(query)
        print(result)


if __name__ == "__main__":
    asyncio.run(main())