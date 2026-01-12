"""
Demo: Multi-Agent System
Demonstrates how multiple agents work together
"""
from agents.agent_coordinator import AgentCoordinator
from colorama import Fore, Style, init
import os

# Initialize colorama
init()

def save_result(filename: str, content: str):
    """Save content to a file"""
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    filepath = os.path.join(output_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"{Fore.GREEN}💾 Saved to: {filepath}{Style.RESET_ALL}\n")

def demo_feature_development():
    """Demo: Complete feature development workflow"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo: Complete Feature Development{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}This demo shows all 4 agents working together to:{Style.RESET_ALL}")
    print("1. Write code based on requirements")
    print("2. Review and fix the code")
    print("3. Analyze code quality")
    print("4. Generate comprehensive tests\n")
    
    input(f"{Fore.CYAN}Press Enter to start...{Style.RESET_ALL}")
    
    coordinator = AgentCoordinator()
    
    requirement = "calculates the factorial of a number recursively with proper error handling for negative numbers and zero"
    
    result = coordinator.develop_feature(requirement, max_iterations=2)
    
    # Display results
    print(f"{Fore.YELLOW}📝 Final Code:{Style.RESET_ALL}\n")
    print(result['final_code'])
    print()
    
    print(f"{Fore.YELLOW}📊 Code Analysis:{Style.RESET_ALL}\n")
    print(result['analysis'])
    print()
    
    print(f"{Fore.YELLOW}🧪 Generated Tests:{Style.RESET_ALL}\n")
    print(result['tests'])
    print()
    
    coordinator.print_workflow_summary()
    
    # Save results
    save_result("factorial_code.py", result['final_code'])
    save_result("test_factorial.py", result['tests'])
    save_result("analysis.txt", result['analysis'])
    
    return result

def demo_code_review():
    """Demo: Multi-agent code review workflow"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo: Multi-Agent Code Review{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}This demo shows agents collaborating to review code:{Style.RESET_ALL}")
    print("1. Analyzer checks for issues")
    print("2. Reviewer performs detailed review")
    print("3. Security specialist checks for vulnerabilities\n")
    
    input(f"{Fore.CYAN}Press Enter to start...{Style.RESET_ALL}")
    
    coordinator = AgentCoordinator()
    
    # Sample code with some issues
    code_to_review = """
def process_user_input(user_input):
    # Execute user input (SECURITY ISSUE!)
    result = eval(user_input)
    return result

def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total / len(numbers)  # Division by zero possible!

data = input("Enter calculation: ")
print(process_user_input(data))
"""
    
    print(f"{Fore.YELLOW}Code to review:{Style.RESET_ALL}")
    print(code_to_review)
    print()
    
    result = coordinator.code_review_workflow(code_to_review)
    
    # Display results
    print(f"{Fore.YELLOW}📊 Analysis Results:{Style.RESET_ALL}\n")
    print(result['analysis'])
    print()
    
    print(f"{Fore.YELLOW}👀 Review Results:{Style.RESET_ALL}\n")
    print(result['review'])
    print()
    
    print(f"{Fore.YELLOW}🔒 Security Review:{Style.RESET_ALL}\n")
    print(result['security_review'])
    print()
    
    coordinator.print_workflow_summary()
    
    # Save results
    save_result("review_report.txt", 
                f"ANALYSIS:\n{result['analysis']}\n\nREVIEW:\n{result['review']}\n\nSECURITY:\n{result['security_review']}")
    
    return result

def demo_test_generation():
    """Demo: Comprehensive test generation workflow"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo: Test Generation Workflow{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}This demo shows agents creating comprehensive tests:{Style.RESET_ALL}")
    print("1. Suggest test cases")
    print("2. Generate actual test code")
    print("3. Analyze test quality\n")
    
    input(f"{Fore.CYAN}Press Enter to start...{Style.RESET_ALL}")
    
    coordinator = AgentCoordinator()
    
    # Sample function to test
    code_to_test = """
def validate_email(email: str) -> bool:
    \"\"\"
    Validate an email address
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    \"\"\"
    if not email or '@' not in email:
        return False
    
    parts = email.split('@')
    if len(parts) != 2:
        return False
    
    local, domain = parts
    
    if not local or not domain:
        return False
    
    if '.' not in domain:
        return False
    
    return True
"""
    
    print(f"{Fore.YELLOW}Code to generate tests for:{Style.RESET_ALL}")
    print(code_to_test)
    print()
    
    result = coordinator.test_generation_workflow(code_to_test)
    
    # Display results
    print(f"{Fore.YELLOW}💡 Test Case Suggestions:{Style.RESET_ALL}\n")
    print(result['test_suggestions'])
    print()
    
    print(f"{Fore.YELLOW}🧪 Generated Tests:{Style.RESET_ALL}\n")
    print(result['tests'])
    print()
    
    print(f"{Fore.YELLOW}📊 Test Quality Analysis:{Style.RESET_ALL}\n")
    print(result['test_analysis'])
    print()
    
    coordinator.print_workflow_summary()
    
    # Save results
    save_result("email_validator.py", code_to_test)
    save_result("test_email_validator.py", result['tests'])
    save_result("test_suggestions.txt", result['test_suggestions'])
    
    return result

def custom_feature():
    """Let user define their own feature to develop"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Custom Feature Development{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}Describe the feature you want to build:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}(Be specific - e.g., 'a function that finds prime numbers up to n'){Style.RESET_ALL}\n")
    
    requirement = input(f"{Fore.CYAN}Feature description: {Style.RESET_ALL}")
    
    if not requirement.strip():
        print(f"{Fore.RED}No requirement provided!{Style.RESET_ALL}")
        return
    
    coordinator = AgentCoordinator()
    
    result = coordinator.develop_feature(requirement, max_iterations=2)
    
    # Display results
    print(f"\n{Fore.YELLOW}📝 Generated Code:{Style.RESET_ALL}\n")
    print(result['final_code'])
    print()
    
    print(f"{Fore.YELLOW}🧪 Generated Tests:{Style.RESET_ALL}\n")
    print(result['tests'])
    print()
    
    coordinator.print_workflow_summary()
    
    # Save results
    save_result("custom_feature.py", result['final_code'])
    save_result("test_custom_feature.py", result['tests'])
    
    return result

def main():
    """Main demo menu"""
    
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Multi-Agent Coding Assistant - Demo{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}Choose a demo to run:{Style.RESET_ALL}\n")
    print("1. Complete Feature Development (Write → Review → Fix → Test)")
    print("2. Multi-Agent Code Review (Analyze → Review → Security Check)")
    print("3. Test Generation Workflow (Suggest → Generate → Analyze)")
    print("4. Custom Feature (You describe, agents build it)")
    print("5. Run All Demos")
    print("0. Exit")
    
    choice = input(f"\n{Fore.CYAN}Enter your choice (0-5): {Style.RESET_ALL}")
    
    if choice == '1':
        demo_feature_development()
    elif choice == '2':
        demo_code_review()
    elif choice == '3':
        demo_test_generation()
    elif choice == '4':
        custom_feature()
    elif choice == '5':
        demo_feature_development()
        input(f"\n{Fore.CYAN}Press Enter for next demo...{Style.RESET_ALL}")
        demo_code_review()
        input(f"\n{Fore.CYAN}Press Enter for next demo...{Style.RESET_ALL}")
        demo_test_generation()
    elif choice == '0':
        print(f"\n{Fore.GREEN}Thanks for trying the Multi-Agent System! 👋{Style.RESET_ALL}\n")
        return
    else:
        print(f"\n{Fore.RED}Invalid choice!{Style.RESET_ALL}\n")
        return
    
    print(f"\n{Fore.GREEN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}  Demo Complete! Check the 'output' folder for saved files.{Style.RESET_ALL}")
    print(f"{Fore.GREEN}{'='*70}{Style.RESET_ALL}\n")

if __name__ == "__main__":
    main()
