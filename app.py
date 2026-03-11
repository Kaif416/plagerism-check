import streamlit as st
import difflib
import plotly.graph_objects as go
from collections import Counter
import re

st.set_page_config(page_title="Code Plagiarism Detector", page_icon="🔍", layout="wide")

# Title
st.title("🔍 Code Plagiarism Detector")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    threshold = st.slider("Plagiarism Threshold (%)", 0, 100, 80)
    st.markdown("---")
    st.markdown("### How it works")
    st.markdown("""
    1. Paste two code snippets
    2. Click Compare button
    3. Get similarity score
    """)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Original Code")
    code1 = st.text_area("Paste original code here:", height=400, key="code1")
    
with col2:
    st.subheader("🔎 Suspicious Code")
    code2 = st.text_area("Paste suspicious code here:", height=400, key="code2")

# Compare button
if st.button("🚀 Compare Codes", type="primary", use_container_width=True):
    if code1 and code2:
        with st.spinner("Analyzing..."):
            # Calculate similarity
            similarity_ratio = difflib.SequenceMatcher(None, code1, code2).ratio()
            similarity_percent = similarity_ratio * 100
            
            # Display results
            st.markdown("---")
            st.subheader("📊 Analysis Results")
            
            # Gauge chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=similarity_percent,
                title={"text": "Similarity Score"},
                domain={"x": [0, 1], "y": [0, 1]},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "darkred" if similarity_percent > threshold else "green"},
                    "steps": [
                        {"range": [0, 50], "color": "lightgreen"},
                        {"range": [50, 80], "color": "yellow"},
                        {"range": [80, 100], "color": "salmon"}
                    ],
                    "threshold": {
                        "line": {"color": "red", "width": 4},
                        "thickness": 0.75,
                        "value": threshold
                    }
                }
            ))
            
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
            
            # Verdict
            if similarity_percent > threshold:
                st.error(f"🚨 **PLAGIARISM DETECTED!** Similarity: {similarity_percent:.1f}%")
            else:
                st.success(f"✅ **ORIGINAL WORK** Similarity: {similarity_percent:.1f}%")
    else:
        st.warning("⚠️ Please paste code in both boxes")

st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")
