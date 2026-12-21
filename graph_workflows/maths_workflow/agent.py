
from google.adk import Workflow, Event
from google.adk.workflow import START


def double(node_input: str) -> int:
    result = int(node_input) * 2
    return result


def add_ten(node_input: int) -> int:
    result = node_input + 10
    return result


def square(node_input: int) -> Event:
    result = node_input ** 2

    return Event(
        output=result,
        message=f"Final result: {result}"
    )


root_agent = Workflow(
    name="math_workflow",
    edges=[
        (START, double, add_ten, square)
    ]
)
