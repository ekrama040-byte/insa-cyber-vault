from cryptography.fernet import Fernet
import os

class CyberVault:
    def __init__(self):
        self.key_file = "secret.key"

    def generate_key(self):
        """Generates a key and saves it to a file"""
        key = Fernet.generate_key()
        with open(self.key_file, "wb") as key_file:
            key_file.write(key)
        print("[+] Key generated and saved as secret.key")

    def load_key(self):
        """Loads the key from the current directory"""
        return open(self.key_file, "rb").read()

    def encrypt_file(self, filename):
        """Encrypts a file using the loaded key"""
        key = self.load_key()
        f = Fernet(key)
        
        with open(filename, "rb") as file:
            file_data = file.read()
            
        encrypted_data = f.encrypt(file_data)
        
        with open(filename, "wb") as file:
            file.write(encrypted_data)
        print(f"[!] {filename} has been encrypted.")

    def decrypt_file(self, filename):
        """Decrypts a file using the loaded key"""
        key = self.load_key()
        f = Fernet(key)
        
        with open(filename, "rb") as file:
            encrypted_data = file.read()
            
        decrypted_data = f.decrypt(encrypted_data)
        
        with open(filename, "wb") as file:
            file.write(decrypted_data)
        print(f"[✓] {filename} has been decrypted.")

# --- Test it out ---
if __name__ == "__main__":
    vault = CyberVault()
    vault.generate_key() 
    
   
vault.encrypt_file("secret.txt")
vault.decrypt_file("secret.txt")
# Make sure your 'secret.key' file contains that string you just sent me


with open("secret.txt", "r") as f:
    print("Decrypted Message:", f.read())