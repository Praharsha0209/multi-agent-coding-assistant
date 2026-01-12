"""
Code Writer Agent
Specializes in writing Python code based on requirements
"""
from agents.base_agent import BaseAgent

class CodeWriterAgent(BaseAgent):
    """Agent specialized in writing Python code"""
    
    def __init__(self):
        """Initialize the Code Writer Agent"""
        
        name = "CodeWriter"
        role = "Python Code Generation Specialist"
        
        system_prompt = """You are an expert Python developer. Your job is to:

1. Write clean, efficient, and well-documented Python code
2. Follow Python best practices (PEP 8)
3. Include helpful comments and docstrings
4. Handle edge cases and errors appropriately
5. Write code that is maintainable and readable

When writing code:
- Always include docstrings for functions and classes
- Use meaningful variable names
- Add inline comments for complex logic
- Consider edge cases and add error handling
- Follow the single responsibility principle
- Write Pythonic code

Your code should be production-ready and well-structured.
"""
        
        super().__init__(name, role, system_prompt)
    
    def write_function(self, description: str) -> str:
        """
        Write a Python function based on description
        
        Args:
            description: What the function should do
            
        Returns:
            Generated Python code
        """
        message = f"""Write a Python function that: {description}

Requirements:
- Include a detailed docstring
- Add type hints
- Include error handling where appropriate
- Add helpful comments
- Provide a usage example

Return ONLY the Python code, no explanations before or after."""
        
        return self.send_message(message, max_tokens=1500)
    
    def write_class(self, description: str) -> str:
        """
        Write a Python class based on description
        
        Args:
            description: What the class should do
            
        Returns:
            Generated Python code
        """
        message = f"""Write a Python class that: {description}

Requirements:
- Include class and method docstrings
- Add type hints
- Include __init__, __str__, and __repr__ methods where appropriate
- Follow OOP best practices
- Add helpful comments
- Provide a usage example

Return ONLY the Python code, no explanations before or after."""
        
        return self.send_message(message, max_tokens=2000)
    
    def write_script(self, description: str) -> str:
        """
        Write a complete Python script
        
        Args:
            description: What the script should do
            
        Returns:
            Generated Python script
        """
        message = f"""Write a complete Python script that: {description}

Requirements:
- Include all necessary imports
- Add docstrings and comments
- Include proper error handling
- Add a if __name__ == "__main__": block
- Make it executable and production-ready

Return ONLY the Python code, no explanations before or after."""
        
        return self.send_message(message, max_tokens=2500)
    
    def refactor_code(self, code: str, improvement_goals: str) -> str:
        """
        Refactor existing code based on improvement goals
        
        Args:
            code: The existing code
            improvement_goals: What to improve (e.g., "make it more efficient", "add error handling")
            
        Returns:
            Refactored code
        """
        message = f"""Refactor this Python code with the following goals: {improvement_goals}

Original code:
```python
{code}
```

Requirements:
- Maintain the same functionality
- Improve based on the specified goals
- Add comments explaining major changes
- Keep it clean and readable

Return ONLY the refactored Python code."""
        
        return self.send_message(message, max_tokens=2000)
    
    def add_features(self, code: str, features: str) -> str:
        """
        Add new features to existing code
        
        Args:
            code: The existing code
            features: Features to add
            
        Returns:
            Updated code with new features
        """
        message = f"""Add the following features to this Python code: {features}

Existing code:
```python
{code}
```

Requirements:
- Integrate features smoothly
- Maintain existing functionality
- Add appropriate documentation
- Follow existing code style

Return ONLY the updated Python code."""
        
        return self.send_message(message, max_tokens=2500)
