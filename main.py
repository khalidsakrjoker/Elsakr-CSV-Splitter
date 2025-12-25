"""
🦅 Elsakr CSV Splitter & Merger
A premium desktop tool for CSV file manipulation.
Built with Python, Tkinter, and Pandas.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
import sys
import math
from PIL import Image, ImageTk

# --- UI Components ---

class Colors:
    BG_DARK = "#0a0a0f"
    BG_CARD = "#151520"
    BG_CARD_HOVER = "#1d1d2e"
    BG_INPUT = "#1a1a2e"
    
    PRIMARY = "#8b5cf6"
    PRIMARY_HOVER = "#a78bfa"
    SECONDARY = "#6366f1"
    
    SUCCESS = "#10b981"
    WARNING = "#f59e0b"
    ERROR = "#ef4444"
    
    TEXT_PRIMARY = "#ffffff"
    TEXT_SECONDARY = "#a1a1aa"
    TEXT_MUTED = "#71717a"
    
    BORDER = "#27272a"
    BORDER_FOCUS = "#8b5cf6"

class PremiumButton(tk.Canvas):
    def __init__(self, parent, text, command=None, width=200, height=45, 
                 primary=True, color=None, **kwargs):
        super().__init__(parent, width=width, height=height, 
                        bg=Colors.BG_CARD, highlightthickness=0, **kwargs)
        
        self.command = command
        self.text = text
        self.width = width
        self.height = height
        self.primary = primary
        self.color = color or (Colors.PRIMARY if primary else Colors.BG_INPUT)
        self.hover_color = Colors.PRIMARY_HOVER if primary else Colors.BG_CARD_HOVER
        
        self.draw_button(self.color)
        
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)
    
    def draw_button(self, bg_color):
        self.delete("all")
        r = 10
        self.create_rounded_rect(2, 2, self.width-2, self.height-2, r, fill=bg_color, outline="")
        self.create_text(self.width//2, self.height//2, text=self.text,
                        fill=Colors.TEXT_PRIMARY, font=("Segoe UI Semibold", 11))
    
    def create_rounded_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [
            x1+r, y1, x2-r, y1, x2, y1, x2, y1+r,
            x2, y2-r, x2, y2, x2-r, y2, x1+r, y2,
            x1, y2, x1, y2-r, x1, y1+r, x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)
    
    def on_enter(self, e):
        self.draw_button(self.hover_color)
        self.config(cursor="hand2")
    
    def on_leave(self, e):
        self.draw_button(self.color)
    
    def on_click(self, e):
        if self.command:
            self.command()

class PremiumCard(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=Colors.BG_CARD, **kwargs)

# --- Main Application ---

class CSVToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Elsakr CSV Splitter & Merger")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        self.root.configure(bg=Colors.BG_DARK)
        
        self.input_file = None
        self.merge_files = []
        
        self.set_window_icon()
        self.load_logo()
        self.setup_styles()
        self.create_layout()
    
    def resource_path(self, relative_path):
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_path, relative_path)
    
    def set_window_icon(self):
        try:
            icon_path = self.resource_path(os.path.join("assets", "fav.ico"))
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"Icon Error: {e}")
    
    def load_logo(self):
        self.logo_photo = None
        try:
            logo_path = self.resource_path(os.path.join("assets", "Sakr-logo.png"))
            if os.path.exists(logo_path):
                logo = Image.open(logo_path)
                logo.thumbnail((40, 40), Image.Resampling.LANCZOS)
                self.logo_photo = ImageTk.PhotoImage(logo)
        except Exception as e:
            print(f"Logo Error: {e}")
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure(".", 
            background=Colors.BG_DARK, 
            foreground=Colors.TEXT_PRIMARY,
            fieldbackground=Colors.BG_INPUT,
            borderwidth=0
        )
        
        style.configure("TNotebook", background=Colors.BG_DARK, borderwidth=0)
        style.configure("TNotebook.Tab", 
            background=Colors.BG_CARD, 
            foreground=Colors.TEXT_SECONDARY,
            padding=[20, 10],
            font=('Segoe UI Semibold', 10)
        )
        style.map("TNotebook.Tab",
            background=[("selected", Colors.PRIMARY)],
            foreground=[("selected", Colors.TEXT_PRIMARY)]
        )
        
        style.configure("TLabel", background=Colors.BG_DARK, foreground=Colors.TEXT_PRIMARY)
        style.configure("Card.TLabel", background=Colors.BG_CARD, foreground=Colors.TEXT_PRIMARY)
        
        style.configure("TEntry",
            fieldbackground=Colors.BG_INPUT,
            foreground=Colors.TEXT_PRIMARY,
            insertcolor=Colors.TEXT_PRIMARY,
            padding=10
        )
        
        style.configure("Horizontal.TProgressbar",
            troughcolor=Colors.BG_INPUT,
            background=Colors.PRIMARY,
            borderwidth=0,
            thickness=12
        )
    
    def create_layout(self):
        # Header
        header = tk.Frame(self.root, bg=Colors.BG_DARK, height=70)
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        if self.logo_photo:
            logo_lbl = tk.Label(header, image=self.logo_photo, bg=Colors.BG_DARK)
            logo_lbl.pack(side="left", padx=(0, 10))
        
        title = tk.Label(header, text="Elsakr", font=("Segoe UI Bold", 22), 
                        bg=Colors.BG_DARK, fg=Colors.TEXT_PRIMARY)
        title.pack(side="left")
        
        subtitle = tk.Label(header, text="CSV Splitter & Merger", font=("Segoe UI", 14),
                           bg=Colors.BG_DARK, fg=Colors.PRIMARY)
        subtitle.pack(side="left", padx=10, pady=(5, 0))
        
        # Main Content
        main = PremiumCard(self.root)
        main.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Notebook (Tabs)
        self.notebook = ttk.Notebook(main)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Split Tab
        self.split_frame = tk.Frame(self.notebook, bg=Colors.BG_CARD)
        self.notebook.add(self.split_frame, text="  ✂️ Split CSV  ")
        self.create_split_tab()
        
        # Merge Tab
        self.merge_frame = tk.Frame(self.notebook, bg=Colors.BG_CARD)
        self.notebook.add(self.merge_frame, text="  🔗 Merge CSVs  ")
        self.create_merge_tab()
    
    def create_split_tab(self):
        frame = self.split_frame
        
        # Input Section
        input_section = tk.Frame(frame, bg=Colors.BG_CARD)
        input_section.pack(fill="x", padx=20, pady=20)
        
        tk.Label(input_section, text="Input CSV File:", font=("Segoe UI Semibold", 11),
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY).pack(anchor="w")
        
        file_row = tk.Frame(input_section, bg=Colors.BG_CARD)
        file_row.pack(fill="x", pady=(5, 15))
        
        self.split_input_var = tk.StringVar()
        self.split_input_entry = tk.Entry(file_row, textvariable=self.split_input_var,
                                         font=("Segoe UI", 10), bg=Colors.BG_INPUT,
                                         fg=Colors.TEXT_PRIMARY, insertbackground=Colors.TEXT_PRIMARY,
                                         relief="flat", width=60)
        self.split_input_entry.pack(side="left", ipady=8, padx=(0, 10))
        
        PremiumButton(file_row, "Browse", command=self.browse_split_file, 
                     width=100, height=38, primary=False).pack(side="left")
        
        # Rows per file
        tk.Label(input_section, text="Rows per output file:", font=("Segoe UI Semibold", 11),
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY).pack(anchor="w", pady=(10, 0))
        
        self.rows_var = tk.StringVar(value="1000")
        rows_entry = tk.Entry(input_section, textvariable=self.rows_var,
                             font=("Segoe UI", 10), bg=Colors.BG_INPUT,
                             fg=Colors.TEXT_PRIMARY, insertbackground=Colors.TEXT_PRIMARY,
                             relief="flat", width=15)
        rows_entry.pack(anchor="w", ipady=8, pady=(5, 15))
        
        # Output folder
        tk.Label(input_section, text="Output Folder:", font=("Segoe UI Semibold", 11),
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY).pack(anchor="w")
        
        output_row = tk.Frame(input_section, bg=Colors.BG_CARD)
        output_row.pack(fill="x", pady=(5, 15))
        
        self.split_output_var = tk.StringVar()
        self.split_output_entry = tk.Entry(output_row, textvariable=self.split_output_var,
                                          font=("Segoe UI", 10), bg=Colors.BG_INPUT,
                                          fg=Colors.TEXT_PRIMARY, insertbackground=Colors.TEXT_PRIMARY,
                                          relief="flat", width=60)
        self.split_output_entry.pack(side="left", ipady=8, padx=(0, 10))
        
        PremiumButton(output_row, "Choose", command=self.browse_split_output, 
                     width=100, height=38, primary=False).pack(side="left")
        
        # Action Button
        PremiumButton(input_section, "✂️ Split Now", command=self.do_split,
                     width=180, height=48).pack(anchor="w", pady=(10, 0))
        
        # Progress
        self.split_progress = ttk.Progressbar(frame, style="Horizontal.TProgressbar", length=400)
        self.split_progress.pack(padx=20, pady=(10, 5), anchor="w")
        
        self.split_status = tk.Label(frame, text="", font=("Segoe UI", 10),
                                    bg=Colors.BG_CARD, fg=Colors.TEXT_SECONDARY)
        self.split_status.pack(padx=20, anchor="w")
        
        # Results
        self.split_results = tk.Text(frame, height=8, bg=Colors.BG_INPUT, fg=Colors.TEXT_PRIMARY,
                                    font=("Consolas", 10), relief="flat", state="disabled")
        self.split_results.pack(fill="x", padx=20, pady=(15, 20))
    
    def create_merge_tab(self):
        frame = self.merge_frame
        
        # Files Section
        files_section = tk.Frame(frame, bg=Colors.BG_CARD)
        files_section.pack(fill="x", padx=20, pady=20)
        
        tk.Label(files_section, text="CSV Files to Merge:", font=("Segoe UI Semibold", 11),
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY).pack(anchor="w")
        
        self.merge_listbox = tk.Listbox(files_section, height=6, bg=Colors.BG_INPUT,
                                        fg=Colors.TEXT_PRIMARY, font=("Consolas", 10),
                                        selectbackground=Colors.PRIMARY, relief="flat")
        self.merge_listbox.pack(fill="x", pady=(5, 10))
        
        btn_row = tk.Frame(files_section, bg=Colors.BG_CARD)
        btn_row.pack(anchor="w")
        
        PremiumButton(btn_row, "Add Files", command=self.add_merge_files,
                     width=120, height=38, primary=False).pack(side="left", padx=(0, 10))
        
        PremiumButton(btn_row, "Clear All", command=self.clear_merge_files,
                     width=120, height=38, primary=False).pack(side="left")
        
        # Output file
        tk.Label(files_section, text="Output File:", font=("Segoe UI Semibold", 11),
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY).pack(anchor="w", pady=(20, 0))
        
        output_row = tk.Frame(files_section, bg=Colors.BG_CARD)
        output_row.pack(fill="x", pady=(5, 15))
        
        self.merge_output_var = tk.StringVar()
        self.merge_output_entry = tk.Entry(output_row, textvariable=self.merge_output_var,
                                          font=("Segoe UI", 10), bg=Colors.BG_INPUT,
                                          fg=Colors.TEXT_PRIMARY, insertbackground=Colors.TEXT_PRIMARY,
                                          relief="flat", width=60)
        self.merge_output_entry.pack(side="left", ipady=8, padx=(0, 10))
        
        PremiumButton(output_row, "Save As", command=self.browse_merge_output,
                     width=100, height=38, primary=False).pack(side="left")
        
        # Action Button
        PremiumButton(files_section, "🔗 Merge Now", command=self.do_merge,
                     width=180, height=48).pack(anchor="w", pady=(10, 0))
        
        # Progress
        self.merge_progress = ttk.Progressbar(frame, style="Horizontal.TProgressbar", length=400)
        self.merge_progress.pack(padx=20, pady=(10, 5), anchor="w")
        
        self.merge_status = tk.Label(frame, text="", font=("Segoe UI", 10),
                                    bg=Colors.BG_CARD, fg=Colors.TEXT_SECONDARY)
        self.merge_status.pack(padx=20, anchor="w")
    
    # --- Actions ---
    
    def browse_split_file(self):
        file = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if file:
            self.split_input_var.set(file)
            # Auto-set output folder
            self.split_output_var.set(os.path.dirname(file))
    
    def browse_split_output(self):
        folder = filedialog.askdirectory()
        if folder:
            self.split_output_var.set(folder)
    
    def add_merge_files(self):
        files = filedialog.askopenfilenames(filetypes=[("CSV Files", "*.csv")])
        for f in files:
            if f not in self.merge_files:
                self.merge_files.append(f)
                self.merge_listbox.insert(tk.END, os.path.basename(f))
    
    def clear_merge_files(self):
        self.merge_files = []
        self.merge_listbox.delete(0, tk.END)
    
    def browse_merge_output(self):
        file = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV Files", "*.csv")])
        if file:
            self.merge_output_var.set(file)
    
    def do_split(self):
        input_file = self.split_input_var.get()
        output_folder = self.split_output_var.get()
        
        try:
            rows_per_file = int(self.rows_var.get())
        except ValueError:
            messagebox.showerror("Error", "Rows per file must be a number.")
            return
        
        if not input_file or not os.path.exists(input_file):
            messagebox.showerror("Error", "Please select a valid input CSV file.")
            return
        
        if not output_folder or not os.path.isdir(output_folder):
            messagebox.showerror("Error", "Please select a valid output folder.")
            return
        
        try:
            self.split_status.config(text="Reading CSV...")
            self.root.update()
            
            df = pd.read_csv(input_file)
            total_rows = len(df)
            num_files = math.ceil(total_rows / rows_per_file)
            
            base_name = os.path.splitext(os.path.basename(input_file))[0]
            generated_files = []
            
            for i in range(num_files):
                start = i * rows_per_file
                end = min((i + 1) * rows_per_file, total_rows)
                chunk = df.iloc[start:end]
                
                output_file = os.path.join(output_folder, f"{base_name}_part{i+1}.csv")
                chunk.to_csv(output_file, index=False)
                generated_files.append(output_file)
                
                progress = ((i + 1) / num_files) * 100
                self.split_progress['value'] = progress
                self.split_status.config(text=f"Processing: {i+1}/{num_files} files...")
                self.root.update()
            
            self.split_status.config(text=f"✅ Done! Created {num_files} files.")
            
            # Show results
            self.split_results.config(state="normal")
            self.split_results.delete(1.0, tk.END)
            self.split_results.insert(tk.END, f"Generated {num_files} files:\n\n")
            for f in generated_files:
                self.split_results.insert(tk.END, f"  • {os.path.basename(f)}\n")
            self.split_results.config(state="disabled")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to split CSV:\n{str(e)}")
            self.split_status.config(text="")
    
    def do_merge(self):
        if len(self.merge_files) < 2:
            messagebox.showerror("Error", "Please add at least 2 CSV files to merge.")
            return
        
        output_file = self.merge_output_var.get()
        if not output_file:
            messagebox.showerror("Error", "Please specify an output file.")
            return
        
        try:
            self.merge_status.config(text="Merging files...")
            self.root.update()
            
            dfs = []
            total = len(self.merge_files)
            
            for i, f in enumerate(self.merge_files):
                df = pd.read_csv(f)
                dfs.append(df)
                
                progress = ((i + 1) / total) * 100
                self.merge_progress['value'] = progress
                self.merge_status.config(text=f"Reading: {i+1}/{total} files...")
                self.root.update()
            
            merged = pd.concat(dfs, ignore_index=True)
            merged.to_csv(output_file, index=False)
            
            self.merge_status.config(text=f"✅ Done! Merged {total} files → {len(merged)} rows.")
            messagebox.showinfo("Success", f"Merged {total} files into:\n{output_file}\n\nTotal rows: {len(merged)}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to merge CSVs:\n{str(e)}")
            self.merge_status.config(text="")


# --- Entry Point ---

if __name__ == "__main__":
    root = tk.Tk()
    app = CSVToolApp(root)
    root.mainloop()
