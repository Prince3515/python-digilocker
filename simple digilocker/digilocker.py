class SimpleDigiLocker:
    def __init__(self):
        # Dictionary to store user accounts {username: password}
        self.users = {}
        # Dictionary to store documents {username: {doc_name: doc_content}}
        self.documents = {}
        self.current_user = None
    
    def register_user(self, username, password):
        """Register a new user"""
        if username in self.users:
            return False, "Username already exists!"
        else:
            self.users[username] = password
            self.documents[username] = {}
            return True, "User registered successfully!"
    
    def login(self, username, password):
        """Login user"""
        if username in self.users:
            if self.users[username] == password:
                self.current_user = username
                return True, f"Welcome {username}!"
            else:
                return False, "Invalid password!"
        else:
            return False, "User not found!"
    
    def logout(self):
        """Logout current user"""
        if self.current_user:
            user = self.current_user
            self.current_user = None
            return True, f"Goodbye {user}!"
        else:
            return False, "No user is logged in!"
    
    def upload_document(self, doc_name, doc_content):
        """Upload a document"""
        if self.current_user:
            if doc_name in self.documents[self.current_user]:
                return False, "Document already exists! Use update_document to modify."
            else:
                self.documents[self.current_user][doc_name] = doc_content
                return True, f"Document '{doc_name}' uploaded successfully!"
        else:
            return False, "Please login first!"
    
    def view_document(self, doc_name):
        """View a specific document"""
        if self.current_user:
            if doc_name in self.documents[self.current_user]:
                return True, self.documents[self.current_user][doc_name]
            else:
                return False, "Document not found!"
        else:
            return False, "Please login first!"
    
    def list_documents(self):
        """List all documents of current user"""
        if self.current_user:
            docs = list(self.documents[self.current_user].keys())
            if docs:
                return True, docs
            else:
                return False, "No documents found!"
        else:
            return False, "Please login first!"
    
    def delete_document(self, doc_name):
        """Delete a document"""
        if self.current_user:
            if doc_name in self.documents[self.current_user]:
                del self.documents[self.current_user][doc_name]
                return True, f"Document '{doc_name}' deleted successfully!"
            else:
                return False, "Document not found!"
        else:
            return False, "Please login first!"
    
    def update_document(self, doc_name, new_content):
        """Update existing document"""
        if self.current_user:
            if doc_name in self.documents[self.current_user]:
                self.documents[self.current_user][doc_name] = new_content
                return True, f"Document '{doc_name}' updated successfully!"
            else:
                return False, "Document not found!"
        else:
            return False, "Please login first!"


def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("           SIMPLE DIGILOCKER SYSTEM")
    print("="*50)
    print("1. Register")
    print("2. Login")
    print("3. Upload Document")
    print("4. View Document")
    print("5. List All Documents")
    print("6. Update Document")
    print("7. Delete Document")
    print("8. Logout")
    print("9. Exit")
    print("-"*50)


def main():
    """Main function to run the DigiLocker system"""
    locker = SimpleDigiLocker()
    
    print("Welcome to Simple DigiLocker!")
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (1-9): ").strip()
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        
        if choice == "1":
            # Register
            print("\n--- User Registration ---")
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()
            
            if username and password:
                success, message = locker.register_user(username, password)
                print(f"✓ {message}" if success else f"✗ {message}")
            else:
                print("✗ Username and password cannot be empty!")
        
        elif choice == "2":
            # Login
            print("\n--- User Login ---")
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()
            
            success, message = locker.login(username, password)
            print(f"✓ {message}" if success else f"✗ {message}")
        
        elif choice == "3":
            # Upload Document
            print("\n--- Upload Document ---")
            doc_name = input("Enter document name: ").strip()
            doc_content = input("Enter document content: ").strip()
            
            if doc_name and doc_content:
                success, message = locker.upload_document(doc_name, doc_content)
                print(f"✓ {message}" if success else f"✗ {message}")
            else:
                print("✗ Document name and content cannot be empty!")
        
        elif choice == "4":
            # View Document
            print("\n--- View Document ---")
            doc_name = input("Enter document name: ").strip()
            
            if doc_name:
                success, content = locker.view_document(doc_name)
                if success:
                    print(f"\n--- Content of '{doc_name}' ---")
                    print(content)
                    print("-" * 30)
                else:
                    print(f"✗ {content}")
            else:
                print("✗ Document name cannot be empty!")
        
        elif choice == "5":
            # List Documents
            print("\n--- Your Documents ---")
            success, docs = locker.list_documents()
            if success:
                for i, doc in enumerate(docs, 1):
                    print(f"{i}. {doc}")
            else:
                print(f"✗ {docs}")
        
        elif choice == "6":
            # Update Document
            print("\n--- Update Document ---")
            doc_name = input("Enter document name to update: ").strip()
            new_content = input("Enter new content: ").strip()
            
            if doc_name and new_content:
                success, message = locker.update_document(doc_name, new_content)
                print(f"✓ {message}" if success else f"✗ {message}")
            else:
                print("✗ Document name and content cannot be empty!")
        
        elif choice == "7":
            # Delete Document
            print("\n--- Delete Document ---")
            doc_name = input("Enter document name to delete: ").strip()
            
            if doc_name:
                confirm = input(f"Are you sure you want to delete '{doc_name}'? (y/n): ").strip().lower()
                if confirm == 'y':
                    success, message = locker.delete_document(doc_name)
                    print(f"✓ {message}" if success else f"✗ {message}")
                else:
                    print("Delete operation cancelled.")
            else:
                print("✗ Document name cannot be empty!")
        
        elif choice == "8":
            # Logout
            success, message = locker.logout()
            print(f"✓ {message}" if success else f"✗ {message}")
        
        elif choice == "9":
            # Exit
            print("Thank you for using Simple DigiLocker!")
            success, message = locker.logout()
            if success:
                print(message)
            break
        
        else:
            print("✗ Invalid choice! Please enter a number between 1-9.")


if __name__ == "__main__":
    main()