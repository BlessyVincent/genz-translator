import os
import json
import streamlit as st
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv

load_dotenv()

# Load slang dictionary
with open("slang_dict.json", "r") as f:
    slang_dict = json.load(f)

# Initialize LLM
llm = OpenAI(openai_api_key=os.getenv("OPENAI_API_KEY"), model_name="gpt-3.5-turbo-instruct")

# Define Prompt Template
template = PromptTemplate(
    input_variables=["genz_text"],
    template="Translate this Gen-Z slang sentence into clear, formal English:\n\n'{genz_text}'\n\nFormal English translation:",
)

llm_chain = LLMChain(prompt=template, llm=llm)

def translate(genz_text):
    words = genz_text.lower().split()
    normalized_text = ' '.join([slang_dict.get(word, word) for word in words])

    response = llm_chain.invoke({"genz_text": normalized_text})
    return response['text'].strip()

# Streamlit App UI
st.title("✨ Gen-Z Translator Agent 🤖")

user_input = st.text_input("Enter your Gen-Z slang here 👇", placeholder="bruh, that's lowkey fire no cap")

if st.button("Translate 🚀"):
    with st.spinner("Translating your Gen-Z slang..."):
        formal_translation = translate(user_input)
        st.success(f"**Formal English:** {formal_translation}")

# Sample phrases for quick testing
st.markdown("### Try these examples:")
examples = [
    "that's lowkey fire fr fr",
    "bruh stop cappin",
    "yo that movie hits different",
    "that food was mad good, no cap"
]

for example in examples:
    if st.button(f"Translate: {example}"):
        formal_translation = translate(example)
        st.info(f"**Formal English:** {formal_translation}")
