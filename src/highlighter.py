import fitz


def highlight_matches(doc, matches):
    for m in matches:
        page = doc[m["page"] - 1]
        rect = fitz.Rect(m["bbox"])

        annot = page.add_highlight_annot(rect)

        # 🎨 Use per-tag color
        if "color" in m:
            annot.set_colors(stroke=m["color"])

        annot.update()
