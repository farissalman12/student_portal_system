#!/usr/bin/env python3
"""
Demonstration script for the Student, Teacher, and Administrator Portal System
This script shows the key features and functionality of the system.
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from student_portal_system import PortalSystem, Student, Teacher, Admin, CourseSection

def demonstrate_system():
    """Demonstrate the key features of the portal system"""
    
    print("=== Student, Teacher, and Administrator Portal System Demo ===")
    print("By Faris Salman and Muzammil Abbas")
    print("="*60 + "\n")
    
    # Initialize the portal system
    portal = PortalSystem()
    
    print("1. System Initialization")
    print("   - Portal system initialized with default data")
    print("   - 10 sample students with academic records")
    print("   - 10 sample teachers with salary slips")
    print("   - 5 sample course sections")
    print("   - 1 admin account")
    print()
    
    # Show system statistics
    stats = portal.get_system_statistics()
    print("2. System Statistics:")
    print(f"   - Total Students: {stats['total_students']}")
    print(f"   - Total Teachers: {stats['total_teachers']}")
    print(f"   - Total Admins: {stats['total_admins']}")
    print(f"   - Total Courses: {stats['total_courses']}")
    print(f"   - Total Enrollments: {stats['total_enrollments']}")
    print()
    
    # Demonstrate student features
    print("3. Student Features Demo:")
    students = portal.get_students()
    if students:
        student = students[0]  # Get first student
        print(f"   - Student: {student.name} (ID: {student.user_id})")
        print(f"   - Username: {student.username}")
        print(f"   - Academic Records: {len(student.academic_records)} records")
        print(f"   - CGPA History: {student.cgpa_history}")
        print()
    
    # Demonstrate teacher features
    print("4. Teacher Features Demo:")
    teachers = portal.get_teachers()
    if teachers:
        teacher = teachers[0]  # Get first teacher
        print(f"   - Teacher: {teacher.name} (ID: {teacher.user_id})")
        print(f"   - Username: {teacher.username}")
        print(f"   - Qualification: {teacher.qualification}")
        print(f"   - Salary Slips: {len(teacher.salary_slips)} records")
        print()
    
    # Demonstrate course sections
    print("5. Course Sections Demo:")
    courses = portal.get_course_sections()
    for course in courses[:3]:  # Show first 3 courses
        print(f"   - Course: {course.course_name} (ID: {course.course_id})")
        print(f"     Enrolled: {course.get_enrollment_count()}/{course.max_students}")
        teacher = portal.users.get(course.teacher_id)
        if teacher:
            print(f"     Teacher: {teacher.name}")
        print()
    
    # Demonstrate admin features
    print("6. Admin Features Demo:")
    admins = portal.get_admins()
    if admins:
        admin = admins[0]  # Get first admin
        print(f"   - Admin: {admin.name} (ID: {admin.user_id})")
        print(f"   - Username: {admin.username}")
        print(f"   - System Logs: {len(admin.system_logs)} entries")
        print()
    
    # Demonstrate OOP concepts
    print("7. Object-Oriented Programming Concepts:")
    print("   - Inheritance: Student, Teacher, Admin inherit from User")
    print("   - Encapsulation: Private attributes with public methods")
    print("   - Polymorphism: Method overriding in subclasses")
    print()
    
    # Demonstrate data persistence
    print("8. Data Persistence:")
    print("   - JSON-based file storage")
    print("   - Automatic data loading and saving")
    print("   - Data file: portal_data.json")
    print()
    
    print("=== Demo Complete ===")
    print("\nTo run the full interactive system:")
    print("python student_portal_system.py")
    print("\nSample login credentials:")
    print("Admin: username='admin', password='admin123'")
    print("Student: username='student1', password='pass123'")
    print("Teacher: username='teacher1', password='pass123'")

def demonstrate_login():
    """Demonstrate login functionality"""
    
    print("\n=== Login Demonstration ===")
    print("By Faris Salman and Muzammil Abbas")
    print("="*40)
    
    portal = PortalSystem()
    
    # Test admin login
    print("Testing Admin Login:")
    if portal.login("admin", "admin123"):
        print("✓ Admin login successful")
        print(f"  Welcome, {portal.current_user.name}!")
        portal.logout()
    else:
        print("✗ Admin login failed")
    
    # Test student login
    print("\nTesting Student Login:")
    if portal.login("student1", "pass123"):
        print("✓ Student login successful")
        print(f"  Welcome, {portal.current_user.name}!")
        print(f"  Academic Records: {len(portal.current_user.academic_records)}")
        portal.logout()
    else:
        print("✗ Student login failed")
    
    # Test teacher login
    print("\nTesting Teacher Login:")
    if portal.login("teacher1", "pass123"):
        print("✓ Teacher login successful")
        print(f"  Welcome, {portal.current_user.name}!")
        print(f"  Salary Slips: {len(portal.current_user.salary_slips)}")
        portal.logout()
    else:
        print("✗ Teacher login failed")
    
    # Test invalid login
    print("\nTesting Invalid Login:")
    if portal.login("invalid", "invalid"):
        print("✗ Invalid login should have failed")
    else:
        print("✓ Invalid login correctly rejected")

if __name__ == "__main__":
    demonstrate_system()
    demonstrate_login() 