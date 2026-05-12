"""
Generate LinkedIn / social banner PNGs for the Penetration Testing Portfolio.

Outputs:
  docs/assets/linkedin-banner.png   (1200x630, ideal for LinkedIn link previews / posts)
  docs/assets/social-square.png     (1080x1080, ideal for LinkedIn carousels / IG)
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# ─── colours ─────────────────────────────────────────────
BG_TOP      = (10, 14, 26)       # near-black slate
BG_BOT      = (38, 7, 26)        # deep crimson-violet
RED         = (220, 38, 38)
RED_DARK    = (185, 28, 28)
GOLD        = (251, 191, 36)
CYAN        = (6, 182, 212)
SLATE_LIGHT = (241, 245, 249)
SLATE_MID   = (203, 213, 225)
SLATE_DARK  = (148, 163, 184)
GREEN       = (16, 185, 129)
ORANGE      = (249, 115, 22)
PURPLE      = (168, 85, 247)
PANEL       = (24, 28, 44)
PANEL_BORDER = (60, 65, 90)


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = []
    if bold:
        candidates += [
            "C:/Windows/Fonts/segoeuib.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    else:
        candidates += [
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


def load_mono(size: int) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/cour.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return load_font(size)


def load_serif(size: int) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/georgiab.ttf",
        "C:/Windows/Fonts/timesbd.ttf",
        "/System/Library/Fonts/Georgia.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return load_font(size, bold=True)


def vertical_gradient(w: int, h: int, top: tuple, bot: tuple) -> Image.Image:
    img = Image.new("RGB", (w, h), top)
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(top[0] * (1 - t) + bot[0] * t)
        g = int(top[1] * (1 - t) + bot[1] * t)
        b = int(top[2] * (1 - t) + bot[2] * t)
        for x in range(w):
            px[x, y] = (r, g, b)
    return img


def rounded_panel(draw, xy, fill, border, radius=14, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=border, width=width)


def text_w(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0]


# ════════════════════════════════════════════════════════════
# 1200 × 630 — LINKEDIN BANNER
# ════════════════════════════════════════════════════════════
def make_linkedin_banner(out_path: Path) -> None:
    W, H = 1200, 630
    img = vertical_gradient(W, H, BG_TOP, BG_BOT)
    draw = ImageDraw.Draw(img)

    # ─── top accent bar (red, signalling offensive security) ────
    draw.rectangle([(0, 0), (W, 6)], fill=RED)

    # ─── prompt-like header tag ─────────────────────────────────
    tag_font = load_mono(15)
    tag = "$ ./pentest-portfolio --view"
    draw.text((40, 25), tag, font=tag_font, fill=GREEN)

    # ─── TITLE ──────────────────────────────────────────────────
    serif_xl = load_serif(72)
    sans_md  = load_font(22, bold=True)
    sans_sm  = load_font(17)

    title = "PENETRATION  TESTING"
    tw = text_w(draw, title, serif_xl)
    draw.text(((W - tw) / 2, 58), title, font=serif_xl, fill=SLATE_LIGHT)

    title2 = "PORTFOLIO"
    tw2 = text_w(draw, title2, serif_xl)
    draw.text(((W - tw2) / 2, 134), title2, font=serif_xl, fill=RED)

    sub = "ETHICAL  HACKING  ·  RED  TEAM  ·  CLIENT-FACING  REPORTING"
    sw = text_w(draw, sub, sans_md)
    draw.text(((W - sw) / 2, 218), sub, font=sans_md, fill=GOLD)

    draw.line([(W / 2 - 280, 258), (W / 2 + 280, 258)], fill=PANEL_BORDER, width=2)

    one = "Two complete engagements  ·  13 documented vulnerabilities  ·  CVE-mapped findings"
    ow = text_w(draw, one, sans_sm)
    draw.text(((W - ow) / 2, 272), one, font=sans_sm, fill=SLATE_MID)

    # ─── STAT TILES ─────────────────────────────────────────────
    stats = [
        ("2",   "TARGETS",   CYAN),
        ("13",  "VULNS",     RED),
        ("6",   "CRITICAL",  ORANGE),
        ("5",   "HIGH",      GOLD),
        ("100%", "OWNED",    GREEN),
    ]
    n = len(stats)
    tile_w, tile_h = 180, 110
    gap = 24
    total = n * tile_w + (n - 1) * gap
    start_x = (W - total) // 2
    y = 320

    num_font = load_font(46, bold=True)
    lbl_font = load_font(13, bold=True)

    for i, (num, lbl, accent) in enumerate(stats):
        x = start_x + i * (tile_w + gap)
        rounded_panel(
            draw, (x, y, x + tile_w, y + tile_h),
            fill=PANEL, border=accent, radius=12, width=2,
        )
        nw = text_w(draw, num, num_font)
        draw.text((x + (tile_w - nw) / 2, y + 16), num, font=num_font, fill=accent)
        lw = text_w(draw, lbl, lbl_font)
        draw.text((x + (tile_w - lw) / 2, y + 78), lbl, font=lbl_font, fill=SLATE_MID)

    # ─── TOOL CHIPS ─────────────────────────────────────────────
    tools_font = load_font(14, bold=True)
    tools = ["Nmap", "Metasploit", "WPScan", "Netcat", "SQLi", "Burp-style"]
    bar_y = 460
    bar_h = 32
    pad_x = 12
    bws = [text_w(draw, b, tools_font) + pad_x * 2 for b in tools]
    bar_total = sum(bws) + (len(tools) - 1) * 10
    bx = (W - bar_total) // 2
    for b, bw in zip(tools, bws):
        rounded_panel(
            draw, (bx, bar_y, bx + bw, bar_y + bar_h),
            fill=PANEL, border=CYAN, radius=16, width=1,
        )
        draw.text((bx + pad_x, bar_y + 8), b, font=tools_font, fill=CYAN)
        bx += bw + 10

    # ─── FOOTER ─────────────────────────────────────────────────
    foot_font = load_font(20, bold=True)
    foot_sm   = load_font(15)

    repo = "github.com/preetideepaksoni/Penetration-Testing-Portfolio"
    rw = text_w(draw, repo, foot_font)
    draw.text(((W - rw) / 2, 522), repo, font=foot_font, fill=CYAN)

    auth = "Hacking Ético  ·  MasterD  ·  Preeti Deepak Soni  ·  Málaga, Spain"
    aw = text_w(draw, auth, foot_sm)
    draw.text(((W - aw) / 2, 558), auth, font=foot_sm, fill=SLATE_DARK)

    draw.rectangle([(0, H - 6), (W, H)], fill=RED)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)
    print(f"  wrote {out_path}  ({W}x{H})")


# ════════════════════════════════════════════════════════════
# 1080 × 1080 — SQUARE CARD
# ════════════════════════════════════════════════════════════
def make_square_card(out_path: Path) -> None:
    W, H = 1080, 1080
    img = vertical_gradient(W, H, BG_TOP, BG_BOT)
    draw = ImageDraw.Draw(img)

    draw.rectangle([(0, 0), (W, 8)], fill=RED)

    tag_font  = load_mono(18)
    serif_xl  = load_serif(94)
    sans_lg   = load_font(26, bold=True)
    sans_md   = load_font(20)
    num_font  = load_font(52, bold=True)
    lbl_font  = load_font(15, bold=True)
    tools_font = load_font(18, bold=True)
    foot_font = load_font(22, bold=True)
    foot_sm   = load_font(17)

    # prompt header
    draw.text((50, 35), "$ ./pentest-portfolio --view", font=tag_font, fill=GREEN)

    # title
    title = "PENETRATION"
    tw = text_w(draw, title, serif_xl)
    draw.text(((W - tw) / 2, 100), title, font=serif_xl, fill=SLATE_LIGHT)
    title2 = "TESTING"
    tw2 = text_w(draw, title2, serif_xl)
    draw.text(((W - tw2) / 2, 200), title2, font=serif_xl, fill=SLATE_LIGHT)
    title3 = "PORTFOLIO"
    tw3 = text_w(draw, title3, serif_xl)
    draw.text(((W - tw3) / 2, 300), title3, font=serif_xl, fill=RED)

    sub = "ETHICAL HACKING  ·  RED TEAM"
    sw = text_w(draw, sub, sans_lg)
    draw.text(((W - sw) / 2, 408), sub, font=sans_lg, fill=GOLD)

    one = "Two complete engagements · 13 vulnerabilities documented"
    ow = text_w(draw, one, sans_md)
    draw.text(((W - ow) / 2, 450), one, font=sans_md, fill=SLATE_MID)

    # stat tiles 2x3
    stats = [
        ("2",   "TARGETS",        CYAN),
        ("13",  "VULNS",          RED),
        ("6",   "CRITICAL",       ORANGE),
        ("5",   "HIGH",           GOLD),
        ("100%", "ROOT ACCESS",   GREEN),
        ("2",   "REPORTS\nEACH",  PURPLE),
    ]
    cols = 3
    tile_w, tile_h = 280, 160
    gap = 30
    total_w = cols * tile_w + (cols - 1) * gap
    start_x = (W - total_w) // 2
    start_y = 510

    for i, (num, lbl, accent) in enumerate(stats):
        col = i % cols
        row = i // cols
        x = start_x + col * (tile_w + gap)
        y = start_y + row * (tile_h + gap)
        rounded_panel(
            draw, (x, y, x + tile_w, y + tile_h),
            fill=PANEL, border=accent, radius=14, width=2,
        )
        nw = text_w(draw, num, num_font)
        draw.text((x + (tile_w - nw) / 2, y + 20), num, font=num_font, fill=accent)
        for j, line in enumerate(lbl.split("\n")):
            lw = text_w(draw, line, lbl_font)
            draw.text(
                (x + (tile_w - lw) / 2, y + 92 + j * 20), line,
                font=lbl_font, fill=SLATE_MID,
            )

    # tools strip
    tools = ["Nmap", "Metasploit", "WPScan", "Netcat", "SQLi"]
    bar_y = 870
    bar_h = 42
    pad_x = 16
    bws = [text_w(draw, b, tools_font) + pad_x * 2 for b in tools]
    bar_total = sum(bws) + (len(tools) - 1) * 12
    bx = (W - bar_total) // 2
    for b, bw in zip(tools, bws):
        rounded_panel(
            draw, (bx, bar_y, bx + bw, bar_y + bar_h),
            fill=PANEL, border=CYAN, radius=21, width=1,
        )
        draw.text((bx + pad_x, bar_y + 11), b, font=tools_font, fill=CYAN)
        bx += bw + 12

    # footer
    repo = "github.com/preetideepaksoni/Penetration-Testing-Portfolio"
    rw = text_w(draw, repo, foot_font)
    draw.text(((W - rw) / 2, 950), repo, font=foot_font, fill=CYAN)
    auth = "Hacking Ético  ·  MasterD  ·  by Preeti Deepak Soni"
    aw = text_w(draw, auth, foot_sm)
    draw.text(((W - aw) / 2, 992), auth, font=foot_sm, fill=SLATE_DARK)

    draw.rectangle([(0, H - 8), (W, H)], fill=RED)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)
    print(f"  wrote {out_path}  ({W}x{H})")


def main() -> None:
    root = Path(__file__).parent.parent
    assets = root / "docs" / "assets"
    print("Generating banners …")
    make_linkedin_banner(assets / "linkedin-banner.png")
    make_square_card(assets / "social-square.png")
    print("Done.")


if __name__ == "__main__":
    main()
