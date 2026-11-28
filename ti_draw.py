"""Desktop drawing shim for the GoKart prototype."""

import tkinter as tk
from collections import deque

_WIDTH = 320
_HEIGHT = 210
_SCALE = 2
_window = None
_canvas = None
_color = "#000000"
_keys = deque()
_key_codes = {
    "Left": 24, "Right": 26, "Up": 25, "Down": 34,
    "Return": 105, "KP_Enter": 105, "Escape": 45,
    "space": 21, "1": 92, "2": 93, "3": 94, "4": 82,
    "KP_1": 92, "KP_2": 93, "KP_3": 94, "KP_4": 82,
}


def _remember_key(event):
    code = _key_codes.get(event.keysym)
    if code is not None:
        _keys.append(code)


def _open_window():
    global _window, _canvas
    if _window is not None:
        return
    _window = tk.Tk()
    _window.title("GoKart | 1-4 mode, arrows steer, Space pauses, Esc clears")
    _window.resizable(False, False)
    _canvas = tk.Canvas(
        _window, width=_WIDTH * _SCALE, height=_HEIGHT * _SCALE,
        background="white", highlightthickness=0,
    )
    _canvas.pack()
    _canvas.focus_set()
    _window.bind("<KeyPress>", _remember_key)
    _window.update()


def _poll_key():
    _open_window()
    try:
        _window.update()
        if not _window.winfo_exists():
            raise SystemExit(0)
    except tk.TclError:
        raise SystemExit(0) from None
    return _keys.popleft() if _keys else 0


def set_window():
    """Open the game at the default TI pixel coordinates."""
    _open_window()


def set_color(red, green, blue):
    global _color
    _color = "#%02x%02x%02x" % (red, green, blue)


def fill_rect(x, y, width, height):
    _open_window()
    left, top = x * _SCALE, y * _SCALE
    right, bottom = (x + width) * _SCALE, (y + height) * _SCALE
    # The opaque rectangle replaces objects it covers completely.
    for item in _canvas.find_enclosed(left, top, right, bottom):
        _canvas.delete(item)
    _canvas.create_rectangle(left, top, right, bottom, outline="", fill=_color)


def draw_text(x, y, text):
    _open_window()
    for index, character in enumerate(text):
        # Use TI's character spacing so GoKart's centering math still works.
        _canvas.create_text(
            (x + index * 10 + 5) * _SCALE, y * _SCALE,
            text=character, anchor="n", font=("TkFixedFont", -24), fill=_color,
            width=0,
        )
