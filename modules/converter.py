def convert_mealy_to_moore(mealy_transitions):
    """
    Converts a Mealy Machine into an equivalent Moore Machine.

    Input Example:
    [
        {
            "current": "q0",
            "input": "0",
            "next": "q1",
            "output": "0"
        }
    ]

    Returns:
    {
        "moore_states": {...},
        "moore_transitions": [...]
    }
    """

    # -----------------------------
    # Create Moore States
    # -----------------------------

    moore_states = {}

    for transition in mealy_transitions:

        destination = transition["next"]
        output = transition["output"]

        moore_state = f"{destination}_{output}"

        moore_states[moore_state] = output

    # -----------------------------
    # Build Moore Transitions
    # -----------------------------

    moore_transitions = []

    for transition in mealy_transitions:

        source_original = transition["current"]
        input_symbol = transition["input"]

        destination_original = transition["next"]
        transition_output = transition["output"]

        destination_moore = (
            f"{destination_original}_{transition_output}"
        )

        possible_sources = []

        for state in moore_states:

            original_name = "_".join(state.split("_")[:-1])

            if original_name == source_original:
                possible_sources.append(state)

        if not possible_sources:
            possible_sources = [source_original]

        for source_state in possible_sources:

            moore_transitions.append(
                {
                    "current": source_state,
                    "input": input_symbol,
                    "next": destination_moore
                }
            )

    return {
        "moore_states": moore_states,
        "moore_transitions": moore_transitions
    }