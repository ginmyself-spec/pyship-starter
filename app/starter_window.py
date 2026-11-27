#!/usr/bin/env python3
"""
PyShip-Starter (Free Open-Core Edition)
Demonstrates non-blocking background worker + CustomTkinter dark-mode shell.
Upgrade to PyShip-Kit Pro for JSON Auto-i18n (EN/ZH/JA), Ed25519-Signed Offline Keys + Gumroad Licensing,
Feature Gating, Persistent AppData Config, and 1-Click PyInstaller Packager.
"""
import sys
from pathlib import Path
import customtkinter as ctk

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core.worker import BackgroundWorker, sample_batch_job


class PyShipStarter(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")
        self.title("PyShip-Starter (Free Open-Core Shell)")
        self.geometry("760x480")
        self.worker = BackgroundWorker()

        ctk.CTkLabel(
            self, text="🚀 PyShip-Starter: Non-Blocking Python GUI Shell",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(anchor="w", padx=24, pady=(20, 6))

        btn_row = ctk.CTkFrame(self, fg_color="transparent")
        btn_row.pack(fill="x", padx=24, pady=8)

        self.btn_run = ctk.CTkButton(
            btn_row, text="▶ Run Background Job", fg_color="#10B981", command=self._start
        )
        self.btn_run.pack(side="left", padx=(0, 10))
        self.btn_stop = ctk.CTkButton(
            btn_row, text="⏹ Cancel", fg_color="#EF4444", state="disabled", command=self.worker.cancel
        )
        self.btn_stop.pack(side="left")

        self.bar = ctk.CTkProgressBar(self, height=14)
        self.bar.set(0)
        self.bar.pack(fill="x", padx=24, pady=10)

        self.log = ctk.CTkTextbox(self, font=ctk.CTkFont(family="Consolas", size=12))
        self.log.pack(fill="both", expand=True, padx=24, pady=(0, 20))
        self._poll()

    def _start(self):
        self.log.delete("1.0", "end")
        self.bar.set(0)
        if self.worker.start(sample_batch_job, total_steps=15, step_delay=0.12):
            self.btn_run.configure(state="disabled")
            self.btn_stop.configure(state="normal")

    def _poll(self):
        for ev, payload in self.worker.drain_events():
            if ev == "progress":
                self.bar.set(payload["pct"] / 100.0)
                self.log.insert("end", payload["log"] + "\n")
                self.log.see("end")
            elif ev in ("done", "cancelled", "error"):
                self.btn_run.configure(state="normal")
                self.btn_stop.configure(state="disabled")
                self.log.insert("end", f"[{ev.upper()}] {payload}\n")
        self.after(60, self._poll)


if __name__ == "__main__":
    PyShipStarter().mainloop()
