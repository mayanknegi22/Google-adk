<div align="center">

# Google ADK — Agentic AI Projects

**A hands-on collection of AI agents built while learning Google's Agent Development Kit.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)](https://google.github.io/adk-docs/)
[![Gemini](https://img.shields.io/badge/LLM-Gemini-8E75B2?logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![MCP](https://img.shields.io/badge/Integration-MCP-222222)](https://modelcontextprotocol.io/)
[![License](https://img.shields.io/badge/Status-Learning%20%26%20Experimentation-orange)](#)

[Projects](#-projects) · [Architecture](#-how-it-works) · [Getting Started](#-getting-started) · [Learning Roadmap](#-learning-roadmap)

</div>

---

## About

This repository is my practical learning space for **Agentic AI development with Google's Agent Development Kit (ADK)**.

Instead of building only basic LLM chat applications, I am exploring how AI agents can use tools, retrieve information, execute code, connect to external services, produce structured data, and maintain conversation state.

Each project focuses on a specific concept and is kept in its own directory so it can be explored independently.

## What I'm exploring

- Building Gemini-powered agents with Google ADK
- Giving agents tools through function calling
- Connecting agents to Google Search and Tavily
- Executing Python code through an agent workflow
- Combining multiple tools in one agent
- Connecting external tools through the Model Context Protocol (MCP)
- Building coding workflows with human approval checks
- Generating structured, schema-validated output with Pydantic
- Running agents programmatically and working with sessions

---

## Projects

The repository currently contains 11 learning projects, moving from basic agents to more capable tool-connected workflows.

| # | Project | Directory | Main concept |
|---:|---|---|---|
| 01 | Basic Gemini Agent | `mayank_negi/` | First ADK agent and model instructions |
| 02 | Google Search Agent | `search_file/` | Built-in Google Search tool |
| 03 | Tavily Search Agent | `tavily_search_agent/` | External search integration |
| 04 | World Clock Agent | `world_clock_agent/` | Custom Python function tools |
| 05 | Code Execution Agent | `code_execution_agent/` | Python code execution |
| 06 | Combined Multi-Tool Agent | `combined_tool_agent/` | Using multiple tools in one agent |
| 07 | MCP Agent | `mcp_agent/` | Filesystem and GitHub MCP integrations |
| 08 | AI Coding Agent | `coding_agent/` | Workspace tools and approval checks |
| 09 | Structured Output Agent | `structured_output/` | Pydantic schemas and validated output |
| 10 | Runner Chatbot Demo | `runner_chatbot_demo/` | Programmatic agent execution |
| 11 | Session Runner Demo | `session_runner_demo/` | Sessions and multi-turn conversations |

### Project details

<details>
<summary><strong>01 · Basic Gemini Agent</strong></summary>

**Directory:** `mayank_negi/`

My starting point with Google ADK: a simple conversational agent powered by Gemini.

**What it demonstrates**
- Creating and configuring an ADK agent
- Writing instructions for an agent
- Sending a user request to a language model

</details>

<details>
<summary><strong>02 · Google Search Agent</strong></summary>

**Directory:** `search_file/`

An agent that can use Google's built-in Search capability when a question needs external information.

**What it demonstrates**
- Built-in tools
- Tool selection and invocation
- Search-grounded responses

</details>

<details>
<summary><strong>03 · Tavily Search Agent</strong></summary>

**Directory:** `tavily_search_agent/`

An experiment in connecting Tavily Search to an ADK agent through LangChain integration.

**What it demonstrates**
- Third-party search tools
- LangChain tool interoperability
- External API configuration

</details>

<details>
<summary><strong>04 · World Clock Agent</strong></summary>

**Directory:** `world_clock_agent/`

An agent that uses a custom Python function to retrieve date and time information for a requested timezone.

**What it demonstrates**
- Custom function tools
- Timezone handling with `datetime` and `zoneinfo`
- Tool arguments and return values
- Basic input error handling

</details>

<details>
<summary><strong>05 · Code Execution Agent</strong></summary>

**Directory:** `code_execution_agent/`

An experiment with ADK's built-in code execution capability for tasks that benefit from running Python.

**What it demonstrates**
- Code generation
- Code execution
- Using execution results in an agent response

</details>

<details>
<summary><strong>06 · Combined Multi-Tool Agent</strong></summary>

**Directory:** `combined_tool_agent/`

An agent configured with multiple capabilities and able to choose an appropriate tool for a request.

**Tools explored**
- Google Search
- Tavily Search
- Custom world-clock function
- Built-in code executor

**What it demonstrates:** Tool selection and combining built-in and custom tools in one agent.

</details>

<details>
<summary><strong>07 · MCP Agent</strong></summary>

**Directory:** `mcp_agent/`

An experiment connecting Google ADK to external tools through the Model Context Protocol.

**Integrations explored**
- Filesystem MCP server
- GitHub MCP server

**What it demonstrates**
- MCP client-server concepts
- Connecting toolsets to an ADK agent
- Configuring local and remote MCP services

</details>

<details>
<summary><strong>08 · AI Coding Agent</strong></summary>

**Directory:** `coding_agent/`

A coding assistant experiment connected to a development workspace.

**What it explores**
- Reading and editing workspace files
- Running development commands through tools
- Working with GitHub integration when configured
- Adding human confirmation for selected sensitive operations

</details>

<details>
<summary><strong>09 · Structured Output Agent</strong></summary>

**Directory:** `structured_output/`

An agent experiment that extracts information from natural-language input into a predefined Pydantic schema.

Example fields include a person's name, email, course interests, and budget.

**What it demonstrates**
- Pydantic models
- Type hints and schema definitions
- Structured agent output
- Validation of extracted information

</details>

<details>
<summary><strong>10 · Runner Chatbot Demo</strong></summary>

**Directory:** `runner_chatbot_demo/`

A programmatic example focused on executing an ADK agent using a runner.

**What it explores**
- Runner initialization
- Sending user messages
- Processing agent events
- Receiving agent responses

</details>

<details>
<summary><strong>11 · Session Runner Demo</strong></summary>

**Directory:** `session_runner_demo/`

A learning example focused on sessions and multi-turn interactions.

**What it explores**
- Creating sessions
- User and session identifiers
- Conversation history and state
- Runner events across turns

</details>

---

## How it works

A tool-enabled agent can receive a request, decide whether a tool is useful, call it, and use the result to prepare a response.

```mermaid
flowchart TD
    A[User request] --> B[ADK agent]
    B --> C[Gemini model]
    C --> D{Tool needed?}
    D -->|Yes| E[Selected tool]
    D -->|No| F[Generate response]
    E --> G[Tool result]
    G --> C
    C --> F
    F --> H[Final answer]
```

### MCP integration

MCP provides a standard way for an AI application to connect to tools exposed by external servers.

```mermaid
flowchart LR
    A[ADK agent] <--> B[MCP toolset]
    B <--> C[Filesystem server]
    B <--> D[GitHub server]
    C <--> E[Workspace files]
    D <--> F[GitHub]
```

### Stateful conversations

The runner and session service help manage the flow of messages and conversation context.

```mermaid
flowchart TD
    A[User message] --> B[Runner]
    B --> C[Session service]
    C --> D[Agent]
    D --> E[Model and tools]
    E --> F[Response and events]
    F --> C
    C --> G[Next turn]
    G --> B
```

---

## Technology stack

| Technology | How it is used |
|---|---|
| Python | Main programming language |
| Google ADK | Agent creation and orchestration |
| Gemini | Language model |
| Google Search | Web search capability |
| Tavily | External search integration |
| LangChain | Tool integration |
| Pydantic | Structured data and validation |
| MCP | Standardized connection to external tools |
| Git and GitHub | Version control and source hosting |

---

## Getting started

### Prerequisites

Install the tools needed for the projects you want to run:

- Python version supported by your installed Google ADK release
- [uv](https://docs.astral.sh/uv/) or pip
- [Git](https://git-scm.com/)
- [Node.js](https://nodejs.org/) and npm for the local filesystem MCP integration
- A Google AI Studio API key
- A Tavily API key for the Tavily project
- A GitHub token for projects that use GitHub MCP

Check your installations:

```bash
python --version
uv --version
git --version
node --version
npm --version
```

### 1. Clone the repository

```bash
git clone https://github.com/mayanknegi22/Google-adk.git
cd Google-adk
```

### 2. Create a virtual environment

Using `uv`:

```bash
uv venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install Google ADK

```bash
uv pip install google-adk
```

For projects that use MCP support:

```bash
uv pip install "google-adk[mcp]"
```

The Tavily project may also need its integration dependencies:

```bash
uv pip install langchain-tavily python-dotenv
```

> **Note:** Dependencies can differ between project folders. Check the files in the selected directory and install any additional packages listed there before running it.

### 4. Configure API keys

Create a `.env` file in the relevant project directory, if that project loads environment variables from one.

Example variables:

```env
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_google_api_key

TAVILY_API_KEY=your_tavily_api_key

GITHUB_TOKEN=your_github_token
```

Only add the variables required by the project you are running. Some projects may use different variable names or configuration methods; check their source code.

**Security:** Never commit real API keys, access tokens, or `.env` files. Keep secrets in environment variables and ensure `.env` is included in `.gitignore`.

---

## Run an agent

From the repository root, with your virtual environment activated and dependencies configured, start the ADK web interface:

```bash
adk web
```

To run an individual agent from the terminal:

```bash
adk run mayank_negi
```

Other agent directories:

```bash
adk run search_file
adk run tavily_search_agent
adk run world_clock_agent
adk run code_execution_agent
adk run combined_tool_agent
adk run mcp_agent
adk run coding_agent
adk run structured_output
```

The `runner_chatbot_demo/` and `session_runner_demo/` directories are programmatic examples. Run their Python entry-point files as documented in those folders.

> Some agents require external services, additional dependencies, or MCP servers to be configured before they can run.

---

## Key concepts

| Concept | Meaning |
|---|---|
| Agent | An LLM-powered component configured with instructions and tools |
| Tool calling | Allowing an agent to invoke a function or external capability |
| Orchestration | Coordinating an agent's steps and tools |
| MCP | A protocol for connecting AI applications to external tools |
| Runner | Executes an agent and manages its interaction flow |
| Session | Stores context associated with a conversation |
| Events | Represent activity and outputs during agent execution |
| Structured output | Data returned in a defined schema |
| Human-in-the-loop | Human review or approval within a workflow |

---

## Learning roadmap

This repository is a work in progress. These are areas I plan to explore next:

- [ ] Sequential, parallel, and loop agents
- [ ] Multi-agent collaboration and delegation
- [ ] Persistent sessions and memory
- [ ] More MCP server integrations
- [ ] RAG-powered agents
- [ ] Agent evaluation and testing
- [ ] Observability and tracing
- [ ] FastAPI integration and deployment
- [ ] Docker and cloud deployment
- [ ] Production-oriented agent design

---

## Useful resources

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Google ADK Python Repository](https://github.com/google/adk-python)
- [Google AI Studio](https://aistudio.google.com/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Servers](https://github.com/modelcontextprotocol/servers)
- [LangChain Documentation](https://python.langchain.com/docs/)
- [Tavily Documentation](https://docs.tavily.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

---

## About me

**Mayank Negi**  
MCA Graduate · Aspiring AI Engineer · Generative AI and Agentic AI

I enjoy learning by building practical AI applications and exploring how LLMs, tools, retrieval systems, and agent workflows can solve real-world problems.

- GitHub: [@mayanknegi22](https://github.com/mayanknegi22)
- gmail: mayanknegi1306@gmail.com

---

<div align="center">

**Learning by building. Improving with every experiment.**

If you find this repository useful, feel free to ⭐ the project.

</div>
