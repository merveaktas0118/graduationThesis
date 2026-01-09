from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def export_customer_pdf(customer_name, records, gold_price):
    file_name = f"{customer_name}_kuyumcu_kayit.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    y = height - 40
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "Kuyumcu Kayıt Dökümü")
    y -= 30

    c.setFont("Helvetica", 10)
    c.drawString(40, y, f"Müşteri: {customer_name}")
    y -= 20
    c.drawString(40, y, f"Tarih: {datetime.now().strftime('%d.%m.%Y')}")
    y -= 30

    for r in records:
        line = f"{r[0]} | {r[1]} Ayar | {r[2]} gr | Not: {r[3]}"
        c.drawString(40, y, line)
        y -= 15
        if y < 50:
            c.showPage()
            y = height - 40

    y -= 40
    c.drawString(40, y, "İmza: ______________________")

    c.save()
    return file_name
