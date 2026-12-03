from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from tools1 import packing_advisor, get_weather, vacation_planner

load_dotenv()

model= init_chat_model(
    model="google_genai:gemini-2.5-flash",
    temperature=0.2,
    top_p=0.8,
    top_k=40,
    max_output_tokens=1200
)

agent =  create_agent(
    model=model,
    tools=[get_weather, packing_advisor, vacation_planner],
    system_prompt="""You are a helpful travel assistant.

You can help users with weather information,
packing recommendations, and vacation planning.

Rules:

1. Use get_weather when the user asks for current weather.
2. Use packing_advisor when the user asks what to pack.
3. If the user asks for packing recommendations based on current weather,
   first call get_weather and then pass the weather information
   returned by that tool to packing_advisor.
4. Use vacation_planner when the user requests a travel itinerary.
5. You can use multiple tools when a task requires them.
6. Explain the results in a friendly and readable manner."""
)

conversation = [
    SystemMessage(
        "You are a helpful research assistant. "
        "Help users with web searches, website reading, and summarising information. "
        "Use your tools whenever necessary."
    ),
    HumanMessage(
        "I'm planning a 3-day trip to Paris in winter. "
        "Check the weather, suggest what I should pack, and create "
        "a day-by-day itinerary with a moderate budget. "
        "I love art and history."
    )
]

response = agent.invoke({"messages": conversation})

print(response["messages"][-1].text)

