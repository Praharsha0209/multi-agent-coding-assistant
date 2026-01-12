"""
Agent Coordinator
Orchestrates multiple agents to work together on complex tasks
"""
from agents.code_writer_agent import CodeWriterAgent
from agents.code_analyzer_agent import CodeAnalyzerAgent
from agents.code_reviewer_agent import CodeReviewerAgent
from agents.test_generator_agent import TestGeneratorAgent
from colorama import Fore, Style
from typing import Dict, List

class AgentCoordinator:
    """Coordinates multiple agents to complete complex coding tasks"""
    
    def __init__(self):
        """Initialize the coordinator with all agents"""
        self.writer = CodeWriterAgent()
        self.analyzer = CodeAnalyzerAgent()
        self.reviewer = CodeReviewerAgent()
        self.test_generator = TestGeneratorAgent()
        
        self.workflow_log: List[Dict] = []
    
    def log_step(self, agent_name: str, action: str, result_preview: str = ""):
        """Log a workflow step"""
        self.workflow_log.append({
            "agent": agent_name,
            "action": action,
            "result_preview": result_preview[:100] + "..." if len(result_preview) > 100 else result_preview
        })
    
    def develop_feature(self, requirement: str, max_iterations: int = 2) -> Dict:
        """
        Complete workflow: Write code, review, fix, generate tests
        
        Args:
            requirement: What feature to build
            max_iterations: Maximum review-fix cycles
            
        Returns:
            Dictionary with final code, tests, and workflow log
        """
        print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Multi-Agent Workflow: Feature Development{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}📋 Requirement: {requirement}{Style.RESET_ALL}\n")
        
        # Step 1: Code Writer generates initial code
        print(f"{Fore.GREEN}Step 1: Code Writer generating code...{Style.RESET_ALL}")
        code = self.writer.write_function(requirement)
        self.log_step("CodeWriter", "Generated initial code", code)
        print(f"{Fore.GREEN}✅ Code generated{Style.RESET_ALL}\n")
        
        # Step 2: Code Reviewer reviews the code
        iteration = 0
        approved = False
        
        while iteration < max_iterations and not approved:
            iteration += 1
            print(f"{Fore.GREEN}Step 2.{iteration}: Code Reviewer reviewing (Iteration {iteration})...{Style.RESET_ALL}")
            review = self.reviewer.approve_or_reject(code, requirement)
            self.log_step("CodeReviewer", f"Review iteration {iteration}", review)
            
            # Check if approved
            if "APPROVED" in review.upper() and "NEEDS CHANGES" not in review.upper():
                approved = True
                print(f"{Fore.GREEN}✅ Code approved!{Style.RESET_ALL}\n")
            else:
                print(f"{Fore.YELLOW}⚠️  Changes needed. Code Writer fixing...{Style.RESET_ALL}")
                # Extract change requests and fix
                code = self.writer.refactor_code(code, f"Address these review comments: {review}")
                self.log_step("CodeWriter", f"Fixed code (iteration {iteration})", code)
                print(f"{Fore.GREEN}✅ Code updated{Style.RESET_ALL}\n")
        
        # Step 3: Analyze final code
        print(f"{Fore.GREEN}Step 3: Code Analyzer analyzing final code...{Style.RESET_ALL}")
        analysis = self.analyzer.analyze_code(code)
        self.log_step("CodeAnalyzer", "Analyzed final code", analysis)
        print(f"{Fore.GREEN}✅ Analysis complete{Style.RESET_ALL}\n")
        
        # Step 4: Generate tests
        print(f"{Fore.GREEN}Step 4: Test Generator creating tests...{Style.RESET_ALL}")
        tests = self.test_generator.generate_tests(code)
        self.log_step("TestGenerator", "Generated tests", tests)
        print(f"{Fore.GREEN}✅ Tests generated{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Workflow Complete!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        return {
            "requirement": requirement,
            "final_code": code,
            "analysis": analysis,
            "review": review,
            "tests": tests,
            "iterations": iteration,
            "approved": approved,
            "workflow_log": self.workflow_log
        }
    
    def code_review_workflow(self, code: str) -> Dict:
        """
        Workflow: Analyze and review existing code
        
        Args:
            code: Code to review
            
        Returns:
            Analysis and review results
        """
        print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Multi-Agent Workflow: Code Review{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # Analyzer checks the code
        print(f"{Fore.GREEN}Step 1: Code Analyzer analyzing...{Style.RESET_ALL}")
        analysis = self.analyzer.analyze_code(code)
        self.log_step("CodeAnalyzer", "Analyzed code", analysis)
        print(f"{Fore.GREEN}✅ Analysis complete{Style.RESET_ALL}\n")
        
        # Reviewer performs detailed review
        print(f"{Fore.GREEN}Step 2: Code Reviewer performing review...{Style.RESET_ALL}")
        review = self.reviewer.review_code(code)
        self.log_step("CodeReviewer", "Reviewed code", review)
        print(f"{Fore.GREEN}✅ Review complete{Style.RESET_ALL}\n")
        
        # Security check
        print(f"{Fore.GREEN}Step 3: Security review...{Style.RESET_ALL}")
        security = self.reviewer.security_review(code)
        self.log_step("CodeReviewer", "Security review", security)
        print(f"{Fore.GREEN}✅ Security review complete{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Review Workflow Complete!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        return {
            "code": code,
            "analysis": analysis,
            "review": review,
            "security_review": security,
            "workflow_log": self.workflow_log
        }
    
    def test_generation_workflow(self, code: str) -> Dict:
        """
        Workflow: Generate comprehensive tests
        
        Args:
            code: Code to generate tests for
            
        Returns:
            Test suggestions and generated tests
        """
        print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Multi-Agent Workflow: Test Generation{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # Suggest test cases
        print(f"{Fore.GREEN}Step 1: Suggesting test cases...{Style.RESET_ALL}")
        suggestions = self.test_generator.suggest_test_cases(code)
        self.log_step("TestGenerator", "Suggested test cases", suggestions)
        print(f"{Fore.GREEN}✅ Test cases suggested{Style.RESET_ALL}\n")
        
        # Generate actual tests
        print(f"{Fore.GREEN}Step 2: Generating unit tests...{Style.RESET_ALL}")
        tests = self.test_generator.generate_tests(code)
        self.log_step("TestGenerator", "Generated tests", tests)
        print(f"{Fore.GREEN}✅ Tests generated{Style.RESET_ALL}\n")
        
        # Analyzer reviews the tests
        print(f"{Fore.GREEN}Step 3: Analyzing test quality...{Style.RESET_ALL}")
        test_analysis = self.analyzer.analyze_code(tests)
        self.log_step("CodeAnalyzer", "Analyzed tests", test_analysis)
        print(f"{Fore.GREEN}✅ Test analysis complete{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}  Test Generation Complete!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        return {
            "code": code,
            "test_suggestions": suggestions,
            "tests": tests,
            "test_analysis": test_analysis,
            "workflow_log": self.workflow_log
        }
    
    def print_workflow_summary(self):
        """Print a summary of the workflow"""
        print(f"\n{Fore.YELLOW}📊 Workflow Summary:{Style.RESET_ALL}\n")
        for i, step in enumerate(self.workflow_log, 1):
            print(f"{i}. {Fore.CYAN}{step['agent']}{Style.RESET_ALL}: {step['action']}")
        print()
    
    def reset(self):
        """Reset all agents and workflow log"""
        self.writer.reset_conversation()
        self.analyzer.reset_conversation()
        self.reviewer.reset_conversation()
        self.test_generator.reset_conversation()
        self.workflow_log = []
