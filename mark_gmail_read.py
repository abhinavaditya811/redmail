#!/usr/bin/env python3
"""
Gmail Mark All as Read - Python Script
This script uses the Gmail API to mark all unread emails as read.

Prerequisites:
1. Install required packages: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
2. Enable Gmail API in Google Cloud Console
3. Create credentials and download the credentials.json file
4. Place credentials.json in the same directory as this script

Usage:
python mark_gmail_read.py
"""

import os
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Gmail API scope - modify messages
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def authenticate_gmail():
    """Authenticate and return Gmail API service object"""
    creds = None
    
    # Check if token.pickle exists (saved credentials)
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    # If no valid credentials, get new ones
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            try:
                # Try local server method first
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                creds = flow.run_local_server(port=58340)
            except Exception as e:
                print(f"Local server authentication failed: {e}")
                print("Trying console-based authentication...")
                
                # Fallback to console-based authentication
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                creds = flow.run_console()
        
        # Save credentials for next run
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)

def get_unread_message_ids(service, user_id='me', max_results=None):
    """Get all unread message IDs"""
    try:
        message_ids = []
        page_token = None
        
        while True:
            # Search for unread messages
            query = 'is:unread'
            results = service.users().messages().list(
                userId=user_id,
                q=query,
                pageToken=page_token,
                maxResults=500 if max_results is None else min(500, max_results - len(message_ids))
            ).execute()
            
            messages = results.get('messages', [])
            message_ids.extend([msg['id'] for msg in messages])
            
            print(f"Found {len(message_ids)} unread messages so far...")
            
            # Check if we have more pages and haven't hit our limit
            page_token = results.get('nextPageToken')
            if not page_token or (max_results and len(message_ids) >= max_results):
                break
        
        return message_ids
    
    except HttpError as error:
        print(f'An error occurred while fetching messages: {error}')
        return []

def mark_messages_as_read(service, message_ids, user_id='me', batch_size=1000):
    """Mark messages as read in batches"""
    try:
        total_marked = 0
        
        for i in range(0, len(message_ids), batch_size):
            batch = message_ids[i:i + batch_size]
            
            # Use batchModify to mark multiple messages as read at once
            service.users().messages().batchModify(
                userId=user_id,
                body={
                    'ids': batch,
                    'removeLabelIds': ['UNREAD']
                }
            ).execute()
            
            total_marked += len(batch)
            print(f"Marked {total_marked}/{len(message_ids)} messages as read...")
        
        return total_marked
    
    except HttpError as error:
        print(f'An error occurred while marking messages as read: {error}')
        return 0

def main():
    """Main function to mark all Gmail messages as read"""
    print("Gmail Mark All as Read Script")
    print("=" * 35)
    
    try:
        # Authenticate Gmail API
        print("Authenticating with Gmail API...")
        service = authenticate_gmail()
        print("✓ Authentication successful!")
        
        # Get unread message IDs
        print("\nFetching unread messages...")
        message_ids = get_unread_message_ids(service)
        
        if not message_ids:
            print("No unread messages found!")
            return
        
        print(f"Found {len(message_ids)} unread messages.")
        
        # Confirm before proceeding
        response = input(f"\nDo you want to mark all {len(message_ids)} messages as read? (y/N): ")
        if response.lower() not in ['y', 'yes']:
            print("Operation cancelled.")
            return
        
        # Mark messages as read
        print("\nMarking messages as read...")
        marked_count = mark_messages_as_read(service, message_ids)
        
        print(f"\n✓ Successfully marked {marked_count} messages as read!")
        
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def mark_specific_label_as_read(service, label='INBOX', user_id='me'):
    """Alternative function to mark emails in a specific label as read"""
    try:
        print(f"Marking unread messages in '{label}' as read...")
        
        # Search for unread messages in specific label
        query = f'label:{label} is:unread'
        results = service.users().messages().list(userId=user_id, q=query).execute()
        
        messages = results.get('messages', [])
        if not messages:
            print(f"No unread messages found in '{label}'!")
            return
        
        message_ids = [msg['id'] for msg in messages]
        marked_count = mark_messages_as_read(service, message_ids)
        print(f"✓ Marked {marked_count} messages in '{label}' as read!")
        
    except HttpError as error:
        print(f'An error occurred: {error}')

if __name__ == '__main__':
    main()