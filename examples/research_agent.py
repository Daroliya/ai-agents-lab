import sys
sys.path.insert(0, "src")
from agent import Agent

agent = Agent(
    name="Research Agent",
    goal="Find clear evidence on a topic and summarise it with sources",
)
agent.run()
