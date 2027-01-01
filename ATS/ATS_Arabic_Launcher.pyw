import json
import os
import re
import shutil
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox
import winreg

SKIP_FILES = {
    "handoff.md",
    "ats_arabic_localization_github_full.zip",
    "ats_arabic_voice_navigation_kit.zip",
}

ARABIC_MOD_HINTS = ("ats_arabic", "arabic")

def find_mod_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(here)
    if os.path.basename(parent).lower() == "mod":
        return parent
    if os.path.basename(here).lower() == "mod":
        return here
    docs = os.path.join(os.path.expanduser("~"), "Documents", "American Truck Simulator", "mod")
    if os.path.isdir(docs):
        return docs
    for drive in ("D:", "C:", "E:"):
        cand = os.path.join(drive + "\\", "Documents", "American Truck Simulator", "mod")
        if os.path.isdir(cand):
            return cand
    return docs


CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "launcher_config.json")

def load_saved_exe():
    try:
        with open(CONFIG_PATH, encoding="utf-8") as f:
            path = json.load(f).get("game_exe", "")
        if path and os.path.isfile(path):
            return path
    except Exception:
        pass
    return None

def save_exe(path):
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump({"game_exe": path}, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def steam_library_exes():
    found = []
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as k:
            steam_dir, _ = winreg.QueryValueEx(k, "SteamPath")
        steam_dir = steam_dir.replace("/", "\\")
        roots = [steam_dir]
        vdf = os.path.join(steam_dir, "steamapps", "libraryfolders.vdf")
        if os.path.isfile(vdf):
            text = open(vdf, encoding="utf-8", errors="ignore").read()
            roots += [m.replace("\\\\", "\\") for m in re.findall(r'"path"\s+"([^"]+)"', text)]
        for root in roots:
            cand = os.path.join(root, "steamapps", "common", "American Truck Simulator", "bin", "win_x64", "amtrucks.exe")
            if os.path.isfile(cand):
                found.append(cand)
    except Exception:
        pass
    return found

def find_ats_exe():
    saved = load_saved_exe()
    if saved:
        return saved
    libs = steam_library_exes()
    if libs:
        return libs[0]
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as k:
            steam_dir, _ = winreg.QueryValueEx(k, "SteamPath")
            cand = os.path.join(steam_dir.replace("/", "\\"), "steamapps", "common", "American Truck Simulator", "bin", "win_x64", "amtrucks.exe")
            if os.path.isfile(cand):
                return cand
    except Exception:
        pass
    for d in ("C", "D", "E", "F", "G", "H"):
        for sub in (
            r"SteamLibrary\steamapps\common\American Truck Simulator\bin\win_x64\amtrucks.exe",
            r"Program Files (x86)\Steam\steamapps\common\American Truck Simulator\bin\win_x64\amtrucks.exe",
            r"Steam\steamapps\common\American Truck Simulator\bin\win_x64\amtrucks.exe",
            r"Games\Steam\steamapps\common\American Truck Simulator\bin\win_x64\amtrucks.exe",
        ):
            cand = os.path.join(f"{d}:\\", sub)
            if os.path.isfile(cand):
                return cand
    return None

def is_valid_mod_entry(full_path, name):
    low = name.lower()
    if low in SKIP_FILES or low.endswith(".bak") or low.endswith(".bat") or low.endswith(".pyw"):
        return False
    if os.path.isdir(full_path):
        return True
    return low.endswith(".scs") or low.endswith(".zip")

class ATSArabicLauncher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ATS Arabic Mod Selector & Launcher")
        self.geometry("580x540")
        self.configure(bg="#181b20")
        self.resizable(False, False)

        self.mod_dir = find_mod_dir()
        self.disabled_dir = os.path.join(os.path.dirname(self.mod_dir), "mod_disabled")
        self.ats_exe = find_ats_exe()

        tk.Label(
            self, text="مشغّل ومدير مودات ATS بالعربية",
            font=("Segoe UI", 15, "bold"), fg="#f5b041", bg="#181b20"
        ).pack(pady=(14, 2))
        tk.Label(
            self, text="اختر المودات التي تريد تشغيلها فقط (سيتم عزل غير المحدد تلقائياً قبل التشغيل بـ -force_mods)",
            font=("Segoe UI", 9), fg="#b0b8c4", bg="#181b20"
        ).pack(pady=(0, 10))

        container = tk.Frame(self, bg="#22262e", bd=1, relief="solid")
        container.pack(fill="both", expand=True, padx=18, pady=4)

        canvas = tk.Canvas(container, bg="#22262e", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.list_frame = tk.Frame(canvas, bg="#22262e")
        self.list_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.vars = {}
        self.populate_mods()

        btn_row = tk.Frame(self, bg="#181b20")
        btn_row.pack(fill="x", padx=18, pady=(10, 6))
        tk.Button(
            btn_row, text="مودات التعريب فقط", command=self.select_arabic_only,
            bg="#2c3e50", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=6
        ).pack(side="right", padx=(6, 0))
        tk.Button(
            btn_row, text="تحديد الكل", command=self.select_all,
            bg="#2c3e50", fg="white", font=("Segoe UI", 9), relief="flat", padx=12, pady=6
        ).pack(side="right", padx=6)
        tk.Button(
            btn_row, text="إلغاء الكل", command=self.select_none,
            bg="#3b3f48", fg="white", font=("Segoe UI", 9), relief="flat", padx=12, pady=6
        ).pack(side="right")

        tk.Button(
            self, text="تشغيل اللعبة بالمودات المحددة (-force_mods)",
            command=self.launch_game,
            bg="#e67e22", fg="white", activebackground="#d35400",
            font=("Segoe UI", 11, "bold"), relief="flat", pady=10
        ).pack(fill="x", padx=18, pady=(4, 14))

    def populate_mods(self):
        items = []
        if os.path.isdir(self.mod_dir):
            for n in sorted(os.listdir(self.mod_dir)):
                fp = os.path.join(self.mod_dir, n)
                if is_valid_mod_entry(fp, n):
                    items.append((n, True))
        if os.path.isdir(self.disabled_dir):
            for n in sorted(os.listdir(self.disabled_dir)):
                fp = os.path.join(self.disabled_dir, n)
                if is_valid_mod_entry(fp, n) and all(x[0].lower() != n.lower() for x in items):
                    items.append((n, False))

        items.sort(key=lambda x: (0 if any(h in x[0].lower() for h in ARABIC_MOD_HINTS) else 1, x[0].lower()))

        for name, enabled in items:
            var = tk.BooleanVar(value=enabled)
            self.vars[name] = var
            is_ar = any(h in name.lower() for h in ARABIC_MOD_HINTS)
            fg = "#f5b041" if is_ar else "#e8edf2"
            cb = tk.Checkbutton(
                self.list_frame, text=name, variable=var,
                font=("Segoe UI", 10, "bold" if is_ar else "normal"),
                fg=fg, bg="#22262e", selectcolor="#181b20",
                activebackground="#22262e", activeforeground=fg,
                anchor="w", padx=10, pady=4
            )
            cb.pack(fill="x", anchor="w")

    def select_arabic_only(self):
        for name, var in self.vars.items():
            var.set(any(h in name.lower() for h in ARABIC_MOD_HINTS))

    def select_all(self):
        for var in self.vars.values():
            var.set(True)

    def select_none(self):
        for var in self.vars.values():
            var.set(False)

    def launch_game(self):
        if not self.ats_exe or not os.path.isfile(self.ats_exe):
            picked = filedialog.askopenfilename(
                title="اختر ملف تشغيل اللعبة amtrucks.exe",
                filetypes=[("amtrucks.exe", "amtrucks.exe"), ("ملفات تنفيذية", "*.exe")],
            )
            if not picked:
                return
            if os.path.basename(picked).lower() != "amtrucks.exe":
                messagebox.showerror("خطأ", "الملف المختار ليس amtrucks.exe. اختر ملف تشغيل اللعبة الصحيح.")
                return
            self.ats_exe = picked
            save_exe(picked)
        os.makedirs(self.disabled_dir, exist_ok=True)
        for name, var in self.vars.items():
            want = var.get()
            in_mod = os.path.join(self.mod_dir, name)
            in_dis = os.path.join(self.disabled_dir, name)
            try:
                if want and not os.path.exists(in_mod) and os.path.exists(in_dis):
                    shutil.move(in_dis, in_mod)
                elif not want and os.path.exists(in_mod) and not os.path.exists(in_dis):
                    shutil.move(in_mod, in_dis)
            except Exception as ex:
                messagebox.showerror("خطأ أثناء نقل مود", f"{name}:\n{ex}")
                return
        subprocess.Popen([self.ats_exe, "-force_mods"], cwd=os.path.dirname(self.ats_exe))
        self.destroy()

if __name__ == "__main__":
    ATSArabicLauncher().mainloop()
