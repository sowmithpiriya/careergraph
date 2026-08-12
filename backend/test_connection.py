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
    driver.verify_connectivity()
    print("Connected to CognoDB successfully!")

    with driver.session() as session:
        result = session.run(
            "RETURN 'Hello CareerGraph!' AS message"
        )

        record = result.single()

        print(record["message"])

except Exception as e:
    print("Connection failed:")
    print(e)

finally:
    driver.close()