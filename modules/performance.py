

from database.connection import get_connection

VALID_LEVELS = ("EE", "ME", "AE", "BE")

def record_performance():


    print("\n========== RECORD LEARNER PERFORMANCE ==========")

    try:

        learner_id = int(input("Leaner ID: "))
        assessment_id = int(input("Assessment ID: "))
        competency_id = int(input("Competency ID: "))

    except ValueError:

        print("IDs must be whole numbers.")
        return

    print("\nPerformance levels:")
    print("EE - Exceeding Expectations")
    print("ME - Meeting Expectations")
    print("AE - Approaching Expectations")
    print("BE - Below Expectations")

    level = input("Enter performance level: ").strip().upper()

    if level not in VALID_LEVELS:
        print("Invalid performance level.")
        return

    evidence = input("Describe assessment evidence: ").strip()

    connection = get_connection()


    if connection is None:
        return

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO learner_performance
            (
                learner_id,
                assessment_id,
                competency_id,
                performance_level,
                evidence_description
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                learner_id,
                assessment_id,
                competency_id,
                level,
                evidence or None
            )
        )

        connection.commit()

        print("Performance recorded successfully.")

    except Exception as error:

        connection.rollback()

        print("Recording error:", error)

    finally:

        cursor.close()
        connection.close()

def view_performance():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            l.admission_number,
            l.first_name,
            l.last_name,
            c.competency_description,
            a.assessment_name,
            p.performance_level,
            p.evidence_description
        FROM learner_performance p
        JOIN learners l
            ON p.learner_id = l.learner_id
        JOIN competencies c
            ON p.competency_id = c.competency_id
        JOIN assessments a
            ON p.assessment_id = a.assessment_id
        ORDER BY l.admission_number

        """

        cursor.execute(query)

        records = cursor.fetchall()

        if not records:
            print("No performance records found.")
            return

        for record in records:
            print(record)

    except Exception as error:

        print("Viewing error:", error)

    finally:
        cursor.close()
        connection.close()