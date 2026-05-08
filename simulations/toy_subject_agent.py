
import random

class SubjectAgent:
    def __init__(self):
        self.foam = 1.0

    def iterate(self):
        self.foam = max(0.0, self.foam - random.uniform(0.01, 0.1))

agent = SubjectAgent()

for i in range(20):
    agent.iterate()
    print(i, agent.foam)
