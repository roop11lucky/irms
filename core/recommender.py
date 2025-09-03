
from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

class Recommender:
    def __init__(self):
        self.driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    def close(self):
        self.driver.close()

    def recommend_employees(self, project_id, limit=3):
        query = """
        MATCH (p:Project {project_id: $project_id})-[:REQUIRES]->(req_skill:Skill)
        MATCH (e:Employee)-[:HAS_SKILL]->(req_skill)
        WHERE date(e.available_from) <= date(p.start_date)
        WITH e, COUNT(req_skill) AS matched_skills, 
             COLLECT(req_skill.name) AS matched_skill_names,
             SUM(e.years_experience) AS total_exp,
             p
        ORDER BY matched_skills DESC, total_exp DESC
        RETURN e.employee_id AS employee_id, 
               e.name AS name, 
               e.role AS role, 
               e.location AS location, 
               e.available_from AS available_from,
               matched_skills,
               matched_skill_names,
               total_exp
        LIMIT $limit
        """
        with self.driver.session() as session:
            result = session.run(query, project_id=project_id, limit=limit)
            return [record.data() for record in result]
