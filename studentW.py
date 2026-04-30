#School management and resgration system
import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog
from tkinter.ttk import Combobox
from tkinter.filedialog import askopenfilename, askdirectory
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageOps, ImageGrab
from io import BytesIO
import re
import random
import sqlite3
import os
from tkinter import messagebox
import win32api
from win32api import ShellExecute
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import my_email
from tkinter.ttk import Combobox, Treeview
from tkinter.scrolledtext import ScrolledText
import webbrowser
import threading
import calendar
from datetime import date, timedelta
from datetime import datetime
import time
import math
import string
from tkinter import filedialog
import shutil
import hashlib


root = tk.Tk()
root.geometry('900x700')
root.title('School Management and Regestration system')

login_student_icon = tk.PhotoImage(file='smkimg/student.png')
login_staff_icon = tk.PhotoImage(file='smkimg/staff.png')
add_student_icon = tk.PhotoImage(file='smkimg/snew.png')
visitor_icon = tk.PhotoImage(file='smkimg/dvistor.png')
student_login_page_icon = tk.PhotoImage(file='smkimg/studenti.png')
locked_icon = tk.PhotoImage(file='smkimg/lock.png')
unlocked_icon = tk.PhotoImage(file='smkimg/unlock.png')
staff_login_page_icon = tk.PhotoImage(file='smkimg/staffi.png')
visitor_login_page_icon = tk.PhotoImage(file='smkimg/visitori.png')
task_icon = tk.PhotoImage(file='smkimg/tasks.png')
hobbies_icon = tk.PhotoImage(file='smkimg/hobbies.png')
events_icon = tk.PhotoImage(file='smkimg/events.png')
news_icon = tk.PhotoImage(file='smkimg/news.png')
friends_icon = tk.PhotoImage(file='smkimg/friends.png')
enrichment_icon = tk.PhotoImage(file='smkimg/enrich.png')
job_icon = tk.PhotoImage(file='smkimg/jobs.png')
rules_icon = tk.PhotoImage(file='smkimg/rules.png')
club_icon = tk.PhotoImage(file='smkimg/clubs.png')
celebration_icon = tk.PhotoImage(file='smkimg/celeb.png')
course_icon = tk.PhotoImage(file='smkimg/courses.png')
head_chef_icon = tk.PhotoImage(file='smkimg/hchef.png')
assistant_chef_icon = tk.PhotoImage(file='smkimg/Achef.png')
cook_1_icon = tk.PhotoImage(file='smkimg/cook1.png')
cook_2_icon = tk.PhotoImage(file='smkimg/cook2.png')
server1_icon = tk.PhotoImage(file='smkimg/server1.png')
server2_icon = tk.PhotoImage(file='smkimg/server 2.png')
head_janitor_icon = tk.PhotoImage(file='smkimg/headjan.png')
assis_jan_icon = tk.PhotoImage(file='smkimg/assisjan.png')
office_jan_icon = tk.PhotoImage(file='smkimg/Officjanteam.png')
kitchen_jan_icon = tk.PhotoImage(file='smkimg/kitchjan.png')
t1_icon = tk.PhotoImage(file='smkimg/janteam1.png')
t2_icon = tk.PhotoImage(file='smkimg/janteam2.png')
t3_icon = tk.PhotoImage(file='smkimg/janteam3.png')
t4_icon = tk.PhotoImage(file='smkimg/janteam4.png')
y1_icon = tk.PhotoImage(file='smkimg/y1.png')
y2_icon = tk.PhotoImage(file='smkimg/y2.png')
y3_icon = tk.PhotoImage(file='smkimg/y3.png')
y4_icon = tk.PhotoImage(file='smkimg/y4.png')
y5_icon = tk.PhotoImage(file='smkimg/y5.png')
y6_icon = tk.PhotoImage(file='smkimg/y6.png')
y7_icon = tk.PhotoImage(file='smkimg/y7.png')
y8_icon = tk.PhotoImage(file='smkimg/y8.png')
y9_icon = tk.PhotoImage(file='smkimg/y9.png')
y10_icon = tk.PhotoImage(file='smkimg/y10.png')
y11_icon = tk.PhotoImage(file='smkimg/y11.png')
y12_icon = tk.PhotoImage(file='smkimg/y12.png')
y13_icon = tk.PhotoImage(file='smkimg/y13.png')
clubs_poster_icon = tk.PhotoImage(file='smkimg/culbs_poster.png')
speak_icon = tk.PhotoImage(file='smkimg/speakers.png')
why_matters_icon = tk.PhotoImage(file='smkimg/why it matters.png')
voices_share = tk.PhotoImage(file='smkimg/voices.png')
head_of_clubs = tk.PhotoImage(file='smkimg/head_clubs.png')
timetable_icon = tk.PhotoImage(file='smkimg/studtimetable.png')
punctuality_icon = tk.PhotoImage(file='smkimg/punct.png')
assignment_icon = tk.PhotoImage(file='smkimg/assignments.png')
attendance_icon = tk.PhotoImage(file='smkimg/attend.png')
achieve_icon = tk.PhotoImage(file='smkimg/achievements.png')
behaviour_team_icon = tk.PhotoImage(file="smkimg/behaviour_team.png")
mental_health_team_icon = tk.PhotoImage(file="smkimg/mentalhicon.png")
future_careers_team_icon = tk.PhotoImage(file="smkimg/futureCar.png")
personal_development_team_icon = tk.PhotoImage(file="smkimg/personalDev.png")
turtoring_team_icon = tk.PhotoImage(file="smkimg/tutoring_team.png")
library_team_icon = tk.PhotoImage(file="smkimg/library.png")
study_link_icon = tk.PhotoImage(file="smkimg/studyLinks.png")
Book_studyRoom_icon = tk.PhotoImage(file="smkimg/bookRoom.png")
computer_science_icon = tk.PhotoImage(file="smkimg/Computer Science.png")
wellbeing_bg_icon = tk.PhotoImage(file="smkimg/wellbeingbg.png")
mental_bg = tk.PhotoImage(file="smkimg/mental.png")
lesson_bg = tk.PhotoImage(file="smkimg/lesson.png")
safe_bg   = ImageTk.PhotoImage(file="smkimg/safe.png")
bursary_bg = tk.PhotoImage(file="smkimg/bursaryyy.png")
behave_bg = tk.PhotoImage(file="smkimg/behave.png")
personal_bg = tk.PhotoImage(file="smkimg/persondev.png")
turtoring_bg = tk.PhotoImage(file="smkimg/tur.png")
future_careers_bg = tk.PhotoImage(file="smkimg/fut.png")
visitors_map = tk.PhotoImage(file="smkimg/v_map.png")
security_workers = tk.PhotoImage(file="smkimg/secure.png")
lost_n_found = tk.PhotoImage(file="smkimg/lost n found.png")
visitors_card_icon = tk.PhotoImage(file="smkimg/visitors_card_id.png")

add_student_pic_icon = tk.PhotoImage(file='smkimg/addstud.png')

#check teahers passwords

def valid_teacher_password(pw):
    upper = sum(1 for c in pw if c.isupper())
    lower = sum(1 for c in pw if c.islower())
    digits = sum(1 for c in pw if c.isdigit())
    symbols = sum(1 for c in pw if c in string.punctuation)

    return (
        upper == 1 and
        lower == 2 and
        digits == 3 and
        symbols == 2 and
        len(pw) == 8
    )

TEACHER_PASSWORDS = {
    "Year 1":  "Dee345&*",
    "Year 2":  "Ccc123!!",
    "Year 3":  "Wss594£*",
    "Year 4":  "Z33re&1*",
    "Year 5":  "L890r$e*",
    "Year 6":  "Fff555!*",
    "Year 7":  "Jkk594??",
    "Year 8":  "Ooy600@!",
    "Year 9":  "Nnq209%$",
    "Year 10": "Ggh677@&",
    "Year 11": "T7t6t4@%",
    "Library": "Plr403$#",
    "Year 12": "Erv218£!",
    "Year 13": "Deq952%#",
}

#subjects

MATHS_SCIENCES = [
    "Mathematics",
    "Further Mathematics",
    "Biology",
    "Chemistry",
    "Physics",
    "Computer Science",
    "Psychology",
    "Environmental Science"
]

HUMANITIES = [
    "English Literature",
    "History",
    "Geography",
    "Economics",
    "Sociology",
    "Politics",
    "Philosophy",
    "Religious Studies"
]

LANGUAGES = [
    "French",
    "Spanish",
    "German",
    "Italian",
    "Mandarin",
    "Arabic",
    "English",
    "Latin",
    "Greek"
]

ARTS = [
    "Art & Design",
    "Photography",
    "Media Studies",
    "Music",
    "Drama"
]

SPORT_APPLIED = [
    "Physical Education",
    "Sports Studies",
    "Health & Social Care"
]

TECHNOLOGY = [
    "Design & Technology",
    "Engineering",
    "ICT",
    "Digital Technology"
]

ALL_SUBJECTS = (
    MATHS_SCIENCES
    + HUMANITIES
    + LANGUAGES
    + ARTS
    + SPORT_APPLIED
    + TECHNOLOGY
)


announcements_feed = []
TEACHER_PROFILES = {}

#bookings
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday"]
ONE_ONE_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

IN_PERSON_TIME = "5:00 PM - 6:00 PM"
ONLINE_TIME = "5:30 PM - 6:30 PM"
FRIDAY_TIME = "6:00 PM - 7:00 PM"

selected_year = tk.StringVar()
selected_subjects = []
subject_vars = []

#colourful button
def pastel_color(key: str) -> str:
    h = hashlib.md5(key.encode()).hexdigest()
    r = 160 + (int(h[0:2], 16) % 80)
    g = 160 + (int(h[2:4], 16) % 80)
    b = 160 + (int(h[4:6], 16) % 80)
    return f"#{r:02x}{g:02x}{b:02x}"

def student_login_success(student_id):
    global CURRENT_STUDENT_ID
    CURRENT_STUDENT_ID = student_id

#profile card for teachers
def show_teacher_profile(parent, year, subject):
    key = (year, subject)
            
    if key not in TEACHER_PROFILES:                
        return

    data = TEACHER_PROFILES[key]
                    
    card = tk.Frame(parent, bg="white", highlightbackground="black", highlightthickness=2)
    card.place(x=10, y=100, width=620, height=300)

    pic_lbl = tk.Label(card, image=data["photo"], bg="white")
    pic_lbl.image = data["photo"]
    pic_lbl.place(x=10, y=10)
            
    role_teah = tk.Label(card, text=f"Role: {data['role']}", font=("Comic Sans MS", 14, "bold"), bg="white")
    role_teah.place(x=230, y=10)
    info_lblll = tk.Label(card, text=data["info"], wraplength=360, justify="left", bg="white")
    info_lblll.place(x=230, y=50)

#databases
def init_database():

    if os.path.exists('student_accounts.db'):
        connection = sqlite3.connect('student_accounts.db')

        cursor = connection.cursor()

        cursor.execute("""
        SELECT * FROM data 
        """)

        connection.commit()
        print(cursor.fetchall())
        connection.close()
   
    else:

        connection = sqlite3.connect('student_accounts.db')

        cursor = connection.cursor()

        cursor.execute("""
        CREATE TABLE data(
        id_number text,
        password text,
        name text,
        age text,
        gender text,
        phone_number text,
        class text,
        email text,
        house text,
        image blob
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS announcements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT,
            message TEXT,
            created_at REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS club_applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            name TEXT,
            age TEXT,
            year TEXT,
            club TEXT,
            reason TEXT,
            submitted_at REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_hobbies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            hobby TEXT,
            hobby_date TEXT,
            start_time TEXT,
            end_time TEXT,
            feeling_during TEXT,
            feeling_after TEXT,
            created_at REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS club_members (
            student_id TEXT,
            club TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ict_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            name TEXT,
            message TEXT,
            sent_at REAL
        )
        """)

            
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ict_status_updates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            status TEXT,
            updated_at REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_room_bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            student_name TEXT,
            student_year INTEGER,
            reason TEXT,
            booking_date TEXT,
            start_time TEXT,
            duration INTEGER,
            room_number INTEGER,
            created_at REAL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sixth_form_subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            student_name TEXT NOT NULL,
            year TEXT NOT NULL,
            subject_1 TEXT NOT NULL,
            subject_2 TEXT NOT NULL,
            subject_3 TEXT NOT NULL
        );
        """)

        connection.commit()
        connection.close()
        


def setup_teacher_database():
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teacher_profiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        year TEXT,
        subject TEXT,
        role TEXT,
        info TEXT,
        image_path TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        year TEXT,
        subject TEXT,
        teacher_role TEXT,
        assignment_name TEXT,
        file_path TEXT,
        uploaded_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS student_timetable (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_year TEXT NOT NULL,
        day TEXT NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        subject TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        year TEXT NOT NULL,
        image TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_number TEXT NOT NULL,
        date TEXT NOT NULL,
        status TEXT NOT NULL,
        extra TEXT,
        UNIQUE(id_number, date)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teacher_answers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        assignment_id INTEGER,
        year TEXT,
        subject TEXT,
        answer_type TEXT,
        content TEXT,
        uploaded_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teacher_ratings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        teacher_id INTEGER,
        student_year TEXT,
        rating INTEGER,
        comment TEXT,
        created_at REAL
    )
    """)

    connection.commit()
    connection.close()

def save_timetable_entry(student_year, day, start_time, end_time, subject):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id FROM student_timetable
        WHERE student_year = ? AND day = ? AND start_time = ? AND end_time = ?
    """, (student_year, day, start_time, end_time))

    existing = cursor.fetchone()

    if existing:
        cursor.execute("""
            UPDATE student_timetable
            SET subject = ?
            WHERE student_year = ? AND day = ? AND start_time = ? AND end_time = ?
        """, (subject, student_year, day, start_time, end_time))
    else:
        cursor.execute("""
            INSERT INTO student_timetable (student_year, day, start_time, end_time, subject)
            VALUES (?, ?, ?, ?, ?)
        """, (student_year, day, start_time, end_time, subject))

    connection.commit()
    connection.close()


def get_timetable_for_year(student_year):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT day, start_time, end_time, subject
        FROM student_timetable
        WHERE student_year = ?
        ORDER BY
            CASE day
                WHEN 'Monday' THEN 1
                WHEN 'Tuesday' THEN 2
                WHEN 'Wednesday' THEN 3
                WHEN 'Thursday' THEN 4
                WHEN 'Friday' THEN 5
                ELSE 6
            END,
            start_time
    """, (student_year,))

    rows = cursor.fetchall()
    connection.close()
    return rows

def normalise_time(time_text):
    time_text = time_text.strip().lower().replace(" ", "")

    try:
        # Try 12-hour format (am/pm)
        return datetime.strptime(time_text, "%I:%M%p").strftime("%H:%M")
    except ValueError:
        try:
            # Try 24-hour format
            return datetime.strptime(time_text, "%H:%M").strftime("%H:%M")
        except ValueError:
            raise ValueError("Invalid time format")

def save_answer(year, subject, assignment_id, answer_type, content):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO teacher_answers (
            assignment_id, year, subject, answer_type, content, uploaded_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        assignment_id,
        year,
        subject,
        answer_type,
        content,
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))

    connection.commit()
    connection.close()

    message_box("Answer uploaded successfully")

def get_shared_uploaded_answers(student_year):

    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    year_clean = student_year.strip().lower().replace(" ", "")

    cursor.execute("""
        SELECT subject, answer_type, content, uploaded_at
        FROM teacher_answers
        WHERE LOWER(REPLACE(year,' ','')) = ?
        ORDER BY uploaded_at DESC
    """, (year_clean,))

    records = cursor.fetchall()
    connection.close()
    return records


def get_students_by_year(year):
    year = year.lower().replace(" ", "")

    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id_number, name, image
        FROM data
        WHERE LOWER(class) = LOWER(?)
    """, (year,))

    students = cursor.fetchall()
    connection.close()
    return students

def get_student_hobbies(student_id):
    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT hobby, hobby_date, start_time, end_time, feeling_during, feeling_after
        FROM student_hobbies
        WHERE student_id = ?
        ORDER BY created_at DESC
    """, (student_id,))

    rows = cursor.fetchall()
    connection.close()
    return rows

def save_student_hobby(student_id, hobby, hobby_date, start_time, end_time, feeling_during, feeling_after):
    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO student_hobbies
        (student_id, hobby, hobby_date, start_time, end_time, feeling_during, feeling_after, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        hobby,
        hobby_date,
        start_time,
        end_time,
        feeling_during,
        feeling_after,
        time.time()
    ))

    connection.commit()
    connection.close()

def save_attendance(id_number, status, extra):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO attendance (id_number, date, status, extra)
        VALUES (?, ?, ?, ?)
    """, (
        id_number,
        date.today().isoformat(),
        status,
        extra
    )) 

    connection.commit()
    connection.close()

    messagebox.showinfo("Saved", f"{id_number} → {status}")

def get_student_attendance(student_id):
    conn = sqlite3.connect("teachers.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT date, status, extra
        FROM attendance
        WHERE id_number = ?
        ORDER BY date DESC
    """, (student_id,))

    rows = cur.fetchall()
    conn.close()
    return rows

def get_student_punctuality():
    conn = sqlite3.connect("teachers.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            id_number,
            COUNT(*) AS late_count,
            SUM(CAST(extra AS INTEGER)) AS total_minutes
        FROM attendance
        WHERE status = 'late'
        GROUP BY id_number
        ORDER BY total_minutes DESC
    """)

    rows = cur.fetchall()
    conn.close()
    return rows

def get_uploaded_answers(student_year):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    year_clean = student_year.strip().lower().replace(" ", "")

    cursor.execute("""
        SELECT assignment_id, subject, answer_type, content, uploaded_at
        FROM teacher_answers
        WHERE LOWER(REPLACE(year, ' ', '')) = ?
        ORDER BY uploaded_at DESC
    """, (year_clean,))

    records = cursor.fetchall()
    connection.close()
    return records

def get_marked_attendance():
    conn = sqlite3.connect("teachers.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT id_number, date, status, extra
        FROM attendance
        ORDER BY date DESC
    """)

    records = cur.fetchall()
    conn.close()
    return records


def check_id_already_exists(id_number):
    connection = sqlite3.connect('student_accounts.db')

    cursor = connection.cursor()

    cursor.execute(f"""
        SELECT id_number FROM data WHERE id_number == '{id_number}'        
        """)

    connection.commit()
    reponse = cursor.fetchall()
    connection.close()

    return reponse

def check_valid_password(id_number, password):
    connection = sqlite3.connect('student_accounts.db')

    cursor = connection.cursor()

    cursor.execute(f"""
        SELECT id_number, password FROM data WHERE id_number == '{id_number}' AND password == '{password}'
        """)

    connection.commit()
    reponse = cursor.fetchall()
    connection.close()

    return reponse

def achievement_database():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            student_class TEXT NOT NULL,
            achievement TEXT NOT NULL,
            reason TEXT,
            date_received TEXT NOT NULL,
            image_path TEXT
        )
    """)

    connection.commit()
    connection.close()


def get_all_achievements():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_name, student_class, achievement, reason, date_received, image_path
        FROM achievements
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()
    return records

def security_workers_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_workers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT,
            age TEXT,
            dob TEXT,
            gender TEXT,
            phone_number TEXT,
            email TEXT,
            image_path TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_security_worker(full_name, age, dob, gender, phone_number, email, image_path):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO security_workers
        (full_name, age, dob, gender, phone_number, email, image_path)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name,
        age,
        dob,
        gender,
        phone_number,
        email,
        image_path
    ))

    connection.commit()
    connection.close()

def get_all_security_workers():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT full_name, age, dob, gender, phone_number, email, image_path
        FROM security_workers
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows

def lost_found_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lost_found_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT,
            found_at TEXT,
            found_by TEXT,
            date_found TEXT,
            time_found TEXT,
            description TEXT,
            image_path TEXT,
            status TEXT DEFAULT 'Lost item',
            created_at REAL
        )
    """)

    connection.commit()
    connection.close()


def save_lost_found_item(item_name, found_at, found_by, date_found, time_found, description, image_path):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO lost_found_items
        (item_name, found_at, found_by, date_found, time_found, description, image_path, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        item_name,
        found_at,
        found_by,
        date_found,
        time_found,
        description,
        image_path,
        time.time()
    ))

    connection.commit()
    connection.close()


def get_all_lost_found_items():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT item_name, found_at, found_by, date_found, time_found, description, image_path, status
        FROM lost_found_items
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows

def create_group_tutoring_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS group_tutoring_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            student_year TEXT,
            subject TEXT,
            reason TEXT,
            date_requested TEXT
        )
    """)
    connection.commit()
    connection.close()

def count_lost_items():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM lost_found_items WHERE status='Lost item'")
    count = cursor.fetchone()[0]

    connection.close()
    return count

def returned_items_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS returned_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT,
            found_at TEXT,
            found_by TEXT,
            date_found TEXT,
            time_found TEXT,
            description TEXT,
            image_path TEXT,
            status TEXT,
            returned_on TEXT
        )
    """)

    connection.commit()
    connection.close()

def move_item_to_returned(item_name, found_at, found_by, date_found, time_found):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT item_name, found_at, found_by, date_found, time_found, description, image_path, status
        FROM lost_found_items
        WHERE item_name = ?
          AND found_at = ?
          AND found_by = ?
          AND date_found = ?
          AND time_found = ?
    """, (item_name, found_at, found_by, date_found, time_found))

    row = cursor.fetchone()

    if row:
        cursor.execute("""
            INSERT INTO returned_items
            (item_name, found_at, found_by, date_found, time_found, description, image_path, status, returned_on)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row[0], row[1], row[2], row[3], row[4],
            row[5], row[6], row[7],
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ))

        cursor.execute("""
            DELETE FROM lost_found_items
            WHERE item_name = ?
              AND found_at = ?
              AND found_by = ?
              AND date_found = ?
              AND time_found = ?
        """, (item_name, found_at, found_by, date_found, time_found))

    connection.commit()
    connection.close()

def count_returned_items():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM returned_items")
    count = cursor.fetchone()[0]

    connection.close()
    return count

def confiscated_items_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS confiscated_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT,
            confiscated_by TEXT,
            typed_confiscated_thing TEXT,
            reason TEXT,
            date_confiscated TEXT,
            time_confiscated TEXT,
            description TEXT,
            image_path TEXT,
            created_at REAL
        )
    """)

    connection.commit()
    connection.close()


def save_confiscated_item(item_name, typed_confiscated_thing, confiscated_by, reason, date_confiscated, time_confiscated, description, image_path):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO confiscated_items
        (item_name, typed_confiscated_thing, confiscated_by, reason, date_confiscated, time_confiscated, description, image_path, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        item_name,
        typed_confiscated_thing,
        confiscated_by,
        reason,
        date_confiscated,
        time_confiscated,
        description,
        image_path,
        time.time()
    ))

    connection.commit()
    connection.close()

def count_confiscated_items():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM confiscated_items")
    count = cursor.fetchone()[0]

    connection.close()
    return count

def save_study_room_booking(student_id, student_name, student_year, reason, booking_date, start_time, duration, room_number):

    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO study_room_bookings
        (student_id, student_name, student_year,
        reason, booking_date, start_time, duration, room_number,created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        student_name,
        student_year,
        reason,
        booking_date,
        start_time,
        duration,
        room_number,
        time.time()
    ))

    connection.commit()
    connection.close()

def get_study_room_booking_count():
    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM study_room_bookings
    """)

    count = cursor.fetchone()[0]
    connection.close()
    return count

def get_all_study_room_bookings():
    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, student_name, student_year,
               booking_date, start_time, duration, reason
        FROM study_room_bookings
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows


def get_room_availability(date, start_time, duration):
    conn = sqlite3.connect("student_accounts.db")
    cur = conn.cursor()

    start = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end = start + timedelta(hours=float(duration))

    cur.execute("""
        SELECT room_number, booking_date, start_time, duration
        FROM study_room_bookings
        WHERE booking_date = ?
    """, (date,))

    occupied = {i: [] for i in range(1, 31)}

    for room, d, t, dur in cur.fetchall():
        s = datetime.strptime(f"{d} {t}", "%Y-%m-%d %H:%M")
        e = s + timedelta(hours=float(dur))
        occupied[room].append((s, e))

    conn.close()

    available = []
    full = []

    for room in range(1, 31):
        clash = any(start < e and end > s for s, e in occupied[room])
        if clash:
            full.append(room)
        else:
            available.append(room)

    return available, full

def java_students_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS java_students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            year INTEGER,
            reason TEXT,
            new_to_java TEXT,
            projects_done TEXT
        )
    """)

    connection.commit()
    connection.close()

def is_book_reserved(book_id):
    today = date.today().isoformat()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, expires_on
        FROM book_reservations
        WHERE book_id = ? AND expires_on >= ?
    """, (book_id, today))

    row = cursor.fetchone()
    connection.close()

    return row

def save_java_student(name, age, year, reason, new_to_java, projects_done):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO java_students
        (name, age, year, reason, new_to_java, projects_done)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, year, reason, new_to_java, projects_done))

    connection.commit()
    connection.close()

def python_students_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS python_students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            year INTEGER,
            reason TEXT,
            new_to_python TEXT,
            projects_done TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_by_student(name, age, year, reason, new_to_python, projects_done):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO python_students
        (name, age, year, reason, new_to_python, projects_done)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, year, reason, new_to_python, projects_done))

    connection.commit()
    connection.close()

def html_css_students_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS html_css_students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            year INTEGER,
            reason TEXT,
            new_to_html_css TEXT,
            projects_done TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_html_css_student(name, age, year, reason, new_to_html_css, projects_done):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO html_css_students
        (name, age, year, reason, new_to_html_css, projects_done)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, year, reason, new_to_html_css, projects_done))

    connection.commit()
    connection.close()


def csharp_students_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS csharp_students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            year INTEGER,
            reason TEXT,
            new_to_csharp TEXT,
            projects_done TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_csharp_student(name, age, year, reason, new_to_csharp, projects_done):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO csharp_students
        (name, age, year, reason, new_to_csharp, projects_done)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, year, reason, new_to_csharp, projects_done))

    connection.commit()
    connection.close()

def library_books_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS library_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id TEXT UNIQUE,
            genre TEXT,
            title TEXT,
            author TEXT,
            published_date TEXT,
            awards_won TEXT,
            age_appropriate TEXT,
            day_added TEXT,
            image_path TEXT,
            clicks INTEGER DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()

def save_library_book(book_id, genre, title, author, published_date, awards_won, age_appropriate, image_path):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO library_books
        (book_id, genre, title, author, published_date,
         awards_won, age_appropriate, day_added, image_path, clicks)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
    """, (
        book_id,
        genre,
        title,
        author,
        published_date,
        awards_won,
        age_appropriate,
        date.today().isoformat(),
        image_path
    ))

    connection.commit()
    connection.close()


def get_total_books_count():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM library_books")
    count = cursor.fetchone()[0]

    connection.close()
    return count

def get_genre_counts():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT genre, COUNT(*)
        FROM library_books
        GROUP BY genre
        ORDER BY genre
    """)

    data = cursor.fetchall()
    connection.close()
    return data

def book_reservations_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS book_reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id TEXT,
            student_id TEXT,
            reserved_on TEXT,
            expires_on TEXT
        )
    """)

    connection.commit()
    connection.close()

def get_all_books():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT book_id, title, author, image_path
        FROM library_books
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows

def get_book_details(book_id):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM library_books
        WHERE book_id=?
    """, (book_id,))

    book = cursor.fetchone()
    connection.close()
    return book

def clear_expired_reservations():
    today = date.today().isoformat()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM book_reservations
        WHERE expires_on < ?
    """, (today,))

    connection.commit()
    connection.close()

def is_book_reserved(book_id):
    today = date.today().isoformat()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, expires_on
        FROM book_reservations
        WHERE book_id = ? AND expires_on >= ?
    """, (book_id, today))

    row = cursor.fetchone()
    connection.close()

    return row

def get_available_books_count():
    today = date.today().isoformat()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM library_books
        WHERE book_id NOT IN (
            SELECT book_id
            FROM borrowed_books
        )
        AND book_id NOT IN (
            SELECT book_id
            FROM book_reservations
            WHERE expires_on >= ?
        )
    """, (today,))

    count = cursor.fetchone()[0]
    connection.close()
    return count

def borrowed_books_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS borrowed_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id TEXT,
            student_id TEXT,
            borrowed_on TEXT,
            due_on TEXT
        )
    """)

    connection.commit()
    connection.close()

RESET_HOURS = 9
RESET_SECONDS = RESET_HOURS * 60 * 60

def task_db():
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS task_status (
            role TEXT NOT NULL,
            task_text TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0,
            done_at REAL,
            PRIMARY KEY (role, task_text)
        )
    """)
    connection.commit()
    connection.close()


def set_task_status(role, task_text, done: bool):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()

    if done:
        cursor.execute("""
            INSERT INTO task_status(role, task_text, done, done_at)
            VALUES(?, ?, 1, ?)
            ON CONFLICT(role, task_text)
            DO UPDATE SET done=1, done_at=excluded.done_at
        """, (role, task_text, time.time()))
    else:
        cursor.execute("""
            INSERT INTO task_status(role, task_text, done, done_at)
            VALUES(?, ?, 0, NULL)
            ON CONFLICT(role, task_text)
            DO UPDATE SET done=0, done_at=NULL
        """, (role, task_text))

    connection.commit()
    connection.close()


def load_role_status(role):
    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()
    cursor.execute("SELECT task_text, done, done_at FROM task_status WHERE role=?", (role,))
    rows = cursor.fetchall()
    connection.close()

    return {t: (bool(d), da) for t, d, da in rows}


def auto_unmark_old_done():
    cutoff = time.time() - RESET_SECONDS

    connection = sqlite3.connect("teachers.db")
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE task_status
        SET done=0, done_at=NULL
        WHERE done=1 AND done_at IS NOT NULL AND done_at <= ?
    """, (cutoff,))
    connection.commit()
    connection.close()

def borrow_book(book_id, student_id):
    borrowed_on = date.today()
    due_on = borrowed_on + timedelta(days=10)

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM book_reservations
        WHERE book_id = ?
    """, (book_id,))

    cursor.execute("""
        INSERT INTO borrowed_books
        (book_id, student_id, borrowed_on, due_on)
        VALUES (?, ?, ?, ?)
    """, (
        book_id,
        student_id,
        borrowed_on.isoformat(),
        due_on.isoformat()
    ))

    cursor.execute("DELETE FROM book_reservations WHERE book_id=?", (book_id,))

    connection.commit()
    connection.close()

    messagebox.showinfo(
        "Book Collected ✅",
        f"Student {student_id} must return the book in 10 days."
    )

def get_borrowed_books_count():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM borrowed_books
    """)

    count = cursor.fetchone()[0]
    connection.close()
    return count

def is_book_borrowed(book_id):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, due_on
        FROM borrowed_books
        WHERE book_id = ?
    """, (book_id,))

    row = cursor.fetchone()
    connection.close()
    return row


def alerts_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,      -- NULL means "all students"
            message TEXT,
            created_on TEXT,
            read INTEGER DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()

def add_alert(student_id, message):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT 1 FROM alerts
        WHERE message = ? AND created_on = ?
    """, (message, date.today().isoformat()))

    if cursor.fetchone():
        connection.close()
        return 

    cursor.execute("""
        INSERT INTO alerts (student_id, message, created_on)
        VALUES (?, ?, ?)
    """, (
        student_id,
        message,
        date.today().isoformat()
    ))

    connection.commit()
    connection.close()


def check_reservation_alerts():
    today = date.today()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT r.book_id, b.title, r.expires_on
        FROM book_reservations r
        JOIN library_books b ON r.book_id = b.book_id
    """)

    rows = cursor.fetchall()
    connection.close()

    for book_id, title, expires_on in rows:
        expires = date.fromisoformat(expires_on)
        days_left = (expires - today).days

        if days_left == 1:  # day 2 of 3
            add_alert(
                None,
                f"⏰ Reservation ending soon!\nBook: {title}\nID: {book_id}"
            )


def check_borrowed_alerts():
    today = date.today()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT bb.book_id, b.title, bb.student_id, bb.due_on
        FROM borrowed_books bb
        JOIN library_books b ON bb.book_id = b.book_id
    """)

    rows = cursor.fetchall()
    connection.close()

    for book_id, title, student_id, due_on in rows:
        due = date.fromisoformat(due_on)
        days_left = (due - today).days

        if days_left == 1:  # day 9
            add_alert(
                student_id,
                f"⚠️ Renew or return book tomorrow!\nBook: {title}\nID: {book_id}"
            )

def load_alerts():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT message, created_on
        FROM alerts
        ORDER BY created_on DESC
    """)

    alerts = cursor.fetchall()
    connection.close()
    return alerts

def load_all_alerts():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, message, created_on
        FROM alerts
        ORDER BY created_on DESC
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows

def can_renew_book(book_id, student_id):
    today = date.today()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT due_on
        FROM borrowed_books
        WHERE book_id=? AND student_id=?
    """, (book_id, student_id))

    row = cursor.fetchone()
    connection.close()

    if not row:
        return False, None

    due_on = date.fromisoformat(row[0])
    days_left = (due_on - today).days

    return days_left == 1, due_on  


def renew_book(book_id, student_id):
    can_renew, old_due = can_renew_book(book_id, student_id)

    if not can_renew:
        messagebox.showerror(
            "Cannot Renew",
            "Books can only be renewed on the 9th day."
        )
        return

    new_due = date.today() + timedelta(days=11)

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE borrowed_books
        SET due_on=?
        WHERE book_id=? AND student_id=?
    """, (
        new_due.isoformat(),
        book_id,
        student_id
    ))

    cursor.execute("""
        DELETE FROM alerts
        WHERE student_id=? AND message LIKE ?
    """, (
        student_id,
        f"%{book_id}%"
    ))

    connection.commit()
    connection.close()

    messagebox.showinfo(
        "Renewed ✅",
        f"Book renewed.\nReturn in the next 11 days.\nNew due date: {new_due}"
    )


def get_borrowed_books_for_student(student_id):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT 
            bb.book_id,
            lb.title,
            bb.due_on
        FROM borrowed_books bb
        JOIN library_books lb ON bb.book_id = lb.book_id
        WHERE bb.student_id = ?
    """, (student_id,))

    rows = cursor.fetchall()
    connection.close()
    return rows

def increment_book_click(book_id):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE library_books
        SET clicks = clicks + 1
        WHERE book_id = ?
    """, (book_id,))

    connection.commit()
    connection.close()

def get_trending_books(limit=9):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT book_id, title, author, image_path
        FROM library_books
        ORDER BY clicks DESC
        LIMIT ?
    """, (limit,))

    books = cursor.fetchall()
    connection.close()
    return books

def renew_book(book_id, student_id):
    today = date.today()
    new_due = today + timedelta(days=11)

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE borrowed_books
        SET due_on = ?
        WHERE book_id = ? AND student_id = ?
    """, (
        new_due.isoformat(),
        book_id,
        student_id
    ))

    connection.commit()
    connection.close()

    add_alert(
        student_id,
        f"🔄 BOOK RENEWED\n"
        f"Book ID: {book_id}\n"
        f"New return date: {new_due}"
    )

    message_box("Book renewed successfully")

def history_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS borrow_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id TEXT,
            student_id TEXT,
            borrowed_on TEXT,
            days_kept INTEGER,
            return_condition TEXT,
            notes TEXT
        )
    """)

    connection.commit()
    connection.close()

def return_book(book_id, student_id, condition, notes):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT borrowed_on
        FROM borrowed_books
        WHERE book_id=? AND student_id=?
    """, (book_id, student_id))

    borrowed_on = cursor.fetchone()[0]

    days_kept = (date.today() - date.fromisoformat(borrowed_on)).days

    cursor.execute("""
        INSERT INTO borrow_history
        (book_id, student_id, borrowed_on, days_kept, return_condition, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        book_id,
        student_id,
        borrowed_on,
        days_kept,
        condition,
        notes
    ))

    cursor.execute("""
        DELETE FROM borrowed_books
        WHERE book_id=? AND student_id=?
    """, (book_id, student_id))

    connection.commit()
    connection.close()

def get_overdue_books():
    today = date.today()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT bb.book_id, bb.student_id, bb.due_on, lb.title
        FROM borrowed_books bb
        JOIN library_books lb ON bb.book_id = lb.book_id
        WHERE date(bb.due_on) < date(?)
    """, (today.isoformat(),))

    overdue = cursor.fetchall()
    connection.close()

    return overdue

def check_overdue_alerts():
    overdue_books = get_overdue_books()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    for book_id, student_id, due_on, title in overdue_books:
        message = (
            f"⚠️ OVERDUE BOOK\n\n"
            f"Book: {title}\n"
            f"Book ID: {book_id}\n"
            f"Student ID: {student_id}\n"
            f"Due on: {due_on}"
        )

        cursor.execute("""
            SELECT 1 FROM alerts
            WHERE student_id = ? AND message = ?
        """, (student_id, message))

        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO alerts (student_id, message, created_on)
                VALUES (?, ?, ?)
            """, (student_id, message, date.today().isoformat()))

    connection.commit()
    connection.close()

def get_top_readers(limit=10):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_id, COUNT(*) AS total_borrowed
        FROM borrow_history
        GROUP BY student_id
        ORDER BY total_borrowed DESC
        LIMIT ?
    """, (limit,))

    readers = cursor.fetchall()
    connection.close()
    return readers

def search_books_by_title(keyword):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT book_id, title
        FROM library_books
        WHERE title LIKE ?
        ORDER BY title
        LIMIT 20
    """, (f"%{keyword}%",))

    results = cursor.fetchall()
    connection.close()
    return results

def get_monthly_stats():
    today = date.today()
    month_start = today.replace(day=1).isoformat()

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM borrow_history
        WHERE borrowed_on >= ?
    """, (month_start,))
    borrowed_this_month = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(DISTINCT student_id)
        FROM borrow_history
        WHERE borrowed_on >= ?
    """, (month_start,))
    monthly_readers = cursor.fetchone()[0]

    avg_books = 0
    if monthly_readers > 0:
        avg_books = round(borrowed_this_month / monthly_readers, 2)

    cursor.execute("""
        SELECT COUNT(*)
        FROM library_books
        WHERE day_added >= ?
    """, (month_start,))
    books_added = cursor.fetchone()[0]

    connection.close()

    return {
        "borrowed": borrowed_this_month,
        "avg": avg_books,
        "added": books_added,
        "readers": monthly_readers
    }

def group_tutoring_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS group_tutoring (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            lesson_type TEXT,      -- Online / In-person
            day TEXT,              -- Monday - Thursday
            time_slot TEXT,        -- 5:00-6:00 or 5:30-6:30
            subject TEXT,
            booked_on TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_group_booking(student_id, lesson_type, day, subject):
    time_slot = IN_PERSON_TIME if lesson_type == "In-person" else ONLINE_TIME

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO group_tutoring
        (student_id, lesson_type, day, time_slot, subject, booked_on)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        lesson_type,
        day,
        time_slot,
        subject,
        date.today().isoformat()
    ))

    connection.commit()
    connection.close()

def one_one_tutoring_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS one_one_tutoring (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            lesson_type TEXT,
            day TEXT,
            time_slot TEXT,
            subject TEXT,
            booked_on TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_one_one_booking(student_id, lesson_type, day, subject):
    if day == "Friday":
        time_slot = FRIDAY_TIME
    else:
        time_slot = IN_PERSON_TIME if lesson_type == "In-person" else ONLINE_TIME

    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO one_one_tutoring
        (student_id, lesson_type, day, time_slot, subject, booked_on)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        lesson_type,
        day,
        time_slot,
        subject,
        date.today().isoformat()
    ))

    connection.commit()
    connection.close()

def future_careers_table():
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS future_careers_appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            year TEXT NOT NULL,
            dob TEXT NOT NULL,
            day TEXT NOT NULL,
            time_slot TEXT NOT NULL,
            booked_on TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def save_future_careers_booking(name, year, dob, day, time_slot):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO future_careers_appointments
        (student_name, year, dob, day, time_slot, booked_on)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        year,
        dob,
        day,
        time_slot,
        date.today().isoformat()
    ))

    connection.commit()
    connection.close()


def save_sixth_form_subjects(student_id, student_name, year, subjects):
    connection = sqlite3.connect("student_accounts.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO sixth_form_subjects
        (student_id, student_name, year, subject_1, subject_2, subject_3)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        student_name,
        year,
        subjects[0],
        subjects[1],
        subjects[2]
    ))

    connection.commit()
    connection.close()

def visitor_database():
    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS visitors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        password TEXT NOT NULL UNIQUE,
        visitor_type TEXT NOT NULL,
        company TEXT,
        email text,
        reason TEXT NOT NULL,
        visiting TEXT NOT NULL,
        duration TEXT NOT NULL,
        image_path TEXT NOT NULL,
        signed_in_at TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS visitor_messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        visitor_name TEXT,
        message TEXT,
        sent_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff_replies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        visitor_name TEXT,
        reply_text TEXT,
        sent_at TEXT
    )  
    """)

    connection.commit()
    connection.close()

def save_visitor(full_name, email, password, visitor_type, company, reason, visiting, duration, image_path):

    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO visitors (
                full_name, password, visitor_type,
                company, reason, visiting, duration, email,
                image_path, signed_in_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            full_name,
            password,
            visitor_type,
            company,
            reason,
            visiting,
            duration,
            email,
            image_path,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ))

        connection.commit()
        message_box("Visitor access created successfully")

    except sqlite3.IntegrityError:
        message_box("This password already exists.\nChoose a different one.")

    finally:
        connection.close()

def validate_visitor_login(full_name, password):
    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, visitor_type, company
        FROM visitors
        WHERE full_name = ? AND password = ?
    """, (full_name, password))

    visitor = cursor.fetchone()
    connection.close()

    return visitor

def get_visitor_details(full_name):
    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT full_name, email, visitor_type, company,
               reason, visiting, duration, image_path
        FROM visitors
        WHERE full_name = ?
    """, (full_name,))

    row = cursor.fetchone()
    connection.close()

    return row

def save_visitor_message(visitor_name, message):
    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO visitor_messages (visitor_name, message, sent_at)
        VALUES (?, ?, ?)
    """, (
        visitor_name,
        message,
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))

    connection.commit()
    connection.close()

def get_visitor_messages():
    connection = sqlite3.connect("visitors.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT visitor_name, message, sent_at
        FROM visitor_messages
        ORDER BY sent_at DESC
    """)

    messages = cursor.fetchall()
    connection.close()
    return messages

def delete_visitor(visitor_name):
    connection = sqlite3.connect("school_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM visitors
        WHERE name = ?
    """, (visitor_name,))

    connection.commit()
    connection.close()

def send_message(visitor_name, message_text):

    conn = sqlite3.connect("visitors.db")
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO visitor_messages (visitor_name, message, sent_at)
        VALUES (?, ?, ?)
    """, (
        visitor_name,
        message_text,
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))

    conn.commit()
    conn.close()

def add_data(id_number, password, name, age, gender, phone_number, student_class, email, house, pic_data):

    connection = sqlite3.connect('student_accounts.db')

    cursor = connection.cursor()

    cursor.execute(f"""
    INSERT INTO data VALUES('{id_number}', '{password}', '{name}', '{age}', '{gender}', '{phone_number}', '{student_class}', '{email}', '{house}', ?)
    """, [pic_data])

    connection.commit()
    connection.close()

#Confrimation boxes

def confirmation_box(message):
    
    answer = tk.BooleanVar()
    answer.set(False)
    
    def action(ans):
        answer.set(ans)
        configuration_box_fm.destroy()
    configuration_box_fm =tk.Frame(root, highlightbackground='green', highlightthickness=4)
    
    message_lb = tk.Label(configuration_box_fm, text=message, font=('Bold', 15))
    message_lb.pack(pady=20)
    
    cancel_btn = tk.Button(configuration_box_fm, text='Cancel', font=('Bold', 15), bd=0, bg='limegreen', fg='white', command=lambda: action(False))
    cancel_btn.place(x=50, y=160)
    
    yes_btn = tk.Button(configuration_box_fm, text='Yes', font=('Bold', 15), bd=0, bg='limegreen', fg='white', command=lambda: action(True))
    yes_btn.place(x=190, y=160, width=80)
    
    configuration_box_fm.place(x=100, y=120, width=400, height=300)

    root.wait_window(configuration_box_fm)
    return answer.get()

#message boxes
def message_box(message):
    message_box_fm =tk.Frame(root, highlightbackground='green', highlightthickness=4)

    close_btn = tk.Button(message_box_fm, text='✖️', bd=0, font=('Bold', 12), bg='limegreen', command=lambda: message_box_fm.destroy())
    close_btn.place(x=290, y=5)

    message_lb =tk.Label(message_box_fm, text=message, font=('Bold', 15))
    message_lb.pack(pady=50)

    message_box_fm.place(x=100, y=120, width=420, height=300)

#student id card
def draw_student_card(student_pic_path, student_data):

    labels = """
ID Number:
Name:
Age:
Gender:
Class:
House:
Email:
"""       

    student_card = Image.open('smkimg/card.jpg')
    pic = Image.open(student_pic_path).resize((130, 130))

    student_card.paste(pic, (30, 65))

    draw = ImageDraw.Draw(student_card)
    heading_font = ImageFont.truetype('bahnschrift', 25)
    labels_font = ImageFont.truetype('arial', 15)
    data_font = ImageFont.truetype('arial', 15)

    draw.text(xy=(80, 40), text='RBS STUDENT CARD', fill=(0, 0, 0), font=heading_font)

    draw.multiline_text(xy=(30, 180), text=labels, fill=(0, 0, 0), font=labels_font, spacing=10)
    
    draw.multiline_text(xy=(120, 180), text=student_data, fill=(0, 0, 0), font=data_font, spacing=10)

    return student_card

#display student card

def student_card_page(student_card_obj, bypass_stud_login_page=False):

    def save_student_card():
        path = askdirectory()
        
        if path:
            print(path)

            student_card_obj.save(f'{path}/student_card.png')

    def print_student_card():
        path = askdirectory()
        
        if path:
            print(path)

            student_card_obj.save(f'{path}/student_card.png')

            win32api.ShellExecute(0, 'print', f'{path}/student_card.png', None, '.', 0)
    
    def close_page():
        student_card_page_fm.destroy()

        if not bypass_stud_login_page:
            root.update()
            student_login_page()
    
    student_card_img = ImageTk.PhotoImage(student_card_obj)

    student_card_page_fm = tk.Frame(root, highlightbackground='orange', highlightthickness=4)

    heading_lb = tk.Label(student_card_page_fm, text='Student Card', bg='orange', fg='black', font=('Bold', 18))
    heading_lb.place(x=0, y=0, width=400)

    close_btn = tk.Button(student_card_page_fm, text='✖️', bg='orange', fg='black', font=('Bold', 13), bd=0, command=close_page)
    close_btn.place(x=370, y=0)

    student_card_lb = tk.Label(student_card_page_fm, image=student_card_img)
    student_card_lb.place(x=5, y=50)

    student_card_lb.image = student_card_img

    save_student_card_btn = tk.Button(student_card_page_fm, text='Save Student Card', bg='orange', fg='black', font=('Bold', 15), bd=1, command=save_student_card)
    save_student_card_btn.place(x=10, y=450)

    print_student_card_btn = tk.Button(student_card_page_fm, text='print card', bg='orange', fg='black', font=('Bold', 15), bd=1, command=print_student_card)
    print_student_card_btn.place(x=270, y=450)

    student_card_page_fm.place(x=50, y=30, width=400, height=500)


#Welcome users
def welcome_page():
    
    def forward_to_student_login_page():
        welcome_page_fm.destroy()
        root.update()
        student_login_page()
        
    def forward_to_staff_login_page():
        welcome_page_fm.destroy()
        root.update()
        staff_login_page()
        
    def forward_to_visitor_login_page():
        welcome_page_fm.destroy()
        root.update()
        visitor_login_page()
        
    def forward_to_add_student_page():
        welcome_page_fm.destroy()
        root.update()
        add_student_page()
    
    welcome_page_fm = tk.Frame(root, highlightbackground='red', highlightthickness=4)
    root.update_idletasks()
    welcome_page_fm.place(relx=0.5,  rely=0.5, anchor="center", width=420, height=440)

    heading_lb = tk.Label(welcome_page_fm, text='Rainbow Bright School', bg='indigo', fg='white', font=('Bold', 20))
    heading_lb.place(x=0, y=0, width=412)

    login_student_img = tk.Button(welcome_page_fm, image=login_student_icon, bd=0, command=forward_to_student_login_page)
    login_student_img.place(x=0, y=50, width=200)

    login_student_btn = tk.Button(welcome_page_fm, text='login student', bg='orange', fg='black', font=('Bold', 17), bd=0, command=forward_to_student_login_page)
    login_student_btn.place(x=150, y=70, width=200)

    login_staff_img = tk.Button(welcome_page_fm, image=login_staff_icon, bd=0,  command=forward_to_staff_login_page)
    login_staff_img.place(x=0, y=150, width=200)

    login_staff_btn = tk.Button(welcome_page_fm, text='login staff', bg='yellow', fg='black', font=('Bold', 17), bd=0, command=forward_to_staff_login_page)
    login_staff_btn.place(x=150, y=160, width=200)

    add_student_img = tk.Button(welcome_page_fm, image=add_student_icon, bd=0, command=forward_to_add_student_page)
    add_student_img.place(x=0, y=240, width=200)

    add_student_btn = tk.Button(welcome_page_fm, text='login new student', bg='limegreen', fg='black', font=('Bold', 17), bd=0, command=forward_to_add_student_page)
    add_student_btn.place(x=150, y=250, width=200)

    visitor_img = tk.Button(welcome_page_fm, image=visitor_icon, bd=0, command=forward_to_visitor_login_page)
    visitor_img.place(x=0, y=340, width=200)

    visitor_btn = tk.Button(welcome_page_fm, text='login visitor', bg='blue', fg='black', font=('Bold', 17), bd=0, command=forward_to_visitor_login_page)
    visitor_btn.place(x=150, y=350, width=200)

#enable users to recieve emails
def sendmail_to_student(email, message, subject):
    smtp_server = "smtp.gmail.com"
    smtp_port = 587

    username = my_email.email_address
    password = my_email.password

    msg = MIMEMultipart()

    msg["Subject"] = subject
    msg["From"] = username
    msg["To"] = email
    msg.attach(MIMEText(_text=message, _subtype="html"))
    
    smtp_connection = smtplib.SMTP(host=smtp_server, port=smtp_port)
    smtp_connection.starttls()
    smtp_connection.login(user=username, password=password)
    smtp_connection.sendmail(from_addr=username, to_addrs=email, msg=msg.as_string())
    smtp_connection.quit()

#enable students to recover their password through email
def forget_password_page():

    
    def recover_password():

        if check_id_already_exists(id_number=student_id_ent.get()):
            print('Correct Id')

            connection = sqlite3.connect('student_accounts.db')
            cursor = connection.cursor()

            cursor.execute(f"""
            SELECT password FROM data WHERE id_number == '{student_id_ent.get()}'
            """)

            connection.commit()

            recovered_password = cursor.fetchall()[0][0]

            cursor.execute(f"""
            SELECT email FROM data WHERE id_number == '{student_id_ent.get()}'
            """)

            connection.commit()
            student_email = cursor.fetchall()[0][0]

            connection.close()

            confirmation = confirmation_box(message=f"""An email with your password will
be sent to : {student_email}
Do You Want To Continue?""")
            
            if confirmation:
                msg = f"""<h1> Your Password is:</h1>
                <h2>{recovered_password}</h2>
                <p>Copy password and save somewhere secure on your phone</p>"""
                sendmail_to_student(email=student_email, message=msg, subject='password recovery')

        else:
            print('Incorrect id')
            message_box(message='!invalid ID number')


    forget_password_page_fm = tk.Frame(root, highlightbackground='orange', highlightthickness=4)

    heading_lb = tk.Label(forget_password_page_fm, text='Forgot Password Page', bg='orange', fg='black', font=('Bold', 18))
    heading_lb.place(x=0, y=0, width=390)

    close_btn = tk.Button(forget_password_page_fm, text='✖️', bg='orange', fg='black', font=('Bold', 13), bd=0, command=lambda: forget_password_page_fm.destroy())
    close_btn.place(x=360, y=0)

    student_id_lb = tk.Label(forget_password_page_fm, text='Enter Student ID Number', font=('Bold', 15))
    student_id_lb.place(x=75, y=40)

    student_id_ent = tk.Entry(forget_password_page_fm, font=('Bold', 15), justify=tk.CENTER)
    student_id_ent.place(x=75, y=70, width=240)

    info_lb = tk.Label(forget_password_page_fm, text='An email will be sent to recover your password.', font=('Bold', 12), wraplength=300, justify=tk.LEFT)
    info_lb.place(x=75, y=110)

    next_btn = tk.Button(forget_password_page_fm, text='Next', font=('Bold', 15), bg='orange', fg='black', command=recover_password)
    next_btn.place(x=130, y=200, width=90)

    forget_password_page_fm.place(x=75, y=120, width=390, height=290)

def fetch_student_data(query):
    # This function connects to the student database, executes a given SQL query,
    # retrieves all matching records, and returns the results as a list of rows.

    connection = sqlite3.connect('student_accounts.db')
    cursor = connection.cursor()

    cursor.execute(query)

    connection.commit()
    response = cursor.fetchall()
    connection.close()

    return response

#student section of the system
def student_dashboard(student_id):

    #deletes old announcements
    def old_announcements():
        connection = sqlite3.connect("student_accounts.db")
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS announcements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT,
                message TEXT,
                created_at REAL
            )
        """)

        ten_hours_ago = time.time() - (10 * 60 * 60)

        cursor.execute(
            "DELETE FROM announcements WHERE created_at < ?",
            (ten_hours_ago,)
        )

        connection.commit()
        connection.close()

    old_announcements()

    student_tasks = []
    student_hobbies = []
    student_events = []

    #geting students information
    get_student_details = fetch_student_data(f"""
        SELECT name, age, gender, class, house, email 
        FROM data 
        WHERE id_number = '{student_id}'
    """)
    student_year = get_student_details[0][3]

    get_student_pic = fetch_student_data(f"""
        SELECT image 
        FROM data 
        WHERE id_number = '{student_id}'
    """)

    student_pic = BytesIO(get_student_pic[0][0])

    #exit students section
    def logout():

        confirm = confirmation_box(message='DO YOU WANT TO \n LOGOUT OF YOUR ACCOUNT?')

        if confirm:
            dashboard_fm.destroy()
            options_fm.destroy()
            welcome_page()
            root.update()

    #switch between pages
    def switch (indicator, page):
        hello_btn_indicator.config(bg='black')
        home_btn_indicator.config(bg='black')
        student_card_btn_indicator.config(bg='black')
        progress_btn_indicator.config(bg='black')
        support_btn_indicator.config(bg='black')
        study_centre_btn_indicator.config(bg='black')
        security_btn_indicator.config(bg='black')
        exam_btn_indicator.config(bg='black')
        delete_account_btn_indicator.config(bg='red')
        logout_btn_indicator.config(bg='red')
        

        indicator.config(bg='white')

        for child in pages_fm.winfo_children():
            child.destroy()
            root.update()

        page()
       
    dashboard_fm = tk.Frame(root, highlightbackground='orange', highlightthickness=5)

    options_fm = tk.Frame(root, highlightbackground='orange', highlightthickness=5, bg="#5e5d5d")

    hello_btn = tk.Button(options_fm, text='Welcome', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=hello_btn_indicator, page=hello_page))
    hello_btn.place(x=10, y=30)

    hello_btn_indicator =  tk.Label(options_fm, bg='black')
    hello_btn_indicator.place(x=5, y=30, width=3, height=40)

    home_btn = tk.Button(options_fm, text='Home', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=home_btn_indicator, page=home_page))
    home_btn.place(x=10, y=90)

    home_btn_indicator =  tk.Label(options_fm, bg='black')
    home_btn_indicator.place(x=5, y=90, width=3, height=40)

    student_card_btn = tk.Button(options_fm, text='Student Card', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=student_card_btn_indicator, page=dashboard_student_card_page))
    student_card_btn.place(x=10, y=150)

    student_card_btn_indicator =  tk.Label(options_fm, bg='black')
    student_card_btn_indicator.place(x=5, y=150, width=3, height=40)

    progress_btn = tk.Button(options_fm, text='Progress', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=progress_btn_indicator, page=progress_page))
    progress_btn.place(x=10, y=210)

    progress_btn_indicator =  tk.Label(options_fm, bg='black')
    progress_btn_indicator.place(x=5, y=210, width=3, height=40)

    support_btn = tk.Button(options_fm, text='Support', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=support_btn_indicator, page=support_page))
    support_btn.place(x=10, y=270)

    support_btn_indicator =  tk.Label(options_fm, bg='black')
    support_btn_indicator.place(x=5, y=270, width=3, height=40)

    study_centre_btn = tk.Button(options_fm, text='Study Centre', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=study_centre_btn_indicator, page=study_centre_page))
    study_centre_btn.place(x=10, y=330)

    study_centre_btn_indicator =  tk.Label(options_fm, bg='black')
    study_centre_btn_indicator.place(x=5, y=330, width=3, height=40)

    security_btn = tk.Button(options_fm, text='Security', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=security_btn_indicator, page=security_page))
    security_btn.place(x=10, y=390)

    security_btn_indicator =  tk.Label(options_fm, bg='black')
    security_btn_indicator.place(x=5, y=390, width=3, height=40)

    exam_btn = tk.Button(options_fm, text='EXAM', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=exam_btn_indicator, page=exam_page))
    exam_btn.place(x=10, y=450)

    exam_btn_indicator =  tk.Label(options_fm, bg='black')
    exam_btn_indicator.place(x=5, y=450, width=3, height=40)

    delete_account_btn = tk.Button(options_fm, text='Delete Account', font=('Bold', 18), fg='orange', bg='black', bd=0, command=lambda: switch(indicator=delete_account_btn_indicator, page=delete_account_page))
    delete_account_btn.place(x=10, y=510)

    delete_account_btn_indicator =  tk.Label(options_fm, bg='red')
    delete_account_btn_indicator.place(x=5, y=510, width=3, height=40)

    logout_btn = tk.Button(options_fm, text='Log-out', font=('Bold', 18), fg='orange', bg='black', bd=0, command=logout)
    logout_btn.place(x=10, y=570)

    logout_btn_indicator =  tk.Label(options_fm, bg='red')
    logout_btn_indicator.place(x=5, y=510, width=3, height=40)
    
    options_fm.place(x=30, y=10, width=200, height=645)

    #welcome students to their section
    def hello_page():

        student_pic_image_obj = Image.open(student_pic)
        size = 150
        mask = Image.new(mode='L', size=(size, size))

        draw_circle = ImageDraw.Draw(im=mask)
        draw_circle.ellipse(xy=(0, 0, size, size), fill=255, outline=True)

        output = ImageOps.fit(image=student_pic_image_obj, size=mask.size, centering=(1, 1))

        output.putalpha(mask)

        student_picture = ImageTk.PhotoImage(output)

        hello_page_fm = tk.Frame(pages_fm)

        student_pic_lb = tk.Label(hello_page_fm, image=student_picture)
        student_pic_lb.image = student_picture
        student_pic_lb.place(x=10, y=10)

        hi_lb = tk.Label(hello_page_fm, text=f'WELCOME {get_student_details[0][0]}', font=('Bold', 18))
        hi_lb.place(x=190, y=70)

        #display their information
        student_details= f"""
student id: {student_id}\n
name: {get_student_details[0][0]}\n
Age: {get_student_details[0][1]}\n
Gender: {get_student_details[0][2]}\n
Year: {get_student_details[0][3]}\n
House: {get_student_details[0][4]}\n
Email: {get_student_details[0][5]}
"""
        student_details_lb = tk.Label(hello_page_fm, text=student_details, font=('Bold', 15), justify=tk.LEFT)
        student_details_lb.place(x=20, y=170)

        hello_page_fm.pack(fill=tk.BOTH, expand=True)

    def home_page():
        #create features students may need in their daily school life.

        def tasks_frame():

            tasks_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            tasks_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(tasks_fm, text="❌", bg="orange", command=tasks_fm.destroy)
            close_btn.place(x=550, y=10)

            todo_ent = tk.Entry(tasks_fm, font=('Comic Sans MS', 12), width=40, highlightthickness=3, highlightbackground='orange')
            todo_ent.place(x=10, y=90)

            #to-do-list feature enables students to keep track of their tasks.
            def add_task():
                task = todo_ent.get().strip()
                if task:
                    student_tasks.append(task) 
                    task_box.insert(tk.END, task)
                    todo_ent.delete(0, tk.END)
                    update_info_task_lb.config(text="Task added")
                else:
                    update_info_task_lb.config(text="Enter a task first")

            def delete_task():
                selected = task_box.curselection()
                if not selected:
                    update_info_task_lb.config(text="Select a task to delete")
                    return

                index = selected[0]
                task_box.delete(index)
                student_tasks.pop(index)
                update_info_task_lb.config(text="Task deleted")

            def clear_all_tasks():
                task_box.delete(0, tk.END)
                student_tasks.clear() 
                update_info_task_lb.config(text="All tasks cleared")

            def mark_done():
                selected = task_box.curselection()

                if not selected:
                    update_info_task_lb.config(text="Select a task to mark as done")
                    return

                index = selected[0]
                task_text = task_box.get(index)

                if task_text.startswith("✔"):
                    update_info_task_lb.config(text="Task already marked as done")
                    return

                new_text = "✔ " + task_text
                task_box.delete(index)
                task_box.insert(index, new_text)

                student_tasks[index] = new_text 
                update_info_task_lb.config(text="Task marked as done")

            def show_selected_task(event):
                selected = task_box.curselection()
                if selected:
                    update_info_task_lb.config(
                    text=f"Selected: {task_box.get(selected[0])}")

            make_tasks_lb = tk.Label(tasks_fm, text='Make tasks and complete them', font=('Comic Sans MS', 18), bg='orange')
            make_tasks_lb.place(x=10, y=10)

            add_ent_btn = tk.Button(tasks_fm, text='Add Task', font=('Comic Sans MS', 12), bg='orange', command=add_task)
            add_ent_btn.place(x=450, y=90)
        
            task_box = tk.Listbox(tasks_fm, font=('Comic Sans MS', 12), width=40, height=15, highlightbackground='orange', highlightthickness=4)
            task_box.place(x=10, y=150)

            for task in student_tasks:
                task_box.insert(tk.END, task)

            task_box.bind("<<ListboxSelect>>", show_selected_task)
         
            task_scrollbar = tk.Scrollbar(tasks_fm)
            task_scrollbar.place(x=420, y=150, height=370)
            task_box.config(yscrollcommand=task_scrollbar.set)
            task_scrollbar.config(command=task_box.yview)

            update_info_task_lb = tk.Label(tasks_fm, text="", font=('Comic Sans MS', 12), bg='grey', fg='blue')
            update_info_task_lb.place(x=320, y=530)

            mark_done_task_btn = tk.Button(tasks_fm, text="Done", font=('Comic Sans MS', 12), bg='orange', command=mark_done)
            mark_done_task_btn.place(x=220, y=530)

            delete_task_btn = tk.Button(tasks_fm, text="Delete", font=('Comic Sans MS', 12), bg='red', command=delete_task)
            delete_task_btn.place(x=120, y=530)

            clear_all_tasks_btn = tk.Button(tasks_fm, text="Clear all", font=('Comic Sans MS', 12), bg='orange', command=clear_all_tasks)
            clear_all_tasks_btn.place(x=10, y=530)

        def hobbies_frame():
            #students can track their hobbies

            hobbies_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            hobbies_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(hobbies_fm, text="❌", bg="orange", command=hobbies_fm.destroy)
            close_btn.place(x=550, y=10)

            track_hobbies_lb = tk.Label(hobbies_fm, text='Track all hobbies', font=('Comic Sans MS', 15), bg='orange')
            track_hobbies_lb.place(x=10, y=10)

            add_hobby = tk.Label(hobbies_fm, text="Add Hobby", font=("Comic Sans MS", 12), bg="orange")
            add_hobby.place(x=10, y=60, width=260)

            hobby_lb = tk.Label(hobbies_fm, text="Hobby", font=("Comic Sans MS", 12), bg='orange')
            hobby_lb.place(x=10, y=100)

            hobby_ent = tk.Entry(hobbies_fm, highlightbackground='orange', highlightthickness=2)
            hobby_ent.place(x=70, y=100, width=200)

            hobby_date = tk.Label(hobbies_fm, text="Date", font=("Comic Sans MS", 12), bg='orange')
            hobby_date.place(x=340, y=100)

            date_ent = tk.Entry(hobbies_fm, highlightbackground='orange', highlightthickness=2)
            date_ent.place(x=390, y=100, width=200)

            start_time = tk.Label(hobbies_fm, text="Start Time", font=("Comic Sans MS", 12), bg='orange')
            start_time.place(x=10, y=140)

            start_ent = tk.Entry(hobbies_fm, highlightbackground='orange', highlightthickness=2)
            start_ent.place(x=110, y=140, width=150)

            end_ent_time = tk.Label(hobbies_fm, text="End Time", font=("Comic Sans MS", 12), bg='orange')
            end_ent_time.place(x=340, y=140)

            end_ent = tk.Entry(hobbies_fm, highlightbackground='orange', highlightthickness=2)
            end_ent.place(x=420, y=140, width=150)

            feeling_during_lb = tk.Label(hobbies_fm, text="Feeling During", font=("Comic Sans MS", 12), bg='orange')
            feeling_during_lb.place(x=10, y=180)
            feeling_during = ttk.Combobox(
            hobbies_fm, values=["Happy", "Calm", "Excited", "Tired", "Stressed"])
            feeling_during.place(x=140, y=180, width=150)

            feeling_after_lb = tk.Label(hobbies_fm, text="Feeling After", font=("Comic Sans MS", 12), bg='orange')
            feeling_after_lb.place(x=320, y=180)
            feeling_after = ttk.Combobox(hobbies_fm, values=["Relaxed", "Happy", "Proud", "Tired"])
            feeling_after.place(x=430, y=180, width=150)

            hobby_save = tk.Label(hobbies_fm, text="Saved Hobbies", font=("Comic Sans MS", 14), bg="orange")
            hobby_save.place(x=10, y=240, width=300)
            
            columns = ("Hobby", "Date", "Start", "End", "During", "After")
            hobbies_table = ttk.Treeview(hobbies_fm, columns=columns, show="headings", height=15)
            for col in columns:
                hobbies_table.heading(col, text=col)
                hobbies_table.column(col, width=80)

            hobbies_table.place(x=10, y=300, width=550, height=280)

            hobby_scrollbar = tk.Scrollbar(hobbies_fm, orient="vertical", command=hobbies_table.yview)
            hobby_scrollbar.place(x=540, y=300, height=280)

            hobbies_table.configure(yscrollcommand=hobby_scrollbar.set)

            def load_hobbies():
                hobbies_table.delete(*hobbies_table.get_children())

                saved_hobbies = get_student_hobbies(student_id)

                for row in saved_hobbies:
                    hobbies_table.insert("", tk.END, values=row)

            def save_hobby():
                hobby_name = hobby_ent.get().strip()
                hobby_date_value = date_ent.get().strip()
                start_value = start_ent.get().strip()
                end_value = end_ent.get().strip()
                during_value = feeling_during.get().strip()
                after_value = feeling_after.get().strip()

                if not hobby_name:
                    message_box("Please enter a hobby.")
                    return

                save_student_hobby(
                    student_id,
                    hobby_name,
                    hobby_date_value,
                    start_value,
                    end_value,
                    during_value,
                    after_value
                )

                hobby_ent.delete(0, tk.END)
                date_ent.delete(0, tk.END)
                start_ent.delete(0, tk.END)
                end_ent.delete(0, tk.END)
                feeling_during.set("")
                feeling_after.set("")

                load_hobbies()
                messagebox.showinfo("Saved", "Hobby saved successfully.")

            save_hobby_btn = tk.Button(hobbies_fm, text="Save Hobby", bg="red", font=("Comic Sans MS", 12), command=save_hobby)
            save_hobby_btn.place(x=400, y=240)
            load_hobbies()

        def events_frame():
            #simple feature that enables student to view clander and days off
            events_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            events_fm.place(x=5, y=5, width=600, height=600)

            event_close = tk.Button(events_fm, text="❌", bg="orange", command=events_fm.destroy)
            event_close.place(x=550, y=10)

            event_title = tk.Label(events_fm, text="School Calendar", font=("Comic Sans MS", 16), bg="orange")
            event_title.place(x=10, y=10)

            calendar.setfirstweekday(calendar.MONDAY)
            current_year = date.today().year
            current_month = date.today().month
            
            cal_box = tk.Text(events_fm, font=("Courier New", 12), width=30, height=8, highlightbackground="orange", highlightthickness=2)
            cal_box.place(x=150, y=80)
            
            def update_calendar():
                cal_box.config(state="normal")
                cal_box.delete("1.0", tk.END)
                cal_text = calendar.month(current_year, current_month, w=3)
                cal_box.insert(tk.END, cal_text)
                cal_box.config(state="disabled")

            def next_month():
                nonlocal current_month, current_year
                if current_month == 12:
                    current_month = 1
                    current_year += 1
                else:
                    current_month += 1
                update_calendar()
                
            def prev_month():
                nonlocal current_month, current_year
                if current_month == 1:
                    current_month = 12
                    current_year -= 1
                else:
                    current_month -= 1
                update_calendar()
                
            previous_btn = tk.Button(events_fm, text="◀", font=("Comic Sans MS", 16), bg="orange", command=prev_month)
            previous_btn.place(x=80, y=120)
            next_btn = tk.Button(events_fm, text="▶", font=("Comic Sans MS", 16), bg="orange", command=next_month)
            next_btn.place(x=480, y=120)
            update_calendar()

            def sc_holiday():
                holiday_fm = tk.Frame(events_fm, bg="white", highlightbackground="black", highlightthickness=2)
                holiday_fm.place(x=5, y=5, width=600, height=600)

                holiday_close = tk.Button(holiday_fm, text="❌", bg="orange", command=holiday_fm.destroy)
                holiday_close.place(x=550, y=10)

                school_holidays = [
                    "Autumn Half Term (October)",
                    "Christmas Holidays (Late December – Early January)",
                    "Spring Half Term (February)",
                    "Easter Holidays (March / April)",
                    "Summer Half Term (May / Early June)",
                    "Summer Holidays (Late July – Early September)"
                ]
                y_position = 60
                
                for task in school_holidays:
                    lbl = tk.Label(holiday_fm, text="• " + task, font=('Bold', 18), bg="white", anchor="w", wraplength=580,  width=55)
                    lbl.place(x=10, y=y_position)

                    y_position += 30

            def bank_stud():
                bank_stud_fm = tk.Frame(events_fm, bg="white", highlightbackground="black", highlightthickness=2)
                bank_stud_fm.place(x=5, y=5, width=600, height=600)

                bank_stud_close = tk.Button(bank_stud_fm, text="❌", bg="orange", command=bank_stud_fm.destroy)
                bank_stud_close.place(x=550, y=10)

                bank_stud = [
                    "New Year’s Day – 1 January",
                    "Good Friday – March / April (date changes each year)",
                    "Easter Monday – March / April (date changes each year)",
                    "Early May Bank Holiday – May (first Monday)",
                    "Spring Bank Holiday – May (last Monday)",
                    "Summer Bank Holiday – August (last Monday)"
                    "Christmas Day – 25 December"
                    "Boxing Day – 26 December"
                ]

                y_position = 60
                
                for task in bank_stud:
                    lbl = tk.Label(bank_stud_fm, text="• " + task, font=('Bold', 15), bg="white", anchor="w", wraplength=580,  width=55)
                    lbl.place(x=10, y=y_position)

                    y_position += 40

            def cultural_stud():
                cultural_stud_fm = tk.Frame(events_fm, bg="white", highlightbackground="black", highlightthickness=2)
                cultural_stud_fm.place(x=5, y=5, width=600, height=600)

                cultural_stud_close = tk.Button(cultural_stud_fm, text="❌", bg="orange", command=cultural_stud_fm.destroy)
                cultural_stud_close.place(x=550, y=10)

                cultural_religious_holidays = [
                    "Ramadan (March – April)",
                    "Eid al-Fitr (March – April)",
                    "Eid al-Adha (June – July)",
                    "Diwali (October – November)",
                    "Holi (March)",
                    "Vaisakhi (13 or 14 April)",
                    "Navratri (September – October)",
                    "Hanukkah (November – December)",
                    "Rosh Hashanah (September)",
                    "Yom Kippur (September – October)",
                    "Passover / Pesach (March – April)",
                    "Chinese New Year (January – February)",
                    "Mid-Autumn Festival (September – Oct.)",
                    "Christmas Day (25 December)",
                    "Easter Sunday (March – April)",
                    "Good Friday (March – April)",
                    "Palm Sunday (March – April)",
                    "Black History Month (October)",
                    "Pride Month (June)",
                    "International Women’s Day (8 March)",
                    "World Religion Day (January)",
                    "World Refugee Day (20 June)"
                ]

                y_position = 50
                x_position = 30
            
                half = len(cultural_religious_holidays) // 2

                for index, task in enumerate(cultural_religious_holidays):
                    if index == half:
                        x_position = 300   
                        y_position = 50 
                    lbl = tk.Label(cultural_stud_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580,  width=55)
                    lbl.place(x=x_position, y=y_position)
                    y_position += 30

            def awareness_stud():
                awareness_stud_fm = tk.Frame(events_fm, bg="white", highlightbackground="black", highlightthickness=2)
                awareness_stud_fm.place(x=5, y=5, width=600, height=600)

                awareness_stud_close = tk.Button(awareness_stud_fm, text="❌", bg="orange", command=awareness_stud_fm.destroy)
                awareness_stud_close.place(x=550, y=10)

                awareness_days = [
                    "World Religion Day (Jan.)",
                    "Holocaust Memorial Day (Jan.)",
                    "Data Protection Day (Jan.)",
                    "Safer Internet Day (Feb.)",
                    "Children’s Mental Health Week (Feb.)",
                    "LGBT+ History Month (Feb.)",
                    "World Book Day (March)",
                    "International Women’s Day (March)",
                    "Red Nose Day / Comic Relief (March)",
                    "British Science Week (March)",
                    "Neurodiversity Celebration Week (March)",
                    "Autism Acceptance Month (April)",
                    "World Earth Day (April)",
                    "Stephen Lawrence Day (April)",
                    "Mental Health Awareness Week (May)",
                    "Deaf Awareness Week (May)",
                    "National Numeracy Day (May)",
                    "Walk to School Week (May)",
                    "Pride Month (June)",
                    "Thank a Teacher Day (June)",
                    "Refugee Week (June)",
                    "National School Sports Week (June)",
                    "Disability Pride Month (July)",
                    "Anti-Bullying Ambassador Events (July)",
                    "European Day of Languages (Sep.)",
                    "Black History Month (Oct.)",
                    "World Mental Health Day (Oct.)",
                    "Anti-Bullying Week (Oct./ Nov.)",
                    "Anti-Bullying Week (Nov.)",
                    "Children in Need (Nov.)",
                    "International Students’ Day (Nov.)",
                    "Remembrance Day (Nov.)",
                    "Human Rights Day (Dec.)",
                ]

                y_position = 50
                x_position = 0
            
                half = len(awareness_days) // 2

                for index, task in enumerate(awareness_days):
                    if index == half:
                        x_position = 300   
                        y_position = 50 
                    lbl = tk.Label(awareness_stud_fm , text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580,  width=55)
                    lbl.place(x=x_position, y=y_position)
                    y_position += 30

            def school_stud():
                sch_stud_fm = tk.Frame(events_fm, bg="white", highlightbackground="black", highlightthickness=2)
                sch_stud_fm.place(x=5, y=5, width=600, height=600)

                awareness_stud_close = tk.Button(sch_stud_fm, text="❌", bg="orange", command=sch_stud_fm.destroy)
                awareness_stud_close.place(x=550, y=10)
                
                school_specific_days = [
                    "INSET Day",
                    "Sports Day",
                    "Prize / Awards Day",
                    "Leavers’ Day",
                    "Transition Day (New Year Groups)",
                    "Careers Day",
                    "Careers / Enrichment Week",
                    "Student Appreciation / Celebration Day",
                    "Parents’ Evening",
                    "Open Evening / Open Day",
                    "School Trip Day",
                    "Year Group Assembly Day",
                    "Revision / Study Skills Day",
                    "Mock Exam Week",
                    "Curriculum Enrichment Day",
                    "Charity Fundraising Day",
                    "School Performance / Show Day",
                    "End of Term Celebration Day",
                    "School Council Election Day",
                    "Wellbeing / Mindfulness Day"
                ]

                y_position = 50
                x_position = 0
            
                half = len(school_specific_days) // 2

                for index, task in enumerate(school_specific_days):
                    if index == half:
                        x_position = 300   
                        y_position = 50 
                    lbl = tk.Label(sch_stud_fm , text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580,  width=55)
                    lbl.place(x=x_position, y=y_position)
                    y_position += 30


            intational_stud_day = tk.Button(events_fm, text='Offical school Holidays', bg='orange', font=("Comic Sans MS", 16), command=sc_holiday)
            intational_stud_day.place(x=10, y=250)
 
            bank_stud_day = tk.Button(events_fm, text='Public Holidays (Bank Holidays)', bg='orange', font=("Comic Sans MS", 16), command=bank_stud)           
            bank_stud_day.place(x=10, y=310)

            awareness_stud_day = tk.Button(events_fm, text='Awareness Days', bg='orange', font=("Comic Sans MS", 16), command=awareness_stud)
            awareness_stud_day.place(x=10, y=370)

            cultural_stud_day = tk.Button(events_fm, text='Cultural holidays', bg='orange', font=("Comic Sans MS", 16), command=cultural_stud)
            cultural_stud_day.place(x=10, y=430)

            school_stud_day = tk.Button(events_fm, text='School-Specific holidays', bg='orange', font=("Comic Sans MS", 16), command=school_stud)
            school_stud_day.place(x=10, y=490)

        def bbc():
            webbrowser.open(
                "https://www.bbc.co.uk/"
            )
        
        def sky():
            webbrowser.open(
                "https://news.sky.com/uk"
            )

        def itv():
            webbrowser.open(
                "https://www.itv.com/news"
            )

        def cnn():
            webbrowser.open(
                "https://edition.cnn.com/"
            )

        def channel():
            webbrowser.open(
                "https://www.channel4.com/news/"
            )
        
        def five():
            webbrowser.open(
                "https://www.channel5.com/5-news"
            )
        
        def sch_news():

            #displays school announcements and third party news outlets

            sch_news_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            sch_news_fm.place(x=5, y=5, width=600, height=600)

            sch_news_close = tk.Button(sch_news_fm, text="❌", bg="orange", command=sch_news_fm.destroy)
            sch_news_close.place(x=550, y=10)

            sch_news_title = tk.Label(sch_news_fm, text="School News", font=("Comic Sans MS", 16), bg="orange")
            sch_news_title.place(x=10, y=10)

            bbc_news = tk.Label(sch_news_fm, text='BBC NEWS', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w')
            bbc_news.place(x=10, y=50)
            bbc_news.bind("<Button-1>", lambda e: bbc())

            sky_news = tk.Label(sch_news_fm, text='SKY NEWS', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w')
            sky_news.place(x=150, y=50)
            sky_news.bind("<Button-1>", lambda e: sky())

            itv_news = tk.Label(sch_news_fm, text='ITV NEWS', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w')
            itv_news.place(x=290, y=50)
            itv_news.bind("<Button-1>", lambda e: itv())

            five_news = tk.Label(sch_news_fm, text='5 News', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w')
            five_news.place(x=430, y=50)
            five_news.bind("<Button-1>", lambda e: five())

            channel_news = tk.Label(sch_news_fm, text='Channel 4 News', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w')
            channel_news.place(x=10, y=100)
            channel_news.bind("<Button-1>", lambda e: channel())

            cnn_news = tk.Label(sch_news_fm, text='CNN', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w',)
            cnn_news.place(x=190, y=100)
            cnn_news.bind("<Button-1>", lambda e: cnn())

            news_box = tk.Text(sch_news_fm, font=("Arial", 12), wrap="word", highlightbackground="orange", highlightthickness=2)
            news_box.place(x=10, y=150, width=580, height=400)
            
            connection = sqlite3.connect("student_accounts.db")
            cursor = connection.cursor()
            cursor.execute("SELECT subject, message FROM announcements ORDER BY created_at DESC")
            rows = cursor.fetchall()
            connection.close()

            news_box.config(state="normal")
            news_box.delete("1.0", tk.END)

            for subject, message in rows:
                news_box.insert(tk.END, f"{subject}\n{message}\n{'-'*40}\n")

            news_box.config(state="disabled")

        def job_cv():
            webbrowser.open(
                "https://www.livecareer.co.uk/lp/lukrsmlp09.aspx?utm_source=google&utm_medium=sem&utm_campaign=167812242&utm_term=free%20cv%20maker&network=g&device=c&adposition=&adgroupid=10186085442&placement=&adid=704237907997&gad_source=1&gad_campaignid=167812242&gbraid=0AAAAADnhQlNw8HvHAdKzmBzLium_aS3Sw&gclid=CjwKCAiAvaLLBhBFEiwAYCNTf8O611Y7DTxmRrRtUyA-5WUGvqH7hYz5BDJ8C6tnOA80RTasR0MzXRoCe_gQAvD_BwE"
            )


        def job_indeed():
            webbrowser.open(
                "https://uk.indeed.com/"
            )

        def job_reed():
            webbrowser.open(
                "https://uk.indeed.com/"
            )

        def job_totaljobs():
            webbrowser.open(
                "https://www.totaljobs.com/?cid=SEA_BG_UK-TJ-BRAND---E%7C%5BA%5D_c_total%20jobs--%7CBRAND001--_totaljobs_FP_RSA1&loc_interest=&loc_physical=69209&s_kwcid=AL!7101!10!76622411582134!!!!76622556238673!!662608352!1225956481502289&ef_id=b50b434c6e1d153233a72a25fcb871f2:G:s%E2%80%8B&adjust_t=1j9t5pmn_1jwapkzh&msclkid=b50b434c6e1d153233a72a25fcb871f2"
            )
        
        def job_cv_library():
            webbrowser.open(
                "https://www.cv-library.co.uk/"
            )

        def job_glassdoor():
            webbrowser.open(
                "https://www.glassdoor.co.uk/index.htm"
            )

        def linkedIn():
            webbrowser.open(
                "https://www.linkedin.com/?trk=guest_homepage-basic_nav-header-logo"
            )

        def adzuna():
            webbrowser.open(
                "https://www.adzuna.co.uk/"
            )

        def whatjobs():
            webbrowser.open(
                "https://uk.whatjobs.com/?logo=true"
            )

        def monster():
            webbrowser.open(
                "https://www.monster.co.uk/"
            )

        def findsjob():
            webbrowser.open(
                "https://www.gov.uk/find-a-job"
            )

        def theguardian():
            webbrowser.open(
                "https://jobs.theguardian.com/"
            )

        def thejobsboard():
            webbrowser.open(
                "https://www.thejobsboard.co.uk/"
            )

        def job():
            #encourage student to rapre for the workforce
            stud_job_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            stud_job_fm.place(x=5, y=5, width=600, height=600)

            stud_job_close = tk.Button(stud_job_fm, text="❌", bg="orange", command=stud_job_fm.destroy)
            stud_job_close.place(x=550, y=10)

            stud_job_title = tk.Label(stud_job_fm, text="Jobs for students 16 and over only", font=("Comic Sans MS", 20), bg="orange")
            stud_job_title.place(x=0, y=0)

            stud_job_cv = tk.Button(stud_job_fm, text="MAKE A CV", bg="red", font=("Comic Sans MS", 16), command=job_cv)
            stud_job_cv.place(x=100, y=70)

            stud_find_job = tk.Label(stud_job_fm, text="Find A Job", font=("Comic Sans MS", 16), bg="orange")
            stud_find_job.place(x=10, y=150)

            stud_job_indeed = tk.Button(stud_job_fm, text="INDEED", font=("Comic Sans MS", 16), bg="blue", fg='white', command=job_indeed)
            stud_job_indeed.place(x=10, y=200)

            stud_job_reed = tk.Button(stud_job_fm, text="REED", font=("Comic Sans MS", 16), bg="blue", fg='white', command=job_reed)
            stud_job_reed.place(x=10, y=250)

            stud_job_totaljobs = tk.Button(stud_job_fm, text="Totaljobs", font=("Comic Sans MS", 16), bg="blue", fg='white', command=job_totaljobs)
            stud_job_totaljobs.place(x=10, y=300)

            stud_job_cv_library = tk.Button(stud_job_fm, text="CV-Library", font=("Comic Sans MS", 16), bg="blue", fg='white', command=job_cv_library)
            stud_job_cv_library.place(x=10, y=350)

            stud_job_glassdoor = tk.Button(stud_job_fm, text="Glassdoor", font=("Comic Sans MS", 16), bg="blue", fg='white', command=job_glassdoor)
            stud_job_glassdoor.place(x=10, y=400)

            stud_job_linkedIn = tk.Button(stud_job_fm, text="LinkedIn Jobs", font=("Comic Sans MS", 16), bg="blue", fg='white', command=linkedIn)
            stud_job_linkedIn.place(x=10, y=450)

            stud_job_adzuna = tk.Button(stud_job_fm, text="Adzuna", font=("Comic Sans MS", 16), bg="blue", fg='white', command=adzuna)
            stud_job_adzuna.place(x=300, y=200)

            stud_job_whats = tk.Button(stud_job_fm, text="Whatjobs", font=("Comic Sans MS", 16), bg="blue", fg='white', command=whatjobs)
            stud_job_whats.place(x=300, y=250)

            stud_job_guardian = tk.Button(stud_job_fm, text="Guardian Jobs", font=("Comic Sans MS", 16), bg="blue", fg='white', command=theguardian)
            stud_job_guardian.place(x=300, y=300)

            stud_job_monster = tk.Button(stud_job_fm, text="Monster UK", font=("Comic Sans MS", 16), bg="blue", fg='white', command=monster)
            stud_job_monster.place(x=300, y=350)

            stud_job_find = tk.Button(stud_job_fm, text="FindAjob", font=("Comic Sans MS", 16), bg="blue", fg='white', command=findsjob)
            stud_job_find.place(x=300, y=400)

            stud_job_jobsboard = tk.Button(stud_job_fm, text="The JobsBoard", font=("Comic Sans MS", 16), bg="blue", fg='white', command=thejobsboard)
            stud_job_jobsboard.place(x=300, y=450)

        def enrichment():
            #assit student in being better versions of their self
            def havesay():
                havesay_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                havesay_fm.place(x=5, y=5, width=600, height=600)

                havesay_close = tk.Button(havesay_fm, text="❌", bg="orange", command=havesay_fm.destroy)
                havesay_close.place(x=550, y=10)

                havesay_title = tk.Label(havesay_fm, text="Have your say", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                havesay_title.place(x=10, y=10)

                havesay_subtitle = tk.Label(havesay_fm, text="Want to be part of decision-making? \n Want to help make a real difference? \n Our school gives you the opportunity to speak up, share your ideas,\n and help shape school life.", font=("Comic Sans MS", 13), justify=tk.LEFT, bg="pink")
                havesay_subtitle.place(x=10, y=60)

                havesay_sec_subtitle = tk.Label(havesay_fm, text="You can get involved by becoming a:", font=("Comic Sans MS", 16), bg="limegreen")
                havesay_sec_subtitle.place(x=10, y=210)

                havesay_ty = [
                    "School Representative",
                    "Student Ambassador",
                    "Student Council Member",
                    "Peer Mentor",
                    "Wellbeing Champion",
                    "Eco / Sustainability Leader",
                    "Equality & Diversity Champion",
                    "Event or Fundraising Leader"
                ]

                y_position = 260
                
                for task in havesay_ty:
                    lbl = tk.Label(havesay_fm, text="• " + task, font=('Bold', 15), bg="white", fg='blue', anchor="w")
                    lbl.place(x=10, y=y_position)

                    y_position += 40

                havesay_ask = tk.Label(havesay_fm, text="If intrested inform \n teachers or headmaters", font=("Comic Sans MS", 16), bg="violet")
                havesay_ask.place(x=300, y=390)

            def societies():
                societies_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                societies_fm.place(x=5, y=5, width=600, height=600)

                societies_close = tk.Button(societies_fm, text="❌", bg="orange", command=societies_fm.destroy)
                societies_close.place(x=550, y=10)

                societies_title = tk.Label(societies_fm, text="Societies", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                societies_title.place(x=10, y=10)

                societies_subtitle = tk.Label(societies_fm, text="There are many more opportunities available at our school.\nWe have several societies and student-led groups that focus on\ndifferent interests, causes, and talents.\n\nThese groups give you the chance to meet new people, develop\n confidence, and make a positive difference in school life. You can join\n an existing society to get involved; or even create your own with\n the help of friends and staff. \n \nSome of our societies include:", justify=tk.LEFT, font=("Comic Sans MS", 13), bg="pink")
                societies_subtitle.place(x=0, y=60)

                societies_ty = [
                    "Student Council",
                    "School Representative Society",
                    "Student Ambassador Society",
                    "Equality & Diversity Society",
                    "Wellbeing & Mental Health Society",
                    "Eco & Sustainability Society",
                    "Charity & Fundraising Society",
                    "Cultural Awareness Society",
                    "Debate & Public Speaking Society",
                    "Peer Support Society",
                    "Leadership & Prefects Society",
                    "Community Outreach Society",
                    "Digital Safety & Online Responsibility",
                    "Anti-Bullying Society",
                    "Youth Voice & Consultation Society"
                ] 
                y_position = 320
                x_position = 0
            
                half = len(societies_ty) // 2

                for index, task in enumerate(societies_ty):
                    if index == half:
                        x_position = 300   
                        y_position = 320 
                    lbl = tk.Label(societies_fm , text="• " + task,  font=('Bold', 13), bg="white", fg='blue', anchor="w")
                    lbl.place(x=x_position, y=y_position)
                    y_position += 30

            def clubs():
                clubs_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                clubs_fm.place(x=5, y=5, width=600, height=600)

                clubs_close = tk.Button(clubs_fm, text="❌", bg="orange", command=clubs_fm.destroy)
                clubs_close.place(x=550, y=10)
                
                clubs_title = tk.Label(clubs_fm, text="Clubs", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                clubs_title.place(x=10, y=10)

                clubs_subtitle = tk.Label(clubs_fm, text="There are many opportunities available at our school beyond the\nclassroom. We offer a wide range of clubs that bring students together\naround shared interests, skills, and passions. School clubs are a great\nway to make new friends, build confidence, learn new skills, and enjoy\nsomething you care about outside of lessons. They also help you develop\nteamwork, leadership, and creativity. You can join an existing club to get\n involved straight away — or, if you have a new idea, you can even start\n your own club with the support of friends and staff.\nSome of our clubs include:", justify=tk.LEFT, font=("Comic Sans MS", 13), bg="pink")
                clubs_subtitle.place(x=0, y=60)

                clubs_pos = tk.Label(clubs_fm, image=clubs_poster_icon)
                clubs_pos.place(x=0, y=300)

            def events_guestspeakers():
                events_guestspeakers_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                events_guestspeakers_fm.place(x=5, y=5, width=600, height=600)

                events_guestspeakers_close = tk.Button(events_guestspeakers_fm, text="❌", bg="orange", command=events_guestspeakers_fm.destroy)
                events_guestspeakers_close.place(x=550, y=10)
                
                events_guestspeakers_title = tk.Label(events_guestspeakers_fm, text="Events and Guest Speakers", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                events_guestspeakers_title.place(x=10, y=10)

                events_guestspeakers_subtitle = tk.Label(events_guestspeakers_fm, text = "Keep an eye on the Announcements and News sections of this app.\nThroughout the year, people from different fields and organisations\nmay visit to share their stories, experiences, and advice.\n\nThere may also be special surprise visits — including festive\nfavourites like Santa and the Easter Bunny!\n\nMake sure you stay up to date with all upcoming events and take part in \nthe conversations.There’s always something exciting happening, and\n everyone is welcome to get involved", justify=tk.LEFT, font=("Comic Sans MS", 13), bg="pink")
                events_guestspeakers_subtitle.place(x=0, y=60)

                guestspeakers__pos = tk.Label(events_guestspeakers_fm, image=speak_icon)
                guestspeakers__pos.place(x=0, y=320)

            def why_matters():
                why_matters_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                why_matters_fm.place(x=5, y=5, width=600, height=600)

                why_matters_close = tk.Button(why_matters_fm, text="❌", bg="orange", command=why_matters_fm.destroy)
                why_matters_close.place(x=550, y=10)
                
                why_matters_title = tk.Label(why_matters_fm, text="Why It Matters", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                why_matters_title.place(x=10, y=0)

                why_matters_subtitle = tk.Label(why_matters_fm, text="Getting involved and enriched at school adds real value to your CV,\nmaking it more attractive to future employers. It shows that you are\na team player, willing to take initiative, and open to learning new skills\nwhile developing the ones you already have.\n\nBeing involved also helps you feel welcomed, confident, and part of a \ncommunity where you truly belong. So don’t just come to school to\nattend lessons — be part of it, get involved, make memories,\n and enjoy the journey.", justify=tk.LEFT, font=("Comic Sans MS", 13), bg="pink")
                why_matters_subtitle.place(x=0, y=60)

                why_matters__pos = tk.Label(why_matters_fm, image=why_matters_icon)
                why_matters__pos.place(x=0, y=320)

            def share_voices():
                share_voices_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                share_voices_fm.place(x=5, y=5, width=600, height=600)

                share_voices_close = tk.Button(share_voices_fm, text="❌", bg="orange", command=share_voices_fm.destroy)
                share_voices_close.place(x=550, y=10)
                
                share_voices_title = tk.Label(share_voices_fm, text="Share Your Voices", font=("Comic Sans MS", 18, "bold", "underline"), bg="orange")
                share_voices_title.place(x=0, y=0)

                share_voices_title_pos = tk.Label(share_voices_fm, text="Share your thoughts and feelings — from moments of happiness to\ntimes of worry or distress.We are interested in all your opinions and\nfeelings, because they matter.\n\nOur priority is to make sure you feel safe, supported, and able to enjoy\n your time at school. If you ever need help, please speak to a trusted\nadult. In an emergency, always call 999. \n\nWe are here for every problem, big or small.\nYou don’t have to face anything alone.If you wish, you can also share\nyour story — everyone has one to tell,\nno matter how young they are, and every story deserves to be heard.", justify=tk.LEFT, font=("Comic Sans MS", 13), bg="pink")
                share_voices_title_pos.place(x=0, y=40) 

                share_voices_title_pos = tk.Label(share_voices_fm, image=voices_share)
                share_voices_title_pos.place(x=0, y=340)        




            enrichment_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            enrichment_fm.place(x=5, y=5, width=600, height=600)

            enrichment_close = tk.Button(enrichment_fm, text="❌", bg="red", command=enrichment_fm.destroy)
            enrichment_close.place(x=500, y=10)

            enrichment_title = tk.Label(enrichment_fm, text="Student Enrichment", font=("Comic Sans MS", 18), bg="orange")
            enrichment_title.place(x=10, y=10)

            enrichment_subtitle = tk.Label(enrichment_fm, bg='pink', text="School isn’t just about studying all day or achieving grades and\n qualifications. It’s also about preparing you for the real world,\n discovering who you are as a person, meeting new people, and \nexploring new ideas, interests, and emotions.\n\n We want every student to feel enriched and supported, while also being\n encouraged to create their own opportunities to grow into confident,\n well-rounded adults. There are many ways this can happen, including…", justify=tk.LEFT, font=("Comic Sans MS", 13))
            enrichment_subtitle.place(x=0, y=60)

            enrichment_havesay = tk.Button(enrichment_fm, text="Have Your Say", font=("Comic Sans MS", 16), bg="limegreen", command=havesay)
            enrichment_havesay.place(x=10, y=290)

            enrichment_soiciets = tk.Button(enrichment_fm, text="Societies", font=("Comic Sans MS", 16), bg="limegreen", command=societies)
            enrichment_soiciets.place(x=10, y=390)

            enrichment_clubs = tk.Button(enrichment_fm, text="Clubs", font=("Comic Sans MS", 16), bg="limegreen", command=clubs)
            enrichment_clubs.place(x=10, y=490)

            enrichment_events_guestspeakers = tk.Button(enrichment_fm, text="Events and Guest Speakers", font=("Comic Sans MS", 16), bg="limegreen", command=events_guestspeakers)
            enrichment_events_guestspeakers.place(x=300, y=290)

            enrichment_why_matters = tk.Button(enrichment_fm, text="Why It Matters", font=("Comic Sans MS", 16), bg="limegreen", command=why_matters)
            enrichment_why_matters.place(x=300, y=390)

            enrichment_voices = tk.Button(enrichment_fm, text="Share Your Voices", font=("Comic Sans MS", 16), bg="limegreen", command=share_voices)
            enrichment_voices.place(x=300, y=490)

        def sch_rules_pdf():
            pdf_path = os.path.abspath("RBS.doc/School_Rules_20_A4.pdf")
            webbrowser.open(pdf_path)

        def sch_terms_condition_pdf():
            pdf_path = os.path.abspath("RBS.doc/School_Terms_and_Conditions_25_A4.pdf")
            webbrowser.open(pdf_path)

        def rules():
            #display the rules
            rules_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            rules_fm.place(x=5, y=5, width=600, height=300)

            rules_close = tk.Button(rules_fm, text="❌", bg="red", command=rules_fm.destroy)
            rules_close.place(x=500, y=10)

            rules_title = tk.Label(rules_fm, text="School Rules and Trems/Conditions", font=("Comic Sans MS", 20), bg="orange")
            rules_title.place(x=10, y=10)

            rules_sch_rules = tk.Button(rules_fm, text="RULES", bg="orange", font=("Comic Sans MS", 18), command=sch_rules_pdf)
            rules_sch_rules.place(x=10, y=100)

            Trems_Conditions_sch = tk.Button(rules_fm, text="Trems/Conditions", bg="orange", font=("Comic Sans MS", 18), command=sch_terms_condition_pdf)
            Trems_Conditions_sch.place(x=10, y=200)

        def join_clubs():
            #create clubs for students to join and have fun

            def send_club_application(student_id, name, age, year, club, reason):
                connection = sqlite3.connect("student_accounts.db")
                cursor = connection.cursor()

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS club_applications (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        student_id TEXT,
                        name TEXT,
                        age TEXT,
                        year TEXT,
                        club TEXT,
                        reason TEXT,
                        submitted_at REAL
                    )
                """)

                cursor.execute("""
                    INSERT INTO club_applications 
                    (student_id, name, age, year, club, reason, submitted_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    student_id,
                    name,
                    age,
                    year,
                    club,
                    reason,
                    time.time()
                ))

                connection.commit()
                connection.close()

                message_box("Application sent to Head of Clubs ✅")


            def join_football_club():
                join_football_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_football_fm.place(x=5, y=5, width=600, height=600)

                join_football_close = tk.Button(join_football_fm, text="❌", bg="red", command=join_football_fm.destroy)
                join_football_close.place(x=550, y=10)

                join_football_title = tk.Label(join_football_fm, text="Welcome To The Football Club", font=("Comic Sans MS", 20), bg="blue", fg='white')
                join_football_title.place(x=10, y=10)

                join_football_questions = tk.Label(join_football_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_football_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_football_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='blue', fg='ghostwhite')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_football_fm,  font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_football_fm, text="Name:", font=("Comic Sans MS", 15), bg='blue', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_football_fm,  font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_football_fm, text="Age:", font=("Comic Sans MS", 15), bg='blue', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_football_fm, font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_football_fm, text="Year:", font=("Comic Sans MS", 15), bg='blue', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_football_fm,  font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_football_fm, text="Why do you want to join the Football Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_football_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_football_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Football Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)


            def join_science_club():
                join_science_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_science_fm.place(x=5, y=5, width=600, height=600)

                join_science_close = tk.Button(join_science_fm, text="❌", bg="red", command=join_science_fm.destroy)
                join_science_close.place(x=550, y=10)

                join_science_title = tk.Label(join_science_fm, text="Welcome To The Science Club", font=("Comic Sans MS", 20), bg="palegreen")
                join_science_title.place(x=10, y=10)

                join_football_questions = tk.Label(join_science_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_football_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_science_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='palegreen')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_science_fm,  font=("Comic Sans MS", 15), highlightbackground='palegreen', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_science_fm, text="Name:", font=("Comic Sans MS", 15), bg='palegreen')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_science_fm,  font=("Comic Sans MS", 15), highlightbackground='palegreen', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_science_fm, text="Age:", font=("Comic Sans MS", 15), bg='palegreen')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_science_fm, font=("Comic Sans MS", 15), highlightbackground='palegreen', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_science_fm, text="Year:", font=("Comic Sans MS", 15), bg='palegreen')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_science_fm,  font=("Comic Sans MS", 15), highlightbackground='palegreen', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_science_fm, text="Why do you want to join the Science Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_science_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='palegreen', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_science_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Science Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_drama_club():
                join_drama_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_drama_fm.place(x=5, y=5, width=600, height=600)

                join_drama_close = tk.Button(join_drama_fm, text="❌", bg="red", command=join_drama_fm.destroy)
                join_drama_close.place(x=550, y=10)

                join_drama_title = tk.Label(join_drama_fm, text="Welcome To The Drama Club", font=("Comic Sans MS", 20), bg="yellow")
                join_drama_title.place(x=10, y=10)

                join_drama_questions = tk.Label(join_drama_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_drama_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_drama_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='yellow')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_drama_fm,  font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_drama_fm, text="Name:", font=("Comic Sans MS", 15), bg='yellow')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_drama_fm,  font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_drama_fm, text="Age:", font=("Comic Sans MS", 15), bg='yellow')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_drama_fm, font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_drama_fm, text="Year:", font=("Comic Sans MS", 15), bg='yellow')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_drama_fm,  font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_drama_fm, text="Why do you want to join the Drama Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_drama_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_drama_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        "Drama Club",
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_math_club():
                join_math_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_math_fm.place(x=5, y=5, width=600, height=600)

                join_math_close = tk.Button(join_math_fm, text="❌", bg="red", command=join_math_fm.destroy)
                join_math_close.place(x=550, y=10)

                join_math_title = tk.Label(join_math_fm, text="Welcome To The Maths Club", font=("Comic Sans MS", 20), bg="red")
                join_math_title.place(x=10, y=10)

                join_math_questions = tk.Label(join_math_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_math_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_math_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='red')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_math_fm,  font=("Comic Sans MS", 15), highlightbackground='red', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_math_fm, text="Name:", font=("Comic Sans MS", 15), bg='red')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_math_fm,  font=("Comic Sans MS", 15), highlightbackground='red', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_math_fm, text="Age:", font=("Comic Sans MS", 15), bg='red')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_math_fm, font=("Comic Sans MS", 15), highlightbackground='red', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_math_fm, text="Year:", font=("Comic Sans MS", 15), bg='red')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_math_fm,  font=("Comic Sans MS", 15), highlightbackground='red', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_math_fm, text="Why do you want to join the Math Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_math_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='red', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_math_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Maths Club",                        
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_photo_club():
                join_photo_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_photo_fm.place(x=5, y=5, width=600, height=600)

                join_photo_close = tk.Button(join_photo_fm, text="❌", bg="red", command=join_photo_fm.destroy)
                join_photo_close.place(x=550, y=10)

                join_photo_title = tk.Label(join_photo_fm, text="Welcome To The Photography Club", font=("Comic Sans MS", 20), bg="purple", fg='white')
                join_photo_title.place(x=10, y=10)

                join_photo_questions = tk.Label(join_photo_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_photo_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_photo_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='purple', fg='ghostwhite')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_photo_fm,  font=("Comic Sans MS", 15), highlightbackground='purple', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_photo_fm, text="Name:", font=("Comic Sans MS", 15), bg='purple', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_photo_fm,  font=("Comic Sans MS", 15), highlightbackground='purple', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_photo_fm, text="Age:", font=("Comic Sans MS", 15), bg='purple', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_photo_fm, font=("Comic Sans MS", 15), highlightbackground='purple', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_photo_fm, text="Year:", font=("Comic Sans MS", 15), bg='purple', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_photo_fm,  font=("Comic Sans MS", 15), highlightbackground='purple', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_photo_fm, text="Why do you want to join the Photography Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_photo_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='purple', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_photo_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Photography Club",                        
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_chess_club():
                join_chess_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_chess_fm.place(x=5, y=5, width=600, height=600)

                join_chess_close = tk.Button(join_chess_fm, text="❌", bg="red", command=join_chess_fm.destroy)
                join_chess_close.place(x=550, y=10)

                join_chess_title = tk.Label(join_chess_fm, text="Welcome To The Chess Club", font=("Comic Sans MS", 20), bg="black", fg='white')
                join_chess_title.place(x=10, y=10)

                join_chess_questions = tk.Label(join_chess_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_chess_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_chess_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='black', fg='ghostwhite')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_chess_fm,  font=("Comic Sans MS", 15), highlightbackground='black', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_chess_fm, text="Name:", font=("Comic Sans MS", 15), bg='black', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_chess_fm,  font=("Comic Sans MS", 15), highlightbackground='black', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_chess_fm, text="Age:", font=("Comic Sans MS", 15), bg='black', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_chess_fm, font=("Comic Sans MS", 15), highlightbackground='black', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_chess_fm, text="Year:", font=("Comic Sans MS", 15), bg='black', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_chess_fm,  font=("Comic Sans MS", 15), highlightbackground='black', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_chess_fm, text="Why do you want to join the Chess Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_chess_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='black', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_chess_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Chess Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_music_club():
                join_music_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_music_fm.place(x=5, y=5, width=600, height=600)

                join_music_close = tk.Button(join_music_fm, text="❌", bg="red", command=join_music_fm.destroy)
                join_music_close.place(x=550, y=10)

                join_music_title = tk.Label(join_music_fm, text="Welcome To The Music Club", font=("Comic Sans MS", 20), bg="pink")
                join_music_title.place(x=10, y=10)

                join_music_questions = tk.Label(join_music_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_music_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_music_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='pink')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_music_fm,  font=("Comic Sans MS", 15), highlightbackground='pink', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_music_fm, text="Name:", font=("Comic Sans MS", 15), bg='pink')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_music_fm,  font=("Comic Sans MS", 15), highlightbackground='pink', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_music_fm, text="Age:", font=("Comic Sans MS", 15), bg='pink')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_music_fm, font=("Comic Sans MS", 15), highlightbackground='pink', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_music_fm, text="Year:", font=("Comic Sans MS", 15), bg='pink')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_music_fm,  font=("Comic Sans MS", 15), highlightbackground='pink', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_music_fm, text="Why do you want to join the Music Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_music_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='pink', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_music_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Music Club",                  
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_coding_club():
                join_coding_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_coding_fm.place(x=5, y=5, width=600, height=600)

                join_coding_close = tk.Button(join_coding_fm, text="❌", bg="red", command=join_coding_fm.destroy)
                join_coding_close.place(x=550, y=10)

                join_coding_title = tk.Label(join_coding_fm, text="Welcome To The Coding Club", font=("Comic Sans MS", 20), bg="cyan")
                join_coding_title.place(x=10, y=10)

                join_coding_questions = tk.Label(join_coding_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_coding_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_coding_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='cyan')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_coding_fm,  font=("Comic Sans MS", 15), highlightbackground='cyan', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_coding_fm, text="Name:", font=("Comic Sans MS", 15), bg='cyan')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_coding_fm,  font=("Comic Sans MS", 15), highlightbackground='cyan', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_coding_fm, text="Age:", font=("Comic Sans MS", 15), bg='cyan')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_coding_fm, font=("Comic Sans MS", 15), highlightbackground='cyan', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_coding_fm, text="Year:", font=("Comic Sans MS", 15), bg='cyan')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_coding_fm,  font=("Comic Sans MS", 15), highlightbackground='cyan', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_coding_fm, text="Why do you want to join the Coding Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_coding_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='cyan', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_coding_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Coding Club",                        
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_eco_club():
                join_eco_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_eco_fm.place(x=5, y=5, width=600, height=600)

                join_eco_close = tk.Button(join_eco_fm, text="❌", bg="red", command=join_eco_fm.destroy)
                join_eco_close.place(x=550, y=10)

                join_eco_title = tk.Label(join_eco_fm, text="Welcome To The Eco Club", font=("Comic Sans MS", 20), bg="limegreen")
                join_eco_title.place(x=10, y=10)

                join_eco_questions = tk.Label(join_eco_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_eco_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_eco_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='limegreen')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_eco_fm,  font=("Comic Sans MS", 15), highlightbackground='limegreen', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_eco_fm, text="Name:", font=("Comic Sans MS", 15), bg='limegreen')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_eco_fm,  font=("Comic Sans MS", 15), highlightbackground='limegreen', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_eco_fm, text="Age:", font=("Comic Sans MS", 15), bg='limegreen')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_eco_fm, font=("Comic Sans MS", 15), highlightbackground='limegreen', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_eco_fm, text="Year:", font=("Comic Sans MS", 15), bg='limegreen')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_eco_fm,  font=("Comic Sans MS", 15), highlightbackground='limegreen', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_eco_fm, text="Why do you want to join the Eco Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_eco_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='limegreen', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_eco_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Eco Club",                        
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_art_club():
                join_art_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_art_fm.place(x=5, y=5, width=600, height=600)

                join_art_close = tk.Button(join_art_fm, text="❌", bg="red", command=join_art_fm.destroy)
                join_art_close.place(x=550, y=10)

                join_art_title = tk.Label(join_art_fm, text="Welcome To The Art Club", font=("Comic Sans MS", 20), bg="fuchsia")
                join_art_title.place(x=10, y=10)

                join_art_questions = tk.Label(join_art_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_art_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_art_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='fuchsia')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_art_fm,  font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_art_fm, text="Name:", font=("Comic Sans MS", 15), bg='fuchsia')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_art_fm,  font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_art_fm, text="Age:", font=("Comic Sans MS", 15), bg='fuchsia')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_art_fm, font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_art_fm, text="Year:", font=("Comic Sans MS", 15), bg='fuchsia')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_art_fm,  font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_art_fm, text="Why do you want to join the Art Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_art_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_art_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Art Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_breakfast_club():
                join_breakfast_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_breakfast_fm.place(x=5, y=5, width=600, height=600)

                join_breakfast_close = tk.Button(join_breakfast_fm, text="❌", bg="red", command=join_breakfast_fm.destroy)
                join_breakfast_close.place(x=550, y=10)

                join_breakfast_title = tk.Label(join_breakfast_fm, text="Welcome To The Breakfast Club", font=("Comic Sans MS", 20), bg="midnightblue", fg='ghostwhite')
                join_breakfast_title.place(x=10, y=10)

                join_breakfast_questions = tk.Label(join_breakfast_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_breakfast_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_breakfast_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='midnightblue', fg='ghostwhite')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_breakfast_fm,  font=("Comic Sans MS", 15), highlightbackground='midnightblue', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_breakfast_fm, text="Name:", font=("Comic Sans MS", 15), bg='midnightblue', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_breakfast_fm,  font=("Comic Sans MS", 15), highlightbackground='midnightblue', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_breakfast_fm, text="Age:", font=("Comic Sans MS", 15), bg='midnightblue', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_breakfast_fm, font=("Comic Sans MS", 15), highlightbackground='midnightblue', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_breakfast_fm, text="Year:", font=("Comic Sans MS", 15), bg='midnightblue', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_breakfast_fm,  font=("Comic Sans MS", 15), highlightbackground='midnightblue', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_breakfast_fm, text="Why do you want to join the Breakfast Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_breakfast_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='midnightblue', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_breakfast_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Breakfast Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_archaeology_club():
                join_archaeology_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_archaeology_fm.place(x=5, y=5, width=600, height=600)

                join_archaeology_close = tk.Button(join_archaeology_fm, text="❌", bg="red", command=join_archaeology_fm.destroy)
                join_archaeology_close.place(x=550, y=10)

                join_archaeology_title = tk.Label(join_archaeology_fm, text="Welcome To The Archaeology Club", font=("Comic Sans MS", 20), bg="brown", fg='ghostwhite')
                join_archaeology_title.place(x=10, y=10)

                join_archaeology_questions = tk.Label(join_archaeology_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_archaeology_questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_archaeology_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='brown', fg='ghostwhite')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_archaeology_fm,  font=("Comic Sans MS", 15), highlightbackground='brown', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_archaeology_fm, text="Name:", font=("Comic Sans MS", 15), bg='brown', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_archaeology_fm,  font=("Comic Sans MS", 15), highlightbackground='brown', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_archaeology_fm, text="Age:", font=("Comic Sans MS", 15), bg='brown', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_archaeology_fm, font=("Comic Sans MS", 15), highlightbackground='brown', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_archaeology_fm, text="Year:", font=("Comic Sans MS", 15), bg='brown', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_archaeology_fm,  font=("Comic Sans MS", 15), highlightbackground='brown', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_archaeology_fm, text="Why do you want to join the Archaeology Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_archaeology_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='brown', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_archaeology_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "Archaeology Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def join_lgbtq_club():
                join_lgbtq_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                join_lgbtq_fm.place(x=5, y=5, width=600, height=600)

                join_lgbtq_close = tk.Button(join_lgbtq_fm, text="❌", bg="red", command=join_lgbtq_fm.destroy)
                join_lgbtq_close.place(x=550, y=10)

                join_lgbtq__title = tk.Label(join_lgbtq_fm, text="Welcome To The LGBTQIA+ Club", font=("Comic Sans MS", 20), bg="crimson", fg='ghostwhite')
                join_lgbtq__title.place(x=10, y=10)

                join_lgbtq__questions = tk.Label(join_lgbtq_fm, text="Answer the following question to be a memeber:", font=("Comic Sans MS", 18), bg="orange")
                join_lgbtq__questions.place(x=10, y=60)

                id_club_lb = tk.Label(join_lgbtq_fm, text="Student ID:", font=("Comic Sans MS", 15), bg='yellow', fg='black')
                id_club_lb.place(x=10, y=110)
                id_club_ent = tk.Entry(join_lgbtq_fm,  font=("Comic Sans MS", 15), highlightbackground='yellow', highlightthickness=3)
                id_club_ent.place(x=150, y=110, width=250)
                id_club_ent.insert(0, student_id)
                
                name_club_lb =tk.Label(join_lgbtq_fm, text="Name:", font=("Comic Sans MS", 15), bg='green', fg='ghostwhite')
                name_club_lb.place(x=10, y=150)
                name_club_ent = tk.Entry(join_lgbtq_fm,  font=("Comic Sans MS", 15), highlightbackground='green', highlightthickness=3)
                name_club_ent.place(x=150, y=150, width=250)
                name_club_ent.insert(0, get_student_details[0][0])

                age_club_lb = tk.Label(join_lgbtq_fm, text="Age:", font=("Comic Sans MS", 15), bg='blue', fg='ghostwhite')
                age_club_lb.place(x=10, y=190)
                age_club_ent = tk.Entry(join_lgbtq_fm, font=("Comic Sans MS", 15), highlightbackground='blue', highlightthickness=3)
                age_club_ent.place(x=150, y=190, width=250)
                age_club_ent.insert(0, get_student_details[0][1])

                year_club_lb = tk.Label(join_lgbtq_fm, text="Year:", font=("Comic Sans MS", 15), bg='indigo', fg='ghostwhite')
                year_club_lb.place(x=10, y=230)
                year_club_ent = tk.Entry(join_lgbtq_fm,  font=("Comic Sans MS", 15), highlightbackground='indigo', highlightthickness=3)
                year_club_ent.place(x=150, y=230, width=250)
                year_club_ent.insert(0, get_student_details[0][3])
                
                reason = tk.Label(join_lgbtq_fm, text="Why do you want to join the LGBTQIA+ Club?", font=("Comic Sans MS", 16), bg="orange" )
                reason.place(x=10, y=280)
                reason_txt = tk.Text(join_lgbtq_fm, height=6, width=45,  font=("Comic Sans MS", 15), highlightbackground='fuchsia', highlightthickness=3) 
                reason_txt.place(x=10, y=320)

                send_btn = tk.Button(join_lgbtq_fm, text="Send Application", bg="blue", font=("Comic Sans MS", 16),
                    command=lambda: send_club_application(
                        id_club_ent.get(),
                        name_club_ent.get(),
                        age_club_ent.get(),
                        year_club_ent.get(),
                        "LGBTQIA+ Club",
                        reason_txt.get("1.0", tk.END).strip()
                    )
                )
                send_btn.place(x=200, y=500)

            def head_of_all_clubs():

                def open_applications_view():
                    applications_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                    applications_fm.place(x=5, y=5, width=600, height=600)
                    
                    applications_close_btn = tk.Button(applications_fm, text="❌", bg="red", command=applications_fm.destroy)
                    applications_close_btn.place(x=550, y=10)
                    
                    canvas = tk.Canvas(applications_fm)
                    scrollbar = tk.Scrollbar(applications_fm, orient="vertical", command=canvas.yview)
                    scroll_frame = tk.Frame(canvas)
                    
                    scroll_frame.bind(
                        "<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                    )
                    
                    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
                    canvas.configure(yscrollcommand=scrollbar.set)

                    canvas.place(x=10, y=60, width=560, height=500)
                    scrollbar.place(x=570, y=60, height=500)

                    connection = sqlite3.connect("student_accounts.db")
                    cursor = connection.cursor()

                    cursor.execute("""
                        SELECT student_id, name, year, club, reason 
                        FROM club_applications 
                        ORDER BY submitted_at DESC
                    """)
                    rows = cursor.fetchall()
                    connection.close()

                    y = 0
                    for sid, name, year, club, reason in rows:
                        lbl = tk.Label(
                            scroll_frame,
                            text=f"ID: {sid}\nName: {name}\nYear: {year}\nClub: {club}\nReason:\n{reason}\n{'-'*40}",
                            font=("Comic Sans MS", 12),
                            justify="left",
                            anchor="w",
                            wraplength=520
                        )
                        lbl.pack(anchor="w", pady=5)

                def get_club_count(club_name):
                    connection = sqlite3.connect("student_accounts.db")
                    cursor = connection.cursor()
                    cursor.execute(
                        "SELECT COUNT(*) FROM club_applications WHERE club = ?",
                        (club_name,)
                    )
                    count = cursor.fetchone()[0]
                    connection.close()
                    return count

                head_of_all_clubs_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
                head_of_all_clubs_fm.place(x=5, y=5, width=600, height=600)

                head_of_all_clubs_close = tk.Button(head_of_all_clubs_fm, text="❌", bg="red", command=head_of_all_clubs_fm.destroy)
                head_of_all_clubs_close.place(x=550, y=10)

                head_of_all_clubs_title = tk.Label(head_of_all_clubs_fm, text="Welcome Club Manager ", font=("Comic Sans MS", 20), bg="crimson", fg='ghostwhite')
                head_of_all_clubs_title.place(x=10, y=10)

                view_apps_btn = tk.Button(head_of_all_clubs_fm, text="📄 View Applications", font=("Comic Sans MS", 16), bg="orange", command=open_applications_view)
                view_apps_btn.place(x=10, y=60)

                clubs = [
                    "Football Club",
                    "Science Club",
                    "Drama Club",
                    "Maths Club",
                    "Photography Club",
                    "Music Club",
                    "Chess Club",
                    "Coding Club",
                    "Eco Club",
                    "Art Club",
                    "Breakfast Club",
                    "Archaeology Club",
                    "LGBTQIA+ Club"
                ]

                y = 120
                for club in clubs:
                    count = get_club_count(club)

                    lbl = tk.Label(head_of_all_clubs_fm, text=f"{club}  —  Members: {count}", font=("Comic Sans MS", 14), bg="white", anchor="w"  )
                    lbl.place(x=10, y=y, width=560)
                    y += 30


            def rainbow_button(parent, x, y, text, command=None): 
                canvas = tk.Canvas(parent, width=290, height=50, highlightthickness=0)
                canvas.place(x=x, y=y) 

                colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"] 
                step = 290 // len(colors) 
                
                for i, color in enumerate(colors): 
                    canvas.create_rectangle( i * step, 0, (i + 1) * step, 50, fill=color, outline="" ) 
                
                canvas.create_text(130, 25, text=text, font=("Comic Sans MS", 18, "bold"), fill="cyan")
                
                if command: 
                    canvas.bind("<Button-1>", lambda e: command())
                    canvas.config(cursor="hand2")

                return canvas 
            
            join_club_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            join_club_fm.place(x=5, y=5, width=600, height=600) 

            join_club_close = tk.Button(join_club_fm, text="❌", bg="red", command=join_club_fm.destroy) 
            join_club_close.place(x=500, y=10) 

            join_club_title = tk.Label(join_club_fm, text="Join A Club", font=("Comic Sans MS", 20), bg="orange") 
            join_club_title.place(x=10, y=10)

            football_club = tk.Button(join_club_fm, text="👟 FootBall Club ⚽", bg="blue", fg="White", font=("Comic Sans MS", 18), command=join_football_club)
            football_club.place(x=10, y=60)

            science_club = tk.Button(join_club_fm, text="⚗️ science Club🧪", bg="palegreen", font=("Comic Sans MS", 18), command=join_science_club)
            science_club.place(x=330, y=60)

            drama_club = tk.Button(join_club_fm, text="🎥 Drama Club 🎭", bg="yellow", font=("Comic Sans MS", 18), command=join_drama_club)
            drama_club.place(x=10, y=130)

            maths_club = tk.Button(join_club_fm, text="📐📏 Maths Club 🧮", bg="red", font=("Comic Sans MS", 18), command=join_math_club)
            maths_club.place(x=330, y=130)

            photo_club = tk.Button(join_club_fm, text="📸 Photography Club 🖼️", bg="purple", fg="white", font=("Comic Sans MS", 18), command=join_photo_club)
            photo_club.place(x=10, y=200)

            music_club = tk.Button(join_club_fm, text="🎵 Music Club 🎶", bg="pink", font=("Comic Sans MS", 18), command=join_music_club)
            music_club.place(x=10, y=270)

            chess_club = tk.Button(join_club_fm, text="♟️ Chess Club 👑", bg="black", fg="white", font=("Comic Sans MS", 18), command=join_chess_club)
            chess_club.place(x=360, y=200)

            coding_club = tk.Button(join_club_fm, text="💻 Coding Club 🥸", bg="cyan", fg="black", font=("Comic Sans MS", 18), command=join_coding_club)
            coding_club.place(x=360, y=270)

            eco_club = tk.Button(join_club_fm, text=" 🪻🌍Eco Club ☀️🌱", bg="limegreen", fg="black", font=("Comic Sans MS", 18), command=join_eco_club)
            eco_club.place(x=10, y=340)

            art_club = tk.Button(join_club_fm, text="🎨🖌️Art club🐲🐍", bg="fuchsia", fg="black", font=("Comic Sans MS", 18), command=join_art_club)
            art_club.place(x=310, y=340)

            breakfast_club = tk.Button(join_club_fm, text="😋🥓 Breakfast Club 🍳🫓", bg="midnightblue", fg="ghostwhite", font=("Comic Sans MS", 18), command=join_breakfast_club)
            breakfast_club.place(x=10, y=400)

            archaeology_club = tk.Button(join_club_fm, text="☠️🦴 archaeology Club 🦖🦕", bg="brown", fg="ghostwhite", font=("Comic Sans MS", 18), command=join_archaeology_club)
            archaeology_club.place(x=10, y=470)

            rainbow_button(join_club_fm, 10, 540, "💗LGBTQIA+ Club🎉", command=join_lgbtq_club)

            head_club_btn = tk.Button(join_club_fm, image=head_of_clubs, command=head_of_all_clubs)
            head_club_btn.place(x=380, y=410)

        def message_ict_staff():

            #if technical issues arise, student can message staff and recieve statuses.

            ict_msg_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            ict_msg_fm.place(x=5, y=5, width=600, height=600)
            
            ict_msg_close = tk.Button(ict_msg_fm, text="❌", bg="red", command=ict_msg_fm.destroy)
            ict_msg_close.place(x=550, y=10)
            
            ict_msg_lb = tk.Label(ict_msg_fm, text="Message ICT Staff", font=("Comic Sans MS", 20), bg="royalblue", fg="white")
            ict_msg_lb .place(x=10, y=10)
            
            ict_msg_sec_lb = tk.Label(ict_msg_fm, text="Your Message:", font=("Comic Sans MS", 16))
            ict_msg_sec_lb.place(x=10, y=80)
            
            ict_msg_txt = tk.Text(ict_msg_fm, font=("Comic Sans MS", 14), highlightbackground="royalblue", highlightthickness=2)
            ict_msg_txt.place(x=10, y=120, width=580, height=350)
            
            def send_message():
                message = ict_msg_txt.get("1.0", tk.END).strip()
                if not message:
                    message_box("Error", "Message cannot be empty")
                    return

                connection = sqlite3.connect("student_accounts.db")
                cursor = connection.cursor()

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS ict_messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        student_id TEXT,
                        name TEXT,
                        message TEXT,
                        sent_at REAL
                    )
                """)

                cursor.execute("""
                    INSERT INTO ict_messages (student_id, name, message, sent_at)
                    VALUES (?, ?, ?, ?)
                """, (
                    student_id,
                    get_student_details[0][0],
                    message,
                    time.time()
                ))
 
                connection.commit()
                connection.close()

                ict_msg_txt.delete("1.0", tk.END)
                message_box("Message sent to ICT ✅")

            ict_msg_send_btn = tk.Button(ict_msg_fm, text="Send Message", font=("Comic Sans MS", 16), bg="limegreen", command=send_message)
            ict_msg_send_btn.place(x=200, y=500)

        home_page_fm = tk.Frame(pages_fm)

        task_btn = tk.Button(home_page_fm, image=task_icon, command=tasks_frame)
        task_btn.place(x=10, y=10)

        tasks_lb = tk.Label(home_page_fm, text='TASKS', bg='orange', font=('Bold', 13))
        tasks_lb.place(x=10, y=130)

        hobbies_btn = tk.Button(home_page_fm, image=hobbies_icon, command=hobbies_frame)
        hobbies_btn.place(x=310, y=10)

        hobbies_lb = tk.Label(home_page_fm, text='HOBBIES', bg='orange', font=('Bold', 13))
        hobbies_lb.place(x=310, y=135)

        events_btn = tk.Button(home_page_fm, image=events_icon, command=events_frame)
        events_btn.place(x=10, y=190)

        events_lb = tk.Label(home_page_fm, text='EVENTS', bg='orange', font=('Bold', 13))
        events_lb.place(x=40, y=315)

        news_btn = tk.Button(home_page_fm, image=news_icon, command=sch_news)
        news_btn.place(x=140, y=10)

        news_lb = tk.Label(home_page_fm, text='SCHOOL NEWS', bg='orange', font=('Bold', 13))
        news_lb.place(x=140, y=135)

        enrichment_btn = tk.Button(home_page_fm, image=enrichment_icon, command=enrichment)
        enrichment_btn.place(x=190, y=190)

        enrichment__lb = tk.Label(home_page_fm, text= 'STUDENT ENRICHMENT', font=('Bold', 12), bg='orange')
        enrichment__lb.place(x=190, y=315)

        job_btn = tk.Button(home_page_fm, image=job_icon, command=job)
        job_btn.place(x=420, y=190)

        job_lb = tk.Label(home_page_fm, text='NEED A JOB', font=('Bold', 12), bg='orange')
        job_lb.place(x=420, y=315)

        rules_btn = tk.Button(home_page_fm, image=rules_icon, command=rules)
        rules_btn.place(x=470, y=10)

        rules_lb = tk.Label(home_page_fm, text='RULES', font=('Bold', 12), bg='orange')
        rules_lb.place(x=470, y=135)

        club_btn = tk.Button(home_page_fm, image=club_icon, command=join_clubs)
        club_btn.place(x=10, y=350)

        club_lb = tk.Label(home_page_fm, text='JOIN A CLUB', font=('Bold', 12), bg='orange')
        club_lb.place(x=10, y=465)

        ict_msg_staff = tk.Button( home_page_fm, text="💬 Message ICT Staff", font=("Comic Sans MS", 16), bg="dodgerblue", fg="white", command=message_ict_staff)
        ict_msg_staff.place(x=10, y=520)


        home_page_fm.pack(fill=tk.BOTH, expand=True)
    
    #enables students to reprint student id card
    def dashboard_student_card_page():

        student_details = f"""
{student_id}
{get_student_details[0][0]}
{get_student_details[0][1]}
{get_student_details[0][2]}
{get_student_details[0][3]}
{get_student_details[0][4]}
{get_student_details[0][5]}
"""

        student_card_image_obj = draw_student_card(student_pic_path=student_pic, student_data=student_details)

        def print_student_card():
            path = askdirectory()
        
            if path:
                student_card_image_obj.save(f'{path}/student_card.png')

                win32api.ShellExecute(0, 'print', f'{path}/student_card.png', None, '.', 0)

        student_card_img = ImageTk.PhotoImage(student_card_image_obj)

        student_card_page_fm = tk.Frame(pages_fm)

        card_lb = tk.Label(student_card_page_fm, image=student_card_img)
        card_lb.image = student_card_img
        card_lb.place(x=20, y=50)

        student_card_page_btn = tk.Button(student_card_page_fm, text='Click here if you have lost your id card: To reprint card', font=('Bold', 18), bd=1, bg='orange', command=print_student_card)
        student_card_page_btn.place(x=10, y=500)

        student_card_page_fm.pack(fill=tk.BOTH, expand=True)

    def open_image_viewer(image_path):
        viewer = tk.Toplevel()
        viewer.title("Assignment Image")
        viewer.geometry("900x700")
        viewer.configure(bg="black")

        img = Image.open(image_path)
        img = img.resize((500, 500))
        photo = ImageTk.PhotoImage(img)

        img_label = tk.Label(viewer, image=photo, bg="black")
        img_label.image = photo
        img_label.pack(expand=True)

        def download_image():
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
            )
            if save_path:
                shutil.copy(image_path, save_path)
                message_box.showinfo("Image downloaded successfully")

        download_btn = tk.Button(viewer, text="Download Image", bg="green", fg="white", font=("Comic Sans MS", 14, "bold"), command=download_image)
        download_btn.place(x=300, y=10)

    def open_text_assignment_viewer(title, content):
        viewer = tk.Toplevel()
        viewer.title(title)
        viewer.geometry("700x600")

        text = tk.Text(viewer, wrap="word", font=("Comic Sans MS", 12))
        text.pack(fill=tk.BOTH, expand=True)
        text.insert("1.0", content)
        text.config(state="disabled")

        scrollbar = tk.Scrollbar(text, command=text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text.config(yscrollcommand=scrollbar.set)

    def open_student_image_assignments(year_value):
        img_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        img_fm.place(x=5, y=5, width=600, height=600)

        close_btn = tk.Button(img_fm, text="❌", bg="red", command=img_fm.destroy)
        close_btn.place(x=300, y=10)

        title = tk.Label(img_fm, text="Image Assignments", font=("Comic Sans MS", 20, "bold"), bg="green", fg="white")
        title.place(x=10, y=10)

        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()

        cursor.execute("SELECT DISTINCT year FROM assignments")

        cursor.execute("""
        SELECT assignment_name, file_path
        FROM assignments
        WHERE LOWER(REPLACE(year, ' ', '')) = LOWER(REPLACE(?, ' ', ''))
          AND (
                LOWER(file_path) LIKE '%.png' OR
                LOWER(file_path) LIKE '%.jpg' OR
                LOWER(file_path) LIKE '%.jpeg'
          )
        """, (year_value,))

        assignments = cursor.fetchall()
        connection.close()

        if not assignments:
            no_assignments = tk.Label(img_fm, text="No image assignments found for this year.", font=("Comic Sans MS", 14, "bold"), bg="white", fg="red")
            no_assignments.place(x=10, y=80)
            return

        y = 70
        for name, path in assignments:
            card = tk.Frame(img_fm, bg="black", highlightbackground="cyan", highlightthickness=2)
            card.place(x=10, y=y, width=580, height=80)

            student_card_assignments_lb = tk.Label(card, text=name, font=("Comic Sans MS", 14, "bold"), bg="black", fg="cyan")
            student_card_assignments_lb.place(x=10, y=10)

            view_img_btn = tk.Button( card, text="View Image", bg="cyan", fg="black", font=("Comic Sans MS", 12, "bold"), command=lambda p=path: open_image_viewer(p))
            view_img_btn.place(x=450, y=20)

            y += 90

    def open_student_text_assignments(year_value):
        text_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        text_fm.place(x=5, y=5, width=600, height=600)

        text_close_btn = tk.Button(text_fm, text="❌", bg="red", command=text_fm.destroy)
        text_close_btn.place(x=550, y=10)
            
        text_lb = tk.Label(text_fm, text="Text Assignments", font=("Comic Sans MS", 20, "bold"), bg="green", fg="white")
        text_lb.place(x=10, y=10)

        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()
 
        cursor.execute("""
            SELECT id, assignment_name, file_path
            FROM assignments
            WHERE LOWER(REPLACE(year, ' ', '')) = LOWER(REPLACE(?, ' ', ''))
            AND assignment_name = 'Text Assignment'
        """, (year_value,))

        assignments = cursor.fetchall()
        connection.close()

        if not assignments:
            no_assignments = tk.Label(text_fm, text="No text assignments found.", font=("Comic Sans MS", 14, "bold"), fg="red", bg="white")
            no_assignments.place(x=10, y=80)
            return

        y = 70
        for assignment_id, name, content in assignments:
            card = tk.Frame(text_fm, bg="black", highlightbackground="cyan", highlightthickness=2)
            card.place(x=10, y=y, width=580, height=80)

            text_card = tk.Label(card, text=name, font=("Comic Sans MS", 14, "bold"), bg="black", fg="cyan")
            text_card.place(x=10, y=10)

            card_btn = tk.Button(card, text="View Text", bg="cyan", fg="black", font=("Comic Sans MS", 12, "bold"), command=lambda c=content: open_text_assignment_viewer(name, c))
            card_btn.place(x=450, y=20)

            y += 90
        
    def open_student_file_assignments(year_value):
        file_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        file_fm.place(x=5, y=5, width=600, height=600)

        close_btn = tk.Button(file_fm, text="❌", bg="red", command=file_fm.destroy)
        close_btn.place(x=550, y=10)

        file_lb_title = tk.Label(file_fm, text="File Assignments", font=("Comic Sans MS", 20, "bold"), bg="green", fg="white")
        file_lb_title.place(x=10, y=10)

        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT assignment_name, file_path
            FROM assignments
            WHERE LOWER(REPLACE(year, ' ', '')) = LOWER(REPLACE(?, ' ', ''))
              AND (
                    LOWER(file_path) LIKE '%.pdf'
                  OR LOWER(file_path) LIKE '%.docx'
                  OR LOWER(file_path) LIKE '%.pptx'
                  OR LOWER(file_path) LIKE '%.xlsx'
                  OR LOWER(file_path) LIKE '%.txt'
                )
            """, (year_value,))

        assignments = cursor.fetchall()
        connection.close()

        if not assignments:
            no_assignments = tk.Label(file_fm, text="No file assignments found.", font=("Comic Sans MS", 14, "bold"), fg="red", bg="white")
            no_assignments.place(x=10, y=80)
            return

        y = 70
        for name, path in assignments:
            card = tk.Frame(file_fm, bg="black", highlightbackground="cyan", highlightthickness=2)
            card.place(x=10, y=y, width=580, height=80)

            card_file_label = tk.Label(card, text=name, font=("Comic Sans MS", 14, "bold"), bg="black", fg="cyan")
            card_file_label.place(x=10, y=10)

            def download_file(p=path):
                save_path = filedialog.asksaveasfilename(
                    initialfile=os.path.basename(p)
                )
                if save_path:
                    shutil.copy(p, save_path)
                    message_box("Downloaded", "File downloaded successfully")#

            download_btn = tk.Button(card, text="Download", bg="cyan", fg="black", font=("Comic Sans MS", 12, "bold"), command=download_file)
            download_btn.place(x=300, y=20)

            y += 90

    def teach_uploaded_answers():
        ans_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=3)
        ans_fm.place(x=5, y=5, width=600, height=600)
        
        ans_close_btn = tk.Button(ans_fm, text="❌", bg="red", command=ans_fm.destroy)
        ans_close_btn.place(x=560, y=10)

        ans_title_lb = tk.Label(ans_fm, text="Uploaded Answers", font=("Comic Sans MS", 20, "bold"), bg="green", fg="white")
        ans_title_lb.place(x=10, y=10)

        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT subject, answer_type, content, uploaded_at
            FROM teacher_answers
            ORDER BY uploaded_at DESC
        """)

        answers = cursor.fetchall()
        connection.close()

        if not answers:
            no_answers = tk.Label(ans_fm, text="No uploaded answers found.", font=("Comic Sans MS", 14, "bold"), bg="white", fg="red").place(x=20, y=80)
            return
        
        y = 80
        for subject, ans_type, content, uploaded_at in answers:
            ans_card = tk.Frame(ans_fm, bg="black", highlightbackground="cyan", highlightthickness=2)
            ans_card.place(x=10, y=y, width=580, height=100)

            ans_sub = tk.Label(ans_card, text=f"Subject: {subject}", font=("Comic Sans MS", 13, "bold"), bg="black", fg="cyan")
            ans_sub.place(x=10, y=10)

            ans_submitted_at = tk.Label(ans_card, text=f"Type: {ans_type}   |   Date: {uploaded_at}", font=("Comic Sans MS", 11), bg="black", fg="white")
            ans_submitted_at.place(x=10, y=40)

            if ans_type == "text":
                preview = content[:80] + "..." if len(content) > 80 else content

                ans_txt = tk.Label(ans_card, text=f"📝 Answer: {preview}", font=("Comic Sans MS", 11), bg="black", fg="yellow", wraplength=500, justify="left")
                ans_txt.place(x=10, y=70)
                ans_txt_btn = tk.Button(ans_card, text="View Full Text", bg="cyan", fg="black", command=lambda c=content: open_text_assignment_viewer("Text Answer", c))
                ans_txt_btn.place(x=450, y=70)

            elif ans_type == "image":
                ans_img = tk.Label(ans_card, text="📷 Image Uploaded", font=("Comic Sans MS", 11), bg="black", fg="yellow")
                ans_img.place(x=10, y=70)

                ans_img_btn = tk.Button(ans_card, text="View Image", bg="cyan", fg="black", command=lambda p=content: open_image_viewer(p))
                ans_img_btn.place(x=450, y=70)
                
            elif ans_type == "file":
                filename = content.split("/")[-1]
                ans_file = tk.Label(ans_card, text=f"📂 File Uploaded: {filename}", font=("Comic Sans MS", 11), bg="black", fg="yellow", wraplength=450, justify="left")
                ans_file.place(x=10, y=70)
                ans_file_btn = tk.Button(ans_card, text="Open File", bg="cyan", fg="black", command=lambda p=content: os.startfile(p))
                ans_file_btn.place(x=450, y=70)
            
            else:
                ans_content = tk.Label(ans_card, text=f"Content: {content}", font=("Comic Sans MS", 10), bg="black", fg="yellow")
                ans_content.place(x=10, y=70)

            y += 110

    def open_teacher_rating_detail(teacher_id, student_year):

        rate_detail_fm = tk.Frame(pages_fm, bg="white", highlightbackground='limegreen', highlightthickness=3)
        rate_detail_fm.place(x=0, y=0, width=600, height=600)
        
        rate_detail_close_btn = tk.Button(rate_detail_fm, text="❌", bg="red", fg="white", command=rate_detail_fm.destroy)
        rate_detail_close_btn.place(x=550, y=10)
        
        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT subject, role, info, image_path
            FROM teacher_profiles
            WHERE id=?
        """, (teacher_id,))

        teacher = cursor.fetchone()
        connection.close()

        if not teacher:
            message_box("Teacher not found.")
            return

        subject, role, info, img_path = teacher

        title = tk.Label(rate_detail_fm, text=f"{subject} Teacher Profile", font=("Comic Sans MS", 20, "bold"), bg="white")
        title.place(x=10, y=10)

        role_lb = tk.Label(rate_detail_fm, text=f"Role: {role}", font=("Comic Sans MS", 16), bg="white")
        role_lb.place(x=10, y=60)

        info_lb = tk.Label(rate_detail_fm, text=f"Bio: {info}", wraplength=500, justify="left", bg="white", font=("Comic Sans MS", 14))
        info_lb.place(x=10, y=110)

        rate_star_title = tk.Label(rate_detail_fm, text="Rate this Teacher:", font=("Comic Sans MS", 14, "bold"), bg="white")
        rate_star_title.place(x=10, y=240)
        
        rating_var = tk.IntVar(value=0)

        stars = []

        def set_rating(value):
            rating_var.set(value)

            for i in range(5):
                if i < value:
                    stars[i].config(text="⭐")
                else:
                    stars[i].config(text="☆")

        for i in range(5):
            star_btn = tk.Button(rate_detail_fm, text="☆", font=("Comic Sans MS", 22), bg="cyan", bd=0, command=lambda v=i+1: set_rating(v))
            star_btn.place(x=200 + (i * 50), y=240)
            stars.append(star_btn)

        feedback_lb = tk.Label(rate_detail_fm, text="Write Feedback:", font=("Comic Sans MS", 14, "bold"), bg="white")
        feedback_lb.place(x=200, y=340)

        feedback_text = ScrolledText(rate_detail_fm, font=("Comic Sans MS", 11), highlightbackground="black", highlightthickness=2)
        feedback_text.place(x=50, y=370, width=500, height=120)

        def submit_rating():
            rating = rating_var.get()
            feedback = feedback_text.get("1.0", "end-1c")
            
            if rating == 0:
                message_box("Please select a star rating.")
                return
            
            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO teacher_ratings
                (teacher_id, student_year, rating, comment, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, (
                teacher_id,
                student_year,
                rating,
                feedback,
                time.time()
            ))

            connection.commit()
            connection.close()

            message_box("Rating submitted successfully!")

        submit_rating_btn = tk.Button(rate_detail_fm, text="Submit Rating", bg="green", fg="white", font=("Comic Sans MS", 14, "bold"), command=submit_rating)
        submit_rating_btn.place(x=200, y=530, width=180)

    def rate_teacher():
        rate_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        rate_fm.place(x=0, y=0, width=600, height=600)

        rate_close = tk.Button(rate_fm, text="❌", bg="red", command=rate_fm.destroy)
        rate_close.place(x=550, y=10)

        rate_title = tk.Label(rate_fm, text='Rate Your Teacher', font=("Comic Sans MS", 20, "bold"), fg="blue")
        rate_title.place(x=10, y=10)

        canvas = tk.Canvas(rate_fm, bg="white", highlightthickness=0)
        canvas.place(x=10, y=80, width=540, height=460)

        scrollbar = tk.Scrollbar(rate_fm, orient="vertical", command=canvas.yview)
        scrollbar.place(x=560, y=80, height=460)

        canvas.configure(yscrollcommand=scrollbar.set)

        scroll_frame = tk.Frame(canvas, bg="white")
        canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

        def update_scroll(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scroll_frame.bind("<Configure>", update_scroll)
        
        def resize_canvas(event):
            canvas.itemconfig(canvas_window, width=event.width)
        
        canvas.bind("<Configure>", resize_canvas)
        
        connection = sqlite3.connect("teachers.db")
        cursor = connection.cursor()

        normalized_year = student_year.lower().replace(" ", "")

        cursor.execute("""
            SELECT id, subject, role, info, image_path
            FROM teacher_profiles
            WHERE REPLACE(LOWER(year), ' ', '') = ?
        """, (normalized_year,))

        teachers = cursor.fetchall()
        connection.close()

        if not teachers:
            no_teach_profile = tk.Label(scroll_frame, text="No teacher profiles found for your year.", font=("Comic Sans MS", 16), fg="red", bg="white")
            no_teach_profile.place(x=100, y=100)
            return
        
        card_width = 150
        card_height = 220
        padx_val = 15
        pady_val = 15

        num_cards = len(teachers)
        rows = (num_cards + 2) // 3 
        total_w = 3 * (card_width + padx_val) + padx_val
        total_h = rows * (card_height + pady_val) + pady_val
        scroll_frame.configure(width=total_w, height=total_h)

        for index, (teacher_id, subject, role, info, img_path) in enumerate(teachers):
            row = index // 3
            col = index % 3
            x = col * (card_width + padx_val) + padx_val
            y = row * (card_height + pady_val) + pady_val

            rate_card = tk.Frame(scroll_frame, bg="darkcyan", width=card_width, height=card_height)
            rate_card.place(x=x, y=y)

            def on_enter(e, card=rate_card):
                card.config(highlightbackground="yellow")

            def on_leave(e, card=rate_card):
                card.config(highlightbackground="cyan")

            rate_card.bind("<Enter>", on_enter)
            rate_card.bind("<Leave>", on_leave)

            if img_path and os.path.exists(img_path):
                img = Image.open(img_path).resize((100, 90))
                photo = ImageTk.PhotoImage(img)
                pic = tk.Label(rate_card, image=photo, bg="black")
                pic.image = photo
                pic.place(x=25, y=10)
        
            teach_subject_lbl = tk.Label(rate_card, text=subject, font=("Comic Sans MS", 12, "bold"), bg="darkcyan", fg="white", wraplength=130)
            teach_subject_lbl.place(x=0, y=110)

            teach_role_lbl = tk.Label(rate_card, text=role, font=("Comic Sans MS", 12, "bold"), bg="darkcyan", fg="red")
            teach_role_lbl.place(x=0, y=170)

            rate_card.bind("<Button-1>", lambda e, tid=teacher_id: open_teacher_rating_detail(tid, student_year))
            teach_subject_lbl.bind("<Button-1>", lambda e, tid=teacher_id: open_teacher_rating_detail(tid, student_year))
            teach_role_lbl.bind("<Button-1>", lambda e, tid=teacher_id: open_teacher_rating_detail(tid, student_year))
            
        scroll_frame.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        
    def student_assignment():
        #display all assignments and rate teachers
        assignment_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        assignment_fm.place(x=5, y=5, width=600, height=600)

        assignment_close = tk.Button(assignment_fm, text="❌", bg="red", command=assignment_fm.destroy)
        assignment_close.place(x=550, y=10)

        assignment_title = tk.Label(assignment_fm, text="Student Assignments", font=("Comic Sans MS", 20), bg="green", fg="white")
        assignment_title.place(x=10, y=10)

        image_assignment_btn = tk.Button(assignment_fm, text="Uploaded image assignments", font=("Comic Sans MS", 16), bg="cyan", command=lambda: open_student_image_assignments(student_year))
        image_assignment_btn.place(x=10, y=80)

        text_assignment_btn = tk.Button(assignment_fm, text="Uploaded text assignments", font=("Comic Sans MS", 16), bg="cyan", command=lambda: open_student_text_assignments(student_year))
        text_assignment_btn.place(x=10, y=150)

        file_assignment_btn = tk.Button(assignment_fm, text="Uploaded file assignments", font=("Comic Sans MS", 16), bg="cyan", command=lambda: open_student_file_assignments(student_year))
        file_assignment_btn.place(x=10, y=220)

        ans_assignment_btn = tk.Button(assignment_fm, text="Uploaded answers assignments", font=("Comic Sans MS", 16), bg="cyan", command=teach_uploaded_answers)
        ans_assignment_btn.place(x=10, y=290)

        rate_teacher_btn = tk.Button(assignment_fm, text="Rate Teachers", font=("Comic Sans MS", 16), bg="black", fg='cyan', command=rate_teacher)
        rate_teacher_btn.place(x=10, y=360)

    def student_marked_attendance(student_id):
        #display student marked attendance
        attendance_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=2)
        attendance_fm.place(x=5, y=5, width=600, height=600)

        attendance_close_btn = tk.Button(attendance_fm, text="❌", bg="red", command=lambda: (attendance_fm.place_forget(), progress_page_fm.place(x=0, y=0, relwidth=1, relheight=1)))
        attendance_close_btn.place(x=550, y=10)

        attendance_title_lb = tk.Label(attendance_fm, text="Marked Attendance", font=("Comic Sans MS", 20), bg="crimson")
        attendance_title_lb.place(x=10, y=10)

        canvas = tk.Canvas(attendance_fm, bg="white")
        scrollbar = tk.Scrollbar(attendance_fm, orient="vertical", command=canvas.yview)

        canvas.place(x=10, y=60, width=560, height=520)
        scrollbar.place(x=570, y=60, height=520)

        canvas.configure(yscrollcommand=scrollbar.set)

        scroll_fm = tk.Frame(canvas, bg="white", width=560)
        canvas.create_window((0, 0), anchor="nw", window=scroll_fm)

        records = get_student_attendance(student_id)
               
        def draw_attendance_card(parent, date_str, status, extra, row):
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            day_name = date_obj.strftime("%A")
            pretty_date = date_obj.strftime("%d %b %Y")
            
            scroll_card = tk.Frame(parent, bg="white", highlightbackground="black", highlightthickness=2)
            scroll_card.grid(row=row, column=0, padx=10, pady=8, sticky="ew")
            parent.grid_columnconfigure(0, weight=1)

            if status == "present":
                message = f"On {day_name} {pretty_date}, you were marked Present ✅"

            elif status == "late":
                message = f"On {day_name} {pretty_date}, you were marked Late ⏰"
                if extra:
                    message += f" ({extra} minutes late)"

            elif status == "authorised_absent":
                message = f"On {day_name} {pretty_date}, you were marked Authorised Absent ✔"
                if extra:
                    message += f"\nReason: {extra}"

            elif status == "unauthorised_absent":
                message = f"On {day_name} {pretty_date}, you were marked Unauthorised Absent ❌"
                if extra:
                    message += f"\nNote: {extra}"

            else:
                message = f"On {day_name} {pretty_date}, attendance was recorded."

            attend_msg_lb = tk.Label(scroll_card, text=message, font=("Comic Sans MS", 12), bg="white", fg="black", wraplength=500, justify="left", anchor="w")
            attend_msg_lb.pack(padx=10, pady=10, fill="x")

        for i, (date, status, extra) in enumerate(records):
            draw_attendance_card(scroll_fm, date, status, extra, i)

        canvas.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))

    def see_student_punctuality(parent, student_id):
        records = get_student_attendance(student_id)

        late_records = [
            (date, status, extra)
            for date, status, extra in records
            if status.lower() == "late"
        ]

        print("LATE RECORDS:", late_records)
 
        if not late_records:
            no_late_lb = tk.Label(parent, text="🎉 You have no late records. Keep it up!", font=("Comic Sans MS", 14, "bold"), bg="white", fg="green")
            no_late_lb.pack(pady=50)
            return
        
        y = 10
        for date_str, status, extra in late_records:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            day_name = date_obj.strftime("%A")
            pretty_date = date_obj.strftime("%d %b %Y")

            message = f"On {day_name} {pretty_date}, you were late ⏰"
            if extra:
                message += f" ({extra} minutes)."

            punctuality_card = tk.Frame( parent, bg="white", highlightbackground="orange", highlightthickness=2)
            punctuality_card.pack(pady=10, padx=15, fill="x")

            punctuality_msg_lb = tk.Label(punctuality_card, text=message, font=("Comic Sans MS", 12), bg="white", fg="black", justify="left", wraplength=500)
            punctuality_msg_lb.pack(padx=10, pady=15, anchor="w")
            y += 100       

        parent.configure(height=y)                                              

    def open_student_punctuality_page(student_id):
        #display punctuality
        punctuality_fm = tk.Frame(pages_fm, bg="white", highlightbackground="blue", highlightthickness=4)
        punctuality_fm.place(x=5, y=5, width=600, height=600)

        punctuality_close_btn = tk.Button(punctuality_fm, text="❌", bg="red", command=punctuality_fm.destroy)
        punctuality_close_btn.place(x=550, y=10)

        punctuality_title_lb = tk.Label(punctuality_fm, text="Your Punctuality", font=("Comic Sans MS", 20, "bold"), bg="blue", fg="white")
        punctuality_title_lb.place(x=10, y=10)

        punctuality_subtitle_lb = tk.Label(punctuality_fm, text="Please be on time for your lessons 😊", font=("Comic Sans MS", 14), bg="blue", fg="white")
        punctuality_subtitle_lb.place(x=10, y=50)

        canvas = tk.Canvas(punctuality_fm, bg="white")
        scrollbar = tk.Scrollbar(punctuality_fm, orient="vertical", command=canvas.yview)

        canvas.place(x=20, y=120, width=530, height=430)
        scrollbar.place(x=550, y=120, height=430)

        canvas.configure(yscrollcommand=scrollbar.set)

        scroll_fm = tk.Frame(canvas, bg="white", width=540)
        canvas.create_window((0, 0), anchor="nw", window=scroll_fm)

        see_student_punctuality(scroll_fm, student_id)

        canvas.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))

    def open_stud_awarded_page():
        #display acievemnments
        stud_awarded_fm = tk.Frame(pages_fm, bg="white", highlightbackground="fuchsia", highlightthickness=4)
        stud_awarded_fm.place(x=10, y=10, width=600, height=600)

        stud_awarded_lb = tk.Label(stud_awarded_fm, text="See Student Awards", font=("Comic Sans MS", 18, "bold"), bg="fuchsia", fg="darkblue")
        stud_awarded_lb.place(x=10, y=10)

        stud_awarded_close = tk.Button(stud_awarded_fm, text="❌", bg="red", fg="white", command=stud_awarded_fm.destroy)
        stud_awarded_close.place(x=540, y=10)

        records = get_all_achievements()

        y = 70

        for name, class_year, achievement, reason, date_received, image_path in records:
            card = tk.Frame(stud_awarded_fm, bg="black", highlightbackground="cyan", highlightthickness=3)
            card.place(x=10, y=y, width=560, height=120)

            try:
                img = Image.open(image_path).resize((90, 90))
                photo = ImageTk.PhotoImage(img)
            except:
                img = Image.new("RGB", (90, 90), "gray")
            photo = ImageTk.PhotoImage(img)
            img_lb = tk.Label(card, image=photo, bg="black")
            img_lb.image = photo
            img_lb.place(x=10, y=10)

            card_fm_lb = tk.Label(card, text=name, font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black").place(x=120, y=5)
            achieve_year_lb = tk.Label(card, text=f"Year: {class_year}", fg="white", bg="black").place(x=120, y=30)
            name_of_achievement = tk.Label(card, text=f"Award: {achievement}", fg="yellow", bg="black").place(x=120, y=55)
            reason_achieve_lb = tk.Label(card, text=f"Reason: {reason}", fg="white", bg="black").place(x=120, y=75)
            date_of_achieve = tk.Label(card, text=f"Date: {date_received}", fg="orange", bg="black").place(x=400, y=5)

            y += 140

    def student_timetable():
        #display years timetable
        student_timetable_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
        student_timetable_fm.place(x=0, y=0, width=620, height=620)

        student_timetable_close = tk.Button(student_timetable_fm, text="❌", bg="red", fg="white",  command=lambda: (student_timetable_fm.destroy(), progress_page()))
        student_timetable_close.place(x=540, y=10)
        
        student_timetable_title = tk.Label(student_timetable_fm , text=f"{student_year.capitalize()} Timetable", font=("Comic Sans MS", 18, "bold"), bg="orange")
        student_timetable_title.place(x=10, y=10)
        
        rows = get_timetable_for_year(student_year)

        if not rows:
            no_timetable = tk.Label(student_timetable_fm, text="No timetable found for your year.", font=("Comic Sans MS", 14, "bold"), fg="red", bg="white")
            no_timetable.place(x=20, y=80)
            return

        timetable_card_canvas = tk.Canvas(student_timetable_fm, bg="white", highlightthickness=0)
        timetable_card_canvas.place(x=10, y=60, width=580, height=520)

        timetable_scrollbar = tk.Scrollbar(student_timetable_fm, orient="vertical", command=timetable_card_canvas.yview)
        timetable_scrollbar.place(x=590, y=60, height=520)

        timetable_card_canvas.configure(yscrollcommand=timetable_scrollbar.set)

        cards_fm = tk.Frame(timetable_card_canvas, bg="white")
        timetable_card_canvas.create_window((0, 0), window=cards_fm, anchor="nw")

        current_day = None
        y_dummy = 0
        y_position = 10


        for day, start_time, end_time, subject in rows:
            if day != current_day:
                current_day = day

                day_lb = tk.Label(cards_fm, text=day, font=("Comic Sans MS", 15, "bold"), bg="yellow")
                day_lb.place(x=10, y=y_position)

                y_position += 40

            card = tk.Frame(cards_fm, bg="royalblue", highlightbackground="black", highlightthickness=2)
            card.place(x=10, y=y_position, width=550, height=80)

            timetable_day = tk.Label(card, text=day, font=("Comic Sans MS", 12, "bold"), bg="royalblue")
            timetable_day.place(x=10, y=15)

            timetable_time = tk.Label(card, text=f"{start_time} - {end_time}", font=("Comic Sans MS", 12), bg="royalblue")
            timetable_time.place(x=100, y=15)

            timetable_subjects = tk.Label(card, text=subject, font=("Comic Sans MS", 12), bg="royalblue")
            timetable_subjects.place(x=280, y=15)

            y_position += 100
            y_dummy += 1

        cards_fm.update_idletasks()
        cards_fm.config(width=560, height=y_position + 20)
        timetable_card_canvas.config(scrollregion=timetable_card_canvas.bbox("all"))

    def progress_page():
        #It shows information related to the student’s progress.
        global progress_page_fm

        progress_page_fm = tk.Frame(pages_fm) 

        progress_page_student_timetable_btn = tk.Button(progress_page_fm, bg='black', command=lambda: (progress_page_fm.pack_forget(), student_timetable())) 
        progress_page_student_timetable_btn.place(x=0, y=0, width=620, height=140) 

        progress_page_student_timetable_btn = tk.Button(progress_page_fm, image=timetable_icon, bg='cyan', command=lambda: (progress_page_fm.pack_forget(), student_timetable()))
        progress_page_student_timetable_btn.place(x=10, y=10) 

        progress_page_student_time_table = tk.Label(progress_page_fm, text='Student TIMETABLE', font=("Courier New", 20, "bold"), bg='black', fg='cyan')
        progress_page_student_time_table.place(x=150, y=50)

        progress_page_student_attendance_btn = tk.Button(progress_page_fm, bg='crimson', command=lambda: (progress_page_fm.place_forget(), student_marked_attendance(student_id))) 
        progress_page_student_attendance_btn.place(x=0, y=150, width=310, height=140)

        progress_page_student_attendance_lb = tk.Button(progress_page_fm, image=attendance_icon, bg='blue', command=lambda: (progress_page_fm.place_forget(), student_marked_attendance(student_id))) 
        progress_page_student_attendance_lb.place(x=10, y=170) 

        progress_page_student_attendance = tk.Label(progress_page_fm, text='ATTENDANCE', font=("Courier New", 20, "bold"), bg='crimson', fg='blue') 
        progress_page_student_attendance.place(x=130, y=190) 
            
        progress_page_student_punctuality_btn = tk.Button(progress_page_fm, bg='darkblue', command=lambda: open_student_punctuality_page(student_id)) 
        progress_page_student_punctuality_btn.place(x=350, y=150, width=310, height=140) 
            
        progress_page_student_punctuality_lb = tk.Button(progress_page_fm, image=punctuality_icon, bg='black', command=lambda: open_student_punctuality_page(student_id)) 
        progress_page_student_punctuality_lb.place(x=430, y=170) 
            
        progress_page_student_punctuality = tk.Label(progress_page_fm, text='PUNCTUALITY', font=("Courier New", 20, "bold"), fg='crimson', bg='darkblue') 
        progress_page_student_punctuality.place(x=400, y=240) 
            
        progress_page_student_assignments_btn = tk.Button(progress_page_fm, bg='limegreen', command=student_assignment) 
        progress_page_student_assignments_btn.place(x=0, y=300, width=620, height=140) 
            
        progress_page_student_assignments_lb = tk.Button(progress_page_fm, image=assignment_icon, bg='fuchsia', command=student_assignment) 
        progress_page_student_assignments_lb.place(x=10, y=320) 
        
        progress_page_student_assignments = tk.Label(progress_page_fm, text='ASSIGNMENTS', font=("Courier New", 20, "bold"), bg='limegreen', fg='fuchsia') 
        progress_page_student_assignments.place(x=180, y=340) 
            
        progress_page_student_achievements_btn = tk.Button(progress_page_fm, bg='fuchsia', command=open_stud_awarded_page) 
        progress_page_student_achievements_btn.place(x=0, y=450, width=620, height=140) 
            
        progress_page_student_achievements_lb = tk.Button(progress_page_fm, image=achieve_icon, bg='limegreen', command=open_stud_awarded_page) 
        progress_page_student_achievements_lb.place(x=10, y=470) 
            
        progress_page_student_achievements = tk.Label(progress_page_fm, text='ACHIEVEMENTS', font=("Courier New", 20, "bold"), fg='limegreen', bg='fuchsia') 
        progress_page_student_achievements.place(x=180, y=490) 
            
        progress_page_fm.pack(fill=tk.BOTH, expand=True)

    def safegrading():
        #displays the safeguarding support page
        safegrading_page_fm = tk.Frame(pages_fm)
        safegrading_page_fm.place(x=10, y=10, width=600, height=600)

        safegrading_page_close = tk.Button(safegrading_page_fm,text="❌", bg="red", fg="white", command=safegrading_page_fm.destroy)
        safegrading_page_close.place(x=540, y=10)

        safegrading_page_lb = tk.Label(safegrading_page_fm, text='SAFEGRADING', font=("Courier New", 20, "bold"), fg='limegreen', bg='black') 
        safegrading_page_lb.place(x=10, y=10)

        safegrading_page_lb = tk.Label(safegrading_page_fm, text='The safety and well-being of our students is our top\npriority. We are committed to providing a safe, supportive,\nand caring environment for everyone in our school community.\nSafeguarding is everyone’s responsibility. All staff are\nfully trained, and our dedicated Safeguarding Team and\nleaders are always available to support and protect\nstudents.\nStudents also play a role by wearing their ID and lanyard,\nfollowing school rules, and reporting any concerns to a\ntrusted member of staff. You can also speak to the\nHeadteacher if needed. Parents and carers are key partners\nin keeping students safe.\nOur Safeguarding Team is always here to listen and help —\nno concern is too small.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite') 
        safegrading_page_lb.place(x=0, y=60)

        safegrading_page_lb = tk.Label(safegrading_page_fm, image=safe_bg)
        safegrading_page_lb.place(x=80, y=350)

    def leraning_support():
        #giving students information about academic support
        leraning_support_page_fm = tk.Frame(pages_fm)
        leraning_support_page_fm.place(x=10, y=10, width=600, height=630)

        leraning_support_page_close = tk.Button(leraning_support_page_fm,text="❌", bg="red", fg="white", command=leraning_support_page_fm.destroy)
        leraning_support_page_close.place(x=540, y=10)

        leraning_support_page_lb = tk.Label(leraning_support_page_fm, text='LEARNING SUPPORT', font=("Courier New", 20, "bold"), fg='limegreen', bg='black') 
        leraning_support_page_lb.place(x=10, y=10)

        leraning_support_page_lb = tk.Label(leraning_support_page_fm, text='Our dedicated Learning Support team is here to provide a\nwide range of resources to help students with learning\ndifficulties access education more easily and confidently.\nWe aim to support every student in reaching their full\npotential and meeting their year-group expectations.\n\nWe work closely with highly trained teachers who have\nexperience supporting a variety of special educational\nneeds. We recognise that every student is different, and\nsupport is tailored wherever possible.\n\nWe offer help in many ways, and students and parents are\nencouraged to reach out to discover how we can support you\nin achieving your goals.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        leraning_support_page_lb.place(x=0, y=60)

        leraning_support_lb = tk.Label(leraning_support_page_fm, image=lesson_bg)
        leraning_support_lb.place(x=80, y=350)

    def bursary_support():
        #explaining financial support and funding available
        bursary_support_page_fm = tk.Frame(pages_fm)
        bursary_support_page_fm.place(x=10, y=10, width=600, height=600)

        bursary_support_page_close = tk.Button(bursary_support_page_fm,text="❌", bg="red", fg="white", command=bursary_support_page_fm.destroy)
        bursary_support_page_close.place(x=540, y=10)

        bursary_support_page_lb = tk.Label(bursary_support_page_fm, text='BURSARY SUPPORT', font=("Courier New", 20, "bold"), fg='limegreen', bg='black') 
        bursary_support_page_lb.place(x=10, y=10)

        bursary_support_page_lb = tk.Label(bursary_support_page_fm, text='We offer a range of support options to help students with\nfunding and bursaries while studying, so finances do not\nbecome a barrier to learning. Our team can provide guidance\non available funding, help with applications, and assess\neligibility for financial assistance.\n\nFor more information or support, please speak to a\nmember of our Bursary Team.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        bursary_support_page_lb.place(x=0, y=60)

        bursary_support_lb = tk.Label(bursary_support_page_fm, image=bursary_bg)
        bursary_support_lb.place(x=80, y=300)

    def mental_support():
        #Explain how to be assisted with mental problems
        mental_support_page_fm = tk.Frame(pages_fm)
        mental_support_page_fm.place(x=10, y=10, width=600, height=600)

        mental_support_page_close = tk.Button(mental_support_page_fm,text="❌", bg="red", fg="white", command=mental_support_page_fm.destroy)
        mental_support_page_close.place(x=540, y=10)

        mental_support_page_lb = tk.Label(mental_support_page_fm, text='MENTAL HEALTH SUPPORT', font=("Courier New", 20, "bold"), fg='limegreen', bg='black') 
        mental_support_page_lb.place(x=10, y=10)

        mental_support_page_lb = tk.Label(mental_support_page_fm, text='All staff and students at MK College have access to free\ntherapy, mental health support, and advice both on and off\ncampus, available 24/7. Our Resilience Team supports\nstudents experiencing a wide range of social, emotional,\nand mental health challenges.\nWe offer initial assessments, one-to-one sessions, group\nsupport, and wellbeing advisors to help make college life\nmore manageable. We also provide helpful resources and work\nclosely with external support agencies to ensure you\nreceive the right support at the right time.\nTo access support, speak to your teachers or any staff\nmember you trust so a referral can be made. Our services\nare available online 24/7—please don’t hesitate\nto reach out.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        mental_support_page_lb.place(x=0, y=50)

        mental_support_lb = tk.Label(mental_support_page_fm, image=mental_bg)
        mental_support_lb.place(x=80, y=330)

    def stud_wellbeing_portal():
        #which acts as a hub linking students to different, support services such as safeguarding and mental health.
        wellbeing_portal_page_fm = tk.Frame(pages_fm)
        wellbeing_portal_page_fm.place(x=0, y=0, width=640, height=640)
        
        wellbeing_portal_page_lb = tk.Label(wellbeing_portal_page_fm, image=wellbeing_bg_icon)
        wellbeing_portal_page_lb.place(x=0, y=0)

        wellbeing_portal_page_close = tk.Button(wellbeing_portal_page_fm,text="❌", bg="red", fg="white", command=wellbeing_portal_page_fm.destroy)
        wellbeing_portal_page_close.place(x=540, y=10)

        wellbeing_portal_page_lb = tk.Label(wellbeing_portal_page_fm, text='Wellbeing Portal', font=('bold', 20), bg='green', fg='white')
        wellbeing_portal_page_lb.place(x=10, y=10)

        wellbeing_portal_btn = tk.Button(wellbeing_portal_page_fm, text='🦋🥀🌺🌻SAFEGRADING TEAM🌸🌼💐🦋', font=("Lucida Handwriting", 15, "bold"), bg='limegreen', fg='fuchsia', command=safegrading)
        wellbeing_portal_btn.place(x=20, y=260)

        wellbeing_portal_btn = tk.Button(wellbeing_portal_page_fm, text='📖🎒🔖LEARNING SUPPORT TEAM🎓🏫🧠', font=("Lucida Handwriting", 15, "bold"), bg='royalblue', fg='orange', command=leraning_support)
        wellbeing_portal_btn.place(x=100, y=110)

        wellbeing_portal_btn = tk.Button(wellbeing_portal_page_fm, text='😋🍇🎴BURSARY SUPPORT TEAM🍖🥓🥯', font=("Lucida Handwriting", 15, "bold"), bg='fuchsia', fg='darkblue', command=bursary_support)
        wellbeing_portal_btn.place(x=130, y=360)

        wellbeing_portal_btn = tk.Button(wellbeing_portal_page_fm, text='💫😃😆MENTAL HEALTH WELLBEING TEAM🍂💗🦕', font=("Lucida Handwriting", 15, "bold"), bg='cyan', fg='purple', command=mental_support)
        wellbeing_portal_btn.place(x=10, y=460)

    def behaviour_team():
        #explain how the team assist in creating a peaceful environment
        behaviour_team_page_fm = tk.Frame(pages_fm)
        behaviour_team_page_fm.place(x=0, y=0, width=640, height=640)

        behaviour_team_page_lb = tk.Label(behaviour_team_page_fm, text='Behaviour Team', font=('bold', 20), bg='green', fg='white')
        behaviour_team_page_lb.place(x=10, y=10)

        behaviour_team_page_close = tk.Button(behaviour_team_page_fm,text="❌", bg="red", fg="white", command=behaviour_team_page_fm.destroy)
        behaviour_team_page_close.place(x=540, y=10)

        behaviour_team_page_lb = tk.Label(behaviour_team_page_fm, text='Our Behaviour Team works to promote pride, accountability,\nand positive behaviour in every student. We understand that\nstrong emotions can sometimes lead to challenges, and we\nsupport students in managing these emotions in healthy and\nrespectful ways.\nWe uphold the school behaviour policy through supportive\nmeasures such as behaviour contracts and one-to-one sessions\nwhen needed. Our aim is to help students develop\nresponsibility, make positive choices, and succeed both in\nand out of the classroom.\nBy maintaining clear expectations, we create a safe, positive\nenvironment that reduces bullying and supports wellbeing.\nIf you have any concerns, please contact us. We may also get\nin touch if concerns are raised so we can\noffer the right support.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        behaviour_team_page_lb.place(x=0, y=50)

        behaviour_team_lb = tk.Label(behaviour_team_page_fm, image=behave_bg)
        behaviour_team_lb.place(x=80, y=350)


    def personal_development():
        #helping students access support for confidence, growth, life skills, and future planning.
        personal_development_page_fm = tk.Frame(pages_fm)
        personal_development_page_fm.place(x=0, y=0, width=640, height=640)

        personal_development_page_lb = tk.Label(personal_development_page_fm, text='Personal Development Team', font=('bold', 20), bg='green', fg='white')
        personal_development_page_lb.place(x=10, y=10)

        personal_development_page_close = tk.Button(personal_development_page_fm,text="❌", bg="red", fg="white", command=personal_development_page_fm.destroy)
        personal_development_page_close.place(x=540, y=10)

        personal_development_page_lb = tk.Label(personal_development_page_fm, text='Personal development is a vital part of school life, helping\nstudents grow academically, socially, and personally. School\nis not just about learning—it’s about discovering who you are,\nbuilding confidence, and developing essential life skills.\nOur Progress Mentors are here to guide and support you in\nreaching your full potential. They offer help with study\nskills, time management, career planning, and personal\nchallenges, through one-to-one sessions, group work,\nworkshops, and support programmes.\nWe provide a supportive environment where every student can\ngrow, be heard, and succeed.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        personal_development_page_lb.place(x=0, y=50)

        personal_development_lb = tk.Label(personal_development_page_fm, image=personal_bg)
        personal_development_lb.place(x=80, y=350)

    def book_free_group_page():
        #allowing students to book a free group tutoring session
        book_free_group_page_fm = tk.Frame(pages_fm)
        book_free_group_page_fm.place(x=0, y=0, width=640, height=640)

        book_free_group_page_lb = tk.Label(book_free_group_page_fm, text='Group Turtoring Team', font=('bold', 20), bg='darkblue', fg='cyan')
        book_free_group_page_lb.place(x=10, y=10)

        book_free_group_page_close = tk.Button(book_free_group_page_fm,text="❌", bg="red", fg="white", command=book_free_group_page_fm.destroy)
        book_free_group_page_close.place(x=540, y=10)

        group_stud_id = tk.Label(book_free_group_page_fm, text="Student ID:", font=("Comic Sans MS", 14))
        group_stud_id.place(x=60, y=80)
        group_stud_id_ent = tk.Entry(book_free_group_page_fm, font=("Comic Sans MS", 14))
        group_stud_id_ent.place(x=200, y=80, width=250)
        
        lesson_type_lbl = tk.Label(book_free_group_page_fm, text="Lesson Type:", font=("Comic Sans MS", 14))
        lesson_type_lbl.place(x=60, y=130)
        lesson_type_cb = ttk.Combobox(book_free_group_page_fm, values=["In-person", "Online"], state="readonly", font=("Comic Sans MS", 13))
        lesson_type_cb.place(x=200, y=130, width=250)
        lesson_type_cb.set("In-person")
        
        group_day_lbl = tk.Label(book_free_group_page_fm, text="Day:", font=("Comic Sans MS", 14))
        group_day_lbl.place(x=60, y=180)
        group_day_cb = ttk.Combobox(book_free_group_page_fm, values=DAYS, state="readonly", font=("Comic Sans MS", 13))
        group_day_cb.place(x=200, y=180, width=250)
        group_day_cb.set("Monday")

        group_subject_lbl = tk.Label(book_free_group_page_fm, text="Subject:", font=("Comic Sans MS", 14))
        group_subject_lbl.place(x=60, y=230)
        group_subject_ent = tk.Entry(book_free_group_page_fm, font=("Comic Sans MS", 14))
        group_subject_ent.place(x=200, y=230, width=250)

        time_lbl = tk.Label(book_free_group_page_fm, text="Time: 5:00 PM - 6:00 PM", font=("Comic Sans MS", 13), fg="grey")
        time_lbl.place(x=200, y=280)

        def update_time(event=None):
            if lesson_type_cb.get() == "Online":
                time_lbl.config(text="Time: 5:30 PM - 6:30 PM")
            else:
                time_lbl.config(text="Time: 5:00 PM - 6:00 PM")

        lesson_type_cb.bind("<<ComboboxSelected>>", update_time)
        
        def confirm_booking():
            student_id = group_stud_id_ent.get().strip()
            subject = group_subject_ent.get().strip()

            if not student_id or not subject:
                message_box("Please fill all fields")
                return

            save_group_booking(student_id, lesson_type_cb.get(), group_day_cb.get(), subject)

            message_box("Group tutoring session booked ✅")
            book_free_group_page_fm.destroy()

        book_group_sess_btn = tk.Button(book_free_group_page_fm, text="Book Session", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=confirm_booking)
        book_group_sess_btn.place(x=240, y=340)

    def book_free_1_page():
        #allowing students to book a free group tutoring session
        book_free_1_page_fm = tk.Frame(pages_fm)
        book_free_1_page_fm.place(x=0, y=0, width=640, height=640)

        book_free_1_page_lb = tk.Label(book_free_1_page_fm, text='1-1 Turtoring Team', font=('bold', 20), bg='darkblue', fg='cyan')
        book_free_1_page_lb.place(x=10, y=10)

        book_free_1_page_close = tk.Button(book_free_1_page_fm,text="❌", bg="red", fg="white", command=book_free_1_page_fm.destroy)
        book_free_1_page_close.place(x=540, y=10)

        one_one_stud_id = tk.Label(book_free_1_page_fm, text="Student ID:", font=("Comic Sans MS", 14))
        one_one_stud_id.place(x=60, y=80)
        one_one_stud_id_ent = tk.Entry(book_free_1_page_fm, font=("Comic Sans MS", 14))
        one_one_stud_id_ent.place(x=220, y=80, width=260)
        
        one_one_lesson = tk.Label(book_free_1_page_fm, text="Lesson Type:", font=("Comic Sans MS", 14))
        one_one_lesson.place(x=60, y=130)
        one_one_lesson_cb = ttk.Combobox(book_free_1_page_fm, values=["In-person", "Online"], state="readonly", font=("Comic Sans MS", 13))
        one_one_lesson_cb.place(x=220, y=130, width=260)
        one_one_lesson_cb.set("In-person")
 
        one_one_day = tk.Label(book_free_1_page_fm, text="Day:", font=("Comic Sans MS", 14))
        one_one_day.place(x=60, y=180)
        one_one_day_cb = ttk.Combobox(book_free_1_page_fm, values=ONE_ONE_DAYS, state="readonly", font=("Comic Sans MS", 13))
        one_one_day_cb.place(x=220, y=180, width=260)
        one_one_day_cb.set("Monday")

        one_one_subject_lbl = tk.Label(book_free_1_page_fm, text="Subject:", font=("Comic Sans MS", 14))
        one_one_subject_lbl.place(x=60, y=230)
        one_one_subject_ent = tk.Entry(book_free_1_page_fm, font=("Comic Sans MS", 14))
        one_one_subject_ent.place(x=220, y=230, width=260)
        
        one_one_time_lbl = tk.Label(book_free_1_page_fm, text="Time: 5:00 PM - 6:00 PM", font=("Comic Sans MS", 13), fg="grey")
        one_one_time_lbl.place(x=220, y=280)

        def update_time(event=None):
            if one_one_day_cb.get() == "Friday":
                one_one_time_lbl.config(text="Time: 6:00 PM - 7:00 PM")
            else:
                if one_one_lesson_cb.get() == "Online":
                    one_one_time_lbl.config(text="Time: 5:30 PM - 6:30 PM")
                else:
                    one_one_time_lbl.config(text="Time: 5:00 PM - 6:00 PM")

        one_one_day_cb.bind("<<ComboboxSelected>>", update_time)
        one_one_lesson_cb.bind("<<ComboboxSelected>>", update_time)

        def confirm_one_one_booking():
            student_id = one_one_stud_id_ent.get().strip()
            subject = one_one_subject_ent.get().strip()

            if not student_id or not subject:
                message_box("Please fill all fields")
                return
            
            save_one_one_booking(student_id, one_one_lesson_cb.get(), one_one_day_cb.get(), subject)

            message_box("1 on 1 tutoring session booked ✅")
            book_free_1_page_fm.destroy()

        book_one_one_sess_btn = tk.Button(book_free_1_page_fm, text="Book 1 on 1 Session", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=confirm_one_one_booking)
        book_one_one_sess_btn.place(x=220, y=340)

    def turtoring_stud_page():

        turtoring_stud_page_fm = tk.Frame(pages_fm)
        turtoring_stud_page_fm.place(x=0, y=0, width=640, height=640)

        turtoring_stud_page_lb = tk.Label(turtoring_stud_page_fm, text='Turtoring Team', font=('bold', 20), bg='green', fg='white')
        turtoring_stud_page_lb.place(x=10, y=10)

        turtoring_stud_page_close = tk.Button(turtoring_stud_page_fm,text="❌", bg="red", fg="white", command=turtoring_stud_page_fm.destroy)
        turtoring_stud_page_close.place(x=540, y=10)

        turtoring_stud_page_lb = tk.Label(turtoring_stud_page_fm, text='We have a team of tutors available to help you understand\nsubjects you may be struggling with. There are many free\ngroup sessions and a limited number of 1-to-1 sessions\navailable.\nIf you would like personal tutoring outside of school\nhours—such as after school, on weekends, or during school\nholidays; a subscription payment is required. Parents or\nguardians will need to speak with the Headteacher or a\nmember of teaching staff to arrange this.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        turtoring_stud_page_lb.place(x=0, y=50)

        turtoring_stud_page_group_btn = tk.Button(turtoring_stud_page_fm, text='Book Free Group Session', bg='darkblue', fg='cyan', font=("Courier New", 18, "bold"), command=book_free_group_page)
        turtoring_stud_page_group_btn.place(x=0, y=260)

        turtoring_stud_page_btn = tk.Button(turtoring_stud_page_fm, text='Book Free 1 to 1 Session', fg='darkblue', bg='cyan', font=("Courier New", 18, "bold"), command=book_free_1_page)
        turtoring_stud_page_btn.place(x=250, y=360)

        turtoring_stud_page_lb = tk.Label(turtoring_stud_page_fm, image=turtoring_bg)
        turtoring_stud_page_lb.place(x=10, y=400)

    def book_future_careers_app():
        #book a session for careers guidance
        book_future_careers_page_fm = tk.Frame(pages_fm)
        book_future_careers_page_fm.place(x=0, y=0, width=640, height=640)

        book_future_careers_page_lb = tk.Label(book_future_careers_page_fm, text='Careers & Futures Team', font=('bold', 20), bg='green', fg='white')
        book_future_careers_page_lb.place(x=10, y=10)

        book_future_careers_page_close = tk.Button(book_future_careers_page_fm,text="❌", bg="red", fg="white", command=book_future_careers_page_fm.destroy)
        book_future_careers_page_close.place(x=540, y=10)

        y = 100
        def label(text):
            nonlocal y
            future_careers_lbl = tk.Label(book_future_careers_page_fm, text=text, font=("Comic Sans MS", 13), bg="white")
            future_careers_lbl.place(x=20, y=y)
            y += 40
            return future_careers_lbl

        def entry():
            nonlocal y
            future_careers_ent = tk.Entry(book_future_careers_page_fm, font=("Comic Sans MS", 13))
            future_careers_ent.place(x=260, y=y-40, width=260)
            return future_careers_ent

        label("Student Name:")
        name_ent = entry()

        label("Year:")
        year_ent = entry()

        label("Date of Birth(YYYY-MM-DD):")
        dob_ent = entry()

        label("Day:")
        future_careers_day_cb = ttk.Combobox(book_future_careers_page_fm, values=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], state="readonly", font=("Comic Sans MS", 12))
        future_careers_day_cb.place(x=260, y=y-40, width=260)
        future_careers_day_cb.set("Monday")

        label("Available Time:")
        future_careers_time_cb = ttk.Combobox(book_future_careers_page_fm, state="readonly", font=("Comic Sans MS", 12))
        future_careers_time_cb.place(x=260, y=y-40, width=260)

        def update_times(event=None):
            day = future_careers_day_cb.get()
            if day == "Friday":
                future_careers_time_cb["values"] = [
                    "11:00 AM - 12:00 PM",
                    "12:00 PM - 1:00 PM",
                    "1:00 PM - 2:00 PM",
                    "2:00 PM - 3:00 PM"
                ]
            else:
                future_careers_time_cb["values"] = [
                    "1:00 PM - 2:00 PM",
                    "2:00 PM - 3:00 PM",
                    "3:00 PM - 4:00 PM",
                    "4:00 PM - 5:00 PM"
                ]
            future_careers_time_cb.current(0)

        future_careers_day_cb.bind("<<ComboboxSelected>>", update_times)
        update_times()

        def confirm_booking():
            name = name_ent.get().strip()
            year = year_ent.get().strip()
            dob = dob_ent.get().strip()
            day = future_careers_day_cb.get()
            time_slot = future_careers_time_cb.get()

            if not all([name, year, dob, day, time_slot]):
                message_box("Please fill in all fields")
                return

            save_future_careers_booking(name, year, dob, day, time_slot)
            message_box("Appointment booked successfully ✅")
            book_future_careers_page_fm.destroy()

        book_btn = tk.Button(book_future_careers_page_fm, text="BOOK APPOINTMENT", bg="limegreen", font=("Courier New", 16, "bold"), command=confirm_booking)
        book_btn.place(x=200, y=520)


    def future_careers_page():
        future_careers_page_fm = tk.Frame(pages_fm)
        future_careers_page_fm.place(x=0, y=0, width=640, height=640)

        future_careers_page_lb = tk.Label(future_careers_page_fm, text='Careers & Futures Team', font=('bold', 20), bg='green', fg='white')
        future_careers_page_lb.place(x=10, y=10)

        future_careers_page_close = tk.Button(future_careers_page_fm,text="❌", bg="red", fg="white", command=future_careers_page_fm.destroy)
        future_careers_page_close.place(x=540, y=10)

        future_careers_page_lb = tk.Label(future_careers_page_fm, text='With so many opportunities ahead, it’s normal to feel unsure\nwhich path to take. At MK College, our professionally\nqualified careers advisers provide independent guidance\nto help you explore your next steps.\nWhether you’re thinking about university, an apprenticeship,\nor starting work at eighteen, a confidential one-to-one\nappointment can help you make informed decisions.\nVisit our Careers and Futures page to learn more.\nWe also run curriculum-specific careers events to meet\nemployers and universities, plus workshops on CVs, UCAS,\nLinkedIn, and employment skills. Ask your tutor to book\na session for your class.', justify=tk.LEFT, font=("Courier New", 13, "bold"), fg='black', bg='ghostwhite')
        future_careers_page_lb.place(x=0, y=50)

        future_careers_page_btn = tk.Button( future_careers_page_fm, text='BOOK PERSONAL APPIONTMENT', fg='darkblue', bg='cyan', font=("Courier New", 18, "bold"), command=book_future_careers_app)
        future_careers_page_btn.place(x=250, y=330)
        
        future_careers_page_lb = tk.Label(future_careers_page_fm, image=future_careers_bg)
        future_careers_page_lb.place(x=80, y=400)


    def support_page():
        # main menu for all student support services
        support_page_fm = tk.Frame(pages_fm)

        support_page_lb = tk.Label(support_page_fm, text='Support Page', font=('Bold', 25), bg='purple', fg='ghostwhite')
        support_page_lb.place(x=10, y=10)

        wellbeing_portal_btn = tk.Button(support_page_fm, image=mental_health_team_icon, bg='purple', command=stud_wellbeing_portal)
        wellbeing_portal_btn.place(x=10, y=80)

        wellbeing_portal_lb = tk.Label(support_page_fm, text='Wellbeing Portal', font=("Courier New", 15, "bold"), bg='purple', fg='cyan')
        wellbeing_portal_lb.place(x=10, y=260)

        behaviour_team_btn = tk.Button(support_page_fm, image=behaviour_team_icon, bg='cyan', command=behaviour_team)
        behaviour_team_btn.place(x=300, y=80)

        behaviour_team_lb = tk.Label(support_page_fm, text='Behaviour Team', font=("Courier New", 15, "bold"), bg='purple', fg='cyan')
        behaviour_team_lb.place(x=300, y=260)

        personal_development_team_btn = tk.Button(support_page_fm, image=personal_development_team_icon, bg='purple', command=personal_development)
        personal_development_team_btn.place(x=10, y=300)

        personal_development_team_lb = tk.Label(support_page_fm, text='Personal\nDevelopment\nTeam', font=("Courier New", 15, "bold"), bg='purple', fg='cyan')
        personal_development_team_lb.place(x=10, y=500)

        turtoring_team_btn = tk.Button(support_page_fm, image=turtoring_team_icon, bg='purple', command=turtoring_stud_page)
        turtoring_team_btn.place(x=250, y=300)

        turtoring_team_lb = tk.Label(support_page_fm, text='Turtoring Team', font=("Courier New", 15, "bold"), bg='purple', fg='cyan')
        turtoring_team_lb.place(x=250, y=500)

        future_careers_team_btn = tk.Button(support_page_fm, image=future_careers_team_icon, bg='purple', command=future_careers_page)
        future_careers_team_btn.place(x=450, y=300)

        future_careers_team_lb = tk.Label(support_page_fm, text='Careers &\nFutures Team', font=("Courier New", 15, "bold"), bg='purple', fg='cyan')
        future_careers_team_lb.place(x=450, y=500)

        support_page_fm.pack(fill=tk.BOTH, expand=True)

    def book_genres_page():
        #display all genres in the library
        book_genres_fm = tk.Frame(pages_fm, bg="white", highlightbackground="orange", highlightthickness=4)
        book_genres_fm.place(x=0, y=0, width=600, height=600)

        book_genres_title = tk.Label(book_genres_fm, text="ALL GENRES", font=("Comic Sans MS", 22, "bold"), bg="blue", fg='magenta')
        book_genres_title.place(x=10, y=10)

        book_genres_close_btn = tk.Button(book_genres_fm, text="❌", bg="red", fg="white", font=("Comic Sans MS", 12, "bold"), command=book_genres_fm.destroy)
        book_genres_close_btn.place(x=540, y=10)

        genres_box = ScrolledText(book_genres_fm, font=("Comic Sans MS", 14), wrap="word")
        genres_box.place(x=10, y=70, width=560, height=500)
                    
        genres = get_genre_counts()
                    
        if not genres:
            genres_box.insert("end", "No genres found.")
        else:
            for genre, count in genres:
                genres_box.insert(
                    "end",
                    f"{genre}  →  {count} books\n"
                )
        genres_box.config(state="disabled")
    
    def book_details_page(book_id):
        #display the books details
        increment_book_click(book_id)  

        book = get_book_details(book_id)
        if not book:
            return

        _, book_id, genre, title, author, published, awards, age, day_added, image_path, *_ = book

        details_fm = tk.Frame(pages_fm, bg="white")
        details_fm.place(x=0, y=0, width=640, height=640)

        book_title_lbl = tk.Label(details_fm, text=title, font=("Comic Sans MS", 20, "bold"))
        book_title_lbl.place(x=10, y=10)
        
        try:
            img = Image.open(image_path) 
            img = img.resize((200, 260))
            photo = ImageTk.PhotoImage(img)
            img_lbl = tk.Label(details_fm, image=photo)
            img_lbl.image = photo
            img_lbl.place(x=20, y=60)
        
        except:
            pass
        
        info = (
            f"Author: {author}\n"
            f"Genre: {genre}\n"
            f"Published: {published}\n"
            f"Awards: {awards}\n"
            f"Age: {age}\n"
            f"Added: {day_added}"
        )

        book_info_lbl = tk.Label(details_fm, text=info, justify="left", font=("Comic Sans MS", 12))
        book_info_lbl.place(x=240, y=80)

        clear_expired_reservations()
        reservation = is_book_reserved(book_id)
        
        if reservation:
            student_id, expires_on = reservation
            
            currently_reserved = tk.Label(details_fm, text=f"📌 Book is currently reserved\nUntil: {expires_on}", font=("Comic Sans MS", 14, "bold"), fg="red", bg="white", justify="left")
            currently_reserved.place(x=240, y=380)

        else:    
            days_reserved = tk.Button(details_fm, text="📌 Reserve Book (3 days)", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=lambda: student_id_frame(book_id))
            days_reserved.place(x=240, y=380)

        days_reserved_close_btn = tk.Button(details_fm, text="❌", bg="red", command=details_fm.destroy)
        days_reserved_close_btn.place(x=580, y=10) 

        def student_id_frame(book_id):
            id_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            id_fm.place(x=150, y=200, width=340, height=200)
            
            enter_stud_id = tk.Label(id_fm, text="Student ID", font=("Comic Sans MS", 16, "bold"), bg="white")
            enter_stud_id.place(x=60, y=20)

            stud_id_entry = tk.Entry(id_fm, font=("Comic Sans MS", 14))
            stud_id_entry.place(x=50, y=70, width=240)

            def reserve_book(book_id, student_id):
                #reserve books
                reserved_on = date.today()
                expires_on = reserved_on + timedelta(days=3)
                connection = sqlite3.connect("school_data.db")
                cursor = connection.cursor()

                cursor.execute("""
                    INSERT INTO book_reservations
                    (book_id, student_id, reserved_on, expires_on)
                    VALUES (?, ?, ?, ?)
                """, (
                    book_id,
                    student_id,
                    reserved_on.isoformat(),
                    expires_on.isoformat()
                ))

                connection.commit()
                connection.close()

                message_box("Book reserved for 3 days.\nCollect book from library before\ndays expire")

            def confirm_reserve():
                student_id = stud_id_entry.get().strip()
                if not student_id:
                    message_box("Student ID is required")
                    return
                reserve_book(book_id, student_id)
                id_fm.destroy()

            confrim_reserve_btn = tk.Button(id_fm, text="Confrim Reservation", font=("Comic Sans MS", 12, "bold"), bg="limegreen", command=confirm_reserve)
            confrim_reserve_btn.place(x=80, y=120)

    def all_books_page():
        #display all books in the library
        all_books_fm = tk.Frame(pages_fm, bg="white")
        all_books_fm.place(x=0, y=0, width=640, height=640)
        
        all_book_lbl = tk.Label(all_books_fm, text="ALL BOOKS", font=("Comic Sans MS", 22, "bold"), bg="turquoise")
        all_book_lbl.place(x=10, y=10)
        
        all_book_close_btn = tk.Button(all_books_fm, text="❌", bg="red", command=all_books_fm.destroy)
        all_book_close_btn.place(x=580, y=10)
            
        canvas = tk.Canvas(all_books_fm, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(all_books_fm, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.place(x=10, y=60, width=600, height=560)
        scrollbar.place(x=610, y=60, height=560)

        content_fm = tk.Frame(canvas, bg="white")
        canvas.create_window((0, 0), window=content_fm, anchor="nw")

        content_fm.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        books = get_all_books()
        canvas.images = []

        for index, (book_id, title, author, image_path) in enumerate(books):
            row = index // 3
            col = index % 3

            shadow = tk.Frame(content_fm, bg="#cccccc")
            shadow.grid(row=row, column=col, padx=10, pady=10)
            shadow.config(width=180, height=240)
            shadow.grid_propagate(False)

            book_card = tk.Frame(shadow, bg="#f2f2f2", highlightbackground="#999", highlightthickness=1)
            book_card.place(x=0, y=0, width=180, height=240)
            try:
                img = Image.open(image_path).resize((120, 140))
                photo = ImageTk.PhotoImage(img)
                canvas.images.append(photo)

                img_lbl = tk.Label(book_card, image=photo, bg="#f2f2f2")
                img_lbl.grid(row=0, column=0, pady=(10, 5))
            except:
                no_img = tk.Label(book_card, text="No Image", bg="#f2f2f2")
                no_img.grid(row=0, column=0, pady=40)
            
            book_card_title_lbl = tk.Label(book_card, text=title, font=("Comic Sans MS", 11, "bold"), bg="#f2f2f2", wraplength=160, justify="center")
            book_card_title_lbl.grid(row=1, column=0, pady=(5, 0))

            book_card_author_lbl = tk.Label(book_card, text=f"by {author}", font=("Comic Sans MS", 10), bg="#f2f2f2")
            book_card_author_lbl.grid(row=2, column=0)

            book_card.grid_columnconfigure(0, weight=1)

            book_card.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
            for w in book_card.winfo_children():
                w.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))

    def renew_ent_page():
        #enable student to renew books
        renew_ent_fm = tk.Frame(pages_fm, bg="white")
        renew_ent_fm.place(x=0, y=0, width=640, height=640)
        
        renew_stud_book_id = tk.Label(renew_ent_fm, text="ENTER STUDENT ID", font=("Comic Sans MS", 20, "bold"), bg='lawngreen')
        renew_stud_book_id.place(x=200, y=150)
        
        id_entry = tk.Entry(renew_ent_fm, font=("Comic Sans MS", 16))
        id_entry.place(x=200, y=220, width=240)
        
        def load_student_books():
            student_id = id_entry.get().strip()
            if not student_id:
                message_box("Student ID required")
                return

            renew_stud_book(student_id)
            
        renew_ent_btn = tk.Button(renew_ent_fm, text="Go To Renew", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=load_student_books)
        renew_ent_btn.place(x=260, y=280)

        renew_ent_close_btn = tk.Button(renew_ent_fm, text="❌", bg="red", command=renew_ent_fm.destroy)
        renew_ent_close_btn.place(x=580, y=10)

    
    def renew_stud_book(student_id):
        renew_fm = tk.Frame(pages_fm, bg="white")
        renew_fm.place(x=0, y=0, width=640, height=640)

        renew_book_lbl = tk.Label(renew_fm, text=f"Borrowed Books for {student_id}", bg='cyan', font=("Comic Sans MS", 20, "bold"))
        renew_book_lbl.place(x=10, y=10)
        
        books = get_borrowed_books_for_student(student_id)

        if not books:
            no_renews = tk.Label(renew_fm, text="No books to renew", font=("Comic Sans MS", 14), fg="grey")
            no_renews.place(x=200, y=300)
            return
    
        y = 80
        for book_id, title, due_on in books:
            renew_book_info = tk.Label(renew_fm, text=f"{title}\nID: {book_id}\nDue: {due_on}", font=("Comic Sans MS", 12), justify="left")
            renew_book_info.place(x=40, y=y)

            renew_btn = tk.Button(renew_fm, text="Renew", bg="orange", command=lambda b=book_id, s=student_id: renew_book(b, s))
            renew_btn.place(x=400, y=y+20)
            y += 120

        renew_page_btn = tk.Button(renew_fm, text="❌", bg="red", command=renew_fm.destroy).place(x=580, y=10)

    def trending_books_page():
        #view all trending books
        trending_fm = tk.Frame(pages_fm, bg="white")
        trending_fm.place(x=0, y=0, width=640, height=640)
        
        trending_lbl = tk.Label(trending_fm, text="TRENDING BOOKS 🔥", font=("Comic Sans MS", 22, "bold"), bg="pink")
        trending_lbl.place(x=10, y=10)
        
        trendind_close_btn = tk.Button(trending_fm,text="❌", bg="red", command=trending_fm.destroy)
        trendind_close_btn.place(x=580, y=10)
        
        trending_canvas = tk.Canvas(trending_fm, bg="white", highlightthickness=0)
        trending_scrollbar = tk.Scrollbar(trending_fm, orient="vertical", command=trending_canvas.yview)
        trending_canvas.configure(yscrollcommand=trending_scrollbar.set)
        
        trending_canvas.place(x=10, y=60, width=600, height=560)
        trending_scrollbar.place(x=610, y=60, height=560)
        
        trending_content_fm = tk.Frame(trending_canvas, bg="white")
        trending_canvas.create_window((0, 0), window=trending_content_fm, anchor="nw")

        trending_content_fm.bind(
            "<Configure>",
            lambda e: trending_canvas.configure(scrollregion=trending_canvas.bbox("all"))
        )

        books = get_trending_books()
        trending_canvas.images = []
        
        for index, (book_id, title, author, image_path) in enumerate(books):
            row = index // 3
            col = index % 3

            shadow = tk.Frame(trending_content_fm, bg="#cccccc")
            shadow.grid(row=row, column=col, padx=10, pady=10)
            shadow.config(width=180, height=240)
            shadow.grid_propagate(False)

            book_card = tk.Frame(shadow, bg="#fff1f1", highlightbackground="#ff6666", highlightthickness=2)
            book_card.place(x=0, y=0, width=180, height=240)

            try:
                img = Image.open(image_path).resize((120, 140))
                photo = ImageTk.PhotoImage(img)
                trending_canvas.images.append(photo)
 
                book_img_bg = tk.Label(book_card, image=photo, bg="#fff1f1")
                book_img_bg.grid(row=0, column=0, pady=(10, 5))
            except:
                no_book_img = tk.Label(book_card, text="No Image", bg="#fff1f1")
                no_book_img.grid(row=0, column=0, pady=40)
                
            book_card_title = tk.Label(book_card, text=title, font=("Comic Sans MS", 11, "bold"), bg="#fff1f1", wraplength=160, justify="center")
            book_card_title.grid(row=1, column=0)

            book_card_author = tk.Label(book_card, text=f"by {author}", font=("Comic Sans MS", 10),bg="#fff1f1")
            book_card_author.grid(row=2, column=0)

            book_card.grid_columnconfigure(0, weight=1)

            book_card.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
            for w in book_card.winfo_children():
                w.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))

    def history_page():
        #books returned history
        history_fm = tk.Frame(pages_fm, bg="white")
        history_fm.place(x=0, y=0, width=640, height=640)
                
        history_lbl = tk.Label(history_fm, text="LIBRARY HISTORY", font=("Comic Sans MS", 22, "bold"), bg="grey")
        history_lbl.place(x=10, y=10)
                    
        history_close_btn = tk.Button(history_fm, text="❌", bg="red", command=history_fm.destroy)
        history_close_btn.place(x=580, y=10)

        canvas = tk.Canvas(history_fm, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(history_fm, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.place(x=10, y=60, width=600, height=560)
        scrollbar.place(x=610, y=60, height=560)

        content = tk.Frame(canvas, bg="white")
        canvas.create_window((0, 0), window=content, anchor="nw")

        content.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        connection = sqlite3.connect("school_data.db")
        cursor = connection.cursor()
        cursor.execute("""
            SELECT book_id, student_id, borrowed_on, days_kept, return_condition, notes
            FROM borrow_history
            ORDER BY id DESC
        """)
        records = cursor.fetchall()
        connection.close()

        for i, r in enumerate(records):
            book_id, student_id, borrowed_on, days_kept, condition, notes = r

            row, col = divmod(i, 3)

            card = tk.Frame(content, bg="#f2f2f2", width=180, height=260, highlightbackground="#999", highlightthickness=1)
            card.grid(row=row, column=col, padx=10, pady=10)
            card.grid_propagate(False)

            text = (
                f"📘 Book ID: {book_id}\n"
                f"👤 Student: {student_id}\n\n"
                f"📅 Borrowed: {borrowed_on}\n"
                f"⏳ Days kept: {days_kept}\n"
                f"📦 Condition:\n{condition}\n"
            )
                        
            history_card_lbl = tk.Label(card, text=text, font=("Comic Sans MS", 10), bg="#f2f2f2", justify="left", wraplength=160)
            history_card_lbl.place(x=10, y=10)

#create the library feature
    def library_page():
        global sreach_books_ent, search_results_fm
        check_overdue_alerts()

        library_page_fm = tk.Frame(pages_fm)
        library_page_fm.place(x=0, y=0, width=640, height=640)

        library_page_lb = tk.Label(library_page_fm, text='SCHOOL LIBRARY', font=('bold', 20), bg='darkblue', fg='fuchsia')
        library_page_lb.place(x=10, y=10)

        library_page_close = tk.Button(library_page_fm,text="❌", bg="red", fg="white", command=library_page_fm.destroy)
        library_page_close.place(x=540, y=10)

        total_count = get_total_books_count()
        total_books_lb = tk.Label(library_page_fm, text=str(total_count), bg='limegreen', font=("Comic Sans MS", 28, "bold"))
        total_books_lb.place(x=2, y=60, width=150, height=100)
        total_books_lb1 = tk.Label(library_page_fm, text='Total Books', bg='limegreen', font=("Comic Sans MS", 12, "bold"))
        total_books_lb1.place(x=24, y=130)

        borrowed_count = get_borrowed_books_count()
        borrowed_books_lb = tk.Label(library_page_fm, bg='orange', text=str(borrowed_count), font=("Comic Sans MS", 26, "bold"))
        borrowed_books_lb.place(x=160, y=60, width=150, height=100)
        borrowed_books_lbl = tk.Label(library_page_fm, bg='orange', text='Borrowed Books', font=("Comic Sans MS", 12, "bold"), justify=tk.LEFT)
        borrowed_books_lbl.place(x=170, y=130)

        available_count = get_available_books_count()
        available_books_lb = tk.Label(library_page_fm, bg='royalblue', text=str(available_count), font=("Comic Sans MS", 26, "bold"))
        available_books_lb.place(x=320, y=60, width=150, height=100)
        available_books_lbl = tk.Label(library_page_fm, bg='royalblue', text='Available Books', font=("Comic Sans MS", 12, "bold"), justify=tk.LEFT)
        available_books_lbl.place(x=330, y=130)

        overdue = get_overdue_books()
        overdue_count = len(overdue)
        overdue_books_lb = tk.Label(library_page_fm, bg='red', text=str(overdue_count), fg='cyan', font=("Comic Sans MS", 26, "bold"))
        overdue_books_lb.place(x=480, y=60, width=150, height=100)
        overdue_books_lbl = tk.Label(library_page_fm, text="Overdue Books", bg="red", fg="cyan", font=("Comic Sans MS", 12, "bold"))
        overdue_books_lbl.place(x=485, y=130)

        history_books = tk.Button(library_page_fm, text='History', font=("Comic Sans MS", 15, "bold"), bg='grey', command=history_page)
        history_books.place(x=2, y=180)

        genres_books = tk.Button(library_page_fm, text='Book genres', font=("Comic Sans MS", 15, "bold"), bg='purple', fg='white', command=book_genres_page)
        genres_books.place(x=110, y=180)

        trending_books = tk.Button(library_page_fm, text='Trending Books', font=("Comic Sans MS", 15, "bold"), bg='pink', command=trending_books_page)
        trending_books.place(x=260, y=180)

        all_books = tk.Button(library_page_fm, text='All Books', font=("Comic Sans MS", 15, "bold"), bg='turquoise', command=all_books_page)
        all_books.place(x=445, y=180)

        renew_book = tk.Button(library_page_fm, text='Renew Books', font=("Comic Sans MS", 16, "bold"), bg='darkcyan', fg='white')
        renew_book.place(x=330, y=580)
        renew_book.config(command=renew_ent_page)

        top_readers_txt = ScrolledText(library_page_fm, bg='darkblue', fg='gold')
        top_readers_txt.place(x=30, y=430, width=270, height=200)
        top_readers_canvas = tk.Canvas(library_page_fm, width=30, height=200, bg="palegreen", highlightthickness=0)
        top_readers_canvas.place(x=0, y=430)
        top_readers_canvas.create_text(20, 100, text="Top Readers", angle=90, font=("Comic Sans MS", 12, "bold"))
        top_readers_txt.config(state="disabled")

        def show_top_readers():
            top_readers_txt.config(state="normal")
            top_readers_txt.delete("1.0", "end")
            readers = get_top_readers()
            
            if not readers:
                top_readers_txt.insert("end", "No books Read Yet")
            else:
                for rank, (student_id, total) in enumerate(readers, start=1):
                    stars = "⭐" * min(rank, 5)
                    top_readers_txt.insert(
                        "end",
                        f"{rank}. {stars} Student {student_id}\n"
                        f"   Books Read: {total}\n\n"
                    )
                    
            top_readers_txt.config(state="disabled")

        show_top_readers()

        arlets_lb = tk.Label(library_page_fm, text='Arlets', font=("Comic Sans MS", 13, "bold"))
        arlets_lb.place(x=20, y=240)
        arlets_txt = ScrolledText(library_page_fm, bg='darkblue', fg='pink', font=("Comic Sans MS", 13))
        arlets_txt.place(x=2, y=270, width=300, height=150)
        arlets_txt.config(state="disabled")

        def show_alerts():
            arlets_txt.config(state="normal")
            arlets_txt.delete("1.0", "end")
            
            alerts = load_alerts()
            if not alerts:
                arlets_txt.insert("end", "No alerts yet 📭")
            else:
                for message, created_on in alerts:
                    arlets_txt.insert(
                        "end",
                        f"📅 {created_on}\n{message}\n\n"
                    )

            arlets_txt.config(state="disabled")

        show_alerts()

        sreach_books_lb = tk.Label(library_page_fm, text='Sreach Books', font=("Comic Sans MS", 12, "bold"))
        sreach_books_lb.place(x=400, y=240)
        sreach_books_ent = tk.Entry(library_page_fm, font=("Comic Sans MS", 12, "bold"), highlightbackground='black', highlightthickness=4)
        sreach_books_ent.place(x=320, y=270, width=300)
        search_results_canvas = tk.Canvas(library_page_fm, bg="white", highlightthickness=2)
        search_results_canvas.place(x=320, y=305, width=300, height=250)
        search_scroll = tk.Scrollbar(library_page_fm, orient="vertical", command=search_results_canvas.yview)
        search_scroll.place(x=620, y=305, height=250)
        search_results_canvas.configure(yscrollcommand=search_scroll.set)
        search_results_fm = tk.Frame(search_results_canvas, bg="white")
        window_id = search_results_canvas.create_window((0, 0), window=search_results_fm, anchor="nw")
        search_results_fm.bind(
            "<Configure>",
            lambda e: search_results_canvas.configure(scrollregion=search_results_canvas.bbox("all"))
        )

        def search_books_by_title(prefix):
            connection = sqlite3.connect("school_data.db")
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT book_id, title
                FROM library_books
                WHERE title LIKE ? COLLATE NOCASE
                ORDER BY title
                LIMIT 25
            """, ("%" + prefix + "%",))
            
            rows = cursor.fetchall()
            connection.close()
            return rows
        
        def refresh_scrollregion(event=None):
            search_results_canvas.configure(scrollregion=search_results_canvas.bbox("all"))
            search_results_canvas.itemconfig(window_id, width=search_results_canvas.winfo_width())
            
        search_results_fm.bind("<Configure>", refresh_scrollregion)
        search_results_canvas.bind("<Configure>", refresh_scrollregion)

        def update_search_results(event=None):

            keyword = sreach_books_ent.get().strip()
            for widget in search_results_fm.winfo_children():
                widget.destroy()
            
            if not keyword:
                return

            results = search_books_by_title(keyword)

            if not results:
                lbl = tk.Label(search_results_fm, text="No books found", font=("Comic Sans MS", 11), fg="grey", bg="white")
                lbl.place(x=10, y=10)
                return
        
            y = 5
            for book_id, title in results:
                btn = tk.Button(search_results_fm, text=title, font=("Comic Sans MS", 11, "bold"), bg="lightyellow", anchor="w", relief="flat", command=lambda b=book_id: book_details_page(b))
                btn.pack(fill="x", padx=5, pady=2)
                y += 35
        sreach_books_ent.bind("<KeyRelease>", update_search_results)
            
    def library_open():
        library_open_fm = tk.Frame(pages_fm)
        library_open_fm.place(x=0, y=0, width=640, height=640)

        library_open_lb = tk.Label(library_open_fm, text='LIBRARY PAGE', font=('bold', 20), bg='darkblue', fg='fuchsia')
        library_open_lb.place(x=10, y=10)

        library_open_close = tk.Button(library_open_fm,text="❌", bg="red", fg="white", command=library_open_fm.destroy)
        library_open_close.place(x=540, y=10)

        library_open_welcome_lb =  tk.Label(library_open_fm, text='Welcome to the library!\n\nWe are pleased to welcome all students to this\nquiet and friendly space for learning, reading,\nand discovery.\nWhether you are here to study, explore new ideas,\nor enjoy a book, we hope you feel comfortable\nand inspired during your visit.', justify=tk.LEFT, font=("Courier New", 15, "bold"))
        library_open_welcome_lb.place(x=10, y=50)

        library_open_welcome_btn = tk.Button(library_open_fm, text='Welcome To The Library', font=("Comic Sans MS", 18, "bold"), bg='darkblue', fg='limegreen', command=library_page)
        library_open_welcome_btn.place(x=10, y=300)

#students can book a quiet study room
    def study_room_page():

        study_room_page_fm = tk.Frame(pages_fm)
        study_room_page_fm.place(x=0, y=0, width=640, height=640)

        study_room_page_lb = tk.Label(study_room_page_fm, text='BOOK STUDY ROOM', font=('bold', 20), bg='darkblue', fg='fuchsia')
        study_room_page_lb.place(x=10, y=10)

        study_room_page_close = tk.Button(study_room_page_fm,text="❌", bg="red", fg="white", command=study_room_page_fm.destroy)
        study_room_page_close.place(x=540, y=10)

        y = 50
        
        def field(label):
            nonlocal y
            room_lbl = tk.Label(study_room_page_fm, text=label, font=("Comic Sans MS", 11, "bold"))
            room_lbl.place(x=20, y=y)
            room_entry = tk.Entry(study_room_page_fm, font=("Comic Sans MS", 11), highlightbackground='black', highlightthickness=3)
            room_entry.place(x=220, y=y)
            y += 40
            return room_entry

        name_entry = field("Student Name:")
        id_entry = field("Student ID:")
        year_entry = field("Year:")

        reason_lb = tk.Label(study_room_page_fm, text="Reason:", font=("Comic Sans MS", 11, "bold"))
        reason_lb.place(x=20, y=y)
        reason_text = tk.Text(study_room_page_fm, width=40, height=3, font=("Comic Sans MS", 11), highlightbackground='black', highlightthickness=2)
        reason_text.place(x=220, y=y)
        y += 150

        date_txt = tk.Label(study_room_page_fm, text="Date (YYYY-MM-DD):", font=("Comic Sans MS", 11, "bold"))
        date_txt.place(x=20, y=250)
        date_entry = tk.Entry(study_room_page_fm, font=("Comic Sans MS", 11), highlightbackground='black', highlightthickness=2)
        date_entry.insert(0, date.today().isoformat())
        date_entry.place(x=220, y=250)

        start_time_txt = tk.Label(study_room_page_fm, text="Start Time (HH:MM):", font=("Comic Sans MS", 11, "bold"))
        start_time_txt.place(x=20, y=290)
        time_entry = tk.Entry(study_room_page_fm, font=("Comic Sans MS", 11), highlightbackground='black', highlightthickness=2)
        time_entry.place(x=220, y=290)

        duration_lbl = tk.Label(study_room_page_fm, text="Duration (hours):", font=("Comic Sans MS", 11, "bold"))
        duration_lbl.place(x=20, y=330)
        duration_entry = tk.Entry(study_room_page_fm, font=("Comic Sans MS", 11), highlightbackground='black', highlightthickness=2)
        duration_entry.place(x=220, y=330)

        avaliable_room_lbl = tk.Label(study_room_page_fm, text="Room:", font=("Comic Sans MS", 11, "bold"))
        avaliable_room_lbl.place(x=20, y=370)

        avaliable_room_box = Combobox(study_room_page_fm, values=list(range(1, 31)), state="readonly", font=("Comic Sans MS", 11))
        avaliable_room_box.place(x=220, y=370)
        avaliable_room_box.current(0)

        availability_lbl = tk.Label(study_room_page_fm, text="Room availability:", font=("Comic Sans MS", 11, "bold"))
        availability_lbl.place(x=20, y=400)
        availability_box = ScrolledText(study_room_page_fm, width=50, height=8, font=("Comic Sans MS", 11), wrap="word")
        availability_box.place(x=20, y=430, width=580, height=160)
        availability_box.config(state="disabled")

        def refresh_availability(*args):
            date = date_entry.get()
            time = time_entry.get()
            duration = duration_entry.get()

            if not date or not time or not duration:
                return

            try:
                available, full = get_room_availability(date, time, duration)
            except:
                return

            availability_box.config(state="normal")
            availability_box.delete("1.0", "end")

            availability_box.insert("end", "Available rooms:\n")
            availability_box.insert("end", ", ".join(map(str, available)) or "None")
            availability_box.insert("end", "\n\nOccupied rooms:\n")
            availability_box.insert("end", ", ".join(map(str, full)) or "None")

            availability_box.config(state="disabled")

        date_entry.bind("<KeyRelease>", refresh_availability)
        time_entry.bind("<KeyRelease>", refresh_availability)
        duration_entry.bind("<KeyRelease>", refresh_availability)
        avaliable_room_box.bind("<<ComboboxSelected>>", refresh_availability)

        def submit_booking():

            try:
                year = int(year_entry.get())
            except ValueError:
                message_box("Year must be a whole number.")
                return
            
            try:
                duration = float(duration_entry.get())
            except ValueError:
                message_box("Duration must be a number \n (e.g. 1 or 1.5 hours).")
                return

            try:
                room = int(avaliable_room_box.get())
            except ValueError:
                message_box("Please select a valid room number.")
                return
            
            if year < 8:
                message_box("Only students in Year 8 or above can book a study room.")
                return
            
            available, _ = get_room_availability(
                date_entry.get(),
                time_entry.get(),
                duration
            )

            if room not in available:
                message_box( f"Room {room} is already occupied during this time.")
                return
            
            try:
                save_study_room_booking(
                    id_entry.get(),
                    name_entry.get(),
                    year,
                    reason_text.get("1.0", "end").strip(),
                    date_entry.get(),
                    time_entry.get(),
                    duration,
                    room
                )

            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                return

            message_box("Study room booked")

        submit_btn = tk.Button(study_room_page_fm, text="✅ Submit Booking", font=("Comic Sans MS", 12, "bold"), bg="limegreen", command=submit_booking)
        submit_btn.place(x=290, y=590)

    def link1():
        webbrowser.open(
            "https://corbettmaths.com/"
        )

    def link2():
        webbrowser.open(
            "https://www.mathsgenie.co.uk/#google_vignette"
        )

    def link3():
        webbrowser.open(
            "https://cognitoedu.org/home"
        )

    def link4():
        webbrowser.open(
            "https://www.tutor2u.net/?srsltid=AfmBOoojgeCgyg-xjFayv1r4RoeaVROoH2Xn5qaKuqCwZaTx-LEEwTHx"
        )

    def link5():
        webbrowser.open(
            "https://www.bbc.co.uk/bitesize"
        )

    def link6():
        webbrowser.open(
            "https://passfunctionalskills.co.uk/"
        )

    def link7():
        webbrowser.open(
            "https://www.physicsandmathstutor.com/"
        )

    def link8():
        webbrowser.open(
            "https://mrbruff.com/?v=7885444af42e"
        )

    def link9():
        webbrowser.open(
            "https://www.freesciencelessons.co.uk/"
        )

    def link10():
        webbrowser.open(
            "https://www.twinkl.co.uk/"
        )

    def link11():
        webbrowser.open(
            "https://whiteroseeducation.com/"
        )

    def link12():
        webbrowser.open(
            "https://isaaccomputerscience.org/"
        )

    def link13():
        webbrowser.open(
            "https://www.studyfetch.com/"
        )

    def link14():
        webbrowser.open(
            "https://quizlet.com/gb"
        )

    def link15():
        webbrowser.open(
            "https://www.khanacademy.org/"
        )

    def link16():
        webbrowser.open(
            "https://senecalearning.com/en-GB/"
        )

    def link17():
        webbrowser.open(
            "https://uplearn.co.uk/pricing/"
        )

#links that lead to study websites
    def study_links_page():
        study_links_page_fm = tk.Frame(pages_fm)
        study_links_page_fm.place(x=0, y=0, width=640, height=640)

        study_links_page_lb = tk.Label(study_links_page_fm, text='STUDY LINKS', font=('bold', 20), bg='darkblue', fg='fuchsia')
        study_links_page_lb.place(x=10, y=10)

        study_links_page_close = tk.Button(study_links_page_fm,text="❌", bg="red", fg="white", command=study_links_page_fm.destroy)
        study_links_page_close.place(x=540, y=10)

        study_links_page_btn1 = tk.Button(study_links_page_fm, text='Corberttmaths', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link1)
        study_links_page_btn1.place(x=10, y=50)

        study_links_page_btn2 = tk.Button(study_links_page_fm, text='Maths Geine', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link2)
        study_links_page_btn2.place(x=10, y=120)

        study_links_page_btn3 = tk.Button(study_links_page_fm, text='Cognito', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link3)
        study_links_page_btn3.place(x=10, y=190)

        study_links_page_btn4 = tk.Button(study_links_page_fm, text='Tutor2u', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link4)
        study_links_page_btn4.place(x=10, y=260)

        study_links_page_btn5 = tk.Button(study_links_page_fm, text='bbc bitesize', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link5)
        study_links_page_btn5.place(x=10, y=330)

        study_links_page_btn6 = tk.Button(study_links_page_fm, text='Pass Functional Skills', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link6)
        study_links_page_btn6.place(x=10, y=400)

        study_links_page_btn7 = tk.Button(study_links_page_fm, text='PMT', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link7)
        study_links_page_btn7.place(x=10, y=470)

        study_links_page_btn8 = tk.Button(study_links_page_fm, text='Mr Buff', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link8)
        study_links_page_btn8.place(x=10, y=540)

        study_links_page_btn9 = tk.Button(study_links_page_fm, text='Free Science Lessons', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link9)
        study_links_page_btn9.place(x=300, y=50)

        study_links_page_btn10 = tk.Button(study_links_page_fm, text='Twinkl', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link10)
        study_links_page_btn10.place(x=300, y=120)

        study_links_page_btn11 = tk.Button(study_links_page_fm, text='White Rose', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link11)
        study_links_page_btn11.place(x=300, y=190)

        study_links_page_btn12 = tk.Button(study_links_page_fm, text='Isaac Computer Science', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link12)
        study_links_page_btn12.place(x=300, y=260)

        study_links_page_btn13 = tk.Button(study_links_page_fm, text='Studyfetch', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link13)
        study_links_page_btn13.place(x=300, y=330)

        study_links_page_btn14 = tk.Button(study_links_page_fm, text='Quizlet', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link14)
        study_links_page_btn14.place(x=300, y=400)

        study_links_page_btn15 = tk.Button(study_links_page_fm, text='Khanacademy', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link15)
        study_links_page_btn15.place(x=300, y=470)

        study_links_page_btn16 = tk.Button(study_links_page_fm, text='Senecalearning', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link16)
        study_links_page_btn16.place(x=220, y=540)

        study_links_page_btn17 = tk.Button(study_links_page_fm, text='uplearn', bg='royalblue', fg='black', font=("Comic Sans MS", 18, "bold"), command=link17)
        study_links_page_btn17.place(x=500, y=540)

#create a simple sign up feature for computer science team
    def sign_up_java_page():
        sign_up_java_fm = tk.Frame(pages_fm)
        sign_up_java_fm.place(x=0, y=0, width=640, height=640)

        sign_up_java_lb = tk.Label(sign_up_java_fm, text='SIGN UP HERE', font=('bold', 20), bg='blue')
        sign_up_java_lb.place(x=10, y=10)

        sign_up_java_close = tk.Button(sign_up_java_fm,text="❌", bg="red", fg="white", command=sign_up_java_fm.destroy)
        sign_up_java_close.place(x=540, y=10)

        y = 60
        def field(label):
            nonlocal y
            lbl = tk.Label(sign_up_java_fm, text=label, font=("Comic Sans MS", 11, "bold"))
            lbl.place(x=20, y=y)
            ent = tk.Entry(sign_up_java_fm, font=("Comic Sans MS", 11))
            ent.place(x=250, y=y)
            y += 40
            return ent
        
        name_entry = field("Name:")
        age_entry = field("Age:")
        year_entry = field("Year:")

        reason_lbl = tk.Label(sign_up_java_fm, text="Why do you want to join?", font=("Comic Sans MS", 11, "bold"))
        reason_lbl.place(x=20, y=y)
        reason_text = tk.Text(sign_up_java_fm, width=30, height=4, font=("Comic Sans MS", 11))
        reason_text.place(x=250, y=y)
        y += 110

        new_lbl = tk.Label(sign_up_java_fm, text="New to Java?", font=("Comic Sans MS", 11, "bold"))
        new_lbl.place(x=20, y=y)
        
        new_var = tk.StringVar(value="Yes")
        
        yes_btn = tk.Radiobutton(sign_up_java_fm, text="Yes", variable=new_var, value="Yes").place(x=250, y=y)
        no_btn = tk.Radiobutton(sign_up_java_fm, text="No", variable=new_var, value="No").place(x=320, y=y)
        y += 40

        projects_lbl = tk.Label(sign_up_java_fm, text="Projects done:", font=("Comic Sans MS", 11, "bold"))
        projects_lbl.place(x=20, y=y)
        projects_text = tk.Text(sign_up_java_fm, width=30, height=3, font=("Comic Sans MS", 11))
        projects_text.place(x=250, y=y)
        y += 90

        def submit_java():
            name = name_entry.get().strip()
            age = age_entry.get().strip()
            year = year_entry.get().strip()
            reason = reason_text.get("1.0", "end").strip()
            new_to_java = new_var.get()
            projects_done = projects_text.get("1.0", "end").strip()
            
            if not name or not age or not year or not reason:
                messagebox.showerror("Error", "Please fill in Name, Age, Year, and Reason.")
                return

            try:
                age_int = int(age)
                year_int = int(year)
            except ValueError:
                messagebox.showerror("Error", "Age and Year must be numbers.")
                return

            try:
                save_java_student(name, age_int, year_int, reason, new_to_java, projects_done)
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                return

            message_box("Welcome to Java")

            name_entry.delete(0, "end")
            age_entry.delete(0, "end")
            year_entry.delete(0, "end")
            reason_text.delete("1.0", "end")
            projects_text.delete("1.0", "end")
            new_var.set("Yes")

        submit_btn = tk.Button(sign_up_java_fm, text="✅ Submit", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=submit_java)
        submit_btn.place(x=260, y=y)

    def sign_up_py_page():
        sign_up_py_fm = tk.Frame(pages_fm)
        sign_up_py_fm.place(x=0, y=0, width=640, height=640)

        sign_up_py_lb = tk.Label(sign_up_py_fm, text='SIGN UP HERE', font=('bold', 20), bg='blue')
        sign_up_py_lb.place(x=10, y=10)

        sign_up_py_close = tk.Button(sign_up_py_fm,text="❌", bg="red", fg="white", command=sign_up_py_fm.destroy)
        sign_up_py_close.place(x=540, y=10)

        y = 60
        def field(label):
            nonlocal y
            lbl = tk.Label(sign_up_py_fm, text=label, font=("Comic Sans MS", 11, "bold"))
            lbl.place(x=20, y=y)
            ent = tk.Entry(sign_up_py_fm, font=("Comic Sans MS", 11))
            ent.place(x=250, y=y)
            y += 40
            return ent
        
        name_entry = field("Name:")
        age_entry = field("Age:")
        year_entry = field("Year:")

        reason_lbl = tk.Label(sign_up_py_fm, text="Why do you want to join?", font=("Comic Sans MS", 11, "bold"))
        reason_lbl.place(x=20, y=y)
        reason_text = tk.Text(sign_up_py_fm, width=30, height=4, font=("Comic Sans MS", 11))
        reason_text.place(x=250, y=y)
        y += 110

        new_lbl = tk.Label(sign_up_py_fm, text="New to Python?", font=("Comic Sans MS", 11, "bold"))
        new_lbl.place(x=20, y=y)
        
        new_var = tk.StringVar(value="Yes")
        
        yes_btn = tk.Radiobutton(sign_up_py_fm, text="Yes", variable=new_var, value="Yes").place(x=250, y=y)
        no_btn = tk.Radiobutton(sign_up_py_fm, text="No", variable=new_var, value="No").place(x=320, y=y)
        y += 40

        projects_lbl = tk.Label(sign_up_py_fm, text="Projects done:", font=("Comic Sans MS", 11, "bold"))
        projects_lbl.place(x=20, y=y)
        projects_text = tk.Text(sign_up_py_fm, width=30, height=3, font=("Comic Sans MS", 11))
        projects_text.place(x=250, y=y)
        y += 90

        def submit_py():
            name = name_entry.get().strip()
            age = age_entry.get().strip()
            year = year_entry.get().strip()
            reason = reason_text.get("1.0", "end").strip()
            new_to_java = new_var.get()
            projects_done = projects_text.get("1.0", "end").strip()
            
            if not name or not age or not year or not reason:
                message_box("Please fill in Name, Age, Year, and Reason.")
                return

            try:
                age_int = int(age)
                year_int = int(year)
            except ValueError:
                message_box("Age and Year must be numbers.")
                return

            try:
                save_by_student(name, age_int, year_int, reason, new_to_java, projects_done)
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                return

            message_box("Welcome to Python")

            name_entry.delete(0, "end")
            age_entry.delete(0, "end")
            year_entry.delete(0, "end")
            reason_text.delete("1.0", "end")
            projects_text.delete("1.0", "end")
            new_var.set("Yes")

        submit_btn = tk.Button(sign_up_py_fm, text="✅ Submit", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=submit_py)
        submit_btn.place(x=260, y=y)


    def sign_up_html_css_page():
        sign_up_html_css_fm = tk.Frame(pages_fm)
        sign_up_html_css_fm.place(x=0, y=0, width=640, height=640)

        sign_up_html_css_lb = tk.Label(sign_up_html_css_fm, text='SIGN UP HERE', font=('bold', 20), bg='blue')
        sign_up_html_css_lb.place(x=10, y=10)

        sign_up_html_css_close = tk.Button(sign_up_html_css_fm,text="❌", bg="red", fg="white", command=sign_up_html_css_fm.destroy)
        sign_up_html_css_close.place(x=540, y=10)

        y = 60
        def field(label):
            nonlocal y
            lbl = tk.Label(sign_up_html_css_fm, text=label, font=("Comic Sans MS", 11, "bold"))
            lbl.place(x=20, y=y)
            ent = tk.Entry(sign_up_html_css_fm, font=("Comic Sans MS", 11))
            ent.place(x=250, y=y)
            y += 40
            return ent
        
        name_entry = field("Name:")
        age_entry = field("Age:")
        year_entry = field("Year:")

        reason_lbl = tk.Label(sign_up_html_css_fm, text="Why do you want to join?", font=("Comic Sans MS", 11, "bold"))
        reason_lbl.place(x=20, y=y)
        reason_text = tk.Text(sign_up_html_css_fm, width=30, height=4, font=("Comic Sans MS", 11))
        reason_text.place(x=250, y=y)
        y += 110

        new_lbl = tk.Label(sign_up_html_css_fm, text="New to html/css?", font=("Comic Sans MS", 11, "bold"))
        new_lbl.place(x=20, y=y)
        
        new_var = tk.StringVar(value="Yes")
        
        yes_btn = tk.Radiobutton(sign_up_html_css_fm, text="Yes", variable=new_var, value="Yes").place(x=250, y=y)
        no_btn = tk.Radiobutton(sign_up_html_css_fm, text="No", variable=new_var, value="No").place(x=320, y=y)
        y += 40

        projects_lbl = tk.Label(sign_up_html_css_fm, text="Projects done:", font=("Comic Sans MS", 11, "bold"))
        projects_lbl.place(x=20, y=y)
        projects_text = tk.Text(sign_up_html_css_fm, width=30, height=3, font=("Comic Sans MS", 11))
        projects_text.place(x=250, y=y)
        y += 90

        def submit_html_css():
            name = name_entry.get().strip()
            age = age_entry.get().strip()
            year = year_entry.get().strip()
            reason = reason_text.get("1.0", "end").strip()
            new_to_html_css = new_var.get()
            projects_done = projects_text.get("1.0", "end").strip()
            
            if not name or not age or not year or not reason:
                message_box("Please fill in Name, Age,\nYear, and Reason.")
                return

            try:
                age_int = int(age)
                year_int = int(year)
            except ValueError:
                message_box("Age and Year must be numbers.")
                return

            try:
                save_html_css_student(name, age_int, year_int, reason, new_to_html_css, projects_done)
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                return

            message_box("Welcome to html/css")

            name_entry.delete(0, "end")
            age_entry.delete(0, "end")
            year_entry.delete(0, "end")
            reason_text.delete("1.0", "end")
            projects_text.delete("1.0", "end")
            new_var.set("Yes")

        submit_btn = tk.Button(sign_up_html_css_fm, text="✅ Submit", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=submit_html_css)
        submit_btn.place(x=260, y=y)

    def sign_up_csharp_page():
        sign_up_csharp_fm = tk.Frame(pages_fm)
        sign_up_csharp_fm.place(x=0, y=0, width=640, height=640)

        sign_up_csharp_lb = tk.Label(sign_up_csharp_fm, text='SIGN UP HERE', font=('bold', 20), bg='blue')
        sign_up_csharp_lb.place(x=10, y=10)

        sign_up_csharp_close = tk.Button(sign_up_csharp_fm,text="❌", bg="red", fg="white", command=sign_up_csharp_fm.destroy)
        sign_up_csharp_close.place(x=540, y=10)

        y = 60
        def field(label):
            nonlocal y
            lbl = tk.Label(sign_up_csharp_fm, text=label, font=("Comic Sans MS", 11, "bold"))
            lbl.place(x=20, y=y)
            ent = tk.Entry(sign_up_csharp_fm, font=("Comic Sans MS", 11))
            ent.place(x=250, y=y)
            y += 40
            return ent
        
        name_entry = field("Name:")
        age_entry = field("Age:")
        year_entry = field("Year:")

        reason_lbl = tk.Label(sign_up_csharp_fm, text="Why do you want to join?", font=("Comic Sans MS", 11, "bold"))
        reason_lbl.place(x=20, y=y)
        reason_text = tk.Text(sign_up_csharp_fm, width=30, height=4, font=("Comic Sans MS", 11))
        reason_text.place(x=250, y=y)
        y += 110

        new_lbl = tk.Label(sign_up_csharp_fm, text="New to html/css?", font=("Comic Sans MS", 11, "bold"))
        new_lbl.place(x=20, y=y)
        
        new_var = tk.StringVar(value="Yes")
        
        yes_btn = tk.Radiobutton(sign_up_csharp_fm, text="Yes", variable=new_var, value="Yes").place(x=250, y=y)
        no_btn = tk.Radiobutton(sign_up_csharp_fm, text="No", variable=new_var, value="No").place(x=320, y=y)
        y += 40

        projects_lbl = tk.Label(sign_up_csharp_fm, text="Projects done:", font=("Comic Sans MS", 11, "bold"))
        projects_lbl.place(x=20, y=y)
        projects_text = tk.Text(sign_up_csharp_fm, width=30, height=3, font=("Comic Sans MS", 11))
        projects_text.place(x=250, y=y)
        y += 90

        def submit_csharp():
            name = name_entry.get().strip()
            age = age_entry.get().strip()
            year = year_entry.get().strip()
            reason = reason_text.get("1.0", "end").strip()
            new_to_csharp = new_var.get()
            projects_done = projects_text.get("1.0", "end").strip()
            
            if not name or not age or not year or not reason:
                message_box("Please fill in Name, Age,\nYear, and Reason.")
                return

            try:
                age_int = int(age)
                year_int = int(year)
            except ValueError:
                message_box("Age and Year must be numbers.")
                return

            try:
                save_csharp_student(name, age_int, year_int, reason, new_to_csharp, projects_done)
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                return

            message_box("Welcome to csharp")

            name_entry.delete(0, "end")
            age_entry.delete(0, "end")
            year_entry.delete(0, "end")
            reason_text.delete("1.0", "end")
            projects_text.delete("1.0", "end")
            new_var.set("Yes")

        submit_btn = tk.Button(sign_up_csharp_fm, text="✅ Submit", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=submit_csharp)
        submit_btn.place(x=260, y=y)


    def cs_java_page():
        cs_java_fm = tk.Frame(pages_fm)
        cs_java_fm.place(x=0, y=0, width=640, height=640)

        cs_java_lb = tk.Label(cs_java_fm, text='JAVA ☕', font=('bold', 20), bg='darkblue', fg='fuchsia')
        cs_java_lb.place(x=10, y=10)

        cs_java_close = tk.Button(cs_java_fm,text="❌", bg="red", fg="white", command=cs_java_fm.destroy)
        cs_java_close.place(x=540, y=10)

        cs_java_info_btn = tk.Label(cs_java_fm, text='Java is a programming language used to build applications that\ncan run on many different devices and systems.', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"))
        cs_java_info_btn.place(x=10, y=50)

        cs_java_info_btn = tk.Label(cs_java_fm, text='Why join JAVA?', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"), fg='orange')
        cs_java_info_btn.place(x=10, y=120)

        why_join = [
            "Build real apps, games, and cool projects",
            "Write code that runs on almost any device",
            "Beginner-friendly but powerful",
            "Skills that lead to exciting tech careers",
            "Feel like a real programmer writing professional code",
            "Create projects you can actually show off to friends and teachers",
        ]

        y_position = 170
        for why in why_join:
                lbl = tk.Label(cs_java_fm, text="• " + why, font=('Bold', 12), justify=tk.LEFT, fg='fuchsia')
                lbl.place(x=10, y=y_position)

                y_position += 30

        cs_java_info = tk.Label(cs_java_fm, text='Classes start at 12:00pm On saturdays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_java_info.place(x=10, y=370)

        cs_java_info1 = tk.Label(cs_java_fm, text='All students get a 30 min break', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_java_info1.place(x=10, y=400)

        cs_java_info2 = tk.Label(cs_java_fm, text='Classes end at 1:50pm On saturdays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_java_info2.place(x=10, y=440)

        cs_java_info3 = tk.Label(cs_java_fm, text='Classes are held in the ict lab', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='blue')
        cs_java_info3.place(x=10, y=480)

        cs_java_info_join = tk.Label(cs_java_fm, text='Join the Java team Now for free', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='green')
        cs_java_info_join.place(x=10, y=520)

        cs_java_join_btn = tk.Button(cs_java_fm, text='Sign Up', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='cyan', bg='black', command=sign_up_java_page)
        cs_java_join_btn.place(x=400, y=520)

    def cs_py_page():
        cs_py_fm = tk.Frame(pages_fm)
        cs_py_fm.place(x=0, y=0, width=640, height=640)

        cs_py_lb = tk.Label(cs_py_fm, text='Python 🐍', font=('bold', 20), bg='darkblue', fg='limegreen')
        cs_py_lb.place(x=10, y=10)

        cs_py_close = tk.Button(cs_py_fm,text="❌", bg="red", fg="white", command=cs_py_fm.destroy)
        cs_py_close.place(x=540, y=10)

        cs_py_info_btn = tk.Label(cs_py_fm, text='Python is an easy-to-read programming language used to build\napps, games, and automation quickly.\nThis app was made with python.', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"))
        cs_py_info_btn.place(x=10, y=50)

        cs_py_info_btn = tk.Label(cs_py_fm, text='Why join PYTHON?', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"), fg='orange')
        cs_py_info_btn.place(x=10, y=150)

        why_join = [
            "Easy and fun to learn",
            "Create cool projects fast",
            "Used in games, apps, and AI",
            "Great skill for future careers",
            "Feel confident coding from day one",
            "Turn ideas into real projects quickly and proudly",
        ]

        y_position = 190
        for why in why_join:
                lbl = tk.Label(cs_py_fm, text="• " + why, font=('Bold', 12), justify=tk.LEFT, fg='fuchsia')
                lbl.place(x=10, y=y_position)

                y_position += 30

        cs_py_info = tk.Label(cs_py_fm, text='Classes start at 3:00pm On saturdays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_py_info.place(x=10, y=370)

        cs_py_info1 = tk.Label(cs_py_fm, text='All students get a 40 min break', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_py_info1.place(x=10, y=400)

        cs_py_info2 = tk.Label(cs_py_fm, text='Classes end at 4:50pm On saturdays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_py_info2.place(x=10, y=440)

        cs_py_info3 = tk.Label(cs_py_fm, text='Classes are held in the ict lab', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='blue')
        cs_py_info3.place(x=10, y=480)

        cs_py_info_join = tk.Label(cs_py_fm, text='Join the Python team Now for free', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='green')
        cs_py_info_join.place(x=10, y=520)

        cs_py_join_btn = tk.Button(cs_py_fm, text='Sign Up', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='cyan', bg='black', command=sign_up_py_page)
        cs_py_join_btn.place(x=400, y=520)

    def cs_csharp_page():
        cs_csharp_fm = tk.Frame(pages_fm)
        cs_csharp_fm.place(x=0, y=0, width=640, height=640)

        cs_csharp_lb = tk.Label(cs_csharp_fm, text= 'Csharp', font=('bold', 20), bg='darkblue', fg='limegreen')
        cs_csharp_lb.place(x=10, y=10)

        cs_csharp_close = tk.Button(cs_csharp_fm,text="❌", bg="red", fg="white", command=cs_csharp_fm.destroy)
        cs_csharp_close.place(x=540, y=10)

        cs_csharp_info_btn = tk.Label(cs_csharp_fm, text='Csharp is a modern programming language used to build apps,\ngames, and software, especially on Windows and with the Unity\ngame engine.', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"))
        cs_csharp_info_btn.place(x=10, y=50)

        cs_csharp_info_btn = tk.Label(cs_csharp_fm, text='Why join Csharp', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"), fg='orange')
        cs_csharp_info_btn.place(x=10, y=170)

        why_join = [
            "Create your own games and apps",
            "Used with Unity for game development",
            "Easy to learn if you know basic coding",
            "Builds skills for real software careers",
        ]

        y_position = 220
        for why in why_join:
                lbl = tk.Label(cs_csharp_fm, text="• " + why, font=('Bold', 12), justify=tk.LEFT, fg='fuchsia')
                lbl.place(x=10, y=y_position)

                y_position += 30

        cs_csharp_info = tk.Label(cs_csharp_fm, text='Classes start at 7:00pm On Fridays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_csharp_info.place(x=10, y=370)

        cs_csharp_info1 = tk.Label(cs_csharp_fm, text='All students get a 30 min break', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_csharp_info1.place(x=10, y=400)

        cs_csharp_info2 = tk.Label(cs_csharp_fm, text='Classes end at 8:50pm On Fridays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_csharp_info2.place(x=10, y=440)

        cs_csharp_info3 = tk.Label(cs_csharp_fm, text='Classes are held in the ict lab', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='blue')
        cs_csharp_info3.place(x=10, y=480)

        cs_csharp_info_join = tk.Label(cs_csharp_fm, text='Join the Csharp team Now for free', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='green')
        cs_csharp_info_join.place(x=10, y=520)

        cs_csharp_join_btn = tk.Button(cs_csharp_fm, text='Sign Up', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='cyan', bg='black', command=sign_up_csharp_page)
        cs_csharp_join_btn.place(x=450, y=520)
    

    def cs_html_css_page():
        cs_html_css_fm = tk.Frame(pages_fm)
        cs_html_css_fm.place(x=0, y=0, width=640, height=640)

        cs_html_css_lb = tk.Label(cs_html_css_fm, text='HTML / CSS', font=('bold', 20), bg='darkblue', fg='limegreen')
        cs_html_css_lb.place(x=10, y=10)

        cs_html_css_close = tk.Button(cs_html_css_fm,text="❌", bg="red", fg="white", command=cs_html_css_fm.destroy)
        cs_html_css_close.place(x=540, y=10)

        cs_html_css_info_btn = tk.Label(cs_html_css_fm, text='HTML and CSS are the core languages of the web. HTML builds\nthe content and layout of a page, while CSS controls colors,\nfonts, and design to make websites look\nattractive and interactive.', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"))
        cs_html_css_info_btn.place(x=10, y=50)

        cs_html_css_info_btn = tk.Label(cs_html_css_fm, text='Why join HTML / css ?', justify=tk.LEFT, font=("Comic Sans MS", 14, "bold"), fg='orange')
        cs_html_css_info_btn.place(x=10, y=170)

        why_join = [
            "Create your own websites from scratch",
            "Design pages that look modern and stylish",
            "See your work instantly in a browser",
            "Great starting point for web and tech careers",
        ]

        y_position = 220
        for why in why_join:
                lbl = tk.Label(cs_html_css_fm, text="• " + why, font=('Bold', 12), justify=tk.LEFT, fg='fuchsia')
                lbl.place(x=10, y=y_position)

                y_position += 30

        cs_html_css_info = tk.Label(cs_html_css_fm, text='Classes start at 4:00pm On Fridays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_html_css_info.place(x=10, y=370)

        cs_html_css_info1 = tk.Label(cs_html_css_fm, text='All students get a 30 min break', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_html_css_info1.place(x=10, y=400)

        cs_html_css_info2 = tk.Label(cs_html_css_fm, text='Classes end at 5:50pm On Fridays', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"))
        cs_html_css_info2.place(x=10, y=440)

        cs_html_css_info3 = tk.Label(cs_html_css_fm, text='Classes are held in the ict lab', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='blue')
        cs_html_css_info3.place(x=10, y=480)

        cs_html_css_info_join = tk.Label(cs_html_css_fm, text='Join the html and css team Now for free', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='green')
        cs_html_css_info_join.place(x=10, y=520)

        cs_html_css_join_btn = tk.Button(cs_html_css_fm, text='Sign Up', justify=tk.LEFT, font=("Comic Sans MS", 16, "bold"), fg='cyan', bg='black', command=sign_up_html_css_page)
        cs_html_css_join_btn.place(x=450, y=520)
    
    def cs_page():
        cs_page_fm = tk.Frame(pages_fm)
        cs_page_fm.place(x=0, y=0, width=640, height=640)

        cs_page_lb = tk.Label(cs_page_fm, text='COMPUTER SCIENCE', font=('bold', 20), bg='darkblue', fg='fuchsia')
        cs_page_lb.place(x=10, y=10)

        cs_page_close = tk.Button(cs_page_fm,text="❌", bg="red", fg="white", command=cs_page_fm.destroy)
        cs_page_close.place(x=540, y=10)

        cs_java_btn = tk.Button(cs_page_fm, text='JAVA ☕', bg='orange', fg='black', font=("Comic Sans MS", 18, "bold"), command=cs_java_page)
        cs_java_btn.place(x=10, y=80)

        cs_py_btn = tk.Button(cs_page_fm, text='Python 🐍', bg='limegreen', fg='darkblue', font=("Comic Sans MS", 18, "bold"), command=cs_py_page)
        cs_py_btn.place(x=10, y=190)

        cs_C_btn = tk.Button(cs_page_fm, text='Csharp', bg='blue', fg='pink', font=("Comic Sans MS", 18, "bold"), command=cs_csharp_page)
        cs_C_btn.place(x=10, y=310)

        cs_html_css_btn = tk.Button(cs_page_fm, text='html / Css <>!', bg='purple', fg='cyan', font=("Comic Sans MS", 18, "bold"), command=cs_html_css_page)
        cs_html_css_btn.place(x=10, y=420)

#page containing study assistance
    def study_centre_page():

        study_centre_page_fm = tk.Frame(pages_fm)

        study_centre_page_lb = tk.Label(study_centre_page_fm, text='study centre Page', font=('Bold', 25), bg='violet')
        study_centre_page_lb.place(x=10, y=10)

        library_btn = tk.Button(study_centre_page_fm, image=library_team_icon, bg='violet', command=library_page)
        library_btn.place(x=10, y=80)

        library_lb = tk.Label(study_centre_page_fm, text='LIBRARY', font=("Courier New", 20, "bold"), bg='violet')
        library_lb.place(x=10, y=280)

        study_room_btn = tk.Button(study_centre_page_fm, image=Book_studyRoom_icon, bg='violet', bd=0, command=study_room_page)
        study_room_btn.place(x=10, y=360)

        study_room_lb = tk.Label(study_centre_page_fm, text='Book A Study \nRoom', font=("Courier New", 20, "bold"), bg='violet')
        study_room_lb.place(x=10, y=570)

        study_links_btn = tk.Button(study_centre_page_fm, image=study_link_icon, bg='violet', command=study_links_page)
        study_links_btn.place(x=300, y=370)

        study_links_lb = tk.Label(study_centre_page_fm, text='Study Links', font=("Courier New", 20, "bold"), bg='violet')
        study_links_lb.place(x=300, y=580)

        cs_btn = tk.Button(study_centre_page_fm, image=computer_science_icon, bg='violet', command=cs_page)
        cs_btn.place(x=300, y=80)

        cs_lb = tk.Label(study_centre_page_fm, text='Computer Science\n(for all ages)', font=("Courier New", 20, "bold"), bg='violet')
        cs_lb.place(x=300, y=280)

        study_centre_page_fm.pack(fill=tk.BOTH, expand=True)

#create lost and found viewing section   
    def students_lost_found():
        students_lost_found_fm = tk.Frame(pages_fm, bg="white", highlightbackground="orange", highlightthickness=2)
        students_lost_found_fm.place(x=0, y=0, width=600, height=630)

        students_lost_found_close = tk.Button(students_lost_found_fm,text="❌", bg="red", fg="white", command=students_lost_found_fm.destroy)
        students_lost_found_close.place(x=540, y=10)

        students_lost_found_lb = tk.Label(students_lost_found_fm, text='Lost and Found Items', font=("Comic Sans MS", 18, "bold"), bg='cyan')
        students_lost_found_lb.place(x=10, y=10)

        students_lost_found_lbl = tk.Label(students_lost_found_fm, text="Speak to a staff member, If you own any of the following items.\nProof of ownership is needed.", font=("Comic Sans MS", 12), bg='white')
        students_lost_found_lbl.place(x=10, y=60)

        lost_found_canvas = tk.Canvas(students_lost_found_fm, bg="white", highlightthickness=0)
        lost_found_canvas.place(x=10, y=120, width=560, height=500)

        lost_found_scrollbar = tk.Scrollbar(students_lost_found_fm, orient="vertical", command=lost_found_canvas.yview)
        lost_found_scrollbar.place(x=570, y=120, height=500)

        lost_found_canvas.configure(yscrollcommand=lost_found_scrollbar.set)

        lost_found_cards_container = tk.Frame(lost_found_canvas, bg="white", width=540, height=1000)
        lost_found_canvas.create_window((0, 0), window=lost_found_cards_container, anchor="nw")

        items = get_all_lost_found_items()

        if not items:
            no_items_lb = tk.Label(lost_found_cards_container, text="No lost and found items available.", font=("Comic Sans MS", 14, "bold"), bg="white", fg="red")
            no_items_lb.place(x=20, y=20)

            lost_found_cards_container.config(width=540, height=80)
            lost_found_canvas.config(scrollregion=(0, 0, 540, 80))
            return

        image_refs = []
        y_position = 10

        for item_name, found_at, found_by, date_found, time_found, description, image_path, status in items:
            lost_found_card = tk.Frame(lost_found_cards_container, bg="plum", highlightbackground="black", highlightthickness=2)
            lost_found_card.place(x=10, y=y_position, width=510, height=180)

            item_lb = tk.Label(lost_found_card, text=f"Item: {item_name}", font=("Comic Sans MS", 10), bg="plum")
            item_lb.place(x=10, y=10)

            status_lb = tk.Label(lost_found_card, text=f"Status: {status}", font=("Comic Sans MS", 10), bg="plum", fg="darkblue")
            status_lb.place(x=10, y=40)

            found_at_lb = tk.Label(lost_found_card, text=f"Found at: {found_at}", font=("Comic Sans MS", 10), bg="plum")
            found_at_lb.place(x=10, y=65)

            found_by_lb = tk.Label(lost_found_card, text=f"Found by: {found_by}", font=("Comic Sans MS", 10), bg="plum")
            found_by_lb.place(x=10, y=90)

            date_time_lb = tk.Label(lost_found_card, text=f"Date: {date_found}   Time: {time_found}", font=("Comic Sans MS", 10), bg="plum")
            date_time_lb.place(x=10, y=115)

            desc_lbl = description[:100] + "..." if description and len(description) > 100 else description
            desc_lb = tk.Label(lost_found_card, text=f"Description:", font=("Comic Sans MS", 11), bg="plum", justify="left")
            desc_lb1 = tk.Label(lost_found_card, text=f"{desc_lbl}", font=("Comic Sans MS", 11), bg="plum", wraplength=150, justify="left")
            desc_lb.place(x=240, y=0)
            desc_lb1.place(x=240, y=20)

            if image_path and os.path.exists(image_path):
                try:
                    img = Image.open(image_path).resize((100, 100))
                    img_tk = ImageTk.PhotoImage(img)
                    image_refs.append(img_tk)

                    img_lb = tk.Label(lost_found_card, image=img_tk, bg="plum")
                    img_lb.place(x=390, y=30)

                    def view_image(path=image_path):
                        viewer = tk.Toplevel(root)
                        viewer.title("Lost and Found Image")
                        viewer.geometry("400x400")

                        full_img = Image.open(path)
                        full_img.thumbnail((380, 380))
                        full_img_tk = ImageTk.PhotoImage(full_img)

                        lbl = tk.Label(viewer, image=full_img_tk)
                        lbl.image = full_img_tk
                        lbl.place(x=10, y=10)

                    view_btn = tk.Button(lost_found_card, text="View Image", bg="blue", fg="white", command=view_image)
                    view_btn.place(x=10, y=140)

                except Exception:
                    pass

            y_position += 200

        lost_found_cards_container.config(width=540, height=y_position + 20)
        lost_found_canvas.config(scrollregion=(0, 0, 540, y_position + 20))

#display the schols security team
    def security_team_page():
        security_team_page_fm = tk.Frame(pages_fm, bg="white", highlightbackground="orange", highlightthickness=2)
        security_team_page_fm.place(x=0, y=0, width=600, height=630)

        security_team_close = tk.Button(security_team_page_fm,text="❌", bg="red", fg="white", command=security_team_page_fm.destroy)
        security_team_close.place(x=540, y=10)

        security_team_lb = tk.Label(security_team_page_fm, text='Security Team', font=("Comic Sans MS", 18, "bold"), bg='cyan')
        security_team_lb.place(x=10, y=10)

        security_team_canvas = tk.Canvas(security_team_page_fm, bg="white", highlightthickness=0)
        security_team_canvas.place(x=10, y=100, width=560, height=470)

        security_team_scrollbar = tk.Scrollbar(security_team_page_fm, orient="vertical", command=security_team_canvas.yview)
        security_team_scrollbar.place(x=570, y=100, height=470)

        security_team_canvas.configure(yscrollcommand=security_team_scrollbar.set)

        security_team_cards_container = tk.Frame(security_team_canvas, bg="white", width=540, height=1000)
        security_team_canvas.create_window((0, 0), window=security_team_cards_container, anchor="nw")

        guards = get_all_security_workers()

        image_refs = []
        y_position = 10

        for full_name, age, dob, gender, phone_number, email, image_path in guards:
            security_team_card = tk.Frame(security_team_cards_container, bg="black", highlightbackground="cyan", highlightthickness=2)
            security_team_card.place(x=10, y=y_position, width=510, height=140)

            name_lb = tk.Label(security_team_card, text=f"Name: {full_name}", font=("Comic Sans MS", 13, "bold"), bg="black", fg="cyan")
            name_lb.place(x=150, y=20)

            age_lb = tk.Label(security_team_card, text=f"Age: {age}", font=("Comic Sans MS", 12), bg="black", fg="cyan")
            age_lb.place(x=150, y=55)

            gender_lb = tk.Label(security_team_card, text=f"Gender: {gender}", font=("Comic Sans MS", 12), bg="black", fg="cyan")
            gender_lb.place(x=150, y=85)

            if image_path and os.path.exists(image_path):
                img = Image.open(image_path)
                img = img.resize((100, 100))

                img_tk = ImageTk.PhotoImage(img)
                image_refs.append(img_tk)

                img_lb = tk.Label(security_team_card, image=img_tk, bg="black", highlightbackground="cyan", highlightthickness=2)
                img_lb.image = img_tk
                img_lb.place(x=20, y=20)

            y_position += 155

        security_team_cards_container.config(width=540, height=y_position + 20)
        security_team_canvas.config(scrollregion=(0, 0, 540, y_position + 20))

# enable students to change their password
    def security_page():
        def show_hide_password():
            if current_password_ent['show'] == '*':
               current_password_ent.configure(show='')
               show_hide_btn.config(image=unlocked_icon)
    
            else:
                current_password_ent.configure(show='*')
                show_hide_btn.config(image=locked_icon)
        
        def set_password():
            if Change_password_ent.get() !='':
                
                confirm = confirmation_box(message='Do you what to continue\n changing your password')
                
                if confirm:
                    connection = sqlite3.connect('student_accounts.db')

                    cursor = connection.cursor()
                    cursor.execute(f"""UPDATE data SET password = '{Change_password_ent.get()})' WHERE id_number == '{student_id}' """)

                    connection.commit()
                    connection.close()

                    message_box(message='Password Successfully updated')

                    current_password_ent.config(state=tk.NORMAL)
                    current_password_ent.delete(0, tk.END)
                    current_password_ent.insert(0, Change_password_ent.get())
                    current_password_ent.config(state='readonly')

                    Change_password_ent.delete(0, tk.END)

            else:
                message_box(message='Enter New Password')

        security_page_fm = tk.Frame(pages_fm)

        current_password_lb = tk.Label(security_page_fm, text='Your Current Password:', font=('Bold', 18))
        current_password_lb.place(x=10, y=10)

        current_password_ent = tk.Entry(security_page_fm, font=('Bold', 18), show='*')
        current_password_ent.place(x=10, y=50)
        
        student_current_password = fetch_student_data(f"SELECT password FROM data WHERE id_number == '{student_id}'")

        current_password_ent.insert(tk.END, student_current_password[0][0])
        current_password_ent.config(state='readonly')     

        show_hide_btn = tk.Button(security_page_fm, image=locked_icon, bd=0, command=show_hide_password)
        show_hide_btn.place(x=280, y=50)

        Change_password_lb = tk.Label(security_page_fm, text='Change Password:', font=('Bold', 18), bg='red')
        Change_password_lb.place(x=10, y=150, width=290)

        Change_password_ent = tk.Entry(security_page_fm, font=('Bold', 18))
        Change_password_ent.place(x=10, y=200, width=290)

        Change_password_btn = tk.Button(security_page_fm, text='Set Password', font=('Bold', 18), bg='orange', fg='white', command=set_password)
        Change_password_btn.place(x=10, y=250)

        lost_found_lbl1 = tk.Label(security_page_fm, text="Lost and Found", font=("Comic Sans MS", 18, "bold"), bg='lightblue')
        lost_found_lbl1.place(x=10, y=350)

        lost_items_count = count_lost_items()
        lost_items = tk.Button(security_page_fm, text=str(lost_items_count), bg='maroon', fg='cyan', font=("Comic Sans MS", 33, "bold"), command=students_lost_found)
        lost_items.place(x=10, y=430, width=150, height=130)
        lost_items_lb = tk.Label(security_page_fm, text='Lost items', bg='maroon', fg='cyan', font=("Comic Sans MS", 15, "bold"))
        lost_items_lb.place(x=11, y=520)

        security_team = tk.Button(security_page_fm, image=security_workers, bg='maroon', fg='cyan', font=("Comic Sans MS", 33, "bold"), command=security_team_page)
        security_team.place(x=430, y=10)
        security_team_lbl = tk.Label(security_page_fm, text="Security Team ", font=("Comic Sans MS", 18), bg='maroon', fg='white')
        security_team_lbl.place(x=430, y=180)
        security_team_lbl1 = tk.Label(security_page_fm, text="The Security Team Keeps\nthe school secure, they\nprotect us from intruders\nand ensure our safety.\nWhen ever you feel unsafe\nor scared, speak to a\nsecurity guard or any other\ntrusted staff member.\nPlease feel free to approach\nthem, they are available at\nall times and equipped\nto handle any situation.", font=("Comic Sans MS", 12), justify="left")
        security_team_lbl1.place(x=410, y=280)

        line = tk.Label(security_page_fm, bg='orange', text='', font=("Comic Sans MS", 26, "bold"))
        line.place(x=390, y=0, width=10, height=640)

        security_page_fm.pack(fill=tk.BOTH, expand=True)

#re-direct students to study features to prepare for exams
    def exam_page():
        exam_fm = tk.Frame(pages_fm)

        exam_title_lb = tk.Label(exam_fm, text='EXAMS', fg='ghostwhite', bg='blue', font=("Courier New", 20, "bold"))
        exam_title_lb.place(x=10, y=10, width=200)

        exam_title_lb1 = tk.Label(exam_fm, text='Get ready, stay focused, and give it your very best;\nyou’ve got this.\nAs you prepare for your exams, remember that every bit of\neffort you’ve put in counts. Stay calm, believe in yourself,\nand approach each paper with confidence and determination.\nSuccess comes from focus, self-belief, and giving your\nbest effort.', bg='pink',justify=tk.LEFT, font=("Comic Sans MS", 15, "bold"))
        exam_title_lb1.place(x=10, y=60)

        exam_need_help = tk.Button(exam_fm, text='Need Help Pass Your Exams', font=("Comic Sans MS", 15, "bold"), bg='lawngreen', command=book_free_1_page)
        exam_need_help.place(x=10, y=280)

        exam_need_help_p = tk.Button(exam_fm, text='Need Extra (private lessons) Help Pass Your Exams', font=("Comic Sans MS", 15, "bold"), bg='royalblue', command=book_free_group_page)
        exam_need_help_p.place(x=10, y=350)

        exam_need_help_links = tk.Button(exam_fm, text='Study Materials(links)', font=("Comic Sans MS", 15, "bold"), bg='slateblue', command=study_links_page)
        exam_need_help_links.place(x=10, y=420)

        exam_fm.pack(fill=tk.BOTH, expand=True)

#delete account
    def delete_account_page():

        def confrim_delete_account():
            confirm = confirmation_box(message="Only delete account if you are on\nlonger want apart of the school.\nDo you want to delete Account?")

            if confirm:
                connection = sqlite3.connect('student_accounts.db')
                cursor = connection.cursor()

                cursor.execute(f""" 
                DELETE FROM data WHERE id_number == '{student_id}'
                """)

                connection.commit()
                connection.close()

                dashboard_fm.destroy()
                options_fm.destroy()
                welcome_page()
                root.update()
                message_box(message='Account Successfully Deleted')

        
        delete_account_page_fm = tk.Frame(pages_fm)

        delete_account_lb = tk.Label(delete_account_page_fm, text='⨻ Delete Account', bg='red', fg='white', font=('Bold', 20))
        delete_account_lb.place(x=150, y=10, width=300)

        delete_account_button = tk.Button(delete_account_page_fm, text='DELETE ACCOUNT', bg='red', font=('Bold', 18), command=confrim_delete_account)
        delete_account_button.place(x=200, y=200)

        delete_account_page_fm.pack(fill=tk.BOTH, expand=True)

    pages_fm = tk.Frame(dashboard_fm)
    pages_fm.place(x=210, y=2, width=620, height=635)
    hello_page()

    dashboard_fm.pack(pady=7) 
    dashboard_fm.pack_propagate(False)
    dashboard_fm.configure(width=850, height=650)

#create page for students to access dashbroad
def student_login_page():
    def show_hide_password():
        if password_ent['show'] == '*':
            password_ent.configure(show='')
            show_hide_btn.config(image=unlocked_icon)
    
        else:
            password_ent.configure(show='*')
            show_hide_btn.config(image=locked_icon)
            
    def forward_to_welcome_page():
        student_login_page_fm.destroy()
        root.update()
        welcome_page()
    
    def forward_to_forget_password_page():
        forget_password_page()

    def remove_highlight_warning(entry):
        if entry['highlightbackground'] != 'brown':
            if entry.get()!= '':
                entry.config(highlightcolor='orange', highlightbackground='brown')

    #check if the id number exists and password is correct before allowing access to dashboard
    def login_account():
        verify_id_number = check_id_already_exists(id_number=id_number_ent.get())
        
        if verify_id_number:
            print('ID is correct')

            verify_password = check_valid_password(id_number=id_number_ent.get(), password=password_ent.get())

            if verify_password:
                id_number = id_number_ent.get()
                student_login_page_fm.destroy()
                student_dashboard(student_id=id_number)
                root.update()

            else:
                print('password is incorrect')
                id_number_ent.config(highlightcolor='brown', highlightbackground='brown')
                message_box(message='Please Enter Valid password')

        else:
            print('oops ID INCORRECT!!')

            password_ent.config(highlightcolor='brown', highlightbackground='brown')

            message_box(message='Please Enter Valid ID Number')

    student_login_page_fm = tk.Frame(root, highlightbackground='orange', highlightthickness=4)
    root.update_idletasks()
    student_login_page_fm.place(relx=0.5,  rely=0.5, anchor="center", width=420, height=440)

    heading_lb = tk.Label(student_login_page_fm, text='student login page', bg='orange', fg='black', font=('Bold', 20))
    heading_lb.place(x=0, y=0, width=412)
    
    back_btn =tk.Button(student_login_page_fm, text='⬅', font=('Bold', 25), fg='indigo', bd=0, command=forward_to_welcome_page)
    back_btn.place(x=5, y=40)

    student_icon_lb = tk.Label(student_login_page_fm, image=student_login_page_icon)
    student_icon_lb.place(x=150, y=40)

    id_number_lb = tk.Label(student_login_page_fm, text='Enter student id number' , font=('Bold', 17), fg='orange')
    id_number_lb.place(x=80, y=160)

    id_number_ent = tk.Entry(student_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='orange', highlightbackground='gray', highlightthickness=3)
    id_number_ent.place(x=80, y=190)
    id_number_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=id_number_ent))

    password_lb = tk.Label(student_login_page_fm, text='Enter Password' , font=('Bold', 17), fg='orange')
    password_lb.place(x=80, y=260)

    password_ent = tk.Entry(student_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='orange', highlightbackground='gray', highlightthickness=3, show='*')
    password_ent.place(x=80, y=290)
    password_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=password_ent))

    show_hide_btn = tk.Button(student_login_page_fm, image=locked_icon, bd=0, command=show_hide_password)
    show_hide_btn.place(x=350, y=280)

    login_btn = tk.Button(student_login_page_fm, text='LOGIN', font=('Bold', 15), bg='orange', fg='black', command=login_account)
    login_btn.place(x=95, y=340, width=200, height=40)

    forget_password_btn = tk.Button(student_login_page_fm, text='⨻\nforget password', fg='orange', bd=0, command=forward_to_forget_password_page)
    forget_password_btn.place(x=150, y=390)

#staff section of system
def staff_dashboard():

    #switch between pages
    def switch(indicator, page):

        welcome_staffs_btn_indicator.config(bg='#c3c3c3')
        student_info_btn_indicator.config(bg='#c3c3c3')
        announcements_btn_indicator.config(bg='#c3c3c3')
        admin_btn_indicator.config(bg='#c3c3c3')
        teach_btn_indicator.config(bg='#c3c3c3')
        cleaning_btn_indicator.config(bg='#c3c3c3')
        kitchen_btn_indicator.config(bg='#c3c3c3')
        logout_btn_indicator.config(bg="#ca2727")
                    
        indicator.config(bg="#D6CC02")

        for child in pages_fm.winfo_children():
            child.destroy()
            root.update()

        page()

    dashboard_fm = tk.Frame(root, highlightbackground='#D6CC02', highlightthickness=5)

    options_fm = tk.Frame(dashboard_fm, highlightbackground='#D6CC02', highlightthickness=5, bg="#5C5C5C")

    welcome_staffs_btn = tk.Button(options_fm, text='Welcome', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=welcome_staffs_btn_indicator, page=welcome_staff_page))
    welcome_staffs_btn.place(x=10, y=5)

    welcome_staffs_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    welcome_staffs_btn_indicator.place(x=5, y=5, width=4, height=40)

    student_info_btn = tk.Button(options_fm, text='Student Info', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=student_info_btn_indicator, page=student_info_page))
    student_info_btn.place(x=10, y=70)

    student_info_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    student_info_btn_indicator.place(x=5, y=70, width=4, height=40)

    announcements_btn = tk.Button(options_fm, text='Announce-\nMents 📢', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=announcements_btn_indicator, page=announcements_page))
    announcements_btn.place(x=10, y=140)

    announcements_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    announcements_btn_indicator.place(x=5, y=140, width=4, height=70)

    admin_btn = tk.Button(options_fm, text='ICT staff', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=admin_btn_indicator, page=admin_ict_staff))
    admin_btn.place(x=10, y=240)

    admin_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    admin_btn_indicator.place(x=5, y=240, width=4, height=40)

    teach_btn = tk.Button(options_fm, text='Teaching staff', font=('Bold', 18), bg='black', fg='yellow', bd=0,  command=lambda: switch(indicator=teach_btn_indicator, page=teaching_staff))
    teach_btn.place(x=10, y=310)

    teach_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    teach_btn_indicator.place(x=5, y=310, width=4, height=40)

    Cleaning_btn = tk.Button(options_fm, text='Cleaning staff', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=cleaning_btn_indicator, page=cleaning_staff))
    Cleaning_btn.place(x=10, y=380)

    cleaning_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    cleaning_btn_indicator.place(x=5, y=380, width=4, height=40)

    kitchen_btn = tk.Button(options_fm, text='Kitchen staff', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=kitchen_btn_indicator, page=kitchen_staff))
    kitchen_btn.place(x=10, y=450)

    kitchen_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    kitchen_btn_indicator.place(x=5, y=450, width=4, height=40)

    #exit staff section
    def log_out_staff_page():
        comfirm = confirmation_box(message="Are you Sure \n Want to logout?")

        if comfirm:
            dashboard_fm.destroy()
            welcome_page()
            root.update()

    logout_btn = tk.Button(options_fm, text='Logout', font=('Bold', 18), bg='black', fg='yellow', bd=0, command=lambda: switch(indicator=logout_btn_indicator, page= log_out_staff_page))
    logout_btn.place(x=10, y=520)

    logout_btn_indicator = tk.Label(options_fm, bg='#c3c3c3')
    logout_btn_indicator.place(x=5, y=520, width=4, height=40)

    options_fm.place(x=0, y=0, width=200, height=645)

    #get students information
    def student_info_page():

        def find_student():

            found_data = ''

            if find_option_btn.get() == 'id':
                found_data = fetch_student_data(query=f"""
                SELECT id_number, name, class, gender FROM data 
                WHERE id_number = '{search_input.get()}'
                """)


            elif find_option_btn.get() == 'name':
                found_data = fetch_student_data(query=f"""
                SELECT id_number, name, class, gender FROM data 
                WHERE name LIKE '%{search_input.get()}%'
                """)


            elif find_option_btn.get() == 'year':
                found_data = fetch_student_data(query=f"""
                SELECT id_number, name, class, gender FROM data 
                WHERE class = '{search_input.get()}'
                """)


            elif find_option_btn.get() == 'gender':
                found_data = fetch_student_data(query=f"""
                SELECT id_number, name, class, gender FROM data 
                WHERE gender = '{search_input.get()}'
                """)
 

            if found_data:

                for item in record_table.get_children():
                    record_table.delete(item)

                for details in found_data:

                    record_table.insert(parent='', index='end', values=details)

            else:
                for item in record_table.get_children():
                    record_table.delete(item)
        
        #generate student card
        def generate_student_card():
            selection = record_table.selection()
            selected_id = record_table.item(item=selection, option='values')[0]

            get_student_details = fetch_student_data(f"""
                SELECT name, age, gender, class, house, email 
                FROM data 
                WHERE id_number = '{selected_id}'
            """)

            get_student_pic = fetch_student_data(f"""
                SELECT image 
                FROM data 
                WHERE id_number = '{selected_id}'
            """)

            student_pic = BytesIO(get_student_pic[0][0])

            student_details = f"""
{selected_id}
{get_student_details[0][0]}
{get_student_details[0][1]}
{get_student_details[0][2]}
{get_student_details[0][3]}
{get_student_details[0][4]}
{get_student_details[0][5]}
"""
            student_card_image_obj = draw_student_card(student_pic_path=student_pic, student_data=student_details)
            student_card_page(student_card_obj=student_card_image_obj, bypass_stud_login_page=True)
        
        #clear table and reset search
        def clear_table():
            find_option_btn.set('id')

            search_input.delete(0, tk.END)
            
            for item in record_table.get_children():
                record_table.delete(item)
            
            generate_student_card_btn.config(state=tk.DISABLED)


        student_info_page_fm = tk.Frame(pages_fm)

        hi_lb = tk.Label(student_info_page_fm, text='ALL STUDENTS', font=('Bold', 18))
        hi_lb.place(x=10, y=10)

        class_list_lb = tk.Label(student_info_page_fm, text='Number Of Students In Each Year.', font=('Bold', 15), bg='yellow')
        class_list_lb.place(x=20, y=50)

        students_numbers_lb = tk.Label(student_info_page_fm, text='', font=('Bold', 13), justify=tk.LEFT)
        students_numbers_lb.place(x=20, y=100)

        for i in class_list:
            result = fetch_student_data(query=f"SELECT COUNT(*) FROM data WHERE class == '{i}' ")

            students_numbers_lb['text'] += f"{i}:  {result[0][0]}\n\n"

        student_info_page_fm.pack(fill=tk.BOTH, expand=True)

        search_fliters = ['id', 'name', 'year', 'gender']

        find_student_record_lb = tk.Label(student_info_page_fm, text='Find Student Record', font=('Bold', 15), bg='orange')
        find_student_record_lb.place(x=300, y=100)

        find_lb = tk.Label(student_info_page_fm, text='Find By:', font=('Bold', 12), bg='orange')
        find_lb.place(x=300, y=150)

        find_option_btn = Combobox(student_info_page_fm, font=('Bold', 15), state='readonly', values=search_fliters)
        find_option_btn.place(x=380, y=150, width=100)
        find_option_btn.set('id')

        search_input = tk.Entry(student_info_page_fm, font=('Bold', 15))
        search_input.place(x=300, y=200)
        search_input.bind('<KeyRelease>', lambda e: find_student())

        record_table_lb = tk.Label(student_info_page_fm, text='Record Table', font=('Bold', 15), bg='orange')
        record_table_lb.place(x=300, y=250, width=300)

        record_table = Treeview(student_info_page_fm)
        record_table.place(x=210, y=290, width=420)
        record_table.bind('<<TreeviewSelect>>', lambda e: generate_student_card_btn.config(state=tk.NORMAL))

        record_table['columns'] = ('id', 'name', 'year', 'gender')

        record_table.column('#0', stretch=tk.NO, width=0)

        record_table.heading('id', text='ID number', anchor=tk.W)
        record_table.column('id', width=50, anchor=tk.W)

        record_table.heading('name', text='Name', anchor=tk.W)
        record_table.column('name', width=90, anchor=tk.W)

        record_table.heading('year', text='Year', anchor=tk.W)
        record_table.column('year', width=40, anchor=tk.W)

        record_table.heading('gender', text='Gender', anchor=tk.W)
        record_table.column('gender', width=40, anchor=tk.W)

        generate_student_card_btn = tk.Button(student_info_page_fm, text='Generate Student Card', font=('Bold', 13), bg='orange', state=tk.DISABLED, command=generate_student_card)
        generate_student_card_btn.place(x=450, y=550)

        clear_btn = tk.Button(student_info_page_fm, text='Clear', font=('Bold', 13), bg='orange', command=clear_table)
        clear_btn.place(x=350, y=550)

    #page to send announcements to students
    def announcements_page():

        selected_classes = []

        def add_class(name):

            if selected_classes.count(name):
                selected_classes.remove(name)
            
            else:
                selected_classes.append(name)
        
        #fetch emails of students in selected classes and send announcements to them
        def collect_emails():
            fetched_emails = []

            for _class in selected_classes:
                emails = fetch_student_data(f"SELECT email FROM data WHERE class == '{_class}' ")

                for email_address in emails:
                    if email_address[0]:
                        fetched_emails.append(*email_address)

            if not fetched_emails:
                message_box("No emails found")
                return

            thread = threading.Thread(
                target=send_announcements,
                args=[fetched_emails, announcements_subject.get(), announcements_message.get('1.0', tk.END)]
            )
            thread.start()

            subject = announcements_subject.get().strip()
            message_text = announcements_message.get("1.0", tk.END).strip()

            if not subject:
                message_box("Enter a subject")
                return

            if not message_text:
                message_box("Enter a message")
                return

            connection = sqlite3.connect("student_accounts.db")
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO announcements (subject, message, created_at)
                VALUES (?, ?, ?)
            """, (subject, message_text, time.time()))

            connection.commit()
            connection.close()
        
        #send emails to students
        def send_announcements(email_addresses, subject, message):
            sending_box_fm = tk.Frame(root, highlightbackground='indigo', highlightthickness=3)

            sending_box_lb = tk.Label(sending_box_fm, text='Sending Emails',
                                    font=('Bold', 16), bg='indigo', fg='white')
            sending_box_lb.place(x=0, y=0, width=400)

            sending_lb = tk.Label(sending_box_fm,
                                font=("Comic Sans MS", 18, "bold"),
                                justify=tk.LEFT)
            sending_lb.place(x=10, y=90)

            sending_box_fm.place(x=100, y=150, width=400, height=300)

            subject = announcements_subject.get()
            message = f"<h3>{announcements_message.get('1.0', tk.END)}</h3>"

            sent_count = 0
            
            for email in email_addresses:
                root.after(0, lambda e=email, c=sent_count:
                    sending_lb.config(text=f"Sending To:\n{e}\n\n{c}/{len(email_addresses)}")
                )
                sendmail_to_student(email=email, subject=subject, message=message)

                sent_count += 1

                root.after(0, lambda e=email, c=sent_count:
                    sending_lb.config(text=f"Sending To:\n{e}\n\n{c}/{len(email_addresses)}")
                )

            root.after(0, sending_box_fm.destroy)
            root.after(0, lambda: message_box("Announcements Sent Successfully"))

        announcements_page_fm = tk.Frame(pages_fm)

        subject_lb = tk.Label(announcements_page_fm, text='Announcement Subject.', font=('Bold', 20), bg='yellow')
        subject_lb.place(x=10, y=10)

        announcements_subject = tk.Entry(announcements_page_fm, font=('Bold', 18))
        announcements_subject.place(x=10, y=50, width=600, height=30)

        announcements_message = ScrolledText(announcements_page_fm, font=('Bold', 15))
        announcements_message.place(x=10, y=90, width=600, height=250)

        classes_list_lb = tk.Label(announcements_page_fm, text='Year Announcements', font=('Bold', 15), bg='yellow')
        classes_list_lb.place(x=10, y=340)

        y_position = 380
        x_left = 10
        x_right = 170 

        half = len(class_list) // 2

        #display checkboxes of classes to select which class to send announcements to
        for index, grade in enumerate(class_list):
            if index == half:
                y_position = 380   
                x_position = x_right
            
            elif index == 0:
                x_position = x_left
            
            class_check_btn = tk.Checkbutton(announcements_page_fm, text=f'{grade}', font=('Bold', 15), command=lambda grade=grade: add_class(name=grade))
            class_check_btn.place(x=x_position, y=y_position)
            y_position += 35

        send_btn = tk.Button(announcements_page_fm, text='Send Announcements', font=('Bold', 15), bg='orange', command=collect_emails)
        send_btn.place(x=360, y=570)


        announcements_page_fm.pack(fill=tk.BOTH, expand=True)
    
    #page to welcome staff and display school rules
    def welcome_staff_page():

        welcome_staff_page_fm = tk.Frame(pages_fm)

        welcome_staff_lb = tk.Label(welcome_staff_page_fm, text='Welcome All Staff Memebers', font=('Bold', 18), bg='yellow')
        welcome_staff_lb.place(x=10, y=10)

        staff_rules = [
    "All students must be treated with respect.",
    "Students data and privacy must be protected; never share login details or personal information.",
    "Log out of the system after use, especially on shared computers.",
    "Use the system for school purposes only.",
    "Report any system errors or security issues to technical staff immediately.",
    "Ensure information entered is accurate and appropriate.",
    "Follow safeguarding procedures when dealing with students.",
    "Do not allow unauthorised users to access staff accounts."
    ]
        
        welcome_staff_rls_lb = tk.Label(welcome_staff_page_fm, text='School Rules for All Staff', font=('Bold', 15), bg='yellow')
        welcome_staff_rls_lb.place(x=10, y=70)
 
        y_position = 130

        for rule in staff_rules:
            rule_lb = tk.Label(welcome_staff_page_fm, text=f"• {rule}", font=('Bold', 14), justify=tk.LEFT, wraplength=580)
            rule_lb.place(x=10, y=y_position)
            y_position += 50
            
        welcome_staff_page_fm.pack(fill=tk.BOTH, expand=True)
    
    #page to display kitchen staff duties and allow them to mark tasks as done
    def kitchen_staff():

        label_to_task = {}
        current_role = {"name": None}
        selected_task_label = {"label": None}

        def clear_frame(frame):
            for widget in frame.winfo_children():
                widget.destroy()

        def apply_done_style(lbl, task_text, is_done):
            base_text = "• " + task_text
            if is_done:
                lbl.config(text=base_text + "   ✔", bg="lightgreen")
            
            else:
                lbl.config(text=base_text, bg="white")
        
        def select_task(label):
            if selected_task_label["label"] and selected_task_label["label"].winfo_exists():
                old = selected_task_label["label"]
                task = label_to_task.get(old)
                if task:
                    done_map = load_role_status(current_role["name"])
                    apply_done_style(old, task, done_map.get(task, (False, None))[0])

            selected_task_label["label"] = label
            label.config(bg="lightblue")

        def mark_task_done():
            lbl = selected_task_label["label"]
            if not lbl or not lbl.winfo_exists():
                return

            role = current_role["name"]
            task_text = label_to_task.get(lbl)

            if not role or not task_text:
                return

            set_task_status(role, task_text, True)
            apply_done_style(lbl, task_text, True)
            
        def unmark_task_done():
            lbl = selected_task_label["label"]
            if not lbl or not lbl.winfo_exists():
                return

            role = current_role["name"]
            task_text = label_to_task.get(lbl)

            if not role or not task_text:
                return

            set_task_status(role, task_text, False)
            apply_done_style(lbl, task_text, False)

        def kitch_headChef_frame():

            current_role["name"] = "head_chef"

            headchef_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            headchef_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(headchef_fm, text="❌", bg="yellow", command=headchef_fm.destroy)
            close_btn.place(x=550, y=10)

            hchef_tasks = [
        "Plan weekly and termly school menus",
        "Ensure meals meet nutritional and dietary guidelines",
        "Oversee food preparation and cooking",
        "Supervise kitchen staff and assign daily duties",
        "Check food quality before service",
        "Manage food stock and place supply orders",
        "Ensure food hygiene and safety regulations are followed",
        "Monitor kitchen cleanliness and equipment use",
        "Train and support kitchen staff",
        "Manage special dietary requirements (allergies, medical needs)",
        "Liaise with school management about catering needs",
        "Reduce food waste and manage portion control",
        "Handle kitchen inspections and audits",
        "Maintain kitchen schedules and rotas"
            ]

            done_map = load_role_status(current_role["name"])

            head_chef_lb = tk.Label(headchef_fm, text='TASKS SET FOR HEAD CHEF', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in hchef_tasks:
                lbl = tk.Label(headchef_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(headchef_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)
            
            unmark_done = tk.Button(headchef_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(headchef_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=500)

            set_tasks_for_aothers = tk.Label(headchef_fm, text='Chef can set tasks for team with add task section \n (EXAMPLE-> Cook 1 = Help lunch mointor)', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=550)

        def assist_chef_frame():
            
            current_role["name"] = "assistant_chef"

            assist_chef_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            assist_chef_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(assist_chef_fm, text="❌", bg="yellow", command=assist_chef_fm.destroy)
            close_btn.place(x=550, y=10)

            achef_tasks = [
        "Assist the Head Chef with daily meal preparation",
        "Prepare ingredients (washing, chopping, portioning)",
        "Help cook and serve meals according to the menu",
        "Ensure food hygiene and safety standards are followed",
        "Keep workstations clean and organised",
        "Support stock checking and food storage",
        "Follow allergen and special dietary instructions",
        "Set up serving areas before meal times",
        "Assist with cleaning kitchen equipment after service",
        "Report issues or shortages to the Head Chef",
        "Follow health and safety procedures at all times",
        "Help train junior kitchen staff when required",
            ]
            
            done_map = load_role_status(current_role["name"])

            head_chef_lb = tk.Label(assist_chef_fm, text='TASKS SET FOR ASSISTANT CHEF', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in achef_tasks:
                lbl = tk.Label(assist_chef_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(assist_chef_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)

            unmark_done = tk.Button(assist_chef_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(assist_chef_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=430)

            set_tasks_for_aothers = tk.Label(assist_chef_fm, text='Ask for help with task by adding task to task table \n (EXAMPLE-> Cook 1 = Help me with chopping veg. please)\n\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=500)

        def cook1_frame():

            current_role["name"] = "cook_1"

            cook1_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            cook1_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(cook1_fm, text="❌", bg="yellow", command=cook1_fm.destroy)
            close_btn.place(x=550, y=10)

            cook1_tasks = [
        "Prepare ingredients for meals (chopping, peeling, measuring)",
        "Cook assigned dishes according to the daily menu",
        "Ensure correct portion sizes are served",
        "Follow instructions from the Head Chef and Assistant Chef",
        "Maintain cleanliness of workstations during food preparation",
        "Follow food hygiene and health & safety regulations",
        "Follow allergen and special dietary instructions",
        "Check food temperatures during cooking",
        "Assist with serving meals during lunch periods",
        "Dispose of food waste correctly",
        "Follow allergen and special dietary instructions",
        "Report any issues with equipment or food quality",
            ]

            done_map = load_role_status(current_role["name"])
            
            head_chef_lb = tk.Label(cook1_fm, text='TASKS SET FOR COOK 1', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in cook1_tasks:
                lbl = tk.Label(cook1_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(cook1_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)

            unmark_done = tk.Button(cook1_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(cook1_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=440)

            set_tasks_for_aothers = tk.Label(cook1_fm, text='Ask for help with task by adding task to task table.\n (EXAMPLE-> Cook 2 = Help me with chopping veg. please)\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=500)

        def cook2_frame():

            current_role["name"] = "cook_2"

            cook2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            cook2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            cook2_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(cook2_fm, text="❌", bg="yellow", command=cook2_fm.destroy)
            close_btn.place(x=550, y=10)

            cook2_tasks = [
        "Support stock rotation (first in, first out) ",
        "Check expiry dates on ingredients under supervision",
        "Assist with end-of-day kitchen clean-down",
        "Help organise kitchen tools and utensils before service",
        "Follow instructions from the Head Chef and Assistant Chef",
        "Ensure hot-holding and cold-holding equipment is used correctly",
        "Assist with allergen-free meal preparation under supervision",
        "Monitor food levels and inform senior staff when refills are needed",
        "Refill serving stations during meal service",
        "Support plating and presentation of meals",
        "Set up food trays and serving containers",
        "Assist with baking items (bread, desserts, snacks)",
        "Prepare side dishes",
            ]
            
            done_map = load_role_status(current_role["name"])

            head_chef_lb = tk.Label(cook2_fm, text='TASKS SET FOR COOK 2', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in cook2_tasks:
                lbl = tk.Label(cook2_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(cook2_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)

            unmark_done = tk.Button(cook2_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(cook2_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=440)

            set_tasks_for_aothers = tk.Label(cook2_fm, text='Ask for help with task by adding task to task table.\n (EXAMPLE-> Cook 2 = Help me with chopping veg. please)\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=500)

        def server1_frame():

            current_role["name"] = "server_1"

            server1_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            server1_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(server1_fm, text="❌", bg="yellow", command=server1_fm.destroy)
            close_btn.place(x=550, y=10)

            server1_tasks = [
        "Serve meals to students at the counter",
        "Ensure correct portion sizes are served",
        "Provide correct meal options to students",
        "Follow allergen information when serving food",
        "Communicate with kitchen staff during service",
        "Keep serving counters clean and organised",
        "Monitor food temperatures during service",
        "Restock serving trays when required",
        "Wear correct protective clothing",
        "Follow food hygiene and safety procedures",
        "Set up the serving area before service",
        "Clear serving counters after service"
            ]

            done_map = load_role_status(current_role["name"])

            head_chef_lb = tk.Label(server1_fm, text='TASKS SET FOR SERVER 1', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in server1_tasks:
                lbl = tk.Label(server1_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(server1_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)

            unmark_done = tk.Button(server1_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(server1_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=440)

            set_tasks_for_aothers = tk.Label(server1_fm, text='Ask for help with task by adding task to task table.\n (EXAMPLE-> Server 1 = Help me with chopping veg. please)\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=500)


        def server2_frame():

            current_role["name"] = "server_2"

            server2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            server2_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(server2_fm, text="❌", bg="yellow", command=server2_fm.destroy)
            close_btn.place(x=550, y=10)

            server2_tasks = [
        "Support students during meal times and manage queues",
        "Assist younger students when carrying trays or cutlery",
        "Monitor dining area cleanliness during service",
        "Refill cutlery, napkins, and condiments when needed",
        "Collect used trays and return them to the kitchen area",
        "Wipe down tables and seating between sittings",
        "Assist with allergen-free meal preparation under supervision",
        "Help manage crowd flow and prevent congestion",
        "Report spillages or hazards immediately",
        "Assist with end-of-service clean-up of dining areas",
        "Follow safeguarding and behaviour policies",
        "Support kitchen staff as directed during busy periods",
            ]

            done_map = load_role_status(current_role["name"])
            
            server2_lb = tk.Label(server2_fm, text='TASKS SET FOR SERVER 2', bg='yellow', font=('Bold', 15))
            server2_lb.place(x=10, y=5)

            y_position = 60

            for task in server2_tasks:
                lbl = tk.Label(server2_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: select_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(server2_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=mark_task_done)
            mark_hchef_done.place(x=480, y=50)

            unmark_done = tk.Button(server2_fm, text="Unmark", bg="orange", font=('Bold', 12), command=unmark_task_done)
            unmark_done.place(x=480, y=100)

            set_tasks_for_aother = tk.Label(server2_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_for_aother.place(x=5, y=440)

            set_tasks_for_aothers = tk.Label(server2_fm, text='Ask for help with task by adding task to task table.\n (EXAMPLE-> server 1 = Help me with chopping veg. please)\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks_for_aothers.place(x=5, y=500)


        kitchen_staff_fm = tk.Label(pages_fm, text='Welcome back all Kitchen Staff', font=('Bold', 13), bg='yellow')
        kitchen_staff_fm.place(x=5, y=10)

        kitchen_staff_h_btn = tk.Button(pages_fm, image=head_chef_icon, command=kitch_headChef_frame)
        kitchen_staff_h_btn.place(x=5, y=50)

        kitchen_staff_a_btn = tk.Button(pages_fm, image=assistant_chef_icon, command=assist_chef_frame)
        kitchen_staff_a_btn.place(x=190, y=50)

        kitchen_staff_c1_btn = tk.Button(pages_fm, image=cook_1_icon, command=cook1_frame)
        kitchen_staff_c1_btn.place(x=5, y=230)
        kitchen_staff_c1_lb = tk.Label(pages_fm, text='Cook 1', font=('Bold', 12), bg='yellow')
        kitchen_staff_c1_lb.place(x=5, y=380)

        kitchen_staff_c2_btn = tk.Button(pages_fm, image=cook_2_icon, command=cook2_frame)
        kitchen_staff_c2_btn.place(x=190, y=230)
        kitchen_staff_c2_lb = tk.Label(pages_fm, text='Cook 2', font=('Bold', 12), bg='yellow')
        kitchen_staff_c2_lb.place(x=190, y=380)

        kitchen_staff_s1_btn = tk.Button(pages_fm, image=server1_icon, command=server1_frame)
        kitchen_staff_s1_btn.place(x=5, y=430)
        kitchen_staff_s1_lb = tk.Label(pages_fm, text='Server 1', font=('Bold', 12), bg='yellow')
        kitchen_staff_s1_lb.place(x=5, y=600)

        kitchen_staff_s2_btn = tk.Button(pages_fm, image=server2_icon, command=server2_frame)
        kitchen_staff_s2_btn.place(x=190, y=430)
        kitchen_staff_s2_lb = tk.Label(pages_fm, text='Server 2', font=('Bold', 12), bg='yellow')
        kitchen_staff_s2_lb.place(x=190, y=600)

        kitchen_title_lb = tk.Label(pages_fm, text='TO-DO LIST', font=('Comic Sans MS', 13), bg='orange')
        kitchen_title_lb.place(x=500, y=20)

        todo_ent = tk.Entry(pages_fm, font=('Comic Sans MS', 12), width=22)
        todo_ent.place(x=390, y=80)
        
        def add_task():
            task = todo_ent.get().strip()
            if task:
                task_box.insert(tk.END, task)
                todo_ent.delete(0, tk.END)
                update_info_task_lb.config(text="Task added")
            else:
                update_info_task_lb.config(text="Enter a task first")

        def delete_task():
            selected = task_box.curselection()
            if not selected:
                update_info_task_lb.config(text="Select a task to delete")
                return

            task_box.delete(selected[0])
            update_info_task_lb.config(text="Task deleted")

        def clear_all_tasks():
            task_box.delete(0, tk.END)
            update_info_task_lb.config(text="All tasks cleared")


        def mark_done():
            selected = task_box.curselection()

            if not selected:
                update_info_task_lb.config(text="Select a task to mark as done")
                return

            index = selected[0]
            task_text = task_box.get(index)

            if task_text.startswith("✔"):
                update_info_task_lb.config(text="Task already marked as done")
                return

            task_box.delete(index)
            task_box.insert(index, "✔ " + task_text)

            update_info_task_lb.config(text="Task marked as done")

        def show_selected_task(event):
            selected = task_box.curselection()
            if selected:
                update_info_task_lb.config(
                text=f"Selected: {task_box.get(selected[0])}")

            task_box.bind("<<ListboxSelect>>", show_selected_task)


        add_ent_btn = tk.Button(pages_fm, text='Add Task', font=('Comic Sans MS', 12), bg='orange', command=add_task)
        add_ent_btn.place(x=390, y=130)
        
        task_box = tk.Listbox(pages_fm, font=('Comic Sans MS', 12), width=22, height=15)
        task_box.place(x=390, y=180)
        
        task_scrollbar = tk.Scrollbar(pages_fm)
        task_scrollbar.place(x=600, y=180, height=370)
        task_box.config(yscrollcommand=task_scrollbar.set)
        task_scrollbar.config(command=task_box.yview)

        update_info_task_lb = tk.Label(pages_fm, text="", font=('Comic Sans MS', 9), bg='grey', fg='blue')
        update_info_task_lb.place(x=390, y=600)

        mark_done_task_btn = tk.Button(pages_fm, text="Done", font=('Comic Sans MS', 12), bg='orange', command=mark_done)
        mark_done_task_btn.place(x=390, y=550)

        delete_task_btn = tk.Button(pages_fm, text="Delete", font=('Comic Sans MS', 12), bg='red', command=delete_task)
        delete_task_btn.place(x=550, y=550)

        clear_all_tasks_btn = tk.Button(pages_fm, text="Clear all", font=('Comic Sans MS', 12), bg='orange', command=clear_all_tasks)
        clear_all_tasks_btn.place(x=450, y=550)

    #page to display students who have joined clubs and their details
    def joined_stud(table_name, title):
        joined_stud_fm = tk.Frame(pages_fm , bg="white", highlightbackground="black", highlightthickness=2)
        joined_stud_fm.place(x=10, y=10, width=600, height=600)
            
        joined_stud_lb = tk.Label(joined_stud_fm, text=title, font=("Comic Sans MS", 18, "bold"), bg="orange")
        joined_stud_lb.place(x=10, y=10)
            
        joined_stud_btn = tk.Button(joined_stud_fm, text="❌", bg="red", fg="white", command=joined_stud_fm.destroy)
        joined_stud_btn.place(x=540, y=10)

        joined_stud_box = ScrolledText(joined_stud_fm, font=("Comic Sans MS", 12), wrap="word")
        joined_stud_box.place(x=10, y=60, width=580, height=500)
            
        connection = sqlite3.connect("school_data.db")
        cursor = connection.cursor()
            
        cursor.execute(f"""
            SELECT name, age, year, reason, projects_done
            FROM {table_name}
        """)

        rows = cursor.fetchall()
        connection.close()

        if not rows:
            joined_stud_box.insert("end", "No students found.")
        else:
            for name, age, year, reason, projects in rows:
                joined_stud_box.insert(
                    "end",
                    f"Name: {name}\n"
                    f"Age: {age}\n"
                    f"Year: {year}\n"
                    f"Reason:\n{reason}\n"
                    f"Projects:\n{projects}\n"
                    f"{'-'*50}\n\n"
                )

        joined_stud_box.config(state="disabled")

    #page to display security staff details and their security cards
    def admin_ict_staff():
        ict_staff_page_fm = tk.Frame(pages_fm)

        def security_cards_page():
            security_cards_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            security_cards_fm.place(x=5, y=5, width=600, height=600)

            security_cards_close_btn = tk.Button(security_cards_fm, text="❌", bg="red", command=security_cards_fm.destroy)
            security_cards_close_btn.place(x=550, y=10)

            security_cards_lbl1 = tk.Label(security_cards_fm, text="All Security officers", font=("Comic Sans MS", 18, "bold"), bg='white')
            security_cards_lbl1.place(x=10, y=10)

            security_canvas = tk.Canvas(security_cards_fm, bg="white", highlightthickness=0)
            security_canvas.place(x=10, y=50, width=560, height=530)

            security_scrollbar = tk.Scrollbar(security_cards_fm, orient="vertical", command=security_canvas.yview)
            security_scrollbar.place(x=570, y=50, height=530)

            security_canvas.configure(yscrollcommand=security_scrollbar.set)

            security_scroll_fm = tk.Frame(security_canvas, bg="white")
            security_canvas.create_window((0, 0), window=security_scroll_fm, anchor="nw")

            security_scroll_fm.bind("<Configure>", lambda e: security_canvas.configure(scrollregion=security_canvas.bbox("all")))

            workers = get_all_security_workers()
            security_img = []

            x, y = 20, 20

            for full_name, age, dob, gender, phone_number, email, image_path in workers:
                security_card = tk.Frame(security_scroll_fm, bg="purple", highlightbackground="black", highlightthickness=2)
                security_card.place(x=x, y=y, width=220, height=260)

                try:
                    img = Image.open(image_path)
                    img = img.resize((100, 100))
                    img_tk = ImageTk.PhotoImage(img)
                    security_img.append(img_tk)

                    img_lbl = tk.Label(security_card, image=img_tk, bg="cyan")
                    img_lbl.place(x=60, y=10)
                except:
                    img_lbl = tk.Label(security_card, text="No Image", bg="cyan", font=("Comic Sans MS", 10))
                    img_lbl.place(x=85, y=40)

                security_info_lbl = tk.Label(security_card,
                    text=(
                        f"Name: {full_name}\n"
                        f"Age: {age}\n"
                        f"DOB: {dob}\n"
                        f"Gender: {gender}\n"
                        f"Phone: {phone_number}\n"
                        f"Email: {email}"
                    ), bg="purple", fg="cyan", font=("Comic Sans MS", 10), justify="left", wraplength=220)
                security_info_lbl.place(x=10, y=130)

                if x == 20:
                    x = 300
                else:
                    x = 20
                    y += 280

            security_scroll_fm.config(width=540, height=y + 300)
            security_scroll_fm.update_idletasks()
            security_canvas.configure(scrollregion=security_canvas.bbox("all"))

            security_cards_fm.security_img = security_img

        #page to add security staff details and their security cards
        def security_workers_page():
            security_workers_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            security_workers_fm.place(x=5, y=5, width=600, height=600)

            security_workers_close_btn = tk.Button(security_workers_fm, text="❌", bg="red", command=security_workers_fm.destroy)
            security_workers_close_btn.place(x=550, y=10)

            security_workers_lbl1 = tk.Label(security_workers_fm, text="School Security officers", font=("Comic Sans MS", 18, "bold"), bg='white')
            security_workers_lbl1.place(x=10, y=10)

            name_lbl = tk.Label(security_workers_fm, text="Full Name:", font=("Comic Sans MS", 13), bg='white')
            name_lbl.place(x=10, y=60)
            name_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            name_ent.place(x=100, y=60, width=350)

            age_lbl = tk.Label(security_workers_fm, text="Age:", font=("Comic Sans MS", 13), bg='white')
            age_lbl.place(x=470, y=60)
            age_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            age_ent.place(x=520, y=60, width=40)

            bday_lbl = tk.Label(security_workers_fm, text="Date of birth:", font=("Comic Sans MS", 13), bg='white')
            bday_lbl.place(x=10, y=120)
            bday_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            bday_ent.place(x=130, y=120, width=200)

            gender_lbl = tk.Label(security_workers_fm, text="gender:", font=("Comic Sans MS", 13), bg='white')
            gender_lbl.place(x=360, y=120)
            gender_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            gender_ent.place(x=440, y=120, width=150)

            number_lbl = tk.Label(security_workers_fm, text="Phone Number:", font=("Comic Sans MS", 13), bg='white')
            number_lbl.place(x=10, y=180)
            number_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            number_ent.place(x=150, y=180, width=170)

            email_lbl = tk.Label(security_workers_fm, text="Email:", font=("Comic Sans MS", 13), bg='white')
            email_lbl.place(x=350, y=180)
            email_ent = tk.Entry(security_workers_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            email_ent.place(x=410, y=180, width=150)

            img_lbl = tk.Label(security_workers_fm, bg="black")
            img_lbl.place(x=10, y=240)

            selected_image = tk.StringVar()

            def upload_image():
                file_path = filedialog.askopenfilename(
                    filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
                )
                
                if file_path:
                    selected_image.set(file_path)

                    img = Image.open(file_path)
                    img = img.resize((120, 120))
                    img_tk = ImageTk.PhotoImage(img)

                    img_lbl.config(image=img_tk)
                    img_lbl.image = img_tk

            def save_data():
                fields = [
                    name_ent.get(),
                    age_ent.get(),
                    bday_ent.get(),
                    gender_ent.get(),
                    number_ent.get(),
                    email_ent.get(),
                    selected_image.get()
                ]

                if any(field == "" for field in fields):
                    message_box("Please fill in entries")
                    return  
                
                save_security_worker(*fields)

                message_box("Security worker saved successfully")

            upload_btn = tk.Button(security_workers_fm, text="Upload Image", command=upload_image, font=("Comic Sans MS", 15), bg="black", fg="White")
            upload_btn.place(x=150, y=240)

            save_worker_btn = tk.Button(security_workers_fm, text="Save", font=("Comic Sans MS", 13), bg="limegreen", command=save_data)
            save_worker_btn.place(x=500, y=260)

            all_secuirty_workers = tk.Button(security_workers_fm, text="View all security workers", font=("Comic Sans MS", 13), bg="blue", fg="white", command=security_cards_page)
            all_secuirty_workers.place(x=150, y=400)
        
        #page to display lost and found items and mark them as returned when students claim them
        def lost_items():
            lost_items_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            lost_items_fm.place(x=0, y=0, width=640, height=640)

            lost_items_close_btn = tk.Button(lost_items_fm, text="❌", bg="red", command=lost_items_fm.destroy)
            lost_items_close_btn.place(x=550, y=10)

            lost_items_lbl1 = tk.Label(lost_items_fm, text="Lost and Found", font=("Comic Sans MS", 18, "bold"), bg='lightblue')
            lost_items_lbl1.place(x=10, y=10)

            lost_items_canvas = tk.Canvas(lost_items_fm, bg="white", highlightthickness=0)
            lost_items_canvas.place(x=10, y=50, width=560, height=530)

            lost_items_scrollbar = tk.Scrollbar(lost_items_fm, orient="vertical", command=lost_items_canvas.yview)
            lost_items_scrollbar.place(x=570, y=50, height=530)

            lost_items_canvas.configure(yscrollcommand=lost_items_scrollbar.set)

            lost_items_scroll_fm = tk.Frame(lost_items_canvas, bg="white")
            lost_items_canvas.create_window((0, 0), window=lost_items_scroll_fm, anchor="nw")

            lost_items_scroll_fm.bind("<Configure>", lambda e: lost_items_canvas.configure(scrollregion=lost_items_canvas.bbox("all")))

            #function to mark item as returned and move it to returned items table in database
            def mark_item_returned(item_name, found_at, found_by, date_found, time_found):
                confirm = confirmation_box("Mark this item as returned?")
    
                if confirm:
                    move_item_to_returned(item_name, found_at, found_by, date_found, time_found)
                    lost_items_fm.destroy()
                    lost_items()

            lost = get_all_lost_found_items()
            item_img = []

            x, y = 20, 10

            for item_name, found_at, found_by, date_found, time_found, description, image_path, status in lost:
                
                item_card = tk.Frame(lost_items_scroll_fm, bg="palegreen", highlightbackground="black", highlightthickness=2)
                item_card.place(x=x, y=y, width=220, height=380)

                try:
                    img = Image.open(image_path)
                    img = img.resize((120, 120))
                    img_tk = ImageTk.PhotoImage(img)
                    item_img.append(img_tk)

                    img_lbl = tk.Label(item_card, image=img_tk, bg="palegreen")
                    img_lbl.place(x=40, y=10)
                except:
                    img_lbl = tk.Label(item_card, text="No Image", bg="palegreen", font=("Comic Sans MS", 10))
                    img_lbl.place(x=85, y=40)

                item_info_lbl = tk.Label(item_card,
                    text=(
                        f"Item Name: {item_name}\n"
                        f"Location: {found_at}\n"
                        f"found by: {found_by}\n"
                        f"Date: {date_found}\n"
                        f"Time: {time_found}\n"
                    ), bg="palegreen", font=("Comic Sans MS", 10), justify="left", wraplength=180)
                item_info_lbl.place(x=10, y=130)
            
                desc_lbl = tk.Label(item_card, text=f"Description: {description}", bg="palegreen", font=("Comic Sans MS", 10), justify="left", wraplength=180)
                desc_lbl.place(x=10, y=220)

                return_btn = tk.Button(item_card, text="Item Returned", bg="darkgreen", fg="white", font=("Comic Sans MS", 10, "bold"),
                                    command=lambda i=item_name, fa=found_at, fb=found_by, d=date_found, t=time_found:
                                            mark_item_returned(i, fa, fb, d, t)
                                        )
                return_btn.place(x=40, y=340)

                if x == 20:
                    x = 300
                else:
                    x = 20
                    y += 420

            lost_items_scroll_fm.config(width=540, height=y + 300)
            lost_items_scroll_fm.update_idletasks()
            lost_items_canvas.configure(scrollregion=lost_items_canvas.bbox("all"))

            item_card.security_img = item_img
        
        #page to display confiscated items details and add new confiscated items when security officers confiscate items from students
        def confiscated_items():
            confiscated_items_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            confiscated_items_fm.place(x=0, y=0, width=640, height=640)

            confiscated_items_close_btn = tk.Button(confiscated_items_fm, text="❌", bg="red", command=confiscated_items_fm.destroy)
            confiscated_items_close_btn.place(x=550, y=10)

            confiscated_items_lbl1 = tk.Label(confiscated_items_fm, text="Confiscated items", font=("Comic Sans MS", 18, "bold"), bg='lightblue')
            confiscated_items_lbl1.place(x=10, y=10)

            confiscated_name_lbl = tk.Label(confiscated_items_fm, text="Item Name:", font=("Comic Sans MS", 13), bg='white')
            confiscated_name_lbl.place(x=5, y=230)
            confiscated_name_ent = tk.Entry(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            confiscated_name_ent.place(x=120, y=230)

            confiscated_by_lbl = tk.Label(confiscated_items_fm, text="Confiscated\nby:", font=("Comic Sans MS", 13), bg='white')
            confiscated_by_lbl.place(x=5, y=290)
            confiscated_by_ent = tk.Entry(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            confiscated_by_ent.place(x=120, y=290)

            reason_lbl = tk.Label(confiscated_items_fm, text="Reason:", font=("Comic Sans MS", 13), bg='white')
            reason_lbl.place(x=5, y=350)
            reason_ent = tk.Entry(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            reason_ent.place(x=120, y=350)

            date_lbl = tk.Label(confiscated_items_fm, text="Date:", font=("Comic Sans MS", 13), bg='white')
            date_lbl.place(x=5, y=410)
            date_ent = tk.Entry(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            date_ent.place(x=120, y=410)

            time_lbl = tk.Label(confiscated_items_fm, text="Time:", font=("Comic Sans MS", 13), bg='white')
            time_lbl.place(x=5, y=470)
            time_ent = tk.Entry(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            time_ent.place(x=120, y=470)

            confiscated_thing = ["Weapon", "Electronic device"]
            confiscated_thing_lbl = tk.Label(confiscated_items_fm, text="Category:", font=("Comic Sans MS", 13), bg="white")
            confiscated_thing_lbl.place(x=5, y=170)
            
            confiscated_thing_combo = ttk.Combobox(
                confiscated_items_fm,
                font=("Comic Sans MS", 13),
                values=confiscated_thing
            )
            confiscated_thing_combo.place(x=140, y=170, width=180)

            def update_combo_list():
                typed_confiscated_thing = confiscated_thing_combo.get().strip()

                if typed_confiscated_thing != "":
                    current_values = list(confiscated_thing_combo["values"])

                    if typed_confiscated_thing not in current_values:
                        current_values.append(typed_confiscated_thing)
                        confiscated_thing_combo["values"] = current_values
            
            def limit_words(event):
                text = discribtion_ent.get("1.0", tk.END)
                words = text.split()

                if len(words) > 30:
                    new_text = " ".join(words[:30])
                    discribtion_ent.delete("1.0", tk.END)
                    discribtion_ent.insert("1.0", new_text)
                    words = words[:30]

                counter_lbl.config(text=f"{len(words)}/30 words")

            discribtion_lbl = tk.Label(confiscated_items_fm, text="Item discribtion:", font=("Comic Sans MS", 13), bg='white')
            discribtion_lbl.place(x=350, y=390)
            discribtion_ent = ScrolledText(confiscated_items_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            discribtion_ent.place(x=350, y=430, width=250, height=80)
            discribtion_ent.bind("<KeyRelease>", limit_words)

            counter_lbl = tk.Label(confiscated_items_fm, text="0/30 words", bg="white")
            counter_lbl.place(x=350, y=520)

            item_img_lbl = tk.Label(confiscated_items_fm, bg="grey")
            item_img_lbl.place(x=350, y=230, width=150, height=150)

            item_img = tk.StringVar()

            def add_image():
                file_path = filedialog.askopenfilename(
                    filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
                )
                
                if file_path:
                    item_img.set(file_path)

                    img = Image.open(file_path)
                    img = img.resize((150, 150))
                    img_tk = ImageTk.PhotoImage(img)

                    item_img_lbl.config(image=img_tk)
                    item_img_lbl.image = img_tk

            def add_item():
                item_name = confiscated_name_ent.get().strip()
                confiscated_by = confiscated_by_ent.get().strip()
                reason = reason_ent.get().strip()
                date_confiscated = date_ent.get().strip()
                time_confiscated = time_ent.get().strip()
                typed_confiscated_thing = confiscated_thing_combo.get().strip()
                update_combo_list()
                description = discribtion_ent.get("1.0", tk.END).strip()
                image_path = item_img.get().strip()
                
                if (item_name == "" or typed_confiscated_thing == "" or confiscated_by == "" or reason == "" or
                date_confiscated == "" or time_confiscated == "" or
                description == "" or image_path == ""):
                    messagebox.showerror("Error", "Please fill all areas")
                    return

                save_confiscated_item(
                    item_name,
                    confiscated_by,
                    typed_confiscated_thing,
                    reason,
                    date_confiscated,
                    time_confiscated,
                    description,
                    image_path
                )

                message_box("Confiscated item saved successfully")

                confiscated_name_ent.delete(0, tk.END)
                confiscated_thing_combo.set("")
                confiscated_by_ent.delete(0, tk.END)
                reason_ent.delete(0, tk.END)
                date_ent.delete(0, tk.END)
                time_ent.delete(0, tk.END)
                discribtion_ent.delete("1.0", tk.END)
                item_img.set("")
                item_img_lbl.config(image="", bg="grey")
                item_img_lbl.image = None
                counter_lbl.config(text="0/30 words")

            add_img = tk.Button(confiscated_items_fm, text="Add Image", command=add_image, font=("Comic Sans MS", 15), bg="black", fg="white")
            add_img.place(x=520, y=300)

            add_item_btn = tk.Button(confiscated_items_fm, text="Add Item", command=add_item, font=("Comic Sans MS", 15), bg="limegreen")
            add_item_btn.place(x=300, y=550)

        #main page to display lost and found items and confiscated items with their counts and buttons to view details of each and add new items when security officers confiscate items from students or students find lost items and submit them to security office
        def lost_found():
            lost_found_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            lost_found_fm.place(x=0, y=0, width=640, height=640)

            lost_found_close_btn = tk.Button(lost_found_fm, text="❌", bg="red", command=lost_found_fm.destroy)
            lost_found_close_btn.place(x=550, y=10)

            lost_found_lbl1 = tk.Label(lost_found_fm, text="Lost and Found", font=("Comic Sans MS", 18, "bold"), bg='lightblue')
            lost_found_lbl1.place(x=10, y=10)
            
            lost_items_count = count_lost_items()
            lost_items_btn = tk.Button(lost_found_fm, text=str(lost_items_count), bg='maroon', fg='cyan', font=("Comic Sans MS", 33, "bold"), command=lost_items)
            lost_items_btn.place(x=2, y=60, width=150, height=130)
            lost_items_lb = tk.Label(lost_found_fm, text='Lost items', bg='maroon', fg='cyan', font=("Comic Sans MS", 15, "bold"))
            lost_items_lb.place(x=5, y=150)

            confiscated_count = count_confiscated_items()
            confiscated_items_btn = tk.Button(lost_found_fm, bg='indigo', fg='cyan', text=str(confiscated_count), font=("Comic Sans MS", 28, "bold"), command=confiscated_items)
            confiscated_items_btn.place(x=240, y=60, width=150, height=130)
            confiscated_items_lb = tk.Label(lost_found_fm, bg='indigo', fg='cyan', text='confiscated', font=("Comic Sans MS", 15, "bold"), justify=tk.LEFT)
            confiscated_items_lb.place(x=250, y=150)

            returned_btn = tk.Label(lost_found_fm, bg='darkgreen', text=str(count_returned_items()), fg='cyan', font=("Comic Sans MS", 28, "bold"))
            returned_btn.place(x=460, y=60, width=170, height=130)
            returned_lb = tk.Label(lost_found_fm, text="Items retuned", bg="darkgreen", fg='cyan', font=("Comic Sans MS", 15, "bold"))
            returned_lb.place(x=470, y=150)
            
            item_lbl = tk.Label(lost_found_fm, text="Item Name:", font=("Comic Sans MS", 13), bg='white')
            item_lbl.place(x=5, y=230)
            item_ent = tk.Entry(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            item_ent.place(x=120, y=230)

            found_lbl = tk.Label(lost_found_fm, text="Found At:", font=("Comic Sans MS", 13), bg='white')
            found_lbl.place(x=5, y=290)
            found_ent = tk.Entry(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            found_ent.place(x=120, y=290)

            found_lbll = tk.Label(lost_found_fm, text="Found By:", font=("Comic Sans MS", 13), bg='white')
            found_lbll.place(x=5, y=350)
            found_1ent = tk.Entry(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            found_1ent.place(x=120, y=350)

            date_lbl = tk.Label(lost_found_fm, text="Date:", font=("Comic Sans MS", 13), bg='white')
            date_lbl.place(x=5, y=410)
            date_ent = tk.Entry(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            date_ent.place(x=120, y=410)

            time_lbl = tk.Label(lost_found_fm, text="Time:", font=("Comic Sans MS", 13), bg='white')
            time_lbl.place(x=5, y=470)
            time_ent = tk.Entry(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            time_ent.place(x=120, y=470)

            def limit_words(event):
                text = discribtion_ent.get("1.0", tk.END)
                words = text.split()

                if len(words) > 30:
                    new_text = " ".join(words[:30])
                    discribtion_ent.delete("1.0", tk.END)
                    discribtion_ent.insert("1.0", new_text)
                    words = words[:30]

                counter_lbl.config(text=f"{len(words)}/30 words")

            discribtion_lbl = tk.Label(lost_found_fm, text="Item discribtion:", font=("Comic Sans MS", 13), bg='white')
            discribtion_lbl.place(x=350, y=390)
            discribtion_ent = ScrolledText(lost_found_fm, font=("Comic Sans MS", 13), highlightbackground='black', highlightthickness=3)
            discribtion_ent.place(x=350, y=430, width=250, height=80)
            discribtion_ent.bind("<KeyRelease>", limit_words)

            counter_lbl = tk.Label(lost_found_fm, text="0/30 words", bg="white")
            counter_lbl.place(x=350, y=520)

            item_img_lbl = tk.Label(lost_found_fm, bg="grey")
            item_img_lbl.place(x=350, y=230, width=150, height=150)


            item_img = tk.StringVar()

            def add_image():
                file_path = filedialog.askopenfilename(
                    filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
                )
                
                if file_path:
                    item_img.set(file_path)

                    img = Image.open(file_path)
                    img = img.resize((150, 150))
                    img_tk = ImageTk.PhotoImage(img)

                    item_img_lbl.config(image=img_tk)
                    item_img_lbl.image = img_tk

            def add_item():
                item_name = item_ent.get().strip()
                found_at = found_ent.get().strip()
                found_by = found_1ent.get().strip()
                date_found = date_ent.get().strip()
                time_found = time_ent.get().strip()
                description = discribtion_ent.get("1.0", tk.END).strip()
                image_path = item_img.get().strip()

                if (item_name == "" or found_at == "" or found_by == "" or
                date_found == "" or time_found == "" or description == "" or image_path == ""):
                    messagebox.showerror("Error", "Please fill all areas")
                    return

                save_lost_found_item(
                    item_name,
                    found_at,
                    found_by,
                    date_found,
                    time_found,
                    description,
                    image_path
                )

                message_box("Lost item saved successfully")

                item_ent.delete(0, tk.END)
                found_ent.delete(0, tk.END)
                found_1ent.delete(0, tk.END)
                date_ent.delete(0, tk.END)
                time_ent.delete(0, tk.END)
                discribtion_ent.delete("1.0", tk.END)
                item_img.set("")
                item_img_lbl.config(image="", bg="grey")
                item_img_lbl.image = None

                lost_items_btn.config(text=str(count_lost_items()))

            add_img = tk.Button(lost_found_fm, text="Add Image", command=add_image, font=("Comic Sans MS", 15), bg="black", fg="White")
            add_img.place(x=520, y=300)

            add_item_btn = tk.Button(lost_found_fm, text="Add Item", command=add_item, font=("Comic Sans MS", 15), bg="limegreen")
            add_item_btn.place(x=300, y=550)

        #page to display all the booked study rooms details and the students who booked them with a count of total bookings and a text box to display details of each booking
        def Booked_study_rooms():
            Booked_study_rooms_page_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            Booked_study_rooms_page_fm.place(x=5, y=5, width=600, height=600)

            Booked_study_rooms_close_btn = tk.Button(Booked_study_rooms_page_fm, text="❌", bg="red", command=Booked_study_rooms_page_fm.destroy)
            Booked_study_rooms_close_btn.place(x=550, y=10)

            Booked_study_rooms_page_lb = tk.Label(Booked_study_rooms_page_fm, text="BOOKED ROOMS", font=("Comic Sans MS", 18, "bold"), bg='violet')
            Booked_study_rooms_page_lb.place(x=10, y=10)

            count = get_study_room_booking_count()
            
            count_lbl = tk.Label(Booked_study_rooms_page_fm, text=f"Total bookings: {count}", font=("Comic Sans MS", 14), bg="white")
            count_lbl.place(x=10, y=60)

            text_box = ScrolledText(Booked_study_rooms_page_fm, width=65, height=25, font=("Comic Sans MS", 12), wrap="word")
            text_box.place(x=10, y=110, width=560, height=460)

            bookings = get_all_study_room_bookings()
            
            for sid, name, year, date, time, duration, reason in bookings:
                text_box.insert(
                    "end",
                    f"ID: {sid}\n"
                    f"Name: {name}\n"
                    f"Year: {year}\n"
                    f"Date: {date}   Time: {time}\n"
                    f"Duration: {duration} hour(s)\n"
                    f"Reason:\n{reason}\n"
                    f"{'-'*50}\n\n"
                )

            text_box.config(state="disabled")

        #page to allow students to share their achievements and awards with the school community by filling a form with details of their achievement and uploading an image if they want and the shared achievements will be stored in the database and can be viewed by everyone in the school community
        def give_stud_achievements():
            stud_achievements_fm = tk.Frame(pages_fm, bg="white", highlightbackground="fuchsia", highlightthickness=4)
            stud_achievements_fm.place(x=10, y=10, width=600, height=600)

            stud_achievements_lb = tk.Label(stud_achievements_fm, text="See Student Awards", font=("Comic Sans MS", 18, "bold"), bg="fuchsia", fg="darkblue")
            stud_achievements_lb.place(x=10, y=10)

            stud_achievements_close = tk.Button(stud_achievements_fm, text="❌", bg="red", fg="white", command=stud_achievements_fm.destroy)
            stud_achievements_close.place(x=540, y=10)

            y = 70

            def field(label):
                nonlocal y
                stud_achievements_lb = tk.Label(stud_achievements_fm, text=label, bg="white", font=("Comic Sans MS", 11))
                stud_achievements_lb.place(x=20, y=y)
                entry = tk.Entry(stud_achievements_fm, width=35, font=("Comic Sans MS", 11), highlightbackground='fuchsia', highlightthickness=4)
                entry.place(x=220, y=y)
                y += 40
                return entry
            
            def big_field(label, height):
                nonlocal y
                big_stud_acheive_lb = tk.Label(stud_achievements_fm, text=label, bg="white", font=("Comic Sans MS", 11))
                big_stud_acheive_lb.place(x=20, y=y)
                
                text = tk.Text(stud_achievements_fm, width=35, height=height, font=("Comic Sans MS", 11), highlightbackground='fuchsia', highlightthickness=4)
                text.place(x=220, y=y)
                
                y += height * 25 + 20
                return text


            name_entry = field("Student Name:")
            class_entry = field("Year:")
            
            achievement_entry = big_field("Achievement Title:", height=3)
            reason_entry = big_field("Why received:", height=4)

            date_entry = field("Date received:")

            date_entry.insert(0, date.today().isoformat())

            img_label = tk.Label(stud_achievements_fm, bg="gray", width=120, height=120)
            img_label.place(x=220, y=y)

            selected_image = {"path": None}
            
            def pick_image():
                path = filedialog.askopenfilename(
                    filetypes=[("Images", "*.png *.jpg *.jpeg")]
                )
                if not path:
                    return

                img = Image.open(path).resize((100, 100))
                photo = ImageTk.PhotoImage(img)
                img_label.config(image=photo)
                img_label.image = photo
                selected_image["path"] = path

            acheiVe_img = tk.Button(stud_achievements_fm, text="Upload Student Image", bg="cyan", command=pick_image, font=("Comic Sans MS", 12, "bold"))
            acheiVe_img.place(x=380, y=y + 130)
            
            def share_achievement():
                connection = sqlite3.connect("school_data.db")
                cursor = connection.cursor()
                
                cursor.execute("""
                    INSERT INTO achievements
                    (student_name, student_class, achievement, reason, date_received, image_path)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                   name_entry.get(),
                   class_entry.get(),
                   achievement_entry.get("1.0", "end").strip(),
                   reason_entry.get("1.0", "end").strip(),
                   date_entry.get(),
                   selected_image["path"]
                ))

                connection.commit()
                connection.close()

                message_box("Achievement sent")

            send_btn = tk.Button(stud_achievements_fm, text="📤 Share Achievement", font=("Comic Sans MS", 12, "bold"), bg="limegreen", command=share_achievement)
            send_btn.place(x=10, y=500)
        
        #page to allow students to view messages sent by visitors to the school and send replies to them and the messages and replies will be stored in the database
        def visitors_sent_messages():
            visitor_msg_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            visitor_msg_fm .place(x=5, y=5, width=600, height=600)

            visitor_msg_close_btn = tk.Button(visitor_msg_fm, text="❌", bg="red", command=visitor_msg_fm.destroy)
            visitor_msg_close_btn.place(x=550, y=10)
            
            visitor_msg_lb = tk.Label(visitor_msg_fm, text="Visitors Messages", font=("Comic Sans MS", 20), bg="darkslateblue", fg="white")
            visitor_msg_lb.place(x=10, y=10)

            visitor_msg_box = ScrolledText(visitor_msg_fm, font=("Comic Sans MS", 12), wrap="word")
            visitor_msg_box.place(x=20, y=70, width=560, height=250)
            visitor_msg_box.config(highlightbackground='blue', highlightthickness=3)
            visitor_msg_box.config(state="disabled")
            def load_messages():
                visitor_msg_box.config(state="normal")
                visitor_msg_box.delete("1.0", "end")

                connection = sqlite3.connect("visitors.db")
                cursor = connection.cursor()

                cursor.execute("""
                    SELECT visitor_name, message, sent_at
                    FROM visitor_messages                    
                    ORDER BY sent_at DESC
                """)

                rows = cursor.fetchall()
                connection.close()

                if not rows:
                    visitor_msg_box.insert("end", "No messages yet...\n")
                else:
                    for name, msg, time_sent in rows:
                        visitor_msg_box.insert("end", f"{name} ({time_sent})\n")
                        visitor_msg_box.insert("end", f"   {msg}\n")
                        visitor_msg_box.insert("end", "-" * 50 + "\n")

                visitor_msg_box.config(state="disabled")

            load_messages()

            visitor_select_var = tk.StringVar()

            connection = sqlite3.connect("visitors.db")
            cursor = connection.cursor()
            cursor.execute("SELECT DISTINCT visitor_name FROM visitor_messages")
            visitors = [row[0] for row in cursor.fetchall()]
            connection.close()
            
            visitor_dropdown = ttk.Combobox(visitor_msg_fm, textvariable=visitor_select_var, values=visitors, state="readonly")
            visitor_dropdown.place(x=20, y=350, width=300)

            reply_entry = ScrolledText(visitor_msg_fm, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=3)
            reply_entry.place(x=20, y=380, width=420, height=200)

            #function to send reply to the selected visitor and save it in the database with the visitor's name and the time it was sent
            def send_reply():
                reply = reply_entry.get("1.0", tk.END).strip()
                selected_visitor = visitor_select_var.get()

                if selected_visitor == "":
                    message_box("Select a visitor first")
                    return
 
                if reply == "":
                    message_box("Reply cannot be empty")
                    return

                connection = sqlite3.connect("visitors.db")
                cursor = connection.cursor()

                cursor.execute("""
                    INSERT INTO staff_replies (visitor_name, reply_text, sent_at)
                    VALUES (?, ?, ?)
                """, (
                    selected_visitor,
                    reply,
                    datetime.now().strftime("%Y-%m-%d %H:%M")
                ))

                connection.commit()
                connection.close()

                message_box(f"Reply sent to\n{selected_visitor}")
                reply_entry.delete("1.0", tk.END)
                load_messages()

            send_reply_btn = tk.Button(visitor_msg_fm, text="Send Reply", font=("Comic Sans MS", 13, "bold"), bg="green", fg="white", command=send_reply)
            send_reply_btn.place(x=460, y=480, width=120, height=35)

        #page to allow visitors to request access to the school by filling a form with their details and the reason for their visit and the staff can view these requests and approve or reject them and the requests and their status will be stored in the database
        def visitor_login_access_page():
            visitor_access_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            visitor_access_fm .place(x=5, y=5, width=600, height=600)

            visitor_access_close_btn = tk.Button(visitor_access_fm, text="❌", bg="red", command=visitor_access_fm.destroy)
            visitor_access_close_btn.place(x=550, y=10)
            
            visitor_access_lb= tk.Label(visitor_access_fm, text="Visitors Access", font=("Comic Sans MS", 20), bg="darkslateblue", fg="white")
            visitor_access_lb.place(x=10, y=10)

            name_var = tk.StringVar()
            password_var = tk.StringVar()
            reason_var = tk.StringVar()
            visiting_var = tk.StringVar()
            duration_var = tk.StringVar()
            email_var = tk.StringVar()
            company_var = tk.StringVar()
            visitor_type_var = tk.StringVar()
            photo_path = {"path": None}

            visitors_name = tk.Label(visitor_access_fm, text="Full Name", font=("Comic Sans MS", 13))
            visitors_name.place(x=20, y=70)
            visitors_name_ent = tk.Entry(visitor_access_fm, textvariable=name_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visitors_name_ent.place(x=240, y=70, width=300)

            visitors_password = tk.Label(visitor_access_fm, text="Password (unique)", font=("Comic Sans MS", 13))
            visitors_password.place(x=20, y=130)
            visitors_password_ent = tk.Entry(visitor_access_fm, font=("Comic Sans MS", 13), textvariable=password_var, show="*", highlightbackground='blue', highlightthickness=4)
            visitors_password_ent.place(x=240, y=130, width=300)
            
            visitor_type_lbl = tk.Label(visitor_access_fm, text="Visitor Type", font=("Comic Sans MS", 13))
            visitor_type_lbl.place(x=20, y=190)
            visitor_type_cb = ttk.Combobox(visitor_access_fm, textvariable=visitor_type_var, font=("Comic Sans MS", 13), values=["Parent", "Guardian", "Sibling", "Organisation", "Contractor", "Guest"])
            visitor_type_cb.place(x=240, y=190, width=300)

            visitor_org = tk.Label(visitor_access_fm, text="Company / Organisation", font=("Comic Sans MS", 13))
            visitor_org.place(x=20, y=250)
            visitor_org_ent = tk.Entry(visitor_access_fm, textvariable=company_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visitor_org_ent.place(x=240, y=250, width=300)

            visitor_reason = tk.Label(visitor_access_fm, text="Reason for Visit", font=("Comic Sans MS", 13))
            visitor_reason.place(x=20, y=310)
            visitor_reason_ent = tk.Entry(visitor_access_fm, textvariable=reason_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visitor_reason_ent.place(x=240, y=310, width=300)

            visiting_who = tk.Label(visitor_access_fm, text="Visiting Who", font=("Comic Sans MS", 13))
            visiting_who.place(x=20, y=370)
            visiting_who_ent = tk.Entry(visitor_access_fm, textvariable=visiting_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visiting_who_ent.place(x=240, y=370, width=300)

            visiting_duration = tk.Label(visitor_access_fm, text="Duration", font=("Comic Sans MS", 13))
            visiting_duration.place(x=20, y=430)
            visiting_duration_ent = tk.Entry(visitor_access_fm, textvariable=duration_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visiting_duration_ent.place(x=240, y=430, width=300)

            visitors_email = tk.Label(visitor_access_fm, text="Email", font=("Comic Sans MS", 13))
            visitors_email.place(x=20, y=490)
            visitors_email_ent = tk.Entry(visitor_access_fm, textvariable=email_var, font=("Comic Sans MS", 13), highlightbackground='blue', highlightthickness=4)
            visitors_email_ent.place(x=240, y=490, width=300)

            def upload_photo():
                path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
                if path:
                    photo_path["path"] = path
                    message_box("Visitor photo uploaded")

            visitor_photo = tk.Button(visitor_access_fm, text="Upload Photo", font=("Comic Sans MS", 10), bg="blue", fg="white", command=upload_photo)
            visitor_photo.place(x=300, y=10)

            def enable_access():
                if (
                    not name_var.get().strip() or
                    not password_var.get().strip() or
                    not visitor_type_var.get().strip() or
                    not reason_var.get().strip() or
                    not visiting_var.get().strip() or
                    not duration_var.get().strip() or
                    not email_var.get().strip()
                ):
                    message_box("Please fill in all required fields")
                    return

                if not photo_path["path"]:
                    message_box("Visitor photo required")
                    return

                if "@" not in email_var.get():
                    message_box("Enter a valid email")
                    return

                save_visitor(
                    name_var.get(),
                    email_var.get(),
                    password_var.get(),
                    visitor_type_var.get(),
                    company_var.get(),
                    reason_var.get(),
                    visiting_var.get(),
                    duration_var.get(),
                    photo_path["path"]
                )

            add_visitor_btn = tk.Button(visitor_access_fm, text="ENABLE ACCESS", bg="green", fg="white", font=("Comic Sans MS", 16, "bold"), command=enable_access)
            add_visitor_btn.place(x=180, y=550, width=240)
        
        #page to allow ICT staff to view messages sent by students regarding their technical issues and send status updates to them and the messages and status updates will be stored in the database
        def ict_staff_messages():
            inbox_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            inbox_fm.place(x=5, y=5, width=600, height=600)
            
            inbox_staff_close = tk.Button(inbox_fm, text="❌", bg="red", command=inbox_fm.destroy)
            inbox_staff_close.place(x=550, y=10)
            
            msg_ict = tk.Label(inbox_fm, text="ICT Staff Messages", font=("Comic Sans MS", 20), bg="darkslateblue", fg="white")
            msg_ict.place(x=10, y=10)
            
            canvas = tk.Canvas(inbox_fm)
            scrollbar = tk.Scrollbar(inbox_fm, orient="vertical", command=canvas.yview)
            scroll_frame = tk.Frame(canvas)

            scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            canvas.place(x=10, y=60, width=560, height=520)
            scrollbar.place(x=570, y=60, height=520)

            connection = sqlite3.connect("student_accounts.db")
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ict_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id TEXT,
                    name TEXT,
                    message TEXT,
                    sent_at REAL
                )
            """)

            cursor.execute("""
                SELECT student_id, name, message
                FROM ict_messages
                ORDER BY sent_at DESC
            """)

            rows = cursor.fetchall()
            connection.close()

            for sid, name, message in rows:
                scroll_msg = tk.Label(
                    scroll_frame,
                    text=f"ID: {sid}\nName: {name}\nMessage:\n{message}\n{'-'*45}",
                    font=("Comic Sans MS", 12),
                    justify="left",
                    anchor="w",
                    wraplength=520
                ).pack(anchor="w", pady=6)

        #page to allow ICT staff to send status updates to students regarding their technical issues and the status updates will be stored in the database and can be viewed by students in their accounts
        def ict_status_sender():
            status_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            status_fm.place(x=5, y=120, width=600, height=220)

            send_status_close_btn = tk.Button(status_fm, text="❌", font=("Comic Sans MS", 14), bg="limegreen", command=status_fm.destroy)
            send_status_close_btn.place(x=550, y=10)
            
            send_staus_lb = tk.Label( status_fm, text="Send Status Update to Student", font=("Comic Sans MS", 18), bg="orange")
            send_staus_lb.place(x=10, y=10)
            
            input_stud_id = tk.Label(status_fm, text="Student ID:", font=("Comic Sans MS", 14))
            input_stud_id.place(x=10, y=60)
            
            student_id_ent = tk.Entry(status_fm, font=("Comic Sans MS", 14))
            student_id_ent.place(x=130, y=60, width=200)
            
            status_options_lb = tk.Label(status_fm, text="Status:", font=("Comic Sans MS", 14))
            status_options_lb.place(x=10, y=100)
            
            status_options = [
                "We’ll get to you soon",
                "Checking the problem",
                "Fixing the problem",
                "Almost done",
                "Completed",
                "Needs more time than expected"
            ]
            
            status_combo = ttk.Combobox(status_fm, values=status_options, font=("Comic Sans MS", 14))
            status_combo.place(x=130, y=100, width=300)
            
            def send_status():
                if not student_id_ent.get() or not status_combo.get():
                    message_box("Please fill all fields")
                    return

                connection = sqlite3.connect("student_accounts.db")
                cursor = connection.cursor()

                cursor.execute("""
                    INSERT INTO ict_status_updates (student_id, status, updated_at)
                    VALUES (?, ?, ?)
                """, (
                    student_id_ent.get(),
                    status_combo.get(),
                    time.time()
                ))
                
                connection.commit()
                connection.close()

                message_box("Status sent to student ✅")
                student_id_ent.delete(0, tk.END)
                status_combo.set("")

            send_status_btn = tk.Button(status_fm, text="Send Status", font=("Comic Sans MS", 14), bg="limegreen", command=send_status)
            send_status_btn.place(x=400, y=150)

        ict_messages_staff = tk.Button(pages_fm, text='Messages From Students', font=('bold', 18), bg='royalblue', command=ict_staff_messages)
        ict_messages_staff.place(x=10, y=10)

        ict_status_btn = tk.Button(pages_fm, text="Send Status Update", font=('bold', 18), bg='darkorange', command=ict_status_sender)
        ict_status_btn.place(x=10, y=70)

        give_ahceive_btn  = tk.Button(pages_fm, text="Give Achievements", font=('bold', 18), bg='fuchsia', command=give_stud_achievements)
        give_ahceive_btn.place(x=10, y=130)

        Book_studyRoom_btn = tk.Button(pages_fm, text="Booked Study Rooms", font=('bold', 18), bg='violet', command=Booked_study_rooms)
        Book_studyRoom_btn.place(x=10, y=190)

        joined_java_btn = tk.Button(pages_fm, text="Student in Java team", font=('bold', 18), bg='orange', command=lambda: joined_stud("java_students", "Java Team"))
        joined_java_btn.place(x=10, y=250)

        joined_python_btn = tk.Button(pages_fm, text="Student in Python team", font=('bold', 18), bg='limegreen', command=lambda: joined_stud("python_students", "Python Team"))
        joined_python_btn.place(x=10, y=310)

        joined_html_css_btn = tk.Button(pages_fm, text="Student in html / css team", font=('bold', 18), bg='blue', fg='white', command=lambda: joined_stud("html_css_students", "HTML / CSS Team"))
        joined_html_css_btn.place(x=10, y=370)

        joined_csharp_btn = tk.Button(pages_fm, text="Student in Csharp team", font=('bold', 18), bg='purple', fg='white', command=lambda: joined_stud("csharp_students", "Cshrap Team"))
        joined_csharp_btn.place(x=10, y=430)

        visitors_access_btn = tk.Button(pages_fm, text="Enable Visitors Login", font=('bold', 18), bg='turquoise', fg='brown', command=visitor_login_access_page)
        visitors_access_btn.place(x=10, y=490)

        visitor_message_btn = tk.Button(pages_fm, text="Visitors Messages", font=('bold', 18), bg='darkred', fg='magenta', command=visitors_sent_messages)
        visitor_message_btn.place(x=10, y=550)

        security_workers_btn = tk.Button(pages_fm, image=security_workers, font=('bold', 18), bg='black', command=security_workers_page)
        security_workers_btn.place(x=400, y=10)
        security_workers_btn1 = tk.Button(pages_fm, text="Manage security\nstaff", font=('bold', 18), bg='black', fg='gold', command=security_workers_page)
        security_workers_btn1.place(x=400, y=180)

        lost_n_found_btn = tk.Button(pages_fm, image=lost_n_found, font=('bold', 18), bg='black', command=lost_found)
        lost_n_found_btn.place(x=400, y=300)
        lost_n_found_btn1 = tk.Button(pages_fm, text="Lost and Found", font=('bold', 18), bg='black', fg='gold', command=lost_found)  
        lost_n_found_btn1.place(x=400, y=500)


        ict_staff_page_fm.pack(fill=tk.BOTH, expand=True)

    
    # Function to manage cleaning staff tasks and status
    def cleaning_staff():
        label_to_task = {}
        current_role = {"name": None}
        Cselected_task_label = {"label": None}

        def apply_done_style(lbl, task_text, is_done):
            base_text = "• " + task_text
            if is_done:
                lbl.config(text=base_text + "   ✔", bg="lightgreen")
            else:
                lbl.config(text=base_text, bg="white")
        
        def Cselect_task(label):
            if Cselected_task_label["label"] and Cselected_task_label["label"].winfo_exists():
                old = Cselected_task_label["label"]
                task = label_to_task.get(old)
                if task:
                    done_map = load_role_status(current_role["name"])
                    apply_done_style(old, task, done_map.get(task, (False, None))[0])

            Cselected_task_label["label"] = label
            label.config(bg="lightblue")
            
        def Cmark_task_done():
            lbl = Cselected_task_label["label"]
            if not lbl or not lbl.winfo_exists():
                return
            
            role = current_role["name"]
            task_text = label_to_task.get(lbl)

            if not role or not task_text:
                return

            set_task_status(role, task_text, True)   
            apply_done_style(lbl, task_text, True)

        def Cunmark_task_done():
            lbl = Cselected_task_label["label"]
            if not lbl or not lbl.winfo_exists():
                return

            role = current_role["name"]
            task_text = label_to_task.get(lbl)

            if not role or not task_text:
                return

            set_task_status(role, task_text, False)   
            apply_done_style(lbl, task_text, False)
        
        def office_jan_frame():

            current_role["name"] = "office_janitor"

            office_jan_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            office_jan_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(office_jan_fm, text="❌", bg="yellow", command=office_jan_fm.destroy)
            close_btn.place(x=550, y=10)

            office_jan_tasks = [
    "Manage student and staff records",
    "Handle incoming and outgoing phone calls",
    "Respond to emails and parent enquiries",
    "Organise and maintain filing systems",
    "Process student admissions and transfers",
    "Schedule meetings and appointments",
    "Support school events and administrative planning",
    "Prepare letters, reports, and official documents",
    "Maintain attendance records",
    "Update school databases and information systems",
    "Assist with safeguarding and confidentiality procedures",
    "Manage office supplies and place orders",
    "Support communication between staff and parents",
    "Handle front desk reception duties professionally"
            ]

            done_map = load_role_status(current_role["name"])

            office_jan_lb = tk.Label(office_jan_fm, text='TASKS SET FOR OFFICE JANITOR', bg='yellow', font=('Bold', 15))
            office_jan_lb.place(x=10, y=5)

            y_position = 60

            for task in office_jan_tasks:
                lbl = tk.Label(office_jan_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_office_jan_done = tk.Button(office_jan_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_office_jan_done.place(x=480, y=50)
            unmark_done = tk.Button(office_jan_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title= tk.Label(office_jan_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=500)

            set_tasks = tk.Label(office_jan_fm, text='Office janitor can set tasks for team with add task section \n (EXAMPLE-> Office Janitor 1 = Help lunch mointor)', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=550)

        def head_Jan_frame():

            current_role["name"] = "head_janitor"

            head_chef_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            head_chef_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(head_chef_fm, text="❌", bg="yellow", command=head_chef_fm.destroy)
            close_btn.place(x=550, y=10)

            head_chef_tasks = [
    "Oversee all janitor teams across the school",  
    "Create daily and weekly cleaning schedules",
    "Assign tasks to janitor teams",
    "Inspect cleanliness standards",
    "Supervise janitor staff",
    "Ensure health and safety regulations are followed",
    "Train new janitor staff",
    "Report building damage and hazards",
    "Manage cleaning supplies and stock",
    "Handle emergency cleaning situations",
    "Liaise with school management",
    "Keep cleaning and inspection records",
    "Coordinate deep cleaning during holidays"
            ]
            
            done_map = load_role_status(current_role["name"])

            head_chef_lb = tk.Label(head_chef_fm, text='TASKS SET FOR HEAD JANITOR', bg='yellow', font=('Bold', 15))
            head_chef_lb.place(x=10, y=5)

            y_position = 60

            for task in head_chef_tasks:
                lbl = tk.Label(head_chef_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)
                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)
               
                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_head_chef_done = tk.Button(head_chef_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_head_chef_done.place(x=480, y=50)
            unmark_done = tk.Button(head_chef_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title= tk.Label(head_chef_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(head_chef_fm, text='Set tasks on tasks table\n (EXAMPLE-> Janitor team 1 clean vomit in year 3 locker rooms.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)

        def asistant_jan_frame():

            current_role["name"] = "Assistant_Janitor"

            asistant_jan_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            asistant_jan_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(asistant_jan_fm, text="❌", bg="yellow", command=asistant_jan_fm.destroy)
            close_btn.place(x=550, y=10)

            asj_tasks = [
    "Assist the Head Janitor with daily operations",
    "Support supervision of janitor teams",
    "Carry out cleaning duties when required",
    "Assist with classroom and corridor cleaning",
    "Help assign tasks to janitor staff",
    "Monitor cleaning quality",
    "Ensure health and safety rules are followed",
    "Support training of new janitor staff",
    "Assist with managing cleaning supplies",
    "Check and store cleaning equipment",
    "Report damaged equipment",
    "Follow safeguarding procedures",
    "Report hazards or maintenance issues",
    "Ensure warning signs are used correctly"
            ]

            done_map = load_role_status(current_role["name"])
            
            asistant_jan_lb = tk.Label(asistant_jan_fm, text='TASKS SET ASSISTANT JANITOR', bg='yellow', font=('Bold', 15))
            asistant_jan_lb.place(x=10, y=5)

            y_position = 60

            for task in asj_tasks:
                lbl = tk.Label(asistant_jan_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)
               
                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_asistant_jan_done = tk.Button(asistant_jan_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_asistant_jan_done.place(x=480, y=50)
            unmark_done = tk.Button(asistant_jan_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title= tk.Label(asistant_jan_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(asistant_jan_fm, text='Set tasks on tasks table\n (EXAMPLE-> Janitor team 1 clean vomit in year 3 locker rooms.\n Finish all task set for you on table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)

        def t1_frame():

            current_role["name"] = "TEAM_1"

            t1_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            t1_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(t1_fm, text="❌", bg="yellow", command=t1_fm.destroy)
            close_btn.place(x=550, y=10)

            t1_tasks = [
    "Clean classrooms for children aged 5–8",
    "Sweep and mop lower-year corridors",
    "Clean tables, chairs, and learning surfaces",
    "Empty classroom bins safely",
    "Clean play areas for younger children",
    "Clean lower-year toilets",
    "Sanitise frequently touched surfaces",
    "Clean spills immediately to prevent accidents",
    "Use child-safe cleaning products",
    "Check classrooms for hazards",
    "Report damaged furniture or equipment",
    "Follow safeguarding procedures at all times"
            ]
            
            done_map = load_role_status(current_role["name"])

            t1_lb = tk.Label(t1_fm, text='TASKS SET FOR TEAM 1', bg='yellow', font=('Bold', 15))
            t1_lb.place(x=10, y=5)

            y_position = 60

            for task in t1_tasks:
                lbl = tk.Label(t1_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30


            mark_t1_done = tk.Button(t1_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_t1_done.place(x=480, y=50)
            unmark_done = tk.Button(t1_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title = tk.Label(t1_fm, text= 'SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(t1_fm, text='Set tasks on tasks table\n (EXAMPLE-> Team 1 clean vomit in year 3 locker rooms.\n Finish all task set for you on table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)

        def t2_frame():

            current_role["name"] = "TEAM_2"

            t2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            t2_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(t2_fm, text="❌", bg="yellow", command=t2_fm.destroy)
            close_btn.place(x=550, y=10)

            t2_tasks = [
    "Clean classrooms used by Years 4–6",
    "Sweep and mop upper-primary corridors",
    "Clean and sanitise toilets for Years 4–6",
    "Empty classroom and corridor bins",
    "Wipe desks and shared learning surfaces",
    "Clean activity and specialist rooms",
    "Clean spills promptly",
    "Refill soap and paper towels",
    "Check for hazards such as wet floors",
    "Use warning signs during cleaning",
    "Work safely around students",
    "Follow safeguarding procedures",
    "Report damage or safety concerns",
    "Assist with cleaning lunch areas"
            ]

            done_map = load_role_status(current_role["name"])
            
            t2_lb = tk.Label(t2_fm, text='TASKS SET FOR TEAM 2', bg='yellow', font=('Bold', 15))
            t2_lb.place(x=10, y=5)

            y_position = 60

            for task in t2_tasks:
                lbl = tk.Label(t2_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)
                
                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(t2_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_hchef_done.place(x=480, y=50)
            unmark_done = tk.Button(t2_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title = tk.Label(t2_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(t2_fm, text='Set tasks on tasks table\n (EXAMPLE-> Team 2 clean vomit in year 4 locker rooms.\n Finish all task set for you on table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)


        def t3_frame():

            current_role["name"] = "TEAM_3"

            t3_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            t3_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(t3_fm, text="❌", bg="yellow", command=t3_fm.destroy)
            close_btn.place(x=550, y=10)

            t3_tasks =[
    "Clean classrooms used by Years 7–9",
    "Sweep and mop secondary corridors and stairwells",
    "Clean and sanitise toilets for Years 7–9",
    "Empty classroom and communal bins",
    "Wipe desks, chairs, and shared equipment",
    "Clean science, art, and technology rooms",
    "Clean spills promptly",
    "Refill soap and toilet supplies",
    "Use warning signs for wet floors",
    "Check for hazards and damage",
    "Work safely around students",
    "Follow safeguarding procedures",
    "Report vandalism or safety concerns",
    "Assist with cleaning lunch areas"
            ]

            done_map = load_role_status(current_role["name"])

            t3_lb = tk.Label(t3_fm, text='TASKS SET FOR TEAM 3', bg='yellow', font=('Bold', 15))
            t3_lb.place(x=10, y=5)

            y_position = 60

            for task in t3_tasks:
                lbl = tk.Label(t3_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)
            
                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_hchef_done = tk.Button(t3_fm, text="Mark as Done" , font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_hchef_done.place(x=480, y=50)
            unmark_done = tk.Button(t3_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title = tk.Label(t3_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(t3_fm, text='Set tasks on tasks table\n (EXAMPLE-> Team 3 clean vomit in year 5 locker rooms.\n Finish all task set for you on table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)

        def t4_frame():

            current_role["name"] = "TEAM_4"

            t4_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            t4_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(t4_fm, text="❌", bg="yellow", command=t4_fm.destroy)
            close_btn.place(x=550, y=10)

            t4_tasks = [
    "Clean classrooms for Years 10–13",
    "Sweep and mop corridors and staircases",
    "Clean science rooms when safe",
    "Clean toilets used by older students",
    "Empty classroom and corridor bins",
    "Clean sixth form study areas",
    "Sanitise desks and shared surfaces",
    "Clean spillages promptly",
    "Display wet floor warning signs",
    "Assist with exam room cleaning",
    "Clean lunch areas after late sittings",
    "Report damage or vandalism",
    "Support deep cleaning during holidays",
    "Follow safeguarding policies"
            ]
            
            done_map = load_role_status(current_role["name"])

            t4_lb = tk.Label(t4_fm, text='TASKS SET FOR TEAM 4', bg='yellow', font=('Bold', 15))
            t4_lb.place(x=10, y=5) 

            y_position = 60

            for task in t4_tasks:
                lbl = tk.Label(t4_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)

                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)
    
                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_t4_done = tk.Button(t4_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_t4_done.place(x=480, y=50)

            unmark_done = tk.Button(t4_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title = tk.Label(t4_fm, text='SET TASKS FOR TEAM', font=('Bold', 15), bg='yellow')
            set_tasks_title.place(x=5, y=450)

            set_tasks = tk.Label(t4_fm, text='Set tasks on tasks table\n (EXAMPLE-> Team 4 clean vomit in year 6 locker rooms.\n Finish all task set for you on table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=500)


        def KitchJ_frame():
            current_role["name"] = "KITCHEN_JANITOR"

            KitchJ_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            KitchJ_fm.place(x=5, y=5, width=600, height=600)
  
            close_btn = tk.Button(KitchJ_fm, text="❌", bg="yellow", command=KitchJ_fm.destroy)
            close_btn.place(x=550, y=10)

            KitchJ_tasks = [
    "Clean kitchen floors before and after service",
    "Sanitise food preparation surfaces",
    "Clean sinks and drains",
    "Empty kitchen and food waste bins",
    "Clean tiled walls and splash areas",
    "Clean spills immediately",
    "Clean kitchen equipment exteriors",
    "Wash trays and food containers",
    "Clean serving counters",
    "Clean storage shelves",
    "Follow food hygiene regulations",
    "Use correct cleaning chemicals",
    "Wear protective clothing",
    "Prevent cross-contamination",
    "Report broken equipment or hazards"
            ]
            
            done_map = load_role_status(current_role["name"])

            KitchJ_lb = tk.Label(KitchJ_fm, text='TASKS SET FOR KITCHEN JANITOR', bg='yellow', font=('Bold', 15))
            KitchJ_lb.place(x=10, y=5)

            y_position = 60

            for task in KitchJ_tasks:
                lbl = tk.Label(KitchJ_fm, text="• " + task, font=('Bold', 12), bg="white", anchor="w", wraplength=580, width=55)
                lbl.place(x=10, y=y_position)
                label_to_task[lbl] = task
                is_done = done_map.get(task, (False, None))[0]
                apply_done_style(lbl, task, is_done)

                lbl.bind("<Button-1>", lambda e, l=lbl: Cselect_task(l))

                y_position += 30

            mark_KitchJ_done = tk.Button(KitchJ_fm, text="Mark as Done", font=('Bold', 12), bg="yellow", command=Cmark_task_done)
            mark_KitchJ_done.place(x=480, y=50)

            unmark_done = tk.Button(KitchJ_fm, text="Unmark", bg="orange", font=('Bold', 12), command=Cunmark_task_done)
            unmark_done.place(x=380, y=50)

            set_tasks_title = tk.Label(KitchJ_fm, text='SET TASKS FOR TEAM', font=('Bold', 12), bg='yellow')
            set_tasks_title.place(x=5, y=510)

            set_tasks = tk.Label(KitchJ_fm, text='Ask for help with task by adding task to task table.\n (EXAMPLE-> Team 3 = Help me clean mess in cafetiria\nFinish task added for you on task table.', font=('Bold', 13), bg='yellow')
            set_tasks.place(x=5, y=530)


        janitor_staff_fm = tk.Label(pages_fm, text='Welcome back all Janitor Staff', font=('Bold', 13), bg='yellow')
        janitor_staff_fm.place(x=5, y=10)

        asj_btn = tk.Button(pages_fm, image=assis_jan_icon, command=asistant_jan_frame)
        asj_btn.place(x=160,  y=50)

        hj_btn = tk.Button(pages_fm, image=head_janitor_icon, command=head_Jan_frame)
        hj_btn.place(x=5, y=50)

        t1_btn = tk.Button(pages_fm, image=t1_icon, command=t1_frame)
        t1_btn.place(x=5, y=340)

        t2_btn = tk.Button(pages_fm, image=t2_icon, command=t2_frame)
        t2_btn.place(x=160, y=340)

        t3_staff_btn = tk.Button(pages_fm, image=t3_icon, command=t3_frame)
        t3_staff_btn.place(x=5, y=500)

        jstaff_btn = tk.Button(pages_fm, image=office_jan_icon, command=office_jan_frame)
        jstaff_btn.place(x=5, y=190)

        KitchJ_staff_s2_btn = tk.Button(pages_fm, image=kitchen_jan_icon, command=KitchJ_frame)
        KitchJ_staff_s2_btn.place(x=160, y=190)

        t4_staff_s2_btn = tk.Button(pages_fm, image=t4_icon, command=t4_frame)
        t4_staff_s2_btn.place(x=160, y=500)

        kitchen_title_lb = tk.Label(pages_fm, text='TO-DO LIST', font=('Comic Sans MS', 13), bg='orange')
        kitchen_title_lb.place(x=500, y=20)

        Jtodo_ent = tk.Entry(pages_fm, font=('Comic Sans MS', 12), width=30)
        Jtodo_ent.place(x=300, y=80)
        
        def add_Jtask():
            task = Jtodo_ent.get().strip()
            if task:
                Jtask_box.insert(tk.END, task)
                Jtodo_ent.delete(0, tk.END)
                Jupdate_info_task_lb.config(text="Task added")
            else:
                Jupdate_info_task_lb.config(text="Enter a task first")

        def delete_Jtask():
            selected = Jtask_box.curselection()
            if not selected:
                Jupdate_info_task_lb.config(text="Select a task to delete")
                return

            Jtask_box.delete(selected[0])
            Jupdate_info_task_lb.config(text="Task deleted")

        def clear_all_Jtasks():
            Jtask_box.delete(0, tk.END)
            Jupdate_info_task_lb.config(text="All tasks cleared")

        def mark_Jdone():
            selected = Jtask_box.curselection()

            if not selected:
                Jupdate_info_task_lb.config(text="Select a task to mark as done")
                return

            index = selected[0]
            task_text = Jtask_box.get(index)

            if task_text.startswith("✔"):
                Jupdate_info_task_lb.config(text="Task already marked as done")
                return

            Jtask_box.delete(index)
            Jtask_box.insert(index, "✔ " + task_text)

            Jupdate_info_task_lb.config(text="Task marked as done")

        def show_selected_Jtask(event):
            selected = Jtask_box.curselection()
            if selected:
                Jupdate_info_task_lb.config(
                text=f"Selected: {Jtask_box.get(selected[0])}")
            Jtask_box.bind("<<ListboxSelect>>", show_selected_Jtask)


        def schedule_auto_reset():
            auto_unmark_old_done()
            root.after(RESET_SECONDS * 1000, schedule_auto_reset)
        schedule_auto_reset()
 
        Jadd_ent_btn = tk.Button(pages_fm, text='Add Task', font=('Comic Sans MS', 12), bg='orange', command=add_Jtask)
        Jadd_ent_btn.place(x=390, y=130)
        
        Jtask_box = tk.Listbox(pages_fm, font=('Comic Sans MS', 12), width=30, height=15)
        Jtask_box.place(x=300, y=180)
        
        Jtask_scrollbar = tk.Scrollbar(pages_fm)
        Jtask_scrollbar.place(x=600, y=180, height=370)
        Jtask_box.config(yscrollcommand=Jtask_scrollbar.set)
        Jtask_scrollbar.config(command=Jtask_box.yview)

        Jupdate_info_task_lb = tk.Label(pages_fm, text="", font=('Comic Sans MS', 12), bg='grey', fg='blue')
        Jupdate_info_task_lb.place(x=300, y=600)

        Jmark_done_task_btn = tk.Button(pages_fm, text="Done", font=('Comic Sans MS', 12), bg='orange', command=mark_Jdone)
        Jmark_done_task_btn.place(x=300, y=550)

        Jdelete_task_btn = tk.Button(pages_fm, text="Delete", font=('Comic Sans MS', 12), bg='red', command=delete_Jtask)
        Jdelete_task_btn.place(x=400, y=550)
        
        Jclear_all_tasks_btn = tk.Button(pages_fm, text="Clear all", font=('Comic Sans MS', 12), bg='orange', command=clear_all_Jtasks)
        Jclear_all_tasks_btn.place(x=500, y=550)

    # TEACHING STAFF PAGE
    def teaching_staff():

        for child in pages_fm.winfo_children():
            child.destroy()
            root.update()
        
        # Define functions to open specific URLs for each subject and category
        def y1_english_R_W_o():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks1/units?year=year-1&learning-theme=all&category=reading-writing-oracy"
            )

        def y1_english_grammar():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks1/units?year=year-1&learning-theme=all&category=grammar"
            )

        def y1_english_hand_writting():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks1/units?year=year-1&learning-theme=all&category=handwriting"
            )

        def y1_english_spelling():
            webbrowser.open(
                "https://primarysite-prod-sorted.s3.amazonaws.com/ledbury-primary-school/UploadedDocument/47ed4e827f6a4e8ead007cb05abb4ee9/years-1-and-2-spellings.pdf"
            )

        def open_vocab_pdf():
            pdf_path = os.path.abspath("RBS.doc/Year1_Vocabulary_With_Easy_Sentences.pdf")
            webbrowser.open(pdf_path)

        def y1_maths_geometry_measure():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=geometry-and-measure"
            )

        def y1_maths_number():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=number"
            )

        def y1_maths_number_addition_sub():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=number-addition-and-subtraction"
            )

        def y1_maths_number_fractions():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=number-fractions"
            )

        def y1_maths_number_multip_div():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=number-multiplication-and-division"
            )

        def y1_maths_number_place_value():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-1&learning-theme=number-multiplication-and-division"
            )

        def y1_science_biology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks1/units?category=biology&learning-theme=all&year=year-1"
            )

        def y1_science_chemistry():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks1/units?category=chemistry&learning-theme=all&year=year-1"
            )

        def y1_science_physics():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks1/units?category=physics&learning-theme=all&year=year-1"
            )

        def y1_religious_education_theology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=theology"
            )

        def y1_religious_education_social_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=social-science"
            )

        def y1_RSHE_community():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=social-science"
            )

        def y1_RSHE_online_safety ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=social-science"
            )

        def y1_RSHE_relationships():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=social-science"
            )

        def y1_RSHE_wellbeing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-1&learning-theme=all&category=social-science"
            )

        def y1_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_drama():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/drama-primary-ks1-l/units"
            )

        def y1_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks1/units?year=year-1&learning-theme=all"
            )

        def y1_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks1/units?year=year-1&learning-theme=all"
            )

        # Define the function to create the Year 1 staff frame with subject links
        def y1_staff():
            y1_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y1_Staff_fm.place(x=5, y=5, width=630, height=630)

            close_btn = tk.Button(y1_Staff_fm, text="❌", bg="red", command=y1_Staff_fm.destroy)
            close_btn.place(x=570, y=10)

            y1_lb = tk.Label(y1_Staff_fm, text='YEAR 1 – KEY STAGE 1', font=('Bold', 18), bg='yellow')
            y1_lb.place(x=10, y=10)

            y1_eng_link = tk.Button(y1_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=english_y1)
            y1_eng_link.place(x=30, y=60)

            y1_math_link = tk.Button(y1_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=maths_y1)
            y1_math_link.place(x=30, y=100)

            y1_sci_link = tk.Button(y1_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=science_y1)
            y1_sci_link.place(x=30, y=140)

            y1_relig_link = tk.Button(y1_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=religious_education_y1)
            y1_relig_link.place(x=30, y=180)

            y1_RSHE_link = tk.Button(y1_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=RSHE_y1)
            y1_RSHE_link.place(x=30, y=220)

            y1_physical_edu_link = tk.Button(y1_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=RSHE_y1)
            y1_physical_edu_link.place(x=30, y=260)

            y1_music_link = tk.Button(y1_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=music_y1)
            y1_music_link.place(x=30, y=300)

            y1_history_link = tk.Button(y1_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=history_y1)
            y1_history_link.place(x=30, y=340)

            y1_drama_link = tk.Button(y1_Staff_fm, text='Drama', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=drama_y1)
            y1_drama_link.place(x=30, y=380)

            y1_computing_link = tk.Button(y1_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=computing_y1)
            y1_computing_link.place(x=30, y=420)

            y1_design_technology_link = tk.Button(y1_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=design_technology_y1)
            y1_design_technology_link.place(x=30, y=460)

            y1_art_link = tk.Button(y1_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=art_design_y1)
            y1_art_link.place(x=30, y=500)

            y1_geography_link = tk.Button(y1_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=geography_y1)
            y1_geography_link.place(x=30, y=540)

            y1_cooking_nutrition_link = tk.Button(y1_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=cooking_nutrition_y1)
            y1_cooking_nutrition_link.place(x=30, y=580)

            y1_vocab_link = tk.Button(y1_Staff_fm, text='Vocabolary', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=open_vocab_pdf)
            y1_vocab_link.place(x=300, y=60)

            y1_financial_education_link = tk.Button(y1_Staff_fm, text='Financial and Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=financial_education_y1)
            y1_financial_education_link.place(x=300, y=100)

            

        def english_y1():
            page1 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page1.place(x=0, y=0, width=630, height=630)

            eng_close_btn = tk.Button(page1, text="❌", bg="red", command=page1.destroy)
            eng_close_btn.place(x=570, y=10)

            eng_y1 = tk.Label(page1, text="Year 1 – English", font=('Bold', 20), bg='yellow')
            eng_y1.place(x=10, y=10)

            eng_y1 = tk.Label(page1, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            eng_y1.place(x=10, y=60)

            r_w_o = tk.Button(page1, text="Reading, writing & oracy", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_english_R_W_o)
            r_w_o.place(x=10, y=120)

            grammar = tk.Button(page1, text="Grammar", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_english_grammar)
            grammar.place(x=10, y=190)

            hand_writting = tk.Button(page1, text="Hand Writting", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_english_hand_writting)
            hand_writting.place(x=10, y=260)

            Spelling = tk.Button(page1, text="Spelling", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_english_spelling)
            Spelling.place(x=10, y=330)

            vw = tk.Button(page1, text="Vocabulary Words (PDF)", font=("Arial", 15, "underline"), fg="blue", bg="white", bd=0, cursor="hand2", command=open_vocab_pdf)
            vw.place(x=10, y=400)

        def maths_y1():
            page2 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page2.place(x=0, y=0, width=630, height=630)

            math_close_btn = tk.Button(page2, text="❌", bg="red", command=page2.destroy)
            math_close_btn.place(x=570, y=10)

            math_y1 = tk.Label(page2, text="Year 1 – Mathematics", font=('Bold', 20), bg='yellow')
            math_y1.place(x=10, y=10)

            math_y1 = tk.Label(page2, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            math_y1.place(x=10, y=60)

            geometry_measure = tk.Button(page2, text="Geometry and Measure", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_geometry_measure)
            geometry_measure.place(x=10, y=120)

            number = tk.Button(page2, text="Number", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_number)
            number.place(x=10, y=190)

            number_addition_sub = tk.Button(page2, text="Number: Addition and Subtraction", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_number_addition_sub)
            number_addition_sub.place(x=10, y=260)

            number_fractions = tk.Button(page2, text="Number: Fractions", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_number_fractions)
            number_fractions.place(x=10, y=330)

            number_multip_div = tk.Button(page2, text="Number: Multiplication and division", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_number_multip_div)
            number_multip_div.place(x=10, y=400)

            number_place_value = tk.Button(page2, text="Number: Place value", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_maths_number_place_value)
            number_place_value.place(x=10, y=470)

        def science_y1():
            page3 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page3.place(x=0, y=0, width=630, height=630)

            sci_close_btn = tk.Button(page3, text="❌", bg="red", command=page3.destroy)
            sci_close_btn.place(x=570, y=10)

            sci_y1 = tk.Label(page3, text="Year 1 – Science", font=('Bold', 20), bg='yellow')
            sci_y1.place(x=10, y=10)

            sci_y1 = tk.Label(page3, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            sci_y1.place(x=10, y=60)

            biology = tk.Button(page3, text="Biology", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_science_biology)
            biology.place(x=10, y=120)

            chemistry = tk.Button(page3, text="Chemistry", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_science_chemistry)
            chemistry.place(x=10, y=190)

            physics = tk.Button(page3, text="Physics", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_science_physics)
            physics.place(x=10, y=260)

        def religious_education_y1():
            page4 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page4.place(x=0, y=0, width=630, height=630)

            sci_close_btn = tk.Button(page4, text="❌", bg="red", command=page4.destroy)
            sci_close_btn.place(x=570, y=10)

            sci_y1 = tk.Label(page4, text="Year 1 – Religious Education", font=('Bold', 20), bg='yellow')
            sci_y1.place(x=10, y=10)

            sci_y1 = tk.Label(page4, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            sci_y1.place(x=10, y=60)

            social_science = tk.Button(page4, text="Social Science", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_religious_education_social_science)
            social_science.place(x=10, y=120)

            theology = tk.Button(page4, text="Theology", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_religious_education_theology)
            theology.place(x=10, y=190)

        def RSHE_y1():
            page5 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page5.place(x=0, y=0, width=630, height=630)

            sci_close_btn = tk.Button(page5, text="❌", bg="red", command=page5.destroy)
            sci_close_btn.place(x=570, y=10)

            sci_y1 = tk.Label(page5, text="Year 1 – RSHE (PSHE)", font=('Bold', 20), bg='yellow')
            sci_y1.place(x=10, y=10)

            sci_y1 = tk.Label(page5, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            sci_y1.place(x=10, y=60)

            community = tk.Button(page5, text="Community", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_RSHE_community)
            community.place(x=10, y=120)

            online_safety = tk.Button(page5, text="online safety", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_RSHE_online_safety)
            online_safety.place(x=10, y=190)

            relationships = tk.Button(page5, text="Relationships", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_RSHE_relationships)
            relationships.place(x=10, y=260)

            wellbeing = tk.Button(page5, text="Wellbeing", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_RSHE_wellbeing)
            wellbeing.place(x=10, y=330)

        def physical_education_y1():
            page6 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page6.place(x=0, y=0, width=630, height=630)

            sci_close_btn = tk.Button(page6, text="❌", bg="red", command=page6.destroy)
            sci_close_btn.place(x=570, y=10)

            sci_y1 = tk.Label(page6, text="Year 1 – Physical Education", font=('Bold', 20), bg='yellow')
            sci_y1.place(x=10, y=10)

            sci_y1 = tk.Label(page6, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            sci_y1.place(x=10, y=60)

            physical_education = tk.Button(page6, text="Physical Education", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_physical_education)
            physical_education.place(x=10, y=120)

        def music_y1():
            page7 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page7.place(x=0, y=0, width=630, height=630)

            sci_close_btn = tk.Button(page7, text="❌", bg="red", command=page7.destroy)
            sci_close_btn.place(x=570, y=10)

            sci_y1 = tk.Label(page7, text="Year 1 – Music", font=('Bold', 20), bg='yellow')
            sci_y1.place(x=10, y=10)

            sci_y1 = tk.Label(page7, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            sci_y1.place(x=10, y=60)

            Music = tk.Button(page7, text="Music", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_music)
            Music.place(x=10, y=120)

        def geography_y1():
            page8 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page8.place(x=0, y=0, width=630, height=630)

            geography_close_btn = tk.Button(page8, text="❌", bg="red", command=page8.destroy)
            geography_close_btn.place(x=570, y=10)

            geography_y1 = tk.Label(page8, text="Year 1 – Geography", font=('Bold', 20), bg='yellow')
            geography_y1.place(x=10, y=10)

            geography_y1 = tk.Label(page8, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            geography_y1.place(x=10, y=60)

            geography_y1 = tk.Button(page8, text="Geography", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_geography)
            geography_y1.place(x=10, y=120)

        def drama_y1():
            page9 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page9.place(x=0, y=0, width=630, height=630)

            drama_close_btn = tk.Button(page9, text="❌", bg="red", command=page9.destroy)
            drama_close_btn.place(x=570, y=10)

            drama_y1 = tk.Label(page9, text="Year 1 – Drama", font=('Bold', 20), bg='yellow')
            drama_y1.place(x=10, y=10)

            drama_y1 = tk.Label(page9, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            drama_y1.place(x=10, y=60)

            drama_y1= tk.Button(page9, text="Drama", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_drama)
            drama_y1.place(x=10, y=120)

        def history_y1():
            page10 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page10.place(x=0, y=0, width=630, height=630)

            history_close_btn = tk.Button(page10, text="❌", bg="red", command=page10.destroy)
            history_close_btn.place(x=570, y=10)

            history_y1 = tk.Label(page10, text="Year 1 – History", font=('Bold', 20), bg='yellow')
            history_y1.place(x=10, y=10)

            history_y1 = tk.Label(page10, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            history_y1.place(x=10, y=60)
 
            history_y1= tk.Button(page10, text="History", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_history)
            history_y1.place(x=10, y=120)

        def computing_y1():
            page11 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page11.place(x=0, y=0, width=630, height=630)

            computing_close_btn = tk.Button(page11, text="❌", bg="red", command=page11.destroy)
            computing_close_btn.place(x=570, y=10)

            computing_y1 = tk.Label(page11, text="Year 1 – Computing", font=('Bold', 20), bg='yellow')
            computing_y1.place(x=10, y=10)

            computing_y1 = tk.Label(page11, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            computing_y1.place(x=10, y=60)
 
            computing_y1= tk.Button(page11, text="Computing", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_computing)
            computing_y1.place(x=10, y=120)

        def design_technology_y1():
            page12 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page12.place(x=0, y=0, width=630, height=630)

            design_technology_close_btn = tk.Button(page12, text="❌", bg="red", command=page12.destroy)
            design_technology_close_btn.place(x=570, y=10)

            design_technology_y1 = tk.Label(page12, text="Year 1 – Design and Technology", font=('Bold', 20), bg='yellow')
            design_technology_y1.place(x=10, y=10)

            design_technology_y1 = tk.Label(page12, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            design_technology_y1.place(x=10, y=60)
 
            design_technology_y1= tk.Button(page12, text="Design and Technology", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_design_technology)
            design_technology_y1.place(x=10, y=120)

        def art_design_y1():
            page13 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page13.place(x=0, y=0, width=630, height=630)

            art_design_close_btn = tk.Button(page13, text="❌", bg="red", command=page13.destroy)
            art_design_close_btn.place(x=570, y=10)

            art_design_y1 = tk.Label(page13, text="Year 1 – Art and design", font=('Bold', 20), bg='yellow')
            art_design_y1.place(x=10, y=10)

            art_design_y1 = tk.Label(page13, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            art_design_y1.place(x=10, y=60)
 
            art_design_y1= tk.Button(page13, text="Art and design", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_art_desgin)
            art_design_y1.place(x=10, y=120)

        def cooking_nutrition_y1():
            page14 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page14.place(x=0, y=0, width=630, height=630)

            cooking_nutrition_close_btn = tk.Button(page14, text="❌", bg="red", command=page14.destroy)
            cooking_nutrition_close_btn.place(x=570, y=10)

            cooking_nutrition_y1 = tk.Label(page14, text="Year 1 – Cooking and nutrition", font=('Bold', 20), bg='yellow')
            cooking_nutrition_y1.place(x=10, y=10)

            cooking_nutrition__y1 = tk.Label(page14, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            cooking_nutrition__y1.place(x=10, y=60)
 
            cooking_nutrition__y1= tk.Button(page14, text="Cooking and nutrition", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_art_desgin)
            cooking_nutrition__y1.place(x=10, y=120)

        def financial_education_y1():
            page14 = tk.Frame(pages_fm, bg="white", highlightthickness=4, highlightbackground='blue')
            page14.place(x=0, y=0, width=630, height=630)

            financial_education_close_btn = tk.Button(page14, text="❌", bg="red", command=page14.destroy)
            financial_education_close_btn.place(x=570, y=10)

            financial_education_y1 = tk.Label(page14, text="Year 1 – An introduction to money", font=('Bold', 20), bg='yellow')
            financial_education_y1.place(x=10, y=10)

            financial_education__y1 = tk.Label(page14, text="FULL CURRICULUM", font=('Bold', 18), bg="blue", fg='white')
            financial_education__y1.place(x=10, y=60)
 
            financial_education__y1= tk.Button(page14, text="An introduction to money", font=("Arial", 15, "underline"), fg="blue", cursor="hand2", bd=0, bg="white", command=y1_financial_education)
            financial_education__y1.place(x=10, y=120)

        def y2_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks1/units?year=year-2&learning-theme=all"
            )

        def y2_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks1/units?year=year-2&learning-theme=all"
            )
        
        # YEAR 2 - KEY STAGE 1
        def y2_staff():
            y2_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y2_Staff_fm.place(x=5, y=5, width=630, height=630)

            close_btn = tk.Button(y2_Staff_fm, text="❌", bg="red", command=y2_Staff_fm.destroy)
            close_btn.place(x=570, y=10)

            y2_lb = tk.Label(y2_Staff_fm, text='YEAR 1 – KEY STAGE 1', font=('Bold', 18), bg='yellow')
            y2_lb.place(x=10, y=10)

            y2_eng_link = tk.Button(y2_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_english)
            y2_eng_link.place(x=30, y=60)

            y2_math_link = tk.Button(y2_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_maths)
            y2_math_link.place(x=30, y=100)

            y2_sci_link = tk.Button(y2_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_science)
            y2_sci_link.place(x=30, y=140)

            y2_relig_link = tk.Button(y2_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_religious_education)
            y2_relig_link.place(x=30, y=180)

            y2_RSHE_link = tk.Button(y2_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_RSHE)
            y2_RSHE_link.place(x=30, y=220)

            y2_physical_edu_link = tk.Button(y2_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_religious_education)
            y2_physical_edu_link.place(x=30, y=260)

            y2_music_link = tk.Button(y2_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_music)
            y2_music_link.place(x=30, y=300)

            y2_history_link = tk.Button(y2_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_history)
            y2_history_link.place(x=30, y=340)

            y2_computing_link = tk.Button(y2_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_computing)
            y2_computing_link.place(x=30, y=380)

            y2_design_technology_link = tk.Button(y2_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_design_technology)
            y2_design_technology_link.place(x=30, y=420)

            y2_art_link = tk.Button(y2_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_art_desgin)
            y2_art_link.place(x=30, y=460)

            y2_geography_link = tk.Button(y2_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_geography)
            y2_geography_link.place(x=30, y=500)

            y2_cooking_nutrition_link = tk.Button(y2_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_cooking_nutrition)
            y2_cooking_nutrition_link.place(x=30, y=540)

            y2_financial_education_link = tk.Button(y2_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y2_financial_education)
            y2_financial_education_link.place(x=30, y=580)

        def y3_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks2/units"
            )

        def y3_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks2/units?year=year-3&learning-theme=all"
            )
        def y3_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_drama():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/drama-primary-ks2-l/units"
            )


        def y3_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks2/units?year=year-3&learning-theme=all"
            )

        def y3_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks2/units?year=year-3&learning-theme=all"
            )


        def y3_staff():
            y3_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y3_Staff_fm.place(x=5, y=5, width=630, height=630)

            close_btn = tk.Button(y3_Staff_fm, text="❌", bg="red", command=y3_Staff_fm.destroy)
            close_btn.place(x=570, y=10)

            y3_lb = tk.Label(y3_Staff_fm, text='YEAR 3 – KEY STAGE 2', font=('Bold', 18), bg='yellow')
            y3_lb.place(x=10, y=10)

            y3_eng_link = tk.Button(y3_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_english)
            y3_eng_link.place(x=30, y=60)

            y3_math_link = tk.Button(y3_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_maths)
            y3_math_link.place(x=30, y=100)

            y3_sci_link = tk.Button(y3_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_science)
            y3_sci_link.place(x=30, y=140)

            y3_relig_link = tk.Button(y3_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_religious_education)
            y3_relig_link.place(x=30, y=180)

            y3_RSHE_link = tk.Button(y3_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_RSHE)
            y3_RSHE_link.place(x=30, y=220)

            y3_physical_edu_link = tk.Button(y3_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_religious_education)
            y3_physical_edu_link.place(x=30, y=260)

            y3_music_link = tk.Button(y3_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_music)
            y3_music_link.place(x=30, y=300)

            y3_history_link = tk.Button(y3_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_history)
            y3_history_link.place(x=30, y=340)

            y3_computing_link = tk.Button(y3_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_computing)
            y3_computing_link.place(x=30, y=380)

            y3_design_technology_link = tk.Button(y3_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_design_technology)
            y3_design_technology_link.place(x=30, y=420)

            y3_art_link = tk.Button(y3_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_art_desgin)
            y3_art_link.place(x=30, y=460)

            y3_geography_link = tk.Button(y3_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_geography)
            y3_geography_link.place(x=30, y=500)

            y3_cooking_nutrition_link = tk.Button(y3_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_cooking_nutrition)
            y3_cooking_nutrition_link.place(x=30, y=540)

            y3_spanish_link = tk.Button(y3_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_spanish)
            y3_spanish_link.place(x=30, y=580)

            y3_french_link = tk.Button(y3_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_french)
            y3_french_link.place(x=200, y=60)

            y3_drama_link = tk.Button(y3_Staff_fm, text='Drama', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_drama)
            y3_drama_link.place(x=200, y=100)

            y3_financial_education_link = tk.Button(y3_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y3_financial_education)
            y3_financial_education_link.place(x=200, y=140)


        def y4_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks2/units?year=year-4&learning-theme=all"
            )
        def y4_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks2/units?year=year-4&learning-theme=all"
            )

        def y4_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks2/units?year=year-4&learning-theme=all"
            )


        def y4_staff():
            y4_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y4_Staff_fm.place(x=5, y=5, width=630, height=630)

            y4_close_btn = tk.Button(y4_Staff_fm, text="❌", bg="red", command=y4_Staff_fm.destroy)
            y4_close_btn.place(x=570, y=10)

            y4_lb = tk.Label(y4_Staff_fm, text='YEAR 4 – KEY STAGE 2', font=('Bold', 18), bg='yellow')
            y4_lb.place(x=10, y=10)

            y4_eng_link = tk.Button(y4_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_english)
            y4_eng_link.place(x=30, y=60)

            y4_math_link = tk.Button(y4_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_maths)
            y4_math_link.place(x=30, y=100)

            y4_sci_link = tk.Button(y4_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_science)
            y4_sci_link.place(x=30, y=140)

            y4_relig_link = tk.Button(y4_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_religious_education)
            y4_relig_link.place(x=30, y=180)

            y4_RSHE_link = tk.Button(y4_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_RSHE)
            y4_RSHE_link.place(x=30, y=220)

            y4_physical_edu_link = tk.Button(y4_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_religious_education)
            y4_physical_edu_link.place(x=30, y=260)

            y4_music_link = tk.Button(y4_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_music)
            y4_music_link.place(x=30, y=300)

            y4_history_link = tk.Button(y4_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_history)
            y4_history_link.place(x=30, y=340)

            y4_computing_link = tk.Button(y4_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_computing)
            y4_computing_link.place(x=30, y=380)

            y4_design_technology_link = tk.Button(y4_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_design_technology)
            y4_design_technology_link.place(x=30, y=420)

            y4_art_link = tk.Button(y4_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_art_desgin)
            y4_art_link.place(x=30, y=460)

            y4_geography_link = tk.Button(y4_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_geography)
            y4_geography_link.place(x=30, y=500)

            y4_cooking_nutrition_link = tk.Button(y4_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_cooking_nutrition)
            y4_cooking_nutrition_link.place(x=30, y=540)

            y4_spanish_link = tk.Button(y4_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_spanish)
            y4_spanish_link.place(x=30, y=580)

            y4_french_link = tk.Button(y4_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_french)
            y4_french_link.place(x=200, y=60)

            y4_financial_education_link = tk.Button(y4_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y4_financial_education)
            y4_financial_education_link.place(x=200, y=100)

        def y5_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks2/units?year=year-5&learning-theme=all"
            )

        def y5_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks2/units?year=year-5&learning-theme=all"
            )


        def y5_staff():
            y5_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y5_Staff_fm.place(x=5, y=5, width=630, height=630)

            y5_close_btn = tk.Button(y5_Staff_fm, text="❌", bg="red", command=y5_Staff_fm.destroy)
            y5_close_btn.place(x=570, y=10)

            y5_lb = tk.Label(y5_Staff_fm, text='YEAR 5 – KEY STAGE 2', font=('Bold', 18), bg='yellow')
            y5_lb.place(x=10, y=10)

            y5_eng_link = tk.Button(y5_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_english)
            y5_eng_link.place(x=30, y=60)

            y5_math_link = tk.Button(y5_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_maths)
            y5_math_link.place(x=30, y=100)

            y5_sci_link = tk.Button(y5_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_science)
            y5_sci_link.place(x=30, y=140)

            y5_relig_link = tk.Button(y5_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_religious_education)
            y5_relig_link.place(x=30, y=180)

            y5_RSHE_link = tk.Button(y5_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_RSHE)
            y5_RSHE_link.place(x=30, y=220)

            y5_physical_edu_link = tk.Button(y5_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_religious_education)
            y5_physical_edu_link.place(x=30, y=260)

            y5_music_link = tk.Button(y5_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_music)
            y5_music_link.place(x=30, y=300)

            y5_history_link = tk.Button(y5_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_history)
            y5_history_link.place(x=30, y=340)

            y5_computing_link = tk.Button(y5_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_computing)
            y5_computing_link.place(x=30, y=380)

            y5_design_technology_link = tk.Button(y5_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_design_technology)
            y5_design_technology_link.place(x=30, y=420)

            y5_art_link = tk.Button(y5_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_art_desgin)
            y5_art_link.place(x=30, y=460)

            y5_geography_link = tk.Button(y5_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_geography)
            y5_geography_link.place(x=30, y=500)

            y5_cooking_nutrition_link = tk.Button(y5_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_cooking_nutrition)
            y5_cooking_nutrition_link.place(x=30, y=540)

            y5_spanish_link = tk.Button(y5_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_spanish)
            y5_spanish_link.place(x=30, y=580)

            y5_french_link = tk.Button(y5_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_french)
            y5_french_link.place(x=200, y=60)

            y5_financial_education_link = tk.Button(y5_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y5_financial_education)
            y5_financial_education_link.place(x=200, y=100)


        def y6_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_art_desgin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/art-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-primary-ks2/units?year=year-6&learning-theme=all"
            )

        def y6_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-primary-ks2/units?year=year-6&learning-theme=all"
            )


        def y6_staff():
            y6_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y6_Staff_fm.place(x=5, y=5, width=630, height=630)

            y6_close_btn = tk.Button(y6_Staff_fm, text="❌", bg="red", command=y6_Staff_fm.destroy)
            y6_close_btn.place(x=570, y=10)

            y6_lb = tk.Label(y6_Staff_fm, text='YEAR 6 – KEY STAGE 2', font=('Bold', 10), bg='yellow')
            y6_lb.place(x=10, y=10)

            y6_eng_link = tk.Button(y6_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_english)
            y6_eng_link.place(x=30, y=60)

            y6_math_link = tk.Button(y6_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_maths)
            y6_math_link.place(x=30, y=100)

            y6_sci_link = tk.Button(y6_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_science)
            y6_sci_link.place(x=30, y=140)

            y6_relig_link = tk.Button(y6_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_religious_education)
            y6_relig_link.place(x=30, y=180)

            y6_RSHE_link = tk.Button(y6_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_RSHE)
            y6_RSHE_link.place(x=30, y=220)

            y6_physical_edu_link = tk.Button(y6_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_religious_education)
            y6_physical_edu_link.place(x=30, y=260)

            y6_music_link = tk.Button(y6_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_music)
            y6_music_link.place(x=30, y=300)

            y6_history_link = tk.Button(y6_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_history)
            y6_history_link.place(x=30, y=340)

            y6_computing_link = tk.Button(y6_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_computing)
            y6_computing_link.place(x=30, y=380)

            y6_design_technology_link = tk.Button(y6_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_design_technology)
            y6_design_technology_link.place(x=30, y=420)

            y6_art_link = tk.Button(y6_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_art_desgin)
            y6_art_link.place(x=30, y=460)

            y6_geography_link = tk.Button(y6_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_geography)
            y6_geography_link.place(x=30, y=500)

            y6_cooking_nutrition_link = tk.Button(y6_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_cooking_nutrition)
            y6_cooking_nutrition_link.place(x=30, y=540)

            y6_spanish_link = tk.Button(y6_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_spanish)
            y6_spanish_link.place(x=30, y=580)

            y6_french_link = tk.Button(y6_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_french)
            y6_french_link.place(x=200, y=60)

            y6_financial_education_link = tk.Button(y6_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y6_financial_education)
            y6_financial_education_link.place(x=200, y=100)


        def y7_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_drama():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/drama-secondary-ks3-l/units?year=year-7&learning-theme=all"
            )

        def y7_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_art_desgin():
            webbrowser.open( 
                " https://www.thenational.academy/teachers/programmes/art-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_citizenship():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_german():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/german-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_latin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/latin-secondary-ks3-l/units?year=year-7&learning-theme=all"
            )

        def y7_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-secondary-ks3/units?year=year-7&learning-theme=all"
            )

        def y7_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-secondary-ks3/units?year=year-7&learning-theme=all"
            )


        def y7_staff():
            y7_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y7_Staff_fm.place(x=5, y=5, width=630, height=630)

            y7_close_btn = tk.Button(y7_Staff_fm, text="❌", bg="red", command=y7_Staff_fm.destroy)
            y7_close_btn.place(x=570, y=10)

            y7_lb = tk.Label(y7_Staff_fm, text='YEAR 7 – KEY STAGE 3', font=('Bold', 20), bg='yellow')
            y7_lb.place(x=10, y=10)

            y7_eng_link = tk.Button(y7_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_english)
            y7_eng_link.place(x=30, y=60)

            y7_math_link = tk.Button(y7_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_maths)
            y7_math_link.place(x=30, y=100)

            y7_sci_link = tk.Button(y7_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_science)
            y7_sci_link.place(x=30, y=140)

            y7_relig_link = tk.Button(y7_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_religious_education)
            y7_relig_link.place(x=30, y=180)

            y7_RSHE_link = tk.Button(y7_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_RSHE)
            y7_RSHE_link.place(x=30, y=220)

            y7_physical_edu_link = tk.Button(y7_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_religious_education)
            y7_physical_edu_link.place(x=30, y=260)

            y7_music_link = tk.Button(y7_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_music)
            y7_music_link.place(x=30, y=300)

            y7_history_link = tk.Button(y7_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_history)
            y7_history_link.place(x=30, y=340)

            y7_computing_link = tk.Button(y7_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_computing)
            y7_computing_link.place(x=30, y=380)

            y7_design_technology_link = tk.Button(y7_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_design_technology)
            y7_design_technology_link.place(x=30, y=420)

            y7_art_link = tk.Button(y7_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_art_desgin)
            y7_art_link.place(x=30, y=460)

            y7_geography_link = tk.Button(y7_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_geography)
            y7_geography_link.place(x=30, y=500)

            y7_cooking_nutrition_link = tk.Button(y7_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_cooking_nutrition)
            y7_cooking_nutrition_link.place(x=30, y=540)

            y7_spanish_link = tk.Button(y7_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_spanish)
            y7_spanish_link.place(x=30, y=580)

            y7_french_link = tk.Button(y7_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_french)
            y7_french_link.place(x=200, y=60)

            y7_latin_link = tk.Button(y7_Staff_fm, text='Latin', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_french)
            y7_latin_link.place(x=200, y=100)

            y7_financial_education_link = tk.Button(y7_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y7_financial_education)
            y7_financial_education_link.place(x=200, y=140)

        def y8_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_drama():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/drama-secondary-ks3-l/units?year=year-8&learning-theme=all"
            )

        def y8_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_art_desgin():
            webbrowser.open( 
                " https://www.thenational.academy/teachers/programmes/art-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_citizenship():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_german():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/german-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_latin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/latin-secondary-ks3-l/units?year=year-8&learning-theme=all"
            )

        def y8_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-secondary-ks3/units?year=year-8&learning-theme=all"
            )

        def y8_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-secondary-ks3/units?year=year-8&learning-theme=all"
            )


        def y8_staff():
            y8_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y8_Staff_fm.place(x=5, y=5, width=630, height=630)

            y8_close_btn = tk.Button(y8_Staff_fm, text="❌", bg="red", command=y8_Staff_fm.destroy)
            y8_close_btn.place(x=570, y=10)

            y8_lb = tk.Label(y8_Staff_fm, text='YEAR 7 – KEY STAGE 3', font=('Bold', 18), bg='yellow')
            y8_lb.place(x=10, y=10)

            y8_eng_link = tk.Button(y8_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_english)
            y8_eng_link.place(x=30, y=60)

            y8_math_link = tk.Button(y8_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_maths)
            y8_math_link.place(x=30, y=100)

            y8_sci_link = tk.Button(y8_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_science)
            y8_sci_link.place(x=30, y=140)

            y8_relig_link = tk.Button(y8_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_religious_education)
            y8_relig_link.place(x=30, y=180)

            y8_RSHE_link = tk.Button(y8_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_RSHE)
            y8_RSHE_link.place(x=30, y=220)

            y8_physical_edu_link = tk.Button(y8_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_religious_education)
            y8_physical_edu_link.place(x=30, y=260)

            y8_music_link = tk.Button(y8_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_music)
            y8_music_link.place(x=30, y=300)

            y8_history_link = tk.Button(y8_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_history)
            y8_history_link.place(x=30, y=340)

            y8_computing_link = tk.Button(y8_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_computing)
            y8_computing_link.place(x=30, y=380)

            y8_design_technology_link = tk.Button(y8_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_design_technology)
            y8_design_technology_link.place(x=30, y=420)

            y8_art_link = tk.Button(y8_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_art_desgin)
            y8_art_link.place(x=30, y=460)

            y8_geography_link = tk.Button(y8_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_geography)
            y8_geography_link.place(x=30, y=500)

            y8_cooking_nutrition_link = tk.Button(y8_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_cooking_nutrition)
            y8_cooking_nutrition_link.place(x=30, y=540)

            y8_spanish_link = tk.Button(y8_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_spanish)
            y8_spanish_link.place(x=30, y=580)

            y8_french_link = tk.Button(y8_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_french)
            y8_french_link.place(x=200, y=60)

            y8_latin_link = tk.Button(y8_Staff_fm, text='Latin', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_french)
            y8_latin_link.place(x=200, y=100)

            y8_financial_education_link = tk.Button(y8_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y8_financial_education)
            y8_financial_education_link.place(x=200, y=140)

        def y9_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/english-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_drama():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/drama-secondary-ks3-l/units?year=year-9&learning-theme=all"
            )

        def y9_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/maths-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_science():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/science-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/spanish-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/religious-education-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_physical_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/music-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/geography-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/french-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/history-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_computing():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_art_desgin():
            webbrowser.open( 
                " https://www.thenational.academy/teachers/programmes/art-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_citizenship():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_german():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/german-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_latin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/latin-secondary-ks3-l/units?year=year-9&learning-theme=all"
            )

        def y9_cooking_nutrition():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/cooking-nutrition-secondary-ks3/units?year=year-9&learning-theme=all"
            )

        def y9_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-secondary-ks3/units?year=year-9&learning-theme=all"
            )


        def y9_staff():
            y9_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y9_Staff_fm.place(x=5, y=5, width=630, height=630)

            y9_close_btn = tk.Button(y9_Staff_fm, text="❌", bg="red", command=y9_Staff_fm.destroy)
            y9_close_btn.place(x=570, y=10)

            y9_lb = tk.Label(y9_Staff_fm, text='YEAR 9 – KEY STAGE 3', font=('Bold', 18), bg='yellow')
            y9_lb.place(x=10, y=10)

            y9_eng_link = tk.Button(y9_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_english)
            y9_eng_link.place(x=30, y=60)

            y9_math_link = tk.Button(y9_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_maths)
            y9_math_link.place(x=30, y=100)

            y9_sci_link = tk.Button(y9_Staff_fm, text='Science', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_science)
            y9_sci_link.place(x=30, y=140)

            y9_relig_link = tk.Button(y9_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_religious_education)
            y9_relig_link.place(x=30, y=180)

            y9_RSHE_link = tk.Button(y9_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_RSHE)
            y9_RSHE_link.place(x=30, y=220)

            y9_physical_edu_link = tk.Button(y9_Staff_fm, text='Physical Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_religious_education)
            y9_physical_edu_link.place(x=30, y=260)

            y9_music_link = tk.Button(y9_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_music)
            y9_music_link.place(x=30, y=300)

            y9_history_link = tk.Button(y9_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_history)
            y9_history_link.place(x=30, y=340)

            y9_computing_link = tk.Button(y9_Staff_fm, text='computing', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_computing)
            y9_computing_link.place(x=30, y=380)

            y9_design_technology_link = tk.Button(y9_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_design_technology)
            y9_design_technology_link.place(x=30, y=420)

            y9_art_link = tk.Button(y9_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_art_desgin)
            y9_art_link.place(x=30, y=460)

            y9_geography_link = tk.Button(y9_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_geography)
            y9_geography_link.place(x=30, y=500)

            y9_cooking_nutrition_link = tk.Button(y9_Staff_fm, text='Cooking and Nutrition', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_cooking_nutrition)
            y9_cooking_nutrition_link.place(x=30, y=540)

            y9_spanish_link = tk.Button(y9_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_spanish)
            y9_spanish_link.place(x=30, y=580)

            y9_french_link = tk.Button(y9_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_french)
            y9_french_link.place(x=200, y=60)

            y9_latin_link = tk.Button(y9_Staff_fm, text='Latin', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_latin)
            y9_latin_link.place(x=200, y=100)

            y9_financial_education_link = tk.Button(y9_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y9_financial_education)
            y9_financial_education_link.place(x=200, y=140)

        def y10_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/english/programmes"
            )

        def y10_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/maths/programmes"
            )

        def y10_science_bio():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/biology/programmes"
            )

        def y10_science_chem():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/chemistry/programmes"
            )

        def y10_science_physics():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/physics/programmes"
            )

        def y10_science_combined():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/combined-science/programmes"
            )

        def y10_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/spanish/programmes"
            )

        def y10_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/religious-education/programmes"
            )

        def y10_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-secondary-ks4/units?year=year-10&learning-theme=all"
            )

        def y10_physical_education_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-secondary-ks4-core/units"
            )

        def y10_physical_education_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/physical-education/programmes"
            )

        def y10_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/music/programmes"
            )

        def y10_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/geography/programmes"
            )

        def y10_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/french/programmes"
            )

        def y10_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/history/programmes"
            )

        def y10_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-secondary-ks4/units?year=year-10&learning-theme=all"
            )

        def y10_computing_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-secondary-ks4-core/units?year=year-10&learning-theme=all"
            )

        def y10_computing_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/computing/programmes"
            )

        def y10_art_desgin():
            webbrowser.open( 
                "https://www.thenational.academy/teachers/programmes/art-secondary-ks4/units?year=year-10&learning-theme=all"
            )

        def y10_citizenship_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks4-core/units?year=year-10&learning-theme=all"
            )

        def y10_citizenship_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks4-gcse/units?year=year-10&learning-theme=all"
            )

        def y10_german():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/german/programmes"
            )

        def y10_latin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/latin-secondary-ks4-l/units"
            )

        def y10_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-secondary-ks4/units?year=year-10&learning-theme=all"
            )


        def y10_staff():
            y10_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y10_Staff_fm.place(x=5, y=5, width=630, height=630)

            y10_close_btn = tk.Button(y10_Staff_fm, text="❌", bg="red", command=y10_Staff_fm.destroy)
            y10_close_btn.place(x=570, y=10)

            y10_lb = tk.Label(y10_Staff_fm, text='YEAR 10 – KEY STAGE 4', font=('Bold', 18), bg='yellow')
            y10_lb.place(x=10, y=10)

            y10_eng_link = tk.Button(y10_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_english)
            y10_eng_link.place(x=30, y=60)

            y10_math_link = tk.Button(y10_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_maths)
            y10_math_link.place(x=30, y=100)

            y10_sci_bio_link = tk.Button(y10_Staff_fm, text='Science-biology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_science_bio)
            y10_sci_bio_link.place(x=30, y=140)

            y10_sci_chem_link = tk.Button(y10_Staff_fm, text='Science-chemistry', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_science_chem)
            y10_sci_chem_link.place(x=30, y=180)

            y10_sci_physics_link = tk.Button(y10_Staff_fm, text='Science-physics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_science_physics)
            y10_sci_physics_link.place(x=30, y=220)

            y10_sci_combined_link = tk.Button(y10_Staff_fm, text='Science-combined', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_science_combined)
            y10_sci_combined_link.place(x=30, y=260)

            y10_relig_link = tk.Button(y10_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_religious_education)
            y10_relig_link.place(x=30, y=300)

            y10_RSHE_link = tk.Button(y10_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_RSHE)
            y10_RSHE_link.place(x=30, y=340)

            y10_physical_edu_core_link = tk.Button(y10_Staff_fm, text='Physical Education core', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_physical_education_core)
            y10_physical_edu_core_link.place(x=30, y=380)

            y10_physical_edu_gcse_link = tk.Button(y10_Staff_fm, text='Physical Education GCSE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_physical_education_gcse)
            y10_physical_edu_gcse_link.place(x=30, y=420)

            y10_music_link = tk.Button(y10_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_music)
            y10_music_link.place(x=30, y=460)

            y10_history_link = tk.Button(y10_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_history)
            y10_history_link.place(x=30, y=500)

            y10_computing_core_link = tk.Button(y10_Staff_fm, text='computing core', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_computing_core)
            y10_computing_core_link.place(x=30, y=540)

            y10_computing_gcse_link = tk.Button(y10_Staff_fm, text='computing GCSE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_computing_gcse)
            y10_computing_gcse_link.place(x=30, y=580)

            y10_design_technology_link = tk.Button(y10_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_design_technology)
            y10_design_technology_link.place(x=300, y=60)

            y10_art_link = tk.Button(y10_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_art_desgin)
            y10_art_link.place(x=300, y=100)

            y10_geography_link = tk.Button(y10_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_geography)
            y10_geography_link.place(x=300, y=140)

            y10_spanish_link = tk.Button(y10_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_spanish)
            y10_spanish_link.place(x=300, y=180)

            y10_french_link = tk.Button(y10_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_french)
            y10_french_link.place(x=300, y=220)

            y10_latin_link = tk.Button(y10_Staff_fm, text='Latin', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_latin)
            y10_latin_link.place(x=300, y=260)

            y10_financial_education_link = tk.Button(y10_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_financial_education)
            y10_financial_education_link.place(x=300, y=300)

            y10_citizenship_core_link = tk.Button(y10_Staff_fm, text='Citizenship Core ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_citizenship_core)
            y10_citizenship_core_link.place(x=300, y=340)

            y10_citizenship_gcse_link = tk.Button(y10_Staff_fm, text='Citizenship GCSE ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y10_citizenship_core)
            y10_citizenship_gcse_link.place(x=300, y=380)

        def y11_english():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/english/programmes"
            )

        def y11_maths():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/maths/programmes"
            )

        def y11_science_bio():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/biology/programmes"
            )

        def y11_science_chem():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/chemistry/programmes"
            )

        def y11_science_physics():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/physics/programmes"
            )

        def y11_science_combined():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/combined-science/programmes"
            )

        def y11_spanish():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/spanish/programmes"
            )

        def y11_religious_education():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/religious-education/programmes"
            )

        def y11_RSHE():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/rshe-pshe-secondary-ks4/units?year=year-11&learning-theme=all"
            )

        def y11_physical_education_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/physical-education-secondary-ks4-core/units"
            )

        def y11_physical_education_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/physical-education/programmes"
            )

        def y11_music():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/music/programmes"
            )

        def y11_geography():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/geography/programmes"
            )

        def y11_french():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/french/programmes"
            )

        def y11_history():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/history/programmes"
            )

        def y11_design_technology():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/design-technology-secondary-ks4/units?year=year-11&learning-theme=all"
            )

        def y11_computing_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/computing-secondary-ks4-core/units?year=year-11&learning-theme=all"
            )

        def y11_computing_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/computing/programmes"
            )

        def y11_art_desgin():
            webbrowser.open( 
                "https://www.thenational.academy/teachers/programmes/art-secondary-ks4/units?year=year-11&learning-theme=all"
            )

        def y11_citizenship_core():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks4-core/units?year=year-11&learning-theme=all"
            )

        def y11_citizenship_gcse():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/citizenship-secondary-ks4-gcse/units?year=year-11&learning-theme=all"
            )

        def y11_german():
            webbrowser.open(
                "https://www.thenational.academy/teachers/key-stages/ks4/subjects/german/programmes"
            )

        def y11_latin():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/latin-secondary-ks4-l/units"
            )

        def y11_financial_education ():
            webbrowser.open(
                "https://www.thenational.academy/teachers/programmes/financial-education-secondary-ks4/units?year=year-11&learning-theme=all"
            )


        def y11_staff():
            y11_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y11_Staff_fm.place(x=5, y=5, width=630, height=630)

            y11_close_btn = tk.Button(y11_Staff_fm, text="❌", bg="red", command=y11_Staff_fm.destroy)
            y11_close_btn.place(x=570, y=10)

            y11_lb = tk.Label(y11_Staff_fm, text='YEAR 11 – KEY STAGE 4', font=('Bold', 18), bg='yellow')
            y11_lb.place(x=10, y=10)

            y11_eng_link = tk.Button(y11_Staff_fm, text='English', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_english)
            y11_eng_link.place(x=30, y=60)

            y11_math_link = tk.Button(y11_Staff_fm, text='Mathematics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_maths)
            y11_math_link.place(x=30, y=100)

            y11_sci_bio_link = tk.Button(y11_Staff_fm, text='Science-biology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_science_bio)
            y11_sci_bio_link.place(x=30, y=140)

            y11_sci_chem_link = tk.Button(y11_Staff_fm, text='Science-chemistry', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_science_chem)
            y11_sci_chem_link.place(x=30, y=180)

            y11_sci_physics_link = tk.Button(y11_Staff_fm, text='Science-physics', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_science_physics)
            y11_sci_physics_link.place(x=30, y=220)

            y11_sci_combined_link = tk.Button(y11_Staff_fm, text='Science-combined', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_science_combined)
            y11_sci_combined_link.place(x=30, y=260)

            y11_relig_link = tk.Button(y11_Staff_fm, text='Religious Education', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_religious_education)
            y11_relig_link.place(x=30, y=300)

            y11_RSHE_link = tk.Button(y11_Staff_fm, text='RSHE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_RSHE)
            y11_RSHE_link.place(x=30, y=340)

            y11_physical_edu_core_link = tk.Button(y11_Staff_fm, text='Physical Education core', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_physical_education_core)
            y11_physical_edu_core_link.place(x=30, y=380)

            y11_physical_edu_gcse_link = tk.Button(y11_Staff_fm, text='Physical Education GCSE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_physical_education_gcse)
            y11_physical_edu_gcse_link.place(x=30, y=420)

            y11_music_link = tk.Button(y11_Staff_fm, text='Music', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_music)
            y11_music_link.place(x=30, y=460)

            y11_history_link = tk.Button(y11_Staff_fm, text='History', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_history)
            y11_history_link.place(x=30, y=500)

            y11_computing_core_link = tk.Button(y11_Staff_fm, text='computing core', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_computing_core)
            y11_computing_core_link.place(x=30, y=540)

            y11_computing_gcse_link = tk.Button(y11_Staff_fm, text='computing GCSE', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_computing_gcse)
            y11_computing_gcse_link.place(x=30, y=580)

            y11_design_technology_link = tk.Button(y11_Staff_fm, text='Design and Technology', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_design_technology)
            y11_design_technology_link.place(x=300, y=60)

            y11_art_link = tk.Button(y11_Staff_fm, text='Art', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_art_desgin)
            y11_art_link.place(x=300, y=100)

            y11_geography_link = tk.Button(y11_Staff_fm, text='Geography', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_geography)
            y11_geography_link.place(x=300, y=140)

            y11_spanish_link = tk.Button(y11_Staff_fm, text='Spanish', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_spanish)
            y11_spanish_link.place(x=300, y=180)

            y11_french_link = tk.Button(y11_Staff_fm, text='French', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_french)
            y11_french_link.place(x=300, y=220)

            y11_latin_link = tk.Button(y11_Staff_fm, text='Latin', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_latin)
            y11_latin_link.place(x=300, y=260)

            y11_financial_education_link = tk.Button(y11_Staff_fm, text='Financial and Education ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_financial_education)
            y11_financial_education_link.place(x=300, y=300)

            y11_citizenship_core_link = tk.Button(y11_Staff_fm, text='Citizenship Core ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_citizenship_core)
            y11_citizenship_core_link.place(x=300, y=340)

            y11_citizenship_gcse_link = tk.Button(y11_Staff_fm, text='Citizenship GCSE ', fg="blue", bg="white", cursor="hand2", font=('Arial', 12, 'underline'), anchor='w', command=y11_citizenship_core)
            y11_citizenship_gcse_link.place(x=300, y=380)

        
        def open_vocab_y12_y13_pdf():
            pdf_path = os.path.abspath("RBS.doc/2023-24-Year-12-and-13-Curriculum-Booklet.pdf")
            webbrowser.open(pdf_path)

        def y12_staff():
            y12_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y12_Staff_fm.place(x=5, y=5, width=630, height=630)

            y12_close_btn = tk.Button(y12_Staff_fm, text="❌", bg="red", command=y12_Staff_fm.destroy)
            y12_close_btn.place(x=570, y=10)

            y12_lb = tk.Label(y12_Staff_fm, text='YEAR 12 – KEY STAGE 5', font=('Bold', 18), bg='yellow')
            y12_lb.place(x=10, y=10)

            y12_Curriculum_Booklet_link = tk.Button(y12_Staff_fm, text='Curriculum-Booklet', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w', command=open_vocab_y12_y13_pdf)
            y12_Curriculum_Booklet_link.place(x=30, y=60)

        def y13_staff():
            y13_Staff_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            y13_Staff_fm.place(x=5, y=5, width=630, height=630)

            y13_close_btn = tk.Button(y13_Staff_fm, text="❌", bg="red", command=y13_Staff_fm.destroy)
            y13_close_btn.place(x=570, y=10)

            y13_lb = tk.Label(y13_Staff_fm, text='YEAR 13 – KEY STAGE 5', font=('Bold', 18), bg='yellow')
            y13_lb.place(x=10, y=10)

            y13_Curriculum_Booklet_link = tk.Button(y13_Staff_fm, text='Curriculum-Booklet', fg="blue", bg="white", cursor="hand2", font=('Arial', 15, 'underline'), anchor='w', command=open_vocab_y12_y13_pdf)
            y13_Curriculum_Booklet_link.place(x=30, y=60)

        
        # ASSIGNMENTS
        def upload_assignment(year, subject, role):
            path = filedialog.askopenfilename(
                title="Select Assignment File",
                filetypes=[
                    ("All Files", "*.*"),
                    ("PDF Files", "*.pdf"),
                    ("Word Files", "*.docx"),
                    ("Images", "*.png *.jpg *.jpeg")
                ]
            )
            if not path:
                return

            dest_dir = os.path.join("assignments", year, subject)

            os.makedirs(dest_dir, exist_ok=True)

            filename = os.path.basename(path)
            dest_path = os.path.join(dest_dir, filename)

            shutil.copy(path, dest_path)

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute("""
            INSERT INTO assignments (
                year, subject, teacher_role, assignment_name, file_path, uploaded_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                year,
                subject,
                role,
                filename,
                dest_path,
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ))
            connection.commit()
            connection.close()

            message_box("Assignment sucessfully\nuploaded and saved")

        def open_text_assignment_frame(assignments_fm, year, subject, role):
            text_fm = tk.Frame(assignments_fm, bg="white", highlightbackground="darkblue", highlightthickness=4)
            text_fm.place(x=10, y=10, width=580, height=580)

            text_lb = tk.Label(text_fm, text="Text in Assignments", font=("Comic Sans MS", 20, "bold"), bg="black", fg="white")
            text_lb.place(x=10, y=10)

            text_close = tk.Button(text_fm, text="❌", bg="red", fg="white", command=text_fm.destroy)
            text_close.place(x=500, y=10)

            info_text_lb = tk.Label(text_fm, text="Enter the assignment text below:", font=("Comic Sans MS", 14), bg="white", fg="black")
            info_text_lb.place(x=10, y=60)

            text_box = tk.Text(text_fm, font=("Comic Sans MS", 13), highlightbackground="black", highlightthickness=3)
            text_box.place(x=10, y=100, width=400, height=400)

            def save_text_assignment():
                content = text_box.get("1.0", "end-1c").strip()
                if not content:
                    message_box("Assignment text box\ncannot be sent empty")
                    return

                connection = sqlite3.connect("teachers.db")
                cursor = connection.cursor()

                cursor.execute("""
                INSERT INTO assignments (
                    year, subject, teacher_role, assignment_name, file_path, uploaded_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    year,
                    subject,
                    role,
                    "Text Assignment",
                    content, 
                    datetime.now().strftime("%Y-%m-%d %H:%M")
                ))

                connection.commit()
                connection.close()

                message_box("Text assignment saved successfully")
                text_fm.destroy()

            save_btn = tk.Button(text_fm, text="SAVE ASSIGNMENT", bg="green", fg="white", font=("Comic Sans MS", 14, "bold"), command=save_text_assignment)
            save_btn.place(x=180, y=480, width=220)

        def upload_assignment_picture(year, subject, role):
            path = filedialog.askopenfilename(
                title="Select Assignment Image",
                filetypes=[
                    ("Image Files", "*.png *.jpg *.jpeg")
                ]
            )
            if not path:
                return

            dest_dir = os.path.join("assignments", year, subject, "images")
            os.makedirs(dest_dir, exist_ok=True)

            filename = os.path.basename(path)
            dest_path = os.path.join(dest_dir, filename)

            shutil.copy(path, dest_path)

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO assignments (
                    year, subject, teacher_role, assignment_name, file_path, uploaded_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                year,
                subject,
                role,
                "Image Assignment",
                dest_path,
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ))

            connection.commit()
            connection.close()

            message_box("Assignment image\nuploaded successfully")
        
        #sending answers
        def send_answer_frame(parent, year, subject, assignment_id):
            send_fm = tk.Frame(parent, bg="white", highlightbackground="black", highlightthickness=4)
            send_fm.place(x=40, y=40, width=500, height=500)
            
            send_answer_lb = tk.Label(send_fm, text="Send Answer", font=("Comic Sans MS", 18, "bold"), bg="green", fg="white")
            send_answer_lb.place(x=10, y=10)

            send_close_btn = tk.Button(send_fm, text="❌", bg="red", fg="white", command=send_fm.destroy)
            send_close_btn.place(x=450, y=10)

            text_answer_section = tk.Label(send_fm, text="Text Answer", bg="white")
            text_answer_section.place(x=10, y=60)

            text_box = tk.Text(send_fm, wrap="word", font=("Comic Sans MS", 12), highlightbackground="limegreen", highlightthickness=2)
            text_box.place(x=10, y=90, width=480, height=120)
            
            def save_text_answer():
                content = text_box.get("1.0", "end-1c")
                if not content:
                    message_box("Fill in the text box before submitting.")
                    return
                save_answer(year, subject, assignment_id, "text", content)
                send_fm.destroy()

            send_text_ans_btn = tk.Button(send_fm, text="Send Text Answer", bg="blue", fg="white", command=save_text_answer)
            send_text_ans_btn.place(x=10, y=220)

            def upload_image_answer():
                path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
                if not path:
                    message_box("Select an image to upload.")
                    return
 
                save_answer(year, subject, assignment_id, "image", path)
                message_box("Image answer uploaded successfully!")
                send_fm.destroy()

            upload_ans_img_btn = tk.Button(send_fm, text="Upload Image Answer", bg="darkblue", fg="white", command=upload_image_answer)
            upload_ans_img_btn.place(x=10, y=270)

            def upload_file_answer():
                path = filedialog.askopenfilename()
                if not path:
                    message_box("Select a file to upload.")
                    return
                save_answer(year, subject, assignment_id, "file", path)
                send_fm.destroy()

            upload_files_ans_btn = tk.Button(send_fm, text="Upload File Answer", bg="purple", fg="white", command=upload_file_answer)
            upload_files_ans_btn.place(x=10, y=320)

        # This function saves the answer to the database
        def open_upload_answers_frame(parent, year, subject):
            answers_fm = tk.Frame(parent, bg="white", highlightbackground="black", highlightthickness=4)
            answers_fm.place(x=10, y=10, width=580, height=580)

            upload_lb = tk.Label(answers_fm, text="Upload Answers", font=("Comic Sans MS", 20, "bold"), bg="limegreen", fg="white")
            upload_lb.place(x=10, y=10)

            upload_close_btn = tk.Button(answers_fm, text="❌", bg="red", fg="white", command=answers_fm.destroy)
            upload_close_btn.place(x=520, y=10)

            canvas = tk.Canvas(answers_fm, bg="white", highlightthickness=0)
            canvas.place(x=10, y=60, width=540, height=400)

            scrollbar = tk.Scrollbar(answers_fm, orient="vertical", command=canvas.yview)
            scrollbar.place(x=550, y=60, height=400)

            canvas.configure(yscrollcommand=scrollbar.set)

            scroll_frame = tk.Frame(canvas, bg="white")
            canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

            scroll_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )

            year_db = year.strip().lower()
            subject_db = subject.strip().lower()

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()
            cursor.execute("""
                SELECT id, assignment_name
                FROM assignments
                WHERE LOWER(year)=? AND LOWER(subject)=?
            """, (year_db, subject_db))
            assignments = cursor.fetchall()
            connection.close()


            row = 0
            for assignment_id, name in assignments:
                tk.Label(scroll_frame, text=name, font=("Comic Sans MS", 14, "bold"), bg="white").grid(row=row, column=0, sticky="w")

                send_ans_btn = tk.Button(scroll_frame, text="Send Answers", bg="green", fg="white", font=("Comic Sans MS", 12, "bold"), command=lambda aid=assignment_id: send_answer_frame(answers_fm, year, subject, aid))
                send_ans_btn.grid(row=row, column=2)

                row += 1

        # This function opens the assignments frame where teachers can upload assignments and students can view them
        def open_assignments_frame(setup_fm, year, subject, role):

            assignments_fm = tk.Frame(setup_fm, bg="white", highlightbackground="black", highlightthickness=4)
            assignments_fm.place(x=10, y=10, width=600, height=600)
            
            assisgnments_lb = tk.Label(assignments_fm, text="Assignments", font=("Comic Sans MS", 20, "bold"), bg="black", fg="white")
            assisgnments_lb.place(x=10, y=10)
            
            assisgnments_close = tk.Button(assignments_fm, text="❌", bg="red", fg="white", command=assignments_fm.destroy)
            assisgnments_close.place(x=540, y=10)

            upload_assignment_btn = tk.Button(assignments_fm, text="Upload Assignment file", bg="darkblue", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: upload_assignment(year, subject, role))
            upload_assignment_btn.place(x=10, y=80)

            text_in_assignments_btn = tk.Button(assignments_fm, text="Text in Assignments", bg="darkblue", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: open_text_assignment_frame(assignments_fm, year, subject, role))
            text_in_assignments_btn.place(x=10, y=140)

            upload_assignment_pic_btn = tk.Button(assignments_fm, text="Upload Assignment picture", bg="darkblue", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: upload_assignment_picture(year, subject, role))
            upload_assignment_pic_btn.place(x=10, y=200)

            upload_answers_btn = tk.Button(assignments_fm, text="Upload Answers", bg="darkblue", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: open_upload_answers_frame(assignments_fm, year, subject))
            upload_answers_btn.place(x=10, y=260)


        def ask_reason(title, label_text, callback):
            
            reason_fm = tk.Frame(root, bg="white", highlightbackground="blue", highlightthickness=4)
            reason_fm.place(x=200, y=200, width=400, height=200)
            
            title_lb = tk.Label(reason_fm, text=title, font=("Comic Sans MS", 16, "bold"), bg="blue", fg="white")
            title_lb.place(x=0, y=0, width=400)

            reason_label = tk.Label(reason_fm, text=label_text, font=("Comic Sans MS", 12), bg="white")
            reason_label.place(x=20, y=50)

            reason_ent = tk.Entry(reason_fm, font=("Comic Sans MS", 12), highlightbackground="black", highlightthickness=4)
            reason_ent.place(x=20, y=80, width=360)
            
            def submit():
                text = reason_ent.get().strip()
                if text:
                    reason_fm.destroy()
                    callback(text)
            
            def cancel():
                reason_fm.destroy()
                
            save_btn = tk.Button(reason_fm, text="Save", bg="limegreen", font=("Comic Sans MS", 12), command=submit)
            save_btn.place(x=80, y=140, width=100)

            cancel_btn = tk.Button(reason_fm, text="Cancel", bg="red", fg="white", font=("Comic Sans MS", 12), command=cancel)
            cancel_btn.place(x=220, y=140, width=100)
        
        # This function allows staff to mark attendance for students in a specific year group
        def staff_mark_attendance(year):
            year = year.lower().replace(" ", "") 
            students = get_students_by_year(year)
            print("CLEAN YEAR:", year)
            print("STUDENTS FOUND:", students)
            attendance_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            attendance_fm.place(x=5, y=5, width=620, height=620)

            close_btn = tk.Button(attendance_fm, text="❌", bg="yellow", command=attendance_fm.destroy)
            close_btn.place(x=570, y=10)

            attendance_title = tk.Label(attendance_fm, text="MARK ATTENDANCE (STAFF)", font=("Bold", 18), bg="white")
            attendance_title.place(x=120, y=20)
            
            table = ttk.Treeview(attendance_fm, columns=("Name", "Present", "Late", "Auth", "Unauth"), show="headings", height=15)
            
            table.heading("Name", text="Student Name")
            table.heading("Present", text="Present ✔")
            table.heading("Late", text="Late ⏰")
            table.heading("Auth", text="Auth Absence 📝")
            table.heading("Unauth", text="Unauthorised ❌")

            table.column("Name", width=200)
            table.column("Present", width=80)
            table.column("Late", width=70)
            table.column("Auth", width=120)
            table.column("Unauth", width=120)

            table.place(x=10, y=80)

            students = get_students_by_year(year)  
            
            for student in students:
                student_id, name, _ = student
                table.insert("", "end", iid=student_id, values=(name, "", "", "", ""))
                
            def mark_status(status):
                selected = table.focus()
                if not selected:
                    message_box("Select a student first!")
                    return
                extra = ""

                present_symbol = ""
                late_symbol = ""
                auth_symbol = ""
                unauth_symbol = ""

                if status == "late":
                    extra = simpledialog.askstring("Late", "Enter minutes late:")
                    late_symbol = "L"
                    
                if status == "authorised_absent":
                    extra = simpledialog.askstring("Authorised Absence", "Enter reason:")
                    auth_symbol = "✔"

                elif status == "present":
                    present_symbol = "P"

                elif status == "unauthorised_absent":
                    unauth_symbol = "✘"
                
                save_attendance(selected, status, extra)
                
                current_values = table.item(selected)["values"]
                student_name = current_values[0]

                table.item(selected, values=(student_name, present_symbol, late_symbol, auth_symbol, unauth_symbol))

                    
                message_box(f"{status} recorded for student")

            btn_present = tk.Button(attendance_fm, text="Present ✔", command=lambda: mark_status("present"), bg="lightgreen", font=("Bold", 12))
            btn_present.place(x=20, y=500, width=130)

            btn_late = tk.Button(attendance_fm, text="Late ⏰", command=lambda: mark_status("late"), bg="orange", font=("Bold", 12))
            btn_late.place(x=170, y=500, width=130)

            btn_auth = tk.Button(attendance_fm, text="Authorised 📝", command=lambda: mark_status("authorised_absent"), bg="skyblue", font=("Bold", 12))
            btn_auth.place(x=320, y=500, width=140)

            btn_unauth = tk.Button(attendance_fm, text="Unauthorised ❌", command=lambda: mark_status("unauthorised_absent"), bg="red", fg="white", font=("Bold", 12))
            btn_unauth.place(x=480, y=500, width=130)

        # This function allows staff to view punctuality records for students in a specific year group
        def open_see_stud_punctuality_frame(setup_fm):
            see_stud_punctuality_fm = tk.Frame(setup_fm, bg="white", highlightbackground="blue", highlightthickness=4)
            see_stud_punctuality_fm.place(x=10, y=10, width=600, height=600)

            see_stud_punctuality_lb = tk.Label(see_stud_punctuality_fm, text="See Student Punctuality", font=("Comic Sans MS", 18, "bold"), bg="blue", fg="white")
            see_stud_punctuality_lb.place(x=10, y=10)

            see_stud_punctuality_close = tk.Button(see_stud_punctuality_fm, text="❌", bg="red", fg="white", command=see_stud_punctuality_fm.destroy)
            see_stud_punctuality_close.place(x=540, y=10)

            canvas = tk.Canvas(see_stud_punctuality_fm, bg="white")
            scrollbar = tk.Scrollbar(see_stud_punctuality_fm, orient="vertical", command=canvas.yview)

            canvas.place(x=10, y=60, width=560, height=520)
            scrollbar.place(x=570, y=60, height=520)
            canvas.configure(yscrollcommand=scrollbar.set)

            scroll_fm = tk.Frame(canvas, bg="white", width=560)
            canvas.create_window(0, 0, anchor="nw", window=scroll_fm)

            scroll_fm.configure(height=1000)

            records = get_student_punctuality()

            y = 10
            if not records:
                no_late_comers = tk.Label(scroll_fm, text="No students have been marked late 🎉", font=("Comic Sans MS", 14, "bold"), bg="white", fg="green")
                no_late_comers.place(x=50, y=50)

            else:
                for student_id, late_count, total_minutes in records:
                    avg = total_minutes // late_count if late_count else 0

                    punctuality_message = (
                               f"(ID: {student_id}) has been marked late {late_count} time(s).\n"
                               f"Total minutes late: {total_minutes} minutes.\n"
                               f"Average lateness: {avg} minutes per day."
                            )
                    
                    if total_minutes <= 25:
                        border_colour = "gold"
                    elif total_minutes <= 40:
                        border_colour = "orange"
                    else:
                        border_colour = "red"

                    punctuality_card = tk.Frame(scroll_fm, bg=border_colour, highlightbackground='black', highlightthickness=3)
                    punctuality_card.place(x=10, y=y, width=520, height=110)

                    msg_label = tk.Label( punctuality_card, text= punctuality_message, font=("Comic Sans MS", 12), bg=border_colour, fg="black", justify="left", wraplength=500)
                    msg_label.place(x=10, y=10, width=500, height=90)

                y += 140

            canvas.update_idletasks()
            canvas.configure(scrollregion=(0, 0, 560, y + 10))

        # This function allows staff to view awards and achievements for students in a specific year group
        def open_stud_awards_frame(setup_fm):
            stud_awards_fm = tk.Frame(setup_fm, bg="white", highlightbackground="fuchsia", highlightthickness=4)
            stud_awards_fm.place(x=10, y=10, width=600, height=600)

            stud_awards_lb = tk.Label(stud_awards_fm, text="See Student Awards", font=("Comic Sans MS", 18, "bold"), bg="fuchsia", fg="darkblue")
            stud_awards_lb.place(x=10, y=10)

            stud_awards_close = tk.Button(stud_awards_fm, text="❌", bg="red", fg="white", command=stud_awards_fm.destroy)
            stud_awards_close.place(x=540, y=10)

            records = get_all_achievements()

            y = 70

            for name, class_year, achievement, reason, date_received, image_data in records:
                card = tk.Frame(stud_awards_fm, bg="black", highlightbackground="cyan", highlightthickness=3)
                card.place(x=10, y=y, width=560, height=120)
                
                try:
                    if image_data and isinstance(image_data, bytes):
                        img = Image.open(BytesIO(image_data)).resize((90, 90))

                    elif image_data and os.path.exists(image_data):
                        img = Image.open(image_data).resize((90, 90))

                    else:
                        img = Image.new("RGB", (90, 90), "gray")

                    photo = ImageTk.PhotoImage(img)

                except Exception as e:
                    print("Image loading error:", e)
                    img = Image.new("RGB", (90, 90), "gray")
                    photo = ImageTk.PhotoImage(img)

                img_lb = tk.Label(card, image=photo, bg="black")
                img_lb.image = photo
                img_lb.place(x=10, y=10)

                card_fm_lb = tk.Label(card, text=name, font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black").place(x=120, y=5)
                achieve_year_lb = tk.Label(card, text=f"Class: {class_year}", fg="white", bg="black").place(x=120, y=30)
                name_of_achievement = tk.Label(card, text=f"Award: {achievement}", fg="yellow", bg="black").place(x=120, y=55)
                reason_achieve_lb = tk.Label(card, text=f"Reason: {reason}", fg="white", bg="black").place(x=120, y=75)
                date_of_achieve = tk.Label(card, text=f"Date: {date_received}", fg="orange", bg="black").place(x=400, y=5)

                y += 140

        # This function allows staff to view feedback and ratings submitted by students for a specific teacher
        def teachers_ratings(teacher_id):
            rating_fm = tk.Frame(pages_fm, bg="white", highlightbackground='black', highlightthickness=3)
            rating_fm.place(x=0, y=0, width=600, height=600)
            rating_fm.lift()
            
            rating_close_btn = tk.Button(rating_fm, text="❌", bg="red", command=rating_fm.destroy)
            rating_close_btn.place(x=550, y=10)

            rating_title = tk.Label(rating_fm, text="Student Feedback & Ratings", font=("Comic Sans MS", 20, "bold"), bg="white", fg="blue")
            rating_title.place(x=10, y=10)

            canvas = tk.Canvas(rating_fm, bg="white", highlightthickness=0)
            canvas.place(x=10, y=70, width=560, height=500)
            scrollbar = tk.Scrollbar(rating_fm, orient="vertical", command=canvas.yview)
            scrollbar.place(x=570, y=70, height=500)
            canvas.configure(yscrollcommand=scrollbar.set)
            scroll_frame = tk.Frame(canvas, bg="white")
            canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

            def update_scrollregion(event=None):
                canvas.configure(scrollregion=canvas.bbox("all"))
            scroll_frame.bind("<Configure>", update_scrollregion)

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute("""
                SELECT student_year, rating, comment
                FROM teacher_ratings
                WHERE teacher_id = ?
            """, (teacher_id,))

            ratings = cursor.fetchall()
            connection.close()

            if not ratings:
                no_ratings = tk.Label(scroll_frame, text="No ratings submitted yet.", font=("Comic Sans MS", 16), fg="red", bg="white")
                no_ratings.place(x=100, y=100)
                return

            card_width = 520
            card_height = 280
            y_position = 20


            for student_year, stars, feedback in ratings:

                rating_card = tk.Frame(scroll_frame, bg="black", highlightbackground="cyan", highlightthickness=3)
                rating_card.place(x=20, y=y_position, width=card_width, height=card_height)

                stud_year = tk.Label(rating_card, text=f"Student: {student_year}", font=("Comic Sans MS", 11, "bold"), bg="black", fg="white")
                stud_year.place(x=10, y=10)

                star_display = "⭐" * stars

                rating_stars = tk.Label(rating_card, text=star_display, font=("Comic Sans MS", 14), bg="black", fg="yellow")
                rating_stars.place(x=10, y=40)

                stud_feedback = tk.Label(rating_card, text=feedback, wraplength=160, justify="left", font=("Comic Sans MS", 10), bg="black", fg="cyan")
                stud_feedback.place(x=10, y=80)

                y_position += card_height + 20

            total_height = y_position + 20
            scroll_frame.config(width=560, height=total_height)
            scroll_frame.update_idletasks()
            canvas.configure(scrollregion=(0, 0, 560, total_height))

        # This function opens the teacher setup frame where teachers can manage assignments, attendance, punctuality, awards, and ratings for their students
        def open_teacher_setup_frame(parent, year, subject, role, teacher_id):
            print("YEAR BEING PASSED:", year)
            students = get_students_by_year(year)
            print("STUDENTS FOUND:", students)

            setup_fm = tk.Frame(parent, bg="white", highlightbackground="yellow", highlightthickness=4)
            setup_fm.place(x=0, y=0, width=620, height=620)

            setup_title = tk.Label(setup_fm, text=f"{year} {subject} – {role} Setup", font=("Comic Sans MS", 20, "bold"), bg="yellow")
            setup_title.place(x=10, y=10)

            close_btn = tk.Button(setup_fm, text="❌", bg="red", command=lambda: (setup_fm.destroy(), show_teacher_profiles(parent, year, subject)))
            close_btn.place(x=580, y=10)

            set_assignments_for_students_btn = tk.Button(setup_fm, text="Set Assignments for Students", bg="cyan", font=("Comic Sans MS", 14, "bold"), command=lambda: messagebox.showinfo("Info", "Feature coming soon!"))
            set_assignments_for_students_btn.place(x=10, y=60)
            set_assignments_for_students_btn.config(command=lambda: open_assignments_frame(setup_fm, year, subject, role))

            mark_attendance_btn = tk.Button(setup_fm, text="Mark Attendance", bg="cyan", font=("Comic Sans MS", 14, "bold"), command=lambda: messagebox.showinfo("Info", "Feature coming soon!"))
            mark_attendance_btn.place(x=10, y=120)
            mark_attendance_btn.config(command=lambda: staff_mark_attendance(year.lower().replace(" ", "")))   

            see_all_students_punctuality_btn = tk.Button(setup_fm, text="See All Students Punctuality", bg="cyan", font=("Comic Sans MS", 14, "bold"), command=lambda: messagebox.showinfo("Info", "Feature coming soon!"))
            see_all_students_punctuality_btn.place(x=10, y=180)
            see_all_students_punctuality_btn.config(command=lambda: open_see_stud_punctuality_frame(setup_fm))  

            give_students_awards_btn = tk.Button(setup_fm, text="Give Students Awards", bg="cyan", font=("Comic Sans MS", 14, "bold"), command=lambda: messagebox.showinfo("Info", "Feature coming soon!"))
            give_students_awards_btn.place(x=10, y=240)
            give_students_awards_btn.config(command=lambda: open_stud_awards_frame(setup_fm))

            Rating_from_students_lb = tk.Button(setup_fm, text="Ratings / feedback from Students", font=("Comic Sans MS", 14, "bold"), fg="cyan", bg='black',  command=lambda: teachers_ratings(teacher_id))
            Rating_from_students_lb.place(x=10, y=320)

        # This function deletes a teacher profile from the database and refreshes the displayed profiles 
        def delete_teacher_profile(profile_id, parent, year, subject):
            if not confirmation_box("Delete this teacher profile?"):
                return

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute(
            "DELETE FROM teacher_profiles WHERE id=?",
            (profile_id,)
            )

            connection.commit()
            connection.close()

            show_teacher_profiles(parent, year, subject)

        # This function retrieves teacher profiles from the database for a specific year and subject, and displays them in the UI with options to delete or manage each profile
        def show_teacher_profiles(parent, year, subject):
            for w in parent.winfo_children():
                if getattr(w, "profile_card", False):
                    w.destroy()

            connection = sqlite3.connect("teachers.db")
            cursor = connection.cursor()

            cursor.execute("""
            SELECT id, role, info, image_path
            FROM teacher_profiles
            WHERE year=? AND subject=?
            """, (year, subject))

            profiles = cursor.fetchall()
            connection.close()

            y = 130
            for profile_id, role, info, img_path in profiles:
                card = tk.Frame(parent, bg="black", highlightbackground="yellow", highlightthickness=2)
                card.place(x=10, y=y, width=620, height=150)
                card.profile_card = True

                img = Image.open(img_path).resize((100, 100))
                photo = ImageTk.PhotoImage(img)

                pic = tk.Label(card, image=photo, bg="black", highlightbackground="cyan", highlightthickness=4)
                pic.image = photo
                pic.place(x=10, y=10)

                roles = tk.Label(card, text=f"Role: {role}", font=("Comic Sans MS", 13, "bold"), bg="black", fg="cyan")
                roles.place(x=130, y=10)
                info_label = tk.Label(card, text=info, wraplength=440, justify="left", bg="black", font=("Comic Sans MS", 11), fg="cyan")
                info_label.place(x=130, y=50)

                delete_made_profile = tk.Button(card, text="DELETE", bg="red", fg="white", font=("Comic Sans MS", 12, "bold"), command=lambda pid=profile_id: delete_teacher_profile(pid, parent, year, subject))
                delete_made_profile.place(x=520, y=10)

                open_teachers_students_setup_btn = tk.Button(card, text="SET-UP", bg="yellow", font=("Comic Sans MS", 12, "bold"),  command=lambda r=role: open_teacher_setup_frame(parent, year, subject, r, profile_id))
                open_teachers_students_setup_btn.place(x=420, y=10)

                y += 150
            
        # This function retrieves timetable data from the database for a specific student year and displays it in a scrollable format with each day's schedule shown in a card layout
        def timetables_cards(student_year):
            timetable_cards_fm = tk.Frame(pages_fm, bg="white", highlightbackground="black", highlightthickness=2)
            timetable_cards_fm.place(x=0, y=0, width=600, height=600)

            timetables_close_btn = tk.Button(timetable_cards_fm, text="❌", bg="red", command=timetable_cards_fm.destroy)
            timetables_close_btn.place(x=540, y=10)

            timetables_title = tk.Label(timetable_cards_fm, text=f"{student_year.capitalize()} Timetable", font=("Comic Sans MS", 18, "bold"), bg="yellow")
            timetables_title.place(x=0, y=10)

            rows = get_timetable_for_year(student_year)

            if not rows:
                no_timetable = tk.Label(timetable_cards_fm,text=f"No timetable found for {student_year}", font=("Comic Sans MS", 14, "bold"), bg="white", fg="red")
                no_timetable.place(x=100, y=100)
                return

            timetables_canvas = tk.Canvas(timetable_cards_fm, bg="white", highlightthickness=0)
            timetables_canvas.place(x=5, y=60, width=570, height=520)

            timetables_scrollbar = tk.Scrollbar(timetable_cards_fm, orient="vertical", command=timetables_canvas.yview)
            timetables_scrollbar.place(x=575, y=60, height=520)

            timetables_canvas.configure(yscrollcommand=timetables_scrollbar.set)

            timetable_cards_container = tk.Frame(timetables_canvas, bg="white")
            timetables_canvas.create_window((0, 0), window=timetable_cards_container, anchor="nw")

            y_position = 0

            for day, start_time, end_time, subject in rows:
                timetable_card = tk.Frame(timetable_cards_container, bg="royalblue", highlightbackground="black", highlightthickness=2)
                timetable_card.place(x=5, y=y_position, width=580, height=60)

                timetable_day = tk.Label(timetable_card, text=day, font=("Comic Sans MS", 13, "bold"), bg="royalblue")
                timetable_day.place(x=10, y=15)

                timetable_start_end = tk.Label(timetable_card, text=f"{start_time} - {end_time}", font=("Comic Sans MS", 13), bg="royalblue")
                timetable_start_end.place(x=100, y=15)

                timetable_subject = tk.Label(timetable_card, text=subject, font=("Comic Sans MS", 13), bg="royalblue")
                timetable_subject.place(x=290, y=15)

                y_position += 75

            print("FINAL y_position:", y_position)
            
            timetable_cards_container.config(width=560, height=y_position + 80)
            timetable_cards_container.update_idletasks()
            timetables_canvas.config(scrollregion=(0, 0, 560, y_position + 80))

        # This function opens the timetable creation frame where staff can input timetable entries for different year groups and days, and save them to the database
        def create_timestables():
            timetables_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
            timetables_fm.place(x=0, y=0, width=640, height=640)

            timetables_close_btn = tk.Button(timetables_fm, text="❌", bg="red", command=timetables_fm.destroy)
            timetables_close_btn.place(x=600, y=10)

            timetables_title = tk.Label(timetables_fm, text="Set TimeTables", font=("Comic Sans MS", 18, "bold"), bg="yellow")
            timetables_title.place(x=0, y=10)

            timetables_year = tk.Label(timetables_fm, text="Year :", font=("Comic Sans MS", 15), bg="white")
            timetables_year.place(x=0, y=70)
            timetables_year_combo = ttk.Combobox(timetables_fm, font=("Comic Sans MS", 15), values=["year1", "year2", "year3", "year4", "year5", "year6", "year7", "year8", "year9", "year10", "year11", "year12", "year13"])
            timetables_year_combo.place(x=70, y=70, width=120)

            timetables_day = tk.Label(timetables_fm, text="Day :", font=("Comic Sans MS", 15), bg="white")
            timetables_day.place(x=290, y=70)
            timetables_day_combo = ttk.Combobox(timetables_fm, font=("Comic Sans MS", 15), values=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
            timetables_day_combo.place(x=370, y=70, width=180)

            timetables_start = tk.Label(timetables_fm, text="Start :", font=("Comic Sans MS", 15), bg="white")
            timetables_start.place(x=0, y=110)
            timetables_start_ent = tk.Entry(timetables_fm, font=("Comic Sans MS", 15), bg="white", highlightbackground='black', highlightthickness=3)
            timetables_start_ent.place(x=70, y=110, width=150)

            timetables_end = tk.Label(timetables_fm, text="End :", font=("Comic Sans MS", 15), bg="white")
            timetables_end.place(x=290, y=110)
            timetables_end_ent = tk.Entry(timetables_fm, font=("Comic Sans MS", 15), bg="white", highlightbackground='black', highlightthickness=3)
            timetables_end_ent.place(x=370, y=110, width=150)

            timetables_subject = tk.Label(timetables_fm, text="Subject :", font=("Comic Sans MS", 15), bg="white")
            timetables_subject.place(x=0, y=160)
            timetables_subject_ent = tk.Entry(timetables_fm, font=("Comic Sans MS", 15), bg="white", highlightbackground='black', highlightthickness=3)
            timetables_subject_ent.place(x=100, y=160, width=350)

            def save_entry():
                year = timetables_year_combo.get().strip()
                day = timetables_day_combo.get().strip()
                try:
                    start_time = normalise_time(timetables_start_ent.get())
                    end_time = normalise_time(timetables_end_ent.get())
                except ValueError:
                    message_box("Enter time like\n8:00am or 13:05pm")
                    return
                subject = timetables_subject_ent.get().strip()

                if not year or not day or not start_time or not end_time or not subject:
                    message_box("Please complete\nall timetable fields.")
                    return

                save_timetable_entry(year, day, start_time, end_time, subject)

                timetables_start_ent.delete(0, tk.END)
                timetables_end_ent.delete(0, tk.END)
                timetables_subject_ent.delete(0, tk.END)

                message_box("Timetable entry\nsaved successfully.")

            
            save_timetable = tk.Button(timetables_fm, text="Save", bg="limegreen", font=("Comic Sans MS", 12), command=save_entry)
            save_timetable.place(x=250, y=210)

            y1_timetable = tk.Button(timetables_fm, text="Year 1", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year1"))
            y1_timetable.place(x=0, y=290)

            y2_timetable = tk.Button(timetables_fm, text="Year 2", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year2"))
            y2_timetable.place(x=0, y=350)

            y3_timetable = tk.Button(timetables_fm, text="Year 3", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year3"))
            y3_timetable.place(x=0, y=410)

            y4_timetable = tk.Button(timetables_fm, text="Year 4", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year4"))
            y4_timetable.place(x=0, y=470)

            y5_timetable = tk.Button(timetables_fm, text="Year 5", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year5"))
            y5_timetable.place(x=0, y=530)

            y6_timetable = tk.Button(timetables_fm, text="Year 6", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year6"))
            y6_timetable.place(x=250, y=290)

            y7_timetable = tk.Button(timetables_fm, text="Year 7", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year7"))
            y7_timetable.place(x=250, y=350)

            y8_timetable = tk.Button(timetables_fm, text="Year 8", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year8"))
            y8_timetable.place(x=250, y=410)

            y9_timetable = tk.Button(timetables_fm, text="Year 9", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year9"))
            y9_timetable.place(x=250, y=470)

            y10_timetable = tk.Button(timetables_fm, text="Year 10", bg="skyblue", font=("Comic Sans MS", 15), command=lambda: timetables_cards("year10"))
            y10_timetable.place(x=250, y=530)

            y11_timetable = tk.Button(timetables_fm, text="Year 11", bg="skyblue", font=("Comic Sans MS", 16), command=lambda: timetables_cards("year11"))
            y11_timetable.place(x=500, y=290)

            y12_timetable = tk.Button(timetables_fm, text="Year 12", bg="skyblue", font=("Comic Sans MS", 16), command=lambda: timetables_cards("year12"))
            y12_timetable.place(x=500, y=350)

            y13_timetable = tk.Button(timetables_fm, text="Year 13", bg="skyblue", font=("Comic Sans MS", 16), command=lambda: timetables_cards("year13"))
            y13_timetable.place(x=500, y=410)

        # This function opens the teacher portal login frame for a specific year group, allowing teachers to log in and manage their profiles and student information
        def teachers_portal_y1_y13():

            def login_all_teachers(year):

                teachers_portal_login_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                teachers_portal_login_fm.place(x=35, y=35, width=400, height=400)
                teachers_portal_login_close_btn = tk.Button(teachers_portal_login_fm, text="❌", bg="red", command=teachers_portal_login_fm.destroy)
                teachers_portal_login_close_btn.place(x=360, y=10)

                teachers_portal_login_title = tk.Label(teachers_portal_login_fm, text=f"{year.upper()} LOGIN", font=("Comic Sans MS", 18, "bold"), bg="yellow")
                teachers_portal_login_title.place(x=0, y=10)

                year_var = tk.StringVar(value=year)

                login_teacher_ent = tk.Entry(teachers_portal_login_fm, font=('bold', 18), highlightbackground='cyan', highlightthickness=4, textvariable=year_var, state="disabled", disabledforeground="black", justify="center")
                login_teacher_ent.place(x=10, y=80)

                password_teachers_lb = tk.Label(teachers_portal_login_fm, text='Year Password:', font=('bold', 18), bg='cyan')
                password_teachers_lb.place(x=10, y=140)

                password_teachers_ent = tk.Entry(teachers_portal_login_fm, font=('bold', 18), highlightbackground='cyan', highlightthickness=4)
                password_teachers_ent.place(x=10, y=190)

                def add_teachers_info_pic_frame_generator(parent_frame, subject): 
                    
                    container = tk.Frame(parent_frame, bg="white", highlightbackground="black", highlightthickness=2)
                    container.place(x=10, y=100, width=620, height=480)
                    
                    pic_frame = tk.Frame(container, bg="lightgrey", highlightbackground="black", highlightthickness=2)
                    pic_frame.place(x=10, y=10, width=200, height=200)

                    pic_label = tk.Label(pic_frame, text="No Image", bg="lightgrey")
                    pic_label.place(relx=0.5, rely=0.5, anchor="center")
                    photo_holder = {"img": None}

                    def upload_picture():
                        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
                        if not path:
                            return
                        img = Image.open(path).resize((180, 180))
                        photo = ImageTk.PhotoImage(img)
                        photo_holder["img"] = photo
                        photo_holder["path"] = path 
                        pic_label.config(image=photo, text="")
                        pic_label.image = photo

                    profile_pic_upload_btn = tk.Button(container, text="Add Profile Picture", bg="cyan", command=upload_picture)
                    profile_pic_upload_btn.place(x=10, y=220, width=200)
                        
                    roles_lb = tk.Label(container, text="Teacher Role:", font=("Comic Sans MS", 14, "bold"), bg="white")
                    roles_lb.place(x=230, y=10)
                        
                    role_var = tk.StringVar(value="Main Teacher")

                    select_role = ttk.Combobox(container, textvariable=role_var, values=["Main Teacher", "Assistant Teacher", "Substitute Teacher"], state="readonly")
                    select_role.place(x=230, y=45, width=300)

                    info_frame = tk.Frame(container, bg="white", highlightbackground="black", highlightthickness=2)
                    info_frame.place(x=230, y=90, width=370, height=260)
                        
                    max_300_lb = tk.Label(info_frame, text="Teacher Information (max 300 words)", font=("Comic Sans MS", 12, "bold"), bg="white")
                    max_300_lb.place(x=10, y=5)

                    info_text = tk.Text(info_frame, wrap="word", font=("Comic Sans MS", 11), highlightbackground="black", highlightthickness=2)
                    info_text.place(x=10, y=35, width=350, height=160)
                        
                    status_label = tk.Label(info_frame, text="Words: 0 / 300", fg="green", bg="white", font=("Comic Sans MS", 10))
                    status_label.place(x=10, y=220)

                    done_btn = tk.Button(container, text="DONE", bg="green", fg="white", font=("Comic Sans MS", 14, "bold"))
                    edit_btn = tk.Button(container, text="EDIT", bg="orange", font=("Comic Sans MS", 14, "bold"))

                    MAX_WORDS = 300
                        
                    def update_word_count(event=None):
                        words = info_text.get("1.0", "end-1c").split()
                        count = len(words)

                        if count > 300:
                            info_text.delete("1.0", "end")
                            info_text.insert("1.0", " ".join(words[:300]))
                            count = 300

                        status_label.config(text=f"Words: {count} / 300")
                
                    info_text.bind("<KeyRelease>", update_word_count)

                    def on_typing(event=None): 
                        if info_text["state"] == "normal": 
                            create_profile_btn.place_forget()
                            done_btn.place(x=230, y=420, width=180) 
                            
                    def done_clicked(): 
                        info_text.config(state="disabled") 
                        done_btn.place_forget() 
                        edit_btn.place(x=30, y=400, width=180) 
                        status_label.config(text="Information saved.", fg="green")

                        create_profile_btn.place(x=280, y=400)

                    def edit_clicked(): 
                        info_text.config(state="normal") 
                        edit_btn.place_forget() 
                        create_profile_btn.place_forget()
                        done_btn.place(x=230, y=420, width=180) 
                        status_label.config(text="", fg="red")

                    def save_profile():
                        role = role_var.get()
                        info = info_text.get("1.0", "end-1c")

                        if photo_holder["img"] is None:
                            messagebox.showerror("Error", "Please add a profile picture")
                            return

                        connection = sqlite3.connect("teachers.db")
                        cursor = connection.cursor()
                        
                        cursor.execute("""
                        INSERT INTO teacher_profiles (year, subject, role, info, image_path)
                        VALUES (?, ?, ?, ?, ?)
                        """, (
                            year,
                            subject, 
                            role_var.get(), 
                            info_text.get("1.0", "end-1c"),
                            photo_holder["path"]
                        ))

                        connection.commit()
                        connection.close()

                        container.destroy()
                        show_teacher_profiles(parent_frame, year, subject)

                    info_text.bind("<Key>", on_typing)
                    done_btn.config(command=done_clicked)
                    edit_btn.config(command=edit_clicked)

                    
                    create_profile_btn = tk.Button(container, text="CREATE PROFILE", bg="blue", fg="white", font=("Comic Sans MS", 16, "bold"), command=save_profile)

                # These functions open separate frames for each subject, allowing teachers to manage their profiles and information for that subject, as well as view existing profiles and add new ones
                def maths_subjects():

                    subject = "Maths"

                    maths_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    maths_subjects_fm.place(x=0, y=0, width=640, height=640)

                    maths_subjects_close_btn = tk.Button(maths_subjects_fm, text="❌", bg="red", command=maths_subjects_fm.destroy)
                    maths_subjects_close_btn.place(x=580, y=10)

                    maths_subjects_title = tk.Label(maths_subjects_fm, text=f"{year} Maths Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    maths_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(maths_subjects_fm, text="Add Teacher Info", bg="limegreen", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(maths_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)
                    
                    show_teacher_profiles(maths_subjects_fm, year, subject)

                def english_subjects():

                    subject = "English"

                    english_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    english_subjects_fm.place(x=0, y=0, width=640, height=640)

                    english_subjects_close_btn = tk.Button(english_subjects_fm, text="❌", bg="red", command=english_subjects_fm.destroy)
                    english_subjects_close_btn.place(x=580, y=10)

                    english_subjects_title = tk.Label(english_subjects_fm, text=f"{year} English Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    english_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(english_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(english_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(english_subjects_fm, year, subject)
                
                def science_subjects():

                    subject = "Science"

                    science_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    science_subjects_fm.place(x=0, y=0, width=640, height=640)

                    science_subjects_close_btn = tk.Button(science_subjects_fm, text="❌", bg="red", command=science_subjects_fm.destroy)
                    science_subjects_close_btn.place(x=580, y=10)

                    science_subjects_title = tk.Label(science_subjects_fm, text=f"{year} Science Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    science_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(science_subjects_fm, text="Add Teacher Info", bg="green",  font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(science_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(science_subjects_fm, year, subject)

                def religious_education_subjects():
                    subject = "Religious Education"

                    religious_education_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    religious_education_subjects_fm.place(x=0, y=0, width=640, height=640)

                    religious_education_subjects_close_btn = tk.Button(religious_education_subjects_fm, text="❌", bg="red", command=religious_education_subjects_fm.destroy)
                    religious_education_subjects_close_btn.place(x=580, y=10)

                    religious_education_subjects_title = tk.Label(religious_education_subjects_fm, text=f"{year} Religious Education Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    religious_education_subjects_title.place(x=10, y=10)

                    religious_education_subjects_add_teacher_info_btn = tk.Button(religious_education_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(religious_education_subjects_fm, subject))
                    religious_education_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(religious_education_subjects_fm, year, subject)

                def rshe_subjects():

                    subject = "RHSE"

                    rshe_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    rshe_subjects_fm.place(x=0, y=0, width=640, height=640)

                    rshe_subjects_close_btn = tk.Button(rshe_subjects_fm, text="❌", bg="red", command=rshe_subjects_fm.destroy)
                    rshe_subjects_close_btn.place(x=580, y=10)

                    rshe_subjects_title = tk.Label(rshe_subjects_fm, text=f"{year} RSHE Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    rshe_subjects_title.place(x=10, y=10)

                    rshe_subjects_add_teacher_info_btn = tk.Button(rshe_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(rshe_subjects_fm, subject))
                    rshe_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(rshe_subjects_fm, year, subject)

                def physical_education_subjects():

                    subject = "Physical Education"

                    physical_education_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    physical_education_subjects_fm.place(x=0, y=0, width=640, height=640)

                    physical_education_subjects_close_btn = tk.Button(physical_education_subjects_fm, text="❌", bg="red", command=physical_education_subjects_fm.destroy)
                    physical_education_subjects_close_btn.place(x=580, y=10)

                    physical_education_subjects_title = tk.Label(physical_education_subjects_fm, text=f"{year} Physical Education Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    physical_education_subjects_title.place(x=10, y=10)

                    physical_education_subjects_add_teacher_info_btn = tk.Button(physical_education_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(physical_education_subjects_fm, subject))
                    physical_education_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(physical_education_subjects_fm, year, subject)

                def music_subjects():

                    subject = "Music"

                    music_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    music_subjects_fm.place(x=0, y=0, width=640, height=640)

                    music_subjects_close_btn = tk.Button(music_subjects_fm, text="❌", bg="red", command=music_subjects_fm.destroy)
                    music_subjects_close_btn.place(x=580, y=10)

                    music_subjects_title = tk.Label(music_subjects_fm, text=f"{year} Music Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    music_subjects_title.place(x=10, y=10)

                    music_subjects_add_teacher_info_btn = tk.Button(music_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(music_subjects_fm, subject))
                    music_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(music_subjects_fm, year, subject)

                def history_subjects():

                    subject = "History"

                    history_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    history_subjects_fm.place(x=0, y=0, width=640, height=640)

                    history_subjects_close_btn = tk.Button(history_subjects_fm, text="❌", bg="red", command=history_subjects_fm.destroy)
                    history_subjects_close_btn.place(x=580, y=10)

                    history_subjects_title = tk.Label(history_subjects_fm, text=f"{year} History Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    history_subjects_title.place(x=10, y=10)

                    history_subjects_add_teacher_info_btn = tk.Button(history_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(history_subjects_fm, subject))
                    history_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(history_subjects_fm, year, subject)
                
                def drama_subjects():

                    subject = "Drama"

                    drama_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    drama_subjects_fm.place(x=0, y=0, width=640, height=640)

                    drama_subjects_close_btn = tk.Button(drama_subjects_fm, text="❌", bg="red", command=drama_subjects_fm.destroy)
                    drama_subjects_close_btn.place(x=580, y=10)

                    drama_subjects_title = tk.Label(drama_subjects_fm, text=f"{year} Drama Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    drama_subjects_title.place(x=10, y=10)

                    drama_subjects_add_teacher_info_btn = tk.Button(drama_subjects_fm, text="Add Teacher Info", bg="green")
                    drama_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(drama_subjects_fm, year, subject)

                def computing_subjects():

                    subject = "Computing"

                    computing_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    computing_subjects_fm.place(x=0, y=0, width=640, height=640)

                    computing_subjects_close_btn = tk.Button(computing_subjects_fm, text="❌", bg="red", command=computing_subjects_fm.destroy)
                    computing_subjects_close_btn.place(x=580, y=10)

                    computing_subjects_title = tk.Label(computing_subjects_fm, text=f"{year} Computing Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    computing_subjects_title.place(x=10, y=10)

                    computing_subjects_add_teacher_info_btn = tk.Button(computing_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(computing_subjects_fm, subject))
                    computing_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(computing_subjects_fm, year, subject)

                def design_technology_subjects():

                    subject = "Design and Technology"

                    design_technology_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    design_technology_subjects_fm.place(x=0, y=0, width=640, height=640)

                    design_technology_subjects_close_btn = tk.Button(design_technology_subjects_fm, text="❌", bg="red", command=design_technology_subjects_fm.destroy)
                    design_technology_subjects_close_btn.place(x=580, y=10)

                    design_technology_subjects_title = tk.Label(design_technology_subjects_fm, text=f"{year} Design & Technology Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    design_technology_subjects_title.place(x=10, y=10)

                    design_technology_subjects_add_teacher_info_btn = tk.Button(design_technology_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(design_technology_subjects_fm, subject))
                    design_technology_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(design_technology_subjects_fm, year, subject)

                def art_subjects():

                    subject = "Art"

                    art_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    art_subjects_fm.place(x=0, y=0, width=640, height=640)

                    art_subjects_close_btn = tk.Button(art_subjects_fm, text="❌", bg="red", command=art_subjects_fm.destroy)
                    art_subjects_close_btn.place(x=580, y=10)

                    art_subjects_title = tk.Label(art_subjects_fm, text=f"{year} Art Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    art_subjects_title.place(x=10, y=10)

                    art_subjects_add_teacher_info_btn = tk.Button(art_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(art_subjects_fm, subject))
                    art_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(art_subjects_fm, year, subject)


                def geography_subjects():

                    subject = "Geography"

                    geography_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    geography_subjects_fm.place(x=0, y=0, width=640, height=640)

                    geography_subjects_close_btn = tk.Button(geography_subjects_fm, text="❌", bg="red", command=geography_subjects_fm.destroy)
                    geography_subjects_close_btn.place(x=580, y=10)

                    geography_subjects_title = tk.Label(geography_subjects_fm, text=f"{year} Geography Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    geography_subjects_title.place(x=10, y=10)

                    geography_subjects_add_teacher_info_btn = tk.Button(geography_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(geography_subjects_fm, subject))
                    geography_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(geography_subjects_fm, year, subject)


                def financial_subjects():

                    subject = "Financail Education"

                    financial_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    financial_subjects_fm.place(x=0, y=0, width=640, height=640)

                    financial_subjects_close_btn = tk.Button(financial_subjects_fm, text="❌", bg="red", command=financial_subjects_fm.destroy)
                    financial_subjects_close_btn.place(x=580, y=10)

                    financial_subjects_title = tk.Label(financial_subjects_fm, text=f"{year} Financial Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    financial_subjects_title.place(x=10, y=10)

                    financial_subjects_add_teacher_info_btn = tk.Button(financial_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(financial_subjects_fm, subject))
                    financial_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(financial_subjects_fm, year, subject)


                def cooking_nutrition_subjects():

                    subject = "Cooking and Nutrition"

                    cooking_nutrition_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    cooking_nutrition_subjects_fm.place(x=0, y=0, width=640, height=640)

                    cooking_nutrition_subjects_close_btn = tk.Button(cooking_nutrition_subjects_fm, text="❌", bg="red", command=cooking_nutrition_subjects_fm.destroy)
                    cooking_nutrition_subjects_close_btn.place(x=580, y=10)

                    cooking_nutrition_subjects_title = tk.Label(cooking_nutrition_subjects_fm, text=f"{year} Cooking & Nutrition Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    cooking_nutrition_subjects_title.place(x=10, y=10)

                    cooking_nutrition_subjects_add_teacher_info_btn = tk.Button(cooking_nutrition_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(cooking_nutrition_subjects_fm, subject))
                    cooking_nutrition_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(cooking_nutrition_subjects_fm, year, subject)


                def vocabulary_subjects():

                    subject = "Vocabulary"

                    vocabulary_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    vocabulary_subjects_fm.place(x=0, y=0, width=640, height=640)

                    vocabulary_subjects_close_btn = tk.Button(vocabulary_subjects_fm, text="❌", bg="red", command=vocabulary_subjects_fm.destroy)
                    vocabulary_subjects_close_btn.place(x=580, y=10)

                    vocabulary_subjects_title = tk.Label(vocabulary_subjects_fm, text=f"{year} Vocabulary Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    vocabulary_subjects_title.place(x=10, y=10)

                    vocabulary_subjects_add_teacher_info_btn = tk.Button(vocabulary_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(vocabulary_subjects_fm, subject))
                    vocabulary_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(vocabulary_subjects_fm, year, subject)


                def french_subjects():

                    subject = "French"

                    french_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    french_subjects_fm.place(x=0, y=0, width=640, height=640)

                    french_subjects_close_btn = tk.Button(french_subjects_fm, text="❌", bg="red", command=french_subjects_fm.destroy)
                    french_subjects_close_btn.place(x=580, y=10)

                    french_subjects_title = tk.Label(french_subjects_fm, text=f"{year} French Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    french_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(french_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(french_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(french_subjects_fm, year, subject)

                def spanish_subjects():

                    subject = "Spanish"

                    spanish_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    spanish_subjects_fm.place(x=0, y=0, width=640, height=640)

                    spanish_subjects_close_btn = tk.Button(spanish_subjects_fm, text="❌", bg="red", command=spanish_subjects_fm.destroy)
                    spanish_subjects_close_btn.place(x=580, y=10)

                    spanish_subjects_title = tk.Label(spanish_subjects_fm, text=f"{year} Spanish Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    spanish_subjects_title.place(x=10, y=10)

                    spanish_subjects_add_teacher_info_btn = tk.Button(spanish_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(spanish_subjects_fm, subject))
                    spanish_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(spanish_subjects_fm, year, subject)
                
                def latin_subjects():

                    subject = "Latin"

                    latin_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    latin_subjects_fm.place(x=0, y=0, width=640, height=640)

                    latin_subjects_close_btn = tk.Button(latin_subjects_fm, text="❌", bg="red", command=latin_subjects_fm.destroy)
                    latin_subjects_close_btn.place(x=580, y=10)

                    latin_subjects_title = tk.Label(latin_subjects_fm, text=f"{year} Latin Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    latin_subjects_title.place(x=10, y=10)

                    latin_subjects_add_teacher_info_btn = tk.Button(latin_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(latin_subjects_fm, subject))
                    latin_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(latin_subjects_fm, year, subject)

                def science_biology_subjects():

                    subject = "Science Biology"

                    science_biology_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    science_biology_subjects_fm.place(x=0, y=0, width=640, height=640)

                    science_biology_subjects_close_btn = tk.Button(science_biology_subjects_fm, text="❌", bg="red", command=science_biology_subjects_fm.destroy)
                    science_biology_subjects_close_btn.place(x=580, y=10)

                    science_biology_subjects_title = tk.Label(science_biology_subjects_fm, text=f"{year} Science Biology Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    science_biology_subjects_title.place(x=10, y=10)

                    science_biology_subjects_add_teacher_info_btn = tk.Button(science_biology_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(science_biology_subjects_fm, subject))
                    science_biology_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(science_biology_subjects_fm, year, subject)

                def science_chemistry_subjects():

                    subject = "Science Chemistry"

                    science_chemistry_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    science_chemistry_subjects_fm.place(x=0, y=0, width=640, height=640)

                    science_chemistry_subjects_close_btn = tk.Button(science_chemistry_subjects_fm, text="❌", bg="red", command=science_chemistry_subjects_fm.destroy)
                    science_chemistry_subjects_close_btn.place(x=580, y=10)

                    science_chemistry_subjects_title = tk.Label(science_chemistry_subjects_fm, text=f"{year} Science Chemistry Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    science_chemistry_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(science_chemistry_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(science_chemistry_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(science_chemistry_subjects_fm, year, subject)

                def science_physics_subjects():

                    subject = "Science Physics"

                    science_physics_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    science_physics_subjects_fm.place(x=0, y=0, width=640, height=640)

                    science_physics_subjects_close_btn = tk.Button(science_physics_subjects_fm, text="❌", bg="red", command=science_physics_subjects_fm.destroy)
                    science_physics_subjects_close_btn.place(x=580, y=10)

                    science_physics_subjects_title = tk.Label(science_physics_subjects_fm, text=f"{year} Science Physics Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    science_physics_subjects_title.place(x=10, y=10)

                    science_physics_subjects_add_teacher_info_btn = tk.Button(science_physics_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(science_physics_subjects_fm, subject))
                    science_physics_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(science_physics_subjects_fm, year, subject)


                def science_combined_subjects():

                    subject = "Science Combined"

                    science_combined_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    science_combined_subjects_fm.place(x=0, y=0, width=640, height=640)

                    science_combined_subjects_close_btn = tk.Button(science_combined_subjects_fm, text="❌", bg="red", command=science_combined_subjects_fm.destroy)
                    science_combined_subjects_close_btn.place(x=580, y=10)

                    science_combined_subjects_title = tk.Label(science_combined_subjects_fm, text=f"{year} Science Combined Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    science_combined_subjects_title.place(x=10, y=10)

                    science_combined_subjects_add_teacher_info_btn = tk.Button(science_combined_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(science_combined_subjects_fm, subject))
                    science_combined_subjects_add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(science_combined_subjects_fm, year, subject)

                
                def physical_eduction_core_subjects():

                    subject = "Physical Education core"

                    physical_eduction_core_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    physical_eduction_core_subjects_fm.place(x=0, y=0, width=640, height=640)

                    physical_eduction_core_subjects_close_btn = tk.Button(physical_eduction_core_subjects_fm, text="❌", bg="red", command=physical_eduction_core_subjects_fm.destroy)
                    physical_eduction_core_subjects_close_btn.place(x=580, y=10)
                    
                    physical_eduction_core_subjects_title = tk.Label(physical_eduction_core_subjects_fm, text=f"{year} Science Physical Education Core Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    physical_eduction_core_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(physical_eduction_core_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(physical_eduction_core_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(physical_eduction_core_subjects_fm, year, subject)


                def physical_eduction_gcse_subjects():

                    subject = "Physical Eduction Gcse"

                    physical_eduction_gcse_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    physical_eduction_gcse_subjects_fm.place(x=0, y=0, width=640, height=640)

                    physical_eduction_gcse_subjects_close_btn = tk.Button(physical_eduction_gcse_subjects_fm, text="❌", bg="red", command=physical_eduction_gcse_subjects_fm.destroy)
                    physical_eduction_gcse_subjects_close_btn.place(x=580, y=10)

                    physical_eduction_gcse_subjects_title = tk.Label(physical_eduction_gcse_subjects_fm, text=f"{year} Science Physical Education GCSE Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    physical_eduction_gcse_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(physical_eduction_gcse_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(physical_eduction_gcse_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(physical_eduction_gcse_subjects_fm, year, subject)

                def computing_core_subjects():

                    subject = "Computing Core"

                    computing_core_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    computing_core_subjects_fm.place(x=0, y=0, width=640, height=640)

                    computing_core_subjects_close_btn = tk.Button(computing_core_subjects_fm, text="❌", bg="red", command=computing_core_subjects_fm.destroy)
                    computing_core_subjects_close_btn.place(x=580, y=10)

                    computing_core_subjects_title = tk.Label(computing_core_subjects_fm, text=f"{year} Computing Core Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    computing_core_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(computing_core_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(computing_core_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(computing_core_subjects_fm, year, subject)

                def computing_gcse_subjects():

                    subject = "computing GCSE"

                    computing_gcse_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    computing_gcse_subjects_fm.place(x=0, y=0, width=640, height=640)

                    computing_gcse_subjects_close_btn = tk.Button(computing_gcse_subjects_fm, text="❌", bg="red", command=computing_gcse_subjects_fm.destroy)
                    computing_gcse_subjects_close_btn.place(x=580, y=10)

                    computing_gcse_subjects_title = tk.Label(computing_gcse_subjects_fm, text=f"{year} Computing GCSE Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    computing_gcse_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(computing_gcse_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(computing_gcse_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(computing_gcse_subjects_fm, year, subject)

                def citizenship_core_subjects():

                    subject = "Citizenship Core"

                    citizenship_core_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    citizenship_core_subjects_fm.place(x=0, y=0, width=640, height=640)

                    citizenship_core_subjects_close_btn = tk.Button(citizenship_core_subjects_fm, text="❌", bg="red", command=citizenship_core_subjects_fm.destroy)
                    citizenship_core_subjects_close_btn.place(x=580, y=10)

                    citizenship_core_subjects_title = tk.Label(citizenship_core_subjects_fm, text=f"{year} Citizenship Core Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    citizenship_core_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(citizenship_core_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(citizenship_core_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(citizenship_core_subjects_fm, year, subject)

                def citizenship_gcse_subjects():

                    subject = "Citizenship GCSE"

                    citizenship_gcse_subjects_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    citizenship_gcse_subjects_fm.place(x=0, y=0, width=640, height=640)

                    citizenship_gcse_subjects_close_btn = tk.Button(citizenship_gcse_subjects_fm, text="❌", bg="red", command=citizenship_gcse_subjects_fm.destroy)
                    citizenship_gcse_subjects_close_btn.place(x=580, y=10)

                    citizenship_gcse_subjects_title = tk.Label(citizenship_gcse_subjects_fm, text=f"{year} Citizenship GCSE Teachers", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    citizenship_gcse_subjects_title.place(x=10, y=10)

                    add_teacher_info_btn = tk.Button(citizenship_gcse_subjects_fm, text="Add Teacher Info", bg="green", font=("Comic Sans MS", 16, "bold"), command=lambda: add_teachers_info_pic_frame_generator(citizenship_gcse_subjects_fm, subject))
                    add_teacher_info_btn.place(x=10, y=60)

                    show_teacher_profiles(citizenship_gcse_subjects_fm, year, subject)

                # The teachers dashboard for year 1 t0 11, this is where the teacher can select the subject they teach and add their info and picture to the database
                def teachers_dashboard_y1():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_y1_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_y1_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_y1_title = tk.Label(teachers_dashboard_y1_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_y1_title.place(x=10, y=10)

                    teachers_dashboard_y1_logout_btn = tk.Button(teachers_dashboard_y1_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_y1_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_y1_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_y1_fm, text="Maths", font=("Comic Sans MS", 16, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_y1_fm, text="English", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=150)

                    science_btn = tk.Button(teachers_dashboard_y1_fm, text="Science", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=220)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_y1_fm, text="Religious Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=290)

                    rshe_btn = tk.Button(teachers_dashboard_y1_fm, text="RSHE", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=360)

                    physical_education_btn = tk.Button(teachers_dashboard_y1_fm, text="Physical Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=physical_education_subjects)
                    physical_education_btn.place(x=10, y=430)

                    music_btn = tk.Button(teachers_dashboard_y1_fm, text="Music", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=500)

                    history_btn = tk.Button(teachers_dashboard_y1_fm, text="History", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=10, y=570)

                    drama_btn = tk.Button(teachers_dashboard_y1_fm, text="Drama", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=drama_subjects)
                    drama_btn.place(x=300, y=80)

                    computing_btn = tk.Button(teachers_dashboard_y1_fm, text="Computing", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=computing_subjects)
                    computing_btn.place(x=300, y=150)

                    design_technology_btn = tk.Button(teachers_dashboard_y1_fm, text="Design and Technology", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=300, y=220)

                    art_btn = tk.Button(teachers_dashboard_y1_fm, text="Art", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=300, y=290)

                    geography_btn = tk.Button(teachers_dashboard_y1_fm, text="Geography", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=300, y=360)

                    vocabulary_btn = tk.Button(teachers_dashboard_y1_fm, text="Vocabulary", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=300, y=430)

                    financial_education_btn = tk.Button(teachers_dashboard_y1_fm, text="Financial Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=300, y=500)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_y1_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=300, y=570)

                def teachers_dashboard_y2():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_y2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_y2_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_y2_title = tk.Label(teachers_dashboard_y2_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_y2_title.place(x=10, y=10)

                    teachers_dashboard_y2_logout_btn = tk.Button(teachers_dashboard_y2_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_y2_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_y2_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_y2_fm, text="Maths", font=("Comic Sans MS", 16, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_y2_fm, text="English", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=150)

                    science_btn = tk.Button(teachers_dashboard_y2_fm, text="Science", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=220)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_y2_fm, text="Religious Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=290)

                    rshe_btn = tk.Button(teachers_dashboard_y2_fm, text="RSHE", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=360)

                    physical_education_btn = tk.Button(teachers_dashboard_y2_fm, text="Physical Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=physical_education_subjects)
                    physical_education_btn.place(x=10, y=430)

                    music_btn = tk.Button(teachers_dashboard_y2_fm, text="Music", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=500)

                    history_btn = tk.Button(teachers_dashboard_y2_fm, text="History", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=10, y=570)

                    computing_btn = tk.Button(teachers_dashboard_y2_fm, text="Computing", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=computing_subjects)
                    computing_btn.place(x=300, y=80)

                    design_technology_btn = tk.Button(teachers_dashboard_y2_fm, text="Design and Technology", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=300, y=150)

                    art_btn = tk.Button(teachers_dashboard_y2_fm, text="Art", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=300, y=220)

                    geography_btn = tk.Button(teachers_dashboard_y2_fm, text="Geography", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=300, y=290)

                    vocabulary_btn = tk.Button(teachers_dashboard_y2_fm, text="Vocabulary", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=300, y=360)

                    financial_education_btn = tk.Button(teachers_dashboard_y2_fm, text="Financial Education", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=300, y=430)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_y2_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 16, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=300, y=500)

                def teachers_dashboard_y3():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_y3_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_y3_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_y3_title = tk.Label(teachers_dashboard_y3_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_y3_title.place(x=10, y=10)

                    teachers_dashboard_y3_logout_btn = tk.Button(teachers_dashboard_y3_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_y3_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_y3_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_y3_fm, text="Maths", font=("Comic Sans MS", 12, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_y3_fm, text="English", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=130)

                    science_btn = tk.Button(teachers_dashboard_y3_fm, text="Science", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=180)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_y3_fm, text="Religious Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=230)

                    rshe_btn = tk.Button(teachers_dashboard_y3_fm, text="RSHE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=280)

                    physical_education_btn = tk.Button(teachers_dashboard_y3_fm, text="Physical Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=physical_education_subjects)
                    physical_education_btn.place(x=10, y=330)

                    music_btn = tk.Button(teachers_dashboard_y3_fm, text="Music", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=380)

                    history_btn = tk.Button(teachers_dashboard_y3_fm, text="History", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=10, y=430)

                    computing_btn = tk.Button(teachers_dashboard_y3_fm, text="Computing", font=("Comic Sans MS", 12 , "bold"), fg="cyan", bg="black", command=computing_subjects)
                    computing_btn.place(x=10, y=480)

                    design_technology_btn = tk.Button(teachers_dashboard_y3_fm, text="Design and Technology", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=10, y=530)

                    art_btn = tk.Button(teachers_dashboard_y3_fm, text="Art", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=10, y=580)

                    geography_btn = tk.Button(teachers_dashboard_y3_fm, text="Geography", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=300, y=80)

                    vocabulary_btn = tk.Button(teachers_dashboard_y3_fm, text="Vocabulary", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=300, y=130)

                    financial_education_btn = tk.Button(teachers_dashboard_y3_fm, text="Financial Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=300, y=180)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_y3_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=300, y=230)

                    spanish_btn = tk.Button(teachers_dashboard_y3_fm, text="Spanish", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=spanish_subjects)
                    spanish_btn.place(x=300, y=280)

                    french_btn = tk.Button(teachers_dashboard_y3_fm, text="French", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=french_subjects)
                    french_btn.place(x=300, y=330)

                    drama_btn = tk.Button(teachers_dashboard_y3_fm, text="Drama", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=drama_subjects)
                    drama_btn.place(x=300, y=380)

                def teachers_dashboard_y4_y5_y6():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_key2_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_key2_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_key2_title = tk.Label(teachers_dashboard_key2_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_key2_title.place(x=10, y=10)

                    teachers_dashboard_key2_logout_btn = tk.Button(teachers_dashboard_key2_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_key2_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_key2_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_key2_fm, text="Maths", font=("Comic Sans MS", 12, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_key2_fm, text="English", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=130)

                    science_btn = tk.Button(teachers_dashboard_key2_fm, text="Science", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=180)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_key2_fm, text="Religious Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=230)

                    rshe_btn = tk.Button(teachers_dashboard_key2_fm, text="RSHE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=280)

                    physical_education_btn = tk.Button(teachers_dashboard_key2_fm, text="Physical Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=physical_education_subjects)    
                    physical_education_btn.place(x=10, y=330)

                    music_btn = tk.Button(teachers_dashboard_key2_fm, text="Music", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=380)

                    history_btn = tk.Button(teachers_dashboard_key2_fm, text="History", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=10, y=430)

                    computing_btn = tk.Button(teachers_dashboard_key2_fm, text="Computing", font=("Comic Sans MS", 12 , "bold"), fg="cyan", bg="black", command=computing_subjects)
                    computing_btn.place(x=10, y=480)

                    design_technology_btn = tk.Button(teachers_dashboard_key2_fm, text="Design and Technology", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=10, y=530)

                    art_btn = tk.Button(teachers_dashboard_key2_fm, text="Art", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=10, y=580)

                    geography_btn = tk.Button(teachers_dashboard_key2_fm, text="Geography", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=300, y=80)

                    vocabulary_btn = tk.Button(teachers_dashboard_key2_fm, text="Vocabulary", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=300, y=130)

                    financial_education_btn = tk.Button(teachers_dashboard_key2_fm, text="Financial Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=300, y=180)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_key2_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=300, y=230)

                    spanish_btn = tk.Button(teachers_dashboard_key2_fm, text="Spanish", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=spanish_subjects)
                    spanish_btn.place(x=300, y=280)

                    french_btn = tk.Button(teachers_dashboard_key2_fm, text="French", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=french_subjects)
                    french_btn.place(x=300, y=330)

                def teachers_dashboard_y7_y8_y9():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_key3_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_key3_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_key3_title = tk.Label(teachers_dashboard_key3_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_key3_title.place(x=10, y=10)

                    teachers_dashboard_key3_logout_btn = tk.Button(teachers_dashboard_key3_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_key3_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_key3_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_key3_fm, text="Maths", font=("Comic Sans MS", 12, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_key3_fm, text="English", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=130)

                    science_btn = tk.Button(teachers_dashboard_key3_fm, text="Science", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=180)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_key3_fm, text="Religious Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=230)

                    rshe_btn = tk.Button(teachers_dashboard_key3_fm, text="RSHE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=280)

                    physical_education_btn = tk.Button(teachers_dashboard_key3_fm, text="Physical Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=physical_education_subjects)
                    physical_education_btn.place(x=10, y=330)

                    music_btn = tk.Button(teachers_dashboard_key3_fm, text="Music", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=380)

                    history_btn = tk.Button(teachers_dashboard_key3_fm, text="History", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=10, y=430)

                    computing_btn = tk.Button(teachers_dashboard_key3_fm, text="Computing", font=("Comic Sans MS", 12 , "bold"), fg="cyan", bg="black", command=computing_subjects)
                    computing_btn.place(x=10, y=480)

                    design_technology_btn = tk.Button(teachers_dashboard_key3_fm, text="Design and Technology", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=10, y=530)

                    art_btn = tk.Button(teachers_dashboard_key3_fm, text="Art", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=10, y=580)

                    geography_btn = tk.Button(teachers_dashboard_key3_fm, text="Geography", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=300, y=80)

                    vocabulary_btn = tk.Button(teachers_dashboard_key3_fm, text="Vocabulary", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=300, y=130)

                    financial_education_btn = tk.Button(teachers_dashboard_key3_fm, text="Financial Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=300, y=180)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_key3_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=300, y=230)

                    spanish_btn = tk.Button(teachers_dashboard_key3_fm, text="Spanish", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=spanish_subjects)
                    spanish_btn.place(x=300, y=280)

                    french_btn = tk.Button(teachers_dashboard_key3_fm, text="French", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=french_subjects)
                    french_btn.place(x=300, y=330)

                    latin_btn = tk.Button(teachers_dashboard_key3_fm, text="Latin", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=latin_subjects)
                    latin_btn.place(x=300, y=380)

                def teachers_dashboard_y10_y11():

                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_key3_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_key3_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_key3_title = tk.Label(teachers_dashboard_key3_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_key3_title.place(x=10, y=10)

                    teachers_dashboard_key3_logout_btn = tk.Button(teachers_dashboard_key3_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_key3_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_key3_logout_btn.place(x=540, y=10)

                    math_btn = tk.Button(teachers_dashboard_key3_fm, text="Maths", font=("Comic Sans MS", 12, "bold"), bg="black", fg="cyan", command=maths_subjects)
                    math_btn.place(x=10, y=80)

                    english_btn = tk.Button(teachers_dashboard_key3_fm, text="English", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=english_subjects)
                    english_btn.place(x=10, y=130)

                    science_btn = tk.Button(teachers_dashboard_key3_fm, text="Science", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_subjects)
                    science_btn.place(x=10, y=180)

                    secince_biology_btn = tk.Button(teachers_dashboard_key3_fm, text="Science - Biology", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_biology_subjects)
                    secince_biology_btn.place(x=10, y=230)

                    chemistry_btn = tk.Button(teachers_dashboard_key3_fm, text="Science - Chemistry", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_chemistry_subjects)
                    chemistry_btn.place(x=10, y=280)

                    physics_btn = tk.Button(teachers_dashboard_key3_fm, text="Science - Physics", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_physics_subjects)
                    physics_btn.place(x=10, y=330)

                    combined_science_btn = tk.Button(teachers_dashboard_key3_fm, text="Science - Combined Science", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=science_combined_subjects)
                    combined_science_btn.place(x=10, y=380)

                    religoius_eduation_btn = tk.Button(teachers_dashboard_key3_fm, text="Religious Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=religious_education_subjects)
                    religoius_eduation_btn.place(x=10, y=430)

                    rshe_btn = tk.Button(teachers_dashboard_key3_fm, text="RSHE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=rshe_subjects)
                    rshe_btn.place(x=10, y=480)

                    physical_education_core_btn = tk.Button(teachers_dashboard_key3_fm, text="Physical Education Core", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=physical_eduction_core_subjects)
                    physical_education_core_btn.place(x=10, y=330)

                    physical_education_gcse_btn = tk.Button(teachers_dashboard_key3_fm, text="Physical Education GCSE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=physical_eduction_gcse_subjects)
                    physical_education_gcse_btn.place(x=10, y=530)

                    music_btn = tk.Button(teachers_dashboard_key3_fm, text="Music", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=music_subjects)
                    music_btn.place(x=10, y=580)

                    history_btn = tk.Button(teachers_dashboard_key3_fm, text="History", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=history_subjects)
                    history_btn.place(x=280, y=80)

                    computing_core_btn = tk.Button(teachers_dashboard_key3_fm, text="Computing Core", font=("Comic Sans MS", 12 , "bold"), fg="cyan", bg="black", command=computing_core_subjects)
                    computing_core_btn.place(x=280, y=130)

                    computing_gcse_btn = tk.Button(teachers_dashboard_key3_fm, text="Computing GCSE", font=("Comic Sans MS", 12 , "bold"), fg="cyan", bg="black", command=computing_gcse_subjects)
                    computing_gcse_btn.place(x=280, y=180)

                    design_technology_btn = tk.Button(teachers_dashboard_key3_fm, text="Design and Technology", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=design_technology_subjects)
                    design_technology_btn.place(x=280, y=230)

                    art_btn = tk.Button(teachers_dashboard_key3_fm, text="Art", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=art_subjects)
                    art_btn.place(x=280, y=280)

                    geography_btn = tk.Button(teachers_dashboard_key3_fm, text="Geography", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=geography_subjects)
                    geography_btn.place(x=280, y=330)

                    vocabulary_btn = tk.Button(teachers_dashboard_key3_fm, text="Vocabulary", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=vocabulary_subjects)
                    vocabulary_btn.place(x=280, y=380)

                    financial_education_btn = tk.Button(teachers_dashboard_key3_fm, text="Financial Education", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=financial_subjects)
                    financial_education_btn.place(x=280, y=430)

                    cooking_nutrition_btn = tk.Button(teachers_dashboard_key3_fm, text="Cooking and Nutrition", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=cooking_nutrition_subjects)
                    cooking_nutrition_btn.place(x=280, y=480)

                    spanish_btn = tk.Button(teachers_dashboard_key3_fm, text="Spanish", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=spanish_subjects)
                    spanish_btn.place(x=280, y=530)

                    french_btn = tk.Button(teachers_dashboard_key3_fm, text="French", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=french_subjects)
                    french_btn.place(x=280, y=580)

                    latin_btn = tk.Button(teachers_dashboard_key3_fm, text="Latin", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=latin_subjects)
                    latin_btn.place(x=480, y=80)

                    citizenship_core_btn = tk.Button(teachers_dashboard_key3_fm, text="Citizenshipn core", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=citizenship_core_subjects)
                    citizenship_core_btn.place(x=480, y=130)

                    citizenship_gcse_btn = tk.Button(teachers_dashboard_key3_fm, text="Citizenship GCSE", font=("Comic Sans MS", 12, "bold"), fg="cyan", bg="black", command=citizenship_gcse_subjects)
                    citizenship_gcse_btn.place(x=480, y=180)
                
                # Year 12 and Year 13 Teacher Dashboards
                def open_each_subject_page(subject_name, year):
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    subsubjects_own_fm = tk.Frame(pages_fm, bg="white", highlightbackground="green", highlightthickness=4 )
                    subsubjects_own_fm.place(x=0, y=0, width=640, height=640)

                    subsubjects_own_title_lb = tk.Label(subsubjects_own_fm, text=f"{subject_name} ({year})", font=("Comic Sans MS", 22, "bold"), bg="green", fg="white")
                    subsubjects_own_title_lb.place(x=10, y=10)

                    back_btn = tk.Button(subsubjects_own_fm, text="⬅ Back", font=("Comic Sans MS", 14, "bold"), bg="red", fg="white", command=lambda: teachers_dashboard_y12() if year == "Year 12" else teachers_dashboard_y13())
                    back_btn.place(x=520, y=10)

                    add_profile_btn = tk.Button(subsubjects_own_fm, text="Add Teacher Profile", font=("Comic Sans MS", 14, "bold"), bg="cyan", fg="black", command=lambda: add_teachers_info_pic_frame_generator( parent_frame=subsubjects_own_fm, subject=subject_name))
                    add_profile_btn.place(x=20, y=80)

                # Function to open the sub-subjects page for Year 12 and Year 13
                def open_subsubjects_page(title, subjects, year):
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    sub_fm = tk.Frame(pages_fm, bg="white", highlightbackground="cyan", highlightthickness=4)
                    sub_fm.place(x=0, y=0, width=640, height=640)
                    
                    subsubjects_title_lb = tk.Label(sub_fm, text=title, font=("Comic Sans MS", 18, "bold"), bg="cyan")
                    subsubjects_title_lb.place(x=10, y=10)

                    subsubjects_close_btn = tk.Button(sub_fm, text="❌", font=("Comic Sans MS", 14, "bold"), bg="red", fg="white", command=lambda: teachers_dashboard_y12() if year == "Year 12" else teachers_dashboard_y13())
                    subsubjects_close_btn.place(x=540, y=10)
                    
                    y = 80
                    for subject in subjects:
                        subjects_btn = tk.Button(sub_fm, text=subject, font=("Comic Sans MS", 15, "bold"), bg="black", fg="cyan", width=30, command=lambda s=subject: open_each_subject_page(s, year))
                        subjects_btn.place(x=20, y=y)
                        y += 55

                # Functions to open the Year 12 and Year 13 Teacher Dashboards
                def teachers_dashboard_y12():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_y12_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_y12_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_y12_title = tk.Label(teachers_dashboard_y12_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_y12_title.place(x=10, y=10)

                    teachers_dashboard_y12_logout_btn = tk.Button(teachers_dashboard_y12_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_y12_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_y12_logout_btn.place(x=540, y=10)

                    maths_sciences_btn = tk.Button(teachers_dashboard_y12_fm, text="Maths & Sciences", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Maths & Sciences", MATHS_SCIENCES, "Year 12"))
                    maths_sciences_btn.place(x=10, y=70) 

                    humanities_btn = tk.Button(teachers_dashboard_y12_fm, text="Humanities & Social Sciences", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Humanities & Social Sciences", HUMANITIES, "Year 12"))
                    humanities_btn.place(x=10, y=140) 

                    languages_btn = tk.Button(teachers_dashboard_y12_fm, text="Languages", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Arts & Creative", ARTS, "Year 12"))
                    languages_btn.place(x=10, y=210) 

                    arts_btn = tk.Button(teachers_dashboard_y12_fm, text="Arts & Creative", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Arts & Creative", ARTS, "Year 12"))
                    arts_btn.place(x=10, y=280) 

                    sport_btn = tk.Button(teachers_dashboard_y12_fm, text="Sport & Applied", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Sport & Applied", SPORT_APPLIED, "Year 12"))
                    sport_btn.place(x=10, y=350) 

                    technology_btn = tk.Button(teachers_dashboard_y12_fm, text="Technology & Vocational-style A Levels", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Technology & Vocational-style A Levels", TECHNOLOGY, "Year 12"))
                    technology_btn.place(x=10, y=420)

                def teachers_dashboard_y13():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    teachers_dashboard_y13_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    teachers_dashboard_y13_fm.place(x=0, y=0, width=640, height=640)

                    teachers_dashboard_y13_title = tk.Label(teachers_dashboard_y13_fm, text=f"{year} Teacher Dashboard", font=("Comic Sans MS", 22, "bold"), bg="yellow")
                    teachers_dashboard_y13_title.place(x=10, y=10)

                    teachers_dashboard_y13_logout_btn = tk.Button(teachers_dashboard_y13_fm, text="Logout", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [teachers_dashboard_y13_fm.destroy(), teachers_portal_y1_y13()])
                    teachers_dashboard_y13_logout_btn.place(x=540, y=10)

                    maths_sciences_btn = tk.Button(teachers_dashboard_y13_fm, text="Maths & Sciences", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Maths & Sciences", MATHS_SCIENCES, "Year 13"))
                    maths_sciences_btn.place(x=10, y=70) 

                    humanities_btn = tk.Button(teachers_dashboard_y13_fm, text="Humanities & Social Sciences", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Humanities & Social Sciences", HUMANITIES, "Year 13"))
                    humanities_btn.place(x=10, y=140) 

                    languages_btn = tk.Button(teachers_dashboard_y13_fm, text="Languages", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Arts & Creative", ARTS, "Year 13"))
                    languages_btn.place(x=10, y=210) 

                    arts_btn = tk.Button(teachers_dashboard_y13_fm, text="Arts & Creative", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Arts & Creative", ARTS, "Year 13"))
                    arts_btn.place(x=10, y=280) 

                    sport_btn = tk.Button(teachers_dashboard_y13_fm, text="Sport & Applied", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Sport & Applied", SPORT_APPLIED, "Year 13"))
                    sport_btn.place(x=10, y=350) 

                    technology_btn = tk.Button(teachers_dashboard_y13_fm, text="Technology & Vocational-style A Levels", font=("Comic Sans MS", 18, "bold"), fg="cyan", bg="black", command=lambda: open_subsubjects_page("Technology & Vocational-style A Levels", TECHNOLOGY, "Year 13"))
                    technology_btn.place(x=10, y=420)

                #Display borrow history of all students in the library
                def history_page():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    history_fm = tk.Frame(pages_fm, bg="white")
                    history_fm.place(x=0, y=0, width=640, height=640)
                    
                    history_lbl = tk.Label(history_fm, text="LIBRARY HISTORY", font=("Comic Sans MS", 22, "bold"), bg="grey")
                    history_lbl.place(x=10, y=10)
                    
                    history_close_btn = tk.Button(history_fm, text="❌", bg="red", command=lambda: [history_fm.destroy(), library_dashboard()])
                    history_close_btn.place(x=580, y=10)

                    canvas = tk.Canvas(history_fm, bg="white", highlightthickness=0)
                    scrollbar = tk.Scrollbar(history_fm, orient="vertical", command=canvas.yview)
                    canvas.configure(yscrollcommand=scrollbar.set)

                    canvas.place(x=10, y=60, width=600, height=560)
                    scrollbar.place(x=610, y=60, height=560)

                    content = tk.Frame(canvas, bg="white")
                    canvas.create_window((0, 0), window=content, anchor="nw")

                    content.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

                    connection = sqlite3.connect("school_data.db")
                    cursor = connection.cursor()
                    cursor.execute("""
                        SELECT book_id, student_id, borrowed_on, days_kept, return_condition, notes
                        FROM borrow_history
                        ORDER BY id DESC
                    """)
                    records = cursor.fetchall()
                    connection.close()

                    for i, r in enumerate(records):
                        book_id, student_id, borrowed_on, days_kept, condition, notes = r

                        row, col = divmod(i, 3)

                        card = tk.Frame(content, bg="#f2f2f2", width=180, height=260, highlightbackground="#999", highlightthickness=1)
                        card.grid(row=row, column=col, padx=10, pady=10)
                        card.grid_propagate(False)

                        text = (
                            f"📘 Book ID: {book_id}\n"
                            f"👤 Student: {student_id}\n\n"
                            f"📅 Borrowed: {borrowed_on}\n"
                            f"⏳ Days kept: {days_kept}\n"
                            f"📦 Condition:\n{condition}\n"
                            f"📚 notes:\n{notes}\n"
                        )
                        
                        history_card_lbl = tk.Label(card, text=text, font=("Comic Sans MS", 10), bg="#f2f2f2", justify="left", wraplength=160)
                        history_card_lbl.place(x=10, y=10)

                #add returned books back into the library and record the condition of the book when returned
                def return_book_page(book_id, student_id):
                    for widget in pages_fm.winfo_children():
                        widget.destroy()
                        
                    return_fm = tk.Frame(pages_fm, bg="white")
                    return_fm.place(x=0, y=0, width=640, height=640)
                    
                    returned_book_lbl = tk.Label(return_fm, text="RETURNED BOOK", font=("Comic Sans MS", 22, "bold"), bg="orange")
                    returned_book_lbl.place(x=10, y=10)
                    
                    returned_book_id = tk.Label(return_fm, text=f"Book ID: {book_id}", font=("Comic Sans MS", 14))
                    returned_book_id.place(x=50, y=80)
                    
                    returned_book_stud_id = tk.Label(return_fm, text=f"Student ID: {student_id}", font=("Comic Sans MS", 14))
                    returned_book_stud_id.place(x=50, y=120)
                    
                    returned_condition = tk.Label(return_fm, text="Condition:", font=("Comic Sans MS", 14, "bold"))
                    returned_condition.place(x=50, y=180)
                    
                    condition_box = ttk.Combobox(return_fm, values=["Returned Normally", "Torn", "Damaged", "Destroyed"], font=("Comic Sans MS", 12) )
                    condition_box.place(x=50, y=220, width=300)
                    condition_box.set("Returned Normally")
                    
                    condition_details_lbl = tk.Label(return_fm, text="Enter more details about the books condition:", font=("Comic Sans MS", 14, "bold"))
                    condition_details_lbl.place(x=50, y=280)
                    condition_details_txt = tk.Text(return_fm, height=4, width=40)
                    condition_details_txt.place(x=50, y=320)
                    
                    def confirm_return():
                        return_book(
                            book_id,
                            student_id,
                            condition_box.get(),
                            condition_details_txt.get("1.0", "end").strip()
                        )
                        message_box("Book successfully returned ✅")
                        library_dashboard()
                        
                    complete_return_btn = tk.Button(return_fm, text="Return", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=confirm_return)
                    complete_return_btn.place(x=220, y=500)

                #display information about the book and give the option to return the book if its currently borrowed or mark a reserved book as collected
                def book_details_page(book_id):
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    clear_expired_reservations()
                    book = get_book_details(book_id)
                    if not book:
                        return
                    
                    _, book_id, genre, title, author, published, awards, age, day_added, image_path, *_ = book
                    
                    details_fm = tk.Frame(pages_fm, bg="white")
                    details_fm.place(x=0, y=0, width=640, height=640)
                    
                    books_tilte = tk.Label(details_fm, text=title, font=("Comic Sans MS", 20, "bold"))
                    books_tilte.place(x=10, y=10)
                    
                    try:
                        img = Image.open(image_path).resize((200, 260))
                        photo = ImageTk.PhotoImage(img)
                        img_lbl = tk.Label(details_fm, image=photo)
                        img_lbl.image = photo
                        img_lbl.place(x=20, y=60)
                    except:
                        pass

                    info = (
                        f"Author: {author}\n"
                        f"Genre: {genre}\n"
                        f"Published: {published}\n"
                        f"Awards: {awards}\n"
                        f"Age: {age}\n"
                        f"Added: {day_added}"
                    )
                    
                    details_book_info = tk.Label(details_fm, text=info, justify="left", font=("Comic Sans MS", 12))
                    details_book_info.place(x=240, y=80)

                    borrowed = is_book_borrowed(book_id)
                    reservation = is_book_reserved(book_id)

                    if borrowed:
                        student_id, due_on = borrowed

                        def return_this_book():
                            return_book_page(book_id, student_id)

                        book_taken = tk.Label(
                            details_fm, 
                            text=(
                                "📕 STATUS: BORROWED\n\n"
                                f"Student ID: {student_id}\n"
                                f"Due on: {due_on}"
                            ),
                            font=("Comic Sans MS", 14, "bold"), fg="orange", bg="white", justify="left").place(x=240, y=360)
                        
                        return_btn = tk.Button(details_fm, text="Returned Book", font=("Comic Sans MS", 13, "bold"),  bg="red", fg="white", command=return_this_book)
                        return_btn.place(x=240, y=490)

                    elif reservation:
                        student_id, expires_on = reservation
                        
                        reserved_by = tk.Label(
                            details_fm,
                            text=(
                                "📌 STATUS: RESERVED\n\n"
                                f"Student ID: {student_id}\n"
                                f"Until: {expires_on}"
                            ), font=("Comic Sans MS", 14, "bold"), fg="red", bg="white", justify="left").place(x=240, y=360)
                        
                        book_collected = tk.Button(details_fm, text="Book Collected", font=("Comic Sans MS", 13, "bold"), bg="limegreen", command=lambda: [borrow_book(book_id, student_id), library_dashboard()])
                        book_collected.place(x=240, y=430)
                        
                    else:
                        book_available = tk.Label(details_fm, text="STATUS: AVAILABLE", font=("Comic Sans MS", 14, "bold"), fg="green", bg="white")
                        book_available.place(x=240, y=380)

                        student_id_lbl = tk.Label(details_fm, text="Give book to (Student ID):", font=("Comic Sans MS", 15), bg="white")
                        student_id_lbl.place(x=240, y=420)
                        student_id_ent = tk.Entry(details_fm, font=("Comic Sans MS", 12), highlightbackground='green', highlightthickness=3)
                        student_id_ent.place(x=240, y=460, width=200)
                        
                        def give_book():
                            sid = student_id_ent.get().strip()
                            if not sid:
                                message_box("Student ID required")
                                return
                            borrow_book(book_id, sid)
                            
                        give_to_stud = tk.Button(details_fm, text="Give Book", font=("Comic Sans MS", 13, "bold"), bg="limegreen", command=give_book)
                        give_to_stud.place(x=240, y=500)
                        
                    details_close_btn = tk.Button(details_fm, text="❌", bg="red", command=lambda: [details_fm.destroy(), library_dashboard()])
                    details_close_btn.place(x=580, y=10)

                #display all the books in the library with their cover image, title and author. give the option to click on the book to view more details about it
                def all_books_page():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    all_books_fm = tk.Frame(pages_fm, bg="white")
                    all_books_fm.place(x=0, y=0, width=640, height=640)
        
                    all_book_lbl = tk.Label(all_books_fm, text="ALL BOOKS", font=("Comic Sans MS", 22, "bold"), bg="turquoise")
                    all_book_lbl.place(x=10, y=10)
        
                    all_book_close_btn = tk.Button(all_books_fm, text="❌", bg="red", command=lambda: [all_books_fm.destroy(), library_dashboard()])
                    all_book_close_btn.place(x=580, y=10)
            
                    canvas = tk.Canvas(all_books_fm, bg="white", highlightthickness=0)
                    scrollbar = tk.Scrollbar(all_books_fm, orient="vertical", command=canvas.yview)
                    canvas.configure(yscrollcommand=scrollbar.set)

                    canvas.place(x=10, y=60, width=600, height=560)
                    scrollbar.place(x=610, y=60, height=560)

                    content_fm = tk.Frame(canvas, bg="white")
                    canvas.create_window((0, 0), window=content_fm, anchor="nw")

                    content_fm.bind(
                        "<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                    )

                    books = get_all_books()
                    canvas.images = []

                    for index, (book_id, title, author, image_path) in enumerate(books):
                        row = index // 3
                        col = index % 3

                        shadow = tk.Frame(content_fm, bg="#cccccc")
                        shadow.grid(row=row, column=col, padx=10, pady=10)
                        shadow.config(width=180, height=300)
                        shadow.grid_propagate(False)

                        book_card = tk.Frame(shadow, bg="#f2f2f2", highlightbackground="#999", highlightthickness=1)
                        book_card.place(x=0, y=0, width=180, height=300)
                        try:
                            img = Image.open(image_path).resize((120, 140))
                            photo = ImageTk.PhotoImage(img)
                            canvas.images.append(photo)

                            img_lbl = tk.Label(book_card, image=photo, bg="#f2f2f2")
                            img_lbl.grid(row=0, column=0, pady=(10, 5))
                        except:
                            no_img = tk.Label(book_card, text="No Image", bg="#f2f2f2")
                            no_img.grid(row=0, column=0, pady=40)
            
                        book_card_title_lbl = tk.Label(book_card, text=title, font=("Comic Sans MS", 11, "bold"), bg="#f2f2f2", wraplength=160, justify="center")
                        book_card_title_lbl.grid(row=1, column=0, pady=(5, 0))

                        book_card_author_lbl = tk.Label(book_card, text=f"by {author}", font=("Comic Sans MS", 10), bg="#f2f2f2",  wraplength=160, justify=tk.LEFT)
                        book_card_author_lbl.grid(row=2, column=0)

                        book_card.grid_columnconfigure(0, weight=1)

                        book_card.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
                        for w in book_card.winfo_children():
                            w.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
                #display all the genres of books in the library and how many books there are of each genre
                def book_genres_page():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    book_genres_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    book_genres_fm.place(x=0, y=0, width=640, height=640)

                    book_genres_title = tk.Label(book_genres_fm, text="ALL GENRES", font=("Comic Sans MS", 22, "bold"), bg="blue", fg='magenta')
                    book_genres_title.place(x=10, y=10)

                    book_genres_close_btn = tk.Button(book_genres_fm, text="❌", bg="red", fg="white", font=("Comic Sans MS", 12, "bold"), command=lambda: [book_genres_fm.destroy(), library_dashboard()])
                    book_genres_close_btn.place(x=540, y=10)

                    genres_box = ScrolledText(book_genres_fm, font=("Comic Sans MS", 14), wrap="word")
                    genres_box.place(x=10, y=70, width=620, height=550)
                    
                    genres = get_genre_counts()
                    
                    if not genres:
                        genres_box.insert("end", "No genres found.")
                    else:
                        for genre, count in genres:
                            genres_box.insert(
                                "end",
                                f"{genre}  →  {count} books\n"
                            )
                    genres_box.config(state="disabled")

                #display a form to add new books into the library with all the relevant information about the book and the option to upload a cover image for the book
                def add_books_to_library():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    add_books_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    add_books_fm.place(x=0, y=0, width=640, height=640)

                    add_books_title = tk.Label(add_books_fm, text="ADD NEW BOOKS TO LIBRARY", font=("Comic Sans MS", 22, "bold"), bg="blue", fg='magenta')
                    add_books_title.place(x=10, y=10)

                    add_books_close_btn = tk.Button(add_books_fm, text="❌", bg="red", fg="white", font=("Comic Sans MS", 12, "bold"), command=lambda: [add_books_fm.destroy(), library_dashboard()])
                    add_books_close_btn.place(x=540, y=10)
                    
                    y = 70
                    def field(label):
                        nonlocal y
                        add_book_lbl = tk.Label(add_books_fm, text=label, font=("Comic Sans MS", 11, "bold"), bg='magenta')
                        add_book_lbl.place(x=20, y=y)
                        add_book_ent = tk.Entry(add_books_fm, font=("Comic Sans MS", 11), highlightbackground='magenta', highlightthickness=3)
                        add_book_ent.place(x=200, y=y)
                        y += 45
                        return add_book_ent
                    book_id_entry = field("Book ID:")
                    genre_entry = field("Genre:")
                    title_entry = field("Title:")
                    author_entry = field("Author:")
                    published_entry = field("Published Date:")
                    age_entry = field("Age Appropriate:")

                    book_awards_won = tk.Label(add_books_fm, text="Awards won:", font=("Comic Sans MS", 11, "bold"), bg='magenta')
                    book_awards_won.place(x=20, y=y)
                    book_awards_text = ScrolledText(add_books_fm, width=25, height=3, highlightbackground='magenta', highlightthickness=3)
                    book_awards_text.place(x=200, y=y)
                    y += 80
                    
                    image_path_var = tk.StringVar()
                    image_label = tk.Label(add_books_fm, bg="lightgrey")
                    image_label.place(x=420, y=80, width=200, height=260)
                    
                    def preview_image(path):
                        img = Image.open(path)
                        img = img.resize((200, 260))
                        photo = ImageTk.PhotoImage(img)
                        image_label.config(image=photo)
                        image_label.image = photo
                        
                    def choose_image():
                        path = filedialog.askopenfilename(
                            title="Select Book Image",
                            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif")]
                            )
                        if path:
                            image_path_var.set(path)
                            preview_image(path)
                            
                    book_img_btn = tk.Button(add_books_fm, text="📷Book Image", font=("Comic Sans MS", 12, "bold"), bg='royalblue', command=choose_image)
                    book_img_btn.place(x=440, y=360)
                    
                    def submit_book():
                        try:
                            save_library_book(
                                book_id_entry.get(),
                                genre_entry.get(),
                                title_entry.get(),
                                author_entry.get(),
                                published_entry.get(),
                                book_awards_text.get("1.0", "end").strip(),
                                age_entry.get(),
                                image_path_var.get()
                            )
                        except Exception as e:
                            messagebox.showerror("Error", str(e))
                            return

                        message_box("Book added to library")
                        
                    add_book_into_lib = tk.Button(add_books_fm, text="Add Book", font=("Comic Sans MS", 14, "bold"), bg="limegreen", command=submit_book)
                    add_book_into_lib.place(x=240, y=560)
                
                #display all the alerts that have been sent to students in the past with the option to send new alerts to all students or specific students based on their ID
                def sent_alerts_page():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    sent_alerts_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    sent_alerts_fm.place(x=0, y=0, width=640, height=640)

                    sent_alerts_title = tk.Label(sent_alerts_fm, text="SEND ALERTS", font=("Comic Sans MS", 22, "bold"), bg="red")
                    sent_alerts_title.place(x=10, y=10)

                    sent_alerts_close_btn = tk.Button(sent_alerts_fm, text="❌", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [sent_alerts_fm.destroy(), library_dashboard()])
                    sent_alerts_close_btn.place(x=540, y=10)

                    alerts_box = ScrolledText(sent_alerts_fm, font=("Comic Sans MS", 11), wrap="word", bg="#0b1a2d",  fg="white")
                    alerts_box.place(x=20, y=70, width=600, height=540)
                    alerts_box.config(state="disabled")
                    
                    def show_sent_alerts():
                        alerts_box.config(state="normal")
                        alerts_box.delete("1.0", "end")
                        
                        alerts = load_all_alerts()
                        
                        if not alerts:
                            alerts_box.insert("end", "📭 No alerts have been sent yet.")
                        else:
                            for student_id, message, created_on in alerts:
                                target = "ALL STUDENTS" if student_id is None else f"Student ID: {student_id}"
                                alerts_box.insert(
                                    "end",
                                    f"{created_on}\n"
                                    f"{target}\n"
                                    f"{message}\n"
                                    f"{'-'*40}\n\n"
                                )

                        alerts_box.config(state="disabled")

                    show_sent_alerts()

                #display the most popular books in the library based on how many times they have been borrowed and give the option to click on the book to view more details about it
                def trending_books_page():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    trending_fm = tk.Frame(pages_fm, bg="white")
                    trending_fm.place(x=0, y=0, width=640, height=640)
        
                    trending_lbl = tk.Label(trending_fm, text="TRENDING BOOKS 🔥", font=("Comic Sans MS", 22, "bold"), bg="pink")
                    trending_lbl.place(x=10, y=10)
        
                    trendind_close_btn = tk.Button(trending_fm,text="❌", bg="red",  command=lambda: [trending_fm.destroy(), library_dashboard()])
                    trendind_close_btn.place(x=580, y=10)
        
                    trending_canvas = tk.Canvas(trending_fm, bg="white", highlightthickness=0)
                    trending_scrollbar = tk.Scrollbar(trending_fm, orient="vertical", command=trending_canvas.yview)
                    trending_canvas.configure(yscrollcommand=trending_scrollbar.set)
        
                    trending_canvas.place(x=10, y=60, width=600, height=560)
                    trending_scrollbar.place(x=610, y=60, height=560)
        
                    trending_content_fm = tk.Frame(trending_canvas, bg="white")
                    trending_canvas.create_window((0, 0), window=trending_content_fm, anchor="nw")

                    trending_content_fm.bind(
                        "<Configure>",
                        lambda e: trending_canvas.configure(scrollregion=trending_canvas.bbox("all"))
                    )

                    books = get_trending_books()
                    trending_canvas.images = []
        
                    for index, (book_id, title, author, image_path) in enumerate(books):
                        row = index // 3
                        col = index % 3

                        shadow = tk.Frame(trending_content_fm, bg="#cccccc")
                        shadow.grid(row=row, column=col, padx=10, pady=10)
                        shadow.config(width=180, height=300)
                        shadow.grid_propagate(False)

                        book_card = tk.Frame(shadow, bg="#fff1f1", highlightbackground="#ff6666", highlightthickness=2)
                        book_card.place(x=0, y=0, width=180, height=300)

                        try:
                            img = Image.open(image_path).resize((120, 140))
                            photo = ImageTk.PhotoImage(img)
                            trending_canvas.images.append(photo)
 
                            book_img_bg = tk.Label(book_card, image=photo, bg="#fff1f1")
                            book_img_bg.grid(row=0, column=0, pady=(10, 5))
                        except:
                            no_book_img = tk.Label(book_card, text="No Image", bg="#fff1f1")
                            no_book_img.grid(row=0, column=0, pady=40)
                
                        book_card_title = tk.Label(book_card, text=title, font=("Comic Sans MS", 11, "bold"), bg="#fff1f1", wraplength=160, justify="center")
                        book_card_title.grid(row=1, column=0)

                        book_card_author = tk.Label(book_card, text=f"by {author}", font=("Comic Sans MS", 10), bg="#fff1f1", wraplength=160, justify=tk.LEFT)
                        book_card_author.grid(row=2, column=0)

                        book_card.grid_columnconfigure(0, weight=1)

                        book_card.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
                        for w in book_card.winfo_children():
                            w.bind("<Button-1>", lambda e, bid=book_id: book_details_page(bid))
                
                #display a dashboard with key information about the library such as how many books there are in total, how many are currently borrowed, how many are available and how many are overdue. give the option to click on each of these categories to view more details about them and also display buttons to view the library history, book genres, trending books, all books in the library, add new books and view sent alerts
                def library_dashboard():
                    for widget in pages_fm.winfo_children():
                        widget.destroy()

                    check_overdue_alerts()
                    
                    library_dashboard_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
                    library_dashboard_fm.place(x=0, y=0, width=640, height=640)

                    library_dashboard_title = tk.Label(library_dashboard_fm, text="Library Dashboard", font=("Comic Sans MS", 22, "bold"), bg="blue", fg='magenta')
                    library_dashboard_title.place(x=10, y=10)

                    library_dashboard_close_btn = tk.Button(library_dashboard_fm, text="❌", bg="red", fg="white", font=("Comic Sans MS", 14, "bold"), command=lambda: [library_dashboard_fm.destroy(), teachers_portal_y1_y13()])
                    library_dashboard_close_btn.place(x=540, y=10)

                    total_count = get_total_books_count()
                    total_books_lb = tk.Label(library_dashboard_fm, text=str(total_count), bg='limegreen', font=("Comic Sans MS", 28, "bold"))
                    total_books_lb.place(x=2, y=60, width=150, height=100)
                    total_books_lb1 = tk.Label(library_dashboard_fm, text='Total Books', bg='limegreen', font=("Comic Sans MS", 12, "bold"))
                    total_books_lb1.place(x=5, y=130)
                
                    borrowed_count = get_borrowed_books_count()
                    borrowed_books_lb = tk.Label(library_dashboard_fm, bg='orange', text=str(borrowed_count), font=("Comic Sans MS", 26, "bold"))
                    borrowed_books_lb.place(x=160, y=60, width=150, height=100)
                    borrowed_books_lbl = tk.Label(library_dashboard_fm, bg='orange', text='Borrowed Books', font=("Comic Sans MS", 12, "bold"), justify=tk.LEFT)
                    borrowed_books_lbl.place(x=170, y=130)

                    available_count = get_available_books_count()
                    available_books_lb = tk.Label(library_dashboard_fm, bg='royalblue', text=str(available_count), font=("Comic Sans MS", 26, "bold"))
                    available_books_lb.place(x=320, y=60, width=150, height=100)
                    available_books_lbl = tk.Label(library_dashboard_fm, bg='royalblue', text='Available Books', font=("Comic Sans MS", 12, "bold"), justify=tk.LEFT)
                    available_books_lbl.place(x=330, y=130)

                    overdue = get_overdue_books()
                    overdue_count = len(overdue)
                    overdue_books_lb = tk.Label(library_dashboard_fm, bg='red', text=str(overdue_count), fg='cyan', font=("Comic Sans MS", 26, "bold"))
                    overdue_books_lb.place(x=480, y=60, width=150, height=100)
                    overdue_books_lbl = tk.Label(library_dashboard_fm, text="Overdue Books", bg="red", fg="cyan", font=("Comic Sans MS", 12, "bold"))
                    overdue_books_lbl.place(x=485, y=130)

                    history_books = tk.Button(library_dashboard_fm, text='History', font=("Comic Sans MS", 15, "bold"), bg='grey', command=history_page)
                    history_books.place(x=2, y=180)

                    genres_books = tk.Button(library_dashboard_fm, text='Book genres', font=("Comic Sans MS", 15, "bold"), bg='purple', fg='white', command=book_genres_page)
                    genres_books.place(x=110, y=180)

                    trending_books = tk.Button(library_dashboard_fm, text='Trending Books', font=("Comic Sans MS", 15, "bold"), bg='pink', command=trending_books_page)
                    trending_books.place(x=260, y=180)

                    all_books = tk.Button(library_dashboard_fm, text='All Books', font=("Comic Sans MS", 15, "bold"), bg='blue', fg='pink', command=all_books_page)
                    all_books.place(x=445, y=180)

                    add_books = tk.Button(library_dashboard_fm, text='➕ Add A Book', font=("Comic Sans MS", 15, "bold"), bg='magenta', command=add_books_to_library)
                    add_books.place(x=2, y=250)

                    sent_arlets =  tk.Button(library_dashboard_fm, text='Sent Arlets', font=("Comic Sans MS", 15, "bold"), bg='black', fg='red', command=sent_alerts_page)
                    sent_arlets.place(x=200, y=250)

                    #allow the librarian to search for books in the library by their title and display the search results with the option to click on the book to view more details about it
                    sreach_books_lb = tk.Label(library_dashboard_fm, text='Sreach Books', font=("Comic Sans MS", 12, "bold"))
                    sreach_books_lb.place(x=400, y=310)
                    sreach_books_ent = tk.Entry(library_dashboard_fm, font=("Comic Sans MS", 12, "bold"), highlightbackground='black', highlightthickness=4)
                    sreach_books_ent.place(x=310, y=340, width=300)
                    search_results_canvas = tk.Canvas(library_dashboard_fm, bg="white", highlightbackground='black', highlightthickness=3)
                    search_results_canvas.place(x=310, y=370, width=300, height=250)
                    search_scroll = tk.Scrollbar(library_dashboard_fm, orient="vertical", command=search_results_canvas.yview)
                    search_scroll.place(x=600, y=370, height=250)
                    search_results_canvas.configure(yscrollcommand=search_scroll.set)
                    search_results_fm = tk.Frame(search_results_canvas, bg="white")
                    window_id = search_results_canvas.create_window((0, 0), window=search_results_fm, anchor="nw")
                    search_results_fm.bind(
                        "<Configure>",
                        lambda e: search_results_canvas.configure(scrollregion=search_results_canvas.bbox("all"))
                    )

                    def search_books_by_title(prefix):
                        connection = sqlite3.connect("school_data.db")
                        cursor = connection.cursor()
                        
                        cursor.execute("""
                            SELECT book_id, title
                            FROM library_books
                            WHERE title LIKE ? COLLATE NOCASE
                            ORDER BY title
                            LIMIT 25
                        """, ("%" + prefix + "%",))
            
                        rows = cursor.fetchall()
                        connection.close()
                        return rows
        
                    def refresh_scrollregion(event=None):
                        search_results_canvas.configure(scrollregion=search_results_canvas.bbox("all"))
                        search_results_canvas.itemconfig(window_id, width=search_results_canvas.winfo_width())
            
                    search_results_fm.bind("<Configure>", refresh_scrollregion)
                    search_results_canvas.bind("<Configure>", refresh_scrollregion)
                    
                    def update_search_results(event=None):
                        keyword = sreach_books_ent.get().strip()
                        for widget in search_results_fm.winfo_children():
                            widget.destroy()
            
                        if not keyword:
                            return

                        results = search_books_by_title(keyword)


                        if not results:
                            lbl = tk.Label(search_results_fm, text="No books found", font=("Comic Sans MS", 11), fg="grey", bg="white")
                            lbl.place(x=10, y=10)
                            return
        
                        y = 5
                        for book_id, title in results:
                            btn = tk.Button(search_results_fm, text=title, font=("Comic Sans MS", 11, "bold"), bg="lightyellow", anchor="w", relief="flat", command=lambda b=book_id: book_details_page(b))
                            btn.pack(fill="x", padx=5, pady=2)
                            y += 35
                    sreach_books_ent.bind("<KeyRelease>", update_search_results)
                    
                    top_readers_txt = ScrolledText(library_dashboard_fm, bg='darkblue', fg='gold')
                    top_readers_txt.place(x=20, y=320, width=270, height=200)
                    top_readers_canvas = tk.Canvas(library_dashboard_fm, width=30, height=200, bg="palegreen", highlightthickness=0)
                    top_readers_canvas.place(x=0, y=320)
                    top_readers_canvas.create_text(20, 100, text="Top Readers", angle=90, font=("Comic Sans MS", 12, "bold"))
                    top_readers_txt.config(state="disabled")

                    #display the top 5 readers in the library based on how many books they have borrowed and give them a star rating based on their rank (1 star for rank 5, 2 stars for rank 4, 3 stars for rank 3, 4 stars for rank 2 and 5 stars for rank 1)
                    def show_top_readers():
                        top_readers_txt.config(state="normal")
                        top_readers_txt.delete("1.0", "end")
                        
                        readers = get_top_readers()
                        
                        if not readers:
                            top_readers_txt.insert("end", "No reading Top readers yet")
                        
                        else:
                            for rank, (student_id, total) in enumerate(readers, start=1):
                                stars = "⭐" * min(rank, 5)
                                top_readers_txt.insert(
                                    "end",
                                    f"{rank}. Student ID: {student_id}\n"
                                    f"   Books Read: {total} {stars}\n\n"
                                )

                        top_readers_txt.config(state="disabled")

                    show_top_readers()


                    stats_txt = ScrolledText(library_dashboard_fm, bg='cadetblue')
                    stats_txt.place(x=2, y=530, width=300, height=100)
                    stats_txt_lbl = tk.Label(library_dashboard_fm, bg='khaki', text='Library Stats')
                    stats_txt_lbl.place(x=20, y=610)

                    #Show monthly stats about the library such as how many books were borrowed, how many readers there were, what was the average number of books borrowed per student and how many books were added to the library in the past month
                    def show_stats():
                        stats = get_monthly_stats()
                        stats_txt.config(state="normal")
                        stats_txt.delete("1.0", "end")
                        stats_txt.insert(
                            "end",
                            f"Books Borrowed: {stats['borrowed']}\n"
                            f"Monthly Readers: {stats['readers']}\n"
                            f"Avg Books / Student: {stats['avg']}\n"
                            f"Books Added: {stats['added']}\n"
                        )
                        stats_txt.config(state="disabled")
                    show_stats()
                
                #create a login page for teachers to access their dashboard with a password entry and a login button. each year group of teachers should have a different password to access their specific dashboard
                def open_correct_dashboard():
                    if year == "Year 1":
                        teachers_dashboard_y1()
                    elif year == "Year 2":
                        teachers_dashboard_y2()
                    elif year == "Year 3":
                        teachers_dashboard_y3()
                    elif year in ("Year 4", "Year 5", "Year 6"):
                        teachers_dashboard_y4_y5_y6()
                    elif year in ("Year 7", "Year 8", "Year 9"):
                        teachers_dashboard_y7_y8_y9()
                    elif year in ("Year 10", "Year 11"):
                        teachers_dashboard_y10_y11()
                    elif year == "Library":
                        library_dashboard()
                    elif year == "Year 12":
                        teachers_dashboard_y12()
                    elif year == "Year 13":
                        teachers_dashboard_y13()
                    else:
                        messagebox.showerror("Error", "No dashboard for this year")
                
                #check the entered password against the correct password for the year group and if it matches, open the corresponding dashboard for that year group. if the password is incorrect, show an error message
                def check_teacher_login():
                    entered_pw = password_teachers_ent.get().strip()

                    if year not in TEACHER_PASSWORDS:
                        message_box(f"No password set for {year}")
                        return

                    correct_pw = TEACHER_PASSWORDS[year]

                    if entered_pw == correct_pw:
                        open_correct_dashboard()
                    else:
                        message_box("Incorrect password")



                password_login = tk.Button( teachers_portal_login_fm, text="LOGIN", font=("Comic Sans MS", 16, "bold"), bg="black", fg="cyan", command=check_teacher_login)
                password_login.place(x=110, y=340, width=140)

                rules_password_lb = tk.Label(teachers_portal_login_fm, text='Dont share password, with other,\neach class has a special password.', font=('comic sans MS', 15), justify=tk.LEFT, bg='cyan')
                rules_password_lb.place(x=10, y=260)

            teachers_portal_fm = tk.Frame(pages_fm, bg="white", highlightbackground="yellow", highlightthickness=4)
            teachers_portal_fm.place(x=5, y=5, width=630, height=630)

            teachers_portal_close_btn = tk.Button(teachers_portal_fm, text="❌", bg="red", command=teachers_portal_fm.destroy)
            teachers_portal_close_btn.place(x=570, y=10)

            teachers_portal_lb = tk.Label(teachers_portal_fm, text='All Teachers for year 1 to year 11', font=('Bold', 20), bg='yellow')
            teachers_portal_lb.place(x=10, y=10)

            teachers_portal_y1 = tk.Button(teachers_portal_fm, text='🐻Year 1 Teachers🪀', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 1"))
            teachers_portal_y1.place(x=10, y=80)

            teachers_portal_y2 = tk.Button(teachers_portal_fm, text='🐟Year 2 Teachers🐸', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 2"))
            teachers_portal_y2.place(x=10, y=150)

            teachers_portal_y3 = tk.Button(teachers_portal_fm, text='🧸Year 3 Teachers🎎', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 3")) 
            teachers_portal_y3.place(x=10, y=220)

            teachers_portal_y4 = tk.Button(teachers_portal_fm, text='🦈Year 4 Teachers🍦', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 4"))
            teachers_portal_y4.place(x=10, y=290)

            teachers_portal_y5 = tk.Button(teachers_portal_fm, text='🦦Year 5 Teachers📏', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 5")) 
            teachers_portal_y5.place(x=10, y=360)

            teachers_portal_y6 = tk.Button(teachers_portal_fm, text='🦕Year 6 Teachers🔍', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 6"))
            teachers_portal_y6.place(x=10, y=430)

            teachers_portal_y7 = tk.Button(teachers_portal_fm, text='🧪Year 7 Teachers🐼', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 7") )
            teachers_portal_y7.place(x=10, y=500)

            teachers_portal_y8 = tk.Button(teachers_portal_fm, text='📡Year 8 Teachers📐', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 8") )
            teachers_portal_y8.place(x=300, y=80)

            teachers_portal_y9 = tk.Button(teachers_portal_fm, text='🦠Year 9 Teachers🔬', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 9") )
            teachers_portal_y9.place(x=300, y=150)

            teachers_portal_y10 = tk.Button(teachers_portal_fm, text='🔭Year 10 Teachers💻', bg='cyan', font=('comic sans MS', 18, 'bold'),command=lambda: login_all_teachers("Year 10") )
            teachers_portal_y10.place(x=300, y=220)

            teachers_portal_y11 = tk.Button(teachers_portal_fm, text='⚗️Year 11 Teachers⚕️', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 11") )
            teachers_portal_y11.place(x=300, y=290)

            teachers_portal_librarian = tk.Button(teachers_portal_fm, text='📚Librarian📖', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Library"))
            teachers_portal_librarian.place(x=300, y=360)

            teachers_portal_y12 = tk.Button(teachers_portal_fm, text='🏫Year 12 Teachers🍂', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 12"))
            teachers_portal_y12.place(x=300, y=430)

            teachers_portal_y13 = tk.Button(teachers_portal_fm, text='🎓Year 13 Teachers📚', bg='cyan', font=('comic sans MS', 18, 'bold'), command=lambda: login_all_teachers("Year 13"))
            teachers_portal_y13.place(x=300, y=500)

        y1_btn = tk.Button(pages_fm, image=y1_icon, command=y1_staff)
        y1_btn.place(x=10, y=5)

        y2_btn = tk.Button(pages_fm, image=y2_icon, command=y2_staff)
        y2_btn.place(x=220, y=5)

        y3_btn = tk.Button(pages_fm, image=y3_icon, command=y3_staff)
        y3_btn.place(x=430, y=5)

        y4_btn = tk.Button(pages_fm, image=y4_icon, command=y4_staff)
        y4_btn.place(x=10, y=135)

        y5_btn = tk.Button(pages_fm, image=y5_icon, command=y5_staff)
        y5_btn.place(x=220, y=135)

        y6_btn = tk.Button(pages_fm, image=y6_icon, command=y6_staff)
        y6_btn.place(x=430, y=135)

        y7_btn = tk.Button(pages_fm, image=y7_icon, command=y7_staff)
        y7_btn.place(x=10, y=265)

        y8_btn = tk.Button(pages_fm, image=y8_icon, command=y8_staff)
        y8_btn.place(x=220, y=265)

        y9_btn = tk.Button(pages_fm, image=y9_icon, command=y9_staff)
        y9_btn.place(x=430, y=265)

        y10_btn = tk.Button(pages_fm, image=y10_icon, command=y10_staff)
        y10_btn.place(x=10, y=395)

        y11_btn = tk.Button(pages_fm, image=y11_icon, command=y11_staff)
        y11_btn.place(x=220, y=395)

        y12_btn = tk.Button(pages_fm, image=y12_icon, command=y12_staff)
        y12_btn.place(x=430, y=395)

        y13_btn = tk.Button(pages_fm, image=y13_icon, command=y13_staff)
        y13_btn.place(x=10, y=520)

        teachers_portal = tk.Button(pages_fm, text='Teachers Portal (Y1 - Y13)', bg='yellow', font=('bold', 18), command=teachers_portal_y1_y13)
        teachers_portal.place(x=260, y=520)

        timetable_setup = tk.Button(pages_fm, text='TimesTables', bg='orange', font=('bold', 18), command=create_timestables)
        timetable_setup.place(x=260, y=580)

    pages_fm = tk.Frame(dashboard_fm)
    pages_fm.place(x=200, y=1, width=640, height=640)

    welcome_staff_page()

    dashboard_fm.pack(pady=5)
    dashboard_fm.pack_propagate(False)
    dashboard_fm.configure(width=850, height=650)

#create a login page for staff to access their dashboard with a password entry and a login button. 
# the staff id number should also be entered to ensure that only staff members can access the dashboard.
# if the id number or password is incorrect, show an error message
def staff_login_page():    
    def show_hide_password():
        if password_ent['show'] == '*':
            password_ent.configure(show='')
            show_hide_btn.config(image=unlocked_icon)    
        else:
            password_ent.configure(show='*')
            show_hide_btn.config(image=locked_icon)
    
    #function to destroy the login page frame and go back to the welcome page when the back button is clicked
    def forward_to_welcome_page():
        staff_login_page_fm.destroy()
        root.update()
        welcome_page()

    #
    def login_account():
        if id_number_ent.get() == 'staff':
            
            if  password_ent.get() == 'staff':
                staff_login_page_fm.destroy()
                root.update()
                staff_dashboard()

            else:
                message_box(message='Wrong Password')

        else:
            message_box(message='Wrong ID')
        
    staff_login_page_fm = tk.Frame(root, highlightbackground='#D6CC02', highlightthickness=4)
    root.update_idletasks()
    staff_login_page_fm.place(relx=0.5,  rely=0.5, anchor="center", width=420, height=440)

    heading_lb = tk.Label(staff_login_page_fm, text='saff login page', bg="#D6CC02", fg='black', font=('Bold', 20))
    heading_lb.place(x=0, y=0, width=412)
    
    back_btn =tk.Button(staff_login_page_fm, text='⬅', font=('Bold', 25), fg='indigo', bd=0, command=forward_to_welcome_page)
    back_btn.place(x=5, y=40)

    staff_icon_lb = tk.Label(staff_login_page_fm, image=staff_login_page_icon)
    staff_icon_lb.place(x=150, y=40)

    id_number_lb = tk.Label(staff_login_page_fm, text='Enter staff id number' , font=('Bold', 17), fg='#D6CC02')
    id_number_lb.place(x=80, y=160)

    id_number_ent = tk.Entry(staff_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='#D6CC02', highlightbackground='gray', highlightthickness=3)
    id_number_ent.place(x=80, y=190)

    password_lb = tk.Label(staff_login_page_fm, text='Enter Password' , font=('Bold', 17), fg='#D6CC02')
    password_lb.place(x=80, y=260)

    password_ent = tk.Entry(staff_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='#D6CC02', highlightbackground='gray', highlightthickness=3, show='*')
    password_ent.place(x=80, y=290)

    show_hide_btn = tk.Button(staff_login_page_fm, image=locked_icon, bd=0, command=show_hide_password)
    show_hide_btn.place(x=350, y=280)

    login_btn = tk.Button(staff_login_page_fm, text='LOGIN', font=('Bold', 15), bg='#D6CC02', fg='black', command=login_account)
    login_btn.place(x=95, y=340, width=200, height=40)

#create a dashboard for visitors to access information.
def visitor_dashboard_page(visitor_name):

    def visitor_switch(indicator, page):
        visitor_home_btn_indicator.config(bg='royalblue')
        visitor_id_card_btn_indicator.config(bg='royalblue')
        visitor_chat_btn_indicator.config(bg='royalblue')
        visitor_rules_btn_indicator.config(bg='royalblue')
        visitor_logout_btn_indicator.config(bg='red')
        indicator.config(bg='magenta')

        for child in visitor_pages_fm.winfo_children():
            child.destroy()
        page()

    visitor_dashboard_fm = tk.Frame(root, highlightbackground='blue', highlightthickness=4)

    visitor_options_fm = tk.Frame(visitor_dashboard_fm, highlightbackground='blue', highlightthickness=4, bg='royalblue')
    
    visitor_home_btn = tk.Button(visitor_options_fm, text='HOME', font=('bold', 18), justify=tk.LEFT, bg='darkblue', fg='magenta', bd=0, command=lambda: visitor_switch(visitor_home_btn_indicator, page=visitors_home_page))
    visitor_home_btn.place(x=8, y=40)
    visitor_home_btn_indicator = tk.Label(visitor_options_fm, bg='magenta')
    visitor_home_btn_indicator.place(x=2, y=40, width=4, height=45)

    visitor_id_card_btn = tk.Button(visitor_options_fm, text='ID Card', font=('bold', 18), justify=tk.LEFT, bg='darkblue', fg='magenta', bd=0, command=lambda: visitor_switch(visitor_id_card_btn_indicator, page=visitors_id_page))
    visitor_id_card_btn.place(x=8, y=120)
    visitor_id_card_btn_indicator = tk.Label(visitor_options_fm, bg='royalblue')
    visitor_id_card_btn_indicator.place(x=2, y=120, width=4, height=45)

    visitor_chat_btn = tk.Button(visitor_options_fm, text='Message Staff', font=('bold', 18), justify=tk.LEFT, bg='darkblue', fg='magenta', bd=0, command=lambda: visitor_switch(visitor_chat_btn_indicator, page=visitors_chat_page))
    visitor_chat_btn.place(x=8, y=200)
    visitor_chat_btn_indicator = tk.Label(visitor_options_fm, bg='royalblue')
    visitor_chat_btn_indicator.place(x=2, y=200, width=4, height=45)

    visitor_rules_btn = tk.Button(visitor_options_fm, text='School rules', font=('bold', 18), justify=tk.LEFT, bg='darkblue', fg='magenta', bd=0, command=lambda: visitor_switch(visitor_rules_btn_indicator, page=visitors_rules_page))
    visitor_rules_btn.place(x=8, y=280)
    visitor_rules_btn_indicator = tk.Label(visitor_options_fm, bg='royalblue')
    visitor_rules_btn_indicator.place(x=2, y=280, width=4, height=45)

    #function to destroy the visitor dashboard frame and go back to the welcome page when the logout button is clicked. 
    #also delete the visitor from the database when they log out.
    def logout_visitors():
        delete_visitor(visitor_name)
        visitor_dashboard_fm.destroy()
        root.update()
        welcome_page()

    visitor_logout_btn = tk.Button(visitor_options_fm, text='LOGOUT', font=('bold', 18), justify=tk.LEFT, bg='darkblue', fg='red', bd=0, command=logout_visitors)
    visitor_logout_btn.place(x=8, y=360)
    visitor_logout_btn_indicator = tk.Label(visitor_options_fm, bg='red')
    visitor_logout_btn_indicator.place(x=2, y=360, width=4, height=45)

    visitor_options_fm.place(x=0, y=0, width=200, height=645)

    #function to display the home page for visitors with their details.
    def visitors_home_page():
        visitor_home_page_fm = tk.Frame(visitor_pages_fm)

        visitor_home_page_lbl = tk.Label(visitor_home_page_fm, text='Home Page', font=('comic sans MS', 22, 'bold'), bg='blue', fg='fuchsia')
        visitor_home_page_lbl.place(x=10, y=10)

        visitor_data = get_visitor_details(visitor_name)
        if visitor_data is None:
            no_info_found = tk.Label(visitor_home_page_fm, text="Visitor details not found.", font=("Comic Sans MS", 18), fg="red", bg="white")
            no_info_found.place(x=20, y=60)
            return
        full_name, email, visitor_type, company, reason, visiting, duration, img_path = visitor_data

        pic_frame = tk.Frame(visitor_home_page_fm, bg="blue")
        pic_frame.place(x=20, y=100, width=150, height=150)

        if img_path and os.path.exists(img_path):
            img = Image.open(img_path).resize((140, 140))
            photo = ImageTk.PhotoImage(img)

            pic_label = tk.Label(pic_frame, image=photo, bg="blue")
            pic_label.image = photo
            pic_label.pack()
        else:
            pic_label = tk.Label(pic_frame, text="No Image", bg="lightgray")
            pic_label.pack(fill="both", expand=True)

        welcome_visitor = tk.Label(visitor_home_page_fm, text=f"WELCOME {full_name}", font=("Comic Sans MS", 22, "bold"), fg="darkblue", justify=tk.LEFT, anchor="w", wraplength=450)
        welcome_visitor.place(x=200, y=100)

        info_text = f"""
    Name: {full_name}

    Email: {email}

    Visitor Type: {visitor_type}

    Company: {company}

    Reason: {reason}


    Visiting: {visiting}

    Duration: {duration}
    """

        all_info = tk.Label(visitor_home_page_fm, text=info_text, font=("Comic Sans MS", 14), fg="blue", justify=tk.LEFT, anchor="w", wraplength=450)
        all_info.place(x=180, y=190)

        visitor_home_page_fm.pack(fill=tk.BOTH, expand=True)

    #function to display the visitor id card page with their details.
    def visitors_id_page():
        visitor_id_page_fm = tk.Frame(visitor_pages_fm)

        visitor_id_page_lbl = tk.Label(visitor_id_page_fm, text='ID Card page Page', font=('comic sans MS', 22, 'bold'), bg='blue', fg='fuchsia')
        visitor_id_page_lbl.place(x=10, y=10)

        visitor_data = get_visitor_details(visitor_name)
        if visitor_data is None:
            no_details = tk.Label(visitor_id_page_fm, text="Details not found!", font=("Comic Sans MS", 16), fg="red", bg="white")
            no_details.place(x=20, y=80)
            return

        full_name, email, visitor_type, company, reason, visiting, duration, img_path = visitor_data
        
        
        card_frame = tk.Label(visitor_id_page_fm, image=visitors_card_icon)
        card_frame.place(x=10, y=120)

        visitor_card_name = tk.Label(card_frame, text=f"Visitor Name: {full_name}", font=("Comic Sans MS", 14), bg="#26dcf9", justify=tk.LEFT, anchor="w", wraplength=250 )
        visitor_card_name.place(x=160, y=30)

        visitor_card_type = tk.Label(card_frame, text=f"Visitor Type: {visitor_type}", font=("Comic Sans MS", 14), bg="#26dcf9", justify=tk.LEFT, anchor="w", wraplength=250 )
        visitor_card_type.place(x=160, y=120)

        visitor_card_reason = tk.Label(card_frame, text=f"Reason for Visit: {reason}", font=("Comic Sans MS", 14), bg="#26dcf9", justify=tk.LEFT, anchor="w", wraplength=350 )
        visitor_card_reason.place(x=20, y=180)

        if img_path and os.path.exists(img_path):
            img = Image.open(img_path)
            img = img.resize((120, 120)) 
            visitor_img = ImageTk.PhotoImage(img)
            visitor_img_lbl = tk.Label(card_frame, image=visitor_img, bg="#26dcf9")
            visitor_img_lbl.image = visitor_img
            visitor_img_lbl.place(x=20, y=20)

        else:
            visitor_img_lbl = tk.Label(card_frame, text="No Image", bg="#b7e3ec", font=("Comic Sans MS", 12))
            visitor_img_lbl.place(x=100, y=160)
    
        visitor_id_page_fm.pack(fill=tk.BOTH, expand=True)
    
    #function to display the visitor chat page where they can send messages to ICT staff and view their replies.
    def visitors_chat_page():
        visitor_chat_page_fm = tk.Frame(visitor_pages_fm)

        visitor_chat_page_lbl = tk.Label(visitor_chat_page_fm, text='Chat Page', font=('comic sans MS', 22, 'bold'), bg='blue', fg='fuchsia')
        visitor_chat_page_lbl.place(x=10, y=10)

        visitor_msg_lbl = tk.Label(visitor_chat_page_fm, text='Enter message below;', font=('comic sans MS', 15, 'bold'), bg='darkslateblue', fg='magenta')
        visitor_msg_lbl.place(x=10, y=70)

        visitor_msg_box = ScrolledText(visitor_chat_page_fm, wrap="word", font=("Comic Sans MS", 12), highlightbackground="blue", highlightthickness=3)
        visitor_msg_box.place(x=20, y=130, width=580, height=200)

        def send_message():
            message = visitor_msg_box.get("1.0", "end-1c").strip()

            if message == "":
                message_box("Please type a message first")
                return

            save_visitor_message(visitor_name, message)

            message_box("Your message has been\nsent to ICT staff")
            visitor_msg_box.delete("1.0", "end")

        send_btn = tk.Button(visitor_chat_page_fm, text="Send Message", font=("Comic Sans MS", 14, "bold"), bg="green", fg="white", command=send_message)
        send_btn.place(x=200, y=330, width=200)

        reply_msg_box = ScrolledText(visitor_chat_page_fm, wrap="word", font=("Comic Sans MS", 12), highlightbackground="blue", highlightthickness=3)
        reply_msg_box.place(x=20, y=430, width=580, height=200)

        ict_reply = tk.Label(visitor_chat_page_fm, text='Replys:', font=('comic sans MS', 15, 'bold'), bg='darkslateblue', fg='magenta')
        ict_reply.place(x=10, y=380)

        def load_my_replies(visitor_name):
            connection = sqlite3.connect("visitors.db")
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT reply_text, sent_at
                FROM staff_replies
                WHERE visitor_name = ?
                ORDER BY sent_at DESC
            """, (visitor_name,))

            replies = cursor.fetchall()
            connection.close()

            return replies
        
        replies = load_my_replies(visitor_name)

        reply_msg_box.delete("1.0", "end")

        if not replies:
            reply_msg_box.insert("end", "No replies from ICT staff yet...\n")
        else:
            for reply, time_sent in replies:
                reply_msg_box.insert("end", f"ICT Staff ({time_sent}):\n") 
                reply_msg_box.insert("end", f"{reply}\n")
                reply_msg_box.insert("end", "-" * 40 + "\n")

        reply_msg_box.config(state="disabled")

        visitor_chat_page_fm.pack(fill=tk.BOTH, expand=True)

    def visitor_rules():
        os.startfile("RBS.doc/Visitor_Rules_Rainbow_Bright_School.docx")
    
    #function to display the visitor rules page where they can view the school rules and a map of the school showing important locations. 
    def visitors_rules_page():
        visitor_rules_page_fm = tk.Frame(visitor_pages_fm)

        visitor_rules_page_lbl = tk.Label(visitor_rules_page_fm, text='School Map Page', font=('comic sans MS', 22, 'bold'), bg='blue', fg='fuchsia')
        visitor_rules_page_lbl.place(x=10, y=10)

        rules_btn = tk.Button(visitor_rules_page_fm, text="Visitor Rules", font=("Comic Sans MS", 14, "bold"), bg="darkblue", fg="white", command=visitor_rules)
        rules_btn.place(x=180, y=100, width=250, height=50)

        visitors_area = tk.Label(visitor_rules_page_fm, image=visitors_map)
        visitors_area.place(x=10, y=200)

        visitor_rules_page_fm.pack(fill=tk.BOTH, expand=True)


    visitor_pages_fm = tk.Frame(visitor_dashboard_fm)
    visitor_pages_fm.place(x=210, y=2, width=630, height=630)

    visitors_home_page()

    visitor_dashboard_fm.pack(pady=5)
    visitor_dashboard_fm.pack_propagate(False)
    visitor_dashboard_fm.configure(width=850, height=650)


#create a login page for visitors to access their dashboard with a password entry and a login button. 
def visitor_login_page():
    def attempt_login():
        full_name = id_number_ent.get().strip()
        password = password_ent.get().strip()

        if not full_name or not password:
            message_box("Please enter your full name and password")
            return

        visitor = validate_visitor_login(full_name, password)

        if visitor is None:
            message_box("Invalid name or password")
            return

        visitor_login_page_fm.destroy()
        root.update()
        visitor_dashboard_page(full_name)

    #function to show or hide the password entered in the password entry field when the show/hide button is clicked
    def show_hide_password():
        if password_ent['show'] == '*':
            password_ent.configure(show='')
            show_hide_btn.config(image=unlocked_icon)    
        else:
            password_ent.configure(show='*')
            show_hide_btn.config(image=locked_icon)
    
    def forward_to_welcome_page():
        visitor_login_page_fm.destroy()
        root.update()
        welcome_page()

    visitor_login_page_fm = tk.Frame(root, highlightbackground='blue', highlightthickness=4)
    root.update_idletasks()
    visitor_login_page_fm.place(relx=0.5,  rely=0.5, anchor="center", width=420, height=440)

    heading_lb = tk.Label( visitor_login_page_fm, text='visitor login page', bg="blue", fg='white', font=('Bold', 20))
    heading_lb.place(x=0, y=0, width=412)
    
    back_btn =tk.Button(visitor_login_page_fm, text='⬅', font=('Bold', 25), fg='indigo', bd=0, command=forward_to_welcome_page)
    back_btn.place(x=5, y=40)

    visitor_icon_lb = tk.Label( visitor_login_page_fm, image=visitor_login_page_icon)
    visitor_icon_lb.place(x=150, y=40)

    name_lb = tk.Label(visitor_login_page_fm, text='Enter Full Name' , font=('Bold', 17), fg='blue')
    name_lb.place(x=80, y=160)

    id_number_ent = tk.Entry(visitor_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='blue', highlightbackground='gray', highlightthickness=3)
    id_number_ent.place(x=80, y=190)

    password_lb = tk.Label(visitor_login_page_fm, text='Enter Password' , font=('Bold', 17), fg='blue')
    password_lb.place(x=80, y=260)

    password_ent = tk.Entry(visitor_login_page_fm, font=('Bold', 17), justify=tk.CENTER, highlightcolor='blue', highlightbackground='gray', highlightthickness=3, show='*')
    password_ent.place(x=80, y=290)

    show_hide_btn = tk.Button(visitor_login_page_fm, image=locked_icon, bd=0, command=show_hide_password)
    show_hide_btn.place(x=350, y=280)

    login_btn = tk.Button(visitor_login_page_fm, text='LOGIN', font=('Bold', 15), bg='blue', fg='white', command=attempt_login)
    login_btn.place(x=95, y=340, width=200, height=40)
        
student_gender = tk.StringVar()
class_list = ['year1', 'year2', 'year3', 'year4', 'year5', 'year6', 'year7', 'year8', 'year9', 'year10', 'year11', 'year12', 'year13' ]

#function to create a pop up window for selecting subjects for year 12 and year 13 students. 
#the pop up should have a list of all subjects with checkboxes and a confirm button. 
#the user should only be able to select 3 subjects and if they try to select more than 3, show a warning message. 
# when the confirm button is clicked, the selected subjects should be saved and the pop up should close.
def subject_popup():

    popup = tk.Toplevel(root)
    popup.title("Select Subjects")
    popup.geometry("400x450")
    popup.resizable(False, False)

    popup.transient(root)    
    popup.grab_set()         
    popup.focus_force()

    pop_up_lbl = tk.Label(popup, text="Select exactly 3 subjects", font=("Bold", 14), fg="darkblue")
    pop_up_lbl.place(x=30, y=10)

    canvas = tk.Canvas(popup)
    scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
    frame = tk.Frame(canvas)

    frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=frame, anchor="nw")
    canvas.place(x=10, y=50, width=260, height=240)

    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.place(x=270, y=50, height=240)

    subject_vars.clear()
    temp_selected = []

    def toggle_subject():
        chosen = [s for s, v in subject_vars if v.get()]

        if len(chosen) > 3:
            for s, v in subject_vars:
                if v.get() and s not in temp_selected:
                    v.set(0)
                    break
            message_box("You can only select 3 subjects")
            return

        temp_selected[:] = chosen

    for subject in ALL_SUBJECTS:
        var = tk.IntVar()
        tk.Checkbutton(frame, text=subject, variable=var, command=toggle_subject).pack(anchor="w")

        subject_vars.append((subject, var))

    def confirm():
        if len(temp_selected) != 3:
            message_box("Please select exactly 3 subjects")
            return

        selected_subjects[:] = temp_selected
        popup.destroy()

        message_box(
            "Subjects selected successfully:\n\n" +
            ", ".join(selected_subjects)
        )

    pop_up_confirm_btn = tk.Button(popup, text="Confirm", font=("Bold", 12), bg="limegreen", command=confirm)
    pop_up_confirm_btn.place(x=90, y=300, width=120, height=35)

#function to create a page for adding new students to the school database.
def add_student_page():
    
    house_selected = tk.BooleanVar(value=False)
    selected_house = tk.StringVar(value="")

    pic_path = tk.StringVar()
    pic_path.set('')

    def update_subject_selection(event=None):
        year = select_class_btn.get().strip().lower()

        if year in ["year12", "year13"]:
            subject_popup()
        else:
            selected_subjects.clear()
    
    def open_pic():
        path = askopenfilename()

        if path:
            
            img = ImageTk.PhotoImage(Image.open(path). resize((100, 100)))
            pic_path.set(path)

            add_pic_btn.configure(image=img)
            add_pic_btn.image = img

    
    def forward_to_welcome_page():
        
        ans = confirmation_box(message = 'Do you Want To Leave \n Resgistration Form?')
        if ans:
            add_student_page_fm.destroy()
            root.update()
            welcome_page()
    
    def remove_highlight_warning(entry):
        if entry['highlightbackground'] != 'green':
            if entry.get()!= '':
                entry.config(highlightcolor='limegreen', highlightbackground='green')

    #function to check if the email entered is in a valid format using regular expressions.
    def check_invvalid_email(email):

        pattern = r"^[_a-z0-9-]+(\.[_a-z0-9-]+)*@[a-z0-9-]+(\.[_a-z0-9-]+)*(\.[a-z]{2,4})$"
        match = re.match(pattern=pattern, string=email)

        return match

    #function to generate a random 6 digit id number for the student and check if it already exists in the database. 
    # if it does, generate a new one until a unique id is generated.
    def generate_id_number():
        generated_id = ''

        for r in range(6):
            generated_id += str(random.randint(0, 9))
        
        if not check_id_already_exists(id_number=generated_id):
            student_id.config(state=tk.NORMAL)
            student_id.delete(0, tk.END)
            student_id.insert(tk.END, generated_id)
            student_id.config(state='readonly')

        else:
            generate_id_number()

    
    def check_input_valdidation():
        #check if any of the required fields are empty and if so, highlight the empty fields and show a warning message.
        if student_name_ent.get() == '':
            student_name_ent.config(highlightcolor='violet', highlightbackground='violet')

            student_age_ent.focus
            message_box(message='Student Full Name is required')
            return

        elif student_age_ent.get() == '':
            student_age_ent.config(highlightcolor='violet', highlightbackground='violet')

            student_age_ent.focus()
            message_box('Student age is required')
            return

        elif student_contact_ent.get() == '':
            student_contact_ent.config(highlightcolor='violet', highlightbackground='violet')

            student_contact_ent.focus()
            message_box('Student contact is required')
            return

        elif select_class_btn.get() == '':
            select_class_btn.focus()
            message_box('student class is required')
            return

        elif student_email_ent.get() == '':
            student_email_ent.config(highlightcolor='violet', highlightbackground='violet')

            student_email_ent.focus()
            message_box('Student email is required')
            return
        
        elif select_class_btn.get().strip().lower() in ["year12", "year13"]:
            if len(selected_subjects) != 3:
                message_box(
                    f"Please choose exactly 3 subjects.\n\nCurrently selected:\n"
                    + (", ".join(selected_subjects) if selected_subjects else "None")
                )
                return

        elif not check_invvalid_email(email=student_email_ent.get().lower()):
            student_email_ent.config(highlightcolor='violet', highlightbackground='violet')

            student_email_ent.focus()
            message_box(message='Please Enter Valid \n Student email address')
            return
        
        elif not house_selected.get():
            message_box("Please generate a school house before submitting.")
            return

        elif account_password_ent.get() == '':
            account_password_ent.config(highlightcolor='violet', highlightbackground='violet')

            account_password_ent.focus()
            message_box('Student password is required')
            return
        
        pic_bytes = b''
        #check if a picture has been selected and if so, read the picture file and convert it to bytes. I
        # If no picture has been selected, use a default picture and convert it to bytes.
        if pic_path.get() != '':

            resize_pic = Image.open(pic_path.get()).resize((100,100))
            resize_pic.save('team_pic.png')
            read_data = open('team_pic.png', 'rb')
            pic_bytes = read_data.read()
            read_data.close()
                 
        else:
            read_data = open('smkimg/studenti.png', 'rb')
            pic_bytes = read_data.read()
            read_data.close()
            pic_path.set('smkimg/studenti.png')

                
        add_data(
            id_number=student_id.get(),
            password=account_password_ent.get(),
            name=student_name_ent.get(),
            age=student_age_ent.get(),
            gender=student_gender.get(),
            phone_number=student_contact_ent.get(),
            student_class=select_class_btn.get(),
            email=student_email_ent.get(),
            house=selected_house.get(),
            pic_data=pic_bytes
            )        
        # if the student is in year 12 or year 13, save their selected subjects as well.
        if select_class_btn.get().strip().lower() in ["year12", "year13"]:
            if len(selected_subjects) == 3:
                save_sixth_form_subjects(
                    student_id=student_id.get(),
                    student_name=student_name_ent.get(),
                    year=select_class_btn.get(),
                    subjects=selected_subjects
                )   

        data = f"""
{student_id.get()}
{student_name_ent.get()}
{student_gender.get()}
{student_age_ent.get()}
{select_class_btn.get()}
{selected_house.get()}
{student_email_ent.get()}
"""
        get_student_card = draw_student_card(student_pic_path=pic_path.get(), student_data=data)

        student_card_page(student_card_obj=get_student_card)

        add_student_page_fm.destroy()
        root.update()

        message_box('Account Successful Created')


    add_student_page_fm = tk.Frame(root, highlightbackground='limegreen', highlightthickness=3)
    root.update_idletasks()
    add_student_page_fm.place(relx=0.5,  rely=0.5, anchor="center", width=480, height=580)

    add_pic_section_fm = tk.Frame(add_student_page_fm, highlightbackground='limegreen', highlightthickness=2)

    add_pic_btn = tk.Button(add_pic_section_fm, image=add_student_pic_icon, command=open_pic)
    add_pic_btn.pack()

    add_pic_section_fm.place(x=5, y=5, width=105, height=105)

    student_name_lb = tk.Label(add_student_page_fm, text='Enter Student Full Name.', font=('Bold', 12))
    student_name_lb.place(x=5, y=110)

    student_name_ent = tk.Entry(add_student_page_fm, font=("Bold", 15), highlightcolor='limegreen', highlightbackground='green', highlightthickness=2)
    student_name_ent.place(x=5, y=140, width=180)
    student_name_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=student_name_ent))

    student_gender_lb = tk.Label(add_student_page_fm, text='select student gender.', font=('Bold', 12))
    student_gender_lb.place(x=5, y=175)

    male_gender_btn = tk.Radiobutton(add_student_page_fm, text='Male', font=('Bold', 12), variable=student_gender, value='Male')
    male_gender_btn.place(x=5, y=195)

    female_gender_btn = tk.Radiobutton(add_student_page_fm, text='Female', font=('Bold', 12), variable=student_gender, value='female')
    female_gender_btn.place(x=75, y=195)

    other_gender_btn = tk.Radiobutton(add_student_page_fm, text='Other', font=('Bold', 12), variable=student_gender, value='other')
    other_gender_btn.place(x=5, y=225)

    student_gender.set('Male')

    student_age_lb = tk.Label(add_student_page_fm, text='Enter Student Age', font=('Bold', 12))
    student_age_lb.place(x=5, y=245)

    student_age_ent = tk.Entry(add_student_page_fm, font=("Bold", 15), highlightcolor='limegreen', highlightbackground='green', highlightthickness=2)
    student_age_ent.place(x=5, y=270, width=180)
    student_age_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=student_age_ent))

    student_contact_lb = tk.Label(add_student_page_fm, text='Enter Contact number', font=('Bold', 12))
    student_contact_lb.place(x=5, y=310)

    student_contact_ent = tk.Entry(add_student_page_fm, font=("Bold", 15), highlightcolor='limegreen', highlightbackground='green', highlightthickness=2)
    student_contact_ent.place(x=5, y=340, width=180)
    student_contact_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=student_contact_ent))

    student_class_lb = tk.Label(add_student_page_fm, text='Select Student class', font=('Bold', 12))
    student_class_lb.place(x=5, y=375)

    select_class_btn = Combobox(add_student_page_fm, font=('Bold', 15), state='readonly', values=class_list)
    select_class_btn.place(x=5, y=395, width=180, height=30)
    select_class_btn.bind("<<ComboboxSelected>>", update_subject_selection)

    student_house_lb = tk.Label(add_student_page_fm, text="House: Not assigned", font=('Bold', 12), fg='indigo')
    student_house_lb.place(x=235, y=145)

    student_house_img_lb = tk.Label(add_student_page_fm)
    student_house_img_lb.place(x=235, y=175)

    house_images = {
        "Dragon": "smkimg/dragon.png",
        "Phoenix": "smkimg/phoenix.png",
        "Griffin": "smkimg/griffin.png",
        "Pegasus": "smkimg/pegasus.png",
        "Fairy": "smkimg/fairies.png",
        "Kraken": "smkimg/kraken.png",
        "Unicorn": "smkimg/unicorn.png",
    }

    #function to assign a random house to the student when the generate house button is clicked and display the assigned house and its image on the page.
    def assign_random_house():
        houses = [
            "Dragon",
            "Phoenix",
            "Griffin",
            "Pegasus",
            "Fairy",
            "Kraken",
            "Unicorn"
        ]
        houses = list(house_images.keys())
        result = random.choice(houses)

        selected_house.set(result)
        house_selected.set(True)

        student_house_lb.config(text=f"House: {result}")

        img_path = house_images[result]
        img = Image.open(img_path).resize((180, 120), Image.Resampling.LANCZOS)
        house_img = ImageTk.PhotoImage(img)

        student_house_img_lb.config(image=house_img)
        student_house_img_lb.image = house_img

        messagebox.showinfo(
            "House Assigned",
            f"You have been sorted into:\n\n{result}"
        )

        add_school_house.config(state="disabled")

    add_school_house = tk.Button(add_student_page_fm, text='Generate House', font=('Bold', 15), bg='indigo', fg='white', bd=0, command=assign_random_house)
    add_school_house.place(x=235, y=100)


    student_id_lb = tk.Label(add_student_page_fm, text='Student ID Number:', font=('Bold', 12))
    student_id_lb.place(x=240, y=5)

    student_id = tk.Entry(add_student_page_fm, font=('Bold', 18))
    student_id.place(x=390, y=5, width=80)

    student_id.config(state='readonly')

    generate_id_number()

    id_info_lb = tk.Label(add_student_page_fm, text="""Automatically Generated ID Number!
Remember Using This ID Number 
Student will Login Account.""", justify=tk.LEFT)
    id_info_lb.place(x=240, y=35)

    student_email_lb = tk.Label(add_student_page_fm, text='Enter Email Address', font=('Bold', 12))
    student_email_lb.place(x=5, y=430)

    student_email_ent = tk.Entry(add_student_page_fm, font=("Bold", 15), highlightcolor='limegreen', highlightbackground='green', highlightthickness=2)
    student_email_ent.place(x=5, y=450, width=200)
    student_email_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=student_email_ent))

    email_info_lb = tk.Label(add_student_page_fm, text="""Via Email Address Student
Can Recover Account!
In Case Forgetting Password And Also
Student Will get Future Notifications.""", justify=tk.LEFT)
    email_info_lb.place(x=5, y=490)

    account_password_lb = tk.Label(add_student_page_fm, text='Create Account Password.', font=('Bold', 12))
    account_password_lb.place(x=240, y=320)

    account_password_ent = tk.Entry(add_student_page_fm, font=("Bold", 15), highlightcolor='limegreen', highlightbackground='green', highlightthickness=2)
    account_password_ent.place(x=240, y=340, width=200)
    account_password_ent.bind('<KeyRelease>', lambda e: remove_highlight_warning(entry=account_password_ent))

    account_password_info_lb = tk.Label(add_student_page_fm, text="""Via Student Created Password\nAnd Provided Student Id Number\nStudent Can Login Account.""", justify=tk.LEFT)
    account_password_info_lb.place(x=240, y=380)

    home_btn = tk.Button(add_student_page_fm, text='Home', font=('Bold', 15), bg='limegreen', fg='white',bd=0, command=forward_to_welcome_page)
    home_btn.place(x=240, y=450)

    submit_btn = tk.Button(add_student_page_fm, text='Submit', font=('Bold', 15), bg='limegreen', fg='white',bd=0, command=check_input_valdidation)
    submit_btn.place(x=360, y=450)

init_database()
setup_teacher_database()
achievement_database()
java_students_table()
python_students_table()
csharp_students_table()
html_css_students_table()
library_books_table()
book_reservations_table()
borrowed_books_table()
alerts_table()
check_reservation_alerts()
check_borrowed_alerts()
history_table()
group_tutoring_table()
one_one_tutoring_table()
future_careers_table()
visitor_database()
task_db()
auto_unmark_old_done()
security_workers_table()
lost_found_table()
returned_items_table()
confiscated_items_table()

#welcome_page()
#add_student_page()
#forget_password_page()
#student_login_page()
#visitor_dashboard_page('kevin kelly')
staff_dashboard()
#staff_login_page()
#student_card_page()
#student_dashboard(student_id='125751')

root.mainloop()