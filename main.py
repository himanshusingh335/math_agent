from math_agent.agent import agent
from langchain_core.messages import HumanMessage


def run_agent():
    """Run the math agent in an interactive loop with streaming."""
    state = {"messages": []}

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            break

        if not user_input:
            continue

        # Pass current state + new message, LangGraph handles merging
        input_state = {
            "messages": state["messages"] + [HumanMessage(content=user_input)]
        }

        for event in agent.stream(input_state, stream_mode="values"):
            if "messages" in event:
                last_message = event["messages"][-1]
                last_message.pretty_print()


if __name__ == "__main__":
    run_agent()
