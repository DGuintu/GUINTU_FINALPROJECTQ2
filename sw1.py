"""
Seatwork 1: Candidate Verification System
Checks ICT Club membership status without using conditional statements or loops.
"""

from pyscript import document

# Official ICT Club Members List
CLUB_MEMBERS = [
          "John Doe",
        "Gretchen Williams",
        "Amelia Reyes",
        "Popoy Santos",
        "Mara Rutherford",
        "Kiara Santiago"
]


def check_membership(event=None):
    """Retrieves names, verifies membership, and updates result DOM without if/else or loops."""
    first_name = document.querySelector("#first-name").value.strip()
    last_name = document.querySelector("#last-name").value.strip()

    candidate_name = f"{first_name} {last_name}".strip().title()
    is_member = candidate_name in CLUB_MEMBERS

    messages = {
        True: f"Congratulations {candidate_name}! You are now part of the ICT club.",
        False: f"Sorry {candidate_name}, your name is not on the list."
    }

    style_classes = {
        True: "alert alert-success mt-4 text-center fw-bold rounded-4 mb-0",
        False: "alert alert-danger mt-4 text-center fw-bold rounded-4 mb-0"
    }

    document.querySelector("#result-area").innerText = messages[is_member]
    document.querySelector("#result-card").className = style_classes[is_member]