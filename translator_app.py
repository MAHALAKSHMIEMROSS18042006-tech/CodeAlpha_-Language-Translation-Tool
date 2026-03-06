from tkinter import *
from googletrans import Translator

translator = Translator()

def translate_text():
    text = input_box.get("1.0", END)
    translated = translator.translate(text, src=source_lang.get(), dest=target_lang.get())
    
    output_box.delete("1.0", END)
    output_box.insert(END, translated.text)

root = Tk()
root.title("Language Translator")
root.geometry("500x400")

Label(root, text="Enter Text").pack()

input_box = Text(root, height=5, width=50)
input_box.pack()

source_lang = StringVar(value="en")
target_lang = StringVar(value="hi")

Label(root, text="Source Language (en, hi, ta)").pack()
Entry(root, textvariable=source_lang).pack()

Label(root, text="Target Language (en, hi, ta)").pack()
Entry(root, textvariable=target_lang).pack()

Button(root, text="Translate", command=translate_text).pack(pady=10)

Label(root, text="Translated Text").pack()

output_box = Text(root, height=5, width=50)
output_box.pack()

root.mainloop()