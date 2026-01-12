# Multi-Agent Coding Assistant

An AI-powered coding assistant that uses multiple specialized agents to help with various programming tasks.

## 🎯 Project Overview

This project implements a multi-agent system where different AI agents collaborate to:
- Analyze code requirements
- Write and generate code
- Review and debug code
- Write tests
- Suggest improvements

## 📋 Project Status

- [x] Basic project structure
- [x] OpenAI API integration
- [x] Configuration management
- [x] Base agent class
- [x] Code Analyzer Agent
- [x] Code Writer Agent
- [x] Code Reviewer Agent
- [x] Test Generator Agent
- [x] Agent Coordinator (Multi-agent orchestration)
- [x] Web User Interface (Streamlit)
- [ ] Advanced analytics
- [ ] Deployment guide

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- pip (Python package manager)

### Installation

1. **Extract the project folder**
   Extract the downloaded folder to your preferred location

2. **Open terminal/command prompt and navigate to the project**
   ```bash
   cd path/to/multi-agent-coding-assistant
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**
   - Open the `.env` file in a text editor (Notepad, VS Code, etc.)
   - Replace `your-api-key-here` with your actual OpenAI API key
   - It should look like:
     ```
     OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
     MODEL_NAME=gpt-4o-mini
     ```
   - Save the file

5. **Test your setup**
   ```bash
   python tests/test_api.py
   ```
   
   If everything is set up correctly, you should see a success message!

## 📁 Project Structure

```
multi-agent-coding-assistant/
├── config/              # Configuration files
│   ├── __init__.py
│   └── config.py       # API key and settings management
├── agents/             # AI agent modules (to be built)
│   └── __init__.py
├── utils/              # Helper functions
│   └── __init__.py
├── tests/              # Test scripts
│   └── test_api.py    # API connection test
├── main.py            # Main application entry point
├── requirements.txt   # Python dependencies
├── .env               # Your API key (KEEP THIS PRIVATE!)
├── .env.example       # Example environment variables
├── .gitignore        # Git ignore rules
└── README.md         # This file
```

## 🔧 Configuration

The project uses environment variables for configuration:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `MODEL_NAME`: The OpenAI model to use (default: gpt-4o-mini)

Available models:
- `gpt-4o-mini`: Fast and cost-effective (recommended for development)
- `gpt-4o`: More capable but more expensive

## 💡 Usage

### 🌐 Web Interface (Recommended!)

Launch the beautiful web UI:
```bash
streamlit run app.py
```

**Features:**
- 💬 Chat with individual agents
- 🔄 Run multi-agent workflows
- 📊 Real-time progress tracking
- 💾 Save and download results
- 🎨 Beautiful, intuitive interface

See [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md) for detailed instructions.

### 🖥️ Command Line Interface

**Single Agent Demo:**
```bash
python demo_analyzer.py
```
Explore individual agent capabilities.

**Multi-Agent System Demo:**
```bash
python demo_multi_agent.py
```
See agents working together on complex tasks.

### 📝 Using in Your Code

```python
from agents import CodeWriterAgent, AgentCoordinator

# Use a single agent
writer = CodeWriterAgent()
code = writer.write_function("sorts a list of numbers")
print(code)

# Use multiple agents together
coordinator = AgentCoordinator()
result = coordinator.develop_feature(
    "calculates fibonacci numbers up to n"
)
print(result['final_code'])
print(result['tests'])
```

## 🛣️ Development Roadmap

### Phase 1: Foundation ✅
- [x] Project structure
- [x] API integration
- [x] Configuration setup

### Phase 2: Single Agent ✅
- [x] Create base agent class
- [x] Implement code analyzer agent
- [x] Test single agent functionality

### Phase 3: Multi-Agent System ✅
- [x] Design agent communication protocol
- [x] Implement Code Writer Agent
- [x] Implement Code Reviewer Agent
- [x] Implement Test Generator Agent
- [x] Create Agent Coordinator
- [x] Build complete workflows

### Phase 4: User Interface ✅
- [x] Streamlit web application
- [x] Chat interface with agents
- [x] Multi-agent workflow UI
- [x] Real-time progress tracking
- [x] Save and download features
- [x] Beautiful, responsive design

### Phase 5: Polish & Deploy (Optional)
- [ ] Advanced analytics dashboard
- [ ] Project history tracking
- [ ] Deployment to cloud (Heroku/Streamlit Cloud)
- [ ] User authentication
- [ ] Database integration

## 📚 Learning Resources

As you build this project, you'll learn about:
- Large Language Models (LLMs)
- API integration
- Multi-agent systems
- Python programming patterns
- Software architecture

## 💰 Cost Estimates

Using `gpt-4o-mini` (recommended for development):
- Development/testing: ~$10-30
- Per conversation: ~$0.01-0.10

## 🤝 Contributing

This is a learning project. Feel free to experiment and modify!

## 📝 Notes

- Always keep your `.env` file private (it's in `.gitignore`)
- Monitor your OpenAI usage on their platform
- Start with `gpt-4o-mini` to keep costs low during development

## 🆘 Troubleshooting

**API key not working?**
- Verify the key is correct in `.env`
- Check billing is set up on OpenAI platform
- Make sure there are no extra spaces in the `.env` file

**Import errors?**
- Make sure you installed dependencies: `pip install -r requirements.txt`
- Check you're in the project directory

**Module 'openai' has no attribute 'OpenAI'?**
- Make sure you have the correct version: `pip install openai==1.12.0`

**Still stuck?**
- Review the test output for specific error messages
- Check OpenAI API status: https://status.openai.com/

---

**Next Steps:** Run `python tests/test_api.py` to verify your setup!
