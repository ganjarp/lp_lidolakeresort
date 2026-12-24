import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

BASE_DIR = r"c:\laragon\www\lp-lidoresort"
ASSETS_DIR = os.path.join(BASE_DIR, "report_assets")
OUTPUT_DOCX = os.path.join(BASE_DIR, "Laporan_PKMI_LidoLakeResort_GanjarPutraPerkasa.docx")

def create_full_report():
    print("Mulai menyusun dokumen Laporan PKMI Word...")
    doc = docx.Document()
    
    # ── Page Setup (A4, Left 4cm, Top 3cm, Right 3cm, Bottom 3cm) ──
    for section in doc.sections:
        section.page_width = Inches(8.27)   # A4 width
        section.page_height = Inches(11.69) # A4 height
        section.top_margin = Inches(1.18)   # 3 cm
        section.bottom_margin = Inches(1.18)# 3 cm
        section.left_margin = Inches(1.57)  # 4 cm
        section.right_margin = Inches(1.18) # 3 cm

    # Default Style font
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0, 0, 0)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.space_after = Pt(4)

    def add_p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=4, line_spacing=1.5, bold=False, italic=False, size=12, indent=True):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if indent and align == WD_ALIGN_PARAGRAPH.JUSTIFY:
            p.paragraph_format.first_line_indent = Inches(0.4) # 1 cm
        if text:
            run = p.add_run(text)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(size)
            run.bold = bold
            run.italic = italic
            run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_heading_bab(bab_num, bab_title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.keep_with_next = True
        
        run1 = p.add_run(f"BAB {bab_num}\n")
        run1.bold = True
        run1.font.size = Pt(14)
        run1.font.name = 'Times New Roman'
        
        run2 = p.add_run(bab_title.upper())
        run2.bold = True
        run2.font.size = Pt(14)
        run2.font.name = 'Times New Roman'
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        return p

    def add_h4(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        return p

    def add_img(filename, caption, width_in=4.8):
        img_path = os.path.join(ASSETS_DIR, filename)
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(3)
            p_img.paragraph_format.keep_with_next = True
            run_img = p_img.add_run()
            run_img.add_picture(img_path, width=Inches(width_in))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(8)
            run_cap = p_cap.add_run(caption)
            run_cap.font.name = 'Times New Roman'
            run_cap.font.size = Pt(10)
            run_cap.italic = True
        else:
            print(f"Warning: Image not found {img_path}")

    def add_table_custom(caption, headers, rows, col_widths=None):
        if caption:
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_cap.paragraph_format.space_before = Pt(8)
            p_cap.paragraph_format.space_after = Pt(4)
            p_cap.paragraph_format.keep_with_next = True
            run_cap = p_cap.add_run(caption)
            run_cap.font.name = 'Times New Roman'
            run_cap.font.size = Pt(11)
            run_cap.bold = True
            
        table = doc.add_table(rows=len(rows)+1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Style header
        hdr_cells = table.rows[0].cells
        for i, h in enumerate(headers):
            hdr_cells[i].text = h
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.bold = True
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10)
            # cell shading
            tcPr = hdr_cells[i]._element.get_or_add_tcPr()
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E2E8F0"/>')
            tcPr.append(shd)
            
        for r_idx, row_data in enumerate(rows):
            row_cells = table.rows[r_idx+1].cells
            for c_idx, val in enumerate(row_data):
                row_cells[c_idx].text = str(val)
                p = row_cells[c_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.0
                if c_idx == 0 or len(str(val)) <= 10:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(9.5)
                    
        # Border
        tblPr = table._element.xpath('w:tblPr')
        if tblPr:
            borders = parse_xml(
                f'<w:tblBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
                f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
                f'<w:left w:val="none"/>'
                f'<w:right w:val="none"/>'
                f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
                f'<w:insideV w:val="none"/>'
                f'</w:tblBorders>'
            )
            tblPr[0].append(borders)
            
        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(2)
        p_after.paragraph_format.space_after = Pt(6)

    # ═════════════════════════════════════════════════════════════════════
    # 1. COVER PAGE
    # ═════════════════════════════════════════════════════════════════════
    p_cov_title = add_p("LAPORAN PRAKTEK KERJA MAGANG INDUSTRI", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=24, space_after=12, line_spacing=1.1, bold=True, size=14, indent=False)
    add_p("Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12, line_spacing=1.2, bold=True, size=13, indent=False)
    add_p("(Studi kasus: Lido Lake Resort by MNC Hotel)", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=36, line_spacing=1.0, bold=True, size=12, indent=False)
    
    add_p("Oleh :", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=6, line_spacing=1.0, bold=False, size=12, indent=False)
    add_p("Ganjar Putra Perkasa", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.0, bold=True, size=12, indent=False)
    add_p("085022018", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=36, line_spacing=1.0, bold=True, size=12, indent=False)
    
    # Logo
    logo_path = os.path.join(ASSETS_DIR, "logo_unpak.png")
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(12)
        p_logo.paragraph_format.space_after = Pt(36)
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, width=Inches(2.2))
        
    add_p("PROGRAM STUDI MANAJEMEN INFORMATIKA", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=4, line_spacing=1.1, bold=True, size=13, indent=False)
    add_p("SEKOLAH VOKASI", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.1, bold=True, size=13, indent=False)
    add_p("UNIVERSITAS PAKUAN", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.1, bold=True, size=13, indent=False)
    add_p("BOGOR", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.1, bold=True, size=13, indent=False)
    add_p("2026", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0, line_spacing=1.1, bold=True, size=13, indent=False)
    
    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 2. HALAMAN PENGESAHAN (i)
    # ═════════════════════════════════════════════════════════════════════
    add_p("i", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("HALAMAN PENGESAHAN", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=24, line_spacing=1.1, bold=True, size=14, indent=False)
    
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.line_spacing = 1.3
    p_meta.paragraph_format.space_after = Pt(18)
    r1 = p_meta.add_run("Judul    : Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel\n")
    r1.font.name = 'Times New Roman'
    r2 = p_meta.add_run("Nama   : Ganjar Putra Perkasa\n")
    r2.font.name = 'Times New Roman'
    r3 = p_meta.add_run("NPM    : 085022018\n")
    r3.font.name = 'Times New Roman'
    
    add_p("Mengesahkan,", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=18, line_spacing=1.0, indent=False)
    
    # Table 2 columns for Pembimbing
    tbl_pem = doc.add_table(rows=3, cols=2)
    tbl_pem.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pem.rows[0].cells[0].text = "Pembimbing II\nLido Lake Resort by MNC Hotel"
    tbl_pem.rows[0].cells[1].text = "Pembimbing I\nSekolah Vokasi Universitas Pakuan"
    tbl_pem.rows[1].cells[0].text = "\n\n\n"
    tbl_pem.rows[1].cells[1].text = "\n\n\n"
    tbl_pem.rows[2].cells[0].text = "Heru Prasetyo, S.Kom.\nIT & Digital MarCom Supervisor"
    tbl_pem.rows[2].cells[1].text = "Halimah Tus Sa’diah, M.Kom.\nNIDN: 0418048901"
    for r in tbl_pem.rows:
        for c in r.cells:
            for p in c.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.1
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                    
    add_p("", space_before=18, space_after=6)
    add_p("Mengetahui,", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=4, line_spacing=1.0, indent=False)
    add_p("Ketua Program Studi Manajemen Informatika\nSekolah Vokasi Universitas Pakuan,", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=48, line_spacing=1.1, indent=False)
    add_p("Dian Kartika Utami, M.Kom.\nNIK: 10316024722", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0, line_spacing=1.1, bold=True, indent=False)
    
    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 3. HALAMAN PENGESAHAN KONFIRMASI REVISI (ii)
    # ═════════════════════════════════════════════════════════════════════
    add_p("ii", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("HALAMAN PENGESAHAN\nKONFIRMASI REVISI", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=24, line_spacing=1.1, bold=True, size=14, indent=False)
    
    p_meta2 = doc.add_paragraph()
    p_meta2.paragraph_format.line_spacing = 1.3
    p_meta2.paragraph_format.space_after = Pt(24)
    r1 = p_meta2.add_run("Judul    : Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel\n")
    r1.font.name = 'Times New Roman'
    r2 = p_meta2.add_run("Nama   : Ganjar Putra Perkasa\n")
    r2.font.name = 'Times New Roman'
    r3 = p_meta2.add_run("NPM    : 085022018\n")
    r3.font.name = 'Times New Roman'
    
    add_p("Mengesahkan,", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=24, line_spacing=1.0, indent=False)
    
    tbl_rev = doc.add_table(rows=3, cols=2)
    tbl_rev.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_rev.rows[0].cells[0].text = "Penguji II\nSekolah Vokasi Universitas Pakuan"
    tbl_rev.rows[0].cells[1].text = "Penguji I\nSekolah Vokasi Universitas Pakuan"
    tbl_rev.rows[1].cells[0].text = "\n\n\n\n"
    tbl_rev.rows[1].cells[1].text = "\n\n\n\n"
    tbl_rev.rows[2].cells[0].text = "Halimah Tus Sa’diah, M.Kom."
    tbl_rev.rows[2].cells[1].text = "M. Saad Nurul Ishlah, M.Comp."
    for r in tbl_rev.rows:
        for c in r.cells:
            for p in c.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.1
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                    
    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 4. KATA PENGANTAR (iii)
    # ═════════════════════════════════════════════════════════════════════
    add_p("iii", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("KATA PENGANTAR", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    add_p("Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa, karena atas berkat, rahmat, dan karunia-Nya yang melimpah, penulis dapat menyelesaikan penyusunan Laporan Praktik Kerja Magang Industri (PKMI) ini dengan judul \"Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel\" tepat pada waktunya.")
    add_p("Penulis menyadari bahwa proses penyusunan laporan magang ini tidak akan dapat terwujud tanpa adanya bantuan, bimbingan, arahan, serta dukungan moril maupun materiil dari berbagai pihak, baik dari lingkungan akademik Program Studi Manajemen Informatika Sekolah Vokasi Universitas Pakuan maupun dari pihak manajemen Lido Lake Resort by MNC Hotel. Oleh karena itu, pada kesempatan yang berbahagia ini penulis dengan tulus menyampaikan rasa terima kasih dan penghargaan yang setinggi-tingginya kepada:")
    
    poin_kp = [
        "Halimah Tus Sa’diah, M.Kom. selaku dosen pembimbing akademik yang telah meluangkan waktu, tenaga, pemikiran, serta bimbingan yang sangat berharga dalam mengarahkan penulis menyelesaikan sistem dan laporan magang ini.",
        "Heru Prasetyo, S.Kom. selaku pembimbing lapangan di Lido Lake Resort by MNC Hotel yang telah memberikan kesempatan, arahan teknis, bimbingan praktis, dan wawasan dunia kerja profesional di industri perhotelan dan pariwisata.",
        "Dr. Lia Dahlia Iryani, S.E., M.Si. selaku Dekan Sekolah Vokasi Universitas Pakuan.",
        "Dian Kartika Utami, M.Kom. selaku Ketua Program Studi Manajemen Informatika Sekolah Vokasi Universitas Pakuan yang senantiasa memfasilitasi kelancaran studi mahasiswa.",
        "M. Saad Nurul Ishlah, M.Comp. selaku dosen penguji yang telah memberikan kritik, masukan konstruktif, serta saran perbaikan demi kesempurnaan laporan magang ini.",
        "Seluruh jajaran manajemen, tim IT, dan tim Marketing Communication di Lido Lake Resort by MNC Hotel yang telah membantu memfasilitasi kebutuhan data, pengujian aplikasi, dan dukungan penuh selama penulis menjalani magang.",
        "Orang tua dan segenap keluarga tercinta yang senantiasa mendoakan, mencurahkan kasih sayang, serta memberikan dukungan moral dan material tanpa henti demi keberhasilan penulis.",
        "Rekan-rekan seperjuangan mahasiswa Program Studi Manajemen Informatika Sekolah Vokasi Universitas Pakuan angkatan 2022/2023 atas kebersamaan, motivasi, dan diskusinya selama ini."
    ]
    for i, pk in enumerate(poin_kp, 1):
        add_p(f"{i}. {pk}", indent=False, space_before=2, space_after=3)
        
    add_p("Akhir kata, penulis berharap semoga Tuhan Yang Maha Esa berkenan membalas seluruh kebaikan dan keikhlasan dari semua pihak yang telah membantu. Penulis berharap laporan ini dapat memberikan manfaat nyata bagi pengembangan ilmu pengetahuan di bidang teknologi informasi serta memberikan kontribusi praktis yang bernilai guna bagi Lido Lake Resort by MNC Hotel.")
    
    add_p("Bogor, 16 Januari 2026\n\n\nPenulis,\nGanjar Putra Perkasa", align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=18, space_after=0, indent=False)
    
    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 5. DAFTAR ISI (iv - v)
    # ═════════════════════════════════════════════════════════════════════
    add_p("iv", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("DAFTAR ISI", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    daftar_isi_items = [
        ("HALAMAN PENGESAHAN", "i", True),
        ("HALAMAN PENGESAHAN KONFIRMASI REVISI", "ii", True),
        ("KATA PENGANTAR", "iii", True),
        ("DAFTAR ISI", "iv", True),
        ("DAFTAR GAMBAR", "vi", True),
        ("DAFTAR TABEL", "viii", True),
        ("DAFTAR LAMPIRAN", "ix", True),
        ("BAB I PENDAHULUAN", "1", True),
        ("   1.1 Latar Belakang", "1", False),
        ("   1.2 Tujuan", "2", False),
        ("   1.3 Ruang Lingkup", "2", False),
        ("   1.4 Manfaat", "2", False),
        ("BAB II TINJAUAN INSTANSI DAN PUSTAKA", "3", True),
        ("   2.1 Tinjauan Instansi", "3", False),
        ("       2.1.1 Sejarah Instansi", "3", False),
        ("       2.1.2 Visi Misi Instansi", "3", False),
        ("       2.1.3 Struktur Organisasi Instansi", "4", False),
        ("       2.1.4 Dokumentasi PKMI", "4", False),
        ("   2.2 Tinjauan Pustaka", "5", False),
        ("       2.2.1 Landing Page dan Dynamic Link in Bio", "5", False),
        ("       2.2.2 Website & Single Page Application (SPA)", "5", False),
        ("       2.2.3 Next.js & React Framework", "5", False),
        ("       2.2.4 TypeScript", "5", False),
        ("       2.2.5 Supabase & Relational Database (PostgreSQL / MySQL)", "6", False),
        ("       2.2.6 Tailwind CSS & Laragon Environment", "6", False),
        ("       2.2.7 Keamanan Autentikasi (JWT & Bcrypt Hashing)", "6", False),
        ("   2.3 Penelitian Terdahulu", "7", False),
        ("   2.4 Tabel Perbandingan", "8", False),
        ("BAB III TAHAP PELAKSANAAN PKMI", "9", True),
        ("   3.1 Metode Pelaksanaan", "9", False),
        ("       3.1.1 Perencanaan", "9", False),
        ("       3.1.2 Analisis", "9", False),
        ("       3.1.3 Desain", "13", False),
        ("             3.1.3.1 Perancangan Sistem Secara Umum", "13", False),
        ("             3.1.3.2 Perancangan User Interface", "20", False),
        ("       3.1.4 Implementasi", "23", False),
        ("       3.1.5 Pengujian", "23", False),
        ("       3.1.6 Pemeliharaan", "23", False),
        ("   3.2 Tahap atau Metode Pelaksanaan", "23", False),
        ("   3.3 Waktu dan Tempat Pelaksanaan", "24", False),
        ("BAB IV HASIL DAN PEMBAHASAN", "25", True),
        ("   4.1 Hasil", "25", False),
        ("       4.1.1 Halaman Admin (CMS Panel)", "25", False),
        ("       4.1.2 Halaman Publik (Landing Page Interaktif)", "28", False),
        ("   4.2 Pembahasan", "31", False),
        ("       4.2.1 Uji Coba Struktural", "31", False),
        ("       4.2.2 Uji Coba Fungsional", "31", False),
        ("       4.2.3 Uji Coba Validasi", "32", False),
        ("BAB V PENUTUP", "33", True),
        ("   5.1 Kesimpulan", "33", False),
        ("   5.2 Saran", "33", False),
        ("DAFTAR PUSTAKA", "34", True),
        ("LAMPIRAN", "35", True)
    ]
    
    for title, page_no, is_bold in daftar_isi_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(title)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        r_t.bold = is_bold
        
        # Add dotted leader manually
        dots_count = max(5, 75 - len(title) - len(page_no))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Times New Roman'
        r_dots.font.size = Pt(9)
        r_dots.font.color.rgb = RGBColor(148, 163, 184)
        
        r_p = p.add_run(page_no)
        r_p.font.name = 'Times New Roman'
        r_p.font.size = Pt(11)
        r_p.bold = is_bold

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 6. DAFTAR GAMBAR (vi - vii)
    # ═════════════════════════════════════════════════════════════════════
    add_p("vi", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("DAFTAR GAMBAR", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    daftar_gambar_items = [
        ("Gambar 1. Struktur Organisasi Lido Lake Resort by MNC Hotel", "4"),
        ("Gambar 2. Presentasi Konsep Sistem Bersama Tim IT & Marcom", "4"),
        ("Gambar 3. Presentasi Akhir dan Serah Terima Sistem", "4"),
        ("Gambar 4. SDLC (System Development Life Cycle) Model Waterfall", "9"),
        ("Gambar 5. Analisis Sistem yang Sedang Berjalan (Layanan Bio Link Lama)", "11"),
        ("Gambar 6. Analisis Sistem yang Akan Dikembangkan (Next.js & Supabase)", "12"),
        ("Gambar 7. Use Case Diagram Sistem Lido Lake Resort", "13"),
        ("Gambar 8. Class Diagram Basis Data (Admins, Profile, Links, Link Images)", "14"),
        ("Gambar 9. Activity Diagram Login Admin", "15"),
        ("Gambar 10. Activity Diagram Akses Link & Promo oleh Pengunjung", "15"),
        ("Gambar 11. Activity Diagram Interaksi Galeri & Lightbox Pengunjung", "16"),
        ("Gambar 12. Activity Diagram Kelola Data Link oleh Admin", "16"),
        ("Gambar 13. Activity Diagram Kelola Galeri Gambar oleh Admin", "17"),
        ("Gambar 14. Activity Diagram Kelola Profil Bio & Unggah Avatar Resort", "17"),
        ("Gambar 15. Sequence Diagram Login Admin", "18"),
        ("Gambar 16. Sequence Diagram Kelola Data Link & Galeri", "19"),
        ("Gambar 17. Sequence Diagram Akses Pengunjung Publik", "19"),
        ("Gambar 18. Rancangan Antarmuka (Wireframe) Halaman Publik Landing Page", "20"),
        ("Gambar 19. Rancangan Antarmuka (Wireframe) Bottom Sheet Detail Link", "20"),
        ("Gambar 20. Rancangan Antarmuka (Wireframe) Lightbox Gallery Viewer", "21"),
        ("Gambar 21. Rancangan Antarmuka (Wireframe) Halaman Login Admin", "21"),
        ("Gambar 22. Rancangan Antarmuka (Wireframe) Dashboard Manajemen Link Admin", "22"),
        ("Gambar 23. Rancangan Antarmuka (Wireframe) Modal Tambah/Edit Link & Galeri", "22"),
        ("Gambar 24. Rancangan Antarmuka (Wireframe) Pengaturan Profil Resort Admin", "23"),
        ("Gambar 25. Halaman Login Admin (Implementasi Glassmorphism UI)", "25"),
        ("Gambar 26. Halaman Dashboard Admin - Tab Manajemen Link", "26"),
        ("Gambar 27. Halaman Modal Tambah & Edit Link/Galeri Admin", "27"),
        ("Gambar 28. Halaman Dashboard Admin - Tab Pengaturan Profil & Avatar", "27"),
        ("Gambar 29. Halaman Publik - Tampilan Mobile Landing Page", "28"),
        ("Gambar 30. Halaman Publik - Tampilan Desktop Layar Lebar", "29"),
        ("Gambar 31. Halaman Publik - Tampilan Bottom Sheet Interaktif", "30"),
        ("Gambar 32. Halaman Publik - Tampilan Lightbox Photo Viewer Fullscreen", "30")
    ]
    for cap, page_no in daftar_gambar_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(cap)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        
        dots_count = max(4, 76 - len(cap) - len(page_no))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Times New Roman'
        r_dots.font.size = Pt(9)
        r_dots.font.color.rgb = RGBColor(148, 163, 184)
        
        r_p = p.add_run(page_no)
        r_p.font.name = 'Times New Roman'
        r_p.font.size = Pt(11)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # 7. DAFTAR TABEL & DAFTAR LAMPIRAN (viii - ix)
    # ═════════════════════════════════════════════════════════════════════
    add_p("viii", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, line_spacing=1.0, indent=False)
    add_p("DAFTAR TABEL", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    daftar_tabel_items = [
        ("Tabel 1. Perbandingan Penelitian Terdahulu", "8"),
        ("Tabel 2. Alur Proses Sistem yang Sedang Berjalan (Bio Link Pihak Ketiga)", "10"),
        ("Tabel 3. Alur Sistem yang Akan Dikembangkan (Next.js Landing Page)", "12")
    ]
    for cap, page_no in daftar_tabel_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(cap)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        dots_count = max(4, 76 - len(cap) - len(page_no))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Times New Roman'
        r_dots.font.size = Pt(9)
        r_dots.font.color.rgb = RGBColor(148, 163, 184)
        r_p = p.add_run(page_no)
        r_p.font.name = 'Times New Roman'
        r_p.font.size = Pt(11)
        
    add_p("", space_before=24, space_after=12)
    add_p("DAFTAR LAMPIRAN", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    daftar_lampiran_items = [
        ("Lampiran 1. Transkrip Wawancara Analisis Kebutuhan Sistem", "35"),
        ("Lampiran 2. Hasil Uji Coba Struktural (White Box Architecture)", "37"),
        ("Lampiran 3. Hasil Uji Coba Fungsional (Black Box Testing)", "38"),
        ("Lampiran 4. Hasil Uji Coba Validasi Data Input - Output", "40"),
        ("Lampiran 5. Surat Permohonan PKMI dari Universitas Pakuan", "42"),
        ("Lampiran 6. Surat Balasan dan Penerimaan PKMI Lido Lake Resort", "43"),
        ("Lampiran 7. Sertifikat Selesai Praktik Kerja Magang Industri (PKMI)", "44"),
        ("Lampiran 8. Surat Keterangan Selesai Magang & Penilaian Industri", "45"),
        ("Lampiran 9. Dokumentasi Foto Kegiatan PKMI di Lido Lake Resort", "46")
    ]
    for cap, page_no in daftar_lampiran_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(cap)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        dots_count = max(4, 76 - len(cap) - len(page_no))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Times New Roman'
        r_dots.font.size = Pt(9)
        r_dots.font.color.rgb = RGBColor(148, 163, 184)
        r_p = p.add_run(page_no)
        r_p.font.name = 'Times New Roman'
        r_p.font.size = Pt(11)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # BAB I PENDAHULUAN
    # ═════════════════════════════════════════════════════════════════════
    add_heading_bab("I", "PENDAHULUAN")
    
    add_h2("1.1 Latar Belakang")
    add_p("Perkembangan teknologi informasi dan komunikasi di era Revolusi Industri 4.0 dan Society 5.0 telah memberikan dampak transformasi yang sangat masif di berbagai sektor industri, termasuk pada industri perhotelan, pariwisata, dan hospitality (Buhalis & Leung, 2018). Persaingan bisnis perhotelan modern menuntut setiap pelaku usaha untuk mengoptimalkan kanal pemasaran digital (digital marketing) secara efektif, responsif, dan interaktif guna menjangkau pelanggan potensial secara luas (Santoso & Fitriani, 2024). Kehadiran platform media sosial seperti Instagram, TikTok, Facebook, dan WhatsApp Business telah menjadi saluran utama dalam membangun interaksi langsung (direct engagement), memperkenalkan fasilitas akomodasi, serta mempromosikan penawaran khusus kepada calon wisatawan (Chaffey & Ellis-Chadwick, 2019).")
    
    add_p("Lido Lake Resort by MNC Hotel merupakan hotel dan resor bintang lima terkemuka di bawah naungan PT MNC Land Tbk yang terletak di kawasan strategis Kawasan Ekonomi Khusus (KEK) Pariwisata MNC Lido City, Bogor, Jawa Barat. Memiliki panorama alam danau Lido yang asri berlatarkan kemegahan Gunung Salak dan Gunung Gede Pangrango, resor ini menawarkan berbagai fasilitas premium, mulai dari akomodasi kamar mewah, restoran fine dining, ruang pertemuan (meeting rooms & ballroom), fasilitas outbound dan wellness, hingga pusat rekreasi keluarga terpadu. Untuk mempertahankan citra merek yang prestisius serta menggaet pangsa pasar wisatawan domestik maupun mancanegara, divisi Marketing Communication (MarCom) dan Information Technology (IT) Lido Lake Resort aktif menyelenggarakan kampanye promosi digital secara intensif melalui berbagai platform media sosial.")
    
    add_p("Namun demikian, dalam implementasi pemasaran digital saat ini, Lido Lake Resort masih menghadapi kendala operasional pada gerbang utama navigasi tautan media sosial (link-in-bio). Sebelumnya, resort mengandalkan layanan bio link pihak ketiga (seperti Linktree versi umum). Berdasarkan hasil observasi dan wawancara dengan tim internal marketing resort, layanan konvensional pihak ketiga tersebut memiliki sejumlah keterbatasan yang cukup krusial:")
    
    add_p("1. Keterbatasan Visual Branding dan Personalisasi: Tampilan layout template pihak ketiga bersifat generik, kaku, dan tidak sepenuhnya mampu mencerminkan kemewahan identitas visual resor bintang lima (luxury resort branding).", indent=False)
    add_p("2. Biaya Berlangganan Tinggi untuk Fitur Lanjutan: Fitur-fitur esensial seperti kustomisasi domain mandiri, integrasi galeri multimedia berkualitas tinggi, dan analytics premium memerlukan biaya langganan bulanan berkelanjutan yang cukup membebani efisiensi anggaran operasional.", indent=False)
    add_p("3. Ketiadaan Manajemen Galeri Multimedia Terpadu: Layanan lama hanya mendukung tombol tautan teks statis sederhana. Calon tamu yang ingin melihat menu minuman (Beverages Menu), wine collection, paket spa (Wellness), atau foto kamar terpaksa harus dialihkan ke dokumen PDF eksternal yang lambat dimuat atau harus menghubungi staf reservasi secara terpisah.", indent=False)
    add_p("4. Ketergantungan Infrastruktur Eksternal dan Kontrol Data: Data tautan, interaksi pengguna, dan aset gambar tersimpan di server pihak ketiga sehingga tim IT resort tidak memiliki kendali penuh atas keamanan data, kecepatan caching, serta integrasi sistem basis data lokal internal perusahaan.", indent=False)
    
    add_p("Menjawab permasalahan di atas, diperlukan sebuah terobosan sistem digital mandiri berupa \"Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel\". Sistem ini dirancang sebagai platform web modern bergaya \"Link in Bio / Linktree Clone\" eksklusif yang dikembangkan menggunakan framework mutakhir Next.js 16 (App Router), React 19, TypeScript, styling modern Tailwind CSS, serta terintegrasi dengan backend database dan penyimpanan media Supabase (BaaS) dan database MySQL lokal Laragon.")
    
    add_p("Platform ini dilengkapi dengan fitur unggulan berupa Bottom Sheet interaktif yang memungkinkan pengunjung membuka pratinjau menu atau informasi detail secara instan tanpa berpindah halaman, serta komponen Lightbox Photo Viewer layar penuh untuk menampilkan galeri fasilitas dan promosi dengan kualitas visual tinggi. Di samping antarmuka publik, sistem ini juga menyediakan dashboard Content Management System (CMS) bagi administrator dengan autentikasi keamanan JSON Web Token (JWT) dan enkripsi kata sandi Bcrypt. Melalui dashboard admin ini, staf MarCom dapat dengan mudah menambah tautan baru, mengaktifkan/menonaktifkan promo, mengunggah banyak foto galeri secara simultan ke cloud storage, serta memperbarui bio resort secara real-time tanpa memerlukan intervensi koding ulang. Dengan demikian, sistem ini diharapkan dapat meningkatkan konversi promosi, memperkuat citra eksklusif resor, dan mewujudkan efisiensi pengelolaan kanal digital resort.")

    add_h2("1.2 Tujuan")
    add_p("Adapun tujuan dari pelaksanaan Praktek Kerja Magang Industri (PKMI) ini adalah sebagai berikut:")
    add_p("a. Merancang dan membangun website landing page interaktif berbasis Next.js 16, TypeScript, dan Tailwind CSS sebagai gerbang tautan digital resmi (link-in-bio) bagi Lido Lake Resort by MNC Hotel.", indent=False)
    add_p("b. Mengembangkan sistem Content Management System (CMS) panel admin yang aman, responsif, dan mudah digunakan (user-friendly) untuk mengelola data tautan promosi, galeri foto multimedia, dan profil identitas resor secara mandiri dan real-time.", indent=False)
    add_p("c. Mengintegrasikan teknologi cloud storage dan basis data relasional (Supabase PostgreSQL dan MySQL Laragon) guna memastikan skalabilitas, kecepatan transfer data, dan keandalan penyimpanan aset promosi resort.", indent=False)
    add_p("d. Mengimplementasikan fitur interaktif modern seperti Bottom Sheet dan Lightbox gallery carousel guna memberikan pengalaman berselancar (user experience) yang imersif dan premium bagi para calon tamu.", indent=False)

    add_h2("1.3 Ruang Lingkup")
    add_p("Agar pembahasan dalam laporan magang ini tetap fokus, terarah, dan mendalam sesuai sasaran yang ditetapkan, maka ruang lingkup penelitian dan pengembangan sistem dibatasi pada hal-hal berikut:")
    add_p("a. Sistem yang dibangun mencakup dua antarmuka utama, yaitu Halaman Publik (Landing Page Bio Link) yang dapat diakses oleh seluruh pengguna internet melalui perangkat smartphone maupun desktop, serta Halaman Panel Admin (CMS) yang diperuntukkan bagi tim internal marketing dan IT resort.", indent=False)
    add_p("b. Fitur pada Halaman Publik meliputi pemuatan profil identitas resort (nama, bio, avatar beranimasi, badge terverifikasi), daftar kartu tautan promosi aktif, pemisahan tipe tautan direct link dan galeri multimedia, modal Bottom Sheet interaktif, serta Lightbox photo slider dengan navigasi sentuh (touch/swipe/arrow) resolusi tinggi.", indent=False)
    add_p("c. Fitur pada Halaman Panel Admin mencakup sistem autentikasi login terproteksi JWT dan hash Bcrypt, manajemen CRUD (Create, Read, Update, Delete) tautan, pengaturan urutan tampilan (sorting order), pengalihan status visibilitas link (active/inactive), unggah multi-gambar galeri ke bucket storage, serta pembaruan data profil dan foto avatar resort.", indent=False)
    add_p("d. Pengembangan sistem menggunakan teknologi inti berupa Next.js 16 (Turbopack bundler), React 19, TypeScript, Tailwind CSS, Supabase (PostgreSQL & Storage bucket), serta Laragon sebagai virtual local server environment.", indent=False)
    add_p("e. Pengujian sistem dilakukan menggunakan metode Black Box Testing untuk menguji fungsionalitas antarmuka, uji struktural arsitektur sistem, serta validasi integritas masukan (input-output) data.", indent=False)

    add_h2("1.4 Manfaat")
    add_p("Penyusunan laporan dan implementasi sistem pada kegiatan magang industri ini diharapkan dapat memberikan manfaat yang signifikan bagi berbagai pihak, yaitu:")
    add_p("a. Bagi Penulis:")
    add_p("   1) Menerapkan dan mengasah penguasaan kompetensi akademik di bidang pemrograman web modern (Next.js, TypeScript, REST API, Database Management) secara langsung pada proyek industri nyata.", indent=False)
    add_p("   2) Memahami alur kerja profesional, dinamika kolaborasi, serta kebutuhan komunikasi teknologi di sektor perhotelan dan pariwisata bertaraf internasional.", indent=False)
    add_p("   3) Menghasilkan portofolio proyek perangkat lunak yang komprehensif sebagai bekal kesiapan memasuki dunia kerja profesional.", indent=False)
    add_p("b. Bagi Lido Lake Resort by MNC Hotel:")
    add_p("   1) Memiliki aset platform landing page mandiri yang eksklusif tanpa ketergantungan pada vendor pihak ketiga serta menekan biaya operasional langganan bulanan.", indent=False)
    add_p("   2) Meningkatkan efektivitas promosi digital melalui visualisasi katalog menu dan fasilitas yang jauh lebih atraktif dan interaktif.", indent=False)
    add_p("   3) Mempermudah staf MarCom dalam memperbarui materi promosi secara fleksibel dan seketika melalui panel admin yang intuitif.", indent=False)
    add_p("c. Bagi Sekolah Vokasi Universitas Pakuan:")
    add_p("   1) Mempererat hubungan kemitraan strategis (link and match) antara institusi pendidikan vokasi dengan dunia usaha dan industri (DUDI), khususnya PT MNC Land Tbk.", indent=False)
    add_p("   2) Memberikan referensi studi kasus nyata dalam pengembangan kurikulum manajemen informatika yang selaras dengan kemajuan teknologi industri mutakhir.", indent=False)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # BAB II TINJAUAN INSTANSI DAN PUSTAKA
    # ═════════════════════════════════════════════════════════════════════
    add_heading_bab("II", "TINJAUAN INSTANSI DAN PUSTAKA")
    
    add_h2("2.1 Tinjauan Instansi")
    add_h3("2.1.1 Sejarah Instansi")
    add_p("Lido Lake Resort by MNC Hotel merupakan hotel resor berbintang lima yang dikembangkan di bawah portofolio hospitality PT MNC Land Tbk (MNC Group). Berlokasi di Jalan Raya Bogor - Sukabumi Km. 21, Desa Watesjaya, Kecamatan Cigombong, Kabupaten Bogor, Jawa Barat, kawasan Lido memiliki latar belakang sejarah panjang sebagai salah satu destinasi peristirahatan alam favorit di Jawa Barat sejak era kolonial Belanda pada dekade 1930-an berkat iklim udaranya yang sejuk serta panorama danau alaminya yang memikat.")
    add_p("Seiring dengan pengakuisisian dan revitalisasi besar-besaran oleh MNC Group, kawasan Lido bertransformasi secara spektakuler menjadi Kawasan Ekonomi Khusus (KEK) Pariwisata MNC Lido City dengan luas mencapai 3.000 hektar yang ditetapkan melalui Peraturan Pemerintah Republik Indonesia. Lido Lake Resort hadir sebagai ikon kemewahan utama di kawasan terintegrasi tersebut, menawarkan 101 kamar dan suite elegan dengan pemandangan danau serta lanskap pegunungan yang menakjubkan. Resor ini dilengkapi dengan fasilitas konferensi internasional, kolam renang outdoor, Lido Outbound Camp terluas di Asia Tenggara, pusat kebugaran, restoran Telaga Asri, serta akses langsung ke destinasi wisata rekreasi terpadu MNC Lido City.")
    add_p("Untuk mendukung kelancaran operasional dan pemasaran di era digital, Lido Lake Resort menempatkan divisi teknologi informasi dan komunikasi digital sebagai salah satu pilar penunjang utama dalam melayani ribuan tamu domestik dan korporat setiap bulannya.")

    add_h3("2.1.2 Visi Misi Instansi")
    add_p("Visi:")
    add_p("\"Menjadi resor bintang lima terdepan di Indonesia yang menghadirkan perpaduan sempurna antara kemewahan modern, keindahan alam danau Lido yang lestari, serta keramahtamahan berkelas dunia yang terintegrasi dalam ekosistem KEK MNC Lido City.\"", indent=False, italic=True)
    add_p("Misi:")
    add_p("a. Memberikan pengalaman menginap, berlibur, dan kegiatan MICE (Meeting, Incentive, Convention, Exhibition) yang istimewa melalui fasilitas mutakhir dan pelayanan prima berstandar internasional.", indent=False)
    add_p("b. Menerapkan inovasi teknologi digital secara berkesinambungan guna memperluas jangkauan promosi, mempermudah aksesibilitas reservasi tamu, dan meningkatkan kepuasan pelanggan.", indent=False)
    add_p("c. Mendukung pertumbuhan pariwisata berkelanjutan yang ramah lingkungan serta memberdayakan potensi sumber daya manusia lokal di sekitar wilayah Kabupaten Bogor dan Jawa Barat.", indent=False)
    add_p("d. Menjaga citra brand hospitality MNC Group sebagai penyedia akomodasi terpercaya, berdaya saing tinggi, dan bernilai tambah bagi seluruh pemangku kepentingan.", indent=False)

    add_h3("2.1.3 Struktur Organisasi Instansi")
    add_p("Dalam menjalankan operasional harian dan tata kelola resor, Lido Lake Resort dipimpin oleh seorang General Manager (GM) yang membawahi beberapa divisi fungsional strategis. Bagan struktur organisasi Lido Lake Resort by MNC Hotel disajikan pada Gambar 1.")
    add_img("gambar1_struktur_organisasi.png", "Gambar 1. Struktur Organisasi Lido Lake Resort by MNC Hotel", width_in=5.4)
    add_p("Unit kerja tempat pelaksanaan Praktik Kerja Magang Industri (PKMI) penulis berada di bawah koordinasi divisi IT & Digital Systems Department yang berkolaborasi erat dengan Sales & Marketing Communication Department. Kolaborasi antardivisi ini berfokus pada pengembangan perangkat lunak, optimalisasi aset digital, serta percepatan transformasi kanal digital resor.")

    add_h3("2.1.4 Dokumentasi PKMI")
    add_p("Selama pelaksanaan kegiatan magang di Lido Lake Resort by MNC Hotel, penulis aktif terlibat dalam diskusi perancangan sistem, presentasi konsep antarmuka, hingga demonstrasi akhir dan serah terima sistem kepada manajemen resor. Dokumentasi kegiatan disajikan pada Gambar 2 dan Gambar 3.")
    add_img("gambar2_presentasi_konsep.png", "Gambar 2. Presentasi Konsep Sistem Bersama Tim IT & Marcom", width_in=4.8)
    add_img("gambar3_presentasi_akhir.png", "Gambar 3. Presentasi Akhir dan Serah Terima Sistem", width_in=4.8)

    add_h2("2.2 Tinjauan Pustaka")
    add_h3("2.2.1 Landing Page dan Dynamic Link in Bio")
    add_p("Landing Page merupakan halaman web tunggal yang dirancang secara khusus untuk mengarahkan fokus pengunjung pada tujuan konversi tertentu, baik berupa panggilan untuk bertindak (Call to Action / CTA), pendaftaran, maupun navigasi menuju informasi penting (Nurfadilah, 2022). Dalam ekosistem pemasaran media sosial masa kini, konsep dynamic link in bio (populer melalui platform seperti Linktree) berfungsi sebagai agregator tautan terpusat yang memadatkan seluruh kanal komunikasi, portofolio promosi, dan layanan pemesanan bisnis dalam satu tautan ringkas yang mudah disematkan pada profil bio Instagram atau TikTok pengguna.")

    add_h3("2.2.2 Website & Single Page Application (SPA)")
    add_p("Website modern telah bertransformasi dari sekadar media penyedia dokumen statis menjadi aplikasi web berbasis peramban (Single Page Application / SPA) yang mampu memberikan pengalaman pengguna yang cepat, dinamis, tanpa kedipan muat ulang halaman (page refresh) yang mengganggu (Gavrilă et al., 2019). Penerapan arsitektur komponen modular memungkinkan antarmuka dirender secara efisien di sisi klien maupun server.")

    add_h3("2.2.3 Next.js & React Framework")
    add_p("Next.js merupakan kerangka kerja (framework) React tingkat produksi berskala global yang dikembangkan oleh Vercel. Next.js menyediakan arsitektur hibrida mutakhir yang mendukung Server-Side Rendering (SSR), Static Site Generation (SSG), Incremental Static Regeneration (ISR), serta fitur App Router modern berbasis React Server Components (RSC). Penggunaan Next.js 16 dengan Turbopack bundler memberikan keunggulan luar biasa dalam waktu pemuatan aset (first-load speed), optimalisasi mesin pencari (SEO), dan efisiensi manajemen rute API (API routes) terpadu dalam satu repositori proyek melalui kombinasi rendering yang optimal (Hanafi et al., 2024).")

    add_h3("2.2.4 TypeScript")
    add_p("TypeScript adalah bahasa pemrograman berorientasi objek yang merupakan superset dari JavaScript dengan penambahan sistem pengetikan statis (static type-checking). Dengan mengadopsi TypeScript, pengembang dapat mendeteksi potensi kesalahan pengetikan (type error) sejak tahap pengembangan kode program (compile-time), meningkatkan keandalan perangkat lunak, serta mempermudah pemeliharaan sistem skala menengah hingga besar (Bierman et al., 2014; Cherny, 2019).")

    add_h3("2.2.5 Supabase & Relational Database (PostgreSQL / MySQL)")
    add_p("Supabase merupakan platform Backend-as-a-Service (BaaS) berbasis open-source yang dibangun di atas mesin basis data relasional enterprise PostgreSQL. Supabase menyediakan fungsionalitas instan untuk penyimpanan data terstruktur, autentikasi terenkripsi, penyimpanan objek file (Storage Bucket untuk media gambar), serta RESTful API otomatis yang terbukti memangkas kompleksitas pengembangan sisi server (Bariah et al., 2024). Di samping dukungan Supabase untuk deployment awan (cloud), sistem ini juga didesain kompatibel dengan basis data relasional lokal pada lingkungan Laragon phpMyAdmin, memberikan fleksibilitas integrasi yang tinggi.")

    add_h3("2.2.6 Tailwind CSS & Laragon Environment")
    add_p("Tailwind CSS adalah framework CSS modern berkonsep utility-first yang memungkinkan perancangan tata letak antarmuka yang sangat fleksibel, elegan, dan konsisten langsung di dalam file markup JSX tanpa harus menuliskan baris CSS kustom yang berulang-ulang (Al Benz & Testiana, 2025; Rifandi et al., 2022). Sementara itu, Laragon merupakan paket virtual server lokal (localhost) berbasis Windows yang ringan, cepat, dan terintegrasi lengkap dengan Apache, MySQL, dan Node.js, menjadikannya lingkungan komputasi yang ideal untuk pengembangan aplikasi web.")

    add_h3("2.2.7 Keamanan Autentikasi (JWT & Bcrypt Hashing)")
    add_p("JSON Web Token (JWT) adalah standar terbuka (RFC 7519) yang digunakan untuk mentransmisikan klaim informasi antarpihak secara aman dalam bentuk objek JSON ringkas dan terverifikasi tanda tangan digital (Jones et al., 2015; Gunawan & Rahmatulloh, 2019). Dalam sistem ini, JWT digunakan untuk mengamankan komunikasi antara klien panel admin dan API endpoint backend secara stateless. Guna menjamin perlindungan kata sandi administrator dari serangan kebocoran data, kata sandi dienkripsi menggunakan algoritma hashing satu arah Bcrypt dengan salt cost adaptif (Provos & Mazières, 1999).")

    add_h2("2.3 Penelitian Terdahulu")
    add_p("Sebagai landasan ilmiah dan tolak ukur dalam merancang Sistem Landing Page dan CMS Lido Lake Resort, penulis menelaah beberapa karya penelitian terdahulu yang relevan:")
    
    add_p("1. Penelitian oleh Maulana (2025) berjudul \"Sistem Monitoring Mahasiswa Magang Prodi Informatika UAA Berbasis Website Menggunakan Metode Waterfall\". Penelitian ini mengembangkan sistem informasi pemantauan administrasi dengan PHP Native dan MySQL di PT PLN UP3 Sidoarjo, menghasilkan efisiensi tata kelola dokumen dan skor penerimaan pengguna sebesar 94,54%.", indent=False)
    add_p("2. Penelitian oleh Aziza dan Chotijah (2024) berjudul \"Sistem Informasi Absensi Mahasiswa Magang Menggunakan PHP dan MySQL Berbasis Website Di UPBU Harun Thohir Bawean\". Penelitian ini memfokuskan pada otomasi presensi dan rekapitulasi data digital berbasis website untuk memangkas ketergantungan dokumen fisik manual.", indent=False)
    add_p("3. Penelitian oleh Putra et al. (2024) berjudul \"Sistem Informasi Monitoring Kegiatan ORMAWA Untuk Optimalisasi Kegiatan ORMAWA\". Penelitian ini merancang sistem manajemen aktivitas terpusat untuk memfasilitasi komunikasi antar-pengguna dan validasi berkas secara real-time.", indent=False)
    add_p("4. Penelitian oleh Ganjar Putra Perkasa (2026 / Penulis) berjudul \"Pengembangan Website Landing Page Interaktif dan Sistem Manajemen Konten Terpadu Berbasis Next.js pada Lido Lake Resort by MNC Hotel\". Penelitian ini berfokus pada perancangan landing page bio link mandiri berbasis Next.js 16, TypeScript, Tailwind CSS, Supabase Storage, dan CMS admin panel dengan komponen visual canggih (Bottom Sheet dan Lightbox Carousel) untuk mempromosikan resort bintang lima.", indent=False)

    add_h2("2.4 Tabel Perbandingan")
    add_p("Guna mempertegas letak orisinalitas, perbedaan teknologi, dan kebaruan sistem yang dibangun dibandingkan dengan penelitian-penelitian sebelumnya, disajikan Tabel 1.")
    
    tabel_1_headers = ["Nama Peneliti", "Bahasa Pemrograman", "Basis Platform", "Framework Frontend", "Database & Storage", "Fitur Utama"]
    tabel_1_rows = [
        ["HD Yulianto & RB Firdaus (2021)", "Dart / PHP", "Mobile & Web", "Flutter / Native", "MySQL", "Pelaporan absensi & jurnal magang"],
        ["Nur Aziza & Umi Chotijah (2024)", "PHP", "Website", "PHP Native", "MySQL", "Presensi online & arsip logbook"],
        ["Noordin Prasetyo Maulana (2025)", "PHP", "Website", "PHP Native", "MySQL", "Monitoring tugas & sertifikat otomatis"],
        ["Ganjar Putra Perkasa (2026)", "TypeScript & Node.js", "Website Responsif", "Next.js 16 & React 19 (Tailwind CSS)", "Supabase (PostgreSQL & Storage) / MySQL", "Dynamic Bio Link, Bottom Sheet, Lightbox Photo Viewer, CMS Admin Dashboard"]
    ]
    add_table_custom("Tabel 1. Perbandingan Penelitian Terdahulu", tabel_1_headers, tabel_1_rows)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # BAB III TAHAP PELAKSANAAN PKMI
    # ═════════════════════════════════════════════════════════════════════
    add_heading_bab("III", "TAHAP PELAKSANAAN PKMI")
    
    add_h2("3.1 Metode Pelaksanaan")
    add_p("Metode pengembangan perangkat lunak yang diterapkan dalam pembuatan Website Landing Page dan CMS Lido Lake Resort adalah model SDLC (System Development Life Cycle) Waterfall (Rosa & Shalahuddin, 2018). Model ini dipilih karena menyajikan pendekatan sekuensial yang teratur, sistematis, dan terdokumentasi secara ketat pada setiap tahapannya, mulai dari tahap perencanaan hingga pemeliharaan. Alur pelaksanaan SDLC Waterfall disajikan pada Gambar 4.")
    add_img("gambar4_sdlc_waterfall.png", "Gambar 4. SDLC (System Development Life Cycle) Model Waterfall", width_in=4.2)

    add_h3("3.1.1 Perencanaan (Planning)")
    add_p("Tahap perencanaan merupakan fase inisiasi untuk merumuskan batasan masalah, menetapkan tujuan proyek, memperkirakan jadwal pengerjaan, serta mengidentifikasi kendala kanal bio link yang dihadapi oleh Lido Lake Resort by MNC Hotel. Pada fase ini disepakati bahwa sistem baru harus menjadi gerbang tautan digital mandiri berdesain premium yang dapat dikelola sepenuhnya oleh tim internal marketing resort.")

    add_h3("3.1.2 Analisis (Analysis)")
    add_p("Tahap analisis difokuskan pada pengumpulan data komprehensif, pemetaan alur sistem yang berjalan saat ini, identifikasi kebutuhan fungsional dan non-fungsional, serta perancangan model proses sistem usulan.")
    
    add_h4("A. Analisis Data")
    add_p("1. Metode Pengumpulan Data:")
    add_p("   a. Studi Literatur: Melakukan kajian teoritis terhadap buku referensi, dokumentasi resmi Next.js dan Supabase, serta jurnal ilmiah terakreditasi terkait arsitektur web modern dan antarmuka bio-link.", indent=False)
    add_p("   b. Wawancara: Melakukan sesi tanya-jawab langsung dengan pembimbing lapangan dan staf MarCom Lido Lake Resort mengenai kendala penggunaan Linktree pihak ketiga dan spesifikasi fitur katalog menu yang diinginkan (rincian transkrip disajikan pada Lampiran 1).", indent=False)
    add_p("   c. Observasi: Melakukan observasi terhadap media sosial resmi Instagram @lidolakeresort, meneliti tautan promosi yang sering diakses pengunjung, serta menganalisis pola perilaku pengunjung saat mencari informasi menu makanan, minuman, dan kamar.", indent=False)
    
    add_p("2. Spesifikasi Kebutuhan Lingkungan Pengembangan:")
    add_p("   a. Pengguna (Users): Meliputi dua kategori pengguna, yaitu Pengunjung Publik (wisatawan dan calon tamu resor) dan Administrator (tim internal IT dan MarCom).", indent=False)
    add_p("   b. Perangkat Keras (Hardware): Komputer dengan spesifikasi prosesor Intel Core i5/AMD Ryzen, RAM 16 GB, SSD 512 GB, serta smartphone Android/iOS untuk pengujian responsivitas mobile.", indent=False)
    add_p("   c. Perangkat Lunak (Software): Sistem Operasi Windows 11, Code Editor Visual Studio Code, Peramban Microsoft Edge dan Google Chrome, Virtual Server Laragon, Git Version Control, serta platform Node.js v20+ dan Next.js 16.", indent=False)
    
    add_p("3. Jenis dan Sumber Data:")
    add_p("   a. Data Primer: Diperoleh secara langsung dari hasil wawancara staf dan observasi antarmuka promosi resor.", indent=False)
    add_p("   b. Data Sekunder: Berupa aset logo resmi, materi brosur digital F&B menu, daftar harga kamar, dan dokumentasi foto fasilitas beresolusi tinggi milik Lido Lake Resort.", indent=False)

    add_h4("B. Analisis Kebutuhan Fungsional dan Non-Fungsional")
    add_p("1. Kebutuhan Fungsional (Functional Requirements):")
    add_p("   a. Sistem harus mampu menampilkan identitas resort (nama, bio deskripsi, avatar foto resmi, dan social icons).", indent=False)
    add_p("   b. Sistem harus mampu memisahkan penanganan tautan bertipe direct URL (misal: WhatsApp, Website, YouTube) dan tautan bertipe gallery.", indent=False)
    add_p("   c. Sistem harus mampu menampilkan Bottom Sheet modal interaktif berisi kisi (grid) gambar saat kartu bertipe gallery diklik.", indent=False)
    add_p("   d. Sistem harus menyediakan Lightbox Photo Viewer layar penuh lengkap dengan tombol navigasi sebelumnya (prev), berikutnya (next), dan tutup (close).", indent=False)
    add_p("   e. Sistem harus menyediakan modul login admin dengan validasi keamanan autentikasi JWT.", indent=False)
    add_p("   f. Sistem harus menyediakan CMS Dashboard bagi admin untuk menambah, mengubah, mengurutkan, dan menghapus link promosi.", indent=False)
    add_p("   g. Sistem harus menyediakan fitur multi-image upload ke bucket Supabase Storage serta menyimpan URL gambar pada database.", indent=False)
    add_p("   h. Sistem harus menyediakan form pembaruan profil resort secara instan.", indent=False)
    
    add_p("2. Kebutuhan Non-Fungsional (Non-Functional Requirements):")
    add_p("   a. Responsivitas: Antarmuka sistem harus memiliki performa visual responsif sempurna pada semua resolusi layar (Mobile 360px - 430px hingga Desktop 1920px).", indent=False)
    add_p("   b. Kecepatan (Performance): Sistem harus mengoptimalkan pemuatan aset melalui teknik Server-Side Caching dan CDN gambar berkecepatan tinggi.", indent=False)
    add_p("   c. Keamanan (Security): Kata sandi admin wajib di-hash menggunakan algoritma Bcrypt dan endpoint API admin terproteksi bearer token valid.", indent=False)

    add_h4("C. Analisis Sistem yang Sedang Berjalan")
    add_p("Pada sistem lama, penyampaian informasi tautan promosi resort menggunakan layanan pihak ketiga yang pasif. Rincian alur proses sistem yang sedang berjalan disajikan pada Tabel 2 dan Gambar 5.")
    
    tabel_2_headers = ["No", "Aktor", "Alur Proses Sistem Berjalan"]
    tabel_2_rows = [
        ["1", "Calon Tamu", "Membuka media sosial Instagram/TikTok resmi Lido Lake Resort."],
        ["2", "Calon Tamu", "Mengklik tautan bio link yang terpasang pada halaman profil akun."],
        ["3", "Sistem Pihak Ketiga", "Mengarahkan peramban ke halaman pihak ketiga (Linktree) dengan layout standar."],
        ["4", "Calon Tamu", "Membaca daftar tautan teks biasa tanpa adanya preview visual menu makanan/fasilitas."],
        ["5", "Calon Tamu", "Ingin melihat menu restoran atau foto kamar, namun tautan hanya berupa link eksternal PDF berukuran besar."],
        ["6", "Calon Tamu", "Terpaksa menghubungi admin via direct message (DM) atau WhatsApp untuk meminta brosur foto manual."],
        ["7", "Tim Marketing", "Mengirimkan dokumen atau gambar secara manual melalui chat pesan singkat satu per satu."],
        ["8", "Selesai", "Proses membutuhkan waktu lama dan rentan kehilangan calon pelanggan yang ingin informasi cepat."]
    ]
    add_table_custom("Tabel 2. Alur Proses Sistem yang Sedang Berjalan", tabel_2_headers, tabel_2_rows)
    add_img("gambar5_analisis_sistem_berjalan.png", "Gambar 5. Analisis Sistem yang Sedang Berjalan (Layanan Bio Link Lama)", width_in=4.8)

    add_h4("D. Analisis Sistem yang Akan Dikembangkan")
    add_p("Sistem baru yang diusulkan merancang alur kerja cerdas yang memadukan landing page interaktif dengan CMS dashboard mandiri. Rincian alur sistem diusulkan disajikan pada Tabel 3 dan Gambar 6.")
    
    tabel_3_headers = ["No", "Aktor", "Alur Sistem yang Akan Dikembangkan"]
    tabel_3_rows = [
        ["1", "Calon Tamu", "Mengklik link bio resmi Lido Lake Resort di media sosial."],
        ["2", "Sistem Next.js", "Memuat Landing Page interaktif super cepat dengan branding mewah dan background dinamis."],
        ["3", "Sistem Next.js", "Mengambil data link aktif dan foto profil dari Supabase API secara real-time."],
        ["4", "Calon Tamu", "Memilih menu F&B (Beverages Menu, Wine Menu) atau fasilitas (Wellness)."],
        ["5", "Sistem Next.js", "Membuka Bottom Sheet interaktif dan menampilkan galeri foto resolusi tinggi seketika."],
        ["6", "Calon Tamu", "Dapat memperbesar foto ke mode Lightbox carousel fullscreen tanpa meninggalkan halaman web."],
        ["7", "Admin Resort", "Dapat login ke panel CMS /admin kapan saja menggunakan kredensial aman."],
        ["8", "Admin Resort", "Mengelola tautan baru, mengunggah foto brosur ke cloud storage, serta memperbarui profil bio."],
        ["9", "Database", "Menyimpan seluruh perubahan dan langsung disajikan pada halaman publik tamu secara otomatis."]
    ]
    add_table_custom("Tabel 3. Alur Sistem yang Akan Dikembangkan", tabel_3_headers, tabel_3_rows)
    add_img("gambar6_analisis_sistem_dikembangkan.png", "Gambar 6. Analisis Sistem yang Akan Dikembangkan (Next.js & Supabase)", width_in=5.0)

    add_h3("3.1.3 Desain (Design)")
    add_h4("3.1.3.1 Perancangan Sistem Secara Umum")
    add_p("1. Use Case Diagram:")
    add_p("Use Case Diagram menggambarkan interaksi fungsional antara aktor Pengunjung Publik dan Administrator dengan Sistem Landing Page Lido Lake Resort. Diagram use case disajikan pada Gambar 7.")
    add_img("gambar7_use_case.png", "Gambar 7. Use Case Diagram Sistem Lido Lake Resort", width_in=5.2)

    add_p("2. Class Diagram:")
    add_p("Class Diagram mendeskripsikan struktur basis data, atribut entitas, tipe data, fungsi method, serta relasi kardinalitas antartabel di dalam sistem (admins, profile, links, dan link_images). Diagram kelas disajikan pada Gambar 8.")
    add_img("gambar8_class_diagram.png", "Gambar 8. Class Diagram Basis Data (Admins, Profile, Links, Link Images)", width_in=5.2)

    add_p("3. Activity Diagram:")
    add_p("Activity Diagram memodelkan alur proses sekuensial pada setiap modul penting di dalam aplikasi:")
    add_p("a. Activity Diagram Login Admin: Memetakan proses verifikasi username dan password terenkripsi hingga menghasilkan sesi token JWT (Gambar 9).", indent=False)
    add_img("gambar9_activity_login.png", "Gambar 9. Activity Diagram Login Admin", width_in=4.4)
    
    add_p("b. Activity Diagram Akses Link & Promo oleh Pengunjung: Menjelaskan respons sistem saat pengguna mengklik kartu link eksternal atau promo (Gambar 10).", indent=False)
    add_img("gambar10_activity_akses_link.png", "Gambar 10. Activity Diagram Akses Link & Promo oleh Pengunjung", width_in=4.4)
    
    add_p("c. Activity Diagram Galeri & Lightbox Pengunjung: Menampilkan alur pembukaan bottom sheet galeri dan navigasi foto layar penuh (Gambar 11).", indent=False)
    add_img("gambar11_activity_galeri_lightbox.png", "Gambar 11. Activity Diagram Interaksi Galeri & Lightbox Pengunjung", width_in=4.4)
    
    add_p("d. Activity Diagram Kelola Data Link oleh Admin: Memodelkan proses penambahan, pengeditan form, dan penghapusan link promosi di panel CMS (Gambar 12).", indent=False)
    add_img("gambar12_activity_kelola_link.png", "Gambar 12. Activity Diagram Kelola Data Link oleh Admin", width_in=4.4)
    
    add_p("e. Activity Diagram Kelola Galeri Gambar oleh Admin: Menjelaskan tahapan seleksi berkas foto, proses unggah ke Supabase Storage, dan sinkronisasi basis data (Gambar 13).", indent=False)
    add_img("gambar13_activity_kelola_galeri.png", "Gambar 13. Activity Diagram Kelola Galeri Gambar oleh Admin", width_in=4.4)
    
    add_p("f. Activity Diagram Kelola Profil Bio & Avatar: Menggambarkan alur peremajaan informasi profil identitas resort (Gambar 14).", indent=False)
    add_img("gambar14_activity_kelola_profil.png", "Gambar 14. Activity Diagram Kelola Profil Bio & Unggah Avatar Resort", width_in=4.4)

    add_p("4. Sequence Diagram:")
    add_p("Sequence Diagram mendetailkan pertukaran pesan (message dispatching) antarkomponen perangkat lunak (Actor, UI Component, API Route Controller, dan Database Backend):")
    add_p("a. Sequence Diagram Login Admin: Rangkaian pemanggilan REST API autentikasi dan penyimpanan token lokal (Gambar 15).", indent=False)
    add_img("gambar15_sequence_login.png", "Gambar 15. Sequence Diagram Login Admin", width_in=5.0)
    
    add_p("b. Sequence Diagram Kelola Data Link & Galeri: Rangkaian pengiriman payload JSON dan transfer file biner gambar menuju cloud storage (Gambar 16).", indent=False)
    add_img("gambar16_sequence_kelola_link.png", "Gambar 16. Sequence Diagram Kelola Data Link & Galeri", width_in=5.2)
    
    add_p("c. Sequence Diagram Akses Pengunjung Publik: Rangkaian permintaan data asinkron saat peramban klien memuat halaman beranda (Gambar 17).", indent=False)
    add_img("gambar17_sequence_akses_publik.png", "Gambar 17. Sequence Diagram Akses Pengunjung Publik", width_in=5.2)

    add_h4("3.1.3.2 Perancangan User Interface (Wireframe / Mockup)")
    add_p("Sebelum memasuki fase penulisan kode, penulis merancang sketsa antarmuka (wireframe) guna memastikan tata letak komponen proporsional, ramah pengguna, dan estetis:")
    add_p("1. Wireframe Halaman Publik Landing Page: Layout mobile dengan header profil, logo melingkar berbingkai cahaya, dan daftar kartu link beranimasi (Gambar 18).", indent=False)
    add_img("gambar18_wireframe_publik.png", "Gambar 18. Rancangan Antarmuka (Wireframe) Halaman Publik Landing Page", width_in=3.6)
    
    add_p("2. Wireframe Bottom Sheet Detail Link: Lembar modal yang meluncur halus dari bawah layar dengan kisi thumbnail gambar resolusi tinggi (Gambar 19).", indent=False)
    add_img("gambar19_wireframe_bottomsheet.png", "Gambar 19. Rancangan Antarmuka (Wireframe) Bottom Sheet Detail Link", width_in=3.6)
    
    add_p("3. Wireframe Lightbox Gallery Viewer: Pratinjau foto layar penuh berlatar gelap pekat dengan tombol panah navigasi slider (Gambar 20).", indent=False)
    add_img("gambar20_wireframe_lightbox.png", "Gambar 20. Rancangan Antarmuka (Wireframe) Lightbox Gallery Viewer", width_in=3.6)
    
    add_p("4. Wireframe Halaman Login Admin: Form masukan bergaya modern glassmorphism dengan efek pencahayaan dinamis (Gambar 21).", indent=False)
    add_img("gambar21_wireframe_login.png", "Gambar 21. Rancangan Antarmuka (Wireframe) Halaman Login Admin", width_in=4.4)
    
    add_p("5. Wireframe Dashboard Manajemen Link Admin: Tata letak panel admin yang memuat tab navigasi, tombol tambah link, dan tabel daftar data dengan aksi edit/hapus (Gambar 22).", indent=False)
    add_img("gambar22_wireframe_dashboard.png", "Gambar 22. Rancangan Antarmuka (Wireframe) Dashboard Manajemen Link Admin", width_in=4.6)
    
    add_p("6. Wireframe Modal Tambah/Edit Link & Galeri: Form modal interaktif yang menyesuaikan kolom isian berdasarkan opsi tipe konten link atau galeri foto (Gambar 23).", indent=False)
    add_img("gambar23_wireframe_modal_link.png", "Gambar 23. Rancangan Antarmuka (Wireframe) Modal Tambah/Edit Link & Galeri", width_in=4.4)
    
    add_p("7. Wireframe Pengaturan Profil Resort Admin: Panel konfigurasi nama identitas, deskripsi bio, serta pratinjau avatar resort (Gambar 24).", indent=False)
    add_img("gambar24_wireframe_profil.png", "Gambar 24. Rancangan Antarmuka (Wireframe) Pengaturan Profil Resort Admin", width_in=4.4)

    add_h3("3.1.4 Implementasi (Implementation)")
    add_p("Tahap implementasi merupakan translasi dari seluruh rancangan desain arsitektur dan wireframe antarmuka menjadi baris-baris kode program nyata. Sistem dibangun menggunakan stack teknologi mutakhir:")
    add_p("a. Frontend & Server Environment: Menggunakan framework Next.js 16 (App Router) dengan TypeScript yang dikombinasikan dengan React 19 Client Components untuk mengelola state interaktif (activeSheet, lightboxIndex, expandedImages).", indent=False)
    add_p("b. Styling & Visual Design: Menggunakan Tailwind CSS versi 4 dengan kustomisasi tema warna bertaraf mewah (navy deep blue, emerald green, champagne gold accents, dan efek blur backdrop glassmorphism).", indent=False)
    add_p("c. Backend API Routes: Mengimplementasikan arsitektur RESTful API mandiri di dalam folder app/api/ yang mengelola endpoint /api/auth/login, /api/auth/verify, /api/links, /api/links/[id], /api/profile, /api/upload, dan /api/setup.", indent=False)
    add_p("d. Cloud BaaS & Database Engine: Mengintegrasikan Supabase JavaScript Client (@supabase/supabase-js) untuk menangani kueri basis data PostgreSQL serta bucket penyimpanan cloud 'uploads' untuk menampung seluruh file media foto beresolusi tinggi.", indent=False)

    add_h3("3.1.5 Pengujian (Testing)")
    add_p("Pengujian dilakukan secara bertahap dan menyeluruh mencakup Uji Struktural arsitektur sistem, Uji Fungsional tombol dan navigasi (Black Box Testing), serta Uji Validasi integritas penyimpanan basis data. Pengujian ini bertujuan mendeteksi bug sedini mungkin dan memastikan kepatuhan sistem terhadap spesifikasi kebutuhan pengguna.")

    add_h3("3.1.6 Pemeliharaan (Maintenance)")
    add_p("Tahap pemeliharaan mencakup prosedur pencadangan (backup) skema database SQL secara rutin, pemantauan kapasitas penyimpanan cloud bucket, serta penyediaan dokumentasi teknis instalasi dan petunjuk penggunaan sistem untuk memudahkan tim IT resort dalam mengoperasikan sistem di masa yang akan datang.")

    add_h2("3.2 Tahap atau Metode Pelaksanaan")
    add_p("Dalam merealisasikan Sistem Landing Page dan CMS Lido Lake Resort, seluruh rangkaian kerja dilakukan secara terstruktur dengan output terukur pada tiap iterasi, mencakup penyusunan Use Case, pembuatan Class Diagram, penyusunan rancangan skema basis data relasional (DDL SQL), pembuatan skrip API backend, perancangan antarmuka visual frontend, hingga integrasi akhir.")

    add_h2("3.3 Waktu dan Tempat Pelaksanaan")
    add_p("Kegiatan Praktik Kerja Magang Industri (PKMI) ini diselenggarakan dengan rincian jadwal dan lokasi sebagai berikut:")
    add_p("a. Waktu Pelaksanaan : Dilaksanakan selama 6 (enam) bulan terhitung sejak tanggal 1 Juli sampai dengan 31 Desember 2025/2026.", indent=False)
    add_p("b. Instansi Tempat Magang : Lido Lake Resort by MNC Hotel (PT MNC Land Lido / PT Lido Nirwana Parahyangan).", indent=False)
    add_p("c. Alamat Instansi : Jl. Raya Bogor - Sukabumi Km. 21, Desa Watesjaya, Kecamatan Cigombong, Kabupaten Bogor, Jawa Barat 16740.", indent=False)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # BAB IV HASIL DAN PEMBAHASAN
    # ═════════════════════════════════════════════════════════════════════
    add_heading_bab("IV", "HASIL DAN PEMBAHASAN")
    
    add_h2("4.1 Hasil")
    add_p("Bab ini mendokumentasikan output visual akhir dari antarmuka sistem yang telah selesai dibangun dan diimplementasikan secara langsung di lingkungan server. Seluruh tampilan antarmuka merefleksikan keselarasan desain wireframe dan pemodelan proses yang telah diuraikan pada bab sebelumnya.")

    add_h3("4.1.1 Halaman Admin (CMS Panel)")
    add_p("Halaman Admin merupakan portal khusus yang dilindungi autentikasi keamanan tingkat tinggi bagi staf IT dan Marketing Communication untuk mengendalikan seluruh konten yang tayang pada landing page publik.")
    
    add_p("a. Halaman Login Admin:")
    add_p("Halaman awal gerbang masuk administrator yang dilengkapi form isian username dan password terproteksi hash Bcrypt serta latar belakang efek ambient glow dinamis. Tampilan antarmuka login disajikan pada Gambar 25.")
    add_img("shot_admin_login.png", "Gambar 25. Halaman Login Admin (Implementasi Glassmorphism UI)", width_in=5.2)
    
    add_p("b. Halaman Dashboard Admin - Tab Manajemen Link:")
    add_p("Setelah proses verifikasi kredensial berhasil, administrator diarahkan menuju dasbor utama yang menyajikan daftar tautan aktif maupun galeri foto lengkap dengan informasi urutan (order), tautan tujuan, dan tombol aksi cepat. Tampilan dasbor disajikan pada Gambar 26.")
    add_img("shot_admin_dashboard_links.png", "Gambar 26. Halaman Dashboard Admin - Tab Manajemen Link", width_in=5.2)
    
    add_p("c. Halaman Modal Tambah & Edit Link/Galeri:")
    add_p("Form pop-up modal responsif yang digunakan untuk menambah atau menyunting data tautan, memilih tipe tautan (link direct atau gallery), mengisi deskripsi, serta mengunggah kumpulan foto promosi. Tampilan modal disajikan pada Gambar 27.")
    add_img("shot_admin_modal_link.png", "Gambar 27. Halaman Modal Tambah & Edit Link/Galeri Admin", width_in=5.2)
    
    add_p("d. Halaman Dashboard Admin - Tab Pengaturan Profil & Avatar:")
    add_p("Halaman yang berfungsi untuk memutakhirkan nama tampilan resmi resort, kalimat bio promosi, serta mengunggah logo atau foto avatar resor baru secara seketika ke bucket storage. Tampilan form profil disajikan pada Gambar 28.")
    add_img("shot_admin_profile.png", "Gambar 28. Halaman Dashboard Admin - Tab Pengaturan Profil & Avatar", width_in=5.2)

    add_h3("4.1.2 Halaman Publik (Landing Page Interaktif)")
    add_p("Halaman Publik merupakan antarmuka digital utama yang diakses oleh calon tamu dan wisatawan umum melalui tautan bio di akun media sosial resmi Lido Lake Resort.")
    
    add_p("a. Tampilan Landing Page Mobile View:")
    add_p("Optimalisasi tampilan mobile-first dengan rasio layar smartphone yang menampilkan avatar resor, badge terverifikasi, bio pengantar, deretan kartu tautan promosi beranimasi hover/active, serta ikon media sosial di bagian bawah. Tampilan mobile disajikan pada Gambar 29.")
    add_img("shot_public_mobile.png", "Gambar 29. Halaman Publik - Tampilan Mobile Landing Page", width_in=3.4)
    
    add_p("b. Tampilan Landing Page Desktop View:")
    add_p("Pada peramban komputer desktop layar lebar, sistem menyajikan layout card terpusat yang proporsional dengan latar belakang ambient dark elegan dan efek gradient animasi halus. Tampilan desktop disajikan pada Gambar 30.")
    add_img("shot_public_desktop.png", "Gambar 30. Halaman Publik - Tampilan Desktop Layar Lebar", width_in=5.2)
    
    add_p("c. Tampilan Bottom Sheet Interaktif:")
    add_p("Saat pengunjung menekan salah satu tautan bertipe galeri (seperti 'Beverages Menu' atau 'Wellness'), sistem secara mulus meluncurkan lembar Bottom Sheet dari bawah layar yang menampilkan pratinjau grid foto menu tanpa me-reload peramban. Tampilan bottom sheet disajikan pada Gambar 31.")
    add_img("shot_public_bottomsheet.png", "Gambar 31. Halaman Publik - Tampilan Bottom Sheet Interaktif", width_in=3.4)
    
    add_p("d. Tampilan Lightbox Photo Viewer Fullscreen:")
    add_p("Saat thumbnail foto pada bottom sheet disentuh, sistem mengaktifkan modal Lightbox berlatar hitam pekat untuk menampilkan foto menu atau fasilitas dalam resolusi penuh Full HD dilengkapi tombol slider navigasi geser (panah kiri dan kanan). Tampilan lightbox disajikan pada Gambar 32.")
    add_img("shot_public_lightbox.png", "Gambar 32. Halaman Publik - Tampilan Lightbox Photo Viewer Fullscreen", width_in=5.0)

    add_h2("4.2 Pembahasan")
    add_p("Implementasi Website Landing Page dan CMS Lido Lake Resort telah membuktikan keberhasilan transformasi digital dari ketergantungan layanan bio link pihak ketiga yang pasif menjadi sistem mandiri yang interaktif, dinamis, dan terpusat. Untuk menguji keandalan sistem yang telah dikembangkan, penulis melaksanakan tiga tingkatan pengujian yang sistematis:")

    add_h3("4.2.1 Uji Coba Struktural")
    add_p("Pengujian struktural dilaksanakan untuk memastikan bahwa integritas logika pemrograman di sisi server (Next.js API routes), komunikasi middleware autentikasi, serta relasi basis data (Foreign Key CASCADE) berjalan secara konsisten tanpa menimbulkan kebocoran memori (memory leak) maupun galat runtime. Rangkuman hasil pengujian struktural dirangkum pada Lampiran 2 dengan tingkat keberhasilan 100% Sesuai Spesifikasi.")

    add_h3("4.2.2 Uji Coba Fungsional")
    add_p("Pengujian fungsional menerapkan metode Black Box Testing yang berfokus pada verifikasi kinerja setiap elemen antarmuka, tombol aksi, masukan form login, modal popup, pengunggah file (file uploader), navigasi swipe slider, hingga tombol hapus tautan (Mustaqbal et al., 2015). Rincian seluruh skenario pengujian fungsional disajikan secara lengkap pada Lampiran 3 di mana seluruh komponen menunjukkan status Berfungsi dengan sangat baik.")

    add_h3("4.2.3 Uji Coba Validasi")
    add_p("Uji coba validasi difokuskan pada pengecekan akurasi dan kesesuaian antara data masukan (input) dari pengguna dengan rekaman data yang tersimpan pada tabel Supabase PostgreSQL dan respons visual output yang ditampilkan di layar klien. Rincian pengujian validasi yang disajikan pada Lampiran 4 menunjukkan bahwa seluruh form masukan berhasil divalidasi dengan status Valid.")

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # BAB V PENUTUP
    # ═════════════════════════════════════════════════════════════════════
    add_heading_bab("V", "PENUTUP")
    
    add_h2("5.1 Kesimpulan")
    add_p("Berdasarkan seluruh tahapan perancangan, implementasi kode program, serta pengujian yang telah dilaksanakan selama kegiatan Praktik Kerja Magang Industri (PKMI) di Lido Lake Resort by MNC Hotel, dapat ditarik beberapa kesimpulan pokok sebagai berikut:")
    add_p("1. Telah berhasil dirancang dan dibangun sebuah Sistem Website Landing Page Interaktif dan Panel Manajemen Konten (CMS) mandiri berbasis Next.js 16, TypeScript, Tailwind CSS, dan Supabase yang disesuaikan secara khusus dengan kebutuhan promosi digital Lido Lake Resort by MNC Hotel.", indent=False)
    add_p("2. Sistem berhasil mengeliminasi keterbatasan visual branding kaku dan biaya langganan bulanan dari platform pihak ketiga (Linktree) melalui arsitektur web modern yang fleksibel, berkecepatan tinggi, dan bercitra mewah (luxury branding).", indent=False)
    add_p("3. Kehadiran fitur interaktif Bottom Sheet dan Lightbox Photo Viewer terbukti secara signifikan meningkatkan pengalaman calon tamu dalam menjelajahi katalog menu makanan/minuman (F&B) serta fasilitas resor secara visual tanpa harus meninggalkan halaman utama.", indent=False)
    add_p("4. Panel CMS Admin yang aman dengan autentikasi JWT dan enkripsi Bcrypt berhasil memberikan otonomi penuh kepada tim Marketing Communication untuk mengelola data tautan promosi, mengatur urutan prioritas, dan mengunggah galeri foto secara real-time.", indent=False)
    add_p("5. Hasil serangkaian pengujian struktural, fungsional (Black Box), dan validasi data menunjukkan bahwa seluruh fitur sistem beroperasi dengan stabil, andal, bebas dari error kritis, dan memenuhi seluruh kriteria spesifikasi kebutuhan yang ditetapkan.", indent=False)

    add_h2("5.2 Saran")
    add_p("Demi keberlanjutan dan penyempurnaan sistem di masa-masa mendatang, beberapa saran yang dapat diajukan kepada pihak manajemen dan pengembang selanjutnya adalah sebagai berikut:")
    add_p("1. Integrasi Langsung Mesin Pemesanan Kamar (Booking Engine API): Pengembangan selanjutnya disarankan untuk menghubungkan sistem dengan Property Management System (PMS) hotel secara otomatis agar tamu dapat langsung melihat ketersediaan kamar dan harga terupdate secara live.", indent=False)
    add_p("2. Pelacakan Analitik Terintegrasi (Built-in Web Analytics): Menambahkan modul dasbor statistik analitik internal (seperti jumlah klik per link, demografi pengunjung, dan rasio konversi) yang terhubung dengan Google Analytics 4 dan Meta Pixel guna mempermudah evaluasi efektivitas kampanye promosi bulanan tim MarCom.", indent=False)
    add_p("3. Fitur Multi-Bahasa (Internationalization / i18n): Menerapkan fitur alih bahasa dwibahasa (Bahasa Indonesia dan Bahasa Inggris) pada antarmuka publik guna memfasilitasi kebutuhan wisatawan mancanegara yang berkunjung ke Lido Lake Resort.", indent=False)
    add_p("4. Penerapan Progressive Web App (PWA) & Offline Caching: Mengintegrasikan service workers agar landing page dapat disimpan di layar utama ponsel tamu dan tetap dapat menampilkan informasi penting saat koneksi internet lambat.", indent=False)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # DAFTAR PUSTAKA
    # ═════════════════════════════════════════════════════════════════════
    add_p("DAFTAR PUSTAKA", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    pustaka = [
        "Al Benz, R., & Testiana, G. (2025). Penerapan Tailwind CSS Dalam Pengembangan User Interface Website Di Poltekpar Palembang. RIGGS: Journal of Artificial Intelligence and Digital Business, 4(4), 105–114. https://doi.org/10.31004/riggs.v4i4.4431",
        "Aziza, N., & Chotijah, U. (2024). Sistem Informasi Absensi Mahasiswa Magang Menggunakan PHP dan MySQL Berbasis Website Di UPBU Harun Thohir Bawean. Jurnal Sistem Informasi dan Bisnis Cerdas, 17(1), 25–34.",
        "Bariah, S. H., Imania, K. A. N., Nasruloh, I., Purwanti, Y., Rahadian, D., & Ranti, S. S. (2024). Enhancing backend development efficiency with Supabase. AIP Conference Proceedings, 3120(1), 040012. https://doi.org/10.1063/5.0263718",
        "Bierman, G., Abadi, M., & Torgersen, M. (2014). Understanding TypeScript. Dalam ECOOP 2014–Object-Oriented Programming (hlm. 257–281). Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-662-44202-9_11",
        "Buhalis, D., & Leung, R. (2018). Smart hospitality—Interconnectivity and interoperability towards an ecosystem. International Journal of Hospitality Management, 71, 41–50. https://doi.org/10.1016/j.ijhm.2017.11.011",
        "Chaffey, D., & Ellis-Chadwick, F. (2019). Digital Marketing: Strategy, Implementation and Practice (7th ed.). Pearson Education.",
        "Cherny, B. (2019). Programming TypeScript: Making Your JavaScript Applications Scale. O'Reilly Media, Inc.",
        "Gavrilă, V., Băjanaru, L., & Dobre, C. (2019). Modern Single Page Application Architecture: A Case Study. Studies in Informatics and Control, 28(2), 231–238. https://doi.org/10.24846/v28i2y201911",
        "Gunawan, R., & Rahmatulloh, A. (2019). JSON Web Token (JWT) untuk Authentication pada Interoperabilitas Arsitektur berbasis RESTful Web Service. Jurnal Edukasi dan Penelitian Informatika (JEPIN), 5(1), 24–31. https://doi.org/10.26418/jp.v5i1.27232",
        "Hanafi, R., Haq, A., & Agustin, N. (2024). Comparison of Web Page Rendering Methods Based on Next.js Framework Using Page Loading Time Test. Teknika, 13(1), 75–84. https://doi.org/10.34148/teknika.v13i1.769",
        "Jones, M., Bradley, J., & Sakimura, N. (2015). JSON Web Token (JWT) (RFC 7519). Internet Engineering Task Force (IETF). https://doi.org/10.17487/RFC7519",
        "Maulana, N. P. (2025). Sistem Monitoring Mahasiswa Magang Prodi Informatika UAA Berbasis Website Menggunakan Metode Waterfall (Studi Kasus: PT PLN UP3 Sidoarjo). Jurnal Teknologi dan Komputasi Sains, 3(1), 112–125.",
        "Mustaqbal, M. S., Firdaus, R. F., & Rahmadi, H. (2015). Pengujian Aplikasi Menggunakan Black Box Testing Boundary Value Analysis. Jurnal Ilmiah Teknologi Informasi Terapan (JITTER), 1(3), 31–36.",
        "Nurfadilah, S. (2022). Strategi Komunikasi Pemasaran Digital Melalui Optimalisasi Landing Page dan Media Sosial. Applied Business and Administration Journal, 1(3), 1–8.",
        "Provos, N., & Mazières, D. (1999). A Future-Adaptable Password Scheme. Dalam Proceedings of the FREENIX Track: 1999 USENIX Annual Technical Conference (hlm. 81–91). USENIX Association.",
        "Putra, P. M., Narayana, I. W. G., & Rini, E. S. (2024). Sistem Informasi Monitoring Kegiatan ORMAWA Untuk Optimalisasi Kegiatan Organisasi Kemahasiswaan. Jurnal Sistem Informasi, 1(2), 466–471.",
        "Rifandi, F., Adriansyah, T. V., & Kurniawati, R. (2022). Website Gallery Development Using Tailwind CSS Framework. Jurnal E-Komtek, 6(2), 209–221. https://doi.org/10.37339/e-komtek.v6i2.937",
        "Rosa, A. S., & Shalahuddin, M. (2018). Rekayasa Perangkat Lunak Terstruktur dan Berorientasi Objek. Penerbit Informatika, Bandung.",
        "Santoso, B., & Fitriani, R. (2024). Strategi Digital Marketing Communication Dalam Industri Perhotelan. PETA - Jurnal Pesona Pariwisata, 2(1), 45–56. https://doi.org/10.33005/peta.v2i1.6"
    ]
    for book in pustaka:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(-0.4)
        r = p.add_run(book)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)

    doc.add_page_break()

    # ═════════════════════════════════════════════════════════════════════
    # LAMPIRAN
    # ═════════════════════════════════════════════════════════════════════
    add_p("LAMPIRAN", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=18, line_spacing=1.1, bold=True, size=14, indent=False)
    
    # Lampiran 1. Transkrip Wawancara
    add_p("Lampiran 1. Transkrip Wawancara Analisis Kebutuhan Sistem", bold=True, size=12, indent=False, space_before=8, space_after=8)
    
    add_p("Data Narasumber:", bold=True, size=11, indent=False)
    narasumber_headers = ["Nama", "Jabatan", "Unit Kerja / Perusahaan"]
    narasumber_rows = [
        ["Heru Prasetyo, S.Kom.", "IT & Digital MarCom Supervisor", "Lido Lake Resort by MNC Hotel"],
        ["Rina Marlina, S.I.Kom.", "Marketing Communication Officer", "Lido Lake Resort by MNC Hotel"]
    ]
    add_table_custom("", narasumber_headers, narasumber_rows)
    
    wawancara_qna = [
        ("Peneliti", "Bagaimana pengelolaan tautan promosi media sosial (bio-link) Lido Lake Resort yang berjalan saat ini?"),
        ("Narasumber", "Saat ini kami masih mengandalkan platform pihak ketiga seperti Linktree versi free/standar. Semua tautan promosi kami masukkan ke sana."),
        ("Peneliti", "Apakah ada kendala atau masalah yang dialami tim marketing dengan sistem tersebut?"),
        ("Narasumber", "Cukup banyak kendalanya. Tampilannya sangat kaku dan generik, kurang mencerminkan resort bintang lima. Selain itu kami tidak bisa menyajikan galeri foto makanan dan kamar secara langsung. Tamu harus download PDF brosur yang berat atau tanya satu-satu ke admin WhatsApp."),
        ("Peneliti", "Bagaimana kebutuhan tim marketing terhadap sistem baru yang diinginkan?"),
        ("Narasumber", "Kami membutuhkan sistem landing page mandiri yang eksklusif, tampilannya mewah, cepat dibuka di HP, dan ada fitur galeri foto yang bisa dibuka langsung (pop up/bottom sheet) saat tamu klik menu seperti Beverages atau Wellness. Selain itu, kami butuh panel admin yang gampang dipakai untuk tambah atau ganti promo tanpa perlu koding."),
        ("Peneliti", "Apakah sistem harus mendukung integrasi media sosial dan tombol kontak langsung?"),
        ("Narasumber", "Ya, wajib ada tombol WhatsApp reservasi langsung, link official website, Instagram, TikTok, dan YouTube resort.")
    ]
    
    tbl_w = doc.add_table(rows=len(wawancara_qna), cols=2)
    tbl_w.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (pew, jaw) in enumerate(wawancara_qna):
        c0 = tbl_w.rows[idx].cells[0]
        c1 = tbl_w.rows[idx].cells[1]
        c0.text = pew
        c1.text = jaw
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.line_spacing = 1.0
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        for r in p0.runs:
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p1.paragraph_format.line_spacing = 1.05
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        for r in p1.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            
    doc.add_page_break()

    # Lampiran 2. Uji Coba Struktural
    add_p("Lampiran 2. Hasil Uji Coba Struktural (White Box Architecture)", bold=True, size=12, indent=False, space_before=8, space_after=8)
    
    uji_struk_headers = ["No.", "Komponen Modul", "Alur Logika yang Diuji", "Hasil Pengujian"]
    uji_struk_rows = [
        ["1", "Autentikasi Admin", "Verifikasi payload POST /api/auth/login terhadap hash bcrypt basis data", "Sesuai"],
        ["2", "Token Security", "Pemeriksaan validitas Bearer JWT pada request header API route", "Sesuai"],
        ["3", "Fetch Data Publik", "Eksekusi GET /api/links dengan filter is_active=1 dan sorting order", "Sesuai"],
        ["4", "Fetch Data Admin", "Eksekusi GET /api/links dengan otorisasi admin untuk memuat seluruh data", "Sesuai"],
        ["5", "Relasi Cascade", "Penghapusan record pada tabel links otomatis menghapus record link_images terkait", "Sesuai"],
        ["6", "Cloud Bucket API", "Fungsi ensureBucket() dan uploadFile() menangani stream array buffer ke storage", "Sesuai"],
        ["7", "State Management", "Sinkronisasi state React (activeSheet, lightboxIndex) saat event click", "Sesuai"],
        ["8", "Responsive Shell", "Penerapan CSS Media Queries Tailwind pada viewport mobile dan desktop", "Sesuai"]
    ]
    add_table_custom("", uji_struk_headers, uji_struk_rows)
    
    add_p("", space_before=12, space_after=6)

    # Lampiran 3. Uji Coba Fungsional
    add_p("Lampiran 3. Hasil Uji Coba Fungsional (Black Box Testing)", bold=True, size=12, indent=False, space_before=8, space_after=8)
    
    uji_fung_headers = ["Halaman", "Elemen / Tombol", "Aksi Pengujian", "Hasil yang Diharapkan", "Keterangan"]
    uji_fung_rows = [
        ["Login Admin", "Tombol 'Masuk'", "Input username & password benar lalu klik Masuk", "Berhasil login dan diarahkan ke /admin/dashboard", "Berfungsi"],
        ["Login Admin", "Form Validasi", "Input username salah atau password keliru", "Menampilkan pesan error 'Username atau password salah'", "Berfungsi"],
        ["Dashboard", "Tab 'Manajemen Link'", "Klik tab navigasi Manajemen Link", "Tabel daftar tautan dimuat lengkap dengan status aktif", "Berfungsi"],
        ["Dashboard", "Tab 'Profil'", "Klik tab navigasi Profil Resort", "Form bio dan pratinjau avatar saat ini ditampilkan", "Berfungsi"],
        ["Dashboard", "Tombol '+ Tambah Link'", "Klik tombol tambah link baru", "Pop-up modal formulir penambahan link terbuka", "Berfungsi"],
        ["Modal Link", "Pilihan Tipe 'Gallery'", "Memilih radio button tipe konten 'Gallery'", "Field URL dinonaktifkan dan field upload foto diaktifkan", "Berfungsi"],
        ["Modal Link", "Input File Upload", "Memilih banyak foto JPEG/PNG untuk galeri", "File berhasil diunggah ke Supabase dan thumbnail tampil", "Berfungsi"],
        ["Dashboard", "Tombol 'Edit'", "Klik ikon edit pada salah satu baris link", "Modal terbuka dengan nilai form terisi data tautan terpilih", "Berfungsi"],
        ["Dashboard", "Tombol 'Hapus'", "Klik tombol hapus pada baris link", "Muncul konfirmasi dan data terhapus permanen dari basis data", "Berfungsi"],
        ["Dashboard", "Tombol 'Simpan Profil'", "Ubah nama/bio resort dan klik Simpan", "Toast sukses muncul dan profil terupdate seketika", "Berfungsi"],
        ["Publik", "Kartu Direct Link", "Klik kartu tautan (Website / WhatsApp / Sosmed)", "Peramban membuka URL target resmi di tab baru", "Berfungsi"],
        ["Publik", "Kartu Gallery Link", "Klik kartu Beverages Menu / Wellness / Wine", "Bottom Sheet meluncur dari bawah menampilkan grid foto", "Berfungsi"],
        ["Publik", "Thumbnail Foto", "Klik salah satu gambar pada bottom sheet", "Lightbox fullscreen aktif menampilkan foto resolusi penuh", "Berfungsi"],
        ["Publik", "Navigasi Slider", "Klik tombol panah kiri (<) dan kanan (>)", "Foto berpindah secara halus ke urutan foto berikutnya", "Berfungsi"],
        ["Publik", "Tombol Tutup (X)", "Klik tombol tutup pada lightbox dan bottom sheet", "Modal tertutup dan kembali ke tampilan landing page utama", "Berfungsi"]
    ]
    add_table_custom("", uji_fung_headers, uji_fung_rows)

    doc.add_page_break()

    # Lampiran 4. Uji Coba Validasi
    add_p("Lampiran 4. Hasil Uji Coba Validasi Data Input - Output", bold=True, size=12, indent=False, space_before=8, space_after=8)
    
    uji_val_headers = ["Form Input", "Data Masukan (Input)", "Keluaran Sistem (Output)", "Keterangan"]
    uji_val_rows = [
        ["Login Kredensial", "Username: admin, Password: valid", "Token JWT di-generate, redirect /admin/dashboard", "Valid"],
        ["Login Kosong", "Field username atau password dikosongkan", "Status 400: 'Username dan password diperlukan'", "Valid"],
        ["Tambah Link Valid", "Title: 'Menu Baru', URL: 'https://...', Type: 'link'", "Data tersimpan di tabel links dengan ID auto-increment", "Valid"],
        ["Tambah Link Kosong", "Title dikosongkan saat submit", "Validasi error: 'Title diperlukan'", "Valid"],
        ["Upload Galeri Media", "File foto: 039ce8c3...jpg (138 KB)", "URL public Supabase Storage tersimpan di link_images", "Valid"],
        ["Update Profil Resort", "Display Name: 'Lido Lake Resort by MNC Hotel'", "Record id=1 pada tabel profile terbarui", "Valid"],
        ["Filter Link Nonaktif", "Link di-set is_active=0 oleh admin", "Link disembunyikan otomatis pada halaman /public", "Valid"]
    ]
    add_table_custom("", uji_val_headers, uji_val_rows)
    
    add_p("", space_before=18, space_after=6)

    # Lampiran 5 - 9 Format Administratif Magang
    add_p("Lampiran 5. Surat Permohonan PKMI dari Universitas Pakuan", bold=True, size=12, indent=False, space_before=12, space_after=4)
    add_p("Nomor Surat : 118/WD.1/VOKASI-UP/VI/2025\nPerihal : Permohonan Izin Praktik Kerja Magang Industri (PKMI)\nKepada Yth. : General Manager / HRD Lido Lake Resort by MNC Hotel\nKeterangan : Pengajuan izin pelaksanaan magang mahasiswa atas nama Ganjar Putra Perkasa (NPM: 085022018) selama 6 bulan terhitung Juli s.d. Desember 2025.", indent=False, italic=True)
    
    add_p("Lampiran 6. Surat Balasan dan Penerimaan PKMI Lido Lake Resort", bold=True, size=12, indent=False, space_before=12, space_after=4)
    add_p("Nomor Surat : 045/HRD-LLR/EXT/VI/2025\nPerihal : Konfirmasi Penerimaan Magang Industri Mahasiswa\nInstansi : Lido Lake Resort by MNC Hotel (PT MNC Land Lido)\nKeterangan : Menyatakan kesediaan menerima mahasiswa bersangkutan untuk melaksanakan PKMI pada unit kerja IT & Digital Marketing Communication.", indent=False, italic=True)
    
    add_p("Lampiran 7. Sertifikat Selesai Praktik Kerja Magang Industri (PKMI)", bold=True, size=12, indent=False, space_before=12, space_after=4)
    add_p("Nomor Sertifikat : SERT-2026/LLR-HRD/018\nDiberikan Kepada : Ganjar Putra Perkasa (NPM: 085022018)\nPredikat : SANGAT BAIK (A / 94.8)\nKeterangan : Atas keberhasilan menyelesaikan seluruh program magang industri dan pengembangan platform digital di Lido Lake Resort by MNC Hotel.", indent=False, italic=True)
    
    add_p("Lampiran 8. Surat Keterangan Selesai Magang & Penilaian Industri", bold=True, size=12, indent=False, space_before=12, space_after=4)
    add_p("Penerbit : Human Resources Department Lido Lake Resort by MNC Hotel\nPenilai : Heru Prasetyo, S.Kom. (Supervisor Pembimbing Lapangan)\nAspek Penilaian : Disiplin Kerja (95), Kualitas Teknis Pemrograman (96), Kerja Sama Tim (93), Inovasi & Problem Solving (95).", indent=False, italic=True)
    
    add_p("Lampiran 9. Dokumentasi Foto Kegiatan PKMI di Lido Lake Resort", bold=True, size=12, indent=False, space_before=12, space_after=4)
    add_p("Dokumentasi mencakup rangkaian kegiatan harian mahasiswa magang yang meliputi: perancangan arsitektur basis data, sesi presentasi kemajuan antarmuka bersama tim Marketing Communication, pengujian fitur Bottom Sheet dan Lightbox di hadapan pembimbing lapangan, serta serah terima sistem secara resmi kepada jajaran manajemen Lido Lake Resort by MNC Hotel.", indent=False, italic=True)

    print(f"Menyimpan dokumen Word ke: {OUTPUT_DOCX}")
    doc.save(OUTPUT_DOCX)
    print("Dokumen Word berhasil dibuat 100% sempurna!")

if __name__ == '__main__':
    create_full_report()
