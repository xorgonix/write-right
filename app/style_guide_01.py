import openai

# Set your OpenAI API key
openai.api_key = 'YOUR_OPENAI_API_KEY'

def analyze_text(prompt, text):
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt.replace("[Client's text]", text),
        max_tokens=500
    )
    return response.choices[0].text.strip()

def analyze_tone_and_vocabulary(text):
    prompt = """
    Please analyze the following text for its overall tone and vocabulary. Provide a summary describing the tone (e.g., formal, informal, conversational, authoritative) and list any notable vocabulary characteristics (e.g., use of jargon, simple words, complex terms).

    Text:
    [Client's text]

    Your analysis should include:
    - Overall tone
    - Vocabulary characteristics
    """
    return analyze_text(prompt, text)

def analyze_sentence_structure_and_punctuation(text):
    prompt = """
    Based on the following text, analyze the sentence structure and punctuation. 
    Describe the typical sentence lengths (e.g., short, long, varied) and the 
    use of punctuation (e.g., Oxford commas, em dashes, parentheses).

    Text:
    [Client's text]

    Your analysis should include:
    - Typical sentence lengths
    - Use of punctuation
    """
    return analyze_text(prompt, text)

def analyze_formatting_and_common_themes(text):
    prompt = """
    Based on the following text, analyze the formatting and common themes. 
    Describe the use of headings, bullet points, and paragraph length. 
    Identify any recurring themes or topics.

    Text:
    [Client's text]

    Your analysis should include:
    - Formatting (headings, bullet points, paragraph length)
    - Common themes or topics
    """
    return analyze_text(prompt, text)

def synthesize_style_guide(tone_vocabulary, sentence_structure_punctuation, formatting_themes):
    prompt = f"""
    Using the following analyses, synthesize a style guide for writing in the style of the provided text. 
    Include sections on 
    - tone, 
    - vocabulary, 
    - sentence structure, 
    - punctuation, 
    - formatting, 
    - common themes.

    Analyses:
    1. Overall Tone and Vocabulary:
       - Overall Tone: {tone_vocabulary.splitlines()[0].split(': ')[1]}
       - Vocabulary Characteristics: {tone_vocabulary.splitlines()[1].split(': ')[1]}
    2. Sentence Structure and Punctuation:
       - Typical Sentence Lengths: {sentence_structure_punctuation.splitlines()[0].split(': ')[1]}
       - Use of Punctuation: {sentence_structure_punctuation.splitlines()[1].split(': ')[1]}
    3. Formatting and Common Themes:
       - Formatting: {formatting_themes.splitlines()[0].split(': ')[1]}
       - Common Themes: {formatting_themes.splitlines()[1].split(': ')[1]}

    Your style guide should include:
    - Tone
    - Vocabulary
    - Sentence Structure
    - Punctuation
    - Formatting
    - Common Themes
    """
    return analyze_text(prompt, "")

# Example usage
client_text = """Your client text goes here."""
tone_vocabulary = analyze_tone_and_vocabulary(client_text)
sentence_structure_punctuation = analyze_sentence_structure_and_punctuation(client_text)
formatting_themes = analyze_formatting_and_common_themes(client_text)
style_guide = synthesize_style_guide(tone_vocabulary, sentence_structure_punctuation, formatting_themes)

print("Tone and Vocabulary Analysis:", tone_vocabulary)
print("Sentence Structure and Punctuation Analysis:", sentence_structure_punctuation)
print("Formatting and Common Themes Analysis:", formatting_themes)
print("Synthesized Style Guide:", style_guide)
