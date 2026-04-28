from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.admin import AdminUser
from app.models.course import Course, Subject
from app.models.user import ROLE_ADMIN, ROLE_STAFF, ROLE_STUDENT, ROLE_TEACHER, User
from app.services.security import hash_password


SEED_USERS = [
    {
        "username": "admin",
        "email": "admin@examforge.local",
        "password": "ExamForge@123",
        "full_name": "ExamForge Administrator",
        "role": ROLE_ADMIN,
    },
    {
        "username": "teacher",
        "email": "teacher@examforge.local",
        "password": "Teacher@123",
        "full_name": "Demo Teacher",
        "role": ROLE_TEACHER,
    },
    {
        "username": "student",
        "email": "student@examforge.local",
        "password": "Student@123",
        "full_name": "Demo Student",
        "role": ROLE_STUDENT,
    },
    {
        "username": "staff",
        "email": "staff@examforge.local",
        "password": "Staff@123",
        "full_name": "Demo Staff",
        "role": ROLE_STAFF,
    },
]


def seed_users(db: Session) -> None:
    for entry in SEED_USERS:
        existing = (
            db.query(User)
            .filter(or_(User.username == entry["username"], User.email == entry["email"]))
            .first()
        )
        if existing:
            existing.email = entry["email"]
            existing.full_name = entry["full_name"]
            existing.role = entry["role"]
            existing.is_active = True
            existing.password_hash = hash_password(entry["password"])
            continue
        db.add(
            User(
                username=entry["username"],
                email=entry["email"],
                password_hash=hash_password(entry["password"]),
                full_name=entry["full_name"],
                role=entry["role"],
                is_active=True,
            )
        )
    db.flush()


def seed_demo_catalog(db: Session) -> None:
    seed_users(db)

    admin = db.query(AdminUser).filter(AdminUser.username == "admin").first()
    if not admin:
        db.add(
            AdminUser(
                username="admin",
                password_hash=hash_password("ExamForge@123"),
                full_name="ExamForge Administrator",
                is_active=True,
            )
        )
        db.flush()

    catalog = [
        {
            "name": "Bachelor of Computer Applications",
            "code": "BCA",
            "description": "Undergraduate computer applications program",
            "subjects": [
                ("Data Structures", "DS"),
                ("Operating Systems", "OS"),
                ("Database Management Systems", "DBMS"),
                ("Computer Networks", "CN"),
                ("Software Engineering", "SE"),
            ],
        },
        {
            "name": "Bachelor of Technology in Computer Science",
            "code": "BTECH-CSE",
            "description": "Engineering-focused computer science program",
            "subjects": [
                ("Algorithms", "ALGO"),
                ("Compiler Design", "CD"),
                ("Artificial Intelligence", "AI"),
                ("Machine Learning", "ML"),
                ("Cloud Computing", "CC"),
            ],
        },
        {
            "name": "Bachelor of Science in Mathematics",
            "code": "BSC-MATH",
            "description": "Undergraduate mathematics program",
            "subjects": [
                ("Calculus", "CALC"),
                ("Linear Algebra", "LA"),
                ("Probability", "PROB"),
                ("Statistics", "STAT"),
                ("Discrete Mathematics", "DM"),
            ],
        },
        {
            "name": "Bachelor of Commerce",
            "code": "BCOM",
            "description": "Commerce and finance program",
            "subjects": [
                ("Financial Accounting", "FA"),
                ("Business Economics", "BE"),
                ("Corporate Law", "CL"),
                ("Cost Accounting", "CA"),
                ("Taxation", "TAX"),
            ],
        },
        {
            "name": "Class 9",
            "code": "CLASS-9",
            "description": "Secondary school academic track for grade 9",
            "subjects": [
                ("Mathematics", "MATH"),
                ("Science", "SCI"),
                ("English", "ENG"),
                ("Social Science", "SST"),
                ("Computer Applications", "CA"),
            ],
        },
        {
            "name": "Class 10",
            "code": "CLASS-10",
            "description": "Board exam preparation track for grade 10",
            "subjects": [
                ("Mathematics", "MATH"),
                ("Science", "SCI"),
                ("English", "ENG"),
                ("Social Science", "SST"),
                ("Information Technology", "IT"),
            ],
        },
        {
            "name": "Class 11 Science",
            "code": "CLASS-11-SCI",
            "description": "Senior secondary science stream for grade 11",
            "subjects": [
                ("Physics", "PHY"),
                ("Chemistry", "CHEM"),
                ("Mathematics", "MATH"),
                ("Biology", "BIO"),
                ("Computer Science", "CS"),
            ],
        },
        {
            "name": "Class 12 Science",
            "code": "CLASS-12-SCI",
            "description": "Senior secondary science stream for grade 12",
            "subjects": [
                ("Physics", "PHY"),
                ("Chemistry", "CHEM"),
                ("Mathematics", "MATH"),
                ("Biology", "BIO"),
                ("Computer Science", "CS"),
            ],
        },
        {
            "name": "Class 11 Commerce",
            "code": "CLASS-11-COM",
            "description": "Senior secondary commerce stream for grade 11",
            "subjects": [
                ("Accountancy", "ACC"),
                ("Business Studies", "BST"),
                ("Economics", "ECO"),
                ("English", "ENG"),
                ("Mathematics", "MATH"),
            ],
        },
        {
            "name": "Class 12 Commerce",
            "code": "CLASS-12-COM",
            "description": "Senior secondary commerce stream for grade 12",
            "subjects": [
                ("Accountancy", "ACC"),
                ("Business Studies", "BST"),
                ("Economics", "ECO"),
                ("English", "ENG"),
                ("Informatics Practices", "IP"),
            ],
        },
    ]

    for entry in catalog:
        course = (
            db.query(Course)
            .filter(or_(Course.code == entry["code"], Course.name == entry["name"]))
            .first()
        )
        if not course:
            course = Course(
                name=entry["name"],
                code=entry["code"],
                description=entry["description"],
            )
            db.add(course)
            db.flush()
        else:
            course.name = entry["name"]
            course.code = entry["code"]
            course.description = entry["description"]

        existing_subject_codes = {
            subject.code for subject in db.query(Subject).filter(Subject.course_id == course.id).all()
        }
        for subject_name, subject_code in entry["subjects"]:
            if subject_code in existing_subject_codes:
                continue
            db.add(
                Subject(
                    course_id=course.id,
                    name=subject_name,
                    code=subject_code,
                    description=f"{subject_name} for {entry['name']}",
                )
            )

    db.commit()
