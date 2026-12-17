# SocialHub — Mini Social Media Platform

A beginner-friendly Django social app with profiles, text posts, comments, likes and following.

## Features
- Sign up, log in and log out
- User profile page with editable bio
- Create and delete your own text posts
- Comment on posts
- Like / unlike posts
- Follow / unfollow users
- Home feed with newest posts first
- Responsive HTML, CSS and JavaScript interface
- SQLite for local development; PostgreSQL on Render

## 1. Run on your computer (Windows)

1. Install Python 3.11 or newer.
2. Extract `social_media_platform.zip`.
3. Open the extracted `social_media_platform` folder in VS Code.
4. Open Terminal in VS Code and run:

```bash
py -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

5. Open http://127.0.0.1:8000/
6. Create an account using **Sign up**.

If `py` does not work, try `python` instead.

## 2. Deploy on Render

### Recommended: Blueprint deployment
1. Create a GitHub account (if you do not already have one).
2. Create a new GitHub repository named `socialhub`.
3. Upload the contents of this extracted folder to the repository. The `manage.py` file must be at the repository root, not inside an extra nested folder.
4. Sign in to https://render.com and choose **New + → Blueprint**.
5. Connect GitHub and select your `socialhub` repository.
6. Render reads `render.yaml` and creates the Django web service and PostgreSQL database.
7. Wait for the build and deploy to finish. Open the `onrender.com` URL shown by Render.

### If deploying without Blueprint
Create a PostgreSQL database in Render, then create a Python web service connected to your GitHub repo:
- Build command: `./build.sh`
- Start command: `gunicorn socialhub.wsgi:application`
- Add environment variables:
  - `DATABASE_URL`: Internal Database URL from your Render PostgreSQL database
  - `SECRET_KEY`: a long random secret value
  - `DEBUG`: `False`
  - `WEB_CONCURRENCY`: `2`

Do not put secret keys or database passwords in GitHub.

## 3. Uploading with Git (VS Code terminal)

Run these commands inside the project folder (replace the URL with your own GitHub repository URL):

```bash
git init
git add .
git commit -m "Initial SocialHub project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/socialhub.git
git push -u origin main
```

If Git is not installed, install Git for Windows, or use GitHub's website: open your repository → **Add file → Upload files** → drag in the project contents → **Commit changes**.

## 4. Create an admin account (optional)

Locally:
```bash
python manage.py createsuperuser
```
Then visit `/admin/`.

For a deployed Render service, open the service **Shell** (if available on your plan) and run:
```bash
python manage.py createsuperuser
```

## Notes
- This starter project stores posts as text; it does not include image/video uploads.
- Use a strong password and do not share credentials.
- Free hosting/database availability and limits can change. Check the current Render dashboard for plan and database terms.
- For a real public launch, add email verification, password reset email configuration, rate limiting, moderation/reporting, backups and stronger abuse protection.
