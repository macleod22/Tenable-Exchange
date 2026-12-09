import csv
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from format_attachment import convert, HEADERS
from openpyxl import load_workbook

class FormatterTest(unittest.TestCase):
    def test_synthetic_attachment(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d)/'input.csv', Path(d)/'output.xlsx'
            with src.open('w', newline='') as f:
                w=csv.writer(f); w.writerow(HEADERS)
                w.writerow(['demo-host.example','12/01/2026','12/02/2026','9.8','1.0','1.2','/opt/demo'])
                w.writerow(['=1+1','','','','','',''])
            convert(src,dst)
            ws=load_workbook(dst).active
            self.assertEqual(ws['A3'].data_type,'s')
            self.assertEqual(ws['D2'].value,9.8)
            self.assertEqual(ws.row_dimensions[2].height,15)
            self.assertEqual(ws.freeze_panes,'A2')

if __name__=='__main__': unittest.main()
