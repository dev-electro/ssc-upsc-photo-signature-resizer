# SSC & UPSC Photo Resizer Utility (Python)

A collection of Python scripts to help developers and students process documents for Indian Government Exams (SSC CGL, UPSC CSE, NEET, IBPS).

## 🧰 Included Tools

1.  **`date_stamper.py`**: Automatically adds Candidate Name & Date of Photo (DOP) on images for **SSC CGL/CHSL** and **NEET** applications.
2.  **`signature_cleaner.py`**: Removes gray backgrounds from phone scans to create transparent, high-contrast signatures.
3.  **`kruti_converter.py`**: Utility to convert legacy **Kruti Dev 010 (Hindi)** text to Unicode/Mangal font.
4.  **`pdf_reducer.py`**: Logic for compressing large PDF application forms to under 200KB.

## 🚀 Instant Online Version (No Code Required)

For non-developers, we have hosted these tools online (Client-Side, Privacy First):

*   **SSC Photo Resizer:** [https://docset.in/resize/ssc-cgl/](https://docset.in/resize/ssc-cgl/)
*   **UPSC Photo Resizer:** [https://docset.in/resize/upsc-ias/](https://docset.in/resize/upsc-ias/)
*   **Signature Cleaner:** [https://docset.in/all-tools/sig-cleaner/](https://docset.in/all-tools/sig-cleaner/)
*   **Hindi Font Converter:** [https://docset.in/all-tools/devlys-to-unicode/](https://docset.in/all-tools/devlys-to-unicode/)
*   **PDF Utility:** [https://docset.in/pdf-tools/](https://docset.in/pdf-tools/)

## Usage

```bash
# Add Date to Photo
python date_stamper.py --image photo.jpg --name "Amit Kumar"

# Clean Signature
python signature_cleaner.py my_sign.jpg
```

License: MIT
