# Theater Booking Flask App 🎬

A simple web application to book movie tickets, view movies, and see show details built with **Flask**, **MySQL**, and **HTML/CSS**.

## Features

- User registration & login with hashed passwords
- View movies with details like director, actors, and ratings
- Book tickets with theater, show time, seat type, and number of seats
- Booking confirmation
- Session-based authentication

## Tech Stack

- **Backend:** Python 3.9+, Flask
- **Database:** MySQL
- **Frontend:** HTML, CSS, Jinja2 templates

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/soundarya0024/theater_booking_app.git
   cd theater_booking_app
2.Create a virtual environment:
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

3.Install dependencies:
pip install -r requirements.txt

4.Setup MySQL database:
CREATE DATABASE theater_booking;

USE theater_booking;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL
);

5.Run the app:
python app.py


