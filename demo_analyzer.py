"""
Demo: Code Analyzer Agent
This script demonstrates how to use the Code Analyzer Agent
"""
from agents.code_analyzer_agent import CodeAnalyzerAgent
from colorama import Fore, Style, init

# Initialize colorama
init()

def demo_basic_analysis():
    """Demo: Basic code analysis"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo 1: Basic Code Analysis{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    # Create the agent
    analyzer = CodeAnalyzerAgent()
    print(f"{Fore.GREEN}✅ Created {analyzer}{Style.RESET_ALL}\n")
    
    # Sample code to analyze
    sample_code = """
def calculate_total(prices):
    total = 0
    for price in prices:
        total = total + price
    return total

items = [10, 20, 30, 40]
result = calculate_total(items)
print(result)
"""
    
    print(f"{Fore.YELLOW}Code to analyze:{Style.RESET_ALL}")
    print(sample_code)
    
    print(f"\n{Fore.YELLOW}🤖 Agent is analyzing...{Style.RESET_ALL}\n")
    
    # Analyze the code
    analysis = analyzer.analyze_code(sample_code)
    
    print(f"{Fore.GREEN}📊 Analysis Results:{Style.RESET_ALL}\n")
    print(analysis)
    print()

def demo_explain_code():
    """Demo: Explain what code does"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo 2: Code Explanation{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    analyzer = CodeAnalyzerAgent()
    
    complex_code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(fibonacci(i))
"""
    
    print(f"{Fore.YELLOW}Code to explain:{Style.RESET_ALL}")
    print(complex_code)
    
    print(f"\n{Fore.YELLOW}🤖 Agent is explaining...{Style.RESET_ALL}\n")
    
    explanation = analyzer.explain_code(complex_code)
    
    print(f"{Fore.GREEN}💡 Explanation:{Style.RESET_ALL}\n")
    print(explanation)
    print()

def demo_quick_review():
    """Demo: Quick code review"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Demo 3: Quick Code Review{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    analyzer = CodeAnalyzerAgent()
    
    messy_code = """
def func(x,y,z):
    a=x+y
    b=a*z
    if b>100:
        return b
    else:
        return a
"""
    
    print(f"{Fore.YELLOW}Code to review:{Style.RESET_ALL}")
    print(messy_code)
    
    print(f"\n{Fore.YELLOW}🤖 Agent is reviewing...{Style.RESET_ALL}\n")
    
    review = analyzer.quick_review(messy_code)
    
    print(f"{Fore.GREEN}👀 Quick Review:{Style.RESET_ALL}\n")
    print(review)
    print()

def interactive_mode():
    """Interactive mode - paste your own code"""
    
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Interactive Mode{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    analyzer = CodeAnalyzerAgent()
    
    print(f"{Fore.YELLOW}Paste your Python code (press Enter, type 'END', then Enter again):{Style.RESET_ALL}\n")
    
    lines = []
    while True:
        line = input()
        if line.strip() == 'END':
            break
        lines.append(line)
    
    code = '\n'.join(lines)
    
    if not code.strip():
        print(f"{Fore.RED}No code provided!{Style.RESET_ALL}")
        return
    
    print(f"\n{Fore.YELLOW}🤖 Agent is analyzing your code...{Style.RESET_ALL}\n")
    
    analysis = analyzer.analyze_code(code)
    
    print(f"{Fore.GREEN}📊 Analysis Results:{Style.RESET_ALL}\n")
    print(analysis)
    print()

def main():
    """Main demo function"""
    
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Code Analyzer Agent - Demo{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}What would you like to do?{Style.RESET_ALL}\n")
    print("1. Run Demo 1: Basic Code Analysis")
    print("2. Run Demo 2: Code Explanation")
    print("3. Run Demo 3: Quick Code Review")
    print("4. Run All Demos")
    print("5. Interactive Mode (analyze your own code)")
    print("0. Exit")
    
    choice = input(f"\n{Fore.CYAN}Enter your choice (0-5): {Style.RESET_ALL}")
    
    if choice == '1':
        demo_basic_analysis()
    elif choice == '2':
        demo_explain_code()
    elif choice == '3':
        demo_quick_review()
    elif choice == '4':
        demo_basic_analysis()
        demo_explain_code()
        demo_quick_review()
    elif choice == '5':
        interactive_mode()
    elif choice == '0':
        print(f"\n{Fore.GREEN}Thanks for trying the Code Analyzer Agent! 👋{Style.RESET_ALL}\n")
        return
    else:
        print(f"\n{Fore.RED}Invalid choice!{Style.RESET_ALL}\n")
        return
    
    print(f"\n{Fore.GREEN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}  Demo Complete!{Style.RESET_ALL}")
    print(f"{Fore.GREEN}{'='*70}{Style.RESET_ALL}\n")

if __name__ == "__main__":
    main()
