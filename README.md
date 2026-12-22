# Sales and Invoice Processing System

**Project BE-001 | Independent Python Development Project**  
**Developer:** Cyber Blueprint Academy  
**Completed:** 18 December 2026  
**Project type:** Command-line business logic prototype

## Project overview

A Python program that calculates and displays a structured single-product sales invoice for a simulated technology retailer, CBA Technologies. It applies a percentage discount and simulated tax, calculates the amount due, and evaluates whether the customer's payment covers the invoice total.

I independently implemented the final version from a defined business scenario after completing a guided foundation exercise. I refined the implementation following code review and manually verified underpayment, exact payment and overpayment.

## Features

- Store company, customer, invoice and product details.
- Calculate subtotal, discount amount, discounted total, simulated tax and grand total.
- Calculate the signed remaining balance and Boolean payment status.
- Format monetary values in NGN with thousands separators and two decimal places.
- Display a complete, structured invoice in the terminal.

## Technologies

- Python 3.14
- Visual Studio Code
- Windows

No third-party Python packages are required.

## Running the project

Place this file in the same project folder as `sales_invoice_independent.py`. Open a terminal in that folder and run:

```powershell
python sales_invoice_independent.py
```

To test another transaction, edit the sample variables in the script, save the file and run it again.

The earlier guided exercise is stored separately as `sales_invoice_system.py`. The independent implementation is the primary portfolio project.

## Business logic

| Calculation | Rule |
|---|---|
| Subtotal | Unit price × quantity |
| Discount amount | Subtotal × discount percentage / 100 |
| Discounted total | Subtotal − discount amount |
| Simulated tax amount | Discounted total × simulated tax percentage / 100 |
| Grand total | Discounted total + simulated tax amount |
| Remaining balance | Grand total − amount paid |
| Payment status | Amount paid >= grand total |

The 7.5% tax rate is used only as a simulated calculation, not as tax guidance.

## Sample invoice output

```text
========================================
Company name: CBA Technologies
Title: Sales Invoice
----------------------------------------
Invoice number: INV-002
Customer name: Daniel Williams
----------------------------------------
Product name: External SSD
Unit price: NGN 45,000.00
Quantity: 4
Amount paid: NGN 150,000.00
----------------------------------------
Subtotal: NGN 180,000.00
Discount amount (15%): NGN 27,000.00
Discounted total: NGN 153,000.00
Simulated tax amount (7.5%): NGN 11,475.00
----------------------------------------
Grand total: NGN 164,475.00
Remaining balance: NGN 14,475.00
Payment status: False
========================================
Greetings: Thank you for your purchase
```

## Testing and verification

Three manual test cases were executed successfully using the same invoice total of NGN 164,475.00.

| Test scenario | Amount paid (NGN) | Expected & observed balance (NGN) | Expected & observed status | Result |
|---|---:|---:|:---:|:---:|
| Underpayment | 150,000.00 | 14,475.00 | False | Pass |
| Exact payment | 164,475.00 | 0.00 | True | Pass |
| Overpayment | 180,000.00 | -15,525.00 | True | Pass |

A positive balance represents an outstanding payment. Zero represents exact payment. A negative balance represents an overpayment, not debt.

**Verification: 3/3 manual test cases passed.** The results are documented in the independent project portfolio using screenshots of the actual code and terminal output. No automated test suite has been implemented.

## Code review and refinements

- Removed temporary diagnostic and data-type print statements.
- Removed a redundant hardcoded Boolean assignment.
- Included the amount paid in the displayed invoice.
- Standardized NGN labels and two-decimal formatting.
- Verified the calculated payment status across all three payment scenarios.

## Skills demonstrated

Python variables and data types, arithmetic operators, comparison operators, Boolean expressions, f-string formatting, sequential business logic, debugging and manual testing.

## Scope and future improvements

This is a foundational learning prototype using hardcoded sample data for one product. It does not process real payments, generate persistent invoice records or provide a web API.

Planned improvements:

- Accept user input and validate prices, quantities, percentages and payments.
- Display outstanding balance and overpayment/change separately.
- Use decimal arithmetic or integer minor units with an explicit currency rounding policy.
- Organize processing logic into reusable functions.
- Add multiple-product support, automated tests, persistent storage and a REST API.

## Project documentation

The accompanying employer-facing portfolio, `BE-001_Independent_Sales_Invoice_Processing_Portfolio.pdf`, contains the project overview, source-code screenshots, complete invoice output and all three manual test results.

