"""Reusable, crisp, child-friendly SVG analog + digital clock generator for SmartyClub booklets."""
import math


def _pt(cx: float, cy: float, r: float, deg_from_12: float) -> tuple[float, float]:
    rad = math.radians(deg_from_12 - 90.0)
    return cx + r * math.cos(rad), cy + r * math.sin(rad)


def _sector_path(cx: float, cy: float, r: float, start_deg: float, end_deg: float) -> str:
    x1, y1 = _pt(cx, cy, r, start_deg)
    x2, y2 = _pt(cx, cy, r, end_deg)
    large = 1 if (end_deg - start_deg) % 360 > 180 else 0
    return f"M {cx:.2f} {cy:.2f} L {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} 1 {x2:.2f} {y2:.2f} Z"


def clock_svg(
    hour: int,
    minute: int = 0,
    size: int = 110,
    sector: tuple[float, float, str] | None = None,
    highlight_nums: tuple[int, ...] = (),
    show_minute_marks: bool = True,
    show_5min_outer: bool = False,
    border_color: str = "#2B9FD6",
    hour_color: str = "#D94C7A",
    minute_color: str = "#2B9FD6",
) -> str:
    """
    Generate a crisp SVG clock with all 12 numbers, ticks, color-coded hands, and optional shaded sector.
    - hour_color (short hand): Raspberry (#D94C7A) by default so kids distinguish short=ORA vs long=MINUTELE.
    - minute_color (long hand): Soft Cyan (#2B9FD6).
    - sector: optional (start_deg_from_12, end_deg_from_12, fill_color) e.g. (0, 180, '#EAF7FD') for :30.
    """
    cx, cy = 60.0, 60.0
    r_outer = 54.0 if not show_5min_outer else 45.0
    r_num = 39.0 if not show_5min_outer else 32.5
    r_tick_in_h = r_outer - 5.2
    r_tick_in_m = r_outer - 2.8

    parts = [
        f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="display:block; margin:0 auto;">'
    ]
    # Base dial
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r_outer}" fill="#FFFFFF" stroke="{border_color}" stroke-width="2.6"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r_outer - 2.2}" fill="none" stroke="#EDEAF5" stroke-width="0.7"/>')

    # Optional shaded sector (half / quarter)
    if sector:
        s0, s1, fill = sector
        parts.append(f'<path d="{_sector_path(cx, cy, r_outer - 1.8, s0, s1)}" fill="{fill}"/>')

    # Ticks
    if show_minute_marks:
        for m in range(60):
            deg = m * 6.0
            is_h = (m % 5 == 0)
            r_in = r_tick_in_h if is_h else r_tick_in_m
            x1, y1 = _pt(cx, cy, r_in, deg)
            x2, y2 = _pt(cx, cy, r_outer - 1.5, deg)
            sw = "1.6" if is_h else "0.7"
            col = "#5A5475" if is_h else "#C9C3DA"
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>')

    # Numbers 1..12
    for n in range(1, 13):
        deg = n * 30.0
        nx, ny = _pt(cx, cy, r_num, deg)
        is_hl = n in highlight_nums
        is_cardinal = n in (12, 3, 6, 9)
        if is_hl:
            parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="7.2" fill="#FCEEF3" stroke="{hour_color}" stroke-width="1"/>')
        fsize = "10.5" if (is_cardinal or is_hl) else "9.2"
        fcol = hour_color if is_hl else ("#2C2847" if is_cardinal else "#4E4968")
        fw = "800" if (is_cardinal or is_hl) else "600"
        parts.append(
            f'<text x="{nx:.1f}" y="{ny:.1f}" text-anchor="middle" dominant-baseline="central" '
            f'font-family="Inter, sans-serif" font-size="{fsize}" font-weight="{fw}" fill="{fcol}">{n}</text>'
        )

    # Optional outer 5-minute labels (00, 15, 30, 45)
    if show_5min_outer:
        for m_val, lbl in [(0, ":00"), (15, ":15"), (30, ":30"), (45, ":45")]:
            deg = m_val * 6.0
            ox, oy = _pt(cx, cy, 53.5, deg)
            parts.append(
                f'<text x="{ox:.1f}" y="{oy:.1f}" text-anchor="middle" dominant-baseline="central" '
                f'font-family="Inter, sans-serif" font-size="7.5" font-weight="700" fill="{minute_color}">{lbl}</text>'
            )

    # Hands
    min_deg = minute * 6.0
    hr_deg = ((hour % 12) + minute / 60.0) * 30.0

    # Long minute hand
    mx, my = _pt(cx, cy, r_outer * 0.67, min_deg)
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{minute_color}" stroke-width="3.0" stroke-linecap="round"/>')

    # Short hour hand
    hx, hy = _pt(cx, cy, r_outer * 0.44, hr_deg)
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{hour_color}" stroke-width="4.4" stroke-linecap="round"/>')

    # Center pin
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="3.8" fill="#2C2847"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="1.5" fill="#FFFFFF"/>')

    parts.append('</svg>')
    return "".join(parts)


def digital_pill(text: str, accent: str = "#2B9FD6") -> str:
    return (
        f'<span style="display:inline-block; background:#F4F2FA; border:0.8pt solid {accent}; '
        f'border-radius:1.6mm; padding:0.5mm 2.4mm; font-family:Inter, sans-serif; font-weight:800; '
        f'font-size:8.6pt; color:#2C2847; font-variant-numeric:tabular-nums; letter-spacing:0.04em;">{text}</span>'
    )
