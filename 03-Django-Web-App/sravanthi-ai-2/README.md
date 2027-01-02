SRAVANTHI AI 2 is the backend-driven second version of my multilingual SRAVANTHI AI project, built with Python, Django, and the Gemini API.
While Version 1 (hosted on Hugging Face Spaces with a fast Groq model) focuses on lightweight browser-side speed and Markdown table rendering, Version 2 moves API calls to a secure Django backend for higher factual accuracy and more natural Telugu responses.

Key Features

• Multilingual Support: Understands and responds in English, Telugu (including Romanized Telugu / Tenglish), Korean, Japanese, and other languages.
• Text, Voice, and Image Input: Supports typed prompts, microphone voice input, camera capture, and gallery image uploads.
• Secure Backend API Calls: Uses Python's built-in urllib.request in gemini/views.py and reads GEMINI_API_KEY from environment variables instead of hardcoding secrets.
• Accurate Factual Responses: Improved factual reliability compared to the smaller fast model in Version 1 (for example, accurately answering general knowledge and Indian Constitution article questions).

Tech Stack

• Backend: Python, Django, Gunicorn
• Frontend: HTML, CSS, JavaScript (gemini/templates/gemini/index.html)
• AI Integration: Gemini API via urllib.request
• Deployment: Render (03-Django-Web-App/sravanthi-ai-2)

Project Structure

Show Code

Run Locally

1. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
2. Set your Gemini API key as an environment variable:bash
export GEMINI_API_KEY="your_gemini_api_key"
Use code with caution.
3. Start the Django development server:bash
python manage.py runserver
Use code with caution.
4. Open http://127.0.0.1:8000/ in your browser.

Render Deployment Settings

• Root Directory: 03-Django-Web-App/sravanthi-ai-2
• Build Command: pip install -r requirements.txt
• Start Command: gunicorn config.wsgi:application
• Environment Variable: GEMINI_API_KEY
