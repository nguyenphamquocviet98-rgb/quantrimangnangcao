
import subprocess
import sys
import re
import html
from datetime import datetime
from pathlib import Path

TESTS = [
    "test_network.py",
    "test_genie_interfaces.py",
    "test_ospf.py",
    "test_routing.py",
    "test_ping.py",
]

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

start_time = datetime.now()
timestamp = start_time.strftime("%Y%m%d_%H%M%S")

txt_file = REPORT_DIR / f"test_report_{timestamp}.txt"
html_file = REPORT_DIR / f"test_report_{timestamp}.html"

results = []

print("=" * 60)
print("       PYATS / GENIE NETWORK TEST AUTOMATION")
print("=" * 60)

for test in TESTS:
    print(f"\n===== DANG CHAY {test} =====")

    test_start = datetime.now()
    status = "FAIL"
    output = ""

    test_path = BASE_DIR / test

    if not test_path.is_file():
        output = f"ERROR: Khong tim thay file {test}"

    else:
        try:
            process = subprocess.run(
                [sys.executable, str(test_path)],
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=180
            )

            output = process.stdout + "\n" + process.stderr

            # Lay ket qua testcase tu log pyATS
            testcase_results = re.findall(
                r"The result of testcase\s+\S+\s+is\s+=>\s+"
                r"(PASSED|FAILED|ERRORED|BLOCKED|ABORTED|SKIPPED|PASSX)",
                output,
                re.IGNORECASE
            )

            testcase_results = [
                item.upper() for item in testcase_results
            ]

            # Chi chap nhan khi tat ca testcase PASSED
            if (
                process.returncode == 0
                and testcase_results
                and all(x == "PASSED" for x in testcase_results)
            ):
                status = "PASS"

            if not testcase_results:
                output += "\nWARNING: Khong tim thay ket qua testcase."

        except subprocess.TimeoutExpired as e:
            output = f"ERROR: Test vuot qua 180 giay.\n{e}"

        except Exception as e:
            output = f"ERROR: {type(e).__name__}: {e}"

    duration = (datetime.now() - test_start).total_seconds()

    results.append({
        "name": test,
        "status": status,
        "duration": duration,
        "output": output
    })

    print(f"[{status}] {test} ({duration:.2f}s)")

end_time = datetime.now()

total = len(results)
passed = sum(1 for item in results if item["status"] == "PASS")
failed = total - passed
rate = passed / total * 100 if total else 0
total_duration = (end_time - start_time).total_seconds()

# =====================================================
# TAO BAO CAO TXT
# =====================================================

with txt_file.open("w", encoding="utf-8") as f:
    f.write("PYATS / GENIE NETWORK TEST REPORT\n")
    f.write("=" * 60 + "\n")
    f.write(f"Start: {start_time}\n")
    f.write(f"End: {end_time}\n")
    f.write(f"Duration: {total_duration:.2f}s\n\n")

    for item in results:
        f.write(f"\n===== {item['name']} =====\n")
        f.write(item["output"])
        f.write(f"\nRESULT: {item['status']}\n")

    f.write("\n" + "=" * 60 + "\n")
    f.write("TONG KET KIEM THU\n")
    f.write("=" * 60 + "\n")

    for item in results:
        f.write(f"[{item['status']}] {item['name']}\n")

    f.write(f"\nTotal: {total}\n")
    f.write(f"PASS: {passed}\n")
    f.write(f"FAIL: {failed}\n")
    f.write(f"Success rate: {rate:.1f}%\n")

# =====================================================
# TAO BAO CAO HTML
# =====================================================

rows = ""

for item in results:
    name = html.escape(item["name"])
    status = item["status"]
    duration = item["duration"]
    output = html.escape(item["output"])

    css_class = "pass" if status == "PASS" else "fail"

    rows += f"""
    <tr>
        <td>{name}</td>
        <td>
            <span class="badge {css_class}">{status}</span>
        </td>
        <td>{duration:.2f} s</td>
        <td>
            <details>
                <summary>Xem chi tiet</summary>
                <pre>{output}</pre>
            </details>
        </td>
    </tr>
    """

page = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>pyATS / Genie Network Test Report</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    padding: 30px;
    font-family: Arial, sans-serif;
    background: #f3f6fb;
    color: #1e293b;
}}

.container {{
    max-width: 1100px;
    margin: auto;
}}

header {{
    background: #142d4e;
    color: white;
    padding: 28px;
    border-radius: 12px;
    margin-bottom: 20px;
}}

header h1 {{
    margin: 0 0 10px;
}}

header p {{
    margin: 5px 0;
    color: #dbeafe;
}}

.cards {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
    margin-bottom: 20px;
}}

.card {{
    background: white;
    padding: 22px;
    border-radius: 10px;
    box-shadow: 0 2px 8px #00000010;
}}

.card h2 {{
    font-size: 30px;
    margin: 10px 0 0;
}}

.card p {{
    color: #64748b;
    margin: 0;
}}

.green {{
    color: #15803d;
}}

.red {{
    color: #dc2626;
}}

.table-box {{
    background: white;
    padding: 22px;
    border-radius: 10px;
    overflow-x: auto;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th, td {{
    padding: 14px;
    border-bottom: 1px solid #e2e8f0;
    text-align: left;
    vertical-align: top;
}}

th {{
    background: #edf2f7;
}}

.badge {{
    padding: 6px 12px;
    border-radius: 20px;
    font-weight: bold;
    font-size: 12px;
}}

.pass {{
    background: #dcfce7;
    color: #166534;
}}

.fail {{
    background: #fee2e2;
    color: #991b1b;
}}

.progress {{
    height: 14px;
    background: #e2e8f0;
    border-radius: 20px;
    overflow: hidden;
    margin-bottom: 25px;
}}

.progress-fill {{
    height: 100%;
    background: #16a34a;
    width: {rate:.1f}%;
}}

pre {{
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    background: #0f172a;
    color: #e2e8f0;
    padding: 15px;
    border-radius: 8px;
    max-height: 450px;
    overflow: auto;
    font-size: 12px;
}}

details {{
    max-width: 600px;
}}

summary {{
    cursor: pointer;
    color: #2563eb;
}}

footer {{
    text-align: center;
    color: #64748b;
    margin-top: 25px;
}}

@media (max-width: 700px) {{
    .cards {{
        grid-template-columns: repeat(2, 1fr);
    }}

    body {{
        padding: 12px;
    }}
}}
</style>
</head>

<body>
<div class="container">

<header>
    <h1>Network Test Automation Report</h1>
    <p>Framework: Cisco pyATS / Genie</p>
    <p>Environment: GNS3 - 3 Cisco Routers</p>
    <p>Start: {html.escape(str(start_time))}</p>
    <p>End: {html.escape(str(end_time))}</p>
    <p>Duration: {total_duration:.2f} seconds</p>
</header>

<div class="cards">
    <div class="card">
        <p>Total Tests</p>
        <h2>{total}</h2>
    </div>

    <div class="card">
        <p>Passed</p>
        <h2 class="green">{passed}</h2>
    </div>

    <div class="card">
        <p>Failed</p>
        <h2 class="red">{failed}</h2>
    </div>

    <div class="card">
        <p>Success Rate</p>
        <h2>{rate:.1f}%</h2>
    </div>
</div>

<div class="progress">
    <div class="progress-fill"></div>
</div>

<div class="table-box">
    <h2>Test Results</h2>

    <table>
        <thead>
            <tr>
                <th>Test Case</th>
                <th>Status</th>
                <th>Duration</th>
                <th>Details</th>
            </tr>
        </thead>

        <tbody>
            {rows}
        </tbody>
    </table>
</div>

<footer>
    Generated automatically by pyATS / Genie
</footer>

</div>
</body>
</html>
"""

html_file.write_text(page, encoding="utf-8")

# =====================================================
# HIEN THI KET QUA
# =====================================================

print("\n" + "=" * 60)
print("TONG KET KIEM THU")
print("=" * 60)

for item in results:
    print(f"[{item['status']}] {item['name']}")

print(f"\nTong so bai test: {total}")
print(f"PASS: {passed}")
print(f"FAIL: {failed}")
print(f"Ty le thanh cong: {rate:.1f}%")
print(f"Tong thoi gian: {total_duration:.2f}s")

print(f"\nBao cao TXT: {txt_file}")
print(f"Bao cao HTML: {html_file}")

sys.exit(0 if failed == 0 else 1)

