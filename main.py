

from modules.learners import (
    add_learner,
    view_learners,
    search_learner,
    update_learner
)

from modules.curriculum import (
    add_learning_area,
    view_learning_areas,
    add_strand,
    add_sub_strand,
    add_competency
)

from modules.assessments import add_assessment

from modules.performance import (
    record_performance,
    view_performance
)

from modules.feedback import add_feedback

from reports.learner_reports import individual_report

from reports.excel_export import export_performance


def display_menu():

    print("\n")
    print("=" * 55)
    print("    STUDENT CBC GRADEBOOK SYSTEM")
    print("=" * 55)


    print("1. Register learner")
    print("2. View learner")
    print("3. Search learner")
    print("4.Update learner")

    print("-" * 55)

    print("5. Add learning area")
    print("6. View learning areas")
    print("7. Add strand")
    print("8. Add sub-strand")
    print("9. Add competency")

    print("-" * 55)

    print("13. Add teacher feedback")
    print("14. Individual learner report")
    print("15. Export performance to excel")


    print("-" * 55)

    print("0. Exit")

    print("=" * 55)

def main():
    while True:

        display_menu()

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_learner()

        elif choice == "2":
            view_learners()

        elif choice == "3":
            search_learner()

        elif choice == "4":
            update_learner()

        elif choice == "5":
            add_learning_area()

        elif choice == "6":
            view_learning_areas()

        elif choice == "7":
            add_strand()

        elif choice == "8":
            add_sub_strand()

        elif choice == "9":
            add_competency()

        elif choice == "10":
            add_assessment()

        elif choice == "11":
            record_performance()

        elif choice == "12":
            view_performance()

        elif choice == "13":
            add_feedback()

        elif choice == "14":
            individual_report()

        elif choice == "15":
            export_performance()

        elif choice == "0":

            print("Thank you for using the CBC Gradebook.")
            break

        else:

            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()