from auth import AuthManager

class RoleManager:
    def __init__(self, auth_manager: AuthManager):
        self.auth = auth_manager
    
    def create_role(self, role_name: str, permissions: list) -> bool:
        if self.role_exists(role_name):
            print(f"Error: Role '{role_name}' already exists")
            return False
        
        self.auth.data["roles"][role_name] = {
            "permissions": permissions
        }
        
        self.auth.save_data()
        print(f"Role '{role_name}' created with permissions: {', '.join(permissions)}")
        return True
    
    def delete_role(self, role_name: str) -> bool:
        if not self.role_exists(role_name):
            print(f"Error: Role '{role_name}' does not exist")
            return False
        
        self.auth.data["roles"].remove(role_name)
        return True
    
    def add_permission_to_role(self, role_name: str, permission: str) -> bool:
        if not self.role_exists(role_name):
            print(f"Error: Role '{role_name}' does not exist")
            return False
        
        role_permissions = self.auth.data["roles"][role_name]["permissions"]
        if permission not in role_permissions:
            role_permissions.append(permission)
            self.auth.save_data()
            print(f"Permission '{permission}' added to role '{role_name}'")
        else:
            print(f"Role '{role_name}' already has permission '{permission}'")
    
    def remove_permission_from_role(self, role_name: str, permission: str) -> bool:
        if not self.role_exists(role_name):
            print(f"Error: Role '{role_name}' does not exist")
            return False
        
        role_permissions = self.auth.data["roles"][role_name]["permissions"]
        if permission in role_permissions:
            role_permissions.remove(permission)
            self.auth.save_data()
            print(f"Permission '{permission}' removed from role '{role_name}'")
        else:
            print(f"Permission '{permission}' not in role '{role_name}'")        
    
    def list_roles(self) -> dict:
        return self.auth.data["roles"]
    
    def role_exists(self, role_name: str) -> bool:
        if role_name in self.auth.data["roles"]:
            return True
        return False
    
    def check_permission(self, username: str, permission: str) -> bool:
        user_permissions = self.auth.get_user_permissions(username)
        has_permission = permission in user_permissions
        
        if has_permission:
            # Find which role(s) provide this permission
            user_roles = self.auth.get_user_roles(username)
            providing_roles = []
            for role in user_roles:
                if role in self.auth.data["roles"]:
                    if permission in self.auth.data["roles"][role]["permissions"]:
                        providing_roles.append(role)
            print(f"✓ User '{username}' has permission '{permission}' through role(s): {', '.join(providing_roles)}")
        else:
            print(f"✗ User '{username}' does NOT have permission '{permission}'")
        
        return has_permission