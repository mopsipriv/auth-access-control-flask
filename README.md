# Flask Authentication & Access Control Demo

This project is an educational Flask application focused on understanding
authentication, sessions, and role-based access control in web applications.

The main goal of this project is to learn how user identity, permissions,
and protected routes should be handled on the backend.

> ⚠️ This project is for educational purposes only and is not intended for production use.

---

## Features

- User login using username and password
- Session-based authentication
- User roles (`user`, `admin`)
- Protected profile page
- Admin-only dashboard
- SQLite database
- Clear separation between authentication and authorization logic

---

## Authentication Flow

1. User submits login credentials
2. Server validates credentials against the database
3. User ID is stored in the session
4. Session is used to identify the logged-in user on protected routes

This approach demonstrates how session-based authentication works
in traditional server-side web applications.

---

## Authorization & Roles

The application uses role-based access control:

- **User**: access to their own profile
- **Admin**: access to administrative routes (user listing)

Each protected route is responsible for validating:
- whether the user is authenticated
- whether the user has sufficient permissions

---

## Access Control

Certain routes require authentication:
- `/profile`

Administrative routes require additional authorization:
- `/admin/users`

This demonstrates why access checks must be enforced on the backend
and not rely on frontend logic.

---

## Security Considerations

This project highlights several important security concepts:

- Why authentication must be server-side
- Why sessions should be validated on every request
- Why administrative functionality must be restricted
- How improper access control can expose sensitive data

The project is intentionally simple to make these concepts easy to understand.

---

## Future Improvements

Planned security enhancements:

- Password hashing
- Login attempt limiting
- CSRF protection
- Secure session configuration
- Improved error handling
- Input validation

These improvements will be added in future commits.

---

## Technologies Used

- Python
- Flask
- SQLite
- Jinja2

---

## Disclaimer

This project is built for learning and demonstration purposes.
It should not be used as-is in production environments.
