import streamlit as st
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="MediGuide AI", page_icon="🏥", layout="centered")

# --- CUSTOM "ANTIGRAVITY" STYLE ---
st.markdown("""
    <style>
    /* Dark Space Theme */
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        color: white;
    }
    /* Input Fields */
    .stTextInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.05);
        color: white; 
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
    }
    /* Buttons */
    .stButton > button {
        background: linear-gradient(45deg, #ff00cc, #333399); 
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.3);
    }
    /* Chat Bubbles */
    .stChatMessage {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🏥 MediGuide AI")
st.markdown("### Intelligent Medical Triage System")
st.caption("🚀 Powered by Logic-Based AI Protocol | Rapid Triage Response")

# --- SESSION STATE (Memory) ---
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant", 
        "content": "Hello! I am MediGuide. Describe your symptoms (e.g., 'high fever and headache'), and I will assess the urgency."
    }]

# --- DISPLAY CHAT HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- THE LOGIC BRAIN ---
def get_triage_response(user_input):
    user_input = user_input.lower()
    
    # Critical - Emergency
    if any(x in user_input for x in ["chest pain", "breathing", "unconscious", "blood", "stroke", "heart attack"]):
        return "🚨 **CRITICAL ALERT:** Please call emergency services (112 / 911) immediately. These symptoms suggest a life-threatening condition."
    
    # Moderate - See Doctor
    elif any(x in user_input for x in ["fever", "vomiting", "dizzy", "migraine", "stomach", "pain", "infection"]):
        return "⚠️ **Medical Attention Needed:** You should visit a general physician within 24 hours. Monitor your vitals and stay hydrated."
    
    # Mild - Home Care
    elif any(x in user_input for x in ["cold", "cough", "tired", "rash", "itch", "sore throat"]):
        return "ℹ️ **Home Care Recommendation:** This appears to be a mild issue. Rest, drink plenty of fluids, and isolate if contagious. If symptoms persist for >3 days, see a doctor."
    
    # Unclear
    else:
        return "I am listening. Could you please describe your symptoms in more specific detail? (e.g., mention pain location, temperature, or duration)."

# --- USER INPUT HANDLING ---
if prompt := st.chat_input("Type symptoms here..."):
    # 1. Show User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Simulate AI Processing
    with st.spinner("Analyzing medical protocols..."):
        time.sleep(1.2) 
    
    # 3. Generate & Show Response
    response = get_triage_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
