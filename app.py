import streamlit as st
import random
from hospital_data import HOSPITAL_DB, LANGUAGES

# --- Setup Page Configuration ---
st.set_page_config(page_title="MediConnect India", layout="centered")

# --- Helper Functions ---
def get_translation(lang, key):
    """Fetches text based on selected language"""
    return LANGUAGES.get(lang, LANGUAGES["English"]).get(key)

# --- Session State Initialization ---
# This keeps track of where the user is in the conversation (e.g., did they select a language yet?)
if 'step' not in st.session_state:
    st.session_state.step = 'home'
if 'booking_data' not in st.session_state:
    st.session_state.booking_data = {}

# --- Main Title ---
st.title("🏥 MediConnect India Chatbot")
st.write("Welcome to India's leading hospital chain.")

# --- NAVIGATION LOGIC ---

# 1. HOME SCREEN
if st.session_state.step == 'home':
    st.subheader("How can we help you today?")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("a) Book Appointment"):
            st.session_state.step = 'select_language'
            st.rerun()
        if st.button("b) Reschedule Appointment"):
            st.session_state.step = 'reschedule'
            st.rerun()
            
    with col2:
        if st.button("c) Locations of Hospital"):
            st.session_state.step = 'view_locations'
            st.rerun()
        if st.button("d) Nearby Medical Shops"):
            st.session_state.step = 'view_shops'
            st.rerun()
        if st.button("e) Nearby X-Ray/Scan Centers"):
            st.session_state.step = 'view_scans'
            st.rerun()

# 2. BOOKING FLOW (The Complex Part)
elif st.session_state.step == 'select_language':
    st.subheader("Select your Language / भाषा चुनें / భాషను ఎంచుకోండి")
    lang = st.radio("Language", ["English", "Hindi", "Telugu"])
    
    if st.button("Next"):
        st.session_state.booking_data['language'] = lang
        st.session_state.step = 'select_state'
        st.rerun()

elif st.session_state.step == 'select_state':
    lang = st.session_state.booking_data['language']
    st.subheader(get_translation(lang, "select_state"))
    
    # Get list of states from our data
    state_list = list(HOSPITAL_DB.keys())
    selected_state = st.selectbox("State", state_list)
    
    if st.button("Show Hospital Details"):
        st.session_state.booking_data['state'] = selected_state
        st.session_state.step = 'select_doctor'
        st.rerun()

elif st.session_state.step == 'select_doctor':
    lang = st.session_state.booking_data['language']
    state = st.session_state.booking_data['state']
    hospital_info = HOSPITAL_DB[state]
    
    # Display Hospital Info
    st.info(f"**{hospital_info['branch_name']}**\n\n📍 {hospital_info['location']}\n📞 {hospital_info['phone']}")
    
    st.subheader(get_translation(lang, "select_doctor"))
    doctor = st.radio("Doctors Available:", hospital_info['doctors'])
    
    if st.button("Book with this Doctor"):
        st.session_state.booking_data['doctor'] = doctor
        st.session_state.step = 'enter_details'
        st.rerun()

elif st.session_state.step == 'enter_details':
    lang = st.session_state.booking_data['language']
    st.subheader("Patient Details")
    
    name = st.text_input(get_translation(lang, "enter_name"))
    email = st.text_input(get_translation(lang, "enter_email"))
    
    if st.button("Confirm Appointment"):
        if name and email:
            # Generate a fake Booking ID
            booking_id = f"BK-{random.randint(1000, 9999)}"
            st.success(f"✅ {get_translation(lang, 'confirm')} {name}!")
            st.write(f"**Booking ID:** {booking_id}")
            st.write(f"**Doctor:** {st.session_state.booking_data['doctor']}")
            st.write(f"**Location:** {st.session_state.booking_data['state']}")
            
            # Reset button
            if st.button("Go to Home"):
                st.session_state.step = 'home'
                st.rerun()
        else:
            st.error("Please fill in all details.")

# 3. OTHER FEATURES (Simple Information Retrieval)
elif st.session_state.step == 'view_locations':
    st.subheader("🏥 All Hospital Locations")
    for state, data in HOSPITAL_DB.items():
        with st.expander(f"{state} - {data['branch_name']}"):
            st.write(f"Address: {data['location']}")
            st.write(f"Phone: {data['phone']}")
    
    if st.button("Back to Home"):
        st.session_state.step = 'home'
        st.rerun()

elif st.session_state.step == 'view_shops':
    st.subheader("💊 Medical Shops Near Our Hospitals")
    selected_state = st.selectbox("Select State to view shops", list(HOSPITAL_DB.keys()))
    
    if selected_state:
        shops = HOSPITAL_DB[selected_state]['medical_shops']
        st.write(f"**Near {HOSPITAL_DB[selected_state]['branch_name']}:**")
        for shop in shops:
            st.success(shop)
            
    if st.button("Back to Home"):
        st.session_state.step = 'home'
        st.rerun()

elif st.session_state.step == 'view_scans':
    st.subheader("☢️ Scan/X-Ray Centers")
    selected_state = st.selectbox("Select State", list(HOSPITAL_DB.keys()))
    
    if selected_state:
        centers = HOSPITAL_DB[selected_state]['scan_centers']
        st.write(f"**Near {HOSPITAL_DB[selected_state]['branch_name']}:**")
        for center in centers:
            st.warning(center)

    if st.button("Back to Home"):
        st.session_state.step = 'home'
        st.rerun()

elif st.session_state.step == 'reschedule':
    st.subheader("🗓️ Reschedule Appointment")
    st.info("Simulation: Enter your past Booking ID to find details.")
    bid = st.text_input("Enter Booking ID (Try 'BK-1234')")
    
    if st.button("Search"):
        st.success("Booking Found! Dr. K. Balaji at 10:00 AM.")
        new_date = st.date_input("Select New Date")
        if st.button("Confirm Reschedule"):
            st.success(f"Rescheduled to {new_date}")
            
    if st.button("Back to Home"):
        st.session_state.step = 'home'
        st.rerun()