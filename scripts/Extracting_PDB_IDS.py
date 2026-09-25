"""
The main purpose of this script is to automate the process of fetching the PDB ids from the BLAST
(100 hits). So, here I try to follow the rule of "Automate what you hate". So, from their I collect 
the pdb_ids of all the 100 hits in an array, then based on the KLIFS database (a kinase database that
mention some important strcutural features for the kinases and DFG motif conformation is one of them 
in or out) I check the pose of the DFG motif by downloading the excel file for each id through automated
button pressing. From this Excel, I collected only the ids with the DFG-out conformation.
"""
import os
import time
import shutil
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def download_klifs_data(pdb_ids, download_dir):
    """
    Downloads the KLIFS Excel files for each pdb_id in the list and saves them in the specified folder.

    Parameters:
    pdb_ids (list): List of pdb_ids to download.
    download_dir (str): Path where the files will be saved.
    """
    # Ensure the download directory exists
    os.makedirs(download_dir, exist_ok=True)

    # Setup Chrome options for automated download
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("prefs", {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "directory_upgrade": True,
        "safebrowsing.enabled": True
    })

    # Loop through all pdb_ids and download their data
    for pdb_id in pdb_ids:
        url = f"https://klifs.net/result.php?pdb={pdb_id}"

        # Open the browser
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)

        try:
            # Wait for the button to appear and click it
            button = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, "//button[@name='export' and @value='excel']"))
            )
            print(f"Clicking the Excel download button for PDB {pdb_id}...")
            button.click()

            # Wait for download to complete
            time.sleep(10)  # Adjust this time if needed

        except Exception as e:
            print(f"Error clicking the download button for PDB {pdb_id}: {e}")
        finally:
            driver.quit()

        # Construct the expected download path
        original_file_path = os.path.join(download_dir, "KLIFS_results.xlsx")
        new_file_path = os.path.join(download_dir, f"KLIFS_results_{pdb_id}.xlsx")

        # Confirm the file was downloaded
        if os.path.exists(original_file_path):
            try:
                # Move and rename the downloaded file
                shutil.move(original_file_path, new_file_path)
                print(f"File for PDB {pdb_id} moved to: {new_file_path}")
            except Exception as e:
                print(f"Error moving file for PDB {pdb_id}: {e}")
        


def process_klifs_data(results_dir):
    """
    Processes all Excel files in the Results folder to extract the 'DFG' column.
    If the value is 'out', the corresponding 'PDB_IDENTIFIER' value is added to the pdb_list.

    Parameters:
    results_dir (str): The path to the folder containing the downloaded Excel files.
    
    Returns:
    pdb_list (list): List of PDB identifiers where the 'DFG' value is 'out'.
    """
    pdb_list = []  # List to store PDB IDs based on the condition

    # Loop through all Excel files in the Results folder
    for file_name in os.listdir(results_dir):
        if file_name.endswith(".xls"):  # Check if the file is an Excel file
            file_path = os.path.join(results_dir, file_name)
            try:
                # Load the Excel file into a pandas DataFrame
                df = pd.read_excel(file_path)
                # Ensure there are enough columns and 'DFG' and 'PDB_IDENTIFIER' exist
                if 'DFG' in df.columns and 'PDB' in df.columns:
                    # Iterate over each row to check the condition
                    for index, row in df.iterrows():
                        dfg_value = row['DFG']  # 'DFG' column
                        pdb_value = row['PDB']  # 'PDB_IDENTIFIER' column
                        
                        # If the value in the 'DFG' column is 'out'
                        if dfg_value == "out":
                            pdb_list.append(pdb_value)  # Add the PDB ID to the list

            except Exception as e:
                print(f"Error processing file {file_name}: {e}")

    return pdb_list


# === USAGE EXAMPLE ===

# Step 1: Download the KLIFS data for the list of PDB IDs
pdb_ids = ['5OS5', '5AAD', '5LXM', '8OF5', '9BZG', '4CEG', '7ZTL', '8GUW', '6VPH', '5ODT', '3QBN', '8PR7', '6HJJ']
download_dir =  r"C:\Users\LENOVO\Documents\Results"  # Path to the folder where the files will be saved
download_klifs_data(pdb_ids, download_dir)

# Step 2: Process the downloaded Excel files to get PDBs where DFG value is 'out'
pdb_list = process_klifs_data(download_dir)

# Print the result
print("\nList of PDBs where 'DFG' value is 'out':")
print(pdb_list)
