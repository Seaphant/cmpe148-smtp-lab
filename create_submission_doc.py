#!/usr/bin/env python3
"""Create the SMTP Lab submission Word document with screenshots."""

from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()
doc.add_heading('CMPE-148 HW#3 - SMTP Lab', 0)
doc.add_paragraph(
    'Screenshots demonstrating the SMTP server receiving an email and the client '
    'successfully sending it.'
)

doc.add_heading('1. SMTP Server Running', level=1)
doc.add_paragraph('The server listens on 127.0.0.1:2525 and accepts connections.')
doc.add_picture('smtp_server_screenshot.png', width=Inches(6.5))

doc.add_heading('2. SMTP Client Sending Email', level=1)
doc.add_paragraph('The client connects and sends an email using the SMTP protocol.')
doc.add_picture('smtp_client_screenshot.png', width=Inches(6.5))

doc.add_heading('3. Received Email', level=1)
doc.add_paragraph('The server stores the received email; output shows delivery confirmation.')
doc.add_picture('smtp_received_email_screenshot.png', width=Inches(6.5))

doc.save('CMPE148_HW3_SMTP_Lab_Submission.docx')
print('Created: CMPE148_HW3_SMTP_Lab_Submission.docx')
