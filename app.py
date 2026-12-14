
import streamlit as st
from services.openai_service import generate_response

# Page configuration
st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

# Application heading
st.title("🧪 AI Test Case Generator")

st.write(
    "Generate functional test scenarios "
    "from Jira user stories using AI."
)

# Jira story input
st.subheader("Jira User Story")

jira_story = st.text_area(
    "Paste your Jira requirement below:",
    height=200,
    placeholder="As a registered user, I want to..."
)

# Generate button
if st.button("Generate Functional Scenarios"):

    if not jira_story.strip():
        st.warning("Please enter a Jira user story.")

    else:
        prompt = f"""
        You are an experienced Senior QA Engineer.

        Analyse the following Jira user story.

        Generate functional test scenarios.

        For each scenario include:
        - Scenario ID
        - Scenario title
        - Scenario description
        - Expected outcome

        Do not generate automation code.

        Jira User Story:
        {jira_story}
        """

        with st.spinner("AI is analysing your requirement..."):

            try:
                result = generate_response(prompt)

                st.success("Test scenarios generated!")

                st.subheader("Generated Functional Scenarios")

                st.markdown(result)

            except Exception:
                st.error(
                    "Unable to generate scenarios. "
                    "Please check your API configuration "
                    "and try again."
                )
