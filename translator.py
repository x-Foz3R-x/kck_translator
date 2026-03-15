import pyttsx3
import speech_recognition as sr
from deep_translator import GoogleTranslator

LANG = {'polski': 'pl-PL', 'angielski': 'en-US'}

def get_voice(language: str, voices: list) -> str:
    """Przeszukuje zainstalowane głosy i zwraca ID odpowiednie dla danego języka."""
    keyword = 'pl-PL' if language == 'polski' else 'en-US'
    for voice in voices:
        if keyword in voice.id:return voice.id
    return voices[0].id if voices else ""

def speak(text: str, lang: str):
    """Wyświetla i wypowiada przekazany tekst we wskazanym języku."""
    print(f"Asystent: {text}")
    try:
        engine = pyttsx3.init()
        voice_id = get_voice(lang, engine.getProperty('voices'))
        if voice_id: engine.setProperty('voice', voice_id)

        engine.say(text)
        engine.runAndWait()
    except Exception as e: print(f"[Błąd TTS]: {e}")

def listen(lang: str = 'pl-PL') -> str:
    """Nasłuchuje komendy z mikrofonu i zwraca rozpoznany tekst jako string."""
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 1

        if lang == 'pl-PL': print("Nasłuchuję...")
        else: print("Listening...")

        audio = r.listen(source)

        try: return r.recognize_google(audio, language=lang)
        except sr.UnknownValueError: return ""
        except sr.RequestError as e:
            print(f"Błąd serwisu rozpoznawania mowy: {e}")
            return ""

def translate(text: str, lang: str):
    """Tłumaczy tekst i wypowiada go w języku docelowym."""
    source = "pl" if lang == 'polski' else "en"
    target = "en" if lang == 'polski' else "pl"

    try:
        translation = GoogleTranslator(source, target).translate(text)
        if not translation or translation.isspace(): return
        speak(translation, "angielski" if lang == 'polski' else "polski")
    except Exception as e: print(f"Błąd tłumaczenia: {e}")

if __name__ == '__main__':
    speak("Witaj! Wybierz język: polski lub angielski.", "polski")

    current_lang = ""
    for _ in range(5):
        user_input = listen(LANG['polski'])
        if not user_input: continue

        if user_input.lower() in ['polski', 'angielski']:
            current_lang = user_input.lower()
            break
        elif user_input.lower() in ['bywaj', 'goodbye']:
            speak("Bywaj!", "polski")
            exit(0)

        speak("Nie rozumiem. Powiedz 'polski' lub 'angielski'.", "polski")

    if not current_lang:
        speak("Nie wybrano języka. Koniec programu.", "polski")
        exit(0)

    print("\n"*30 +"="*30)
    print(" DOSTĘPNE KOMENDY:")
    print(" - 'polski' / 'angielski' (zmiana języka)")
    print(" - 'bywaj' / 'goodbye' (wyjście)")
    print(" - [Inne zdania] -> Zostaną przetłumaczone")
    print("="*30)

    speak("W czym mogę pomóc?" if current_lang == 'polski' else "How can I help you?", current_lang)
    while True:
        user_input = listen(LANG[current_lang])

        if not user_input:
            print("Nie zrozumiano, powtórz..." if current_lang == 'polski' else "Didn't understand, repeat...")
            continue

        print(f"Użytkownik: {user_input}")
        command = user_input.lower()

        if command in ['polski', 'angielski', 'polish', 'english']:
            lang = 'polski' if command in ['polski', 'polish'] else 'angielski'
            if current_lang == lang:
                speak("Ten język jest już ustawiony." if current_lang == 'polski' else "This language is already set.", current_lang)
            else:
                current_lang = lang
                speak("Zmieniono język na polski. W czym mogę pomóc?" if current_lang == 'polski' else "Language changed to English. How can I help you?", current_lang)
        elif command in ['bywaj', 'goodbye']:
            speak("Aloha, do następnego razu!" if current_lang == 'polski' else "Goodbye, see you next time!", current_lang)
            break
        else: translate(user_input, current_lang)