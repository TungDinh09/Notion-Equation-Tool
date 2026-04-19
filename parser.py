import re

def parse_inline(text):
    """
    $...$ → inline equation
    giữ dấu câu phía sau như . , : ;
    """

    pattern = r'\$(.+?)\$([.,:;!?]?)'
    parts = re.split(pattern, text)

    rich_text = []

    i = 0
    while i < len(parts):

        # text
        if i % 3 == 0:
            if parts[i]:
                rich_text.append({
                    "type": "text",
                    "text": {"content": parts[i]}
                })

        # equation
        elif i % 3 == 1:
            rich_text.append({
                "type": "equation",
                "equation": {"expression": parts[i]}
            })

        # dấu câu
        elif i % 3 == 2:
            if parts[i]:
                rich_text.append({
                    "type": "text",
                    "text": {"content": parts[i]}
                })

        i += 1

    return rich_text


def split_blocks(text, original_type="paragraph"):
    """
    $$...$$ → block equation
    còn lại giữ inline theo original type
    """

    parts = re.split(r'(\$\$.*?\$\$)', text)

    blocks = []

    for part in parts:
        if not part:
            continue

        # 🎯 BLOCK EQUATION
        if part.startswith("$$") and part.endswith("$$"):
            eq = part[2:-2].strip()

            blocks.append({
                "object": "block",
                "type": "equation",
                "equation": {"expression": eq}
            })

        else:
            # 🎯 INLINE TEXT
            rich_text = parse_inline(part)

            if rich_text:
                blocks.append({
                    "object": "block",
                    "type": original_type,
                    original_type: {
                        "rich_text": rich_text
                    }
                })

    return blocks