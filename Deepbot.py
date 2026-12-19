
import requests
import json
import time

# ==============================
# CONFIGURATION
# ==============================

BOT_TOKEN = "9187920962:AAH7M-2fh9ksY0B3TD317mSm5CryAl37Frw"

EXTERNAL_API_URL = "num to info"

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/"


# ==============================
# TELEGRAM API FUNCTIONS
# ==============================

def send_message(chat_id, text, keyboard=None):

    url = BASE_URL + "sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }

    if keyboard:
        payload["reply_markup"] = json.dumps(keyboard)

    try:
        requests.post(url, data=payload, timeout=15)

    except requests.RequestException as error:
        print("Send error:", error)


def get_updates(offset):

    url = BASE_URL + "getUpdates"

    params = {
        "offset": offset,
        "timeout": 30
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=35
        )

        return response.json()

    except requests.RequestException as error:
        print("Polling error:", error)
        return {"ok": False, "result": []}


# ==============================
# KEYBOARD
# ==============================

keyboard = {
    "keyboard": [
        [
            {"text": "📱 Phone Lookup"}
        ]
    ],
    "resize_keyboard": True
}


# ==============================
# PHONE VALIDATION
# ==============================

def valid_number(number):

    return (
        len(number) == 10
        and number.isdigit()
    )


# ==============================
# DEMO API RESPONSE
# ==============================

def phone_lookup(number):

    # Safe educational demo.
    # Does not retrieve personal information.

    result = {
        "status": "success",
        "message": "Demo API response",
        "phone": "XXXXXX" + number[-4:],
        "lookup_type": "simulation"
    }

    return json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    )


# ==============================
# MAIN BOT
# ==============================

def main():

    if not BOT_TOKEN:
        print("Please enter your Telegram BOT_TOKEN.")
        return

    print("Bot is running...")

    offset = 0

    while True:

        updates = get_updates(offset)

        if updates.get("ok"):

            for update in updates.get("result", []):

                offset = update["update_id"] + 1

                message = update.get("message", {})

                if not message:
                    continue

                chat_id = message["chat"]["id"]

                text = message.get("text", "").strip()

                # START COMMAND
                if text == "/start":

                    send_message(
                        chat_id,
                        "👋 <b>Welcome!</b>\n\n"
                        "Welcome to Phone Lookup Bot.\n"
                        "Select an option below.",
                        keyboard
                    )

                # PHONE LOOKUP BUTTON
                elif text == "📱 Phone Lookup":

                    send_message(
                        chat_id,
                        "📞 Send 10 digit mobile number:"
                    )

                # PHONE NUMBER
                elif valid_number(text):

                    result = phone_lookup(text)

                    send_message(
                        chat_id,
                        "<b>Demo API Response:</b>\n\n"
                        "<pre>" + result + "</pre>"
                    )

                # INVALID INPUT
                else:

                    send_message(
                        chat_id,
                        "❌ <b>Invalid input!</b>\n\n"
                        "Please enter a valid 10-digit "
                        "numeric mobile number."
                    )

        time.sleep(1)


# ==============================
# RUN BOT
# ==============================

if __name__ == "__main__":
    main()
    
