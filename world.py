class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def step(self, rules):
        for agent in self.agents:
            agent.move(self)
        self.resolve_interactions(rules)

    def resolve_interactions(self, rules):
        positions = {}
        for agent in self.agents:
            key = (agent.x, agent.y)
            positions.setdefault(key, []).append(agent)

        for agents in positions.values():
            if len(agents) > 1:
                # Example: very simple 2-agent rule
                a1, a2 = agents[:2]
                rule_key = f"{a1.name} meets {a2.name}"
                if rule_key in rules["interactions"]:
                    print(f"Rule triggered: {rule_key} -> {rules['interactions'][rule_key]}")
