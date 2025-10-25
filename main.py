import sys
import os
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from langchain_core.messages import HumanMessage
from core import graph


def run_multi_agent_system(task: str, verbose: bool = True):
    """
    Run the multi-agent system with a given task
    
    Args:
        task (str): The task to be processed by the agents
        verbose (bool): Whether to print detailed output
        
    Returns:
        dict: The final state after processing
    """
    
    if verbose:
        print(f"🚀 Starting Multi-Agent System with task: '{task}'")
        print("=" * 60)
    
    try:
        # Invoke the graph with the task
        response = graph.invoke({
            "messages": [HumanMessage(content=task)]
        })
        
        if verbose:
            print("\n" + "=" * 60)
            print("🎯 TASK COMPLETED!")
            print("=" * 60)
            
            # Print final report if available
            if response.get("final_report"):
                print(response["final_report"])
            else:
                print("No final report generated.")
                
        return response
        
    except Exception as e:
        print(f"❌ Error occurred: {e}")
        return None


def main():
    """Main function for command line usage"""
    
    print("🤖 Multi-Agent Supervisor System")
    print("=" * 40)
    
    # Example tasks
    example_tasks = [
        "What are the benefits and risks of AI in healthcare?",
        "Analyze the current state of renewable energy adoption",
        "Research the impact of remote work on productivity",
        "Investigate the latest trends in cybersecurity"
    ]
    
    print("\nExample tasks:")
    for i, task in enumerate(example_tasks, 1):
        print(f"{i}. {task}")
    
    print("\nEnter your task (or 'quit' to exit):")
    
    while True:
        user_input = input("\n> ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
            
        if user_input:
            result = run_multi_agent_system(user_input)
            if result:
                print(f"\n📋 Task Status: {'✅ Completed' if result.get('task_completed') else '❌ Incomplete'}")
        else:
            print("Please enter a valid task.")


if __name__ == "__main__":
    main()