<div align="center">🤖 Google ADK — Agentic AI Playground
Learn. Build. Experiment with Intelligent AI Agents.
<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Google_ADK-Agent_Framework-4285F4?style=for-the-badge&logo=google" />
  <img src="https://img.shields.io/badge/Gemini-LLM-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/MCP-Tool_Integration-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Agentic_AI-Hands--On-16A34A?style=for-the-badge" />
</p>A practical collection of projects exploring Google's Agent Development Kit (ADK), tool calling, MCP integrations, coding agents, structured outputs, and stateful agent workflows.

Explore Projects · Getting Started · Run Agents · Connect
</div>✨ About the Repository
This repository is my hands-on journey into Agentic AI development with Google's Agent Development Kit (ADK).

The goal is to understand how to move beyond a basic LLM chat interface and build agents that can use tools, retrieve information, execute code, interact with external services, and manage multi-turn conversations.

The projects are organized as independent experiments. Each folder focuses on a specific ADK capability, progressing from foundational agents to tool-enabled and MCP-connected workflows.
What you'll find here
- Gemini-powered conversational agents
- Built-in Google Search and third-party search tools
- Custom Python function tools
- Python code execution
- Multi-tool selection and orchestration
- Filesystem and GitHub integrations through MCP
- AI-assisted coding workflows with approval checks
- Schema-guided structured outputs with Pydantic
- Runner-based execution and session-management experiments
🗺️ Project Roadmap
#	Project	What it explores
01	Basic Gemini Agent — mayank_negi/	First ADK agent, Gemini configuration, instructions
02	Google Search Agent — search_file/	Built-in search and grounded responses
03	Tavily Search Agent — tavily_search_agent/	Tavily, LangChain and external search
04	World Clock Agent — world_clock_agent/	Custom Python tools, datetime and timezones
05	Code Execution Agent — code_execution_agent/	Python generation and ADK code execution
06	Combined Multi-Tool Agent — combined_tool_agent/	Selecting and coordinating multiple tools
07	GitHub Publisher MCP Agent — mcp_agent/	Filesystem and GitHub MCP servers
08	AI Coding Agent — coding_agent/	Filesystem, shell, GitHub and approval workflows
09	Structured Output Agent — structured_output/	Pydantic schemas and validated extraction
10	Runner Chatbot Demo — runner_chatbot_demo/	Programmatic agent execution
11	Session Runner Demo — session_runner_demo/	Sessions, runners and conversational state


🚀 Project Highlights
<details>
<summary><strong>01 · Basic Gemini Agent</strong></summary>Directory: mayank_negi/

A foundational conversational agent built with Google ADK and Gemini.
- Accepts natural-language questions.
- Uses model instructions to guide responses.
- Demonstrates agent configuration and basic LLM interaction.
Concepts: Agent initialization, model configuration, instructions, names and descriptions.
</details><details>
<summary><strong>02 · Google Search Agent</strong></summary>
Directory: search_file/

An agent that can use Google's built-in Search capability to retrieve information from the web.
- Accepts user queries.
- Uses search for questions that need external information.
- Incorporates retrieved information into its response.
Concepts: Built-in tools, tool calling, search-grounded responses.
</details><details>
<summary><strong>03 · Tavily Search Agent</strong></summary>
Directory: tavily_search_agent/

Explores connecting Tavily Search to an ADK agent through LangChain integration.
- Performs web searches with Tavily.
- Retrieves external search results.
- Makes a third-party tool available to the agent.
Concepts: LangchainTool, LangChain interoperability, external APIs.
</details><details>
<summary><strong>04 · World Clock Agent</strong></summary>
Directory: world_clock_agent/

Uses a custom Python function to retrieve timezone-aware date and time information.
- Works with IANA timezone identifiers.
- Returns local date, time and weekday.
- Handles invalid timezone names.
Concepts: Function tools, arguments and return values, datetime, zoneinfo, exception handling.
</details><details>
<summary><strong>05 · Code Execution Agent</strong></summary>
Directory: code_execution_agent/

Explores ADK's BuiltInCodeExecutor for tasks that benefit from Python execution.
- Interprets a calculation or programming request.
- Generates code when execution is useful.
- Uses execution results to formulate a response.
Concepts: Code generation, code execution, tool-assisted reasoning.
</details><details>
<summary><strong>06 · Combined Multi-Tool Agent</strong></summary>
Directory: combined_tool_agent/

Combines several capabilities in one agent so it can select an appropriate tool for a request.
Tool	Purpose
Google Search	Web information retrieval
Tavily Search	External web research
Custom time function	Timezone information
Built-in code executor	Python execution


Concepts: Tool selection, orchestration, custom and built-in tools.
</details><details>
<summary><strong>07 · GitHub Publisher MCP Agent</strong></summary>
Directory: mcp_agent/

Explores the Model Context Protocol (MCP) by connecting ADK to filesystem and GitHub tool servers.
- Filesystem MCP server for operations in a configured local directory.
- GitHub MCP endpoint for GitHub-related operations.
- Uses ADK's MCP integration to expose server tools to the agent.
Concepts: MCP client-server architecture, McpToolset, stdio, Streamable HTTP and authentication.
</details><details>
<summary><strong>08 · AI Coding Agent</strong></summary>
Directory: coding_agent/

A coding assistant experiment that connects an agent to a development workspace.
- Inspects and edits workspace files.
- Executes development commands through a shell MCP server.
- Runs tests and works with development processes.
- Supports GitHub integration when configured.
- Uses confirmation checks for selected sensitive operations.
Concepts: Coding agents, filesystem and shell tools, human-in-the-loop approvals, development workflows.
</details><details>
<summary><strong>09 · Structured Output Agent</strong></summary>
Directory: structured_output/

Extracts information from natural-language messages into a predefined Pydantic schema.

Example fields include:
- Name
- Email
- Course interests
- Budget in INR
Concepts: Pydantic BaseModel, type hints, Literal, schema validation, ADK output_schema and output_key.
</details><details>
<summary><strong>10 · Runner Chatbot Demo</strong></summary>
Directory: runner_chatbot_demo/

A learning project focused on running an ADK agent programmatically.

Learning areas: Runner initialization, sending messages, processing events and receiving agent responses.
</details><details>
<summary><strong>11 · Session Runner Demo</strong></summary>
Directory: session_runner_demo/

A learning project focused on how ADK sessions and runners support multi-turn interactions.

Learning areas: Session creation, user and session IDs, conversation history, state and agent events.
</details>🏗️ How the Agent Workflows Fit Together
Tool-enabled agent
An agent can decide whether a request needs an external tool, use that tool, and incorporate the result into its response.
```mermaid
flowchart TD
    A[User Request] --> B[ADK Agent]
    B --> C[Gemini]
    C --> D{Select a Tool}
    D --> E[Google Search]
    D --> F[Tavily Search]
    D --> G[Python Function]
    D --> H[Code Executor]
    E --> I[Tool Result]
    F --> I
    G --> I
    H --> I
    I --> C
    C --> J[Final Response]
```
MCP-connected agent
MCP provides a standardized way for an agent to discover and use tools exposed by external servers.
```mermaid
flowchart TD
    A[User Request] --> B[Google ADK Agent]
    B --> C[Gemini]
    C --> D[McpToolset]
    D --> E[Filesystem MCP]
    D --> F[GitHub MCP]
    E --> G[Workspace Files]
    F --> H[GitHub Services]
    G --> I[Tool Results]
    H --> I
    I --> C
    C --> J[Agent Response]
```
Stateful interaction
The runner and session service help manage the context of interactions across turns.
```mermaid
flowchart TD
    A[User Message] --> B[Runner]
    B --> C[Session Service]
    C --> D[Agent]
    D --> E[Model and Tools]
    E --> F[Response and Events]
    F --> G[Session History]
    G --> H[Next User Message]
    H --> B
```
🧰 Technology Stack
Technology	Role in this repository
Python	Primary programming language
Google ADK	Agent development and orchestration
Gemini	LLM powering the agents
Google Search	Built-in web search capability
Tavily	External search integration
LangChain	Third-party tool integration
Pydantic	Structured data and validation
MCP	Standardized tool connectivity
McpToolset	Connecting MCP servers to ADK
Node.js / npx	Running the local filesystem MCP server
Git & GitHub	Version control and code hosting


⚙️ Getting Started
Prerequisites
Install the tools required by the projects you want to run:
- Python (use a version supported by your installed Google ADK release)
- Git
- Node.js and npm (for the local filesystem MCP integration)
- Google AI Studio API key
- Tavily API key (for Tavily-based agents)
- GitHub token (for GitHub MCP integrations)
Verify your installations:
python --version
git --version
node --version
npm --version
1. Clone the repository
git clone https://github.com/mayanknegi22/Google-adk.git
cd Google-adk
2. Create and activate a virtual environment
Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
If script execution is blocked in the current PowerShell session:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
Linux / macOS
python -m venv .venv
source .venv/bin/activate
3. Install dependencies
Install Google ADK:
pip install google-adk
For projects using MCP:
pip install "google-adk[mcp]"
For the Tavily integration and environment-variable loading:
pip install -U langchain-tavily python-dotenv
Some folders may require additional project-specific packages. Check the files inside the relevant folder before running that agent.
🔐 Environment Variables
Create the appropriate .env file for the agent you want to run. Variable names can differ between projects.

Gemini
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_google_api_key
Tavily
TAVILY_API_KEY=your_tavily_api_key
GitHub MCP agent
GITHUB_TOKEN=your_github_token
Coding agent
WORKSPACE_DIR=workspace
GITHUB_PAT=your_github_personal_access_token
Useful links:
- Google AI Studio API keys
- Tavily
- GitHub Personal Access Tokens
Security: Never commit API keys, personal access tokens, or real .env files. Keep filesystem access restricted to the intended workspace and review shell commands and code-execution permissions carefully.

▶️ Running the Agents
From the repository root, activate your virtual environment and start the ADK web interface:
adk web
To run an individual agent:
adk run mayank_negi
Other agent folders:
adk run search_file
adk run tavily_search_agent
adk run world_clock_agent
adk run code_execution_agent
adk run combined_tool_agent
adk run mcp_agent
adk run coding_agent
adk run structured_output
The runner_chatbot_demo and session_runner_demo folders are programmatic learning examples; follow the entry point and setup provided inside each folder.

Make sure the required environment variables and project-specific dependencies are configured before starting an agent.
🧠 Key Concepts
Concept	What it means
Agent	An LLM-powered system guided by instructions
Tool calling	Allowing an agent to invoke functions and external capabilities
Orchestration	Coordinating tools and agent workflows
MCP	A standard protocol for connecting AI applications to tools
Runner	Executes an agent and manages its interaction flow
Session	Holds conversation context for an interaction
Events	Represent steps and outputs during agent execution
Structured output	Produces data that follows a defined schema
Human-in-the-loop	Adds human confirmation to selected actions


🛣️ Future Learning Roadmap
This is an evolving hands-on learning repository. Areas I plan to explore further:
- [ ] Sequential, parallel and loop agent workflows
- [ ] Multi-agent collaboration and delegation
- [ ] Persistent sessions and memory
- [ ] More MCP server integrations
- [ ] RAG-powered agents
- [ ] Agent evaluation and testing
- [ ] Observability and tracing
- [ ] API development and deployment
- [ ] Docker and cloud deployment
- [ ] Production-oriented agent patterns
📚 Learning Resources
- Google ADK Documentation
- Google ADK Python Repository
- Model Context Protocol
- MCP Servers
- Google AI Studio
- LangChain Documentation
- Tavily Documentation
- Pydantic Documentation
👨‍💻 About the Developer
<div align="center">Mayank Negi
MCA Graduate · Aspiring AI Engineer · Generative AI & Agentic AI

I enjoy learning by building practical AI applications and exploring how LLMs, tools, retrieval systems and agent workflows can solve real-world problems.


</div><div align="center">⭐ If you find this repository useful, consider giving it a star!
Build · Experiment · Learn · Improve

Exploring Agentic AI, one project at a time.
</div>