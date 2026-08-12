import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

with driver.session() as session:

    result = session.run("""
        MATCH (n)
        RETURN labels(n) AS type, count(n) AS count
        ORDER BY type
    """)

    for record in result:
        print(record["type"], ":", record["count"])

driver.close()