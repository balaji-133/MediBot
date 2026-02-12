# hospital_data.py

# This dictionary acts as your database
HOSPITAL_DB = {
    "Andhra Pradesh": {
        "branch_name": "MediConnect Vizag",
        "phone": "+91-891-1234567",
        "location": "Beach Road, Visakhapatnam",
        "doctors": ["Dr. K. Balaji (Cardio)", "Dr. S. Reddy (Neuro)"],
        "medical_shops": ["Apollo Pharmacy - 200m", "MedPlus - 500m"],
        "scan_centers": ["Vijaya Diagnostics - 1km", "Lucid Scans - 1.5km"]
    },
    "Maharashtra": {
        "branch_name": "MediConnect Mumbai",
        "phone": "+91-22-9876543",
        "location": "Andheri West, Mumbai",
        "doctors": ["Dr. A. Kapoor (Ortho)", "Dr. R. Deshmukh (General)"],
        "medical_shops": ["Wellness Forever - 100m", "Noble Plus - 300m"],
        "scan_centers": ["Suburban Diagnostics - 500m", "NM Medical - 1km"]
    },
    "Delhi": {
        "branch_name": "MediConnect Delhi",
        "phone": "+91-11-4567890",
        "location": "Connaught Place, New Delhi",
        "doctors": ["Dr. V. Sharma (Ent)", "Dr. P. Gupta (Derma)"],
        "medical_shops": ["Frank Ross Pharmacy - 50m", "Guardian Pharmacy - 400m"],
        "scan_centers": ["Dr. Lal PathLabs - 200m", "City X-Ray - 600m"]
    }
    # ... You can add the other 25 states here following the same pattern
}

# Translation Dictionary for Multilingual Support
LANGUAGES = {
    "English": {
        "select_state": "Please select your State:",
        "select_doctor": "Choose a doctor to meet:",
        "enter_name": "Enter your full name:",
        "enter_email": "Enter your email:",
        "confirm": "Appointment confirmed for",
        "details": "Here are the hospital details:",
        "shops": "Nearby Medical Shops:",
        "scans": "Nearby Scan Centers:"
    },
    "Hindi": {
        "select_state": "कृपया अपना राज्य चुनें:",
        "select_doctor": "मिलने के लिए डॉक्टर चुनें:",
        "enter_name": "अपना पूरा नाम दर्ज करें:",
        "enter_email": "अपना ईमेल दर्ज करें:",
        "confirm": "नियुक्ति की पुष्टि की गई",
        "details": "यहाँ अस्पताल का विवरण है:",
        "shops": "पास की दवा की दुकानें:",
        "scans": "पास के स्कैन केंद्र:"
    },
    "Telugu": {
        "select_state": "దయచేసి మీ రాష్ట్రాన్ని ఎంచుకోండి:",
        "select_doctor": "కలవాల్సిన డాక్టర్‌ని ఎంచుకోండి:",
        "enter_name": "మీ పూర్తి పేరును నమోదు చేయండి:",
        "enter_email": "మీ ఇమెయిల్ నమోదు చేయండి:",
        "confirm": "అపాయింట్‌మెంట్ నిర్ధారించబడింది",
        "details": "ఆసుపత్రి వివరాలు ఇక్కడ ఉన్నాయి:",
        "shops": "దగ్గర్లో ఉన్న మందుల షాపులు:",
        "scans": "దగ్గర్లో ఉన్న స్కానింగ్ సెంటర్లు:"
    }
}