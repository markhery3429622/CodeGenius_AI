CODEGENIUS AI - STARTER PROJECT

What is included:
- Flask Python backend
- Dark cybersecurity-inspired dashboard
- Python syntax checker (checks syntax only; it does NOT execute submitted code)
- AI assistant interface placeholder
- Language selector for Python, Java, and JavaScript
- Ethical hacking learning/tools section placeholders

IMPORTANT SECURITY NOTE:
Do not run unknown code directly on your computer or on the Flask server.
This starter project does not execute user-submitted code. A properly isolated
sandbox and server-side limits must be designed before adding code execution.
Ethical hacking tools should only be used on systems you own or have permission
to test.

WINDOWS / VS CODE SETUP:
1. Extract the ZIP file.
2. Open the extracted CodeGenius_AI folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:
   py -m venv .venv
5. Activate the environment in PowerShell:
   .\.venv\Scripts\Activate.ps1
6. Install packages:
   python -m pip install -r requirements.txt
7. Start the website:
   python app.py
8. Open this address in your browser:
   http://127.0.0.1:5000

If PowerShell blocks activation, run this once in the same terminal:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
Then activate the environment again.

NEXT DEVELOPMENT STEPS:
- Connect a real Generative AI API securely using an environment variable.
- Add code explanation and code-fix features.
- Add Java and JavaScript static analysis.
- Design a safe isolated code execution sandbox before any Run feature.
- Build authorized, educational cybersecurity learning modules.
