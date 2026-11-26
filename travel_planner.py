
import os
from crewai import Agent, Task, Crew

# Read API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY is missing. "
        "Please configure your API key in the terminal."
    )

# Read model name from environment variable
model_name = os.getenv("MODEL", "openai/gpt-4o-mini")

# Ask the user for a destination city
city = input("Which city would you like to explore? ")

# Create the Travel Planner Agent
planner = Agent(
    role="Travel Planner",
    goal=f"Recommend exactly three interesting places to visit in {city}.",
    backstory=(
        "You are an experienced travel planner who helps travelers "
        "discover interesting destinations. You provide practical, "
        "clear, and engaging recommendations suitable for tourists "
        "visiting a city for the first time."
    ),
    llm=model_name,
    verbose=True
)

# Create the Task
task = Task(
    description=(
        "Recommend exactly 3 places to visit in {city}. "
        "For each place, provide its name and a short description "
        "explaining why it is worth visiting. "
        "Keep the recommendations concise and useful. "
        "Do not provide more or fewer than 3 places."
    ),
    expected_output=(
        "A numbered list containing exactly 3 places. "
        "Each item must include the place name and one short "
        "description of what makes it interesting."
    ),
    agent=planner
)

# Create the Crew
crew = Crew(
    agents=[planner],
    tasks=[task],
    verbose=True
)

# Execute the task
result = crew.kickoff(inputs={"city": city})

# Display the final result
print("\n" + "=" * 50)
print(f"TRAVEL RECOMMENDATIONS FOR {city.upper()}")
print("=" * 50)

print(result)
