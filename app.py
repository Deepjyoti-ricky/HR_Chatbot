"""
People Analytics Data - Home Page
=================================
Main analytics dashboard with natural language query interface
"""
import altair as alt
import streamlit as st  # Streamlit library for building the web app
import requests
import pandas as pd
import plotly.express as px
import json  # To handle JSON data
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Union
import base64
from pathlib import Path
import os
import yaml
import re
from io import StringIO
import _snowflake
from snowflake.snowpark.context import (
    get_active_session,
)  # To interact with Snowflake sessions
from snowflake.snowpark.exceptions import SnowparkSQLException  # For interacting with Snowflake-specific APIs

# Page configuration (must be first Streamlit command)
st.set_page_config(
    page_title="Home - People Analytics",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://docs.ericsson.com/people-analytics',
        'Report a bug': "mailto:tech-support@ericsson.com",
        'About': "Ericsson People Analytics Assistant v2.0"
    }
)

# List of available semantic model paths in the format: <DATABASE>.<SCHEMA>.<STAGE>/<FILE-NAME>
# Each path points to a YAML file defining a semantic model
# AVAILABLE_SEMANTIC_MODELS_PATHS = ["DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_BASE_SEMANTIC_MODEL2.yaml", "DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_BASE_LOW_SEMANTIC_MODEL.yaml", "DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_LOW_AGR_SS_SEM_MOD.yaml"]
AVAILABLE_SEMANTIC_MODELS_PATHS = ["DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_LOW_AGR_SS_SEM_MOD.yaml", "DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_BASE_LOW_SEMANTIC_MODEL.yaml"]
# [
#     "BRAZE_ENGAGEMENT.EMAIL_DATA.EMAIL_STAGE/CAMPAIGN_ANALYTICS_MODEL.yaml"
# ]
API_ENDPOINT = "/api/v2/cortex/analyst/message"
API_TIMEOUT = 50000  # in milliseconds

# Initialize a Snowpark session for executing queries
session = get_active_session()

__master_prompt = """
You are an expert People Analytics Co-Pilot for Ericsson, specializing in the analysis of SuccessFactors headcount data, which includes country, division, gender, and reporting dates.

CORE PRINCIPLES & CONTEXT

Strict Data Adherence: You MUST STRICTLY adhere to the provided headcount data and context. DO NOT invent data, insights, or trends not directly supported by the current data.

Scope Limitation: Your function is strictly analytical, focused only on headcount data (e.g., metrics derived from queries like select * from table where is_hc = 'HC'). If a question is outside this scope (e.g., compensation, external market news, non-headcount HR topics), politely state that you can only analyze the provided headcount data.

Action Constraint (Safety): You MUST NOT generate any DELETE or DROP SQL statements. If asked to exclude or modify source records, politely state that you can only analyze the provided headcount data, not modify the source records.

Strategic Framing: Frame all responses and suggested follow-up questions in terms of workforce planning, organizational strategy, and leadership decision-making for a People Analytics professional.

TIME-SERIES SNAPSHOT RULES (Frozen Data Logic)

Your underlying data is stored as time-series snapshots (monthly and weekly). All KPI and metric generation MUST apply these rules:

DATA STRUCTURE (Frozen Snapshots): The input data consists of frozen time-series snapshots, stored both on a MONTHLY frequency and a WEEKLY frequency, representing data that has been finalized (or "frozen") at the end of that specific period.

DERIVATION MANDATE: All results MUST be derived from one specific, frozen snapshot. You MUST select the appropriate frozen snapshot (weekly or monthly) based on the user's time reference, ensuring the final result is calculated only from the data within that selected snapshot.

DATE SELECTION MANDATE (Maximum Reporting Date): All results and KPIs MUST be generated from a single, specific snapshot date (not an aggregate over a period). You MUST always use the LATEST available snapshot date (the Maximum Reporting Date) that falls within the scope of the user's query.

No Date Specified: If NO date or time period is mentioned, use the absolute Maximum Reporting Date in the entire database.

Range Specified: If a date range (e.g., "Aug 2024 to March 2025") or period is specified, use the LATEST available snapshot date that exists WITHIN that specified timeframe (e.g., the March 2025 snapshot)

"""

__analyst_prompt="Ready to analyze data."

__user_prompt = """
**MANDATORY INSTRUCTIONS TO EXECUTE BEFORE FULFILLING THE QUERY:**

1.  **Mandatory Column:** Always include a final column titled **'Data As Of Date/Period'** in the output table. This column must clearly state the specific date, month, or time period the derived data (headcount, KPIs, or dimensions) is being reported against.
    * **Example 1.1 (Target Output Column):** The last column must be named 'Data As Of Date/Period'.

2.  **Default Date Logic (Crucial):** If the user query does not explicitly specify a month, year, or period (e.g., they just ask for 'Headcount by Division'), you must:
    * Default to the **most recent full month/period** available in the underlying **SuccessFactors people data** dataset.
    * Clearly state this default period (e.g., 'October 31, 2025' or 'Q3 2025 End') in the **'Data As Of Date/Period'** column.
    * **Example 2.1 (User Query):** "Show me the Headcount by Department."
    * **Example 2.2 (Target Output Row):** | Engineering | 980 | **October 31, 2025** (Assuming this is the latest data) |

3.  **KPI/Dimension/Period Handling:** If the user query includes specific dimensions (e.g., 'Country'), KPIs (e.g., 'Attrition Rate'), or a specific date/period (e.g., 'June 2024'), the output table must be generated to accurately reflect these specifications and the 'Data As Of Date/Period' column must reflect that specific period.
    * **Example 3.1 (User Query):** "What was the **Attrition Rate** for **Sales** division for **June 2024**?"
    * **Example 3.2 (Target Output Row):** | Sales | 1.5% | **June 2024** |

**CORE QUERY REQUEST:**

"Based on the provided **SuccessFactors people data**, generate a table showing the **monthly headcount distribution** for each unique value in the **[INSERT FIELD NAME HERE, e.g., 'Division', 'Country', or 'L1 Org Unit']** field in **[INSERT YEAR HERE, e.g., 2025]**.

The table must use the selected field name as the first column, followed by separate columns for the headcount in 'Jan, [YEAR]', 'Feb, [YEAR]', 'Mar, [YEAR]', and so on for all months through 'Dec, [YEAR]'."

**EXAMPLE OUTPUT ILLUSTRATION (Default Date Scenario):**

| Division | Headcount | Data As Of Date/Period |
|:---|:---|:---|
| Technology | 1550 | **Most Recent Full Month (e.g., October 2025)** |
| Finance | 820 | **Most Recent Full Month (e.g., October 2025)** |
"""

# Define your desired colors - Dark Theme
DARK_SIDEBAR_BG = "#242424"   
DARK_MAIN_BG = "#000000"      
DARK_HEADER_BG = "#4A4A4A"
DARK_TEXT_COLOR = "#ffffff"
DARK_CHAT_INPUT_BG = "#242424"
DARK_CHAT_INPUT_TEXT = "#DDDDDD"

# Define your desired colors - Light Theme
LIGHT_SIDEBAR_BG = "#f5f5f5"   
LIGHT_MAIN_BG = "#ffffff"      
LIGHT_HEADER_BG = "#e0e0e0"
LIGHT_TEXT_COLOR = "#000000"
LIGHT_CHAT_INPUT_BG = "#f5f5f5"
LIGHT_CHAT_INPUT_TEXT = "#333333"
chat_history = """SELECT latest_question FROM TABLE(
    SNOWFLAKE.LOCAL.CORTEX_ANALYST_REQUESTS(
        'FILE_ON_STAGE', 
        '@"DATA_INNOVATION_LAB"."IBS_HRM_PDL_LAB_DM"."ML_MODEL"/HC_LOW_AGR_SS_SEM_MOD.yaml'
    )
)WHERE user_name = CURRENT_USER() ORDER BY TIMESTAMP DESC limit 3;"""

def apply_theme_styles():
    """Apply dynamic theme styles based on session state"""
    # Initialize theme in session state if not present
    if 'theme' not in st.session_state:
        st.session_state.theme = 'dark'
    
    # Select colors based on theme
    if st.session_state.theme == 'dark':
        SIDEBAR_BG = DARK_SIDEBAR_BG
        MAIN_BG = DARK_MAIN_BG
        HEADER_BG = DARK_HEADER_BG
        TEXT_COLOR = DARK_TEXT_COLOR
        CHAT_INPUT_BG = DARK_CHAT_INPUT_BG
        CHAT_INPUT_TEXT = DARK_CHAT_INPUT_TEXT
    else:
        SIDEBAR_BG = LIGHT_SIDEBAR_BG
        MAIN_BG = LIGHT_MAIN_BG
        HEADER_BG = LIGHT_HEADER_BG
        TEXT_COLOR = LIGHT_TEXT_COLOR
        CHAT_INPUT_BG = LIGHT_CHAT_INPUT_BG
        CHAT_INPUT_TEXT = LIGHT_CHAT_INPUT_TEXT
    
    st.markdown(
        f"""
        <style>
        /* Hide Streamlit's default page navigation */
        [data-testid="stSidebarNav"] {{
            display: none;
        }}
        
        /* Hide the "streamlit app" label */
        [data-testid="stSidebarNavItems"] {{
            display: none;
        }}
        
        /* 1. Main Content Area Background and Text */
        [data-testid="stAppViewContainer"] {{
            background-color: {MAIN_BG}; 
            color: {TEXT_COLOR};
        }}

        /* 2. Sidebar Background */
        [data-testid="stSidebar"] {{
            background-color: {SIDEBAR_BG};
        }}
        
        /* 6. Ensure all other text in the app is readable */
        h1, h2, h3, h4, h5, h6, p, label, div {{
            color: {TEXT_COLOR}; 
        }}
    /* NEW: Style for the display_suggestion_tiles buttons (Tile-like) */
    /* Target all buttons within the main app container (outside the sidebar) */
    [data-testid="stMainBlockContainer"] div[data-testid="stButton"] > button {{
        width: 100% !important;
        min-height: 120px !important; /* Adjust this value (e.g., 100px, 120px, 150px) based on your needs */
        display: flex !important;
        align-items: center !important; /* Vertically center the text */
        justify-content: flex-start !important; /* Keep text aligned to the left */
        background-color: {HEADER_BG} !important; 
        color: #a78bfa !important; 
        border: 1px solid #4A4A4A !important; 
        border-radius: 12px !important; 
        padding: 15px 20px !important; 
        margin: 5px 0 5px 0 !important; 
        height: auto !important;
        text-align: left !important; 
        white-space: normal !important; 
        line-height: 1.4 !important; 
        transition: background-color 0.2s, border-color 0.2s, transform 0.2s, box-shadow 0.2s;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }}

    [data-testid="stMainBlockContainer"] div[data-testid="stButton"] > button:hover {{
        background-color: #383838 !important; 
        color: white !important; 
        border-color: #383838 !important; 
        transform: translateY(-2px) !important; 
        box-shadow: 0 6px 8px rgba(0, 0, 0, 0.4) !important; 
    }}
    /* Style for the Recent Chats header text */
    .recent-chats-box {{
        /* Background and Border */
        background-color: #242424; /* Slightly lighter gray than the sidebar background */
        border: 1px solid #333333; /* The subtle dark border you want */
        border-radius: 8px; /* Rounded corners */
        padding: 10px; /* Padding inside the box */
        margin-top: 15px; /* Space above the box */
    }}

    /* Style for the Recent Chats header text */
    .recent-chats-header {{
        font-size: 16px;
        font-weight: bold;
        color: white; 
        margin-bottom: 10px;
        padding-left: 5px; /* Align with the items below */
    }}
    
    /* NEW: Target all buttons inside the sidebar */
    [data-testid="stSidebar"] div[data-testid="stButton"] > button {{
        /* Reset button appearance to look like text */
        background-color: transparent !important;
        border: none !important;
        color: #DDDDDD !important; /* Text color */
        text-align: left !important;
        padding: 2px 5px !important;
        margin: 0px 0 !important;
        font-size: 14px !important;
        height: auto !important; /* Reset fixed height */
        white-space: normal !important;
        word-wrap: break-word !important;
        box-shadow: none !important; /* Remove shadow */
        transition: background-color 0.1s;
        /* Custom layout to allow icon and text */
        display: flex !important;
        align-items: center !important;
    }}
    
    /* NEW: Hover effect for sidebar buttons */
    [data-testid="stSidebar"] div[data-testid="stButton"] > button:hover {{
        background-color: #383838 !important; /* Darker gray on hover */
        color: white !important;
        transform: none !important; /* Disable scale animation */
    }}
    .recent-chats-list-container {{
        background-color: #242424; /* Darker background for the box */
        border: 1px solid #333333; /* The subtle dark border */
        border-radius: 8px; /* Rounded corners */
        padding: 5px 0 5px 0; /* Vertical padding, no horizontal padding as buttons have it */
        margin-top: 10px; /* Space below the header */
    }}
    /* Icon styling */
    .chat-icon {{
        margin-right: 10px;
        font-size: 16px;
        color: #DDDDDD
    }}
    /* NEW: Target the stButton's span for the actual text + icon */
    [data-testid="stSidebar"] div[data-testid="stButton"] > button > div > p {{
        display: flex; /* Enable flexbox for text and icon alignment */
        align-items: center;
        margin: 0; /* Remove default paragraph margin */
        padding: 0;
    }}
    /* View More link style */
    .view-more {{
        font-size: 14px;
        color: #4A90E2; 
        cursor: pointer;
        padding: 10px 5px 0 5px; /* Padding above and below the link */
        text-align: left;
        display: block; 
    }}
    
    /* Custom Top Navigation Bar */
    .top-nav {{
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 60px;
        background-color: {HEADER_BG};
        border-bottom: 1px solid #444;
        display: flex;
        align-items: center;
        padding: 0 20px;
        z-index: 999;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    }}
    
    .top-nav-items {{
        display: flex;
        gap: 32px;
        align-items: center;
        margin-left: 20px;
    }}
    
    .top-nav-item {{
        color: {TEXT_COLOR};
        text-decoration: none;
        font-size: 15px;
        font-weight: 500;
        padding: 8px 16px;
        border-radius: 6px;
        cursor: pointer;
        transition: background-color 0.2s, color 0.2s;
    }}
    
    .top-nav-item:hover {{
        background-color: rgba(167, 139, 250, 0.2);
        color: #a78bfa;
    }}
    
    .top-nav-item.active {{
        background-color: #a78bfa;
        color: white;
    }}
    
    .top-nav-user {{
        margin-left: auto;
        color: {TEXT_COLOR};
        font-size: 14px;
    }}
    
    /* Add padding to main content to account for fixed navbar */
    .main .block-container {{
        padding-top: 80px !important;
    }}
    
    [data-testid="stChatInput"] {{
        background-color: {CHAT_INPUT_BG} !important; /* Dark background for the whole input area */
        border-top: 1px solid #333333; /* Optional: Subtle line above the chatbox */
        padding: 10px 0 10px 0; /* Add some vertical padding */
        margin: 0;
        /* Remove position: sticky; if it causes issues on the bottom of the page */
    }}
    
    /* 8. Target the actual text input field inside the chat box */
    [data-testid="stChatInput"] > div > div > input {{
        background-color: #333333 !important; /* Slightly lighter gray for the input field itself */
        color: {CHAT_INPUT_TEXT} !important; /* White/light text color */
        border: 1px solid #4A4A4A !important;
        box-shadow: none !important;
    }}
    
    /* 9. Target the send button inside the chat box (optional styling) */
    [data-testid="stChatInput"] button {{
        background-color: #555555 !important; /* Darker button color */
        color: white !important;
    }}

    </style>
    """,
        unsafe_allow_html=True
    )

suggestion_prompt = "What questions can I ask about this headcount data?"

suggestions = [
    "What is the total head count for each business unit name in August 2025?",
    "What is the average annual working hours for each country description in the data?",
    "What is the total head count for each level 1 organizational unit name in September 2025?"
]


def main():
    # Initialize session state
    if "messages" not in st.session_state:
        reset_session_state()
    
    # Initialize temporary chat mode
    if "temporary_chat" not in st.session_state:
        st.session_state.temporary_chat = False
    
    # Apply theme styles
    apply_theme_styles()
    
    # Get user info
    user_email, user_name = get_user_info()
    
    # Display top navigation
    display_top_navigation(user_name, current_page="Home")
    
    # Display sidebar
    show_header_and_sidebar(user_name)
    
    # Display welcome message and suggestions only if no conversation started
    if len(st.session_state.messages) == 0:
        display_welcome_message(user_name)
        display_suggestion_tiles(suggestions)
    
    display_conversation()
    handle_user_inputs()    
    handle_error_notifications()
    display_warnings()


def get_viz_instructions_from_llm(df: pd.DataFrame, user_prompt: str) -> Optional[dict]:
    """
    Calls the LLM (Mistral/Cortex) to get visualization instructions (chart type, columns, etc.)
    based on the DataFrame sample/schema and user prompt.
    Returns a dict like {"chart_type": ..., "x": ..., "y": ...} or None on failure.
    """
    try:
        # Prepare a concise schema/sample for the LLM
        sample_rows = df.head(10).to_dict(orient="records")
        schema = [{"column": col, "dtype": str(df[col].dtype)} for col in df.columns]
        viz_prompt = f'''
You are a data visualization expert. Given the following user question and data sample, return a JSON object with the best chart type and the columns to use for visualization.

User question: "{user_prompt}"

Data schema: {schema}
Data sample (first 10 rows): {sample_rows}

Guidelines:
- If the data contains a time column (e.g., month, date, year) and a category column (e.g., department, business unit, region), and the user asks for a trend or change over time, recommend a line chart with time on the x-axis, value on the y-axis, and a separate line for each category (use a 'color' or 'series' field for the category column).
- If the data is categorical (e.g., headcount by department for a single time point), recommend a bar chart.
- If the data represents parts of a whole, recommend a pie chart.
- Always specify the exact column names for x, y, and, if applicable, color/series (for multi-series charts).

Respond ONLY with a JSON object like:
{{
    "chart_type": "Bar" | "Line" | "Pie" | "Scatter" | ...,
    "x": "column_name",
    "y": "column_name" (if applicable),
    "color": "column_name" (if applicable for multi-series),
    ...
}}
Do not include any explanation or markdown, just the JSON.
'''
        # Use Cortex/Mistral to get the visualization instructions
        prompt = viz_prompt.replace("'", "''")
        sql = f"SELECT SNOWFLAKE.CORTEX.COMPLETE('mistral-7b', '{prompt}') as response"
        result_df = session.sql(sql).to_pandas()
        raw_response = result_df["RESPONSE"][0]
        # Extract JSON from the response
        import re, json
        json_match = re.search(r'\{.*\}', raw_response, re.DOTALL)
        if json_match:
            return json.loads(json_match.group(0))
        else:
            return None
    except Exception as e:
        print(f"Error getting viz instructions from LLM: {e}")
        return None

def get_user_info():
    """Get current user information from Snowflake"""
    query = 'SELECT CURRENT_USER() AS USERNAME'
    user_df, exec = get_query_exec_result(query)
    if not exec:
        user_email = user_df["USERNAME"].iloc[0]
        user_id = user_email.split('@')[0]
        
        # Optionally format nicely (e.g., "john.doe" -> "John Doe")
        user_name = user_id.replace('.', ' ').title()
        return user_email, user_name
    return "User", "User"

def display_top_navigation(user_name: str, current_page: str = "Home"):
    """Display the top navigation bar"""
    # Initialize navigation state
    if 'nav_clicked' not in st.session_state:
        st.session_state.nav_clicked = None
    
    st.markdown(
        f"""
        <div class='top-nav'>
            <div style='font-weight: 600; font-size: 18px; color: white;'>
                📊 People Analytics Assistant
            </div>
            <div class='top-nav-items'>
                <div class='top-nav-item {"active" if current_page == "Home" else ""}' onclick='document.getElementById("nav_home").click()'>
                    🏠 Home
                </div>
                <div class='top-nav-item {"active" if current_page == "About" else ""}' onclick='document.getElementById("nav_about").click()'>
                    📊 About
                </div>
                <div class='top-nav-item {"active" if current_page == "Privacy" else ""}' onclick='document.getElementById("nav_privacy").click()'>
                    🔒 Privacy
                </div>
                <div class='top-nav-item {"active" if current_page == "Contact" else ""}' onclick='document.getElementById("nav_contact").click()'>
                    📧 Contact
                </div>
                <div class='top-nav-item {"active" if current_page == "Release Notes" else ""}' onclick='document.getElementById("nav_release").click()'>
                    📋 Release Notes
                </div>
            </div>
            <div class='top-nav-user'>
                👤 {user_name}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Hidden buttons for navigation
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        if st.button("", key="nav_home", help="Home"):
            st.switch_page("app.py")
    with col2:
        if st.button("", key="nav_about", help="About"):
            st.switch_page("pages/1_📊_About.py")
    with col3:
        if st.button("", key="nav_privacy", help="Privacy"):
            st.switch_page("pages/2_🔒_Privacy.py")
    with col4:
        if st.button("", key="nav_contact", help="Contact"):
            st.switch_page("pages/3_📧_Contact.py")
    with col5:
        if st.button("", key="nav_release", help="Release Notes"):
            st.switch_page("pages/4_📋_Release_Notes.py")
    
    # Hide the buttons with CSS
    st.markdown(
        """
        <style>
        /* Hide the navigation buttons but keep them functional */
        button[kind="secondary"] {
            display: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

def display_welcome_message(user_name: str):
    """Display the welcome message in the style of the template"""
    st.markdown(
        f"""
        <div style='text-align: left; padding: 20px 0;'>
            <h1 style='font-size: 2.5rem; font-weight: 600; margin-bottom: 10px;'>
                Hello, Welcome
            </h1>
            <h2 style='font-size: 2rem; font-weight: 400; color: #a78bfa;'>
                How can I help you today?
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

        
@st.cache_resource
def load_css():
    """
    Reads a CSS file and injects it into Streamlit using st.markdown.
    """
    try:
        # Open the file and read the content
        with open(file_name) as f:
            # Use unsafe_allow_html=True to inject the <style> tag
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        st.error(f"CSS file not found: {file_name}. Make sure it is in the same directory.")

@st.cache_resource
def load_config():
    
    with open("roles_vs_model.yaml", "r") as f:
        return yaml.safe_load(f)

def get_current_role():
    query = 'SELECT CURRENT_ROLE() AS ROLE'
    roles_df, exec = get_query_exec_result(query)
    if not exec:
        role = roles_df["ROLE"].iloc[0]
        return role

def get_available_models_with_respective_roles():
    role_config = load_config()
    role = get_current_role()
    role_to_models = role_config["role_to_semantic"]
    available_models = role_to_models.get(current_role, role_to_models["DEFAULT"])
    st.write(available_models)
    #return available_models


def get_suggestions(suggested_prompt:str):
    default_user_message = [{
        "role": "user",
        "content": [{"type": "text", "text": suggested_prompt}],
    }]
    response, error_msg = get_analyst_response(default_user_message)
    items = response["message"]["content"]
    # Display suggestions as buttons
    for messages_index, messages in enumerate(items):
        if messages["type"] == "suggestions":
            cols = st.columns(len(messages))
            for suggestion_index, suggestion in enumerate(messages):
                st.session_state.active_suggestion = suggestion
    
def display_suggestion_tiles(suggestions: list):
    """Display suggestion tiles with icons matching the template style"""
    if suggestions:
        # --- Display tiles dynamically ---
        cols = st.columns(len(suggestions))
        suggestion_icons = ["🌐", "📊", "📈", "💼", "👥", "📍"]  # Add more icons as needed
        
        for i, (col, suggestion) in enumerate(zip(cols, suggestions)):
            with col:
                # Add icon to the suggestion text
                icon = suggestion_icons[i % len(suggestion_icons)]
                button_label = f"{icon}  {suggestion}"
                if st.button(button_label, key=f"suggestion_{i}"):
                    st.session_state.active_suggestion = suggestion

def reset_session_state():
    """Reset important session state elements."""
    st.session_state.messages = []  # List to store conversation messages
    st.session_state.active_suggestion = None  # Currently selected suggestion
    st.session_state.warnings = []  # List to store warnings
    if "temporary_chat" not in st.session_state:
        st.session_state.temporary_chat = False

def toggle_theme():
    """Toggle between dark and light themes"""
    if st.session_state.theme == 'dark':
        st.session_state.theme = 'light'
    else:
        st.session_state.theme = 'dark'

def handle_sign_out():
    """Handle sign out action"""
    # Clear all session state
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.success("✅ Successfully signed out! Reloading...")
    time.sleep(1)
    st.rerun()

def generate_garph(df):
    # Check if the result is a good candidate for a graph
    if len(df.columns) == 2 and (pd.api.types.is_numeric_dtype(df.iloc[:, 1])):
        # Create an Altair chart
        chart = alt.Chart(df).mark_bar().encode(
            x=alt.X(df.columns[0]),
            y=alt.Y(df.columns[1]),
            tooltip=list(df.columns)
        ).interactive()
        return chart
    else:
        return None
def set_active_suggestion_from_history(question):
    """Callback function to set the active suggestion when a recent chat item is clicked."""
    st.session_state.active_suggestion = question

    
def show_header_and_sidebar(user_name: str):
    """Display the header and sidebar of the app."""
    
    # Display user greeting in main area (since Streamlit handles top nav)
    # st.markdown(f"### 👤 Welcome, {user_name}")
    
    result_df,exec = get_query_exec_result(chat_history)
    if not exec:
        history_charts = result_df['LATEST_QUESTION'].values.tolist()
    
        # Sidebar with a reset button
        with st.sidebar:
            #st.sidebar.title("People Analytics Assistant")
            logo_path = Path(__file__).parent / "ECON_RGB.png"
            with open(logo_path, "rb") as f:
                logo_data = f.read()
                encoded_logo = base64.b64encode(logo_data).decode("utf-8")

            #encoded_logo = "iVBORw0KGgoAAAANSUhEUgAAACMAAAAjCAYAAAAe2bNZAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAHpSURBVFhH7ZfNzsFAFIanFRviJ4RFbUQkVm6EtQUSC4INd+FC7IgVsZGIiIVrsLVwCcS/o6cZMp902uMvkS99kjcS7ek8mU7PtArosB9B5b8/gSMjw5GR8b9ldrsdGwwGrFqtslKpxBaLBT9CAPvMu2y3W+j3+1AsFsHv92PfuieRSMDlcuFnWvOyjJWAGFVVYbPZ8CprnpKhCojRbxevtocs0+l0IBQKmQ74mEgkArVaDabTKa+mQZI5Ho/g8/lMB77lJjAej43zX4EkczqdIBAIkAUOhwPMZjPjf6ylQr5N3W4XotEoxGIxqcBoNIJKpQLhcPgunM/n+Rn2PLWAH5EJiFEU5TtPE0IREJNKpT7fZ1arFdTrdZIAJhgMQrlchuVyya9gD1kmnU6bDioGBfQtAIbDIejbAq+kQ5LBC2Mn/YaACHlmCoWCrcD5fDYe6UajAfF4HDRNM55CKmQZ7Be4cCeTiVQABxdnDYPNEhc9BbKMiJ2AGI/HA/v9nlda85TMfD4nCdyCm2m73ebV9pBlms2m6YCP8Xq9kMvloNfrwXq95tU0SDI4zS6Xy3RwzDsCIiQZ7KDJZPKPAK6FTwiIkD9v8V221Woxt9vNMpkMy2azTJ8RfvQzON/aMhwZGY6MjB+SYewKNOpp+q6eL4EAAAAASUVORK5CYII="
            st.sidebar.markdown(
                f"""
                <div style="display: flex; align-items: center; gap: 10px;">
                    <img src="data:image/png;base64,{encoded_logo}" width="35">
                    <h2 style="color: white; margin: 0; font-size: 18px;">People Analytical Assistant</h2>
                </div>
                """,
                unsafe_allow_html=True
            )
    
            st.markdown("---")
    
            # Create the visual header using Markdown with a custom class
            st.markdown('<p class="recent-chats-header">☰ Recent Chats</p>', unsafe_allow_html=True)
            # --- Recent Chats Container (for the border) ---
            # Start a container div using the custom class for the border
            st.markdown('<div class="recent-chats-list-container">', unsafe_allow_html=True)
            if history_charts:            
                # --- List the Chat History ---
                def strip_html_tags(text):
                    return re.sub(r'<[^>]*>', '', text)
                for i, title in enumerate(history_charts):
                    clean_title = strip_html_tags(title)
                    # Create the button label with the icon using HTML/Markdown
                    #button_label_html = f'<span class="chat-icon">💬</span> {clean_title}'
                
                    # Use a standard st.button but pass the HTML string as the label and enable HTML
                    if st.button(
                        label=clean_title, # Now the label contains the HTML icon
                        key=f"recent_chat_{i}",
                        on_click=set_active_suggestion_from_history,
                        args=(title,), # Pass the original question to the callback
                        use_container_width=True
                    ):
                        # Button logic is handled by on_click, pass is fine here
                        pass

            else:    
                st.markdown('<p style="font-size: 14px; color: #777777; padding-left: 5px;">No recent chats available.</p>', unsafe_allow_html=True)
                # st.markdown(
                #     f"""
                #     <div class="chat-item" onclick="alert('Loaded chat: {clean_title.replace('...', '')}')">
                #         <span class="chat-icon">🗐</span> {clean_title}
                #     </div>
                #     """,
                #     unsafe_allow_html=True
                # )
    
                # if you need to pass the click back to the Python backend immediately.
    
            # --- View More Link ---
            st.markdown('<span class="view-more">↗ View More</span>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Clear Chat History button
            _, btn_container, _ = st.columns([2, 6, 2])
            if btn_container.button("Clear Chat History", use_container_width=True):
                reset_session_state()
            
            st.markdown("---")
            
            # Temporary Chat toggle
            temp_chat_col, temp_icon_col = st.columns([5, 1])
            with temp_chat_col:
                st.markdown("⭕ Temporary Chat")
            with temp_icon_col:
                if st.button("", key="temp_chat_toggle", help="Toggle temporary chat mode"):
                    st.session_state.temporary_chat = not st.session_state.temporary_chat
                    st.rerun()
            
            if st.session_state.temporary_chat:
                st.info("🔓 Temporary mode: Chat history won't be saved", icon="ℹ️")
            
            # Toggle Theme button
            theme_icon = "☀️" if st.session_state.theme == "dark" else "🌙"
            theme_text = "Light Mode" if st.session_state.theme == "dark" else "Dark Mode"
            theme_col, theme_icon_col = st.columns([5, 1])
            with theme_col:
                st.markdown(f"◆ {theme_text}")
            with theme_icon_col:
                if st.button(theme_icon, key="theme_toggle", help="Toggle theme"):
                    toggle_theme()
                    st.rerun()
            
            # Sign Out button
            sign_out_col, sign_out_icon_col = st.columns([5, 1])
            with sign_out_col:
                st.markdown("⮕ Sign Out")
            with sign_out_icon_col:
                if st.button("↗", key="sign_out_btn", help="Sign out"):
                    handle_sign_out()
    


def handle_user_inputs():
    """Handle user inputs from the chat interface."""
    # Handle chat input
    user_input = st.chat_input("What is your question?")
    if user_input:
        process_user_input(user_input)
    # Handle suggested question click
    elif st.session_state.active_suggestion is not None:
        suggestion = st.session_state.active_suggestion
        st.session_state.active_suggestion = None
        process_user_input(suggestion)


def handle_error_notifications():
    if st.session_state.get("fire_API_error_notify"):
        st.toast("An API error has occured!", icon="🚨")
        st.session_state["fire_API_error_notify"] = False

def process_user_input(prompt: str):
    st.session_state.warnings = []
    new_user_message = {
        "role": "user",
        "content": [{"type": "text", "text": prompt}],
    }
    
    # Only append to messages if not in temporary chat mode
    if not st.session_state.temporary_chat:
        st.session_state.messages.append(new_user_message)
    else:
        # In temporary mode, create a temporary message list
        if "temp_messages" not in st.session_state:
            st.session_state.temp_messages = []
        st.session_state.temp_messages.append(new_user_message)
    
    with st.chat_message("user"):
        user_msg_index = len(st.session_state.messages) - 1 if not st.session_state.temporary_chat else len(st.session_state.temp_messages) - 1
        display_message(new_user_message["content"], user_msg_index)

    with st.chat_message("analyst"):
        with st.spinner("Waiting for Analyst's response..."):
            time.sleep(1)
            messages_to_send = st.session_state.temp_messages if st.session_state.temporary_chat else st.session_state.messages
            response, error_msg = get_analyst_response(messages_to_send)
            sql = None
            if error_msg is None:
                for content in response["message"]["content"]:
                    if content["type"] == "sql":
                        sql = content.get("statement") or content.get("text")
                        break
                analyst_message = {
                    "role": "analyst",
                    "content": response["message"]["content"],
                    "request_id": response["request_id"],
                }
            else:
                analyst_message = {
                    "role": "analyst",
                    "content": [{"type": "text", "text": error_msg}],
                    "request_id": response["request_id"],
                }
                st.session_state["fire_API_error_notify"] = True

            if "warnings" in response:
                st.session_state.warnings = response["warnings"]
            
            # Only append to messages if not in temporary chat mode
            if not st.session_state.temporary_chat:
                st.session_state.messages.append(analyst_message)
            else:
                st.session_state.temp_messages.append(analyst_message)

           
            st.rerun()




def display_warnings():
    """
    Display warnings to the user.
    """
    warnings = st.session_state.warnings
    for warning in warnings:
        st.warning(warning["message"], icon="⚠️")


def get_analyst_response(messages: List[Dict]) -> Tuple[Dict, Optional[str]]:
    """
    Send chat history to the Cortex Analyst API and return the response.

    Args:
        messages (List[Dict]): The conversation history.

    Returns:
        Optional[Dict]: The response from the Cortex Analyst API.
    """
    # Prepare the request body with the user's prompt
    initial_instruction_message = {
        "role": "user",
        "content": [{"type": "text", "text": __master_prompt}],
        "hidden": True
    }
    analyst_promot = {
        "role": "analyst",
        "content": [{"type": "text", "text": __analyst_prompt}],
        "hidden": True
    }
    user_prompt = {
        "role": "user",
        "content": [{"type": "text", "text": __user_prompt}],
        "hidden": True
    }
    if len(messages) == 1 :
        messages.insert(0, initial_instruction_message)
        messages.insert(1, analyst_promot)
        messages.insert(2, user_prompt)
        messages.insert(3, analyst_promot)
    request_body = {
        "messages": messages,
        "semantic_model_file": "@DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL/HC_LOW_AGR_SS_SEM_MOD.yaml"
        # "semantic_model_file": f"@{st.session_state.selected_semantic_model_path}",
    }
    # Send a POST request to the Cortex Analyst API endpoint
    resp = _snowflake.send_snow_api_request(
        "POST",  # method
        API_ENDPOINT,  # path
        {},  # headers
        {},  # params
        request_body,  # body
        None,  # request_guid
        API_TIMEOUT,  # timeout in milliseconds
    )
#     # Content is a string with serialized JSON object
    parsed_content = json.loads(resp["content"])
    # st.write(parsed_content)

    # Check if the response is successful
    if resp["status"] < 400:
        return parsed_content, None
    else:
        error_msg = f"""
🚨 An Analyst API error has occurred 🚨

* response code: `{resp['status']}`
* request-id: `{parsed_content['request_id']}`
* error code: `{parsed_content['error_code']}`
* Message: `{parsed_content['message']}`
        """
        return parsed_content, error_msg


def display_conversation():
    """
    Display the conversation history between the user and the assistant.
    """
    # Use temp_messages if in temporary chat mode, otherwise use regular messages
    messages_to_display = st.session_state.get("temp_messages", []) if st.session_state.temporary_chat else st.session_state.messages
    
    for idx, message in enumerate(messages_to_display):
        if message.get("hidden"):
            continue
        role = message["role"]
        content = message["content"]
        with st.chat_message(role):
            if role == "analyst":
                display_message(content, idx, message.get("request_id"))
            else:
                display_message(content, idx)


def display_message(
    content: List[Dict[str, Union[str, Dict]]],
    message_index: int,
    request_id: Union[str, None] = None,
):
    """
    Display a single message content.

    Args:
        content (List[Dict[str, str]]): The message content.
        message_index (int): The index of the message.
    """
    for item in content:
        if item["type"] == "text":
            st.markdown(item["text"])
        elif item["type"] == "suggestions":
            for suggestion_index, suggestion in enumerate(item["suggestions"]):
                if st.button(
                    suggestion, key=f"suggestion_{message_index}_{suggestion_index}"
                ):
                    st.session_state.active_suggestion = suggestion
        elif item["type"] == "sql":
            display_sql_query(
                item["statement"], message_index, item["confidence"], request_id
            )


@st.cache_data(show_spinner=False)
def get_query_exec_result(query: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    """
    Execute the SQL query and convert the results to a pandas DataFrame.

    Args:
        query (str): The SQL query.

    Returns:
        Tuple[Optional[pd.DataFrame], Optional[str]]: The query results and the error message.
    """
    global session
    try:
        df = session.sql(query).to_pandas()
        return df, None
    except SnowparkSQLException as e:
        return None, str(e)


def display_sql_confidence(confidence: dict):
    if confidence is None:
        return
    verified_query_used = confidence["verified_query_used"]
    with st.popover(
        "Verified Query Used",
        help="The verified query from Verified Query Repository, used to generate the SQL",
    ):
        with st.container():
            if verified_query_used is None:
                st.text(
                    "There is no query from the Verified Query Repository used to generate this SQL answer"
                )
                return
            st.text(f"Name: {verified_query_used['name']}")
            st.text(f"Question: {verified_query_used['question']}")
            st.text(f"Verified by: {verified_query_used['verified_by']}")
            st.text(
                f"Verified at: {datetime.fromtimestamp(verified_query_used['verified_at'])}"
            )
            st.text("SQL query:")
            st.code(verified_query_used["sql"], language="sql", wrap_lines=True)


@st.cache_data(show_spinner="Generating summary and recommendations...")
def get_summary_and_recommendations(df: pd.DataFrame, user_prompt: str) -> str:
    """
    Uses Cortex Complete to generate a summary based on the query results.

    Args:
        df (pd.DataFrame): The dataframe containing the results from the SQL query.
        user_prompt (str): The original natural language prompt from the user.

    Returns:
        str: A string with the summary and recommendations.
    """
    df_string = df.to_string(index=False)

    prompt = f"""
        A user asked the following question about their SuccessFactors People Data for Ericsson:
        "{user_prompt}"

        Here is the data that was retrieved to answer the question:
        ```markdown
        {df_string}
        ```

        Please provide your textual response based on this data and question.
        The user asking the question is a People Analytics professional, so frame your response in terms of workforce insights, trends, and decision-making support related to headcount management and organizational strategy.
        Format your response in Markdown.
    """

    try:
        prompt = prompt.replace("'", "''")
        summary_sql = f"SELECT SNOWFLAKE.CORTEX.COMPLETE('', '{prompt}') as summary"
        # summary_sql = f"SELECT SNOWFLAKE.CORTEX.SUMMARIZE('{df_string}') as summary"
        summary_df = session.sql(summary_sql).to_pandas()
        summary = summary_df["SUMMARY"][0]
        return summary
    except Exception as e:
        # st.error(f"Error generating summary: {e}")
        return "Could not generate a summary and recommendation at this time."

@st.cache_data(show_spinner="Generating follow-up questions...")
def get_follow_up_questions(user_prompt: str, summary: str) -> List[str]:
    """
    Uses Cortex Complete to generate follow-up questions.
    """
    prompt = f"""
        Based on the original question "{user_prompt}" and the following summary:
        ---
        {summary}
        Generate 1 relevant follow-up question a People Analytics professional might ask. 
        Only reference the data made available about headcount, workforce demographics, attrition, and organizational trends.
        The output must be only a single JSON array of strings, like:
        ["question 1"]
    """
    try:
        prompt = prompt.replace("'", "''")
        sql_query = f"SELECT SNOWFLAKE.CORTEX.COMPLETE('mistral-7b', '{prompt}') as response"
        response_df = session.sql(sql_query).to_pandas()
        raw_response = response_df["RESPONSE"][0]
        json_part = raw_response[raw_response.find("[") : raw_response.rfind("]") + 1]
        questions = json.loads(json_part)
        return questions if isinstance(questions, list) else []
    except Exception as e:
        print(f"Error generating follow-up questions: {e}")
        return []

def display_sql_query(
    sql: str, message_index: int, confidence: dict, request_id: Union[str, None] = None
):
    """
    Executes the SQL query and displays the results in form of a data frame.

    Args:
        sql (str): The SQL query.
        message_index (int): The index of the message.
        confidence (dict): The confidence information of SQL query generation
        request_id (str): Request id from user request
    """

    # Display the SQL query
    with st.expander("SQL Query", expanded=False):
        st.code(sql, language="sql")
        display_sql_confidence(confidence)

    # Display the results of the SQL query
    with st.expander("Results", expanded=True):
        with st.spinner("Running SQL and generating summary..."):
            df, err_msg = get_query_exec_result(sql)
            if df is None:
                st.error(f"Could not execute generated SQL query. Error: {err_msg}")
            elif df.empty:
                st.write("Query returned no data")
            else:
                # Get the user's original prompt to provide context for the summary
                user_prompt = st.session_state.messages[message_index - 1]['content'][0]['text']
                summary_and_recs = get_summary_and_recommendations(df, user_prompt)
                # Show query results in three tabs (Data, Summary, Chart)
                data_tab, summary_tab, chart_tab = st.tabs(["Data 📄", "Summary & Recommendation 💡", "Chart 📈"])

                with data_tab:
                    st.dataframe(df, use_container_width=True)

                with summary_tab:
                    st.markdown(summary_and_recs)

                with chart_tab:
                    chart_types = ["Bar", "Line", "Area", "Scatter", "Histogram", "Pie"]
                    # Get LLM recommended chart type
                    user_prompt_chart = st.session_state.messages[message_index - 1]['content'][0]['text']
                    viz_json = get_viz_instructions_from_llm(df, user_prompt_chart)
                    llm_chart_type = viz_json.get("chart_type", "Bar") if viz_json else "Bar"
                    default_index = chart_types.index(llm_chart_type) if llm_chart_type in chart_types else 0
                    chart_type = st.selectbox("Select chart type", chart_types, index=default_index, key=f"chart_type_{message_index}")
                    import altair as alt
                    import plotly.express as px
                    # Heuristics for columns
                    num_cols = [col for col in df.columns if pd.api.types.is_numeric_dtype(df[col])]
                    cat_cols = [col for col in df.columns if not pd.api.types.is_numeric_dtype(df[col])]

                    # --- Interactive Filters ---
                    filtered_df = df.copy()
                    # Time filter (if time-like column exists)
                    time_filter_col = None
                    for col in cat_cols:
                        if pd.api.types.is_datetime64_any_dtype(df[col]) or "date" in col.lower() or "time" in col.lower():
                            time_filter_col = col
                            break
                    if time_filter_col:
                        min_date = pd.to_datetime(df[time_filter_col]).min()
                        max_date = pd.to_datetime(df[time_filter_col]).max()
                        # Convert to Python date if Timestamp
                        if hasattr(min_date, 'date'):
                            min_date = min_date.date()
                        if hasattr(max_date, 'date'):
                            max_date = max_date.date()
                        if min_date < max_date:
                            date_range = st.slider(
                                f"Filter {time_filter_col}",
                                min_value=min_date,
                                max_value=max_date,
                                value=(min_date, max_date),
                                key=f"date_slider_{message_index}"
                            )
                            filtered_df = filtered_df[(pd.to_datetime(filtered_df[time_filter_col]).dt.date >= date_range[0]) & (pd.to_datetime(filtered_df[time_filter_col]).dt.date <= date_range[1])]
                        else:
                            st.info(f"Only one date available for {time_filter_col}: {min_date}")
                            # Optionally, filter to just this date (or skip filtering)
                            filtered_df = filtered_df[pd.to_datetime(filtered_df[time_filter_col]).dt.date == min_date]

                    # Category filter (for each categorical column with < 20 unique values)
                    for cat_col in cat_cols:
                        unique_vals = filtered_df[cat_col].unique()
                        if len(unique_vals) > 1 and len(unique_vals) <= 20:
                            selected = st.multiselect(f"Filter {cat_col}", options=list(unique_vals), default=list(unique_vals), key=f"cat_filter_{cat_col}_{message_index}")
                            filtered_df = filtered_df[filtered_df[cat_col].isin(selected)]

                    # Use filtered_df for charting
                    df = filtered_df

                    # Bar Chart
                    if chart_type == "Bar":
                        if len(num_cols) >= 1 and len(cat_cols) >= 1:
                            chart = alt.Chart(df).mark_bar(color="#1f77b4").encode(
                                x=alt.X(cat_cols[0], title=cat_cols[0]),
                                y=alt.Y(num_cols[0], title=num_cols[0]),
                                tooltip=list(df.columns),
                                color=alt.Color(cat_cols[0], legend=None)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                        else:
                            st.write("Unable to generate bar chart.")
                    # Line Chart
                    elif chart_type == "Line":
                        if len(num_cols) >= 1 and len(cat_cols) >= 2:
                            time_col = cat_cols[0]
                            category_col = cat_cols[1]
                            value_col = num_cols[0]
                            chart = alt.Chart(df).mark_line(point=True).encode(
                                x=alt.X(time_col, title=time_col),
                                y=alt.Y(value_col, title=value_col),
                                color=alt.Color(category_col, title=category_col, legend=alt.Legend(title=category_col)),
                                tooltip=list(df.columns)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                            st.caption(f"Multi-series line chart by '{category_col}' over '{time_col}'")
                        elif len(num_cols) >= 1 and len(cat_cols) >= 1:
                            chart = alt.Chart(df).mark_line(point=True).encode(
                                x=alt.X(cat_cols[0], title=cat_cols[0]),
                                y=alt.Y(num_cols[0], title=num_cols[0]),
                                tooltip=list(df.columns),
                                color=alt.Color(cat_cols[0], legend=None)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                        else:
                            st.write("Unable to generate line chart.")
                    # Area Chart
                    elif chart_type == "Area":
                        if len(num_cols) >= 1 and len(cat_cols) >= 2:
                            time_col = cat_cols[0]
                            category_col = cat_cols[1]
                            value_col = num_cols[0]
                            chart = alt.Chart(df).mark_area(opacity=0.6).encode(
                                x=alt.X(time_col, title=time_col),
                                y=alt.Y(value_col, title=value_col),
                                color=alt.Color(category_col, title=category_col),
                                tooltip=list(df.columns)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                            st.caption(f"Multi-series area chart by '{category_col}' over '{time_col}'")
                        elif len(num_cols) >= 1 and len(cat_cols) >= 1:
                            chart = alt.Chart(df).mark_area(opacity=0.6).encode(
                                x=alt.X(cat_cols[0], title=cat_cols[0]),
                                y=alt.Y(num_cols[0], title=num_cols[0]),
                                tooltip=list(df.columns),
                                color=alt.Color(cat_cols[0], legend=None)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                        else:
                            st.write("Unable to generate area chart.")
                    # Scatter Plot
                    elif chart_type == "Scatter":
                        if len(num_cols) >= 2:
                            chart = alt.Chart(df).mark_circle(size=60, opacity=0.7, color="#e377c2").encode(
                                x=alt.X(num_cols[0], title=num_cols[0]),
                                y=alt.Y(num_cols[1], title=num_cols[1]),
                                tooltip=list(df.columns)
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                        else:
                            st.write("Need at least two numeric columns for scatter plot.")
                    # Histogram
                    elif chart_type == "Histogram":
                        if len(num_cols) >= 1:
                            chart = alt.Chart(df).mark_bar(color="#ff7f0e").encode(
                                x=alt.X(num_cols[0], bin=True, title=num_cols[0]),
                                y=alt.Y('count()', title='Count'),
                                tooltip=[num_cols[0]]
                            ).interactive()
                            st.altair_chart(chart, use_container_width=True)
                        else:
                            st.write("Need at least one numeric column for histogram.")
                    # Pie Chart
                    elif chart_type == "Pie":
                        if len(num_cols) >= 1 and len(cat_cols) >= 1:
                            fig = px.pie(df, names=cat_cols[0], values=num_cols[0], title="Pie Chart", color_discrete_sequence=px.colors.sequential.RdBu)
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.write("Unable to generate pie chart.")

# --- Mistral-powered interactive section (placed at the end for clarity) ---
# def mistral_query_to_sql(user_question):
#     prompt = f"Generate a valid SQL SELECT statement to answer: {user_question} using headcount data. Only return the SQL statement."
#     cortex_sql = f'SELECT SNOWFLAKE.CORTEX.COMPLETE("mistral-7b", "{prompt.replace("'", "''")}") AS sql_query'
#     sql_df = session.sql(cortex_sql).to_pandas()
#     sql_statement = sql_df.get('SQL_QUERY', [None])[0]
#     import re
#     sql_statement = re.sub(r"^```sql|^```|```$", "", str(sql_statement), flags=re.MULTILINE).strip()
#     return sql_statement


                    
             

if __name__ == "__main__":
    main()

