from notion_client_ext import notion, get_all_blocks, append_after
from parser import split_blocks
from utils import should_skip_block

from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import os
from dotenv import load_dotenv

load_dotenv()

print("🚀 Fetching blocks...")
blocks = get_all_blocks()

SUPPORTED_TYPES = [
    "paragraph",
    "heading_1",
    "heading_2",
    "heading_3",
    "bulleted_list_item",
    "numbered_list_item"
]

MAX_WORKERS = int(os.getenv("MAX_WORKERS"))

processed = 0


def process_block(block):
    try:
        if block["type"] not in SUPPORTED_TYPES:
            return 0

        if should_skip_block(block):
            return 0

        rich_text = block[block["type"]]["rich_text"]

        text_parts = []
        has_math = False

        for t in rich_text:
            if t["type"] == "equation":
                has_math = True
                eq = t["equation"]["expression"]
                text_parts.append(f"${eq}$")
            else:
                content = t["plain_text"]
                if "$" in content:
                    has_math = True
                text_parts.append(content)

        if not has_math:
            return 0

        text = "".join(text_parts)

        new_blocks = split_blocks(text, block["type"])
        if not new_blocks:
            return 0

        first = new_blocks[0]

        # ✅ update block
        if first["type"] != "equation":
            notion.blocks.update(
                block_id=block["id"],
                **{
                    block["type"]: {
                        "rich_text": first[block["type"]]["rich_text"]
                    }
                }
            )
            rest = new_blocks[1:]
        else:
            notion.blocks.update(
                block_id=block["id"],
                **{
                    block["type"]: {
                        "rich_text": []
                    }
                }
            )
            rest = new_blocks

        # ✅ append phần còn lại
        if rest:
            append_after(block, rest)

        return 1

    except Exception as e:
        # ⚠️ retry nhẹ nếu bị rate limit
        if "429" in str(e):
            time.sleep(0.5)
            return process_block(block)
        else:
            print("❌ Error:", e)
            return 0


# 🚀 MULTI THREAD EXECUTION
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    futures = [executor.submit(process_block, b) for b in blocks]

    for future in as_completed(futures):
        processed += future.result()

print(f"✅ DONE — processed {processed} blocks")