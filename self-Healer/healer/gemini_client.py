import json
from google import genai
from google.genai import types
import random
import string

# ==========================
# CONFIGURE GEMINI
# ==========================
# Initializing the modern GenAI Client with your API key
client = genai.Client(
    api_key=os.environ.get("", "YOUR_GEMINI_API_KEY_HERE")
)

# ==========================
# GEMINI HEALING
# ==========================
def heal_locator_with_gemini(
        old_element,
        candidates
):

    prompt = f"""
You are an expert, deterministic Selenium Locator Healing Engine. Your sole purpose is to analyze a broken UI element and find its exact replacement from a list of current DOM candidates.

### INPUT DATA
1. BROKEN (OLD) ELEMENT METADATA:
{json.dumps(old_element, indent=2)}

2. CURRENT DOM CANDIDATES (Scored by similarity):
{json.dumps(candidates, indent=2)}

### EVALUATION CRITERIA & WEIGHTING
Analyze the candidates systematically using the following priority hierarchy:
1. **Explicit IDs/Names:** If a candidate has a matching or slightly mutated ID/Name attribute that matches the old element, heavily weight it.
2. **Tag Conformity:** Prefer candidates with the exact same HTML tag (e.g., `button` to `button`). Only switch tags if text/attributes are an identical semantic match (e.g., `div` turned into a `button`).
3. **Text & Accessibility Labels:** Compare the inner text, placeholders, and labels. High priority is given to exact or highly similar text matches.
4. **Structural Similarity (XPath):** Look at the structural layout. A candidate in a similar DOM depth or layout block is preferred over an identical tag in a completely different section.

### STRICT RULES
- **No Hallucinations:** You must ONLY pick a `new_locator` value that explicitly exists in the provided CANDIDATES list. Never invent or generate an XPath from scratch.
- **Strict JSON Output:** Return **ONLY** a valid JSON object matching the format below. Do not include markdown code block syntax (like ```json), no wrappers, and no conversational text.

### OUTPUT FORMAT
{{
  "confidence": <integer_0_to_100_representing_your_certainty>,
  "new_locator": "<the_exact_xpath_string_from_the_chosen_candidate>",
  "reason": "<A brief, logical explanation of why this candidate was selected over others, noting matching attributes or text>"
}}
"""

    # Using the updated client syntax and structured JSON configuration
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(
        response.text
    )