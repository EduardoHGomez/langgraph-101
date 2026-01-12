import os, getpass
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode # We pass a list of the tools given that node
from langgraph.prebuilt import tools_condition
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

def _set_env(var: str):
    if not os.environ.get(var):
        os.environ[var] = getpass.getpass(f"{var}: ")

# Nodes
def multiply(a: float, b: float) -> float:
    """Multiply a and b.

    Args:
        a: first int
        b: second int
    """
    return a * b


def substraction(a: float, b: float) -> float:
    """
    Args:
        a: first number
        b: second number

    """

    return a - b




def main():
    # Node
    def tool_calling_llm(state: MessagesState):
        return {"messages": [llm_with_tools.invoke(state["messages"])]} # MessgesState already has the reduces

    # _set_env("OPENAI_API_KEY")
    llm = ChatOpenAI(model="gpt-4o")
    llm_with_tools = llm.bind_tools([multiply, substraction]) # If the substraction is not passed, then no function is called for substraction


    # Build graph
    builder = StateGraph(MessagesState)
    builder.add_node("tool_calling_llm", tool_calling_llm) # Just adding the node. Called tool_calling_llm but tool_calling is the node
    # builder.add_node("tools", ToolNode([multiply, substraction]))
    builder.add_node("tools", ToolNode([multiply, substraction]))
    builder.add_conditional_edges(
        "tool_calling_llm",
        # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
        # If the latest message (result) from assistant is a not a tool call -> tools_condition routes to END
        tools_condition,
    )
    builder.add_edge(START, "tool_calling_llm")
    builder.add_edge("tools", END)
    graph = builder.compile()


    messages = [HumanMessage(content="Hello, what is 12 multiplied by 1.12? and 2 times 2 and 5 minus 2")]
    messages = graph.invoke({"messages": messages})
    for m in messages['messages']:
        m.pretty_print()


# -------------------------------------------------------------------
# ENTRY POINT
# -------------------------------------------------------------------
if __name__ == "__main__":
    main()