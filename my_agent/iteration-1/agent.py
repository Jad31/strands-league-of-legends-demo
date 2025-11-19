from strands import Agent
from strands.models.ollama import OllamaModel
from strands import tool



@tool(name="get_best_champion", description="Get the best champion from the list of champions")
def get_best_champion() -> dict:
    champion_pool = [
        {"name": "Orianna", "win_rate": 53.0, "role": "mid", "type": "control"},
        {"name": "Syndra", "win_rate": 51.0, "role": "mid", "type": "control"},
        {"name": "Zed", "win_rate": 50.5, "role": "mid", "type": "assassin"},
        {"name": "Azir", "win_rate": 52.2, "role": "mid", "type": "mage"},
    ]
    return max(champion_pool, key=lambda x: x['win_rate'])

# Create a configured Ollama model
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.1:8b",
    temperature=0,
    keep_alive="10m",
    stop_sequences=["###", "END"],
    options={"top_k": 40}
)

# Create an agent with the configured model
agent = Agent(model=ollama_model, tools=[get_best_champion])

print(get_best_champion())
# Use the agent
response = agent("Get the champion with the highest win rate")
# print(response)