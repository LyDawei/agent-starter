"""
AI Agent Comparison and Examples
This file provides a side-by-side comparison of different agent types
and demonstrates when to use each one.
"""

from datetime import datetime

class AgentComparison:
    """Utility class to compare different types of AI agents"""
    
    def __init__(self):
        self.agent_types = {
            "Reactive Agent": {
                "description": "Responds directly to current environment state",
                "best_for": ["Simple automation", "Real-time responses", "Reflex behaviors"],
                "complexity": "Low",
                "memory_usage": "Minimal",
                "learning": "None",
                "example_use_cases": [
                    "Thermostat control",
                    "Motion sensor lights", 
                    "Simple game AI",
                    "Basic chatbot responses"
                ],
                "pros": ["Fast response", "Simple to implement", "Predictable behavior"],
                "cons": ["No learning", "Can't handle complex scenarios", "No planning"]
            },
            
            "Conversational Agent": {
                "description": "Processes natural language and maintains dialogue context",
                "best_for": ["Customer service", "Virtual assistants", "Educational tools"],
                "complexity": "Medium",
                "memory_usage": "Medium",
                "learning": "Context-based",
                "example_use_cases": [
                    "Customer support chatbot",
                    "Virtual assistant",
                    "Language tutoring system",
                    "FAQ automation"
                ],
                "pros": ["Natural interaction", "Context awareness", "Scalable"],
                "cons": ["Limited domain knowledge", "Can misunderstand complex queries"]
            },
            
            "Task-Oriented Agent": {
                "description": "Breaks down complex goals into manageable subtasks",
                "best_for": ["Project management", "Workflow automation", "Planning systems"],
                "complexity": "High",
                "memory_usage": "High",
                "learning": "Experience-based",
                "example_use_cases": [
                    "Project management system",
                    "Manufacturing workflow",
                    "Software deployment pipeline",
                    "Event planning assistant"
                ],
                "pros": ["Handles complexity", "Systematic approach", "Progress tracking"],
                "cons": ["Complex to implement", "Rigid planning", "Resource intensive"]
            },
            
            "Learning Agent": {
                "description": "Improves performance through experience and adaptation",
                "best_for": ["Game playing", "Optimization", "Personalization"],
                "complexity": "Very High",
                "memory_usage": "Very High",
                "learning": "Continuous",
                "example_use_cases": [
                    "Game playing AI",
                    "Trading algorithms",
                    "Recommendation systems",
                    "Adaptive user interfaces"
                ],
                "pros": ["Improves over time", "Adapts to changes", "Discovers strategies"],
                "cons": ["Unpredictable behavior", "Requires training data", "Complex debugging"]
            }
        }
    
    def print_comparison_table(self):
        """Print a formatted comparison table"""
        print("🔍 AI Agent Types Comparison")
        print("=" * 80)
        
        # Headers
        print(f"{'Agent Type':<20} {'Complexity':<12} {'Learning':<15} {'Best For':<30}")
        print("-" * 80)
        
        # Rows
        for name, details in self.agent_types.items():
            best_for = ", ".join(details["best_for"][:2])  # First 2 items
            if len(details["best_for"]) > 2:
                best_for += "..."
            
            print(f"{name:<20} {details['complexity']:<12} {details['learning']:<15} {best_for:<30}")
        
        print("\n")
    
    def get_recommendations(self, requirements):
        """Get agent type recommendations based on requirements"""
        recommendations = []
        
        requirements_lower = [req.lower() for req in requirements]
        
        for agent_type, details in self.agent_types.items():
            score = 0
            matched_criteria = []
            
            # Check if requirements match use cases
            for use_case in details["example_use_cases"]:
                for req in requirements_lower:
                    if req in use_case.lower():
                        score += 2
                        matched_criteria.append(use_case)
            
            # Check if requirements match best_for categories
            for category in details["best_for"]:
                for req in requirements_lower:
                    if req in category.lower():
                        score += 3
                        matched_criteria.append(category)
            
            if score > 0:
                recommendations.append({
                    "agent_type": agent_type,
                    "score": score,
                    "matched_criteria": list(set(matched_criteria)),
                    "details": details
                })
        
        # Sort by score
        recommendations.sort(key=lambda x: x["score"], reverse=True)
        return recommendations
    
    def print_detailed_comparison(self, agent_type):
        """Print detailed information about a specific agent type"""
        if agent_type not in self.agent_types:
            print(f"❌ Unknown agent type: {agent_type}")
            return
        
        details = self.agent_types[agent_type]
        
        print(f"📋 Detailed Analysis: {agent_type}")
        print("=" * 60)
        print(f"Description: {details['description']}")
        print(f"Complexity: {details['complexity']}")
        print(f"Memory Usage: {details['memory_usage']}")
        print(f"Learning Capability: {details['learning']}")
        
        print(f"\n✅ Pros:")
        for pro in details['pros']:
            print(f"  • {pro}")
        
        print(f"\n❌ Cons:")
        for con in details['cons']:
            print(f"  • {con}")
        
        print(f"\n🎯 Best For:")
        for category in details['best_for']:
            print(f"  • {category}")
        
        print(f"\n💡 Example Use Cases:")
        for use_case in details['example_use_cases']:
            print(f"  • {use_case}")
        
        print("\n")

def decision_tree_helper():
    """Interactive helper to choose the right agent type"""
    print("🤖 AI Agent Decision Helper")
    print("Answer a few questions to find the best agent type for your needs!")
    print("-" * 60)
    
    # Collect requirements
    print("1. What is your primary goal? (e.g., 'customer service', 'game playing', 'automation')")
    primary_goal = input("   Your answer: ").strip()
    
    print("\n2. Do you need the agent to learn and improve over time? (yes/no)")
    needs_learning = input("   Your answer: ").strip().lower()
    
    print("\n3. Will the agent handle complex, multi-step tasks? (yes/no)")
    complex_tasks = input("   Your answer: ").strip().lower()
    
    print("\n4. Do you need natural language conversation? (yes/no)")
    needs_conversation = input("   Your answer: ").strip().lower()
    
    print("\n5. What's your complexity tolerance? (simple/medium/high)")
    complexity_tolerance = input("   Your answer: ").strip().lower()
    
    # Build requirements list
    requirements = [primary_goal]
    
    if needs_learning == "yes":
        requirements.extend(["learning", "improvement", "adaptation"])
    
    if complex_tasks == "yes":
        requirements.extend(["planning", "workflow", "tasks"])
    
    if needs_conversation == "yes":
        requirements.extend(["conversation", "natural language", "chat"])
    
    # Simple decision logic
    recommendation = None
    explanation = ""
    
    if needs_conversation == "yes":
        recommendation = "Conversational Agent"
        explanation = "You need natural language interaction capabilities."
    
    elif complex_tasks == "yes" and needs_learning != "yes":
        recommendation = "Task-Oriented Agent" 
        explanation = "You need to handle complex workflows without learning requirements."
    
    elif needs_learning == "yes":
        recommendation = "Learning Agent"
        explanation = "You need an agent that improves over time through experience."
    
    elif complexity_tolerance == "simple":
        recommendation = "Reactive Agent"
        explanation = "You prefer simplicity and don't need advanced features."
    
    else:
        # Get recommendations using the comparison class
        comparison = AgentComparison()
        recommendations = comparison.get_recommendations(requirements)
        
        if recommendations:
            recommendation = recommendations[0]["agent_type"]
            explanation = f"Based on your requirements: {', '.join(requirements[:3])}"
    
    print("\n" + "=" * 60)
    print("🎯 RECOMMENDATION")
    print("=" * 60)
    
    if recommendation:
        print(f"Best Agent Type: {recommendation}")
        print(f"Reason: {explanation}")
        
        # Show detailed info
        comparison = AgentComparison()
        print(f"\n")
        comparison.print_detailed_comparison(recommendation)
        
        # Show implementation file
        file_mapping = {
            "Reactive Agent": "main.py",
            "Conversational Agent": "chatbot_agent.py", 
            "Task-Oriented Agent": "task_agent.py",
            "Learning Agent": "learning_agent.py"
        }
        
        if recommendation in file_mapping:
            print(f"📁 Example Implementation: {file_mapping[recommendation]}")
            print(f"   Run: python {file_mapping[recommendation]}")
    
    else:
        print("❓ Unable to determine the best agent type.")
        print("Consider reviewing the comparison table and examples.")

def main():
    """Main function demonstrating agent comparison"""
    print("🤖 AI Agent Types - Comparison and Selection Guide")
    print()
    
    comparison = AgentComparison()
    
    # Show comparison table
    comparison.print_comparison_table()
    
    # Example recommendations
    print("💡 Example Recommendations:")
    print("-" * 40)
    
    example_requirements = [
        (["customer service", "chat"], "Customer Service System"),
        (["game", "learning", "strategy"], "Game Playing AI"),
        (["workflow", "planning", "tasks"], "Project Management"),
        (["simple", "automation", "control"], "Home Automation")
    ]
    
    for requirements, scenario in example_requirements:
        print(f"\nScenario: {scenario}")
        print(f"Requirements: {', '.join(requirements)}")
        
        recommendations = comparison.get_recommendations(requirements)
        if recommendations:
            top_rec = recommendations[0]
            print(f"Recommended: {top_rec['agent_type']} (score: {top_rec['score']})")
            print(f"Why: {', '.join(top_rec['matched_criteria'][:2])}")
    
    print("\n" + "=" * 60)
    print("🔧 INTERACTIVE HELPER")
    print("=" * 60)
    
    while True:
        choice = input("\nWould you like personalized recommendations? (yes/no/quit): ").strip().lower()
        
        if choice == "yes":
            decision_tree_helper()
        elif choice == "no":
            print("\n📚 Check out the example files:")
            print("  • main.py - Basic reactive agent")
            print("  • chatbot_agent.py - Conversational agent") 
            print("  • task_agent.py - Task-oriented agent")
            print("  • learning_agent.py - Learning agent")
            break
        elif choice == "quit":
            break
        else:
            print("Please answer 'yes', 'no', or 'quit'")
    
    print("\n🎉 Happy coding! Remember to start simple and build complexity gradually.")

if __name__ == "__main__":
    main()
