"""
Multi-Agent Coding Assistant
Main application entry point
"""
from colorama import Fore, Style, init
from config.config import config

# Initialize colorama
init()

def main():
    """Main application function"""
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Multi-Agent Coding Assistant{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.GREEN}✅ Phase 1: Foundation - COMPLETE{Style.RESET_ALL}")
    print(f"{Fore.GREEN}✅ Phase 2: Single Agent - COMPLETE{Style.RESET_ALL}")
    print(f"{Fore.GREEN}✅ Phase 3: Multi-Agent System - COMPLETE{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}Your AI Coding Team is Ready!{Style.RESET_ALL}\n")
    
    print(f"{Fore.CYAN}Available Agents:{Style.RESET_ALL}")
    print("  🔍 Code Analyzer - Analyzes code quality and suggests improvements")
    print("  ✍️  Code Writer - Generates code from requirements")
    print("  👀 Code Reviewer - Reviews code for issues and best practices")
    print("  🧪 Test Generator - Creates comprehensive unit tests")
    print("  🎯 Agent Coordinator - Orchestrates agents to work together\n")
    
    print(f"{Fore.YELLOW}Try the demos:{Style.RESET_ALL}")
    print("  python demo_analyzer.py      - Single agent demo")
    print("  python demo_multi_agent.py   - Multi-agent workflows\n")
    
    print(f"{Fore.CYAN}Model: {config.get_model_name()}{Style.RESET_ALL}\n")
    
    print(f"{Fore.GREEN}Next Steps:{Style.RESET_ALL}")
    print("  - Run demos to see agents in action")
    print("  - Experiment with custom requirements")
    print("  - Build your own workflows\n")

if __name__ == "__main__":
    main()
