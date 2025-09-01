# Python URL Shortener Service

<!-- 
A concise and descriptive title is the best way to start.
-->

![URL Shortener Demo](https://placehold.co/800x400/007BFF/FFFFFF/png?text=URL+Shortener+App)
<!-- 
A screenshot or GIF of your application in action is highly effective. 
It immediately shows what the project does. You can create one and replace this placeholder.
-->

A full-featured URL Shortener web service built with Python and Flask. This application converts long, unwieldy URLs into short, manageable links and includes advanced features like custom aliases and click-tracking analytics.

---

## Features

<!-- 
This is your highlight reel. Use a bulleted list to clearly and concisely
showcase everything your application can do. This is great for quickly
informing recruiters or other developers of the project's scope.
-->
*   **Core URL Shortening:** Converts any long URL into a unique, random short code.
*   **Custom Aliases:** Users can provide their own custom alias for a branded, memorable short link.
*   **Click Tracking & Analytics:** Every click on a short link is counted, and a dedicated analytics page displays the total clicks, original URL, and more.
*   **RESTful API:** A well-defined API endpoint for programmatic URL shortening.
*   **Simple & Interactive Frontend:** A clean user interface built with HTML, CSS, and vanilla JavaScript that interacts with the backend API without page reloads.
*   **Robust Error Handling:** Custom, user-friendly pages for `404 Not Found` and `500 Internal Server` errors.

## Tech Stack

<!-- 
List the primary technologies you used. This gives a quick overview
of your technical skills.
-->
*   **Backend:** Python 3, Flask
*   **Database:** SQLite (via Flask-SQLAlchemy ORM)
*   **Frontend:** HTML5, CSS3, Vanilla JavaScript (with `fetch` API)
*   **Configuration:** `python-dotenv` for environment variable management

---

## Setup and Installation

<!-- 
This is the most critical section for other developers. These instructions
are a direct result of the professional setup you've done in the last few tasks
(creating a venv, requirements.txt, and .env file).
-->

To run this project locally, follow these steps:

### 1. Prerequisites

*   Python 3.8+
*   Git

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/url-shortener.git
cd url-shortener

### 3. Set Up the Virtual Environment

*  It is highly recommended to use a virtual environment to manage project dependencies.


# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

### 4. Install Dependencies
*  Install all the required packages using the requirements.txt file you created.
pip install -r requirements.txt


### 5. Configure Environment Variables
The application requires a .env file for configuration. Create one by copying the example file.


# In the root directory, create a file named .env
# Then, add the following content to it:
File: .env

# Generate your own secret key. You can use Python's `secrets` module.
# In a Python shell: import secrets; secrets.token_hex(24)
SECRET_KEY='YOUR_SUPER_SECRET_RANDOM_KEY_HERE'

# Database URI for development
SQLALCHEMY_DATABASE_URI='sqlite:///urls.db'

### 6. Initialize the Database
*   Run the following command from within the app.py scripts context to create the database tables.


# Make sure your venv is activated
flask shell

# In the Flask shell that opens:
>>> from app import db
>>> db.create_all()
>>> exit()
*  Alternatively, you can add a temporary block with app.app_context(): 
db.create_all() 
in your app.py and run it once.

### 7. Run the Application
You can now start the Flask development server.

flask run

### API Documentation
*  The service exposes a simple REST API.

Shorten a URL
Endpoint: /api/shorten
Method: POST
Content-Type: application/json
Request Body:

{
    "long_url": "https://www.example-long-url.com/with/a/very/long/path",
    "custom_alias": "my-custom-link" 
}

`custom_alias` (string, optional): The desired custom short code. If not provided, a random code will be generated.
Success Response (201 Created):

{
    "short_url": "http://127.0.0.1:5000/my-custom-link"
}

###  Error Responses:

400 Bad Request: If long_url is missing or the custom_alias has an invalid format.
409 Conflict: If the requested custom_alias is already in use.