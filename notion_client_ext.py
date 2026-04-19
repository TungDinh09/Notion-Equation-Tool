# notion_client_ext.py
from notion_client import Client
import os
from dotenv import load_dotenv
from utils import extract_page_id

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
PAGE_URL = os.getenv("PAGE_URL")

if not PAGE_URL:
    raise ValueError("Missing PAGE_URL in .env")

PAGE_ID = extract_page_id(PAGE_URL)

notion = Client(auth=NOTION_TOKEN)


def get_all_blocks(block_id=None):
    """
    Recursive lấy ALL blocks (kể cả trong toggle, list, v.v.)
    """
    if block_id is None:
        block_id = PAGE_ID

    results = []

    response = notion.blocks.children.list(block_id=block_id)
    results.extend(response["results"])

    while response.get("has_more"):
        response = notion.blocks.children.list(
            block_id=block_id,
            start_cursor=response["next_cursor"]
        )
        results.extend(response["results"])

    # 🔥 RECURSIVE
    all_blocks = []

    for block in results:
        all_blocks.append(block)

        if block.get("has_children"):
            children = get_all_blocks(block["id"])
            all_blocks.extend(children)

    return all_blocks

    
def append_after(block, new_blocks):
    """
    Append block NGANG HÀNG đúng parent
    """

    parent = block["parent"]

    if parent["type"] == "page_id":
        parent_id = parent["page_id"]

    elif parent["type"] == "block_id":
        parent_id = parent["block_id"]

    else:
        raise Exception("Unsupported parent type")

    notion.blocks.children.append(
        block_id=parent_id,
        children=new_blocks,
        after=block["id"]
    )