from auth import AuthManager

class UserManager:
    def __init__(self, auth_manager: AuthManager):
        self.auth = auth_manager
    
    def create_user(self, username: str, password: str, roles: list = None) -> bool:
        if self.user_exists(username):
            print(f"Error: User '{username}' already exists")
            return False
        
        password_hash = self.auth.hash_password(password)
        
        if roles is None:
            roles = ["user"]
            
        # Validate roles exist
        for role in roles:
            if not self.auth.data["roles"].get(role):
                print(f"Error: Role '{role}' does not exist")
                return False
        
        self.auth.data["users"][username] = {
            "password_hash": password_hash,
            "roles": roles,
            "active": True
        }
        
        self.auth.save_data()
        print(f"User '{username}' created successfully with roles: {', '.join(roles)}")
        return True
    
    def delete_user(self, username: str) -> bool:
        if self.user_exists(username):
            self.auth.data["users"][username]["active"] = False
            self.auth.save_data()
            print(f"User '{username}' deactivated")
            return True
        print(f"Error: User '{username}' not found")
        return False
    
    def add_role_to_user(self, username: str, role: str) -> bool:
        if not self.user_exists(username):
            print(f"Error: User '{username}' not found")
            return False
        
        if role not in self.auth.data["roles"]:
            print(f"Error: Role '{role}' does not exist")
            return False
        
        user_roles = self.auth.data["users"][username]["roles"]
        if role not in user_roles:
            user_roles.append(role)
            self.auth._save_data()
            print(f"Role '{role}' added to user '{username}'")
        else:
            print(f"User '{username}' already has role '{role}'")
        
        return True
    
    def remove_role_from_user(self, username: str, role: str) -> bool:
        if not self.user_exists(username):
            print(f"Error: User '{username}' not found")
            return False
        
        user_roles = self.auth.data["users"][username]["roles"]
        if role not in user_roles:
            print(f"User '{username}' does not have role '{role}'")
            return False
        
        user_roles.remove(role)
    
    def list_users(self) -> dict:
        active_users = {}
        for username, user_data in self.auth.data["users"].items():
            if user_data.get("active", True):
                active_users[username] = {
                    "roles": user_data["roles"],
                    "active": user_data["active"]
                }
        return active_users
    
    def user_exists(self, username: str) -> bool:
        return username in self.auth.data["users"] and self.auth.data["users"][username].get("active", True)
