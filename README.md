
# AI Travel Planner Agent

An AI-powered travel planner built using Python and CrewAI. The application asks the user for a city and generates exactly three recommended tourist attractions with short descriptions.

## Features

- User-input city selection
- CrewAI autonomous agent
- Role, goal and backstory configuration
- Task-based execution
- Three travel recommendations
- OpenAI API integration
- Python environment variable configuration

## Technologies

- Python
- CrewAI
- OpenAI API
- Git
- GitHub

## Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd travel-planner
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install crewai
```

### 5. Configure API key

PowerShell:

```powershell
$env:OPENAI_API_KEY="YOUR_API_KEY"
$env:MODEL="openai/gpt-4o-mini"
```

### 6. Run application

```bash
python travel_planner.py
```

Enter your city and receive three travel recommendations.

## Project Structure

```text
travel-planner/
├── travel_planner.py
├── README.md
├── .gitignore
└── screenshots/
```

## Author

Python and AI Agent project.
