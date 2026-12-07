import streamlit as st
import requests
import os
import random

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Farmer Dairy Assistant", 
    page_icon="🐄", 
    layout="centered"
)

st.markdown("""
    <style>
    .main-title { font-size: 28px; font-weight: bold; color: #2e7d32; text-align: center; }
    .sub-text { font-size: 16px; color: #555555; text-align: center; margin-bottom: 25px; }
    .login-card { background-color: #f1f8e9; padding: 25px; border-radius: 10px; border: 1px solid #c8e6c9; }
    </style>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION FOR AUTH ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "mobile_number" not in st.session_state:
    st.session_state.mobile_number = ""
if "generated_otp" not in st.session_state:
    st.session_state.generated_otp = ""
if "otp_sent" not in st.session_state:
    st.session_state.otp_sent = False

# --- AUTHENTICATION SCREEN ---
if not st.session_state.logged_in:
    st.markdown('<p class="main-title">🐄 Smart Dairy Health Assistant</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-text">Please log in with your mobile number to access your farm dashboard.</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="login-card">', unsafe_allow_html=True)
        st.subheader("Farmer Login")
        
        mobile = st.text_input("📱 Mobile Number", placeholder="Enter 10-digit mobile number", max_chars=10)
        
        if not st.session_state.otp_sent:
            if st.button("Send OTP", type="primary", use_container_width=True):
                if len(mobile) == 10 and mobile.isdigit():
                    # Generate a mock 4-digit OTP
                    st.session_state.generated_otp = str(random.randint(1000, 9999))
                    st.session_state.mobile_number = mobile
                    st.session_state.otp_sent = True
                    st.success(f"OTP sent successfully! (For testing, your OTP is: **{st.session_state.generated_otp}**)")
                    st.rerun()
                else:
                    st.error("Please enter a valid 10-digit mobile number.")
        else:
            st.info(f"OTP sent to +91 {st.session_state.mobile_number}")
            entered_otp = st.text_input("🔑 Enter 4-digit OTP", placeholder="Enter OTP", max_chars=4)
            
            if st.button("Verify & Login", type="primary", use_container_width=True):
                if entered_otp == st.session_state.generated_otp:
                    st.session_state.logged_in = True
                    st.success("Login Successful! Loading dashboard...")
                    st.rerun()
                else:
                    st.error("Incorrect OTP. Please try again.")
            
            if st.button("Resend OTP", use_container_width=True):
                st.session_state.generated_otp = str(random.randint(1000, 9999))
                st.info(f"New OTP generated: **{st.session_state.generated_otp}**")
                st.rerun()
                
        st.markdown('</div>', unsafe_allow_html=True)

# --- MAIN DASHBOARD (Protected after login) ---
else:
    # Sidebar profile & Logout
    with st.sidebar:
        st.write(f"👤 **Farmer ID:** +91 {st.session_state.mobile_number}")
        if st.button("🚪 Logout", type="secondary"):
            st.session_state.logged_in = False
            st.session_state.otp_sent = False
            st.session_state.generated_otp = ""
            st.rerun()

    st.markdown('<p class="main-title">🐄 Smart Dairy Health & Farm Assistant</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-text">Check feed quality, predict cattle illness early, and book nearby veterinary appointments.</p>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🌾 Feed & Silage Check", "🩺 Cattle Health & Vet Booking", "🥛 Milk Yield Booster"])

    # --- TAB 1: Feed Quality ---
    with tab1:
        st.subheader("🌾 Feed & Silage Quality Check")
        st.info("💡 **What to do:** Take a clear photo of your cattle feed or silage and upload it below.")
        uploaded_file = st.file_uploader("Choose a feed or silage image", type=["jpg", "jpeg", "png"])
        
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Uploaded Feed Photo", use_column_width=True)
            if st.button("🔍 Analyze Feed Quality", type="primary"):
                with st.spinner("Analyzing feed nutrition..."):
                    try:
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                        response = requests.post(f"{BACKEND_URL}/api/dairy/feed/assess", files=files)
                        if response.status_code == 200:
                            res = response.json().get("data", {})
                            st.success("✅ Feed Analysis Complete!")
                            st.markdown(f"### Quality Score: {res.get('quality_score', 'N/A')}/100")
                            st.write(f"**Fermentation Status:** {res.get('fermentation_status', 'Good')}")
                            for rec in res.get('recommendations', []):
                                st.write(f"- {rec}")
                        else:
                            st.error(f"Error: {response.text}")
                    except Exception as e:
                        st.error(f"Connection failed: {e}")

    # --- TAB 2: Cattle Health & Vet Booking ---
    with tab2:
        st.subheader("🩺 Cattle Disease Risk & Vet Appointment")
        st.info("💡 **What to do:** Enter cattle health signs and your location to assess risk and find nearby doctors.")
        
        farmer_location = st.text_input("📍 Enter Your Village / City / District Name", value="Pune")

        col1, col2 = st.columns(2)
        with col1:
            temp = st.number_input("Body Temperature (°F)", min_value=95.0, max_value=108.0, value=101.5)
            heart_rate = st.number_input("Heart Rate (bpm)", min_value=30.0, max_value=120.0, value=70.0)
        with col2:
            milk_drop = st.number_input("Milk Yield Drop (%)", min_value=0.0, max_value=100.0, value=5.0)
            appetite_loss = st.checkbox("Is the cow eating less / refusing feed?")

        if st.button("🩺 Check Risk & Find Vets", type="primary"):
            payload = {
                "temperature_f": temp,
                "heart_rate": heart_rate,
                "milk_drop_percentage": milk_drop,
                "appetite_loss": appetite_loss
            }
            with st.spinner("Analyzing health and scanning nearby doctors..."):
                try:
                    risk_res = requests.post(f"{BACKEND_URL}/api/dairy/cattle/disease-risk", json=payload)
                    vet_res = requests.post(f"{BACKEND_URL}/api/dairy/vets/nearby", json={"location": farmer_location})
                    
                    if risk_res.status_code == 200:
                        res = risk_res.json().get("data", {})
                        risk_level = res.get('risk_level', 'Low Risk')
                        
                        if "High" in risk_level:
                            st.error(f"🚨 **Risk Status: {risk_level}** ({res.get('disease_risk_percentage', 0)}% Risk)")
                        elif "Moderate" in risk_level:
                            st.warning(f"⚠️ **Risk Status: {risk_level}** ({res.get('disease_risk_percentage', 0)}% Risk)")
                        else:
                            st.success(f"✅ **Risk Status: {risk_level}** ({res.get('disease_risk_percentage', 0)}% Risk)")
                            
                        st.write(f"**Preliminary Diagnosis:** {res.get('preliminary_diagnosis', 'Cattle appears healthy.')}")
                        
                        st.markdown("### 📋 Recommended Actions:")
                        for suggestion in res.get('preventive_suggestions', []):
                            st.write(f"👉 {suggestion}")
                    
                    if vet_res.status_code == 200:
                        vets_data = vet_res.json().get("nearby_doctors", [])
                        st.markdown("---")
                        st.markdown(f"### 🏥 Verified Veterinarians Near **{farmer_location.capitalize()}**")
                        
                        for i, vet in enumerate(vets_data):
                            with st.container():
                                st.markdown(f"""
                                **{i+1}. {vet['name']}**  
                                📍 Distance: {vet['distance']} | 🕒 Status: {vet['availability']}  
                                📞 Phone: `{vet['phone']}`
                                """)
                                if st.button(f"📅 Book Appointment with {vet['name'].split()[0]} {vet['name'].split()[1]}", key=f"vet_{i}"):
                                    st.success(f"✅ Appointment request sent successfully to {vet['name']}! They will call you at +91 {st.session_state.mobile_number}.")
                                st.markdown("---")

                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")

    # --- TAB 3: Milk Yield Optimization ---
    with tab3:
        st.subheader("🥛 Milk Yield Optimization")
        col1, col2 = st.columns(2)
        with col1:
            breed = st.selectbox("Cattle Breed", ["Holstein", "Jersey", "Gir", "Sahiwal", "Crossbreed"])
            feed_score = st.slider("Feed Quality Rating (0-100)", min_value=0.0, max_value=100.0, value=80.0)
        with col2:
            ambient_temp = st.number_input("Weather Temperature (°C)", min_value=-10.0, max_value=50.0, value=26.0)
            lactation = st.number_input("Lactation Number", min_value=1, max_value=10, value=2)

        if st.button("📈 Calculate Yield & Tips", type="primary"):
            payload = {"breed": breed, "feed_quality_score": feed_score, "ambient_temperature": ambient_temp, "lactation_cycle": lactation}
            try:
                response = requests.post(f"{BACKEND_URL}/api/dairy/milk/optimize", json=payload)
                if response.status_code == 200:
                    res = response.json().get("data", {})
                    st.metric(label="Estimated Daily Milk Production", value=f"{res.get('predicted_daily_milk_yield_liters', 0.0)} Liters")
                    for tip in res.get('optimization_suggestions', []):
                        st.write(f"✔️ {tip}")
            except Exception as e:
                st.error(f"Connection failed: {e}")