# PDF Unlocker

A simple Python tool to remove password-based print restrictions (and other owner-password restrictions) from PDF files.

## Prerequisites

- Python 3.6+
- `pikepdf`

## Installation

1.  Clone this repository or download the script.
2.  Install the dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

To unlock a PDF file:

```bash
python unlock_pdf.py <input_file.pdf> [output_file.pdf]
```

-   `<input_file.pdf>`: The path to the secured PDF.
-   `[output_file.pdf]`: (Optional) The path where the unlocked PDF will be saved. If omitted, it defaults to `<input_filename>_unlocked.pdf`.

**Example:**

```bash
python unlock_pdf.py my_secured_doc.pdf
# Creates my_secured_doc_unlocked.pdf
```

## How it works

This script uses `pikepdf` (based on QPDF) to open the PDF. If the PDF only has an "owner password" (restrictions on printing/copying but not opening), `pikepdf` can open it without a password. Saving the file writes a new, unencrypted copy, effectively removing the restrictions.
