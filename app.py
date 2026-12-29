import streamlit as st
import random
import time
import pandas as pd

st.set_page_config(
    page_title="Swasthya Setu - Healthcare Portal", 
    page_icon="🏥", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Dynamic Theme Backgrounds & Glassmorphism
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(rgba(15, 23, 42, 0.94), rgba(2, 6, 23, 0.96)), 
                    url("https://images.unsplash.com/photo-1516549655169-df83a0774514?auto=format&fit=crop&w=1920&q=80") !important;
        background-size: cover !important;
        background-position: center !important;
        background-attachment: fixed !important;
    }
    
    @keyframes glowPulse {
        0% { box-shadow: 0 0 5px rgba(56, 189, 248, 0.2); }
        50% { box-shadow: 0 0 20px rgba(56, 189, 248, 0.6); }
        100% { box-shadow: 0 0 5px rgba(56, 189, 248, 0.2); }
    }

    .dashboard-card {
        background: rgba(30, 41, 59, 0.75);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(56, 189, 248, 0.4);
        padding: 22px;
        border-radius: 14px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
        margin-bottom: 20px;
        animation: glowPulse 4s infinite;
    }

    .popup-alert {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.25), rgba(15, 23, 42, 0.95));
        border-left: 6px solid #38bdf8;
        backdrop-filter: blur(10px);
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 15px;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.6);
    }

    .profile-card {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.15), rgba(30, 41, 59, 0.85));
        border: 1px solid rgba(56, 189, 248, 0.5);
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }

    div.stButton > button {
        background: linear-gradient(135deg, #38bdf8 0%, #0284c7 100%) !important;
        color: white !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        padding: 0.6rem 1.2rem !important;
        box-shadow: 0 4px 15px rgba(56, 189, 248, 0.4) !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== TRANSLATIONS DICTIONARY ====================
TRANSLATIONS = {
    "English": {
        "title": "Swasthya Setu",
        "subtitle": "Unified Healthcare Management, Fast-Track Beds & Emergency Dispatch Portal",
        "motto": "“सेवा परमो धर्मः” (Service is the highest duty)",
        "nav_title": "Secure Navigation",
        "nav_desc": "Please sign in, register, or recover your password to access the platform.",
        "choose_action": "Choose Action",
        "sign_in": "Sign In",
        "register": "Register",
        "forgot_pwd": "Forgot Password?",
        "mobile_num": "Mobile Number",
        "password": "Password",
        "login_btn": "Login to Portal",
        "select_portal": "Select Portal",
        "patient_portal": "👤 Patient Portal",
        "doctor_portal": "👨‍⚕️ Doctor & Assistant Portal",
        "admin_portal": "⚙️ Admin Portal",
        "patient_dashboard": "🏥 Patient Health Dashboard",
        "doctor_dashboard": "👨‍⚕️ Doctor Command Dashboard & Rounds",
        "admin_dashboard": "⚙️ Admin Command Dashboard & Live Beds",
        "ai_vault": "🤖 AI Medical Chatbot & PHR",
        "tickets": "📱 My Admission Tickets & Passes",
        "bed_booking": "🛏️ Hospital Beds & QR Fee Booking",
        "live_bed_status": "🏢 Live Bed Status & Floor Tracker",
        "blood_order": "🩸 Direct Blood Bank Order",
        "emergency_alert": "🚨 Emergency Inbound Alert & URL Share",
        "ambulance_dispatch": "🚑 Emergency Ambulance Dispatch",
        "ambulance_track": "🗺️ Live GPS Ambulance Tracking",
        "ot_status": "🩺 Live OT & Doctor Status",
        "donor_registry": "💡 Donor & Pledge Registry",
        "grievance": "⚠️ Grievance Portal",
        "doc_notifications": "🔔 Emergency Alert Notifications",
        "doc_opd": "👨‍⚕️ OPD & Emergency Queue",
        "admin_control": "⚙️ Admin Control & Team Broadcast",
        "admin_beds": "🛏️ Bed Bookings & Payment Approvals",
        "admin_bed_management": "🏢 Live Bed Management & Floor Tracker",
        "admin_doctor_management": "👨‍⚕️ Admin Doctor Status Manager",
        "admin_blood": "🩸 Blood Bank Inventory & Orders",
        "logout": "🚪 Logout / Sign Out",
        "language_label": "🌐 Language / भाषा"
    },
    "Hindi": {
        "title": "स्वास्थ्य सेतु",
        "subtitle": "एकीकृत स्वास्थ्य सेवा प्रबंधन, त्वरित बेड और आपातकालीन प्रेषण पोर्टल",
        "motto": "“सेवा परमो धर्मः” (सेवा ही सबसे बड़ा कर्तव्य है)",
        "nav_title": "सुरक्षित नेविगेशन",
        "nav_desc": "प्लेटफॉर्म तक पहुंचने के लिए कृपया साइन इन करें, रजिस्टर करें, या पासवर्ड रिकवर करें।",
        "choose_action": "क्रिया चुनें",
        "sign_in": "साइन इन",
        "register": "पंजीकरण",
        "forgot_pwd": "पासवर्ड भूल गए?",
        "mobile_num": "मोबाइल नंबर",
        "password": "पासवर्ड",
        "login_btn": "पोर्टल में लॉगिन करें",
        "select_portal": "पोर्टल चुनें",
        "patient_portal": "👤 रोगी पोर्टल",
        "doctor_portal": "👨‍⚕️ डॉक्टर और सहायक पोर्टल",
        "admin_portal": "⚙️ एडमिन पोर्टल",
        "patient_dashboard": "🏥 रोगी स्वास्थ्य डैशबोर्ड",
        "doctor_dashboard": "👨‍⚕️ डॉक्टर कमांड डैशबोर्ड और राउंड्स",
        "admin_dashboard": "⚙️ एडमिन कमांड डैशबोर्ड और लाइव बेड",
        "ai_vault": "🤖 एआई मेडिकल चैटबोट और पीएचआर",
        "tickets": "📱 मेरे प्रवेश टिकट और पास",
        "bed_booking": "🛏️ अस्पताल बेड और क्यूआर शुल्क बुकिंग",
        "live_bed_status": "🏢 लाइव बेड स्थिति और फ्लोर ट्रैकर",
        "blood_order": "🩸 प्रत्यक्ष ब्लड बैंक ऑर्डर",
        "emergency_alert": "🚨 आपातकालीन इनबाउंड अलर्ट और यूआरएल शेयर",
        "ambulance_dispatch": "🚑 आपातकालीन एम्बुलेंस प्रेषण",
        "ambulance_track": "🗺️ लाइव जीपीएस एम्बुलेंस ट्रैकिंग",
        "ot_status": "🩺 लाइव ओटी और डॉक्टर की स्थिति",
        "donor_registry": "💡 दाता और प्रतिज्ञा रजिस्ट्री",
        "grievance": "⚠️ शिकायत पोर्टल",
        "doc_notifications": "🔔 आपातकालीन अलर्ट सूचनाएं",
        "doc_opd": "👨‍⚕️ ओपीडी और आपातकालीन कतार",
        "admin_control": "⚙️ एडमिन नियंत्रण और टीम प्रसारण",
        "admin_beds": "🛏️ बेड बुकिंग और भुगतान अनुमोदन",
        "admin_bed_management": "🏢 लाइव बेड प्रबंधन और फ्लोर ट्रैकर",
        "admin_doctor_management": "👨‍⚕️ एडमिन डॉक्टर स्टेटस Manager",
        "admin_blood": "🩸 ब्लड बैंक इन्वेंटरी और ऑर्डर",
        "logout": "🚪 लॉग आउट",
        "language_label": "🌐 भाषा / Language"
    }
}

# ==================== INITIALIZE STATE DATA ====================
if "language" not in st.session_state:
    st.session_state.language = "English"

with st.sidebar:
    st.markdown(f"### {TRANSLATIONS[st.session_state.language]['language_label']}")
    selected_lang = st.selectbox(
        "Choose Language", 
        ["English", "Hindi"], 
        index=0 if st.session_state.language == "English" else 1,
        key="lang_selectbox"
    )
    st.session_state.language = selected_lang

t = TRANSLATIONS[st.session_state.language]

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "user_profile" not in st.session_state:
    st.session_state.user_profile = None
if "managing_doctor" not in st.session_state:
    st.session_state.managing_doctor = None
if "assigned_hospital" not in st.session_state:
    st.session_state.assigned_hospital = None

if "registered_patients" not in st.session_state:
    st.session_state.registered_patients = {
        "9876543210": {"password": "password123", "name": "Ayush Saini"}
    }

if "hospitals" not in st.session_state:
    st.session_state.hospitals = {
        "City Care Hospital": {
            "hospital_id": "HOSP-101",
            "location": "Civil Lines, Near Station",
            "reception": "+91 9876543210",
            "beds": {
                "General Ward": {"total": 20, "booked": 5, "fee": 500, "floor": "1st Floor"},
                "Semi-Private Room": {"total": 10, "booked": 7, "fee": 1500, "floor": "2nd Floor"},
                "Private Room": {"total": 5, "booked": 4, "fee": 3500, "floor": "3rd Floor"},
                "ICU Bed": {"total": 8, "booked": 6, "fee": 5000, "floor": "Critical Care Unit"}
            },
            "doctors": {
                "Dr. Rahul Verma": "🟢 Available / Free", 
                "Dr. Priya Sen": "🔴 In Operation Theater (Busy)", 
                "Dr. Amit Verma": "🟢 Available / Free"
            },
            "assistants": {
                "Dr. Rahul Verma": "Dr. Aryan Katariya (Assistant ID: AST-101)",
                "Dr. Priya Sen": "Dr. Anjali Gupta (Assistant ID: AST-102)",
                "Dr. Amit Verma": "Dr. Saurabh Singh (Assistant ID: AST-103)"
            }
        },
        "Lifeline Multispecialty": {
            "hospital_id": "HOSP-202",
            "location": "Main Market Road",
            "reception": "+91 9123456789",
            "beds": {
                "General Ward": {"total": 15, "booked": 10, "fee": 400, "floor": "Ground Floor"},
                "Semi-Private Room": {"total": 8, "booked": 8, "fee": 1200, "floor": "1st Floor"},
                "Private Room": {"total": 4, "booked": 1, "fee": 3000, "floor": "2nd Floor"},
                "ICU Bed": {"total": 5, "booked": 5, "fee": 4500, "floor": "ICU Block"}
            },
            "doctors": {
                "Dr. Suresh Rao": "🟢 Available / Free", 
                "Dr. Neha Kapoor": "🟠 On Rounds", 
                "Dr. Anil Mehta": "🔴 In Surgery"
            },
            "assistants": {
                "Dr. Suresh Rao": "Dr. Manish Kumar (Assistant ID: AST-201)",
                "Dr. Neha Kapoor": "Dr. Pooja Sharma (Assistant ID: AST-202)",
                "Dr. Anil Mehta": "Dr. Vikram Joshi (Assistant ID: AST-203)"
            }
        }
    }

if "bed_status_grid" not in st.session_state:
    st.session_state.bed_status_grid = {}
    st.session_state.bed_discharge_times = {}
    
    for h_name, h_val in st.session_state.hospitals.items():
        st.session_state.bed_status_grid[h_name] = {}
        st.session_state.bed_discharge_times[h_name] = {}
        for c_name, c_val in h_val["beds"].items():
            st.session_state.bed_status_grid[h_name][c_name] = {}
            st.session_state.bed_discharge_times[h_name][c_name] = {}
            for b_id in range(1, c_val["total"] + 1):
                is_occ = (b_id <= c_val["booked"])
                st.session_state.bed_status_grid[h_name][c_name][b_id] = is_occ
                if is_occ:
                    st.session_state.bed_discharge_times[h_name][c_name][b_id] = random.choice(["Today @ 12:00 PM", "Today @ 04:00 PM", "Night @ 11:00 PM"])
                else:
                    st.session_state.bed_discharge_times[h_name][c_name][b_id] = "Available Now"

if "blood_banks" not in st.session_state:
    st.session_state.blood_banks = {
        "Red Cross Blood Bank": {"location": "Civil Lines", "contact": "+91 9811122333", "units": {"A+": 12, "B+": 5, "O+": 20, "AB-": 2}},
        "LifeCare Blood Center": {"location": "Station Road", "contact": "+91 9722233444", "units": {"A+": 4, "B+": 0, "O+": 8, "AB+": 3}}
    }

if "donors" not in st.session_state:
    st.session_state.donors = [
        {"name": "Rahul Verma", "type": "Organ & Blood Donor", "blood": "O+", "item": "Kidneys, Eyes & Blood Unit", "phone": "+91 9898989898", "status": "Pending Verification ⏳"}
    ]

if "blood_orders" not in st.session_state:
    st.session_state.blood_orders = []

if "ambulances" not in st.session_state:
    st.session_state.ambulances = [
        {"id": "AMB-101", "type": "Advanced Life Support (ALS)", "status": "🟢 Available", "driver": "Ramesh Kumar"}
    ]

if "emergency_alerts" not in st.session_state:
    st.session_state.emergency_alerts = []

if "bed_bookings" not in st.session_state:
    st.session_state.bed_bookings = []

if "notifications" not in st.session_state:
    st.session_state.notifications = []

if "patient_notifications" not in st.session_state:
    st.session_state.patient_notifications = []

if "complaints" not in st.session_state:
    st.session_state.complaints = []

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "assistant", "content": "Hello! I am your Swasthya Setu AI Medical Assistant. How can I assist you with emergency services, bed bookings, or health records today?"}
    ]

if "patient_health_records" not in st.session_state:
    st.session_state.patient_health_records = []

# --- EMERGENCY URL TRIGGER CHECK ---
query_params = st.query_params
if "alert" in query_params and query_params["alert"] == "true":
    url_patient = query_params.get("patient", "Emergency Patient")
    url_hospital = query_params.get("hospital", list(st.session_state.hospitals.keys())[0])
    url_condition = query_params.get("condition", "Critical Emergency via Direct Link")
    
    already_exists = any(a['patient'] == url_patient and a['hospital'] == url_hospital for a in st.session_state.emergency_alerts)
    if not already_exists:
        st.session_state.emergency_alerts.append({
            "patient": url_patient, "hospital": url_hospital, "condition": url_condition, 
            "eta": "5 Mins (Direct URL Alert)", "phone": "Not Provided", 
            "status": "🚨 RED ALERT ACTIVE", "forwarded_to": [], "notified": False
        })

# ==================== DEDICATED LOGIN / REGISTER / FORGOT SCREEN ====================
if not st.session_state.authenticated:
    st.sidebar.markdown(f"# 🏥 {t['title']}")
    st.sidebar.info(f"🔒 **{t['nav_title']}**\n\n{t['nav_desc']}")
    
    st.markdown(f"""
    <div style="text-align: center; margin-top: 20px; margin-bottom: 25px;">
        <h1 style="color: #38bdf8; font-size: 42px; margin-bottom: 8px;">🏥 {t['title']}</h1>
        <p style="color: #94a3b8; font-size: 18px;">{t['subtitle']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_l1, col_l2, col_l3 = st.columns([1, 2, 1])
    with col_l2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        
        portal_choice = st.selectbox(t['select_portal'], [t['patient_portal'], t['doctor_portal'], t['admin_portal']])
        st.markdown("---")
        
        if portal_choice == t['patient_portal']:
            pat_action = st.radio(t['choose_action'], [t['sign_in'], t['register'], t['forgot_pwd']], horizontal=True)
            
            if pat_action == t['sign_in']:
                st.subheader("👤 Patient Sign In")
                p_mob = st.text_input("Mobile Number", key="login_mob")
                p_pass = st.text_input("Password", type="password", key="login_pass")
                if st.button(f"🔑 {t['sign_in']}"):
                    if p_mob in st.session_state.registered_patients and st.session_state.registered_patients[p_mob]["password"] == p_pass:
                        st.session_state.authenticated = True
                        st.session_state.user_role = "Patient"
                        st.session_state.user_profile = st.session_state.registered_patients[p_mob]["name"]
                        st.session_state.managing_doctor = None
                        st.session_state.assigned_hospital = None
                        st.toast("Signed in successfully!", icon="✅")
                        st.rerun()
                    else:
                        st.error("Invalid mobile number or password! If new, please register first.")
                            
            elif pat_action == t['register']:
                st.subheader(f"📝 {t['register']}")
                r_name = st.text_input("Full Name", key="reg_name")
                r_mob = st.text_input("Mobile Number (Will be your ID)", key="reg_mob")
                r_pass = st.text_input("Create Password", type="password", key="reg_pass")
                if st.button(f"✨ {t['register']}"):
                    if r_name.strip() and r_mob.strip() and r_pass.strip():
                        if r_mob in st.session_state.registered_patients:
                            st.error("Mobile number already registered! Please sign in.")
                        else:
                            st.session_state.registered_patients[r_mob] = {"password": r_pass, "name": r_name.strip()}
                            st.session_state.authenticated = True
                            st.session_state.user_role = "Patient"
                            st.session_state.user_profile = r_name.strip()
                            st.session_state.managing_doctor = None
                            st.session_state.assigned_hospital = None
                            st.toast("Account registered and saved successfully!", icon="🎉")
                            st.rerun()
                    else:
                        st.error("Please fill all details.")
                            
            elif pat_action == t['forgot_pwd']:
                st.subheader(f"🔄 {t['forgot_pwd']}")
                f_mob = st.text_input("Enter Registered Mobile Number", key="fg_mob")
                f_new_pass = st.text_input("Enter New Password", type="password", key="fg_pass")
                f_confirm_pass = st.text_input("Confirm New Password", type="password", key="fg_conf")
                
                if st.button("🔄 Update Password"):
                    if f_mob.strip() and f_new_pass.strip():
                        if f_mob in st.session_state.registered_patients:
                            if f_new_pass == f_confirm_pass:
                                st.session_state.registered_patients[f_mob]["password"] = f_new_pass
                                st.toast("Password successfully reset! You can now sign in.", icon="🔐")
                                st.success("Password reset successfully! Switch to 'Sign In' tab to log in.")
                            else:
                                st.error("New passwords do not match!")
                        else:
                            st.error("This mobile number is not registered in our database!")
                    else:
                        st.error("Please fill in all fields.")
                            
        elif portal_choice == t['doctor_portal']:
            st.subheader("👨‍⚕️ Doctor & Assistant Portal Sign In")
            login_type = st.radio("Logging In As:", ["Primary Doctor", "Doctor's Assistant"], horizontal=True, key="doc_login_type")
            
            hosp_sel = st.selectbox("Select Hospital Network", list(st.session_state.hospitals.keys()), key="doc_login_hosp")
            h_meta = st.session_state.hospitals[hosp_sel]
            
            doc_name_sel = st.selectbox("Select Doctor Profile", list(h_meta["doctors"].keys()), key="doc_sel_profile")
            
            if login_type == "Primary Doctor":
                doc_id_input = st.text_input("Doctor ID (Use: 9999)", key="doc_id_field")
            else:
                st.info(f"Assigned Assistant: **{h_meta['assistants'].get(doc_name_sel, 'Dr. Aryan Katariya')}**")
                doc_id_input = st.text_input("Assistant ID / Code (e.g. AST-101 / Use: 9999)", key="ast_id_field")
                
            doc_pass = st.text_input("Password (Use: doc123)", type="password", value="doc123", key="doc_pass_field")
            hospital_id_check = st.text_input("Hospital ID Verification (e.g., HOSP-101 or HOSP-202)", key="doc_hosp_id_field")
            
            if st.button("👨‍⚕️ Login to Portal", key="doc_login_btn"):
                if doc_id_input.strip() and doc_pass == "doc123" and hospital_id_check.strip() == h_meta["hospital_id"]:
                    st.session_state.authenticated = True
                    st.session_state.assigned_hospital = hosp_sel
                    if login_type == "Doctor's Assistant":
                        st.session_state.user_role = "Assistant Doctor"
                        st.session_state.user_profile = h_meta["assistants"].get(doc_name_sel, "Dr. Aryan Katariya (Assistant)")
                        st.session_state.managing_doctor = doc_name_sel
                    else:
                        st.session_state.user_role = "Doctor"
                        st.session_state.user_profile = doc_name_sel
                        st.session_state.managing_doctor = doc_name_sel
                    st.toast(f"Welcome {st.session_state.user_profile} at {hosp_sel}!", icon="👨‍⚕️")
                    st.rerun()
                else:
                    st.error("Invalid ID, Password (doc123), or incorrect Hospital ID!")
                        
        elif portal_choice == t['admin_portal']:
            st.subheader(f"⚙️ Hospital Admin Sign In")
            admin_hosp_sel = st.selectbox("Select Hospital Network", list(st.session_state.hospitals.keys()), key="adm_login_hosp")
            adm_meta = st.session_state.hospitals[admin_hosp_sel]
            
            admin_id_input = st.text_input("Admin ID (Use: 7777)", key="adm_id_field")
            admin_pass = st.text_input("Admin Password (Use: admin123)", type="password", value="admin123", key="adm_pass_field")
            admin_hosp_id = st.text_input("Hospital ID Verification (e.g., HOSP-101 or HOSP-202)", key="adm_hosp_id_field")
            
            if st.button(f"⚙️ Login as Admin", key="adm_login_btn"):
                if admin_id_input == "7777" and admin_pass == "admin123" and admin_hosp_id.strip() == adm_meta["hospital_id"]:
                    st.session_state.authenticated = True
                    st.session_state.user_role = "Admin"
                    st.session_state.user_profile = f"Chief Admin — {admin_hosp_sel}"
                    st.session_state.assigned_hospital = admin_hosp_sel
                    st.session_state.managing_doctor = None
                    st.toast("Admin Access Granted!", icon="⚙️")
                    st.rerun()
                else:
                    st.error("Invalid Admin ID (7777), Password (admin123), or incorrect Hospital ID!")
                        
        st.markdown('</div>', unsafe_allow_html=True)
    st.stop()  # Stops execution here if not authenticated!

# ==================== AUTHENTICATED WORKSPACE ====================
user_role = st.session_state.user_role
user_profile = st.session_state.user_profile

st.sidebar.markdown(f"# 🏥 {t['title']}")
st.sidebar.markdown(f"""
<div class="profile-card">
    <p style="margin: 0; font-size: 13px; color: #94a3b8;">Logged in Profile:</p>
    <h4 style="margin: 4px 0; color: #38bdf8;">{user_profile}</h4>
    <p style="margin: 0; font-size: 12px; color: #34d399; font-weight: bold;">● Role: {user_role}</p>
</div>
""", unsafe_allow_html=True)

if st.sidebar.button(t['logout']):
    st.session_state.authenticated = False
    st.session_state.user_role = None
    st.session_state.user_profile = None
    st.session_state.managing_doctor = None
    st.session_state.assigned_hospital = None
    st.toast("Logged out securely!", icon="🚪")
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧭 Navigation Menu")

if user_role == "Patient":
    nav_options = [
        t['patient_dashboard'], 
        t['ai_vault'],
        t['tickets'],
        t['bed_booking'],
        t['live_bed_status'], 
        t['blood_order'],
        t['emergency_alert'], 
        t['ambulance_dispatch'], 
        t['ambulance_track'],
        t['ot_status'], 
        t['donor_registry'], 
        t['grievance']
    ]
elif user_role == "Doctor":
    nav_options = [
        t['doctor_dashboard'],
        t['doc_notifications'],
        t['doc_opd'],
        t['ot_status'],
        t['ai_vault']
    ]
elif user_role == "Assistant Doctor":
    managing_doc_name = st.session_state.get("managing_doctor", "Doctor")
    doc_status = "Unknown"
    for h_info in st.session_state.hospitals.values():
        if managing_doc_name in h_info["doctors"]:
            doc_status = h_info["doctors"][managing_doc_name]
            break
    if "Busy" in doc_status or "Surgery" in doc_status or "Rounds" in doc_status:
        st.sidebar.warning(f"⚠️ Primary Doctor **{managing_doc_name}** is **{doc_status}**. Cover Assistant portal active.")
    else:
        st.sidebar.info(f"ℹ️ Primary Doctor **{managing_doc_name}** is **{doc_status}**.")
    
    nav_options = [
        t['doctor_dashboard'],
        t['doc_notifications'],
        t['doc_opd'],
        t['ot_status']
    ]
elif user_role == "Admin":
    nav_options = [
        t['admin_dashboard'],
        t['admin_control'],
        t['admin_beds'],
        t['admin_bed_management'],
        t['admin_doctor_management'],
        t['admin_blood'],
        t['ot_status'],
        t['ai_vault']
    ]

page = st.sidebar.radio("Go to", nav_options)

# ==================== DYNAMIC THEME BACKGROUND INJECTOR ====================
if page in [t['blood_order'], t['admin_blood']]:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(127, 29, 29, 0.85), rgba(15, 23, 42, 0.95)), 
                        url("https://images.unsplash.com/photo-1615461066841-6116e61058f4?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page in [t['ambulance_dispatch'], t['emergency_alert'], t['admin_control'], t['ambulance_track']]:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(185, 28, 28, 0.82), rgba(15, 23, 42, 0.95)), 
                        url("https://images.unsplash.com/photo-1571772996211-2f02c9727629?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page in [t['bed_booking'], t['live_bed_status'], t['admin_beds'], t['admin_bed_management'], t['admin_doctor_management']]:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(15, 23, 42, 0.88), rgba(30, 41, 59, 0.94)), 
                        url("https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page == t['tickets']:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(15, 23, 42, 0.85), rgba(30, 41, 59, 0.92)), 
                        url("https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page == t['ai_vault']:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(15, 23, 42, 0.85), rgba(30, 41, 59, 0.92)), 
                        url("https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page == t['donor_registry']:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(6, 78, 59, 0.85), rgba(15, 23, 42, 0.95)), 
                        url("https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)
elif page == t['ot_status']:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(30, 58, 138, 0.85), rgba(15, 23, 42, 0.95)), 
                        url("https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=1920&q=80") !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }
        </style>
    """, unsafe_allow_html=True)

# ==================== 1. SEPARATE DASHBOARDS ====================

# --- PATIENT HEALTH DASHBOARD ---
if page == t['patient_dashboard']:
    st.title(f"🏥 Patient Health Dashboard — Welcome, {user_profile}")
    st.markdown("Find your nearest hospital networks, live bed availability, specialist doctors, and direct reception helplines.")
    st.markdown("---")
    
    st.subheader("📍 Nearest Hospital Networks & Live Status")
    for h_name, h_info in st.session_state.hospitals.items():
        free_beds_count = sum([1 for c_name in h_info["beds"] for b_id, occ in st.session_state.bed_status_grid[h_name][c_name].items() if not occ])
        total_docs_count = len(h_info["doctors"])
        free_docs_count = sum([1 for status in h_info["doctors"].values() if "Available" in status])
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h3>🏨 {h_name}</h3>
            <p><b>📍 Location / Area:</b> {h_info['location']}</p>
            <p><b>📞 Reception Contact Number:</b> <code style="font-size: 16px; color: #38bdf8;">{h_info['reception']}</code></p>
            <p><b>🛏️ Total Free Beds Available:</b> <b style="color: #34d399;">{free_beds_count} Beds Ready</b></p>
            <p><b>👨‍⚕️ Specialist Doctors On Duty:</b> {free_docs_count} / {total_docs_count} Available</p>
            <hr style="border-color: rgba(56,189,248,0.2);">
        """, unsafe_allow_html=True)
        
        st.write("**Specialist Doctors & Live Status:**")
        for doc, stat in h_info["doctors"].items():
            st.write(f"- 🩺 {doc}: {stat}")
        st.markdown("</div>", unsafe_allow_html=True)

# --- DOCTOR COMMAND DASHBOARD & ROUNDS ---
elif page == t['doctor_dashboard']:
    target_doc = user_profile if user_role == "Doctor" else st.session_state.get("managing_doctor")
    current_hosp = st.session_state.get("assigned_hospital", "City Care Hospital")
    st.title(f"👨‍⚕️ Doctor Dashboard — {target_doc} ({current_hosp})")
    st.markdown("Monitor today's appointments, active patient rounds categorized by hospital wards and rooms.")
    st.markdown("---")
    
    assigned_admissions = [b for b in st.session_state.bed_bookings if b['doctor'] == target_doc and b['hospital'] == current_hosp and b['status'] == "Approved ✅"]
    
    gen_patients = [a for a in assigned_admissions if "General" in a['category']]
    semi_patients = [a for a in assigned_admissions if "Semi-Private" in a['category']]
    pvt_patients = [a for a in assigned_admissions if "Private" in a['category']]
    icu_patients = [a for a in assigned_admissions if "ICU" in a['category']]
    
    col_d1, col_d2, col_d3 = st.columns(3)
    with col_d1:
        st.metric("Today's Total Appointments", len(assigned_admissions) + 4)
    with col_d2:
        st.metric("Admitted Patients for Rounds", len(assigned_admissions))
    with col_d3:
        st.metric("Critical ICU Cases", len(icu_patients))
        
    st.markdown("---")
    st.subheader(f"🏥 Patient Rounds Breakdown at {current_hosp}")
    
    col_w1, col_w2 = st.columns(2)
    
    with col_w1:
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🛏️ General Ward Rounds</h4>
            <p><b>Assigned Patients:</b> {len(gen_patients)}</p>
        """, unsafe_allow_html=True)
        if gen_patients:
            for p in gen_patients:
                st.write(f"- **{p['patient']}** (Room: `{p['room']}`, Bed: `{p['bed']}`)")
        else:
            st.write("- *No active General Ward patients assigned.*")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🚪 Semi-Private Room Rounds</h4>
            <p><b>Assigned Patients:</b> {len(semi_patients)}</p>
        """, unsafe_allow_html=True)
        if semi_patients:
            for p in semi_patients:
                st.write(f"- **{p['patient']}** (Room: `{p['room']}`, Bed: `{p['bed']}`)")
        else:
            st.write("- *No active Semi-Private patients assigned.*")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_w2:
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🚪 Private Room Rounds</h4>
            <p><b>Assigned Patients:</b> {len(pvt_patients)}</p>
        """, unsafe_allow_html=True)
        if pvt_patients:
            for p in pvt_patients:
                st.write(f"- **{p['patient']}** (Room: `{p['room']}`, Bed: `{p['bed']}`)")
        else:
            st.write("- *No active Private Room patients assigned.*")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🚨 Critical Care / ICU Rounds</h4>
            <p><b>Assigned Patients:</b> {len(icu_patients)}</p>
        """, unsafe_allow_html=True)
        if icu_patients:
            for p in icu_patients:
                st.write(f"- **{p['patient']}** (Unit: `{p['room']}`, Bed: `{p['bed']}`)")
        else:
            st.write("- *No active ICU patients assigned.*")
        st.markdown("</div>", unsafe_allow_html=True)

# --- ADMIN COMMAND DASHBOARD (WITH LIVE BEDS, TIMINGS & 1-CLICK UPDATES) ---
elif page == t['admin_dashboard']:
    admin_hosp = st.session_state.get("assigned_hospital", "City Care Hospital")
    st.title(f"⚙️ Admin Command Dashboard — {admin_hosp}")
    st.markdown("Direct command hub with live bed occupancy, estimated freeing times, and 1-click status toggles.")
    st.markdown("---")
    
    total_beds = sum([sum([1 for b_id, occupied in st.session_state.bed_status_grid[admin_hosp][c_name].items() if not occupied]) for c_name in st.session_state.hospitals[admin_hosp]["beds"]])
    total_blood = sum([sum(bb['units'].values()) for bb in st.session_state.blood_banks.values()])
    pending_bookings = [b for b in st.session_state.bed_bookings if b['hospital'] == admin_hosp and b['status'] == "Pending Admin Approval"]
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="🛏️ Total Free Beds", value=total_beds)
    with col2:
        st.metric(label="🩸 Blood Units Stock", value=total_blood)
    with col3:
        st.metric(label="⏳ Pending Bed Updates", value=len(pending_bookings))
    with col4:
        st.metric(label="💡 Registered Donors", value=len(st.session_state.donors))

    st.markdown("---")
    
    # Section 1: Direct Live Bed Occupancy & 1-Click Status Toggles with Discharge Times
    st.subheader(f"🏢 Live Bed Occupancy & 1-Click Status Updates at {admin_hosp}")
    adm_mgmt_data = st.session_state.hospitals[admin_hosp]
    
    for cat_name, cat_info in adm_mgmt_data["beds"].items():
        total = cat_info["total"]
        floor = cat_info["floor"]
        free_cnt = sum([1 for b_id, occ in st.session_state.bed_status_grid[admin_hosp][cat_name].items() if not occ])
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🏷️ {cat_name} | Floor: <code>{floor}</code> | Free: <b>{free_cnt}</b> / Total: {total}</h4>
        """, unsafe_allow_html=True)
        
        cols = st.columns(4)
        for b_idx in range(1, total + 1):
            with cols[(b_idx - 1) % 4]:
                is_occ = st.session_state.bed_status_grid[admin_hosp][cat_name][b_idx]
                badge = "🔴 Occupied" if is_occ else "🟢 Free / Available"
                room_num = f"RM-{100 + b_idx}"
                bed_num = f"Bed-{b_idx}"
                free_time = st.session_state.bed_discharge_times[admin_hosp][cat_name].get(b_idx, "Today @ 12:00 PM")
                
                if is_occ:
                    st.error(f"**{room_num} / {bed_num}**\n\n{badge}\n⏱️ Frees: **{free_time}**")
                    if st.button(f"Mark Free 🟢 ({bed_num})", key=f"dash_free_{admin_hosp}_{cat_name}_{b_idx}"):
                        st.session_state.bed_status_grid[admin_hosp][cat_name][b_idx] = False
                        st.session_state.bed_discharge_times[admin_hosp][cat_name][b_idx] = "Available Now"
                        st.toast(f"Bed {bed_num} marked as Free!", icon="🟢")
                        st.rerun()
                else:
                    st.success(f"**{room_num} / {bed_num}**\n\n{badge}\nReady")
                    if st.button(f"Mark Occupied 🔴 ({bed_num})", key=f"dash_occu_{admin_hosp}_{cat_name}_{b_idx}"):
                        st.session_state.bed_status_grid[admin_hosp][cat_name][b_idx] = True
                        st.session_state.bed_discharge_times[admin_hosp][cat_name][b_idx] = random.choice(["Today @ 12:00 PM", "Today @ 04:00 PM", "Night @ 11:00 PM"])
                        st.toast(f"Bed {bed_num} marked as Occupied!", icon="🔴")
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    
    # Section 2: Pending Bookings Approval
    st.subheader("⏳ Pending Bed Bookings & Approvals")
    if not pending_bookings:
        st.info("No pending fast-track bed bookings awaiting approval.")
    else:
        for idx, booking in enumerate(pending_bookings):
            st.markdown(f"""
            <div class="popup-alert">
                <p><b>Booking ID:</b> `{booking['id']}` | <b>Hospital:</b> {booking['hospital']}</p>
                <p><b>Patient:</b> {booking['patient']} (`{booking['phone']}`) | <b>Category:</b> {booking['category']}</p>
                <p><b>Room:</b> {booking['room']} | <b>Bed:</b> {booking['bed']} | <b>Doctor:</b> {booking['doctor']}</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"⚡ Approve Booking ({booking['id']})", key=f"dash_approve_bk_{idx}"):
                for b_item in st.session_state.bed_bookings:
                    if b_item['id'] == booking['id']:
                        b_item['status'] = "Approved ✅"
                
                notif_msg = f"New Admission: Patient {booking['patient']} admitted under {booking['doctor']} in {booking['category']} ({booking['floor']}), Room: {booking['room']}, {booking['bed']}."
                st.session_state.notifications.append({
                    "doctor": booking['doctor'], "hospital": booking['hospital'], "patient": booking['patient'],
                    "category": booking['category'], "floor": booking['floor'], "room": booking['room'],
                    "bed": booking['bed'], "message": notif_msg
                })
                st.session_state.patient_notifications.append({
                    "hospital": booking['hospital'], "patient": booking['patient'], "phone": booking['phone'],
                    "category": booking['category'], "floor": booking['floor'], "room": booking['room'],
                    "bed": booking['bed'], "doctor": booking['doctor'], "fee": booking['fee']
                })
                st.toast(f"Booking {booking['id']} approved successfully!", icon="✅")
                st.rerun()

    st.markdown("---")
    
    # Section 3: Blood Stock & Donors
    col_db1, col_db2 = st.columns(2)
    with col_db1:
        st.subheader("🩸 1-Click Blood Stock Update")
        with st.form("dash_quick_blood_form"):
            dash_bb_sel = st.selectbox("Select Blood Center", list(st.session_state.blood_banks.keys()))
            dash_grp = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
            dash_add_units = st.number_input("Add Units Arrived", min_value=1, max_value=50, value=5)
            
            if st.form_submit_button("⚡ 1-Click Update Stock"):
                current_units = st.session_state.blood_banks[dash_bb_sel]["units"].get(dash_grp, 0)
                st.session_state.blood_banks[dash_bb_sel]["units"][dash_grp] = current_units + dash_add_units
                st.toast(f"Added {dash_add_units} units of {dash_grp}!", icon="🩸")
                st.success(f"Stock updated! Total {dash_grp} units: **{current_units + dash_add_units}**")

    with col_db2:
        st.subheader("💡 Donor Verification (1-Click)")
        if not st.session_state.donors:
            st.info("No donors registered.")
        else:
            for d_idx, donor in enumerate(st.session_state.donors):
                st.write(f"- **{donor['name']}** ({donor['blood']}) - Status: {donor.get('status', 'Pending')}")
                if donor.get('status', '') != "Verified & Active ✅":
                    if st.button(f"⚡ Verify ({donor['name']})", key=f"dash_ver_donor_{d_idx}"):
                        st.session_state.donors[d_idx]['status'] = "Verified & Active ✅"
                        st.toast(f"Donor {donor['name']} verified!", icon="💡")
                        st.rerun()

# ==================== 2. AI CHATBOT & PHR ====================
elif page == t['ai_vault']:
    st.title(f"🤖 {t['title']} AI Assistant & Health Vault")
    st.markdown("Ask anything regarding hospital facilities, bed categories, blood units, or analyze your personal health records (PHR).")
    st.markdown("---")
    
    st.markdown(f"""
    <div style="text-align: center; background: linear-gradient(135deg, rgba(14, 165, 233, 0.85), rgba(30, 41, 59, 0.92)); border: 2px solid #38bdf8; padding: 25px; border-radius: 14px; margin-bottom: 25px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
        <h2 style="color: #ffffff; margin: 0 0 10px 0; font-weight: 800; letter-spacing: 1px; text-shadow: 0 2px 4px rgba(0,0,0,0.4);">🙏 {TRANSLATIONS[st.session_state.language]['motto']}</h2>
        <p style="color: #e2e8f0; margin: 0; font-size: 16px; font-weight: 500;">Dedicated Medical Team & AI Assistance at your service 24/7</p>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("📂 Upload & Analyze Personal Health Records (PHR)", expanded=False):
        uploaded_report = st.file_uploader("Upload Lab Report / Prescription (PDF or Image)", type=["pdf", "png", "jpg", "txt"])
        report_notes = st.text_area("Or type/paste health vitals description (e.g., BP: 120/80, Sugar: 110 mg/dL)")
        
        if st.button("Analyze Health Record"):
            if uploaded_report is not None or report_notes.strip():
                analysis_summary = f"Analyzed Record: Vitals appear stable. Recommendation: Routine checkup with General Physician. Notes: {report_notes if report_notes else 'Lab file verified'}"
                st.session_state.patient_health_records.append(analysis_summary)
                st.success("✅ Health Record successfully analyzed and saved in secure vault!")
                st.info(analysis_summary)
            else:
                st.error("Please upload a file or write health details.")
                
    st.markdown("---")
    st.subheader("💬 AI Conversation")

    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    typed_query = st.chat_input("Type your question regarding beds, doctors, blood, or records...")
    
    if typed_query:
        st.session_state.chat_messages.append({"role": "user", "content": typed_query})
        with st.chat_message("user"):
            st.markdown(typed_query)
            
        resp = "I am trained exclusively on Swasthya Setu platform features. You can check bed availability, trigger emergency alerts, or order blood units from the sidebar menu."
        query_lower = typed_query.lower()
        
        if "icu" in query_lower or "bed" in query_lower:
            resp = "City Care Hospital and Lifeline Multispecialty have ICU and General Ward beds available. Book instantly with online QR fee payment in 'Hospital Beds & QR Fee Booking'."
        elif "ticket" in query_lower or "admission" in query_lower:
            resp = "You can view your verified admission pass and room location under 'My Admission Tickets & Passes'."
        elif "blood" in query_lower:
            resp = "You can order blood units directly from verified blood centers using 'Direct Blood Bank Order'."
        elif "health record" in query_lower or "report" in query_lower:
            if st.session_state.patient_health_records:
                resp = f"Here is your latest stored health record analysis: {st.session_state.patient_health_records[-1]}"
            else:
                resp = "No health records found in your vault. Please upload a report using the expander above."
                
        st.session_state.chat_messages.append({"role": "assistant", "content": resp})
        with st.chat_message("assistant"):
            st.markdown(resp)

# ==================== 3. PATIENT ADMISSION TICKETS ====================
elif page == t['tickets']:
    st.title("📱 Patient Notification Center & Admission Tickets")
    st.markdown("Your confirmed admission passes, assigned doctor, and room/floor details.")
    st.markdown("---")
    
    if len(st.session_state.patient_notifications) == 0:
        st.info("No approved admission passes found. Once admin approves your fee payment, your ticket will appear here.")
    else:
        for idx, pnotif in enumerate(st.session_state.patient_notifications):
            st.markdown(f"""
            <div class="popup-alert">
                <h3>🎫 Admission Ticket Pass #{idx+1}</h3>
                <p><b>Patient Name:</b> {pnotif['patient']} (`{pnotif['phone']}`)</p>
                <p><b>Hospital Name:</b> {pnotif['hospital']}</p>
                <p><b>Bed Category:</b> {pnotif['category']}</p>
                <p><b>Assigned Doctor:</b> 👨‍⚕️ <b>{pnotif['doctor']}</b></p>
                <p><b>Floor Location:</b> 📍 <code>{pnotif['floor']}</code></p>
                <p><b>Room Number:</b> 🚪 <code>{pnotif['room']}</code></p>
                <p><b>Bed Number:</b> 🛏️ <code>{pnotif['bed']}</code></p>
                <p><b>Status:</b> Verified & Approved by Admin ✅</p>
            </div>
            """, unsafe_allow_html=True)
            st.info("💚 **Don't worry, we are always here for you.** Your bed is reserved, and your medical team is ready for your arrival.")
            st.markdown("---")

# ==================== 4. HOSPITAL BEDS & QR BOOKING ====================
elif page == t['bed_booking']:
    st.title("🛏️ Hospital Beds by Category, Fees & QR Code Booking")
    st.markdown("Check precise room availability (General, Semi-Private, Private, ICU), scan QR to pay online, and submit for admin approval.")
    st.markdown("---")
    
    sel_hosp = st.selectbox("Select Hospital", list(st.session_state.hospitals.keys()))
    h_data = st.session_state.hospitals[sel_hosp]
    
    st.subheader(f"📋 Bed Availability & Fee Structure at {sel_hosp}")
    
    for cat_name, cat_info in h_data["beds"].items():
        free_count = sum([1 for b_id, occ in st.session_state.bed_status_grid[sel_hosp][cat_name].items() if not occ])
        badge = "🟢" if free_count > 3 else "🟠" if free_count > 0 else "🔴"
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h3>{badge} {cat_name}</h3>
            <p><b>Floor Location:</b> {cat_info['floor']}</p>
            <p><b>Available / Total:</b> {free_count} / {cat_info['total']} ({cat_info['total'] - free_count} Booked)</p>
            <p><b>Tariff / Fee:</b> ₹{cat_info['fee']}</p>
        </div>
        """, unsafe_allow_html=True)
            
    st.subheader("💳 Book Bed & Pay Fees via QR Code")
    b_cat = st.selectbox("Select Bed Category to Book", list(h_data["beds"].keys()))
    pat_name = st.text_input("Patient Full Name", value=user_profile if user_role == "Patient" else "")
    pat_phone = st.text_input("Patient Phone Number", value="9876543210")
    assign_doc = st.selectbox("Assign Doctor / Specialist", list(h_data["doctors"].keys()))
    
    selected_fee = h_data["beds"][b_cat]["fee"]
    selected_floor = h_data["beds"][b_cat]["floor"]
    
    st.image(f"https://api.qrserver.com/v1/create-qr-code/?size=160x160&data=UPI://pay?pa=swasthyasetu@upi&pn=SwasthyaSetuHospital&am={selected_fee}", caption=f"Scan & Pay ₹{selected_fee} via any UPI App")
    payment_done = st.checkbox("I have scanned the QR code and completed the online fee payment")
    
    if st.button("Submit Booking for Admin Approval"):
        if pat_name.strip() and pat_phone.strip():
            if payment_done:
                free_bed_id = None
                for b_id, occ in st.session_state.bed_status_grid[sel_hosp][b_cat].items():
                    if not occ:
                        free_bed_id = b_id
                        break
                
                if free_bed_id is not None:
                    booking_id = f"BK-{len(st.session_state.bed_bookings) + 901}"
                    assigned_room_no = f"RM-{100 + free_bed_id}"
                    assigned_bed_no = f"Bed-{free_bed_id}"
                    
                    st.session_state.bed_bookings.append({
                        "id": booking_id, "hospital": sel_hosp, "patient": pat_name,
                        "category": b_cat, "floor": selected_floor, "room": assigned_room_no,
                        "bed": assigned_bed_no, "doctor": assign_doc, "fee": f"₹{selected_fee}", 
                        "phone": pat_phone, "status": "Pending Admin Approval"
                    })
                    st.toast("🔔 Booking sent to Admin for approval!", icon="✅")
                    st.success(f"Payment Details Submitted! Booking ID: `{booking_id}` is sent to Admin.")
                else:
                    st.error("Sorry! All beds in this category are fully booked.")
            else:
                st.error("Please check the box confirming fee payment.")
        else:
            st.error("Please fill in patient name and phone number.")

# ==================== 4.5 CLEAN PATIENT LIVE BED STATUS & FLOOR TRACKER ====================
elif page == t['live_bed_status']:
    st.title("🏢 Live Bed Status & Floor Tracker")
    st.markdown("Real-time floor-wise and room-wise bed availability for patients to inspect before booking.")
    st.markdown("---")
    
    sel_pat_hosp = st.selectbox("Select Hospital Network", list(st.session_state.hospitals.keys()), key="pat_hosp_sel")
    pat_mgmt_data = st.session_state.hospitals[sel_pat_hosp]
    
    st.subheader(f"📍 Floor & Room Occupancy Grid — {sel_pat_hosp}")
    
    for cat_name, cat_info in pat_mgmt_data["beds"].items():
        total = cat_info["total"]
        floor = cat_info["floor"]
        free_count = sum([1 for b_id, occ in st.session_state.bed_status_grid[sel_pat_hosp][cat_name].items() if not occ])
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🏷️ Category: <b>{cat_name}</b> | Floor: <code>{floor}</code></h4>
            <p><b>Total Capacity:</b> {total} | <b>Occupied:</b> {total - free_count} | <b>Available:</b> {free_count}</p>
            <hr style="border-color: rgba(56,189,248,0.2);">
        """, unsafe_allow_html=True)
        
        cols = st.columns(4)
        for b_idx in range(1, total + 1):
            with cols[(b_idx - 1) % 4]:
                is_occupied = st.session_state.bed_status_grid[sel_pat_hosp][cat_name][b_idx]
                badge = "🔴 Occupied" if is_occupied else "🟢 Free / Available"
                room_num = f"RM-{100 + b_idx}"
                bed_num = f"Bed-{b_idx}"
                
                if is_occupied:
                    st.error(f"**{room_num} / {bed_num}**\n\nStatus: {badge}")
                else:
                    st.success(f"**{room_num} / {bed_num}**\n\nStatus: {badge}\nReady for Booking")
        st.markdown("</div>", unsafe_allow_html=True)

# ==================== 5. BLOOD BANK DIRECT ORDER ====================
elif page == t['blood_order']:
    st.title("🩸 Direct Blood Bank Inventory & Instant Order Portal")
    st.markdown("Order blood units directly from verified blood centers across the city with express dispatch.")
    st.markdown("---")
    
    sel_bb_ord = st.selectbox("Select Blood Bank Center", list(st.session_state.blood_banks.keys()))
    bb_data = st.session_state.blood_banks[sel_bb_ord]
    
    cols = st.columns(4)
    i = 0
    for grp, cnt in bb_data["units"].items():
        with cols[i % 4]:
            badge = "🟢" if cnt > 5 else "🟠" if cnt > 0 else "🔴"
            st.metric(label=f"{badge} Group {grp}", value=f"{cnt} Units")
        i += 1
        
    st.markdown("---")
    ord_patient = st.text_input("Patient Name", value=user_profile if user_role == "Patient" else "")
    ord_grp = st.selectbox("Required Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
    ord_units = st.number_input("Units Required", min_value=1, max_value=10, value=1)
    ord_hospital = st.text_input("Delivery Hospital / Location", value="Civil Hospital Meerut")
    ord_phone = st.text_input("Contact Number", value="9876543210")
    
    if st.button("🚀 Place Blood Order"):
        if ord_patient.strip() and ord_hospital.strip() and ord_phone.strip():
            order_id = f"BLOOD-ORD-{len(st.session_state.blood_orders) + 101}"
            st.session_state.blood_orders.append({
                "id": order_id, "blood_bank": sel_bb_ord, "patient": ord_patient,
                "group": ord_grp, "units": ord_units, "hospital": ord_hospital,
                "phone": ord_phone, "status": "Pending Dispatch"
            })
            st.toast("🔔 Blood order submitted to admin!", icon="🩸")
            st.success(f"Blood Order Placed Successfully! Order ID: `{order_id}`.")
        else:
            st.error("Please fill all mandatory fields.")

# ==================== 6. EMERGENCY ALERTS & URL ====================
elif page == t['emergency_alert']:
    st.title("🚨 Live Emergency Inbound Alert & URL Trigger")
    st.error("🚨 Generate a direct emergency URL link or transmit instant alerts so hospital trauma staff & OT stay fully prepared!")
    st.markdown("---")
    
    tab_u1, tab_u2 = st.tabs(["Send Direct Alert", "Generate Emergency Alert URL"])
    
    with tab_u1:
        p_name = st.text_input("Patient Full Name", value=user_profile if user_role == "Patient" else "")
        h_target = st.selectbox("Select Hospital to Alert", list(st.session_state.hospitals.keys()))
        condition = st.text_area("Emergency Condition (e.g., Severe Chest Pain, Major Accident)")
        eta = st.selectbox("Estimated Time of Arrival (ETA)", ["5 Mins Away", "10 Mins Away", "15 Mins Away", "In Ambulance"])
        phone = st.text_input("Contact Phone Number", value="9876543210")
        
        if st.button("🚨 TRANSMIT EMERGENCY ALERT TO HOSPITAL"):
            if p_name.strip() and condition.strip():
                alert_data = {
                    "patient": p_name, "hospital": h_target, "condition": condition, 
                    "eta": eta, "phone": phone, "status": "🚨 RED ALERT ACTIVE",
                    "forwarded_to": [], "notified": True
                }
                st.session_state.emergency_alerts.append(alert_data)
                st.toast(f"🚨 EMERGENCY ALERT TRANSMITTED for {p_name}!", icon="🚨")
                st.success(f"🚨 EMERGENCY ALERT SENT SUCCESSFULLY to {h_target}!")
            else:
                st.error("Please fill in patient name and condition description.")
                    
    with tab_u2:
        st.subheader("🔗 Generate Custom Emergency URL Link")
        url_pat = st.text_input("Patient Name for URL", value="Aman Kumar")
        url_hosp = st.selectbox("Hospital for URL", list(st.session_state.hospitals.keys()), key="url_hosp_select")
        url_cond = st.text_input("Emergency Notes", value="Accident / Severe Injury")
        
        base_url = "http://localhost:8501/"
        generated_link = f"{base_url}?alert=true&patient={url_pat.replace(' ', '+')}&hospital={url_hosp.replace(' ', '+')}&condition={url_cond.replace(' ', '+')}"
        
        st.info("Copy this custom emergency link and test it:")
        st.code(generated_link, language="markdown")

# ==================== 7. AMBULANCE DISPATCH ====================
elif page == t['ambulance_dispatch']:
    st.title("🚑 Emergency Dispatch & Ambulance Tracking")
    st.error("🚨 EMERGENCY HELPLINE: Ambulance (102/108) | Control Room (+91 1800-112-999)")
    st.markdown("---")
    
    pat_name = st.text_input("Patient Name", value=user_profile if user_role == "Patient" else "")
    pickup_loc = st.text_input("Pickup Location / Address")
    if st.button("🚨 Dispatch Ambulance Now"):
        if pat_name.strip() and pickup_loc.strip():
            st.toast("🔔 Ambulance dispatch confirmed!", icon="🚑")
            st.success(f"Ambulance dispatched for {pat_name} from {pickup_loc}!")
            st.info("Estimated Arrival Time: **6 Minutes** | Driver Contact: `+91 9891234567`")
        else:
            st.error("Please enter patient name and location.")

# ==================== 7.5 LIVE GPS AMBULANCE TRACKING ====================
elif page == t['ambulance_track']:
    st.title("🗺️ Live GPS Ambulance Tracking")
    st.markdown("Real-time tracking of dispatched emergency vehicles across city coordinates with automated ETA and driver communications.")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ **Ambulance Unit #104** Active & Dispatched")
        st.write("**Driver Name:** Ramesh Kumar (+91 98765 43210)")
        st.write("**Vehicle Number:** UP-15-BR-4022")
        st.write("**Estimated Time of Arrival (ETA):** **4 Minutes**")
        st.write("**Current Coordinates:** Latitude 28.9845, Longitude 77.7064")
        st.markdown("---")
        st.write("Hospital Destination: **AIIMS Central Emergency Ward**")
        st.info("💬 **Twilio SMS Status:** Emergency dispatch details and live tracking link sent successfully to patient & driver mobile numbers.")
    
    with col2:
        st.markdown("### 🗺️ Live Dispatch Map Simulation")
        map_data = pd.DataFrame({
            'lat': [28.9845 + random.uniform(-0.001, 0.001)],
            'lon': [77.7064 + random.uniform(-0.001, 0.001)]
        })
        st.map(map_data, zoom=14)
        
    if st.button("Refresh GPS Location"):
        st.rerun()

# ==================== 8. LIVE OT & DOCTOR STATUS ====================
elif page == t['ot_status']:
    st.title("🩺 Live Operation Theater (OT) & Doctor Availability Status")
    st.markdown("Real-time tracking of active surgeries and specialist availability across all hospital networks.")
    st.markdown("---")
    
    if user_role == "Doctor" or user_role == "Assistant Doctor":
        target_doc = user_profile if user_role == "Doctor" else st.session_state.get("managing_doctor")
        doc_hospital = None
        for h_name, h_info in st.session_state.hospitals.items():
            if target_doc in h_info["doctors"]:
                doc_hospital = h_name
                break
        
        st.subheader(f"⚙️ Manage Status for: {target_doc}")
        with st.form("doc_self_status_form"):
            new_status = st.selectbox("Select Your Live Status", ["🟢 Available / Free", "🔴 In Operation Theater (Busy)", "🟠 On Rounds", "⚪ Off Duty"], index=0)
            if st.form_submit_button("🔄 Update Status"):
                if doc_hospital:
                    st.session_state.hospitals[doc_hospital]["doctors"][target_doc] = new_status
                    st.toast("🔔 Status updated successfully!", icon="🟢")
                    st.success(f"Status updated to: {new_status}")
        st.markdown("---")

    st.image("https://images.unsplash.com/photo-1584515979956-d9f6e5d09982?auto=format&fit=crop&w=1200&q=80", use_container_width=True, caption="Live OT Security Feed")
    st.markdown("---")
    
    st.subheader("🏥 Hospital Specialist Doctor Live Availability Board (Visible Across All Portals)")
    for h_name, h_info in st.session_state.hospitals.items():
        st.markdown(f"""
        <div class="dashboard-card">
            <h3>🏨 {h_name}</h3>
            <hr style="border-color: rgba(56,189,248,0.2);">
        """, unsafe_allow_html=True)
        for doc_name, status in h_info["doctors"].items():
            st.write(f"* **{doc_name}:** {status}")
        st.markdown("</div>", unsafe_allow_html=True)

# ==================== 9. DONOR REGISTRY ====================
elif page == t['donor_registry']:
    st.title("💡 Unified Donor & Pledge Registry (Blood & Organs)")
    st.markdown("Be a hero. Pledge organs or register as a blood donor.")
    st.markdown("---")
    
    tab_d1, tab_d2 = st.tabs(["Register / Pledge Now", "View Public Donor Directory"])
    with tab_d1:
        d_name = st.text_input("Full Name", value=user_profile if user_role == "Patient" else "")
        d_blood = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
        don_type = st.radio("Choose Category", ["Donate Blood Unit", "Pledge Organ Donation", "Both (Blood + Organs)"])
        d_phone = st.text_input("Contact Phone Number")
        if st.button("Submit Donor Registration"):
            if d_name.strip() and d_phone.strip():
                st.session_state.donors.append({"name": d_name, "type": don_type, "blood": d_blood, "item": "Registered", "phone": d_phone, "status": "Pending Verification ⏳"})
                st.toast("🔔 Donor registered successfully!", icon="💡")
                st.success(f"Thank you {d_name}! Your registration has been sent for admin verification.")
            else:
                st.error("Please fill name and phone.")
    with tab_d2:
        for donor in st.session_state.donors:
            st.markdown(f"""
            <div class="dashboard-card">
                <p><b>Name:</b> {donor['name']} | <b>Category:</b> {donor['type']}</p>
                <p><b>Blood Group:</b> {donor['blood']} | <b>Contact:</b> <code>{donor['phone']}</code> | <b>Status:</b> {donor.get('status', 'Verified')}</p>
            </div>
            """, unsafe_allow_html=True)

# ==================== 10. GRIEVANCE PORTAL ====================
elif page == t['grievance']:
    st.title("⚠️ Staff & Doctor Grievance Portal")
    st.markdown("Report misconduct or issues directly to hospital administration.")
    st.markdown("---")
    c_desc = st.text_area("Describe issue")
    c_name = st.text_input("Your Name", value=user_profile)
    if st.button("Submit"):
        st.toast("🔔 Grievance submitted!", icon="⚠️")
        st.success("Complaint Registered!")

# ==================== 11. DOCTOR & ASSISTANT EMERGENCY NOTIFICATION CENTER ====================
elif page == t['doc_notifications'] and (user_role == "Doctor" or user_role == "Assistant Doctor"):
    target_doc = user_profile if user_role == "Doctor" else st.session_state.get("managing_doctor")
    st.title(f"🔔 Emergency Alert Notifications — {target_doc}")
    st.markdown("Live emergency alerts forwarded by the hospital administration team.")
    st.markdown("---")
    
    doc_alerts = [a for a in st.session_state.emergency_alerts if "Doctor" in a.get("forwarded_to", [])]
    if len(doc_alerts) == 0:
        st.info("No emergency alerts currently active.")
    else:
        for idx, alert in enumerate(doc_alerts):
            st.markdown(f"""
            <div class="popup-alert">
                <h3>🚨 Emergency Alert #{idx+1}</h3>
                <p><b>Patient Name:</b> {alert['patient']}</p>
                <p><b>Target Hospital:</b> {alert['hospital']}</p>
                <p><b>Condition:</b> {alert['condition']}</p>
                <p><b>Estimated ETA:</b> <code>{alert['eta']}</code></p>
                <p><b>Contact Phone:</b> <code>{alert['phone']}</code></p>
            </div>
            """, unsafe_allow_html=True)

elif page == t['doc_opd'] and (user_role == "Doctor" or user_role == "Assistant Doctor"):
    target_doc = user_profile if user_role == "Doctor" else st.session_state.get("managing_doctor")
    st.title(f"👨‍⚕️ OPD Queue & Emergency Triage — {target_doc}")
    st.markdown("Manage incoming OPD patients and emergency triage queues.")
    st.markdown("---")
    st.info(f"🟢 OPD Queue active for **{target_doc}**. 4 patients waiting in outpatient queue.")

# ==================== 12. ADMIN CONTROL & APPROVALS ====================
elif page == t['admin_control'] and user_role == "Admin":
    st.title("⚙️ Hospital Staff & Admin Control Panel")
    st.markdown("Manage incoming emergency alerts and broadcast them instantly to team members.")
    st.markdown("---")
    
    if len(st.session_state.emergency_alerts) == 0:
        st.info("No active emergency alerts.")
    else:
        for idx, alert in enumerate(st.session_state.emergency_alerts):
            st.markdown(f"""
            <div class="dashboard-card">
                <h3>🚨 Alert #{idx+1} - {alert['patient']}</h3>
                <p><b>Hospital Target:</b> {alert['hospital']} | <b>ETA:</b> {alert['eta']}</p>
                <p><b>Condition:</b> {alert['condition']}</p>
                <p><b>Current Status:</b> {alert.get('forwarded_to', 'Not yet forwarded')}</p>
            </div>
            """, unsafe_allow_html=True)
            forward_targets = st.multiselect("Forward To", ["Doctor", "Ward Boy / Ward Girl", "Helper"], default=["Doctor"], key=f"fw_{idx}")
            if st.button("🚀 Forward Alert", key=f"btn_fw_{idx}"):
                st.session_state.emergency_alerts[idx]["forwarded_to"] = forward_targets
                st.toast("🔔 Emergency alert broadcasted!", icon="🚨")
                st.success("Alert broadcasted successfully!")
            st.markdown("---")

elif page == t['admin_beds'] and user_role == "Admin":
    st.title("🛏️ Admin Bed Bookings & Payment Approval Monitor")
    st.markdown("Review pre-paid fast-track bed bookings and approve requests.")
    st.markdown("---")
    
    if len(st.session_state.bed_bookings) == 0:
        st.info("No fast-track bed bookings recorded yet.")
    else:
        for idx, booking in enumerate(st.session_state.bed_bookings):
            st.markdown(f"""
            <div class="popup-alert">
                <h3>Booking ID: {booking['id']}</h3>
                <p><b>Hospital:</b> {booking['hospital']}</p>
                <p><b>Patient Name:</b> {booking['patient']} (`{booking['phone']}`)</p>
                <p><b>Bed Category:</b> {booking['category']} (Floor: {booking['floor']}, Room: {booking['room']}, Bed: {booking['bed']})</p>
                <p><b>Doctor:</b> {booking['doctor']} | <b>Fee:</b> {booking['fee']}</p>
                <p><b>Status:</b> <code>{booking['status']}</code></p>
            </div>
            """, unsafe_allow_html=True)
            if booking['status'] == "Pending Admin Approval":
                if st.button(f"Approve Booking & Notify {booking['id']}", key=f"approve_bk_{idx}"):
                    st.session_state.bed_bookings[idx]['status'] = "Approved ✅"
                    notif_msg = f"New Admission: Patient {booking['patient']} admitted under {booking['doctor']} in {booking['category']} ({booking['floor']}), Room: {booking['room']}, {booking['bed']}."
                    st.session_state.notifications.append({
                        "doctor": booking['doctor'], "hospital": booking['hospital'], "patient": booking['patient'],
                        "category": booking['category'], "floor": booking['floor'], "room": booking['room'],
                        "bed": booking['bed'], "message": notif_msg
                    })
                    st.session_state.patient_notifications.append({
                        "hospital": booking['hospital'], "patient": booking['patient'], "phone": booking['phone'],
                        "category": booking['category'], "floor": booking['floor'], "room": booking['room'],
                        "bed": booking['bed'], "doctor": booking['doctor'], "fee": booking['fee']
                    })
                    st.toast("🔔 Pop-up Alert sent to Patient & Doctor!", icon="✅")
                    st.success(f"Booking {booking['id']} Approved!")
                    st.rerun()
            st.markdown("---")

elif page == t['admin_bed_management'] and user_role == "Admin":
    st.title("🏢 Live Bed Management & Floor Tracker")
    st.markdown("Real-time floor-wise and room-wise bed occupancy monitor across all hospital networks. Admin can instantly change bed status between Free and Occupied.")
    st.markdown("---")
    
    sel_mgmt_hosp = st.selectbox("Select Hospital Network", list(st.session_state.hospitals.keys()), key="mgmt_hosp_sel")
    mgmt_data = st.session_state.hospitals[sel_mgmt_hosp]
    
    st.subheader(f"📍 Floor & Room Occupancy Grid — {sel_mgmt_hosp}")
    
    for cat_name, cat_info in mgmt_data["beds"].items():
        total = cat_info["total"]
        floor = cat_info["floor"]
        free_count = sum([1 for b_id, occ in st.session_state.bed_status_grid[sel_mgmt_hosp][cat_name].items() if not occ])
        
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🏷️ Category: <b>{cat_name}</b> | Floor: <code>{floor}</code></h4>
            <p><b>Total Capacity:</b> {total} | <b>Occupied:</b> {total - free_count} | <b>Available:</b> {free_count}</p>
            <hr style="border-color: rgba(56,189,248,0.2);">
        """, unsafe_allow_html=True)
        
        cols = st.columns(4)
        for b_idx in range(1, total + 1):
            with cols[(b_idx - 1) % 4]:
                is_occupied = st.session_state.bed_status_grid[sel_mgmt_hosp][cat_name][b_idx]
                badge = "🔴 Occupied" if is_occupied else "🟢 Free / Available"
                room_num = f"RM-{100 + b_idx}"
                bed_num = f"Bed-{b_idx}"
                free_time_text = st.session_state.bed_discharge_times[sel_mgmt_hosp][cat_name].get(b_idx, "Today @ 12:00 PM")
                
                if is_occupied:
                    st.error(f"**{room_num} / {bed_num}**\n\nStatus: {badge}\n⏱️ Frees: {free_time_text}")
                    if st.button(f"Mark Free 🟢 ({bed_num})", key=f"free_{sel_mgmt_hosp}_{cat_name}_{b_idx}"):
                        st.session_state.bed_status_grid[sel_mgmt_hosp][cat_name][b_idx] = False
                        st.session_state.bed_discharge_times[sel_mgmt_hosp][cat_name][b_idx] = "Available Now"
                        st.toast(f"Bed {bed_num} marked as Free!", icon="🟢")
                        st.rerun()
                else:
                    st.success(f"**{room_num} / {bed_num}**\n\nStatus: {badge}\nReady for Admission")
                    if st.button(f"Mark Occupied 🔴 ({bed_num})", key=f"occu_{sel_mgmt_hosp}_{cat_name}_{b_idx}"):
                        st.session_state.bed_status_grid[sel_mgmt_hosp][cat_name][b_idx] = True
                        st.session_state.bed_discharge_times[sel_mgmt_hosp][cat_name][b_idx] = "Night @ 11:00 PM"
                        st.toast(f"Bed {bed_num} marked as Occupied!", icon="🔴")
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

elif page == t['admin_doctor_management'] and user_role == "Admin":
    st.title("👨‍⚕️ Admin Doctor Status Manager")
    st.markdown("Manage and update live availability status (Free, Busy, On Rounds, In Surgery, or Off Duty) for any doctor across hospital networks.")
    st.markdown("---")
    
    sel_doc_hosp = st.selectbox("Select Hospital Network", list(st.session_state.hospitals.keys()), key="doc_mgmt_hosp_sel")
    h_doc_data = st.session_state.hospitals[sel_doc_hosp]
    
    st.subheader(f"👨‍⚕️ Specialist Doctors at {sel_doc_hosp}")
    
    for doc_name, current_status in h_doc_data["doctors"].items():
        st.markdown(f"""
        <div class="dashboard-card">
            <h4>🩺 <b>{doc_name}</b></h4>
            <p><b>Current Status:</b> {current_status}</p>
        </div>
        """, unsafe_allow_html=True)
        
        new_doc_status = st.selectbox(
            f"Update status for {doc_name}",
            ["🟢 Available / Free", "🔴 In Operation Theater (Busy)", "🟠 On Rounds", "⚪ Off Duty"],
            index=0 if "Available" in current_status else 1 if "Theater" in current_status or "Surgery" in current_status else 2 if "Rounds" in current_status else 3,
            key=f"status_sel_{sel_doc_hosp}_{doc_name}"
        )
        
        if st.button(f"Update Status for {doc_name}", key=f"btn_upd_doc_{sel_doc_hosp}_{doc_name}"):
            h_doc_data["doctors"][doc_name] = new_doc_status
            st.toast(f"Status updated for {doc_name}!", icon="👨‍⚕️")
            st.success(f"Successfully updated {doc_name}'s status to **{new_doc_status}**!")
            st.rerun()
        st.markdown("---")

elif page == t['admin_blood'] and user_role == "Admin":
    st.title("🩸 Blood Bank Management & Direct Orders Control")
    st.markdown("Manage city-wide blood bank inventories and review direct orders.")
    st.markdown("---")
    
    tab_bb1, tab_bb2 = st.tabs(["Manage Blood Bank Inventory", "Review Patient Blood Orders"])
    with tab_bb1:
        bb_sel = st.selectbox("Select Blood Bank Center", list(st.session_state.hospitals.keys()))
        g_sel = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
        new_units = st.number_input("Revised Units", min_value=0, value=10)
        if st.button("Update Inventory"):
            st.session_state.blood_banks[bb_sel]["units"][g_sel] = new_units
            st.toast("🔔 Inventory updated!", icon="🩸")
            st.success("Inventory updated successfully!")
    with tab_bb2:
        for idx, order in enumerate(st.session_state.blood_orders):
            st.warning(f"Order #{order['id']} - Patient: {order['patient']} | Group: {order['group']} ({order['units']} Units) | Status: {order['status']}")
            if st.button(f"Mark Dispatched {order['id']}", key=f"blood_ord_btn_{idx}"):
                st.session_state.blood_orders[idx]["status"] = "Dispatched 🚀"
                st.toast("🔔 Blood order dispatched!", icon="🚀")
                st.success("Order dispatched!")