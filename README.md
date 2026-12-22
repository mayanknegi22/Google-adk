 <div align="center">

# Google ADK — Agentic AI Projects

**A hands-on collection of AI agents and workflows built while learning Google's Agent Development Kit.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)](https://google.github.io/adk-docs/)
[![Gemini](https://img.shields.io/badge/LLM-Gemini-8E75B2?logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![MCP](https://img.shields.io/badge/Integration-MCP-222222)](https://modelcontextprotocol.io/)
[![Status](https://img.shields.io/badge/Status-Learning%20%26%20Experimentation-orange)](#)

[Projects](#-projects) · [Architecture](#-how-it-works) · [Getting Started](#-getting-started) · [Learning Roadmap](#-learning-roadmap)

</div>

---

## About

This repository is my practical learning space for **Agentic AI development with Google's Agent Development Kit (ADK)**.

Instead of building only basic LLM chat applications, I am exploring how AI agents can use tools, retrieve information, execute code, connect to external services, produce structured data, manage conversation state, and coordinate multi-step workflows.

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
- Managing user, session, and application state
- Building sequential workflows using workflow nodes
- Running agents programmatically and working with sessions
- Creating practical AI applications such as a cafe ordering assistant

---

## Projects

The repository currently contains **13 learning projects and experiments**, moving from basic agents to tool-connected agents, stateful applications, and workflow-based execution.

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
| 12 | Cafe Ordering Agent | `cafe_agent/` | Stateful ordering and custom tools |
| 13 | Sequential Math Workflow | `graph_workflows/maths_workflow/` | Workflow nodes and sequential execution |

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

**What it demonstrates**
- Tool selection
- Combining built-in and custom tools in one agent
- Using different capabilities within one agent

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

<details>
<summary><strong>12 · Cafe Ordering Agent</strong></summary>

**Directory:** `cafe_agent/`

A practical cafe ordering assistant built with Google ADK. The agent can interact with customers, remember their preferences, manage their current order, and provide information about the cafe's special.

**Tools implemented**
- `save_preference` — saves the customer's name and dietary preference.
- `add_to_order` — adds a menu item to the current order and calculates the total.
- `get_todays_special` — retrieves the cafe's daily special and initializes it when needed.

**What it demonstrates**
- Custom Python function tools
- Using `ToolContext` to access agent state
- User-scoped state for customer information
- Session-scoped state for the current order
- Application-scoped state for shared cafe information
- Reading state through agent instructions
- Validating menu items and calculating order totals
- Using a single menu definition as the source of truth

**State scopes explored**

| State scope | Example | Purpose |
|---|---|---|
| User | `user:name`, `user:diet` | Customer information and preferences |
| Session | `order` | Items in the current conversation's order |
| Application | `app:todays_special` | Shared cafe special |

The agent also follows the customer's dietary preference and avoids suggesting non-vegetarian items to a vegetarian customer.

</details>

<details>
<summary><strong>13 · Sequential Math Workflow</strong></summary>

**Directory:** `graph_workflows/maths_workflow/`

A simple mathematical workflow that demonstrates how multiple functions can be connected and executed in a defined sequence.

**Workflow steps**
1. `double` — converts the input to an integer and multiplies it by 2.
2. `add_ten` — adds 10 to the previous result.
3. `square` — squares the result and returns an ADK `Event` containing the final output.

**What it demonstrates**
- Creating a workflow using Google ADK
- Defining workflow nodes using Python functions
- Connecting nodes through workflow edges
- Using `START` to define the beginning of the workflow
- Passing the output of one node to the next
- Returning an `Event` with the final result

**Workflow sequence**

```mermaid
flowchart TD
    A[Start] --> B[Input number]
    B --> C[Double the number]
    C --> D[Add 10]
    D --> E[Square the result]
    E --> F[Return final Event]
```

**Example**

For an input of `5`:

```text
Input:       5
Double:      5 × 2 = 10
Add 10:      10 + 10 = 20
Square:      20 × 20 = 400

Final result: 400
```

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

### Workflow execution

A workflow can connect multiple functions so that the output from one step becomes the input to the next step.

```mermaid
flowchart TD
    A[Workflow starts] --> B[First function]
    B --> C[Second function]
    C --> D[Third function]
    D --> E[Final output]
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
| Python `datetime` and `zoneinfo` | Time and timezone handling |
| ADK `ToolContext` | Accessing and managing agent state |
| ADK Workflows | Connecting functions in sequential execution |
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
adk run cafe_agent
```

The `runner_chatbot_demo/` and `session_runner_demo/` directories are programmatic examples. Run their Python entry-point files as documented in those folders.

The `graph_workflows/maths_workflow/` directory contains a workflow experiment. Check its source and the installed ADK workflow support when running it.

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
| Function tool | A Python function exposed for an agent to call |
| State | Information stored and accessed during agent execution |
| User state | Information associated with a particular user |
| Session state | Information associated with a conversation session |
| Application state | Shared information available at the application level |
| Workflow | A sequence of connected execution steps |
| Workflow node | An individual function or step in a workflow |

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

---

<div align="center">

**Learning by building. Improving with every experiment.**

If you find this repository useful, feel free to ⭐ the project.

</div>