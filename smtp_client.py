#!/usr/bin/env python3
"""
SMTP Client - CMPE-148 HW#3
Simple SMTP client to send test emails.
Works with local server (smtp_server.py) or smtp.freesmtpservers.com for testing.
"""

import socket
import sys


def send_email(server_host='127.0.0.1', server_port=2525,
               from_addr='sender@test.com', to_addr='recipient@test.com',
               subject='CMPE-148 SMTP Lab Test', body='This is a test email from the SMTP lab.'):
    """
    Send an email via SMTP using raw socket (no smtplib).
    Demonstrates the SMTP protocol for the Computer Networks course.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10)
        sock.connect((server_host, server_port))

        def recv():
            return sock.recv(4096).decode('utf-8')

        def send(msg):
            sock.send(f"{msg}\r\n".encode('utf-8'))

        # Read greeting
        response = recv()
        if not response.startswith('220'):
            print(f"Unexpected greeting: {response}")
            return False
        print(f"S: {response.strip()}")

        # HELO
        send(f"HELO localhost")
        response = recv()
        print(f"S: {response.strip()}")
        if not response.startswith('250'):
            print("HELO failed")
            return False

        # MAIL FROM
        send(f"MAIL FROM:<{from_addr}>")
        response = recv()
        print(f"S: {response.strip()}")
        if not response.startswith('250'):
            print("MAIL FROM failed")
            return False

        # RCPT TO
        send(f"RCPT TO:<{to_addr}>")
        response = recv()
        print(f"S: {response.strip()}")
        if not response.startswith('250'):
            print("RCPT TO failed")
            return False

        # DATA
        send("DATA")
        response = recv()
        print(f"S: {response.strip()}")
        if not response.startswith('354'):
            print("DATA failed")
            return False

        # Email headers and body
        message = f"From: {from_addr}\r\n"
        message += f"To: {to_addr}\r\n"
        message += f"Subject: {subject}\r\n"
        message += "\r\n"
        message += body
        message += "\r\n."

        send(message)
        response = recv()
        print(f"S: {response.strip()}")
        if not response.startswith('250'):
            print("Message send failed")
            return False

        # QUIT
        send("QUIT")
        response = recv()
        print(f"S: {response.strip()}")

        sock.close()
        print("\n*** Email sent successfully! ***")
        return True

    except Exception as e:
        print(f"Error: {e}")
        return False


def main():
    # Default: use local server
    server_host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
    server_port = int(sys.argv[2]) if len(sys.argv) > 2 else 2525

    # For wpoven free server: smtp.freesmtpservers.com, port 25
    if 'freesmtp' in server_host.lower():
        server_port = 25

    print(f"Connecting to SMTP server at {server_host}:{server_port}\n")
    print("=== SMTP Protocol Exchange ===\n")

    success = send_email(
        server_host=server_host,
        server_port=server_port,
        from_addr='william.nguyen01@sjsu.edu',
        to_addr='test@example.com',
        subject='CMPE-148 HW3 SMTP Lab - Test Email',
        body='This email was sent using our custom SMTP client and server for the Computer Networks course.'
    )

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
