

from database.connection import get_connection

def add_feedback():

    print("\n========== TEACHER FEEDBACK ===========")

    try:

        learner_id = int(input("Learner ID: "))
        area_id = int(input("Learning area ID: "))

    except ValueError:

        print("IDs must be whole number.")
        return

    feedback_date = input("Date (YYYY-MM-DD): ").strip()
    strengths = input("Learner strength: ").strip()
    improvements = input("Areas for improvement: ").strip()
    next_steps = input("Recommended next steps: ").strip()


    if not feedback_date:
        print("Feedback date is required.")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute(

            """
            INSERT INTO teacher_feedback
            (
            learner_id,
            learning_area_id,
            feedback_date,
            strengths,
            areas_for_improvement,
            next_steps

            )

            VALUES (%s, %s, %s, %s, %s, %s)


            """,
            (
                learner_id,
                area_id,
                feedback_date,
                strengths or None,
                improvements or None,
                next_steps or None
            )
        )

        connection.commit

        print("Feedback saved successfully.")

    except Exception as error:
        connection.rollback()

        print("Feedback error:", error)

    finally:

        cursor.close()
        connection.close()
