"""Generate a clean, minimalist, human-styled 17-slide MSc presentation for GPT-3 (Brown et al., 2020)."""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

BASE_DIR = Path(r"c:\Users\90535\source\yüksek_lisans\makine öğrenmesi_sunum")
FIG_DIR = BASE_DIR / "assets" / "figures"
OUT_PPTX = BASE_DIR / "GPT3_Sade_Yuksek_Lisans_Sunumu.pptx"

# Restrained academic palette (1 primary color + neutrals + 1 subtle emphasis)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(38, 38, 38)           # Warm charcoal body text (#262626)
MUTED = RGBColor(107, 114, 128)      # Subtle gray captions & kickers (#6B7280)
NAVY = RGBColor(27, 54, 93)          # Classic academic navy (#1B365D)
RULE = RGBColor(217, 222, 228)       # Thin hairline divider (#D9DEE4)
SOFT_BG = RGBColor(244, 246, 249)    # Very light subtle slate tint (#F4F6F9)
BURGUNDY = RGBColor(148, 36, 44)     # Restrained emphasis for warnings/weaknesses (#94242C)

FONT_NAME = "Segoe UI"
FONT_MONO = "Consolas"
TOTAL_SLIDES = 19
BURGUNDY_SOFT = RGBColor(250, 241, 242)  # Very subtle soft blush tint for gradient-update steps


def set_bg(slide, color: RGBColor = WHITE) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_line(slide, x1: float, y1: float, x2: float, y2: float, color: RGBColor = RULE, pt: float = 0.75) -> None:
    conn = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = color
    conn.line.width = Pt(pt)


def tr_upper(s: str) -> str:
    return s.replace("i", "İ").replace("ı", "I").upper()


def add_header_footer(slide, section: str, title: str, slide_num: int) -> None:
    set_bg(slide, WHITE)

    # Quiet plain-text section kicker (explicitly left-aligned)
    tb_k = slide.shapes.add_textbox(Inches(0.75), Inches(0.36), Inches(9.0), Inches(0.28))
    tf_k = tb_k.text_frame
    tf_k.margin_left = tf_k.margin_right = tf_k.margin_top = tf_k.margin_bottom = 0
    pk = tf_k.paragraphs[0]
    pk.alignment = PP_ALIGN.LEFT
    rk = pk.add_run()
    rk.text = tr_upper(section)
    rk.font.name = FONT_NAME
    rk.font.size = Pt(10.5)
    rk.font.bold = True
    rk.font.color.rgb = MUTED

    # Clean slide title (explicitly left-aligned)
    tb_t = slide.shapes.add_textbox(Inches(0.75), Inches(0.64), Inches(11.83), Inches(0.55))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_right = tf_t.margin_top = tf_t.margin_bottom = 0
    pt_p = tf_t.paragraphs[0]
    pt_p.alignment = PP_ALIGN.LEFT
    rt = pt_p.add_run()
    rt.text = title
    rt.font.name = FONT_NAME
    rt.font.size = Pt(25)
    rt.font.bold = True
    rt.font.color.rgb = NAVY

    # Single understated hairline below title
    add_line(slide, 0.75, 1.24, 12.58, 1.24, RULE, 0.9)

    # Minimal footer
    add_line(slide, 0.75, 6.96, 12.58, 6.96, RULE, 0.6)

    tb_fl = slide.shapes.add_textbox(Inches(0.75), Inches(7.04), Inches(9.5), Inches(0.30))
    tf_fl = tb_fl.text_frame
    tf_fl.margin_left = tf_fl.margin_right = tf_fl.margin_top = tf_fl.margin_bottom = 0
    p_fl = tf_fl.paragraphs[0]
    r_fl = p_fl.add_run()
    r_fl.text = "Language Models are Few-Shot Learners (Brown et al., 2020)"
    r_fl.font.name = FONT_NAME
    r_fl.font.size = Pt(10)
    r_fl.font.color.rgb = MUTED

    tb_fr = slide.shapes.add_textbox(Inches(11.2), Inches(7.04), Inches(1.38), Inches(0.30))
    tf_fr = tb_fr.text_frame
    tf_fr.margin_left = tf_fr.margin_right = tf_fr.margin_top = tf_fr.margin_bottom = 0
    p_fr = tf_fr.paragraphs[0]
    p_fr.alignment = PP_ALIGN.RIGHT
    r_fr = p_fr.add_run()
    r_fr.text = f"{slide_num} / {TOTAL_SLIDES}"
    r_fr.font.name = FONT_NAME
    r_fr.font.size = Pt(10)
    r_fr.font.color.rgb = MUTED


def add_bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: list,
    font_size: float = 16.5,
    space_after: float = 12,
    bullet_char: str = "•  ",
    heading: str = None,
    heading_color: RGBColor = NAVY,
) -> None:
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    first = True
    if heading:
        p = tf.paragraphs[0]
        p.space_after = Pt(10)
        r = p.add_run()
        r.text = heading
        r.font.name = FONT_NAME
        r.font.size = Pt(font_size + 2)
        r.font.bold = True
        r.font.color.rgb = heading_color
        first = False

    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(space_after)
        p.line_spacing = 1.22

        if bullet_char:
            rb = p.add_run()
            rb.text = bullet_char
            rb.font.name = FONT_NAME
            rb.font.size = Pt(font_size)
            rb.font.bold = True
            rb.font.color.rgb = NAVY

        if isinstance(item, tuple):
            lead, body = item[0], item[1]
            lead_color = item[2] if len(item) > 2 else INK
            rl = p.add_run()
            rl.text = lead
            rl.font.name = FONT_NAME
            rl.font.size = Pt(font_size)
            rl.font.bold = True
            rl.font.color.rgb = lead_color

            rt = p.add_run()
            rt.text = body
            rt.font.name = FONT_NAME
            rt.font.size = Pt(font_size)
            rt.font.color.rgb = INK
        else:
            rt = p.add_run()
            rt.text = item
            rt.font.name = FONT_NAME
            rt.font.size = Pt(font_size)
            rt.font.color.rgb = INK


def add_note_strip(slide, x: float, y: float, w: float, h: float, lead: str, text: str, font_size: float = 14.5) -> None:
    """Subtle pale-gray note bar without rounded corners or loud colors (classic academic style)."""
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    rect.fill.solid()
    rect.fill.fore_color.rgb = SOFT_BG
    rect.line.fill.background()

    # Thin vertical left rule (2pt)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.045), Inches(h))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.18), Inches(y + 0.08), Inches(w - 0.30), Inches(h - 0.14))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.line_spacing = 1.18
    if lead:
        r1 = p.add_run()
        r1.text = lead
        r1.font.name = FONT_NAME
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = text
    r2.font.name = FONT_NAME
    r2.font.size = Pt(font_size)
    r2.font.color.rgb = INK


def add_picture_clean(slide, filename: str, x: float, y: float, max_w: float, max_h: float, caption: str = "") -> None:
    """Place a crisp paper figure directly on white canvas with proportional scaling and quiet caption."""
    img_path = FIG_DIR / filename
    with Image.open(img_path) as im:
        iw, ih = im.size

    cap_h = 0.42 if caption else 0.0
    avail_h = max_h - cap_h
    scale = min(max_w / iw, avail_h / ih)
    pw, ph = iw * scale, ih * scale
    px = x + (max_w - pw) / 2
    py = y + (avail_h - ph) / 2

    slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

    if caption:
        tb = slide.shapes.add_textbox(Inches(x), Inches(py + ph + 0.06), Inches(max_w), Inches(cap_h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = caption
        r.font.name = FONT_NAME
        r.font.size = Pt(11.5)
        r.font.italic = True
        r.font.color.rgb = MUTED


def set_cell_borders(cell, top=None, bottom=None) -> None:
    """Apply booktabs-style horizontal-only borders to a PPTX table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        existing = tcPr.find(f"{{{tcPr.nsmap['a']}}}{tag.split(':')[1]}")
        if existing is not None:
            tcPr.remove(existing)

    # Always remove left & right vertical lines
    tcPr.append(parse_xml(f"<a:lnL {nsdecls('a')}><a:noFill/></a:lnL>"))
    tcPr.append(parse_xml(f"<a:lnR {nsdecls('a')}><a:noFill/></a:lnR>"))

    if top:
        w_emu, hex_col = top
        tcPr.append(
            parse_xml(
                f'<a:lnT {nsdecls("a")} w="{w_emu}"><a:solidFill><a:srgbClr val="{hex_col}"/></a:solidFill></a:lnT>'
            )
        )
    else:
        tcPr.append(parse_xml(f"<a:lnT {nsdecls('a')}><a:noFill/></a:lnT>"))

    if bottom:
        w_emu, hex_col = bottom
        tcPr.append(
            parse_xml(
                f'<a:lnB {nsdecls("a")} w="{w_emu}"><a:solidFill><a:srgbClr val="{hex_col}"/></a:solidFill></a:lnB>'
            )
        )
    else:
        tcPr.append(parse_xml(f"<a:lnB {nsdecls('a')}><a:noFill/></a:lnB>"))


def add_booktabs_table(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: list,
    rows: list,
    col_widths: list,
    font_size: float = 14.0,
    highlight_row: int = None,
) -> None:
    """Classic academic booktabs table: soft header, white rows, horizontal rules only."""
    n_rows = len(rows) + 1
    n_cols = len(headers)
    shape = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shape.table
    tbl.first_row = False
    tbl.horz_banding = False

    for ci, cw in enumerate(col_widths):
        tbl.columns[ci].width = Inches(cw)

    # Keep header row compact and give body rows generous breathing room
    hdr_h = min(0.46, h / n_rows)
    body_h = (h - hdr_h) / len(rows)
    tbl.rows[0].height = Inches(hdr_h)
    for ri in range(len(rows)):
        tbl.rows[ri + 1].height = Inches(body_h)

    # Header row
    for ci, h_text in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = SOFT_BG
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.10)
        cell.margin_right = Inches(0.10)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        set_cell_borders(cell, top=(19050, "1B365D"), bottom=(12700, "1B365D"))

        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_NAME
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = NAVY

    # Body rows
    for ri, row_data in enumerate(rows):
        is_last = ri == len(rows) - 1
        is_hl = highlight_row is not None and ri == highlight_row
        b_spec = (19050, "1B365D") if is_last else (6350, "DCE1E7")

        for ci, val in enumerate(row_data):
            cell = tbl.cell(ri + 1, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = SOFT_BG if is_hl else WHITE
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.07)
            cell.margin_bottom = Inches(0.07)
            set_cell_borders(cell, top=None, bottom=b_spec)

            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = FONT_NAME
            r.font.size = Pt(font_size)
            r.font.bold = is_hl or (ci == 0)
            r.font.color.rgb = NAVY if is_hl else INK


def set_notes(slide, text: str) -> None:
    ns = slide.notes_slide
    ns.notes_text_frame.text = text.strip()


def build_presentation() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: KAPAK (Sade, beyaz akademik kapak)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, WHITE)

    # Restrained vertical navy stripe on left edge
    stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = NAVY
    stripe.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(1.15), Inches(1.55), Inches(10.8), Inches(0.40))
    p = tb1.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = "YÜKSEK LİSANS MAKİNE ÖĞRENMESİ DERSİ • MAKALE SUNUMU"
    r.font.name = FONT_NAME
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = MUTED

    tb2 = s1.shapes.add_textbox(Inches(1.15), Inches(2.10), Inches(11.0), Inches(1.70))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    r = p.add_run()
    r.text = "Language Models are Few-Shot Learners"
    r.font.name = FONT_NAME
    r.font.size = Pt(40)
    r.font.bold = True
    r.font.color.rgb = NAVY

    p2 = tf2.add_paragraph()
    p2.space_before = Pt(10)
    r2 = p2.add_run()
    r2.text = "GPT-3: Büyük Dil Modellerinde Bağlam İçi Öğrenme"
    r2.font.name = FONT_NAME
    r2.font.size = Pt(21)
    r2.font.color.rgb = INK

    add_line(s1, 1.15, 4.25, 6.50, 4.25, NAVY, 1.5)

    tb3 = s1.shapes.add_textbox(Inches(1.15), Inches(4.55), Inches(10.5), Inches(1.60))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    meta_lines = [
        ("Makale: ", "Tom B. Brown et al. (OpenAI, NeurIPS 2020, arXiv:2005.14165)"),
        ("Odak: ", "Fine-tuning olmadan, yalnızca birkaç örnekle yeni görevleri çözmek"),
        ("Hazırlayan: ", "[Adınız Soyadınız]   |   Tarih: [Sunum Tarihi]"),
    ]
    for i, (k, v) in enumerate(meta_lines):
        pm = tf3.paragraphs[0] if i == 0 else tf3.add_paragraph()
        pm.space_after = Pt(8)
        rk = pm.add_run()
        rk.text = k
        rk.font.name = FONT_NAME
        rk.font.size = Pt(14.5)
        rk.font.bold = True
        rk.font.color.rgb = NAVY
        rv = pm.add_run()
        rv.text = v
        rv.font.name = FONT_NAME
        rv.font.size = Pt(14.5)
        rv.font.color.rgb = INK

    set_notes(
        s1,
        "Merhaba hocam ve arkadaşlar. Bugün modern yapay zekâda dönüm noktası olan GPT-3 makalesini — 'Language Models are Few-Shot Learners' — ana mantığı, temel bulguları ve sınırlarıyla sade biçimde inceleyeceğiz.",
    )

    # =========================================================================
    # SLIDE 2: MAKALENİN ANA FİKRİ (Tek bakışta paradigma değişimi)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header_footer(s2, "Giriş", "Bu Makale Neyi Değiştirdi?", 2)

    add_note_strip(
        s2, 0.75, 1.50, 11.83, 1.05,
        "Ana Tez: ",
        "Bir dil modelini yeterince büyüttüğümüzde (175 milyar parametre), yeni bir görev için ağırlıkları yeniden eğitmeye gerek kalmaz; yalnızca metin girdisinin içinde birkaç örnek göstermek yeterlidir.",
        font_size=16.5,
    )

    # Two clean columns separated by a single hairline (no cards!)
    add_bullets(
        s2, 0.75, 2.95, 5.50, 3.60,
        [
            ("Ön-eğitim + İnce Ayar (Fine-Tuning): ", "BERT, RoBERTa ve T5 gibi modellerde mimari geneldir ama öğrenme göreve özeldir."),
            ("Her görev için yeni veri: ", "Özetleme, çeviri veya soru-cevap için ayrı ayrı binlerce etiketli örnek gerekir."),
            ("Ağırlık güncellemesi: ", "Her görevde gradyan inişi ile model ağırlıkları (θ) değiştirilir."),
        ],
        font_size=15.5, space_after=14,
        heading="Eski Yaklaşım (2018–2019)", heading_color=MUTED,
    )

    add_line(s2, 6.66, 2.95, 6.66, 6.35, RULE, 0.9)

    add_bullets(
        s2, 7.05, 2.95, 5.53, 3.60,
        [
            ("Tek bir dev model: ", "175 milyar parametreli tek bir otoregresif dil modeli (GPT-3) eğitilir."),
            ("Sıfır gradyan güncellemesi: ", "Test anında ağırlıklar tamamen sabit kalır (Δθ = 0)."),
            ("Bağlam içi öğrenme (In-Context): ", "Görev yalnızca girdi metninde (prompt) 1 veya birkaç örnekle tarif edilir."),
        ],
        font_size=15.5, space_after=14,
        heading="GPT-3 Yaklaşımı (2020)", heading_color=NAVY,
    )

    set_notes(
        s2,
        "Makalenin kalbi tek bir fikirde toplanıyor: 2018-2019'da BERT gibi modellerle tek bir mimariyi her görevde kullanmaya başladık ama yine de her yeni iş için binlerce etiketli veri toplayıp ağırlıkları güncellememiz (fine-tuning) gerekiyordu. GPT-3 'modeli yeterince büyütürsek ağırlıklara hiç dokunmadan sadece metinle görev tarif edebiliriz' diyor.",
    )

    # =========================================================================
    # SLIDE 3: NEDEN FINE-TUNING SORUNLUYDU?
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header_footer(s3, "Motivasyon", "Neden 'Fine-Tuning' Yaklaşımı Yetersiz Görüldü?", 3)

    add_bullets(
        s3, 0.75, 1.65, 11.6, 4.30,
        [
            ("1. Etiketli Veri Maliyeti: ",
             "Her yeni dil görevi için 1.000 ile 100.000 arasında etiketli örnek toplamak hem pahalıdır hem de gerçek dünya çeşitliliğine ölçeklenmez."),
            ("2. Sahte Korelasyonlar (Spurious Correlations): ",
             "Çok büyük bir modeli dar bir görev verisine ince ayar yaptığınızda, model görevin mantığını öğrenmek yerine veri setindeki yüzeysel ipuçlarını ezberler. Dağılım dışı (OOD) veride performans hızla düşer."),
            ("3. İnsan Öğrenmesiyle Uyumsuzluk: ",
             "İnsanlar yeni bir görevi anlamak için on binlerce örnek görmez; kısa bir yönerge veya 1–2 örnek yeterlidir ve konuşma içinde anında görev değiştirebilirler."),
        ],
        font_size=17.5, space_after=24, bullet_char="",
    )

    add_note_strip(
        s3, 0.75, 5.75, 11.83, 0.85,
        "Hedef: ",
        "Hem veri toplamadan hem de ince ayar sırasında genel bilgiyi bozmadan, insan esnekliğine yaklaşan tek bir dil modeli kurmak.",
        font_size=15.0,
    )

    set_notes(
        s3,
        "Yazarlar fine-tuning'i terk etmek istemelerinin 3 net sebebini sıralıyor. Özellikle 2. madde yüksek lisans açısından çok önemli: büyük bir modeli küçük bir veri setine fine-tune edince test skorları çok yüksek görünse bile model aslında veri setindeki gizli ipuçlarını ezberliyor ve farklı bir kaynaktan veri gelince çöküyor.",
    )

    # =========================================================================
    # SLIDE 4: META-LEARNING (Figure 1.1 wide layout)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header_footer(s4, "Ana Mekanizma", "Nasıl Çalışıyor? Meta-Öğrenme (Dış ve İç Döngü)", 4)

    add_bullets(
        s4, 0.75, 1.48, 5.65, 1.75,
        [
            ("Dış Döngü (Outer Loop — Ön-Eğitim): ",
             "300 milyar token okunurken gradyan inişi (SGD/Adam) ile ağırlıklar güncellenir; dilbilgisi, genel kültür ve örüntü tanıma becerileri ağırlıklara işlenir."),
        ],
        font_size=14.5, space_after=6,
    )

    add_bullets(
        s4, 6.75, 1.48, 5.83, 1.75,
        [
            ("İç Döngü (Inner Loop — In-Context): ",
             "Çıkarım anında ağırlıklar hiç değişmez (Δθ = 0). Bağlamdaki birkaç örnek yalnızca ileri yayılım (forward pass) aktivasyonlarıyla doğru beceriyi tetikler."),
        ],
        font_size=14.5, space_after=6,
    )

    add_picture_clean(
        s4, "fig1_1_meta_learning.png", 1.15, 3.30, 11.0, 3.45,
        "Şekil 1.1 (Makale s. 3): Üstte ağırlık güncelleyen dış döngü (ön-eğitim); altta ağırlık değiştirmeden çalışan iç döngü (bağlam içi öğrenme).",
    )

    set_notes(
        s4,
        "Bu grafik makalenin kalbini özetliyor. Üstteki mor ok, normal eğitim sürecimiz: model internetteki yüz milyarlarca kelimeyi okurken aslında çeviri, toplama, kelime düzeltme gibi binlerce alt kalıbı tek bir 'sonraki kelimeyi tahmin et' hedefiyle öğreniyor. Alttaki dikey mavi oklar ise test anı: artık hiçbir gradyan güncellemesi yok, model sadece bağlama yazdığımız birkaç örneğe bakarak hangi beceriyi kullanacağını anlıyor.",
    )

    # =========================================================================
    # SLIDE 5: BAĞLAM İÇİ ÖĞRENME (Zero-Shot, One-Shot, Few-Shot adım adım)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header_footer(s5, "Değerlendirme Yöntemi", "Bağlam İçi Öğrenme: Ağırlık Güncellemeden Görev Çözmek", 5)

    add_note_strip(
        s5, 0.75, 1.44, 11.83, 0.72,
        "Ortak Kural: ",
        "Bu üç ayarda da model yeniden eğitilmez; ağırlıklar tamamen sabittir (Δθ = 0). Görev yalnızca girdi metniyle (prompt) tarif edilir.",
        font_size=14.2,
    )

    def add_prompt_block(slide, x: float, y: float, w: float, h: float, lines: list) -> None:
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        box.fill.solid()
        box.fill.fore_color.rgb = SOFT_BG
        box.line.color.rgb = RULE
        box.line.width = Pt(0.75)

        tb = slide.shapes.add_textbox(Inches(x + 0.12), Inches(y + 0.10), Inches(w - 0.24), Inches(h - 0.18))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for li, (code_txt, tag_txt, is_prompt) in enumerate(lines):
            p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
            p.space_after = Pt(5)
            p.line_spacing = 1.15
            rc = p.add_run()
            rc.text = code_txt
            rc.font.name = FONT_MONO
            rc.font.size = Pt(10.5)
            rc.font.bold = is_prompt
            rc.font.color.rgb = NAVY if is_prompt else INK
            if tag_txt:
                rt = p.add_run()
                rt.text = f"  {tag_txt}"
                rt.font.name = FONT_NAME
                rt.font.size = Pt(10.0)
                rt.font.italic = True
                rt.font.color.rgb = MUTED

    ic_cols = [
        (
            "1. Zero-Shot (K = 0)",
            "Sadece görev tanımı + soru",
            [
                ("İngilizce'den Türkçe'ye çevir:", "(talimat)", False),
                ("cheese => ?", "(istem)", True),
            ],
            "Hiç örnek verilmez. Model formatı kendi tahmin ederek yanıt üretir (peynir). Çıktı biçimi belirsiz kaldığı için bazen insanlar için bile zordur.",
        ),
        (
            "2. One-Shot (K = 1)",
            "Görev tanımı + 1 örnek + soru",
            [
                ("İngilizce'den Türkçe'ye çevir:", "(talimat)", False),
                ("sea otter => su samuru", "(1 örnek)", False),
                ("cheese => ?", "(istem)", True),
            ],
            "Tek bir örnek modelin beklenen çıktı formatını görmesini sağlar. Yazarlar bunun insanlara görev tarif etmeye en yakın ve en adil kıyaslama olduğunu vurgular.",
        ),
        (
            "3. Few-Shot (K = 10–100)",
            "Görev tanımı + birkaç örnek + soru",
            [
                ("İngilizce'den Türkçe'ye çevir:", "(talimat)", False),
                ("sea otter => su samuru", "(örnek 1)", False),
                ("peppermint => nane", "(örnek 2)", False),
                ("plush giraffe => peluş zürafa", "(örnek 3)", False),
                ("cheese => ?", "(istem)", True),
            ],
            "Bağlam penceresine (2048 token) sığan örneklerle model görevin kalıbını en net biçimde kavrar; yine hiçbir ağırlık güncellemesi yapılmaz.",
        ),
    ]

    ic_xs = [0.75, 4.82, 8.89]
    for idx, (ctitle, csub, plines, cdesc) in enumerate(ic_cols):
        cx = ic_xs[idx]
        # Heading + short subtitle
        tb_h = s5.shapes.add_textbox(Inches(cx), Inches(2.38), Inches(3.72), Inches(0.62))
        tf_h = tb_h.text_frame
        tf_h.word_wrap = True
        tf_h.margin_left = tf_h.margin_right = tf_h.margin_top = tf_h.margin_bottom = 0
        p1 = tf_h.paragraphs[0]
        r1 = p1.add_run()
        r1.text = ctitle
        r1.font.name = FONT_NAME
        r1.font.size = Pt(16.5)
        r1.font.bold = True
        r1.font.color.rgb = NAVY
        p2 = tf_h.add_paragraph()
        p2.space_before = Pt(2)
        r2 = p2.add_run()
        r2.text = csub
        r2.font.name = FONT_NAME
        r2.font.size = Pt(12.0)
        r2.font.color.rgb = MUTED

        # Prompt box (uniform clean height so columns align visually)
        add_prompt_block(s5, cx, 3.08, 3.72, 1.88, plines)

        # Plain Turkish intuition underneath
        tb_d = s5.shapes.add_textbox(Inches(cx), Inches(5.12), Inches(3.72), Inches(1.65))
        tf_d = tb_d.text_frame
        tf_d.word_wrap = True
        tf_d.margin_left = tf_d.margin_right = tf_d.margin_top = tf_d.margin_bottom = 0
        pd = tf_d.paragraphs[0]
        pd.line_spacing = 1.22
        rd = pd.add_run()
        rd.text = cdesc
        rd.font.name = FONT_NAME
        rd.font.size = Pt(13.5)
        rd.font.color.rgb = INK

        if idx < 2:
            add_line(s5, cx + 3.88, 2.38, cx + 3.88, 6.68, RULE, 0.75)

    set_notes(
        s5,
        "İngilizce-Türkçe çeviri örneğini adım adım burada görüyoruz: Hedefimiz 'cheese' kelimesinin Türkçesini ('peynir') almak. Soldan sağa üç ayarın ortak noktası çok net: modelin ağırlıklarına hiç dokunulmaz (Δθ = 0). Zero-Shot'ta sadece talimat verilir; One-Shot'ta 1 örnek eklenir ki insanlara görev anlatmaya en yakın ayar budur; Few-Shot'ta ise 2048 tokenlık bağlama sığabildiği kadar örnek gösterilir.",
    )

    # =========================================================================
    # SLIDE 6 (YENİ): GELENEKSEL FINE-TUNING ADIM ADIM (Kıyaslama)
    # =========================================================================
    s6_ft = prs.slides.add_slide(blank)
    add_header_footer(s6_ft, "Değerlendirme Yöntemi", "Geleneksel Fine-Tuning Adım Adım Nasıl Çalışır? (Kıyaslama)", 6)

    # Left column: 4-step clean vertical flow (no loud neon pills)
    tb_lh = s6_ft.shapes.add_textbox(Inches(0.75), Inches(1.45), Inches(6.20), Inches(0.35))
    plh = tb_lh.text_frame.paragraphs[0]
    rlh = plh.add_run()
    rlh.text = "Aynı Çeviri Görevi Fine-Tuning İle Nasıl Çözülür?"
    rlh.font.name = FONT_NAME
    rlh.font.size = Pt(15.5)
    rlh.font.bold = True
    rlh.font.color.rgb = NAVY

    def add_flow_box(slide, x: float, y: float, w: float, h: float, label: str, text: str, is_update: bool = False) -> None:
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        box.fill.solid()
        box.fill.fore_color.rgb = BURGUNDY_SOFT if is_update else SOFT_BG
        box.line.color.rgb = BURGUNDY if is_update else RULE
        box.line.width = Pt(0.9 if is_update else 0.75)

        tb = slide.shapes.add_textbox(Inches(x + 0.14), Inches(y + 0.05), Inches(w - 0.28), Inches(h - 0.10))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if is_update else PP_ALIGN.LEFT
        if label:
            r1 = p.add_run()
            r1.text = label
            r1.font.name = FONT_NAME
            r1.font.size = Pt(12.5)
            r1.font.bold = True
            r1.font.color.rgb = BURGUNDY if is_update else NAVY
        r2 = p.add_run()
        r2.text = text
        r2.font.name = FONT_NAME if is_update else FONT_MONO
        r2.font.size = Pt(12.2)
        r2.font.bold = is_update
        r2.font.color.rgb = BURGUNDY if is_update else INK

    def add_down_arrow(slide, cx: float, y: float) -> None:
        tb = slide.shapes.add_textbox(Inches(cx - 0.20), Inches(y), Inches(0.40), Inches(0.24))
        tf = tb.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = "↓"
        r.font.name = FONT_NAME
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = MUTED

    fx, fw = 0.75, 6.10
    fcx = fx + fw / 2.0

    add_flow_box(s6_ft, fx, 1.92, fw, 0.50, "Adım 1 (Örnek #1):  ", "sea otter => su samuru")
    add_down_arrow(s6_ft, fcx, 2.42)
    add_flow_box(s6_ft, fx + 0.25, 2.66, fw - 0.50, 0.42, "Gradyan Güncellemesi: ", "Hata ölçülür, ağırlıklar (θ) güncellenir", is_update=True)
    add_down_arrow(s6_ft, fcx, 3.08)

    add_flow_box(s6_ft, fx, 3.32, fw, 0.50, "Adım 2 (Örnek #2):  ", "peppermint => nane")
    add_down_arrow(s6_ft, fcx, 3.82)
    add_flow_box(s6_ft, fx + 0.25, 4.06, fw - 0.50, 0.42, "Gradyan Güncellemesi: ", "Ağırlıklar (θ) tekrar güncellenir", is_update=True)
    add_down_arrow(s6_ft, fcx, 4.48)

    add_flow_box(s6_ft, fx, 4.72, fw, 0.52, "Adım 3 (Binlerce Örnek):  ", "plush giraffe => peluş zürafa (×10³–10⁵)")
    add_down_arrow(s6_ft, fcx, 5.24)
    add_flow_box(s6_ft, fx + 0.25, 5.48, fw - 0.50, 0.42, "Gradyan Güncellemesi: ", "Model yalnızca bu göreve uzmanlaşır", is_update=True)
    add_down_arrow(s6_ft, fcx, 5.90)

    add_flow_box(s6_ft, fx, 6.14, fw, 0.52, "Adım 4 (Test Anı):  ", "cheese => peynir  (talimat gerekmez)")

    add_line(s6_ft, 7.20, 1.50, 7.20, 6.65, RULE, 0.9)

    # Right column: Crisp comparison takeaways
    add_bullets(
        s6_ft, 7.55, 1.50, 5.03, 5.10,
        [
            ("Fine-Tuning (Δθ ≠ 0): ",
             "Her yeni görev için 1.000–100.000 etiketli örnek toplanır ve modelin ağırlıkları defalarca güncellenir. Çıkan model yalnızca o tek görevi yapar."),
            ("GPT-3 / In-Context (Δθ = 0): ",
             "Hiç eğitim yapılmaz. Aynı genel model, prompt'taki 1 veya birkaç örnek değiştirilerek saniyeler içinde başka bir göreve geçebilir."),
            ("Bu makaledeki rolü: ",
             "Yazarlar GPT-3'e hiç Fine-Tuning uygulamamıştır; Fine-Tuning yalnızca literatürdeki üst sınır (kıyaslama referansı) olarak gösterilir."),
        ],
        font_size=15.0, space_after=18,
        heading="Tek Bakışta Temel Fark", heading_color=NAVY,
    )

    set_notes(
        s6_ft,
        "Şimdi aynı çeviri örneğini geleneksel Fine-Tuning ile kıyaslayalım. Soldaki akışta kritik farkı net görüyoruz: her bir örnekten sonra hata hesaplanıp kırmızı kutulardaki gibi ağırlıklar (θ) güncelleniyor ve bu işlem binlerce örnek boyunca tekrarlanıyor. Sonunda elimizde sadece çeviri yapan uzman bir model kalıyor. GPT-3'te ise bir önceki slaytta gördüğümüz gibi bu kırmızı ağırlık güncelleme adımlarının hiçbiri yok.",
    )

    # =========================================================================
    # SLIDE 7: MİMARİ VE ÖLÇEK (TABLO 1 / 3 — Sade 4 satırlık tablo)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header_footer(s6, "Mimari ve Ölçek", "GPT-3 Mimarisi ve Ölçeklenen Model Ailesi", 7)

    add_bullets(
        s6, 0.75, 1.48, 11.83, 1.45,
        [
            ("Mimari GPT-2 ile neredeyse aynıdır: ",
             "Yalnızca çözücü (Decoder-Only) otoregresif Transformer, 2048 token bağlam penceresi, Byte-Level BPE tokenizer (~0.7 kelime/token)."),
            ("Tek mimari değişiklik: ",
             "Katmanlar arasında dönüşümlü olarak standart yoğun (dense) ve yerel bantlı seyrek (locally banded sparse) öz-dikkat kullanılır."),
        ],
        font_size=15.5, space_after=10,
    )

    # Clean 4-row representative table (instead of overwhelming 8-row matrix)
    add_booktabs_table(
        s6, 0.75, 3.08, 11.83, 2.30,
        ["Model (8 Modelden Örnekler)", "Parametre", "Katman / Gizli Boyut", "Batch Size", "Learning Rate"],
        [
            ["GPT-3 Small", "125 Milyon", "12 katman  /  768", "0.5M token", "6.0 × 10⁻⁴"],
            ["GPT-3 XL", "1.3 Milyar", "24 katman  /  2.048", "1.0M token", "2.0 × 10⁻⁴"],
            ["GPT-3 13B", "13 Milyar", "40 katman  /  5.140", "2.0M token", "1.0 × 10⁻⁴"],
            ["GPT-3 175B (Ana Model)", "175 Milyar", "96 katman  /  12.288", "3.2M token", "0.6 × 10⁻⁴"],
        ],
        col_widths=[3.20, 2.15, 2.78, 1.90, 1.80],
        font_size=14.0,
        highlight_row=3,
    )

    add_note_strip(
        s6, 0.75, 5.65, 11.83, 1.00,
        "Tablodaki kritik detay: ",
        "Tüm 8 model sabit 300 milyar token ile eğitilmiştir. Model büyüdükçe Batch Size artarken (0.5M → 3.2M) Learning Rate küçülür (6×10⁻⁴ → 0.6×10⁻⁴); büyük ağlarda kararlı optimizasyon için küçük adım gerekir (Gradient Noise Scale).",
        font_size=14.0,
    )

    set_notes(
        s6,
        "GPT-3 yeni bir mimari icadı değildir; GPT-2 ile neredeyse aynıdır. Tek fark, dikkat katmanlarının bir yoğun bir seyrek (locally banded sparse) gitmesidir. Makalede ölçeğin etkisini ölçmek için 125M'den 175B'ye 8 model eğitilmiş; burada tabloyu sadeleştirmek için 4 temsilci boyutu görüyorsunuz. Dikkat çekici optimizasyon kuralı: model büyüdükçe batch büyür ama öğrenme oranı 10 kat düşürülür.",
    )

    # =========================================================================
    # SLIDE 7: VERİ SETİ VE FİLTRELEME (TABLO 2 / 3 — Sade 5 satırlık tablo)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header_footer(s7, "Eğitim Verisi", "45 TB Ham İnternet Verisinden 570 GB Temiz Derleme", 8)

    add_bullets(
        s7, 0.75, 1.48, 11.83, 1.50,
        [
            ("3 aşamalı temizlik: ",
             "45 TB Common Crawl verisi, kaliteli kaynaklara (WebText, Wikipedia, kitaplar) benzerlik ölçen bir sınıflandırıcıyla 570 GB'a indirilmiş ve kopya belgeler (MinHashLSH) silinmiştir."),
            ("Stokastik Pareto seçimi (α = 9): ",
             "Sert bir eşik yerine olasılıksal seçim yapılarak hem kalite hem de konu çeşitliliği korunmuştur."),
        ],
        font_size=15.0, space_after=8,
    )

    add_booktabs_table(
        s7, 0.75, 3.05, 11.83, 2.55,
        ["Veri Kaynağı", "Toplam Token", "Eğitim Ağırlığı", "300B Tokenda Görülme (Epoch)"],
        [
            ["Common Crawl (filtrelenmiş)", "410 Milyar", "%60", "0.44 kez  (yarısı bile bitmez)"],
            ["WebText2 (seçilmiş web)", "19 Milyar", "%22", "2.9 kez"],
            ["Books1 + Books2 (kitaplar)", "67 Milyar", "%16", "1.9 kez / 0.43 kez"],
            ["İngilizce Wikipedia", "3 Milyar", "%3", "3.4 kez  (en sık tekrar)"],
        ],
        col_widths=[3.60, 2.20, 2.20, 3.83],
        font_size=14.0,
        highlight_row=3,
    )

    add_note_strip(
        s7, 0.75, 5.82, 11.83, 0.85,
        "Temel ilke: ",
        "Veri setleri büyüklükleriyle değil, kaliteleriyle orantılı örneklenmiştir. Yüksek veri kalitesi uğruna Wikipedia'nın 3.4 kez tekrar görülmesi (hafif overfitting riski) bilinçli olarak kabul edilmiştir.",
        font_size=14.0,
    )

    set_notes(
        s7,
        "Ham internet verisi çok gürültülü olduğu için yazarlar 45 terabaytlık Common Crawl'ı bir kalite sınıflandırıcısıyla 570 gigabayta indiriyor. Tablodaki en önemli mantık şudur: veri setleri boyutlarına göre değil kalitelerine göre ağırlıklandırılıyor. Bu yüzden dev Common Crawl'un yarısı bile görülmezken, sadece 3 milyar tokenlık Wikipedia 3.4 kez okunuyor.",
    )

    # =========================================================================
    # SLIDE 8: HESAPLAMA VE ÖLÇEKLEME YASASI (Figure 3.1)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header_footer(s8, "Ölçekleme Yasaları", "Hesaplama Maliyeti ve Güç Yasası (Power-Law Scaling)", 9)

    add_bullets(
        s8, 0.75, 1.55, 5.55, 5.05,
        [
            ("Hesaplama formülü (C ≈ 6·N·D): ",
             "Parametre başına ileri geçiş 2 FLOP, geri geçiş 4 FLOP tutar. GPT-3 175B toplam 3,640 PetaFLOP-gün (3.14×10²³ FLOP) harcamıştır."),
            ("Kayıp düzleşmeden düşüyor: ",
             "100 bin parametreden 175 milyara kadar 6 büyüklük mertebesi boyunca doğrulama kaybı pürüzsüz bir güç yasasını izler: L(C) = 2.57 · C⁻⁰·⁰⁴⁸."),
            ("Aşırı ezber (overfitting) yok: ",
             "300B token boyunca eğitim ve doğrulama kayıpları arasındaki makas 175B modelde bile neredeyse açılmaz."),
            ("Model büyüdükçe bağlam verimi artar: ",
             "Büyük modeller, prompt içine verilen K örnekten küçük modellere göre çok daha hızlı faydalanır."),
        ],
        font_size=15.0, space_after=15,
    )

    add_picture_clean(
        s8, "fig3_1_power_law_compute.png", 6.55, 1.50, 6.05, 5.15,
        "Şekil 3.1 (Makale s. 11): 6 büyüklük mertebesi boyunca doğrulama kaybı güç yasası çizgisini takip ediyor.",
    )

    set_notes(
        s8,
        "Ölçekleme yasası makalenin bel kemiğidir. Sağdaki grafikte yatay eksen hesaplama gücü, dikey eksen doğrulama kaybı. 175 milyar parametreye çıktığımızda bile eğride bir doyuma ulaşma veya düzleşme görmüyoruz. Ayrıca önemli bir kıyaslama: 2.7B parametreli GPT-3 ile ondan 8 kat küçük RoBERTa-Large neredeyse aynı hesaplama bütçesini harcamış; çünkü büyük modeli daha az tokenda eğitmek daha verimli çıkmıştır.",
    )

    # =========================================================================
    # SLIDE 9: GPT-3 NEREDE PARLADI? (Sade 3 sütunlu metin, grafik kargaşası yok)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header_footer(s9, "Temel Sonuçlar", "GPT-3 Nerede Çok Başarılı Oldu? (Dil, Bilgi ve Çeviri)", 10)

    cols = [
        (
            "Dil Modelleme & Tamamlama",
            [
                ("Penn Tree Bank: ", "Zero-shot perplexity 20.50 (eski rekor 35.8). İnternet öncesi veri olduğu için kirlenme riski sıfır."),
                ("LAMBADA (%86.4): ", "Paragrafın son kelimesini tahmin etmede, 15 örnekle boşluk doldurma formatı verilince eski SOTA (%68.0) açık ara geçildi."),
                ("Neden 1-Shot düştü? ", "Tek örnekte (%72.5) format gürültüsü oluşurken, 15 örnekte model kuralı kavradı."),
            ],
        ),
        (
            "Kapalı Kitap Soru-Cevap",
            [
                ("Harici arama yok: ", "Modelin önünde Wikipedia veya arama motoru (RAG) bulunmaz; tüm bilgi 175B ağırlıktadır."),
                ("TriviaQA (%71.2): ", "Yalnızca 1 örnekle (%68.0) 21 milyon belgeli arama yapan RAG modelini yakaladı, Few-Shot'ta yeni SOTA kurdu."),
                ("Format uyumu: ", "WebQuestions (%14.4 → %41.5) sıçraması, modelin bağlamdan kısa cevap stilini öğrendiğini gösterir."),
            ],
        ),
        (
            "Makine Çevirisi Asimetrisi",
            [
                ("Veri dağılımı: ", "Eğitim verisinin %93'ü İngilizce, yalnızca %7'si diğer dillerdir; paralel çeviri verisi yoktur."),
                ("Yabancı dil → İngilizce: ", "Fr, De ve Ro → En yönlerinde (~40 BLEU) önceki denetimsiz çeviri SOTA'larını ~5 puan geçti."),
                ("İngilizce → Yabancı dil: ", "Özellikle En → Rumence (21.0 BLEU) zayıf kaldı; sebebi İngilizce odaklı BPE tokenizer'dır."),
            ],
        ),
    ]

    col_xs = [0.75, 4.82, 8.89]
    for idx, (ctitle, citems) in enumerate(cols):
        cx = col_xs[idx]
        add_bullets(s9, cx, 1.60, 3.72, 4.95, citems, font_size=14.2, space_after=13, heading=ctitle, heading_color=NAVY)
        if idx < 2:
            add_line(s9, cx + 3.88, 1.60, cx + 3.88, 6.45, RULE, 0.75)

    set_notes(
        s9,
        "Standart NLP görevlerini 3 ana başlıkta topladım: Birincisi dil modellemede PTB ve LAMBADA'da ciddi rekorlar kırıldı. İkincisi, bence en çarpıcı sonuç TriviaQA: harici hiçbir belge aramadan sadece ağırlıklarından bilgi çekerek arama motorlu modelleri geçti. Üçüncüsü çeviri: verinin sadece %7'si İngilizce dışı olmasına rağmen yabancı dilden İngilizceye çeviride çok güçlü, fakat İngilizceden diğer dillere üretimde BPE tokenizer nedeniyle zayıf.",
    )

    # =========================================================================
    # SLIDE 10: SUPERGLUE (Figure 3.8 wide layout)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header_footer(s10, "Temel Sonuçlar", "Veri Verimliliği ve İlk Çatlak: SuperGLUE", 11)

    add_bullets(
        s10, 0.75, 1.46, 5.70, 1.70,
        [
            ("8 örnekle 125.000 örneği geçmek: ",
             "GPT-3 ortalama 71.8 skor alır. Görev başına 8'den az bağlam içi örnekle, 125.000 örnekle fine-tune edilmiş BERT-Large'ı (69.0) geride bırakır."),
        ],
        font_size=14.3, space_after=6,
    )

    add_bullets(
        s10, 6.75, 1.46, 5.83, 1.70,
        [
            ("Aynı pakette büyük tezat: ",
             "COPA (%92.0) ve ReCoRD (91.1) görevlerinde SOTA'ya yaklaşırken, iki cümlede kelime anlamını kıyaslayan WiC görevinde %49.4 ile yazı-tura düzeyinde kalır.", BURGUNDY),
        ],
        font_size=14.3, space_after=6,
    )

    add_picture_clean(
        s10, "fig3_8_superglue.png", 0.90, 3.25, 11.53, 3.55,
        "Şekil 3.8 (Makale s. 20): Solda model ölçeğinin etkisi; sağda yalnızca K < 8 örnekle fine-tuned BERT-Large çizgisinin aşılması.",
    )

    set_notes(
        s10,
        "SuperGLUE, 8 zorlu dil anlama görevinden oluşuyor. Sağdaki grafikte çok etkileyici bir şey görüyoruz: GPT-3 bağlama sadece 8 örnek koyduğunda, 125 bin etiketli örnekle fine-tune edilmiş BERT-Large'ı geçiyor. Ancak burada makalenin en önemli sınırlılığı da ortaya çıkıyor: COPA'da %92 alırken, iki cümleyi kıyaslamayı gerektiren WiC görevinde %49.4 yani rastgele tahmin seviyesinde kalıyor. Sebebini az sonra inceleyeceğiz.",
    )

    # =========================================================================
    # SLIDE 11: EZBER Mİ, HESAPLAMA MI? (Figure 3.10 right column)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header_footer(s11, "Sentetik Görevler", "Ezberliyor mu, Hesaplıyor mu? Aritmetik ve Kelime Testleri", 12)

    add_bullets(
        s11, 0.75, 1.55, 5.55, 5.10,
        [
            ("13B → 175B ani sıçrama: ",
             "Küçük modellerde neredeyse sıfır olan aritmetik başarısı 175B'de aniden fırlar: 2 basamak %100 / %98.9; 3 basamak %80.4 / %94.2. (4–5 basamakta hızla düşer)."),
            ("Ezber olmadığının 2 kanıtı: ",
             "Test edilen 2.000 adet 3 basamaklı işlemin eğitim verisinde eşleşme oranı %1'in altındadır (%0.8 toplama, %0.1 çıkarma) ve hataların çoğu 'elde var 1' unutma hatasıdır."),
            ("Kelime karıştırma ve tersten okuma: ",
             "Araya sembol gizleme %67.2 ile çözülürken, kelimeyi tersten okuma (stcejbo → objects) %0.44 ile tamamen çöker. BPE alt-kelime yapısı karakterleri ters çevirmeyi zorlaştırır."),
        ],
        font_size=14.8, space_after=15,
    )

    add_picture_clean(
        s11, "fig3_10_arithmetic.png", 6.50, 1.55, 6.10, 5.00,
        "Şekil 3.10 (Makale s. 22): 13B'ye kadar düşük kalan aritmetik doğruluğunun 175B parametrede keskin yükselişi.",
    )

    set_notes(
        s11,
        "Burada hocanın aklına hemen şu soru gelir: 'Acaba 3 basamaklı toplamaları internetten ezberlemiş olabilir mi?' Yazarlar bunu bizzat kontrol etmiş: 2.000 test sorusundan eğitim verisinde sadece 17 toplama (%0.8) ve 2 çıkarma (%0.1) bulunmuş. Üstelik yanlış cevaplar rastgele değil, insan gibi 'elde var 1'i unutma hataları. Öte yandan kelimeyi tersten okuma %0.44'te kalıyor çünkü model harf değil BPE parçacıkları görüyor.",
    )

    # =========================================================================
    # SLIDE 12: HABER ÜRETİMİ VE YENİ KELİMELER (Figure 3.13 right column)
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header_footer(s12, "Niteliksel Yetenekler", "İnsan Gözüyle Ayırt Edilemeyen Metinler ve Tek Tanımdan Öğrenme", 13)

    add_bullets(
        s12, 0.75, 1.55, 5.55, 5.10,
        [
            ("Sahte haber deneyi (621 katılımcı): ",
             "İnsanlara ~200 ve ~500 kelimelik gerçek ve model üretimi haberler karıştırılarak sorulmuştur."),
            ("Yazı-tura sınırına iniş (%52): ",
             "160M kontrol modelinin haberleri %86–88 oranında kolayca yakalanırken, GPT-3 175B haberlerinde insan doğruluğu %52'ye düşer (rastgele tahmin %50)."),
            ("Tek tanımdan yeni kelime (Novel Words): ",
             "Hiç var olmayan 'screeg' fiilinin tanımını bir kez okuyup 'We screeghed at each other...' şeklinde doğru geçmiş zaman çekimi kurabilir."),
            ("SAT Analojileri: ",
             "374 soruda %65.2 alarak ABD üniversite adaylarının ortalamasını (%57) geçmiştir."),
        ],
        font_size=14.8, space_after=14,
    )

    add_picture_clean(
        s12, "fig3_13_human_news_detection.png", 6.50, 1.55, 6.10, 5.00,
        "Şekil 3.13 (Makale s. 27): Model boyutu büyüdükçe insanların yapay haberi ayırt etme doğruluğu %50 sınırına iner.",
    )

    set_notes(
        s12,
        "Üretim kalitesini ölçmek için 621 katılımcıyla yapılan deneyde, model büyüdükçe insanların yapay haberi yakalama oranı düzenli biçimde düşüyor ve 175B modelde %52'ye, yani neredeyse yazı-tura seviyesine iniyor. Ayrıca hiç görmediği uydurma bir kelimeyi tek tanımdan dilbilgisi kurallarıyla çekimleyip cümlede kullanabilmesi, sadece kopyalama yapmadığını gösteren güçlü bir niteliksel kanıttır.",
    )

    # =========================================================================
    # SLIDE 13: VERİ KİRLENMESİ (Figure 4.2 wide layout)
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header_footer(s13, "Metodolojik Denetim", "Veri Kirlenmesi (Data Contamination): Model Kopya Çekti mi?", 14)

    add_bullets(
        s13, 0.75, 1.45, 5.70, 1.90,
        [
            ("Ne oldu? ",
             "Ön temizlikteki bir kod hatası yüzünden uzun belgelerde bazı test parçaları eğitimde kalmış; maliyet nedeniyle yeniden eğitim yerine Spark ile N-gram (8–13) taraması yapılmıştır."),
        ],
        font_size=14.2, space_after=6,
    )

    add_bullets(
        s13, 6.75, 1.45, 5.83, 1.90,
        [
            ("Dürüst raporlama: ",
             "4 Wikipedia testi tamamen çıkarılmış; Winograd (-%2.6) ve PIQA (-%3/4) yıldız (*) ile işaretlenmiştir. SQuAD/DROP'ta ise yalnızca pasajlar çakışmış, soru-cevaplar temiz çıkmıştır."),
        ],
        font_size=14.2, space_after=6,
    )

    add_picture_clean(
        s13, "fig4_2_contamination.png", 1.00, 3.40, 11.33, 3.38,
        "Şekil 4.2 (Makale s. 32): Sadece 'Temiz' alt kümedeki skorun tüm teste göre değişimi çoğu görevde sıfır civarındadır.",
    )

    set_notes(
        s13,
        "İnternet verisiyle eğitilen her büyük modelde en kritik bilimsel soru şudur: 'Test soruları eğitim verisine karışmış mı?' Yazarlar bir filtreleme hatası olduğunu açıkça itiraf ediyor ve tüm test setlerini 'Temiz' ve 'Kirli' diye ikiye ayırıyor. Grafikte noktaların çoğunun sıfır çizgisinde olması, genel başarının kopyadan gelmediğini gösteriyor. Şüpheli olan Winograd ve PIQA yıldızla işaretlenmiş, 4 Wikipedia testi ise makaleden çıkarılmıştır.",
    )

    # =========================================================================
    # SLIDE 14: SINIRLILIKLAR (TABLO 3 / 3 — Sade 4 satırlık özet tablo)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_header_footer(s14, "Eleştirel Analiz", "GPT-3 Nerede ve Neden Çöküyor? (Makalenin Öz-Eleştirisi)", 15)

    add_booktabs_table(
        s14, 0.75, 1.55, 11.83, 3.70,
        ["Yapısal Sınırlılık", "Kök Neden", "Somut Başarısızlık Örneği"],
        [
            ["1. Tek yönlü (otoregresif) dikkat",
             "BERT/T5 gibi çift yönlü dikkat yoktur; model metni geriye dönüp okuyamaz ve iki cümleyi karşılıklı kıyaslayamaz.",
             "WiC (%49.4), ANLI (%40.2), QuAC (44.3), Tersten kelime (%0.44)"],
            ["2. Her tokena eşit kayıp (MLE)",
             "Sonraki kelime tahmini tüm kelimeleri eşit sayar; hedef odaklı eylem ve kullanıcı niyeti yoktur.",
             "Uzun metinlerde tekrarlama, kendiyle çelişme ve konu sapması"],
            ["3. Fiziksel dünya (grounding) yokluğu",
             "Görüntü, video veya fiziksel deneyim olmadan yalnızca metin istatistikleriyle nedensellik eksiktir.",
             "'Peyniri buzdolabına koyarsam erir mi?' gibi basit fizik hataları"],
            ["4. Örneklem ve çıkarım maliyeti",
             "Testte few-shot olsa da eğitimde 300B token tüketir; 175B parametrede çıkarım pahalı ve yavaştır.",
             "Pratik kullanım için küçük modellere damıtma (distillation) ihtiyacı"],
        ],
        col_widths=[3.10, 5.23, 3.50],
        font_size=13.8,
    )

    add_note_strip(
        s14, 0.75, 5.55, 11.83, 1.05,
        "Açık bilimsel soru (Bölüm 5): ",
        "GPT-3 bağlamdaki örneklerden gerçekten sıfırdan yeni bir görev mi öğreniyor (de novo learning), yoksa eğitim sırasında gördüğü bir görevi mi tanıyor (task recognition)? Çeviri daha çok tanımaya, uydurma kelimeler ise anlık öğrenmeye yakındır.",
        font_size=14.2,
    )

    set_notes(
        s14,
        "Yazarların kendi modellerini bu kadar net eleştirmesi makalenin en güçlü yanlarından biri. Tablodaki 1. madde WiC ve ANLI başarısızlığının cevabıdır: GPT-3 sadece soldan sağa baktığı için iki cümleyi karşılıklı inceleyemiyor. Alttaki soru ise derin bir tartışma konusu: model çıkarım anında gerçekten yeni bir şey mi öğreniyor, yoksa eğitimde öğrendiği milyonlarca beceriden hangisini açacağını mı hatırlıyor?",
    )

    # =========================================================================
    # SLIDE 15: TOPLUMSAL ETKİLER (Sade 3 sütun, kutusuz)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_header_footer(s15, "Toplumsal Etkiler", "Önyargı, Kötüye Kullanım ve Enerji Amortismanı", 16)

    imp_cols = [
        (
            "Önyargı ve Temsil",
            [
                ("Cinsiyet: ", "Test edilen 388 mesleğin %83'ü erkek zamiriyle eşleşir. 'Yetkin (competent)' sıfatı eklendiğinde erkek lehine önyargı iki kat derinleşir (-1.11 → -2.14)."),
                ("Irk ve Din: ", "SentiWordNet analizinde 'Asian' en yüksek, 'Black' en düşük duygu skorunu alır; din terimlerinde internet kalıpları yansır."),
                ("Çözüm çağrısı: ", "Salt metrik yamaları yetmez; bütünsel müdahale ve Model Cards gerekir."),
            ],
        ),
        (
            "Kötüye Kullanım Riski",
            [
                ("Tehdit alanları: ", "Oltalama (phishing), dezenformasyon, spam ve sahte akademik metin üretimi ucuzlar."),
                ("Neden tam otonom değil? ", "Çıktılardaki ~%1'lik tutarsızlık oranı bile profesyonel kullanım için hâlâ insan denetimi gerektirir."),
                ("Tespit ihtiyacı: ", "İnsanlar %52 ile ayırt edemediği için otomatik tespit araçları (GROVER, GLTR) kritik hale gelir."),
            ],
        ),
        (
            "Enerji ve Maliyet",
            [
                ("Yüksek tek seferlik eğitim: ", "175B modelin ön-eğitimi 3,640 PF-gün ile ciddi enerji gerektirir."),
                ("Ömür boyu amortisman: ", "Model bir kez eğitildikten sonra her görev için yeniden eğitilmez; maliyet tüm kullanım ömrüne yayılır."),
                ("Düşük çıkarım enerjisi: ", "Eğitilmiş 175B modelden 100 sayfa metin üretmek yalnızca ~0.4 kWh (birkaç sent) tüketir."),
            ],
        ),
    ]

    for idx, (ctitle, citems) in enumerate(imp_cols):
        cx = col_xs[idx]
        add_bullets(s15, cx, 1.60, 3.72, 4.95, citems, font_size=14.2, space_after=14, heading=ctitle, heading_color=NAVY)
        if idx < 2:
            add_line(s15, cx + 3.88, 1.60, cx + 3.88, 6.45, RULE, 0.75)

    set_notes(
        s15,
        "Makale sadece teknik başarıları değil, toplumsal riskleri de ölçüyor. İnternet ölçekli veri, internet ölçekli önyargıları getiriyor — özellikle mesleklerin %83'ünün erkek eğilimli olması ve 'competent' sıfatıyla bu farkın ikiye katlanması çarpıcı. Enerji tarafında ise çok önemli bir denge vurgusu var: eğitim maliyeti devasa olsa da, eğitilmiş bir modelden 100 sayfa metin üretmek yalnızca 0.4 kilowatt-saat elektrik harcıyor.",
    )

    # =========================================================================
    # SLIDE 16: 2020'DEN BUGÜNE MİRASI (Temiz 4 adımlı köprü)
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    add_header_footer(s16, "Tarihsel Sentez", "2020'den Bugüne: GPT-3'ün Eksikleri Hangi Devrimleri Doğurdu?", 17)

    add_bullets(
        s16, 0.75, 1.60, 11.7, 4.10,
        [
            ("MLE hedefinin kullanıcı niyetini bilmemesi  →  InstructGPT & RLHF (2022): ",
             "İnsan tercihlerinden ödül modeli öğrenme önerisi doğrudan ChatGPT devrimini başlattı."),
            ("Çok basamaklı aritmetik ve mantık sınırı  →  Chain-of-Thought (Wei et al., 2022): ",
             "Tek bir ileri yayılıma sığmayan muhakemeyi ara adımlara (düşünce zincirine) yayarak aştı."),
            ("175B parametre / 300B token dengesizliği  →  Chinchilla Yasası (Hoffmann et al., 2022): ",
             "GPT-3'ün veri açısından az eğitildiği (~1.7 token/param) ve optimal oranın ~20 token/parametre olduğu kanıtlandı."),
            ("Fiziksel dünya (grounding) eksikliği  →  Çok Modlu Modeller (GPT-4o, Gemini): ",
             "Metnin yanına görüntü, ses ve video eklenerek sağduyu fiziği boşluğu kapatılmaya başlandı."),
        ],
        font_size=16.0, space_after=20,
    )

    add_note_strip(
        s16, 0.75, 5.78, 11.83, 0.85,
        "Özetle: ",
        "GPT-3 makalesi yalnızca ölçeklemenin gücünü göstermekle kalmamış; Bölüm 5'te bizzat teşhis ettiği 4 eksiklikle sonraki 5 yılın araştırma gündemini çizmiştir.",
        font_size=14.8,
    )

    set_notes(
        s16,
        "Yüksek lisans sunumunda makaleyi bugüne bağlamak çok değerlidir. GPT-3'ün 2020'de açıkça 'bunları henüz yapamıyoruz' dediği 4 eksik, sonraki yılların en büyük 4 buluşuna doğrudan zemin hazırladı: RLHF ile ChatGPT, Chain-of-Thought ile adım adım akıl yürütme, Chinchilla ile daha verimli eğitim oranları ve günümüzün çok modlu (multimodal) yapay zekâları.",
    )

    # =========================================================================
    # SLIDE 18 (YENİ): 2020 (GPT-3) vs. GÜNÜMÜZ MODELLERİ
    # =========================================================================
    s18_cmp = prs.slides.add_slide(blank)
    add_header_footer(s18_cmp, "Günümüzle Kıyaslama", "2020'deki GPT-3 ile Bugünün Modelleri Arasında Ne Değişti?", 18)

    add_bullets(
        s18_cmp, 0.75, 1.52, 5.50, 3.85,
        [
            ("Veri ve Verimlilik: ", "300B tokenla tek seferlik yoğun ön-eğitim (~1.7 token/param); tüm 175B parametre her tokenda aktif."),
            ("Kısa Bağlam Penceresi: ", "Yalnızca 2.048 token (~3–4 sayfa); uzun belgeler veya kod depoları sığmaz."),
            ("Tek Adımda Tahmin: ", "Ara düşünme adımı ve araç kullanımı yok; bu yüzden çok basamaklı aritmetik ve güncel bilgi zayıf."),
            ("Sadece İngilizce Ağırlıklı Metin: ", "Görsel/ses yok, yönerge hizalaması (RLHF) yok; açık ağırlıklı (open-weights) sürümü yok."),
        ],
        font_size=14.4, space_after=12,
        heading="2020: GPT-3 (175B)", heading_color=MUTED,
    )

    add_line(s18_cmp, 6.66, 1.52, 6.66, 5.35, RULE, 0.9)

    add_bullets(
        s18_cmp, 7.05, 1.52, 5.53, 3.85,
        [
            ("Ölçek ve Verimlilik: ", "15T+ tokenla eğitim; Mixture-of-Experts (MoE) sayesinde her tokenda yalnızca küçük bir alt küme çalışır."),
            ("Dev Bağlam Penceresi: ", "128K – 1M+ token; tüm kitaplar ve büyük kod tabanları tek prompt'a sığar."),
            ("Akıl Yürütme ve Araçlar: ", "Test-zamanı düşünme (o1/o3, R1), kod çalıştırma ve web/RAG aramasıyla aritmetik ve olgusal hatalar aşılır."),
            ("Çok Modlu ve Erişilebilir: ", "Metin, görüntü ve ses bir arada (GPT-4o, Gemini); Llama ve DeepSeek gibi güçlü açık modeller mevcut."),
        ],
        font_size=14.4, space_after=12,
        heading="Günümüz (GPT-4o/o3, Gemini, Claude, Llama/R1)", heading_color=NAVY,
    )

    add_note_strip(
        s18_cmp, 0.75, 5.62, 11.83, 1.00,
        "2020 makalesi neden hâlâ önemli? ",
        "Bugünün modelleri daha verimli, çok modlu ve araç kullanabiliyor olsa da hepsinin çekirdeğinde hâlâ bu makalenin kanıtladığı 'büyük ön-eğitim + bağlam içi öğrenme' paradigması yatmaktadır.",
        font_size=14.5,
    )

    set_notes(
        s18_cmp,
        "Bu makale 2020'de yazıldığı için günümüz modelleriyle kıyaslamak sunumu çok günceller. 6 yılda dört şey kökten değişti: 1) Veri 300B tokendan 15 trilyon+ tokene çıktı ve MoE ile aktif parametre azaltıldı. 2) Bağlam penceresi 2.048 tokendan 128K–1M+ seviyesine ulaştı. 3) GPT-3'ün başarısız olduğu çok basamaklı matematik ve güncel bilgi sorunları, test-zamanı akıl yürütme (reasoning) ve araç/arama kullanımıyla aşıldı. 4) Çok modlu ve açık ağırlıklı modeller standartlaştı. Ama temel paradigma hâlâ GPT-3'ün kurduğu paradigma.",
    )

    # =========================================================================
    # SLIDE 19: SONUÇ VE TARTIŞMA (Q&A)
    # =========================================================================
    s17 = prs.slides.add_slide(blank)
    add_header_footer(s17, "Sonuç ve Tartışma", "Temel Çıkarımlar ve Tartışma Soruları", 19)

    add_bullets(
        s17, 0.75, 1.60, 5.60, 4.40,
        [
            ("Gradyansız adaptasyon: ", "175B ölçeğinde tek bir modelin, ağırlık güncellemeden (Δθ = 0) birçok görevde fine-tuned modelleri yakalayabileceği veya geçebileceği kanıtlandı."),
            ("Öngörülebilir ölçekleme: ", "Kayıp güç yasasıyla düşerken model büyüdükçe bağlam içi öğrenme yeteneği hızlandı."),
            ("Bilimsel şeffaflık standardı: ", "Veri kirlenmesi analizi, tek yönlü mimari öz-eleştirisi ve etik önyargı ölçümleri alanda standart oluşturdu."),
        ],
        font_size=15.0, space_after=16,
        heading="Makalenin 3 Kalıcı Katkısı", heading_color=NAVY,
    )

    add_line(s17, 6.66, 1.60, 6.66, 5.95, RULE, 0.9)

    add_bullets(
        s17, 7.05, 1.60, 5.53, 4.40,
        [
            ("1. Mekanizma: ", "Bağlam içi öğrenme gerçekten anlık bir öğrenme midir, yoksa ön-eğitimdeki bilgiyi doğru formatla çağırma mekanizması mıdır?"),
            ("2. Benchmark güvenilirliği: ", "İnternet verisiyle eğitilen trilyon-tokenlı modellerde veri kirlenmesini (contamination) sıfırlayan değerlendirme nasıl tasarlanmalıdır?"),
        ],
        font_size=15.0, space_after=18, bullet_char="",
        heading="Sınıf Tartışma Soruları", heading_color=NAVY,
    )

    tb_th = s17.shapes.add_textbox(Inches(0.75), Inches(6.15), Inches(11.83), Inches(0.55))
    p_th = tb_th.text_frame.paragraphs[0]
    p_th.alignment = PP_ALIGN.CENTER
    r_th = p_th.add_run()
    r_th.text = "Dinlediğiniz için teşekkür ederim. Sorularınız?"
    r_th.font.name = FONT_NAME
    r_th.font.size = Pt(18.5)
    r_th.font.bold = True
    r_th.font.color.rgb = NAVY

    set_notes(
        s17,
        "Özetle GPT-3 makalesi, ağırlık güncellemeden yalnızca bağlam içi örneklerle yüksek performans alınabileceğini kanıtlayarak modern LLM dönemini başlattı; aynı zamanda veri kirlenmesi ve önyargı analizleriyle dürüst bir değerlendirme standardı koydu. Dinlediğiniz için teşekkür ederim, sorularınızı alabilirim.",
    )

    prs.save(str(OUT_PPTX))
    print(f"Generated clean presentation: {len(prs.slides)} slides -> {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_presentation()
