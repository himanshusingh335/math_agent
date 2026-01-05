from typing import Literal
from langgraph.graph import StateGraph, START, END
from math_agent.utils.nodes import llm_node, math_agent_tool_node
from math_agent.utils.state import MathAgentState

# Build workflow
agent_builder = StateGraph(MathAgentState)

# Add nodes
agent_builder.add_node("llm_node", llm_node)
agent_builder.add_node("tool_node", math_agent_tool_node)

#custom edge
def should_continue(state: MathAgentState) -> Literal["tool_node", END]:
    """Decide if we should continue the loop or stop based upon whether the LLM made a tool call"""

    messages = state["messages"]
    last_message = messages[-1]

    # If the LLM makes a tool call, then perform an action
    if last_message.tool_calls:
        return "tool_node"

    # Otherwise, we stop (reply to the user)
    return END

# Add edges to connect nodes
agent_builder.add_edge(START, "llm_node")
agent_builder.add_conditional_edges(
    "llm_node",
    should_continue,
    ["tool_node", END]
)
agent_builder.add_edge("tool_node", "llm_node")
# Compile the agent
agent = agent_builder.compile()

