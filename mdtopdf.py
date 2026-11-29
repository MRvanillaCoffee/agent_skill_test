from fpdf import FPDF

with open("thesis.md", "r", encoding="utf-8") as f:
    text = f.read()

pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_font("Helvetica", size=11)
pdf.multi_cell(0, 6, text.encode("latin-1", "replace").decode("latin-1"))
pdf.output("sample_undergrad_thesis.pdf")