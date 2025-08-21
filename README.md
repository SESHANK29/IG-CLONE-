IG-CLONE — Instagram-like App (Dark Theme)
A responsive, dark theme Instagram style web app with animated UI elements and essential social features. Built for learning and demos.
________________________________________
📌 Overview
This project mimics the look and feel of Instagram’s UI in dark mode. It includes Signup, Login, and a Home Feed with responsive layout, animated interactions (hover/click), and a modern visual style.
Note: Replace any placeholders (🔧) with your actual details.
________________________________________
✨ Features
•	Dark theme UI similar to Instagram (colors, layout, interactions)
•	Authentication: Signup, Login, Logout
•	Redirect to Home page after signup/login; navigate to Login on logout
•	Home feed with posts (image, caption, like, comment, save)
•	Animated buttons (hover scale, ripple, like animation)
•	Responsive layout for mobile, tablet, desktop
•	Profile preview and suggestions sidebar (optional)
•	Sticky top navigation bar with icons (Home, Messages, Explore, Notifications, Profile)
________________________________________
🧰 Tech Stack
•	Backend: Django (🔧 version)
•	Database: SQLite (dev) / (🔧 Postgres/MySQL for prod)
•	Frontend: HTML, CSS (🔧 Tailwind/Bootstrap/Vanilla), JavaScript
•	Auth: Django auth (email/username), sessions
•	Icons: SVGs / Font Awesome (optional)
________________________________________
📁 Project Structure (example)
IG-CLONE/
├─ manage.py
├─ requirements.txt
├─ .env.example
├─ README.md
├─ / insta        # your Django app(s)
│  ├─ migrations/
│  ├─ templates/
│  │  ├─ base.html
│  │  ├─ signup.html
│  │  ├─ login.html
│  │  └─ home.html
│  ├─ static/
│  │  ├─ css/
│  │  └─ js/
│  ├─ views.py
│  ├─ urls.py
│  └─ models.py
└─ project_name/
   ├─ settings.py
   ├─ urls.py
   └─ wsgi.py
________________________________________
⚙️ Prerequisites
•	Python 3.10+
•	Git
•	(Optional) Virtual environment tool: venv
________________________________________
🚀 Setup & Run (Local)
1.	Clone the repository
git clone https://github.com/SESHANK29/IG-CLONE.git
cd IG-CLONE

2. **Create & activate a virtual environment**
   ```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
3.	Install dependencies
pip install -r requirements.txt

4. **Environment variables**
   Create a `.env` file (copy from `.env.example`):
   ```env
SECRET_KEY=🔧your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=sqlite:///db.sqlite3
Make sure .env is not committed. Keep secrets out of Git.
5.	Run migrations
python manage.py migrate

6. **Create a superuser (admin)**
   ```bash
python manage.py createsuperuser
7.	Start the development server
python manage.py runserver
   Visit `http://127.0.0.1:8000/`

---

## 🔑 Authentication Flow
- **Signup →** on success, redirect to **Home** (`/`)
- **Login →** on success, redirect to **Home** (`/`)
- **Logout →** redirect to **Login** (`/login/`)

> Ensure your `LOGIN_REDIRECT_URL`, `LOGOUT_REDIRECT_URL` are set in `settings.py`.

```python
# settings.py
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/login/"
________________________________________
🖼️ Screenshots:
 

 
 
 

________________________________________
🧪 Tests (optional)
python manage.py test
________________________________________
📦 Deployment (notes)
•	Collect static files: python manage.py collectstatic
•	Use gunicorn/uvicorn + Nginx for production (or Django on a PaaS like Render/Heroku)
•	Switch to Postgres and set DEBUG=False, ALLOWED_HOSTS properly
________________________________________
🗺️ Roadmap / TODO
•	- [ ] Phase 1: Basic Authentication (Signup, Login, Logout)
•	- [ ] Phase 2: Home Feed with posts (upload, view, like, comment)
•	- [ ] Phase 3: Profile Page (bio, profile picture, posts grid)
•	- [ ] Phase 4: Explore/Search functionality
•	- [ ] Phase 5: Notifications & Messaging (basic chat)
•	- [ ] Phase 6: Improve UI with animations and responsive design
•	- [ ] Phase 7: Deployment to production (Heroku/Render)
________________________________________
🤝 Contributing
1.	Fork the repo & create your feature branch: git checkout -b feature/awesome
2.	Commit your changes: git commit -m "feat: add awesome"
3.	Push to the branch: git push origin feature/awesome
4.	Open a Pull Request
________________________________________
🧾 License
🔧 Choose a license (MIT/Apache-2.0). If unsure, keep it unlicensed for now.
________________________________________
🙏 Acknowledgements
•	Instagram UI as design inspiration
•	Django documentation & open-source community
________________________________________
📣 Contact
Author: Seshank Badisa (🔧 update if needed)
GitHub: https://github.com/SESHANK29
Project: https://github.com/SESHANK29/IG-CLONE

