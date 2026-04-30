# Django Blog (Admin-Based CMS)

A backend-focused blog application built with Django, designed to manage and publish content through the Django Admin interface.

## Overview

This project demonstrates how to build and structure a content management system (CMS) using Django.

Instead of focusing on end-user features, the application is centered on backend development concepts such as data modeling, admin management, and template rendering.

All content is created and managed through the Django Admin panel.

## Features

- Create, edit, and delete blog posts via Django Admin
- Upload and manage images for each post
- Render posts using Django templates
- Structured project architecture following Django best practices

## Tech Stack

- Python  
- Django  
- SQLite (development database)  
- HTML5 / CSS3  


## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/django-blog.git
cd django-blog
```

2. Create and activate a virtual environment:
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Apply migrations:
```bash
python manage.py migrate
```

5. Create an admin user:
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Access the application:
- Main page: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin

## What I Learned
- Structuring Django applications using best practices
- Modeling data with Django ORM
- Managing content through Django Admin
- Handling file uploads and media storage
- Organizing templates and static files

## Possible Improvements
- Add user authentication for public access
- Implement pagination for posts
- Add search and filtering functionality
- Deploy the application to a production environment

## Disclaimer
This project was developed for educational purposes to practice backend development with Django.

## ✉️ Contact

Lucca - [LinkedIn](https://www.linkedin.com/in/lucca-trevisan-86a181378/) | luccatrevisandev@gmail.com

---
**MIT License • Built with focus on learning and real-world problem solving**