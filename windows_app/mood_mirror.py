import tkinter as tk
from tkinter import ttk
from datetime import datetime

MOODS = [
    ("😞 Çok Kötü", 1),
    ("🙁 Kötü", 2),
    ("😐 Nötr", 3),
    ("🙂 İyi", 4),
    ("😄 Çok İyi", 5),
]
MOOD_SCORES = {label: score for label, score in MOODS}


def analyze_day(morning_mood: str, evening_mood: str, evening_note: str) -> str:
    delta = MOOD_SCORES[evening_mood] - MOOD_SCORES[morning_mood]

    if delta < 0:
        change_summary = (
            f"Bugün modunda düşüş var. Sabah: {morning_mood}, Akşam: {evening_mood}."
        )
    elif delta == 0:
        change_summary = f"Modun gün boyunca sabit kalmış: {morning_mood}."
    else:
        change_summary = (
            f"Günün daha iyiye gitmiş görünüyor. Sabah: {morning_mood}, Akşam: {evening_mood}."
        )

    note = evening_note.strip()
    if note:
        note_summary = f"Akşam notuna göre öne çıkan an: \"{note}\""
    else:
        note_summary = "Akşam notu eklenmediği için kısa yorum yapıldı."

    today = datetime.now().strftime("%d.%m.%Y")
    return f"[{today}] {change_summary}\n{note_summary}"


class MoodMirrorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mood Mirror - Windows")
        self.geometry("560x420")
        self.minsize(520, 380)

        self.morning_var = tk.StringVar(value=MOODS[2][0])
        self.evening_var = tk.StringVar(value=MOODS[2][0])

        self._build_ui()

    def _build_ui(self) -> None:
        container = ttk.Frame(self, padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Sabah Modu", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        morning_combo = ttk.Combobox(
            container,
            textvariable=self.morning_var,
            values=[m[0] for m in MOODS],
            state="readonly",
        )
        morning_combo.pack(fill="x", pady=(6, 14))

        ttk.Label(container, text="Akşam Modu", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        evening_combo = ttk.Combobox(
            container,
            textvariable=self.evening_var,
            values=[m[0] for m in MOODS],
            state="readonly",
        )
        evening_combo.pack(fill="x", pady=(6, 14))

        ttk.Label(container, text="Akşam Notu (opsiyonel)", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.note_text = tk.Text(container, height=4, wrap="word", font=("Segoe UI", 10))
        self.note_text.pack(fill="x", pady=(6, 14))

        ttk.Button(container, text="Farkı Yorumla", command=self.on_analyze).pack(anchor="w")

        ttk.Label(container, text="Yorum", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(16, 6))
        self.result_text = tk.Text(container, height=8, wrap="word", font=("Segoe UI", 10))
        self.result_text.pack(fill="both", expand=True)
        self.result_text.configure(state="disabled")

    def on_analyze(self) -> None:
        text = analyze_day(
            morning_mood=self.morning_var.get(),
            evening_mood=self.evening_var.get(),
            evening_note=self.note_text.get("1.0", "end"),
        )
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", text)
        self.result_text.configure(state="disabled")


if __name__ == "__main__":
    app = MoodMirrorApp()
    app.mainloop()
