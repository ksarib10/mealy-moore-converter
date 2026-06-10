from modules.converter import convert_mealy_to_moore
from flask import Flask, render_template, request
from flask import send_from_directory
from modules.simulator import simulate_mealy
import json
from modules.diagram_generator import (
    generate_mealy_diagram,
    generate_moore_diagram
)
from modules.image_extractor import (
    extract_machine_from_image
)

import os

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/manual")
def manual():
    return render_template("manual_input.html")


@app.route("/upload")
def upload():
    return render_template("upload_input.html")

@app.route("/upload_convert", methods=["POST"])
def upload_convert():

    try:

        image = request.files["diagram"]

        save_path = os.path.join(
            "uploads",
            image.filename
        )

        image.save(save_path)

        transitions = extract_machine_from_image(
            save_path
        )

        with open(
            "data/mealy.json",
            "w"
        ) as file:

            json.dump(
                transitions,
                file,
                indent=4
            )

        result = convert_mealy_to_moore(
            transitions
        )

        generate_mealy_diagram(
            transitions
        )

        generate_moore_diagram(
            result["moore_states"],
            result["moore_transitions"]
        )

        return render_template(
            "result.html",
            mealy_transitions=transitions,
            moore_states=result["moore_states"],
            moore_transitions=result["moore_transitions"]
        )

    except Exception as e:

        return render_template(
            "upload_input.html",
            ai_error=str(e)
        )


@app.route("/convert", methods=["POST"])
def convert():

    current_states = request.form.getlist("current_state[]")
    inputs = request.form.getlist("input_symbol[]")
    next_states = request.form.getlist("next_state[]")
    outputs = request.form.getlist("output_symbol[]")

    transitions = []

    for i in range(len(current_states)):

        transitions.append(
            {
                "current": current_states[i].strip(),
                "input": inputs[i].strip(),
                "next": next_states[i].strip(),
                "output": outputs[i].strip()
            }
        )

    result = convert_mealy_to_moore(transitions)
    with open("data/mealy.json", "w") as file:
        json.dump(
            transitions,
            file,
            indent=4
    )
    generate_mealy_diagram(transitions)

    generate_moore_diagram(
        result["moore_states"],
        result["moore_transitions"]
    )

    print("\n==============================")
    print("ORIGINAL MEALY MACHINE")
    print("==============================")

    for t in transitions:
        print(t)

    print("\n==============================")
    print("GENERATED MOORE STATES")
    print("==============================")

    for state, output in result["moore_states"].items():
        print(state, "=>", output)

    print("\n==============================")
    print("GENERATED MOORE TRANSITIONS")
    print("==============================")

    for t in result["moore_transitions"]:
        print(t)

    print("\n==============================")

    return render_template(
    "result.html",
    mealy_transitions=transitions,
    moore_states=result["moore_states"],
    moore_transitions=result["moore_transitions"]
    )

@app.route("/simulation")
def simulation():

    return render_template(
        "simulation.html",
        result=None
    )

@app.route("/run_simulation", methods=["POST"])
def run_simulation():

    input_string = request.form["input_string"]

    with open("data/mealy.json", "r") as file:

        transitions = json.load(file)

    result = simulate_mealy(
        transitions,
        input_string
    )

    return render_template(
        "simulation.html",
        result=result,
        input_string=input_string
    )
    
@app.route('/generated/<path:filename>')
def generated_files(filename):
    return send_from_directory(
        'generated',
        filename
    )

if __name__ == "__main__":
    app.run(debug=True)