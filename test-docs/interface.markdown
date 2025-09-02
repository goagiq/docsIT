# 



## Overview



## Functions

### index

Main documentation index page.

**Signature:**
```python
async def index (request: Request)
```

**Parameters:**
- `request` (Request): 

**Returns:**
None

**Example:**
```python

```

---
### view_documentation

View specific documentation page.

**Signature:**
```python
async def view_documentation (request: Request, path: str)
```

**Parameters:**
- `request` (Request): 
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### search_documentation

Search documentation.

**Signature:**
```python
async def search_documentation (request: SearchRequest)
```

**Parameters:**
- `request` (SearchRequest): 

**Returns:**
None

**Example:**
```python

```

---
### get_navigation

Get navigation tree.

**Signature:**
```python
async def get_navigation ()
```

**Parameters:**

**Returns:**
None

**Example:**
```python

```

---
### update_navigation

Update navigation state.

**Signature:**
```python
async def update_navigation (request: NavigationRequest)
```

**Parameters:**
- `request` (NavigationRequest): 

**Returns:**
None

**Example:**
```python

```

---
### get_table_of_contents

Get table of contents for a document.

**Signature:**
```python
async def get_table_of_contents (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### get_cross_references

Get cross-references for a document.

**Signature:**
```python
async def get_cross_references (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### generate_static_assets

Generate static assets for the web interface.

**Signature:**
```python
def generate_static_assets (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### index

Main documentation index page.

**Signature:**
```python
async def index (request: Request)
```

**Parameters:**
- `request` (Request): 

**Returns:**
None

**Example:**
```python

```

---
### view_documentation

View specific documentation page.

**Signature:**
```python
async def view_documentation (request: Request, path: str)
```

**Parameters:**
- `request` (Request): 
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### search_documentation

Search documentation.

**Signature:**
```python
async def search_documentation (request: SearchRequest)
```

**Parameters:**
- `request` (SearchRequest): 

**Returns:**
None

**Example:**
```python

```

---
### get_navigation

Get navigation tree.

**Signature:**
```python
async def get_navigation ()
```

**Parameters:**

**Returns:**
None

**Example:**
```python

```

---
### update_navigation

Update navigation state.

**Signature:**
```python
async def update_navigation (request: NavigationRequest)
```

**Parameters:**
- `request` (NavigationRequest): 

**Returns:**
None

**Example:**
```python

```

---
### get_table_of_contents

Get table of contents for a document.

**Signature:**
```python
async def get_table_of_contents (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### get_cross_references

Get cross-references for a document.

**Signature:**
```python
async def get_cross_references (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

**Example:**
```python

```

---
### generate_static_assets

Generate static assets for the web interface.

**Signature:**
```python
def generate_static_assets (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---

## Classes

### SearchRequest

Request model for search functionality.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### NavigationRequest

Request model for navigation requests.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### WebInterface

Main web interface for interactive documentation.

**Inheritance:**
```python

```

**Methods:**
#### index

Main documentation index page.

**Signature:**
```python
async def index (request: Request)
```

**Parameters:**
- `request` (Request): 

**Returns:**
None

---
#### view_documentation

View specific documentation page.

**Signature:**
```python
async def view_documentation (request: Request, path: str)
```

**Parameters:**
- `request` (Request): 
- `path` (str): 

**Returns:**
None

---
#### search_documentation

Search documentation.

**Signature:**
```python
async def search_documentation (request: SearchRequest)
```

**Parameters:**
- `request` (SearchRequest): 

**Returns:**
None

---
#### get_navigation

Get navigation tree.

**Signature:**
```python
async def get_navigation ()
```

**Parameters:**

**Returns:**
None

---
#### update_navigation

Update navigation state.

**Signature:**
```python
async def update_navigation (request: NavigationRequest)
```

**Parameters:**
- `request` (NavigationRequest): 

**Returns:**
None

---
#### get_table_of_contents

Get table of contents for a document.

**Signature:**
```python
async def get_table_of_contents (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

---
#### get_cross_references

Get cross-references for a document.

**Signature:**
```python
async def get_cross_references (path: str)
```

**Parameters:**
- `path` (str): 

**Returns:**
None

---
#### generate_static_assets

Generate static assets for the web interface.

**Signature:**
```python
def generate_static_assets (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

---

**Attributes:**

---

## Constants


## Imports

```python
[{'type': 'import', 'module': 'logging', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'os', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'FastAPI', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'HTTPException', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'Request', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'Depends', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.responses', 'name': 'HTMLResponse', 'alias': None, 'line': 14, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.responses', 'name': 'JSONResponse', 'alias': None, 'line': 14, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.staticfiles', 'name': 'StaticFiles', 'alias': None, 'line': 15, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.templating', 'name': 'Jinja2Templates', 'alias': None, 'line': 16, 'level': 0}, {'type': 'from_import', 'module': 'pydantic', 'name': 'BaseModel', 'alias': None, 'line': 17, 'level': 0}, {'type': 'from_import', 'module': 'viewer', 'name': 'DocumentationViewer', 'alias': None, 'line': 68, 'level': 1}, {'type': 'from_import', 'module': 'search', 'name': 'SearchEngine', 'alias': None, 'line': 69, 'level': 1}, {'type': 'from_import', 'module': 'navigation', 'name': 'NavigationManager', 'alias': None, 'line': 70, 'level': 1}, {'type': 'from_import', 'module': 'viewer', 'name': 'DocumentationViewer', 'alias': None, 'line': 68, 'level': 1}, {'type': 'from_import', 'module': 'search', 'name': 'SearchEngine', 'alias': None, 'line': 69, 'level': 1}, {'type': 'from_import', 'module': 'navigation', 'name': 'NavigationManager', 'alias': None, 'line': 70, 'level': 1}]
```

## Dependencies

