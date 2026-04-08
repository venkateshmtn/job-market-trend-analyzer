class SkillExtractor:
    def __init__(self):
        self.skills = ["sql", "python", "power bi", "excel", "tableau",
            "pandas", "numpy", "data analysis", "machine learning",
            "statistics", "dashboard", "data visualization"]

    def extract_skills(self, text):
        found_skills = []

        for skill in self.skills:
            if skill in text:
                found_skills.append(skill)

        return list(set(found_skills))