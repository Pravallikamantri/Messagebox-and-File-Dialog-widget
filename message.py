import tkinter as tk
from tkinter import messagebox, filedialog
root = tk.Tk()
root.title("Messagebox & File Dialog")
root.geometry("400x250")
def show_message():
    messagebox.showinfo("Info", "This is a message box")
def open_file():
    file = filedialog.askopenfilename()
    if file:
        result_label.config(text="Selected File:\n" + file)
    else:
        result_label.config(text="No file selected")
btn1 = tk.Button(root, text="Show Message", command=show_message, bg="lightblue")
btn1.pack(pady=10)
btn2 = tk.Button(root, text="Open File", command=open_file, bg="lightgreen")
btn2.pack(pady=10)
result_label = tk.Label(root, text="", wraplength=300)
result_label.pack(pady=20)
root.mainloop()