"""
LangGraph Orchestration
"""
from langgraph.graph import StateGraph
from agents import summary_agent, risk_agent, trend_agent, investment_agent, qa_agent

def router(state):
    q = state["query"].lower()
    if "summary" in q:
        return "summary"
    if "risk" in q:
        return "risk"
    if "trend" in q:
        return "trend"
    if "invest" in q:
        return "invest"
    return "qa"

graph = StateGraph(dict)

graph.add_node("summary", lambda s: {"output": summary_agent()})
graph.add_node("risk", lambda s: {"output": risk_agent()})
graph.add_node("trend", lambda s: {"output": trend_agent()})
graph.add_node("invest", lambda s: {"output": investment_agent()})
graph.add_node("qa", lambda s: {"output": qa_agent(s["query"])})

graph.set_conditional_entry_point(router, {
    "summary":"summary",
    "risk":"risk",
    "trend":"trend",
    "invest":"invest",
    "qa":"qa"
})

app = graph.compile()