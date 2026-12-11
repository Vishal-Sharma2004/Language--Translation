import streamlit as st

st.set_page_config(page_title="Language Translator", page_icon="🌐")

st.title("Language Translation Tool")
st.write("Translate your text into different languages.")

# Input text
text = st.text_area("Enter text here")

# Language selection
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Punjabi": "pa"
}

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", list(languages.keys()))

with col2:
    target = st.selectbox("To", list(languages.keys()), index=1)

# Translation button
if st.button("Translate"):
    if text.strip():
        from deep_translator import GoogleTranslator

        translator = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        )

        result = translator.translate(text)

        st.subheader("Translated Text")
        st.success(result)

    else:
        st.warning("Please enter some text.")
