import tkinter as tk
from tkinter import messagebox
from yt_dlp import YoutubeDL

def download_video():
    url = entry.get()
    if not url:
        messagebox.showwarning("คำเตือน", "กรุณาใส่ลิงก์วีดีโอ YouTube")
        return

    try:
        ydl_opts = {
            'outtmpl': '%(title)s.%(ext)s',  # ชื่อไฟล์ = ชื่อวิดีโอ
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("สำเร็จ", "ดาวน์โหลดวีดีโอสำเร็จแล้ว")
    except Exception as e:
        messagebox.showerror("ข้อผิดพลาด", f"เกิดข้อผิดพลาด:\n{e}")

app = tk.Tk()
app.title("YouTube Video Downloader")
app.geometry("400x200")
app.config(bg="#f0f0f0")

tk.Label(app, text="ลิงก์วีดีโอ YouTube", font=("Helvetica", 12), bg="#f0f0f0").pack(pady=10)

entry = tk.Entry(app, width=45, font=("Helvetica", 12))
entry.pack(pady=10)

tk.Button(app, text="ดาวน์โหลดวีดีโอ", command=download_video, bg="#007bff", fg="white", font=("Helvetica", 12)).pack(pady=20)

app.mainloop()
