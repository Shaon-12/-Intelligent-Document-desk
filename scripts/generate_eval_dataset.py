"""Generate a realistic invoice evaluation dataset for scripts/evaluate.py.

Creates ~26 files across PDF, PNG (scanned look), XLSX and CSV, including
edge cases: multi-page, missing field, arithmetic mismatch, duplicates and
a corrupt file. Labels go to labels.json in the output folder.

Usage: python -m scripts.generate_eval_dataset [output_dir]   (default: real/)
"""
import json, random, sys, pathlib
import fitz, pandas as pd
from PIL import Image, ImageDraw, ImageFilter, ImageFont

rng = random.Random(42)

SUPPLIERS = [
    "Acme Traders Ltd", "Nordic Supply AB", "Delta Foods and Co",
    "Sunrise Printing House", "Harbor Logistics Ltd", "Green Valley Agro",
    "Metro IT Solutions", "Blue River Textiles", "Crescent Packaging",
    "Summit Machinery Co", "Everest Paper Mills", "Urban Fresh Grocers",
]
CUSTOMERS = [
    "Beta Foods", "Care Guide", "Horizon Retail Ltd", "Maple Street Cafe",
    "Delta Distribution", "Skyline Hotels", "Riverbend Stores",
    "Northgate Pharmacy", "Prime Hardware", "City Books and Stationers",
]
ITEMS = [
    ("A4 copier paper 500 sheets", 5.20), ("Toner cartridge black", 42.00),
    ("Staple boxes 1000 pcs", 3.10), ("Office chair mesh", 89.00),
    ("LED bulb 12W", 4.75), ("USB cable 1m", 2.40),
    ("Notebook ruled A5", 1.85), ("Printer ribbon", 6.30),
    ("Desk organizer", 11.50), ("Ball pen blue box50", 7.25),
    ("File folder legal", 2.95), ("Whiteboard marker set", 5.60),
]
CURRENCIES = ["BDT", "USD", "EUR"]
DATE_FMT = ["%Y-%m-%d", "%d %b %Y", "%Y-%m-%d", "%d/%m/%Y"]


def money_pdf(v):   # PDFs render thousands separators fine
    return f"{v:,.2f}"


def money_sheet(v):  # spreadsheets: no commas (they are CSV delimiters)
    return f"{v:.2f}"


def build_invoice(n):
    lines = []
    for _ in range(rng.randint(3, 6)):
        desc, price = rng.choice(ITEMS)
        qty = rng.randint(1, 40)
        lines.append({"description": desc, "quantity": qty,
                      "unit_price": price, "amount": round(qty * price, 2)})
    subtotal = round(sum(i["amount"] for i in lines), 2)
    rate = rng.choice([0.05, 0.10, 0.15])
    tax = round(subtotal * rate, 2)
    total = round(subtotal + tax, 2)
    month, day = rng.randint(1, 12), rng.randint(1, 27)
    date = rng.choice(DATE_FMT)
    from datetime import datetime
    date = datetime(2026, month, day).strftime(date)
    return {
        "invoice_number": rng.choice([
            f"INV-2026-{n:04d}", f"CG/{n}/26", f"SH-{2026}{n:03d}",
            f"TX-{n:05d}", f"BILL-{n:04d}"]),
        "invoice_date": date,
        "supplier_name": rng.choice(SUPPLIERS),
        "customer_name": rng.choice(CUSTOMERS),
        "subtotal": subtotal, "tax": tax, "total": total,
        "currency": rng.choice(CURRENCIES),
        "tax_rate": rate, "line_items": lines,
    }


def field_rows(v, fmt):
    """(label, value) rows; labels are what the regex extractor looks for."""
    return [
        ("Supplier", v["supplier_name"]),
        ("Customer", v["customer_name"]),
        ("Invoice No", v["invoice_number"]),
        ("Invoice Date", v["invoice_date"]),
        ("Due Date", shift_month(v["invoice_date"])),
        ("Sub Total", fmt(v["subtotal"])),
        (f"Tax ({int(v['tax_rate']*100)}%)", fmt(v["tax"])),
        ("Total", fmt(v["total"])),
        ("Currency", v["currency"]),
    ]


def shift_month(d):
    """A due date one month later, kept in the same textual style."""
    from datetime import datetime, timedelta
    for f in ("%Y-%m-%d", "%d %b %Y", "%d/%m/%Y"):
        try:
            return (datetime.strptime(d, f) + timedelta(days=30)).strftime(f)
        except ValueError:
            continue
    return d


def item_rows(v, fmt):
    rows = [("Qty", "Description", "Unit Price", "Amount")]
    for i in v["line_items"]:
        rows.append((str(i["quantity"]), i["description"],
                     fmt(i["unit_price"]), fmt(i["amount"])))
    return rows


def write_pdf(path, v, pages=1, fmt=money_pdf, omit=()):
    rows = [(a, b) for a, b in field_rows(v, fmt) if a.split(" (")[0] not in omit]
    body = ["TAX INVOICE", ""] + [f"{a}: {b}" for a, b in rows]
    doc = fitz.open()
    page, y = doc.new_page(), 56
    for line in body:
        page.insert_text((50, y), line, fontsize=11, fontname="helv")
        y += 17
    items = item_rows(v, fmt)
    if pages == 1:
        y += 14
        for row in items:
            page.insert_text((50, y), "  ".join(f"{c:<24}" for c in row), fontsize=10, fontname="cour")
            y += 15
    else:  # second page holds the line items
        page = doc.new_page()
        page.insert_text((50, 56), "Line items", fontsize=12, fontname="helv")
        y = 80
        for row in items:
            page.insert_text((50, y), "  ".join(f"{c:<24}" for c in row), fontsize=10, fontname="cour")
            y += 15
    doc.save(str(path))
    doc.close()


def write_png(path, v, blur=0.4, angle=0.6, fmt=money_pdf, omit=()):
    rows = [(a, b) for a, b in field_rows(v, fmt) if a.split(" (")[0] not in omit]
    text = "\n".join(["TAX INVOICE", ""] + [f"{a}: {b}" for a, b in rows]
                     + [""] + ["  ".join(f"{c:<22}" for c in row) for row in item_rows(v, fmt)])
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 26)
    except OSError:
        font = ImageFont.load_default(size=26)
    lines = text.count("\n") + 1
    im = Image.new("RGB", (1300, 90 + lines * 36), (250, 250, 247))
    ImageDraw.Draw(im).multiline_text((45, 40), text, fill=(25, 25, 25),
                                      font=font, spacing=12)
    im = im.rotate(angle, expand=True, fillcolor=(250, 250, 247))
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    im.save(str(path))


def write_sheet(path, v, ext, fmt=money_sheet, omit=()):
    rows = [[a, b] for a, b in field_rows(v, fmt) if a.split(" (")[0] not in omit]
    rows.append([""] * 4)
    rows.extend([list(r) for r in item_rows(v, fmt)])
    width = max(len(r) for r in rows)
    df = pd.DataFrame([r + [""] * (width - len(r)) for r in rows]).fillna("")
    if ext == "xlsx":
        df.to_excel(path, index=False, header=False)
    else:
        df.to_csv(path, index=False, header=False)


def generate(out: pathlib.Path):
    out.mkdir(parents=True, exist_ok=True)
    labels = {}
    n = 0

    def add(name, writer, v=None, truth=None, **kw):
        nonlocal n
        n += 1
        vv = v or build_invoice(n)
        writer(out / name, vv, **kw)
        labels[name] = truth if truth is not None else {
            k: vv[k] for k in ("invoice_number", "invoice_date", "supplier_name",
                               "customer_name", "subtotal", "tax", "total", "currency")}

    # digital PDFs
    for i in range(6):
        add(f"invoice_{i+1:02d}.pdf", write_pdf)
    # multi-page PDF
    add("multi_page_invoice.pdf", write_pdf, pages=2)
    # scanned-style images (OCR path)
    for i in range(4):
        add(f"scan_{i+1:02d}.png", write_png)
    add("scan_blurry.png", write_png, blur=1.0, angle=1.4)
    # spreadsheets
    for i in range(4):
        add(f"sheet_{i+1:02d}.xlsx", write_sheet, ext="xlsx")
    for i in range(4):
        add(f"export_{i+1:02d}.csv", write_sheet, ext="csv")

    # edge case: invoice number missing from the document
    v = build_invoice(900)
    add("missing_invoice_number.pdf", write_pdf, v=v,
        truth={k: v[k] for k in v if k in (
            "invoice_date", "supplier_name", "customer_name",
            "subtotal", "tax", "total", "currency")},
        omit=("Invoice No",))

    # edge case: printed total does not equal subtotal + tax
    v = build_invoice(901)
    v["total"] = round(v["subtotal"] + v["tax"] + 50, 2)
    add("math_mismatch.xlsx", write_sheet, v=v, ext="xlsx")

    # edge case: the same invoice number on two different documents
    v = build_invoice(902)
    add("duplicate_a.pdf", write_pdf, v=v)
    add("duplicate_b.csv", write_sheet, v=v, ext="csv")

    # edge case: file that cannot be parsed at all
    (out / "corrupt.pdf").write_bytes(b"this is not a real pdf file")
    labels["corrupt.pdf"] = {}

    (out / "labels.json").write_text(json.dumps(labels, indent=2))
    print(f"{len(labels)} files written to {out}")
    for name in labels:
        print("  -", name)


if __name__ == "__main__":
    generate(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "real"))
