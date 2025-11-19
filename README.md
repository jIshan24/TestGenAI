# AI Test Case Generator

**A lightweight tool that converts feature descriptions / user stories into BDD-style (Gherkin) test cases using OpenAI.**

## Features
- CLI and Streamlit UI
- Prompt engineering to produce clear Given/When/Then test scenarios
- Simple post-processing to normalize output
- Configurable model & temperature in the UI

## Tech stack
Python | OpenAI API | Streamlit

## Setup
1. Clone the repo.
2. Create and activate a virtual environment.
3. `pip install -r requirements.txt`
4. Create a `.env` file with:
5. Run CLI: `python ai_testcase_generator.py`
Or run the Streamlit UI app: `streamlit run app.py`

## Usage
- Paste a user story and click generate to get Gherkin-style test scenarios.
- Adjust `temperature` and `model` in the UI for more/less creative output.

## License
MIT — feel free to reuse and improve.
