# 



## Overview



## Functions

### render

Render the PDF template with the given context.

Args:
    context: Template context data
    
Returns:
    Rendered HTML content optimized for PDF conversion

**Signature:**
```python
def render (self, context: TemplateContext)  -> str
```

**Parameters:**
- `self` (None): 
- `context` (TemplateContext): 

**Returns:**
str

**Example:**
```python

```

---
### replace_variable

None

**Signature:**
```python
def replace_variable (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### replace_block

None

**Signature:**
```python
def replace_block (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_if

None

**Signature:**
```python
def process_if (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_if_else

None

**Signature:**
```python
def process_if_else (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_for

None

**Signature:**
```python
def process_for (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_output_extension

Get the file extension for PDF templates.

Returns:
    '.html' extension (for PDF conversion)

**Signature:**
```python
def get_output_extension (self)  -> str
```

**Parameters:**
- `self` (None): 

**Returns:**
str

**Example:**
```python

```

---
### set_page_size

Set the page size.

Args:
    size: Page size (e.g., 'A4', 'Letter', 'Legal')

**Signature:**
```python
def set_page_size (self, size: str)  -> None
```

**Parameters:**
- `self` (None): 
- `size` (str): 

**Returns:**
None

**Example:**
```python

```

---
### set_margins

Set page margins.

Args:
    top: Top margin in inches
    right: Right margin in inches
    bottom: Bottom margin in inches
    left: Left margin in inches

**Signature:**
```python
def set_margins (self, top: float, right: float, bottom: float, left: float)  -> None
```

**Parameters:**
- `self` (None): 
- `top` (float): 
- `right` (float): 
- `bottom` (float): 
- `left` (float): 

**Returns:**
None

**Example:**
```python

```

---
### set_font

Set the font family and size.

Args:
    family: Font family name
    size: Font size in points

**Signature:**
```python
def set_font (self, family: str, size: int)  -> None
```

**Parameters:**
- `self` (None): 
- `family` (str): 
- `size` (int): 

**Returns:**
None

**Example:**
```python

```

---
### set_line_height

Set the line height.

Args:
    height: Line height multiplier

**Signature:**
```python
def set_line_height (self, height: float)  -> None
```

**Parameters:**
- `self` (None): 
- `height` (float): 

**Returns:**
None

**Example:**
```python

```

---
### add_page_break

Add a page break before an element.

Args:
    element: HTML element
    
Returns:
    Element with page break CSS

**Signature:**
```python
def add_page_break (self, element: str)  -> str
```

**Parameters:**
- `self` (None): 
- `element` (str): 

**Returns:**
str

**Example:**
```python

```

---
### add_print_optimization

Add print optimization CSS.

**Signature:**
```python
def add_print_optimization (self)  -> None
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### render

Render the PDF template with the given context.

Args:
    context: Template context data
    
Returns:
    Rendered HTML content optimized for PDF conversion

**Signature:**
```python
def render (self, context: TemplateContext)  -> str
```

**Parameters:**
- `self` (None): 
- `context` (TemplateContext): 

**Returns:**
str

**Example:**
```python

```

---
### replace_variable

None

**Signature:**
```python
def replace_variable (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### replace_block

None

**Signature:**
```python
def replace_block (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_if

None

**Signature:**
```python
def process_if (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_if_else

None

**Signature:**
```python
def process_if_else (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### process_for

None

**Signature:**
```python
def process_for (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_output_extension

Get the file extension for PDF templates.

Returns:
    '.html' extension (for PDF conversion)

**Signature:**
```python
def get_output_extension (self)  -> str
```

**Parameters:**
- `self` (None): 

**Returns:**
str

**Example:**
```python

```

---
### set_page_size

Set the page size.

Args:
    size: Page size (e.g., 'A4', 'Letter', 'Legal')

**Signature:**
```python
def set_page_size (self, size: str)  -> None
```

**Parameters:**
- `self` (None): 
- `size` (str): 

**Returns:**
None

**Example:**
```python

```

---
### set_margins

Set page margins.

Args:
    top: Top margin in inches
    right: Right margin in inches
    bottom: Bottom margin in inches
    left: Left margin in inches

**Signature:**
```python
def set_margins (self, top: float, right: float, bottom: float, left: float)  -> None
```

**Parameters:**
- `self` (None): 
- `top` (float): 
- `right` (float): 
- `bottom` (float): 
- `left` (float): 

**Returns:**
None

**Example:**
```python

```

---
### set_font

Set the font family and size.

Args:
    family: Font family name
    size: Font size in points

**Signature:**
```python
def set_font (self, family: str, size: int)  -> None
```

**Parameters:**
- `self` (None): 
- `family` (str): 
- `size` (int): 

**Returns:**
None

**Example:**
```python

```

---
### set_line_height

Set the line height.

Args:
    height: Line height multiplier

**Signature:**
```python
def set_line_height (self, height: float)  -> None
```

**Parameters:**
- `self` (None): 
- `height` (float): 

**Returns:**
None

**Example:**
```python

```

---
### add_page_break

Add a page break before an element.

Args:
    element: HTML element
    
Returns:
    Element with page break CSS

**Signature:**
```python
def add_page_break (self, element: str)  -> str
```

**Parameters:**
- `self` (None): 
- `element` (str): 

**Returns:**
str

**Example:**
```python

```

---
### add_print_optimization

Add print optimization CSS.

**Signature:**
```python
def add_print_optimization (self)  -> None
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

### PDFTemplate

PDF template implementation.

**Inheritance:**
```python

```

**Methods:**
#### render

Render the PDF template with the given context.

Args:
    context: Template context data
    
Returns:
    Rendered HTML content optimized for PDF conversion

**Signature:**
```python
def render (self, context: TemplateContext)  -> str
```

**Parameters:**
- `self` (None): 
- `context` (TemplateContext): 

**Returns:**
str

---
#### replace_variable

None

**Signature:**
```python
def replace_variable (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

---
#### replace_block

None

**Signature:**
```python
def replace_block (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

---
#### process_if

None

**Signature:**
```python
def process_if (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

---
#### process_if_else

None

**Signature:**
```python
def process_if_else (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

---
#### process_for

None

**Signature:**
```python
def process_for (match)
```

**Parameters:**
- `match` (None): 

**Returns:**
None

---
#### get_output_extension

Get the file extension for PDF templates.

Returns:
    '.html' extension (for PDF conversion)

**Signature:**
```python
def get_output_extension (self)  -> str
```

**Parameters:**
- `self` (None): 

**Returns:**
str

---
#### set_page_size

Set the page size.

Args:
    size: Page size (e.g., 'A4', 'Letter', 'Legal')

**Signature:**
```python
def set_page_size (self, size: str)  -> None
```

**Parameters:**
- `self` (None): 
- `size` (str): 

**Returns:**
None

---
#### set_margins

Set page margins.

Args:
    top: Top margin in inches
    right: Right margin in inches
    bottom: Bottom margin in inches
    left: Left margin in inches

**Signature:**
```python
def set_margins (self, top: float, right: float, bottom: float, left: float)  -> None
```

**Parameters:**
- `self` (None): 
- `top` (float): 
- `right` (float): 
- `bottom` (float): 
- `left` (float): 

**Returns:**
None

---
#### set_font

Set the font family and size.

Args:
    family: Font family name
    size: Font size in points

**Signature:**
```python
def set_font (self, family: str, size: int)  -> None
```

**Parameters:**
- `self` (None): 
- `family` (str): 
- `size` (int): 

**Returns:**
None

---
#### set_line_height

Set the line height.

Args:
    height: Line height multiplier

**Signature:**
```python
def set_line_height (self, height: float)  -> None
```

**Parameters:**
- `self` (None): 
- `height` (float): 

**Returns:**
None

---
#### add_page_break

Add a page break before an element.

Args:
    element: HTML element
    
Returns:
    Element with page break CSS

**Signature:**
```python
def add_page_break (self, element: str)  -> str
```

**Parameters:**
- `self` (None): 
- `element` (str): 

**Returns:**
str

---
#### add_print_optimization

Add print optimization CSS.

**Signature:**
```python
def add_print_optimization (self)  -> None
```

**Parameters:**
- `self` (None): 

**Returns:**
None

---

**Attributes:**

---

## Constants

### result





---
### print_css


        @media print {
            * {
                -webkit-print-color-adjust: exact !important;
                color-adjust: exact !important;
            }
            
            body {
                font-size: 10pt;
                line-height: 1.3;
            }
            
            h1, h2, h3, h4, h5, h6 {
                page-break-after: avoid;
            }
            
            .code-block, pre, table {
                page-break-inside: avoid;
            }
            
            .module, .function, .class {
                page-break-inside: avoid;
            }
        }
        



---

## Imports

```python
[{'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 8, 'level': 0}, {'type': 'from_import', 'module': 'pathlib', 'name': 'Path', 'alias': None, 'line': 9, 'level': 0}, {'type': 'import', 'module': 'logging', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'base', 'name': 'BaseTemplate', 'alias': None, 'line': 12, 'level': 1}, {'type': 'from_import', 'module': 'base', 'name': 'TemplateContext', 'alias': None, 'line': 12, 'level': 1}, {'type': 'import', 'module': 're', 'alias': None, 'line': 496, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 522, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 534, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 563, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 627, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 496, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 522, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 534, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 563, 'level': 0}, {'type': 'import', 'module': 're', 'alias': None, 'line': 627, 'level': 0}]
```

## Dependencies

