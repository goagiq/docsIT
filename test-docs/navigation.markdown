# 



## Overview



## Functions

### get_navigation_tree

Get the navigation tree.

**Signature:**
```python
def get_navigation_tree (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_navigation_context

Get navigation context for current path.

**Signature:**
```python
def get_navigation_context (self, current_path: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_breadcrumbs

Get breadcrumbs for current path.

**Signature:**
```python
def get_breadcrumbs (self, current_path: str)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
List[Dict[str, str]]

**Example:**
```python

```

---
### handle_navigation_request

Handle navigation request (expand/collapse).

**Signature:**
```python
def handle_navigation_request (self, path: str, action: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (str): 
- `action` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_related_pages

Get related pages for current path.

**Signature:**
```python
def get_related_pages (self, current_path: str, limit: int = 5)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 
- `limit` (int): 

**Returns:**
List[Dict[str, str]]

**Example:**
```python

```

---
### get_navigation_stats

Get navigation statistics.

**Signature:**
```python
def get_navigation_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### count_nodes

None

**Signature:**
```python
def count_nodes (node)
```

**Parameters:**
- `node` (None): 

**Returns:**
None

**Example:**
```python

```

---
### count_by_type

None

**Signature:**
```python
def count_by_type (node, node_type)
```

**Parameters:**
- `node` (None): 
- `node_type` (None): 

**Returns:**
None

**Example:**
```python

```

---
### rebuild_navigation

Rebuild the navigation tree.

**Signature:**
```python
def rebuild_navigation (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_navigation_tree

Get the navigation tree.

**Signature:**
```python
def get_navigation_tree (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_navigation_context

Get navigation context for current path.

**Signature:**
```python
def get_navigation_context (self, current_path: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_breadcrumbs

Get breadcrumbs for current path.

**Signature:**
```python
def get_breadcrumbs (self, current_path: str)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
List[Dict[str, str]]

**Example:**
```python

```

---
### handle_navigation_request

Handle navigation request (expand/collapse).

**Signature:**
```python
def handle_navigation_request (self, path: str, action: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (str): 
- `action` (str): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_related_pages

Get related pages for current path.

**Signature:**
```python
def get_related_pages (self, current_path: str, limit: int = 5)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 
- `limit` (int): 

**Returns:**
List[Dict[str, str]]

**Example:**
```python

```

---
### get_navigation_stats

Get navigation statistics.

**Signature:**
```python
def get_navigation_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### count_nodes

None

**Signature:**
```python
def count_nodes (node)
```

**Parameters:**
- `node` (None): 

**Returns:**
None

**Example:**
```python

```

---
### count_by_type

None

**Signature:**
```python
def count_by_type (node, node_type)
```

**Parameters:**
- `node` (None): 
- `node_type` (None): 

**Returns:**
None

**Example:**
```python

```

---
### rebuild_navigation

Rebuild the navigation tree.

**Signature:**
```python
def rebuild_navigation (self)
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

### NavigationManager

Navigation manager for the web interface.

**Inheritance:**
```python

```

**Methods:**
#### get_navigation_tree

Get the navigation tree.

**Signature:**
```python
def get_navigation_tree (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

---
#### get_navigation_context

Get navigation context for current path.

**Signature:**
```python
def get_navigation_context (self, current_path: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
Dict[str, Any]

---
#### get_breadcrumbs

Get breadcrumbs for current path.

**Signature:**
```python
def get_breadcrumbs (self, current_path: str)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 

**Returns:**
List[Dict[str, str]]

---
#### handle_navigation_request

Handle navigation request (expand/collapse).

**Signature:**
```python
def handle_navigation_request (self, path: str, action: str)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 
- `path` (str): 
- `action` (str): 

**Returns:**
Dict[str, Any]

---
#### get_related_pages

Get related pages for current path.

**Signature:**
```python
def get_related_pages (self, current_path: str, limit: int = 5)  -> List[Dict[str, str]]
```

**Parameters:**
- `self` (None): 
- `current_path` (str): 
- `limit` (int): 

**Returns:**
List[Dict[str, str]]

---
#### get_navigation_stats

Get navigation statistics.

**Signature:**
```python
def get_navigation_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

---
#### count_nodes

None

**Signature:**
```python
def count_nodes (node)
```

**Parameters:**
- `node` (None): 

**Returns:**
None

---
#### count_by_type

None

**Signature:**
```python
def count_by_type (node, node_type)
```

**Parameters:**
- `node` (None): 
- `node_type` (None): 

**Returns:**
None

---
#### rebuild_navigation

Rebuild the navigation tree.

**Signature:**
```python
def rebuild_navigation (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

---

**Attributes:**

---

## Constants

### items

[]



---
### dir_node

{'title': self._format_title(item.name), 'path': f'/{item.relative_to(self.docs_dir)}', 'type': 'directory', 'children': [], 'expanded': False}



---
### file_node

{'title': title, 'path': f'/{item.relative_to(self.docs_dir)}', 'type': 'file', 'children': [], 'expanded': False}



---
### breadcrumbs

[]



---
### current_segment_path





---
### parent_path

/



---
### parent_path

/



---
### related_pages

[]



---
### count

1



---

## Imports

```python
[{'type': 'import', 'module': 'logging', 'alias': None, 'line': 7, 'level': 0}, {'type': 'import', 'module': 'os', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Tuple', 'alias': None, 'line': 10, 'level': 0}, {'type': 'import', 'module': 'yaml', 'alias': None, 'line': 125, 'level': 0}, {'type': 'import', 'module': 'yaml', 'alias': None, 'line': 125, 'level': 0}]
```

## Dependencies

