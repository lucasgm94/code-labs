# 🎣 Phishing URL Heuristic Analyzer

A Python cybersecurity lab that evaluates URLs using rule-based heuristics (`re` and `urllib.parse`) to calculate a risk score (0–100), classify potential phishing indicators, and visualize risk distribution across a synthetic dataset of 100 URLs.

## 📁 Project Structure

```text
02-phishing-url-heuristic-analyzer/
├── 02-phishing-url-analyzer.ipynb   # Main analysis and visualization notebook
├── generate_test_urls.py            # Synthetic URL generator (100 labeled cases)
├── sample_urls.csv                  # Generated dataset (id, category_hint, url)
├── requirements.txt                 # Project dependencies
├── screenshots/
│   ├── 01-risk-summary.png          # Risk summary and evaluation output capture
│   └── 02-risk-distribution-chart.png # Risk distribution bar chart (n = 100)
└── README.md
```

## 🧠 Heuristic Rules & Scoring

Each URL is evaluated on a 0–100 scale (capped at 100) using the following indicators:

| Indicator | Points | Condition |
|---|---|---|
| 🔓 Insecure protocol | +15 | Scheme is not `https` |
| 🔢 IP-based hostname | +30 | Hostname matches an IPv4 address |
| 📧 `@` symbol obfuscation | +25 | Contains `@` in the URL |
| 📏 Excessive length | +10 | URL length > 75 characters |
| 🌐 Deep subdomains | +15 | More than 3 dots (`.`) in hostname |
| 🔑 Suspicious keywords | +15 | Contains terms like `login`, `signin`, `verify`, `secure`, `update`, `account`, `password`, `bank`, `confirm`, `billing` |
| ⚠️ Risky TLD | +10 | Ends with `.xyz`, `.top`, `.click`, `.tk`, `.zip`, or `.ru` |

### 🚦 Risk Thresholds
- 🟢 **LOW RISK:** 0 – 24
- 🟠 **MEDIUM RISK:** 25 – 54
- 🔴 **HIGH RISK:** 55 – 100

## 📊 Sample Run Results (n = 100)

Running the default balanced profile (`seed=42`) produced the following distribution:

- 🟢 **LOW RISK:** 46 URLs
- 🟠 **MEDIUM RISK:** 28 URLs
- 🔴 **HIGH RISK:** 26 URLs

### 🧾 Summary Output
![Risk Summary Output](screenshots/01-risk-summary.png)

### 📈 Risk Distribution Chart
![Risk Distribution Chart](screenshots/02-risk-distribution-chart.png)

## ▶️ How to Run

1. 📦 **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

2. 🧪 **Generate the test dataset (100 URLs):**
   ```powershell
   python .\generate_test_urls.py
   ```

3. 📓 **Launch Jupyter Notebook:**
   ```powershell
   python -m notebook
   ```

4. ▶️ Open `02-phishing-url-analyzer.ipynb` and run all cells (`Shift + Enter`).

## ⚠️ Disclaimer

This project uses synthetic test URLs and basic heuristic rules for educational and portfolio purposes only. It is not intended as a standalone production anti-phishing engine.