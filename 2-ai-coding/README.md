
# 2-ai-coding
# AI Invoice Extractor

## Project Structure

```text
2-ai-coding/
│
├── 2-ai-coding.png
├── file_extraction.py
├── log.md
├── bug-fix-report.md
└── README.md
```

The folder contains the AI Invoice Extractor source code, extraction log, sample invoice documentation, and debugging report.

The `bug-fix-report.md` currently includes a standalone Python debugging demonstration. It should not be interpreted as proof of a verified bug fix in the Invoice Extractor itself.

## Sample Inputs

The following five sample invoices can be used to test the application.

### Sample Input 1 – ABC Technologies

```text
INVOICE

Invoice Number: INV-001
Date: 17 December 2026

From: ABC Technologies
Bill To: Rahul Sharma

Description: Website Development
Total Amount: Rs. 15,000
Payment Status: Paid
```

**Expected Output:**

| Field | Extracted Value |
|---|---|
| Name | ABC Technologies |
| Client Name | Rahul Sharma |
| Payment | Rs. 15,000 |

### Sample Input 2 – Bright Solutions

```text
INVOICE

Invoice Number: INV-002
Date: 18 December 2026

From: Bright Solutions
Bill To: Priya Kumar

Description: Digital Marketing Services
Total Amount: Rs. 25,500
Payment Status: Pending
```

**Expected Output:**

| Field | Extracted Value |
|---|---|
| Name | Bright Solutions |
| Client Name | Priya Kumar |
| Payment | Rs. 25,500 |

### Sample Input 3 – Digital Works

```text
INVOICE

Invoice Number: INV-003
Date: 19 December 2026

From: Digital Works
Bill To: Arjun Kumar

Description: Software Maintenance
Total Amount: Rs. 8,750
Payment Status: Paid
```

**Expected Output:**

| Field | Extracted Value |
|---|---|
| Name | Digital Works |
| Client Name | Arjun Kumar |
| Payment | Rs. 8,750 |

### Sample Input 4 – Smart Systems

```text
INVOICE

Invoice Number: INV-004
Date: 20 December 2026

From: Smart Systems
Bill To: Ananya Rao

Description: Cloud Services
Total Amount: Rs. 12,000
Payment Status: Unpaid
```

**Expected Output:**

| Field | Extracted Value |
|---|---|
| Name | Smart Systems |
| Client Name | Ananya Rao |
| Payment | Rs. 12,000 |

### Sample Input 5 – Future Tech

```text
INVOICE

Invoice Number: INV-005
Date: 21 December 2026

From: Future Tech
Bill To: Karthik Raj

Description: AI Development Services
Total Amount: Rs. 30,000
Payment Status: Paid
```

**Expected Output:**

| Field | Extracted Value |
|---|---|
| Name | Future Tech |
| Client Name | Karthik Raj |
| Payment | Rs. 30,000 |



## Output

The extracted invoice details are automatically stored in `log.md` in the following format:

| Name | Client Name | Payment |
|---|---|---|
| ABC Technologies | Rahul Sharma | Rs. 15,000 |
| Bright Solutions | Priya Kumar | Rs. 25,500 |
| Digital Works | Arjun Kumar | Rs. 8,750 |
| Smart Systems | Ananya Rao | Rs. 12,000 |
| Future Tech | Karthik Raj | Rs. 30,000 |

## Author

**Ashika Ruth M.J.**
