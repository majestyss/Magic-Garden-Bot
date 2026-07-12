import pyautogui
import time
import threading
import customtkinter as ctk
import keyboard
from PIL import Image, ImageTk  # 🛑 TAMBAHAN ImageTk BUAT ICON WINDOW 🛑

pyautogui.PAUSE = 0.2
bot_berjalan = False

# =======================================================================
# SETUP TEMA CUSTOMTKINTER
# =======================================================================
ctk.set_appearance_mode("dark")  
ctk.set_default_color_theme("blue") 

# =======================================================================
# DAFTAR DATABASE ITEM
# =======================================================================
daftar_seed = [
    'carrot.png', 'cabbage.png', 'strawberry.png', 'aloe.png',
    'beet.png', 'fava.png', 'blueberry.png', 'apple.png',
    'tulip.png', 'tomato.png', 'daffodil.png', 'corn.png',
    'watermelon.png', 'echeveria.png', 'pumkin.png', 'pear.png',
    'gentian.png', 'coconut.png', 'banana.png', 'lily.png',
    'camelia.png', 'peach.png', 'burrotail.png', 'mushroom.png',
    'cactus.png', 'bamboo.png', 'violetcort.png', 'chrysanthemum.png',
    'grape.png', 'pepper.png', 'lemon.png', 'passionfruit.png',
    'dragonfruit.png', 'cacao.png', 'lychee.png', 'sunflower.png'
]

daftar_tool = ['wateringcan.png', 'pot.png']
daftar_item_lengkap = daftar_seed + daftar_tool

# =======================================================================
# COLOR PALETTE & FONTS
# =======================================================================
C = {
    'bg':        '#0d1117',   
    'surface':   '#161b22',   
    'border':    '#30363d',   
    'accent':    '#58a6ff',   
    'green':     '#3fb950',   
    'red':       '#f85149',   
    'yellow':    '#d29922',   
    'purple':    '#bc8cff',   
    'text':      '#e6edf3',   
    'muted':     '#7d8590',   
    'header_bg': '#1c2128',   
    'btn_idle':  '#21262d',   
}

F = {
    'mono':  ('Consolas', 11),
    'mono_b':('Consolas', 12, 'bold'),
    'ui':    ('Segoe UI', 12),
    'ui_b':  ('Segoe UI', 12, 'bold'),
    'ui_sm': ('Segoe UI', 11),
    'h1':    ('Segoe UI', 18, 'bold'),
    'tag':   ('Segoe UI', 10, 'bold'),
    'stat':  ('Consolas', 22, 'bold'),
    'stat_s':('Consolas', 14, 'bold'),
}

# =======================================================================
# SHARED STATE FOR UI UPDATES
# =======================================================================
ui_state = {
    'current_loop': 0,
    'target_loop':  1,
    'is_unlimited': False,
    'start_time': None,
}

# =======================================================================
# UI UPDATE FUNCTIONS
# =======================================================================
def start_pulse_animation():
    progress_bar.configure(mode="indeterminate")
    progress_bar.start()

def stop_pulse_animation():
    progress_bar.stop()
    progress_bar.configure(mode="determinate")
    progress_bar.set(0)
    pct_label.configure(text="0%", text_color=C['muted'])

def update_loop_progress():
    if ui_state['is_unlimited'] or ui_state['target_loop'] == 0:
        pct_label.configure(text="∞%", text_color=C['accent'])
        return
    ratio = min(ui_state['current_loop'] / ui_state['target_loop'], 1.0)
    progress_bar.configure(mode="determinate")
    progress_bar.set(ratio)
    pct = int(ratio * 100)
    color = C['green'] if pct < 100 else C['accent']
    pct_label.configure(text=f"{pct}%", text_color=color)

def update_step_progress(step, total_steps=6):
    ratio = min(step / total_steps, 1.0)
    pct = int(ratio * 100)
    progress_bar.configure(mode="determinate")
    progress_bar.set(ratio)
    color = C['green'] if pct < 100 else C['accent']
    pct_label.configure(text=f"{pct}%", text_color=color)

def update_elapsed_time():
    if ui_state['start_time'] and bot_berjalan:
        elapsed = int(time.time() - ui_state['start_time'])
        m, s = divmod(elapsed, 60)
        elapsed_label.configure(text=f"{m:02d}:{s:02d}")
        root.after(1000, update_elapsed_time)

def ui_set_status(text, color):
    status_dot.configure(text_color=color)
    status_text.configure(text=text, text_color=color)

def ui_set_stage(text):
    stage_label.configure(text=text)

def ui_set_loop_counter(current, total):
    if ui_state['is_unlimited']:
        loop_val_label.configure(text=str(current))
        loop_sub_label.configure(text="loops  ∞")
    else:
        loop_val_label.configure(text=str(current))
        loop_sub_label.configure(text=f"/ {total} loops")

# =======================================================================
# BOT EXECUTION
# =======================================================================
def eksekusi_bot():
    global bot_berjalan

    seed_pilihan = [item for item in daftar_seed if checkbox_vars[item].get()]
    tool_pilihan = [item for item in daftar_tool if checkbox_vars[item].get()]

    is_unlimited = unlimited_var.get()
    target_loop = 1

    if not is_unlimited:
        try:
            target_loop = int(entry_loop.get())
            if target_loop <= 0: target_loop = 1
        except ValueError:
            target_loop = 1

    ui_state['target_loop']  = target_loop
    ui_state['is_unlimited'] = is_unlimited
    ui_state['start_time']   = time.time()
    root.after(0, update_elapsed_time)

    print("\n[⏳] Bot dimulai dalam 3 detik... Klik jendela game-nya!")
    root.after(0, lambda: ui_set_stage("⏳  Starting in 3 seconds..."))
    time.sleep(3)

    loop_ke = 0
    gambar_tombol = 'koin_hijau.png'
    screen_w, screen_h = pyautogui.size()

    while bot_berjalan:
        if not is_unlimited and loop_ke >= target_loop:
            break

        loop_ke += 1
        ui_state['current_loop'] = loop_ke
        root.after(0, lambda: progress_bar.set(0))
        root.after(0, lambda: pct_label.configure(text="0%", text_color=C['muted']))
        root.after(0, lambda l=loop_ke, t=target_loop: ui_set_loop_counter(l, t))

        print(f"\n========================================")
        print(f"🔄 LOOP #{loop_ke}...")
        print(f"========================================")

        # STAGE 1
        if not bot_berjalan: return
        root.after(0, lambda: update_step_progress(1))
        root.after(0, lambda: ui_set_stage("Stage 1 — Navigating to Seed Shop"))
        try:
            pos_otw = pyautogui.locateCenterOnScreen('otw_shop.png', confidence=0.85)
            pyautogui.moveTo(pos_otw.x, pos_otw.y, duration=0.3)
            pyautogui.click()
        except Exception:
            pass

        while bot_berjalan:
            try:
                pos_open_seed = pyautogui.locateCenterOnScreen('open_seed.png', confidence=0.85)
                pyautogui.moveTo(pos_open_seed.x, pos_open_seed.y, duration=0.2)
                pyautogui.click()
                time.sleep(1.5)
                break
            except pyautogui.ImageNotFoundException:
                time.sleep(0.5)

        if not bot_berjalan: return

        # STAGES 2 & 3
        if not seed_pilihan:
            root.after(0, lambda: update_step_progress(3))
            root.after(0, lambda: ui_set_stage("Stage 3 — Skipped (no seeds selected)"))
        else:
            root.after(0, lambda: update_step_progress(2))
            root.after(0, lambda: ui_set_stage("Stage 2 — Scrolling to top of Seed Shop"))
            for _ in range(4):
                if not bot_berjalan: return
                pyautogui.scroll(1500)
                time.sleep(0.4)

            root.after(0, lambda: update_step_progress(3))
            root.after(0, lambda: ui_set_stage("Stage 3 — Buying selected seeds"))
            for item in seed_pilihan:
                if not bot_berjalan: return
                clean = item.replace('.png', '')
                root.after(0, lambda n=clean: ui_set_stage(f"Stage 3 — Buying: {n}"))
                item_ketemu = False

                try:
                    posisi_item = pyautogui.locateCenterOnScreen(item, confidence=0.9)
                    item_ketemu = True
                except pyautogui.ImageNotFoundException:
                    for step in range(20):
                        if not bot_berjalan: return
                        pyautogui.scroll(-400)
                        time.sleep(0.4)
                        try:
                            posisi_item = pyautogui.locateCenterOnScreen(item, confidence=0.9)
                            item_ketemu = True
                            break
                        except pyautogui.ImageNotFoundException:
                            pass

                if item_ketemu:
                    try:
                        pyautogui.moveTo(posisi_item.x, posisi_item.y, duration=0.2)
                        pyautogui.click()
                        pyautogui.move(0, -30, duration=0.1)
                        time.sleep(0.7)
                        try:
                            pos_baru = pyautogui.locateCenterOnScreen(item, confidence=0.8)
                            y_awal = max(0, int(pos_baru.y - 20))
                        except:
                            y_awal = max(0, int(posisi_item.y - 150))
                        area_menu = (0, y_awal, screen_w, min(600, screen_h - y_awal))
                        kesabaran_bot = 0
                        batas_sabar = 3
                        pyautogui.PAUSE = 0.01
                        while bot_berjalan:
                            try:
                                posisi_beli = pyautogui.locateCenterOnScreen(gambar_tombol, confidence=0.9, region=area_menu)
                                pyautogui.click(posisi_beli.x, posisi_beli.y)
                                kesabaran_bot = 0
                            except pyautogui.ImageNotFoundException:
                                kesabaran_bot += 1
                                if kesabaran_bot >= batas_sabar:
                                    break
                                else:
                                    time.sleep(0.05)
                        pyautogui.PAUSE = 0.2
                    except Exception as e:
                        pyautogui.PAUSE = 0.2

        if not bot_berjalan: return
        pyautogui.press('esc')
        time.sleep(1.5)

        # STAGES 4-6
        if not tool_pilihan:
            root.after(0, lambda: ui_set_stage("Stage 6 — Skipped (no tools selected)"))
            continue

        root.after(0, lambda: update_step_progress(4))
        root.after(0, lambda: ui_set_stage("Stage 4 — Moving to Tool Shop"))
        if not bot_berjalan: return

        tool_ketemu = False
        batas_scan = 50
        loop_count = 0

        while bot_berjalan and loop_count < batas_scan:
            try:
                pos_open_tool = pyautogui.locateCenterOnScreen('open_tool.png', confidence=0.85)
                pyautogui.moveTo(pos_open_tool.x, pos_open_tool.y, duration=0.2)
                pyautogui.click()
                tool_ketemu = True
                time.sleep(1.5)
                break
            except pyautogui.ImageNotFoundException:
                if loop_count == 11:
                    pyautogui.keyDown('w')
                    time.sleep(0.05)
                    pyautogui.keyUp('w')
                    time.sleep(0.1)
                
                pyautogui.keyDown('a')
                time.sleep(0.15)
                pyautogui.keyUp('a')
                time.sleep(0.25)
                loop_count += 1

        if bot_berjalan and tool_ketemu:
            root.after(0, lambda: update_step_progress(5))
            root.after(0, lambda: ui_set_stage("Stage 6 — Buying selected tools"))
            for _ in range(2):
                if not bot_berjalan: return
                pyautogui.scroll(1500)
                time.sleep(0.4)

            for tool in tool_pilihan:
                if not bot_berjalan: return
                clean = tool.replace('.png', '')
                root.after(0, lambda n=clean: ui_set_stage(f"Stage 6 — Buying: {n}"))
                tool_item_ketemu = False

                try:
                    posisi_tool = pyautogui.locateCenterOnScreen(tool, confidence=0.9)
                    tool_item_ketemu = True
                except pyautogui.ImageNotFoundException:
                    for step in range(4):
                        if not bot_berjalan: return
                        pyautogui.scroll(-400)
                        time.sleep(0.4)
                        try:
                            posisi_tool = pyautogui.locateCenterOnScreen(tool, confidence=0.9)
                            tool_item_ketemu = True
                            break
                        except pyautogui.ImageNotFoundException:
                            pass

                if tool_item_ketemu:
                    try:
                        pyautogui.moveTo(posisi_tool.x, posisi_tool.y, duration=0.2)
                        pyautogui.click()
                        pyautogui.move(0, -30, duration=0.1)
                        time.sleep(0.7)
                        try:
                            pos_baru = pyautogui.locateCenterOnScreen(tool, confidence=0.8)
                            y_awal = max(0, int(pos_baru.y - 20))
                        except:
                            y_awal = max(0, int(posisi_tool.y - 150))
                        area_menu = (0, y_awal, screen_w, min(600, screen_h - y_awal))
                        kesabaran_bot = 0
                        batas_sabar = 3
                        pyautogui.PAUSE = 0.01
                        while bot_berjalan:
                            if tool == 'wateringcan.png':
                                try:
                                    pyautogui.locateOnScreen('wateringcanfull.png', confidence=0.8)
                                    break
                                except pyautogui.ImageNotFoundException:
                                    pass
                            try:
                                posisi_beli = pyautogui.locateCenterOnScreen(gambar_tombol, confidence=0.9, region=area_menu)
                                pyautogui.click(posisi_beli.x, posisi_beli.y)
                                kesabaran_bot = 0
                            except pyautogui.ImageNotFoundException:
                                kesabaran_bot += 1
                                if kesabaran_bot >= batas_sabar:
                                    break
                                else:
                                    time.sleep(0.05)
                        pyautogui.PAUSE = 0.2
                    except Exception as e:
                        pyautogui.PAUSE = 0.2

            if bot_berjalan:
                pyautogui.press('esc')
                time.sleep(1.5)

    bot_berjalan = False
    root.after(0, lambda: update_step_progress(6))
    root.after(0, stop_pulse_animation)
    root.after(0, lambda: ui_set_status("COMPLETED", C['green']))
    root.after(0, lambda: ui_set_stage("✅  All loops finished successfully"))
    root.after(0, update_loop_progress)


# =======================================================================
# BUTTON COMMANDS & UI LOGIC
# =======================================================================
def toggle_loop_input():
    if unlimited_var.get():
        entry_loop.configure(state='disabled', fg_color=C['bg'])
    else:
        entry_loop.configure(state='normal', fg_color=C['surface'])

def mulai_bot():
    global bot_berjalan
    if not bot_berjalan:
        bot_berjalan = True
        ui_set_status("RUNNING", C['green'])
        start_pulse_animation()
        threading.Thread(target=eksekusi_bot, daemon=True).start()

def stop_bot():
    global bot_berjalan
    bot_berjalan = False
    pyautogui.keyUp('a')
    pyautogui.keyUp('w') 
    stop_pulse_animation()
    progress_bar.set(0)
    pct_label.configure(text="0%", text_color=C['muted'])
    elapsed_label.configure(text="00:00")
    ui_set_status("STOPPED", C['red'])
    ui_set_stage("—  Idle")

def centang_semua():
    for var in checkbox_vars.values():
        var.set(True)
    update_selection_badge()

def hapus_semua():
    for var in checkbox_vars.values():
        var.set(False)
    update_selection_badge()

def update_selection_badge(*_):
    total = sum(1 for v in checkbox_vars.values() if v.get())
    badge_label.configure(text=f"{total} selected")

def toggle_folder(frame, btn, label, color_open):
    if frame.winfo_ismapped():
        frame.pack_forget()
        btn.configure(text=f"  ▶  {label}", fg_color=C['btn_idle'])
    else:
        frame.pack(fill="x")
        btn.configure(text=f"  ▼  {label}", fg_color=color_open)


# =======================================================================
# ROOT WINDOW (CUSTOMTKINTER)
# =======================================================================
root = ctk.CTk()
root.title("Magic Garden Bot")
root.geometry("460x860") 
root.minsize(440, 800) 
root.attributes('-topmost', True)
root.configure(fg_color=C['bg'])

# 🛑 MENGGANTI ICON WINDOW DI TASKBAR DAN POJOK KIRI ATAS 🛑
try:
    # 1. Buka file logo.png milikmu
    img_icon = Image.open("logo.png")
    # 2. Suruh Python otomatis nyetak file baru bernama "logo.ico" di foldermu
    img_icon.save("logo.ico", format="ICO", sizes=[(32, 32)])
    # 3. Pasang file .ico tersebut sebagai icon resmi aplikasi Windows!
    root.wm_iconbitmap("logo.ico")
except Exception as e:
    print(f"⚠️ Peringatan: Icon window gagal dimuat ({e})")

checkbox_vars = {}

# ── HEADER BAND DENGAN LOGO CUSTOM ────────────────────────────────────────
hdr = ctk.CTkFrame(root, fg_color=C['header_bg'], corner_radius=0)
hdr.pack(fill="x")

hdr_inner = ctk.CTkFrame(hdr, fg_color="transparent")
hdr_inner.pack(pady=14)

# Load Logo.png untuk header UI (Dengan sistem Anti-Crash)
try:
    logo_img = ctk.CTkImage(light_image=Image.open("logo.png"),
                            dark_image=Image.open("logo.png"),
                            size=(45, 45))
    logo_label = ctk.CTkLabel(hdr_inner, image=logo_img, text="")
except Exception as e:
    logo_label = ctk.CTkLabel(hdr_inner, text="⬡", font=('Segoe UI', 30), text_color=C['accent'])

logo_label.pack(side="left", padx=(0, 15))

hdr_text = ctk.CTkFrame(hdr_inner, fg_color="transparent")
hdr_text.pack(side="left")

ctk.CTkLabel(hdr_text, text="Magic Garden Bot", font=F['h1'], text_color=C['text']).pack(anchor='w')
ctk.CTkLabel(hdr_text, text="Automated Shop Assistant v3.0", font=F['ui_sm'], text_color=C['muted']).pack(anchor='w')

# ── STATUS ROW ────────────────────────────────────────────────────────────
status_row = ctk.CTkFrame(root, fg_color=C['surface'], corner_radius=15)
status_row.pack(fill="x", padx=12, pady=(15, 5))

status_left = ctk.CTkFrame(status_row, fg_color="transparent")
status_left.pack(side="left", padx=16, pady=12)

status_dot  = ctk.CTkLabel(status_left, text="●", font=('Segoe UI', 14), text_color=C['muted'])
status_dot.pack(side="left")
status_text = ctk.CTkLabel(status_left, text="  IDLE", font=F['ui_b'], text_color=C['muted'])
status_text.pack(side="left")

elapsed_frame = ctk.CTkFrame(status_row, fg_color="transparent")
elapsed_frame.pack(side="right", padx=16, pady=12)

ctk.CTkLabel(elapsed_frame, text="ELAPSED", font=F['tag'], text_color=C['muted']).pack(side="left", padx=(0, 10))
elapsed_label = ctk.CTkLabel(elapsed_frame, text="00:00", font=F['mono_b'], text_color=C['text'])
elapsed_label.pack(side="left")

# ── PROGRESS BAR ──────────────────────────────────────────────────────────
prog_frame = ctk.CTkFrame(root, fg_color=C['surface'], corner_radius=15)
prog_frame.pack(fill="x", padx=12, pady=5)

prog_header = ctk.CTkFrame(prog_frame, fg_color="transparent")
prog_header.pack(fill="x", padx=16, pady=(10, 4))

ctk.CTkLabel(prog_header, text="PROGRESS", font=F['tag'], text_color=C['muted']).pack(side="left")
pct_label = ctk.CTkLabel(prog_header, text="0%", font=F['mono_b'], text_color=C['green'])
pct_label.pack(side="right")

progress_bar = ctk.CTkProgressBar(prog_frame, height=10, corner_radius=5, progress_color=C['green'])
progress_bar.pack(fill="x", padx=16, pady=(2, 6))
progress_bar.set(0)

stage_label = ctk.CTkLabel(prog_frame, text="—  Idle", font=F['mono'], text_color=C['muted'])
stage_label.pack(anchor='w', padx=16, pady=(0, 10))

# ── STAT CARDS ROW ────────────────────────────────────────────────────────
cards_row = ctk.CTkFrame(root, fg_color="transparent")
cards_row.pack(fill="x", padx=12, pady=5)
cards_row.columnconfigure(0, weight=1)
cards_row.columnconfigure(1, weight=1)
cards_row.columnconfigure(2, weight=1)

# Card 1 
loop_card = ctk.CTkFrame(cards_row, fg_color=C['surface'], corner_radius=12)
loop_card.grid(row=0, column=0, sticky='ew', padx=(0, 4))
ctk.CTkLabel(loop_card, text="LOOP", font=F['tag'], text_color=C['muted']).pack(anchor='w', padx=12, pady=(10,0))
loop_val_label = ctk.CTkLabel(loop_card, text="0", font=F['stat'], text_color=C['accent'])
loop_val_label.pack(anchor='w', padx=12)
loop_sub_label = ctk.CTkLabel(loop_card, text="/ 1 loops", font=F['ui_sm'], text_color=C['muted'])
loop_sub_label.pack(anchor='w', padx=12, pady=(0,10))

# Card 2 
cfg_card = ctk.CTkFrame(cards_row, fg_color=C['surface'], corner_radius=12)
cfg_card.grid(row=0, column=1, sticky='ew', padx=(4, 4))
ctk.CTkLabel(cfg_card, text="REPEAT", font=F['tag'], text_color=C['muted']).pack(anchor='w', padx=12, pady=(10,5))
entry_loop = ctk.CTkEntry(cfg_card, width=60, font=F['stat_s'], fg_color=C['bg'], border_width=1, corner_radius=6)
entry_loop.insert(0, "1")
entry_loop.pack(anchor='w', padx=12, pady=2)
unlimited_var = ctk.BooleanVar()
chk_unlimited = ctk.CTkCheckBox(cfg_card, text="∞ Unlimited", variable=unlimited_var, command=toggle_loop_input, font=F['ui_sm'], checkbox_width=18, checkbox_height=18, corner_radius=4)
chk_unlimited.pack(anchor='w', padx=12, pady=(5,10))

# Card 3 
sel_card = ctk.CTkFrame(cards_row, fg_color=C['surface'], corner_radius=12)
sel_card.grid(row=0, column=2, sticky='ew', padx=(4, 0))
ctk.CTkLabel(sel_card, text="SELECTED", font=F['tag'], text_color=C['muted']).pack(anchor='w', padx=12, pady=(10,0))
total_items = len(daftar_item_lengkap)
badge_label = ctk.CTkLabel(sel_card, text=f"{total_items} selected", font=F['stat_s'], text_color=C['green'])
badge_label.pack(anchor='w', padx=12, pady=(0,2))
sel_btns = ctk.CTkFrame(sel_card, fg_color="transparent")
sel_btns.pack(anchor='w', padx=12, pady=(0,10))
ctk.CTkButton(sel_btns, text="All", command=centang_semua, width=40, height=24, fg_color=C['btn_idle'], hover_color=C['accent'], font=F['tag'], corner_radius=6).pack(side="left", padx=(0, 5))
ctk.CTkButton(sel_btns, text="None", command=hapus_semua, width=40, height=24, fg_color=C['btn_idle'], hover_color=C['red'], font=F['tag'], corner_radius=6).pack(side="left")

# ── SHOPPING LIST HEADER ───────────────────────────────────────────
list_hdr = ctk.CTkFrame(root, fg_color="transparent")
list_hdr.pack(fill="x", padx=16, pady=(15, 5))
ctk.CTkLabel(list_hdr, text="SHOPPING LIST", font=F['tag'], text_color=C['muted']).pack(side="left")

# ── SCROLLABLE AREA ───────────────────
scrollable_frame = ctk.CTkScrollableFrame(root, fg_color=C['surface'], corner_radius=15, scrollbar_button_color=C['border'])
scrollable_frame.pack(fill="both", expand=True, padx=12, pady=(0, 10))

def build_section(parent, label, items, accent_bg):
    section = ctk.CTkFrame(parent, fg_color="transparent")
    section.pack(fill="x", pady=(0, 8))

    toggle_btn = ctk.CTkButton(
        section, text=f"  ▼  {label}", font=F['ui_b'], anchor="w",
        fg_color=accent_bg, text_color="white", hover_color=accent_bg,
        corner_radius=8, height=35
    )
    toggle_btn.pack(fill="x")

    items_frame = ctk.CTkFrame(section, fg_color="transparent")
    items_frame.pack(fill="x", padx=10, pady=8)

    cols = 3
    for idx, item in enumerate(items):
        var = ctk.BooleanVar(value=True)
        clean_name = item.replace('.png', '').replace('_', ' ').capitalize()

        chk = ctk.CTkCheckBox(
            items_frame, text=clean_name, variable=var, font=F['ui_sm'],
            checkbox_width=20, checkbox_height=20, corner_radius=4,
            fg_color=accent_bg, hover_color=accent_bg,
            command=update_selection_badge
        )
        chk.grid(row=idx // cols, column=idx % cols, sticky='w', padx=(0, 15), pady=4)
        checkbox_vars[item] = var

    toggle_btn.configure(command=lambda f=items_frame, b=toggle_btn, lbl=label, ac=accent_bg: toggle_folder(f, b, lbl, ac))

build_section(scrollable_frame, "🌱 Seed Shop", daftar_seed, accent_bg='#238636') 
build_section(scrollable_frame, "🔧 Tool Shop", daftar_tool, accent_bg='#8957e5') 

# ── HOTKEY INSTRUCTION PANEL ──────────────────────────────────────────────
hotkey_frame = ctk.CTkFrame(root, fg_color=C['surface'], corner_radius=12)
hotkey_frame.pack(fill="x", padx=12, pady=(5, 6))

hotkey_inner = ctk.CTkFrame(hotkey_frame, fg_color="transparent")
hotkey_inner.pack(fill="x", padx=14, pady=8)

ctk.CTkLabel(hotkey_inner, text="⌨  KEYBOARD SHORTCUTS (GLOBAL)", font=F['tag'], text_color=C['muted']).pack(anchor='w', pady=(0, 4))

hotkey_cols = ctk.CTkFrame(hotkey_inner, fg_color="transparent")
hotkey_cols.pack(fill="x")

# Start shortcut
start_hint = ctk.CTkFrame(hotkey_cols, fg_color=C['bg'], corner_radius=8)
start_hint.pack(side="left", fill="x", expand=True, padx=(0, 6), pady=2)
key_start = ctk.CTkLabel(start_hint, text="  ,  ", font=('Consolas', 14, 'bold'),
                          text_color=C['bg'], fg_color=C['green'],
                          corner_radius=6, width=32)
key_start.pack(side="left", padx=8, pady=6)
ctk.CTkLabel(start_hint, text="Start Bot", font=F['ui_sm'], text_color=C['text']).pack(side="left", padx=(4, 8))

# Stop shortcut
stop_hint = ctk.CTkFrame(hotkey_cols, fg_color=C['bg'], corner_radius=8)
stop_hint.pack(side="left", fill="x", expand=True, padx=(6, 0), pady=2)
key_stop = ctk.CTkLabel(stop_hint, text="  .  ", font=('Consolas', 14, 'bold'),
                         text_color=C['bg'], fg_color=C['red'],
                         corner_radius=6, width=32)
key_stop.pack(side="left", padx=8, pady=6)
ctk.CTkLabel(stop_hint, text="Stop Bot", font=F['ui_sm'], text_color=C['text']).pack(side="left", padx=(4, 8))

# ── ACTION BUTTONS ────────────────────────────────────────────────────────
btn_row = ctk.CTkFrame(root, fg_color="transparent")
btn_row.pack(fill="x", padx=12, pady=(4, 15))
btn_row.columnconfigure(0, weight=1)
btn_row.columnconfigure(1, weight=1)

tombol_start = ctk.CTkButton(
    btn_row, text="▶  START", font=F['ui_b'], height=48, corner_radius=10,
    fg_color=C['green'], text_color=C['bg'], hover_color='#2ea043', command=mulai_bot
)
tombol_start.grid(row=0, column=0, sticky='ew', padx=(0, 6))

tombol_stop = ctk.CTkButton(
    btn_row, text="■  STOP", font=F['ui_b'], height=48, corner_radius=10,
    fg_color=C['btn_idle'], text_color=C['red'], hover_color=C['red'], command=stop_bot
)
tombol_stop.grid(row=0, column=1, sticky='ew', padx=(6, 0))

# ── GLOBAL HOTKEY BINDINGS (PAKE LIBRARY KEYBOARD) ────────────────────────
keyboard.add_hotkey(',', lambda: root.after(0, mulai_bot))
keyboard.add_hotkey('.', lambda: root.after(0, stop_bot))

root.mainloop()