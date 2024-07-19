#Step 1: Analyze Overall Tone and Vocabulary:
    
prompt_1 = """
Please analyze the following text for its overall tone and vocabulary. Provide a summary describing the tone (e.g., formal, informal, conversational, authoritative) and list any notable vocabulary characteristics (e.g., use of jargon, simple words, complex terms).

Text:
[Client's text]

Your analysis should include:
- Overall tone
- Vocabulary characteristics


expected output: 
- Overall Tone: Conversational and professional.
- Vocabulary Characteristics: Uses simple words with some industry-specific jargon.

"""


#Step 2: Analyze Sentence Structure and Punctuation

prompt_2 = """
Based on the following text, analyze the sentence structure and punctuation. 
Describe the typical sentence lengths (e.g., short, long, varied) and the 
use of punctuation (e.g., Oxford commas, em dashes, parentheses).

Text:
[Client's text]

Your analysis should include:
- Typical sentence lengths
- Use of punctuation
"""

#Step 3: Analyze Formatting and Common Themes
prompt_3 = """
Based on the following text, analyze the formatting and common themes. 
Describe the use of headings, bullet points, and paragraph length. 
Identify any recurring themes or topics.

Text:
[Client's text]

Your analysis should include:
- Formatting (headings, bullet points, paragraph length)
- Common themes or topics

"""


#Step 4: Synthesize Style Guide
prompt_4 = """
Using the following analyses, synthesize a style guide for writing in the style of the provided text. 
Include sections on 
-  tone, 
-  vocabulary, 
-  sentence structure, 
-  punctuation, 
-  formatting, 
-  common themes.

Analyses:
1. Overall Tone and Vocabulary:
   - Overall Tone: [Summary from prompt_1]
   - Vocabulary Characteristics: [Summary from prompt_1]
2. Sentence Structure and Punctuation:
   - Typical Sentence Lengths: [Summary from prompt_2]
   - Use of Punctuation: [Summary from prompt_2]
3. Formatting and Common Themes:
   - Formatting: [Summary from prompt_3]
   - Common Themes: [Summary from prompt_3]

Your style guide should include:
- Tone
- Vocabulary
- Sentence Structure
- Punctuation
- Formatting
- Common Themes

"""