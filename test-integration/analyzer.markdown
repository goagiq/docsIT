# 



## Overview



## Functions

### get_commit_history

Get commit history for the repository.

Args:
    since: Start date for commit range (ISO format or relative)
    until: End date for commit range (ISO format or relative)
    author: Filter commits by author
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects.

**Signature:**
```python
def get_commit_history (self, since: Optional[str], until: Optional[str], author: Optional[str], max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `until` (Optional[str]): 
- `author` (Optional[str]): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---
### get_file_history

Get commit history for a specific file.

Args:
    file_path: Path to the file relative to repository root
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects for the file.

**Signature:**
```python
def get_file_history (self, file_path: str, max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `file_path` (str): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---
### get_diff

Get the diff for a specific commit.

Args:
    commit_hash: Commit hash to get diff for
    file_path: Optional specific file to get diff for
    
Returns:
    Diff output as string.

**Signature:**
```python
def get_diff (self, commit_hash: str, file_path: Optional[str])  -> str
```

**Parameters:**
- `self` (None): 
- `commit_hash` (str): 
- `file_path` (Optional[str]): 

**Returns:**
str

**Example:**
```python

```

---
### get_branches

Get information about all branches.

**Signature:**
```python
def get_branches (self)  -> List[BranchInfo]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[BranchInfo]

**Example:**
```python

```

---
### get_repository_stats

Get overall repository statistics.

**Signature:**
```python
def get_repository_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_documentation_changes

Get commits that changed documentation files.

Args:
    since: Start date for commit range
    file_patterns: List of file patterns to match (e.g., ['*.md', 'docs/*'])
    
Returns:
    List of commits that changed documentation.

**Signature:**
```python
def get_documentation_changes (self, since: Optional[str], file_patterns: Optional[List[str]])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `file_patterns` (Optional[List[str]]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---
### get_commit_history

Get commit history for the repository.

Args:
    since: Start date for commit range (ISO format or relative)
    until: End date for commit range (ISO format or relative)
    author: Filter commits by author
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects.

**Signature:**
```python
def get_commit_history (self, since: Optional[str], until: Optional[str], author: Optional[str], max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `until` (Optional[str]): 
- `author` (Optional[str]): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---
### get_file_history

Get commit history for a specific file.

Args:
    file_path: Path to the file relative to repository root
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects for the file.

**Signature:**
```python
def get_file_history (self, file_path: str, max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `file_path` (str): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---
### get_diff

Get the diff for a specific commit.

Args:
    commit_hash: Commit hash to get diff for
    file_path: Optional specific file to get diff for
    
Returns:
    Diff output as string.

**Signature:**
```python
def get_diff (self, commit_hash: str, file_path: Optional[str])  -> str
```

**Parameters:**
- `self` (None): 
- `commit_hash` (str): 
- `file_path` (Optional[str]): 

**Returns:**
str

**Example:**
```python

```

---
### get_branches

Get information about all branches.

**Signature:**
```python
def get_branches (self)  -> List[BranchInfo]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[BranchInfo]

**Example:**
```python

```

---
### get_repository_stats

Get overall repository statistics.

**Signature:**
```python
def get_repository_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_documentation_changes

Get commits that changed documentation files.

Args:
    since: Start date for commit range
    file_patterns: List of file patterns to match (e.g., ['*.md', 'docs/*'])
    
Returns:
    List of commits that changed documentation.

**Signature:**
```python
def get_documentation_changes (self, since: Optional[str], file_patterns: Optional[List[str]])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `file_patterns` (Optional[List[str]]): 

**Returns:**
List[CommitInfo]

**Example:**
```python

```

---

## Classes

### CommitInfo

Information about a Git commit.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### FileChange

Information about a file change in a commit.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### BranchInfo

Information about a Git branch.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### GitAnalyzer

Analyzes Git repositories and provides detailed information.

**Inheritance:**
```python

```

**Methods:**
#### get_commit_history

Get commit history for the repository.

Args:
    since: Start date for commit range (ISO format or relative)
    until: End date for commit range (ISO format or relative)
    author: Filter commits by author
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects.

**Signature:**
```python
def get_commit_history (self, since: Optional[str], until: Optional[str], author: Optional[str], max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `until` (Optional[str]): 
- `author` (Optional[str]): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

---
#### get_file_history

Get commit history for a specific file.

Args:
    file_path: Path to the file relative to repository root
    max_count: Maximum number of commits to return
    
Returns:
    List of CommitInfo objects for the file.

**Signature:**
```python
def get_file_history (self, file_path: str, max_count: Optional[int])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `file_path` (str): 
- `max_count` (Optional[int]): 

**Returns:**
List[CommitInfo]

---
#### get_diff

Get the diff for a specific commit.

Args:
    commit_hash: Commit hash to get diff for
    file_path: Optional specific file to get diff for
    
Returns:
    Diff output as string.

**Signature:**
```python
def get_diff (self, commit_hash: str, file_path: Optional[str])  -> str
```

**Parameters:**
- `self` (None): 
- `commit_hash` (str): 
- `file_path` (Optional[str]): 

**Returns:**
str

---
#### get_branches

Get information about all branches.

**Signature:**
```python
def get_branches (self)  -> List[BranchInfo]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[BranchInfo]

---
#### get_repository_stats

Get overall repository statistics.

**Signature:**
```python
def get_repository_stats (self)  -> Dict[str, Any]
```

**Parameters:**
- `self` (None): 

**Returns:**
Dict[str, Any]

---
#### get_documentation_changes

Get commits that changed documentation files.

Args:
    since: Start date for commit range
    file_patterns: List of file patterns to match (e.g., ['*.md', 'docs/*'])
    
Returns:
    List of commits that changed documentation.

**Signature:**
```python
def get_documentation_changes (self, since: Optional[str], file_patterns: Optional[List[str]])  -> List[CommitInfo]
```

**Parameters:**
- `self` (None): 
- `since` (Optional[str]): 
- `file_patterns` (Optional[List[str]]): 

**Returns:**
List[CommitInfo]

---

**Attributes:**

---

## Constants

### git_paths

['C:\\Program Files\\Git\\bin\\git.exe', 'C:\\Program Files (x86)\\Git\\bin\\git.exe']



---
### cmd

[self._git_path, 'log', '--pretty=format:%H|%an|%ae|%ad|%s', '--date=iso']



---
### commits

[]



---
### files

[]



---
### insertions

0



---
### deletions

0



---
### cmd

[self._git_path, 'log', '--pretty=format:%H|%an|%ae|%ad|%s', '--date=iso', '--follow']



---
### commits

[]



---
### cmd

[self._git_path, 'show', commit_hash]



---
### branches

[]



---
### stats

{}



---
### file_patterns

['*.md', 'docs/*', '*.rst', '*.txt']



---
### cmd

[self._git_path, 'log', '--pretty=format:%H|%an|%ae|%ad|%s', '--date=iso']



---
### commits

[]



---

## Imports

```python
[{'type': 'import', 'module': 'subprocess', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Tuple', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'dataclasses', 'name': 'dataclass', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'datetime', 'name': 'datetime', 'alias': None, 'line': 13, 'level': 0}, {'type': 'import', 'module': 'json', 'alias': None, 'line': 14, 'level': 0}]
```

## Dependencies

