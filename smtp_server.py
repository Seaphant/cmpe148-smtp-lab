#!/usr/bin/env python3
"""
SMTP Server Implementation - CMPE-148 HW#3
A simple SMTP server that receives and stores email messages.
Uses port 2525 by default (avoids requiring root for port 25).
"""

import socket
import threading
import re
import os
from datetime import datetime
from email.parser import Parser


class SMTPServer:
    """Simple SMTP server implementing core SMTP protocol commands."""

    def __init__(self, host='0.0.0.0', port=2525, maildir='received_emails'):
        self.host = host
        self.port = port
        self.maildir = maildir
        self.server_socket = None
        os.makedirs(maildir, exist_ok=True)

    def _send_response(self, conn, code, message):
        """Send SMTP response to client."""
        response = f"{code} {message}\r\n"
        conn.send(response.encode('utf-8'))

    def _handle_client(self, conn, addr):
        """Handle a single SMTP client connection."""
        try:
            self._send_response(conn, 220, "localhost SMTP Server Ready")

            sender = None
            recipients = []
            data_buffer = []
            in_data = False

            while True:
                try:
                    data = conn.recv(4096).decode('utf-8', errors='ignore')
                    if not data:
                        break

                    for line in data.split('\r\n'):
                        if not line.strip() and in_data:
                            # Empty line in DATA - end of headers or body
                            pass

                        if in_data:
                            if line.strip() == '.':
                                # End of DATA
                                in_data = False
                                raw_email = '\r\n'.join(data_buffer)
                                self._save_email(sender, recipients, raw_email)
                                self._send_response(conn, 250, "OK Message accepted")
                                sender = None
                                recipients = []
                                data_buffer = []
                            else:
                                if line.startswith('..'):
                                    line = line[1:]
                                data_buffer.append(line)
                        else:
                            line_upper = line.upper().strip()
                            if line_upper.startswith('HELO') or line_upper.startswith('EHLO'):
                                self._send_response(conn, 250, "localhost Hello")
                            elif line_upper.startswith('MAIL FROM:'):
                                match = re.search(r'MAIL FROM:\s*<?([^>]*)>?', line, re.IGNORECASE)
                                if match:
                                    sender = match.group(1).strip()
                                    self._send_response(conn, 250, "OK")
                                else:
                                    self._send_response(conn, 501, "Syntax error in parameters")
                            elif line_upper.startswith('RCPT TO:'):
                                match = re.search(r'RCPT TO:\s*<?([^>]*)>?', line, re.IGNORECASE)
                                if match:
                                    recipients.append(match.group(1).strip())
                                    self._send_response(conn, 250, "OK")
                                else:
                                    self._send_response(conn, 501, "Syntax error")
                            elif line_upper == 'DATA':
                                if sender and recipients:
                                    self._send_response(conn, 354, "End data with <CR><LF>.<CR><LF>")
                                    in_data = True
                                    data_buffer = []
                                else:
                                    self._send_response(conn, 503, "Need MAIL and RCPT before DATA")
                            elif line_upper == 'QUIT':
                                self._send_response(conn, 221, "localhost closing connection")
                                conn.close()
                                return
                            elif line_upper in ('RSET', 'NOOP'):
                                sender = None
                                recipients = []
                                data_buffer = []
                                self._send_response(conn, 250, "OK")
                            elif line_upper.startswith('VRFY') or line_upper.startswith('EXPN'):
                                self._send_response(conn, 252, "Cannot verify user")
                            elif line.strip():
                                self._send_response(conn, 502, "Command not implemented")

                except (ConnectionResetError, BrokenPipeError):
                    break
        except Exception as e:
            print(f"Error handling client {addr}: {e}")
        finally:
            conn.close()

    def _save_email(self, sender, recipients, raw_email):
        """Save received email to mail directory."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{sender or 'unknown'}.eml"
        filename = re.sub(r'[^\w\.@\-]', '_', filename)
        filepath = os.path.join(self.maildir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"From: {sender or 'unknown'}\n")
            f.write(f"To: {', '.join(recipients)}\n")
            f.write(f"Received: {datetime.now().isoformat()}\n")
            f.write("---\n")
            f.write(raw_email)

        print(f"[{datetime.now()}] Email saved: {filepath}")
        return filepath

    def start(self):
        """Start the SMTP server."""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        print(f"SMTP Server listening on {self.host}:{self.port}")
        print(f"Received emails will be saved to: {os.path.abspath(self.maildir)}")
        print("Press Ctrl+C to stop\n")

        try:
            while True:
                conn, addr = self.server_socket.accept()
                print(f"Connection from {addr}")
                thread = threading.Thread(target=self._handle_client, args=(conn, addr))
                thread.daemon = True
                thread.start()
        except KeyboardInterrupt:
            print("\nShutting down server...")
        finally:
            if self.server_socket:
                self.server_socket.close()


if __name__ == '__main__':
    server = SMTPServer(host='127.0.0.1', port=2525)
    server.start()
