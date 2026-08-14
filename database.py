import mysql.connector



def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password"
        database="dsa_search"
    )

def get_problems():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM problems")
    problems = cursor.fetchall()

    cursor.close()
    connection.close()

    return problems

if __name__ == "__main__":
    problems = get_problems()

    for problem in problems:
        print(problem)
