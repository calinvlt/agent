# My Agent

A small Python agent that sends a task to a local language model and keeps an in-memory record of each run. Each call to `Agent.run(task)` sends one user message, records one step, and returns the model's answer.

## Run the example

**Running the default example locally requires Ollama and Python 3.10 or later.** The Python code uses only the standard library and sends requests to Ollama at `http://localhost:11434/v1/chat/completions`.

1. Install Ollama for your operating system from the [official download page](https://ollama.com/download).
2. Open the Ollama app, or start the server with `ollama serve` if it isn't already running. Keep Ollama running while you use the example.
3. In a separate terminal, download the model used by the example. You only need to do this once.

   ```bash
   ollama pull gemma4:e4b
   ```

4. Run the example from the repository root.

   ```bash
   python3 use_llm.py
   ```

The example asks “Hi! What is 3+3?” and prints the answer followed by `agent.trajectory.runs`. To try another task or model, edit the prompt or model name in `use_llm.py`.

## What's implemented

- **Model client** — `agent/llm.py` sends chat messages using `urllib.request`. It can include tool definitions and returns a `Response` dataclass with the answer, any reasoning text and first tool call supplied by the server, the model name, and token counts.
- **Run history** — `agent/trajectory.py` groups steps by query. Reusing an `Agent` adds a new run to its history. Each `Step` holds an answer or an action with its observation, along with reasoning text and metadata.
- **Direct HTTP example** — `call-model.py` shows how to build a chat request by hand and print the first choice from the server's response.

The agent currently takes one step per task. Memory, planning, and tool execution are placeholders in `agent/agent.py`.
