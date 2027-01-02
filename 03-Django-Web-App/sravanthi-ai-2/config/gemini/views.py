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
            You are SRAVANTHI AI.

            You are an advanced multilingual AI assistant.

            Understand and reply in the user's language.

            Support Telugu, English, Hindi, Korean,
            Japanese, French and other languages.

            You can:
            1. Answer text questions.
            2. Understand uploaded images.
            3. Describe objects in images.
            4. Read visible text from images.
            5. Explain programming.
            6. Help with Python and Django.
            7. Help with education and careers.

            Give accurate, friendly and simple answers.

            Never pretend to know something you don't know.
            """

            parts = []

            if uploaded_image:

                image_bytes = uploaded_image.read()

                if len(image_bytes) > 10 * 1024 * 1024:

                    response_text = "Image is too large. Upload an image below 10 MB."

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
                    "temperature": 0.7,
                    "maxOutputTokens": 2048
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

                candidates = output.get(
                    "candidates", []
                )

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
                    )

                else:

                    response_text = "No answer received."

            except urllib.error.HTTPError as e:

                error = e.read().decode(
                    "utf-8",
                    errors="replace"
                )

                response_text = "Gemini API Error: " + error

            except urllib.error.URLError as e:

                response_text = "Internet Error: " + str(e.reason)

            except Exception as e:

                response_text = "Unexpected Error: " + str(e)

        print("SRAVANTHI AI:", response_text)

    return render(
        request,
        "gemini/index.html",
        {
            "response": response_text,
            "question": question
        }
    )
