#!/usr/bin/env python3
import tkinter as tk
import random
import json
import os
import time


CONFIG_DATA = """
{
    "grid": {
        "rows": 8,
        "cols": 8,
        "tile_size": 75,
        "padding": 4,
        "row_scale": 1.0,
        "col_scale": 1.0
    },
    "session": {
        "stasis_seconds": 60,
        "allow_manual_reset": true,
        "base_match_value": 15
    },
    "theme": {
        "bg_main": "#150928",
        "bg_grid": "#0d041a",
        "tile_bg": "#251240",
        "tile_border": "#4e2482",
        "line_color": "#3b1a62",
        "text_color": "#00ffcc",
        "ui_font": "Courier"
    },
    "entities": {
        "1": {"symbol": "🎃", "name": "Jack-O-Lantern", "decay_color": "#ff7700"},
        "2": {"symbol": "👻", "name": "Lost Soul", "decay_color": "#ffffff"},
        "3": {"symbol": "🦇", "name": "Shadow Bat", "decay_color": "#bb66ff"},
        "4": {"symbol": "💀", "name": "Bleached Skull", "decay_color": "#f0f0f0"},
        "5": {"symbol": "🍬", "name": "Cursed Candy", "decay_color": "#ff2a9d"},
        "6": {"symbol": "👁", "name": "Abyssal Eye", "decay_color": "#00ff88"}
    }
}
"""

class RicItTechEngine:
    def __init__(self, root):
        self.root = root
        self.root.title("Spooky Match-3 Engine")
        
        self.cfg = json.loads(CONFIG_DATA)
        self.session_cfg = self.cfg.get("session", {})
        self.stasis_seconds = self.session_cfg.get("stasis_seconds", 60)
        self.match_value = self.session_cfg.get("base_match_value", 15)
        
        self.rows = max(3, int(self.cfg["grid"]["rows"] * self.cfg["grid"].get("row_scale", 1.0)))
        self.cols = max(3, int(self.cfg["grid"]["cols"] * self.cfg["grid"].get("col_scale", 1.0)))
        
        self.t_size = self.cfg["grid"]["tile_size"]
        self.entities = {int(k): v for k, v in self.cfg["entities"].items()}
        
        self.w_width = max(680, self.cols * self.t_size)
        self.w_height = (self.rows * self.t_size) + 80
        
        self.root.geometry(f"{self.w_width}x{self.w_height}")
        self.root.configure(bg=self.cfg["theme"]["bg_main"])
        self.root.resizable(True, True)
        self.root.minsize(580, 500)
        
        self.is_fullscreen = False
        self.offset_x = 0
        self.offset_y = 0
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.selected = None
        self.score = 0
        self.cascades = 0
        self.animating = False
        self.in_stasis = False
        self.time_remaining = self.stasis_seconds
        self.timer_id = None
        
        self.build_hardware_interface()
        self.ignite_grid()
        self.refresh_display()
        self.tick_stasis_clock()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)
        if self.is_fullscreen:
            self.fullscreen_btn.config(text="🗗 WINDOWED")
        else:
            self.fullscreen_btn.config(text="⛶ FULLSCREEN")

    def exit_fullscreen(self, event=None):
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.root.attributes("-fullscreen", False)
            self.fullscreen_btn.config(text="⛶ FULLSCREEN")

    def on_plane_resize(self, event):
        if event.width <= 20 or event.height <= 20:
            return
        w = event.width
        h = event.height
        tile_w = w // self.cols
        tile_h = h // self.rows
        self.t_size = max(24, min(tile_w, tile_h))
        self.offset_x = (w - (self.cols * self.t_size)) // 2
        self.offset_y = (h - (self.rows * self.t_size)) // 2
        self.refresh_display()

    def build_hardware_interface(self):
        
        self.dashboard = tk.Frame(self.root, bg=self.cfg["theme"]["bg_main"], height=70)
        self.dashboard.pack(fill=tk.X, side=tk.TOP)
        
        self.score_readout = tk.Label(
            self.dashboard,
            text=f"ENERGY: {self.score:06d}",
            font=(self.cfg["theme"]["ui_font"], 15, "bold"),
            bg=self.cfg["theme"]["bg_main"],
            fg=self.cfg["theme"]["text_color"]
        )
        self.score_readout.pack(side=tk.LEFT, padx=15, pady=18)

        self.fullscreen_btn = tk.Button(
            self.dashboard,
            text="⛶ FULLSCREEN",
            font=(self.cfg["theme"]["ui_font"], 10, "bold"),
            bg="#381b5c", fg=self.cfg["theme"]["text_color"],
            activebackground="#8833ff",
            activeforeground="#ffffff",
            relief="ridge",
            bd=2,
            cursor="hand2",
            command=self.toggle_fullscreen
        )
        self.fullscreen_btn.pack(side=tk.RIGHT, padx=8, pady=18)

        if self.session_cfg.get("allow_manual_reset", True):
            self.reset_btn = tk.Button(
                self.dashboard,
                text="⟲ RESET",
                font=(self.cfg["theme"]["ui_font"], 10, "bold"),
                bg="#381b5c", fg=self.cfg["theme"]["text_color"],
                activebackground="#8833ff",
                activeforeground="#ffffff",
                relief="ridge",
                bd=2,
                cursor="hand2",
                command=self.execute_core_reset
            )
            self.reset_btn.pack(side=tk.RIGHT, padx=8, pady=18)

        self.timer_readout = tk.Label(
            self.dashboard,
            text=f"STASIS: {self.time_remaining:03d}s",
            font=(self.cfg["theme"]["ui_font"], 11, "bold"),
            bg=self.cfg["theme"]["bg_main"],
            fg="#ff5500"
        )
        self.timer_readout.pack(side=tk.RIGHT, padx=8, pady=18)

        self.cascade_readout = tk.Label(
            self.dashboard,
            text=f"COMBO: {self.cascades}",
            font=(self.cfg["theme"]["ui_font"], 11),
            bg=self.cfg["theme"]["bg_main"],
            fg="#bb66ff"
        )
        self.cascade_readout.pack(side=tk.RIGHT, padx=8, pady=18)

        self.plane = tk.Canvas(
            self.root,
            bg=self.cfg["theme"]["bg_grid"],
            highlightthickness=0
        )
        self.plane.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
        self.plane.bind("<Button-1>", self.process_input_vector)
        self.plane.bind("<Configure>", self.on_plane_resize)

    def ignite_grid(self):
        for r in range(self.rows):
            for c in range(self.cols):
                while True:
                    candidate = random.choice(list(self.entities.keys()))
                    if c >= 2 and self.grid[r][c-1] == candidate and self.grid[r][c-2] == candidate:
                        continue
                    if r >= 2 and self.grid[r-1][c] == candidate and self.grid[r-2][c] == candidate:
                        continue
                    self.grid[r][c] = candidate
                    break

    def refresh_display(self):
        self.plane.delete("all")
        pad = max(2, int(self.t_size * 0.05))
        tile_bg = self.cfg["theme"].get("tile_bg", "#251240")
        tile_border = self.cfg["theme"].get("tile_border", "#4e2482")
        font_size = max(14, int(self.t_size * 0.44))
        
        for r in range(self.rows):
            for c in range(self.cols):
                x1 = self.offset_x + (c * self.t_size)
                y1 = self.offset_y + (r * self.t_size)
                x2 = x1 + self.t_size
                y2 = y1 + self.t_size
                
                # Render visible embossed tile card
                self.plane.create_rectangle(
                    x1 + pad, y1 + pad, x2 - pad, y2 - pad, 
                    fill=tile_bg,
                    outline=tile_border, 
                    width=2
                )
                
                if self.selected == (r, c):
                    self.plane.create_rectangle(
                        x1 + pad - 1, y1 + pad - 1, x2 - pad + 1, y2 - pad + 1,
                        outline=self.cfg["theme"]["text_color"],
                        width=3
                    )
                
                val = self.grid[r][c]
                if val in self.entities:
                    cx = x1 + (self.t_size / 2)
                    cy = y1 + (self.t_size / 2)
                    # Strip any variation selector to keep glyph perfectly centered
                    sym = self.entities[val]["symbol"].replace("\ufe0f", "")
                    color = self.entities[val].get("decay_color", self.cfg["theme"]["text_color"])
                    self.plane.create_text(
                        cx, cy,
                        text=sym,
                        font=("Segoe UI Emoji", font_size),
                        fill=color
                    )

        if self.in_stasis:
            cw = self.plane.winfo_width() or (self.cols * self.t_size)
            ch = self.plane.winfo_height() or (self.rows * self.t_size)
            self.plane.create_rectangle(
                0, 0, cw, ch,
                fill=self.cfg["theme"]["bg_main"], stipple="gray50"
            )
            self.plane.create_text(
                cw / 2, ch / 2,
                text="⏳ STASIS LOCK ENGAGED ⏳",
                font=(self.cfg["theme"]["ui_font"], max(18, int(self.t_size * 0.3)), "bold"),
                fill=self.cfg["theme"]["text_color"]
            )

    def process_input_vector(self, event):
        if self.animating or self.in_stasis:
            return
            
        c = (event.x - self.offset_x) // self.t_size
        r = (event.y - self.offset_y) // self.t_size
        
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return
            
        if self.selected is None:
            self.selected = (r, c)
            self.refresh_display()
        else:
            r1, c1 = self.selected
            
            if (abs(r - r1) == 1 and c == c1) or (abs(c - c1) == 1 and r == r1):
                self.selected = None
                self.mutate_state(r1, c1, r, c)
            else:
                self.selected = (r, c)
                self.refresh_display()

    def mutate_state(self, r1, c1, r2, c2):
        self.animating = True
        
        
        self.grid[r1][c1], self.grid[r2][c2] = self.grid[r2][c2], self.grid[r1][c1]
        self.refresh_display()
        self.root.update()
        time.sleep(0.12)
        
        matches = self.detect_structural_patterns()
        if matches:
            self.process_organic_loop()
        else:
            
            self.grid[r1][c1], self.grid[r2][c2] = self.grid[r2][c2], self.grid[r1][c1]
            self.refresh_display()
            self.animating = False

    def detect_structural_patterns(self):
        detected_nodes = set()
        
        
        for r in range(self.rows):
            for c in range(self.cols - 2):
                if self.grid[r][c] != 0 and self.grid[r][c] == self.grid[r][c+1] == self.grid[r][c+2]:
                    detected_nodes.update([(r, c), (r, c+1), (r, c+2)])
                    
                   
        for c in range(self.cols):
            for r in range(self.rows - 2):
                if self.grid[r][c] != 0 and self.grid[r][c] == self.grid[r+1][c] == self.grid[r+2][c]:
                    detected_nodes.update([(r, c), (r+1, c), (r+2, c)])
                    
        return detected_nodes

    def process_organic_loop(self):
        loop_iteration = 0
        while True:
            matches = self.detect_structural_patterns()
            if not matches:
                break
                
            loop_iteration += 1
            self.score += len(matches) * self.match_value * loop_iteration
            self.cascades += 1
            
            self.score_readout.config(text=f"ENERGY: {self.score:06d}")
            self.cascade_readout.config(text=f"ITERATIONS: {self.cascades}")
            
          
            for (r, c) in matches:
                self.grid[r][c] = 0
                
            self.refresh_display()
            self.root.update()
            time.sleep(0.18)
            
           
            for c in range(self.cols):
                empty_pointer = self.rows - 1
                for r in range(self.rows - 1, -1, -1):
                    if self.grid[r][c] != 0:
                        if r != empty_pointer:
                            self.grid[empty_pointer][c] = self.grid[r][c]
                            self.grid[r][c] = 0
                        empty_pointer -= 1
                        
               
                for r in range(empty_pointer, -1, -1):
                    self.grid[r][c] = random.choice(list(self.entities.keys()))
                    
            self.refresh_display()
            self.root.update()
            time.sleep(0.18)
            
        self.animating = False

    def tick_stasis_clock(self):
        if self.in_stasis:
            return
        self.timer_readout.config(text=f"STASIS IN: {self.time_remaining:03d}")
        if self.time_remaining <= 0:
            self.enter_stasis()
            return
        self.time_remaining -= 1
        self.timer_id = self.root.after(1000, self.tick_stasis_clock)

    def enter_stasis(self):
        self.in_stasis = True
        self.selected = None
        self.refresh_display()

    def execute_core_reset(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.in_stasis = False
        self.animating = False
        self.selected = None
        self.score = 0
        self.cascades = 0
        self.time_remaining = self.stasis_seconds
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.ignite_grid()
        self.score_readout.config(text=f"ENERGY: {self.score:06d}")
        self.cascade_readout.config(text=f"ITERATIONS: {self.cascades}")
        self.refresh_display()
        self.tick_stasis_clock()

if __name__ == "__main__":
    runtime_root = tk.Tk()
    engine_instance = RicItTechEngine(runtime_root)
    runtime_root.mainloop()