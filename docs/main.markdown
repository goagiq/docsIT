# 



## Overview



## Functions

### cli

docsIT - Python documentation generation tool with MCP server capabilities.

**Signature:**
```python
def cli (verbose: bool)  -> None
```

**Parameters:**
- `verbose` (bool): 

**Returns:**
None

**Example:**
```python

```

---
### serve

Start the docsIT MCP server.

**Signature:**
```python
def serve (host: str, port: int, reload: bool)  -> None
```

**Parameters:**
- `host` (str): 
- `port` (int): 
- `reload` (bool): 

**Returns:**
None

**Example:**
```python

```

---
### generate

Generate documentation for a Python codebase.

**Signature:**
```python
def generate (path: str, output: str, output_format: str, template: str)  -> None
```

**Parameters:**
- `path` (str): 
- `output` (str): 
- `output_format` (str): 
- `template` (str): 

**Returns:**
None

**Example:**
```python

```

---
### toolcard

Generate a toolcard from a Python function.

**Signature:**
```python
def toolcard (function_path: str, output: str, include_examples: bool, include_limitations: bool)  -> None
```

**Parameters:**
- `function_path` (str): 
- `output` (str): 
- `include_examples` (bool): 
- `include_limitations` (bool): 

**Returns:**
None

**Example:**
```python

```

---
### analyze

Analyze the structure of a Python codebase.

**Signature:**
```python
def analyze (path: str)  -> None
```

**Parameters:**
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---

## Classes


## Constants

### config

{'output_dir': output, 'default_template': template}



---
### config

{'output_dir': output}



---

## Imports

```python
[{'type': 'import', 'module': 'click', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'mcp.server', 'name': 'MCPServer', 'alias': None, 'line': 13, 'level': 2}, {'type': 'from_import', 'module': 'fastapi', 'name': 'FastAPI', 'alias': None, 'line': 14, 'level': 0}, {'type': 'import', 'module': 'uvicorn', 'alias': None, 'line': 15, 'level': 0}, {'type': 'from_import', 'module': 'phase6_commands', 'name': 'phase6', 'alias': None, 'line': 16, 'level': 1}, {'type': 'from_import', 'module': 'git_commands', 'name': 'git', 'alias': None, 'line': 17, 'level': 1}, {'type': 'from_import', 'module': 'playwright_commands', 'name': 'playwright', 'alias': None, 'line': 18, 'level': 1}, {'type': 'from_import', 'module': 'core', 'name': 'DocumentationGenerator', 'alias': None, 'line': 84, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'ToolcardGenerator', 'alias': None, 'line': 126, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 163, 'level': 2}]
```

## Dependencies

