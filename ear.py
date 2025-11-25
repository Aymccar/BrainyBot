import speech_recognition as sr

class Ear:
    def __init__(self, mic_index=0, language="fr-FR"):
        self.recognizer = sr.Recognizer()
        self.mic_index = mic_index
        self.language = language
        self.microphone = sr.Microphone(device_index=self.mic_index)

    def listen(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
            audio = self.recognizer.listen(source)
        return audio

    def recognize(self, audio):
        try:
            text = self.recognizer.recognize_google(audio, language=self.language)
            return 0, text
        except sr.UnknownValueError:
            return 1, None
        except sr.RequestError as e:
            return 2, str(e)

if __name__ == "__main__":
    ear = Ear()
    print("Listening...")
    audio_data = ear.listen()
    code, result = ear.recognize(audio_data)
    if code == 0:
        print("Recognized Text:", result)
    elif code == 1:
        print("Could not understand the audio.")
    elif code == 2:
        print("Recognition error:", result)
