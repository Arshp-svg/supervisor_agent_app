from typing import Dict
from langchain_core.messages import AIMessage, HumanMessage

from core.state import SupervisorState
from core.llm_config import llm


def researcher_agent(state: SupervisorState) -> Dict:
    task = state.get("current_task", "research topic")
    
    research_prompt = f"""As a research specialist, provide comprehensive information about: {task}

    Include:
    1. Key facts and background
    2. Current trends or developments
    3. Important statistics or data points
    4. Notable examples or case studies
    
    Be concise but thorough."""
    
    print(f"Researcher: Starting research on '{task}'...")
    
    research_response = llm.invoke([HumanMessage(content=research_prompt)])
    research_data = research_response.content
    
    agent_message = f"Researcher: I've completed the research on '{task}'.\n\nKey findings:\n{research_data[:500]}..."
    
    print(f"Researcher: Research completed!")
    
    return {
        "messages": [AIMessage(content=agent_message)],
        "research_data": research_data,
        "next_agent": "supervisor"
    }