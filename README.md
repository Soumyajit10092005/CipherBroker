# CipherBroker

## Video URL: https://youtu.be/JtFa0br8tps

## Overview

CipherBroker is a web-based platform dedicated to delivering accessible, engaging, and high-quality cybersecurity education. Built with modern web technologies, it offers a responsive and visually appealing interface for learners to explore courses, access resources, and engage with cybersecurity content. The platform caters to beginners and experienced professionals alike, covering topics such as Python programming, Bash scripting, C++ for cybersecurity, networking basics, and more. With a focus on user experience, accessibility, and interactivity, CipherBroker aims to empower users to build practical cybersecurity skills.

## Features

CipherBroker integrates several key features to provide a seamless and immersive learning experience:

- **Dynamic Splash Screen**: 
  - Displayed only on the first visit to the homepage (`/` or `/index`) in a browser session, using `sessionStorage` to prevent repeated displays during navigation.
  - Features a glowing logo (`msfvenom.png`) with a pulsating animation and a progress bar that fills from 0% to 100%, fading out smoothly for an engaging entry point.
  - Optimized for mobile devices with adjusted logo size and text scaling.

- **Responsive Navigation Bar**:
  - Built with Bootstrap 5.3.7, the sticky navbar includes links to Home, Contact Us, Sign Up, and a Courses dropdown (Python, Bash Scripting, C++ for Cybersecurity, Networking Basics, Learning Resources).
  - A search bar redirects to a `/search` endpoint with encoded query parameters for content discovery.
  - Collapses into a hamburger menu on mobile devices for accessibility.

- **Secure Signup and OTP Verification**:
  - A modal-based signup form collects email and password, followed by an OTP sent to the user’s email.
  - Success and OTP verification modals provide clear feedback, with a loading spinner during asynchronous form submissions to `/signup` and `/verify_otp` endpoints.
  - Conditional CSRF token handling ensures compatibility with or without Flask-WTF.

- **Interactive Carousel**:
  - Showcases five cybersecurity courses with high-quality images (e.g., `python_for_hackers_960px.png`) in a 16:9 aspect ratio, using `object-fit: cover` for responsive scaling.
  - Supports optional captions and call-to-action buttons (currently commented out) for course details and navigation.

- **Content Cards**:
  - Highlights four cybersecurity pioneers (Jeff Moss, Chris Putnam, Kevin Mitnick, Robert Tappan Morris) with quotes and images.
  - Uses a responsive Bootstrap grid layout for consistent display across devices.

- **Sticky Footer**:
  - Stays at the bottom of the viewport using flexbox, ensuring a polished look even with minimal content.
  - Includes social media links (Instagram, Facebook, GitHub) with accessibility attributes (`aria-label`) and a contact email (`cyberwizard2005@gmail.com`).
  - Optimized for mobile devices with reduced padding and font sizes for readability (e.g., on iPhone XR, 414x896px).
  - Features a consistent dark theme with hover effects aligned with the site’s aesthetic.

- **Loading Spinner**:
  - A subtle spinner enhances user feedback during asynchronous operations like form submissions.

- **Learning Resources Page**:
  - Provides downloadable PDF resources (e.g., *The Web Application Hacker's Handbook*, *Black Hat Python*) in a card-based layout with hover effects for interactivity.

## Technologies

- **Frontend**:
  - HTML5, CSS3, JavaScript (ES6) for structure, styling, and interactivity.
  - Bootstrap 5.3.7 for responsive components (navbar, modals, carousel, grid).
  - Bootstrap Icons 1.11.3 for social media and UI elements.

- **Backend Integration**:
  - Flask with `url_for` for managing static files (images, CSS) and handling endpoints (`/signup`, `/verify_otp`, `/search`).
  - Conditional CSRF protection for form submissions.

- **External Dependencies**:
  - Bootstrap CSS/JS and Bootstrap Icons hosted via CDN.

## Setup Instructions

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Soumyajit10092005/CipherBroker.git
   cd CipherBroker
   ```

2. **Install Dependencies**:
   - Ensure Python 3.11+ and Flask are installed:
     ```bash
     pip install flask
     ```
   - Optionally, install Flask-WTF for CSRF protection:
     ```bash
     pip install flask-wtf
     ```

3. **Set Up Static Files**:
   - Place images (`msfvenom.png`, `python_for_hackers_960px.png`, `jeff`, `kevin.jpeg`, etc.) in `static/images/`.
   - Place custom CSS (`style.css`, `style_con.css`) in `static/css/`.
   - Ensure PDF resources (e.g., `web_app_hackers_handbook.pdf`) are in `static/books/` for the Learning Resources page.

4. **Configure Flask Backend**:
   - Create or update `app.py` with routes for `/`, `/index`, `/contactus`, `/signup`, `/verify_otp`, `/search`, and course pages (`/python`, `/bash`, `/cpp`, `/networking`, `/learning_resources`).
   - Example `app.py` snippet for CSRF protection (optional):
     ```python
     from flask import Flask, render_template, session, redirect, url_for
     from flask_wtf import CSRFProtect

     app = Flask(__name__)
     app.config['SECRET_KEY'] = 'your-secret-key'
     csrf = CSRFProtect(app)

     @app.route('/')
     @app.route('/index')
     def index():
         return render_template('index.html', message_html=session.pop('message_html', None))

     if __name__ == '__main__':
         app.run(debug=True)
     ```

5. **Run the Application**:
   ```bash
   python app.py
   ```
   - Access the site at `http://localhost:5000`.

## File Structure

```
CipherBroker/
├── app.py
├── templates/
│   ├── index.html
│   ├── contactus.html
│   ├── learning_resources.html
│   ├── python.html
│   ├── bash.html
│   ├── cpp.html
│   ├── networking.html
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── style_con.css
│   ├── images/
│   │   ├── msfvenom.png
│   │   ├── python_for_hackers_960px.png
│   │   ├── jeff
│   │   ├── kevin.jpeg
│   │   ├── ...
│   ├── books/
│   │   ├── web_app_hackers_handbook.pdf
│   │   ├── black_hat_python.pdf
│   │   ├── ...
└── README.md
```

## Usage

- **Splash Screen**: On first visit to `http://localhost:5000/` or `/index`, the splash screen displays a loading animation, transitioning to the main content after completion. It does not reappear during navigation within the session.
- **Navigation**: Use the navbar to access Home, Contact Us, Sign Up, or Courses. The search bar redirects to `/search?q=<query>` for content exploration.
- **Signup Process**: Enter email and password in the signup modal, receive an OTP via email, and verify it in the OTP modal to complete registration.
- **Content Exploration**: Browse the carousel for course highlights, read about cybersecurity pioneers in content cards, or access downloadable resources on the Learning Resources page.
- **Contact Us**: Submit inquiries via the contact form, selecting a concern category and membership status.

## Contributing

Contributions are welcome to enhance CipherBroker’s functionality and user experience. To contribute:

1. Fork the repository.
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make changes, ensuring responsiveness and compatibility with Bootstrap 5.3.7 and the existing design.
4. Test thoroughly across devices (e.g., desktop, iPhone XR 414x896px).
5. Submit a pull request with a detailed description of your changes.

Please adhere to the project’s coding style and ensure accessibility (e.g., `aria-label` attributes, semantic HTML).

## License

© 2025 CipherBroker. All rights reserved.

## Acknowledgments

- **ChatGPT**: For designing the initial splash screen with its pulsating logo and progress bar, creating an engaging first impression for users.
- **Grok AI**: For improving the signup feature, including conditional CSRF handling and enhanced user feedback during OTP verification.