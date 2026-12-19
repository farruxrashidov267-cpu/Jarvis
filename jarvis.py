import os
import time
import subprocess
import webbrowser
import urllib.parse

import numpy as np
import sounddevice as sd
import speech_recognition as sr
import pyttsx3
import pyautogui
import pyperclip

# Ovoz sozlamalari
ovoz = pyttsx3.init()
ovoz.setProperty("rate", 165)
tanigich = sr.Recognizer()


def gapir(matn):
    print("JARVIS:", matn)
    ovoz.say(matn)
    ovoz.runAndWait()


def tingla(sekund=5):
    print("\nEshityapman... Gapiring!")
    try:
        audio = sd.rec(
            int(sekund * 16000),
            samplerate=16000,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_data = sr.AudioData(
            audio.tobytes(), 16000, 2
        )

        matn = tanigich.recognize_google(
            audio_data, language="uz-UZ"
        )

        print("Siz:", matn)
        return matn.lower().strip()

    except sr.UnknownValueError:
        gapir("Gappingizni tushunmadim.")
    except sr.RequestError:
        gapir("Internet yoki ovozni tanishda xato.")
    except Exception as xato:
        print("Xato:", xato)

    return ""


def telegram_xabar():
    gapir("Kimga xabar yubormoqchisiz?")
    ism = tingla()

    if not ism:
        return

    telegram = os.path.expandvars(
        r"%APPDATA%\Telegram Desktop\Telegram.exe"
    )

    try:
        if os.path.exists(telegram):
            subprocess.Popen([telegram])
        else:
            subprocess.Popen(
                ["cmd", "/c", "start", "", "tg://"]
            )
    except Exception as xato:
        print("Telegramni ochishda xato:", xato)
        gapir("Telegramni ochib bo'lmadi.")
        return

    time.sleep(3)

    # Telegram qidiruvi
    pyautogui.hotkey("ctrl", "f")
    time.sleep(1)
    pyperclip.copy(ism)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(3)
    pyautogui.press("enter")
    time.sleep(2)

    gapir(
        "Ekranni tekshiring. To'g'ri odam ochilgan bo'lsa "
        "davom deying. Aks holda bekor deying."
    )

    tasdiq = tingla()

    if "davom" not in tasdiq and "ha" not in tasdiq:
        gapir("Bekor qilindi. Xabar yuborilmadi.")
        return

    gapir("Yubormoqchi bo'lgan xabaringizni ayting.")
    xabar = tingla(sekund=8)

    if not xabar:
        gapir("Xabar olinmadi. Bekor qilindi.")
        return

    gapir("Xabaringiz: " + xabar)
    gapir("Yuborish uchun yubor deying. Bekor qilish uchun bekor deying.")

    tasdiq = tingla()

    if "yubor" not in tasdiq:
        gapir("Xabar yuborilmadi.")
        return

    # Xabarni yozish va yuborish
    pyperclip.copy(xabar)
    pyautogui.hotkey("ctrl", "v")

    gapir("Xabar yozildi. Yuborish uchun ekrandagi suhbatni "
          "yana bir marta tekshiring.")

    yakun = tingla()

    if "yubor" in yakun:
        pyautogui.press("enter")
        gapir("Xabar yuborish buyrug'i bajarildi.")
    else:
        pyautogui.hotkey("ctrl", "a")
        pyautogui.press("backspace")
        gapir("Yuborish bekor qilindi.")


gapir("Assalomu alaykum. JARVIS ishga tushdi.")

while True:
    buyruq = tingla()

    if not buyruq:
        continue

    if "telegram" in buyruq and (
        "xabar" in buyruq or "yoz" in buyruq
    ):
        telegram_xabar()

    elif "telegram" in buyruq:
        gapir("Telegram ochilmoqda.")
        telegram = os.path.expandvars(
            r"%APPDATA%\Telegram Desktop\Telegram.exe"
        )
        try:
            if os.path.exists(telegram):
                os.startfile(telegram)
            else:
                subprocess.Popen(
                    ["cmd", "/c", "start", "", "tg://"]
                )
        except Exception as xato:
            print("Xato:", xato)
            gapir("Telegramni ochib bo'lmadi.")

    elif "chrome" in buyruq:
        gapir("Chrome ochilmoqda.")
        subprocess.Popen(
            ["cmd", "/c", "start", "", "chrome"]
        )

    elif "bloknot" in buyruq:
        gapir("Bloknot ochilmoqda.")
        subprocess.Popen(["notepad.exe"])
    elif "google" in buyruq or "qidir" in buyruq:
        gapir("Nimani qidiramiz?")
        savol = tingla()
        if savol:
            webbrowser.open(
                "https://www.google.com/search?q="
                + urllib.parse.quote(savol)
            )
    elif "to'xta" in buyruq or "toxta" in buyruq:
        gapir("Xayr. JARVIS to'xtadi.")
        break

    else:
        gapir("Bu buyruqni hali bilmayman.")