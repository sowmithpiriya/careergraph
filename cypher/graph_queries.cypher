MATCH (u:User {id: $user_id})
      -[:HAS_SKILL]->(s:Skill)
      <-[:REQUIRES]-(j:Job)
      -[:OFFERED_BY]->(c:Company)

RETURN DISTINCT
    u.name AS user,
    s.name AS skill,
    j.title AS job,
    c.name AS company
ORDER BY j.title;