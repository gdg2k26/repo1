from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from tools1 import packing_advisor, get_weather, vacation_planner

load_dotenv()

model= init_chat_model(
    model="",
    temperature=None,
    top_p=None,
    top_k=None,
    max_output_tokens=None
)

agent =  create_agent(
    model=model,
    tools=[], #tools required
    system_prompt="""  """
)

conversation = [
    SystemMessage(
        
    ),
    HumanMessage(
        
    )
]

response = agent.invoke({"messages": conversation})

print(response["messages"][-1].text)

