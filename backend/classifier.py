CATEGORY_KEYWORDS = {
    "Academics": [
        "mtsu", "discrete", "exam", "homework",
        "ders", "ödev", "sınav"
    ],
    "AI-ML": [
        "machine learning", "neural network",
        "pytorch", "cnn", "embedding"
    ],
    "Life Admin": [
        "insurance", "tesla", "car",
        "sigorta", "araba", "fatura"
    ],
    "Projects": [
        "github", "project", "zenisky",
        "leetcode", "fastapi"
    ],
    "Psychology": [
        "psychology", "behavior", "emotion",
        "psikoloji", "davranış"
    ],
    "Career": [
        "internship", "resume", "interview",
        "staj", "mülakat"
    ]
}

def classify_note(content):
    content = content.casefold()

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():

        score = 0

        for keyword in keywords:
            if keyword in content:
                score +=1

        scores[category] = score

    best_score = max(scores.values())

    winners = [
        category
        for category, score in scores.items()
        if score == best_score
    ]

    if best_score ==0 or len(winners) > 1:
        return "Inbox"

    return winners[0]

def generate_title(content):
    return content.strip().splitlines()[0][:65]