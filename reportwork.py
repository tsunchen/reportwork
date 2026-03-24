#!/usr/bin/env python3
"""
Reportwork - Main entry point for PDF report processing.

Usage:
    python reportwork.py shct pfjt monthrear wan_intf --date YYYYMMDD-YYYYMMDD
"""

import argparse
import os
import subprocess
import sys

def run_wan_intf_task(pdf_path, csv_path, doc_path):
    """Run the WAN interface report processing task."""
    # Step 1: Run tabdf_monthrear.py (fixed: use sys.executable)
    tabdf_script_path = os.path.join("shct", "pfjt", "monthrear", "wan_intf", "src", "tabdf_monthrear.py")
    cmd1 = [sys.executable, tabdf_script_path, "-p", pdf_path, "-o", csv_path]
    print(f"Executing: {' '.join(cmd1)}")
    subprocess.run(cmd1, check=True)

    # Step 2: Run omni_monthrear.py (fixed: use sys.executable)
    omni_script_path = os.path.join("shct", "pfjt", "monthrear", "wan_intf", "src", "omni_monthrear.py")
    cmd2 = [sys.executable, omni_script_path, "-c", csv_path, "-o", doc_path]
    print(f"Executing: {' '.join(cmd2)}")
    subprocess.run(cmd2, check=True)

    print("Task completed successfully.")

def run_thoroughfare_task():
    """Run the thoroughfare calculation task."""
    script_path = os.path.join("shct", "pfjt", "monthrear", "thoroughfare", "src", "pfjt_monthlytailtotalize.py")
    cmd = [sys.executable, script_path]
    print(f"Executing: {' '.join(cmd)}")
    subprocess.run(cmd)

def main():
    parser = argparse.ArgumentParser(description="Report processing workflow")
    parser.add_argument("branch", choices=["shct"], help="Branch name")
    parser.add_argument("sub_branch", choices=["pfjt", "mse"], help="Sub-branch name")
    parser.add_argument("project", choices=["monthrear", "quarter"], help="Project name")
    parser.add_argument("task", choices=["wan_intf", "thoroughfare"], help="Task name")
    parser.add_argument("--date", required=True, help="Date range in YYYYMMDD-YYYYMMDD format")

    args = parser.parse_args()

    if args.branch == "shct":
        if args.sub_branch == "pfjt":
            if args.project == "monthrear":
                if args.task == "wan_intf":
                    # Construct paths
                    pdf_path = os.path.join(
                        "shct", "pfjt", "monthrear", "data", "wan_intf",
                        f"Versa-Analytics-Sites-usage-Report-{args.date}.pdf"
                    )
                    csv_path = os.path.join(
                        "shct", "pfjt", "monthrear", "result",
                        f"outtab-{args.date}.csv"
                    )
                    doc_path = os.path.join(
                        "shct", "pfjt", "monthrear", "result",
                        f"Selected_Columns_{args.date}.docx"
                    )

                    run_wan_intf_task(pdf_path, csv_path, doc_path)

                elif args.task == "thoroughfare":
                    run_thoroughfare_task()

            elif args.project == "quarter":
                if args.task == "wan_intf" and args.sub_task == "max":
                    if not args.date:
                        print("Error: --date is required for wan_intf task")
                        sys.exit(1)
                    # Add quarter task logic here

        elif args.sub_branch == "mse":
            if args.project == "weekbegin":
                # Add mse task logic here
                pass

if __name__ == "__main__":
    main()