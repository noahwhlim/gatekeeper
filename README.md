# Simple IAM System

A lightweight Identity and Access Management (IAM) system built in Python, demonstrating core security concepts including authentication, authorization, and role-based access control (RBAC).

## 🚀 Features

- **Secure Authentication**: Password hashing with bcrypt
- **Role-Based Access Control (RBAC)**: Flexible permission system
- **User Management**: Create, delete, and manage users
- **Role Management**: Define custom roles and permissions
- **Command Line Interface**: Easy-to-use CLI for all operations
- **JSON Storage**: Simple file-based persistence
- **Error Handling**: Robust validation and clear error messages

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🛠️ Installation

1. **Clone or download the project:**
```bash
git clone https://github.com/noahwhlim/gatekeeper.git
cd simple_iam
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv

# Activate on Mac/Linux:
source venv/bin/activate

# Activate on Windows:
venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install bcrypt click
```

4. **Verify installation:**
```bash
python main.py --help
```

## 🏃‍♂️ Quick Start

### Create Your First Admin User
```bash
python main.py create-user --username admin --password yourpassword --roles admin
```

### Test Login
```bash
python main.py login --username admin
```

### Create a Regular User
```bash
python main.py create-user --username alice --password alice123
```

### Check User Permissions
```bash
python main.py check-permission --username alice --permission write
python main.py show-user --username alice
```

### List All Users and Roles
```bash
python main.py list-users
python main.py list-roles
```

## 📖 Usage Examples

### User Management
```bash
# Create users with different roles
python main.py create-user --username editor1 --password pass123 --roles editor
python main.py create-user --username mod1 --password pass123 --roles user,moderator

# Assign additional roles
python main.py assign-role --username alice --role editor

# View user details
python main.py show-user --username alice
```

### Role Management
```bash
# Create custom roles
python main.py create-role --name contributor --permissions read,write,comment

# List all available roles
python main.py list-roles
```

### Permission Testing
```bash
# Test different permission scenarios
python main.py check-permission --username admin --permission delete        # ✓ Should pass
python main.py check-permission --username alice --permission manage_users  # ✗ Should fail
```

## 🏗️ Architecture

```
simple_iam/
├── main.py          # CLI interface and command handlers
├── auth.py          # Core authentication and data management
├── users.py         # User management operations
├── roles.py         # Role and permission management
├── data.json        # JSON storage for users and roles
└── requirements.txt # Python dependencies
```

### Core Components

- **AuthManager** (`auth.py`): Handles authentication, password hashing, and data persistence
- **UserManager** (`users.py`): Manages user lifecycle and role assignments
- **RoleManager** (`roles.py`): Manages roles, permissions, and authorization logic
- **CLI** (`main.py`): Command-line interface using Click framework

## 🔐 Default Roles & Permissions

| Role | Permissions | Description |
|------|-------------|-------------|
| `admin` | read, write, delete, manage_users | Full system access |
| `editor` | read, write | Content creation and editing |
| `user` | read | Read-only access |

## 📝 Available CLI Commands

| Command | Description | Example |
|---------|-------------|---------|
| `create-user` | Create a new user | `python main.py create-user --username bob` |
| `login` | Test user authentication | `python main.py login --username bob` |
| `check-permission` | Check if user has permission | `python main.py check-permission --username bob --permission write` |
| `create-role` | Create a new role | `python main.py create-role --name writer --permissions read,write` |
| `assign-role` | Assign role to user | `python main.py assign-role --username bob --role editor` |
| `list-users` | Show all users | `python main.py list-users` |
| `list-roles` | Show all roles | `python main.py list-roles` |
| `show-user` | Show user details | `python main.py show-user --username bob` |

## 💾 Data Storage

The system uses a simple JSON file (`data.json`) to store users and roles:

```json
{
  "users": {
    "admin": {
      "password_hash": "$2b$12$...",
      "roles": ["admin"],
      "active": true
    }
  },
  "roles": {
    "admin": {
      "permissions": ["read", "write", "delete", "manage_users"]
    }
  }
}
```

## 🔒 Security Features

- **Password Hashing**: Uses bcrypt with salt for secure password storage
- **Role-Based Access**: Users inherit permissions through role assignments
- **Input Validation**: Prevents invalid operations and provides clear error messages
- **Active User Management**: Supports user deactivation without data loss

## 🎯 Example Scenarios

### Scenario 1: Content Management System
```bash
# Set up content roles
python main.py create-role --name author --permissions read,write
python main.py create-role --name publisher --permissions read,write,publish

# Create content team
python main.py create-user --username writer1 --password pass123 --roles author
python main.py create-user --username editor1 --password pass123 --roles publisher
```

### Scenario 2: Multi-level Access
```bash
# Create user with multiple roles
python main.py create-user --username manager --password pass123 --roles user,editor
python main.py assign-role --username manager --role admin

# Verify combined permissions
python main.py show-user --username manager
```

## 🚧 Limitations & Future Enhancements

**Current Limitations:**
- File-based storage (not suitable for high concurrency)
- No session management
- Basic permission model (no conditions or contexts)

## 🤝 Contributing

This is a learning project, but feel free to:
1. Add new features (database support, web interface, etc.)
2. Improve error handling
3. Enhance the CLI interface

## 📄 License

This project is open source and available under the MIT License.

## 🎓 Learning Objectives

This project demonstrates:
- **Security Best Practices**: Proper password hashing, secure authentication
- **Software Architecture**: Clean separation of concerns, modular design
- **CLI Development**: Professional command-line interfaces with Click
- **Data Management**: JSON persistence with proper error handling
- **Authorization Patterns**: RBAC implementation
