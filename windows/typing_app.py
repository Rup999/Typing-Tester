import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import font as tkfont
import time
import json
import os
import sys
import csv
import re
import zlib
import random
import difflib
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime

# Works both as a normal .py script and when packaged as a Windows .exe
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
    RESOURCE_DIR = getattr(sys, "_MEIPASS", BASE_DIR)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    RESOURCE_DIR = BASE_DIR

PASSAGES_FILE = (
    os.path.join(BASE_DIR, "passages.json")
    if os.path.exists(os.path.join(BASE_DIR, "passages.json"))
    else os.path.join(RESOURCE_DIR, "passages.json")
)
ICON_FILE = (
    os.path.join(BASE_DIR, "typing_tester.ico")
    if os.path.exists(os.path.join(BASE_DIR, "typing_tester.ico"))
    else os.path.join(RESOURCE_DIR, "typing_tester.ico")
)
CUSTOM_PASSAGES_FILE = os.path.join(BASE_DIR, "custom_passages.json")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")
SETTINGS_FILE = os.path.join(BASE_DIR, "settings.json")

CATEGORIES = ("Easy", "Moderate", "Hard", "Custom")
THEME_MODES = ("System", "Dark", "OLED Black", "Light")

# Google Material 3 Expressive Color Tokens (Indigo + Vibrant Berry/Teal accents)
THEMES = {
    "dark": {
        "bg": "#10121A",
        "surface_low": "#181B25",
        "surface": "#1F2330",
        "surface_high": "#2A2F40",
        "surface_hover": "#353B50",
        "outline": "#525A75",
        "on_surface": "#F2F4FF",
        "on_surface_muted": "#C8CEE6",
        "primary": "#B8C4FF",
        "primary_hover": "#CED7FF",
        "on_primary": "#0C1D63",
        "primary_container": "#2B3D8F",
        "primary_container_hover": "#384DB0",
        "on_primary_container": "#DEE1FF",
        "secondary_container": "#363E59",
        "secondary_container_hover": "#444E6E",
        "on_secondary_container": "#DDE2FA",
        "tertiary": "#F5B8D0",
        "tertiary_container": "#6B2E4E",
        "tertiary_container_hover": "#823960",
        "on_tertiary_container": "#FFD8E7",
        "error_container": "#690005",
        "on_error_container": "#FFDAD6",
        "error_text": "#FFB4AB",
        "correct_fg": "#8CE0A5",
        "correct_bg": "#133524",
        "wrong_fg": "#FF9B93",
        "wrong_bg": "#4D1B1F",
        "warn_fg": "#FFE07D",
        "warn_bg": "#423310",
        "row_alt": "#242836",
        "chart_grid": "#2F3548",
    },
    "oled": {
        "bg": "#000000",
        "surface_low": "#050508",
        "surface": "#0B0C12",
        "surface_high": "#161822",
        "surface_hover": "#222636",
        "outline": "#383E54",
        "on_surface": "#FFFFFF",
        "on_surface_muted": "#C4CAE0",
        "primary": "#C0CCFF",
        "primary_hover": "#D6DEFF",
        "on_primary": "#05144D",
        "primary_container": "#1F307A",
        "primary_container_hover": "#2C419E",
        "on_primary_container": "#E4E8FF",
        "secondary_container": "#1C2133",
        "secondary_container_hover": "#283047",
        "on_secondary_container": "#E3E7FA",
        "tertiary": "#FFB3D1",
        "tertiary_container": "#5C1E3F",
        "tertiary_container_hover": "#752952",
        "on_tertiary_container": "#FFE0EC",
        "error_container": "#5C0004",
        "on_error_container": "#FFDAD6",
        "error_text": "#FF9E94",
        "correct_fg": "#7DF2A4",
        "correct_bg": "#072414",
        "wrong_fg": "#FF8A80",
        "wrong_bg": "#380B0F",
        "warn_fg": "#FFE07D",
        "warn_bg": "#2E2204",
        "row_alt": "#0E1018",
        "chart_grid": "#1F2433",
    },
    "light": {
        "bg": "#F7F8FF",
        "surface_low": "#FFFFFF",
        "surface": "#EFF1FA",
        "surface_high": "#E3E6F4",
        "surface_hover": "#D6DCF0",
        "outline": "#B4B9D4",
        "on_surface": "#11131D",
        "on_surface_muted": "#3B4058",
        "primary": "#3F51B5",
        "primary_hover": "#303F9F",
        "on_primary": "#FFFFFF",
        "primary_container": "#DEE1FF",
        "primary_container_hover": "#CBD2FF",
        "on_primary_container": "#00105C",
        "secondary_container": "#E1E5F7",
        "secondary_container_hover": "#D1D8F2",
        "on_secondary_container": "#151B32",
        "tertiary": "#8E3B63",
        "tertiary_container": "#FFD8E7",
        "tertiary_container_hover": "#FBC5DA",
        "on_tertiary_container": "#3A0722",
        "error_container": "#FFDAD6",
        "on_error_container": "#410002",
        "error_text": "#BA1A1A",
        "correct_fg": "#0F6B31",
        "correct_bg": "#E3F6EA",
        "wrong_fg": "#BA1A1A",
        "wrong_bg": "#FCE8E6",
        "warn_fg": "#8A5300",
        "warn_bg": "#FEF3C7",
        "row_alt": "#F3F5FD",
        "chart_grid": "#D9DDF0",
    },
}

FALLBACK_PASSAGES = {
    "Easy": [
        "The Staff Selection Commission conducts competitive examinations for recruitment to various posts in ministries and departments of the Government of India."
    ],
    "Moderate": [
        "Candidates appearing for the SSC CHSL Tier-2 skill test must achieve a typing speed of 35 words per minute in English, which equals 10,500 key depressions per hour."
    ],
    "Hard": [
        "Ref. No. SSC/2026/CR-482: Please verify Section 14(b) & Schedule-III [Clause #7] before submitting Form-A @ 18.5% GST; queries may be sent to helpdesk@ssc-exam.gov.in."
    ],
}


def enable_high_dpi():
    """Enables crisp native Windows Per-Monitor High-DPI rendering (no blur on 4K/75-inch screens)."""
    if sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except Exception:
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                import ctypes
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


_CURRENT_DPI = 96


def configure_tk_dpi(window):
    """Syncs Tk scaling to exact native Windows DPI across 720p, 1080p, 1440p, 4K, and 8K."""
    global _CURRENT_DPI
    if sys.platform != "win32":
        return 1.0
    try:
        import ctypes
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id()) or window.winfo_id()
        dpi = 96
        try:
            dpi = ctypes.windll.user32.GetDpiForWindow(hwnd)
        except Exception:
            hdc = ctypes.windll.user32.GetDC(0)
            dpi = ctypes.windll.gdi32.GetDeviceCaps(hdc, 88)  # LOGPIXELSX
            ctypes.windll.user32.ReleaseDC(0, hdc)

        # Respect exact native ClearType DPI on 720p/1080p/1440p; boost floor on 4K/5K/8K displays
        sw = window.winfo_screenwidth()
        if sw >= 7000:
            dpi = max(dpi, 384)  # Native 8K 400% crisp vector density
        elif sw >= 5000:
            dpi = max(dpi, 288)  # 5K/6K 300% crisp vector density
        elif sw >= 3600:
            dpi = max(dpi, 192)  # 4K 200% crisp vector density

        if dpi and dpi > 0:
            _CURRENT_DPI = dpi
            window.tk.call("tk", "scaling", dpi / 72.0)
            return dpi / 96.0
    except Exception:
        pass
    return 1.0


def detect_system_theme():
    """Detects Windows 10/11 system dark/light preference using built-in winreg."""
    if sys.platform == "win32":
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize",
            )
            value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
            winreg.CloseKey(key)
            return "light" if value == 1 else "dark"
        except OSError:
            pass
    return "dark"


def apply_windows_titlebar_theme(window, is_dark):
    """Applies dark/light mode to the native Windows 10/11 title bar."""
    if sys.platform != "win32":
        return
    try:
        import ctypes
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())
        val = ctypes.c_int(1 if is_dark else 0)
        for attr in (20, 19):
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, attr, ctypes.byref(val), ctypes.sizeof(val)
            )
    except Exception:
        pass


def apply_window_icon(window):
    if os.path.exists(ICON_FILE):
        try:
            window.iconbitmap(ICON_FILE)
        except tk.TclError:
            pass


def load_settings():
    defaults = {"theme_mode": "System", "font_size": 12, "exam_mode": False}
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if data.get("theme_mode") in THEME_MODES:
                defaults["theme_mode"] = data["theme_mode"]
            if isinstance(data.get("font_size"), int) and 8 <= data["font_size"] <= 72:
                defaults["font_size"] = data["font_size"]
            if isinstance(data.get("exam_mode"), bool):
                defaults["exam_mode"] = data["exam_mode"]
        except (json.JSONDecodeError, OSError):
            pass
    return defaults


def save_settings(settings):
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)
    except OSError:
        pass


def load_passages():
    data = {cat: [] for cat in CATEGORIES}
    loaded_main = False

    if os.path.exists(PASSAGES_FILE):
        try:
            with open(PASSAGES_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if all(k in raw and isinstance(raw[k], list) and len(raw[k]) > 0 for k in ("Easy", "Moderate", "Hard")):
                for k in ("Easy", "Moderate", "Hard"):
                    data[k] = list(raw[k])
                loaded_main = True
        except (json.JSONDecodeError, OSError):
            pass

    if not loaded_main:
        for k in ("Easy", "Moderate", "Hard"):
            data[k] = list(FALLBACK_PASSAGES[k])

    if os.path.exists(CUSTOM_PASSAGES_FILE):
        try:
            with open(CUSTOM_PASSAGES_FILE, "r", encoding="utf-8") as f:
                custom_raw = json.load(f)
            for cat in CATEGORIES:
                if cat in custom_raw and isinstance(custom_raw[cat], list):
                    data[cat].extend(custom_raw[cat])
        except (json.JSONDecodeError, OSError):
            pass

    return data, loaded_main


def save_custom_passage(category, text):
    stored = {cat: [] for cat in CATEGORIES}
    if os.path.exists(CUSTOM_PASSAGES_FILE):
        try:
            with open(CUSTOM_PASSAGES_FILE, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            for cat in CATEGORIES:
                if cat in loaded and isinstance(loaded[cat], list):
                    stored[cat] = loaded[cat]
        except (json.JSONDecodeError, OSError):
            pass

    stored[category].append(text)
    with open(CUSTOM_PASSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(stored, f, indent=2, ensure_ascii=False)


def extract_text_from_pdf(filepath):
    """Extracts text from PDF using pypdf/PyPDF2/pdfplumber if installed, with a built-in fallback."""
    try:
        from pypdf import PdfReader
        reader = PdfReader(filepath)
        pages = [page.extract_text() or "" for page in reader.pages]
        text = " ".join(pages)
        if text.strip():
            return text
    except ImportError:
        pass

    try:
        import PyPDF2
        reader = PyPDF2.PdfReader(filepath)
        pages = [page.extract_text() or "" for page in reader.pages]
        text = " ".join(pages)
        if text.strip():
            return text
    except ImportError:
        pass

    try:
        import pdfplumber
        with pdfplumber.open(filepath) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        text = " ".join(pages)
        if text.strip():
            return text
    except ImportError:
        pass

    with open(filepath, "rb") as f:
        raw = f.read()

    chunks = []
    for match in re.finditer(rb"stream[\r\n]+(.*?)[\r\n]+endstream", raw, re.DOTALL):
        stream_data = match.group(1)
        try:
            decoded = zlib.decompress(stream_data)
        except zlib.error:
            decoded = stream_data
        for lit in re.findall(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)", decoded):
            try:
                piece = lit.decode("latin-1")
                piece = piece.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
                if any(ch.isalnum() for ch in piece):
                    chunks.append(piece)
            except Exception:
                pass

    extracted = " ".join(chunks).strip()
    if not extracted:
        raise ValueError(
            "Could not extract text from this PDF.\n"
            "Install 'pypdf' (pip install pypdf) for full PDF support, or make sure the PDF is not a scanned image."
        )
    return extracted


def extract_text_from_file(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".txt":
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            raw_text = f.read()
    elif ext == ".docx":
        with zipfile.ZipFile(filepath, "r") as zf:
            xml_bytes = zf.read("word/document.xml")
        tree = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paragraphs = []
        for p in tree.findall(".//w:p", ns):
            texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
            para = "".join(texts).strip()
            if para:
                paragraphs.append(para)
        raw_text = " ".join(paragraphs)
    elif ext == ".pdf":
        raw_text = extract_text_from_pdf(filepath)
    else:
        raise ValueError("Unsupported file format. Please select a .txt, .docx, or .pdf file.")

    return " ".join(raw_text.split())


def analyze_word_mistakes(expected_text, typed_text):
    expected_words = expected_text.split()
    typed_words = typed_text.split()
    compare_limit = min(len(expected_words), max(len(typed_words), 1) + 2)
    target_slice = expected_words[:compare_limit]

    matcher = difflib.SequenceMatcher(None, target_slice, typed_words)
    items = []
    counts = {"correct": 0, "wrong": 0, "skipped": 0, "extra": 0}

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for w in target_slice[i1:i2]:
                items.append(("correct", w))
                counts["correct"] += 1
        elif tag == "replace":
            exp_seg = target_slice[i1:i2]
            typ_seg = typed_words[j1:j2]
            pair_len = max(len(exp_seg), len(typ_seg))
            for k in range(pair_len):
                e_w = exp_seg[k] if k < len(exp_seg) else None
                t_w = typ_seg[k] if k < len(typ_seg) else None
                if e_w and t_w:
                    items.append(("wrong", f"{t_w} -> {e_w}"))
                    counts["wrong"] += 1
                elif e_w:
                    items.append(("skipped", f"[missed: {e_w}]"))
                    counts["skipped"] += 1
                elif t_w:
                    items.append(("extra", f"[extra: {t_w}]"))
                    counts["extra"] += 1
        elif tag == "delete":
            if j1 < len(typed_words):
                for w in target_slice[i1:i2]:
                    items.append(("skipped", f"[missed: {w}]"))
                    counts["skipped"] += 1
        elif tag == "insert":
            for w in typed_words[j1:j2]:
                items.append(("extra", f"[extra: {w}]"))
                counts["extra"] += 1

    return items, counts


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_history_entry(entry):
    history = load_history()
    history.insert(0, entry)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def format_duration(seconds):
    hours, rem = divmod(max(0, int(seconds)), 3600)
    mins, secs = divmod(rem, 60)
    return f"{hours:02d}:{mins:02d}:{secs:02d}"


PASSAGES, LOADED_FROM_FILE = load_passages()
SETTINGS = load_settings()

# App state
selected_difficulty = "Easy"
selected_entry = ("Easy", 1, PASSAGES["Easy"][0])
filtered_entries = []
total_duration_seconds = 600
remaining_seconds = 600
start_time = None
timer_id = None
test_finished = False
last_review_data = None
active_screen_name = "home"

# Theme & font registries
themed_buttons = []
surface_cards = []
surface_frames = []
bg_frames = []
primary_labels = []
muted_labels = []
accent_labels = []
scalable_widgets = []


def resolved_theme_key():
    mode = SETTINGS["theme_mode"]
    if mode == "System":
        return detect_system_theme()
    if mode == "OLED Black":
        return "oled"
    return mode.lower()


def T():
    return THEMES[resolved_theme_key()]


FONT_UI_BODY = "Segoe UI"
FONT_UI_HEADING = "Segoe UI"
FONT_MONO = "Consolas"


def resolve_crisp_fonts(window):
    """Picks the sharpest ClearType-hinted fonts installed on Windows for 720p/1080p/4K/8K."""
    global FONT_UI_BODY, FONT_UI_HEADING, FONT_MONO
    try:
        available = set(tkfont.families(window))
    except Exception:
        available = set()

    for candidate in ("Segoe UI Variable Text", "Segoe UI", "Calibri", "Arial"):
        if candidate in available:
            FONT_UI_BODY = candidate
            break
    for candidate in ("Segoe UI Variable Display", "Segoe UI Semibold", "Segoe UI", "Arial"):
        if candidate in available:
            FONT_UI_HEADING = candidate
            break
    for candidate in ("Consolas", "Cascadia Mono", "Courier New"):
        if candidate in available:
            FONT_MONO = candidate
            break


def ui_font(offset=0, weight="normal", family=None):
    base = SETTINGS["font_size"]
    # Keep secondary labels legible and crisp on 720p/1080p unless user explicitly sets < 10 pt
    floor_pt = min(base, 10)
    size = max(floor_pt, base + offset)
    if family is None or family == "Segoe UI":
        resolved_family = FONT_UI_HEADING if (weight == "bold" and offset >= 2) else FONT_UI_BODY
    elif family == "Consolas":
        resolved_family = FONT_MONO
    else:
        resolved_family = family
    return (resolved_family, size, weight) if weight != "normal" else (resolved_family, size)


def register_font(widget, offset=0, weight="normal", family="Segoe UI"):
    scalable_widgets.append((widget, family, offset, weight))
    widget.configure(font=ui_font(offset, weight, family))
    return widget


def apply_all_fonts():
    # Sync all built-in Tk named fonts so dialogs, menus, and dropdowns render crystal clear
    body_f = ui_font(0)
    small_f = ui_font(-1)
    mono_f = ui_font(1, family="Consolas")
    for fname, fspec in (
        ("TkDefaultFont", body_f),
        ("TkTextFont", body_f),
        ("TkMenuFont", small_f),
        ("TkHeadingFont", ui_font(0, "bold")),
        ("TkCaptionFont", small_f),
        ("TkSmallCaptionFont", small_f),
        ("TkFixedFont", mono_f),
    ):
        try:
            nf = tkfont.nametofont(fname)
            nf.configure(family=fspec[0], size=fspec[1], weight=fspec[2] if len(fspec) > 2 else "normal")
        except tk.TclError:
            pass

    for widget, family, offset, weight in scalable_widgets:
        try:
            widget.configure(font=ui_font(offset, weight, family))
        except tk.TclError:
            pass

    row_h = max(int(28 * min(dpi_scale, 2.2)), int(SETTINGS["font_size"] * 2.35 * min(dpi_scale, 1.6)))
    style.configure("M3.Treeview", font=ui_font(-1), rowheight=row_h)
    style.configure("M3.Treeview.Heading", font=ui_font(-1, "bold"))
    style.configure("M3.TCombobox", font=ui_font(-1))
    try:
        root.option_add("*TCombobox*Listbox.font", ui_font(-1))
    except tk.TclError:
        pass
    try:
        draw_wpm_chart()
    except Exception:
        pass


def make_m3_button(parent, text, command, variant="tonal", padx=16, pady=8, font_offset=-1):
    weight = "bold" if variant in ("primary", "primary_tonal", "tertiary") else "normal"
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        relief="flat",
        bd=0,
        padx=padx,
        pady=pady,
        cursor="hand2",
    )
    register_font(btn, offset=font_offset, weight=weight)

    def get_colors():
        c = T()
        if variant == "primary":
            return c["primary"], c["primary_hover"], c["on_primary"]
        if variant == "primary_tonal":
            return c["primary_container"], c["primary_container_hover"], c["on_primary_container"]
        if variant == "tertiary":
            return c["tertiary_container"], c["tertiary_container_hover"], c["on_tertiary_container"]
        if variant == "outlined":
            return c["surface_low"], c["surface_high"], c["on_surface"]
        return c["secondary_container"], c["secondary_container_hover"], c["on_secondary_container"]

    def on_enter(e):
        _, hov, _ = get_colors()
        btn.config(bg=hov)

    def on_leave(e):
        bg, _, _ = get_colors()
        btn.config(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    themed_buttons.append((btn, variant, get_colors))
    return btn


def stop_active_timer():
    global timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None


def show_screen(name):
    global active_screen_name
    if active_screen_name == "test" and name != "test":
        stop_active_timer()
    active_screen_name = name

    for scr_name, frame in screens.items():
        if scr_name == name:
            frame.pack(fill="both", expand=True)
        else:
            frame.pack_forget()

    if name == "home":
        refresh_home_counts()
    elif name == "passages":
        populate_passage_list()
    elif name == "timer":
        refresh_timer_screen()
    elif name == "test":
        prepare_typing_test()
    elif name == "history":
        refresh_history_view()


def get_entries_for_difficulty(diff):
    entries = []
    if diff == "All":
        for cat in CATEGORIES:
            for idx, text in enumerate(PASSAGES[cat], start=1):
                entries.append((cat, idx, text))
    else:
        for idx, text in enumerate(PASSAGES[diff], start=1):
            entries.append((diff, idx, text))
    return entries


# --- Navigation Actions ---
def open_difficulty(diff):
    global selected_difficulty
    selected_difficulty = diff
    entries = get_entries_for_difficulty(diff)
    if not entries:
        messagebox.showinfo(
            "No Custom Passages Yet",
            "You haven't added any Custom passages yet.\nClick 'Add / Import Passage' on the Home screen to type one or import a file!",
        )
        return
    passage_search_var.set("")
    show_screen("passages")


def populate_passage_list(*args):
    global filtered_entries
    query = passage_search_var.get().strip().lower()
    all_entries = get_entries_for_difficulty(selected_difficulty)

    if query:
        filtered_entries = [
            e for e in all_entries
            if query in e[2].lower() or query in f"{e[0]} #{e[1]}".lower()
        ]
    else:
        filtered_entries = all_entries

    passage_screen_title.config(text=f"Select a Passage — {selected_difficulty}")
    passage_screen_sub.config(text=f"{len(filtered_entries)} passages available. Click any passage to continue to timer setup.")

    passage_listbox.delete(0, tk.END)
    for cat, num, text in filtered_entries:
        words = len(text.split())
        paras = len([p for p in text.split("\n") if p.strip()])
        flat = " ".join(text.split())
        preview = flat[:90] + ("..." if len(flat) > 90 else "")
        passage_listbox.insert(tk.END, f"  [{cat} #{num}]  ({words} words, {paras} paras)  —  {preview}")


def proceed_from_passage(event=None):
    global selected_entry
    sel = passage_listbox.curselection()
    if not sel:
        messagebox.showwarning("Select a Passage", "Please click a passage from the list first.")
        return
    selected_entry = filtered_entries[sel[0]]
    show_screen("timer")


def pick_random_passage():
    global selected_entry
    if not filtered_entries:
        return
    selected_entry = random.choice(filtered_entries)
    show_screen("timer")


def refresh_timer_screen():
    cat, num, text = selected_entry
    words = len(text.split())
    paras = len([p for p in text.split("\n") if p.strip()])
    timer_passage_badge.config(text=f"Selected: {cat} Passage #{num}  •  {paras} paragraphs  •  {words} words  •  {len(text)} chars")
    flat = " ".join(text.split())
    preview = flat[:260] + ("..." if len(flat) > 260 else "")
    timer_passage_preview.config(text=preview)
    update_selected_timer_display()


def select_timer_preset(hrs, mins):
    global total_duration_seconds
    hours_var.set(str(hrs))
    minutes_var.set(str(mins))
    total_duration_seconds = (hrs * 3600) + (mins * 60)
    update_selected_timer_display()


def apply_custom_timer_inputs():
    global total_duration_seconds
    try:
        hrs = int(hours_var.get())
        mins = int(minutes_var.get())
    except ValueError:
        messagebox.showwarning("Invalid Timer", "Please enter valid whole numbers for Hours and Minutes.")
        return False

    if hrs < 0 or mins < 0 or (hrs == 0 and mins == 0):
        messagebox.showwarning("Invalid Timer", "Please set a duration of at least 1 minute.")
        return False
    if hrs > 23 or mins > 59:
        messagebox.showwarning("Invalid Timer", "Hours must be 0-23 and Minutes must be 0-59.")
        return False

    total_duration_seconds = (hrs * 3600) + (mins * 60)
    update_selected_timer_display()
    return True


def update_selected_timer_display():
    chosen_timer_label.config(text=f"Selected Duration: {format_duration(total_duration_seconds)}")


def launch_typing_test():
    if not apply_custom_timer_inputs():
        return
    show_screen("test")


# --- Typing Test Logic ---
def prepare_typing_test(event=None):
    global start_time, remaining_seconds, test_finished
    stop_active_timer()

    start_time = None
    test_finished = False
    remaining_seconds = total_duration_seconds
    update_test_timer_label()

    cat, num, text = selected_entry
    test_passage_title.config(text=f"{cat} Passage #{num}")
    test_mode_badge.config(text="Exam Mode: Backspace Locked" if exam_mode_var.get() else "Practice Mode")

    passage_box.config(state="normal")
    passage_box.delete("1.0", tk.END)
    passage_box.insert("1.0", text)
    passage_box.yview_moveto(0.0)
    passage_box.config(state="disabled")

    input_box.config(state="normal")
    input_box.delete("1.0", tk.END)
    live_metrics_label.config(text="Progress: 0%   •   Press any alphabet key (A-Z) to start timer")
    result_label.config(text="Timer starts automatically on your first alphabet keystroke.")
    input_box.focus()
    return "break"


def update_test_timer_label():
    test_timer_label.config(text=f"  {format_duration(remaining_seconds)}  ")


def tick_timer():
    global remaining_seconds, timer_id
    if remaining_seconds > 0 and not test_finished:
        remaining_seconds -= 1
        update_test_timer_label()
        if remaining_seconds == 0:
            finish_test()
        else:
            timer_id = root.after(1000, tick_timer)


def on_restricted_key(event):
    if exam_mode_var.get() and not test_finished:
        return "break"


def on_test_key_press(event):
    """Starts the countdown timer strictly when an alphabet key (A-Z / a-z) is pressed."""
    global start_time, timer_id
    if test_finished:
        return "break"
    if start_time is None and event.char and event.char.isalpha():
        start_time = time.time()
        timer_id = root.after(1000, tick_timer)


def on_key_release(event):
    if test_finished:
        return

    typed = input_box.get("1.0", "end-1c")
    passage = selected_entry[2]

    passage_box.tag_remove("correct", "1.0", tk.END)
    passage_box.tag_remove("wrong", "1.0", tk.END)

    correct_chars = 0
    last_pos = "1.0"
    for i, char in enumerate(typed):
        if i >= len(passage):
            break
        start_pos = f"1.0 + {i} chars"
        end_pos = f"1.0 + {i + 1} chars"
        if char == passage[i]:
            passage_box.tag_add("correct", start_pos, end_pos)
            correct_chars += 1
        else:
            passage_box.tag_add("wrong", start_pos, end_pos)
        last_pos = end_pos

    passage_box.see(last_pos)

    if len(typed) > 0 and start_time is not None:
        elapsed_min = max((time.time() - start_time) / 60.0, 1 / 60.0)
        live_wpm = (len(typed) / 5.0) / elapsed_min
        live_acc = (correct_chars / len(typed)) * 100.0
        progress = min(100, int((len(typed) / max(len(passage), 1)) * 100))
        live_metrics_label.config(text=f"Progress: {progress}%   •   Live: {live_wpm:.1f} WPM   •   Accuracy: {live_acc:.1f}%")
    elif start_time is None:
        live_metrics_label.config(text="Progress: 0%   •   Press any alphabet key (A-Z) to start timer")


def finish_test(event=None):
    global test_finished, last_review_data
    if active_screen_name != "test" or test_finished:
        return "break"

    typed = input_box.get("1.0", "end-1c")
    if not typed.strip() or start_time is None:
        result_label.config(text="Press an alphabet key and start typing the passage first!")
        return "break"

    test_finished = True
    stop_active_timer()
    input_box.config(state="disabled")

    elapsed_seconds = max(time.time() - start_time, 1.0)
    elapsed_minutes = elapsed_seconds / 60.0
    gross_wpm = (len(typed) / 5.0) / elapsed_minutes

    cat, num, passage = selected_entry
    correct_chars = sum(1 for a, b in zip(typed, passage) if a == b)
    wrong_chars = len(typed) - correct_chars
    accuracy = (correct_chars / len(typed)) * 100.0
    error_pct = (wrong_chars / len(typed)) * 100.0
    net_wpm = max(0.0, (correct_chars / 5.0) / elapsed_minutes)

    result_label.config(
        text=(
            f"Gross: {gross_wpm:.1f} WPM   •   Net: {net_wpm:.1f} WPM   •   "
            f"Accuracy: {accuracy:.1f}%   •   Error: {error_pct:.1f}%   •   Keystrokes: {len(typed)}"
        )
    )

    last_review_data = {
        "difficulty": cat,
        "passage": f"#{num}",
        "expected": passage,
        "typed": typed,
        "gross_wpm": gross_wpm,
        "net_wpm": net_wpm,
        "accuracy": accuracy,
        "error_pct": error_pct,
    }

    save_history_entry({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "difficulty": cat,
        "passage": f"#{num}",
        "duration": format_duration(total_duration_seconds),
        "wpm": round(gross_wpm, 1),
        "net_wpm": round(net_wpm, 1),
        "accuracy": round(accuracy, 1),
        "error_pct": round(error_pct, 1),
        "keystrokes": len(typed),
    })
    show_mistake_review()
    return "break"


def show_mistake_review(event=None):
    if not last_review_data:
        messagebox.showinfo("No Test Yet", "Finish a typing test first to view your word-by-word mistake review.")
        return

    c = T()
    d = last_review_data
    items, counts = analyze_word_mistakes(d["expected"], d["typed"])

    win = tk.Toplevel(root)
    win.title("Typing Tester — Word-by-Word Mistake Review")
    win.geometry("780x540")
    win.configure(bg=c["bg"], padx=20, pady=18)
    win.transient(root)
    apply_window_icon(win)
    apply_windows_titlebar_theme(win, resolved_theme_key() in ("dark", "oled"))

    tk.Label(
        win,
        text=f"Test Review — {d['difficulty']} Passage {d['passage']}",
        font=ui_font(3, "bold"),
        bg=c["bg"],
        fg=c["on_surface"],
    ).pack(anchor="w")

    summary_card = tk.Frame(win, bg=c["surface_low"], highlightthickness=1, highlightbackground=c["outline"], padx=14, pady=12)
    summary_card.pack(fill="x", pady=(10, 12))

    tk.Label(
        summary_card,
        text=(
            f"Gross: {d['gross_wpm']:.1f} WPM   •   Net: {d['net_wpm']:.1f} WPM   •   "
            f"Accuracy: {d['accuracy']:.1f}%   •   Error: {d['error_pct']:.1f}%"
        ),
        font=ui_font(0, "bold"),
        bg=c["surface_low"],
        fg=c["primary"],
    ).pack(anchor="w")

    tk.Label(
        summary_card,
        text=(
            f"Words Correct: {counts['correct']}   •   Misspelled: {counts['wrong']}   •   "
            f"Skipped: {counts['skipped']}   •   Extra: {counts['extra']}"
        ),
        font=ui_font(-1),
        bg=c["surface_low"],
        fg=c["on_surface_muted"],
    ).pack(anchor="w", pady=(4, 0))

    review_frame = tk.Frame(win, bg=c["surface_low"], highlightthickness=1, highlightbackground=c["outline"], padx=10, pady=10)
    review_frame.pack(fill="both", expand=True, pady=(0, 12))

    review_text = tk.Text(
        review_frame,
        font=ui_font(0, family="Consolas"),
        wrap="word",
        bg=c["surface"],
        fg=c["on_surface"],
        relief="flat",
        padx=12,
        pady=10,
        spacing2=6,
    )
    r_scroll = ttk.Scrollbar(review_frame, orient="vertical", command=review_text.yview, style="M3.Vertical.TScrollbar")
    review_text.configure(yscrollcommand=r_scroll.set)
    review_text.pack(side="left", fill="both", expand=True)
    r_scroll.pack(side="right", fill="y", padx=(4, 0))

    review_text.tag_config("correct", foreground=c["correct_fg"])
    review_text.tag_config("wrong", foreground=c["wrong_fg"], background=c["wrong_bg"])
    review_text.tag_config("skipped", foreground=c["warn_fg"], background=c["warn_bg"])
    review_text.tag_config("extra", foreground=c["on_tertiary_container"], background=c["tertiary_container"])

    for status, word in items:
        review_text.insert(tk.END, word, status)
        review_text.insert(tk.END, " ")
    review_text.config(state="disabled")

    tk.Button(
        win,
        text="Close Review",
        font=ui_font(-1, "bold"),
        bg=c["primary"],
        fg=c["on_primary"],
        activebackground=c["primary_hover"],
        activeforeground=c["on_primary"],
        relief="flat",
        bd=0,
        padx=18,
        pady=7,
        cursor="hand2",
        command=win.destroy,
    ).pack(anchor="e")


# --- Unified Insert Custom Passage Dialog (Type/Paste OR Import .txt / .docx / .pdf) ---
def open_insert_passage_dialog():
    c = T()
    win = tk.Toplevel(root)
    win.title("Typing Tester — Add Custom Passage")
    win.geometry("720x540")
    win.minsize(600, 460)
    win.configure(bg=c["bg"], padx=20, pady=18)
    win.transient(root)
    win.grab_set()
    apply_window_icon(win)
    apply_windows_titlebar_theme(win, resolved_theme_key() in ("dark", "oled"))

    tk.Label(
        win,
        text="Add Custom Passage",
        font=ui_font(4, "bold"),
        bg=c["bg"],
        fg=c["on_surface"],
    ).pack(anchor="w")

    tk.Label(
        win,
        text="Type or paste your own passage below, or load text from a .txt, .docx, or .pdf file.",
        font=ui_font(-2),
        bg=c["bg"],
        fg=c["on_surface_muted"],
    ).pack(anchor="w", pady=(2, 12))

    # Top Import Action Bar
    import_bar = tk.Frame(win, bg=c["surface_low"], highlightthickness=1, highlightbackground=c["outline"], padx=14, pady=10)
    import_bar.pack(fill="x", pady=(0, 12))

    tk.Label(
        import_bar,
        text="Load from File:",
        font=ui_font(-1, "bold"),
        bg=c["surface_low"],
        fg=c["on_surface"],
    ).pack(side="left", padx=(0, 10))

    def load_file_into_editor(file_filter_label, pattern):
        filepath = filedialog.askopenfilename(
            parent=win,
            title=f"Select {file_filter_label}",
            filetypes=[(file_filter_label, pattern), ("All Supported", "*.txt *.docx *.pdf")],
        )
        if not filepath:
            return
        try:
            extracted = extract_text_from_file(filepath)
        except Exception as exc:
            messagebox.showerror("Import Failed", f"Could not read file:\n{exc}", parent=win)
            return
        editor.delete("1.0", tk.END)
        editor.insert("1.0", extracted)
        update_editor_counts()

    for label, filt_name, pat in (
        ("Import .txt", "Text Files", "*.txt"),
        ("Import .docx", "Word Documents", "*.docx"),
        ("Import .pdf", "PDF Documents", "*.pdf"),
        ("Browse All", "Supported Files", "*.txt *.docx *.pdf"),
    ):
        tk.Button(
            import_bar,
            text=label,
            font=ui_font(-2, "bold"),
            bg=c["primary_container"],
            fg=c["on_primary_container"],
            activebackground=c["primary_container_hover"],
            activeforeground=c["on_primary_container"],
            relief="flat",
            bd=0,
            padx=12,
            pady=5,
            cursor="hand2",
            command=lambda fn=filt_name, p=pat: load_file_into_editor(fn, p),
        ).pack(side="left", padx=(0, 8))

    # Manual Typing / Editing Card
    ed_card = tk.Frame(win, bg=c["surface_low"], highlightthickness=1, highlightbackground=c["outline"], padx=14, pady=12)
    ed_card.pack(fill="both", expand=True, pady=(0, 12))

    ed_hdr = tk.Frame(ed_card, bg=c["surface_low"])
    ed_hdr.pack(fill="x", pady=(0, 6))

    tk.Label(
        ed_hdr,
        text="TYPE OR PASTE PASSAGE TEXT",
        font=ui_font(-2, "bold"),
        bg=c["surface_low"],
        fg=c["on_surface_muted"],
    ).pack(side="left")

    count_lbl = tk.Label(
        ed_hdr,
        text="0 words  •  0 chars",
        font=ui_font(-2, "bold"),
        bg=c["surface_low"],
        fg=c["primary"],
    )
    count_lbl.pack(side="right")

    ed_wrap = tk.Frame(ed_card, bg=c["surface_low"])
    ed_wrap.pack(fill="both", expand=True)

    editor = tk.Text(
        ed_wrap,
        font=ui_font(0, family="Consolas"),
        wrap="word",
        bg=c["surface"],
        fg=c["on_surface"],
        insertbackground=c["primary"],
        highlightbackground=c["outline"],
        highlightcolor=c["primary"],
        highlightthickness=1,
        relief="flat",
        padx=12,
        pady=10,
        spacing2=4,
    )
    ed_scroll = ttk.Scrollbar(ed_wrap, orient="vertical", command=editor.yview, style="M3.Vertical.TScrollbar")
    editor.configure(yscrollcommand=ed_scroll.set)
    editor.pack(side="left", fill="both", expand=True)
    ed_scroll.pack(side="right", fill="y", padx=(4, 0))

    def update_editor_counts(event=None):
        txt = " ".join(editor.get("1.0", "end-1c").split())
        count_lbl.config(text=f"{len(txt.split()) if txt else 0} words  •  {len(txt)} chars")

    editor.bind("<KeyRelease>", update_editor_counts)
    editor.focus()

    # Bottom Category & Save Bar
    bot_bar = tk.Frame(win, bg=c["bg"])
    bot_bar.pack(fill="x")

    tk.Label(
        bot_bar,
        text="Save to Category:",
        font=ui_font(-1, "bold"),
        bg=c["bg"],
        fg=c["on_surface"],
    ).pack(side="left", padx=(0, 8))

    cat_var = tk.StringVar(value="Custom")
    ttk.Combobox(
        bot_bar,
        textvariable=cat_var,
        values=list(CATEGORIES),
        state="readonly",
        width=14,
        style="M3.TCombobox",
    ).pack(side="left", padx=(0, 12))

    def save_and_close(start_immediately=False):
        global selected_difficulty, selected_entry
        raw_lines = [" ".join(line.split()) for line in editor.get("1.0", "end-1c").splitlines()]
        cleaned = "\n".join(line for line in raw_lines if line)
        if len(cleaned) < 20:
            messagebox.showwarning(
                "Passage Too Short",
                "Please enter or import at least 20 characters before saving.",
                parent=win,
            )
            return

        chosen_cat = cat_var.get()
        PASSAGES[chosen_cat].append(cleaned)
        save_custom_passage(chosen_cat, cleaned)
        win.destroy()

        refresh_home_counts()
        selected_difficulty = chosen_cat
        selected_entry = (chosen_cat, len(PASSAGES[chosen_cat]), cleaned)
        if start_immediately:
            show_screen("timer")
        else:
            messagebox.showinfo(
                "Passage Saved",
                f"Saved to '{chosen_cat}' as Passage #{len(PASSAGES[chosen_cat])}!",
            )

    tk.Button(
        bot_bar,
        text="Save & Practice →",
        font=ui_font(-1, "bold"),
        bg=c["primary"],
        fg=c["on_primary"],
        activebackground=c["primary_hover"],
        activeforeground=c["on_primary"],
        relief="flat",
        bd=0,
        padx=16,
        pady=7,
        cursor="hand2",
        command=lambda: save_and_close(True),
    ).pack(side="right")

    tk.Button(
        bot_bar,
        text="Save Only",
        font=ui_font(-1, "bold"),
        bg=c["secondary_container"],
        fg=c["on_secondary_container"],
        activebackground=c["secondary_container_hover"],
        activeforeground=c["on_secondary_container"],
        relief="flat",
        bd=0,
        padx=14,
        pady=7,
        cursor="hand2",
        command=lambda: save_and_close(False),
    ).pack(side="right", padx=(0, 8))

    tk.Button(
        bot_bar,
        text="Clear",
        font=ui_font(-1),
        bg=c["surface_low"],
        fg=c["on_surface"],
        activebackground=c["surface_high"],
        activeforeground=c["on_surface"],
        relief="flat",
        highlightthickness=1,
        highlightbackground=c["outline"],
        padx=12,
        pady=7,
        cursor="hand2",
        command=lambda: (editor.delete("1.0", tk.END), update_editor_counts()),
    ).pack(side="right", padx=(0, 8))


# --- History & WPM Progress Chart ---
def draw_wpm_chart(event=None):
    c = T()
    canvas = wpm_chart_canvas
    canvas.delete("all")
    canvas.configure(bg=c["surface"])

    width = canvas.winfo_width()
    height = canvas.winfo_height()
    if width < 120 or height < 80:
        return

    history = load_history()
    if not history:
        canvas.create_text(
            width / 2,
            height / 2,
            text="Complete typing tests to see your Net & Gross WPM progress chart here.",
            fill=c["on_surface_muted"],
            font=ui_font(-1),
        )
        return

    # Oldest -> newest, up to last 20 tests
    recent = list(reversed(history[:20]))
    net_vals = [float(item.get("net_wpm", item.get("wpm", 0.0))) for item in recent]
    gross_vals = [float(item.get("wpm", 0.0)) for item in recent]

    pad_l, pad_r, pad_t, pad_b = 48, 24, 28, 30
    plot_w = max(1, width - pad_l - pad_r)
    plot_h = max(1, height - pad_t - pad_b)

    max_v = max(max(gross_vals), max(net_vals), 20.0)
    top_scale = ((int(max_v) // 10) + 1) * 10

    # Horizontal gridlines & Y-axis labels
    steps = 4
    for s in range(steps + 1):
        val = top_scale * (s / steps)
        y = pad_t + plot_h - (plot_h * (s / steps))
        canvas.create_line(pad_l, y, width - pad_r, y, fill=c["chart_grid"], dash=(3, 3))
        canvas.create_text(
            pad_l - 8,
            y,
            text=f"{int(val)}",
            anchor="e",
            fill=c["on_surface_muted"],
            font=ui_font(-2),
        )

    # Legend at top-right
    lx = width - pad_r - 190
    canvas.create_oval(lx, 8, lx + 8, 16, fill=c["primary"], outline="")
    canvas.create_text(lx + 14, 12, text="Net WPM", anchor="w", fill=c["on_surface"], font=ui_font(-2, "bold"))
    canvas.create_oval(lx + 90, 8, lx + 98, 16, fill=c["tertiary"], outline="")
    canvas.create_text(lx + 104, 12, text="Gross WPM", anchor="w", fill=c["on_surface"], font=ui_font(-2, "bold"))

    n = len(recent)
    def get_x(idx):
        if n == 1:
            return pad_l + plot_w / 2
        return pad_l + (idx / (n - 1)) * plot_w

    def get_y(val):
        return pad_t + plot_h - (val / top_scale) * plot_h

    gross_pts = [(get_x(i), get_y(v)) for i, v in enumerate(gross_vals)]
    net_pts = [(get_x(i), get_y(v)) for i, v in enumerate(net_vals)]

    # Draw Gross WPM line (expressive tertiary)
    if n > 1:
        flat_g = [coord for pt in gross_pts for coord in pt]
        canvas.create_line(*flat_g, fill=c["tertiary"], width=2, smooth=False)

    # Draw Net WPM line (primary)
    if n > 1:
        flat_n = [coord for pt in net_pts for coord in pt]
        canvas.create_line(*flat_n, fill=c["primary"], width=3, smooth=False)

    # Draw points & labels
    for i, ((gx, gy), (nx, ny)) in enumerate(zip(gross_pts, net_pts)):
        canvas.create_oval(gx - 3, gy - 3, gx + 3, gy + 3, fill=c["tertiary"], outline=c["surface"])
        canvas.create_oval(nx - 4, ny - 4, nx + 4, ny + 4, fill=c["primary"], outline=c["surface"], width=1)
        if n <= 12 or i in (0, n - 1) or i % 2 == 0:
            canvas.create_text(
                nx,
                ny - 11,
                text=f"{net_vals[i]:.0f}",
                fill=c["primary"],
                font=ui_font(-2, "bold"),
            )
            canvas.create_text(
                nx,
                height - 12,
                text=f"#{i + 1}",
                fill=c["on_surface_muted"],
                font=ui_font(-2),
            )


def export_history_csv():
    history = load_history()
    if not history:
        messagebox.showinfo("No Results", "Complete at least one typing test before exporting.")
        return

    filepath = filedialog.asksaveasfilename(
        title="Export Typing Statistics to CSV",
        defaultextension=".csv",
        initialfile=f"Typing_Tester_Stats_{datetime.now().strftime('%Y%m%d')}.csv",
        filetypes=[("CSV Spreadsheet", "*.csv")],
    )
    if not filepath:
        return

    fieldnames = ["date", "difficulty", "passage", "duration", "wpm", "net_wpm", "accuracy", "error_pct", "keystrokes"]
    try:
        with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for row in history:
                writer.writerow({k: row.get(k, "") for k in fieldnames})
        messagebox.showinfo("Export Complete", f"Saved {len(history)} test results to:\n{filepath}")
    except OSError as exc:
        messagebox.showerror("Export Failed", f"Could not save CSV file:\n{exc}")


def clear_history():
    if not load_history():
        return
    if messagebox.askyesno("Clear History", "Delete all saved typing test results?"):
        try:
            if os.path.exists(HISTORY_FILE):
                os.remove(HISTORY_FILE)
        except OSError:
            pass
        refresh_history_view()
        refresh_home_counts()


def refresh_history_view():
    for row in history_tree.get_children():
        history_tree.delete(row)

    history = load_history()
    for idx, item in enumerate(history):
        gross = item.get("wpm", 0.0)
        net = item.get("net_wpm", gross)
        acc = item.get("accuracy", 0.0)
        err = item.get("error_pct", max(0.0, 100.0 - acc))
        tag = "even" if idx % 2 == 0 else "odd"
        history_tree.insert(
            "",
            tk.END,
            tags=(tag,),
            values=(
                item.get("date", "-"),
                item.get("difficulty", "-"),
                item.get("passage", "-"),
                item.get("duration", "-"),
                f"{gross:.1f}",
                f"{net:.1f}",
                f"{acc:.1f}%",
                f"{err:.1f}%",
                item.get("keystrokes", 0),
            ),
        )

    if history:
        best_net = max(item.get("net_wpm", item.get("wpm", 0.0)) for item in history)
        avg_net = sum(item.get("net_wpm", item.get("wpm", 0.0)) for item in history) / len(history)
        avg_acc = sum(item.get("accuracy", 0.0) for item in history) / len(history)
        stats_summary_label.config(
            text=(
                f"Total Tests: {len(history)}   •   "
                f"Best Net: {best_net:.1f} WPM   •   "
                f"Avg Net: {avg_net:.1f} WPM   •   "
                f"Avg Accuracy: {avg_acc:.1f}%"
            )
        )
    else:
        stats_summary_label.config(text="No tests completed yet. Finish a test to record your stats.")

    root.after(20, draw_wpm_chart)


def refresh_home_counts():
    total_all = sum(len(PASSAGES[c]) for c in CATEGORIES)
    diff_count_labels["All"].config(text=f"{total_all} Passages")
    for cat in CATEGORIES:
        diff_count_labels[cat].config(text=f"{len(PASSAGES[cat])} Passages")

    history = load_history()
    if history:
        best_net = max(item.get("net_wpm", item.get("wpm", 0.0)) for item in history)
        home_history_sub.config(text=f"{len(history)} tests recorded  •  Best Net: {best_net:.1f} WPM")
    else:
        home_history_sub.config(text="No tests recorded yet — start practicing!")


# --- Settings Callbacks ---
def on_theme_mode_changed(event=None):
    SETTINGS["theme_mode"] = theme_mode_var.get()
    save_settings(SETTINGS)
    apply_theme()


def apply_font_size_input(event=None):
    raw = font_size_entry_var.get().strip().lower().replace("pt", "").strip()
    try:
        size = int(round(float(raw)))
    except ValueError:
        messagebox.showwarning("Invalid Text Size", "Please enter a number between 8 and 72 (for example, 14 or 20).")
        font_size_entry_var.set(str(SETTINGS["font_size"]))
        return

    if size < 8 or size > 72:
        messagebox.showwarning("Invalid Text Size", "Text size must be between 8 pt and 72 pt.")
        font_size_entry_var.set(str(SETTINGS["font_size"]))
        return

    SETTINGS["font_size"] = size
    font_size_entry_var.set(str(size))
    save_settings(SETTINGS)
    apply_all_fonts()


def on_exam_mode_toggled():
    SETTINGS["exam_mode"] = bool(exam_mode_var.get())
    save_settings(SETTINGS)


def sync_system_theme_on_focus(event=None):
    global dpi_scale
    prev_dpi = _CURRENT_DPI
    new_scale = configure_tk_dpi(root)
    if _CURRENT_DPI != prev_dpi:
        dpi_scale = new_scale
        apply_all_fonts()
    if SETTINGS["theme_mode"] == "System":
        apply_theme()


# --- Material 3 Expressive Theme Engine ---
def apply_theme():
    c = T()
    is_dark = resolved_theme_key() in ("dark", "oled")
    root.configure(bg=c["bg"])
    apply_windows_titlebar_theme(root, is_dark)

    style.theme_use("clam")
    style.configure(
        "M3.TCombobox",
        fieldbackground=c["surface"],
        background=c["surface_high"],
        foreground=c["on_surface"],
        arrowcolor=c["on_surface"],
        bordercolor=c["outline"],
        lightcolor=c["outline"],
        darkcolor=c["outline"],
        padding=6,
    )
    style.map(
        "M3.TCombobox",
        fieldbackground=[("readonly", c["surface"])],
        foreground=[("readonly", c["on_surface"])],
        background=[("active", c["surface_hover"])],
    )

    root.option_add("*TCombobox*Listbox.background", c["surface"])
    root.option_add("*TCombobox*Listbox.foreground", c["on_surface"])
    root.option_add("*TCombobox*Listbox.selectBackground", c["primary_container"])
    root.option_add("*TCombobox*Listbox.selectForeground", c["on_primary_container"])

    style.configure(
        "M3.Vertical.TScrollbar",
        background=c["surface_high"],
        troughcolor=c["surface_low"],
        bordercolor=c["surface_low"],
        arrowcolor=c["on_surface_muted"],
        relief="flat",
    )
    style.map("M3.Vertical.TScrollbar", background=[("active", c["outline"])])

    style.configure(
        "M3.Treeview",
        background=c["surface"],
        foreground=c["on_surface"],
        fieldbackground=c["surface"],
        bordercolor=c["outline"],
    )
    style.configure(
        "M3.Treeview.Heading",
        background=c["surface_high"],
        foreground=c["on_surface"],
        relief="flat",
        padding=(6, 6),
    )
    style.map(
        "M3.Treeview",
        background=[("selected", c["primary_container"])],
        foreground=[("selected", c["on_primary_container"])],
    )
    style.map("M3.Treeview.Heading", background=[("active", c["surface_hover"])])

    for f in bg_frames:
        f.configure(bg=c["bg"])

    for card in surface_cards:
        card.configure(bg=c["surface_low"], highlightbackground=c["outline"], highlightcolor=c["outline"])

    for f in surface_frames:
        f.configure(bg=c["surface_low"])

    for lbl in primary_labels:
        parent_bg = lbl.master.cget("bg")
        lbl.configure(bg=parent_bg, fg=c["on_surface"])

    for lbl in muted_labels:
        parent_bg = lbl.master.cget("bg")
        lbl.configure(bg=parent_bg, fg=c["on_surface_muted"])

    for lbl in accent_labels:
        parent_bg = lbl.master.cget("bg")
        lbl.configure(bg=parent_bg, fg=c["primary"])

    test_timer_pill.configure(bg=c["primary_container"], highlightbackground=c["outline"])
    test_timer_label.configure(bg=c["primary_container"], fg=c["on_primary_container"])

    passage_search_entry.configure(
        bg=c["surface"],
        fg=c["on_surface"],
        insertbackground=c["primary"],
        highlightbackground=c["outline"],
        highlightcolor=c["primary"],
        highlightthickness=1,
        relief="flat",
    )

    passage_listbox.configure(
        bg=c["surface"],
        fg=c["on_surface"],
        selectbackground=c["primary_container"],
        selectforeground=c["on_primary_container"],
        highlightbackground=c["outline"],
        highlightcolor=c["primary"],
        highlightthickness=1,
        relief="flat",
    )

    font_size_entry.configure(
        bg=c["surface"],
        fg=c["on_surface"],
        insertbackground=c["primary"],
        highlightbackground=c["outline"],
        highlightcolor=c["primary"],
        highlightthickness=1,
        relief="flat",
    )

    for spin in (hours_spin, minutes_spin):
        spin.configure(
            bg=c["surface"],
            fg=c["on_surface"],
            insertbackground=c["primary"],
            buttonbackground=c["surface_high"],
            highlightbackground=c["outline"],
            highlightcolor=c["primary"],
            highlightthickness=1,
            relief="flat",
        )

    for chk in (home_exam_check, timer_exam_check):
        chk.configure(
            bg=c["surface_low"],
            fg=c["error_text"],
            activebackground=c["surface_low"],
            activeforeground=c["error_text"],
            selectcolor=c["surface_high"],
        )

    passage_box.configure(
        bg=c["surface"],
        fg=c["on_surface"],
        highlightbackground=c["outline"],
        highlightcolor=c["outline"],
        highlightthickness=1,
        selectbackground=c["primary_container"],
        selectforeground=c["on_primary_container"],
    )
    passage_box.tag_config("correct", foreground=c["correct_fg"], background=c["correct_bg"])
    passage_box.tag_config("wrong", foreground=c["wrong_fg"], background=c["wrong_bg"])

    input_box.configure(
        bg=c["surface"],
        fg=c["on_surface"],
        insertbackground=c["primary"],
        highlightbackground=c["outline"],
        highlightcolor=c["primary"],
        highlightthickness=1,
        selectbackground=c["primary_container"],
        selectforeground=c["on_primary_container"],
    )

    history_tree.tag_configure("even", background=c["surface"])
    history_tree.tag_configure("odd", background=c["row_alt"])
    wpm_chart_canvas.configure(bg=c["surface"], highlightbackground=c["outline"], highlightthickness=1)

    for btn, variant, get_colors in themed_buttons:
        bg, hov, fg = get_colors()
        btn.configure(bg=bg, fg=fg, activebackground=hov, activeforeground=fg)
        if variant == "outlined":
            btn.configure(highlightthickness=1, highlightbackground=c["outline"])

    if active_screen_name == "history":
        draw_wpm_chart()


# ==============================================================================
# BUILD APPLICATION UI (5 Material 3 Expressive Screens)
# ==============================================================================
enable_high_dpi()
root = tk.Tk()
dpi_scale = configure_tk_dpi(root)
resolve_crisp_fonts(root)
root.title("Typing Tester")
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
is_compact_screen = screen_h <= 800
win_w = min(int(1120 * min(dpi_scale, 2.0)), int(screen_w * 0.90))
win_h = min(int(840 * min(dpi_scale, 2.0)), int(screen_h * 0.86))
root.geometry(f"{win_w}x{win_h}")
min_w = min(int(820 * min(dpi_scale, 1.35)), int(screen_w * 0.84))
min_h = min(int(560 * min(dpi_scale, 1.35)), int(screen_h * 0.80))
root.minsize(min_w, min_h)
root.configure(padx=14 if is_compact_screen else 24, pady=10 if is_compact_screen else 18)
apply_window_icon(root)

style = ttk.Style()

main_container = tk.Frame(root)
main_container.pack(fill="both", expand=True)
bg_frames.append(main_container)

screens = {}

# ------------------------------------------------------------------------------
# SCREEN 1: HOME SCREEN
# ------------------------------------------------------------------------------
home_screen = tk.Frame(main_container)
screens["home"] = home_screen
bg_frames.append(home_screen)

home_hero = tk.Frame(home_screen)
home_hero.pack(fill="x", pady=(0, 10 if is_compact_screen else 18))
bg_frames.append(home_hero)

lbl_app_title = register_font(tk.Label(home_hero, text="Typing Tester"), offset=12, weight="bold")
lbl_app_title.pack(anchor="w")
primary_labels.append(lbl_app_title)

lbl_app_sub = register_font(
    tk.Label(home_hero, text="SSC CGL • CHSL • Stenographer  |  Choose a difficulty below to begin"),
    offset=-1,
)
lbl_app_sub.pack(anchor="w", pady=(2, 0))
muted_labels.append(lbl_app_sub)

# Card A: Difficulty Selection
diff_section = tk.Frame(home_screen, highlightthickness=1, padx=16, pady=10 if is_compact_screen else 16)
diff_section.pack(fill="x", pady=(0, 10 if is_compact_screen else 14))
surface_cards.append(diff_section)

lbl_choose_diff = register_font(tk.Label(diff_section, text="1. Choose Practice Difficulty"), offset=2, weight="bold")
lbl_choose_diff.pack(anchor="w", pady=(0, 12))
primary_labels.append(lbl_choose_diff)

diff_grid = tk.Frame(diff_section)
diff_grid.pack(fill="x")
surface_frames.append(diff_grid)

diff_meta = [
    ("Easy", "Everyday & govt prose", "primary_tonal"),
    ("Moderate", "Schemes, dates & stats", "primary_tonal"),
    ("Hard", "Legal, audit & symbols", "tertiary"),
    ("Custom", "Your custom passages", "tonal"),
    ("All", "Browse all categories", "primary"),
]
diff_count_labels = {}

for col_idx, (d_name, d_desc, variant) in enumerate(diff_meta):
    diff_grid.columnconfigure(col_idx, weight=1)
    tile = tk.Frame(diff_grid, highlightthickness=1, padx=12, pady=12)
    tile.grid(row=0, column=col_idx, sticky="nsew", padx=(0 if col_idx == 0 else 8, 0))
    surface_cards.append(tile)

    lbl_dn = register_font(tk.Label(tile, text=d_name), offset=2, weight="bold")
    lbl_dn.pack(anchor="w")
    primary_labels.append(lbl_dn)

    lbl_dd = register_font(tk.Label(tile, text=d_desc), offset=-2)
    lbl_dd.pack(anchor="w", pady=(2, 6))
    muted_labels.append(lbl_dd)

    lbl_dc = register_font(tk.Label(tile, text="0 Passages"), offset=-2, weight="bold")
    lbl_dc.pack(anchor="w", pady=(0, 10))
    accent_labels.append(lbl_dc)
    diff_count_labels[d_name] = lbl_dc

    make_m3_button(tile, f"Select {d_name}", lambda d=d_name: open_difficulty(d), variant=variant, padx=10, pady=6, font_offset=-2).pack(fill="x")

# Row: Custom Passage Insert & History Cards side-by-side
home_mid = tk.Frame(home_screen)
home_mid.pack(fill="x", pady=(0, 10 if is_compact_screen else 14))
bg_frames.append(home_mid)
home_mid.columnconfigure(0, weight=1)
home_mid.columnconfigure(1, weight=1)

# Card B: Insert Custom Passage (Type / Paste OR Import .txt / .docx / .pdf)
import_card = tk.Frame(home_mid, highlightthickness=1, padx=18, pady=16)
import_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
surface_cards.append(import_card)

lbl_imp_t = register_font(tk.Label(import_card, text="Insert Custom Passage"), offset=2, weight="bold")
lbl_imp_t.pack(anchor="w")
primary_labels.append(lbl_imp_t)

lbl_imp_s = register_font(tk.Label(import_card, text="Type or paste your own text, or import from .txt, .docx, or .pdf."), offset=-2)
lbl_imp_s.pack(anchor="w", pady=(4, 12))
muted_labels.append(lbl_imp_s)

make_m3_button(import_card, "Add / Import Passage", open_insert_passage_dialog, variant="primary_tonal", padx=16, pady=8).pack(anchor="w")

# Card C: Test History & WPM Progress Chart
hist_card = tk.Frame(home_mid, highlightthickness=1, padx=18, pady=16)
hist_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
surface_cards.append(hist_card)

lbl_hist_t = register_font(tk.Label(hist_card, text="History & WPM Progress"), offset=2, weight="bold")
lbl_hist_t.pack(anchor="w")
primary_labels.append(lbl_hist_t)

home_history_sub = register_font(tk.Label(hist_card, text="View your WPM chart, past results, and CSV export."), offset=-2)
home_history_sub.pack(anchor="w", pady=(4, 12))
muted_labels.append(home_history_sub)

make_m3_button(hist_card, "Open History & Chart", lambda: show_screen("history"), variant="tertiary", padx=16, pady=8).pack(anchor="w")

# Card D: App Settings (Theme, Font Size Slider, Exam Mode)
settings_card = tk.Frame(home_screen, highlightthickness=1, padx=16, pady=10 if is_compact_screen else 16)
settings_card.pack(fill="x")
surface_cards.append(settings_card)

lbl_set_t = register_font(tk.Label(settings_card, text="Appearance & Test Settings"), offset=2, weight="bold")
lbl_set_t.pack(anchor="w", pady=(0, 12))
primary_labels.append(lbl_set_t)

settings_row = tk.Frame(settings_card)
settings_row.pack(fill="x")
surface_frames.append(settings_row)

theme_col = tk.Frame(settings_row)
theme_col.pack(side="left", padx=(0, 30))
surface_frames.append(theme_col)

lbl_th = register_font(tk.Label(theme_col, text="Theme (Material 3)"), offset=-1, weight="bold")
lbl_th.pack(anchor="w", pady=(0, 4))
primary_labels.append(lbl_th)

theme_mode_var = tk.StringVar(value=SETTINGS["theme_mode"])
theme_menu = register_font(ttk.Combobox(theme_col, textvariable=theme_mode_var, values=list(THEME_MODES), state="readonly", width=14, style="M3.TCombobox"), offset=-1)
theme_menu.pack(anchor="w")
theme_menu.bind("<<ComboboxSelected>>", on_theme_mode_changed)

slider_col = tk.Frame(settings_row)
slider_col.pack(side="left", padx=(0, 30))
surface_frames.append(slider_col)

lbl_fs = register_font(tk.Label(slider_col, text="App Text Size (8-72 pt)"), offset=-1, weight="bold")
lbl_fs.pack(anchor="w", pady=(0, 4))
primary_labels.append(lbl_fs)

font_input_row = tk.Frame(slider_col)
font_input_row.pack(anchor="w")
surface_frames.append(font_input_row)

font_size_entry_var = tk.StringVar(value=str(SETTINGS["font_size"]))
font_size_entry = tk.Entry(font_input_row, textvariable=font_size_entry_var, width=6, justify="center")
register_font(font_size_entry, offset=-1)
font_size_entry.pack(side="left", ipady=4)
font_size_entry.bind("<Return>", apply_font_size_input)

lbl_pt = register_font(tk.Label(font_input_row, text="pt"), offset=-1, weight="bold")
lbl_pt.pack(side="left", padx=(6, 10))
muted_labels.append(lbl_pt)

make_m3_button(font_input_row, "Apply", apply_font_size_input, variant="primary_tonal", padx=12, pady=4, font_offset=-2).pack(side="left")

exam_col = tk.Frame(settings_row)
exam_col.pack(side="right")
surface_frames.append(exam_col)

lbl_ex = register_font(tk.Label(exam_col, text="Strict SSC Mode"), offset=-1, weight="bold")
lbl_ex.pack(anchor="w", pady=(0, 4))
primary_labels.append(lbl_ex)

exam_mode_var = tk.BooleanVar(value=SETTINGS["exam_mode"])
home_exam_check = tk.Checkbutton(
    exam_col,
    text="Lock Backspace & Delete",
    variable=exam_mode_var,
    command=on_exam_mode_toggled,
    cursor="hand2",
)
register_font(home_exam_check, offset=-1, weight="bold")
home_exam_check.pack(anchor="w")

# ------------------------------------------------------------------------------
# SCREEN 2: PASSAGE SELECTION SCREEN
# ------------------------------------------------------------------------------
passage_screen = tk.Frame(main_container)
screens["passages"] = passage_screen
bg_frames.append(passage_screen)

p_top = tk.Frame(passage_screen)
p_top.pack(fill="x", pady=(0, 12))
bg_frames.append(p_top)

make_m3_button(p_top, "← Home", lambda: show_screen("home"), variant="outlined", padx=14, pady=6).pack(side="left", padx=(0, 14))

p_title_box = tk.Frame(p_top)
p_title_box.pack(side="left")
bg_frames.append(p_title_box)

passage_screen_title = register_font(tk.Label(p_title_box, text="Select a Passage"), offset=5, weight="bold")
passage_screen_title.pack(anchor="w")
primary_labels.append(passage_screen_title)

passage_screen_sub = register_font(tk.Label(p_title_box, text=""), offset=-2)
passage_screen_sub.pack(anchor="w")
muted_labels.append(passage_screen_sub)

make_m3_button(p_top, "Random Passage →", pick_random_passage, variant="tertiary", padx=14, pady=7).pack(side="right")

p_card = tk.Frame(passage_screen, highlightthickness=1, padx=16, pady=14)
p_card.pack(fill="both", expand=True)
surface_cards.append(p_card)

p_search_row = tk.Frame(p_card)
p_search_row.pack(fill="x", pady=(0, 10))
surface_frames.append(p_search_row)

lbl_srch = register_font(tk.Label(p_search_row, text="Search passages:"), offset=-1, weight="bold")
lbl_srch.pack(side="left", padx=(0, 8))
primary_labels.append(lbl_srch)

passage_search_var = tk.StringVar()
passage_search_var.trace_add("write", populate_passage_list)
passage_search_entry = tk.Entry(p_search_row, textvariable=passage_search_var)
register_font(passage_search_entry, offset=-1)
passage_search_entry.pack(side="left", fill="x", expand=True, ipady=5)

list_wrap = tk.Frame(p_card)
list_wrap.pack(fill="both", expand=True, pady=(0, 12))
surface_frames.append(list_wrap)

passage_listbox = tk.Listbox(list_wrap, activestyle="none", bd=0, selectmode="single")
register_font(passage_listbox, offset=-1)
p_scroll = ttk.Scrollbar(list_wrap, orient="vertical", command=passage_listbox.yview, style="M3.Vertical.TScrollbar")
passage_listbox.configure(yscrollcommand=p_scroll.set)
passage_listbox.pack(side="left", fill="both", expand=True)
p_scroll.pack(side="right", fill="y", padx=(4, 0))
passage_listbox.bind("<Double-Button-1>", proceed_from_passage)

p_bot = tk.Frame(p_card)
p_bot.pack(fill="x")
surface_frames.append(p_bot)

lbl_p_hint = register_font(tk.Label(p_bot, text="Tip: Double-click any passage or select it and click Continue."), offset=-2)
lbl_p_hint.pack(side="left")
muted_labels.append(lbl_p_hint)

make_m3_button(p_bot, "Continue to Timer →", proceed_from_passage, variant="primary", padx=18, pady=8, font_offset=0).pack(side="right")

# ------------------------------------------------------------------------------
# SCREEN 3: TIMER SELECTION SCREEN
# ------------------------------------------------------------------------------
timer_screen = tk.Frame(main_container)
screens["timer"] = timer_screen
bg_frames.append(timer_screen)

t_top = tk.Frame(timer_screen)
t_top.pack(fill="x", pady=(0, 14))
bg_frames.append(t_top)

make_m3_button(t_top, "← Back to Passages", lambda: show_screen("passages"), variant="outlined", padx=14, pady=6).pack(side="left", padx=(0, 14))

lbl_t_title = register_font(tk.Label(t_top, text="Select Test Duration"), offset=5, weight="bold")
lbl_t_title.pack(side="left")
primary_labels.append(lbl_t_title)

t_preview_card = tk.Frame(timer_screen, highlightthickness=1, padx=18, pady=14)
t_preview_card.pack(fill="x", pady=(0, 14))
surface_cards.append(t_preview_card)

timer_passage_badge = register_font(tk.Label(t_preview_card, text=""), offset=0, weight="bold")
timer_passage_badge.pack(anchor="w", pady=(0, 6))
accent_labels.append(timer_passage_badge)

timer_passage_preview = register_font(tk.Label(t_preview_card, text="", wraplength=max(520, win_w - 140), justify="left"), offset=-1)
timer_passage_preview.pack(anchor="w", fill="x")
t_preview_card.bind("<Configure>", lambda e: timer_passage_preview.configure(wraplength=max(360, e.width - 44)))
muted_labels.append(timer_passage_preview)

t_card = tk.Frame(timer_screen, highlightthickness=1, padx=18, pady=18)
t_card.pack(fill="x", pady=(0, 14))
surface_cards.append(t_card)

lbl_presets = register_font(tk.Label(t_card, text="Quick Exam Presets"), offset=1, weight="bold")
lbl_presets.pack(anchor="w", pady=(0, 10))
primary_labels.append(lbl_presets)

preset_row = tk.Frame(t_card)
preset_row.pack(fill="x", pady=(0, 18))
surface_frames.append(preset_row)

presets = [
    ("1 min", 0, 1),
    ("5 min", 0, 5),
    ("10 min (CHSL)", 0, 10),
    ("15 min (CGL)", 0, 15),
    ("30 min", 0, 30),
    ("1 hour", 1, 0),
]
for label_txt, p_h, p_m in presets:
    make_m3_button(
        preset_row,
        label_txt,
        lambda h=p_h, m=p_m: select_timer_preset(h, m),
        variant="primary_tonal",
        padx=14,
        pady=8,
    ).pack(side="left", padx=(0, 8))

lbl_custom = register_font(tk.Label(t_card, text="Or Set Custom Time (Hours & Minutes)"), offset=1, weight="bold")
lbl_custom.pack(anchor="w", pady=(0, 10))
primary_labels.append(lbl_custom)

custom_row = tk.Frame(t_card)
custom_row.pack(fill="x", pady=(0, 16))
surface_frames.append(custom_row)

lbl_thrs = register_font(tk.Label(custom_row, text="Hours (0-23):"), offset=-1)
lbl_thrs.pack(side="left", padx=(0, 6))
muted_labels.append(lbl_thrs)

hours_var = tk.StringVar(value="0")
hours_spin = tk.Spinbox(custom_row, from_=0, to=23, textvariable=hours_var, width=5)
register_font(hours_spin, offset=0)
hours_spin.pack(side="left", padx=(0, 16))

lbl_tmin = register_font(tk.Label(custom_row, text="Minutes (0-59):"), offset=-1)
lbl_tmin.pack(side="left", padx=(0, 6))
muted_labels.append(lbl_tmin)

minutes_var = tk.StringVar(value="10")
minutes_spin = tk.Spinbox(custom_row, from_=0, to=59, textvariable=minutes_var, width=5)
register_font(minutes_spin, offset=0)
minutes_spin.pack(side="left", padx=(0, 14))

make_m3_button(custom_row, "Apply Custom Time", apply_custom_timer_inputs, variant="tonal", padx=14, pady=6).pack(side="left")

timer_footer_row = tk.Frame(t_card)
timer_footer_row.pack(fill="x")
surface_frames.append(timer_footer_row)

chosen_timer_label = register_font(tk.Label(timer_footer_row, text="Selected Duration: 00:10:00"), offset=2, weight="bold")
chosen_timer_label.pack(side="left")
accent_labels.append(chosen_timer_label)

timer_exam_check = tk.Checkbutton(
    timer_footer_row,
    text="Exam Mode (Lock Backspace)",
    variable=exam_mode_var,
    command=on_exam_mode_toggled,
    cursor="hand2",
)
register_font(timer_exam_check, offset=-1, weight="bold")
timer_exam_check.pack(side="right")

make_m3_button(timer_screen, "Start Typing Test →", launch_typing_test, variant="primary", padx=28, pady=12, font_offset=2).pack(anchor="e", pady=(6, 0))

# ------------------------------------------------------------------------------
# SCREEN 4: TYPING TEST SCREEN
# ------------------------------------------------------------------------------
test_screen = tk.Frame(main_container)
screens["test"] = test_screen
bg_frames.append(test_screen)

ts_top = tk.Frame(test_screen)
ts_top.pack(fill="x", pady=(0, 12))
bg_frames.append(ts_top)

make_m3_button(ts_top, "← Home", lambda: show_screen("home"), variant="outlined", padx=12, pady=6).pack(side="left", padx=(0, 8))
make_m3_button(ts_top, "Change Timer", lambda: show_screen("timer"), variant="tonal", padx=12, pady=6).pack(side="left", padx=(0, 14))

ts_info = tk.Frame(ts_top)
ts_info.pack(side="left")
bg_frames.append(ts_info)

test_passage_title = register_font(tk.Label(ts_info, text="Easy Passage #1"), offset=3, weight="bold")
test_passage_title.pack(anchor="w")
primary_labels.append(test_passage_title)

test_mode_badge = register_font(tk.Label(ts_info, text="Practice Mode"), offset=-2)
test_mode_badge.pack(anchor="w")
muted_labels.append(test_mode_badge)

test_timer_pill = tk.Frame(ts_top, highlightthickness=1, padx=14, pady=6)
test_timer_pill.pack(side="right")
test_timer_label = register_font(tk.Label(test_timer_pill, text="  00:10:00  "), offset=4, weight="bold", family="Consolas")
test_timer_label.pack()

ts_card = tk.Frame(test_screen, highlightthickness=1, padx=18, pady=16)
ts_card.pack(fill="both", expand=True)
surface_cards.append(ts_card)

ts_hdr = tk.Frame(ts_card)
ts_hdr.pack(fill="x", pady=(0, 6))
surface_frames.append(ts_hdr)

lbl_p_hdr = register_font(tk.Label(ts_hdr, text="PASSAGE TO TYPE"), offset=-2, weight="bold")
lbl_p_hdr.pack(side="left")
muted_labels.append(lbl_p_hdr)

live_metrics_label = register_font(tk.Label(ts_hdr, text="Progress: 0%   •   Press any alphabet key (A-Z) to start timer"), offset=-1, weight="bold")
live_metrics_label.pack(side="right")
accent_labels.append(live_metrics_label)

passage_frame = tk.Frame(ts_card)
passage_frame.pack(fill="both", expand=True, pady=(0, 12))
surface_frames.append(passage_frame)

passage_box = tk.Text(passage_frame, height=7 if is_compact_screen else 8, wrap="word", padx=14, pady=12, relief="flat", spacing1=2, spacing2=6, spacing3=14)
register_font(passage_box, offset=1, family="Consolas")
passage_scroll = ttk.Scrollbar(passage_frame, orient="vertical", command=passage_box.yview, style="M3.Vertical.TScrollbar")
passage_box.configure(yscrollcommand=passage_scroll.set)
passage_box.pack(side="left", fill="both", expand=True)
passage_scroll.pack(side="right", fill="y", padx=(4, 0))

lbl_i_hdr = register_font(tk.Label(ts_card, text="YOUR TYPING INPUT"), offset=-2, weight="bold")
lbl_i_hdr.pack(anchor="w", pady=(0, 4))
muted_labels.append(lbl_i_hdr)

input_box = tk.Text(ts_card, height=7 if is_compact_screen else 8, wrap="word", padx=14, pady=12, relief="flat", spacing1=2, spacing2=6, spacing3=14)
register_font(input_box, offset=1, family="Consolas")
input_box.pack(fill="both", expand=True, pady=(0, 12))
input_box.bind("<KeyPress>", on_test_key_press)
input_box.bind("<KeyRelease>", on_key_release)
input_box.bind("<BackSpace>", on_restricted_key)
input_box.bind("<Delete>", on_restricted_key)

ts_btn_row = tk.Frame(ts_card)
ts_btn_row.pack(fill="x")
surface_frames.append(ts_btn_row)

make_m3_button(ts_btn_row, "Finish & Save", finish_test, variant="primary", padx=18, pady=8, font_offset=0).pack(side="left", padx=(0, 8))
make_m3_button(ts_btn_row, "Reset", prepare_typing_test, variant="outlined", padx=16, pady=8, font_offset=0).pack(side="left", padx=(0, 8))
make_m3_button(ts_btn_row, "Review Mistakes", show_mistake_review, variant="tonal", padx=14, pady=8, font_offset=-1).pack(side="left")

result_label = register_font(tk.Label(ts_btn_row, text=""), offset=-1, weight="bold")
result_label.pack(side="right")
accent_labels.append(result_label)

ts_footer = register_font(
    tk.Label(test_screen, text="Shortcuts:   Ctrl+Enter = Finish & Save   •   Ctrl+R = Reset   •   Ctrl+M = Review Mistakes"),
    offset=-3,
)
ts_footer.pack(anchor="w", pady=(8, 0))
muted_labels.append(ts_footer)

# ------------------------------------------------------------------------------
# SCREEN 5: HISTORY & WPM PROGRESS CHART SCREEN
# ------------------------------------------------------------------------------
history_screen = tk.Frame(main_container)
screens["history"] = history_screen
bg_frames.append(history_screen)

h_top = tk.Frame(history_screen)
h_top.pack(fill="x", pady=(0, 12))
bg_frames.append(h_top)

make_m3_button(h_top, "← Home", lambda: show_screen("home"), variant="outlined", padx=14, pady=6).pack(side="left", padx=(0, 14))

lbl_h_title = register_font(tk.Label(h_top, text="Typing History & WPM Progress"), offset=5, weight="bold")
lbl_h_title.pack(side="left")
primary_labels.append(lbl_h_title)

make_m3_button(h_top, "Clear History", clear_history, variant="outlined", padx=12, pady=6).pack(side="right")
make_m3_button(h_top, "Export CSV", export_history_csv, variant="primary_tonal", padx=14, pady=6).pack(side="right", padx=(0, 8))

# WPM Progress Chart Card
chart_card = tk.Frame(history_screen, highlightthickness=1, padx=16, pady=12)
chart_card.pack(fill="x", pady=(0, 12))
surface_cards.append(chart_card)

lbl_chart_t = register_font(tk.Label(chart_card, text="WPM Progress Trend (Last 20 Tests)"), offset=0, weight="bold")
lbl_chart_t.pack(anchor="w", pady=(0, 6))
primary_labels.append(lbl_chart_t)

wpm_chart_canvas = tk.Canvas(chart_card, height=int(185 * min(dpi_scale, 2.5)), relief="flat", bd=0)
wpm_chart_canvas.pack(fill="x")
wpm_chart_canvas.bind("<Configure>", draw_wpm_chart)

# Table Card
h_card = tk.Frame(history_screen, highlightthickness=1, padx=16, pady=12)
h_card.pack(fill="both", expand=True)
surface_cards.append(h_card)

stats_summary_label = register_font(tk.Label(h_card, text=""), offset=0, weight="bold")
stats_summary_label.pack(anchor="w", pady=(0, 8))
accent_labels.append(stats_summary_label)

table_frame = tk.Frame(h_card)
table_frame.pack(fill="both", expand=True)
surface_frames.append(table_frame)

columns = ("date", "difficulty", "passage", "duration", "wpm", "net_wpm", "accuracy", "error_pct", "keystrokes")
history_tree = ttk.Treeview(table_frame, columns=columns, show="headings", style="M3.Treeview")
history_tree.heading("date", text="Date & Time")
history_tree.heading("difficulty", text="Difficulty")
history_tree.heading("passage", text="Passage")
history_tree.heading("duration", text="Timer")
history_tree.heading("wpm", text="Gross WPM")
history_tree.heading("net_wpm", text="Net WPM")
history_tree.heading("accuracy", text="Accuracy")
history_tree.heading("error_pct", text="Error %")
history_tree.heading("keystrokes", text="Keystrokes")

history_tree.column("date", width=135, anchor="center")
history_tree.column("difficulty", width=85, anchor="center")
history_tree.column("passage", width=75, anchor="center")
history_tree.column("duration", width=85, anchor="center")
history_tree.column("wpm", width=85, anchor="center")
history_tree.column("net_wpm", width=85, anchor="center")
history_tree.column("accuracy", width=85, anchor="center")
history_tree.column("error_pct", width=75, anchor="center")
history_tree.column("keystrokes", width=85, anchor="center")

table_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=history_tree.yview, style="M3.Vertical.TScrollbar")
history_tree.configure(yscrollcommand=table_scroll.set)
history_tree.pack(side="left", fill="both", expand=True)
table_scroll.pack(side="right", fill="y", padx=(4, 0))

# Global keyboard shortcuts for Typing Test screen
root.bind("<Control-Return>", finish_test)
root.bind("<Control-r>", lambda e: prepare_typing_test() if active_screen_name == "test" else None)
root.bind("<Control-R>", lambda e: prepare_typing_test() if active_screen_name == "test" else None)
root.bind("<Control-m>", show_mistake_review)
root.bind("<Control-M>", show_mistake_review)
root.bind("<FocusIn>", sync_system_theme_on_focus)

if not LOADED_FROM_FILE:
    messagebox.showwarning(
        "passages.json Not Found",
        "Place passages.json in the same folder as Typing Tester to unlock all 360 passages.\n"
        "Using starter fallback passages for now.",
    )

# Initialize Material 3 Expressive theme, fonts, and Home screen
apply_all_fonts()
apply_theme()
show_screen("home")
root.mainloop()