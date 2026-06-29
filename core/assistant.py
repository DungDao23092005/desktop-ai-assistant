from brain.intent import IntentRecognizer
from core.listener import Listener
from core.speaker import Speaker


class Assistant:

    def __init__(self):

        self.listener = Listener()

        self.speaker = Speaker()

        self.intent = IntentRecognizer()

    def run(self):

        self.speaker.speak("Xin chào. Tôi đã sẵn sàng.")

        while True:

            text = self.listener.listen()

            if not text:
                continue

            intent = self.intent.recognize(text)

            print(intent)