import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Only permission to send mail; nothing else.
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
CREDENTIALS_FILE = "/home/josdem/temporal/py-credentials.json"
TOKEN_FILE = "/home/josdem/temporal/token.json"


class GmailClient:
    def __init__(self):
        self.creds = None

    def get_service(self):
        """Authenticate (opening a browser on first run) and return a Gmail service."""
        if os.path.exists(TOKEN_FILE):
            self.creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            self.creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w") as token:
            token.write(self.creds.to_json())

        return build("gmail", "v1", credentials=self.creds)
