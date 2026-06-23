** THIS README WAS GENERATED PARTIALLY WITH A LOCAL GEMMA4 LLM, AND MAY THEREFORE BE INACCURATE **

# What is this

**custom-agent-framework-test** is a minimal toy implementation of a modern LLM agent designed for tool utilization and 
multi-turn conversational memory. Built as a proof-of-concept, it demonstrates the core loop of advanced AI agents: 
receiving input, deciding whether to use external tools, executing those tools, and synthesizing a final, 
knowledgeable response.

## ✨ Features

*   **Tool Calling:** Allows the LLM to decide which provided external function (tool) to call and with 
which parameters.
*   **Agent Loop:** Implements a robust conversational loop (`invoke`), managing the flow from initial user prompt 
$\rightarrow$ tool call $\rightarrow$ tool result $\rightarrow$ final answer.
*   **Conversation Memory:** Maintains and utilizes a structured `Thread` object, ensuring the LLM has context from 
previous turns (System, User, Tool responses).
*   **Structured Output:** Forces the LLM to respond using defined Pydantic schemas (`ResponseModel`), enabling 
reliable, parseable JSON output instead of unstructured text.
*   **Modular Design:** Clear separation of concerns between the agent logic, LLM interaction, and tool execution.

## 🚀 How It Works (The Agent Loop)

The `Agent` class manages the entire execution cycle:

1.  **Input:** The user provides a prompt.
2.  **LLM Call:** The agent passes the entire conversation history (the `Thread`) to the `LargeLanguageModel`.
3.  **Parsing:** It expects the LLM to return a structured JSON object.
4.  **Decision Point:**
    *   **Tools Requested:** If the response includes a `tools` block, the agent executes the corresponding local 
Python function, passing the parsed parameters. The result is then appended back into the `Thread` history as a 
`TOOL` message.
    *   **Final Answer:** If no tools are requested, the structured `response_text` is returned as the final answer.
5.  **Iteration:** The cycle repeats until a tool call is successful or the `max_loops` limit is reached.

## 🛠️ Project Structure

| File/Module | Role | Description |
| :--- | :--- | :--- |
| `Agent` (Core) | Agent Logic | The main class that orchestrates the loop, manages state, and calls the LLM. |
| `LargeLanguageModel` | Placeholder/Wrapper for the actual local LLM calls (using ollama) |
| `data_models` | Typing/Schema | Pydantic models (`Message`, `ResponseModel`) ensuring data consistency and reliable 
JSON parsing. |
| `tools` (Callable) | Functionality | The actual Python functions/methods that the agent can use (e.g., searching 
the web, fetching data). |
| `utils` | Utilities | Helper functions (e.g., `parse_json_string`) for pre/post-processing data. |

## 💻 Setup & Usage

### Prerequisites

*   Python 3.8+
*   (Specify any required environment variables, e.g., `OPENAI_API_KEY`)

### Installation

```bash
# Clone the repository
git clone [Your Repo URL]
cd [repo name]

# Install dependencies
pip install -r requirements.txt
```
