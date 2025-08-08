"""
Learning AI Agent Example
This demonstrates an AI agent that can learn and improve its performance over time
using basic machine learning concepts
"""

import json
import random
import math
from datetime import datetime
from typing import Dict, List, Any, Tuple
from collections import defaultdict, deque

class LearningAgent:
    """
    An AI agent that learns from experience using:
    - Q-Learning for decision making
    - Pattern recognition for prediction
    - Adaptive behavior based on success/failure rates
    """
    
    def __init__(self, name: str = "LearningAgent"):
        self.name = name
        
        # Q-Learning parameters
        self.q_table = defaultdict(lambda: defaultdict(float))  # state -> action -> q_value
        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.exploration_rate = 0.3
        self.exploration_decay = 0.99
        
        # Experience and memory
        self.experiences = deque(maxlen=1000)  # Recent experiences for learning
        self.success_rates = defaultdict(list)  # Track success rates for different actions
        self.patterns = {}  # Learned patterns
        
        # Performance tracking
        self.episode_count = 0
        self.total_reward = 0
        self.performance_history = []
        
    def get_state_key(self, state: Dict[str, Any]) -> str:
        """Convert state dictionary to a hashable key"""
        # Simplified state representation - in practice, you might use feature extraction
        relevant_features = []
        
        if 'energy' in state:
            energy_level = "high" if state['energy'] > 70 else "medium" if state['energy'] > 30 else "low"
            relevant_features.append(f"energy_{energy_level}")
        
        if 'environment' in state:
            env_items = sorted(state['environment'].keys())
            relevant_features.append(f"env_{'_'.join(env_items) if env_items else 'empty'}")
        
        if 'position' in state:
            # Discretize position
            x, y = state['position'].get('x', 0), state['position'].get('y', 0)
            zone = f"zone_{(x//5)*5}_{(y//5)*5}"  # Group positions into 5x5 zones
            relevant_features.append(zone)
        
        return "|".join(relevant_features)
    
    def choose_action(self, state: Dict[str, Any], available_actions: List[str]) -> str:
        """Choose an action using epsilon-greedy strategy"""
        state_key = self.get_state_key(state)
        
        # Exploration vs Exploitation
        if random.random() < self.exploration_rate:
            # Explore: choose random action
            action = random.choice(available_actions)
            exploration_used = True
        else:
            # Exploit: choose best known action
            q_values = self.q_table[state_key]
            if q_values:
                # Choose action with highest Q-value
                best_actions = [action for action in available_actions 
                              if q_values[action] == max(q_values[action] for action in available_actions)]
                action = random.choice(best_actions)
            else:
                # No experience with this state, choose randomly
                action = random.choice(available_actions)
            exploration_used = False
        
        return action
    
    def learn_from_experience(self, state: Dict[str, Any], action: str, 
                            reward: float, next_state: Dict[str, Any], done: bool):
        """Update Q-values based on experience"""
        state_key = self.get_state_key(state)
        next_state_key = self.get_state_key(next_state)
        
        # Current Q-value
        current_q = self.q_table[state_key][action]
        
        # Calculate target Q-value
        if done:
            target_q = reward
        else:
            # Max Q-value for next state
            next_q_values = self.q_table[next_state_key]
            max_next_q = max(next_q_values.values()) if next_q_values else 0
            target_q = reward + self.discount_factor * max_next_q
        
        # Update Q-value using learning rate
        self.q_table[state_key][action] = current_q + self.learning_rate * (target_q - current_q)
        
        # Store experience
        experience = {
            'timestamp': datetime.now().isoformat(),
            'state': state,
            'action': action,
            'reward': reward,
            'next_state': next_state,
            'done': done,
            'q_value_before': current_q,
            'q_value_after': self.q_table[state_key][action]
        }
        self.experiences.append(experience)
        
        # Update success rates
        self.success_rates[action].append(reward > 0)
        if len(self.success_rates[action]) > 50:  # Keep only recent performance
            self.success_rates[action].pop(0)
        
        # Decay exploration rate
        self.exploration_rate *= self.exploration_decay
        self.exploration_rate = max(0.05, self.exploration_rate)  # Minimum exploration
    
    def predict_reward(self, state: Dict[str, Any], action: str) -> float:
        """Predict expected reward for a state-action pair"""
        state_key = self.get_state_key(state)
        return self.q_table[state_key].get(action, 0.0)
    
    def get_action_recommendations(self, state: Dict[str, Any], 
                                 available_actions: List[str]) -> List[Tuple[str, float]]:
        """Get ranked list of actions with predicted values"""
        state_key = self.get_state_key(state)
        recommendations = []
        
        for action in available_actions:
            predicted_reward = self.q_table[state_key].get(action, 0.0)
            success_rate = (sum(self.success_rates[action]) / len(self.success_rates[action]) 
                          if self.success_rates[action] else 0.5)
            
            # Combine Q-value with success rate
            combined_score = predicted_reward * 0.7 + success_rate * 0.3
            recommendations.append((action, combined_score))
        
        # Sort by score (descending)
        recommendations.sort(key=lambda x: x[1], reverse=True)
        return recommendations
    
    def detect_patterns(self) -> Dict[str, Any]:
        """Analyze experiences to detect patterns"""
        if len(self.experiences) < 10:
            return {}
        
        patterns = {}
        
        # Pattern 1: Time-based performance
        hourly_performance = defaultdict(list)
        for exp in self.experiences:
            hour = datetime.fromisoformat(exp['timestamp']).hour
            hourly_performance[hour].append(exp['reward'])
        
        best_hours = []
        for hour, rewards in hourly_performance.items():
            if len(rewards) >= 3:  # Minimum sample size
                avg_reward = sum(rewards) / len(rewards)
                if avg_reward > 0.5:  # Above average performance
                    best_hours.append((hour, avg_reward))
        
        if best_hours:
            best_hours.sort(key=lambda x: x[1], reverse=True)
            patterns['best_performance_hours'] = best_hours[:3]
        
        # Pattern 2: State-action success patterns
        successful_patterns = []
        for exp in self.experiences:
            if exp['reward'] > 0:
                state_key = self.get_state_key(exp['state'])
                successful_patterns.append((state_key, exp['action']))
        
        # Count pattern frequencies
        pattern_counts = defaultdict(int)
        for pattern in successful_patterns:
            pattern_counts[pattern] += 1
        
        # Get most common successful patterns
        if pattern_counts:
            top_patterns = sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            patterns['successful_state_actions'] = top_patterns
        
        # Pattern 3: Learning progress
        recent_rewards = [exp['reward'] for exp in list(self.experiences)[-50:]]
        early_rewards = [exp['reward'] for exp in list(self.experiences)[:50]]
        
        if len(recent_rewards) >= 10 and len(early_rewards) >= 10:
            recent_avg = sum(recent_rewards) / len(recent_rewards)
            early_avg = sum(early_rewards) / len(early_rewards)
            improvement = recent_avg - early_avg
            patterns['learning_improvement'] = {
                'early_average': early_avg,
                'recent_average': recent_avg,
                'improvement': improvement,
                'learning_trend': 'improving' if improvement > 0.1 else 'stable' if improvement > -0.1 else 'declining'
            }
        
        self.patterns = patterns
        return patterns
    
    def adapt_strategy(self):
        """Adapt learning strategy based on detected patterns"""
        patterns = self.detect_patterns()
        
        # Adapt exploration rate based on learning trend
        if 'learning_improvement' in patterns:
            trend = patterns['learning_improvement']['learning_trend']
            if trend == 'declining':
                # Increase exploration to find new strategies
                self.exploration_rate = min(0.5, self.exploration_rate * 1.2)
                print(f"🔄 Increased exploration rate to {self.exploration_rate:.3f} due to declining performance")
            elif trend == 'improving':
                # Decrease exploration to exploit good strategies
                self.exploration_rate = max(0.05, self.exploration_rate * 0.8)
                print(f"📈 Decreased exploration rate to {self.exploration_rate:.3f} due to improving performance")
        
        # Adjust learning rate based on experience
        if len(self.experiences) > 500:
            # Reduce learning rate as agent gains more experience
            self.learning_rate = max(0.01, 0.1 * math.exp(-len(self.experiences) / 1000))
    
    def episode_finished(self, total_reward: float):
        """Called at the end of each episode"""
        self.episode_count += 1
        self.total_reward += total_reward
        
        # Track performance
        self.performance_history.append({
            'episode': self.episode_count,
            'reward': total_reward,
            'exploration_rate': self.exploration_rate,
            'learning_rate': self.learning_rate,
            'timestamp': datetime.now().isoformat()
        })
        
        # Adapt strategy every 10 episodes
        if self.episode_count % 10 == 0:
            self.adapt_strategy()
        
        # Detect patterns every 25 episodes
        if self.episode_count % 25 == 0:
            patterns = self.detect_patterns()
            if patterns:
                print(f"🧠 Detected {len(patterns)} behavioral patterns")
    
    def get_learning_stats(self) -> Dict[str, Any]:
        """Get comprehensive learning statistics"""
        total_states = len(self.q_table)
        total_state_actions = sum(len(actions) for actions in self.q_table.values())
        
        avg_performance = (sum(perf['reward'] for perf in self.performance_history) / 
                          len(self.performance_history)) if self.performance_history else 0
        
        return {
            'agent_name': self.name,
            'episodes_completed': self.episode_count,
            'total_experiences': len(self.experiences),
            'states_learned': total_states,
            'state_action_pairs': total_state_actions,
            'current_exploration_rate': self.exploration_rate,
            'current_learning_rate': self.learning_rate,
            'average_performance': avg_performance,
            'patterns_detected': len(self.patterns),
            'recent_patterns': self.patterns
        }

class LearningEnvironment:
    """Environment for the learning agent to interact with"""
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        """Reset environment to initial state"""
        self.agent_energy = 100
        self.agent_position = {'x': 0, 'y': 0}
        self.step_count = 0
        self.max_steps = 50
        self.items_collected = 0
        self.threats_avoided = 0
        return self.get_state()
    
    def get_state(self) -> Dict[str, Any]:
        """Get current environment state"""
        # Generate dynamic environment
        environment = {}
        
        # Randomly place items
        if random.random() < 0.4:
            environment['food'] = {'energy_value': 20}
        if random.random() < 0.2:
            environment['treasure'] = {'value': 10}
        if random.random() < 0.3:
            environment['threat'] = {'damage': 15}
        if random.random() < 0.25:
            environment['energy_boost'] = {'boost': 30}
        
        return {
            'energy': self.agent_energy,
            'position': self.agent_position,
            'environment': environment,
            'step_count': self.step_count,
            'items_collected': self.items_collected
        }
    
    def step(self, action: str) -> Tuple[Dict[str, Any], float, bool]:
        """Execute action and return new state, reward, and done flag"""
        reward = 0
        self.step_count += 1
        
        # Process action
        if action == 'collect_food' and 'food' in self.get_state()['environment']:
            self.agent_energy = min(100, self.agent_energy + 20)
            reward = 15
            self.items_collected += 1
            
        elif action == 'collect_treasure' and 'treasure' in self.get_state()['environment']:
            reward = 25
            self.items_collected += 1
            
        elif action == 'avoid_threat' and 'threat' in self.get_state()['environment']:
            reward = 10
            self.threats_avoided += 1
            
        elif action == 'use_energy_boost' and 'energy_boost' in self.get_state()['environment']:
            self.agent_energy = min(100, self.agent_energy + 30)
            reward = 20
            
        elif action == 'rest':
            self.agent_energy = min(100, self.agent_energy + 10)
            reward = 5
            
        elif action.startswith('move_'):
            direction = action.split('_')[1]
            if direction == 'north':
                self.agent_position['y'] += 1
            elif direction == 'south':
                self.agent_position['y'] -= 1
            elif direction == 'east':
                self.agent_position['x'] += 1
            elif direction == 'west':
                self.agent_position['x'] -= 1
            
            self.agent_energy -= 3
            reward = 1  # Small reward for exploration
        
        else:
            reward = -2  # Penalty for invalid actions
        
        # Energy penalty
        if self.agent_energy <= 0:
            reward -= 20
            done = True
        else:
            done = self.step_count >= self.max_steps
        
        # Bonus rewards
        if self.items_collected >= 3:
            reward += 10  # Bonus for being productive
        
        new_state = self.get_state()
        return new_state, reward, done
    
    def get_available_actions(self, state: Dict[str, Any]) -> List[str]:
        """Get list of available actions based on current state"""
        actions = ['rest', 'move_north', 'move_south', 'move_east', 'move_west']
        
        environment = state.get('environment', {})
        if 'food' in environment:
            actions.append('collect_food')
        if 'treasure' in environment:
            actions.append('collect_treasure')
        if 'threat' in environment:
            actions.append('avoid_threat')
        if 'energy_boost' in environment:
            actions.append('use_energy_boost')
        
        return actions

def run_learning_demo():
    """Demonstrate the learning agent"""
    print("🧠 Learning AI Agent Demo")
    print("This demonstrates:")
    print("- Q-Learning for decision making")
    print("- Pattern detection and recognition")
    print("- Adaptive behavior based on experience")
    print("- Performance improvement over time")
    print()
    
    # Create agent and environment
    agent = LearningAgent("SmartExplorer")
    env = LearningEnvironment()
    
    # Run multiple episodes to see learning
    num_episodes = 50
    
    print(f"🎯 Running {num_episodes} training episodes...")
    
    for episode in range(num_episodes):
        state = env.reset()
        total_reward = 0
        steps = 0
        
        while True:
            available_actions = env.get_available_actions(state)
            action = agent.choose_action(state, available_actions)
            
            next_state, reward, done = env.step(action)
            agent.learn_from_experience(state, action, reward, next_state, done)
            
            total_reward += reward
            steps += 1
            state = next_state
            
            if done:
                break
        
        agent.episode_finished(total_reward)
        
        # Print progress every 10 episodes
        if (episode + 1) % 10 == 0:
            avg_reward = sum(perf['reward'] for perf in agent.performance_history[-10:]) / 10
            print(f"Episodes {episode-8}-{episode+1}: Average reward = {avg_reward:.2f}")
    
    # Show learning results
    print("\n" + "=" * 60)
    print("📊 Learning Results:")
    
    stats = agent.get_learning_stats()
    print(f"Total episodes: {stats['episodes_completed']}")
    print(f"States learned: {stats['states_learned']}")
    print(f"State-action pairs: {stats['state_action_pairs']}")
    print(f"Average performance: {stats['average_performance']:.2f}")
    print(f"Final exploration rate: {stats['current_exploration_rate']:.3f}")
    
    # Show detected patterns
    if stats['recent_patterns']:
        print("\n🔍 Detected Patterns:")
        for pattern_type, pattern_data in stats['recent_patterns'].items():
            print(f"- {pattern_type}: {pattern_data}")
    
    # Demonstrate learned behavior
    print("\n🎮 Demonstrating Learned Behavior:")
    state = env.reset()
    available_actions = env.get_available_actions(state)
    recommendations = agent.get_action_recommendations(state, available_actions)
    
    print("Current state:", {k: v for k, v in state.items() if k != 'environment'})
    print("Environment:", list(state['environment'].keys()))
    print("Action recommendations (action, predicted_value):")
    for i, (action, score) in enumerate(recommendations[:3]):
        print(f"  {i+1}. {action}: {score:.3f}")

if __name__ == "__main__":
    run_learning_demo()
