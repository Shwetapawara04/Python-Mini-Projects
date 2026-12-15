import tkinter as tk
from time import strftime, time

BG_COLOR = "#0b0f17"
FG_COLOR = "#22d3ee"
DATE_COLOR = "#94a3b8"
TIME_FONT = ("Segoe UI", 36, "bold")
DATE_FONT = ("Segoe UI", 12)


class DigitalClock:

  def __init__(self, root: tk.Tk) -> None:
    self.root = root
    self.root.title("Digital Clock")
    self.root.geometry("440x220")
    self.root.minsize(320, 160)
    self.root.configure(bg=BG_COLOR)

    self.use_24h = False
    self._after_id: str | None = None

    self.time_label = tk.Label(
        root,
        font=TIME_FONT,
        bg=BG_COLOR,
        fg=FG_COLOR,
    )
    self.time_label.pack(expand=True, pady=(20, 0))

    self.date_label = tk.Label(
        root,
        font=DATE_FONT,
        bg=BG_COLOR,
        fg=DATE_COLOR,
    )
    self.date_label.pack()

    self.toggle_btn = tk.Button(
        root,
        text="Switch to 24-Hour",
        command=self.toggle_format,
        bg="#1e293b",
        fg="#e2e8f0",
        activebackground="#334155",
        activeforeground="#ffffff",
        relief="flat",
        padx=10,
        pady=4,
    )
    self.toggle_btn.pack(pady=(10, 16))

    self.root.protocol("WM_DELETE_WINDOW", self.on_close)
    self.update_clock()

  def toggle_format(self) -> None:
    self.use_24h = not self.use_24h
    self.toggle_btn.config(
        text="Switch to 12-Hour" if self.use_24h else "Switch to 24-Hour"
    )
    self.refresh_display()

  def refresh_display(self) -> None:
    time_fmt = "%H:%M:%S" if self.use_24h else "%I:%M:%S %p"
    self.time_label.config(text=strftime(time_fmt))
    self.date_label.config(text=strftime("%A, %b %d, %Y"))

  def update_clock(self) -> None:
    self.refresh_display()
    now = time()
    ms_until_next_sec = max(1, int((1.0 - (now % 1.0)) * 1000))
    self._after_id = self.root.after(ms_until_next_sec, self.update_clock)

  def on_close(self) -> None:
    if self._after_id is not None:
      self.root.after_cancel(self._after_id)
      self._after_id = None
    self.root.destroy()


if __name__ == "__main__":
  app_root = tk.Tk()
  DigitalClock(app_root)
  app_root.mainloop()
