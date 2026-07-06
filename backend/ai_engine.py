import random

CAREERS = {
    "AI Engineer": {
        "keywords": ["python", "machine learning", "ai", "deep learning", "tensorflow", "pytorch"],
        "interests": ["artificial intelligence", "ai", "machine learning"],
        "dream": ["ai engineer", "machine learning engineer"],
        "skill_gap": ["Deep Learning", "TensorFlow", "Model Deployment"],
        "roadmap": [
            "Master Python",
            "Learn Machine Learning",
            "Learn Deep Learning",
            "Build AI Projects",
            "Deploy AI Models"
        ]
    },

    "Full Stack Developer": {
        "keywords": ["html", "css", "javascript", "react", "node", "express"],
        "interests": ["web development", "frontend", "backend"],
        "dream": ["full stack developer", "software developer"],
        "skill_gap": ["React", "Node.js", "MongoDB"],
        "roadmap": [
            "Master HTML/CSS",
            "Learn JavaScript",
            "Learn React",
            "Learn Node.js",
            "Build Full Stack Projects"
        ]
    },

    "Data Analyst": {
        "keywords": ["python", "sql", "excel", "power bi", "tableau"],
        "interests": ["data", "analytics", "business intelligence"],
        "dream": ["data analyst"],
        "skill_gap": ["Power BI", "Statistics", "Data Visualization"],
        "roadmap": [
            "Learn SQL",
            "Master Excel",
            "Learn Power BI",
            "Learn Statistics",
            "Build Data Dashboards"
        ]
    },

    "Cybersecurity Analyst": {
        "keywords": ["linux", "networking", "security", "ethical hacking"],
        "interests": ["cyber security", "security"],
        "dream": ["cybersecurity analyst", "ethical hacker"],
        "skill_gap": ["Penetration Testing", "Kali Linux", "Network Security"],
        "roadmap": [
            "Master Networking",
            "Learn Linux",
            "Learn Ethical Hacking",
            "Practice CTF Challenges",
            "Earn Security Certifications"
        ]
    },

    "Android Developer": {
        "keywords": ["java", "kotlin", "android"],
        "interests": ["mobile", "android"],
        "dream": ["android developer"],
        "skill_gap": ["Jetpack Compose", "Firebase", "REST APIs"],
        "roadmap": [
            "Master Kotlin",
            "Learn Android Studio",
            "Build Android Apps",
            "Integrate Firebase",
            "Publish Apps"
        ]
    },

    "Cloud Engineer": {
        "keywords": ["aws", "azure", "gcp", "docker", "kubernetes"],
        "interests": ["cloud", "devops"],
        "dream": ["cloud engineer"],
        "skill_gap": ["Docker", "Kubernetes", "CI/CD"],
        "roadmap": [
            "Learn Cloud Basics",
            "Master AWS",
            "Learn Docker",
            "Learn Kubernetes",
            "Build Cloud Projects"
        ]
    }
}


def calculate_score(profile, career):
    score = 0

    skills = profile["skills"].lower()
    interests = profile["interests"].lower()
    dream = profile["dream"].lower()

    for keyword in career["keywords"]:
        if keyword in skills:
            score += 15

    for interest in career["interests"]:
        if interest in interests:
            score += 20

    for d in career["dream"]:
        if d in dream:
            score += 25

    score += random.randint(0, 8)

    return min(score, 100)


def analyze_career(data):

    scores = {}

    for career_name, career_data in CAREERS.items():
        scores[career_name] = calculate_score(data, career_data)

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    top3 = ranked[:3]

    best = top3[0][0]
    best_score = top3[0][1]

    info = CAREERS[best]

    messages = [
        f"Excellent! Your profile strongly matches a career as a {best}.",
        f"Based on your skills and interests, {best} is your best career option.",
        f"Your profile indicates strong potential to become a {best}.",
        f"You have a solid foundation for pursuing a career as a {best}.",
        f"Our analysis recommends {best} as your top career path."
    ]

    return {
        "message": random.choice(messages),
        "score": best_score,
        "top_careers": [c[0] for c in top3],
        "skill_gap": info["skill_gap"],
        "roadmap": info["roadmap"]
    }
