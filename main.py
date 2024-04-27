
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import csv

def send_email(sender_email, sender_password, receiver_email, subject, body):
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        print(f"Email sent successfully to {receiver_email}")
    except Exception as e:
        print(f"Failed to send email to {receiver_email}: {e}")

def main():
    sender_email = input("Enter your email: ")
    sender_password = input("Enter your email password (or app password): ")
    subject = input("Enter email subject: ")
    body = input("Enter email body: ")
    csv_file = input("Enter path to CSV file with recipient emails: ")

    with open(csv_file, mode='r') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            if row:
                receiver_email = row[0].strip()
                send_email(sender_email, sender_password, receiver_email, subject, body)

if __name__ == "__main__":
    main()
