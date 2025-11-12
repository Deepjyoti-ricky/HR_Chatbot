# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

**Option A - Automated Setup (macOS/Linux):**
```bash
./setup.sh
```

**Option B - Manual Setup:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Add Logo File (Optional)

Place your `ECON_RGB.png` logo file in the project root directory. See `LOGO_PLACEHOLDER.md` for details.

### Step 3: Configure Snowflake Connection

This app is designed to run as a **Snowflake Native App** (Streamlit in Snowflake), where authentication is handled automatically.

**For local development**, you'll need to configure Snowflake credentials (not included for security).

### Step 4: Run the Application

**In Snowflake (Recommended):**
1. Upload `app.py` to your Snowflake Streamlit app location
2. The app will use `get_active_session()` automatically

**Locally (Development):**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📋 Pre-flight Checklist

Before running the app, ensure you have:

- [ ] Python 3.8 or higher installed
- [ ] Snowflake account with Cortex features enabled
- [ ] Access to `DATA_INNOVATION_LAB.IBS_HRM_PDL_LAB_DM.ML_MODEL` stage
- [ ] Semantic model YAML files in the Snowflake stage
- [ ] Appropriate Snowflake role permissions (read access to HR data)
- [ ] ✨ Optional: ECON_RGB.png logo file

## 🎯 Try These Sample Questions

Once the app is running, try asking:

1. **"What is the total head count for each business unit in August 2025?"**
2. **"Show me the headcount trend by division for 2025"**
3. **"What is the average annual working hours by country?"**
4. **"What is the gender distribution in the Technology division?"**

## 🐛 Troubleshooting

### "Logo file not found" Error
- Add `ECON_RGB.png` to the project root, or
- Comment out the logo section in the `show_header_and_sidebar()` function

### "No module named '_snowflake'" Error
- This app requires Snowflake's Streamlit environment
- For local testing, you may need additional Snowflake setup

### "Permission denied" on Semantic Models
- Verify your Snowflake role has read access to the stage
- Check that the semantic model paths in `app.py` match your environment

### Charts Not Displaying
- Ensure data contains both categorical and numeric columns
- Try different chart types from the dropdown

## 📚 Next Steps

- Review the full [README.md](README.md) for detailed documentation
- Customize the color scheme in `.streamlit/config.toml`
- Adjust semantic model paths in `app.py` if needed
- Configure role-based access in `roles_vs_model.yaml`

## 💡 Tips

- Use the **Chat History** in the sidebar to revisit previous queries
- Export charts and data using Streamlit's built-in download buttons
- Toggle between Data, Summary, and Chart tabs to see different views
- Use the interactive filters on charts to drill down into specific segments

## 🔒 Security Notes

- The app is read-only (no data modifications)
- All queries are logged in Snowflake
- Authentication is handled by Snowflake
- Sensitive data access is controlled via Snowflake roles

---

**Need Help?** Contact your Snowflake administrator or the Data Innovation Lab team.

