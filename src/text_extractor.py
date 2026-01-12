def extract_words(page):
    return page.get_text("words")

def extract_page_text(page):
    return page.get_text()
