from PIL import Image, ImageTk
import tkinter as tk
import subprocess
import platform
import os

app = tk.Tk()
app.title("NetBSD 10.0 - Desktop Environment")
app.geometry("1000x700")
app.configure(bg="#2a2233")

# --- ARKA PLAN ---
image_path = "netbsdwallpaper.png"
bg_photo = None
try:
    original_image = Image.open(image_path)
    resized_image = original_image.resize((1000, 660), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(resized_image)
except:
    pass

bg_label = tk.Label(app, image=bg_photo, bg="#2a2233")
bg_label.place(x=0, y=0, width=1000, height=660)

# --- NETBSD PANEL (GÖREV ÇUĞUĞU) ---
taskbar = tk.Frame(app, bg="#b0b0b0", height=40, relief="raised", bd=2)
taskbar.pack(side="bottom", fill="x")
taskbar.pack_propagate(False)

start_button = tk.Button(
    taskbar, text="NetBSD Menu", bg="#d6d6d6", fg="black",
    font=("Courier", 10, "bold"), relief="raised", bd=2, padx=10
)
start_button.pack(side="left", padx=5, pady=5)

clock_label = tk.Label(taskbar, text="NetBSD 10.0 (ttyE0)", bg="#b0b0b0", fg="black", font=("Courier", 10, "bold"))
clock_label.pack(side="right", padx=10)

# --- ORTAK İKONU YÜKLEME ---
try:
    icon_image = Image.open("foldericon.png").resize((32, 32), Image.Resampling.LANCZOS)
    shared_icon = ImageTk.PhotoImage(icon_image)
except:
    shared_icon = None


# --- UYGULAMA FONKSİYONLARI ---
def open_folder():
    os.system("xdg-open ~")


def open_calculator():
    calc_win = tk.Toplevel(app)
    calc_win.title("bc (Calculator)")
    calc_win.geometry("250x300")
    calc_win.configure(bg="#d6d6d6")

    entry = tk.Entry(calc_win, font=("Courier", 14), justify="right")
    entry.pack(fill="x", padx=10, pady=10)

    def click(val):
        entry.insert(tk.END, val)

    def calculate():
        try:
            res = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(res))
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "syntax error")

    buttons = [
        ('7', '8', '9', '/'),
        ('4', '5', '6', '*'),
        ('1', '2', '3', '-'),
        ('C', '0', '=', '+')
    ]

    for row in buttons:
        frame = tk.Frame(calc_win, bg="#d6d6d6")
        frame.pack(expand=True, fill="both")
        for char in row:
            if char == '=':
                btn = tk.Button(frame, text=char, font=("Courier", 12, "bold"), command=calculate, relief="raised",
                                bd=2)
            elif char == 'C':
                btn = tk.Button(frame, text=char, font=("Courier", 12, "bold"), command=lambda: entry.delete(0, tk.END),
                                relief="raised", bd=2)
            else:
                btn = tk.Button(frame, text=char, font=("Courier", 12, "bold"), command=lambda c=char: click(c),
                                relief="raised", bd=2)
            btn.pack(side="left", expand=True, fill="both", padx=1, pady=1)


def open_notepad():
    note_win = tk.Toplevel(app)
    note_win.title("vi / textedit")
    note_win.geometry("400x300")
    text_area = tk.Text(note_win, font=("Courier", 11), bg="#1e1e1e", fg="#00ff00", insertbackground="white")
    text_area.pack(expand=True, fill="both")


def open_terminal():
    term_win = tk.Toplevel(app)
    term_win.title("xterm - /bin/ksh")
    term_win.geometry("760x480")
    term_win.configure(bg="black")

    output_area = tk.Text(
        term_win, bg="black", fg="#33ff33", font=("Courier", 9),
        insertbackground="#33ff33", bd=0, highlightthickness=0, wrap="none"
    )
    output_area.pack(expand=True, fill="both", padx=8, pady=8)
    output_area.focus_set()

    # Renk etiketleri
    output_area.tag_config("orange", foreground="#ff6600")
    output_area.tag_config("white", foreground="#ffffff")
    output_area.tag_config("error", foreground="#ff4444")
    output_area.tag_config("prompt", foreground="#ff6600")

    current_dir = [os.path.expanduser("~")]

    def get_prompt():
        home = os.path.expanduser("~")
        path_display = current_dir[0].replace(home, "~", 1)
        return f"netbsd:{path_display}$ "

    def write_prompt():
        output_area.insert(tk.END, get_prompt(), "prompt")
        output_area.mark_set("input_start", "end-1c")
        # İŞTE ÇÖZÜM: İşaretin yazıyla birlikte kaymasını engeller
        output_area.mark_gravity("input_start", "left")
        output_area.mark_set("insert", tk.END)
        output_area.see(tk.END)

    output_area.insert(tk.END,
                       "NetBSD 10.0 (GENERIC) #0: Sat Nov 28 2026\nType 'fastfetch' for system info or 'help' for commands.\n\n")
    write_prompt()

    def prevent_edit(event):
        if output_area.compare("insert", "<", "input_start"):
            output_area.mark_set("insert", "end")
        if event.keysym == "BackSpace":
            if output_area.compare("insert", "<=", "input_start"):
                return "break"

    def on_return(event):
        cmd = output_area.get("input_start", "end-1c").strip()
        output_area.insert(tk.END, "\n")

        if cmd == "clear":
            output_area.delete("1.0", tk.END)
            write_prompt()
            return "break"
        elif cmd == "exit":
            term_win.destroy()
            return "break"
        elif cmd in ("fastfetch", "neofetch"):
            logo = [
                r"                                              __,gnnnOCCCCCOObaau,_     ",
                r"                _._                    __,gnnCCCCCCCCOPF\"''        ~   ",
                r"               (N\XCbngg,._____.,gnnndCCCCCCCCCCCCF\"___,,,,___         ",
                r"                \N\XCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCOOOOPYvv.     ",
                r"                 \N\XCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCPF\"''              ",
                r"                  \N\XCCCCCCCCCCCCCCCCCCCCCCCCCOF\"'                    ",
                r"                   \N\XCCCCCCCCCCCCCCCCCCCCOF\"'                        ",
                r"                    \N\XCCCCCCCCCCCCCCCPF\"'                            ",
                r"                     \N\\\"PCOCCCOCCFP\"\"                                 ",
                r"                      \N\                                               ",
                r"                       \N\                                               --- ",
                r"  qnnnn.     qnnnnr     \N\       qgggaagge,     ,spsqs,  qgggaaagga,.  | R |",
                r"    NNNNL     \"NN                  BBB   \"BBb   ;SS   \"Ss  DDD    \"VDDm  --- ",
                r"    NNVNNb,    NN           ,t     BBB    IBP   SSk,    \"  DDD      \"DDb     ",
                r"    NN \"VNNp,  NN  .epqe, zttttz   BBBgggdBP'   \"SSSSp,    DDD       YDD     ",
                r"    NN   \"VNNp,NN eEY__YA   TT     BBB\"\"\"\"GBm,    \"SSSSR   DDD       ADD     ",
                r"    NN     \"VNbNN EEF\"\"\"\"'  TT     BBB     BBB       \"YSL  DDD      .DDP     ",
                r"    NN       \"YNN VEL    ,  TT     BBB    _BBP s,     ISF  DDD     ,DDD'     ",
                r"  adNNbe      \"NN \"VEggdF   ttgt  dBBBaaadBBF'  YSgggdSP' dDDDaaadCDF\"      ",
                r"                                                                             ",
                r"                                \NN\                                         ",
                r"                                 \NN\                                        ",
                r"                                  \NNA.                                      ",
                r"                                   \NNA,                                     ",
                r"                                    \NNN,                                    ",
                r"                                     \NNN\                                   ",
                r"                                      \NNN\                                  ",
                r"                                       \NNNA                                 "
            ]
            info = [
                "berat@netbsd",
                "------------",
                "OS: NetBSD 10.0 (amd64)",
                f"Host: {platform.node()}",
                "Kernel: NetBSD 10.0_STABLE",
                "Shell: /bin/ksh",
                "DE: NetBSD CDE/Tkinter",
                "WM: NetBSD-WM",
                "Terminal: xterm",
                f"CPU: {platform.processor() or 'x86_64 Generic'}",
                "Memory: 1024 MiB / 8192 MiB"
            ]
            for i in range(max(len(logo), len(info))):
                l_part = logo[i] if i < len(logo) else " " * 77
                i_part = info[i] if i < len(info) else ""
                output_area.insert(tk.END, l_part + f"  {i_part}\n", "orange")
            output_area.insert(tk.END, "\n")
        elif cmd == "help":
            output_area.insert(tk.END,
                               "Available commands: cd, cp, mv, rm, mkdir, ls, pwd, cat, fastfetch, clear, exit\n",
                               "white")
        elif cmd == "cd" or cmd.startswith("cd "):
            target = "~" if cmd == "cd" else cmd[3:].strip()
            new_path = os.path.abspath(os.path.join(current_dir[0], os.path.expanduser(target)))
            if os.path.isdir(new_path):
                current_dir[0] = new_path
            else:
                output_area.insert(tk.END, f"ksh: cd: {target}: No such file or directory\n", "error")
        elif cmd != "":
            try:
                result = subprocess.run(
                    cmd, shell=True, cwd=current_dir[0],
                    capture_output=True, text=True, timeout=5
                )
                if result.stdout:
                    output_area.insert(tk.END, result.stdout)
                if result.stderr:
                    output_area.insert(tk.END, result.stderr, "error")
            except Exception as e:
                output_area.insert(tk.END, f"Error: {e}\n", "error")

        write_prompt()
        return "break"

    output_area.bind("<Key>", prevent_edit)
    output_area.bind("<Return>", on_return)
    output_area.bind("<Button-1>", lambda e: output_area.mark_set("insert", "end"))


# --- SÜRÜKLEME VE SAĞ TIK MENÜSÜ ---
def make_desktop_icon(widget, open_command, app_name):
    drag_data = {"x": 0, "y": 0, "moved": False}

    def on_start(event):
        drag_data["x"] = event.x
        drag_data["y"] = event.y
        drag_data["moved"] = False

    def on_motion(event):
        dx = event.x - drag_data["x"]
        dy = event.y - drag_data["y"]
        if abs(dx) > 2 or abs(dy) > 2:
            drag_data["moved"] = True

        new_x = widget.winfo_x() + dx
        new_y = widget.winfo_y() + dy
        widget.place(x=new_x, y=new_y)

    def on_release(event):
        if not drag_data["moved"]:
            open_command()

    def show_context_menu(event):
        menu = tk.Menu(app, tearoff=0, bg="#d6d6d6", fg="black")
        menu.add_command(label=f"Execute: {app_name}", command=open_command)
        menu.add_separator()
        menu.add_command(label="Properties", command=lambda: print(f"{app_name} info"))
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    widget.bind("<Button-1>", on_start)
    widget.bind("<B1-Motion>", on_motion)
    widget.bind("<ButtonRelease-1>", on_release)
    widget.bind("<Button-3>", show_context_menu)


# --- MASAÜSTÜ KISAYOLLARI (Eşit Boyut: width=95, height=75) ---
apps_data = [
    ("root_dir", 40, 40, open_folder),
    ("calculator", 40, 130, open_calculator),
    ("text_editor", 40, 220, open_notepad),
    ("terminal", 40, 310, open_terminal)
]

for name, x_pos, y_pos, cmd in apps_data:
    btn = tk.Button(
        app, text=name, image=shared_icon, compound="top",
        bg="#3b3b3b", fg="white", font=("Courier", 9), relief="raised", bd=2,
        activebackground="#555555", activeforeground="white"
    )
    if shared_icon:
        btn.image = shared_icon
    btn.place(x=x_pos, y=y_pos, width=95, height=75)
    make_desktop_icon(btn, cmd, name)

app.mainloop()
