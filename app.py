import streamlit as st
from model import predict_risk 

def analyze_clinical_note(note):
    note = note.lower()

    symptoms = []

    if "fever" in note:
        symptoms.append("fever")
    if "coughing" in note:
        symptoms.append("coughing")
    if "cough" in note:
        symptoms.append("cough")
    if "fatigue" in note:
        symptoms.append("fatigue")
    if "shortness of breath" in note:
        symptoms.append("shortness of breath")
    if "breathing difficulty" in note:
        symptoms.append("breathing difficulty")

    if not symptoms:
        symptoms.append("No symptoms detected")


    return symptoms


# UI
st.title("Clinical AI Assistant")
st.subheader("AI Clinical Analysis Tool")

note = st.text_area("Enter clinical note:")

if st.button("Analyze"):
    if note.strip()== "":
        st.warning("Please enter a clinical note for analysis.")
    else:
        st.info("Analyzing clinical note...")
        
        symptoms = analyze_clinical_note(note)
        ml_risk, confidence = predict_risk(note)

        st.subheader("Clinical Analysis Results")

        st.write("### Rule-based Symptom Detection")
        for s in symptoms:
            st.write(f"- {s}")

        st.write ("### Machine Learning Prediction")
        if ml_risk == "High":
            st.error(f"**Risk Level:** {ml_risk}")
        else:
            st.success(f"**Risk Level:** {ml_risk}")

        st.write(f"**Confidence:** {confidence:.2f}%")

        # Disclaimer
        st.caption("Note: This tool is for demonstration purposes only and not for clinical use.")