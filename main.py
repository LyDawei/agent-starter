"""
Simple AI Agent Example
This demonstrates the basic concepts of creating an AI agent with:
- Environment interaction
- Decision making
- Learning/memory
- Goal-oriented behavior
"""

import random
import json
from datetime import datetime
from typing import Dict, List, Any, Optional

class SimpleAgent:
    """
    A basic AI agent that can:
    1. Perceive its environment
    2. Make decisions based on its knowledge
    3. Take actions
    4. Learn from experiences
    """
    
    def __init__(self, name: str, goal: str):
        self.name = name
        self.goal = goal
        self.knowledge = {}  # Agent's memory/knowledge base
        self.experience = []  # History of actions and outcomes
        self.energy = 100    # Agent's current energy level
        self.position = {"x": 0, "y": 0}  # Agent's position in environment
        
    def perceive(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perceive the current state of the environment
        This is where the agent gathers information about its surroundings
        """
        perception = {
            "timestamp": datetime.now().isoformat(),
            "environment_state": environment,
            "self_state": {
                "energy": self.energy,
                "position": self.position,
                "goal": self.goal
            }
        }
        return perception
    
    def decide(self, perception: Dict[str, Any]) -> str:
        """
        Make a decision based on current perception and past experience
        This is the agent's reasoning/decision-making process
        """
        # Simple decision-making logic
        env_state = perception["environment_state"]
        
        # If energy is low, prioritize resting
        if self.energy < 30:
            return "rest"
        
        # If there's food nearby and hungry, go eat
        if "food" in env_state and self.energy < 70:
            return "eat"
        
        # If there's a threat, avoid it
        if "threat" in env_state:
            return "flee"
        
        # If there's a learning opportunity, take it
        if "knowledge_source" in env_state:
            return "learn"
        
        # Otherwise, explore randomly
        actions = ["move_north", "move_south", "move_east", "move_west", "rest"]
        return random.choice(actions)
    
    def act(self, action: str, environment: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the chosen action and return the result
        """
        result = {"action": action, "success": False, "message": ""}
        
        if action == "rest":
            self.energy = min(100, self.energy + 20)
            result["success"] = True
            result["message"] = f"{self.name} rested and gained energy"
            
        elif action == "eat":
            if "food" in environment:
                self.energy = min(100, self.energy + 30)
                result["success"] = True
                result["message"] = f"{self.name} ate food and gained energy"
            else:
                result["message"] = "No food available"
                
        elif action == "learn":
            if "knowledge_source" in environment:
                new_knowledge = environment["knowledge_source"]
                self.knowledge.update(new_knowledge)
                result["success"] = True
                result["message"] = f"{self.name} learned: {list(new_knowledge.keys())}"
            else:
                result["message"] = "No knowledge source available"
                
        elif action == "flee":
            # Move to a random position (simulating fleeing)
            self.position["x"] += random.randint(-2, 2)
            self.position["y"] += random.randint(-2, 2)
            self.energy -= 10
            result["success"] = True
            result["message"] = f"{self.name} fled to position {self.position}"
            
        elif action.startswith("move_"):
            # Movement actions
            direction = action.split("_")[1]
            if direction == "north":
                self.position["y"] += 1
            elif direction == "south":
                self.position["y"] -= 1
            elif direction == "east":
                self.position["x"] += 1
            elif direction == "west":
                self.position["x"] -= 1
            
            self.energy -= 5
            result["success"] = True
            result["message"] = f"{self.name} moved {direction} to {self.position}"
        
        return result
    
    def learn(self, perception: Dict[str, Any], action: str, result: Dict[str, Any]):
        """
        Learn from the experience (perception -> action -> result)
        This is where the agent updates its knowledge based on outcomes
        """
        experience = {
            "timestamp": datetime.now().isoformat(),
            "perception": perception,
            "action": action,
            "result": result,
            "energy_before": perception["self_state"]["energy"],
            "energy_after": self.energy
        }
        
        self.experience.append(experience)
        
        # Simple learning: remember what actions work well
        if result["success"] and result["action"] not in self.knowledge:
            self.knowledge[f"successful_{result['action']}"] = True
    
    def get_status(self) -> Dict[str, Any]:
        """Get current status of the agent"""
        return {
            "name": self.name,
            "goal": self.goal,
            "energy": self.energy,
            "position": self.position,
            "knowledge_count": len(self.knowledge),
            "experience_count": len(self.experience)
        }

class Environment:
    """
    Simple environment for the agent to interact with
    """
    
    def __init__(self):
        self.state = {}
        self.turn = 0
    
    def update(self):
        """Update environment state each turn"""
        self.turn += 1
        self.state = {}
        
        # Randomly add elements to environment
        if random.random() < 0.3:
            self.state["food"] = {"type": "apple", "energy_value": 30}
        
        if random.random() < 0.2:
            self.state["threat"] = {"type": "predator", "danger_level": 5}
        
        if random.random() < 0.25:
            self.state["knowledge_source"] = {
                f"fact_{self.turn}": f"Knowledge gained at turn {self.turn}",
                "environment_tip": "Energy management is key to survival"
            }
    
    def get_state(self) -> Dict[str, Any]:
        """Get current environment state"""
        return self.state.copy()

def run_simulation(agent: SimpleAgent, environment: Environment, turns: int = 10):
    """
    Run a simulation of the agent in the environment
    """
    print(f"Starting simulation with {agent.name}")
    print(f"Agent goal: {agent.goal}")
    print("=" * 50)
    
    for turn in range(turns):
        print(f"\n--- Turn {turn + 1} ---")
        
        # Update environment
        environment.update()
        env_state = environment.get_state()
        
        # Agent perceives environment
        perception = agent.perceive(env_state)
        
        # Agent decides what to do
        action = agent.decide(perception)
        
        # Agent acts
        result = agent.act(action, env_state)
        
        # Agent learns from the experience
        agent.learn(perception, action, result)
        
        # Print what happened
        print(f"Environment: {list(env_state.keys())}")
        print(f"Action: {action}")
        print(f"Result: {result['message']}")
        print(f"Agent status: Energy={agent.energy}, Position={agent.position}")
        
        # Check if agent is out of energy
        if agent.energy <= 0:
            print(f"\n{agent.name} ran out of energy! Simulation ended.")
            break
    
    print("\n" + "=" * 50)
    print("Final Agent Status:")
    print(json.dumps(agent.get_status(), indent=2))
    
    if agent.experience:
        print(f"\nAgent learned {len(agent.knowledge)} things during the simulation")
        print("Sample experiences:")
        for i, exp in enumerate(agent.experience[-3:]):  # Show last 3 experiences
            print(f"{i+1}. {exp['action']} -> {exp['result']['message']}")

def main():
    """
    Main function to demonstrate the AI agent
    """
    print("🤖 AI Agent Learning Demo")
    print("This demonstrates a simple AI agent that can:")
    print("- Perceive its environment")
    print("- Make decisions based on goals and knowledge")
    print("- Take actions")
    print("- Learn from experiences")
    print()
    
    # Create an agent with a goal
    agent = SimpleAgent(
        name="Explorer Bot",
        goal="Survive and learn about the environment"
    )
    
    # Create an environment
    environment = Environment()
    
    # Run the simulation
    run_simulation(agent, environment, turns=15)
    
    print("\n🎓 Key Concepts Demonstrated:")
    print("1. **Perception**: Agent observes environment state")
    print("2. **Decision Making**: Agent chooses actions based on current state")
    print("3. **Action Execution**: Agent performs actions that affect the world")
    print("4. **Learning**: Agent stores experiences and improves over time")
    print("5. **Goal-Oriented Behavior**: Agent makes decisions to achieve its goals")

if __name__ == "__main__":
    main()