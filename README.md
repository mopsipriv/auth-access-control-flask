# Flask Authentication & Access Control Demo

This project is an **educational Flask application** focused on understanding
authentication, sessions, and role-based access control in web applications.

The main goal of this project is to learn how **user identity, permissions, and protected routes** should be handled on the backend.

> ⚠️ **Educational purposes only** — not intended for production use.

---

## Features

- User login using username and password  
- Session-based authentication with automatic session expiration  
- User roles (`user`, `admin`)  
- Protected profile page  
- Admin-only dashboard for viewing all users  
- SQLite database for user storage  
- Logging of failed login attempts and forbidden access attempts  
- Clear separation between authentication and authorization logic  

---

## Authentication Flow

1. User submits login credentials  
2. Server validates credentials against the database  
3. User ID is stored in a secure, permanent session  
4. Session is used to identify the logged-in user on protected routes  

This demonstrates **session-based authentication** in a server-side web application.

---

## Authorization & Roles

Role-based access control (RBAC) is implemented:

- **User**: access only to their own profile  
- **Admin**: access to administrative routes such as user listing  

Each protected route validates:  

- Whether the user is **authenticated**  
- Whether the user has **sufficient permissions**  

This ensures that sensitive functionality cannot be accessed without proper authorization.

---

## Access Control

Certain routes require authentication:

- `/profile` — accessible only to logged-in users  
- `/user/<id>` — accessible only to the owner of the account  
- `/admin/users` — accessible only to users with `admin` role  

> Access checks are enforced on the **backend**, not in the frontend, to prevent bypassing them.

---

## Security Considerations

This project highlights several key security concepts:

- Authentication must be **server-side**  
- Sessions must be **validated on every request**  
- Administrative functionality must be **restricted to admins**  
- Improper access control can expose sensitive data such as usernames, roles, and passwords  

Currently implemented security features:

- Passwords can be stored as **hashed values**  
- Logging of failed login attempts  
- Logging of forbidden admin access attempts  
- Session timeout after 15 minutes of inactivity  

---

## Future Improvements

Planned security enhancements include:

- **Password hashing** (if not fully applied)  
- **Login attempt limiting** to prevent brute force attacks  
- **CSRF protection** on forms  
- **Secure session configuration** (cookies `HttpOnly`, `Secure`)  
- **Improved error handling**  
- **Input validation** to prevent injection attacks  

These improvements will be added in future commits.

---

## Technologies Used

- Python  
- Flask  
- SQLite  
- Jinja2  

---

## Disclaimer

This project is built for **learning and demonstration purposes**.  
It should **not** be used as-is in production environments.
