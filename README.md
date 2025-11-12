# Ericsson HR Analytics - People Analytics Dashboard

A Streamlit-based People Analytics dashboard for Ericsson that integrates with Snowflake and uses Cortex Analyst for natural language to SQL query generation.

## Features

- 🤖 **Natural Language Queries**: Ask questions in plain English about HR data
- 📊 **Interactive Visualizations**: Multiple chart types (Bar, Line, Area, Scatter, Pie, Histogram)
- 💡 **AI-Powered Insights**: Automatic summary and recommendations using Cortex LLM
- 📈 **Real-time Analytics**: Query SuccessFactors headcount data with semantic models
- 🎨 **Modern Dark UI**: Professional dark theme with custom styling
- 💬 **Chat Interface**: Conversational interface with chat history
- 🔍 **Smart Filters**: Interactive date and category filters for visualizations

## Prerequisites

- Python 3.8 or higher
- Snowflake account with Cortex features enabled
- Access to Ericsson SuccessFactors data in Snowflake
- Snowflake role with appropriate permissions

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure you have the Ericsson logo file (`ECON_RGB.png`) in the project directory

## Configuration

### Snowflake Setup

The application expects the following Snowflake resources:

1. **Semantic Model Files**: Located in Snowflake stages
   - Default path: `DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_LOW_AGR_SS_SEM_MOD.yaml`
   - Alternative: `DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_BASE_LOW_SEMANTIC_MODEL.yaml`

2. **Required Snowflake Features**:
   - Cortex Analyst API
   - Cortex Complete (for LLM summaries)
   - Snowpark session

### Optional Configuration Files

Create `roles_vs_model.yaml` for role-based model access (optional):
```yaml
role_to_semantic:
  HR_ANALYST:
    - "DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_LOW_AGR_SS_SEM_MOD.yaml"
  DEFAULT:
    - "DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_BASE_LOW_SEMANTIC_MODEL.yaml"
```

## Running the Application

### Local Development

```bash
streamlit run app.py
```

### Snowflake Native App (Streamlit in Snowflake)

Deploy the `app.py` file to your Snowflake Streamlit app location.

## Usage

1. **Ask Questions**: Use the chat input to ask questions about headcount data
   - Example: "What is the total head count for each business unit in August 2025?"
   
2. **View Results**: Results are displayed in three tabs:
   - **Data**: Raw query results in table format
   - **Summary**: AI-generated insights and recommendations
   - **Chart**: Interactive visualizations with smart defaults

3. **Explore Visualizations**:
   - Select different chart types
   - Apply interactive filters
   - Hover for detailed tooltips

4. **Review Chat History**: Access recent queries from the sidebar

## Key Features Explained

### Prompt Engineering

The application uses sophisticated prompt engineering to:
- Enforce time-series snapshot logic (frozen monthly/weekly data)
- Include "Data As Of Date/Period" column in all outputs
- Frame responses for People Analytics professionals
- Prevent destructive SQL operations (DELETE, DROP)

### Visualization Intelligence

The app uses LLM to automatically:
- Detect the best chart type for your query
- Identify time-series vs categorical data
- Configure multi-series line charts for trends
- Apply appropriate filters

### Cortex Analyst Integration

- Converts natural language to SQL using semantic models
- Validates queries against verified query repository
- Provides confidence scores and query provenance

## Troubleshooting

### Common Issues

1. **Logo not found**: Ensure `ECON_RGB.png` is in the same directory as `app.py`

2. **Snowflake connection errors**: Verify your Snowflake credentials and permissions

3. **Semantic model not found**: Check that the stage path exists and you have read permissions

4. **LLM errors**: Ensure Cortex features are enabled in your Snowflake account

## Security Notes

- The application enforces read-only operations (no DELETE/DROP statements)
- All queries are logged for audit purposes
- User authentication is handled by Snowflake

## Support

For issues related to:
- **Data access**: Contact your Snowflake administrator
- **Semantic models**: Contact the Data Innovation Lab team
- **Application bugs**: File an issue in the project repository

## License

Internal use only - Ericsson proprietary

