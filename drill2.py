

from pyscript import document

# 4 Predefined grade level sets
grade_7 = {"Thalia Sazaar", "Dallas Quinton"}
grade_8 = {"Fiona Dunkin", "Pricilla Dovey"}
grade_9 = {"Gracie Elliot", "Gruntun Gallagher"}
grade_10 = {"Susanne Collins", "Lynn Painter"}


def add_member_handler(event=None):
    """Combines predefined sets with new member via set operators and outputs HTML badges."""
    first_name = document.querySelector("#first-name").value.strip()
    last_name = document.querySelector("#last-name").value.strip()

    new_member = f"{first_name} {last_name}".strip().title()

    # Combine sets using union (|) and remove empty strings using difference (-)
    master_set = (grade_7 | grade_8 | grade_9 | grade_10 | {new_member}) - {""}

    total_members = len(master_set)

    member_badges = "".join(
        f'<span class="badge bg-primary-subtle text-primary border border-primary-subtle px-3 py-2 rounded-pill fw-medium fs-6 m-1 shadow-sm">{member}</span>'
        for member in sorted(master_set)
    )

    document.querySelector("#total-output").innerHTML = f"{total_members}"
    document.querySelector("#member-list-output").innerHTML = member_badges

    document.querySelector("#first-name").value = ""
    document.querySelector("#last-name").value = ""