"""
Contact Page - Ericsson HR Analytics
"""
import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

# Page configuration
st.set_page_config(
    page_title="Contact - People Analytics",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import theme function and navigation from main app
try:
    from app import apply_theme_styles, display_top_navigation, get_user_info
    apply_theme_styles()
    
    # Get user info and display navigation
    user_email, user_name = get_user_info()
    display_top_navigation(user_name, current_page="Contact")
except Exception as e:
    st.error(f"Error loading shared components: {e}")

# Page content
st.title("📧 Contact & Support")

st.markdown("""
Need help with the People Analytics Assistant? We're here to support you!
""")

# Create columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ## 🆘 Get Help
    
    ### Technical Support
    **For application issues, errors, or bugs:**
    
    📧 **Email:** tech-support@ericsson.com  
    📞 **Phone:** +1 (555) 123-4567  
    💬 **Teams:** @TechSupport  
    🎫 **Ticket Portal:** [IT Support Portal](https://support.ericsson.com)
    
    **Response Time:** Within 4 business hours
    
    ---
    
    ### Data & Access Issues
    **For data access, permissions, or Snowflake issues:**
    
    📧 **Email:** data-innovation-lab@ericsson.com  
    📞 **Phone:** +1 (555) 234-5678  
    👥 **Team:** Data Innovation Lab  
    🎫 **Request Access:** [Data Access Portal](https://data.ericsson.com)
    
    **Response Time:** Within 1 business day
    
    ---
    
    ### People Analytics Team
    **For strategic questions, custom analysis, or partnerships:**
    
    📧 **Email:** people-analytics@ericsson.com  
    📞 **Phone:** +1 (555) 345-6789  
    👤 **Lead:** Sarah Johnson  
    📍 **Location:** Stockholm HQ
    
    **Response Time:** Within 2 business days
    
    ---
    
    ### Privacy & Data Protection
    **For privacy concerns, GDPR requests, or data deletion:**
    
    📧 **Email:** data-privacy@ericsson.com  
    🔒 **DPO:** dpo@ericsson.com  
    📋 **Policy:** [Privacy Policy](Privacy)
    
    **Response Time:** Within 72 hours (GDPR compliance)
    """)

with col2:
    st.markdown("""
    ## 💬 Feedback & Suggestions
    
    We value your feedback! Help us improve the app.
    """)
    
    with st.form("feedback_form"):
        st.markdown("### Share Your Feedback")
        
        feedback_type = st.selectbox(
            "Feedback Type",
            ["Bug Report", "Feature Request", "General Feedback", "Compliment", "Complaint"]
        )
        
        priority = st.select_slider(
            "Priority/Urgency",
            options=["Low", "Medium", "High", "Critical"]
        )
        
        subject = st.text_input("Subject", placeholder="Brief description...")
        
        message = st.text_area(
            "Message",
            placeholder="Please provide details...",
            height=150
        )
        
        email = st.text_input(
            "Your Email (optional)",
            placeholder="your.name@ericsson.com"
        )
        
        submitted = st.form_submit_button("📤 Submit Feedback")
        
        if submitted:
            if subject and message:
                st.success("✅ Thank you! Your feedback has been submitted.")
                st.info("📧 You will receive a confirmation email shortly.")
                st.balloons()
            else:
                st.error("❌ Please fill in at least the Subject and Message fields.")
    
    st.markdown("---")
    
    st.markdown("""
    ## 📚 Self-Service Resources
    
    ### Documentation
    - 📖 [User Guide](/) - Complete documentation
    - 🚀 [Quick Start Guide](/QUICKSTART.md)
    - 🎨 [UI Guide](/UI_GUIDE.md)  
    - ✨ [New Features](/NEW_FEATURES.md)
    
    ### Training
    - 🎓 [Video Tutorials](#) (Coming Soon!)
    - 📺 [Webinar Recordings](#)
    - 💡 [Tips & Tricks](#)
    - 🎯 [Use Case Library](#)
    
    ### Community
    - 💬 [Teams Channel](https://teams.microsoft.com/people-analytics)
    - 🗣️ [User Forum](#)
    - 📢 [Announcements](#)
    - 🤝 [User Group Meetings](#) (Monthly)
    """)

# Additional sections
st.markdown("---")

st.markdown("## 🏢 Office Locations")

# Create 3 columns for office locations
loc1, loc2, loc3 = st.columns(3)

with loc1:
    st.markdown("""
    ### 🇸🇪 Stockholm, Sweden
    **Ericsson HQ**
    
    📍 Torshamnsgatan 23  
    164 83 Stockholm, Sweden
    
    📞 +46 10 719 00 00  
    📧 stockholm-hr@ericsson.com
    
    **People Analytics Team:**  
    Office Hours: 9:00 - 17:00 CET  
    Building: Main Tower, Floor 12
    """)

with loc2:
    st.markdown("""
    ### 🇺🇸 Santa Clara, USA
    **Silicon Valley Office**
    
    📍 6300 America Center Dr  
    San Jose, CA 95002, USA
    
    📞 +1 408 635 5500  
    📧 siliconvalley-hr@ericsson.com
    
    **People Analytics Team:**  
    Office Hours: 8:00 - 17:00 PST  
    Building: Campus A, Floor 3
    """)

with loc3:
    st.markdown("""
    ### 🇮🇳 Bangalore, India
    **India Development Center**
    
    📍 Ericsson India Global Services  
    Bangalore 560045, India
    
    📞 +91 80 6695 0000  
    📧 bangalore-hr@ericsson.com
    
    **People Analytics Team:**  
    Office Hours: 9:30 - 18:30 IST  
    Building: Tower C, Floor 7
    """)

st.markdown("---")

st.markdown("## ⏰ Support Hours")

support_col1, support_col2 = st.columns(2)

with support_col1:
    st.markdown("""
    ### Business Hours Support
    
    **Monday - Friday:**  
    - Americas: 8:00 - 18:00 EST/PST
    - EMEA: 8:00 - 18:00 CET
    - APAC: 9:00 - 18:00 IST/SGT
    
    **Weekends & Holidays:**  
    - Emergency support only
    - Critical issues: Call hotline
    - Non-urgent: Submit ticket
    """)

with support_col2:
    st.markdown("""
    ### 24/7 Critical Support
    
    **For Critical Issues Only:**
    - System down/unavailable
    - Data breach suspected
    - Security incidents
    
    📞 **Hotline:** +1 (555) 911-HELP  
    🔴 **On-Call:** Available 24/7/365
    
    *Please use responsibly*
    """)

st.markdown("---")

st.markdown("## 🔍 Before You Contact Us")

tips_col1, tips_col2, tips_col3 = st.columns(3)

with tips_col1:
    st.info("""
    **🔍 Check These First:**
    
    1. Review error message carefully
    2. Check the [FAQ](#)
    3. Search documentation
    4. Try refreshing the app
    5. Clear browser cache
    """)

with tips_col2:
    st.warning("""
    **📋 When Reporting Issues:**
    
    1. Describe the problem
    2. Steps to reproduce
    3. Expected vs actual behavior
    4. Screenshot (if possible)
    5. Your role/permissions
    """)

with tips_col3:
    st.success("""
    **✅ For Faster Resolution:**
    
    1. Use specific subject lines
    2. Include error codes
    3. Mention your time zone
    4. Provide contact preference
    5. Check spam for replies
    """)

st.markdown("---")

st.markdown("## 📱 Stay Connected")

social_col1, social_col2, social_col3, social_col4 = st.columns(4)

with social_col1:
    st.markdown("""
    ### 💬 Teams
    Join our channel:  
    **#people-analytics**
    
    [Join Channel](https://teams.microsoft.com)
    """)

with social_col2:
    st.markdown("""
    ### 📧 Newsletter
    Monthly updates:  
    **Analytics Insights**
    
    [Subscribe](#)
    """)

with social_col3:
    st.markdown("""
    ### 🗓️ Events
    User group:  
    **1st Tuesday/month**
    
    [Register](#)
    """)

with social_col4:
    st.markdown("""
    ### 📢 Updates
    Follow us:  
    **@EricssonPA**
    
    [Follow](#)
    """)

st.markdown("---")

st.markdown("""
## 🎯 Service Level Agreements (SLAs)

| Issue Type | Response Time | Resolution Time |
|-----------|--------------|----------------|
| **Critical** (System Down) | 1 hour | 4 hours |
| **High** (Major Function Broken) | 4 hours | 1 business day |
| **Medium** (Minor Issue) | 8 hours | 3 business days |
| **Low** (Enhancement) | 2 business days | 2 weeks |
| **Question/How-To** | 4 business hours | Same day |

*Business hours: Monday-Friday, 8:00-18:00 local time, excluding holidays*
""")

# Sidebar
with st.sidebar:
    st.markdown("### 🚀 Quick Actions")
    
    if st.button("📧 Email Support"):
        st.info("📧 tech-support@ericsson.com")
    
    if st.button("🎫 Create Ticket"):
        st.info("🔗 Visit: https://support.ericsson.com")
    
    if st.button("💬 Live Chat"):
        st.warning("Live chat: Mon-Fri, 9:00-17:00")
    
    st.markdown("---")
    
    st.markdown("### 📍 Navigation")
    st.markdown("- [Home](/) - Analytics Dashboard")
    st.markdown("- [About](About) - Learn More")
    st.markdown("- [Privacy](Privacy) - Privacy Policy")

