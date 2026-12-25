# AI Agents Lab

A public playground for building and testing small AI agents.

This is a separate coding and AI experiment project. It is not linked to any book or research paper.

## What is here

- `src/agent.py` - a tiny agent loop with planning, tool use and memory
- `examples/research_agent.py` - example agent that breaks a question into steps
- `examples/task_agent.py` - example agent that plans and tracks tasks

## Run it

```bash
python3 examples/research_agent.py
python3 examples/task_agent.py
```

No API key is needed for the starter examples. They use simple local rules so the agent pattern is clear first.

## Roadmap

- Add real LLM provider support with environment variables
- Add web search and file tools
- Add multi-agent examples where agents check each other
- Add tests and evaluation examples

## Licence

MIT
