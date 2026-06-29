import speech_recognition as sr


class Listener:
    """Lắng nghe giọng nói và chuyển thành văn bản."""

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8

    def listen(self) -> str | None:
        try:
            with sr.Microphone() as source:
                print("\n🎤 Đang lắng nghe...")

                self.recognizer.adjust_for_ambient_noise(source, duration=1)

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10,
                )

                print("📝 Đang nhận dạng...")

                text = self.recognizer.recognize_google(
                    audio,
                    language="vi-VN",
                )

                print(f"👤 Bạn: {text}")

                return text

        except sr.WaitTimeoutError:
            print("⌛ Bạn chưa nói gì.")
            return None

        except sr.UnknownValueError:
            print("❌ Không nghe rõ.")
            return None

        except sr.RequestError as e:
            print(f"🌐 Lỗi kết nối Google Speech: {e}")
            return None

        except Exception as e:
            print(f"💥 Lỗi: {type(e).__name__}")
            print(e)
            return None