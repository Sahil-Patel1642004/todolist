# Django Todo List Application

A simple and efficient todo list application built with Django that allows users to create, manage, and track their tasks.

## Features

- ✅ User registration and authentication
- ✅ Create, read, update, and delete tasks
- ✅ User-specific task management
- ✅ Mark tasks as completed
- ✅ Responsive design
- ✅ Secure user authentication
- ✅ Clean and intuitive interface

## Technologies Used

- **Backend**: Django 5.1.3
- **Database**: SQLite
- **Frontend**: HTML, CSS, Bootstrap
- **Authentication**: Django's built-in authentication system

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/django-todo-list.git
   cd django-todo-list
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser and navigate to**
   ```
   http://127.0.0.1:8000/
   ```

## Usage

### Registration
1. Click on "Register" to create a new account
2. Fill in your username and password
3. Click "Register" to create your account

### Login
1. Enter your username and password
2. Click "Login" to access your todo list

### Managing Tasks
- **Add Task**: Use the form on the home page to add new tasks
- **Edit Task**: Click the edit button next to any task
- **Delete Task**: Click the delete button to remove a task
- **Mark Complete**: Check the checkbox to mark a task as completed

### Logout
Click the "Logout" button to safely log out of your account

## Project Structure

```
django-todo-list/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── todoList/              # Main Django project
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── todolistApp/           # Main application
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── form.py
│   ├── models.py
│   ├── views.py
│   └── migrations/
├── template/              # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── update_task.html
│   └── logout.html
└── static/               # Static files (CSS, JS)
    └── style.css
```

## Features in Detail

### User Authentication
- Secure user registration and login
- Password validation and security
- User-specific task isolation

### Task Management
- Create new tasks with titles
- Mark tasks as completed/incomplete
- Edit existing tasks
- Delete tasks
- User-specific task lists

### Security Features
- CSRF protection
- User authentication required for task operations
- Secure password handling
- User data isolation

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Django Documentation
- Bootstrap for responsive design
- Django's built-in authentication system

## Contact

Your Name - [@your_twitter](https://twitter.com/your_twitter) - email@example.com

Project Link: [https://github.com/your-username/django-todo-list](https://github.com/your-username/django-todo-list) 