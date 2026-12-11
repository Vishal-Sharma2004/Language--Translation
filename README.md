# Language Translation Tool

A simple language translation web app built with Python and Streamlit. It lets users enter text, choose a source language and a target language, and view the translated result.

## Features

- Enter text in a text box.
- Select the source and target languages.
- Translate text using `deep-translator` and its `GoogleTranslator` integration.
- Display the translated text in the app.

## Supported Languages

- English
- Hindi
- French
- Spanish
- German
- Japanese
- Punjabi

## Requirements

- Python 3.8 or later
- The packages listed in `requirements.txt`

## Installation and Run

1. Clone the repository:

   ```bash
   git clone https://github.com/Vishal-Sharma2004/Language--Translation.git
   ```

2. Open the project folder:

   ```bash
   cd Language--Translation
   ```

3. (Recommended) Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the Streamlit app:

   ```bash
   python -m streamlit run app.py
   ```

6. Open the local URL shown in the terminal.

## Project Structure

```text
Language--Translation/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

The app uses Streamlit for the interface. When the user clicks **Translate**, the text is sent to the selected language pair through `GoogleTranslator` from the `deep-translator` package, and the result is displayed.

Translation requires an internet connection and depends on the availability and terms of the translation service used by the package.

## License

No license has been specified for this project yet.
