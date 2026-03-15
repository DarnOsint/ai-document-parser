## 💖 Support This Project — Donations Keep It Free!

If you find this project useful, please consider supporting its development with a donation.

**BTC:** `bc1pzwa89e05x3ym25729tdduc0t77ktpe2xf24mwlw6ryamx3dz6v9q478eul`

**SOL:** `DScse4Skd1JpW3sc7RrdMeJdZVkUpXw6X98B28Uv9Gmp`

---

# AI Document Parser

An intelligent document parsing agent that extracts structured data from unstructured documents such as invoices, contracts, resumes, and more.

## Features

- **Invoice Parsing** — Extract totals, line items, vendor info, and dates from invoices.
- **Resume Parsing** — Pull out names, skills, experience, and education from resumes.
- **Contract Parsing** — Identify parties, terms, dates, and clauses in contracts.
- **Automatic Document Type Detection** — Automatically determine the type of document being parsed.
- **Confidence Scoring** — Each extracted field comes with a confidence score.
- **Structured Output** — Results returned as validated Pydantic models, easily serializable to JSON.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from ai_document_parser import DocumentParser

parser = DocumentParser()

text = """
INVOICE #1042
Vendor: Acme Corp
Date: 2025-08-15
Item: Widget A    $25.00
Item: Widget B    $30.00
Total: $55.00
"""

result = parser.parse(text)
print(result.to_json())
```

## Usage

### Parse an Invoice

```python
from ai_document_parser import DocumentParser

parser = DocumentParser()
result = parser.parse(invoice_text)

print(result.fields)
print(result.confidence)
```

### Parse a Resume

```python
from ai_document_parser import DocumentParser

parser = DocumentParser()
result = parser.parse(resume_text, doc_type="resume")

print(result.fields)
```

### Parse a Contract

```python
from ai_document_parser import DocumentParser

parser = DocumentParser()
result = parser.parse(contract_text, doc_type="contract")

print(result.fields)
```

## Project Structure

```
ai_document_parser/
├── __init__.py
├── parser.py          # Main DocumentParser class
├── schema.py          # DocumentSchema for field definitions and validation
├── output.py          # ParsedDocument output model
└── extractors/
    ├── __init__.py
    ├── invoice.py     # InvoiceExtractor
    ├── resume.py      # ResumeExtractor
    └── contract.py    # ContractExtractor
```

## License

MIT License — see [LICENSE](LICENSE) for details.
