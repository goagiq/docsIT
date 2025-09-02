"""
Sample Python code for testing documentation generation.
"""

def simple_function():
    """A simple function with a docstring."""
    return "Hello, World!"


def function_with_params(param1: str, param2: int = 42) -> str:
    """
    A function with parameters and type hints.
    
    Args:
        param1: A string parameter
        param2: An integer parameter with default value
        
    Returns:
        A formatted string
    """
    return f"{param1}: {param2}"


def function_without_docstring():
    return "No docstring here"


class SampleClass:
    """A sample class for testing."""
    
    def __init__(self, name: str):
        """Initialize the class.
        
        Args:
            name: The name of the instance
        """
        self.name = name
    
    def get_name(self) -> str:
        """Get the name of the instance.
        
        Returns:
            The name of the instance
        """
        return self.name
    
    def set_name(self, name: str) -> None:
        """Set the name of the instance.
        
        Args:
            name: The new name
        """
        self.name = name


class ComplexClass:
    """A more complex class for testing."""
    
    class_attribute = "class_value"
    
    def __init__(self, value: int):
        self.value = value
        self._private_attr = "private"
    
    def public_method(self) -> str:
        """Public method."""
        return f"Value: {self.value}"
    
    def _private_method(self) -> str:
        """Private method."""
        return self._private_attr
    
    @property
    def value_property(self) -> int:
        """Value property."""
        return self.value
    
    @value_property.setter
    def value_property(self, value: int) -> None:
        """Set the value property."""
        self.value = value


def function_with_complex_types(
    items: list[str], 
    mapping: dict[str, int], 
    optional: str | None = None
) -> tuple[bool, str]:
    """
    Function with complex type hints.
    
    Args:
        items: List of strings
        mapping: Dictionary mapping strings to integers
        optional: Optional string parameter
        
    Returns:
        Tuple of boolean and string
    """
    if optional:
        return True, f"Processed {len(items)} items"
    return False, "No optional parameter"


async def async_function() -> str:
    """An async function for testing."""
    return "Async result"


def function_with_exceptions() -> int:
    """Function that can raise exceptions.
    
    Raises:
        ValueError: If the input is invalid
        RuntimeError: If something goes wrong
        
    Returns:
        The processed value
    """
    raise ValueError("Invalid input")


# Module-level constants
MODULE_CONSTANT = "module_value"
ANOTHER_CONSTANT = 42

# Module-level variables
module_variable = "variable_value"
