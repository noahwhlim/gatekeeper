import click

from roles import RoleManager
from auth import AuthManager
from users import UserManager

# Initialize managers
auth = AuthManager()
user_manager = UserManager(auth)
role_manager = RoleManager(auth)

@click.group()
def cli():
    """Simple IAM System - Manage users, roles, and permissions"""
    pass

@cli.command()
@click.option('--username', prompt=True, help='Username')
@click.option('--password', prompt=True, hide_input=True, help='Password')
def login(username, password):
    """Test user login"""
    if auth.authenticate(username, password):
        print(f"Roles: `{auth.get_user_roles(username)}`")
        print(f"Permissions: `{auth.get_user_permissions(username)}`")
        return True
    return False

@cli.command()
@click.option('--username', prompt=True, help='Username')
@click.option('--password', prompt=True, hide_input=True, help='Password')
@click.option('--roles', help='Comma-separated roles (default: user)')
def create_user(username, password, roles):
    """Create a new user"""
    if roles:
        roles_list = [role.strip() for role in roles.split(',')]
    else:
        roles_list = ["user"]
        
    user_manager.create_user(username, password, roles_list)

@cli.command()
@click.option('--username', prompt=True, help='Username')
@click.option('--permission', prompt=True, help='Permission to check')
def check_permission(username, permission):
    """Check if user has a specific permission"""
    if not user_manager.user_exists(username):
        print(f"Error: User '{username}' not found")
        return
    
    role_manager.check_permission(username, permission)

@cli.command()
@click.option('--name', prompt=True, help='Role name')
@click.option('--permissions', prompt=True, help='Comma-separated permissions')
def create_role(name, permissions):
    """Create a new role"""
    permissions_list = [role.strip() for role in permissions.split(',')]
    role_manager.create_role(name, permissions_list)

@cli.command()
@click.option('--username', prompt=True, help='Username')
@click.option('--role', prompt=True, help='Role name')
def assign_role(username, role):
    """Assign role to user"""
    user_manager.add_role_to_user(username, role)

@cli.command()
def list_users():
    """List all users and their roles"""
    user_manager.list_users()

@cli.command()
def list_roles():
    """List all roles and their permissions"""
    role_manager.list_roles()

@cli.command()
@click.option('--username', prompt=True, help='Username')
def show_user(username):
    """Show user details including roles and permissions"""
    if user_manager.user_exists(username):
        auth.get_user_roles(username)
        auth.get_user_permissions(username)
    else:
        print(f"`{username}` does not exists")

def main():
    cli()

if __name__ == '__main__':
    main()