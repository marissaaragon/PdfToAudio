import pyttsx3
import PyPDF2
from tkinter.filedialog import *

# Prompt user to select a PDF
pdf_path = askopenfilename()

if pdf_path:
    with open(pdf_path, 'rb') as file:
        pdfreader = PyPDF2.PdfReader(file)
        pages = len(pdfreader.pages)
        player = pyttsx3.init()

        for num in range(pages):
            page = pdfreader.pages[num]
            text = page.extract_text()

            if text:
                player.say(text)
                player.runAndWait()