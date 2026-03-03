import pandas as pd
import os

def generate_multi_sheet_excel(data_dict, output_path):
    """
    data_dict: { "SheetName": [List of Test Cases], ... }
    output_path: Path to save the Excel file.
    """
    try:
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            for sheet_name, test_cases in data_dict.items():
                # Clean sheet name to fit Excel constraints (max 31 chars, no special chars)
                clean_name = "".join([c for c in sheet_name if c.isalnum() or c in " _"])[:31]
                df = pd.DataFrame(test_cases)
                
                # Ensure columns are in the correct order
                columns = ["Test Case ID", "Description", "Test Steps", "Expected Result", "Actual Status", "Status"]
                # Reindex to ensure all columns exist even if Groq missed some
                df = df.reindex(columns=columns)
                
                df.to_excel(writer, sheet_name=clean_name, index=False)
        return True
    except Exception as e:
        print(f"Error generating Excel: {e}")
        return False

if __name__ == "__main__":
    # Example usage
    sample_data = {
        "Login Module": [
            {"Test Case ID": "LT_001", "Description": "Verify login", "Test Steps": "1. Enter...", "Expected Result": "Success", "Actual Status": "", "Status": ""}
        ]
    }
    # generate_multi_sheet_excel(sample_data, "test.xlsx")
