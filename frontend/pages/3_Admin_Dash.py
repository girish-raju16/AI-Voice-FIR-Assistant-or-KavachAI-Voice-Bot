import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import base64

st.set_page_config(page_title="Police Admin Dashboard", layout="wide", page_icon="🛡️")

st.title("🛡️ Station Head Dashboard")
st.markdown("Centralized overview of AI-assisted remote civilian intakes.")

if "api_url" not in st.session_state:
    st.session_state.api_url = "http://localhost:8000/api"

# Fetch data function via request
def fetch_complaints():
    try:
        res = requests.get(f"{st.session_state.api_url}/admin/complaints")
        if res.status_code == 200:
            return res.json()
    except Exception as e:
        st.error(f"Cannot connect to the central dispatch node. Ensure backend is running. {e}")
    return []

col1, col2 = st.columns([1, 10])
with col1:
    if st.button("🔄 Refresh"):
        st.rerun()

complaints = fetch_complaints()

if complaints:
    df = pd.DataFrame(complaints)
    
    # Premium metric display
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.metric("Total Intake Requests", len(df))
        st.markdown("</div>", unsafe_allow_html=True)
    with m2:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.metric("Ready For SHO Review", len(df[df['status'] == 'In Review']))
        st.markdown("</div>", unsafe_allow_html=True)
    with m3:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.metric("Resolved Cases", len(df[df['status'] == 'Resolved']))
        st.markdown("</div>", unsafe_allow_html=True)
    with m4:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        needs_attention = len(df[df['status'] == 'Submitted'])
        st.metric("Incomplete Dialogues", needs_attention, delta=f"{needs_attention} Active", delta_color="inverse")
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.divider()
    
    # Analytics Charts
    st.subheader("📊 Analytics Overview")
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Status Distribution
        status_counts = df['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Count']
        fig1 = px.pie(status_counts, values='Count', names='Status', title='Cases by Status', hole=0.4,
                      color_discrete_sequence=px.colors.sequential.Teal)
        st.plotly_chart(fig1, use_container_width=True)
        
    with chart_col2:
        # Category Distribution
        # Fill None categories
        df['safe_category'] = df['category'].fillna("Unclassified")
        cat_counts = df['safe_category'].value_counts().reset_index()
        cat_counts.columns = ['Category', 'Count']
        fig2 = px.bar(cat_counts, x='Category', y='Count', title='Volume by Crime Category', 
                      color='Category', text_auto=True, color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig2, use_container_width=True)
    
    st.divider()
    
    # Master Table view
    st.subheader("📋 Master Case Registry")
    
    # Clean up structure for aesthetic display
    display_df = df[['fir_token', 'status', 'category', 'language', 'created_at']].copy()
    display_df['created_at'] = pd.to_datetime(display_df['created_at']).dt.strftime('%Y-%m-%d %H:%M')
    
    # Change columns names
    display_df.columns = ["Token ID", "Current Status", "Nature of Crime", "Input Language", "Timestamp"]
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    st.divider()
    
    # Inspector Tool
    st.subheader("🔎 Intelligence Deep Dive")
    st.markdown("Select a specific case token to view the NLP classification details and generated summaries.")
    
    selected_token = st.selectbox("Select Token Number:", df['fir_token'])
    
    if selected_token:
        selected_data = df[df['fir_token'] == selected_token].iloc[0]
        
        st.markdown(f"#### Analyzing Case: `{selected_token}`")
        
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.info(f"**Tracking Status:** {selected_data['status']}")
            st.info(f"**Primary Category Classifier:** {selected_data['category']}")
            
            st.error("**Pending Missing Entities flagged by AI:**")
            missing = selected_data.get('missing_fields', [])
            if missing:
                 for m in missing:
                     st.write(f"- {m.replace('_', ' ').capitalize()}")
            else:
                 st.write("✅ None. Document contains sufficient core details.")
            
        with c2:
            st.warning("**🤖 Automated Narrative Synthesis:**")
            st.markdown(f"*{selected_data['summary'] or 'Synthesis pending processing.'}*")
            
        st.markdown("### Automatically Extracted Metadata")
        extracted = selected_data['extracted_data']
        if extracted:
             cols = st.columns(3)
             idx = 0
             for k, v in extracted.items():
                 if v: # Only show populated data
                     with cols[idx % 3]:
                         st.markdown(f"**{k.replace('_', ' ').capitalize()}**:\n{v}")
                     idx += 1
        
        # Action Simulator
        st.markdown("### Action Center")
        a1, a2 = st.columns(2)
        with a1:
             if st.button("📄 Generate Official PDF", use_container_width=True, type="primary"):
                 with st.spinner("Compiling legal document..."):
                     try:
                         pdf_res = requests.get(f"{st.session_state.api_url}/admin/complaints/{selected_token}/pdf")
                         if pdf_res.status_code == 200:
                             b64 = base64.b64encode(pdf_res.content).decode()
                             href = f'<a href="data:application/pdf;base64,{b64}" download="{selected_token}.pdf" style="text-decoration: none;"><button style="width:100%; margin-top:10px; background-color:#38a169; color:white; padding:0.6rem; border:none; border-radius:8px; font-weight:bold; cursor:pointer; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">⬇️ Click to Download PDF</button></a>'
                             st.markdown(href, unsafe_allow_html=True)
                         else:
                             st.error("Document generation failed on backend.")
                     except Exception as e:
                         st.error(f"Cannot connect: {e}")
        with a2:
             st.button("✅ Mark as Assessed / Escalate", use_container_width=True)
             
else:
    st.info("No complaint telemetry found in the backend registry database. Ensure the API is handling active user sessions.")
