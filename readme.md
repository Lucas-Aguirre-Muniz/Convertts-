Convertts 1.0 is an ambitious and versatile open-sourced image to text to speech convertor entirely created by me. I have left a small guide here. If you find any further issues please feel free to e-mail me any issues at lucas.santi.aguirre@gmail.com
# Important Before starting
- Requires Tesseract (.img -> .txt) as per the Pytesseract documentation.
- Replace the file path that pytesseract uses with your own Tesseract.
Either way, you may find [this](https://github.com/ub-mannheim/tesseract/wiki) link useful.
- Replace the values with 2 ##'s based on your preferences.
- If after doing this correctly the program still refuses to function, it is likely the user is either using an old version of windows or another operating system, change get_image to the hotkey setup depending on the OS.
## Values
start_shortcut = "`" is used for the key to start the program.

end_shortcut = "p" is used to end the program.

cooldown = 3 is used as a cooldown for when the user takes a picture, bigger increments will make the program more likely to respond to slow users but the program will become slower. This is measured in seconds.

output = "output.mp3" is the name of the output file which is outputted and then reproduced.

tts = Communicate(text=text, voice = "en-GB-RyanNeural") the most important part is the "en-GB-RyanNeural" part, look up tesseract voices to replace the original voice in the program.
## Functions
#### get_image 
Activates the windows snipping tool and copies the image acquired from the clipboard after a set time.
#### image_to_text
Prompts the pytesseract library to convert the image to text.
#### text_to_tts
Passes the text to the edge_tts library to make the mp3 file and then reproduces it.