def generate_roadmap(missing_skills):
    roadmap = []

    for index, skill in enumerate(missing_skills, start=1):
        roadmap.append({
            "Week": index,
            "Skill": skill,
            "Task": (
                f"Learn the fundamentals of {skill}, "
                f"practice exercises, and build a small project."
            )
        })

    return roadmap