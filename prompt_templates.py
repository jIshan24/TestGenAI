# prompt_templates.py
import re

def build_prompt(user_story: str, examples: int = 3) -> str:
    """
    Build a clear prompt to get stable Gherkin-style output.
    """
    prompt = f"""
You are an expert QA Engineer. Given the feature description or user story below,
generate {examples} test scenarios in Gherkin BDD format. Use clear Scenario titles and proper
Given / When / Then steps. Include positive and negative cases and at least one edge case.

Feature:
{user_story}

Output only the Gherkin scenarios. Do NOT include explanations or extra text.
Example format:
Scenario: <title>
    Given ...
    When ...
    Then ...
"""
    return prompt.strip()

def clean_gherkin(raw_text: str) -> str:
    """
    Lightweight cleaning: normalize whitespace and ensure 'Scenario:' lines are present.
    """
    # replace any \r\n with \n, trim
    txt = raw_text.replace("\r\n", "\n").strip()

    # Collapse multiple blank lines to one
    txt = re.sub(r'\n{3,}', '\n\n', txt)

    # Ensure each Scenario line starts on its own line
    txt = re.sub(r'\s*Scenario\s*:', '\nScenario:', txt, flags=re.IGNORECASE)

    # Ensure proper indenting for Given/When/Then lines (2 spaces)
    txt = re.sub(r'^\s*(Given|When|Then|And|But)\b', r'  \1', txt, flags=re.MULTILINE)

    return txt.strip()
