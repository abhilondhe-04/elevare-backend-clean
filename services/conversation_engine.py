from services.session_manager import get_user_session, update_user_session
from services.lead_service import create_lead
from services.gpt_service import generate_ai_response


def generate_reply(user_id: str, message: str):

    session = get_user_session(user_id)
    message_lower = message.lower().strip()

    # 🟢 If conversation completed
    if session.stage == "completed":

        # If user clearly wants restart
        if any(word in message_lower for word in ["restart", "start again"]):
            update_user_session(user_id, "stage", "goal")
            update_user_session(user_id, "goal", None)
            update_user_session(user_id, "name", None)
            update_user_session(user_id, "phone", None)

            return generate_ai_response("ask_goal", message)

        if any(word in message_lower for word in ["thanks", "ok", "okay"]):
            return "Looking forward to seeing you at the gym 💪🔥"

        return "You're already booked for a FREE trial 🎉 If you'd like to start again, just say 'restart'."

    # 🔁 Restart only if not completed
    if message_lower in ["hi", "hello", "hey"] and session.stage != "completed":
        update_user_session(user_id, "stage", "goal")
        update_user_session(user_id, "goal", None)
        update_user_session(user_id, "name", None)
        update_user_session(user_id, "phone", None)

        return generate_ai_response("ask_goal", message)

    # 🟢 Stage 1 – Start
    if session.stage == "start":
        update_user_session(user_id, "stage", "goal")
        return generate_ai_response("ask_goal", message)

    # 🟢 Stage 2 – Goal Selection
    if session.stage == "goal":

        if any(word in message_lower for word in ["weight", "fat", "loss"]):
            update_user_session(user_id, "goal", "weight loss")
            update_user_session(user_id, "stage", "ask_name")
            return generate_ai_response("ask_name", message)

        elif any(word in message_lower for word in ["muscle", "gain", "bulk"]):
            update_user_session(user_id, "goal", "muscle gain")
            update_user_session(user_id, "stage", "ask_name")
            return generate_ai_response("ask_name", message)

        else:
            return generate_ai_response("clarify_goal", message)

    # 🟢 Stage 3 – Ask Name
    if session.stage == "ask_name":

        clean_name = message.strip().capitalize()

        update_user_session(user_id, "name", clean_name)
        update_user_session(user_id, "stage", "ask_phone")

        return generate_ai_response("ask_phone", message)

    # 🟢 Stage 4 – Ask Phone
    if session.stage == "ask_phone":

        phone = message.strip()

        if not phone.isdigit() or len(phone) != 10:
            return "Please enter a valid 10-digit phone number 💪"

        update_user_session(user_id, "phone", phone)

        create_lead(
            user_id=user_id,
            name=session.name,
            phone=phone,
            goal=session.goal
        )

        update_user_session(user_id, "stage", "completed")

        return generate_ai_response("trial_confirmed", phone)

    return "Let’s continue your fitness journey 💪"