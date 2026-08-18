import os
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

DATA_FILE = "data/extracted/soc-pokec-relationships.txt"

BATCH_SIZE = 5000
MAX_RELATIONSHIPS = 100000


def load_batch(tx, relationships):
    query = """
    UNWIND $relationships AS rel
    MERGE (a:User {id: rel.source})
    MERGE (b:User {id: rel.target})
    MERGE (a)-[:CONNECTED_TO]->(b)
    """

    tx.run(query, relationships=relationships)


def main():

    relationships = []
    count = 0

    with open(DATA_FILE, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            parts = line.split()

            if len(parts) != 2:
                continue

            source, target = parts

            relationships.append({
                "source": int(source),
                "target": int(target)
            })

            count += 1

            if len(relationships) >= BATCH_SIZE:

                with driver.session() as session:
                    session.execute_write(
                        load_batch,
                        relationships
                    )

                print(f"Loaded {count} relationships")

                relationships = []

            if count >= MAX_RELATIONSHIPS:
                break

    if relationships:

        with driver.session() as session:
            session.execute_write(
                load_batch,
                relationships
            )

        print(f"Loaded {count} relationships")

    driver.close()

    print("Data loading completed!")


if __name__ == "__main__":
    main()