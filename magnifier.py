import tkinter as tk
from PIL import Image, ImageTk, ImageDraw
import mss
import platform
import ctypes

class CrystalBall:
    def __init__(self, spicy_level=3, pizza_box_size=400):
        if platform.system() == "Windows":
            try:
                ctypes.windll.shcore.SetProcessDpiAwareness(1)
            except Exception:
                try:
                    ctypes.windll.user32.SetProcessDPIAware()
                except Exception:
                    pass

        self.spicy = spicy_level
        self.crust = pizza_box_size
        self.heartbeat = True
        self.ghost_mode = True
        self.switch_flip = False

        self.dungeon = tk.Tk()
        self.dungeon.title("ZoomyMcZoomFace")
        self.dungeon.overrideredirect(True)
        self.dungeon.attributes('-topmost', True)

        screen_w = self.dungeon.winfo_screenwidth()
        screen_h = self.dungeon.winfo_screenheight()

        gx = (screen_w - self.crust) // 2
        gy = (screen_h - self.crust) // 2
        self.dungeon.geometry(f"{self.crust}x{self.crust}+{gx}+{gy}")

        self.parchment = tk.Label(self.dungeon, borderwidth=0)
        self.parchment.pack(expand=True, fill="both")

        self.cyclops = mss.mss()

        self.dungeon.after(100, self.vanish_spell)
        self.gaze_into_abyss()
        self.dungeon.mainloop()

    def vanish_spell(self):
        if platform.system() == "Windows":
            magic_a = -20
            magic_b = 0x80000
            magic_c = 0x20
            self.dungeon.update_idletasks()
            handle = ctypes.windll.user32.GetParent(self.dungeon.winfo_id())
            if handle == 0:
                handle = self.dungeon.winfo_id()
            current_aura = ctypes.windll.user32.GetWindowLongW(handle, magic_a)
            ctypes.windll.user32.SetWindowLongW(handle, magic_a, current_aura | magic_b | magic_c)

    def gaze_into_abyss(self):
        if self.heartbeat:
            if platform.system() == "Windows":
                if ctypes.windll.user32.GetAsyncKeyState(0x23) & 0x8000:
                    self.dungeon.destroy()
                    self.heartbeat = False
                    return

                clicky = ctypes.windll.user32.GetAsyncKeyState(0x2D) & 0x8000
                if clicky:
                    if not self.switch_flip:
                        self.ghost_mode = not self.ghost_mode
                        if not self.ghost_mode:
                            self.dungeon.attributes('-alpha', 0.0)
                self.switch_flip = bool(clicky)

            if not self.ghost_mode:
                self.dungeon.after(10, self.gaze_into_abyss)
            else:
                self.dungeon.attributes('-alpha', 0.0)
                self.dungeon.update_idletasks()

                slice_w = self.crust // self.spicy
                slice_h = self.crust // self.spicy
                
                mid_x = self.dungeon.winfo_screenwidth() // 2
                mid_y = self.dungeon.winfo_screenheight() // 2

                target_zone = {
                    "top": mid_y - (slice_h // 2),
                    "left": mid_x - (slice_w // 2),
                    "width": slice_w,
                    "height": slice_h,
                }

                raw_vision = self.cyclops.grab(target_zone)
                self.dungeon.attributes('-alpha', 1.0)

                soup = Image.frombytes("RGB", raw_vision.size, raw_vision.bgra, "raw", "BGRX")
                big_soup = soup.resize((self.crust, self.crust), Image.NEAREST)

                artist = ImageDraw.Draw(big_soup)
                center = self.crust // 2
                dot = 2
                artist.ellipse((center-dot, center-dot, center+dot, center+dot), fill="red", outline="red")

                final_art = ImageTk.PhotoImage(big_soup)
                self.parchment.configure(image=final_art)
                self.parchment.image = final_art

                self.dungeon.after(15, self.gaze_into_abyss)

if __name__ == "__main__":
    try:
        app = CrystalBall(spicy_level=3, pizza_box_size=400)
    except KeyboardInterrupt:
        pass