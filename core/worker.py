#!/usr/bin/env python3
"""
PyShip-Kit Non-Blocking Background Worker Engine
Prevents Tkinter / CustomTkinter UI freezes by running heavy jobs in a daemon thread
and pushing structured progress/log events through a thread-safe Queue.
"""
import time
import queue
import threading
from typing import Callable


class BackgroundWorker:
    def __init__(self):
        self.event_queue: queue.Queue = queue.Queue()
        self._cancel_event = threading.Event()
        self._thread: threading.Thread | None = None

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self, task_fn: Callable, *args, **kwargs) -> bool:
        if self.is_running:
            return False
        self._cancel_event.clear()

        def _wrapper():
            try:
                result = task_fn(self._cancel_event, self.emit, *args, **kwargs)
                if self._cancel_event.is_set():
                    self.emit("cancelled", {"message": "Task cancelled cleanly."})
                else:
                    self.emit("done", {"result": result})
            except Exception as exc:
                self.emit("error", {"error": str(exc)})

        self._thread = threading.Thread(target=_wrapper, daemon=True)
        self._thread.start()
        return True

    def cancel(self) -> None:
        self._cancel_event.set()

    def emit(self, event_type: str, payload: dict) -> None:
        self.event_queue.put((event_type, payload))

    def drain_events(self) -> list[tuple[str, dict]]:
        events = []
        while True:
            try:
                events.append(self.event_queue.get_nowait())
            except queue.Empty:
                break
        return events


def sample_batch_job(cancel_event: threading.Event, emit: Callable, total_steps: int = 20, step_delay: float = 0.15):
    """
    [REPLACE THIS FUNCTION WITH YOUR OWN BUSINESS LOGIC]
    Examples: AI API calls, PDF conversion, Web scraping, Excel automation, Image processing.
    """
    processed = 0
    for step in range(1, total_steps + 1):
        if cancel_event.is_set():
            return {"processed": processed, "aborted": True}
        time.sleep(step_delay)
        processed = step
        pct = int((step / total_steps) * 100)
        emit("progress", {
            "step": step,
            "total": total_steps,
            "pct": pct,
            "log": f"[Worker] Processed item #{step:02d}/{total_steps} — OK ({pct}%)"
        })
    return {"processed": processed, "aborted": False}
