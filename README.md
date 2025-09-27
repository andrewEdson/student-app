# Student Management Application

A Flask-based web application for managing students, classes, and academic information. This application provides user authentication, profile management, and course administration functionality.

## Features

- **User Authentication**: Registration, login, and logout functionality
- **Student Profiles**: Create and edit student profiles with personal information
- **Class Management**: Create and view academic classes
- **Major/Department System**: Support for different academic majors and departments
- **Enrollment System**: Track student enrollment in classes
- **Responsive UI**: Bootstrap-styled responsive web interface

## Project Structure

```
studentapp/
├── app/
│   ├── Controller/         # Route handlers and forms
│   │   ├── auth_forms.py   # Authentication forms
│   │   ├── auth_routes.py  # Authentication routes
│   │   ├── forms.py        # Application forms
│   │   └── routes.py       # Main application routes
│   ├── Model/              # Database models
│   │   └── models.py       # SQLAlchemy models
│   └── View/               # Templates and static files
│       ├── static/         # CSS, images, etc.
│       └── templates/      # Jinja2 templates
├── tests/                  # Unit tests
├── config.py              # Application configuration
├── studentApp.py          # Main application entry point
└── requirements.txt       # Python dependencies
```

## Database Models

- **Student**: User accounts with authentication and profile information
- **Class**: Academic courses with course numbers, titles, and majors
- **Major**: Academic majors with department information
- **Enrolled**: Junction table for student-class relationships
- **StudentMajor**: Junction table for student-major relationships

## Installation and Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Database Initialization

The application automatically creates the database and initializes default majors (CS, MATH, PHYS) on first run.

## Running the Application

### Development Mode

**Windows:**

```cmd
set FLASK_DEBUG=1 && python studentApp.py
```

**Mac/Linux:**

```bash
export FLASK_DEBUG=1 && python studentApp.py
```

### Alternative Flask CLI Method

**Windows:**

```cmd
set FLASK_APP=studentApp.py && set FLASK_DEBUG=1 && python -m flask run
```

**Mac/Linux:**

```bash
export FLASK_APP=studentApp.py && export FLASK_DEBUG=1 && python -m flask run
```

The application will be available at `http://localhost:5000`

## Usage

1. **Registration**: Navigate to `/register` to create a new student account
2. **Login**: Use `/login` to authenticate with existing credentials
3. **Profile Management**: View and edit your profile information
4. **Class Management**: Create new classes and view the course catalog
5. **Dashboard**: View enrolled classes and academic information

## API Endpoints

- `GET /` or `/index` - Main dashboard (requires login)
- `GET/POST /register` - Student registration
- `GET/POST /login` - User authentication
- `GET /logout` - User logout
- `GET /display_profile` - View student profile
- `GET/POST /edit_profile` - Edit student profile
- `GET/POST /createclass` - Create new academic class

## Testing

Run the test suite:

```bash
python -m pytest tests/
```

## Technology Stack

- **Backend**: Flask 2.3.3
- **Database**: SQLAlchemy with SQLite
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF and WTForms
- **Frontend**: Bootstrap 3.3.7, Jinja2 templates
- **Testing**: pytest

## Configuration

Application settings can be modified in `config.py`. Key configurations include:

- Database URI
- Secret key for sessions
- Template and static file directories

## Development Notes

- The application uses Flask blueprints for modular organization
- Database tables are automatically created on first request
- Default majors (Computer Science, Mathematics, Physics) are seeded automatically
- User passwords are securely hashed using Werkzeug
- The application tracks user last seen timestamps

## Contributing

This is a student project for CS 322. For development:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request
