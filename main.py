from pyscript import display, document

def intrams_checker(e):
    document.getElementById("output").innerHTML = ""
    document.getElementById("image").innerHTML = ""

    reg = document.querySelector('input[name="registration"]:checked')
    clr = document.querySelector('input[name="clearance"]:checked')

    if not reg or not clr:
        display("Please answer all the questions.", target="output")
        return

    registration = reg.value
    clearance = clr.value
    grade_level = int(document.getElementById("level").value)
    section = document.getElementById("section").value

    if registration != "registered":
        display("❌ Not eligible: Student is not registered online.", target="output")

    elif clearance != "cleared":
        display("❌ Not eligible: Medical clearance is required.", target="output")

    elif grade_level < 7 or grade_level > 10:
        display("❌ Not eligible: Only Grades 7 to 10 may join Intramurals.", target="output")

    else:
        display(
            f"✅ Eligible! Welcome to the {grade_level}-{section.capitalize()} Intramurals Team!",
            target="output"
        )

        if section == "emerald":
            document.getElementById("image").innerHTML = "<img src='green hornets.jpg' width='250'>"
        elif section == "ruby":
            document.getElementById("image").innerHTML = "<img src='red bulldogs.jpg' width='250'>"
        elif section == "sapphire":
            document.getElementById("image").innerHTML = "<img src='blue bears.jpg' width='250'>"
        else:
            document.getElementById("image").innerHTML = "<img src='yellow tigers.jpg' width='250'>"