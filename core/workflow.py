from langgraph.graph import StateGraph, END
from core.state import SupervisorState
from core.router import router
from agents import supervisor_agent, researcher_agent, analyst_agent, writer_agent


def create_workflow():
    workflow = StateGraph(SupervisorState)
    
    workflow.add_node("supervisor", supervisor_agent)
    workflow.add_node("researcher", researcher_agent)
    workflow.add_node("analyst", analyst_agent)
    workflow.add_node("writer", writer_agent)
    
    workflow.set_entry_point("supervisor")
    
    for node in ["supervisor", "researcher", "analyst", "writer"]:
        workflow.add_conditional_edges(
            node,
            router,
            {
                "supervisor": "supervisor",
                "researcher": "researcher",
                "analyst": "analyst",
                "writer": "writer",
                "__end__": END
            }
        )
    
    return workflow.compile()


graph = create_workflow()