def simulate_mealy(transitions, input_string):

    transition_map = {}

    for t in transitions:

        key = (t["current"], t["input"])

        transition_map[key] = {
            "next": t["next"],
            "output": t["output"]
        }

    current_state = transitions[0]["current"]

    simulation_steps = []

    output_string = ""

    for symbol in input_string:

        key = (current_state, symbol)

        if key not in transition_map:
            break

        next_info = transition_map[key]

        simulation_steps.append(
            {
                "current": current_state,
                "input": symbol,
                "output": next_info["output"],
                "next": next_info["next"]
            }
        )

        output_string += next_info["output"]

        current_state = next_info["next"]

    return {
        "steps": simulation_steps,
        "output_string": output_string
    }