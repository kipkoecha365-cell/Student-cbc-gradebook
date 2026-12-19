

from database.connection import get_connection

def add_learning_area():

    code = input("Learning area code: ").strip().upper()
    name = input("Learning area name: ").strip()

    if not code or not name:

        print("Both fields are required.")
        return

    connection = get_connection()
    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            INSERT INTO learning_areas
            (area_code, area_name)
            VALUES (%s, %s)
            """,
            (code, name)
        )
        connection.commit()

        print("Learning area added successfully")

        for area in cursor.fetchall():
            print(area)


    finally:

        cursor.close()
        connection.close()

def view_learning_areas():
    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(

            "SELECT * FROM learning_areas ORDER BY area_name"
        )

        for area in cursor.fetchall():
            print(area)

    finally:

        cursor.close()
        connection.close()

def add_strand():

    try:
        area_id = int(input("Learning area ID: "))

    except ValueError:
        print("Enter a valid learning area ID.")
        return

    name = input("Strand name: ").strip()

    if not name:
        print("Strand name is required.")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO strands
            (learning_area_id, strand_name)
            VALUES (%s, %s)
            """,
            (area_id, name)
        )

        connection.commit()

        print("Strand added.")

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()

def add_sub_strand():

    try:
        strand_id = int(input("Strand ID: "))
    except ValueError:

        print("Enter a valid Strand ID.")
        return

    name = input("Sub-strand name: ").strip()

    if not name:
        print("Sub-strand name is required.")

        return
    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO sub_strands
            (strand_id, sub_strand_name)
            VALUES (%s, %s)
            """,
            (strand_id, name)
        )

        connection.commit()

        print("Sub-strand added.")

    except Exception as error:

        connection.rollback()

        print("Error:", error)

    finally:

        cursor.close()
        connection.close()

def add_competency():
    try:

        sub_strand_id = int(input("Sub-strand ID: "))
    except ValueError:

        print("Enter a valid sub-strand ID.")
        return

    description = input("Competency description: ").strip()

    if not description:
        print("Description is required")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()


    try:

        cursor.execute(
            """
            INSERT INTO competencies
            (sub_strand_id, competency_description)

            VALUES (%s, %s)
            """,
            (sub_strand_id, description)
        )

        connection.commit()

        print("Competency added.")

    except Exception as error:

        connection.rollback()

        print("Error:", error)


    finally:
        cursor.close()
        connection.close()