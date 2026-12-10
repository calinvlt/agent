from agent.llm import LLM
from agent.memory.memory import Memory
from agent.memory.memory import Memory
from agent.trajectory import Trajectory


class Agent:
    """An agent that can take actions in an environment"""

    def __init__(self, llm: LLM, memory: Memory):
        self.llm = llm
        self.memory = memory
        self.tools = None
        self.planner = None
        self.trajectory = Trajectory()

    def run(self, task: str):
        self.memory.add(role="user", content=task)
        self.trajectory.initialize(task)
        return self._step()

    def _step(self) -> str:
        response = self.llm.generate(self.memory.get_messages())
        self.memory.add(role="assistant", content=response.content, tool_call=response.tool_call)
        self.trajectory.add(response)
        return response.content

    def _execute_action(self, action: str) -> str | None:
        return f"Executed action: {action}"