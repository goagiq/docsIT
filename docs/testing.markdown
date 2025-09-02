# 



## Overview



## Functions

### test_generated_docs

Comprehensive testing of generated documentation.

Args:
    doc_path: Path to the generated documentation
    
Returns:
    Comprehensive test report

**Signature:**
```python
async def test_generated_docs (self, doc_path: str)  -> TestReport
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
TestReport

**Example:**
```python

```

---
### validate_links

Validate all links in documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of link validation results

**Signature:**
```python
async def validate_links (self, doc_path: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[LinkTestResult]

**Example:**
```python

```

---
### test_accessibility

Test documentation accessibility.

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
### capture_documentation_screenshots

Capture screenshots of documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of captured screenshots

**Signature:**
```python
async def capture_documentation_screenshots (self, doc_path: str)  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[Screenshot]

**Example:**
```python

```

---
### test_generated_docs

Comprehensive testing of generated documentation.

Args:
    doc_path: Path to the generated documentation
    
Returns:
    Comprehensive test report

**Signature:**
```python
async def test_generated_docs (self, doc_path: str)  -> TestReport
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
TestReport

**Example:**
```python

```

---
### validate_links

Validate all links in documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of link validation results

**Signature:**
```python
async def validate_links (self, doc_path: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[LinkTestResult]

**Example:**
```python

```

---
### test_accessibility

Test documentation accessibility.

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
### capture_documentation_screenshots

Capture screenshots of documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of captured screenshots

**Signature:**
```python
async def capture_documentation_screenshots (self, doc_path: str)  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[Screenshot]

**Example:**
```python

```

---

## Classes

### TestReport

Comprehensive test report for documentation.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### LinkValidationReport

Link validation report.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### DocumentationTester

Main class for testing generated documentation.

**Inheritance:**
```python

```

**Methods:**
#### test_generated_docs

Comprehensive testing of generated documentation.

Args:
    doc_path: Path to the generated documentation
    
Returns:
    Comprehensive test report

**Signature:**
```python
async def test_generated_docs (self, doc_path: str)  -> TestReport
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
TestReport

---
#### validate_links

Validate all links in documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of link validation results

**Signature:**
```python
async def validate_links (self, doc_path: str)  -> List[LinkTestResult]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[LinkTestResult]

---
#### test_accessibility

Test documentation accessibility.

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
#### capture_documentation_screenshots

Capture screenshots of documentation.

Args:
    doc_path: Path to the documentation
    
Returns:
    List of captured screenshots

**Signature:**
```python
async def capture_documentation_screenshots (self, doc_path: str)  -> List[Screenshot]
```

**Parameters:**
- `self` (None): 
- `doc_path` (str): 

**Returns:**
List[Screenshot]

---

**Attributes:**

---

## Constants

### tests_passed

0



---
### tests_failed

0



---
### errors

[]



---
### warnings

[]



---
### link_results

[]



---
### screenshots

[]



---
### link_results

[]



---
### link_pattern

href=["\']([^"\']+)["\']



---
### screenshots

[]



---
### essential_files

['index.html', 'README.md']



---
### screenshots

[]



---
### elements_to_capture

['h1', 'nav', 'code', '.highlight']



---

## Imports

```python
[{'type': 'import', 'module': 'asyncio', 'alias': None, 'line': 5, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 6, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 7, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'dataclasses', 'name': 'dataclass', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'client', 'name': 'PlaywrightMCPClient', 'alias': None, 'line': 11, 'level': 1}, {'type': 'from_import', 'module': 'client', 'name': 'LinkTestResult', 'alias': None, 'line': 11, 'level': 1}, {'type': 'from_import', 'module': 'client', 'name': 'Screenshot', 'alias': None, 'line': 11, 'level': 1}, {'type': 'from_import', 'module': 'client', 'name': 'AccessibilityReport', 'alias': None, 'line': 11, 'level': 1}, {'type': 'from_import', 'module': 'config', 'name': 'PlaywrightConfig', 'alias': None, 'line': 12, 'level': 1}, {'type': 'from_import', 'module': 'exceptions', 'name': 'PlaywrightMCPError', 'alias': None, 'line': 13, 'level': 1}, {'type': 'import', 'module': 're', 'alias': None, 'line': 185, 'level': 0}, {'type': 'import', 'module': 'aiohttp', 'alias': None, 'line': 302, 'level': 0}, {'type': 'import', 'module': 'time', 'alias': None, 'line': 303, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 185, 'level': 0}, {'type': 'import', 'module': 'aiohttp', 'alias': None, 'line': 302, 'level': 0}, {'type': 'import', 'module': 'time', 'alias': None, 'line': 303, 'level': 0}]
```

## Dependencies

