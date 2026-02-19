# MyProject2

A Django-based blog application demonstrating basic template usage.

## Description

This project is a simple Django web application that showcases how to use Django templates to render dynamic content. It includes a blog app with a home page that displays user information, skills, and blog post details using various template features like variables, objects, dictionaries, and filters.

## Features

- Basic Django setup with a blog app
- Template rendering with context variables
- Demonstration of Django template syntax
- User and blog data display

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/Akash4782/Django_template1.git
   cd myproject2
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install django
   ```

4. Run migrations:
   ```
   python manage.py migrate
   ```

5. Run the development server:
   ```
   python manage.py runserver
   ```

6. Open your browser and go to `http://127.0.0.1:8000/`

## Project Structure

- `myproject2/`: Main Django project directory
- `blog/`: Blog application
  - `views.py`: Contains the home view
  - `templates/blog/home.html`: Template for the home page
- `manage.py`: Django management script

## Technologies Used

- Django 6.0.2
- Python
- HTML/CSS

## Contributing

Feel free to fork this repository and submit pull requests.

## License

This project is open source and available under the [MIT License](LICENSE).