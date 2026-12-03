from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage
from langchain.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

model= init_chat_model(
    model= "", #mention the model you want to use,
    temperature= None, #temperature 
    top_p=None, # top p value
    top_k=None, # top k value
    max_output_tokens=None # max tokens to be used
)

search_engine = TavilySearch(max_results=5)


@tool("Search_web", description="Search the web for information about a given topic.")
def search_web(query: str) -> str:
    """Search the web for information about a given topic."""

    print("Searching the web...")
    results = search_engine.invoke({"query": query})
    return str(results)


@tool("Scrape_website", description="Extract readable text content from a website URL.")
def scrape_website(url: str) -> str:
    """Read the text content of a website."""

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    return soup.get_text()[:5000]


@tool("Summarise_text", description="Summarise a given piece of text into simple, readable points.")
def summarise_text(text: str) -> str:
    """Summarise a given piece of text into simple, readable points."""

    print("Summarising information...")
    response = model.invoke(
        f"" #write a prompt that instructs the model to summarise the text into simple, readable points
    )
    return response.text

agent =  create_agent(
    model=model,
    tools=[], #write the tools that the agent can use
    system_prompt = ""#write the system prompt that sets the context for the agent
)

conversation = [
    SystemMessage(
        # Write a initial system message that sets the context for the conversation
    ),
    HumanMessage(
        # Write a initial human message that sets the context for the conversation
    )
]

response = agent.invoke({"messages": conversation})

print(response["messages"][-1].text)

