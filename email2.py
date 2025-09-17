import pyautogui
import time 
import webbrowser 

webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
time.sleep (20)
pyautogui.click(x=100, y=200)
time.sleep(2)
pyautogui.write("ricardo.rlima@sp.senai.br")
pyautogui.press("tab")
pyautogui.write("mensagem automatica")
pyautogui.press("tab")
pyautogui.write("MIka linda")
time.sleep(1)
pyautogui.hotkey("ctrl","enter")