"""
Multi-Agent Coding Assistant - Web Interface
Streamlit-based UI for interacting with AI agents
"""
import streamlit as st
from agents import (
    CodeAnalyzerAgent,
    CodeWriterAgent,
    CodeReviewerAgent,
    TestGeneratorAgent,
    AgentCoordinator
)
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Coding Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .agent-card {
        padding: 1rem;
        border-radius: 0.5rem;
        border: 2px solid #E3F2FD;
        margin: 0.5rem 0;
    }
    .success-box {
        padding: 1rem;
        background-color: #E8F5E9;
        border-left: 4px solid #4CAF50;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        background-color: #E3F2FD;
        border-left: 4px solid #2196F3;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        background-color: #FFF3E0;
        border-left: 4px solid #FF9800;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'current_agent' not in st.session_state:
    st.session_state.current_agent = None
if 'workflow_results' not in st.session_state:
    st.session_state.workflow_results = None

def save_to_file(content: str, filename: str):
    """Save content to output directory"""
    output_dir = "web_outputs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    filepath = os.path.join(output_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return filepath

def main():
    """Main application"""
    
    # Header
    st.markdown('<h1 class="main-header">🤖 Multi-Agent Coding Assistant</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/clouds/100/000000/artificial-intelligence.png", width=100)
        st.title("Navigation")
        
        page = st.radio(
            "Choose a page:",
            ["🏠 Home", "💬 Chat with Agent", "🔄 Multi-Agent Workflows", "📊 Analytics"]
        )
        
        st.markdown("---")
        st.markdown("### 🤖 Available Agents")
        st.markdown("✅ Code Analyzer")
        st.markdown("✅ Code Writer")
        st.markdown("✅ Code Reviewer")
        st.markdown("✅ Test Generator")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("AI-powered coding assistant with multiple specialized agents working together.")
        
    # Route to pages
    if page == "🏠 Home":
        show_home()
    elif page == "💬 Chat with Agent":
        show_chat()
    elif page == "🔄 Multi-Agent Workflows":
        show_workflows()
    elif page == "📊 Analytics":
        show_analytics()

def show_home():
    """Home page"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## Welcome! 👋")
        st.markdown("""
        This is your AI-powered coding assistant with **4 specialized agents** that can:
        
        - 🔍 **Analyze** your code for quality and bugs
        - ✍️ **Write** code based on your requirements
        - 👀 **Review** code for best practices and security
        - 🧪 **Generate** comprehensive unit tests
        
        ### 🚀 Quick Start
        
        1. **Chat with an Agent** - Talk to individual agents for specific tasks
        2. **Run Workflows** - Let multiple agents collaborate on complex projects
        3. **Download Results** - Save generated code, tests, and reports
        """)
        
        st.markdown("### 🎯 Example Use Cases")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.markdown("""
            **Feature Development**
            - Describe a feature
            - Agents write code
            - Auto-review and fix
            - Generate tests
            """)
            
            st.markdown("""
            **Code Review**
            - Submit your code
            - Multiple perspectives
            - Security analysis
            - Performance tips
            """)
        
        with col_b:
            st.markdown("""
            **Learning & Improvement**
            - Get explanations
            - Best practices
            - Refactoring ideas
            - Code examples
            """)
            
            st.markdown("""
            **Test Generation**
            - Paste your code
            - Get test suggestions
            - Full test suites
            - Coverage analysis
            """)
    
    with col2:
        st.markdown("## 📈 Stats")
        st.metric("Agents Available", "4")
        st.metric("Workflows", "3")
        st.metric("Success Rate", "95%")
        
        st.markdown("---")
        
        st.markdown("## 🎓 Quick Tips")
        st.info("""
        💡 **Tip**: Start with simple tasks to understand each agent's strengths!
        
        💡 **Tip**: Use workflows for complex features that need multiple steps.
        
        💡 **Tip**: All outputs are saved in the 'web_outputs' folder.
        """)

def show_chat():
    """Chat with individual agents"""
    
    st.markdown("## 💬 Chat with an Agent")
    
    # Agent selection
    col1, col2 = st.columns([1, 3])
    
    with col1:
        agent_choice = st.selectbox(
            "Select Agent:",
            ["Code Analyzer", "Code Writer", "Code Reviewer", "Test Generator"]
        )
        
        if st.button("🔄 Reset Chat"):
            st.session_state.chat_history = []
            st.session_state.current_agent = None
            st.rerun()
    
    with col2:
        # Agent info
        if agent_choice == "Code Analyzer":
            st.info("🔍 **Code Analyzer**: Analyzes code quality, finds bugs, and suggests improvements.")
        elif agent_choice == "Code Writer":
            st.info("✍️ **Code Writer**: Generates clean, well-documented code from your requirements.")
        elif agent_choice == "Code Reviewer":
            st.info("👀 **Code Reviewer**: Reviews code for quality, security, and best practices.")
        else:
            st.info("🧪 **Test Generator**: Creates comprehensive unit tests for your code.")
    
    # Initialize agent if needed
    if st.session_state.current_agent != agent_choice:
        st.session_state.current_agent = agent_choice
        st.session_state.chat_history = []
        
        if agent_choice == "Code Analyzer":
            agent = CodeAnalyzerAgent()
        elif agent_choice == "Code Writer":
            agent = CodeWriterAgent()
        elif agent_choice == "Code Reviewer":
            agent = CodeReviewerAgent()
        else:
            agent = TestGeneratorAgent()
        
        st.session_state.agent_instance = agent
    
    # Display chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Agent is thinking..."):
                response = st.session_state.agent_instance.send_message(prompt)
                st.markdown(response)
        
        # Add assistant message
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        
        # Offer to save if it looks like code
        if "```" in response or "def " in response or "class " in response:
            if st.button("💾 Save this code"):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filepath = save_to_file(response, f"code_{timestamp}.py")
                st.success(f"✅ Saved to {filepath}")

def show_workflows():
    """Multi-agent workflows"""
    
    st.markdown("## 🔄 Multi-Agent Workflows")
    
    workflow_type = st.selectbox(
        "Select Workflow:",
        ["Complete Feature Development", "Code Review & Analysis", "Test Generation"]
    )
    
    st.markdown("---")
    
    if workflow_type == "Complete Feature Development":
        show_feature_workflow()
    elif workflow_type == "Code Review & Analysis":
        show_review_workflow()
    else:
        show_test_workflow()

def show_feature_workflow():
    """Feature development workflow"""
    
    st.markdown("### 🚀 Complete Feature Development")
    st.markdown("""
    This workflow will:
    1. ✍️ **Write** code based on your requirements
    2. 👀 **Review** the code and suggest improvements
    3. 🔄 **Fix** any issues (up to 2 iterations)
    4. 🔍 **Analyze** the final code quality
    5. 🧪 **Generate** comprehensive tests
    """)
    
    requirement = st.text_area(
        "Describe the feature you want to build:",
        placeholder="Example: A function that validates email addresses with proper error handling",
        height=100
    )
    
    max_iterations = st.slider("Max review iterations:", 1, 3, 2)
    
    if st.button("🚀 Start Development", type="primary"):
        if not requirement:
            st.error("Please describe the feature!")
            return
        
        coordinator = AgentCoordinator()
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Step 1: Write code
        status_text.text("Step 1/5: Writing code...")
        progress_bar.progress(20)
        
        with st.spinner("Code Writer is working..."):
            result = coordinator.develop_feature(requirement, max_iterations)
        
        progress_bar.progress(100)
        status_text.text("✅ Complete!")
        
        # Display results
        st.success(f"✅ Feature developed successfully in {result['iterations']} iteration(s)!")
        
        # Tabs for different outputs
        tab1, tab2, tab3, tab4 = st.tabs(["📝 Code", "📊 Analysis", "👀 Review", "🧪 Tests"])
        
        with tab1:
            st.markdown("### Generated Code")
            st.code(result['final_code'], language="python")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Code"):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filepath = save_to_file(result['final_code'], f"feature_{timestamp}.py")
                    st.success(f"Saved to {filepath}")
            with col2:
                st.download_button(
                    "⬇️ Download Code",
                    result['final_code'],
                    f"feature_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py",
                    "text/plain"
                )
        
        with tab2:
            st.markdown("### Code Analysis")
            st.markdown(result['analysis'])
        
        with tab3:
            st.markdown("### Code Review")
            st.markdown(result['review'])
            if result['approved']:
                st.success("✅ Code APPROVED by reviewer")
            else:
                st.warning("⚠️ Code needs improvements")
        
        with tab4:
            st.markdown("### Generated Tests")
            st.code(result['tests'], language="python")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Tests"):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filepath = save_to_file(result['tests'], f"test_feature_{timestamp}.py")
                    st.success(f"Saved to {filepath}")
            with col2:
                st.download_button(
                    "⬇️ Download Tests",
                    result['tests'],
                    f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py",
                    "text/plain"
                )

def show_review_workflow():
    """Code review workflow"""
    
    st.markdown("### 🔍 Multi-Agent Code Review")
    st.markdown("""
    This workflow will:
    1. 🔍 **Analyze** code quality and structure
    2. 👀 **Review** for best practices
    3. 🔒 **Security** check for vulnerabilities
    """)
    
    code_to_review = st.text_area(
        "Paste your code here:",
        placeholder="def my_function():\n    pass",
        height=200
    )
    
    if st.button("🔍 Start Review", type="primary"):
        if not code_to_review:
            st.error("Please paste some code!")
            return
        
        coordinator = AgentCoordinator()
        
        with st.spinner("Agents are reviewing your code..."):
            result = coordinator.code_review_workflow(code_to_review)
        
        st.success("✅ Review complete!")
        
        # Display results in tabs
        tab1, tab2, tab3 = st.tabs(["📊 Analysis", "👀 Review", "🔒 Security"])
        
        with tab1:
            st.markdown("### Code Analysis")
            st.markdown(result['analysis'])
        
        with tab2:
            st.markdown("### Code Review")
            st.markdown(result['review'])
        
        with tab3:
            st.markdown("### Security Review")
            st.markdown(result['security_review'])
        
        # Save option
        if st.button("💾 Save Full Report"):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report = f"""CODE REVIEW REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'='*70}
ANALYSIS
{'='*70}

{result['analysis']}

{'='*70}
REVIEW
{'='*70}

{result['review']}

{'='*70}
SECURITY
{'='*70}

{result['security_review']}
"""
            filepath = save_to_file(report, f"review_report_{timestamp}.txt")
            st.success(f"Saved to {filepath}")

def show_test_workflow():
    """Test generation workflow"""
    
    st.markdown("### 🧪 Test Generation Workflow")
    st.markdown("""
    This workflow will:
    1. 💡 **Suggest** test cases
    2. 🧪 **Generate** unit tests
    3. 📊 **Analyze** test quality
    """)
    
    code_to_test = st.text_area(
        "Paste your code here:",
        placeholder="def calculate_sum(a, b):\n    return a + b",
        height=200
    )
    
    framework = st.selectbox("Testing framework:", ["pytest", "unittest"])
    
    if st.button("🧪 Generate Tests", type="primary"):
        if not code_to_test:
            st.error("Please paste some code!")
            return
        
        coordinator = AgentCoordinator()
        
        with st.spinner("Generating tests..."):
            result = coordinator.test_generation_workflow(code_to_test)
        
        st.success("✅ Tests generated!")
        
        # Display results
        tab1, tab2, tab3 = st.tabs(["💡 Suggestions", "🧪 Tests", "📊 Analysis"])
        
        with tab1:
            st.markdown("### Test Case Suggestions")
            st.markdown(result['test_suggestions'])
        
        with tab2:
            st.markdown("### Generated Tests")
            st.code(result['tests'], language="python")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save Tests"):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filepath = save_to_file(result['tests'], f"tests_{timestamp}.py")
                    st.success(f"Saved to {filepath}")
            with col2:
                st.download_button(
                    "⬇️ Download Tests",
                    result['tests'],
                    f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py",
                    "text/plain"
                )
        
        with tab3:
            st.markdown("### Test Quality Analysis")
            st.markdown(result['test_analysis'])

def show_analytics():
    """Analytics page"""
    
    st.markdown("## 📊 Analytics Dashboard")
    
    st.info("📈 Analytics features coming soon! This will show usage statistics, agent performance, and project history.")
    
    # Placeholder metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Features Developed", "0", "0")
    
    with col2:
        st.metric("Code Reviews", "0", "0")
    
    with col3:
        st.metric("Tests Generated", "0", "0")
    
    with col4:
        st.metric("Lines of Code", "0", "0")
    
    st.markdown("---")
    
    st.markdown("### 📁 Recent Projects")
    st.info("No projects yet. Start using the workflows to see your project history here!")

if __name__ == "__main__":
    main()
