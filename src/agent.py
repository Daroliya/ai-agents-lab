from dataclasses import dataclass, field

@dataclass
class Agent:
    name: str
    goal: str
    memory: list = field(default_factory=list)

    def plan(self):
        steps = [
            f"Understand the goal: {self.goal}",
            "Break the goal into small steps",
            "Use tools where needed",
            "Check the result before finishing",
        ]
        self.memory.extend(steps)
        return steps

    def run(self):
        print(f"{self.name} starting")
        for i, step in enumerate(self.plan(), 1):
            print(f"{i}. {step}")
        print("Done.")
