import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another using Google Translate.")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Malayalam": "ml",
    "Telugu": "te",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Arabic": "ar",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

source_language = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

text = st.text_area(
    "Enter text to translate:",
    placeholder="Type your text here..."
)

if st.button("Translate 🔄"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    elif source_language == target_language:
        st.info("Source and target languages are the same.")
        st.success(text)

    else:
        try:
            translator = GoogleTranslator(
                source=languages[source_language],
                target=languages[target_language]
            )

            translated_text = translator.translate(text)

            st.subheader("Translated Text")
            st.success(translated_text)

        except Exception as e:
            st.error("Translation failed. Please check your internet connection.")