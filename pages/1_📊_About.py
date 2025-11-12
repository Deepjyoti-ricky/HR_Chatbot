"""
About Page - Ericsson HR Analytics
"""
import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path to import common utilities
sys.path.append(str(Path(__file__).parent.parent))

# Page configuration
st.set_page_config(
    page_title="About - People Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import theme function and navigation from main app
try:
    from app import apply_theme_styles, display_top_navigation, get_user_info
    apply_theme_styles()
    
    # Get user info and display navigation
    user_email, user_name = get_user_info()
    display_top_navigation(user_name, current_page="About")
except Exception as e:
    st.error(f"Error loading shared components: {e}")

# Page content
st.title("📊 About Ericsson People Analytics")

st.markdown("""
## Overview

Welcome to the **Ericsson People Analytics Assistant** - your intelligent companion for workforce data analysis and insights.

### 🎯 Purpose

This application is designed to empower People Analytics professionals, HR leaders, and business stakeholders with:

- **Natural Language Queries**: Ask questions about headcount data in plain English
- **AI-Powered Insights**: Receive intelligent summaries and recommendations
- **Interactive Visualizations**: Explore data through dynamic charts and graphs
- **Real-Time Analysis**: Query live SuccessFactors data directly from Snowflake

---

## 🚀 Key Features

### 1. Natural Language to SQL
Ask questions like "What is the headcount by division?" and our AI-powered Cortex Analyst translates your query into optimized SQL, executes it, and presents the results.

### 2. Smart Visualizations
The app automatically suggests the best chart type for your data:
- 📊 Bar charts for categorical comparisons
- 📈 Line charts for trends over time
- 🥧 Pie charts for distributions
- 📉 Scatter plots for correlations

### 3. AI Summaries & Recommendations
Every query result includes:
- Executive summary of findings
- Key insights and trends
- Strategic recommendations
- Follow-up question suggestions

### 4. Temporary Chat Mode
Test queries without cluttering your history - perfect for:
- Exploring new questions
- Training sessions
- Sensitive data analysis

### 5. Theme Toggle
Switch between dark and light modes for comfortable viewing in any environment.

---

## 🏢 Data Sources

### SuccessFactors Integration
- **Live Data**: Real-time connection to SuccessFactors people data
- **Historical Snapshots**: Monthly and weekly frozen snapshots
- **Comprehensive Coverage**: Headcount, demographics, organizational structure

### Data Dimensions
- **Geographic**: Country, region, location
- **Organizational**: Division, business unit, department, L1-L5 org hierarchy
- **Demographic**: Gender, age group, employee type
- **Temporal**: Monthly/weekly reporting periods

---

## 🔒 Security & Governance

### Role-Based Access Control
Access to semantic models and data is controlled by Snowflake roles:
- **HR_ANALYST**: Full access to all models
- **PEOPLE_ANALYTICS**: Access to aggregated models
- **MANAGER**: Limited access to departmental data

### Data Privacy
- Read-only operations (no data modifications)
- Audit trail via Snowflake logging
- Compliance with data governance policies
- Secure Snowflake authentication

### Safety Features
- Blocked DELETE and DROP statements
- Query validation against semantic models
- Verified query repository for common questions

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Visualization** | Altair, Plotly |
| **Data Platform** | Snowflake |
| **AI/LLM** | Snowflake Cortex (Mistral) |
| **Language** | Python 3.8+ |
| **Data Processing** | Pandas, Snowpark |
| **Semantic Layer** | YAML-based models |

---

## 📈 Use Cases

### Workforce Planning
- Analyze headcount trends and projections
- Identify growth areas and optimization opportunities
- Support budget planning and resource allocation

### Organizational Analysis
- Understand organizational structure and spans of control
- Analyze reporting relationships
- Track organizational changes over time

### Diversity & Inclusion
- Monitor workforce demographics
- Track diversity metrics
- Identify gaps and opportunities

### Strategic Insights
- Answer ad-hoc leadership questions
- Support data-driven decision making
- Provide evidence for strategic initiatives

---

## 👥 Who Should Use This App?

### Primary Users
- **People Analytics Professionals**: Deep analysis and reporting
- **HR Business Partners**: Department-level insights
- **HR Leaders**: Strategic workforce planning
- **Business Leaders**: Organizational understanding

### Skill Level
- **No technical skills required**: Natural language interface
- **No SQL knowledge needed**: AI handles query generation
- **No data science expertise required**: Automated insights

---

## 📚 Getting Started

### Quick Start (3 Steps)
1. **Click a suggestion tile** to see an example query
2. **Review the results** in the Data, Summary, and Chart tabs
3. **Ask your own question** in the chat input

### Best Practices
- Start with broad questions, then drill down
- Use specific time periods for trend analysis
- Leverage the "Summary" tab for executive insights
- Enable Temporary Chat for exploratory analysis

---

## 🆘 Support & Help

### Getting Help
- **In-App Suggestions**: Click suggestion tiles for common queries
- **Documentation**: Review the README and guides
- **Technical Support**: Contact your Snowflake administrator
- **Data Access Issues**: Contact the Data Innovation Lab team

### Common Questions
- **Q: Why can't I see certain data?**  
  A: Data access is controlled by your Snowflake role. Contact your admin for permissions.

- **Q: How fresh is the data?**  
  A: Data is updated monthly/weekly based on SuccessFactors sync schedules.

- **Q: Can I export results?**  
  A: Yes, use the download button in the data table view.

---

## 🔄 Version Information

- **Current Version**: 2.0
- **Last Updated**: November 2025
- **Status**: Production Ready ✅

### Recent Updates (v2.0)
- ✨ Added dark/light theme toggle
- 🔓 Temporary chat mode
- 🚪 Sign out functionality
- 👋 Redesigned welcome message
- 🎨 Icon-enhanced suggestion tiles
- 📑 Multipage layout

---

## 📞 Contact & Feedback

### Report Issues
If you encounter bugs or issues, please contact:
- **Technical Issues**: Snowflake administrator
- **Data Issues**: Data Innovation Lab
- **Feature Requests**: People Analytics team

### Provide Feedback
We welcome your feedback to improve the app:
- What features would you like to see?
- What questions do you commonly ask?
- How can we make the experience better?

---

## 🎓 Training & Resources

### Available Resources
- **Quickstart Guide**: 5-minute setup guide
- **User Interface Guide**: Visual reference with screenshots
- **New Features Guide**: Latest feature documentation
- **Video Tutorials**: Coming soon!

### Training Sessions
Contact the People Analytics team to schedule:
- New user onboarding
- Advanced features training
- Custom use case workshops

---

## 🌟 Acknowledgments

Built with ❤️ by the Data Innovation Lab team using:
- Snowflake Cortex AI
- Streamlit framework
- Open source visualization libraries

Special thanks to all the HR professionals who provided feedback and use cases!

---

## 📜 Terms of Use

- **Internal Use Only**: This app is for Ericsson employees only
- **Data Confidentiality**: Do not share screenshots or data externally
- **Appropriate Use**: Use for business purposes only
- **Compliance**: Follow all Ericsson data policies

---

**Ready to explore your workforce data? Head back to the Home page to get started!**
""")

# Sidebar info
with st.sidebar:
    st.info("👈 Use the sidebar navigation to explore other sections")
    
    st.markdown("---")
    
    st.markdown("### Quick Links")
    st.markdown("- [Privacy Policy](Privacy)")
    st.markdown("- [Contact Us](Contact)")
    st.markdown("- [Release Notes](Release_Notes)")

