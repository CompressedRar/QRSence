import smtplib

from email.message import EmailMessage

def sendEmail(to, message_content):
    smtp_server = smtplib.SMTP('smtp.gmail.com',587)
    smtp_server.starttls()
    smtp_server.login("norzagaraycollegeopcr@gmail.com","trtg hfkd dqet ofau")
    message = EmailMessage()
    message.set_content("Verification Code: " + message_content)
    message['Subject'] = 'Norzagaray College Verification Mail'
    message['From'] = 'norzagaraycollegeopcr@gmail.com'
    message['To'] = to
    smtp_server.send_message(message)
    smtp_server.quit()



sendEmail("qwertythanzip1103@gmail.com", "hehe gumagana na siya")