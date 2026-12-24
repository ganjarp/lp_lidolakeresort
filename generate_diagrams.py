import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = r"c:\laragon\www\lp-lidoresort\report_assets"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

def save_fig(fig, filename):
    filepath = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(filepath, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Saved: {filename}")

def gen_all():
    # 1. Struktur Organisasi
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.axis('off')
    ax.text(5, 5.7, "STRUKTUR ORGANISASI\nLIDO LAKE RESORT BY MNC HOTEL", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#1e3a8a')
    box_gm = patches.FancyBboxPatch((3.5, 4.6), 3.0, 0.7, boxstyle="round,pad=0.1", fc='#1e40af', ec='#1e3a8a', lw=1.5)
    ax.add_patch(box_gm)
    ax.text(5, 4.95, "General Manager\n(Lido Lake Resort)", ha='center', va='center', color='white', fontweight='bold', fontsize=9)
    box_eam = patches.FancyBboxPatch((3.8, 3.5), 2.4, 0.6, boxstyle="round,pad=0.1", fc='#3b82f6', ec='#1d4ed8', lw=1.2)
    ax.add_patch(box_eam)
    ax.text(5, 3.8, "Executive Assistant Manager", ha='center', va='center', color='white', fontweight='bold', fontsize=8.5)
    ax.annotate('', xy=(5, 4.1), xytext=(5, 4.6), arrowprops=dict(arrowstyle="-", lw=1.5, color='#475569'))
    
    depts = [
        ("IT & Digital Systems\nDepartment", 1.0, 2.0, '#0284c7'),
        ("Sales & Marketing\nCommunication", 3.0, 2.0, '#0284c7'),
        ("Front Office &\nRooms Division", 5.0, 2.0, '#64748b'),
        ("Food & Beverage\n(F&B) Division", 7.0, 2.0, '#64748b'),
        ("Human Resources\n& Finance", 9.0, 2.0, '#64748b')
    ]
    ax.plot([1.0, 9.0], [2.9, 2.9], color='#475569', lw=1.5)
    ax.plot([5.0, 5.0], [3.5, 2.9], color='#475569', lw=1.5)
    for name, x, y, col in depts:
        ax.plot([x, x], [2.9, 2.4], color='#475569', lw=1.2)
        b = patches.FancyBboxPatch((x-0.85, y-0.35), 1.7, 0.7, boxstyle="round,pad=0.08", fc=col, ec='#0f172a', lw=1)
        ax.add_patch(b)
        ax.text(x, y, name, ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
    box_intern = patches.FancyBboxPatch((1.1, 0.6), 2.8, 0.65, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857', lw=1.5)
    ax.add_patch(box_intern)
    ax.text(2.5, 0.92, "Mahasiswa Magang PKMI\n(Pengembang Sistem Web & Bio Link)", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
    ax.plot([1.0, 1.0], [1.65, 1.3], color='#475569', lw=1.2)
    ax.plot([3.0, 3.0], [1.65, 1.3], color='#475569', lw=1.2)
    ax.plot([1.0, 3.0], [1.3, 1.3], color='#475569', lw=1.2)
    ax.annotate('', xy=(2.5, 1.25), xytext=(2.5, 1.3), arrowprops=dict(arrowstyle="->", lw=1.5, color='#475569'))
    ax.set_xlim(-0.2, 10.2)
    ax.set_ylim(0.2, 6.2)
    save_fig(fig, "gambar1_struktur_organisasi.png")

    # 2. Presentasi Konsep
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.set_facecolor('#f8fafc')
    ax.text(4, 4.3, "DOKUMENTASI PRESENTASI KONSEP SISTEM", ha='center', va='center', fontsize=11, fontweight='bold', color='#1e293b')
    room = patches.Rectangle((0.5, 0.5), 7, 3.4, fc='#e2e8f0', ec='#94a3b8', lw=1.5)
    ax.add_patch(room)
    screen = patches.Rectangle((2.2, 1.6), 3.6, 2.0, fc='#0f172a', ec='#38bdf8', lw=2)
    ax.add_patch(screen)
    ax.text(4, 2.7, "LIDO LAKE RESORT", ha='center', va='center', color='#38bdf8', fontweight='bold', fontsize=10)
    ax.text(4, 2.3, "Konsep Linktree & Landing Page Interaktif", ha='center', va='center', color='white', fontsize=7.5)
    ax.text(4, 1.9, "Next.js 16 + Supabase + Tailwind", ha='center', va='center', color='#94a3b8', fontsize=7)
    people = [(1.3, 1.0, "Tim IT"), (2.5, 0.9, "Pembimbing\nLapangan"), (5.5, 0.9, "Tim Marketing"), (6.7, 1.0, "Peserta PKMI")]
    for px, py, plabel in people:
        head = patches.Circle((px, py+0.35), 0.22, fc='#3b82f6', ec='#1d4ed8')
        body = patches.Polygon([[px-0.3, py], [px+0.3, py], [px+0.2, py+0.25], [px-0.2, py+0.25]], fc='#1e40af')
        ax.add_patch(head)
        ax.add_patch(body)
        ax.text(px, py-0.2, plabel, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#334155')
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 5)
    ax.axis('off')
    save_fig(fig, "gambar2_presentasi_konsep.png")
    
    # 3. Presentasi Akhir
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.set_facecolor('#f8fafc')
    ax.text(4, 4.3, "DOKUMENTASI PRESENTASI AKHIR DAN HANDOVER SISTEM", ha='center', va='center', fontsize=11, fontweight='bold', color='#1e293b')
    room = patches.Rectangle((0.5, 0.5), 7, 3.4, fc='#f1f5f9', ec='#94a3b8', lw=1.5)
    ax.add_patch(room)
    screen = patches.Rectangle((2.0, 1.5), 4.0, 2.2, fc='#020617', ec='#22c55e', lw=2)
    ax.add_patch(screen)
    ax.text(4, 3.1, "LIVE DEMO SISTEM & CMS DASHBOARD", ha='center', va='center', color='#4ade80', fontweight='bold', fontsize=9.5)
    ax.text(4, 2.6, "[ Tampilan Linktree Publik & Bottom Sheet Foto ]", ha='center', va='center', color='white', fontsize=8)
    ax.text(4, 2.2, "Status: Uji Coba Berhasil 100% Valid", ha='center', va='center', color='#fbbf24', fontweight='bold', fontsize=7.5)
    ax.text(4, 1.8, "Handover ke Manajemen Lido Lake Resort", ha='center', va='center', color='#94a3b8', fontsize=7)
    people = [(1.3, 0.9, "IT Manager"), (2.7, 0.85, "Marcom Manager"), (5.3, 0.85, "Penguji/Dosen"), (6.7, 0.9, "Penulis/Intern")]
    for px, py, plabel in people:
        head = patches.Circle((px, py+0.35), 0.22, fc='#10b981', ec='#047857')
        body = patches.Polygon([[px-0.3, py], [px+0.3, py], [px+0.2, py+0.25], [px-0.2, py+0.25]], fc='#065f46')
        ax.add_patch(head)
        ax.add_patch(body)
        ax.text(px, py-0.2, plabel, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#334155')
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 5)
    ax.axis('off')
    save_fig(fig, "gambar3_presentasi_akhir.png")

    # 4. SDLC Waterfall
    fig, ax = plt.subplots(figsize=(6, 8.5))
    ax.axis('off')
    steps = [
        ("Start", "oval", "#64748b"),
        ("Planning\n(Perencanaan Kebutuhan)", "rect", "#3b82f6"),
        ("Analysis\n(Analisis Kebutuhan Sistem)", "rect", "#0284c7"),
        ("Design\n(Perancangan UML, Basis Data & UI)", "rect", "#0ea5e9"),
        ("Implementation\n(Coding Next.js & Supabase)", "rect", "#10b981"),
        ("Testing / Pengujian\n(Blackbox, Struktural, Fungsional)", "diamond", "#f59e0b"),
        ("Maintenance\n(Pemeliharaan & Deploy)", "rect", "#8b5cf6"),
        ("Finish", "oval", "#64748b")
    ]
    y = 7.8
    for i, (text, shape, col) in enumerate(steps):
        if shape == "oval":
            p = patches.FancyBboxPatch((1.6, y-0.25), 2.8, 0.5, boxstyle="round,pad=0.15", fc=col, ec='#1e293b', lw=1.2)
            ax.add_patch(p)
            ax.text(3.0, y, text, ha='center', va='center', color='white', fontweight='bold', fontsize=9)
        elif shape == "rect":
            p = patches.FancyBboxPatch((1.2, y-0.32), 3.6, 0.64, boxstyle="square,pad=0.08", fc=col, ec='#0f172a', lw=1.2)
            ax.add_patch(p)
            ax.text(3.0, y, text, ha='center', va='center', color='white', fontweight='bold', fontsize=8.5)
        elif shape == "diamond":
            diamond = patches.Polygon([[3.0, y+0.42], [4.5, y], [3.0, y-0.42], [1.5, y]], fc=col, ec='#0f172a', lw=1.2)
            ax.add_patch(diamond)
            ax.text(3.0, y, "Valid?\n(Uji Coba)", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
            ax.annotate('Tidak (Revisi)', xy=(4.8, 4.3), xytext=(4.5, y),
                        arrowprops=dict(arrowstyle="->", lw=1.2, color='#ef4444', connectionstyle="arc3,rad=-0.4"),
                        fontsize=7.5, color='#ef4444', fontweight='bold')
            ax.text(3.3, y-0.55, "Ya", fontsize=8, color='#16a34a', fontweight='bold')
        if i < len(steps) - 1:
            next_y = y - 1.05
            ax.annotate('', xy=(3.0, next_y + 0.35), xytext=(3.0, y - 0.35),
                        arrowprops=dict(arrowstyle="->", lw=1.5, color='#334155'))
        y -= 1.05
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(-0.8, 8.5)
    save_fig(fig, "gambar4_sdlc_waterfall.png")

    # 5. Analisis Sistem yang Sedang Berjalan
    fig, ax = plt.subplots(figsize=(8, 9))
    ax.axis('off')
    ax.text(1.5, 8.6, "Calon Tamu / Pengunjung", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.text(4.0, 8.6, "Layanan Bio Link Lama (3rd Party)", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#b45309')
    ax.text(6.5, 8.6, "Tim Marketing Resort", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#047857')
    ax.plot([0.3, 7.7], [8.4, 8.4], color='#94a3b8', lw=1.2)
    ax.plot([2.75, 2.75], [0.5, 8.4], color='#cbd5e1', lw=1, ls='--')
    ax.plot([5.25, 5.25], [0.5, 8.4], color='#cbd5e1', lw=1, ls='--')
    nodes5 = [
        ("Mulai", 1.5, 8.0, "oval", "#64748b"),
        ("Buka Akun Medsos\nLido Lake Resort", 1.5, 7.1, "rect", "#3b82f6"),
        ("Klik Link di Bio Profil", 1.5, 6.1, "rect", "#3b82f6"),
        ("Akses Linktree Eksternal\n(Keterbatasan Kustomisasi)", 4.0, 5.2, "rect", "#f59e0b"),
        ("Melihat Daftar Tautan Teks\n(Tanpa Preview Menu/Galeri)", 1.5, 4.3, "rect", "#3b82f6"),
        ("Ingin Melihat Menu F&B\natau Galeri Fasilitas?", 1.5, 3.3, "diamond", "#ef4444"),
        ("Hubungi Tim Marketing / FO\nSecara Manual via Chat", 4.0, 2.3, "rect", "#f59e0b"),
        ("Mengirimkan File Brosur / PDF\nSecara Manual ke Tamu", 6.5, 1.4, "rect", "#10b981"),
        ("Selesai", 1.5, 0.6, "oval", "#64748b")
    ]
    for text, x, y, shape, col in nodes5:
        if shape == "oval":
            p = patches.FancyBboxPatch((x-0.8, y-0.25), 1.6, 0.5, boxstyle="round,pad=0.1", fc=col, ec='#1e293b')
            ax.add_patch(p)
            ax.text(x, y, text, ha='center', va='center', color='white', fontweight='bold', fontsize=8)
        elif shape == "rect":
            p = patches.FancyBboxPatch((x-1.0, y-0.3), 2.0, 0.6, boxstyle="square,pad=0.08", fc=col, ec='#0f172a')
            ax.add_patch(p)
            ax.text(x, y, text, ha='center', va='center', color='white', fontsize=7.5, fontweight='bold')
        elif shape == "diamond":
            diamond = patches.Polygon([[x, y+0.4], [x+1.1, y], [x, y-0.4], [x-1.1, y]], fc=col, ec='#0f172a')
            ax.add_patch(diamond)
            ax.text(x, y, text, ha='center', va='center', color='white', fontsize=7, fontweight='bold')
    ax.annotate('', xy=(1.5, 7.4), xytext=(1.5, 7.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 6.4), xytext=(1.5, 6.8), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.0, 5.2), xytext=(1.5, 5.8), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 4.6), xytext=(4.0, 4.9), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 3.7), xytext=(1.5, 4.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('Ya', xy=(3.0, 2.3), xytext=(2.6, 3.3), arrowprops=dict(arrowstyle="->", lw=1.2, color='#ef4444'))
    ax.annotate('Tidak', xy=(1.5, 0.85), xytext=(1.5, 2.9), arrowprops=dict(arrowstyle="->", lw=1.2, color='#16a34a'))
    ax.annotate('', xy=(5.5, 1.4), xytext=(4.0, 2.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(2.3, 0.6), xytext=(6.5, 1.1), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 9)
    save_fig(fig, "gambar5_analisis_sistem_berjalan.png")

    # 6. Analisis Sistem yang Akan Dikembangkan
    fig, ax = plt.subplots(figsize=(8.5, 9.5))
    ax.axis('off')
    ax.text(1.5, 9.1, "Calon Tamu / Pengunjung", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.text(4.25, 9.1, "Sistem Landing Page Lido Resort (Next.js)", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#047857')
    ax.text(7.0, 9.1, "Admin CMS / Marcom", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#7c3aed')
    ax.plot([0.3, 8.2], [8.9, 8.9], color='#94a3b8', lw=1.2)
    ax.plot([2.85, 2.85], [0.4, 8.9], color='#cbd5e1', lw=1, ls='--')
    ax.plot([5.65, 5.65], [0.4, 8.9], color='#cbd5e1', lw=1, ls='--')
    nodes6 = [
        ("Mulai", 1.5, 8.5, "oval", "#64748b"),
        ("Akses Landing Page\nLido Lake Resort", 1.5, 7.6, "rect", "#3b82f6"),
        ("Load Fast Server & Data\n(Next.js & Supabase)", 4.25, 7.6, "rect", "#10b981"),
        ("Tampil Profil Resort &\nDaftar Link / Promo", 1.5, 6.6, "rect", "#3b82f6"),
        ("Pilih Menu F&B / Galeri\natau Direct Reservasi?", 1.5, 5.6, "diamond", "#0284c7"),
        ("Buka Bottom Sheet &\nLightbox Gambar Full HD", 4.25, 4.6, "rect", "#10b981"),
        ("Tamu Dapat Informasi Lengkap\n& Pengalaman Visual Mewah", 1.5, 3.6, "rect", "#3b82f6"),
        ("Login ke Panel CMS\n(Autentikasi JWT)", 7.0, 2.6, "rect", "#8b5cf6"),
        ("Kelola Link, Galeri & Profil\nSecara Mandiri Real-time", 7.0, 1.6, "rect", "#8b5cf6"),
        ("Selesai", 4.25, 0.7, "oval", "#64748b")
    ]
    for text, x, y, shape, col in nodes6:
        if shape == "oval":
            p = patches.FancyBboxPatch((x-0.8, y-0.25), 1.6, 0.5, boxstyle="round,pad=0.1", fc=col, ec='#1e293b')
            ax.add_patch(p)
            ax.text(x, y, text, ha='center', va='center', color='white', fontweight='bold', fontsize=8)
        elif shape == "rect":
            p = patches.FancyBboxPatch((x-1.05, y-0.3), 2.1, 0.6, boxstyle="square,pad=0.08", fc=col, ec='#0f172a')
            ax.add_patch(p)
            ax.text(x, y, text, ha='center', va='center', color='white', fontsize=7.5, fontweight='bold')
        elif shape == "diamond":
            diamond = patches.Polygon([[x, y+0.42], [x+1.15, y], [x, y-0.42], [x-1.15, y]], fc=col, ec='#0f172a')
            ax.add_patch(diamond)
            ax.text(x, y, text, ha='center', va='center', color='white', fontsize=6.8, fontweight='bold')
    ax.annotate('', xy=(1.5, 7.9), xytext=(1.5, 8.25), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.2, 7.6), xytext=(2.55, 7.6), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(2.55, 6.6), xytext=(4.25, 7.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 6.02), xytext=(1.5, 6.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('Galeri/Menu', xy=(3.2, 4.6), xytext=(2.6, 5.6), arrowprops=dict(arrowstyle="->", lw=1.2, color='#0284c7'))
    ax.annotate('', xy=(2.55, 3.6), xytext=(4.25, 4.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('Direct Link', xy=(1.5, 3.9), xytext=(1.5, 5.18), arrowprops=dict(arrowstyle="->", lw=1.2, color='#16a34a'))
    ax.annotate('', xy=(3.45, 0.7), xytext=(1.5, 3.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(7.0, 1.9), xytext=(7.0, 2.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(5.05, 0.7), xytext=(7.0, 1.3), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.2, 9.5)
    save_fig(fig, "gambar6_analisis_sistem_dikembangkan.png")

    # 7. Use Case Diagram
    fig, ax = plt.subplots(figsize=(9, 6.5))
    ax.axis('off')
    sys_box = patches.Rectangle((2.3, 0.5), 4.4, 5.5, fc='#f8fafc', ec='#0284c7', lw=1.8)
    ax.add_patch(sys_box)
    ax.text(4.5, 5.75, "Sistem Website & CMS Lido Lake Resort", ha='center', va='center', fontweight='bold', fontsize=10, color='#0369a1')
    ax.plot([1.0, 1.0], [3.2, 2.6], color='#1e293b', lw=1.5)
    ax.plot([0.7, 1.3], [2.9, 2.9], color='#1e293b', lw=1.5)
    ax.plot([1.0, 0.7], [2.6, 2.1], color='#1e293b', lw=1.5)
    ax.plot([1.0, 1.3], [2.6, 2.1], color='#1e293b', lw=1.5)
    head1 = patches.Circle((1.0, 3.4), 0.2, fc='#38bdf8', ec='#0284c7', lw=1.2)
    ax.add_patch(head1)
    ax.text(1.0, 1.8, "Pengunjung / Calon Tamu", ha='center', va='center', fontweight='bold', fontsize=8, color='#0f172a')
    ax.plot([8.0, 8.0], [3.2, 2.6], color='#1e293b', lw=1.5)
    ax.plot([7.7, 8.3], [2.9, 2.9], color='#1e293b', lw=1.5)
    ax.plot([8.0, 7.7], [2.6, 2.1], color='#1e293b', lw=1.5)
    ax.plot([8.0, 8.3], [2.6, 2.1], color='#1e293b', lw=1.5)
    head2 = patches.Circle((8.0, 3.4), 0.2, fc='#a855f7', ec='#7e22ce', lw=1.2)
    ax.add_patch(head2)
    ax.text(8.0, 1.8, "Administrator\n(Tim Marketing/IT)", ha='center', va='center', fontweight='bold', fontsize=8, color='#0f172a')
    usecases = [
        ("Melihat Profil & Info Bio Resort", 4.5, 5.2),
        ("Mengakses Tautan Promosi & Reservasi", 4.5, 4.4),
        ("Membuka Bottom Sheet Detail Link", 4.5, 3.6),
        ("Melihat Galeri Foto via Lightbox", 4.5, 2.8),
        ("Login ke Dashboard Admin", 4.5, 2.0),
        ("Mengelola Tautan & Galeri (CRUD)", 4.5, 1.3),
        ("Mengelola Profil Bio & Unggah Avatar", 4.5, 0.7)
    ]
    for text, ux, uy in usecases:
        e = patches.Ellipse((ux, uy), 2.8, 0.55, fc='white', ec='#0284c7', lw=1.2)
        ax.add_patch(e)
        ax.text(ux, uy, text, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#1e293b')
    for i in range(4):
        uy = usecases[i][1]
        ax.plot([1.2, 3.1], [2.9, uy], color='#0284c7', lw=1)
    for i in [4, 5, 6]:
        uy = usecases[i][1]
        ax.plot([7.8, 5.9], [2.9, uy], color='#7e22ce', lw=1)
    ax.set_xlim(0, 9)
    ax.set_ylim(0.2, 6.2)
    save_fig(fig, "gambar7_use_case.png")

    # 8. Class Diagram
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.axis('off')
    def draw_class(name, attrs, methods, x, y, w, h, col='#0284c7'):
        box_hdr = patches.Rectangle((x, y+h-0.5), w, 0.5, fc=col, ec='#0f172a', lw=1.2)
        ax.add_patch(box_hdr)
        ax.text(x+w/2, y+h-0.25, name, ha='center', va='center', color='white', fontweight='bold', fontsize=8.5)
        box_body = patches.Rectangle((x, y), w, h-0.5, fc='white', ec='#0f172a', lw=1.2)
        ax.add_patch(box_body)
        curr_y = y + h - 0.75
        for a in attrs:
            ax.text(x+0.1, curr_y, a, va='center', fontsize=7, color='#1e293b')
            curr_y -= 0.28
        ax.plot([x, x+w], [curr_y+0.1, curr_y+0.1], color='#94a3b8', lw=0.8)
        curr_y -= 0.15
        for m in methods:
            ax.text(x+0.1, curr_y, m, va='center', fontsize=7, color='#0369a1')
            curr_y -= 0.28
    draw_class("admins", 
               ["+ id : int (PK)", "+ username : varchar(100)", "+ password : varchar(255)", "+ created_at : timestamp"],
               ["+ verifyPassword() : bool", "+ generateJWT() : string"],
               0.5, 3.2, 3.2, 2.3, '#3b82f6')
    draw_class("profile",
               ["+ id : int (PK)", "+ display_name : varchar(255)", "+ bio : text", "+ avatar_url : varchar(500)", "+ updated_at : timestamp"],
               ["+ getProfile() : Object", "+ updateProfile() : bool"],
               0.5, 0.4, 3.2, 2.5, '#0284c7')
    draw_class("links",
               ["+ id : int (PK)", "+ title : varchar(255)", "+ url : varchar(500)", "+ description : text", "+ type : varchar(20)", "+ is_active : smallint", "+ sort_order : int"],
               ["+ getAllLinks() : Array", "+ createLink() : bool", "+ updateLink() : bool", "+ deleteLink() : bool"],
               5.0, 3.0, 3.5, 2.7, '#10b981')
    draw_class("link_images",
               ["+ id : int (PK)", "+ link_id : int (FK)", "+ image_url : varchar(500)", "+ caption : varchar(255)", "+ sort_order : int", "+ created_at : timestamp"],
               ["+ uploadImage() : string", "+ deleteImage() : bool", "+ reorderImages() : void"],
               5.0, 0.3, 3.5, 2.4, '#059669')
    ax.annotate('', xy=(6.75, 2.7), xytext=(6.75, 3.0), arrowprops=dict(arrowstyle="<-", lw=1.5, color='#0f172a'))
    ax.text(6.85, 2.85, "1", fontsize=8, fontweight='bold')
    ax.text(6.85, 2.75, "* (Cascade Delete)", fontsize=7.5, color='#dc2626')
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 6)
    save_fig(fig, "gambar8_class_diagram.png")

    # 9. Activity Diagram Login Admin
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM LOGIN ADMIN", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Admin", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem Next.js", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Buka URL /admin &\nInput Username/Password", ha='center', va='center', color='white', fontsize=7)
    b2 = patches.FancyBboxPatch((3.5, 4.2), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b2)
    ax.text(4.5, 4.45, "Validasi Akun &\nHash Bcrypt", ha='center', va='center', color='white', fontsize=7)
    dia = patches.Polygon([[4.5, 3.6], [5.2, 3.2], [4.5, 2.8], [3.8, 3.2]], fc='#f59e0b', ec='#b45309')
    ax.add_patch(dia)
    ax.text(4.5, 3.2, "Valid?", ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
    b3 = patches.FancyBboxPatch((3.5, 1.8), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b3)
    ax.text(4.5, 2.05, "Generate JWT Token &\nRedirect ke Dashboard", ha='center', va='center', color='white', fontsize=7)
    end = patches.Circle((4.5, 1.0), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.0), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 4.45), xytext=(2.5, 5.25), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 3.6), xytext=(4.5, 4.2), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('Ya', xy=(4.5, 2.3), xytext=(4.5, 2.8), arrowprops=dict(arrowstyle="->", lw=1.2, color='#16a34a'))
    ax.annotate('Tidak (Tampil Error)', xy=(2.5, 5.0), xytext=(3.8, 3.2), 
                arrowprops=dict(arrowstyle="->", lw=1.2, color='#ef4444', connectionstyle="arc3,rad=-0.3"))
    ax.annotate('', xy=(4.5, 1.25), xytext=(4.5, 1.8), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar9_activity_login.png")

    # 10. Activity Diagram Akses Link & Bottom Sheet
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM AKSES LINK PENGUNJUNG", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Pengunjung", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem Next.js", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Buka URL Landing Page", ha='center', va='center', color='white', fontsize=7.5)
    b2 = patches.FancyBboxPatch((3.5, 4.2), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b2)
    ax.text(4.5, 4.45, "Fetch Data Link &\nRender UI Responsif", ha='center', va='center', color='white', fontsize=7.5)
    b3 = patches.FancyBboxPatch((0.5, 3.2), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b3)
    ax.text(1.5, 3.45, "Klik Salah Satu Kartu Link", ha='center', va='center', color='white', fontsize=7.5)
    b4 = patches.FancyBboxPatch((3.5, 2.2), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b4)
    ax.text(4.5, 2.45, "Buka Bottom Sheet /\nRedirect ke External URL", ha='center', va='center', color='white', fontsize=7.5)
    end = patches.Circle((4.5, 1.2), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.2), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 4.45), xytext=(2.5, 5.25), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(2.5, 3.45), xytext=(3.5, 4.2), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 2.45), xytext=(2.5, 3.2), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 1.45), xytext=(4.5, 2.2), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar10_activity_akses_link.png")

    # 11. Activity Diagram Galeri & Lightbox
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM GALERI & LIGHTBOX", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Pengunjung", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem Next.js", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Klik Menu Galeri\n(e.g., Beverages/Wine)", ha='center', va='center', color='white', fontsize=7)
    b2 = patches.FancyBboxPatch((3.5, 4.1), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b2)
    ax.text(4.5, 4.35, "Tampilkan Bottom Sheet\nGrid Thumbnail Foto", ha='center', va='center', color='white', fontsize=7)
    b3 = patches.FancyBboxPatch((0.5, 3.1), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b3)
    ax.text(1.5, 3.35, "Klik Salah Satu Foto", ha='center', va='center', color='white', fontsize=7.5)
    b4 = patches.FancyBboxPatch((3.5, 2.1), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b4)
    ax.text(4.5, 2.35, "Aktifkan Lightbox Modal\n& Navigasi Slider Foto", ha='center', va='center', color='white', fontsize=7)
    end = patches.Circle((4.5, 1.1), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.1), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 4.35), xytext=(2.5, 5.25), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(2.5, 3.35), xytext=(3.5, 4.1), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 2.35), xytext=(2.5, 3.1), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 1.35), xytext=(4.5, 2.1), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar11_activity_galeri_lightbox.png")

    # 12. Activity Diagram Kelola Data Link (Admin)
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM KELOLA DATA LINK", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Admin Resort", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem CMS & DB", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Pilih Tambah / Edit Link", ha='center', va='center', color='white', fontsize=7.5)
    b2 = patches.FancyBboxPatch((0.5, 4.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b2)
    ax.text(1.5, 4.25, "Input Judul, URL, Deskripsi\n& Urutan Tampilan", ha='center', va='center', color='white', fontsize=7)
    b3 = patches.FancyBboxPatch((3.5, 3.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b3)
    ax.text(4.5, 3.25, "Simpan ke Database\n(Insert / Update)", ha='center', va='center', color='white', fontsize=7.5)
    b4 = patches.FancyBboxPatch((3.5, 1.9), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b4)
    ax.text(4.5, 2.15, "Tampilkan Notifikasi Sukses\n& Refresh Tabel Data", ha='center', va='center', color='white', fontsize=7)
    end = patches.Circle((4.5, 1.0), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.0), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 4.5), xytext=(1.5, 5.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 3.25), xytext=(2.5, 4.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 2.4), xytext=(4.5, 3.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 1.25), xytext=(4.5, 1.9), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar12_activity_kelola_link.png")

    # 13. Activity Diagram Kelola Galeri
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM KELOLA GALERI GAMBAR", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Admin Resort", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem CMS & Storage", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Pilih Tipe 'Gallery'\npada Manajemen Link", ha='center', va='center', color='white', fontsize=7)
    b2 = patches.FancyBboxPatch((0.5, 4.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b2)
    ax.text(1.5, 4.25, "Pilih & Upload File Foto\n(Banyak Foto Sekaligus)", ha='center', va='center', color='white', fontsize=7)
    b3 = patches.FancyBboxPatch((3.5, 3.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b3)
    ax.text(4.5, 3.25, "Upload ke Supabase Storage\n& Simpan link_images di DB", ha='center', va='center', color='white', fontsize=7)
    b4 = patches.FancyBboxPatch((3.5, 1.9), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b4)
    ax.text(4.5, 2.15, "Perbarui Grid Preview\n& Status Simpan", ha='center', va='center', color='white', fontsize=7.5)
    end = patches.Circle((4.5, 1.0), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.0), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 4.5), xytext=(1.5, 5.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 3.25), xytext=(2.5, 4.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 2.4), xytext=(4.5, 3.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 1.25), xytext=(4.5, 1.9), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar13_activity_kelola_galeri.png")

    # 14. Activity Diagram Kelola Profil Bio
    fig, ax = plt.subplots(figsize=(6, 7))
    ax.axis('off')
    ax.text(3, 6.7, "ACTIVITY DIAGRAM KELOLA PROFIL BIO", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    ax.plot([3.0, 3.0], [0.5, 6.4], color='#cbd5e1', lw=1, ls='--')
    ax.text(1.5, 6.4, "Admin Resort", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1e40af')
    ax.text(4.5, 6.4, "Sistem CMS & DB", ha='center', va='center', fontweight='bold', fontsize=8.5, color='#047857')
    start = patches.Circle((1.5, 5.9), 0.15, fc='#0f172a')
    ax.add_patch(start)
    b1 = patches.FancyBboxPatch((0.5, 5.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b1)
    ax.text(1.5, 5.25, "Buka Tab 'Profil' Dashboard", ha='center', va='center', color='white', fontsize=7.5)
    b2 = patches.FancyBboxPatch((0.5, 4.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#3b82f6', ec='#1d4ed8')
    ax.add_patch(b2)
    ax.text(1.5, 4.25, "Edit Display Name, Bio &\nUnggah Avatar Baru", ha='center', va='center', color='white', fontsize=7)
    b3 = patches.FancyBboxPatch((3.5, 3.0), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b3)
    ax.text(4.5, 3.25, "Simpan Perubahan ke\nTabel profile (id:1)", ha='center', va='center', color='white', fontsize=7.5)
    b4 = patches.FancyBboxPatch((3.5, 1.9), 2.0, 0.5, boxstyle="round,pad=0.08", fc='#10b981', ec='#047857')
    ax.add_patch(b4)
    ax.text(4.5, 2.15, "Tampilkan Toast Sukses &\nUpdate Header Publik", ha='center', va='center', color='white', fontsize=7)
    end = patches.Circle((4.5, 1.0), 0.18, fc='#0f172a')
    end_outer = patches.Circle((4.5, 1.0), 0.25, fc='none', ec='#0f172a', lw=1.5)
    ax.add_patch(end)
    ax.add_patch(end_outer)
    ax.annotate('', xy=(1.5, 5.5), xytext=(1.5, 5.75), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(1.5, 4.5), xytext=(1.5, 5.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(3.5, 3.25), xytext=(2.5, 4.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 2.4), xytext=(4.5, 3.0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.annotate('', xy=(4.5, 1.25), xytext=(4.5, 1.9), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.set_xlim(0, 6)
    ax.set_ylim(0.5, 7)
    save_fig(fig, "gambar14_activity_kelola_profil.png")

    # 15. Sequence Diagram Login Admin
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    ax.axis('off')
    ax.text(3.75, 5.2, "SEQUENCE DIAGRAM LOGIN ADMIN", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    lifelines15 = [
        ("Admin", 1.0),
        ("LoginPage (UI)", 2.8),
        ("AuthAPI (/login)", 4.6),
        ("Database (Supabase)", 6.4)
    ]
    for name, lx in lifelines15:
        box = patches.FancyBboxPatch((lx-0.7, 4.5), 1.4, 0.4, boxstyle="square,pad=0.08", fc='#38bdf8', ec='#0284c7')
        ax.add_patch(box)
        ax.text(lx, 4.7, name, ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
        ax.plot([lx, lx], [0.8, 4.5], color='#94a3b8', lw=1, ls='--')
    calls15 = [
        (1.0, 2.8, 4.0, "1: input credentials (username, pass)", False),
        (2.8, 4.6, 3.4, "2: POST /api/auth/login", False),
        (4.6, 6.4, 2.8, "3: query admin by username", False),
        (6.4, 4.6, 2.2, "4: return admin data & hash", True),
        (4.6, 2.8, 1.6, "5: return JWT Token & Success", True),
        (2.8, 1.0, 1.0, "6: redirect to /admin/dashboard", True)
    ]
    for src, dst, cy, label, dashed in calls15:
        ls = '--' if dashed else '-'
        ax.annotate('', xy=(dst, cy), xytext=(src, cy), 
                    arrowprops=dict(arrowstyle="->", lw=1.2, color='#1e293b', ls=ls))
        ax.text((src+dst)/2, cy+0.12, label, ha='center', va='center', fontsize=7, color='#0f172a')
    ax.set_xlim(0, 7.5)
    ax.set_ylim(0.5, 5.5)
    save_fig(fig, "gambar15_sequence_login.png")
    
    # 16. Sequence Diagram Kelola Link & Galeri
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.axis('off')
    ax.text(4, 5.2, "SEQUENCE DIAGRAM KELOLA DATA LINK & GALERI", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    seq_lines = [
        ("Admin", 1.0),
        ("Dashboard (UI)", 3.0),
        ("LinksAPI (/links)", 5.0),
        ("Supabase (DB & Storage)", 7.0)
    ]
    for name, lx in seq_lines:
        box = patches.FancyBboxPatch((lx-0.8, 4.5), 1.6, 0.4, boxstyle="square,pad=0.08", fc='#38bdf8', ec='#0284c7')
        ax.add_patch(box)
        ax.text(lx, 4.7, name, ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
        ax.plot([lx, lx], [0.8, 4.5], color='#94a3b8', lw=1, ls='--')
    calls16 = [
        (1.0, 3.0, 4.0, "1: click 'Tambah Link' / 'Upload'", False),
        (3.0, 5.0, 3.4, "2: POST /api/links (Bearer JWT)", False),
        (5.0, 7.0, 2.8, "3: insert link & images metadata", False),
        (7.0, 5.0, 2.2, "4: return success & link id", True),
        (5.0, 3.0, 1.6, "5: 200 OK (data tersimpan)", True),
        (3.0, 1.0, 1.0, "6: render toast 'Berhasil Disimpan'", True)
    ]
    for src, dst, cy, label, dashed in calls16:
        ls = '--' if dashed else '-'
        ax.annotate('', xy=(dst, cy), xytext=(src, cy), arrowprops=dict(arrowstyle="->", lw=1.2, color='#1e293b', ls=ls))
        ax.text((src+dst)/2, cy+0.12, label, ha='center', va='center', fontsize=7, color='#0f172a')
    ax.set_xlim(0, 8)
    ax.set_ylim(0.5, 5.5)
    save_fig(fig, "gambar16_sequence_kelola_link.png")

    # 17. Sequence Diagram Akses Pengunjung Publik
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.axis('off')
    ax.text(4, 5.2, "SEQUENCE DIAGRAM AKSES PENGUNJUNG PUBLIK", ha='center', va='center', fontweight='bold', fontsize=9.5, color='#1e3a8a')
    seq_lines17 = [
        ("Pengunjung", 1.0),
        ("LandingPage (UI)", 3.0),
        ("PublicAPI (/links, /profile)", 5.0),
        ("Supabase CDN", 7.0)
    ]
    for name, lx in seq_lines17:
        box = patches.FancyBboxPatch((lx-0.8, 4.5), 1.6, 0.4, boxstyle="square,pad=0.08", fc='#34d399', ec='#059669')
        ax.add_patch(box)
        ax.text(lx, 4.7, name, ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
        ax.plot([lx, lx], [0.8, 4.5], color='#94a3b8', lw=1, ls='--')
    calls17 = [
        (1.0, 3.0, 4.0, "1: akses URL /public", False),
        (3.0, 5.0, 3.4, "2: GET /api/profile & GET /api/links", False),
        (5.0, 7.0, 2.8, "3: query active links & image urls", False),
        (7.0, 5.0, 2.2, "4: return JSON payload & CDN images", True),
        (5.0, 3.0, 1.6, "5: render bio link & interactive cards", True),
        (1.0, 3.0, 1.0, "6: click card -> trigger BottomSheet/Lightbox", False)
    ]
    for src, dst, cy, label, dashed in calls17:
        ls = '--' if dashed else '-'
        ax.annotate('', xy=(dst, cy), xytext=(src, cy), arrowprops=dict(arrowstyle="->", lw=1.2, color='#1e293b', ls=ls))
        ax.text((src+dst)/2, cy+0.12, label, ha='center', va='center', fontsize=7, color='#0f172a')
    ax.set_xlim(0, 8)
    ax.set_ylim(0.5, 5.5)
    save_fig(fig, "gambar17_sequence_akses_publik.png")

    # 18. Wireframe Halaman Publik
    fig, ax = plt.subplots(figsize=(5, 8.5))
    ax.axis('off')
    phone18 = patches.FancyBboxPatch((0.5, 0.5), 4.0, 7.5, boxstyle="round,pad=0.2", fc='#0f172a', ec='#334155', lw=2)
    ax.add_patch(phone18)
    screen18 = patches.Rectangle((0.7, 0.8), 3.6, 6.9, fc='#020617', ec='none')
    ax.add_patch(screen18)
    avatar18 = patches.Circle((2.5, 6.7), 0.5, fc='#334155', ec='#38bdf8', lw=1.5)
    ax.add_patch(avatar18)
    ax.text(2.5, 6.7, "LOGO", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
    ax.text(2.5, 6.0, "Lido Lake Resort", ha='center', va='center', color='white', fontweight='bold', fontsize=9.5)
    ax.text(2.5, 5.65, "Lido Lake Resort by MNC Hotel", ha='center', va='center', color='#94a3b8', fontsize=7)
    links18 = [
        ("Beverages Menu (Gallery)", "#0284c7"),
        ("Wellness (Gallery)", "#0284c7"),
        ("Wine Menu - 2026 (Gallery)", "#0284c7"),
        ("Official WhatsApp", "#10b981"),
        ("Official Website", "#3b82f6"),
        ("Find Us on Instagram", "#ec4899"),
        ("Find Us on YouTube", "#ef4444")
    ]
    ly18 = 5.0
    for title, col in links18:
        btn = patches.FancyBboxPatch((1.0, ly18-0.2), 3.0, 0.4, boxstyle="round,pad=0.08", fc='#1e293b', ec=col, lw=1.2)
        ax.add_patch(btn)
        ax.text(2.5, ly18, title, ha='center', va='center', color='white', fontsize=7.2, fontweight='bold')
        ly18 -= 0.55
    ax.text(2.5, 1.0, "Footer / Copyright Lido Lake Resort", ha='center', va='center', color='#64748b', fontsize=6)
    ax.set_xlim(0, 5)
    ax.set_ylim(0.2, 8.5)
    save_fig(fig, "gambar18_wireframe_publik.png")

    # 19. Wireframe Bottom Sheet
    fig, ax = plt.subplots(figsize=(5, 8.5))
    ax.axis('off')
    phone = patches.FancyBboxPatch((0.5, 0.5), 4.0, 7.5, boxstyle="round,pad=0.2", fc='#0f172a', ec='#334155', lw=2)
    ax.add_patch(phone)
    screen = patches.Rectangle((0.7, 0.8), 3.6, 6.9, fc='#1e293b', ec='none')
    ax.add_patch(screen)
    # Overlay dim
    dim = patches.Rectangle((0.7, 4.0), 3.6, 3.7, fc='#020617', alpha=0.7)
    ax.add_patch(dim)
    # Bottom Sheet
    sheet = patches.FancyBboxPatch((0.7, 0.8), 3.6, 3.8, boxstyle="round,pad=0.1", fc='#0f172a', ec='#38bdf8', lw=1.5)
    ax.add_patch(sheet)
    handle = patches.FancyBboxPatch((2.2, 4.3), 0.6, 0.08, boxstyle="round,pad=0.02", fc='#64748b')
    ax.add_patch(handle)
    ax.text(2.5, 4.0, "Beverages Menu - Gallery", ha='center', va='center', color='white', fontweight='bold', fontsize=8.5)
    ax.text(2.5, 3.7, "Sentuh foto untuk memperbesar (Lightbox)", ha='center', va='center', color='#94a3b8', fontsize=6.5)
    # Grid thumbnails
    grid_coords = [(1.1, 2.7), (2.0, 2.7), (2.9, 2.7), (1.1, 1.8), (2.0, 1.8), (2.9, 1.8), (1.1, 0.9), (2.0, 0.9), (2.9, 0.9)]
    for gx, gy in grid_coords:
        thumb = patches.Rectangle((gx, gy), 0.8, 0.8, fc='#334155', ec='#64748b')
        ax.add_patch(thumb)
        ax.text(gx+0.4, gy+0.4, "IMG", ha='center', va='center', color='#94a3b8', fontsize=6)
    ax.set_xlim(0, 5)
    ax.set_ylim(0.2, 8.5)
    save_fig(fig, "gambar19_wireframe_bottomsheet.png")

    # 20. Wireframe Lightbox
    fig, ax = plt.subplots(figsize=(5, 8.5))
    ax.axis('off')
    phone = patches.FancyBboxPatch((0.5, 0.5), 4.0, 7.5, boxstyle="round,pad=0.2", fc='#020617', ec='#334155', lw=2)
    ax.add_patch(phone)
    screen = patches.Rectangle((0.7, 0.8), 3.6, 6.9, fc='#000000', ec='none')
    ax.add_patch(screen)
    # Close button
    ax.text(3.9, 7.3, "X", ha='center', va='center', color='white', fontsize=12, fontweight='bold')
    # Large image preview
    large_img = patches.Rectangle((0.9, 2.5), 3.2, 4.2, fc='#1e293b', ec='#38bdf8', lw=1.2)
    ax.add_patch(large_img)
    ax.text(2.5, 4.6, "[ Full HD Image Viewer ]\nBeverages Menu #1", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
    # Nav arrows
    ax.text(1.1, 4.6, "<", ha='center', va='center', color='#38bdf8', fontsize=14, fontweight='bold')
    ax.text(3.9, 4.6, ">", ha='center', va='center', color='#38bdf8', fontsize=14, fontweight='bold')
    ax.text(2.5, 2.1, "1 dari 16 Foto", ha='center', va='center', color='#94a3b8', fontsize=7.5)
    ax.set_xlim(0, 5)
    ax.set_ylim(0.2, 8.5)
    save_fig(fig, "gambar20_wireframe_lightbox.png")

    # 21. Wireframe Login Admin
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.axis('off')
    desktop = patches.Rectangle((0.5, 0.5), 5.0, 4.0, fc='#0f172a', ec='#334155', lw=2)
    ax.add_patch(desktop)
    card = patches.FancyBboxPatch((1.5, 1.0), 3.0, 3.0, boxstyle="round,pad=0.1", fc='#1e293b', ec='#38bdf8', lw=1.5)
    ax.add_patch(card)
    ax.text(3.0, 3.6, "LIDO LAKE RESORT", ha='center', va='center', color='#38bdf8', fontweight='bold', fontsize=9.5)
    ax.text(3.0, 3.3, "Panel Admin Login", ha='center', va='center', color='#94a3b8', fontsize=8)
    # Form fields
    u_field = patches.FancyBboxPatch((1.8, 2.6), 2.4, 0.35, boxstyle="square,pad=0.04", fc='#0f172a', ec='#475569')
    ax.add_patch(u_field)
    ax.text(1.9, 2.78, "Username...", va='center', color='#64748b', fontsize=7)
    p_field = patches.FancyBboxPatch((1.8, 2.0), 2.4, 0.35, boxstyle="square,pad=0.04", fc='#0f172a', ec='#475569')
    ax.add_patch(p_field)
    ax.text(1.9, 2.18, "Password...", va='center', color='#64748b', fontsize=7)
    btn_l = patches.FancyBboxPatch((1.8, 1.3), 2.4, 0.4, boxstyle="round,pad=0.05", fc='#2563eb', ec='#1d4ed8')
    ax.add_patch(btn_l)
    ax.text(3.0, 1.5, "Masuk ke Dashboard", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
    ax.set_xlim(0, 6)
    ax.set_ylim(0.2, 4.8)
    save_fig(fig, "gambar21_wireframe_login.png")

    # 22. Wireframe Dashboard Admin
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.axis('off')
    desktop = patches.Rectangle((0.5, 0.5), 6.0, 4.0, fc='#0f172a', ec='#334155', lw=2)
    ax.add_patch(desktop)
    # Header
    hdr = patches.Rectangle((0.5, 3.8), 6.0, 0.7, fc='#1e293b', ec='#334155')
    ax.add_patch(hdr)
    ax.text(1.0, 4.15, "Lido Lake Resort - Admin CMS", va='center', color='white', fontweight='bold', fontsize=8.5)
    ax.text(5.8, 4.15, "[ Logout ]", ha='right', va='center', color='#ef4444', fontweight='bold', fontsize=7.5)
    # Tabs
    tab1 = patches.Rectangle((0.8, 3.3), 1.5, 0.35, fc='#2563eb', ec='none')
    tab2 = patches.Rectangle((2.4, 3.3), 1.5, 0.35, fc='#334155', ec='none')
    ax.add_patch(tab1)
    ax.add_patch(tab2)
    ax.text(1.55, 3.48, "Manajemen Link", ha='center', va='center', color='white', fontweight='bold', fontsize=7)
    ax.text(3.15, 3.48, "Profil Resort", ha='center', va='center', color='#94a3b8', fontsize=7)
    # Add link button
    btn_add = patches.FancyBboxPatch((5.0, 3.3), 1.2, 0.35, boxstyle="round,pad=0.04", fc='#10b981', ec='#059669')
    ax.add_patch(btn_add)
    ax.text(5.6, 3.48, "+ Tambah Link", ha='center', va='center', color='white', fontweight='bold', fontsize=7)
    # Table rows
    rows_y = [2.8, 2.3, 1.8, 1.3, 0.8]
    for ry in rows_y:
        rbox = patches.Rectangle((0.8, ry), 5.4, 0.4, fc='#1e293b', ec='#334155')
        ax.add_patch(rbox)
        ax.text(1.0, ry+0.2, "≡  Judul Tautan / Menu Promo", va='center', color='white', fontsize=7)
        ax.text(4.2, ry+0.2, "[Aktif]", va='center', color='#34d399', fontsize=6.5)
        ax.text(5.8, ry+0.2, "Edit  |  Hapus", ha='right', va='center', color='#38bdf8', fontsize=6.5)
    ax.set_xlim(0, 7)
    ax.set_ylim(0.2, 4.8)
    save_fig(fig, "gambar22_wireframe_dashboard.png")

    # 23. Wireframe Modal Tambah/Edit Link
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.axis('off')
    desktop = patches.Rectangle((0.5, 0.5), 5.0, 4.0, fc='#020617', alpha=0.8, ec='none')
    ax.add_patch(desktop)
    modal = patches.FancyBboxPatch((1.0, 0.8), 4.0, 3.4, boxstyle="round,pad=0.1", fc='#1e293b', ec='#38bdf8', lw=1.5)
    ax.add_patch(modal)
    ax.text(1.3, 3.9, "Form Tambah / Edit Link & Galeri", va='center', color='white', fontweight='bold', fontsize=8.5)
    ax.text(4.7, 3.9, "✕", ha='center', va='center', color='#94a3b8', fontsize=9)
    # Input fields
    ax.text(1.3, 3.4, "Tipe Konten:  [ O Link Biasa ]   [ • Galeri Foto Multi-Gambar ]", va='center', color='#cbd5e1', fontsize=7)
    ax.text(1.3, 2.9, "Judul Tautan : [ Input judul... ]", va='center', color='#cbd5e1', fontsize=7)
    ax.text(1.3, 2.4, "URL Target   : [ https://... ]", va='center', color='#cbd5e1', fontsize=7)
    ax.text(1.3, 1.9, "Deskripsi    : [ Deskripsi singkat... ]", va='center', color='#cbd5e1', fontsize=7)
    # Buttons
    b_cancel = patches.FancyBboxPatch((2.6, 1.1), 1.0, 0.4, boxstyle="round,pad=0.04", fc='#475569')
    b_save = patches.FancyBboxPatch((3.7, 1.1), 1.0, 0.4, boxstyle="round,pad=0.04", fc='#2563eb')
    ax.add_patch(b_cancel)
    ax.add_patch(b_save)
    ax.text(3.1, 1.3, "Batal", ha='center', va='center', color='white', fontsize=7.5)
    ax.text(4.2, 1.3, "Simpan", ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
    ax.set_xlim(0, 6)
    ax.set_ylim(0.4, 4.6)
    save_fig(fig, "gambar23_wireframe_modal_link.png")

    # 24. Wireframe Form Profil Admin
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.axis('off')
    desktop = patches.Rectangle((0.5, 0.5), 5.0, 4.0, fc='#0f172a', ec='#334155', lw=2)
    ax.add_patch(desktop)
    card = patches.FancyBboxPatch((1.0, 0.8), 4.0, 3.4, boxstyle="round,pad=0.1", fc='#1e293b', ec='#334155', lw=1.2)
    ax.add_patch(card)
    ax.text(1.3, 3.8, "Pengaturan Profil & Branding Resort", va='center', color='white', fontweight='bold', fontsize=8.5)
    # Avatar preview
    av = patches.Circle((1.8, 3.0), 0.4, fc='#334155', ec='#38bdf8', lw=1.2)
    ax.add_patch(av)
    ax.text(1.8, 3.0, "LOGO", ha='center', va='center', color='white', fontsize=7)
    b_up = patches.FancyBboxPatch((2.4, 2.8), 1.5, 0.35, boxstyle="round,pad=0.04", fc='#0284c7')
    ax.add_patch(b_up)
    ax.text(3.15, 2.98, "Unggah Logo Baru", ha='center', va='center', color='white', fontsize=6.8)
    # Inputs
    ax.text(1.3, 2.2, "Nama Tampilan : [ Lido Lake Resort ]", va='center', color='#cbd5e1', fontsize=7)
    ax.text(1.3, 1.7, "Bio / Deskripsi : [ Lido Lake Resort by MNC Hotel ]", va='center', color='#cbd5e1', fontsize=7)
    b_save_p = patches.FancyBboxPatch((3.5, 1.0), 1.2, 0.4, boxstyle="round,pad=0.04", fc='#10b981')
    ax.add_patch(b_save_p)
    ax.text(4.1, 1.2, "Simpan Profil", ha='center', va='center', color='white', fontweight='bold', fontsize=7.5)
    ax.set_xlim(0, 6)
    ax.set_ylim(0.4, 4.6)
    save_fig(fig, "gambar24_wireframe_profil.png")

if __name__ == '__main__':
    print("Generating comprehensive diagram set...")
    gen_all()
    print("All diagrams generated successfully!")
