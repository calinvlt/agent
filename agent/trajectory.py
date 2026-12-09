from agent.response import Response
from agent.step import Step


class Trajectory:
    """Records agent execution as a sequence of steps"""
    def __init__(self):
        self.runs: list[dict] = []

    def initialize(self, query: str):
        self.runs.append({"query": query, "steps": []})

    def add(self, response: Response, observation: str | None = None):
        step = Step(
            thought=response.reasoning or "",
            metadata=response.metadata
        )

        if observation is not None:
            step.action = response.tool_call
            step.observation = observation
        else:
            step.answer = response.content

        self.runs[-1]["steps"].append(step)