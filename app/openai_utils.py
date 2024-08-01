# app/openai_utils.py
from openai import AsyncOpenAI
import os
import time
import logging
from dotenv import load_dotenv
import asyncio

# Set up logging
logging.basicConfig(level=logging.INFO)


# Load environment variables from .env file
def load_env_vars():
    load_dotenv()
    print("Loading environment variables...")
    print(f"OPENAI_API_KEY: {os.getenv('OPENAI_API_KEY')}")

# Load environment variables
load_env_vars()


# Function to get API key
def get_api_key():
    load_env_vars()  # Reload environment variables
    return os.getenv("OPENAI_API_KEY")

# Initialize OpenAI clientgit 
api_key = get_api_key()
print(f"API Key: {api_key}")

client = AsyncOpenAI(api_key=api_key)

async def analyze_text(messages, model="gpt-4o", temperature=0.7, max_tokens=1000, frequency_penalty=0, presence_penalty=0):
    start_time = time.time()
    model = "gpt-4o-mini"
    print("Analyzing text...")
    print(f"Using model: {model}")
    response = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        frequency_penalty=frequency_penalty,
        presence_penalty=presence_penalty
    )
    end_time = time.time()

    content = response.choices[0].message.content.strip()
    tokens_input = response.usage.prompt_tokens
    tokens_output = response.usage.completion_tokens
    tokens_total = response.usage.total_tokens
    time_taken = end_time - start_time

    return content, tokens_input, tokens_output, tokens_total, time_taken

async def analyze_tone_and_vocabulary(text, model="gpt-4o-mini"):
    print("Analyzing tone and vocabulary...")
    messages = [
        {
            "role": "system",
            "content": "You are an assistant that analyzes text for tone and vocabulary and is very good at it."
        },
        {
            "role": "user",
            "content": f"""Please analyze the following text for its overall tone and vocabulary. Provide a summary describing the tone (e.g., formal, informal, conversational, authoritative) and list any notable vocabulary characteristics (e.g., use of jargon, simple words, complex terms).
                            be sure to use the headings provided to structure your analysis.

                Text:
                {text}

            Your analysis should include:
            - Overall tone:
            - Vocabulary characteristics:
            - Comprehensive summary:
            
            """
        }
    ]
    return await analyze_text(messages, model, temperature=0.5, max_tokens=1000)

async def analyze_sentence_structure_and_punctuation(text, model="gpt-4o-mini"):
    print("Analyzing sentence structure and punctuation...")
    messages = [
        {
            "role": "system",
            "content": "You are an assistant that analyzes text for sentence structure and punctuation and is very good at it."
        },
        {
            "role": "user",
            "content": f"""Based on the following text, analyze the sentence structure and punctuation. 
             Describe the typical sentence lengths (e.g., short, long, varied) and the use of 
             punctuation (e.g., Oxford commas, em dashes, parentheses).
                            be sure to use the headings provided to structure your analysis.

            Text:
            {text}

            Your analysis should include:
            - Typical sentence lengths:
            - Use of punctuation:
            - Comprehensive Summary:
            
            """
        }
    ]
    return await analyze_text(messages, model, temperature=0.5, max_tokens=1000)

async def analyze_formatting_and_common_themes(text, model="gpt-4o-mini"):
    print("Analyzing formatting and common themes...")
    messages = [
        {
            "role": "system",
            "content": "You are an assistant that analyzes text for formatting and common themes and is very good at it."
        },
        {
            "role": "user",
            "content": f"""Based on the following text, analyze the formatting and common themes. 
                        Describe the use of headings, bullet points, and paragraph length. 
                        Identify any recurring themes or topics.
                            be sure to use the headings provided to structure your analysis.

            Text:
            {text}

            Your analysis should include:
            - Formatting (
                headings: 
                bullet points: 
                paragraph length:
                other:
            - Common themes or topics:
            - Comprehensive Summary: (on Formatting and Common Themes or Topics Analysis)
            
            """
        }
    ]
    return await analyze_text(messages, model, temperature=0.5, max_tokens=1000)

async def analyze_words_and_phrases(text, model="gpt-4o-mini"):
    print("Analyzing words and phrases...")
    messages = [
        {
            "role": "system",
            "content": "You are an assistant that analyzes text for frequently used words and phrases and is very good at it."
        },
        {
            "role": "user",
            "content": f"""Based on the following text, analyze the text for frequently used words and phrases, 
                            for example "clients" instead of "customers", "support team" instead of "help desk", how they end a communication "Yours Truly! [NAME]"
                            be sure to use the headings provided to structure your analysis.
            Text:
            {text}

            Your analysis should include:
            - frequently used words and phrases:
            - consistent use of particular words or phrases:
            - Comprehensive Summary:
            
            """
        }
    ]
    return await analyze_text(messages, model, temperature=0.5, max_tokens=1000)

async def synthesize_style_guide(tone_vocabulary, sentence_structure_punctuation, formatting_themes, analyze_words_and_phrases, model="gpt-4o-mini"):
    print("Synthesizing style guide...")
    
    tone_lines = tone_vocabulary.splitlines()
    sentence_lines = sentence_structure_punctuation.splitlines()
    formatting_lines = formatting_themes.splitlines()
    words_and_phrases_lines = analyze_words_and_phrases.splitlines()

    print("1=====================================================================================================")
    print("Tone and Vocabulary Analysis:")
    for index, line in enumerate(tone_lines):
        print(f"{index}: {line}")
    print("Sentence Structure and Punctuation Analysis:")
    for index, line in enumerate(sentence_lines):
        print(f"{index}: {line}")
    print("Formatting and Common Themes Analysis:")
    for index, line in enumerate(formatting_lines):
        print(f"{index}: {line}")
    print("Words and Phrases Analysis:")
    for index, line in enumerate(words_and_phrases_lines):
        print(f"{index}: {line}")
    print("2=====================================================================================================")

    def safe_split(line, delimiter=': '):
        parts = line.split(delimiter)
        return parts[1] if len(parts) > 1 else "N/A"

    messages = [
        {"role": "system", "content": "You are an assistant that synthesizes a style guide based on text analyses and is very good at it."},
        {"role": "user", "content": (
            "Using the following analyses, synthesize a style guide for writing in the style of the provided text. "
            "Include sections on tone, vocabulary, sentence structure, punctuation, formatting, and common themes.\n\n"
            "You are stating what the style guide is, you are not asking questions.\n\n"
            "Analyses:\n"
            f"1. Overall Tone and Vocabulary:\n"
            f"   - Overall Tone: {safe_split(tone_lines[1])}\n"
            f"   - Vocabulary Characteristics: {safe_split(tone_lines[3])}\n"
            f"2. Sentence Structure and Punctuation:\n"
            f"   - Typical Sentence Lengths: {safe_split(sentence_lines[2])}\n"
            f"   - Use of Punctuation: {safe_split(sentence_lines[6])}\n"
            f"3. Formatting and Common Themes:\n"
            f"   - Formatting: {safe_split(formatting_lines[1])}\n"
            f"   - Common Themes: {safe_split(formatting_lines[3])}\n\n"
            f"4. Frequent Words and Phrases:\n"
            f"   - Frequently used words and phrases: {safe_split(words_and_phrases_lines[1])}\n"
            "Your style guide should include:\n"
            "- Tone\n"
            "- Vocabulary\n"
            "- Sentence Structure\n"
            "- Punctuation\n"
            "- Formatting\n"
            "- Common Themes"
        )}
    ]
    return await analyze_text(messages, model, temperature=0.7, max_tokens=1500)


async def call_llm(messages, model="gpt-4o", temperature=0.7, max_tokens=1000, frequency_penalty=0, presence_penalty=0):
    start_time = time.time()
    print("Analyzing text...")
    print(f"messages: {messages}")
    print(f"model: {model}")
    print(f"temperature: {temperature}")
    print(f"max_tokens: {max_tokens}")
    print(f"frequency_penalty: {frequency_penalty}")
    print("===================================================================================================== ")
    

    response = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        frequency_penalty=frequency_penalty,
        presence_penalty=presence_penalty
    )
    end_time = time.time()

    content = response.choices[0].message.content.strip()
    tokens_input = response.usage.prompt_tokens
    tokens_output = response.usage.completion_tokens
    tokens_total = response.usage.total_tokens
    time_taken = end_time - start_time

    return content, tokens_input, tokens_output, tokens_total, time_taken
