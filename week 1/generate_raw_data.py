import csv
import random
import datetime
import os
import uuid

# Configuration
OUTPUT_DIR = "data/raw"
NUM_MEMBERS = 500
NUM_VISITS = 2000
NUM_PAYMENTS = 1500
NUM_TRAINERS = 30
NUM_CLASSES = 60
NUM_BOOKINGS = 1200

# Constants for realistic fake data
FIRST_NAMES = [
    "Ahmed", "Mohamed", "Ali", "Youssef", "Aziz", "Sami", "Karim", "Omar", "Bilel", "Walid",
    "Fatma", "Mariem", "Amira", "Sarra", "Emna", "Hela", "Nour", "Rania", "Salma", "Imen",
    "Jasser", "Khaled", "Hedi", "Skander", "Malek", "Yassine", "Zied", "Mourad", "Ines", "Siwar"
]
LAST_NAMES = [
    "Ben Ali", "Trabelsi", "Gharbi", "Jaziri", "Ayari", "Mebarki", "Saidi", "Hammami", "Dridi",
    "Rezgui", "Bahri", "Amri", "Bouazizi", "Ferjani", "Khelifi", "Louati", "Mansouri", "Abidi", "Sellami"
]

BRANCHES_CLEAN = ["Tunis Lake", "Sousse Corniche", "Sfax Center", "Nabeul Plage", "Bizerte Port"]
# Dirty variations of branches
BRANCHES_DIRTY = BRANCHES_CLEAN + ["tunis lake", "Sousse", "Sfax_Center", "Nabeul", "Bizert"]

SPECIALIZATIONS = ["Yoga", "HIIT", "Pilates", "Zumba", "Strength", "Crossfit", "Cardio"]
CLASS_TYPES = ["Morning Yoga", "Power HIIT", "Pilates Flow", "Zumba Party", "Strength Build", "Crossfit Pro", "Cardio Burn"]

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def random_date(start_year=2022, end_year=2024):
    start = datetime.date(start_year, 1, 1)
    end = datetime.date(end_year, 12, 31)
    return start + datetime.timedelta(days=random.randint(0, (end - start).days))

def dirty_phone():
    r = random.random()
    base = "".join([str(random.randint(0,9)) for _ in range(8)])
    if r < 0.6: return "9" + base[1:]
    if r < 0.8: return "+216 " + base
    if r < 0.9: return "00216" + base
    return base

def dirty_email(name):
    if random.random() < 0.05: return ""
    clean = f"{name.lower().replace(' ', '.')}@gmail.com"
    if random.random() < 0.05: return clean.replace("@", "")
    return clean

def generate_members():
    members = []
    print(f"Generating {NUM_MEMBERS} members...")
    unique_ids = set()
    for _ in range(NUM_MEMBERS):
        member_id = str(uuid.uuid4())[:8]
        if member_id in unique_ids: continue
        unique_ids.add(member_id)
        
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        full_name = f"{fname} {lname}"
        
        if random.random() < 0.02 and members:
            dup = random.choice(members).copy()
            dup['member_id'] = str(uuid.uuid4())[:8]
            members.append(dup)
            continue

        join_date = random_date(2022, 2024)
        gender = "M" if fname in ["Ahmed", "Mohamed", "Ali", "Youssef", "Aziz", "Sami", "Karim", "Omar", "Bilel", "Walid", "Jasser", "Khaled", "Hedi", "Skander", "Malek", "Yassine", "Zied", "Mourad"] else "F"
        if random.random() < 0.05: gender = "Male" if gender == "M" else "Femal"
        if random.random() < 0.02: gender = ""

        m_type = random.choice(["Monthly", "Annual", "6-Month", "Student", "VIP"])
        if random.random() < 0.05: m_type = m_type.upper()
        status = random.choices(["Active", "Cancelled", "Expired"], weights=[0.6, 0.2, 0.2])[0]

        members.append({
            "member_id": member_id, "full_name": full_name, "email": dirty_email(f"{fname}.{lname}"),
            "phone_number": dirty_phone(), "gender": gender, "join_date": join_date,
            "membership_type": m_type, "status": status, "home_branch": random.choice(BRANCHES_DIRTY),
            "birth_year": random.randint(1970, 2005)
        })
    return members

def generate_visits(members):
    visits = []
    print(f"Generating {NUM_VISITS} visits...")
    for _ in range(NUM_VISITS):
        m = random.choice(members)
        visit_date = m['join_date'] + datetime.timedelta(days=random.randint(1, 400))
        if visit_date > datetime.date.today(): continue
        h_in = random.randint(6, 21)
        m_in = random.randint(0, 59)
        check_in = datetime.datetime.combine(visit_date, datetime.time(h_in, m_in))
        duration = random.randint(30, 120)
        check_out = check_in + datetime.timedelta(minutes=duration)
        check_out_str = "" if random.random() < 0.1 else (check_in - datetime.timedelta(minutes=duration)).strftime("%Y-%m-%d %H:%M:%S") if random.random() < 0.02 else check_out.strftime("%Y-%m-%d %H:%M:%S")

        visits.append({
            "visit_id": str(uuid.uuid4())[:8], "member_id": m['member_id'],
            "branch": random.choice(BRANCHES_DIRTY), "check_in_time": check_in.strftime("%Y-%m-%d %H:%M:%S"),
            "check_out_time": check_out_str
        })
    return visits

def generate_payments(members):
    payments = []
    print(f"Generating {NUM_PAYMENTS} payments...")
    for _ in range(NUM_PAYMENTS):
        m = random.choice(members)
        pay_date = m['join_date'] + datetime.timedelta(days=random.randint(0, 365))
        if pay_date > datetime.date.today(): continue
        typ = m['membership_type'].lower()
        amount = 80 if "monthly" in typ else 800 if "annual" in typ else 450 if "6-month" in typ else 60 if "student" in typ else 120 if "vip" in typ else 100
        if random.random() < 0.01: amount = -amount
        if random.random() < 0.01: amount = amount * 10
        payments.append({
            "payment_id": str(uuid.uuid4())[:10], "member_id": m['member_id'],
            "date": pay_date.strftime("%Y-%m-%d"), "amount": amount,
            "payment_method": random.choice(["Cash", "Credit Card", "Bank Transfer"]),
            "membership_type": m['membership_type']
        })
    return payments

def generate_trainers():
    trainers = []
    print(f"Generating {NUM_TRAINERS} trainers...")
    for _ in range(NUM_TRAINERS):
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        spec = random.choice(SPECIALIZATIONS)
        if random.random() < 0.05: spec = "" # Missing specialization
        
        trainers.append({
            "trainer_id": f"TRN-{str(uuid.uuid4())[:5].upper()}",
            "full_name": f"{fname} {lname}",
            "specialization": spec,
            "branch": random.choice(BRANCHES_DIRTY),
            "hire_date": random_date(2020, 2023)
        })
    return trainers

def generate_classes(trainers):
    classes = []
    print(f"Generating {NUM_CLASSES} classes...")
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    slots = ["08:00", "10:00", "12:00", "16:00", "18:00", "19:00", "20:00"]
    
    for _ in range(NUM_CLASSES):
        t = random.choice(trainers)
        classes.append({
            "class_id": f"CLS-{str(uuid.uuid4())[:5].upper()}",
            "class_name": random.choice(CLASS_TYPES),
            "trainer_id": t['trainer_id'],
            "branch": t['branch'], # Class usually at trainer's branch
            "day_of_week": random.choice(days),
            "time_slot": random.choice(slots),
            "max_capacity": random.choice([15, 20, 25, 30])
        })
    return classes

def generate_bookings(members, classes):
    bookings = []
    print(f"Generating {NUM_BOOKINGS} class bookings...")
    for _ in range(NUM_BOOKINGS):
        m = random.choice(members)
        c = random.choice(classes)
        
        # Booking date (random in 2024 for example)
        book_date = random_date(2024, 2024)
        
        # Check if booking date is before member join date (Dirty logic)
        if random.random() < 0.02:
            book_date = m['join_date'] - datetime.timedelta(days=10)
            
        status = random.choices(["Confirmed", "Attended", "No-show"], weights=[0.2, 0.7, 0.1])[0]
        
        bookings.append({
            "booking_id": str(uuid.uuid4())[:10],
            "member_id": m['member_id'],
            "class_id": c['class_id'],
            "status": status,
            "booking_date": book_date.strftime("%Y-%m-%d")
        })
    return bookings

def write_csv(filename, data):
    if not data: return
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"Saved {len(data)} rows to {path}")

def main():
    ensure_dir(OUTPUT_DIR)
    
    members = generate_members()
    visits = generate_visits(members)
    payments = generate_payments(members)
    trainers = generate_trainers()
    classes = generate_classes(trainers)
    bookings = generate_bookings(members, classes)
    
    write_csv("members_raw.csv", members)
    write_csv("visits_raw.csv", visits)
    write_csv("payments_raw.csv", payments)
    write_csv("trainers_raw.csv", trainers)
    write_csv("classes_raw.csv", classes)
    write_csv("bookings_raw.csv", bookings)
    
    print("\n✅ All PulseFit raw datasets generated successfully!")

if __name__ == "__main__":
    main()
