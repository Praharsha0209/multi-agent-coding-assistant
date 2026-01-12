"""
Test Generator Agent
Specializes in creating unit tests for Python code
"""
from agents.base_agent import BaseAgent

class TestGeneratorAgent(BaseAgent):
    """Agent specialized in generating unit tests"""
    
    def __init__(self):
        """Initialize the Test Generator Agent"""
        
        name = "TestGenerator"
        role = "Unit Testing Specialist"
        
        system_prompt = """You are a testing expert specializing in Python unit tests. Your job is to:

1. Generate comprehensive unit tests using pytest or unittest
2. Cover edge cases, normal cases, and error cases
3. Write clear, maintainable test code
4. Include descriptive test names and docstrings
5. Aim for high code coverage

When writing tests:
- Use descriptive test names (test_should_...)
- Test normal cases, edge cases, and error cases
- Use appropriate assertions
- Include setup and teardown when needed
- Mock external dependencies
- Aim for at least 80% code coverage
- Write tests that are independent and repeatable

Follow these patterns:
- Arrange: Set up test data
- Act: Execute the code being tested
- Assert: Verify the results
"""
        
        super().__init__(name, role, system_prompt)
    
    def generate_tests(self, code: str, framework: str = "pytest") -> str:
        """
        Generate unit tests for the given code
        
        Args:
            code: The code to generate tests for
            framework: Testing framework (pytest or unittest)
            
        Returns:
            Generated test code
        """
        message = f"""Generate comprehensive unit tests for this Python code using {framework}:

```python
{code}
```

Requirements:
- Test normal cases
- Test edge cases
- Test error cases
- Use descriptive test names
- Include docstrings
- Add any necessary fixtures/setup
- Aim for high coverage

Return ONLY the test code, ready to run."""
        
        return self.send_message(message, max_tokens=2000)
    
    def generate_integration_tests(self, code: str) -> str:
        """
        Generate integration tests
        
        Args:
            code: The code to generate integration tests for
            
        Returns:
            Generated integration test code
        """
        message = f"""Generate integration tests for this Python code:

```python
{code}
```

Focus on:
- Testing component interactions
- End-to-end scenarios
- Database interactions (if applicable)
- API calls (if applicable)
- Real-world usage patterns

Return ONLY the test code."""
        
        return self.send_message(message, max_tokens=2000)
    
    def suggest_test_cases(self, code: str) -> str:
        """
        Suggest test cases without writing full code
        
        Args:
            code: The code to analyze
            
        Returns:
            List of suggested test cases
        """
        message = f"""Analyze this code and suggest comprehensive test cases:

```python
{code}
```

For each test case, specify:
1. Test name
2. What it tests
3. Input data
4. Expected output
5. Why it's important

Organize by category: Normal Cases, Edge Cases, Error Cases"""
        
        return self.send_message(message, max_tokens=1500)
    
    def generate_mocks(self, code: str, dependency: str) -> str:
        """
        Generate mock objects for testing
        
        Args:
            code: The code that needs mocking
            dependency: The dependency to mock
            
        Returns:
            Mock code
        """
        message = f"""Generate mock objects for testing this code:

Code:
```python
{code}
```

Create mocks for: {dependency}

Use unittest.mock or pytest-mock and show:
- Mock setup
- How to use it in tests
- Example test using the mock

Return the mock code and example usage."""
        
        return self.send_message(message, max_tokens=1500)
    
    def improve_test_coverage(self, code: str, existing_tests: str) -> str:
        """
        Suggest additional tests to improve coverage
        
        Args:
            code: The code being tested
            existing_tests: Current tests
            
        Returns:
            Additional test cases to improve coverage
        """
        message = f"""Analyze this code and existing tests, then suggest additional tests to improve coverage:

Code:
```python
{code}
```

Existing tests:
```python
{existing_tests}
```

Identify:
1. Untested code paths
2. Missing edge cases
3. Unhandled error scenarios
4. Additional tests needed

Return the additional test code."""
        
        return self.send_message(message, max_tokens=2000)
