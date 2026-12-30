import langchain_groq
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core import messages
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch
load_dotenv()
# tavily = TavilyClient()
tavily = TavilySearch()


# @tool
# def search_web(query: str) -> str:
#     """tool that searches over internet.
#
#     Args:
#         query: query to search for
#     Returns:
#           the search result
#     """
#     print("searching for query : {query}")
#
#     # return "tokyo weather is sunny"
#     return tavily.search(query=query)


def print_hi(name):
    print(f"Hi, {name}")  # Press Ctrl+F8 to toggle the breakpoint.


# llm= ChatOllama(temperature=0, model="gemma3:270m")
llm = ChatOpenAI(model="gpt-6.2-sol")
#llm = ChatGroq(model="openai/gpt-oss-20b", max_tokens=512)
tools = [tavily]
agent = create_agent(model=llm, tools=tools)
result = agent.invoke(
    {"messages": HumanMessage(content="what is the weather in tokyo?")}
)
print(result)
# Press the green button in the gutter to run the script.
if __name__ == "__main__":
    print_hi("PyCharm")
