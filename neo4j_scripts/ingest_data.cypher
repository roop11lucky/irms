LOAD CSV WITH HEADERS FROM 'file:///skills.csv' AS row
MERGE (s:Skill {name: row.skill_name});

LOAD CSV WITH HEADERS FROM 'file:///employees.csv' AS row
MERGE (e:Employee {employee_id: row.employee_id})
SET e.name = row.name,
    e.role = row.role,
    e.location = row.location,
    e.years_experience = toFloat(row.years_experience),
    e.available_from = row.available_from
WITH e, split(row.skills, ';') AS skills
UNWIND skills AS skill
MATCH (s:Skill {name: skill})
MERGE (e)-[:HAS_SKILL]->(s);

LOAD CSV WITH HEADERS FROM 'file:///projects.csv' AS row
MERGE (p:Project {project_id: row.project_id})
SET p.name = row.project_name,
    p.domain = row.domain,
    p.start_date = row.start_date,
    p.end_date = row.end_date
WITH p, split(row.required_skills, ';') AS skills
UNWIND skills AS skill
MATCH (s:Skill {name: skill})
MERGE (p)-[:REQUIRES]->(s);