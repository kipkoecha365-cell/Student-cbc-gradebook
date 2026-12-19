


from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

from database.connection import get_connection

def export_performance():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            l.admission_number,
            l.first_name,
            l.last_name,
            la.area_name,
            c.competency_description,
            p.performance_level,
            a.assessment_name,
            p.evidence_description
        FROM learner_performance p
        JOIN learners l
            ON p.learner_id = l.learner_id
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
        ORDER BY l.admission_number

        """

        cursor.execute(query)

        records = cursor.fetchall()

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "CBC Performance"

        headers = [
            "Admission Number",
            "First Name",
            "Last Name",
            "Learning Area",
            "Competency",
            "Performance Level",
            "Assessment",
            "Evidence"
        ]

        sheet.append(headers)


        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78"
            )

            cell.alignment = Alignment(horizontal="center")

        for record in records:
            sheet.append(record)

        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions


        for column in sheet.columns:

            max_length = max(
                len(str(cell.value or ""))
                for cell in column
            )

            sheet.column_dimensions[
                column[0].column_letter

            ].width = min(max_length + 3, 60)

        workbook.save("cbc_performance_report.xlsx")
        print("Excel report exported successfully")

    except Exception as error:

        print("Excel export error:", error)

    finally:

        cursor.close()
        connection.close()

    