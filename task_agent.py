"""
Task-Oriented AI Agent Example
This demonstrates an AI agent that can break down complex tasks and execute them step by step
"""

import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

class Task:
    """Represents a single task that can be executed by the agent"""
    
    def __init__(self, name: str, description: str, dependencies: List[str] = None):
        self.name = name
        self.description = description
        self.dependencies = dependencies or []
        self.status = TaskStatus.PENDING
        self.created_at = datetime.now()
        self.started_at = None
        self.completed_at = None
        self.result = None
        self.error = None
    
    def start(self):
        """Mark task as started"""
        self.status = TaskStatus.IN_PROGRESS
        self.started_at = datetime.now()
    
    def complete(self, result: Any = None):
        """Mark task as completed"""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()
        self.result = result
    
    def fail(self, error: str):
        """Mark task as failed"""
        self.status = TaskStatus.FAILED
        self.error = error
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary representation"""
        return {
            "name": self.name,
            "description": self.description,
            "dependencies": self.dependencies,
            "status": self.status.value,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "result": self.result,
            "error": self.error
        }

class TaskAgent:
    """
    An AI agent that can:
    - Break down complex goals into smaller tasks
    - Execute tasks in the correct order (handling dependencies)
    - Monitor progress and handle failures
    - Adapt execution based on results
    """
    
    def __init__(self, name: str = "TaskAgent"):
        self.name = name
        self.tasks = {}  # Task name -> Task object
        self.execution_history = []
        self.skills = self._initialize_skills()
    
    def _initialize_skills(self) -> Dict[str, callable]:
        """Initialize the skills/capabilities of the agent"""
        return {
            "calculate": self._skill_calculate,
            "write_file": self._skill_write_file,
            "read_file": self._skill_read_file,
            "analyze_data": self._skill_analyze_data,
            "send_notification": self._skill_send_notification,
            "web_search": self._skill_web_search,
            "schedule_task": self._skill_schedule_task
        }
    
    def add_task(self, name: str, description: str, dependencies: List[str] = None) -> Task:
        """Add a new task to the agent's task list"""
        task = Task(name, description, dependencies)
        self.tasks[name] = task
        print(f"📝 Added task: {name}")
        return task
    
    def create_plan(self, goal: str) -> List[str]:
        """
        Break down a complex goal into smaller, executable tasks
        This is a simplified version - in practice, this would use more sophisticated planning
        """
        goal_lower = goal.lower()
        task_names = []
        
        if "analyze" in goal_lower and "report" in goal_lower:
            # Data analysis and reporting workflow
            task_names = [
                "gather_requirements",
                "collect_data",
                "clean_data",
                "analyze_data",
                "generate_insights",
                "create_report",
                "review_report",
                "deliver_report"
            ]
            
            # Add tasks with dependencies
            self.add_task("gather_requirements", "Understand what analysis is needed")
            self.add_task("collect_data", "Gather relevant data sources", ["gather_requirements"])
            self.add_task("clean_data", "Clean and prepare data for analysis", ["collect_data"])
            self.add_task("analyze_data", "Perform statistical analysis", ["clean_data"])
            self.add_task("generate_insights", "Extract meaningful insights", ["analyze_data"])
            self.add_task("create_report", "Write comprehensive report", ["generate_insights"])
            self.add_task("review_report", "Review report for accuracy", ["create_report"])
            self.add_task("deliver_report", "Send report to stakeholders", ["review_report"])
            
        elif "build" in goal_lower and "app" in goal_lower:
            # Software development workflow
            task_names = [
                "define_requirements",
                "design_architecture",
                "setup_environment",
                "implement_core_features",
                "implement_ui",
                "write_tests",
                "integration_testing",
                "deployment"
            ]
            
            self.add_task("define_requirements", "Define app requirements and specifications")
            self.add_task("design_architecture", "Design system architecture", ["define_requirements"])
            self.add_task("setup_environment", "Setup development environment", ["design_architecture"])
            self.add_task("implement_core_features", "Build core functionality", ["setup_environment"])
            self.add_task("implement_ui", "Create user interface", ["implement_core_features"])
            self.add_task("write_tests", "Write unit and integration tests", ["implement_ui"])
            self.add_task("integration_testing", "Test full system integration", ["write_tests"])
            self.add_task("deployment", "Deploy application to production", ["integration_testing"])
            
        else:
            # Generic task breakdown
            task_names = [
                "understand_goal",
                "research_approaches",
                "create_plan",
                "execute_plan",
                "review_results",
                "finalize"
            ]
            
            self.add_task("understand_goal", f"Analyze and understand: {goal}")
            self.add_task("research_approaches", "Research different approaches", ["understand_goal"])
            self.add_task("create_plan", "Create detailed execution plan", ["research_approaches"])
            self.add_task("execute_plan", "Execute the planned approach", ["create_plan"])
            self.add_task("review_results", "Review and validate results", ["execute_plan"])
            self.add_task("finalize", "Finalize and document outcomes", ["review_results"])
        
        return task_names
    
    def can_execute_task(self, task_name: str) -> bool:
        """Check if a task can be executed (all dependencies completed)"""
        if task_name not in self.tasks:
            return False
        
        task = self.tasks[task_name]
        
        # Check if task is already completed or in progress
        if task.status in [TaskStatus.COMPLETED, TaskStatus.IN_PROGRESS]:
            return False
        
        # Check if all dependencies are completed
        for dep in task.dependencies:
            if dep not in self.tasks or self.tasks[dep].status != TaskStatus.COMPLETED:
                return False
        
        return True
    
    def execute_task(self, task_name: str) -> bool:
        """Execute a single task"""
        if not self.can_execute_task(task_name):
            print(f"❌ Cannot execute task '{task_name}' - dependencies not met")
            return False
        
        task = self.tasks[task_name]
        task.start()
        
        print(f"🔄 Executing task: {task_name}")
        print(f"   Description: {task.description}")
        
        try:
            # Simulate task execution based on task name
            result = self._execute_task_logic(task)
            task.complete(result)
            
            # Log execution
            self.execution_history.append({
                "task_name": task_name,
                "timestamp": datetime.now().isoformat(),
                "status": "completed",
                "result": result
            })
            
            print(f"✅ Completed task: {task_name}")
            if result:
                print(f"   Result: {result}")
            
            return True
            
        except Exception as e:
            error_msg = str(e)
            task.fail(error_msg)
            
            # Log failure
            self.execution_history.append({
                "task_name": task_name,
                "timestamp": datetime.now().isoformat(),
                "status": "failed",
                "error": error_msg
            })
            
            print(f"❌ Failed task: {task_name}")
            print(f"   Error: {error_msg}")
            
            return False
    
    def _execute_task_logic(self, task: Task) -> Any:
        """Execute the actual logic for a task"""
        # This is where you would implement the actual task execution logic
        # For this demo, we'll simulate different types of tasks
        
        task_name_lower = task.name.lower()
        
        if "requirement" in task_name_lower:
            return self._skill_gather_requirements()
        elif "data" in task_name_lower and ("collect" in task_name_lower or "gather" in task_name_lower):
            return self._skill_collect_data()
        elif "clean" in task_name_lower:
            return self._skill_clean_data()
        elif "analyze" in task_name_lower:
            return self.skills["analyze_data"]()
        elif "report" in task_name_lower:
            return self._skill_create_report()
        elif "design" in task_name_lower:
            return self._skill_design_system()
        elif "implement" in task_name_lower:
            return self._skill_implement_feature()
        elif "test" in task_name_lower:
            return self._skill_run_tests()
        else:
            return self._skill_generic_task(task.description)
    
    def execute_plan(self, task_names: List[str]) -> Dict[str, Any]:
        """Execute all tasks in the plan"""
        print(f"🚀 Starting execution of {len(task_names)} tasks")
        print("=" * 50)
        
        completed_tasks = []
        failed_tasks = []
        
        # Continue until all tasks are processed
        remaining_tasks = task_names.copy()
        max_iterations = len(task_names) * 2  # Prevent infinite loops
        iteration = 0
        
        while remaining_tasks and iteration < max_iterations:
            iteration += 1
            progress_made = False
            
            for task_name in remaining_tasks.copy():
                if self.can_execute_task(task_name):
                    success = self.execute_task(task_name)
                    remaining_tasks.remove(task_name)
                    progress_made = True
                    
                    if success:
                        completed_tasks.append(task_name)
                    else:
                        failed_tasks.append(task_name)
                        # Remove dependent tasks from remaining tasks
                        remaining_tasks = [t for t in remaining_tasks 
                                         if task_name not in self.tasks[t].dependencies]
            
            if not progress_made:
                print("⚠️  No progress made - checking for circular dependencies")
                break
        
        # Summary
        print("\n" + "=" * 50)
        print("📊 Execution Summary:")
        print(f"✅ Completed: {len(completed_tasks)}")
        print(f"❌ Failed: {len(failed_tasks)}")
        print(f"⏸️  Remaining: {len(remaining_tasks)}")
        
        return {
            "completed": completed_tasks,
            "failed": failed_tasks,
            "remaining": remaining_tasks,
            "total_time": iteration
        }
    
    # Skill implementations (simplified for demo)
    def _skill_gather_requirements(self):
        return "Requirements gathered: Performance, scalability, user experience"
    
    def _skill_collect_data(self):
        return "Data collected from 3 sources: database, API, files"
    
    def _skill_clean_data(self):
        return "Data cleaned: removed duplicates, handled missing values"
    
    def _skill_analyze_data(self):
        return "Analysis complete: found 5 key patterns and trends"
    
    def _skill_create_report(self):
        return "Report generated: 15 pages with charts and recommendations"
    
    def _skill_design_system(self):
        return "System architecture designed: microservices with REST APIs"
    
    def _skill_implement_feature(self):
        return "Feature implemented: authentication and user management"
    
    def _skill_run_tests(self):
        return "Tests completed: 95% coverage, all tests passing"
    
    def _skill_generic_task(self, description):
        return f"Task completed: {description}"
    
    def _skill_calculate(self, expression: str):
        return f"Calculation result: {expression}"
    
    def _skill_write_file(self, filename: str, content: str):
        return f"File written: {filename}"
    
    def _skill_read_file(self, filename: str):
        return f"File read: {filename}"
    
    def _skill_send_notification(self, message: str):
        return f"Notification sent: {message}"
    
    def _skill_web_search(self, query: str):
        return f"Search completed for: {query}"
    
    def _skill_schedule_task(self, task: str, when: str):
        return f"Task scheduled: {task} at {when}"
    
    def get_status_report(self) -> Dict[str, Any]:
        """Get current status of all tasks"""
        status_counts = {}
        for status in TaskStatus:
            status_counts[status.value] = sum(1 for task in self.tasks.values() 
                                            if task.status == status)
        
        return {
            "agent_name": self.name,
            "total_tasks": len(self.tasks),
            "status_breakdown": status_counts,
            "execution_history_length": len(self.execution_history),
            "tasks": {name: task.to_dict() for name, task in self.tasks.items()}
        }

def demo_task_agent():
    """Demonstrate the task-oriented agent"""
    print("🎯 Task-Oriented AI Agent Demo")
    print("This demonstrates:")
    print("- Goal decomposition into tasks")
    print("- Dependency management")
    print("- Sequential task execution")
    print("- Progress monitoring")
    print()
    
    # Create agent
    agent = TaskAgent("ProjectManager")
    
    # Demo 1: Data analysis project
    print("🔍 Demo 1: Data Analysis Project")
    print("-" * 40)
    
    goal = "Analyze sales data and create comprehensive report"
    task_names = agent.create_plan(goal)
    result = agent.execute_plan(task_names)
    
    print(f"\nProject Result: {result}")
    
    # Demo 2: App development project
    print("\n\n💻 Demo 2: App Development Project")
    print("-" * 40)
    
    # Reset agent for new project
    agent = TaskAgent("DevManager")
    goal = "Build a mobile app for task management"
    task_names = agent.create_plan(goal)
    result = agent.execute_plan(task_names)
    
    # Final status report
    print("\n" + "=" * 60)
    print("📋 Final Status Report:")
    status = agent.get_status_report()
    print(json.dumps(status, indent=2))

if __name__ == "__main__":
    demo_task_agent()
