from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import base64
from email.mime.text import MIMEText
from app import classify_mail
from plyer import notification

def send_notification(subject, priority):
    notification.notify(
        title=f"📩 New {priority} Mail!",
        message=subject,
        timeout=5
    )
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def gmail_auth():
    creds = None
    try:
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    except:
        pass

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    service = build('gmail', 'v1', credentials=creds)
    return service

def read_mails():
    service = gmail_auth()
    results = service.users().messages().list(userId='me', labelIds=['INBOX']).execute()
    messages = results.get('messages', [])

    for msg in messages[:5]:
        txt = service.users().messages().get(userId='me', id=msg['id']).execute()
        snippet = txt['snippet']

        print("Mail:", snippet)
        response = classify_mail(type('Mail', (object,), {'message': snippet})())
        priority = response['Priority']
        print("Priority:", priority)

        if priority == "Important":
            send_notification(snippet, priority)

read_mails()