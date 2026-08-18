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

with driver.session() as session:

    result = session.run("""
        MATCH (u:User)-[r]->(v)
        RETURN u.id AS user_id,
               type(r) AS relationship,
               v.id AS connected_user
        LIMIT 20
    """)

    print("\nSample relationships:")
    for record in result:
        print(
            "User:", record["user_id"],
            "| Relationship:", record["relationship"],
            "| Connected User:", record["connected_user"]
        )

driver.close()