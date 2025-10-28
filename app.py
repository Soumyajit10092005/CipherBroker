from flask import Flask, render_template, redirect, url_for, request, session, jsonify, flash
import mysql.connector
import re
import smtplib
import random
import ssl
import time
from email.message import EmailMessage

app = Flask(__name__)
app.secret_key = 'I_am_a_secret_key'

EMAIL_ADDRESS = 'greyhat648@gmail.com'
APP_PASSWORD = 'rqfk rysx axlf iqgs'

conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="",
    database="cipherbroker"
)

# Valid email pattern
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@(?:gmail|yahoo|outlook|hotmail|rediffmail|aol|protonmail|webmail|gmx)\.(com|in|org|net)$'
    return re.fullmatch(pattern, email.lower())

# Send OTP email
def send_otp(email, otp):
    msg = EmailMessage()
    msg.set_content(f'Your OTP is: {otp}')
    msg['Subject'] = 'OTP Verification'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = email

    context = ssl.create_default_context()
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
            smtp.login(EMAIL_ADDRESS, APP_PASSWORD)
            smtp.send_message(msg)
    except Exception as e:
        print(f"[!] Email sending failed: {e}")
        raise

@app.route('/')
@app.route('/index')
def index():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('index.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/python')
def python():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('python.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/bash')
def bash():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('bash.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/cpp')
def cpp():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('cpp.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/networking')
def networking():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('networking.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/learning_resources')
def learning_resources():
    show_otp_modal = session.pop('show_otp_modal', False)
    return render_template('learning_resources.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

@app.route('/signup', methods=['POST'])
def signup():
    email = request.form.get('signup_email', '').strip().lower()
    password = request.form.get('signup_password', '').strip()
    page = request.form.get('next_page', 'index')

    if not email or not password:
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> Email and password required.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': 'Email and password required.'}), 400

    if not is_valid_email(email):
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> Invalid email format.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': 'Invalid email format.'}), 400

    if len(password) < 6:
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> Password must be at least 6 characters.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': 'Password must be at least 6 characters.'}), 400

    session['pending_email'] = email
    session['pending_password'] = password
    otp = str(random.randint(100000, 999999))
    session['otp'] = otp
    session['otp_timestamp'] = time.time()
    session['show_otp_modal'] = True

    try:
        send_otp(email, otp)
        session['message_html'] = '''
            <div class="alert alert-success alert-dismissible fade show" role="alert">
                <strong>OTP Sent!</strong> Please check your email for the OTP.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'otp_sent'})
    except Exception as e:
        session['message_html'] = f'''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> Failed to send OTP: {str(e)}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': f'Failed to send OTP: {str(e)}'}), 500

@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    user_otp = request.form.get('otp')
    correct_otp = session.get('otp')
    timestamp = session.get('otp_timestamp')

    if not correct_otp or not timestamp:
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> No OTP session found.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': 'No OTP session found.'}), 400

    if time.time() - timestamp > 60:
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> OTP expired. Please try signing up again.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        session.pop('otp', None)
        session.pop('otp_timestamp', None)
        session.pop('pending_email', None)
        session.pop('pending_password', None)
        return jsonify({'status': 'error', 'message': 'OTP expired. Please try signing up again.'}), 400

    if user_otp != correct_otp:
        session['show_otp_modal'] = True
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> Incorrect OTP. Please try again.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': 'Incorrect OTP. Please try again.'}), 400

    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO signup (email, password) VALUES (%s, %s)",
            (session['pending_email'], session['pending_password'])
        )
        conn.commit()
        session.pop('otp', None)
        session.pop('otp_timestamp', None)
        session.pop('pending_email', None)
        session.pop('pending_password', None)
        session['message_html'] = '''
            <div class="alert alert-success alert-dismissible fade show" role="alert">
                <strong>Success!</strong> Signup complete! You can now log in.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'success'})
    except Exception as e:
        session['message_html'] = f'''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> {str(e)}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/contactus', methods=['GET', 'POST'])
def contactus():
    show_otp_modal = session.pop('show_otp_modal', False)
    if request.method == 'GET':
        return render_template('contactus.html', message_html=session.pop('message_html', None), show_otp_modal=show_otp_modal)

    email = request.form.get('email', '').lower()
    concern = request.form.get('concern')
    membership = request.form.get('membership')
    message = request.form.get('message')

    if not is_valid_email(email):
        session['message_html'] = '''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Invalid Email!</strong> Please enter a valid email address.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
        return redirect(url_for('contactus'))

    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO user_concerns (Email, Concerns, Membership, Message) VALUES (%s, %s, %s, %s)",
            (email, concern, membership, message)
        )
        conn.commit()
        session['message_html'] = '''
            <div class="alert alert-success alert-dismissible fade show" role="alert">
                <strong>Success!</strong> Your message has been submitted.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''
    except Exception as e:
        session['message_html'] = f'''
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
                <strong>Error!</strong> {str(e)}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        '''

    return redirect(url_for('contactus'))





if __name__ == '__main__':
    app.run(debug=True)