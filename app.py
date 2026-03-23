from flask import Flask, render_template, request, send_file
import pymysql
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

# MySQL Connection
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='yourpassword',
        database='cert_db'
    )

def generate_certificate(name, course):
    file_path = f"cert_{name}.pdf"
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph("Certificate of Completion", styles['Title']))
    content.append(Spacer(1, 20))
    content.append(Paragraph(f"This certifies that <b>{name}</b>", styles['Normal']))
    content.append(Spacer(1, 10))
    content.append(Paragraph(f"has successfully completed <b>{course}</b>", styles['Normal']))

    doc.build(content)
    return file_path

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
        (name, email, course)
    )
    conn.commit()
    conn.close()

    file_path = generate_certificate(name, course)
    return send_file(file_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
