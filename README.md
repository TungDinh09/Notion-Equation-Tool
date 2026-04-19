# Notion Math Converter

Convert `$inline$` and `$$block$$` math expressions into Notion equations automatically.

## ✨ Features

- Convert `$x$` → inline equation
- Convert `$$E=mc^2$$` → block equation
- Supports:
  - paragraphs
  - headings
  - bullet & numbered lists
  - nested blocks (toggle, etc.)
- Smart skip:
  - skips blocks already converted
- Multi-threaded processing (fast 🚀)

---

## 📦 Installation

```bash
git clone https://github.com/your-username/notion-math-converter.git
cd notion-math-converter
pip install -r requirements.txt
```

---

## ⚙️ Setup

### 1. Create environment file

```bash
cp env.example .env
```

### 2. Fill your `.env`

```env
# Notion API token
NOTION_TOKEN=your_notion_integration_token_here

# Notion page URL (NOT page_id)
PAGE_URL=https://www.notion.so/your-page-url

# Max worker number for multi threading (Default = 5)
MAX_WORKERS=5
```

---

## 🔑 Get Notion Token

1. Go to [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Create a new integration
3. Copy the **Internal Integration Token**
4. Share your target page with this integration

---

## ▶️ Usage

```bash
python main.py
```

---

## ⚡ Performance Tips

- Default `MAX_WORKERS=5` is safe
- You can increase to `6–8` for faster processing
- Avoid setting too high → may hit Notion rate limit (429)

---

## ⚠️ Important Notes

- Notion API does **NOT support inline + block equation in same block**
  → block equations will be split into separate blocks
- Do NOT commit your `.env` file
- Make sure the page is shared with your integration

---

## 🧠 Example

### Input

```text
Giá trị là $x=2$ và $$E=mc^2$$
```

### Output in Notion

- Inline: `x=2`
- Block: `E=mc^2`

---

## 📁 Project Structure

```
.
├── main.py
├── parser.py
├── notion_client_ext.py
├── utils.py
├── .env
├── env.example
├── requirements.txt
└── README.md
```

---

## 🚀 Future Improvements

- CLI tool support
- Batch processing optimization
- Progress bar UI
- PyPI package

---
