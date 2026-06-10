import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Viral Video Auditor")
st.title("🎬 Viral Video Auditor AI")

api_key = st.text_input("Apni Google Gemini API Key dalen:", type="password")
video_link = st.text_input("Video ka URL ya topic daalen:")

if st.button("Audit Video"):
    if not api_key:
        st.error("Pehle apni API Key dalen!")
    elif not video_link:
        st.error("Link ya topic to likho!")
    else:
        try:
            genai.configure(api_key=api_key)
            # Model ko hum yahan 'gemini-1.5-flash' hi rakhenge
            model = genai.GenerativeModel('gemini-1.5pro-latest')
            
            # Prompt ko simple rakha hai taaki error na aaye
            prompt = f"Aap ek expert viral content creator ho. Topic/Video: {video_link} ko analyze karke 3 best viral tips dein."
            
            with st.spinner("Analysis ho raha hai..."):
                response = model.generate_content(prompt)
                st.subheader("💡 Analysis Report:")
                st.write(response.text)
                
        except Exception as e:
            st.error("Error aaya! Shayad API Key mein galti hai ya Google ka access nahi mil raha.")
            st.write(f"Detail error: {e}")
