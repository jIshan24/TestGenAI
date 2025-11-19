#AI models imports
import openai
from openai import OpenAI
#from huggingface_hub import InferenceClient

#Other imports
import streamlit as st
import os
from dotenv import load_dotenv
from prompt_templates import build_prompt, clean_gherkin

# Load environment variables
load_dotenv()
#openai.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#client = InferenceClient(token=os.getenv("HF_TOKEN"))

# Streamlit app
st.set_page_config(page_title="AI Test Case Generator", layout="centered")

st.title("🤖 AI Test Case Generator")
st.write("Convert user stories or acceptance criteria into **BDD-style test cases** powered by GPT-4.")

# Text input area
user_story = st.text_area("🧾 Enter your user story or acceptance criteria:", height=200)

# Generate button
if st.button("Generate Test Cases"):
    if user_story.strip():
        with st.spinner("Generating test cases... ⏳"):
            try:
                prompt = build_prompt(user_story)
                
                response = client.chat.completions.create(
                     model="gpt-4o-mini",
                     messages=[{"role": "user", "content": prompt}],
                     max_tokens=800,
                     temperature=0.7,
                 )
                #response = client.text_generation(
                #    model="mistralai/Mixtral-8x7B-Instruct-v0.1",
                #    prompt=prompt,
                #    max_new_tokens=400,
                #    temperature=0.3,
                #)
                st.write("Raw response:", response)
                #generated_text = response[0]['generated_text']
                generated_text = response["choices"][0]["message"]["content"]
                cleaned_output = clean_gherkin(generated_text)

                st.success("✅ Test cases generated successfully!")
                st.code(cleaned_output, language="gherkin")

                # --- Save Feature File Section ---
                file_name = st.text_input("💾 Enter file name (without extension):", value="generated_testcases")
                if st.button("Save as .feature File"):
                    feature_file_path = f"{file_name}.feature"
                    with open(feature_file_path, "w", encoding="utf-8") as f:
                        f.write(cleaned_output)

                    with open(feature_file_path, "r", encoding="utf-8") as f:
                        st.download_button(
                            label="⬇️ Download .feature File",
                            data=f.read(),
                            file_name=f"{file_name}.feature",
                            mime="text/plain"
                        )
                    st.success(f"Saved as {feature_file_path} ✅")

            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")
    else:
        st.warning("Please enter a user story first.")
