import pikepdf
import sys
import os

def unlock_pdf(input_path, output_path=None):
    if output_path is None:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_unlocked{ext}"

    try:
        # pikepdf.open automatically handles opening with empty user password
        # and allows access to content even if restricted, unless user password is set.
        with pikepdf.open(input_path) as pdf:
            # Saving the PDF creates a new copy without encryption/restrictions
            # unless we explicitly add them back.
            pdf.save(output_path)
            print(f"Successfully removed restrictions. Saved to: {output_path}")
            
    except pikepdf.PasswordError:
        print("Error: The PDF is protected with a user password (cannot open without password).")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python unlock_pdf.py <input_pdf> [output_pdf]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    unlock_pdf(input_file, output_file)
