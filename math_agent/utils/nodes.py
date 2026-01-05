from math_agent.utils.tools import tools
from math_agent.utils.state import MathAgentState
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage
from langgraph.prebuilt import ToolNode

model = init_chat_model("gpt-4o", temperature=0)

math_agent_tool_node = ToolNode(tools)

def llm_node(state: MathAgentState):

    SYSTEM_PROMPT = SystemMessage("""You are a helpful math assistant. You can use the available tools to help answer user queries.""")

    model_with_tools = model.bind_tools(tools)
    response = model_with_tools.invoke([SYSTEM_PROMPT] + state["messages"])
    return {"messages": [response]}