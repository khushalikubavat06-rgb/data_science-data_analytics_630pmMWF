# send email via smtp
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart # for image
from email.mime.base import MIMEBase # for attachment of file 
from email import encoders

# set a email for receier or sender information
sender_email='khushalikubavat06@gmail.com'

# reciver email
reciver_email='vaidehimodi46@gmail.com'

# set app password
app_password=""

# create a email services to send email
message=MIMEMultipart()
message['From']=sender_email
message['To']=reciver_email
message['Subject']="Test Email from python"

# send email text message
print("Enter your details to send email")
name=input("Enter your name: ")
email=input("Enter your email: ")
mobile=input("Enter your mobile number: ")
msg=input("Enter your message: ")
body="Hello \n" + "customer name: " + name + "\n" + "customer email: " + email + "\n" + "customer mobile number: " + mobile + "\n" + "customer message: " + msg

file_path='khushali.jpg'
# use an exception handling to send email
try:
    # connect email via gmail server 
    with open(file_path,'rb') as attachment:
        part=MIMEBase('application','octet-stream')
        part.set_payload(attachment.read())
        encoders.encode_base64(part)

        # attachment formate read in web
        part.add_header('Content-Disposition',f'attachment; filename={file_path}')
        message.attach(part)
    server=smtplib.SMTP('smtp.gmail.com',587)
    server.starttls()
    server.login(sender_email,app_password)
    # send email here 
    server.sendmail(sender_email,reciver_email,message.as_string())

    # print success message if email sent successfully 
    print("Email sent successfully")
except Exception as e:
    print("Error: unable to send email")
    print(e)

finally:
    server.quit()