# Multi-Agent Research System

Enter a topic and get a structured research report, plus a critique of that report. Built with LangChain, Groq, Tavily and Streamlit.

## How it works

```text
Topic -> Search Agent -> Reader Agent -> Writer Chain -> Critic Chain
```

| Step | What it does |
|---|---|
| Search Agent | Searches the web with Tavily (up to 5 results per search) |
| Reader Agent | Picks a relevant URL and scrapes it (first 3,000 characters) |
| Writer Chain | Drafts a report with an introduction, key findings, conclusion and sources |
| Critic Chain | Scores the report out of 10 and lists strengths and improvements |

## Features

- Web interface showing the four pipeline stages
- Raw search and reader outputs in expandable panels
- Report download as Markdown
- Command-line mode

## Tech stack

- **Agents and chains:** LangChain
- **LLM:** `openai/gpt-oss-120b` on Groq
- **Search:** Tavily
- **Scraping:** Requests, Beautiful Soup
- **UI:** Streamlit

## Setup

You need Python 3.10 or newer, a [Groq API key](https://console.groq.com/keys) and a [Tavily API key](https://app.tavily.com).

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
python -m venv .venv
```

Activate the environment:

```bash
# Windows (PowerShell)
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

## Usage

Web app (opens at `http://localhost:8501`):

```bash
python -m streamlit run app.py
```

Command line:

```bash
python pipeline.py
```

## Project structure

```text
├── app.py            # Streamlit interface
├── agents.py         # LLM, agents, writer and critic chains
├── tools.py          # Web search and scraping tools
├── pipeline.py       # Command-line pipeline
└── requirements.txt
```

## Troubleshooting

**`DLL load failed while importing meteorjson` (Windows).** Application Control is blocking the library. `requirements.txt` pins `langgraph-sdk`, `langsmith` and `orjson` to earlier versions to avoid it.

**`model_not_found` from Groq.** The model may have been retired. Choose a current tool-capable model and update the name in `agents.py`.

**`tool_use_failed` from Groq.** The model sent invalid tool arguments. Run it again. If it keeps happening, try another model.

## Limitations

- Reports can contain mistakes. Check important claims against the sources.
- The reader is given only the first 800 characters of the search summary and is asked to scrape one page.
- The pinned `orjson` version has known unpatched vulnerabilities. Use this project locally, and remove the pins once your system can run the patched packages.
- Scraped web pages are untrusted input, and the scraper does not restrict which URLs it opens.
