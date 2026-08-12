MATCH (u:User)
RETURN u;

MATCH (s:Skill)
RETURN s;

MATCH (j:Job)
RETURN j;

MATCH (u:User {id: $user_id})-[:HAS_SKILL]->(s:Skill)
RETURN s.name AS skill;

MATCH (j:Job)-[:REQUIRES]->(s:Skill {name: "Python"})
RETURN j.title AS job;

MATCH (u:User {id: $user_id})
      -[:HAS_SKILL]->(s:Skill)
      <-[:REQUIRES]-(j:Job)
RETURN DISTINCT j.title AS job;

