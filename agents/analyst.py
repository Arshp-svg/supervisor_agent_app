from typing import Dict
from langchain_core.messages import AIMessage, HumanMessage

from core.state import SupervisorState
from core.llm_config import llm


def analyst_agent(state: SupervisorState) -> Dict:
    """Analyst uses Groq to analyze the research"""
    
    research_data = state.get("research_data", "")
    task = state.get("current_task", "")
    
    
    analysis_prompt = f"""As a data analyst, analyze this research data and provide insights:

Research Data:
{research_data}

Provide:
1. Key insights and patterns
2. Strategic implications
3. Risks and opportunities
4. Recommendations

Focus on actionable insights related to: {task}"""
    
    print(f"Analyst: Starting analysis...")
    
    # Get analysis from LLM
    analysis_response = llm.invoke([HumanMessage(content=analysis_prompt)])
    analysis = analysis_response.content
    
    # Create agent message
    agent_message = f"Analyst: I've completed the analysis.\n\nTop insights:\n{analysis[:400]}..."
    
    print(f"Analyst: Analysis completed!")
    
    return {
        "messages": [AIMessage(content=agent_message)],
        "analysis_data": analysis,
        "next_agent": "supervisor"
    }