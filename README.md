# Femirins Memory

A lightweight, persistent memory module for AI agents. Zero dependencies, framework-agnostic, and designed for simplicity.

## Features
- **SQLite backend**: Single file, no setup.
- **Python API**: `write`, `read`, `query`.
- **CLI**: Store and retrieve data from the terminal.
- **Hermes Agent Integration**: Native tool support.

## Installation
```bash
pip install femirins-memory
```

## Usage
### Python API
```python
from femirins_memory import Memory

memory = Memory("my_agent.db")
memory.write("last_task", "Build memory module")
print(memory.read("last_task"))  # Output: "Build memory module"
```

### CLI
```bash
femirins-memory write "last_task" "Build memory module"
femirins-memory read "last_task"
```

## Why Femirins Memory?
- **Zero dependencies**: Uses SQLite (built into Python).
- **Framework-agnostic**: Works with LangChain, AutoGen, Hermes Agent, etc.
- **Lightweight**: <50 lines of code.

## License
MIT