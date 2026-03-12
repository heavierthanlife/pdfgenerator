from fpdf import FPDF
import pandas as pd

pdf_file = FPDF(orientation='P', unit='mm', format='A4')

datasc = pd.read_csv('topics.csv')
for index, row in datasc.iterrows():
    pdf_file.add_page()
    pdf_file.set_font(family='Times', style='B', size=20)
    pdf_file.set_text_color(30, 30, 140)
    pdf_file.cell(w=0, h=12, txt=row['Topic'], align='L', ln=1)  ##, border=1
    pdf_file.line(10, 20, 200, 20)

pdf_file.output('test.pdf')