"""Convert a normalized seven-column CSV to a technician-facing XLSX."""
import csv, sys
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
HEADERS = ['Hostname','First Seen','Last Seen','CVSS Score','Detected Version','Expected/Fixed Version','File Path']
def convert(src, dst):
    wb=Workbook(); ws=wb.active; ws.title='Affected Assets'; ws.append(HEADERS)
    with open(src, encoding='utf-8-sig', newline='') as f:
        reader=csv.DictReader(f)
        if reader.fieldnames != HEADERS: raise ValueError('Expected exact seven-column schema')
        for row in reader:
            vals=[]
            for i,h in enumerate(HEADERS):
                v=row[h] or ''
                if '\n' in v or '\r' in v: raise ValueError('Multiline technician field')
                if v and i in (1,2): v=datetime.strptime(v,'%m/%d/%Y')
                elif v and i==3:
                    v=float(v)
                    if not 0<=v<=10: raise ValueError('Invalid CVSS')
                vals.append(v)
            ws.append(vals)
            for c in ws[ws.max_row]:
                if isinstance(c.value,str): c.data_type='s'
                c.alignment=Alignment(vertical='center',wrap_text=False)
            for i in (2,3): ws.cell(ws.max_row,i).number_format='mm/dd/yyyy'
            ws.cell(ws.max_row,4).number_format='0.0'
            ws.row_dimensions[ws.max_row].height=15
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='24445C')
    ws.row_dimensions[1].height=20
    for i,w in enumerate([34,14,14,14,24,28,85],1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions; ws.sheet_view.showGridLines=False
    wb.save(dst)
if __name__=='__main__':
    if len(sys.argv)!=3: raise SystemExit('Usage: format_attachment.py input.csv output.xlsx')
    convert(*sys.argv[1:])
