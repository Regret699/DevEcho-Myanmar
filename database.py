import sqlite3
import os

DB_NAME = "devecho.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 1. Create the local jobs market table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            salary_range TEXT NOT NULL,
            skills_required TEXT NOT NULL,
            date_posted TEXT NOT NULL
        )
    ''')
    
    # Check if data already exists so we don't duplicate items on refresh
    cursor.execute("SELECT COUNT(*) FROM jobs")
    if cursor.fetchone()[0] == 0:
        # Seeding realistic tech roles in Myanmar (Yangon/Mandalay hubs)
        mock_jobs = [
            ("Junior Flutter Developer", "Nexus Tech Myanmar", "Yangon (Hledan)", "600,000 - 900,000 MMK", "Flutter, Dart, REST API, Git", "2026-06-05"),
            ("React Frontend Engineer", "Irrawaddy Digital", "Yangon (Bahan)", "1,200,000 - 1,800,000 MMK", "JavaScript, React, Tailwind CSS, Redux", "2026-06-06"),
            ("Backend Python Developer", "Bagan Apps Solutions", "Mandalay", "900,000 - 1,400,000 MMK", "Python, Django, Flask, SQLite, REST APIs", "2026-06-04"),
            ("Mobile App Specialist", "Alpha Mandalay Co.", "Mandalay", "1,000,000 - 1,500,000 MMK", "Flutter, Dart, Firebase, Push Notifications", "2026-06-03"),
            ("Full-Stack Web Developer", "Global Wave Tech", "Remote (Myanmar)", "1,500,000 - 2,500,000 MMK", "JavaScript, Node.js, React, PostgreSQL", "2026-06-06"),
            ("Junior QA Engineer", "ThitsaWorks", "Yangon", "500,000 - 800,000 MMK", "Manual Testing, Python, Selenium, Jira", "2026-06-02")
        ]
        
        cursor.executemany('''
            INSERT INTO jobs (title, company, location, salary_range, skills_required, date_posted)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', mock_jobs)
        
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized and seeded successfully!")