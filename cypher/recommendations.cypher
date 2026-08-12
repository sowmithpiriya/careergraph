MATCH (u:User {id: $user_id})
      -[:HAS_SKILL]->(s:Skill)
      <-[:REQUIRES]-(j:Job)

WITH u, j, COUNT(DISTINCT s) AS matchingSkills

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
    ROUND(100.0 * matchingSkills / totalSkills, 2) AS match_percentage

ORDER BY match_percentage DESC;

MATCH (u:User {id: $user_id})
      -[:HAS_SKILL]->(userSkill:Skill)

MATCH (j:Job {id: $job_id})
      -[:REQUIRES]->(requiredSkill:Skill)

WHERE NOT (u)-[:HAS_SKILL]->(requiredSkill)

RETURN requiredSkill.name AS missing_skill;