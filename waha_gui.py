import streamlit as st
import pandas as pd
import requests
import time
from io import StringIO
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("API_KEY")

st.set_page_config(page_title="WAHA Campaign Manager", page_icon="📱", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #25D366; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("📱 WAHA WhatsApp Campaign Manager")
st.info("Upload a list of numbers to start your automated campaign.")

with st.sidebar:
    st.header("⚙️ Campaign Settings")
    delay = st.slider("Anti-Ban Delay (seconds)", 5, 30, 10)
    session_id = st.text_input("WAHA Session ID", "default")
    st.warning("⚠️ High speed = Higher Ban Risk. Keep delay above 5s.")

uploaded_file = st.file_uploader("Upload Contacts", type=["csv", "xlsx", "txt"])

if uploaded_file:
    file_type = uploaded_file.name.split('.')[-1]
    
    if file_type == "csv":
        df = pd.read_csv(uploaded_file)
    elif file_type == "xlsx":
        df = pd.read_excel(uploaded_file)
    else: # txt file
        stringio = StringIO(uploaded_file.getvalue().decode("utf-8"))
        df = pd.DataFrame(stringio.readlines(), columns=["Phone Number"])

    st.success(f"Loaded {len(df)} contacts from {uploaded_file.name}")
    st.dataframe(df.head(10), use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        phone_col = st.selectbox("Select Phone Number Column", df.columns)
    with col2:
        name_col = st.selectbox("Select Name Column (Optional for personalization)", ["None"] + list(df.columns))

    message_template = st.text_area("Write your message", 
                                    placeholder="Use {name} to personalize, e.g., Hi {name}!")
    
    if st.button("START BULK CAMPAIGN"):
        progress_bar = st.progress(0)
        status_log = st.empty()
        results = {"Success": 0, "Failed": 0}
        
        headers = {"X-Api-Key": API_KEY, "Content-Type": "application/json"}

        for index, row in df.iterrows():
            raw_phone = str(row[phone_col]).strip().replace("-", "").replace(" ", "").replace("+", "")

            if raw_phone.startswith("0"):
                clean_phone = "92" + raw_phone[1:]
            else:
                clean_phone = raw_phone
            
            chat_id = f"{clean_phone}@c.us"
    
            final_msg = message_template
            if name_col != "None":
                final_msg = final_msg.replace("{name}", str(row[name_col]))

            try:
                check_url = f"{BASE_URL}/contacts/check-exists?phone={clean_phone}&session={session_id}"
                requests.get(check_url, headers=headers) 
                
                send_payload = {
                    "chatId": chat_id,
                    "text": final_msg,
                    "session": session_id
                }
                
                response = requests.post(f"{BASE_URL}/sendText", json=send_payload, headers=headers)
                
                if response.status_code in [200, 201]:
                    results["Success"] += 1
                    status_log.success(f"[{index+1}/{len(df)}] ✅ Sent to {clean_phone}")
                else:
                    results["Failed"] += 1
                    status_log.error(f"[{index+1}/{len(df)}] ❌ Error {clean_phone}: {response.text[:100]}")
                
            except Exception as e:
                results["Failed"] += 1
                st.error(f"System Error: {str(e)}")

            # Update Progress
            progress_bar.progress((index + 1) / len(df))
            time.sleep(delay)

        st.balloons()
        st.write(f"📊 **Campaign Summary:** {results['Success']} Sent, {results['Failed']} Failed.")