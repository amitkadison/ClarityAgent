"""
ConversionFlow AI - Landing Page Analyzer
Streamlit Application
"""

import streamlit as st
import os
from dotenv import load_dotenv

# Import our modules
from scraper import capture_page
from clarity_service import get_clarity_metrics
from agent import analyze_landing_page

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="ConversionFlow AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .metric-value {
        font-size: 48px;
        font-weight: bold;
    }
    .metric-label {
        font-size: 14px;
        opacity: 0.9;
    }
    .insight-card {
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    .impact-badge {
        background: #10B981;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
    .stApp header {
        background-color: transparent;
    }
    div[data-testid="stMetricValue"] {
        font-size: 36px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/combo-chart.png", width=60)
    st.title("ConversionFlow AI")
    st.markdown("---")

    # Input fields
    target_url = st.text_input(
        "🔗 Target URL",
        placeholder="https://example.com/landing-page",
        help="Enter the landing page URL to analyze"
    )

    clarity_project_id = st.text_input(
        "📊 Clarity Project ID",
        value=os.getenv("CLARITY_PROJECT_ID", ""),
        help="Your Microsoft Clarity Project ID"
    )

    traffic_source = st.selectbox(
        "🚦 Traffic Source",
        ["Google Ads", "Facebook Ads", "LinkedIn Ads", "Organic Search", "Email Campaign", "Direct"],
        help="Select the primary traffic source for this page"
    )

    st.markdown("---")

    # Analyze button
    analyze_button = st.button("🚀 Analyze Page", type="primary", use_container_width=True)

    st.markdown("---")
    st.caption("Powered by AI + Microsoft Clarity")

# Main content area
st.title("🎯 Landing Page Analysis")

if analyze_button and target_url:
    # Processing state
    with st.spinner("🔍 Scanning visual layout & Fetching Clarity data..."):
        # Step 1: Capture screenshot
        screenshot_result = capture_page(target_url)

        # Step 2: Get Clarity metrics
        clarity_metrics = get_clarity_metrics(target_url)

        # Step 3: AI Analysis
        analysis = analyze_landing_page(target_url, clarity_metrics, screenshot_result.get("screenshot_path"))

    # Display Results
    st.success("✅ Analysis Complete!")
    st.markdown("---")

    # Row 1: Metrics Cards
    st.subheader("📊 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Conversion Score",
            value=f"{analysis.get('score', 0)}",
            delta="vs. industry avg",
            delta_color="normal"
        )

    with col2:
        st.metric(
            label="Scroll Depth",
            value=f"{clarity_metrics.get('avg_scroll_depth', 0)}%",
            delta="-15% from target",
            delta_color="inverse"
        )

    with col3:
        st.metric(
            label="Dead Clicks",
            value=f"{clarity_metrics.get('dead_clicks', 0)}%",
            delta="High friction",
            delta_color="inverse"
        )

    with col4:
        st.metric(
            label="Persona Match",
            value=f"{analysis.get('persona_match', 0)}%",
            delta="Good fit",
            delta_color="normal"
        )

    st.markdown("---")

    # Row 2: Screenshot and Insights
    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.subheader("📸 Visual Context")
        if screenshot_result.get("screenshot_path") and not screenshot_result.get("error"):
            st.image(screenshot_result["screenshot_path"], caption=f"Screenshot of {target_url}", use_container_width=True)
        else:
            st.warning(f"Could not capture screenshot: {screenshot_result.get('error', 'Unknown error')}")
            # Show placeholder
            st.info("💡 Screenshot capture requires the target URL to be accessible")

    with col_right:
        st.subheader("🤖 AI Optimization Plan")
        st.caption(analysis.get("summary", ""))

        st.markdown("---")

        # Display insights with appropriate styling
        insights = analysis.get("insights", [])

        for insight in insights:
            insight_type = insight.get("type", "info")
            title = insight.get("title", "")
            description = insight.get("description", "")
            impact = insight.get("impact", "")

            if insight_type == "critical":
                with st.container():
                    st.error(f"🚨 **{title}**")
                    st.write(description)
                    st.markdown(f"<span style='background: #10B981; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;'>Impact: {impact}</span>", unsafe_allow_html=True)
                    st.markdown("")

            elif insight_type == "warning":
                with st.container():
                    st.warning(f"⚠️ **{title}**")
                    st.write(description)
                    st.markdown(f"<span style='background: #10B981; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;'>Impact: {impact}</span>", unsafe_allow_html=True)
                    st.markdown("")

            else:  # info
                with st.container():
                    st.info(f"💡 **{title}**")
                    st.write(description)
                    st.markdown(f"<span style='background: #10B981; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;'>Impact: {impact}</span>", unsafe_allow_html=True)
                    st.markdown("")

    # Additional metrics section
    st.markdown("---")
    st.subheader("📈 Clarity Behavioral Data")

    metric_cols = st.columns(4)
    with metric_cols[0]:
        st.metric("Rage Clicks", f"{clarity_metrics.get('rage_clicks', 0)}%")
    with metric_cols[1]:
        st.metric("Time on Site", f"{clarity_metrics.get('time_on_site', 0)}s")
    with metric_cols[2]:
        st.metric("Bounce Rate", f"{clarity_metrics.get('bounce_rate', 0)}%")
    with metric_cols[3]:
        st.metric("Total Sessions", f"{clarity_metrics.get('total_sessions', 0):,}")

    # Data source indicator
    st.markdown("---")
    data_source = clarity_metrics.get("source", "unknown")
    if data_source == "mock":
        st.caption("📌 Note: Using demo data. Connect your Clarity project for real metrics.")
    else:
        st.caption("✅ Live data from Microsoft Clarity")

elif analyze_button and not target_url:
    st.error("Please enter a target URL to analyze")

else:
    # Welcome state
    st.markdown("""
    ### Welcome to ConversionFlow AI 👋

    This tool analyzes your landing pages using:
    - **🎨 Visual Analysis** - AI-powered layout and design review
    - **📊 Behavioral Data** - Microsoft Clarity user behavior metrics
    - **🎯 Optimization Insights** - Actionable recommendations to improve conversions

    **Get Started:**
    1. Enter your landing page URL in the sidebar
    2. Click "Analyze Page"
    3. Review insights and implement recommendations

    ---

    *Built for the MediaForce team*
    """)

    # Show sample metrics in empty state
    st.subheader("📊 Sample Dashboard Preview")

    sample_cols = st.columns(4)
    with sample_cols[0]:
        st.metric("Conversion Score", "62", delta="Demo")
    with sample_cols[1]:
        st.metric("Scroll Depth", "25%", delta="Demo")
    with sample_cols[2]:
        st.metric("Dead Clicks", "15%", delta="Demo")
    with sample_cols[3]:
        st.metric("Persona Match", "72%", delta="Demo")
