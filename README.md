# Agent Workshop

Two Python agents: a weather/travel assistant and a web research assistant.

## Setup

Install Python 3.10 or newer, then open a terminal in this project folder and create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project folder and add your API keys:

```text
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

The research agent uses Tavily; the weather agent fetches current conditions from wttr.in.

## Run

From the project folder, run either agent:

```bash
python Weather/Agent1.py
python Research/Agent2.py
```