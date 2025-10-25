from typing import TypedDict, Annotated, List, Literal, Dict, Any
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from langgraph.graph import MessagesState


class SupervisorState(MessagesState):
    """State for the Supervisor Agent."""
    next_agent: str = ""
    research_data: str = ""
    analysis_data: str = ""
    final_report: str = ""
    task_completed: bool = False
    current_task: str = ""