# Email Marketing Automation

This Python script provides a simple solution for automating email marketing campaigns. It allows users to send bulk emails to a list of recipients from a CSV file, customizing the subject and body of the message.

## Features

- **Bulk Email Sending**: Send emails to multiple recipients listed in a CSV file.
- **Customizable Content**: Easily set the subject and body of your marketing emails.
- **Secure Connection**: Uses SSL for secure email transmission.

## Setup and Usage

1.  **Prerequisites**:
    *   Python 3.x installed.
    *   An email account (e.g., Gmail) with "Less secure app access" enabled or an app password generated if 2-factor authentication is on.

2.  **Installation**:
    ```bash
    pip install email
    ```

3.  **Prepare your CSV file**:
    Create a CSV file (e.g., `recipients.csv`) where each line contains a single email address of a recipient.

    ```csv
    email1@example.com
    email2@example.com
    ...
    ```

4.  **Run the script**:
    ```bash
    python main.py
    ```
    The script will prompt you for your sender email, password, email subject, body, and the path to your CSV file.

## Disclaimer

This script is for educational and personal use. Be mindful of email sending limits and spam policies of your email provider. Use responsibly.
