import streamlit as st
from googletrans import Translator, LANGUAGES
import asyncio

# Initialize translator
translator = Translator()

st.title("Language Translation Tool")

# UI: Text Input
text_to_translate = st.text_area("Enter text to translate:")

# UI: Language selection
# Get language names for the dropdown
lang_names = list(LANGUAGES.values())
source_lang = st.selectbox("Select Source Language:", lang_names, index=lang_names.index('english'))
target_lang = st.selectbox("Select Target Language:", lang_names, index=lang_names.index('spanish'))

# Process Translation
if st.button("Translate"):
    if text_to_translate:
        # Get language codes from names
        src_key = [k for k, v in LANGUAGES.items() if v == source_lang][0]
        dest_key = [k for k, v in LANGUAGES.items() if v == target_lang][0]
        
        # Handle the async nature of googletrans using asyncio
        async def translate_text():
            return await translator.translate(text_to_translate, src=src_key, dest=dest_key)
        
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            translation = loop.run_until_complete(translate_text())
            
            # Display Result
            st.success(f"Translated Text: {translation.text}")
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter some text first.")