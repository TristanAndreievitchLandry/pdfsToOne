# PDFs to One

A simple Python script to combine multiple PDF files into a single PDF document.

## Features

- Combines all PDF files from an input folder
- Maintains alphabetical order by filename
- Simple command-line interface
- Error handling and progress reporting

## Installation

1. Clone this repository:
```bash
git clone https://github.com/TristanAndreievitchLandry/pdfsToOne.git
cd pdfsToOne
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
- On Windows:
  ```bash
  .venv\Scripts\Activate.ps1
  ```
- On macOS/Linux:
  ```bash
  source .venv/bin/activate
  ```

4. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Place your PDF files in the `input_folder` directory

2. Run the script:
```bash
python combine_pdfs.py
```

3. Find the combined PDF in the `output_folder` directory as `combined.pdf`

## Requirements

- Python 3.6+
- PyPDF2

## Project Structure

```
pdfsToOne/
├── combine_pdfs.py      # Main script
├── input_folder/        # Place your PDF files here
├── output_folder/       # Combined PDF will be saved here
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## License

MIT License

## Author

Tristan Andreievitch Landry
