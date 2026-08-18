import os
import time
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

uri = os.getenv("COGNODB_URI")
username = os.getenv("COGNODB_USERNAME")
password = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    uri,
    auth=(username, password)
)

queries = {
    "Count Users": """
        MATCH (u:User)
        RETURN count(u) AS total
    """,

    "Count Relationships": """
        MATCH ()-[r]->()
        RETURN count(r) AS total
    """,

    "Find Connections": """
        MATCH (u:User)-[:CONNECTED_TO]->(v)
        RETURN u.id AS user, v.id AS connected_user
        LIMIT 100
    """
}

with driver.session() as session:

    print("\n===== CognDB Benchmark =====\n")

    for name, query in queries.items():

        start = time.perf_counter()

        result = session.run(query)
        records = list(result)

        end = time.perf_counter()

        elapsed = (end - start) * 1000

        print(name)
        print("Records returned:", len(records))
        print("Execution time:", round(elapsed, 2), "ms")
        print("-----------------------------")

driver.close()