@echo off
echo Starting AI Voice FIR Assistant...

echo Ensure you have Ollama running with 'mistral' model installed: 'ollama run mistral'
echo Creating and Activating Virtual Environment, installing dependencies...

if not exist venv (
    python -m venv venv
)

echo Starting FastAPI Backend...
start cmd /k "call venv\Scripts\activate && pip install -r requirements.txt && uvicorn backend.main:app --reload --port 8000"

timeout /t 10

echo Starting Streamlit Frontend...
start cmd /k "call venv\Scripts\activate && streamlit run frontend\app.py"

echo Both services launched in new terminal windows! Follow the Streamlit URL to test.
pause
