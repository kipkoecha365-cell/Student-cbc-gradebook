


from database.connection import get_connection

def add_assessment():
    print("\n========== ADD ASSESSMENT ==========")

    try:
        grade_id = int(input("Grade ID: "))
        area_id = int(input("Learning area ID: "))
        year = int(input("Academic year: "))
    except ValueError:

        print("IDs and year must be numbers.")

        return

    name = input("Assessment name: ").strip()
    assessment_type = input(
        "Assessment type (formative/summative/project/observation): "
    ).strip()

    date = input("Assessment date (YYYY-MM-DD): ").strip()
    term = input("Term:").strip()


    if not all([name, assessment_type, date, term]):
        print("All fields are required.")
        return
    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO assessments
            (
                grade_id,
                learning_area_id,
                assessment_name,
                assessment_type,
                assessment_date,
                term,
                academic_year
            )

            VALUES (%s, %s, %s, %s, %s, %s, %s)

            """,
            (
                grade_id,
                area_id,
                name,
                assessment_type,
                date,
                term,
                year
            )
        )

        connection.commit()

        print("Assessment created successfully,")

    except Exception as error:

        connection.rollback()

        print("Assessment error:", error)

    finally:

        cursor.close()
        connection.close()

    
