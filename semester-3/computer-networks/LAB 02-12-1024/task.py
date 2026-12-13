import os
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Path to the service account key file
SERVICE_ACCOUNT_FILE = r'E:\UET KSK\Semester 3\CN\CN-LAB\LAB 02-12-1024\macro-outpost-443509-u0-1f598ed11009.json'

# Correct spreadsheet ID
SPREADSHEET_ID = '1hzf8prDcT6Ibp8qcYLyv78Hb82TFAuwzz4BmYaDSvIA'

# Initialize credentials
credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=["https://www.googleapis.com/auth/spreadsheets"]
)

# Initialize the Google Sheets API service
service = build('sheets', 'v4', credentials=credentials)

def read_data(range_name):    
    """Read data from a specific range in the spreadsheet."""
    try:
        sheet = service.spreadsheets()
        result = sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=range_name).execute()
        return result.get('values', [])
    except Exception as e:
        print(f"Error reading data: {e}")
        return []

def append_data(range_name, values):
    """Append data to the spreadsheet in the specified range."""
    try:
        sheet = service.spreadsheets()
        body = {'values': values}
        result = sheet.values().append(
            spreadsheetId=SPREADSHEET_ID,
            range=range_name,
            valueInputOption='RAW',
            body=body
        ).execute()
        return result
    except Exception as e:
        print(f"Error appending data: {e}")
        return None

if __name__ == '__main__':
    range_name = 'Sheet1!A1:C2'  # Range to read data
    print("Reading data...")
    data = read_data(range_name)
    print("Data:", data)

    print("Appending data...")
    new_values = [
        ["Name", "Age", "City"],
        ["Alice", 25, "New York"],
        ["Bob", 30, "San Francisco"],
        ["Babar Azam", 30, "Lahore"]
    ]
    append_result = append_data('Sheet1', new_values)  # Append new values
    print("Append Result:", append_result)
