import smtplib, ssl

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "pythonsmtptest31@gmail.com"
    password = "frvm ytud nwps mzee"

    receiver = "gouravgupta1603@gmail.com"
    context = ssl.create_default_context()

    #message = f"Subject: Email_News_App{message}"

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)