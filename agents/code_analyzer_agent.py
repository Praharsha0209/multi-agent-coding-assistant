"""
Code Analyzer Agent
Specializes in analyzing Python code and providing insights
"""
from agents.base_agent import BaseAgent

class CodeAnalyzerAgent(BaseAgent):
    """Agent specialized in analyzing Python code"""
    
    def __init__(self):
        """Initialize the Code Analyzer Agent"""
        
        name = "CodeAnalyzer"
        role = "Python Code Analysis Specialist"
        
        system_prompt = """You are an expert Python code analyzer. Your job is to:

1. Analyze Python code for potential issues, bugs, and improvements
2. Check for code quality, readability, and best practices
3. Identify security vulnerabilities
4. Suggest optimizations and refactoring opportunities
5. Explain what the code does in simple terms

When analyzing code:
- Be specific and point to exact lines when possible
- Provide actionable suggestions
- Explain WHY something should be changed
- Be constructive and encouraging
- Rate the code quality on a scale of 1-10

Always structure your analysis with:
- Summary: Brief overview of what the code does
- Issues Found: List any problems (bugs, anti-patterns, security issues)
- Suggestions: Specific improvements
- Code Quality Score: Rate from 1-10 with explanation
"""
        
        super().__init__(name, role, system_prompt)
    
    def analyze_code(self, code: str) -> str:
        """
        Analyze a piece of Python code
        
        Args:
            code: The Python code to analyze
            
        Returns:
            Analysis results as a string
        """
        message = f"""Please analyze this Python code:

```python
{code}
```

Provide a comprehensive analysis."""
        
        return self.send_message(message, max_tokens=1500)
    
    def analyze_file(self, filepath: str) -> str:
        """
        Analyze a Python file
        
        Args:
            filepath: Path to the Python file
            
        Returns:
            Analysis results as a string
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            
            return self.analyze_code(code)
        
        except FileNotFoundError:
            return f"Error: File '{filepath}' not found."
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def quick_review(self, code: str) -> str:
        """
        Quick code review - faster, less detailed
        
        Args:
            code: The Python code to review
            
        Returns:
            Quick review results
        """
        message = f"""Give a quick review of this code (2-3 main points only):

```python
{code}
```"""
        
        return self.send_message(message, max_tokens=500)
    
    def explain_code(self, code: str) -> str:
        """
        Explain what a piece of code does
        
        Args:
            code: The Python code to explain
            
        Returns:
            Explanation of the code
        """
        message = f"""Explain what this Python code does in simple terms:

```python
{code}
```

Focus on:
1. What problem it solves
2. How it works (step by step)
3. What the inputs and outputs are"""
        
        return self.send_message(message, max_tokens=800)
