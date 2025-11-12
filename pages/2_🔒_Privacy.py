"""
Privacy Policy Page - Ericsson HR Analytics
"""
import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

# Page configuration
st.set_page_config(
    page_title="Privacy - People Analytics",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import theme function and navigation from main app
try:
    from app import apply_theme_styles, display_top_navigation, get_user_info
    apply_theme_styles()
    
    # Get user info and display navigation
    user_email, user_name = get_user_info()
    display_top_navigation(user_name, current_page="Privacy")
except Exception as e:
    st.error(f"Error loading shared components: {e}")

# Page content
st.title("🔒 Privacy Policy & Data Governance")

st.markdown("""
**Last Updated:** November 2025  
**Effective Date:** November 2025

---

## 📋 Overview

This Privacy Policy explains how the Ericsson People Analytics Assistant handles, processes, and protects employee data accessed through this application.

---

## 🎯 Purpose & Scope

### What This Policy Covers
- Data accessed through the application
- How queries are processed and logged
- User activity tracking
- Data storage and retention
- Your rights regarding data

### What This Policy Does NOT Cover
- Ericsson's general employee data privacy policy
- SuccessFactors data governance (covered separately)
- Snowflake platform security (managed by IT)

---

## 📊 Data We Access

### Employee Data (via SuccessFactors)
The application provides access to:

**Organizational Data:**
- Division, Business Unit, Department
- Level 1-5 organizational hierarchy
- Reporting relationships
- Job titles and positions

**Demographic Data:**
- Country and location
- Gender
- Employee type (FTE, contractor, etc.)
- Hire dates

**Headcount Metrics:**
- Active headcount
- New hires
- Terminations
- Transfers

### What We Do NOT Access
❌ Compensation data  
❌ Performance reviews  
❌ Personal contact information  
❌ Medical information  
❌ Background check data  

---

## 🔐 How We Protect Your Data

### Technical Security

**Snowflake Security:**
- Role-based access control (RBAC)
- Data encryption at rest and in transit
- Secure authentication via SSO
- Network isolation and firewall protection

**Application Security:**
- Read-only database access
- No data modification capabilities
- Query validation and sanitization
- Blocked destructive SQL operations (DELETE, DROP)

**Access Controls:**
- Multi-factor authentication (MFA)
- Session timeout after inactivity
- Audit logging of all queries
- IP allowlisting (if configured)

### Organizational Security

**Data Governance:**
- Compliance with GDPR and data protection laws
- Regular security audits
- Incident response procedures
- Data classification and handling policies

**Access Management:**
- Principle of least privilege
- Regular access reviews
- Automatic deprovisioning on termination
- Role-based semantic model access

---

## 📝 Data Collection & Logging

### What We Log

**Query Activity:**
- Questions asked (natural language)
- SQL queries generated
- Timestamp of queries
- User who submitted query
- Results returned (metadata only)

**User Activity:**
- Login/logout events
- Session duration
- Pages accessed
- Features used (e.g., theme toggle, temporary chat)

**System Activity:**
- Errors and warnings
- Performance metrics
- API calls to Cortex Analyst

### What We DO NOT Log
❌ Personal opinions or comments  
❌ Draft questions (only submitted ones)  
❌ Screen recordings  
❌ Keystrokes  

### Log Retention
- **Query History**: 90 days
- **Audit Logs**: 365 days (compliance requirement)
- **Error Logs**: 30 days
- **Performance Metrics**: 180 days

---

## 👥 Data Sharing & Disclosure

### Internal Sharing

**Who Can See Your Queries:**
- **You**: Full access to your query history
- **Your Manager**: No access (queries are private)
- **HR Admins**: Aggregate usage statistics only
- **IT/Security**: Access for troubleshooting and security investigations
- **Audit Teams**: Access for compliance audits

**Aggregated Data Shared:**
- Number of active users
- Most common query types
- System performance metrics
- Feature adoption rates

### External Sharing
We **DO NOT** share employee data or query history with:
- Third-party vendors
- External consultants
- Other companies
- Public entities

**Exception:** Legal requirements (subpoenas, regulatory investigations)

---

## 🔍 Temporary Chat Mode

### Enhanced Privacy Feature

**When Enabled:**
- ✅ Queries are NOT saved to your chat history
- ✅ Results are NOT logged to database
- ✅ Session-only storage (cleared on logout)
- ✅ No appearance in "Recent Chats"

**Use Temporary Mode For:**
- Exploratory analysis
- Testing new questions
- Sensitive workforce planning
- Training and demonstrations

**Limitations:**
- Temporary queries still logged for security audit (as all Snowflake queries are)
- Session history cleared on browser refresh
- Cannot recover temporary conversations

---

## 🎯 Your Data Rights

### Right to Access
- View your complete query history
- Export your questions and results
- Request copies of logged data

### Right to Deletion
- Clear your chat history (via "Clear History" button)
- Request deletion of specific queries
- Request full data purge on termination

### Right to Correction
- Report incorrect data in SuccessFactors
- Flag system errors or bugs
- Request data corrections

### Right to Restriction
- Opt out of aggregated usage statistics (contact admin)
- Request limited data access
- Disable certain features

### How to Exercise Rights
Contact: **data-privacy@ericsson.com** or your HR Business Partner

---

## 🍪 Cookies & Tracking

### What We Use

**Session Cookies:**
- Authentication state
- Theme preference (dark/light)
- Temporary chat mode status
- Active session management

**No Third-Party Cookies:**
- ❌ No Google Analytics
- ❌ No advertising trackers
- ❌ No social media pixels
- ❌ No cross-site tracking

### Browser Storage
The app uses **Session Storage** for:
- Chat messages (current session)
- User preferences
- Warning notifications
- Active suggestions

All session storage is cleared when you:
- Sign out
- Close browser tab
- Clear browser data

---

## 🌍 GDPR Compliance

### European Data Protection

**Lawful Basis for Processing:**
- Legitimate business interest (workforce planning)
- Employment contract necessity
- Legal compliance

**Data Subject Rights:**
- Right to be informed ✅
- Right of access ✅
- Right to rectification ✅
- Right to erasure ✅
- Right to restrict processing ✅
- Right to data portability ✅
- Right to object ✅

**Data Protection Officer (DPO):**
Contact: **dpo@ericsson.com**

---

## 🔔 Changes to This Policy

### Notification Process
We will notify you of privacy policy changes via:
- In-app banner notification
- Email to registered users
- Release notes page
- HR portal announcement

### Review Schedule
This policy is reviewed:
- Annually (minimum)
- When features change
- When regulations change
- After security incidents

---

## 📞 Privacy Questions & Concerns

### Contact Points

**General Privacy Questions:**
- Email: data-privacy@ericsson.com
- HR Portal: Privacy & Data Protection section

**Data Access Requests:**
- Email: data-requests@ericsson.com
- Include: Your employee ID and specific request

**Security Incidents:**
- Email: security@ericsson.com
- Report immediately if you suspect:
  - Unauthorized access
  - Data breach
  - System vulnerabilities

**DPO Contact:**
- Email: dpo@ericsson.com
- For GDPR-specific inquiries

---

## ⚖️ Legal Framework

### Applicable Laws
- General Data Protection Regulation (GDPR)
- California Consumer Privacy Act (CCPA) - where applicable
- Local data protection laws
- Ericsson internal data policies

### Compliance Certifications
- ISO 27001 (Information Security)
- SOC 2 Type II (Snowflake)
- EU-US Privacy Shield (legacy)
- Standard Contractual Clauses (SCCs)

---

## 🛡️ Data Breach Response

### In the Event of a Breach

**Our Response:**
1. Immediate investigation
2. Containment and remediation
3. Notification to affected users (within 72 hours)
4. Regulatory notification (if required)
5. Post-incident review and improvements

**Your Response:**
- Follow instructions in breach notification
- Change passwords if instructed
- Monitor for suspicious activity
- Contact IT security with concerns

---

## 📚 Additional Resources

### Related Policies
- [Ericsson Global Data Privacy Policy](https://www.ericsson.com/privacy)
- [Snowflake Security Whitepaper](https://www.snowflake.com/security)
- [HR Data Governance Policy](https://hr-portal.ericsson.com)

### Training
- Data Privacy Awareness (mandatory annually)
- GDPR Training for EU employees
- Security Best Practices
- People Analytics Ethics

---

## ✅ Your Consent

By using this application, you acknowledge that you have read and understood this Privacy Policy and agree to:
- The collection and processing of query data
- The logging of user activity
- The use of session cookies
- The security measures in place

**You may withdraw consent at any time by:**
- Signing out of the application
- Requesting data deletion
- Contacting the privacy team

---

## 📋 Summary

**We Collect:** Query history, user activity, system logs  
**We Protect:** Encryption, access controls, audit logging  
**We DON'T Share:** Your data externally without your consent  
**Your Rights:** Access, delete, correct, restrict  
**Contact:** data-privacy@ericsson.com

---

**Last Updated:** November 12, 2025  
**Version:** 2.0  
**Next Review:** November 2026
""")

# Sidebar
with st.sidebar:
    st.success("✅ We take your privacy seriously")
    
    st.markdown("---")
    
    st.markdown("### Quick Actions")
    if st.button("📥 Download Privacy Policy"):
        st.info("Contact data-privacy@ericsson.com for a PDF copy")
    
    if st.button("📧 Contact DPO"):
        st.info("Email: dpo@ericsson.com")
    
    st.markdown("---")
    
    st.markdown("### Related")
    st.markdown("- [About](About)")
    st.markdown("- [Contact](Contact)")

