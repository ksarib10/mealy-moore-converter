from graphviz import Digraph


def generate_mealy_diagram(transitions):

    dot = Digraph("Mealy")

    dot.attr(rankdir="LR")

    states = set()

    for t in transitions:

        states.add(t["current"])
        states.add(t["next"])

    for state in states:
        dot.node(state, state)

    for t in transitions:

        label = f'{t["input"]}/{t["output"]}'

        dot.edge(
            t["current"],
            t["next"],
            label=label
        )

    dot.render(
        "generated/mealy_diagram",
        format="png",
        cleanup=True
    )



def generate_moore_diagram(
    moore_states,
    moore_transitions
):

    dot = Digraph("Moore")

    dot.attr(rankdir="LR")

    for state, output in moore_states.items():

        dot.node(
            state,
            f"{state}\nOutput={output}"
        )

    for t in moore_transitions:

        dot.edge(
            t["current"],
            t["next"],
            label=t["input"]
        )

    dot.render(
        "generated/moore_diagram",
        format="png",
        cleanup=True
    )