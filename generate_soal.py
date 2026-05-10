import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import random
import math

class MathProblemGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Generator Soal Pertidaksamaan Linear")
        
        # Set window size
        self.root.geometry("850x600")
        
        # Frame for controls
        control_frame = ttk.Frame(root, padding=15)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        # Frame for plot
        self.plot_frame = ttk.Frame(root)
        self.plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Variables
        self.y1_var = tk.IntVar(value=6)
        self.x1_var = tk.IntVar(value=6)
        self.y2_var = tk.IntVar(value=8)
        self.x2_var = tk.IntVar(value=4)
        
        # Input UI
        ttk.Label(control_frame, text="Garis 1", font=('Arial', 11, 'bold')).pack(pady=(0,5))
        
        f1 = ttk.Frame(control_frame)
        f1.pack(fill=tk.X, pady=2)
        ttk.Label(f1, text="Titik Potong Y (atas):").pack(side=tk.LEFT)
        ttk.Entry(f1, textvariable=self.y1_var, width=5).pack(side=tk.RIGHT)
        
        f2 = ttk.Frame(control_frame)
        f2.pack(fill=tk.X, pady=2)
        ttk.Label(f2, text="Titik Potong X (bawah):").pack(side=tk.LEFT)
        ttk.Entry(f2, textvariable=self.x1_var, width=5).pack(side=tk.RIGHT)
        
        ttk.Label(control_frame, text="Garis 2", font=('Arial', 11, 'bold')).pack(pady=(15,5))
        
        f3 = ttk.Frame(control_frame)
        f3.pack(fill=tk.X, pady=2)
        ttk.Label(f3, text="Titik Potong Y (atas):").pack(side=tk.LEFT)
        ttk.Entry(f3, textvariable=self.y2_var, width=5).pack(side=tk.RIGHT)
        
        f4 = ttk.Frame(control_frame)
        f4.pack(fill=tk.X, pady=2)
        ttk.Label(f4, text="Titik Potong X (bawah):").pack(side=tk.LEFT)
        ttk.Entry(f4, textvariable=self.x2_var, width=5).pack(side=tk.RIGHT)
        
        # Buttons
        ttk.Button(control_frame, text="Update Gambar", command=self.update_plot).pack(pady=(20, 5), fill=tk.X)
        ttk.Button(control_frame, text="Acak Otomatis (Random)", command=self.randomize).pack(pady=5, fill=tk.X)
        ttk.Button(control_frame, text="Simpan Soal (.png)", command=self.save_image).pack(pady=5, fill=tk.X)
        
        # Output Text
        ttk.Label(control_frame, text="Kunci Jawaban:\n(Sistem Pertidaksamaan)", font=('Arial', 11, 'bold')).pack(pady=(20,5))
        self.answer_text = tk.Text(control_frame, height=6, width=25, font=('Consolas', 12))
        self.answer_text.pack()
        
        # Plot figure
        self.fig, self.ax = plt.subplots(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.update_plot()
        
    def simplify_equation(self, a, b):
        c = a * b
        gcd = math.gcd(math.gcd(a, b), c)
        a_simp = a // gcd
        b_simp = b // gcd
        c_simp = c // gcd
        
        a_str = f"{a_simp}x" if a_simp > 1 else "x"
        b_str = f"{b_simp}y" if b_simp > 1 else "y"
        
        return f"{a_str} + {b_str} <= {c_simp}"
        
    def randomize(self):
        c = random.randint(5, 12)
        d = random.randint(3, 8)
        
        a = random.randint(3, c - 1)
        b = random.randint(d + 1, 12)
        
        if random.choice([True, False]):
            a, c = c, a
            b, d = d, b
            
        self.y1_var.set(a)
        self.x1_var.set(b)
        self.y2_var.set(c)
        self.x2_var.set(d)
        
        self.update_plot()
        
    def update_plot(self):
        try:
            a = self.y1_var.get()
            b = self.x1_var.get()
            c = self.y2_var.get()
            d = self.x2_var.get()
        except tk.TclError:
            messagebox.showerror("Error", "Masukkan angka yang valid!")
            return
            
        self.ax.clear()
        
        max_x = max(b, d) + 2
        max_y = max(a, c) + 2
        
        self.ax.set_xlim(-1, max_x)
        self.ax.set_ylim(-1, max_y)
        
        self.ax.spines['left'].set_position('zero')
        self.ax.spines['bottom'].set_position('zero')
        self.ax.spines['right'].set_color('none')
        self.ax.spines['top'].set_color('none')
        
        x = np.linspace(-1, max_x, 200)
        
        y1 = a - (a/b)*x
        self.ax.plot(x, y1, 'k-', linewidth=2)
        
        y2 = c - (c/d)*x
        self.ax.plot(x, y2, 'k-', linewidth=2)
        
        denom = (c/d) - (a/b)
        if denom != 0:
            ix = (c - a) / denom
            iy = a - (a/b)*ix
            # Check if lines intersect in Q1 appropriately
            if 0 < ix < min(b, d) and 0 < iy < min(a, c):
                polygon_x = [0, min(b, d), ix, 0]
                polygon_y = [0, 0, iy, min(a, c)]
                self.ax.fill(polygon_x, polygon_y, color='#add8e6', alpha=0.8)
                self.ax.plot(ix, iy, 'ko', markersize=5)
                self.ax.text(ix/2, iy/2.5, 'Daerah\nDiarsir', fontsize=11, fontweight='bold', ha='center', color='black')
        
        self.ax.text(max_x - 0.5, -0.5, 'X', fontsize=12, fontweight='bold')
        self.ax.text(-0.5, max_y - 0.5, 'Y', fontsize=12, fontweight='bold')
        
        for pt in [(0,a), (b,0), (0,c), (d,0)]:
            self.ax.plot(pt[0], pt[1], 'ko', markersize=5)
            
        self.ax.text(-0.4, a+0.2, str(a), fontsize=12)
        self.ax.text(b+0.1, -0.6, str(b), fontsize=12)
        self.ax.text(-0.4, c+0.2, str(c), fontsize=12)
        self.ax.text(d+0.1, -0.6, str(d), fontsize=12)
        self.ax.text(-0.4, -0.4, '0', fontsize=12)
        
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        
        self.ax.set_title("Soal Pertidaksamaan Linear", pad=20, fontsize=14, fontweight='bold')
        
        self.canvas.draw()
        
        self.answer_text.delete('1.0', tk.END)
        
        # Sort equations so the text output is consistent
        if a > c:
            eq1 = self.simplify_equation(a, b)
            eq2 = self.simplify_equation(c, d)
        else:
            eq1 = self.simplify_equation(c, d)
            eq2 = self.simplify_equation(a, b)
            
        ans = f"{eq1}\n{eq2}\nx >= 0\ny >= 0"
        self.answer_text.insert(tk.END, ans)
        
    def save_image(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
            title="Simpan Gambar Soal",
            initialfile="soal_pertidaksamaan_baru.png"
        )
        if file_path:
            self.fig.savefig(file_path, dpi=300, bbox_inches='tight')
            messagebox.showinfo("Sukses", f"Gambar berhasil disimpan di:\n{file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MathProblemGeneratorApp(root)
    root.mainloop()
