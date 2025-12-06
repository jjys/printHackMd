# Print HackMD to PDF

This tool allows you to convert complex HackMD notes (including MathJax formulas and Lazy Loaded content) into high-quality PDF files using Python and Playwright.

## Features

- **Automated Scrolling**: Automatically scrolls through the entire document to trigger lazy loading of images and formulas.
- **MathJax Support**: Detects and ensures all MathJax formulas are correctly rendered before printing.
- **Spoiler/Details Expansion**: Automatically expands all `<details>` tags to ensure no content is hidden in the PDF.
- **High Fidelity**: Uses a headless Chromium browser to render the page exactly as it appears on screen.

## Prerequisites

- Python 3.8+
- [Playwright](https://playwright.dev/)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jjys/printHackMd.git
   cd printHackMd
   ```

2. Install dependencies:

   ```bash
   pip install playwright
   playwright install chromium
   ```

## Usage

1. Open `print_hackmd.py` and ensure the target URL is set correctly (or modify the script to accept arguments).
2. Run the script:

   ```bash
   python print_hackmd.py
   ```

3. The generated PDF will be saved in the current directory (default filename: `中興500影像處理筆記-web-playwright.pdf`).

## Customization

You can adjust the following parameters in `print_hackmd.py`:

- `timeout` settings for waiting constraints.
- `margin` settings for the PDF output.
- `executable_path` if you want to use a specific Google Chrome installation.
