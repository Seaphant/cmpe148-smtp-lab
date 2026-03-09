# CMPE-148 HW#3 - SMTP Lab

Complete SMTP server and client implementation for the Computer Networks I course.

## Files

- **smtp_server.py** - SMTP server that receives and stores emails
- **smtp_client.py** - SMTP client that sends emails (raw socket, no smtplib)
- **view_received.py** - Display received emails for screenshot proof

## Quick Start

### 1. Run the SMTP Server

In Terminal 1:
```bash
cd cmpe148-smtp-lab
python3 smtp_server.py
```

Server listens on `127.0.0.1:2525` (port 2525 to avoid needing root).

### 2. Send a Test Email

In Terminal 2:
```bash
cd cmpe148-smtp-lab
python3 smtp_client.py
```

### 3. View Received Email (for screenshot)

```bash
python3 view_received.py
```

## Screenshots for Word Doc

Take these screenshots for your submission:

1. **Server running** - Terminal showing `SMTP Server listening on 127.0.0.1:2525` and "Connection from..."
2. **Client sending** - Terminal showing the SMTP protocol exchange and "Email sent successfully!"
3. **Email received** - Output of `python3 view_received.py` showing the received email

Paste all three into a Word document.

## Alternative: Use Free SMTP Server for Testing

To send to [smtp.freesmtpservers.com](https://www.wpoven.com/tools/free-smtp-server-for-testing):

```bash
python3 smtp_client.py smtp.freesmtpservers.com 25
```

Then go to https://www.wpoven.com/tools/free-smtp-server-for-testing and enter the recipient address to view the received email. Screenshot that inbox.

## GitHub Submission

1. Create a new repo on GitHub
2. Push this folder:
   ```bash
   git init
   git add .
   git commit -m "CMPE-148 HW3 SMTP Lab - complete server code"
   git remote add origin https://github.com/YOUR_USERNAME/cmpe148-smtp-lab.git
   git push -u origin main
   ```

## Requirements

Python 3.6+ (stdlib only, no pip packages)
