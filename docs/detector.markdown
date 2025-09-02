# 



## Overview



## Functions

### detect_repository

Detect if a path contains a Git repository.

Args:
    path: Path to check. Defaults to base_path.
    
Returns:
    GitRepositoryInfo with repository details.

**Signature:**
```python
def detect_repository (self, path: Optional[Path])  -> GitRepositoryInfo
```

**Parameters:**
- `self` (None): 
- `path` (Optional[Path]): 

**Returns:**
GitRepositoryInfo

**Example:**
```python

```

---
### find_repositories

Find all Git repositories in a directory tree.

Args:
    search_path: Path to search. Defaults to base_path.
    
Returns:
    List of GitRepositoryInfo objects.

**Signature:**
```python
def find_repositories (self, search_path: Optional[Path])  -> List[GitRepositoryInfo]
```

**Parameters:**
- `self` (None): 
- `search_path` (Optional[Path]): 

**Returns:**
List[GitRepositoryInfo]

**Example:**
```python

```

---
### detect_repository

Detect if a path contains a Git repository.

Args:
    path: Path to check. Defaults to base_path.
    
Returns:
    GitRepositoryInfo with repository details.

**Signature:**
```python
def detect_repository (self, path: Optional[Path])  -> GitRepositoryInfo
```

**Parameters:**
- `self` (None): 
- `path` (Optional[Path]): 

**Returns:**
GitRepositoryInfo

**Example:**
```python

```

---
### find_repositories

Find all Git repositories in a directory tree.

Args:
    search_path: Path to search. Defaults to base_path.
    
Returns:
    List of GitRepositoryInfo objects.

**Signature:**
```python
def find_repositories (self, search_path: Optional[Path])  -> List[GitRepositoryInfo]
```

**Parameters:**
- `self` (None): 
- `search_path` (Optional[Path]): 

**Returns:**
List[GitRepositoryInfo]

**Example:**
```python

```

---

## Classes

### GitRepositoryInfo

Information about a Git repository.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### GitRepositoryDetector

Detects and analyzes Git repositories.

**Inheritance:**
```python

```

**Methods:**
#### detect_repository

Detect if a path contains a Git repository.

Args:
    path: Path to check. Defaults to base_path.
    
Returns:
    GitRepositoryInfo with repository details.

**Signature:**
```python
def detect_repository (self, path: Optional[Path])  -> GitRepositoryInfo
```

**Parameters:**
- `self` (None): 
- `path` (Optional[Path]): 

**Returns:**
GitRepositoryInfo

---
#### find_repositories

Find all Git repositories in a directory tree.

Args:
    search_path: Path to search. Defaults to base_path.
    
Returns:
    List of GitRepositoryInfo objects.

**Signature:**
```python
def find_repositories (self, search_path: Optional[Path])  -> List[GitRepositoryInfo]
```

**Parameters:**
- `self` (None): 
- `search_path` (Optional[Path]): 

**Returns:**
List[GitRepositoryInfo]

---

**Attributes:**

---

## Constants

### git_paths

['C:\\Program Files\\Git\\bin\\git.exe', 'C:\\Program Files (x86)\\Git\\bin\\git.exe']



---
### info

{}



---
### repositories

[]



---

## Imports

```python
[{'type': 'import', 'module': 'os', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'subprocess', 'alias': None, 'line': 9, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'dataclasses', 'name': 'dataclass', 'alias': None, 'line': 13, 'level': 0}]
```

## Dependencies

