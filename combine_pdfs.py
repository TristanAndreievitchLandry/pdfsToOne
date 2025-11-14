import os
from pathlib import Path
from PyPDF2 import PdfMerger

def combine_pdfs(input_folder, output_folder, output_filename="combined.pdf"):
    """
    Combine all PDF files from input_folder into a single PDF in output_folder.
    
    Args:
        input_folder: Path to folder containing PDF files
        output_folder: Path to folder where combined PDF will be saved
        output_filename: Name of the output PDF file (default: "combined.pdf")
    """
    # Create paths
    input_path = Path(input_folder)
    output_path = Path(output_folder)
    
    # Create output folder if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Get all PDF files sorted by name
    pdf_files = sorted([f for f in input_path.iterdir() if f.suffix.lower() == '.pdf'])
    
    if not pdf_files:
        print(f"No PDF files found in {input_folder}")
        return
    
    print(f"Found {len(pdf_files)} PDF files to combine:")
    for pdf in pdf_files:
        print(f"  - {pdf.name}")
    
    # Create PDF merger
    merger = PdfMerger()
    
    # Add each PDF file
    for pdf_file in pdf_files:
        try:
            print(f"Adding {pdf_file.name}...")
            merger.append(str(pdf_file))
        except Exception as e:
            print(f"Error adding {pdf_file.name}: {e}")
    
    # Write combined PDF
    output_file = output_path / output_filename
    try:
        merger.write(str(output_file))
        merger.close()
        print(f"\nSuccessfully created: {output_file}")
    except Exception as e:
        print(f"Error writing output file: {e}")

if __name__ == "__main__":
    # Define input and output folders
    input_folder = "input_folder"
    output_folder = "output_folder"
    
    combine_pdfs(input_folder, output_folder)
