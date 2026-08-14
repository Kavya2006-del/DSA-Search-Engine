from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import get_problems


def search_problems(query):
    problems = get_problems()

    documents = [
        problem["title"] + " " +
        problem["description"] + " " +
        problem["topics"]
        for problem in problems
    ]

    vectorizer = TfidfVectorizer(stop_words="english")

    document_vectors = vectorizer.fit_transform(documents)
    query_vector = vectorizer.transform([query])

    scores = cosine_similarity(query_vector, document_vectors)[0]

    results = []

    query_words = query.lower().split()

    for problem, score in zip(problems, scores):

        topics = problem["topics"].lower()
        title = problem["title"].lower()

        # Give extra importance to matching topics
        for word in query_words:
            if word in topics:
                score += 1.0

            if word in title:
                score += 0.5

        results.append({
            "title": problem["title"],
            "description": problem["description"],
            "difficulty": problem["difficulty"],
            "topics": problem["topics"],
            "url": problem["url"],
            "score": score
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results


if __name__ == "__main__":
    query = input("Search: ")

    results = search_problems(query)

    for result in results:
        print(
            f"{result['title']} | "
            f"{result['difficulty']} | "
            f"Score: {result['score']:.2f}"
        )