#!/usr/bin/env python3
"""
View received emails - for screenshot proof of delivery.
Run this after receiving emails with the SMTP server.
"""

import os
import sys

MAILDIR = 'received_emails'


def main():
    if not os.path.isdir(MAILDIR):
        print(f"No {MAILDIR} directory found. Run the server and send an email first.")
        sys.exit(1)

    files = sorted([f for f in os.listdir(MAILDIR) if f.endswith('.eml')], reverse=True)
    if not files:
        print(f"No emails in {MAILDIR}. Send an email to the server first.")
        sys.exit(1)

    print("=" * 60)
    print("RECEIVED EMAILS (for screenshot)")
    print("=" * 60)

    for f in files:
        path = os.path.join(MAILDIR, f)
        with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()
        print(f"\n--- {f} ---\n")
        print(content)
        print("\n" + "=" * 60)


if __name__ == '__main__':
    main()
