import os
import streamlit as st
from google import genai
import streamlit as st

st.set_page_config(
    page_title="CivicHelp AI | Complaint Analyzer",
    page_icon="🏛️",
    layout="wide",  # or "centered"
    initial_sidebar_state="collapsed",  # or "expanded"
)

# Initialize the Gemini client (uses GEMINI_API_KEY from environment or st.secrets)
api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY"))
client = genai.Client(api_key=api_key)
st.title("Report a Community Problem")
problem = st.text_area("Describe your complaint")
location = st.text_input("Location")

if st.button("Analyze Complaint"):
    if not problem.strip() or not location.strip():
        st.warning("Please enter both your problem and location.")
    else:
        prompt = f"""
        Analyze the following civic complaint and provide a clear summary,
        severity level, relevant department, and suggested next steps.

        Location: {location}
        Complaint: {problem}
        """

        with st.spinner("Gemini AI is analysing your complaint..."):
            try:
                response = client.models.generate_content(
                  model="gemini-3.5-flash-lite",
                   contents=prompt,
                    )

                st.success("Your complaint has been analysed!")
                st.subheader("Your Complaint")
                st.write(problem)
                st.subheader("Location")
                st.write(location)
                st.divider()
                st.subheader("AI Analysis")
                st.markdown(response.text)

            except Exception as e:
                st.error(f"Error while analysing complaint: {e}")