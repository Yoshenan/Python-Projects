import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")

def time():
    string = strftime('%H :%M :%S %p \n  %A  %B %D')
    label.config(text = string)
    label.after(1000 , time)

label = tk.Label(root , font= ('Times New Roman', 100 , 'italic' ) , background='cyan', foreground='black' ,padx= 20 , pady =20)
label.pack(anchor='center' ,expand=True )

time()

root.mainloop()


