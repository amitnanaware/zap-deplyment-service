from app import create_app
from app.seed import seed_database

def main():
    print("Initializing Flask app context...")
    app = create_app()
    with app.app_context():
        print("Seeding database with mock deployment events...")
        # Seed the database forcing update if records already exist
        seed_database(force=True)
        print("Seeding completed successfully.")

if __name__ == '__main__':
    main()
