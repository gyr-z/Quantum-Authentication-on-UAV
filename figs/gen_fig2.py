import pathlib

# Exact V2 Page 6 Fig. 2 matrix: rows = p (%), cols = Delta_c (s)
ROWS = ["0", "5", "10", "25", "50"]
COLS = ["0", "1", "2", "3", "3.2", "3.5", "5", r"\infty"]
DATA = [
    [-0.61, -0.61, -0.61, -0.61, -0.43,  1.18,  3.15, 42.33],
    [-0.61, -0.52, -0.42, -0.31, -0.07,  1.63,  3.80, 42.33],
    [-0.61, -0.43, -0.23, -0.01,  0.28,  2.07,  4.45, 42.33],
    [-0.61, -0.16,  0.33,  0.90,  1.33,  3.41,  6.41, 42.32],
    [-0.61,  0.28,  1.27,  2.41,  3.09,  5.65,  9.66, 42.32],
]

WHITE = (255, 255, 255)
NEG_END = (196, 82, 54)   # warm terracotta (colorblind-safe, harmonized with V2 Fig. 5)
POS_MID = (0, 124, 106)   # V2 teal
POS_DEEP = (0, 82, 74)    # deep teal for high gain / isolation


def lerp_rgb(c0, c1, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c0, c1))


def luminance(rgb):
    r, g, b = [v / 255.0 for v in rgb]
    return 0.299 * r + 0.587 * g + 0.114 * b


def color_opt1(val):
    """V2 Fig. 5 power-law family: min(1, |g|/s)^0.6, s_neg=0.62, s_pos=22.
    Negative side uses restrained 0.56 max saturation so -0.61 never visually overpowers +3..+9."""
    if val < 0:
        t = min(1.0, abs(val) / 0.62) ** 0.6
        return lerp_rgb(WHITE, NEG_END, 0.56 * t)
    else:
        t = min(1.0, val / 22.0) ** 0.6
        if t <= 0.75:
            return lerp_rgb(WHITE, POS_MID, t / 0.75 * 0.82)
        else:
            return lerp_rgb(lerp_rgb(WHITE, POS_MID, 0.82), POS_DEEP, (t - 0.75) / 0.25)


def color_opt2(val):
    """Dedicated finite-range diverging norm for Delta_c in [0, 5] s: s_neg=0.62, s_pos=10.0."""
    if val < 0:
        t = min(1.0, abs(val) / 0.62) ** 0.65
        return lerp_rgb(WHITE, NEG_END, 0.58 * t)
    else:
        t = min(1.0, val / 10.0) ** 0.65
        if t <= 0.75:
            return lerp_rgb(WHITE, POS_MID, t / 0.75 * 0.80)
        else:
            return lerp_rgb(lerp_rgb(WHITE, POS_MID, 0.80), POS_DEEP, (t - 0.75) / 0.25)


def fmt_val(v):
    if v < 0:
        return f"$-${abs(v):.2f}"
    return f"$+${v:.2f}"


def build_option1():
    cw = 1.62
    ch = 0.62
    gap = 0.38
    x0 = 1.28
    y_top = 4.30

    def col_x(j):
        return x0 + j * cw + (gap if j == 7 else 0.0)

    def row_y(i):
        return y_top - (i + 1) * ch

    y_bot = y_top - 5 * ch
    x_right = col_x(7) + cw

    lines = [
        r"\RequirePackage{fix-cm}",
        r"\documentclass[border=6pt]{standalone}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage{amsmath,amssymb}",
        r"\usepackage{helvet}",
        r"\usepackage{xcolor}",
        r"\usepackage{tikz}",
        r"\usetikzlibrary{arrows.meta,shadings}",
        r"\begin{document}",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, >=Stealth, every node/.style={inner sep=0pt, outer sep=0pt}]",
        "",
        r"\definecolor{ink}{RGB}{24,24,24}",
        r"\definecolor{sub}{RGB}{74,80,88}",
        r"\definecolor{mute}{RGB}{138,146,156}",
        r"\definecolor{rulecol}{RGB}{192,198,206}",
        r"\definecolor{negCol}{RGB}{196,82,54}",
        r"\definecolor{posCol}{RGB}{0,124,106}",
        r"\definecolor{posDeep}{RGB}{0,82,74}",
        "",
        r"\useasboundingbox (-0.05,-0.04) rectangle (14.95,5.58);",
        "",
        "% Top spanning headers separating finite signed release vs isolation limit",
        f"\\draw[ink!75, line width=0.65pt] ({x0:.2f},{y_top+0.52:.2f}) -- ({x0+7*cw:.2f},{y_top+0.52:.2f});",
        f"\\node[anchor=south, font=\\sffamily\\fontsize{{7.8}}{{9.0}}\\bfseries\\selectfont, text=ink] at ({x0+3.5*cw:.2f},{y_top+0.60:.2f}) {{Finite signed release delay $\\Delta_c$ (s)}};",
        f"\\draw[posCol!85, line width=0.65pt] ({col_x(7):.2f},{y_top+0.52:.2f}) -- ({x_right:.2f},{y_top+0.52:.2f});",
        f"\\node[anchor=south, font=\\sffamily\\fontsize{{7.8}}{{9.0}}\\bfseries\\selectfont, text=posCol] at ({col_x(7)+0.5*cw:.2f},{y_top+0.60:.2f}) {{No release}};",
        "",
        "% Directional advantage subtitle",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{7.2}}{{8.2}}\\selectfont, text=negCol] at ({x0:.2f},{y_top+1.04:.2f}) {{$\\leftarrow$ Negative (pp): classical priority higher}};",
        f"\\node[anchor=east, font=\\sffamily\\fontsize{{7.2}}{{8.2}}\\selectfont, text=posCol] at ({x_right:.2f},{y_top+1.04:.2f}) {{Positive (pp): quantum token higher $\\rightarrow$}};",
        "",
        "% Column headers",
    ]
    for j, c in enumerate(COLS):
        cx = col_x(j) + 0.5 * cw
        label = f"${c}$" if c == r"\infty" else c
        col_txt = "posCol" if j == 7 else "ink"
        lines.append(
            f"\\node[anchor=center, font=\\sffamily\\fontsize{{7.8}}{{8.8}}\\bfseries\\selectfont, text={col_txt}] at ({cx:.2f},{y_top+0.26:.2f}) {{{label}}};"
        )

    lines.append("")
    lines.append("% Y-axis label and row headers")
    lines.append(
        f"\\node[anchor=center, rotate=90, font=\\sffamily\\fontsize{{7.8}}{{8.8}}\\bfseries\\selectfont, text=ink] at (0.28,{y_top-2.5*ch:.2f}) {{Delayed proofs $p$ (\\%)}};"
    )
    for i, r in enumerate(ROWS):
        ry = row_y(i) + 0.5 * ch
        lines.append(
            f"\\node[anchor=east, font=\\sffamily\\fontsize{{7.6}}{{8.6}}\\selectfont, text=ink] at ({x0-0.18:.2f},{ry:.2f}) {{{r}}};"
        )

    lines.append("")
    lines.append("% Heatmap cells with WCAG luminance-adaptive text color (uniform font weight across finite grid)")
    for i in range(5):
        for j in range(8):
            val = DATA[i][j]
            rgb = color_opt1(val)
            lum = luminance(rgb)
            txt_col = "white" if lum < 0.52 else "ink"
            weight = r"\bfseries" if j == 7 else ""
            x = col_x(j)
            y = row_y(i)
            cname = f"c{i}{j}"
            lines.append(f"\\definecolor{{{cname}}}{{RGB}}{{{rgb[0]},{rgb[1]},{rgb[2]}}}")
            lines.append(f"\\fill[{cname}] ({x:.2f},{y:.2f}) rectangle ({x+cw:.2f},{y+ch:.2f});")
            lines.append(f"\\draw[white, line width=0.95pt] ({x:.2f},{y:.2f}) rectangle ({x+cw:.2f},{y+ch:.2f});")
            lines.append(
                f"\\node[anchor=center, font=\\sffamily\\fontsize{{7.5}}{{8.5}}{weight}\\selectfont, text={txt_col}] at ({x+0.5*cw:.2f},{y+0.5*ch:.2f}) {{{fmt_val(val)}}};"
            )

    lines.extend([
        "",
        "% Crisp framing around finite block and separated isolation column",
        f"\\draw[rulecol, line width=0.55pt] ({x0:.2f},{y_bot:.2f}) rectangle ({x0+7*cw:.2f},{y_top:.2f});",
        f"\\draw[posCol!65, line width=0.60pt] ({col_x(7):.2f},{y_bot:.2f}) rectangle ({x_right:.2f},{y_top:.2f});",
        f"\\draw[mute, line width=0.65pt, dash pattern=on 2.6pt off 2.0pt] ({x0+7*cw+0.5*gap:.2f},{y_bot-0.08:.2f}) -- ({x0+7*cw+0.5*gap:.2f},{y_top+0.42:.2f});",
        "",
        "% Zero-crossing sign boundary staircase",
        f"\\draw[ink, line width=1.45pt, line join=miter] "
        f"({col_x(5):.2f},{y_top:.2f}) -- "
        f"({col_x(5):.2f},{row_y(1):.2f}) -- "
        f"({col_x(4):.2f},{row_y(1):.2f}) -- "
        f"({col_x(4):.2f},{row_y(2):.2f}) -- "
        f"({col_x(2):.2f},{row_y(2):.2f}) -- "
        f"({col_x(2):.2f},{row_y(3):.2f}) -- "
        f"({col_x(1):.2f},{row_y(3):.2f}) -- "
        f"({col_x(1):.2f},{y_bot:.2f});",
        "",
        "% Bottom continuous diverging colorbar with extend='max' saturation cap (matching V2 Fig. 5 scaling)",
    ])

    cb_y = 0.36
    cb_h = 0.22
    cb_x0 = 4.55
    neg_w = 2.20
    cb_zero = cb_x0 + neg_w
    cb_x1 = x_right - 0.28   # leave 0.28 cm for pointed saturation cap (>= +22 pp)
    pos_w = cb_x1 - cb_zero

    lines.extend([
        f"\\draw[ink, line width=1.40pt] ({x0:.2f},{cb_y+0.48:.2f}) -- ({x0+0.44:.2f},{cb_y+0.48:.2f});",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{6.7}}{{7.7}}\\selectfont, text=sub] at ({x0+0.54:.2f},{cb_y+0.48:.2f}) {{Sign-change boundary (0 pp)}};",
        f"\\node[anchor=east, font=\\sffamily\\fontsize{{6.6}}{{7.6}}\\itshape\\selectfont, text=sub] at ({x_right:.2f},{cb_y+0.48:.2f}) {{Color intensity: $\\min(1, |g|/s)^{{0.6}}$ ($s=0.62$ neg., $22$ pos., matching Fig.~5)}};",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{7.1}}{{8.1}}\\bfseries\\selectfont, text=ink] at ({x0:.2f},{cb_y+0.11:.2f}) {{Entry difference (pp)}};",
        f"\\shade[left color=negCol!56!white, right color=white] ({cb_x0:.2f},{cb_y:.2f}) rectangle ({cb_zero:.2f},{cb_y+cb_h:.2f});",
        f"\\shade[left color=white, right color=posCol!82!white] ({cb_zero:.2f},{cb_y:.2f}) rectangle ({cb_zero+0.75*pos_w:.2f},{cb_y+cb_h:.2f});",
        f"\\shade[left color=posCol!82!white, right color=posDeep] ({cb_zero+0.75*pos_w:.2f},{cb_y:.2f}) rectangle ({cb_x1:.2f},{cb_y+cb_h:.2f});",
        f"\\fill[posDeep] ({cb_x1:.2f},{cb_y:.2f}) -- ({x_right:.2f},{cb_y+0.5*cb_h:.2f}) -- ({cb_x1:.2f},{cb_y+cb_h:.2f}) -- cycle;",
        f"\\draw[ink!65, line width=0.50pt] ({cb_x0:.2f},{cb_y:.2f}) -- ({cb_x1:.2f},{cb_y:.2f}) -- ({x_right:.2f},{cb_y+0.5*cb_h:.2f}) -- ({cb_x1:.2f},{cb_y+cb_h:.2f}) -- ({cb_x0:.2f},{cb_y+cb_h:.2f}) -- cycle;",
        f"\\draw[ink, line width=0.75pt] ({cb_zero:.2f},{cb_y-0.04:.2f}) -- ({cb_zero:.2f},{cb_y+cb_h+0.04:.2f});",
    ])

    cb_ticks = [
        (cb_x0, r"$-$0.62"),
        (cb_zero - neg_w * ((0.30 / 0.62) ** 0.6), r"$-$0.3"),
        (cb_zero, "0"),
        (cb_zero + pos_w * ((1.0 / 22.0) ** 0.6), r"$+$1"),
        (cb_zero + pos_w * ((3.0 / 22.0) ** 0.6), r"$+$3"),
        (cb_zero + pos_w * ((6.0 / 22.0) ** 0.6), r"$+$6"),
        (cb_zero + pos_w * ((10.0 / 22.0) ** 0.6), r"$+$10"),
        (cb_zero + pos_w * ((15.0 / 22.0) ** 0.6), r"$+$15"),
        (cb_x1, r"$\ge\!+$22"),
    ]
    for tx, tlbl in cb_ticks:
        lines.append(f"\\draw[ink!70, line width=0.45pt] ({tx:.2f},{cb_y:.2f}) -- ({tx:.2f},{cb_y-0.06:.2f});")
        lines.append(f"\\node[anchor=north, font=\\sffamily\\fontsize{{6.6}}{{7.6}}\\selectfont, text=sub] at ({tx:.2f},{cb_y-0.10:.2f}) {{{tlbl}}};")

    lines.extend([
        "",
        r"\end{tikzpicture}",
        r"\end{document}",
    ])
    return "\n".join(lines)


def build_option2():
    cw = 1.48
    ch = 0.64
    x0 = 1.24
    y_top = 4.42
    y_bot = y_top - 5 * ch

    bx0 = x0 + 7 * cw + 0.72
    bw = 3.25  # 0 to 50 pp

    lines = [
        r"\RequirePackage{fix-cm}",
        r"\documentclass[border=6pt]{standalone}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage{amsmath,amssymb}",
        r"\usepackage{helvet}",
        r"\usepackage{xcolor}",
        r"\usepackage{tikz}",
        r"\usetikzlibrary{arrows.meta,shadings}",
        r"\begin{document}",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, >=Stealth, every node/.style={inner sep=0pt, outer sep=0pt}]",
        "",
        r"\definecolor{ink}{RGB}{24,24,24}",
        r"\definecolor{sub}{RGB}{74,80,88}",
        r"\definecolor{mute}{RGB}{142,150,160}",
        r"\definecolor{rulecol}{RGB}{196,202,210}",
        r"\definecolor{negCol}{RGB}{196,82,54}",
        r"\definecolor{posCol}{RGB}{0,124,106}",
        r"\definecolor{posDeep}{RGB}{0,82,74}",
        "",
        r"\useasboundingbox (-0.05,-0.02) rectangle (15.90,5.48);",
        "",
        "% Panel titles",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{8.0}}{{9.2}}\\bfseries\\selectfont, text=ink] at ({x0:.2f},{y_top+0.82:.2f}) {{(a) Finite signed release delay $\\Delta_c$ (s)}};",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{8.0}}{{9.2}}\\bfseries\\selectfont, text=posCol] at ({bx0:.2f},{y_top+0.82:.2f}) {{(b) No release ($\\Delta_c = \\infty$)}};",
        "",
        "% Subtle regime subtitles",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{6.8}}{{7.8}}\\selectfont, text=negCol] at ({x0:.2f},{y_top+0.50:.2f}) {{$\\leftarrow$ Classical priority higher}};",
        f"\\node[anchor=east, font=\\sffamily\\fontsize{{6.8}}{{7.8}}\\selectfont, text=posCol] at ({x0+7*cw:.2f},{y_top+0.50:.2f}) {{Quantum token higher $\\rightarrow$}};",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{6.8}}{{7.8}}\\selectfont, text=sub] at ({bx0:.2f},{y_top+0.50:.2f}) {{Isolation gain (pp)}};",
        "",
        "% Column headers",
    ]
    for j in range(7):
        cx = x0 + (j + 0.5) * cw
        lines.append(
            f"\\node[anchor=center, font=\\sffamily\\fontsize{{7.6}}{{8.6}}\\bfseries\\selectfont, text=ink] at ({cx:.2f},{y_top+0.20:.2f}) {{{COLS[j]}}};"
        )

    lines.append("")
    lines.append("% Shared Y-axis label and row headers")
    lines.append(
        f"\\node[anchor=center, rotate=90, font=\\sffamily\\fontsize{{7.8}}{{8.8}}\\bfseries\\selectfont, text=ink] at (0.28,{y_top-2.5*ch:.2f}) {{Delayed proofs $p$ (\\%)}};"
    )
    for i, r in enumerate(ROWS):
        ry = y_top - (i + 0.5) * ch
        lines.append(
            f"\\node[anchor=east, font=\\sffamily\\fontsize{{7.6}}{{8.6}}\\selectfont, text=ink] at ({x0-0.18:.2f},{ry:.2f}) {{{r}}};"
        )

    lines.append("")
    lines.append("% Panel (a): 5x7 finite-delay diverging heatmap (uniform weight, WCAG luminance text switch)")
    for i in range(5):
        for j in range(7):
            val = DATA[i][j]
            rgb = color_opt2(val)
            lum = luminance(rgb)
            txt_col = "white" if lum < 0.52 else "ink"
            x = x0 + j * cw
            y = y_top - (i + 1) * ch
            cname = f"f{i}{j}"
            lines.append(f"\\definecolor{{{cname}}}{{RGB}}{{{rgb[0]},{rgb[1]},{rgb[2]}}}")
            lines.append(f"\\fill[{cname}] ({x:.2f},{y:.2f}) rectangle ({x+cw:.2f},{y+ch:.2f});")
            lines.append(f"\\draw[white, line width=0.90pt] ({x:.2f},{y:.2f}) rectangle ({x+cw:.2f},{y+ch:.2f});")
            lines.append(
                f"\\node[anchor=center, font=\\sffamily\\fontsize{{7.4}}{{8.4}}\\selectfont, text={txt_col}] at ({x+0.5*cw:.2f},{y+0.5*ch:.2f}) {{{fmt_val(val)}}};"
            )

    lines.extend([
        f"\\draw[ink!70, line width=0.60pt] ({x0:.2f},{y_bot:.2f}) rectangle ({x0+7*cw:.2f},{y_top:.2f});",
        f"\\draw[ink, line width=1.45pt, line join=miter] "
        f"({x0+5*cw:.2f},{y_top:.2f}) -- "
        f"({x0+5*cw:.2f},{y_top-2*ch:.2f}) -- "
        f"({x0+4*cw:.2f},{y_top-2*ch:.2f}) -- "
        f"({x0+4*cw:.2f},{y_top-3*ch:.2f}) -- "
        f"({x0+2*cw:.2f},{y_top-3*ch:.2f}) -- "
        f"({x0+2*cw:.2f},{y_top-4*ch:.2f}) -- "
        f"({x0+1*cw:.2f},{y_top-4*ch:.2f}) -- "
        f"({x0+1*cw:.2f},{y_bot:.2f});",
        "",
        "% Vertical dashed divider",
        f"\\draw[mute, line width=0.60pt, dash pattern=on 2.6pt off 2.0pt] ({x0+7*cw+0.36:.2f},{y_bot-0.06:.2f}) -- ({x0+7*cw+0.36:.2f},{y_top+0.68:.2f});",
        "",
        "% Panel (b): Row-aligned horizontal bar plot for Delta_c = infinity",
    ])

    for tick in [0, 20, 40, 50]:
        tx = bx0 + (tick / 50.0) * bw
        if tick in (20, 40):
            lines.append(f"\\draw[rulecol!75, line width=0.40pt] ({tx:.2f},{y_bot:.2f}) -- ({tx:.2f},{y_top:.2f});")
        lines.append(f"\\draw[ink!70, line width=0.55pt] ({tx:.2f},{y_bot:.2f}) -- ({tx:.2f},{y_bot-0.08:.2f});")
        lbl = f"$+${tick}" if tick > 0 else "0"
        lines.append(f"\\node[anchor=north, font=\\sffamily\\fontsize{{6.7}}{{7.7}}\\selectfont, text=sub] at ({tx:.2f},{y_bot-0.12:.2f}) {{{lbl}}};")

    lines.append(f"\\draw[ink!75, line width=0.65pt] ({bx0:.2f},{y_bot:.2f}) -- ({bx0:.2f},{y_top:.2f});")
    lines.append(f"\\draw[ink!75, line width=0.65pt] ({bx0:.2f},{y_bot:.2f}) -- ({bx0+bw:.2f},{y_bot:.2f});")
    lines.append(f"\\node[anchor=north, font=\\sffamily\\fontsize{{6.8}}{{7.8}}\\selectfont, text=sub] at ({bx0+0.5*bw:.2f},{y_bot-0.46:.2f}) {{Difference (pp)}};")

    for i in range(5):
        v = DATA[i][7]
        ry = y_top - (i + 0.5) * ch
        bh = 0.36
        bar_len = (v / 50.0) * bw
        lines.append(f"\\fill[posCol] ({bx0:.2f},{ry-0.5*bh:.2f}) rectangle ({bx0+bar_len:.2f},{ry+0.5*bh:.2f});")
        lines.append(
            f"\\node[anchor=east, font=\\sffamily\\fontsize{{7.2}}{{8.2}}\\bfseries\\selectfont, text=white] at ({bx0+bar_len-0.12:.2f},{ry:.2f}) {{{fmt_val(v)}}};"
        )

    # Bottom continuous colorbar under Panel (a) with exact restrained negative saturation (58%)
    cb_x0 = x0 + 2.65
    cb_w = 7.71
    cb_y = 0.46
    cb_h = 0.22
    neg_w = 2.25
    cb_zero = cb_x0 + neg_w
    pos_w = cb_w - neg_w

    lines.extend([
        "",
        "% Bottom continuous diverging colorbar for Panel (a)",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{7.0}}{{8.0}}\\bfseries\\selectfont, text=ink] at ({x0:.2f},{cb_y+0.11:.2f}) {{Panel (a) scale (pp)}};",
        f"\\draw[ink, line width=1.40pt] ({x0:.2f},{cb_y+0.46:.2f}) -- ({x0+0.42:.2f},{cb_y+0.46:.2f});",
        f"\\node[anchor=west, font=\\sffamily\\fontsize{{6.6}}{{7.6}}\\selectfont, text=sub] at ({x0+0.52:.2f},{cb_y+0.46:.2f}) {{Sign-change boundary (0 pp)}};",
        f"\\shade[left color=negCol!58!white, right color=white] ({cb_x0:.2f},{cb_y:.2f}) rectangle ({cb_zero:.2f},{cb_y+cb_h:.2f});",
        f"\\shade[left color=white, right color=posCol!80!white] ({cb_zero:.2f},{cb_y:.2f}) rectangle ({cb_zero+0.75*pos_w:.2f},{cb_y+cb_h:.2f});",
        f"\\shade[left color=posCol!80!white, right color=posDeep] ({cb_zero+0.75*pos_w:.2f},{cb_y:.2f}) rectangle ({cb_x0+cb_w:.2f},{cb_y+cb_h:.2f});",
        f"\\draw[ink!65, line width=0.50pt] ({cb_x0:.2f},{cb_y:.2f}) rectangle ({cb_x0+cb_w:.2f},{cb_y+cb_h:.2f});",
        f"\\draw[ink, line width=0.75pt] ({cb_zero:.2f},{cb_y-0.04:.2f}) -- ({cb_zero:.2f},{cb_y+cb_h+0.04:.2f});",
    ])

    cb_ticks = [
        (cb_x0, r"$-$0.62"),
        (cb_zero - neg_w * ((0.30 / 0.62) ** 0.65), r"$-$0.3"),
        (cb_zero, "0"),
        (cb_zero + pos_w * ((1.0 / 10.0) ** 0.65), r"$+$1"),
        (cb_zero + pos_w * ((3.0 / 10.0) ** 0.65), r"$+$3"),
        (cb_zero + pos_w * ((6.0 / 10.0) ** 0.65), r"$+$6"),
        (cb_x0 + cb_w, r"$+$10"),
    ]
    for tx, tlbl in cb_ticks:
        lines.append(f"\\draw[ink!70, line width=0.45pt] ({tx:.2f},{cb_y:.2f}) -- ({tx:.2f},{cb_y-0.06:.2f});")
        lines.append(f"\\node[anchor=north, font=\\sffamily\\fontsize{{6.6}}{{7.6}}\\selectfont, text=sub] at ({tx:.2f},{cb_y-0.10:.2f}) {{{tlbl}}};")

    lines.extend([
        "",
        r"\end{tikzpicture}",
        r"\end{document}",
    ])
    return "\n".join(lines)


out_dir = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\a89be3d3-8af8-4fc7-b8ea-b4417b033849\scratch\candidates")
(out_dir / "fig2_option1_v2.tex").write_text(build_option1(), encoding="utf-8")
(out_dir / "fig2_option2_v2.tex").write_text(build_option2(), encoding="utf-8")
print("POLISHED_TEX_OK")
