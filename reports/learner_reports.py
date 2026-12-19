

from database.connection import get_connection


def individual_report():

    admission = input("Enter learner admission number: ").strip()

    connection = get_connection()

    if connection is None:

        return
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT
            l.admission_number,
            l.first_name,
            l.last_name,
            g.grade_name
        FROM learners l
        JOIN grade_levels g
            ON l.grade_id = g.grade_id
        WHERE l.admission_number = %s 
        
        """,
        (admission,)
        )

        learner = cursor.fetchone()

        if not learner:
            print("Learner not found.")
            return

        print("\n========== LEARNER PROGRESS REPORT ==========")

        print(

            learner["first_name"],
            learner["last_name"]
        )

        print("Admission:", learner["admission_number"])
        print("Grade:", learner["grade_name"])


        cursor.execute(
            """
            SELECT
                la.area_name,
                c.competency_description,
                p.performance_level,
                p.evidence_description,
                a.assessment_name
            FROM learner_performance p
            JOIN competencies c
                ON p.competency_id = c.competency_id
            JOIN sub_strands ss
                ON c.sub_strand_id = ss.sub_strand_id
            JOIN strands s
                ON ss.strand_id = s.strand_id
            JOIN learning_areas la
                ON s.learning_area_id = la.learning_area_id
            JOIN assessments a
                ON p.assessment_id = a.assessment_id
            WHERE p.learner_id = (
                SELECT learner_id
                FROM learners
                WHERE admission_number = %s
            )
            ORDER BY la.area_name, a.assessment_date

            """,

            (learner["admission_number"],)

        )

        records = cursor.fetchall()

        for record in records:
            print(record)

    except Exception as error:

        print("Report error:", error)

    finally:

        cursor.close()
        connection.close()