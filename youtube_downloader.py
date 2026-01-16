from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Progressbar
import yt_dlp
import time
from pathlib import Path
from os import path
import threading
import clipboard

folder_loc = str(Path.home() / "Downloads")

def progress_hook(d, progress_bar, screen_tk):
    if d['status'] == 'downloading':
        p = d['_percent_str']
        p = p.replace('%', '')
        progress_bar['value'] = float(p)
        screen_tk.update_idletasks()

def download_audio(url_var, name_var, progress_bar, screen_tk, vb, ab):
    global folder_loc
    url1 = url_var.get()
    name1 = name_var.get()

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{folder_loc}/{name1 or "%(title)s"}.%(ext)s',
        'progress_hooks': [lambda d: progress_hook(d, progress_bar, screen_tk)],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url1])

    vb['state'] = NORMAL
    ab['state'] = NORMAL
    time.sleep(0.5)
    progress_bar['value'] = 0
    url_var.set("")
    name_var.set("")

def download_video(url_var, name_var, progress_bar, screen_tk, vb, ab):
    global folder_loc
    url1 = url_var.get()
    name1 = name_var.get()

    ydl_opts = {
        'format': 'best',
        'outtmpl': f'{folder_loc}/{name1 or "%(title)s"}.%(ext)s',
        'progress_hooks': [lambda d: progress_hook(d, progress_bar, screen_tk)],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url1])

    ab['state'] = NORMAL
    vb['state'] = NORMAL
    time.sleep(0.5)
    progress_bar['value'] = 0
    url_var.set("")
    name_var.set("")

def main():
    screen = Tk()
    screen.title("YouTube Downloader 5.0")
    screen.geometry("800x600")
    screen.resizable(False, False)

    bgimage = PhotoImage(file="YouTube downloader background.png")
    Label(screen, image=bgimage).pack()
    screen.iconbitmap('icon 4.ico')

    url = StringVar()
    name = StringVar()

    def location():
        global folder_loc
        folder_loc = filedialog.askdirectory()

    def paste_text():
        url.set(clipboard.paste())

    m = Menu(screen, tearoff=0)
    m.add_command(label="Paste", command=paste_text)

    def do_popup(event):
        try:
            m.tk_popup(event.x_root, event.y_root)
        finally:
            m.grab_release()

    Entry(textvariable=url, width=19, bd=3, font=("Segoe UI", 22)).place(x=25, y=115)
    Button(text="Paste", fg="white", bg="red3", height=1, pady=7, width=10, font=("Segoe UI", 12), command=paste_text).place(x=350, y=113)
    Entry(textvariable=name, width=26, bd=3, font=("Segoe UI", 22)).place(x=25, y=210)
    progress = Progressbar(screen, orient=HORIZONTAL, length=300, mode='determinate')
    progress.place(x=81, y=490)
    Button(text="Folder", fg="white", bg="red3", height=1, pady=7, width=10, font=("Segoe UI", 12), command=location).place(x=180, y=300)

    vb = Button(text="Video", fg="white", bg="red3", height=1, pady=7, width=10, font=("Segoe UI", 12))
    vb.place(x=125, y=393)
    ab = Button(text="Audio", fg="white", bg="red3", height=1, pady=7, width=10, font=("Segoe UI", 12))
    ab.place(x=235, y=393)

    vb['command'] = lambda: threading.Thread(target=download_video, args=(url, name, progress, screen, vb, ab)).start()
    ab['command'] = lambda: threading.Thread(target=download_audio, args=(url, name, progress, screen, vb, ab)).start()

    screen.mainloop()

if __name__ == "__main__":
    main()
