import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Viral Video Auditor")
st.title("🎬 Viral Video Auditor AI")

api_key = st.text_input("Apni Google Gemini API Key dalen:", type="password")
video_link = st.text_input("Video ka URL ya topic daalen:")

if st.button("Audit Video"):
    if not api_key:
        st.error("Pehle apni Google API Key dalen!")
    elif not video_link:
        st.error("Video link ya topic to likho bhai!")
    else:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = f"Aap ek expert viral content creator ho. Is video/topic: {video_link} ko analyze karo aur batao ki isse viral kaise banayein? Hook, quality, aur engagement ke liye 3-4 actionable tips do."
        
        with st.spinner("AI analysis kar raha hai..."):
            response = model.generate_content(prompt)
            st.subheader("💡 Analysis Report:")
            st.write(response.text)
