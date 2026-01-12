from pprint import pprint
from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing_extensions import TypedDict
from langchain_core.messages import AnyMessage
from langgraph.graph import MessagesState
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
import os

load_dotenv()

class MessagesState(MessagesState):
    # Add any keys needed beyond messages, which is pre-built 
    pass


def multiply(a: int, b: int) -> int:
    """Multiply a and b.

    Args:
        a: first int
        b: second int
    """
    return a * b

# Node
def tool_calling_llm(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}



def main():
    # messages = [AIMessage(content=f"So you said you were researching ocean mammals?", name="Model")]
    # messages.append(HumanMessage(content=f"Yes, that's right.",name="Lance"))
    # messages.append(AIMessage(content=f"Great, what would you like to learn about.", name="Model"))
    # messages.append(HumanMessage(content=f"I want to learn about the best place to see Orcas in the US.", name="Lance"))

    # for m in messages:
    #     m.pretty_print()

    llm = ChatOpenAI(model="gpt-4o", api_key=os.environ["OPENAI_API_KEY"])
    # result = llm.invoke(messages)
    # print(type(result), result)

    print()

    # =========== TOOLS =================
    llm_with_tools = llm.bind_tools([multiply])
    tool_call = llm_with_tools.invoke([HumanMessage(content=f"Compute 10 x 15 and 25t imes 10 and add them", name="Lance")])
    print(tool_call.tool_calls)

    # Initial state
    initial_messages = [AIMessage(content="Hello! How can I assist you?", name="Model"),
                        HumanMessage(content="I'm looking for information on marine biology.", name="Lance")
                    ]

    # New message to add
    new_message = AIMessage(content="Sure, I can help with that. What specifically are you interested in?", name="Model")

    # Test
    add_messages(initial_messages , new_message)
    # Node

    builder = StateGraph(MessagesState)


    builder = StateGraph(MessagesState)
    builder.add_node("tool_calling_llm", tool_calling_llm)
    builder.add_edge(START, "tool_calling_llm")
    builder.add_edge("tool_calling_llm", END)
    graph = builder.compile()


    messages = graph.invoke({"messages": HumanMessage(content="Hello!")})
    for m in messages['messages']:
        m.pretty_print()


    


# -------------------------------------------------------------------
# ENTRY POINT
# -------------------------------------------------------------------
if __name__ == "__main__":
    main()
