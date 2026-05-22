from flask import Flask, redirect, render_template, request, url_for, flash

app = Flask(__name__)
app.secret_key = "pilates-demo-secret"

CAPACITY = {
    "barre": 5,
    "reformer": 3,
}

# horarios disponibles para el centro
SLOTS = [
    "2026-05-23 09:00",
    "2026-05-23 11:00",
    "2026-05-23 18:00",
    "2026-05-24 09:00",
    "2026-05-24 11:00",
    "2026-05-24 18:00",
]

# En cada horario solo puede existir un tipo de clase.
# schedule[slot] = {"class_type": "barre" | "reformer", "clients": ["Ana", "Luis"]}
schedule = {}


def get_slot_state(slot: str):
    if slot not in schedule:
        return {
            "class_type": None,
            "clients": [],
            "remaining": {
                "barre": CAPACITY["barre"],
                "reformer": CAPACITY["reformer"],
            },
        }

    class_type = schedule[slot]["class_type"]
    clients = schedule[slot]["clients"]
    remaining_for_chosen = CAPACITY[class_type] - len(clients)
    return {
        "class_type": class_type,
        "clients": clients,
        "remaining": {
            class_type: remaining_for_chosen,
        },
    }


@app.route("/", methods=["GET"])
def index():
    slot_data = []
    for slot in SLOTS:
        state = get_slot_state(slot)
        slot_data.append(
            {
                "slot": slot,
                "state": state,
            }
        )
    return render_template("index.html", slot_data=slot_data)


@app.route("/book", methods=["POST"])
def book():
    client_name = request.form.get("client_name", "").strip()
    slot = request.form.get("slot", "").strip()
    class_type = request.form.get("class_type", "").strip().lower()

    if not client_name:
        flash("Debes indicar tu nombre.", "error")
        return redirect(url_for("index"))

    if slot not in SLOTS:
        flash("Horario inválido.", "error")
        return redirect(url_for("index"))

    if class_type not in CAPACITY:
        flash("Tipo de clase inválido.", "error")
        return redirect(url_for("index"))

    if slot not in schedule:
        schedule[slot] = {"class_type": class_type, "clients": []}

    current_class_type = schedule[slot]["class_type"]

    if current_class_type != class_type:
        flash(
            f"En el horario {slot} ya está asignada la clase {current_class_type.title()}.",
            "error",
        )
        return redirect(url_for("index"))

    if client_name in schedule[slot]["clients"]:
        flash("Ya tienes una reserva en ese horario.", "error")
        return redirect(url_for("index"))

    if len(schedule[slot]["clients"]) >= CAPACITY[class_type]:
        flash(f"No hay cupos para {class_type.title()} en {slot}.", "error")
        return redirect(url_for("index"))

    schedule[slot]["clients"].append(client_name)
    flash(f"Reserva confirmada para {client_name} en {class_type.title()} ({slot}).", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
