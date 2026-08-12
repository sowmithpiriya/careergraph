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


def seed_database():
    with driver.session() as session:

        # -----------------------------
        # 1. Clear existing database
        # -----------------------------
        session.run("""
            MATCH (n)
            DETACH DELETE n
        """)

        # -----------------------------
        # 2. Create Skills
        # -----------------------------
        session.run("""
            CREATE
                (:Skill {id: 'S001', name: 'Python', category: 'Programming'}),
                (:Skill {id: 'S002', name: 'SQL', category: 'Database'}),
                (:Skill {id: 'S003', name: 'Pandas', category: 'Data Science'}),
                (:Skill {id: 'S004', name: 'Power BI', category: 'Visualization'}),
                (:Skill {id: 'S005', name: 'Machine Learning', category: 'AI'}),
                (:Skill {id: 'S006', name: 'TensorFlow', category: 'AI'}),
                (:Skill {id: 'S007', name: 'Java', category: 'Programming'}),
                (:Skill {id: 'S008', name: 'Spring Boot', category: 'Backend'}),
                (:Skill {id: 'S009', name: 'React', category: 'Frontend'}),
                (:Skill {id: 'S010', name: 'C++', category: 'Programming'})
        """)

        # -----------------------------
        # 3. Create Companies
        # -----------------------------
        session.run("""
            CREATE
                (:Company {
                    id: 'C001',
                    name: 'TechCorp',
                    industry: 'Technology'
                }),

                (:Company {
                    id: 'C002',
                    name: 'DataWorks',
                    industry: 'Data Analytics'
                }),

                (:Company {
                    id: 'C003',
                    name: 'CloudSoft',
                    industry: 'Software'
                }),

                (:Company {
                    id: 'C004',
                    name: 'AI Solutions',
                    industry: 'Artificial Intelligence'
                })
        """)

        # -----------------------------
        # 4. Create Jobs
        # -----------------------------
        session.run("""
            CREATE
                (:Job {
                    id: 'J001',
                    title: 'Data Analyst',
                    level: 'Entry',
                    location: 'Hyderabad'
                }),

                (:Job {
                    id: 'J002',
                    title: 'Data Scientist',
                    level: 'Entry',
                    location: 'Bangalore'
                }),

                (:Job {
                    id: 'J003',
                    title: 'Backend Developer',
                    level: 'Entry',
                    location: 'Hyderabad'
                }),

                (:Job {
                    id: 'J004',
                    title: 'Software Engineer',
                    level: 'Entry',
                    location: 'Pune'
                }),

                (:Job {
                    id: 'J005',
                    title: 'ML Engineer',
                    level: 'Entry',
                    location: 'Bangalore'
                })
        """)

        # -----------------------------
        # 5. Create Users
        # -----------------------------
        session.run("""
            CREATE
                (:User {
                    id: 'U001',
                    name: 'Sowmith',
                    experience: 0
                }),

                (:User {
                    id: 'U002',
                    name: 'Rahul',
                    experience: 1
                }),

                (:User {
                    id: 'U003',
                    name: 'Priya',
                    experience: 0
                })
        """)

        # -----------------------------
        # 6. User -> Skill relationships
        # -----------------------------
        session.run("""
            MATCH
                (u1:User {id: 'U001'}),
                (u2:User {id: 'U002'}),
                (u3:User {id: 'U003'}),

                (python:Skill {name: 'Python'}),
                (sql:Skill {name: 'SQL'}),
                (pandas:Skill {name: 'Pandas'}),
                (powerbi:Skill {name: 'Power BI'}),
                (ml:Skill {name: 'Machine Learning'}),
                (tensorflow:Skill {name: 'TensorFlow'}),
                (java:Skill {name: 'Java'}),
                (spring:Skill {name: 'Spring Boot'}),
                (react:Skill {name: 'React'}),
                (cpp:Skill {name: 'C++'})

            CREATE
                (u1)-[:HAS_SKILL]->(python),
                (u1)-[:HAS_SKILL]->(sql),
                (u1)-[:HAS_SKILL]->(pandas),

                (u2)-[:HAS_SKILL]->(java),
                (u2)-[:HAS_SKILL]->(spring),
                (u2)-[:HAS_SKILL]->(sql),

                (u3)-[:HAS_SKILL]->(python),
                (u3)-[:HAS_SKILL]->(ml),
                (u3)-[:HAS_SKILL]->(tensorflow)
        """)

        # -----------------------------
        # 7. Job -> Skill relationships
        # -----------------------------
        session.run("""
            MATCH
                (j1:Job {id: 'J001'}),
                (j2:Job {id: 'J002'}),
                (j3:Job {id: 'J003'}),
                (j4:Job {id: 'J004'}),
                (j5:Job {id: 'J005'}),

                (python:Skill {name: 'Python'}),
                (sql:Skill {name: 'SQL'}),
                (pandas:Skill {name: 'Pandas'}),
                (powerbi:Skill {name: 'Power BI'}),
                (ml:Skill {name: 'Machine Learning'}),
                (tensorflow:Skill {name: 'TensorFlow'}),
                (java:Skill {name: 'Java'}),
                (spring:Skill {name: 'Spring Boot'}),
                (react:Skill {name: 'React'}),
                (cpp:Skill {name: 'C++'})

            CREATE
                (j1)-[:REQUIRES]->(python),
                (j1)-[:REQUIRES]->(sql),
                (j1)-[:REQUIRES]->(pandas),
                (j1)-[:REQUIRES]->(powerbi),

                (j2)-[:REQUIRES]->(python),
                (j2)-[:REQUIRES]->(sql),
                (j2)-[:REQUIRES]->(pandas),
                (j2)-[:REQUIRES]->(ml),

                (j3)-[:REQUIRES]->(java),
                (j3)-[:REQUIRES]->(spring),
                (j3)-[:REQUIRES]->(sql),

                (j4)-[:REQUIRES]->(java),
                (j4)-[:REQUIRES]->(spring),
                (j4)-[:REQUIRES]->(react),

                (j5)-[:REQUIRES]->(python),
                (j5)-[:REQUIRES]->(ml),
                (j5)-[:REQUIRES]->(tensorflow)
        """)

        # -----------------------------
        # 8. Job -> Company relationships
        # -----------------------------
        session.run("""
            MATCH
                (j1:Job {id: 'J001'}),
                (j2:Job {id: 'J002'}),
                (j3:Job {id: 'J003'}),
                (j4:Job {id: 'J004'}),
                (j5:Job {id: 'J005'}),

                (c1:Company {id: 'C001'}),
                (c2:Company {id: 'C002'}),
                (c3:Company {id: 'C003'}),
                (c4:Company {id: 'C004'})

            CREATE
                (j1)-[:OFFERED_BY]->(c2),
                (j2)-[:OFFERED_BY]->(c4),
                (j3)-[:OFFERED_BY]->(c3),
                (j4)-[:OFFERED_BY]->(c1),
                (j5)-[:OFFERED_BY]->(c4)
        """)

        # -----------------------------
        # 9. Skill -> Skill relationships
        # -----------------------------
        session.run("""
            MATCH
                (python:Skill {name: 'Python'}),
                (pandas:Skill {name: 'Pandas'}),
                (ml:Skill {name: 'Machine Learning'}),
                (tensorflow:Skill {name: 'TensorFlow'}),
                (java:Skill {name: 'Java'}),
                (spring:Skill {name: 'Spring Boot'}),
                (sql:Skill {name: 'SQL'})

            CREATE
                (python)-[:RELATED_TO]->(pandas),
                (python)-[:RELATED_TO]->(ml),
                (ml)-[:RELATED_TO]->(tensorflow),
                (java)-[:RELATED_TO]->(spring),
                (sql)-[:RELATED_TO]->(pandas)
        """)

        print("Database seeded successfully!")


if __name__ == "__main__":
    try:
        seed_database()
    except Exception as e:
        print("Error while seeding database:")
        print(e)
    finally:
        driver.close()