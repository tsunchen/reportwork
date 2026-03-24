#!/usr/bin/env python3
"""
Extract tables from PDF reports and save to CSV.
"""

import argparse
import os
import pandas as pd
from tabula import read_pdf

def extract_tables_from_pdf(pdf_path, output_csv):
    """
    Extract tables from a PDF file and save to CSV.

    Args:
        pdf_path: Path to the input PDF file
        output_csv: Path to the output CSV file
    """
    print(f"Reading PDF: {pdf_path}")

    # Read all tables from PDF
    tables = read_pdf(pdf_path, pages="all", multiple_tables=True)
    print(f"Found {len(tables)} tables in the PDF.")

    if len(tables) == 0:
        print("No tables found in the PDF.")
        return

    # Combine all tables
    combined_df = pd.concat(tables, ignore_index=True)

    # Clean column names
    combined_df.columns = [str(col).strip() for col in combined_df.columns]

    # Save to CSV
    combined_df.to_csv(output_csv, index=False, encoding='utf-8')
    print(f"Successfully extracted and saved tables to {output_csv}")

def main():
    parser = argparse.ArgumentParser(description='Extract tables from PDF and save to CSV.')
    parser.add_argument('-p', '--pdf_path', required=True, help='Path to the input PDF file.')
    parser.add_argument('-o', '--output_csv', required=True, help='Path to the output CSV file.')

    args = parser.parse_args()

    extract_tables_from_pdf(args.pdf_path, args.output_csv)

if __name__ == '__main__':
    main()