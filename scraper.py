import requests
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password"
        database="dsa_search"
    )


def fetch_codeforces_problems():
    url = "https://codeforces.com/api/problemset.problems"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    if data["status"] != "OK":
        raise Exception("Codeforces API request failed")

    return data["result"]["problems"]


def save_problems(problems):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO problems
        (title, description, difficulty, topics, url)
        VALUES (%s, %s, %s, %s, %s)
    """

    count = 0

    for problem in problems:

        title = problem["name"]

        tags = problem.get("tags", [])
        topics = ", ".join(tags)

        rating = problem.get("rating")

        if rating is None:
            difficulty = "Unknown"
        elif rating < 1200:
            difficulty = "Easy"
        elif rating < 1800:
            difficulty = "Medium"
        else:
            difficulty = "Hard"

        description = (
            f"{title}. "
            f"Codeforces problem. "
            f"Topics: {topics}"
        )

        contest_id = problem.get("contestId")
        index = problem.get("index")

        if contest_id and index:
            url = f"https://codeforces.com/problemset/problem/{contest_id}/{index}"
        else:
            url = None

        cursor.execute(
            query,
            (title, description, difficulty, topics, url)
        )

        count += 1

    connection.commit()

    cursor.close()
    connection.close()

    print(f"Inserted {count} problems into MySQL.")


if __name__ == "__main__":
    problems = fetch_codeforces_problems()

    print(f"Fetched {len(problems)} Codeforces problems.")

    save_problems(problems)