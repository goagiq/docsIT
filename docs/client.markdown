# 



## Overview



## Functions

### connect

Connect to Playwright MCP server.

Returns:
    True if connection successful, False otherwise

**Signature:**
```python
async def connect (self)  -> bool
```

**Parameters:**
- `self` (None): 

**Returns:**
bool

**Example:**
```python

```

---
### disconnect

Disconnect from Playwright MCP server.

**Signature:**
```python
async def disconnect (self)  -> None
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### navigate_to_documentation

Navigate to documentation URL.

Args:
    url: URL to navigate to
    
Returns:
    True if navigation successful, False otherwise

**Signature:**
```python
async def navigate_to_documentation (self, url: str)  -> bool
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
bool

**Example:**
```python

```

---
### test_documentation_links

Test all links in documentation.

Args:
    base_url: Base URL of the documentation
    
Returns:
    List of link test results

**Signature:**
```python
async def test_documentation_links (self, base_url: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `base_url` (str): 

**Returns:**
List[LinkTestResult]

**Example:**
```python

```

---
### capture_screenshots

Capture screenshots of specified elements.

Args:
    elements: List of CSS selectors or element identifiers
    
Returns:
    List of screenshot results

**Signature:**
```python
async def capture_screenshots (self, elements: List[str])  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `elements` (List[str]): 

**Returns:**
List[Screenshot]

**Example:**
```python

```

---
### test_accessibility

Run accessibility tests on documentation.

Args:
    url: URL to test
    
Returns:
    Accessibility test report

**Signature:**
```python
async def test_accessibility (self, url: str)  -> AccessibilityReport
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
AccessibilityReport

**Example:**
```python

```

---
### connect

Connect to Playwright MCP server.

Returns:
    True if connection successful, False otherwise

**Signature:**
```python
async def connect (self)  -> bool
```

**Parameters:**
- `self` (None): 

**Returns:**
bool

**Example:**
```python

```

---
### disconnect

Disconnect from Playwright MCP server.

**Signature:**
```python
async def disconnect (self)  -> None
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### navigate_to_documentation

Navigate to documentation URL.

Args:
    url: URL to navigate to
    
Returns:
    True if navigation successful, False otherwise

**Signature:**
```python
async def navigate_to_documentation (self, url: str)  -> bool
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
bool

**Example:**
```python

```

---
### test_documentation_links

Test all links in documentation.

Args:
    base_url: Base URL of the documentation
    
Returns:
    List of link test results

**Signature:**
```python
async def test_documentation_links (self, base_url: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `base_url` (str): 

**Returns:**
List[LinkTestResult]

**Example:**
```python

```

---
### capture_screenshots

Capture screenshots of specified elements.

Args:
    elements: List of CSS selectors or element identifiers
    
Returns:
    List of screenshot results

**Signature:**
```python
async def capture_screenshots (self, elements: List[str])  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `elements` (List[str]): 

**Returns:**
List[Screenshot]

**Example:**
```python

```

---
### test_accessibility

Run accessibility tests on documentation.

Args:
    url: URL to test
    
Returns:
    Accessibility test report

**Signature:**
```python
async def test_accessibility (self, url: str)  -> AccessibilityReport
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
AccessibilityReport

**Example:**
```python

```

---

## Classes

### LinkTestResult

Result of a link validation test.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### Screenshot

Screenshot result.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### AccessibilityReport

Accessibility test report.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### PlaywrightMCPClient

Client for interacting with Playwright MCP server.

**Inheritance:**
```python

```

**Methods:**
#### connect

Connect to Playwright MCP server.

Returns:
    True if connection successful, False otherwise

**Signature:**
```python
async def connect (self)  -> bool
```

**Parameters:**
- `self` (None): 

**Returns:**
bool

---
#### disconnect

Disconnect from Playwright MCP server.

**Signature:**
```python
async def disconnect (self)  -> None
```

**Parameters:**
- `self` (None): 

**Returns:**
None

---
#### navigate_to_documentation

Navigate to documentation URL.

Args:
    url: URL to navigate to
    
Returns:
    True if navigation successful, False otherwise

**Signature:**
```python
async def navigate_to_documentation (self, url: str)  -> bool
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
bool

---
#### test_documentation_links

Test all links in documentation.

Args:
    base_url: Base URL of the documentation
    
Returns:
    List of link test results

**Signature:**
```python
async def test_documentation_links (self, base_url: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `base_url` (str): 

**Returns:**
List[LinkTestResult]

---
#### capture_screenshots

Capture screenshots of specified elements.

Args:
    elements: List of CSS selectors or element identifiers
    
Returns:
    List of screenshot results

**Signature:**
```python
async def capture_screenshots (self, elements: List[str])  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `elements` (List[str]): 

**Returns:**
List[Screenshot]

---
#### test_accessibility

Run accessibility tests on documentation.

Args:
    url: URL to test
    
Returns:
    Accessibility test report

**Signature:**
```python
async def test_accessibility (self, url: str)  -> AccessibilityReport
```

**Parameters:**
- `self` (None): 
- `url` (str): 

**Returns:**
AccessibilityReport

---

**Attributes:**

---

## Constants

### screenshots

[]



---

## Imports

```python
[{'type': 'import', 'module': 'asyncio', 'alias': None, 'line': 5, 'level': 0}, {'type': 'import', 'module': 'json', 'alias': None, 'line': 6, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 7, 'level': 0}, {'type': 'import', 'module': 'subprocess', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'time', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Union', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'dataclasses', 'name': 'dataclass', 'alias': None, 'line': 12, 'level': 0}, {'type': 'from_import', 'module': 'config', 'name': 'PlaywrightConfig', 'alias': None, 'line': 14, 'level': 1}, {'type': 'from_import', 'module': 'exceptions', 'name': 'PlaywrightMCPError', 'alias': None, 'line': 15, 'level': 1}, {'type': 'from_import', 'module': 'exceptions', 'name': 'PlaywrightMCPConnectionError', 'alias': None, 'line': 15, 'level': 1}, {'type': 'from_import', 'module': 'exceptions', 'name': 'PlaywrightMCPTimeoutError', 'alias': None, 'line': 15, 'level': 1}, {'type': 'from_import', 'module': 'exceptions', 'name': 'PlaywrightMCPNotAvailableError', 'alias': None, 'line': 15, 'level': 1}]
```

## Dependencies

