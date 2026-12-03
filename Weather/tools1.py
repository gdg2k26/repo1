from langchain.tools import tool
import requests

@tool("Get_weather",description="The tool used to get the current weather condition in a given place")
def get_weather(city: str):
    print("Get weather called \n")
    response = requests.get(f"http://wttr.in/{city}?format=j1")
    return response.json()


@tool("Packing_advisor", description="Suggests what a person should pack based on the weather and the number of days they are travelling.")
def packing_advisor(weather: str, trip_duration: int) -> str:
    print("Packing advisor called \n")

    # Check that the trip duration is valid
    if trip_duration < 1:
        return "Please provide a trip duration of at least 1 day."

    # Basic packing essentials
    packing_list = [
        f"{trip_duration} outfits",
        f"{trip_duration} pairs of socks and underwear",
        "Toiletries",
        "Phone charger"
    ]

    # Check the weather and add suitable items
    weather = weather.lower()

    if "rain" in weather:
        packing_list.append("Umbrella or raincoat")

    if "cold" in weather or "snow" in weather:
        packing_list.append("Warm clothes")

    if "sun" in weather or "hot" in weather:
        packing_list.append("Sunscreen and a hat")

    # Convert the packing list into a readable checklist
    return "\n".join(f"- {item}" for item in packing_list)


@tool("vacation_planner", description="Create a simple day-by-day vacation itinerary based on the destination, trip length, budget, and interests.")
def vacation_planner(destination: str, days: int, budget: str, interests: str) -> str:
    print("Vacation planner called \n")
    if days < 1:
        return "Trip length must be at least one day."

    itinerary = [
        f"Vacation plan for {destination} ({days} days)",
        f"Budget: {budget}",
        f"Interests: {interests}",
    ]
    for day in range(1, days + 1):
        day_plan = f"Day {day}: Morning—explore {destination}; afternoon—enjoy an activity related to {interests}; evening—relax and choose a local dinner spot."
        itinerary.append(day_plan)

    return "\n".join(itinerary)

