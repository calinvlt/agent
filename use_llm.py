from agent.agent import Agent
from agent.llm import LLM


llm = LLM(model="gemma4:e4b")
agent = Agent(llm=llm)

resp = agent.run("Hi! What is 3+3?")
print(resp)
print(agent.trajectory.runs)