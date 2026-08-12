from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database import get_driver

app = FastAPI(
    title="CareerGraph API",
    description="Job and skill recommendation API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CareerGraph API"
    }


@app.get("/health")
def health():
    driver = get_driver()

    try:
        driver.verify_connectivity()

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "unavailable"
        }


@app.get("/users/{user_id}/skills")
def get_user_skills(user_id: str):
    driver = get_driver()

    try:
        with driver.session() as session:
            result = session.run(
                """
                MATCH (u:User {id: $user_id})
                      -[:HAS_SKILL]->(s:Skill)
                RETURN s.name AS skill
                ORDER BY s.name
                """,
                user_id=user_id
            )

            skills = [
                record["skill"]
                for record in result
            ]

            return {
                "user_id": user_id,
                "skills": skills
            }

    except Exception as e:
        return {
            "error": "Unable to retrieve user skills",
            "details": str(e)
        }


@app.get("/users/{user_id}/recommendations")
def get_recommendations(user_id: str):
    driver = get_driver()

    try:
        with driver.session() as session:

            result = session.run(
                """
                MATCH (u:User {id: $user_id})
                      -[:HAS_SKILL]->(s:Skill)
                      <-[:REQUIRES]-(j:Job)

                WITH
                    j,
                    COUNT(DISTINCT s) AS matchingSkills

                MATCH (j)-[:REQUIRES]->(required:Skill)

                WITH
                    j,
                    matchingSkills,
                    COUNT(DISTINCT required) AS totalSkills

                RETURN
                    j.id AS job_id,
                    j.title AS job,
                    matchingSkills,
                    totalSkills,
                    100.0 * matchingSkills / totalSkills AS match_percentage

                ORDER BY match_percentage DESC
                """,
                user_id=user_id
            )

            recommendations = []

            for record in result:
                recommendations.append({
                    "job_id": record["job_id"],
                    "job": record["job"],
                    "matching_skills": record["matchingSkills"],
                    "total_skills": record["totalSkills"],
                    "match_percentage": round(
                        float(record["match_percentage"]),
                        2
                    )
                })

            return {
                "user_id": user_id,
                "recommendations": recommendations
            }

    except Exception as e:
        return {
            "error": "Unable to retrieve job recommendations",
            "details": str(e)
        }
        
@app.get("/users/{user_id}/skill-gap/{job_id}")
def get_skill_gap(user_id: str, job_id: str):
    driver = get_driver()

    try:
        with driver.session() as session:

            result = session.run(
                """
                MATCH (u:User {id: $user_id})
                MATCH (j:Job {id: $job_id})
                      -[:REQUIRES]->(requiredSkill:Skill)

                WHERE NOT (u)-[:HAS_SKILL]->(requiredSkill)

                RETURN requiredSkill.name AS missing_skill
                ORDER BY missing_skill
                """,
                user_id=user_id,
                job_id=job_id
            )

            missing_skills = [
                record["missing_skill"]
                for record in result
            ]

            return {
                "user_id": user_id,
                "job_id": job_id,
                "missing_skills": missing_skills
            }

    except Exception:
        return {
            "error": "Unable to calculate skill gap"
        }
        
@app.get("/jobs/{job_id}")
def get_job(job_id: str):
    driver = get_driver()

    try:
        with driver.session() as session:

            result = session.run(
                """
                MATCH (j:Job {id: $job_id})
                OPTIONAL MATCH (j)-[:REQUIRES]->(s:Skill)
                OPTIONAL MATCH (j)-[:OFFERED_BY]->(c:Company)

                RETURN
                    j.id AS job_id,
                    j.title AS title,
                    j.level AS level,
                    j.location AS location,
                    c.name AS company,
                    collect(DISTINCT s.name) AS skills
                """,
                job_id=job_id
            )

            record = result.single()

            if not record:
                return {
                    "error": "Job not found"
                }

            return {
                "job_id": record["job_id"],
                "title": record["title"],
                "level": record["level"],
                "location": record["location"],
                "company": record["company"],
                "skills": record["skills"]
            }

    except Exception:
        return {
            "error": "Unable to retrieve job"
        }


from pydantic import BaseModel


class SkillRequest(BaseModel):
    skills: list[str]


@app.post("/recommendations")
def get_recommendations_by_skills(request: SkillRequest):
    driver = get_driver()

    try:
        with driver.session() as session:

            result = session.run(
                """
                MATCH (j:Job)-[:REQUIRES]->(required:Skill)

                WITH
                    j,
                    collect(required.name) AS required_skills

                WITH
                    j,
                    required_skills,
                    [skill IN required_skills
                     WHERE skill IN $skills] AS matching_skills

                RETURN
                    j.id AS job_id,
                    j.title AS job,
                    size(matching_skills) AS matching_count,
                    size(required_skills) AS total_skills,
                    100.0 * size(matching_skills)
                    / size(required_skills) AS match_percentage

                ORDER BY match_percentage DESC
                """,
                skills=request.skills
            )

            recommendations = []

            for record in result:
                recommendations.append({
                    "job_id": record["job_id"],
                    "job": record["job"],
                    "matching_skills": record["matching_count"],
                    "total_skills": record["total_skills"],
                    "match_percentage": record["match_percentage"]
                })

            return {
                "skills": request.skills,
                "recommendations": recommendations
            }

    except Exception as e:
        return {
            "error": str(e)
        }