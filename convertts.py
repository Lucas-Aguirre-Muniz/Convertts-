from pytesseract import pytesseract as pyt
from keyboard import add_hotkey
from keyboard import wait
from sys import exit
from asyncio import run
from edge_tts import Communicate
from playsound3 import playsound
from pyautogui import hotkey
from time import sleep
from PIL import ImageGrab

start_shortcut = "`" ##
end_shortcut = "p" ##

def main():
    cooldown = 3 ## seconds
    output = "output.mp3" ##
    tesseract_cmd_path = "C:\\Users\\YOURNAME\\AppData\\Local\\Programs\\Tesseract-OCR\\tesseract.exe" ## REPLACE WITH OWN PATH (example)
    image = get_image(cooldown=cooldown)
    text = image_to_text(image, tesseract_cmd_path)
    run(text_to_tts(text, output))
    


# gets image
def get_image(cooldown):
    # activate windows snipping
    hotkey('win', 'shift', 's')
    # wait for determined cooldown
    sleep(cooldown)
    # get the image
    img = ImageGrab.grabclipboard()
    
    if img is not None:
        return(img)
    else:
        print("No image was found in the clipboard")
# image -> text
def image_to_text(image, tesseract_cmd_path) -> str:
    pyt.tesseract_cmd = tesseract_cmd_path
    text = pyt.image_to_string(image)
    return text
# text -> tts
async def text_to_tts(text, output):
    tts = Communicate(text=text, voice = "en-GB-RyanNeural") ##
    await tts.save(output)
    playsound(output)

if __name__ == "__main__":
    print(f"Press {start_shortcut} to capture text and {end_shortcut} to quit.")

    # Register the hotkeys once
    add_hotkey(start_shortcut, main)

    # Keep the program alive until the end shortcut is pressed
    wait(end_shortcut)
    exit