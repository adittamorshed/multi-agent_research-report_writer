# Multi-Agent Research & Report Writer

An automated, multi-agent AI framework built with- CrewAI, Google Gemini 2.5 Flash, and Streamlit. 
This application uses a team of specialized 4 AI agents working sequentially to perfom live web research, analyze key trends, draft technical reports, and produce a downloadable PDF executive document.


## 1. Key Features

 a. **Sequential Multi-Agent Pipeline**: Coordinates 4 specialized AI agents (Researcher, Data Analyst, Writer, Chief Editor) to handle complex report workflows end-to-end.

 b. **Live Web Research:** Integrated with DuckDuckGo for real-time web search and live factual reference gathering.

 c. **Rate-Limit Safe Orchestration:** Built-in execution controls (`max_rpm=10`) optimized for Gemini API stability.

 d. **Interactive Web Interface:** Streamlit UI featuring real-time task progress tracking via expanded status blocks.

 e. **Export to PDF:** Built-in `FPDF` engine cleans Markdown formatting and converts the final document into a ready-to-download PDF.


## 2.  Architecture & Pipeline Overview

[ User Input (Streamlit) ]
│
▼
[ Researcher ] ──► (Uses DuckDuckGo to fetch live web sources)
│
▼
[ Data Analyst ] ──► (Filters noise, extracts 3-5 core trends)
│
▼
[ Writer ] ──► (Drafts comprehensive report in Markdown)
│
▼
[ Editor ] ──► (Polishes grammar, formatting, & citations)
│
▼
[ Output: Streamlit Render & PDF Export (FPDF) ]


## 3. Tech Stack

 a. **Framework:** CrewAI (https://www.crewai.com/)
 b. **LLM Engine:** Google Gemini 2.5 Flash (https://ai.google.dev/)
 c. **Frontend UI:** Streamlit (https://streamlit.io/)
 d. **Search Engine:** duckduckgo-search / ddgs
 e. **PDF Generation:** fpdf2
 f. **Environment Management:** python-dotenv


## 4 Project Structure

 a. text

agent_report_writer/
├── agents.py          # Backend: Definitions for 4 agents & DuckDuckGo tool
├── tasks.py           # Backend: Definitions for 4 sequential tasks
├── app.py             # Frontend: Streamlit UI & FPDF exporter logic
├── requirements.txt   # Project dependencies
├── .env.example       # Environment variables template
└── README.md          # Project documentation


## 5. Setup & Installation

 a. **Prerequisites:**
    1. Python 3.10 or higher installed.
    2. A Google Gemini API Key (from Google AI Studio).

 b. **Create a Virtual Environment**:
    1. Windows-
       python -m venv venv
       venv\Scripts\activate

    2. macOS/Linux-
       python3 -m venv venv
       source venv/bin/activate

 c. **Install Dependencies**: pip install -r requirements.txt

 d. **Configure Environment Variables**: Open .env and set your key-
                                         GEMINI_API_KEY=your_actual_api_key_here

 e. **Running the Application**: Run the Streamlit web application with this command :
                                  python -m streamlit run app.py

     1. Open your browser at http://localhost:8501.
     2. Enter a research topic (e.g., "Generative AI in Healthcare Diagnostics and Patient Care").
     3. Click Generate Executive Report.
     4. View the live execution in the status box, read the final Markdown report, and click  Download Report as PDF to export.

 