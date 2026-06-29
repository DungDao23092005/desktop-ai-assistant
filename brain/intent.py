from constants.actions import Action
from models.intent import Intent


class IntentRecognizer:

    def recognize(self, text: str) -> Intent:

        text = text.lower().strip()

        if "youtube" in text:

            return Intent(
                action=Action.OPEN_YOUTUBE
            )

        if "google" in text:

            return Intent(
                action=Action.OPEN_GOOGLE
            )

        if text.startswith("tìm kiếm"):

            query = text.replace("tìm kiếm", "").strip()

            return Intent(
                action=Action.SEARCH_GOOGLE,
                params={
                    "query": query
                }
            )

        if "mấy giờ" in text:

            return Intent(
                action=Action.GET_TIME
            )

        if "thoát" in text:

            return Intent(
                action=Action.EXIT
            )

        return Intent(
            action=Action.CHAT,
            params={
                "message": text
            }
        )