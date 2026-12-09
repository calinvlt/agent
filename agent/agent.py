from agent.llm import LLM
from agent.trajectory import Trajectory


class Agent:
    """An agent that can take actions in an environment"""

    def __init__(self, llm: LLM):
        self.llm = llm
        self.memory = None
        self.tools = None
        self.planner = None
        self.trajectory = Trajectory()

    def run(self, task: str):
        self.trajectory.initialize(task)
        return self._step(task)

    def _step(self, task: str) -> str:
        message = [{"role": "user", "content": task}]
        response = self.llm.generate(message)
        self.trajectory.add(response)
        return response.content