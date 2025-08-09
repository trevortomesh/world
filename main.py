import json
import time
from world import World
from agent import Agent

def render(world):
    grid = [["." for _ in range(world.width)] for _ in range(world.height)]
    for agent in world.agents:
        grid[agent.y][agent.x] = agent.symbol
    print("\n".join(" ".join(row) for row in grid))

def main():
    with open("rules.json") as f:
        config = json.load(f)

    width = config["map"]["width"]
    height = config["map"]["height"]
    world = World(width, height)

    for agent_info in config["agents"]:
        agent = Agent(
            name=agent_info["name"],
            symbol=agent_info["symbol"],
            x=agent_info["x"],
            y=agent_info["y"]
        )
        world.add_agent(agent)

    rules = config  # Rules and map are in the same JSON now

    while True:
        render(world)
        world.step(rules)
        time.sleep(1)
        print("\033[H\033[J", end="")  # clear terminal

if __name__ == "__main__":
    main()