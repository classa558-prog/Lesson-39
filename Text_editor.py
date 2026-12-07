from tkinter import *
from tkinter.filedialog import asksaveasfilename
from tkinter.filedialog import askopenfilename

Window = Tk()
Window.title("Codingal's text editor.")
Window.geometry("500x500")

Multi_line = Text(Window)

def save():
    files = [("All files", "*.*"), ("Python files", "*.py"), ("Text_Document", "*.txt")]
    file_path = asksaveasfilename(filetypes = files, defaultextension = ".txt")
    if not file_path:
        return
    with open(file_path, "w") as input_file:
        m = Multi_line.get(1.0, END)
        input_file.write(m)
    Window.title(f"Codingal's text editor - {file_path}")

def open_file():
    file_path = askopenfilename(filetypes=[("Text_Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    with open(file_path, "r") as input_file:
        Multi_line.delete(1.0, END)
        text = input_file.read()
        Multi_line.insert(END, text)
    Window.title(f"Codingal's text editor - {file_path}")

Frame1 = Frame(master = Window, relief = "groove", bd = 5)
Frame1.grid(row = 0, column=0, sticky="NSEW")
Multi_line.grid(row = 0, column=1, sticky="NSEW")

Button1 = Button(master = Frame1, text = "Open", command = open_file)
Button2 = Button(master = Frame1, text = "Save as", command=save)
Button1.pack(padx=5, pady=5)
Button2.pack(padx=5, pady=5)

Window.mainloop()