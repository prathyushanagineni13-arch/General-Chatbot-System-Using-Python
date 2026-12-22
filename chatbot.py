
import json
import logging
import google.generativeai as generativeai

from django.http import JsonResponse
from django.shortcuts import render

logger = logging.getLogger(__name__)

# Configure Google Generative AI
# Set your API key using an environment variable
import os
generativeai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

model = generativeai.GenerativeModel("gemini-1.5-flash")


def format_chat_history(chat_history):
    history = ""
    for chat in chat_history:
        history += f"User: {chat['user_message']}\n"
        history += f"AI: {chat['bot_response']}\n"
    return history


def chat(request):
    chat_history = request.session.get('chat_history', [])

    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message')

            logger.debug(f"Received user message: {user_message}")

            if user_message:
                prompt = f"""
                Current conversation:
                {format_chat_history(chat_history)}

                User: {user_message}
                AI:
                """

                response = model.generate_content(prompt)
                bot_response = response.text.strip()

                chat_history.append({
                    "user_message": user_message,
                    "bot_response": bot_response
                })

                request.session['chat_history'] = chat_history

                return JsonResponse({'reply': bot_response})

            return JsonResponse(
                {'reply': 'Please enter a message.'},
                status=400
            )

        except Exception as e:
            logger.error(f"Error processing request: {e}")
            return JsonResponse(
                {'reply': "Sorry, I couldn't process your request."},
                status=500
            )

    return render(
        request,
        'chatbot_page.html',
        {'chat_history': chat_history}
    )
    
