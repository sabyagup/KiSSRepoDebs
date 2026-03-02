import os
import argparse
from googleapiclient.discovery import build
from google.oauth2 import service_account
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/drive']
SERVICE_ACCOUNT_FILE = 'service_account.json'

def authenticate():
    creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    return creds

def upload_photo(file_path):
    creds = authenticate()
    service = build('drive', 'v3', credentials=creds)

    file_metadata = {
        'name' : "Demonstration",
        'parents' : [PARENT_FOLDER_ID]
    }

    file = service.files().create(
        body=file_metadata,
        media_body=file_path
    ).execute()

'''
def upload_parquet(file_path):
    """Uploads a Parquet file to Google Drive."""
    creds = authenticate()
    service = build('drive', 'v3', credentials=creds)

    file_metadata = {
        'name': file_path.split("\\")[-1],  # Extract filename from path
        'parents': [PARENT_FOLDER_ID]
    }

    media = MediaFileUpload(file_path, mimetype='application/octet-stream')  # Parquet file MIME type
    file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields='id'
    ).execute()

    print(f"File uploaded successfully. File ID: {file.get('id')}")
'''

def upload_parquet(file_path, FOLDER_ID):
    """Uploads a Parquet file to Google Drive using resumable upload."""
    creds = authenticate()
    service = build('drive', 'v3', credentials=creds)

    file_metadata = {
        'name': file_path.split("/")[-1],  # Extract filename from path
        'parents': [FOLDER_ID]
    }

    media = MediaFileUpload(file_path, mimetype='application/octet-stream', resumable=True)

    request = service.files().create(
        body=file_metadata,
        media_body=media,
        fields='id'
    )

    response = None
    while response is None:
        try:
            status, response = request.next_chunk()
            if status:
                print(f"Uploaded {int(status.progress() * 100)}%")
        except Exception as e:
            print(f"Error occurred: {e}")
            break

    if response:
        print(f"File uploaded successfully. File ID: {response.get('id')}")
        
def upload_pdf(file_path, FOLDER_ID):
    creds = authenticate()
    service = build('drive', 'v3', credentials=creds)

    file_metadata = {
        'name': file_path.split("/")[-1],  # Extract filename from path
        'parents': [FOLDER_ID]
    }

    media = MediaFileUpload(file_path, mimetype='application/octet-stream', resumable=True)

    request = service.files().create(
        body=file_metadata,
        media_body=media,
        fields='id'
    )

    response = None
    while response is None:
        try:
            status, response = request.next_chunk()
            if status:
                print(f"Uploaded {int(status.progress() * 100)}%")
        except Exception as e:
            print(f"Error occurred: {e}")
            break

    if response:
        print(f"File uploaded successfully. File ID: {response.get('id')}")

def create_folder(name, FOLDER_ID):
  """Create a folder and prints the folder ID
  Returns : Folder Id

  Load pre-authorized user credentials from the environment.
  TODO(developer) - See https://developers.google.com/identity
  for guides on implementing OAuth2 for the application.
  """
  creds = authenticate()

  try:
    # create drive api client
    service = build("drive", "v3", credentials=creds)
    file_metadata = {
        "name": name,
        "mimeType": "application/vnd.google-apps.folder",
        "parents": [FOLDER_ID]
    }

    # pylint: disable=maybe-no-member
    file = service.files().create(body=file_metadata, fields="id").execute()
    print(f'Folder ID: "{file.get("id")}".')
    return file.get("id")

  except HttpError as error:
    print(f"An error occurred: {error}")
    return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run FaasCache Simulation')
    parser.add_argument("--name", type=str, required=False)
    args = parser.parse_args()
    PARENT_FOLDER_ID = "1UGtT9Jt1YqhmQpeYSlBICsmUdrCwCefi"
    PLOT_FOLDER_ID = create_folder(args.name, "1tRDhfttPcDzjtn8lOURRdloRgOurIhGw")
    DATA_FOLDER_ID = create_folder(args.name, "19o8TyZJSijF83cw5ACPLg_9Z9rXIdfWi")
    data_path = "./plots/Data/"
    files = [file for file in os.listdir(data_path) if os.path.isfile(os.path.join(data_path, file))]
    for i in files:
        upload_parquet(os.path.join(data_path, i), DATA_FOLDER_ID)
    plot_path = "./plots/"
    files = [file for file in os.listdir(plot_path) if os.path.isfile(os.path.join(plot_path, file))]
    for i in files:
        upload_pdf(os.path.join(plot_path, i), PLOT_FOLDER_ID)