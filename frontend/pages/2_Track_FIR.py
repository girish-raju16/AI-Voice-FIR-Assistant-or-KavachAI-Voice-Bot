import streamlit as st
import requests

st.set_page_config(page_title="Track FIR Status", page_icon="🔍")

st.title("🔍 Track Complaint Status")
st.markdown("Enter your unique FIR Token below to check the real-time status of your complaint safely and securely.")

if "api_url" not in st.session_state:
    st.session_state.api_url = "http://localhost:8000/api"

with st.container():
    st.markdown("<div class='stCard'>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1], gap="medium")
    
    with col1:
        token_input = st.text_input("Enter Tracking Token (e.g., APFIR-2026-ABCD)", label_visibility="collapsed", placeholder="Enter your FIR token...")
        
    with col2:
        check = st.button("Check Status", use_container_width=True)
        
    st.markdown("</div>", unsafe_allow_html=True)

    if check:
        if not token_input:
            st.warning("⚠️ Please provide a valid FIR tracking token.")
        else:
            with st.spinner("Authenticating and fetching details..."):
                try:
                    response = requests.get(f"{st.session_state.api_url}/admin/complaints/{token_input}")
                    
                    if response.status_code == 200:
                        data = response.json()
                        
                        st.success(f"✅ Record successfully found for Token: **{data['fir_token']}**")
                        
                        # Status Metrics
                        m1, m2, m3 = st.columns(3)
                        
                        # Add a dynamic color based on status
                        status_color = "#38a169" if data['status'] == "Resolved" else "#d69e2e" if data['status'] == "In Review" else "#3182ce"
                        
                        st.markdown(f"""
                        <style>
                            .status-badge {{
                                background-color: {status_color};
                                color: white;
                                padding: 5px 10px;
                                border-radius: 12px;
                                font-weight: bold;
                            }}
                        </style>
                        """, unsafe_allow_html=True)
                        
                        with m1:
                            st.metric("Current Status", data['status'])
                        with m2:
                            st.metric("Category", data.get('category') or "Processing")
                        with m3:
                            date_str = data['created_at'].split("T")[0]
                            st.metric("Date Filed", date_str)
                            
                        # Data Expander
                        with st.expander("📄 View Preliminary FIR Document Data", expanded=True):
                            st.markdown(f"**Brief Summary**:\n> {data.get('summary') or 'Awaiting AI Synthesis'}")
                            st.divider()
                            
                            st.markdown("### Automatically Extracted Entities")
                            extracted = data.get('extracted_data', {})
                            if extracted:
                                for k, v in extracted.items():
                                    if v:
                                        st.markdown(f"**{k.replace('_', ' ').capitalize()}:** {v}")
                            else:
                                st.info("No structured entities extracted yet.")
                                
                        # Contextual message based on status
                        if data['status'] in ['In Review', 'Submitted']:
                            st.info("ℹ️ Your digital complaint is currently in the queue for manual review by the assigned Station House Officer (SHO).")
                            
                    elif response.status_code == 404:
                        st.error(f"❌ No active record found for Token: `{token_input}`. Please verify the token spelling and try again.")
                    else:
                        st.error("Server synchronization error.")
                except Exception as e:
                    st.error("Database connection failure. Ensure the backend gateway is active.")
