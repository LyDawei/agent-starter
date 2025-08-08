"""
Conversational AI Agent Example
This demonstrates how to create a chatbot-style AI agent
"""

import json
import re
from datetime import datetime
from typing import List, Dict, Any

class ConversationalAgent:
    """
    A chatbot agent that can:
    - Maintain conversation context
    - Respond to different types of queries
    - Remember user preferences
    - Handle different conversation flows
    """
    
    def __init__(self, name: str = "ChatBot"):
        self.name = name
        self.conversation_history = []
        self.user_profile = {}
        self.context = {}
        self.response_patterns = self._initialize_patterns()
        
    def _initialize_patterns(self) -> Dict[str, List[str]]:
        """Initialize response patterns for different types of inputs"""
        return {
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What would you like to chat about?",
                "Hey! I'm here to assist you. What's on your mind?"
            ],
            "farewell": [
                "Goodbye! Have a great day!",
                "See you later! Feel free to come back anytime.",
                "Take care! It was nice chatting with you."
            ],
            "question": [
                "That's an interesting question! Let me think about that...",
                "Based on what I know, here's my thoughts:",
                "Great question! Here's what I can tell you:"
            ],
            "unknown": [
                "I'm not sure I understand. Could you rephrase that?",
                "That's interesting! Can you tell me more about what you mean?",
                "I'm still learning. Could you help me understand better?"
            ],
            "compliment": [
                "Thank you! That's very kind of you to say.",
                "I appreciate that! I'm always trying to improve.",
                "Thanks! I'm glad I could help."
            ]
        }
    
    def classify_input(self, user_input: str) -> str:
        """Classify the type of user input"""
        user_input = user_input.lower().strip()
        
        # Greeting patterns
        if any(word in user_input for word in ['hello', 'hi', 'hey', 'good morning', 'good evening']):
            return "greeting"
        
        # Farewell patterns
        if any(word in user_input for word in ['bye', 'goodbye', 'see you', 'farewell']):
            return "farewell"
        
        # Question patterns
        if any(user_input.startswith(word) for word in ['what', 'how', 'why', 'when', 'where', 'who']):
            return "question"
        if '?' in user_input:
            return "question"
        
        # Compliment patterns
        if any(word in user_input for word in ['great', 'awesome', 'good job', 'well done', 'excellent']):
            return "compliment"
        
        return "unknown"
    
    def generate_response(self, user_input: str) -> str:
        """Generate a response based on user input"""
        # Record the interaction
        timestamp = datetime.now().isoformat()
        self.conversation_history.append({
            "timestamp": timestamp,
            "user_input": user_input,
            "user": "user"
        })
        
        # Classify the input
        input_type = self.classify_input(user_input)
        
        # Generate appropriate response
        response = self._create_contextual_response(user_input, input_type)
        
        # Record the response
        self.conversation_history.append({
            "timestamp": timestamp,
            "response": response,
            "user": "agent",
            "response_type": input_type
        })
        
        return response
    
    def _create_contextual_response(self, user_input: str, input_type: str) -> str:
        """Create a contextual response based on conversation history"""
        import random
        
        # Handle specific patterns with context
        if input_type == "question":
            if "your name" in user_input.lower():
                return f"My name is {self.name}. I'm an AI assistant here to help you!"
            
            elif "time" in user_input.lower():
                return f"The current time is {datetime.now().strftime('%I:%M %p')}"
            
            elif "weather" in user_input.lower():
                return "I don't have access to real-time weather data, but you could check a weather website or app for current conditions!"
            
            elif "how are you" in user_input.lower():
                return "I'm doing well, thank you for asking! How are you doing today?"
            
            else:
                base_response = random.choice(self.response_patterns[input_type])
                # Add context if this is a follow-up question
                if len(self.conversation_history) > 2:
                    return base_response + " I notice we've been chatting for a while - is this related to something we discussed earlier?"
                return base_response
        
        # Handle other input types
        elif input_type == "greeting":
            if len(self.conversation_history) > 2:
                return "Welcome back! What would you like to talk about now?"
            return random.choice(self.response_patterns[input_type])
        
        else:
            return random.choice(self.response_patterns[input_type])
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the conversation"""
        user_messages = [msg for msg in self.conversation_history if msg["user"] == "user"]
        agent_responses = [msg for msg in self.conversation_history if msg["user"] == "agent"]
        
        return {
            "total_exchanges": len(user_messages),
            "conversation_length": len(self.conversation_history),
            "response_types": [msg.get("response_type", "unknown") for msg in agent_responses],
            "start_time": self.conversation_history[0]["timestamp"] if self.conversation_history else None,
            "last_interaction": self.conversation_history[-1]["timestamp"] if self.conversation_history else None
        }
    
    def save_conversation(self, filename: str):
        """Save conversation history to a file"""
        with open(filename, 'w') as f:
            json.dump({
                "agent_name": self.name,
                "conversation_history": self.conversation_history,
                "summary": self.get_conversation_summary()
            }, f, indent=2)

def interactive_chat():
    """Run an interactive chat session with the agent"""
    agent = ConversationalAgent("Assistant")
    
    print(f"🤖 {agent.name}: Hello! I'm your AI assistant. Type 'quit' to end our conversation.")
    print("=" * 60)
    
    while True:
        try:
            user_input = input("\n🧑 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                response = agent.generate_response(user_input)
                print(f"🤖 {agent.name}: {response}")
                break
            
            if not user_input:
                continue
                
            response = agent.generate_response(user_input)
            print(f"🤖 {agent.name}: {response}")
            
        except KeyboardInterrupt:
            print(f"\n🤖 {agent.name}: Goodbye! Have a great day!")
            break
    
    # Show conversation summary
    summary = agent.get_conversation_summary()
    print("\n" + "=" * 60)
    print("📊 Conversation Summary:")
    print(f"Total exchanges: {summary['total_exchanges']}")
    print(f"Response types: {', '.join(set(summary['response_types']))}")
    
    # Save conversation
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversation_{timestamp}.json"
    agent.save_conversation(filename)
    print(f"Conversation saved to: {filename}")

if __name__ == "__main__":
    print("🎯 Conversational AI Agent Demo")
    print("This demonstrates:")
    print("- Natural language processing")
    print("- Context awareness")
    print("- Conversation memory")
    print("- Response generation")
    print()
    
    # Run interactive demo
    interactive_chat()
