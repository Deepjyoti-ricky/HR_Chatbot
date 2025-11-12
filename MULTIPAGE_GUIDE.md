# 📑 Multipage Layout Guide

## 🎉 Your App is Now Multipage!

The Ericsson People Analytics Assistant has been converted to a **Streamlit multipage application** with organized navigation and dedicated pages for different sections.

---

## 📁 New Project Structure

```
Ericsson HR Analytics/
├── app.py                              # 🏠 Home Page (Main Analytics)
├── pages/                              # 📑 Additional Pages
│   ├── 1_📊_About.py                   # About page
│   ├── 2_🔒_Privacy.py                 # Privacy policy
│   ├── 3_📧_Contact.py                 # Contact & support
│   └── 4_📋_Release_Notes.py           # Release notes
├── requirements.txt
├── setup.sh
├── roles_vs_model.yaml
└── .streamlit/
    └── config.toml
```

---

## 🧭 Navigation Overview

### Automatic Sidebar Navigation

Streamlit automatically creates navigation in the sidebar:

```
┌─────────────────────────┐
│ 🏠 Home                 │  ← Main analytics (app.py)
├─────────────────────────┤
│ Pages:                  │
│  📊 About               │  ← About page
│  🔒 Privacy             │  ← Privacy policy
│  📧 Contact             │  ← Contact & support
│  📋 Release Notes       │  ← Release notes
└─────────────────────────┘
```

### How It Works

1. **Main Page:** `app.py` is the home page (analytics dashboard)
2. **Additional Pages:** Files in `pages/` directory become navigation items
3. **Ordering:** Number prefixes control order (1_, 2_, 3_, etc.)
4. **Icons:** Emoji in filenames become page icons
5. **Names:** Remaining filename becomes page title

---

## 🏠 Home Page (app.py)

**Purpose:** Main analytics dashboard

**Features:**
- Natural language query interface
- AI-powered insights
- Interactive visualizations
- Chat history
- Temporary chat mode
- Theme toggle
- Sign out functionality

**URL:** `http://localhost:8501/` or just `/`

---

## 📊 About Page

**File:** `pages/1_📊_About.py`

**Content:**
- Application overview
- Key features
- Data sources
- Security & governance
- Technology stack
- Use cases
- Getting started guide
- Support information
- Version information
- Training resources

**URL:** `/About` or `http://localhost:8501/About`

---

## 🔒 Privacy Page

**File:** `pages/2_🔒_Privacy.py`

**Content:**
- Privacy policy
- Data collection & logging
- Data protection measures
- GDPR compliance
- Your data rights
- Cookies & tracking
- Temporary chat privacy
- Security updates
- Data breach response
- Contact information

**URL:** `/Privacy` or `http://localhost:8501/Privacy`

---

## 📧 Contact Page

**File:** `pages/3_📧_Contact.py`

**Content:**
- Technical support contacts
- Data & access support
- People Analytics team
- Privacy & DPO contacts
- Feedback form
- Office locations
- Support hours
- Self-service resources
- SLA information
- Quick action buttons

**URL:** `/Contact` or `http://localhost:8501/Contact`

---

## 📋 Release Notes Page

**File:** `pages/4_📋_Release_Notes.py`

**Content:**
- Version history
- New features
- Bug fixes
- Upcoming features
- Known issues
- Deprecation notices
- Security updates
- Performance metrics
- Feedback polls
- Release schedule

**URL:** `/Release_Notes` or `http://localhost:8501/Release_Notes`

---

## 🎨 Features Across All Pages

### Shared Functionality

**1. Theme Toggle** ✅
- Works across all pages
- Theme persists during session
- Stored in session state

**2. Sidebar Utilities** ✅
- Temporary chat toggle (Home only)
- Recent chats (Home only)
- Sign out (All pages)
- Theme toggle (All pages)

**3. Session State** ✅
- Shared across pages
- Chat history persists
- Preferences maintained

---

## 🔧 Technical Details

### How Multipage Apps Work

**File Discovery:**
```python
# Streamlit automatically discovers:
# 1. Main file: app.py (or Home.py)
# 2. Pages in pages/ directory
# 3. Creates navigation automatically
```

**Page Configuration:**
```python
# Each page should have:
st.set_page_config(
    page_title="Page Name",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

**Shared Resources:**
```python
# Import from main app:
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from app import apply_theme_styles
apply_theme_styles()
```

---

## 📝 Adding New Pages

### Step-by-Step Guide

**1. Create a New File**

```bash
cd "/Users/ddev/Documents/Ericsson HR Analytics/pages"
touch "5_🎯_New_Page.py"
```

**2. Add Basic Structure**

```python
"""
New Page - Ericsson HR Analytics
"""
import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

# Page configuration
st.set_page_config(
    page_title="New Page - People Analytics",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import theme function
try:
    from app import apply_theme_styles
    apply_theme_styles()
except:
    pass

# Page content
st.title("🎯 New Page Title")

st.markdown("""
Your content here...
""")

# Sidebar
with st.sidebar:
    st.info("Page-specific sidebar content")
```

**3. Test the Page**

```bash
streamlit run app.py
# Navigate to your new page in sidebar
```

---

## 🎯 Page Naming Convention

### Format: `{order}_{icon}_{name}.py`

**Examples:**
- `1_📊_About.py` → Page icon: 📊, Page name: "About", Order: 1
- `2_🔒_Privacy.py` → Page icon: 🔒, Page name: "Privacy", Order: 2
- `10_⚙️_Settings.py` → Page icon: ⚙️, Page name: "Settings", Order: 10

**Rules:**
- Order: Number prefix (1-999)
- Icon: Single emoji (optional)
- Name: Descriptive name (use _ for spaces)
- Extension: Always `.py`

---

## 🔄 Session State Management

### How It Works

```python
# Session state is SHARED across all pages
st.session_state.theme = 'dark'  # Available on all pages
st.session_state.messages = []    # Available on all pages
st.session_state.temporary_chat = False  # Available on all pages
```

### Best Practices

**Initialize in Main App:**
```python
# In app.py main():
if 'theme' not in st.session_state:
    st.session_state.theme = 'dark'
```

**Access in Other Pages:**
```python
# In any page:
theme = st.session_state.get('theme', 'dark')
```

**Update from Any Page:**
```python
# Updates persist across pages:
st.session_state.theme = 'light'
# Navigate to another page → theme is still 'light'
```

---

## 🎨 Styling Across Pages

### Apply Theme to All Pages

**Method 1: Import and Call**
```python
# In each page:
from app import apply_theme_styles
apply_theme_styles()
```

**Method 2: Shared Config**
```python
# .streamlit/config.toml applies to all pages automatically
[theme]
primaryColor = "#a78bfa"
backgroundColor = "#000000"
```

**Method 3: Common CSS File**
```python
# Create common/styles.py:
def apply_common_styles():
    st.markdown("<style>...</style>", unsafe_allow_html=True)

# Import in each page:
from common.styles import apply_common_styles
apply_common_styles()
```

---

## 🧪 Testing Multipage App

### Local Testing

```bash
cd "/Users/ddev/Documents/Ericsson HR Analytics"
streamlit run app.py

# App opens at http://localhost:8501
# Use sidebar to navigate between pages
```

### Test Checklist

- [ ] All pages load without errors
- [ ] Navigation works (click each page)
- [ ] Theme persists across pages
- [ ] Session state shared correctly
- [ ] Chat history persists
- [ ] Sign out works from any page
- [ ] Theme toggle works from any page
- [ ] Mobile responsive on all pages
- [ ] Icons display correctly
- [ ] Page titles correct

---

## 🚀 Deployment

### Snowflake Streamlit

**Upload All Files:**
```
Upload to Snowflake:
1. app.py (main file)
2. pages/ directory (all .py files)
3. requirements.txt
4. roles_vs_model.yaml
5. .streamlit/ directory
```

**Note:** Snowflake Streamlit automatically detects multipage structure.

---

## 📊 Navigation Patterns

### Direct Navigation

**From Code:**
```python
# Use st.switch_page (Streamlit 1.28+)
if st.button("Go to About"):
    st.switch_page("pages/1_📊_About.py")
```

**From Markdown:**
```python
st.markdown("[Go to About Page](About)")
st.markdown("[Go to Privacy](Privacy)")
```

### Conditional Navigation

```python
# Navigate based on condition:
if user_role == "Admin":
    st.switch_page("pages/Admin_Panel.py")
else:
    st.switch_page("pages/User_Dashboard.py")
```

---

## 🔍 Troubleshooting

### Common Issues

**1. Page Not Showing in Sidebar**
- Check file is in `pages/` directory
- Check filename has `.py` extension
- Restart Streamlit server

**2. Import Errors Between Pages**
- Add parent directory to path:
  ```python
  sys.path.append(str(Path(__file__).parent.parent))
  ```

**3. Theme Not Applying**
- Ensure `apply_theme_styles()` is called
- Check function is imported correctly
- Verify session state initialized

**4. Session State Not Shared**
- Session state IS shared by default
- Check variable names match exactly
- Use `st.session_state.get()` with defaults

**5. Icons Not Displaying**
- Use actual emoji characters
- Don't use `:emoji:` syntax
- Copy emoji from https://emojipedia.org/

---

## 💡 Best Practices

### Do's ✅

- **Do** use clear, descriptive page names
- **Do** add icons for visual hierarchy
- **Do** share common utilities via imports
- **Do** initialize session state in main app
- **Do** apply theme on all pages
- **Do** test navigation thoroughly
- **Do** keep pages focused and organized

### Don'ts ❌

- **Don't** duplicate code across pages
- **Don't** forget page configuration
- **Don't** use special characters in filenames
- **Don't** create circular imports
- **Don't** forget to handle errors
- **Don't** mix relative/absolute paths
- **Don't** hardcode URLs (use navigation functions)

---

## 🎓 Advanced Features

### Custom Navigation

```python
# Create custom navigation widget
def custom_nav():
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🏠 Home"):
            st.switch_page("app.py")
    with col2:
        if st.button("📊 Analytics"):
            st.switch_page("pages/Analytics.py")
    with col3:
        if st.button("⚙️ Settings"):
            st.switch_page("pages/Settings.py")
```

### Page Access Control

```python
# Restrict pages by role
def check_access(required_role):
    user_role = st.session_state.get('user_role')
    if user_role != required_role:
        st.error("Access denied")
        st.stop()

# In protected page:
check_access("Admin")
```

### Page Analytics

```python
# Track page views
def log_page_view(page_name):
    if 'page_views' not in st.session_state:
        st.session_state.page_views = {}
    
    st.session_state.page_views[page_name] = \
        st.session_state.page_views.get(page_name, 0) + 1

# In each page:
log_page_view("About")
```

---

## 📚 Resources

### Official Documentation
- [Streamlit Multipage Apps](https://docs.streamlit.io/library/get-started/multipage-apps)
- [st.set_page_config](https://docs.streamlit.io/library/api-reference/utilities/st.set_page_config)
- [st.switch_page](https://docs.streamlit.io/library/api-reference/control-flow/st.switch_page)

### Tutorials
- [Building Multipage Apps](https://blog.streamlit.io/introducing-multipage-apps/)
- [Navigation Best Practices](https://discuss.streamlit.io/t/multipage-navigation)

---

## 🎉 Summary

**Your app now has:**
- ✅ 5 organized pages (Home, About, Privacy, Contact, Release Notes)
- ✅ Automatic sidebar navigation
- ✅ Shared session state
- ✅ Consistent theming
- ✅ Professional structure
- ✅ Easy to extend with new pages

**Benefits:**
- 📱 Better organization
- 🎯 Focused content per page
- 🔍 Easier to find information
- 🛠️ Simpler maintenance
- 📈 Room to grow

---

**Ready to explore? Run `streamlit run app.py` and navigate through the pages!** 🚀

