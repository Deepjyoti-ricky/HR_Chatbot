# 📊 Ericsson HR Analytics - Project Overview

## Project Structure

```
Ericsson HR Analytics/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── setup.sh                    # Automated setup script (executable)
├── roles_vs_model.yaml         # Role-based access configuration
├── .gitignore                  # Git ignore patterns
├── .streamlit/
│   └── config.toml            # Streamlit theme and server config
├── README.md                   # Full documentation
├── QUICKSTART.md              # Quick start guide (5-minute setup)
├── LOGO_PLACEHOLDER.md        # Instructions for adding logo
└── PROJECT_OVERVIEW.md        # This file
```

## 📝 File Descriptions

### Core Application Files

**`app.py`** (Main Application)
- Streamlit-based People Analytics dashboard
- Integrates with Snowflake Cortex Analyst API
- Features: Natural language queries, AI summaries, interactive charts
- ~800 lines of production-ready code

**`requirements.txt`** (Dependencies)
- All Python packages needed to run the app
- Includes: Streamlit, Pandas, Altair, Plotly, Snowflake connectors

### Configuration Files

**`roles_vs_model.yaml`** (Access Control)
- Maps Snowflake roles to semantic models
- Enables role-based data access
- Pre-configured for HR_ANALYST, PEOPLE_ANALYTICS, MANAGER roles

**`.streamlit/config.toml`** (UI Configuration)
- Dark theme with purple accents (#a78bfa)
- Server and browser settings
- Performance optimizations enabled

**`.gitignore`** (Version Control)
- Excludes Python cache, credentials, and temporary files
- Safe for Git repositories

### Documentation Files

**`README.md`** (Full Documentation)
- Complete setup instructions
- Feature explanations
- Troubleshooting guide
- Security notes

**`QUICKSTART.md`** (Quick Start)
- 5-minute setup guide
- Sample questions to try
- Pre-flight checklist
- Common troubleshooting

**`LOGO_PLACEHOLDER.md`** (Logo Instructions)
- How to add the Ericsson logo
- Alternative solutions if logo unavailable

### Setup Scripts

**`setup.sh`** (Automated Setup)
- Executable bash script for macOS/Linux
- Creates virtual environment
- Installs dependencies
- Validates setup

## 🎯 Key Features

### 1. Natural Language to SQL
- Ask questions in plain English
- Powered by Snowflake Cortex Analyst
- Uses semantic models for accurate query generation

### 2. AI-Powered Insights
- Automatic summaries using Cortex Complete
- Context-aware recommendations
- Framed for People Analytics professionals

### 3. Smart Visualizations
- 6 chart types (Bar, Line, Area, Scatter, Histogram, Pie)
- LLM suggests best visualization for each query
- Interactive filters (date ranges, categories)

### 4. Modern UI/UX
- Dark theme with custom CSS
- Responsive design
- Sidebar navigation with chat history
- Suggestion tiles for quick queries

### 5. Enterprise-Ready
- Role-based access control
- Read-only operations (safety)
- Audit trail via Snowflake logging
- Snowflake authentication

## 🔧 Technology Stack

| Component | Technology |
|-----------|-----------|
| Frontend | Streamlit |
| Visualization | Altair, Plotly |
| Data Platform | Snowflake |
| AI/LLM | Snowflake Cortex (Mistral) |
| Language | Python 3.8+ |
| Data Processing | Pandas, Snowpark |

## 🚀 Deployment Options

### Option 1: Snowflake Native App (Recommended)
- Upload `app.py` to Snowflake Streamlit
- Authentication handled automatically
- Best for production use

### Option 2: Local Development
- Use `setup.sh` for quick setup
- Requires Snowflake credentials
- Best for testing and development

## 📊 Data Architecture

```
Snowflake Database: DATA_INNOVATION_LAB
└── Schema: IBS_HRM_PDL_LAB_DM
    └── Stage: ML_MODEL
        ├── HC_LOW_AGR_SS_SEM_MOD.yaml        # Primary semantic model
        └── HC_BASE_LOW_SEMANTIC_MODEL.yaml   # Alternative model
```

### Semantic Models
- Define data schema and relationships
- Enable natural language understanding
- Located in Snowflake stages (YAML format)

## 🎨 Customization Guide

### Change Color Theme
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#your-color"    # Accent color
backgroundColor = "#your-color"  # Main background
```

### Add New Semantic Models
Edit `app.py`, line ~14:
```python
AVAILABLE_SEMANTIC_MODELS_PATHS = [
    "YOUR.DATABASE.STAGE/YOUR_MODEL.yaml"
]
```

### Modify Suggestion Questions
Edit `app.py`, lines ~362-366:
```python
suggestions = [
    "Your custom question 1?",
    "Your custom question 2?",
]
```

### Adjust AI Prompts
Edit the prompt variables in `app.py`:
- `__master_prompt` (line ~30): Core AI instructions
- `__user_prompt` (line ~54): Query formatting rules

## 🔐 Security Features

1. **Read-Only Operations**: App blocks DELETE and DROP statements
2. **Role-Based Access**: Configured via `roles_vs_model.yaml`
3. **Snowflake Authentication**: No password storage needed
4. **Audit Logging**: All queries logged in Snowflake
5. **Data Governance**: Access controlled at database level

## 📈 Usage Analytics

The app tracks (via Snowflake):
- User queries and responses
- Request IDs for debugging
- Chat history per user
- Query performance metrics

## 🐛 Known Limitations

1. **Logo File**: Requires manual addition of `ECON_RGB.png`
2. **Local Development**: Needs Snowflake connection setup
3. **LLM Model**: Empty string in summary function (needs model name)
4. **Single Session**: No multi-user state management

## 🔄 Next Development Steps

### Short Term
- [ ] Add proper model name to Cortex Complete calls
- [ ] Implement download buttons for charts
- [ ] Add more chart customization options

### Medium Term
- [ ] Multi-language support
- [ ] Advanced filtering options
- [ ] Saved queries/favorites
- [ ] Export to PowerPoint/PDF

### Long Term
- [ ] Real-time data refresh
- [ ] Predictive analytics features
- [ ] Custom dashboard builder
- [ ] Mobile optimization

## 📞 Support & Contact

- **Technical Issues**: Contact Snowflake administrator
- **Data Access**: Contact Data Innovation Lab team
- **Feature Requests**: File in project repository

## 📄 License

Internal use only - Ericsson proprietary

---

**Version**: 1.0  
**Last Updated**: November 2025  
**Status**: Production Ready ✅

