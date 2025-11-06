import yagmail


yag = yagmail.SMTP(user="rahulpandit07.it@gmail.com", password="iywqogztotjpmnnz")


with open('recipients.txt', 'r') as f:
    receivers = [line.strip() for line in f if line.strip()]  # removes blank lines and spaces

print("📧 Receivers:", receivers)


yag.send(
    to=receivers,
    subject="Application for entry level Python developer role",
    contents='''Hi ,
I hope you are doing well.

My name is Rahul Pandit, and I am a recent BCA graduate passionate about building scalable web applications.
I am currently seeking entry-level roles such as Software Engineer, Backend Developer, or Full-Stack Developer, Python Developer.

I have hands-on experience in:

Backend: Python, Django, REST APIs
Frontend: HTML, CSS, JavaScript, ReactJS
Database: SQL, SQLite
Other Skills: Git, DSA, OOP
I have built a few projects that showcase my skills. I am eager to apply my knowledge and grow while contributing to a dynamic team.

Please find my resume attached for your reference.
I would be grateful if you could consider me for any suitable opportunity.

Looking forward to hearing from you.

Thanks & Regards,
Rahul Pandit

📧 rahulpandit07.it@gmail.com
📱 8927453203
🔗 LinkedIn Profile Link :  https://www.linkedin.com/in/rahul-pandit-abc123/
🔗 GitHub Profile Link : https://github.com/Dev-Rahul07
'''
)

print("✅ Mail sent successfully to all recipients!")
