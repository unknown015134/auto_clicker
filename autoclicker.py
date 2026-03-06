import threading
import time
import tkinter as tk
from pynput import mouse

# ===== STATE =====
CPS = 20
clicking = False
mouse_controller = mouse.Controller()

# ===== CLICK LOOP =====
def click_loop():
    global clicking
    while clicking:
        start = time.perf_counter()
        mouse_controller.click(mouse.Button.left, 1)

        elapsed = time.perf_counter() - start
        sleep_time = max(0, (1 / CPS) - elapsed)
        time.sleep(sleep_time)

# ===== TOGGLE CLICKING =====
def toggle_clicking():
    global clicking
    clicking = not clicking
    update_status()

    if clicking:
        threading.Thread(target=click_loop, daemon=True).start()

# ===== UPDATE STATUS =====
def update_status():
    if clicking:
        status_label.config(text=f"CLICKING ({CPS} CPS)", fg="green")
    else:
        status_label.config(text=f"STOPPED ({CPS} CPS)", fg="red")

# ===== CHANGE CPS =====
def set_cps(value):
    global CPS
    CPS = value
    update_status()

# ===== GLOBAL MOUSE =====
def on_mouse_click(x, y, button, pressed):
    if pressed and button == mouse.Button.middle:
        toggle_clicking()

mouse.Listener(on_click=on_mouse_click).start()

# ===== WINDOW =====
root = tk.Tk()
root.title("Auto Clicker")
root.geometry("400x200")
root.attributes("-topmost", True)
root.resizable(False, False)

title = tk.Label(root, text="AUTO CLICKER",
                 font=("Segoe UI", 14, "bold"))
title.pack(pady=(10, 5))

status_label = tk.Label(root, text="STOPPED (20 CPS)",
                        font=("Segoe UI", 12),
                        fg="red")
status_label.pack(pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="5 CPS",
          width=8, command=lambda: set_cps(5)).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="25 CPS",
          width=8, command=lambda: set_cps(25)).grid(row=0, column=1, padx=5)

tk.Button(button_frame, text="50 CPS",
          width=8, command=lambda: set_cps(50)).grid(row=0, column=2, padx=5)

tk.Button(button_frame, text="100 CPS",
          width=8, command=lambda: set_cps(100)).grid(row=0, column=3, padx=5)

tk.Button(button_frame, text="200 CPS",
          width=8, command=lambda: set_cps(200)).grid(row=0, column=4, padx=5)

info_label = tk.Label(root,
                      text="Middle Mouse = Toggle",
                      font=("Segoe UI", 9))
info_label.pack(pady=5)

update_status()

root.mainloop()