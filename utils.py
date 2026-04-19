# utils.py - helper functions for Notion API interactions
import re

def extract_page_id(page_url: str) -> str:
    """
    Extract Notion page_id từ URL (mọi format phổ biến)

    Hỗ trợ:
    - https://www.notion.so/Page-<id>
    - https://www.notion.so/<id>
    - có query (?v=, ?pvs=, ?source=...)
    """

    if not page_url:
        raise ValueError("PAGE_URL is empty")

    # 🔥 bỏ query string (?...)
    clean_url = page_url.split("?")[0]

    # 🔥 tìm đoạn 32 hex cuối
    match = re.search(r'([0-9a-fA-F]{32})$', clean_url)

    if not match:
        # fallback: tìm bất kỳ 32 hex nào
        match = re.search(r'([0-9a-fA-F]{32})', clean_url)

    if not match:
        raise ValueError(f"Invalid Notion URL: {page_url}")

    raw_id = match.group(1)

    # 🔥 format UUID
    page_id = (
        f"{raw_id[0:8]}-"
        f"{raw_id[8:12]}-"
        f"{raw_id[12:16]}-"
        f"{raw_id[16:20]}-"
        f"{raw_id[20:]}"
    )

    return page_id

def should_skip_block(block):
    rich_text = block[block["type"]]["rich_text"]

    has_equation = False
    has_dollar = False

    for t in rich_text:
        if t["type"] == "equation":
            has_equation = True
        elif t["type"] == "text":
            if "$" in t["plain_text"]:
                has_dollar = True

    # 🎯 chỉ skip khi:
    # có equation và KHÔNG còn $
    return has_equation and not has_dollar