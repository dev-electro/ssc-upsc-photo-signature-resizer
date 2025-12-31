# DocSet Core 🛠️

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**The Open Source Engine powering [DocSet.in](https://docset.in)**

`docset-core` is a robust, privacy-first Python library designed for processing Indian Government Exam documents. It provides optimized algorithms for resizing, compressing, and formatting assets according to strict specifications (SSC, UPSC, IBPS, NEET).

## 🚀 Features

*   **SSC/UPSC Resizer:** Intelligently resizes images to `3.5cm x 4.5cm` while maintaining aspect ratio via padding.
*   **Signature Cleaner:** Removes gray backgrounds and enhances contrast for scanned signatures.
*   **Date Stamper:** Programmatically adds "Name vs Date of Photo" overlays for UPSC IAS forms.
*   **Kruti Dev Converter:** Translates legacy Hindi font encodings to Unicode.
*   **PDF Optimizer:** Reduces file size by stripping metadata and downsampling (simulated in CLI).

## 📦 Installation

```bash
pip install docset
```

## 💻 Usage

### 1. Auto-Resize for SSC CGL
```python
from docset import date_stamper

# Add Name & Date to a photo
date_stamper.process_image(
    input_path="photo.jpg",
    name="Rahul Kumar",
    date="01-01-2025"
)
```

### 2. Clean a Scanned Signature
```python
from docset import signature_cleaner

# Remove background noise
signature_cleaner.clean_signature("raw_scan.jpg", output_path="clean_sig.jpg")
```

## 🛡️ Privacy Architecture
This library is designed for **Client-Side** or **Local** execution.
*   No telemetry.
*   No cloud dependencies.
*   zero-retention processing.

## 🤝 Contributing
We welcome contributions! Please see `CONTRIBUTING.md` for details.

## 📄 License
MIT License. See `LICENSE` for details.
