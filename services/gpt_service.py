import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key) if api_key else None


def generate_ai_response(stage: str, user_message: str):

    # If no API key or billing inactive, fallback
    if not client:
        return fallback_reply(stage)

    try:
        system_prompt = """
        You are a friendly and confident AI assistant for a professional gym.
        Keep responses short (max 4 lines).
        Be energetic and supportive.
        Use minimal emojis (🔥 💪 occasionally).
        Always guide conversation toward booking a trial.
        """

        stage_instruction = f"""
        Current stage: {stage}
        User said: {user_message}
        Respond appropriately.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": stage_instruction}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        print("OpenAI Error:", e)
        return fallback_reply(stage)


def fallback_reply(stage: str):
    if stage == "ask_goal":
        return "Welcome to Elevare Demo Gym 💪 What’s your goal — weight loss or muscle gain?"

    if stage == "ask_name":
        return "Great choice 🔥 Can I get your name to check available slots?"

    if stage == "ask_phone":
        return "Please share your phone number to confirm your FREE trial 💪"

    if stage == "trial_confirmed":
        return "You're booked for a FREE trial 🎉 Our trainer will contact you shortly!"

    return "Let’s continue your fitness journey 💪"