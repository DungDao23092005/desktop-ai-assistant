import os
import time
from gtts import gTTS
import pygame


class Speaker:
    """Chuyển văn bản thành giọng nói."""

    def __init__(self):
        pygame.mixer.init()

    def speak(self, text: str):
        if not text:
            return

        filename = "temp/voice.mp3"

        # Nếu file cũ còn tồn tại thì xóa
        if os.path.exists(filename):
            try:
                os.remove(filename)
            except PermissionError:
                pass

        print(f"🤖 AI: {text}")

        tts = gTTS(
            text=text,
            lang="vi",
            slow=False,
        )

        tts.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.unload()