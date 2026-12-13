from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
)
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

# Model setup
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

#1st agent 
def build_search_agent():
    return create_agent(
        model = llm,
        tools= [web_search],
        system_prompt="To search, call tavily_search with one argument, query, "
                      "a plain-text search string. Never pass cursor or id. "
                      "Search at most 3 times, then stop and summarize the findings "
                      "with their URLs, even if they are incomplete.",
        middleware=[
            ToolCallLimitMiddleware(tool_name="tavily_search", run_limit=3,
                                    exit_behavior="continue"),
            ModelCallLimitMiddleware(run_limit=6, exit_behavior="end"),
        ],
    )

#2nd agent 

def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url],
        system_prompt="To read a page, call scrape_url with the full URL "
                      "as a string. Never pass cursor or id. "
                      "Try at most 2 URLs, then stop and report what you found.",
        middleware=[
            ToolCallLimitMiddleware(tool_name="scrape_url", run_limit=2,
                                    exit_behavior="continue"),
            ModelCallLimitMiddleware(run_limit=4, exit_behavior="end"),
        ],
    )


#writer chain 

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()


critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()