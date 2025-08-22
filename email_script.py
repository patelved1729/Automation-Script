import smtplib

email=input("SENDER EMAIL: ")
receiver_email=input("RECEIVER EMAIL: ")

subject=input("SUBJECT: ")
message=input("MESSAGE: ")
text= f"Subject: {subject}\n\n{message}"

server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(email,"omrz tdko fmjt hqsj ")
server.sendmail(email,receiver_email,text)

print("Email has been to sent to "+receiver_email)