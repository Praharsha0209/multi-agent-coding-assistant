# 🌐 Web UI Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Launch the Web Interface
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## 📱 Features

### 🏠 Home Page
- Overview of all agents
- Quick start guide
- Usage statistics
- Tips and tricks

### 💬 Chat with Agent
**Talk to individual agents in real-time**

- **Code Analyzer**: Analyze code quality and get suggestions
- **Code Writer**: Generate code from natural language
- **Code Reviewer**: Get detailed code reviews
- **Test Generator**: Create comprehensive test suites

**How to use:**
1. Select an agent from the dropdown
2. Type your message or paste code
3. Get instant responses
4. Save code snippets with one click

### 🔄 Multi-Agent Workflows

#### Complete Feature Development
Perfect for building new features from scratch.

**What happens:**
1. Describe your feature
2. Code Writer creates the code
3. Code Reviewer checks it
4. Issues are automatically fixed
5. Code Analyzer evaluates quality
6. Test Generator creates tests
7. Everything is saved!

**Example:**
```
"A function that validates email addresses"
↓
Complete code + tests in seconds!
```

#### Code Review & Analysis
Get multiple perspectives on your code.

**What happens:**
1. Paste your code
2. Code Analyzer finds issues
3. Code Reviewer does deep analysis
4. Security check for vulnerabilities
5. Download comprehensive report

**Perfect for:**
- Learning best practices
- Security audits
- Code quality improvement

#### Test Generation
Automated test suite creation.

**What happens:**
1. Paste your code
2. AI suggests test cases
3. Generates full test suite
4. Analyzes test quality
5. Download ready-to-run tests

### 📊 Analytics
Track your coding productivity:
- Features developed
- Code reviews performed
- Tests generated
- Project history

## 💡 Usage Tips

### Best Practices

**For Code Analysis:**
- Paste complete functions or classes
- Include context if needed
- Ask specific questions

**For Code Generation:**
- Be specific about requirements
- Mention edge cases
- Specify if you need error handling

**For Reviews:**
- Include the full context
- Mention specific concerns
- Ask about security if relevant

### Keyboard Shortcuts
- `Enter` - Send message
- `Ctrl+Enter` - New line in chat
- `Ctrl+K` - Clear chat (after clicking reset)

### Saving Your Work
- All outputs auto-save to `web_outputs/` folder
- Use download buttons for instant files
- Filenames include timestamps

## 🎨 Interface Overview

### Sidebar Navigation
```
🏠 Home          - Overview and quick start
💬 Chat          - Talk to individual agents  
🔄 Workflows     - Multi-agent collaboration
📊 Analytics     - Usage statistics
```

### Status Indicators
- 🟢 Green - Success
- 🟡 Yellow - Warning/In Progress
- 🔴 Red - Error
- 🔵 Blue - Information

### Progress Tracking
Workflows show real-time progress:
```
Step 1/5: Writing code...     ████░░░░░░ 20%
Step 2/5: Reviewing...        ████████░░ 80%
✅ Complete!                  ██████████ 100%
```

## 🚀 Advanced Features

### Custom Workflows
Create your own workflows by:
1. Chat with Code Writer to generate code
2. Copy the code
3. Use Code Review workflow
4. Then Test Generation workflow

### Batch Processing
Review multiple files:
1. Review first file
2. Save report
3. Click "Reset Chat"
4. Review next file

### Code Comparison
Compare different solutions:
1. Generate solution with Code Writer
2. Save it
3. Generate alternative
4. Use Code Reviewer to compare

## ⚙️ Configuration

### Theme
Streamlit uses system theme by default. To change:
```bash
# Light theme
streamlit run app.py --theme.base "light"

# Dark theme
streamlit run app.py --theme.base "dark"
```

### Port
Run on different port:
```bash
streamlit run app.py --server.port 8080
```

### Auto-reload
Development mode (auto-reload on save):
```bash
streamlit run app.py --server.runOnSave true
```

## 🐛 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### Port already in use
```bash
streamlit run app.py --server.port 8502
```

### Slow response times
- Check your internet connection
- Verify OpenAI API status
- Consider using gpt-4o-mini for faster responses

### Agent not responding
1. Check `.env` file has valid API key
2. Verify billing is set up on OpenAI
3. Click "Reset Chat" and try again

## 📁 File Structure
```
web_outputs/          # All generated files
├── code_*.py        # Generated code
├── test_*.py        # Generated tests
└── *_report.txt     # Review reports
```

## 💰 Cost Management

Each interaction costs approximately:
- Simple chat: $0.001 - $0.005
- Code generation: $0.01 - $0.05
- Full workflow: $0.05 - $0.15

**Tips to save costs:**
- Use gpt-4o-mini (set in .env)
- Be concise in prompts
- Review locally before asking agents

## 🎯 Examples

### Example 1: Build a Calculator
1. Go to "Multi-Agent Workflows"
2. Select "Complete Feature Development"
3. Enter: "A calculator class with add, subtract, multiply, divide"
4. Click "Start Development"
5. Download code + tests!

### Example 2: Review Existing Code
1. Go to "Multi-Agent Workflows"
2. Select "Code Review & Analysis"
3. Paste your code
4. Get comprehensive feedback
5. Download report

### Example 3: Chat Learning
1. Go to "Chat with Agent"
2. Select "Code Analyzer"
3. Ask: "What are Python decorators?"
4. Get detailed explanation
5. Ask follow-ups!

## 🔐 Security

- API keys stored in `.env` (not in code)
- `.gitignore` prevents accidental commits
- No data stored remotely
- All processing via secure OpenAI API

## 🆘 Need Help?

- Check the Home page for tips
- Try the demo workflows first
- Start with simple tasks
- Read error messages carefully

## 🎉 Have Fun!

The web UI makes AI-powered coding more accessible and interactive. Experiment, learn, and build amazing things!
