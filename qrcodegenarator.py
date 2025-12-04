import qrcode
import tkinter as tk
from PIL import Image, ImageTk
from time import strftime

form_url = "https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=z18LfsQS_06WtkZk8l3H2n0xedPaczhLhwrsv1wL_3BURDNPSThUMkxUR1dHUEoyNFk3NERPS0ZOQy4u"

# generate QR image in memory (no disk write)
qr_img = qrcode.make(form_url).convert("RGB")
qr_img = qr_img.resize((250, 250), Image.NEAREST)

root = tk.Tk()
root.title("Attendance Digital Clock")
root.geometry("400x550")
root.configure(bg="#111")

clock_label = tk.Label(root,
                       font=('Times New Roman', 40, 'italic'),
                       bg="#111", fg="cyan", pady=10)
clock_label.pack(pady=(20, 10))

def time():
    # clearer date/time formatting
    string = strftime('%I:%M:%S %p\n%A, %B %d, %Y')
    clock_label.config(text=string)
    clock_label.after(1000, time)

# convert PIL image to PhotoImage and keep a reference
photo = ImageTk.PhotoImage(qr_img)
qr_label = tk.Label(root, image=photo, bg="#111")
qr_label.image = photo  # prevent garbage collection
qr_label.pack(pady=10)

time()
root.mainloop()
