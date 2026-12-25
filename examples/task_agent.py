import sys
sys.path.insert(0, "src")
from agent import Agent

agent = Agent(
    name="Task Agent",
    goal="Turn a rough idea into a checked task list",
)
agent.run()
