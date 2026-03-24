#!/usr/bin/env python3
"""
Process CSV data and generate aggregated Word document.
"""

import pandas as pd
from docx import Document
import argparse
import os

class PathRules:
    def __init__(self, csv_file_path):
        self.csv_file_path = csv_file_path

    def ex_read(self):
        df = pd.read_csv(self.csv_file_path)

        rSubsidiary = df['Site'].str[0:13].tolist()

        def convert_sessions(session):
            session_str = str(session)
            if " M" in session_str:
                return int(float(session_str.split(' ')[0]) * 1000 * 1000)
            elif " K" in session_str:
                return int(float(session_str.split(' ')[0]) * 1000)
            elif "Sessions" in session_str:
                return 0
            else:
                return int(session)

        def convert_volume(volume):
            volume_str = str(volume)
            if " G" in volume_str:
                return float(volume_str.split(' ')[0])
            elif "Volume-TX (Bytes)" in volume_str or "Volume-RX (Bytes)" in volume_str:
                return 0.0
            else:
                return float(volume)

        rSessions = [convert_sessions(s) for s in df['Sessions']]
        rVolumeTX = [convert_volume(v) for v in df['VolumeTX']]
        rVolumeRX = [convert_volume(v) for v in df['VolumeRX']]

        return rSubsidiary, rSessions, rVolumeTX, rVolumeRX

class RepDoc:
    def __init__(self, rSubsidiary, rSessions, rVolumeTX, rVolumeRX, doc_file_path):
        self.rSubsidiary = rSubsidiary
        self.rSessions = rSessions
        self.rVolumeTX = rVolumeTX
        self.rVolumeRX = rVolumeRX
        self.doc_file_path = doc_file_path
        self.paragraph_name = os.path.basename(doc_file_path)

    def prepro(self):
        df = pd.DataFrame({
            'Subsidiary': self.rSubsidiary,
            'Sessions': self.rSessions,
            'VolumeTX': self.rVolumeTX,
            'VolumeRX': self.rVolumeRX
        })

        df_agg = df.groupby('Subsidiary').sum().reset_index()

        # Create a new document or open an existing one
        if os.path.exists(self.doc_file_path):
            repvd = Document(self.doc_file_path)
        else:
            repvd = Document()

        repvd.add_paragraph(self.paragraph_name)

        table = repvd.add_table(rows=1, cols=len(df_agg.columns))
        table.style = 'Table Grid'

        # Add header row
        for i, column_name in enumerate(df_agg.columns):
            table.cell(0, i).text = column_name

        # Add data rows
        for index, row in df_agg.iterrows():
            cells = table.add_row().cells
            for i, value in enumerate(row):
                cells[i].text = str(value)

        repvd.save(self.doc_file_path)
        print(f"Report saved to {self.doc_file_path}")


def main():
    parser = argparse.ArgumentParser(description='Process a CSV file and generate a Word document report.')
    parser.add_argument('-c', '--csv_path', required=True, help='Path to the input CSV file.')
    parser.add_argument('-o', '--output_doc', required=True, help='Path to the output Word document.')

    args = parser.parse_args()

    processor = PathRules(args.csv_path)
    subsidiary, sessions, volume_tx, volume_rx = processor.ex_read()

    rd = RepDoc(subsidiary, sessions, volume_tx, volume_rx, args.output_doc)
    rd.prepro()

if __name__ == '__main__':
    main()