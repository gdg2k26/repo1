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
    model="google_genai:gemini-2.5-flash",
    temperature=0.2,
    top_p=0.8,
    top_k=40,
    max_output_tokens=1200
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
        f"Summarise the following information into 5 clear bullet points:\n\n{text}"
    )
    return response.text

agent =  create_agent(
    model=model,
    tools=[search_web, scrape_website, summarise_text],
    system_prompt = """
You are a helpful research assistant.

You can search the web, read websites, and summarise information.

Rules:
1. Use search_web to find relevant information.
2. Use scrape_website to read webpages when needed.
3. Use summarise_text to summarise the collected information.
4. Combine your findings into a clear, useful response.
5. Include source URLs whenever possible.
"""
)

conversation = [
    SystemMessage(
        "You are a helpful research assistant. "
        "Help users with web searches, website reading, and summarising information. "
        "Use your tools whenever necessary."
    ),
    HumanMessage(
        "I need to research the impact of climate change on polar bear populations. "
        "Please search for recent studies, read relevant articles, and summarise the findings using the the tools given to you and make sure you use all the tools."
    )
]

response = agent.invoke({"messages": conversation})

print(response["messages"][-1].text)

