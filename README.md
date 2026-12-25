# ResearchMind

ResearchMind is a tutorial-based multi-agent AI research assistant that searches the web, extracts relevant information, generates structured research reports, and evaluates the reports through a critic chain.

## Features

- **Search Agent:** Retrieves relevant web information using Tavily.
- **Reader Agent:** Scrapes selected web pages and extracts readable content.
- **Writer Chain:** Generates structured research reports using an LLM.
- **Critic Chain:** Reviews generated reports and provides a score, strengths, and areas for improvement.
- **Streamlit Interface:** Provides an interactive interface for running the research workflow.
- **CLI Support:** Also supports running the research pipeline from the terminal.

## Tech Stack

- Python 3.12
- LangChain
- Groq API
- GPT-OSS 20B
- Tavily Search API
- BeautifulSoup
- Requests
- Streamlit

## Project Structure

```text
ResearchMind/
├── agents.py
├── app.py
├── pipeline.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/ArnavSingh2305/ResearchMind.git
cd ResearchMind
```

### 2. Install Python 3.12 and create an environment

Using uv:

```bash
uv python install 3.12
uv venv --python 3.12 .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- Groq: https://console.groq.com/
- Tavily: https://app.tavily.com/

Never commit your `.env` file or expose API keys publicly.

### 5. Run the application

Launch the Streamlit interface:

```bash
streamlit run app.py
```

Alternatively, run the command-line pipeline:

```bash
python pipeline.py
```

## Workflow

1. The Search Agent searches for relevant information.
2. The Reader Agent selects and scrapes a relevant source.
3. The Writer Chain generates a structured research report.
4. The Critic Chain evaluates the generated report and provides feedback.
