# Math Agent

A conversational AI math assistant built with LangGraph and OpenAI's GPT-4o that helps users solve mathematical problems through natural language interaction.

## Features

- **Natural Language Understanding**: Ask math questions in plain English
- **Tool Integration**: Automatically uses specialized math tools (addition, division)
- **Streaming Responses**: Real-time response streaming for interactive conversations
- **Stateful Conversations**: Maintains conversation history across interactions
- **LangSmith Integration**: Built-in tracing and monitoring for debugging and analysis
- **Modular Architecture**: Easy to extend with new mathematical operations

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- LangSmith API key (optional, for tracing - [Get one here](https://smith.langchain.com/))

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd math_agent
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your API keys:
   ```bash
   OPENAI_API_KEY=your_actual_openai_api_key
   LANGSMITH_API_KEY=your_actual_langsmith_api_key  # Optional
   LANGSMITH_TRACING=true
   LANGSMITH_PROJECT=math-agent-project
   ```

## Usage

Run the agent from the command line:

```bash
python main.py
```

### Example Conversation

```
You: What is 25 + 37?
Assistant: The sum of 25 and 37 is 62.

You: Divide 144 by 12
Assistant: 144 divided by 12 equals 12.0.

You: What's the result of adding 100 and 50, then dividing by 3?
Assistant: First, adding 100 and 50 gives us 150. Then dividing 150 by 3 gives us 50.0.

You: quit
```

To exit the conversation, type `quit`, `exit`, or `q`.

## Project Structure

```
math_agent/
├── .env                          # Environment variables (not tracked in git)
├── .env.example                  # Template for environment variables
├── .gitignore                    # Git ignore patterns
├── langgraph.json               # LangGraph configuration
├── main.py                       # Main entry point
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── math_agent/                   # Main package
    ├── __init__.py
    ├── agent.py                  # Agent graph definition
    └── utils/
        ├── __init__.py
        ├── state.py              # State management
        ├── tools.py              # Tool definitions
        └── nodes.py              # Graph node implementations
```

## How It Works

This agent is built using [LangGraph](https://github.com/langchain-ai/langgraph), a framework for building stateful, multi-actor applications with LLMs.

### Architecture Overview

The agent follows a **cyclic graph pattern**:

```
START → LLM Node → Decision
                     ↓
              Tool needed?
              /          \
           YES            NO
            ↓              ↓
        Tool Node        END
            ↓
        (loop back)
```

### Components

1. **State** (`utils/state.py`):
   - Manages conversation message history using `MessagesState`
   - Tracks all user inputs and agent responses

2. **Tools** (`utils/tools.py`):
   - `add(a, b)`: Adds two integers
   - `divide(a, b)`: Divides two integers (returns float)
   - Tools are decorated with `@tool` for automatic integration

3. **Nodes** (`utils/nodes.py`):
   - **LLM Node**: Processes messages using GPT-4o with temperature=0
   - **Tool Node**: Executes the selected math tools

4. **Agent Graph** (`agent.py`):
   - Defines the control flow and decision logic
   - Uses conditional edges to determine if tool execution is needed
   - Compiles the graph into an executable agent

### Workflow

1. User inputs a math question
2. **LLM Node** receives the input and decides if tools are needed
3. If tools are needed:
   - **Tool Node** executes the appropriate tool(s)
   - Results are sent back to the **LLM Node**
   - LLM formulates a natural language response
4. If no tools are needed:
   - LLM responds directly
5. Response is streamed back to the user

## Available Tools

| Tool | Parameters | Description | Example |
|------|-----------|-------------|---------|
| `add` | `a: int, b: int` | Adds two integers | "What is 5 + 7?" |
| `divide` | `a: int, b: int` | Divides two integers | "Divide 20 by 4" |

## Extending the Agent

### Adding New Tools

1. **Define the tool** in `math_agent/utils/tools.py`:
   ```python
   from langchain_core.tools import tool

   @tool
   def multiply(a: int, b: int) -> int:
       """Multiply two integers together."""
       return a * b
   ```

2. **Add to tools list** in `math_agent/utils/nodes.py`:
   ```python
   from math_agent.utils.tools import add, divide, multiply

   math_agent_tools = [add, divide, multiply]
   ```

3. **Test it**:
   ```
   You: What is 6 times 8?
   Assistant: 6 times 8 equals 48.
   ```

### Modifying the LLM

To use a different model, edit `math_agent/utils/nodes.py`:

```python
llm = init_chat_model("gpt-3.5-turbo", temperature=0)  # Use GPT-3.5
# or
llm = init_chat_model("claude-3-5-sonnet-20241022", temperature=0)  # Use Claude
```

## LangSmith Tracing

This project includes LangSmith integration for monitoring and debugging:

- **View traces**: Visit [LangSmith](https://smith.langchain.com/)
- **Track performance**: Monitor response times and token usage
- **Debug issues**: See the full execution flow and tool calls
- **Analyze conversations**: Review conversation patterns and agent behavior

To disable tracing, set `LANGSMITH_TRACING=false` in your `.env` file.

## Development

### Running Tests

```bash
# Add tests in tests/ directory
pytest
```

### Code Style

This project follows Python best practices. To maintain code quality:

```bash
# Format code
black .

# Lint code
flake8 .
```

## Troubleshooting

### Common Issues

1. **"No module named 'langchain_openai'"**
   - Install missing dependency: `pip install langchain-openai`

2. **"OpenAI API key not found"**
   - Ensure `.env` file exists with `OPENAI_API_KEY` set
   - Verify the key is correct

3. **"Rate limit exceeded"**
   - Check your OpenAI API usage limits
   - Add retry logic or reduce request frequency

4. **Agent doesn't use tools**
   - Verify tools are properly bound to the LLM in `nodes.py`
   - Check that tool descriptions are clear and relevant

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [OpenAI GPT-4o](https://openai.com/)
- Tracing by [LangSmith](https://smith.langchain.com/)
