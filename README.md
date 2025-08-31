# Disaster Climate Risk Planner 🌍⚡

A sophisticated AI-powered system for analyzing climate and disaster risks in Nigerian communities, built with CrewAI and powered by Google Gemini.

## 🎯 Project Overview

The Disaster Climate Risk Planner is an intelligent crew of AI agents that work together to:
- **Analyze climate and disaster risks** using local reports and global data
- **Assess community vulnerabilities** based on population, housing, health, and infrastructure
- **Plan adaptation strategies** tailored to local realities
- **Generate comprehensive reports** for local leaders, NGOs, and governments

## 🚀 Features

- **Multi-Agent Collaboration**: Four specialized AI agents working in sequence with deep Nigerian expertise
- **Local Knowledge Integration**: Incorporates Nigerian climate data, NEMA reports, NiMet bulletins, and local assessments
- **PDF Document Processing**: Automatically analyzes climate reports, strategic plans, and user preferences
- **Gemini AI Powered**: Uses Google's advanced Gemini AI models for intelligent analysis and local context understanding
- **Structured Output**: Generates actionable, community-specific adaptation plans with cost estimates and implementation timelines
- **Regional Expertise**: Tailored analysis for Nigeria's six geopolitical zones and diverse climate regions
- **Traditional Knowledge Integration**: Incorporates local wisdom and community practices into adaptation strategies

## 🏗️ Architecture

### Agents

1. **Risk Researcher** 🔬
   - Analyzes Nigeria's climate and disaster risks
   - Synthesizes national agency bulletins and local assessments
   - Identifies hazards, exposures, and trends

2. **Vulnerability Assessor** 🏘️
   - Evaluates community vulnerabilities
   - Analyzes population, housing, health, and infrastructure risks
   - Uses NDHS data and local capacity reports

3. **Adaptation Planner** 📋
   - Designs practical disaster adaptation plans
   - Follows World Bank & Red Cross guidelines
   - Tailors solutions to local realities

4. **Disaster Risk Reporter** 📊
   - Compiles comprehensive risk assessments
   - Creates structured, action-oriented reports
   - Integrates all findings into practical recommendations

### Knowledge Sources

- **2025-SCP.pdf**: Strategic Climate Plan document with Nigerian climate policies and targets
- **user_preference.txt**: User-specific requirements and preferences for analysis focus
- **External Sources**: NiMet seasonal bulletins, NEMA disaster response reports, NDHS demographic datasets
- **Regional Data**: State-level climate assessments, local NGO reports, community surveys
- **Traditional Knowledge**: Local adaptation practices, community resilience strategies, indigenous climate wisdom

## 🛠️ Installation

### Prerequisites

- Python 3.10 or higher (but less than 3.14)
- Google API key for Gemini access

### Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd disaster_climate_riskplanner
   ```

2. **Install dependencies**
   ```bash
   pip install -e .
   ```
   
   Or using uv (recommended):
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   ```bash
   # Create a .env file or set in your shell
   export GOOGLE_API_KEY="your-google-api-key-here"
   ```

4. **Install the package**
   ```bash
   pip install -e .
   ```

## 🔑 Configuration

### Google API Key Setup

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Set the environment variable:
   ```bash
   export GOOGLE_API_KEY="your-key-here"
   ```

### Knowledge Base

Place your knowledge documents in the `knowledge/` directory:
- `2025-SCP.pdf` - Strategic Climate Plan
- `user_preference.txt` - User preferences and requirements

## 🚀 Usage

### Basic Execution

```bash
# Run the crew with default Nigerian community scenario
python -m disaster_climate_riskplanner.main

# Or use the installed command
disaster_climate_riskplanner
```

### 🌐 Streamlit Web Application

The project includes a beautiful, interactive Streamlit web interface perfect for hackathon demos and stakeholder presentations!

#### Quick Start for Streamlit App

1. **Install Dependencies**
   ```bash
   # Option 1: Use the dependency installer (recommended)
   python install_dependencies.py
   
   # Option 2: Manual installation
   pip install -r requirements.txt
   ```

2. **Set Your Google API Key**
   ```bash
   # Windows PowerShell
   $env:GOOGLE_API_KEY="your-api-key-here"
   
   # Windows Command Prompt
   set GOOGLE_API_KEY=your-api-key-here
   
   # Linux/Mac
   export GOOGLE_API_KEY="your-api-key-here"
   ```

3. **Launch the Streamlit App**
   ```bash
   # Option 1: Use the launcher script
   python run_streamlit.py
   
   # Option 2: Direct Streamlit command
   streamlit run streamlit_app.py
   
   # Option 3: Windows batch file (double-click)
   launch_app.bat
   ```

The app will automatically open in your default web browser at `http://localhost:8501`

#### 🎭 Streamlit App Features

- **🏠 Community Analysis**: Real-time AI-powered climate risk assessment
- **📊 Risk Dashboard**: Interactive visualizations and risk metrics
- **📋 Reports**: Analysis history and downloadable reports
- **🔧 Configuration**: System status and AI agent overview
- **📚 About**: Project information and use cases

#### 🎯 Hackathon Demo Scenarios

The Streamlit app comes with 4 pre-built community scenarios:
- **Rural Community (Kaduna)**: Seasonal flooding, mud brick housing
- **Urban Community (Lagos)**: Coastal flooding, aging infrastructure
- **Agricultural Community (Kano)**: Drought patterns, crop failure
- **Delta Community (Niger Delta)**: Coastal erosion, oil pollution

#### 🚀 Demo Flow (10-12 minutes)

1. **Opening (2-3 min)**: Problem statement and solution overview
2. **Live Demo (5-7 min)**: Run analysis, show results, navigate features
3. **Closing (2-3 min)**: Impact, next steps, call to action

### Example Scenarios

The system comes pre-configured with realistic Nigerian scenarios:

- **Rural Community Assessment**: Kaduna community facing seasonal flooding
- **Urban Climate Planning**: Lagos coastal communities and urban flooding
- **Regional Drought Response**: North-East communities adapting to climate change
- **Delta Erosion Control**: Niger Delta communities managing coastal erosion

### Training Mode

```bash
# Train the crew for 5 iterations and save to 'training_results.json'
python -m disaster_climate_riskplanner.main train 5 training_results.json
```

### Testing Mode

```bash
# Test the crew with 3 iterations using 'gemini-pro' for evaluation
python -m disaster_climate_riskplanner.main test 3 gemini-pro
```

### Replay Mode

```bash
# Replay from a specific task ID
python -m disaster_climate_riskplanner.main replay task_id_here
```

## 📁 Project Structure

```
disaster_climate_riskplanner/
├── knowledge/                    # Knowledge base documents
│   ├── 2025-SCP.pdf            # Nigerian Strategic Climate Plan
│   └── user_preference.txt     # User analysis preferences
├── src/
│   └── disaster_climate_riskplanner/
│       ├── config/              # Agent and task configurations
│       │   ├── agents.yaml      # AI expert profiles with Nigerian context
│       │   └── tasks.yaml      # Task definitions for climate analysis
│       ├── crew.py              # Main crew implementation with knowledge integration
│       ├── main.py              # Entry point and execution logic
│       └── tools/               # Custom tools and utilities
├── tests/                       # Test suite
├── streamlit_app.py            # Interactive web interface
├── run_streamlit.py            # Streamlit app launcher
├── launch_app.bat              # Windows batch launcher
├── fix_plotly.bat              # Quick plotly fix for Windows
├── fix_plotly_advanced.bat     # Advanced plotly fix for Windows
├── test_plotly.py              # Plotly import test script
├── debug_python_env.py         # Python environment debugger
├── demo_config.py              # Demo scenarios and sample data
├── install_dependencies.py     # Dependency installer and fixer
├── pyproject.toml              # Project configuration and dependencies
├── LOOM_PRESENTATION_SCRIPT.md # Presentation script for stakeholders
├── SETUP.md                    # Detailed setup instructions
└── README.md                   # This comprehensive guide
```

## 🔧 Customization

### Adding New Agents

1. Define the agent in `config/agents.yaml` with Nigerian context and expertise
2. Add the agent method in `crew.py` with the `@agent` decorator
3. Configure the agent's role, goal, and backstory to reflect local knowledge

### Adding New Tasks

1. Define the task in `config/tasks.yaml` with specific Nigerian challenges
2. Add the task method in `crew.py` with the `@task` decorator
3. Configure the task's description and expected output for local stakeholders

### Modifying Knowledge Sources

The system automatically handles knowledge source configuration. To add new documents:

1. Place PDF files in the `knowledge/` directory
2. Update the `get_pdf_knowledge_source()` function in `crew.py`
3. The system will automatically integrate new knowledge sources

### Regional Customization

- **Coastal Regions**: Focus on sea level rise, storm surges, and coastal erosion
- **Delta Areas**: Emphasize seasonal flooding, oil pollution impacts, and erosion control
- **Savannah Regions**: Address changing rainfall patterns and agricultural adaptation
- **Sahel Zones**: Focus on drought resilience and food security

## 🐛 Troubleshooting

### Common Issues

1. **"Invalid Knowledge Configuration: Please provide an OpenAI API key"**
   - ✅ **SOLVED**: The project is now configured to use Gemini models
   - Ensure you have set the `GOOGLE_API_KEY` environment variable
   - CrewAI will automatically use the appropriate LLM based on environment configuration

2. **PDF processing errors**
   - Ensure PDF files are in the correct `knowledge/` directory
   - Check file permissions and readability
   - **Note**: Knowledge source configuration is currently simplified to avoid path issues

3. **LLM configuration errors**
   - Verify your Google API key is valid and has Gemini access
   - Check that the `google-generativeai` package is installed
   - CrewAI 0.152.0+ automatically handles LLM configuration through environment variables

### Debug Mode

Enable verbose logging by setting `verbose=True` in the crew configuration (already enabled by default).

### Streamlit App Issues

1. **ModuleNotFoundError: No module named 'plotly'**
   ```bash
   # Step 1: Test the issue
   python test_plotly.py
   
   # Step 2: Advanced fix (Windows)
   fix_plotly_advanced.bat
   
   # Step 3: Debug your environment
   python debug_python_env.py
   
   # Step 4: Use dependency installer
   python install_dependencies.py
   
   # Alternative: Manual installation
   pip install plotly==5.17.0
   pip install streamlit==1.28.0
   pip install pandas==2.0.0
   ```

2. **Streamlit won't start**
   - Ensure you're in the project root directory
   - Check Python version (3.8+ required)
   - Try: `streamlit run streamlit_app.py --server.port 8502`

3. **Import errors in Streamlit**
   - Verify the `src/` directory structure
   - Check that all dependencies are installed
   - Run from project root: `python run_streamlit.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [CrewAI](https://github.com/joaomdmoura/crewAI) - Advanced multi-agent AI framework
- Powered by [Google Gemini](https://ai.google.dev/) - State-of-the-art AI models
- Designed for Nigerian community resilience and climate adaptation
- Informed by local expertise from NiMet, NEMA, and community leaders
- Supported by traditional knowledge and local adaptation practices

## 🎬 Presentation & Stakeholder Engagement

### Loom Presentation Script

A comprehensive presentation script is included in `LOOM_PRESENTATION_SCRIPT.md` for:
- **Stakeholder Presentations**: Government officials, NGO leaders, community representatives
- **Funding Proposals**: International donors, development agencies, private sector partners
- **Community Workshops**: Local government meetings, community engagement sessions
- **Academic Presentations**: University seminars, research conferences, policy forums

### Key Presentation Points

1. **Problem Context**: Current climate challenges across Nigeria
2. **Solution Overview**: AI-powered multi-agent approach
3. **Local Expertise**: AI agents with deep Nigerian knowledge
4. **Live Demonstration**: Real-time system operation
5. **Impact & Next Steps**: Measurable outcomes and implementation roadmap

### Target Audiences

- **Federal Government**: NEMA, Ministry of Environment, Climate Change Commission
- **State Governments**: Governors, Commissioners, Emergency Management Agencies
- **Local Governments**: Chairmen, Councilors, Community Development Officers
- **NGOs & CSOs**: Disaster response organizations, climate advocacy groups
- **International Partners**: UNDP, World Bank, Red Cross, development agencies
- **Academic Institutions**: Universities, research centers, policy think tanks

## 📞 Support

For issues and questions:
- Check the troubleshooting section above
- Review CrewAI documentation: https://docs.crewai.com/
- Open an issue in this repository

---

**Built with ❤️ for community resilience and climate adaptation**
