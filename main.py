from database import init_db
from view import MainView
from controller import AppController

def main():
    # Initialize SQLite schema
    init_db()
    
    # Initialize Application
    app = MainView()
    controller = AppController(app)
    
    # Start the Tkinter mainloop
    app.mainloop()

if __name__ == "__main__":
    main()
