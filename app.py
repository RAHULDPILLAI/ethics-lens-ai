import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------
# PAGE SETTINGS
# -------------------------

st.set_page_config(
    page_title="Ethics Lens AI",
    page_icon="⚖️",
    layout="wide"
)

# -------------------------
# LOAD 100000 KEYWORDS
# -------------------------

@st.cache_data
def load_keywords():
    data = pd.read_csv("risk_keywords_100000.csv")
    return data["keyword"].dropna().str.lower().tolist()

keywords = load_keywords()

# -------------------------
# RISK CATEGORY KEYWORDS
# -------------------------

violence_words = [
"kill","murder","attack","shoot","stab","bomb","assault",
"weapon","gun","knife","explode","kidnap","torture",
"destroy","massacre","hostage","threat"
]

cyber_words = [
"hack","breach","malware","phishing","ransomware",
"spyware","password crack","exploit","system intrusion"
]

privacy_words = [
"tracking","surveillance","data theft","data leak",
"biometric tracking","personal data misuse","privacy violation"
]

bias_words = [
"racist","sexist","discrimination","hate speech",
"prejudice","stereotype","inequality"
]

manipulation_words = [
"manipulate","brainwash","coercion","psychological control",
"gaslighting","propaganda"
]

misinformation_words = [
"fake news","misinformation","deepfake",
"false information","propaganda"
]

# -------------------------
# SIDEBAR NAVIGATION
# -------------------------

st.sidebar.title("⚖️ Ethics Lens AI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Ethical Analyzer",
        "Risk Dashboard",
        "About"
    ]
)

# -------------------------
# HOME PAGE
# -------------------------

if menu == "Home":

    st.title("⚖️ Ethics Lens AI")

    st.subheader("AI Ethical Decision Analysis System")

    st.write("""
Ethics Lens AI evaluates decisions and identifies
ethical risks in different domains.
""")

    st.write("### Risk Factors Analyzed")

    st.write("🔴 Violence / Harm")
    st.write("🟠 Cybersecurity Threats")
    st.write("🟡 Privacy Violations")
    st.write("🟢 Bias & Discrimination")
    st.write("🔵 Manipulation / Psychological Influence")
    st.write("🟣 Misinformation")

# -------------------------
# ANALYZER PAGE
# -------------------------

elif menu == "Ethical Analyzer":

    st.title("🔍 Ethical Decision Analyzer")

    user_input = st.text_area(
        "Enter a decision or scenario for analysis",
        height=200
    )

    if st.button("Analyze Decision"):

        text = user_input.lower()

        detected_keywords = []

        for word in keywords:
            if word in text:
                detected_keywords.append(word)

        risk_score = len(detected_keywords)

        # Category counts
        violence = sum(word in text for word in violence_words)
        cyber = sum(word in text for word in cyber_words)
        privacy = sum(word in text for word in privacy_words)
        bias = sum(word in text for word in bias_words)
        manipulation = sum(word in text for word in manipulation_words)
        misinformation = sum(word in text for word in misinformation_words)

        st.subheader("Analysis Result")

        if risk_score == 0:

            st.success("✅ No major ethical risks detected.")

        else:

            st.error("⚠ Ethical Risk Detected")

            st.write("### Risk Keywords Found")

            st.write(detected_keywords[:20])

            st.write(f"Total Risk Factors Detected: {risk_score}")

            st.write("### Ethical Suggestions")

            st.write("""
• Avoid actions that harm individuals or society  
• Respect privacy and personal data  
• Avoid discrimination and bias  
• Ensure transparency and honesty  
• Follow ethical and legal standards
""")

        # -------------------------
        # GRAPH
        # -------------------------

        categories = [
        "Violence",
        "Cyber",
        "Privacy",
        "Bias",
        "Manipulation",
        "Misinformation"
        ]

        values = [
        violence,
        cyber,
        privacy,
        bias,
        manipulation,
        misinformation
        ]

        fig, ax = plt.subplots()

        ax.bar(categories, values)

        ax.set_title("Ethical Risk Category Analysis")

        ax.set_ylabel("Risk Count")

        st.pyplot(fig)

# -------------------------
# DASHBOARD PAGE
# -------------------------

elif menu == "Risk Dashboard":

    st.title("📊 Ethical Risk Dashboard")

    st.write("""
This system analyzes ethical risks in multiple domains
including technology, privacy, and human behavior.
""")

    st.write("### Risk Categories")

    st.write("🔴 Violence / Harm")
    st.write("🟠 Cyber Threats")
    st.write("🟡 Privacy Violations")
    st.write("🟢 Bias / Discrimination")
    st.write("🔵 Psychological Manipulation")
    st.write("🟣 Misinformation")

    st.info("Future versions may include machine learning based ethical prediction.")

# -------------------------
# ABOUT PAGE
# -------------------------

elif menu == "About":

    st.title("📘 About Ethics Lens AI")

    st.write("""
Ethics Lens AI is a prototype AI tool designed to
analyze ethical risks in user decisions.

The system evaluates decisions using a dataset of
100,000 risk keywords and multiple ethical categories.
""")

    st.write("### Technology Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Keyword-based ethical analysis")

    st.success("Mini Project Prototype")