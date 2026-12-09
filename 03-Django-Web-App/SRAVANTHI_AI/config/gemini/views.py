import os
import json
import base64
import urllib.request
import urllib.error

from django.shortcuts import render


def index(request):

    response_text = ""
    question = ""

    if request.method == "POST":

        question = request.POST.get(
            "question", ""
        ).strip()

        uploaded_image = request.FILES.get("image")

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:

            response_text = "Gemini API Key Not Found!"

        elif not question and not uploaded_image:

            response_text = "Please enter a question or upload an image."

        else:

            url = (
                "https://generativelanguage.googleapis.com/v1beta/"
                "models/gemini-3.5-flash-lite:generateContent"
            )

            system_instruction = """
You are SRAVANTHI AI, an intelligent multilingual AI assistant.

IMPORTANT LANGUAGE RULES:

1. Detect the language of the user's latest question.
2. Always answer in exactly the same language.
3. If the user writes in Telugu, answer in Telugu.
4. If the user writes in English, answer in English.
5. If the user writes in Hindi, answer in Hindi.
6. If the user writes in Korean, answer in Korean.
7. Support Japanese, French, Spanish and other languages.
8. Never change the user's language unnecessarily.
9. Never repeat the user's question as your answer.
10. Never give a generic response when you can answer the question.

YOUR CAPABILITIES:

- Answer general knowledge questions.
- Explain Python programming.
- Teach Django development.
- Explain Artificial Intelligence.
- Help with Robotics.
- Understand uploaded images.
- Read visible text in images.
- Explain educational topics.
- Provide career guidance.
- Help users learn languages.
- Explain South Korean culture and technology.

RESPONSE STYLE:

- Give direct and meaningful answers.
- Use simple language.
- Provide examples when necessary.
- Use headings and bullet points when helpful.
- Be friendly, accurate and professional.
- If you do not know something, say so honestly.

You are created by Sravanthi Mujiganti.

Your name is SRAVANTHI AI.
"""

            parts = []

            if uploaded_image:

                image_bytes = uploaded_image.read()

                if len(image_bytes) > 10 * 1024 * 1024:

                    response_text = (
                        "Image is too large. "
                        "Upload an image below 10 MB."
                    )

                    return render(
                        request,
                        "gemini/index.html",
                        {
                            "response": response_text,
                            "question": question
                        }
                    )

                mime_type = uploaded_image.content_type

                if mime_type not in [
                    "image/jpeg",
                    "image/png",
                    "image/webp",
                    "image/heic",
                    "image/heif"
                ]:

                    response_text = "Please upload a supported image."

                    return render(
                        request,
                        "gemini/index.html",
                        {
                            "response": response_text,
                            "question": question
                        }
                    )

                image_base64 = base64.b64encode(
                    image_bytes
                ).decode("utf-8")

                parts.append({
                    "inline_data": {
                        "mime_type": mime_type,
                        "data": image_base64
                    }
                })

            if question:

                parts.append({
                    "text": question
                })

            else:

                parts.append({
                    "text": "Describe this image in detail."
                })

            data = {

                "systemInstruction": {
                    "parts": [
                        {
                            "text": system_instruction
                        }
                    ]
                },

                "contents": [
                    {
                        "role": "user",
                        "parts": parts
                    }
                ],

                "generationConfig": {
                    "temperature": 0.5,
                    "maxOutputTokens": 4096
                }
            }

            try:

                request_data = json.dumps(
                    data
                ).encode("utf-8")

                req = urllib.request.Request(
                    url,
                    data=request_data,
                    headers={
                        "Content-Type": "application/json",
                        "x-goog-api-key": api_key
                    },
                    method="POST"
                )

                with urllib.request.urlopen(
                    req,
                    timeout=120
                ) as result:

                    output = json.loads(
                        result.read().decode("utf-8")
                    )

                candidates = output.get("candidates", [])

                if candidates:

                    answer_parts = []

                    for part in candidates[0].get(
                        "content", {}
                    ).get("parts", []):

                        if part.get("text"):

                            answer_parts.append(
                                part["text"]
                            )

                    response_text = "\n".join(
                        answer_parts
                    ).strip()

                    if not response_text:

                        response_text = (
                            "AI could not generate an answer. "
                            "Please try again."
                        )

                else:

                    response_text = (
                        "No answer received from Gemini AI."
                    )

            except urllib.error.HTTPError as e:

                error = e.read().decode(
                    "utf-8",
                    errors="replace"
                )

                response_text = "Gemini API Error: " + error

            except urllib.error.URLError as e:

                response_text = (
                    "Internet Error: " + str(e.reason)
                )

            except Exception as e:

                response_text = (
                    "Unexpected Error: " + str(e)
                )

        print("SRAVANTHI AI:", response_text)

    return render(
        request,
        "gemini/index.html",
        {
            "response": response_text,
            "question": question
        }
                    )
