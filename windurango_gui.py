import json
import shutil
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

LIBRARY_FILE = Path("windurango_library.json")
REQUIRED_XVD_DLLS = ("xg_x.dll", "xaudio2_9.dll")


def load_library() -> dict[str, str]:
    if LIBRARY_FILE.exists():
        return json.loads(LIBRARY_FILE.read_text(encoding="utf-8"))
    return {}


def save_library(data: dict[str, str]) -> None:
    LIBRARY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


class WinDurangoLauncher(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("WinDurango Mini Launcher")
        self.geometry("540x360")
        self.games = load_library()
        self.dll_dir: Path | None = None

        top = tk.Frame(self, padx=10, pady=8)
        top.pack(fill="x")

        tk.Button(top, text="Add Game Folder", command=self.add_game).pack(side="left")
        tk.Button(top, text="Pick WinDurango DLLs", command=self.pick_dlls).pack(
            side="left", padx=6
        )
        tk.Button(top, text="Remove Selected", command=self.remove_game).pack(
            side="right"
        )

        self.listbox = tk.Listbox(self, font=("Segoe UI", 10))
        self.listbox.pack(fill="both", expand=True, padx=10, pady=4)

        bottom = tk.Frame(self, padx=10, pady=8)
        bottom.pack(fill="x")

        tk.Button(bottom, text="Copy DLLs to Mount", command=self.copy_dlls).pack(
            side="left"
        )
        tk.Button(bottom, text="Check EmbeddedXvd", command=self.check_xvd).pack(
            side="left", padx=6
        )
        tk.Button(bottom, text="Register Package", command=self.register_game).pack(
            side="right"
        )

        self.status = tk.Label(self, text="Ready.", anchor="w", padx=10, pady=4)
        self.status.pack(fill="x")

        self.refresh_list()

    def refresh_list(self) -> None:
        self.listbox.delete(0, tk.END)
        for name in sorted(self.games):
            self.listbox.insert(tk.END, name)

    def selected_path(self) -> Path | None:
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showinfo("Select a game", "Pick a game from the list first.")
            return None
        name = self.listbox.get(sel[0])
        return Path(self.games[name])

    def add_game(self) -> None:
        folder = filedialog.askdirectory(
            title="Select Game Folder (with AppxManifest.xml)"
        )
        if not folder:
            return
        path = Path(folder)
        manifest = path / "AppxManifest.xml"
        if not manifest.exists():
            mount_manifest = path / "Mount" / "AppxManifest.xml"
            if not mount_manifest.exists():
                messagebox.showwarning(
                    "Manifest missing",
                    "Could not find AppxManifest.xml in that folder or its Mount subfolder.",
                )
                return
        self.games[path.name] = str(path)
        save_library(self.games)
        self.refresh_list()
        self.status.config(text=f"Added {path.name}")

    def remove_game(self) -> None:
        sel = self.listbox.curselection()
        if not sel:
            return
        name = self.listbox.get(sel[0])
        self.games.pop(name, None)
        save_library(self.games)
        self.refresh_list()
        self.status.config(text=f"Removed {name}")

    def pick_dlls(self) -> None:
        folder = filedialog.askdirectory(title="Select Compiled WinDurango DLL Folder")
        if folder:
            self.dll_dir = Path(folder)
            self.status.config(text=f"DLL folder: {self.dll_dir}")

    def copy_dlls(self) -> None:
        game = self.selected_path()
        if not game:
            return
        if not self.dll_dir:
            self.pick_dlls()
        if not self.dll_dir:
            return
        mount = game / "Mount" if (game / "Mount").exists() else game
        copied = 0
        for dll in self.dll_dir.glob("*.dll"):
            shutil.copy2(dll, mount / dll.name)
            copied += 1
        self.status.config(text=f"Copied {copied} DLL(s) into {mount}")

    def check_xvd(self) -> None:
        game = self.selected_path()
        if not game:
            return
        mount = game / "Mount" if (game / "Mount").exists() else game
        missing = [dll for dll in REQUIRED_XVD_DLLS if not (mount / dll).exists()]
        if missing:
            messagebox.showwarning(
                "Missing files", f"Missing in {mount}:\n" + "\n".join(missing)
            )
        else:
            messagebox.showinfo("All set", f"Found required DLLs in {mount}.")

    def register_game(self) -> None:
        game = self.selected_path()
        if not game:
            return
        mount = game / "Mount" if (game / "Mount").exists() else game
        manifest = mount / "AppxManifest.xml"
        if not manifest.exists():
            messagebox.showerror("Missing manifest", f"No AppxManifest.xml in {mount}")
            return
        cmd = [
            "powershell",
            "-NoProfile",
            "-Command",
            f'Add-AppXPackage -Register "{manifest}"',
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            self.status.config(text=f"Registered {game.name}")
        else:
            messagebox.showerror(
                "Registration failed", result.stderr.strip() or "Unknown error"
            )


if __name__ == "__main__":
    WinDurangoLauncher().mainloop()
