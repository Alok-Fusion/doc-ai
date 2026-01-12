import re
import hashlib

TAG_REGEX = re.compile(r"[A-Z]{1,5}\s*[-–—]?\s*\d+[A-Z]?")

def normalize_tag(tag: str) -> str:
    tag = tag.upper().strip()
    tag = tag.replace("–", "-").replace("—", "-")
    tag = tag.replace(" ", "")
    return tag


def tag_to_color(tag: str):
    h = hashlib.md5(tag.encode()).hexdigest()
    r = (int(h[0:2], 16) / 255 + 1) / 2
    g = (int(h[2:4], 16) / 255 + 1) / 2
    b = (int(h[4:6], 16) / 255 + 1) / 2
    return (r, g, b)


def locate_tags(page, tag_store, page_no):
    """
    VISUAL-CORRECT tag detection & highlighting
    """
    matches = []

    page_text = page.get_text().upper()
    found_tags = set(TAG_REGEX.findall(page_text))

    for raw_tag in found_tags:
        tag = normalize_tag(raw_tag)
        color = tag_to_color(tag)

        # 🔥 THIS IS THE KEY FIX
        rects = page.search_for(raw_tag)

        for rect in rects:
            match = {
                "tag": tag,
                "page": page_no,
                "bbox": [rect.x0, rect.y0, rect.x1, rect.y1],
                "color": color
            }
            matches.append(match)

            if tag in tag_store:
                tag_store[tag]["locations"].append({
                    "page": page_no,
                    "bbox": [rect.x0, rect.y0, rect.x1, rect.y1]
                })

    return matches
