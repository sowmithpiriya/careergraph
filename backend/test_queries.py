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

try:
    with driver.session() as session:

        result = session.run(
            """
            MATCH (u:User {id: $user_id})
                  -[:HAS_SKILL]->(s:Skill)
                  <-[:REQUIRES]-(j:Job)
            RETURN DISTINCT j.title AS job
            ORDER BY job
            """,
            user_id="U001"
        )

        print("Jobs matching Sowmith's skills:")

        for record in result:
            print("-", record["job"])

finally:
    driver.close()