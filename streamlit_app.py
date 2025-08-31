import streamlit as st
import os
import sys
import json
import time
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.append(str(Path(__file__).parent / "src"))

# Load .env if present so users can store keys there (e.g. GEMINI_API_KEY)
# Try to use python-dotenv if available, otherwise ignore silently
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
except Exception:
    # dotenv not installed or failed to load; continue using os.environ
    pass

# Normalize available API keys so the app and downstream libraries see the
# same effective key. Priority (first found): GOOGLE_API_KEY, GEMINI_API_KEY,
# OPENAI_API_KEY. Map GEMINI -> GOOGLE and also populate OPENAI_API_KEY when
# missing so litellm/OpenAI-based clients don't error out.
def _normalize_api_keys():
    # Find any existing key values
    google = os.getenv('GOOGLE_API_KEY')
    gemini = os.getenv('GEMINI_API_KEY')
    openai = os.getenv('OPENAI_API_KEY')

    # If GEMINI is present but GOOGLE isn't, prefer GEMINI and set GOOGLE
    if gemini and not google:
        os.environ['GOOGLE_API_KEY'] = gemini
        google = gemini

    # Ensure OPENAI_API_KEY exists (some libs expect this var). Don't overwrite
    # if user explicitly set OPENAI_API_KEY.
    if google and not openai:
        os.environ['OPENAI_API_KEY'] = google

# Run normalization at import time so subsequent imports see the vars
_normalize_api_keys()

try:
    from disaster_climate_riskplanner.crew import DisasterClimateRiskplanner
except ImportError as e:
    st.error(f"Import error: {e}")
    st.info("Please ensure you're running this from the project root directory")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="🌍 Disaster Climate Risk Planner",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .stButton > button {
        width: 100%;
        border-radius: 20px;
        height: 3rem;
        font-size: 1.1rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'is_analyzing' not in st.session_state:
    st.session_state.is_analyzing = False
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []
if 'google_api_key' not in st.session_state:
    st.session_state.google_api_key = None

def check_api_key():
    """Check if Google API key is set"""
    # Check environment variable first
    api_key = os.getenv('GOOGLE_API_KEY')
    
    # If not in environment, check session state
    # Only use session_state value if it exists and is a non-empty string
    if not api_key and st.session_state.get('google_api_key'):
        api_key = st.session_state.get('google_api_key')
        # Set it in environment for this session (only if still truthy)
        if api_key:
            os.environ['GOOGLE_API_KEY'] = str(api_key)
    
    if not api_key:
        return False, "Google API key not found. Please set GOOGLE_API_KEY environment variable or use the input field below.", None
    return True, "API key found!", api_key

def create_sample_data():
    """Create sample data for visualization"""
    # Sample climate data for Nigerian regions
    regions = ['North Central', 'North East', 'North West', 'South East', 'South South', 'South West']
    rainfall = [800, 600, 500, 1200, 1500, 1400]
    temperature = [28, 32, 35, 26, 25, 27]
    risk_level = [0.6, 0.8, 0.9, 0.4, 0.7, 0.5]
    
    return pd.DataFrame({
        'Region': regions,
        'Annual Rainfall (mm)': rainfall,
        'Average Temperature (°C)': temperature,
        'Risk Level': risk_level
    })

def create_risk_visualization():
    """Create risk assessment visualization"""
    df = create_sample_data()
    
    fig = px.scatter(
        df, 
        x='Annual Rainfall (mm)', 
        y='Average Temperature (°C)',
        size='Risk Level',
        color='Region',
        title='Climate Risk Assessment by Nigerian Region',
        size_max=20,
        hover_data=['Risk Level']
    )
    
    fig.update_layout(
        title_x=0.5,
        title_font_size=20,
        height=500
    )
    
    return fig

def create_timeline_chart():
    """Create implementation timeline chart"""
    phases = ['Phase 1: Assessment', 'Phase 2: Planning', 'Phase 3: Implementation', 'Phase 4: Monitoring']
    duration = [2, 3, 12, 6]
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
    
    fig = go.Figure(data=[
        go.Bar(
            x=phases,
            y=duration,
            marker_color=colors,
            text=[f'{d} months' for d in duration],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title='Implementation Timeline',
        title_x=0.5,
        xaxis_title='Implementation Phases',
        yaxis_title='Duration (months)',
        height=400,
        showlegend=False
    )
    
    return fig

def run_analysis(community_description, current_year):
    """Run the disaster climate risk analysis"""
    try:
        inputs = {
            'topic': community_description,
            'current_year': str(current_year)
        }
        
        # Initialize the crew
        crew = DisasterClimateRiskplanner().crew()
        
        # Run the analysis
        result = crew.kickoff(inputs=inputs)
        
        return result
    except Exception as e:
        st.error(f"Analysis failed: {str(e)}")
        return None

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🌍 Disaster Climate Risk Planner</h1>
        <p>AI-Powered Climate Risk Analysis for Nigerian Communities</p>
        <p><em>Built with CrewAI & Google Gemini</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Configuration")
        
        # API Key Input Section
        st.subheader("🔑 Google API Key")
        
        # Check if API key is already set in environment
        api_status, api_message, api_key_value = check_api_key()
        
        if api_status:
            st.success("✅ " + api_message)
            # Show a masked version of the API key
            if api_key_value:
                masked_key = api_key_value[:8] + "..." + api_key_value[-4:] if len(api_key_value) > 12 else "***"
                st.info(f"Current API key: {masked_key}")
        else:
            st.error("❌ " + api_message)
            
            # API Key Input Field
            api_key_input = st.text_input(
                "Enter your Google API Key:",
                type="password",
                placeholder="AIzaSyC...",
                help="Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)"
            )
            
            if api_key_input and api_key_input.strip():
                # Basic validation - Google API keys typically start with "AIza"
                if not api_key_input.strip().startswith("AIza"):
                    st.warning("⚠️ This doesn't look like a valid Google API key. Google API keys typically start with 'AIza'")
                    st.info("Please double-check your key from Google AI Studio")
                else:
                    # Set the API key in session state
                    st.session_state['google_api_key'] = api_key_input.strip()
                    st.success("✅ API key set successfully!")
                    
                    # Update the environment variable for this session
                    os.environ['GOOGLE_API_KEY'] = api_key_input.strip()
                    
                    # Recheck API status
                    api_status = True
                    
                    # Show what's now available
                    st.balloons()
                    st.info("🎉 You can now use all AI features! Try running an analysis.")
                    
                    # Rerun to refresh the sidebar
                    st.rerun()
            elif api_key_input:
                st.warning("⚠️ API key cannot be empty. Please enter a valid key.")
            else:
                st.warning("⚠️ Please enter your Google API key to use AI features")
        
        st.divider()
        
        # API Key Help Section
        if not api_status:
            with st.expander("ℹ️ How to get your Google API Key"):
                st.markdown("""
                **Step 1: Visit Google AI Studio**
                - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
                - Sign in with your Google account
                
                **Step 2: Create API Key**
                - Click "Create API Key"
                - Copy the generated key (starts with 'AIzaSyC...')
                
                **Step 3: Use in App**
                - Paste the key in the input field above
                - The key will be stored securely for this session
                
                **Note:** API keys are free for reasonable usage. Keep your key private!
                """)
        
        st.header("📊 Quick Stats")
        st.metric("Regions Covered", "6")
        st.metric("AI Agents", "4")
        st.metric("Analysis Types", "3")
        
        st.divider()
        
        st.header("🚀 Features")
        st.markdown("""
        - 🔬 Risk Research
        - 🏘️ Vulnerability Assessment  
        - 📋 Adaptation Planning
        - 📊 Risk Reporting
        """)
    
    # Main content
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🏠 Community Analysis", 
        "📊 Risk Dashboard", 
        "📋 Reports", 
        "🔧 Configuration",
        "📚 About"
    ])
    
    # Tab 1: Community Analysis
    with tab1:
        st.header("🏠 Community Risk Analysis")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Community Description")
            community_description = st.text_area(
                "Describe your community and its climate challenges:",
                value="We are a rural community near Kaduna with about 15,000 people. We face seasonal flooding during the rainy season, and many houses are built from mud bricks. We don't have a local hospital, only a small clinic, and no early warning system. Can you analyze our climate and disaster risks and suggest adaptation measures?",
                height=150,
                help="Provide details about your community size, location, current challenges, and specific concerns."
            )
            
            current_year = st.number_input(
                "Current Year:",
                min_value=2020,
                max_value=2030,
                value=datetime.now().year
            )
            
            if st.button("🚀 Run Analysis", type="primary"):
                if not api_status:
                    st.error("❌ Google API key required!")
                    st.info("""
                    **To run AI analysis, you need to:**
                    1. **Get a Google API key** from [Google AI Studio](https://makersuite.google.com/app/apikey)
                    2. **Enter it in the sidebar** under "🔑 Google API Key"
                    3. **Click 'Run Analysis' again**
                    
                    The API key is free and will enable all AI features!
                    """)
                else:
                    st.session_state.is_analyzing = True
                    
                    with st.spinner("🤖 AI Agents are analyzing your community..."):
                        progress_bar = st.progress(0)
                        status_text = st.empty()
                        
                        # Simulate progress
                        for i in range(4):
                            progress_bar.progress((i + 1) * 25)
                            if i == 0:
                                status_text.text("🔬 Risk Researcher analyzing climate data...")
                            elif i == 1:
                                status_text.text("🏘️ Vulnerability Assessor evaluating community risks...")
                            elif i == 2:
                                status_text.text("📋 Adaptation Planner designing strategies...")
                            elif i == 3:
                                status_text.text("📊 Risk Reporter compiling final report...")
                            time.sleep(1)
                        
                        # Run actual analysis
                        result = run_analysis(community_description, current_year)
                        
                        if result:
                            st.session_state.analysis_results = result
                            st.session_state.analysis_history.append({
                                'timestamp': datetime.now(),
                                'description': community_description,
                                'result': result
                            })
                            st.success("✅ Analysis completed successfully!")
                        else:
                            st.error("❌ Analysis failed. Please check the logs.")
                        
                        st.session_state.is_analyzing = False
                        progress_bar.empty()
                        status_text.empty()
        
        with col2:
            st.subheader("📋 Quick Templates")
            st.markdown("""
            **Rural Community:**
            - Seasonal flooding
            - Mud brick housing
            - Limited healthcare
            
            **Urban Community:**
            - Coastal flooding
            - High population density
            - Infrastructure challenges
            
            **Agricultural Community:**
            - Drought patterns
            - Crop failures
            - Water scarcity
            """)
        
        # Display results
        if st.session_state.analysis_results:
            st.divider()
            st.subheader("📊 Analysis Results")
            
            # Try to parse the result
            try:
                if hasattr(st.session_state.analysis_results, 'raw'):
                    result_text = st.session_state.analysis_results.raw
                else:
                    result_text = str(st.session_state.analysis_results)
                
                st.markdown("### 🔍 Detailed Analysis")
                st.markdown(result_text)
                
                # Download button
                st.download_button(
                    label="📥 Download Report",
                    data=result_text,
                    file_name=f"climate_risk_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown"
                )
                
            except Exception as e:
                st.error(f"Error displaying results: {e}")
                st.info("Raw result data:")
                st.json(st.session_state.analysis_results)
    
    # Tab 2: Risk Dashboard
    with tab2:
        st.header("📊 Risk Assessment Dashboard")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌍 Regional Climate Risks")
            risk_fig = create_risk_visualization()
            st.plotly_chart(risk_fig, use_container_width=True)
        
        with col2:
            st.subheader("⏱️ Implementation Timeline")
            timeline_fig = create_timeline_chart()
            st.plotly_chart(timeline_fig, use_container_width=True)
        
        # Risk metrics
        st.subheader("📈 Risk Metrics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Flood Risk", "High", "↗️ +15%")
        with col2:
            st.metric("Drought Risk", "Medium", "→ 0%")
        with col3:
            st.metric("Temperature Rise", "2.1°C", "↗️ +0.3°C")
        with col4:
            st.metric("Adaptation Score", "65%", "↗️ +8%")
        
        # Risk matrix
        st.subheader("🎯 Risk Matrix")
        risk_data = {
            'Risk Type': ['Flooding', 'Drought', 'Heat Waves', 'Erosion', 'Disease'],
            'Probability': [0.8, 0.6, 0.7, 0.5, 0.4],
            'Impact': [0.9, 0.8, 0.6, 0.7, 0.5],
            'Risk Level': ['High', 'Medium', 'Medium', 'Medium', 'Low']
        }
        
        risk_df = pd.DataFrame(risk_data)
        st.dataframe(risk_df, use_container_width=True)
    
    # Tab 3: Reports
    with tab3:
        st.header("📋 Analysis Reports")
        
        if st.session_state.analysis_history:
            st.subheader("📚 Analysis History")
            
            for i, analysis in enumerate(reversed(st.session_state.analysis_history)):
                with st.expander(f"Analysis {len(st.session_state.analysis_history) - i} - {analysis['timestamp'].strftime('%Y-%m-%d %H:%M')}"):
                    st.markdown(f"**Community Description:** {analysis['description']}")
                    st.markdown(f"**Timestamp:** {analysis['timestamp']}")
                    
                    if hasattr(analysis['result'], 'raw'):
                        st.markdown("**Results:**")
                        st.markdown(analysis['result'].raw)
                    else:
                        st.markdown("**Results:**")
                        st.json(analysis['result'])
        else:
            st.info("No analysis reports yet. Run your first analysis to see results here!")
    
    # Tab 4: Configuration
    with tab4:
        st.header("🔧 System Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🤖 AI Agent Configuration")
            st.markdown("""
            **Risk Researcher Agent:**
            - Expertise: Climate data analysis
            - Knowledge: Nigerian climate patterns
            - Tools: PDF analysis, data synthesis
            
            **Vulnerability Assessor Agent:**
            - Expertise: Community risk evaluation
            - Knowledge: Population demographics
            - Tools: Vulnerability mapping
            
            **Adaptation Planner Agent:**
            - Expertise: Strategy development
            - Knowledge: Best practices
            - Tools: Planning frameworks
            
            **Disaster Risk Reporter Agent:**
            - Expertise: Report compilation
            - Knowledge: Stakeholder communication
            - Tools: Report generation
            """)
        
        with col2:
            st.subheader("📁 Knowledge Sources")
            knowledge_dir = Path("knowledge")
            if knowledge_dir.exists():
                st.success("✅ Knowledge directory found")
                for file in knowledge_dir.glob("*"):
                    st.markdown(f"- 📄 {file.name}")
            else:
                st.warning("⚠️ Knowledge directory not found")
            
            st.subheader("🔑 API Configuration")
            if api_status:
                st.success("✅ Google API key configured")
            else:
                st.error("❌ Google API key missing")
                st.info("Set GOOGLE_API_KEY environment variable")
    
    # Tab 5: About
    with tab5:
        st.header("📚 About Disaster Climate Risk Planner")
        
        st.markdown("""
        ## 🌍 Project Overview
        
        The Disaster Climate Risk Planner is an intelligent crew of AI agents that work together to:
        - **Analyze climate and disaster risks** using local reports and global data
        - **Assess community vulnerabilities** based on population, housing, health, and infrastructure
        - **Plan adaptation strategies** tailored to local realities
        - **Generate comprehensive reports** for local leaders, NGOs, and governments
        
        ## 🏗️ Architecture
        
        ### AI Agents
        1. **Risk Researcher** 🔬 - Analyzes Nigeria's climate and disaster risks
        2. **Vulnerability Assessor** 🏘️ - Evaluates community vulnerabilities
        3. **Adaptation Planner** 📋 - Designs practical disaster adaptation plans
        4. **Disaster Risk Reporter** 📊 - Compiles comprehensive risk assessments
        
        ## 🛠️ Technology Stack
        
        - **CrewAI**: Advanced multi-agent AI framework
        - **Google Gemini**: State-of-the-art AI models
        - **Streamlit**: Interactive web interface
        - **Python**: Core programming language
        
        ## 🎯 Use Cases
        
        - Rural community flood risk assessment
        - Urban climate adaptation planning
        - Agricultural drought response strategies
        - Coastal erosion management plans
        
        ## 🤝 Contributing
        
        This project is designed for hackathons and community resilience initiatives.
        Built with ❤️ for Nigerian communities and climate adaptation.
        """)
        
        st.divider()
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**🔬 Research**")
            st.markdown("Climate data analysis and risk identification")
        with col2:
            st.markdown("**🏘️ Assessment**")
            st.markdown("Community vulnerability evaluation")
        with col3:
            st.markdown("**📋 Planning**")
            st.markdown("Adaptation strategy development")

if __name__ == "__main__":
    main()
