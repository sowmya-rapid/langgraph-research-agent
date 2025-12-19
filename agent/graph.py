from langgraph.graph import StateGraph, END
from agent.nodes import research_node, analysis_node, synthesis_node

def build_graph():
    workflow = StateGraph(dict)

    workflow.add_node("research", research_node)
    workflow.add_node("analyze", analysis_node)
    workflow.add_node("synthesis", synthesis_node)

    workflow.set_entry_point("research")
    workflow.add_edge("research", "analyze")
    workflow.add_edge("analyze", "synthesis")
    workflow.add_edge("synthesis", END)

    return workflow.compile()