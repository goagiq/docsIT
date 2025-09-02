# 



## Overview



## Functions

### generate_documentation

Generate documentation for a codebase.

Args:
    path: Path to the codebase
    template: Template to use (defaults to configured template)
    output_format: Output format ('markdown' or 'html')
    
Returns:
    Dictionary with generation results

**Signature:**
```python
def generate_documentation (self, path: Union[str, Path], template: Optional[str], output_format: str = markdown)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (Union[str, Path]): 
- `template` (Optional[str]): 
- `output_format` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### generate_documentation

Generate documentation for a codebase.

Args:
    path: Path to the codebase
    template: Template to use (defaults to configured template)
    output_format: Output format ('markdown' or 'html')
    
Returns:
    Dictionary with generation results

**Signature:**
```python
def generate_documentation (self, path: Union[str, Path], template: Optional[str], output_format: str = markdown)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (Union[str, Path]): 
- `template` (Optional[str]): 
- `output_format` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---

## Classes

### DocumentationGenerator

Main documentation generator for Python codebases.

**Inheritance:**
```python

```

**Methods:**
#### generate_documentation

Generate documentation for a codebase.

Args:
    path: Path to the codebase
    template: Template to use (defaults to configured template)
    output_format: Output format ('markdown' or 'html')
    
Returns:
    Dictionary with generation results

**Signature:**
```python
def generate_documentation (self, path: Union[str, Path], template: Optional[str], output_format: str = markdown)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (Union[str, Path]): 
- `template` (Optional[str]): 
- `output_format` (str): 

**Returns:**
Dict[str, Any]

---

**Attributes:**

---

## Constants

### module_docs

[]



---

## Imports

```python
[{'type': 'import', 'module': 'logging', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'os', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Union', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'jinja2', 'name': 'Environment', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'jinja2', 'name': 'FileSystemLoader', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'jinja2', 'name': 'Template', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'analyzer', 'name': 'CodeAnalyzer', 'alias': None, 'line': 15, 'level': 1}]
```

## Dependencies

