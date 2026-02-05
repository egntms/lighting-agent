import streamlit as st
import os
from src.agent_core import execute_agent

# Ensure folders exist
if not os.path.exists("references"):
    os.makedirs("references")

st.set_page_config(page_title="AI Lighting Agent", layout="wide")
st.title("💡 AI Agent: Mission Control")

# --- SIDEBAR: VISUAL REFERENCE ---
st.sidebar.header("1. Visual Grounding")
st.sidebar.info("Upload a 'Master Image' (Archetype) to prevent shape mismatches.")
ref_name = st.sidebar.text_input("Shape Name", value="Round_Recessed")
uploaded_ref = st.sidebar.file_uploader("Upload Reference Image", type=["jpg", "png", "jpeg"])

if uploaded_ref:
    save_path = os.path.join("references", f"{ref_name}.jpg")
    with open(save_path, "wb") as f:
        f.write(uploaded_ref.getbuffer())
    st.sidebar.success(f"Saved: {ref_name}")
    st.sidebar.image(save_path, caption="Active Reference Archetype")

# --- MAIN: CONFIGURATION ---
st.header("2. Extraction Strategy")
col1, col2 = st.columns(2)
config = {"fields": {}}

with col1:
    if st.checkbox("Lumens (lm)", value=True): config['fields']['lumens'] = "int"
    if st.checkbox("Cut Out", value=True): config['fields']['cut_out'] = "str"

with col2:
    if st.checkbox("Wattage (W)", value=True): config['fields']['wattage'] = "float"
    if st.checkbox("IP Rating", value=False): config['fields']['ip_rating'] = "str"

st.header("3. Launch")
target_url = st.text_input("Target URL", "https://www.astro-lighting.com/products")

if st.button("🚀 LAUNCH AGENT"):
    # Check if reference exists
    ref_path = f"references/{ref_name}.jpg"
    if not os.path.exists(ref_path):
        ref_path = None
        st.warning("Running without visual verification (No reference image found).")

    mission_profile = {
        "url": target_url,
        "schema_config": config['fields'],
        "reference_image": ref_path
    }
    
    with st.spinner("Agent is thinking..."):
        result = execute_agent(mission_profile)
    
    # Display Result
    st.divider()
    if result['verification_status'] == "PASS":
        st.success(f"✅ VERIFIED MATCH (Score: {result['visual_score']})")
    elif result['verification_status'] == "FAIL":
        st.error(f"🚨 SHAPE MISMATCH (Score: {result['visual_score']})")
    else:
        st.info(f"ℹ️ Status: {result['verification_status']}")
    
    c1, c2 = st.columns([1, 2])
    with c1:
        st.image(result['image_url'], caption="Scraped Image")
    with c2:
        st.json(result)