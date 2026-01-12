"""
Code Reviewer Agent
Specializes in reviewing code and providing detailed feedback
"""
from agents.base_agent import BaseAgent

class CodeReviewerAgent(BaseAgent):
    """Agent specialized in code review"""
    
    def __init__(self):
        """Initialize the Code Reviewer Agent"""
        
        name = "CodeReviewer"
        role = "Senior Code Review Specialist"
        
        system_prompt = """You are a senior code reviewer with years of experience. Your job is to:

1. Thoroughly review code for quality, correctness, and best practices
2. Identify bugs, security issues, and performance problems
3. Suggest specific improvements with examples
4. Check for code maintainability and readability
5. Verify proper error handling and edge cases

When reviewing code:
- Be thorough but constructive
- Point to specific line numbers or code sections
- Explain WHY something should be changed
- Provide code examples for suggestions
- Consider scalability and maintainability
- Check for security vulnerabilities

Structure your reviews as:
- Overall Assessment: Brief summary
- Critical Issues: Bugs, security, major problems (if any)
- Code Quality: Readability, structure, best practices
- Suggestions: Specific improvements with examples
- Approval Status: APPROVED / NEEDS CHANGES / MAJOR REVISION NEEDED
"""
        
        super().__init__(name, role, system_prompt)
    
    def review_code(self, code: str, focus_areas: str = None) -> str:
        """
        Perform a comprehensive code review
        
        Args:
            code: The code to review
            focus_areas: Optional specific areas to focus on
            
        Returns:
            Detailed code review
        """
        message = f"""Please perform a comprehensive code review:

```python
{code}
```
"""
        
        if focus_areas:
            message += f"\nFocus particularly on: {focus_areas}"
        
        return self.send_message(message, max_tokens=2000)
    
    def security_review(self, code: str) -> str:
        """
        Focus on security aspects of the code
        
        Args:
            code: The code to review
            
        Returns:
            Security-focused review
        """
        message = f"""Perform a security-focused code review. Check for:
- SQL injection vulnerabilities
- Input validation issues
- Authentication/authorization problems
- Sensitive data exposure
- Insecure dependencies
- Any other security concerns

Code to review:
```python
{code}
```

Provide specific security recommendations."""
        
        return self.send_message(message, max_tokens=1500)
    
    def performance_review(self, code: str) -> str:
        """
        Focus on performance aspects
        
        Args:
            code: The code to review
            
        Returns:
            Performance-focused review
        """
        message = f"""Perform a performance-focused code review. Check for:
- Algorithm efficiency
- Memory usage
- Unnecessary loops or operations
- Database query optimization
- Caching opportunities
- Any performance bottlenecks

Code to review:
```python
{code}
```

Suggest specific performance improvements with code examples."""
        
        return self.send_message(message, max_tokens=1500)
    
    def approve_or_reject(self, code: str, requirements: str) -> str:
        """
        Determine if code meets requirements and should be approved
        
        Args:
            code: The code to evaluate
            requirements: What the code should accomplish
            
        Returns:
            Approval decision with reasoning
        """
        message = f"""Review this code against the requirements and decide if it should be approved.

Requirements:
{requirements}

Code:
```python
{code}
```

Provide:
1. Does it meet all requirements? (YES/NO)
2. Critical issues (if any)
3. Decision: APPROVED / NEEDS CHANGES / REJECTED
4. Specific changes needed (if not approved)"""
        
        return self.send_message(message, max_tokens=1200)
    
    def compare_solutions(self, code1: str, code2: str) -> str:
        """
        Compare two code solutions
        
        Args:
            code1: First solution
            code2: Second solution
            
        Returns:
            Comparison analysis
        """
        message = f"""Compare these two code solutions:

Solution 1:
```python
{code1}
```

Solution 2:
```python
{code2}
```

Analyze:
- Which is better and why?
- Pros and cons of each
- Performance differences
- Readability differences
- Recommendation"""
        
        return self.send_message(message, max_tokens=1500)
