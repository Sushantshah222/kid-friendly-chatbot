# Kid-Friendly AI Chatbot 🤖

A simple, safe, and colorful AI chatbot designed for kids, powered by Google's Gemini 2.0 Flash model. Built with Python and Streamlit.

## Features
- **Kid-Friendly Interface**: Bright colors, rounded buttons, and fun fonts.
- **Safe AI Tutor**: The AI is instructed to be friendly, simple, and encouraging.
- **Secure**: API keys are handled securely within the session and not stored.

## Prerequisites
- Python 3.9 or higher
- A Google Gemini API Key (Get it from [Google AI Studio](https://aistudio.google.com/))

## Installation

1.  **Clone the repository** (or download the files):
    ```bash
    git clone <your-repo-url>
    cd <your-repo-folder>
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the application**:
    ```bash
    streamlit run app.py
    ```

2.  **Open in Browser**: The app will open automatically at `http://localhost:8501`.

3.  **Enter API Key**: Paste your Gemini API key in the sidebar to start chatting.

## Technologies Used
- **Streamlit**: For the web interface.
- **Google Generative AI**: For the chatbot intelligence (Gemini 2.0 Flash).
- **Python**: Core programming language.

## License
This project is open source and available under the [MIT License](LICENSE).
