# 



## Overview



## Functions

### register_template

Registers a new template class with a given name.

**Signature:**
```python
def register_template (cls, name: str, template_class: Type[BaseTemplate])
```

**Parameters:**
- `cls` (None): 
- `name` (str): 
- `template_class` (Type[BaseTemplate]): 

**Returns:**
None

**Example:**
```python

```

---
### get_template_class

Retrieves a registered template class by name.

**Signature:**
```python
def get_template_class (cls, name: str)  -> Type[BaseTemplate]
```

**Parameters:**
- `cls` (None): 
- `name` (str): 

**Returns:**
Type[BaseTemplate]

**Example:**
```python

```

---
### list_templates

Lists all registered template names.

**Signature:**
```python
def list_templates (cls)  -> List[str]
```

**Parameters:**
- `cls` (None): 

**Returns:**
List[str]

**Example:**
```python

```

---
### register_template

Registers a new template class with a given name.

**Signature:**
```python
def register_template (cls, name: str, template_class: Type[BaseTemplate])
```

**Parameters:**
- `cls` (None): 
- `name` (str): 
- `template_class` (Type[BaseTemplate]): 

**Returns:**
None

**Example:**
```python

```

---
### get_template_class

Retrieves a registered template class by name.

**Signature:**
```python
def get_template_class (cls, name: str)  -> Type[BaseTemplate]
```

**Parameters:**
- `cls` (None): 
- `name` (str): 

**Returns:**
Type[BaseTemplate]

**Example:**
```python

```

---
### list_templates

Lists all registered template names.

**Signature:**
```python
def list_templates (cls)  -> List[str]
```

**Parameters:**
- `cls` (None): 

**Returns:**
List[str]

**Example:**
```python

```

---

## Classes

### TemplateRegistry

Manages the registration and retrieval of available template types.

**Inheritance:**
```python

```

**Methods:**
#### register_template

Registers a new template class with a given name.

**Signature:**
```python
def register_template (cls, name: str, template_class: Type[BaseTemplate])
```

**Parameters:**
- `cls` (None): 
- `name` (str): 
- `template_class` (Type[BaseTemplate]): 

**Returns:**
None

---
#### get_template_class

Retrieves a registered template class by name.

**Signature:**
```python
def get_template_class (cls, name: str)  -> Type[BaseTemplate]
```

**Parameters:**
- `cls` (None): 
- `name` (str): 

**Returns:**
Type[BaseTemplate]

---
#### list_templates

Lists all registered template names.

**Signature:**
```python
def list_templates (cls)  -> List[str]
```

**Parameters:**
- `cls` (None): 

**Returns:**
List[str]

---

**Attributes:**

---

## Constants


## Imports

```python
[{'type': 'from_import', 'module': 'typing', 'name': 'Type', 'alias': None, 'line': 1, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 1, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 1, 'level': 0}, {'type': 'from_import', 'module': 'base', 'name': 'BaseTemplate', 'alias': None, 'line': 2, 'level': 1}, {'type': 'from_import', 'module': 'markdown', 'name': 'MarkdownTemplate', 'alias': None, 'line': 3, 'level': 1}, {'type': 'from_import', 'module': 'html', 'name': 'HTMLTemplate', 'alias': None, 'line': 4, 'level': 1}, {'type': 'from_import', 'module': 'pdf', 'name': 'PDFTemplate', 'alias': None, 'line': 5, 'level': 1}]
```

## Dependencies

