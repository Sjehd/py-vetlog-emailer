import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from vetlog_emailer.shared.config import get_settings

# Only permission to send mail; nothing else.
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


class GmailClient:
    def __init__(self):
        self.settings = get_settings()
        self.creds = None

    def get_service(self):
        """Authenticate (opening a browser on first run) and return a Gmail service."""
        if os.path.exists(self.settings.TOKEN_PATH):
            self.creds = Credentials.from_authorized_user_file(
                self.settings.TOKEN_PATH, SCOPES
            )

        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                self.settings.CREDENTIALS_PATH, SCOPES
            )
            self.creds = flow.run_local_server(port=0)
        with open(self.settings.TOKEN_PATH, "w") as token:
            token.write(self.creds.to_json())

        return build("gmail", "v1", credentials=self.creds)
