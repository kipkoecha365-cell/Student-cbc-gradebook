

from database.connection import get_connection

def add_learner():

    print("\n========== REGISTER LEARNER ==========")

    admission = input("Admission number: ").strip()

    first = input("First name: ").strip()
    last = input("Last name: ").strip()
    gender = input("Gender: ").strip()
    dob = input("Date of birth (YYYY-MM-DD): ").strip()
    grade_id = input("Grade ID: ").strip()
    stream = input("Stream: ").strip()

    if not admission or not first or not last or not grade_id:
        print("Admission number, names and grade are required.")
        return

    try:
        grade_id = int(grade_id)

    except ValueError:
        print("Grade ID must be a whole number.")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO learners
        (
            admission_number,
            first_name,
            last_name,
            gender,
            date_of_birth,
            grade_id,
            stream
        )

        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                admission,
                first,
                last,
                gender or None,
                dob or None,
                grade_id,
                stream or None
            )
        )


        connection.commit()

        print("Learner registered successfully!")
    except Exception as error:

        connection.rollback()

        print("Registration error:", error)

    finally:

        cursor.close()
        connection.close()


def view_learners():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            l.learner_id,
            l.admission_number,
            l.first_name,
            l.last_name,
            g.grade_name,
            l.stream
        FROM learners l
        JOIN grade_levels g
            ON l.grade_id = g.grade_id
        ORDER BY l.admission_number
        """

        cursor.execute(query)

        learners = cursor.fetchall()

        if not learners:
            print("No learners registered.")
            return
        print("\n========== LEARNERS ==========")

        for learner in learners:
            print(learner)

    except Exception as error:

        print("Viewing error:", error)

    finally:

        cursor.close()
        connection.close()

def search_learner():
    admission = input("Admission number: ").strip()

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT
                l.*,
                g.grade_name
            FROM learners l
            JOIN grade_levels g
                ON l.grade_id = g.grade_id
            WHERE l.admission_number = %s
            """,
            (admission,)
        )

        learner = cursor.fetchone()

        if learner:

            for key, value in learner.items():
                print(f"{key} : {value}")

        else:
            print("Learner not found.")
    except Exception as error:

        print("Search error:", error)

    finally:

        cursor.close()
        connection.close()

def update_learner():

    admission = input("Admission number to update: ").strip()

    first = input("New first name: ").strip()
    last = input("New last name: ").strip()
    stream = input("New stream: ").strip()

    if not first or not last:
        print("Names cannot be empty.")

        return
    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()


    try:

        cursor.execute(
            """
            UPDATE learners
            SET first_name = %s,
                last_name = %s,
                stream = %s
            WHERE admission_number = %s

            """,
            (first, last, stream or None, admission)
        )

        connection.commit()

        if cursor.rowcount:
            print("Learner updated successfully.")
        else:
            print("Learner not found or no changes made.")

    except Exception as error:

        connection.rollback()

        print("Update error:", error)

    finally:

        cursor.close()
        connection.close()