##ok

import os
import subprocess
import webbrowser

import numpy as np
import sounddevice as sd
import speech_recognition as sr
import pyttsx3
import urllib.parse
# Ovoz sozlamalari
ovoz = pyttsx3.init()
ovoz.setProperty("rate", 165)

tanigich = sr.Recognizer()


def gapir(matn):
    print("JARVIS:", matn)
    ovoz.say(matn)
    ovoz.runAndWait()


def tingla():
    print("\nEshityapman... Gapiring!")
    try:
        audio = sd.rec(
            int(4 * 16000),
            samplerate=16000,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_data = sr.AudioData(
            audio.tobytes(),
            16000,
            2
        )

        matn = tanigich.recognize_google(
            audio_data,
            language="uz-UZ"
        )

        print("Siz:", matn)
        return matn.lower()

    except sr.UnknownValueError:
        print("Gap tushunilmadi.")
        return ""

    except sr.RequestError:
        gapir("Internet yoki ovozni tanish xizmatida xato.")
        return ""

    except Exception as xato:
        print("Xato:", xato)
        return ""


gapir("Assalomu alaykum. JARVIS ishga tushdi.")

while True:
    buyruq = tingla()

    if not buyruq:
        continue

    if "chrome" in buyruq:
        gapir("Chrome ochilmoqda.")
        subprocess.Popen(
            ["cmd", "/c", "start", "", "chrome"]
        )

    elif "telegram" in buyruq:
        gapir("Telegram ochilmoqda.")
        try:
            telegram = os.path.expandvars(
                r"%APPDATA%\Telegram Desktop\Telegram.exe"
            )
            os.startfile(telegram)
        except Exception:
            gapir("Telegram manzili topilmadi.")

    elif "bloknot" in buyruq:
        gapir("Bloknot ochilmoqda.")
        subprocess.Popen(["notepad.exe"])

    elif "google" in buyruq or "qidir" in buyruq:
        gapir("Nimani qidiramiz?")
        savol = tingla()
        if savol:
            webbrowser.open("https://www.google.com/search?q=" + (urllib.parse, quote).quote(savol))
    elif "to'xta" in buyruq or "toxta" in buyruq:
        gapir("Xayr. JARVIS to'xtadi.")
        break

    else:
        gapir("Bu buyruqni hali bilmayman.")