from pprint import pprint
from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI



def main():
    messages = [AIMessage(content=f"So you said you were researching ocean mammals?", name="Model")]
    messages.append(HumanMessage(content=f"Yes, that's right.",name="Lance"))
    messages.append(AIMessage(content=f"Great, what would you like to learn about.", name="Model"))
    messages.append(HumanMessage(content=f"I want to learn about the best place to see Orcas in the US.", name="Lance"))

    for m in messages:
        m.pretty_print()

    llm = ChatOpenAI(model="gpt-4o")
    result = llm.invoke(messages)
    type(result)

# -------------------------------------------------------------------
# ENTRY POINT
# -------------------------------------------------------------------
if __name__ == "__main__":
    main()
