from typing import Dict, Any
import json

import bcrypt

class AuthManager:
    def __init__(self, data_file: str = "data.json"):
        self.data_file = data_file
        self.data = self._load_data()
    
    def _load_data(self) -> Dict[str, Any]:
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # Create default data structure if file doesn't exist
            default_data = {
                "users": {},
                "roles": {
                    "admin": {
                        "permissions": ["read", "write", "delete", "manage_users"]
                    },
                    "user": {
                        "permissions": ["read"]
                    },
                    "editor": {
                        "permissions": ["read", "write"]
                    }
                }
            }
            self.save_data(default_data)
            return default_data
    
    def save_data(self, data: Dict[str, Any] = None) -> None:
        if data is None:
            data = self.data
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    
    def hash_password(self, password: str) -> str:
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

    
    def authenticate(self, username: str, password: str) -> bool:
        if username not in self.data["users"]:
            return False
        
        user_data = self.data["users"][username]
        if not user_data.get("active", True):
            return False
        
        return self.verify_password(password, user_data["password_hash"])
    
    def get_user_roles(self, username: str) -> list:
        if username not in self.data["users"]:
            return []
        
        return self.data["users"][username].get("roles", [])
    
    def get_user_permissions(self, username: str) -> list:
        if username not in self.data["users"]:
            return False
        
        user_roles = self.get_user_roles(username)
        permissions = set()
        
        for role in user_roles:
            if role in self.data["roles"]:
                role_permissions = self.data["roles"][role].get("permissions", [])
                permissions.update(role_permissions)
        return list(permissions)