# My Agent

A small Python agent that sends a task and its conversation history to a local language model. Each call to `Agent.run(task)` records one step and returns the model's answer.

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
   python3 use_mem.py
   ```

The example introduces Sarah, asks why flamingos are pink, and prints the resulting memory as JSON.

## Conversation memory

An agent uses its memory to decide which messages to send with the next request. All three types keep their data in Python while the program runs.

| Memory type | What the model sees on the next request |
| --- | --- |
| `Memory()` | The full conversation in the order messages were added, including the new user message. The history grows with each exchange. |
| `TrimmingMemory()` | All system messages first, followed by the five most recent non-system messages. A user question and an assistant reply each count as one message. |
| `SummarizationMemory(llm=llm)` | After each assistant reply, an extra model call combines the previous summary and the latest exchange into one system message. The next request includes that summary and the new user message. |

To compare the types, change the `memory = ...` line in `use_mem.py`. Call `agent.run()` again on the same agent with a follow-up such as `"What is my name?"`. Use `memory.get_messages()` to inspect what each type retains.

## What's implemented

- **Model client** — `agent/llm.py` sends chat messages using `urllib.request`. It can include tool definitions and returns a `Response` dataclass with the answer, any reasoning text and first tool call supplied by the server, the model name, and token counts.
- **Run history** — `agent/trajectory.py` groups steps by query. Reusing an `Agent` adds a new run to its history. Each `Step` holds an answer or an action with its observation, along with reasoning text and metadata.
- **Direct HTTP example** — `call-model.py` shows how to build a chat request by hand and print the first choice from the server's response.

The agent currently takes one step per task. Planning and tool execution are placeholders in `agent/agent.py`.
