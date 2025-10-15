from flask import Flask, render_template, request
import csv
import datetime
import hashlib

app = Flask(__name__)

# Route to show attendance form
@app.route('/attendance')
def attendance():
    hour = request.args.get('hour')
    date = request.args.get('date')
    return render_template('attendance.html', hour=hour, date=date)

# Route to handle form submission
@app.route('/mark', methods=['POST'])
def mark_attendance():
    email = request.form.get('email')
    password = request.form.get('password')
    hour = request.form.get('hour')
    date = request.form.get('date')

    # Hash the password for security
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    now = datetime.datetime.now().strftime("%H:%M:%S")

    # Save data to CSV
    with open('attendance.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([email, hashed_password, date, hour, now])

    return f"✅ Attendance marked for {email} at {now} for Hour {hour}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)