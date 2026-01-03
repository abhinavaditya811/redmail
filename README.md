# Gmail Mark All as Read - Complete Setup Guide

This guide will walk you through setting up and running a Python script that marks all your Gmail emails as read using the Gmail API.

## Prerequisites

- Python 3.6 or higher installed on your computer
- A Google account with Gmail
- Basic familiarity with command line/terminal

## Step 1: Install Required Python Packages

Open your terminal/command prompt and run:

```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

## Step 2: Set Up Google Cloud Project and Enable Gmail API

### 2.1 Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown (top left, next to "Google Cloud")
3. Click "New Project"
4. Enter a project name (e.g., "Gmail Mark Read Script")
5. Click "Create"
6. Select your new project from the dropdown

### 2.2 Enable the Gmail API

1. In the left sidebar, go to **"APIs & Services"** → **"Library"**
2. Search for **"Gmail API"**
3. Click on **"Gmail API"** from the results
4. Click **"Enable"**

## Step 3: Create OAuth 2.0 Credentials

### 3.1 Configure OAuth Consent Screen

1. Go to **"APIs & Services"** → **"OAuth consent screen"**
2. Choose **"External"** user type
3. Click **"Create"**
4. Fill in the required fields:
   - **App name**: "Gmail Mark Read Script" (or any name you prefer)
   - **User support email**: Your email address
   - **Developer contact information**: Your email address
5. Click **"Save and Continue"**
6. On the **"Scopes"** page, click **"Save and Continue"** (no changes needed)
7. On the **"Test users"** page:
   - Click **"Add users"**
   - Add your Gmail address (the one you want to mark emails as read for)
   - Click **"Save and Continue"**
8. Review and click **"Back to Dashboard"**

### 3.2 Create OAuth 2.0 Client ID

1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"Create Credentials"** → **"OAuth 2.0 Client ID"**
3. Choose **"Desktop application"** as the application type
4. Enter a name (e.g., "Gmail Mark Read Desktop Client")
5. Click **"Create"**
6. A dialog will appear with your credentials - click **"Download JSON"**
7. Save the file as **`credentials.json`** in the folder where you'll put your script

### 3.3 Add Authorized Redirect URIs (if needed)

If you encounter redirect URI errors later:
1. Click on your OAuth 2.0 Client ID in the credentials list
2. In the **"Authorized redirect URIs"** section, add:
   - `http://localhost:8080/`
   - `http://127.0.0.1:8080/`
   - `http://localhost:58340/`
   - `http://127.0.0.1:58340/`
3. Click **"Save"**

## Step 4: Download and Set Up the Script

1. Create a new folder for your project (e.g., `gmail-mark-read`)
2. Save the Python script as `mark_gmail_read.py` in this folder
3. Place your downloaded `credentials.json` file in the same folder

Your folder structure should look like:
```
gmail-mark-read/
├── mark_gmail_read.py
└── credentials.json
```

## Step 5: Run the Script

1. Open terminal/command prompt
2. Navigate to your project folder:
   ```bash
   cd path/to/gmail-mark-read
   ```
3. Run the script:
   ```bash
   python mark_gmail_read.py
   ```

## Step 6: First-Time Authentication

When you run the script for the first time:

1. **Browser opens automatically**: The script will open your default browser
2. **Sign in to Google**: Use the Gmail account you want to mark emails as read for
3. **Grant permissions**: You'll see a screen asking for permission to modify your Gmail
4. **Click "Allow"** or **"Continue"**
5. **Success message**: You should see "The authentication flow has completed"
6. **Return to terminal**: The script will continue running

## Step 7: Script Execution

The script will:

1. **Authenticate** (using saved credentials after first run)
2. **Count unread emails**: Show you how many unread emails were found
3. **Ask for confirmation**: Prompt before marking emails as read
4. **Process emails**: Mark emails as read in batches
5. **Show progress**: Display progress as it works
6. **Complete**: Show total number of emails marked as read

Example output:
```
Gmail Mark All as Read Script
===================================
✓ Authentication successful!

Fetching unread messages...
Found 1,247 unread messages.

Do you want to mark all 1,247 messages as read? (y/N): y

Marking messages as read...
Marked 1000 threads as read...
Marked 1247 threads as read...

✓ Successfully marked 1247 messages as read!
```

## Step 8: Future Runs

After the first successful authentication:

1. The script creates a `token.pickle` file with saved credentials
2. Future runs will authenticate automatically (no browser needed)
3. Simply run: `python mark_gmail_read.py`

## Troubleshooting

### Common Issues and Solutions

#### 1. "redirect_uri_mismatch" Error
- **Problem**: OAuth redirect URIs don't match
- **Solution**: Add the redirect URIs mentioned in Step 3.3

#### 2. "Access blocked: app hasn't completed verification"
- **Problem**: Your email isn't added as a test user
- **Solution**: Add your email address in OAuth consent screen → Test users

#### 3. "ModuleNotFoundError"
- **Problem**: Required packages not installed
- **Solution**: Run the pip install command from Step 1

#### 4. "credentials.json not found"
- **Problem**: Credentials file missing or in wrong location
- **Solution**: Ensure `credentials.json` is in the same folder as the script

#### 5. Token expires or becomes invalid
- **Problem**: Saved authentication expires
- **Solution**: Delete `token.pickle` file and run script again to re-authenticate

### Rate Limiting

If you have a very large number of emails (50,000+), the script includes:
- Batch processing to handle large volumes
- Automatic delays to respect API rate limits
- Progress reporting so you can monitor execution

## Security Notes

- **Keep credentials.json private**: Don't share this file
- **Keep token.pickle private**: Contains your access tokens
- **Limited permissions**: Script only has permission to modify Gmail (mark as read)
- **Local execution**: Everything runs on your computer, no data sent to third parties

## Optional Customizations

### Mark specific labels only
To mark only emails in specific folders (like Inbox):

```python
# In the main() function, replace this line:
message_ids = get_unread_message_ids(service)

# With this:
message_ids = get_unread_message_ids(service, query='label:INBOX is:unread')
```

### Limit number of emails processed
To mark only the first 1000 unread emails:

```python
message_ids = get_unread_message_ids(service, max_results=1000)
```

## Files Created by the Script

After running, you'll have these files:
```
gmail-mark-read/
├── mark_gmail_read.py    # Your script
├── credentials.json      # OAuth credentials (keep private)
└── token.pickle         # Saved authentication tokens (created automatically)
```

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Ensure all steps were followed correctly
3. Verify your Google Cloud project settings
4. Make sure the Gmail API is enabled
5. Confirm your email is added as a test user

That's it! Your Gmail inbox should now have all emails marked as read.