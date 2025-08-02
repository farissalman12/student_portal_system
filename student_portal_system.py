import json
import os
import matplotlib.pyplot as plt
from datetime import datetime
import hashlib
import uuid

class User:
    """Base class for all users in the system"""
    
    def __init__(self, user_id, username, password, name, role):
        self.user_id = user_id
        self.username = username
        self.password = self._hash_password(password)
        self.name = name
        self.role = role
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.last_login = None
    
    def _hash_password(self, password):
        """Hash password for security"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password):
        """Verify password"""
        return self.password == self._hash_password(password)
    
    def change_password(self, old_password, new_password):
        """Change user password"""
        if self.verify_password(old_password):
            self.password = self._hash_password(new_password)
            return True
        return False
    
    def to_dict(self):
        """Convert user to dictionary for storage"""
        return {
            'user_id': self.user_id,
            'username': self.username,
            'password': self.password,
            'name': self.name,
            'role': self.role,
            'created_at': self.created_at,
            'last_login': self.last_login
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create user from dictionary"""
        user = cls(data['user_id'], data['username'], '', data['name'], data['role'])
        user.password = data['password']
        user.created_at = data['created_at']
        user.last_login = data['last_login']
        return user

class Student(User):
    """Student class inheriting from User"""
    
    def __init__(self, user_id, username, password, name):
        super().__init__(user_id, username, password, name, "student")
        self.enrolled_courses = []
        self.academic_records = []
        self.cgpa_history = []
    
    def enroll_course(self, course_section):
        """Enroll in a course section"""
        if course_section.add_student(self):
            self.enrolled_courses.append(course_section.course_id)
            return True
        return False
    
    def unenroll_course(self, course_section):
        """Unenroll from a course section"""
        if course_section.remove_student(self):
            if course_section.course_id in self.enrolled_courses:
                self.enrolled_courses.remove(course_section.course_id)
            return True
        return False
    
    def add_academic_record(self, semester, cgpa):
        """Add academic record"""
        record = {
            'semester': semester,
            'cgpa': cgpa,
            'date': datetime.now().strftime("%Y-%m-%d")
        }
        self.academic_records.append(record)
        self.cgpa_history.append(cgpa)
    
    def get_cgpa_trend(self):
        """Get CGPA trend for plotting"""
        semesters = [f"Sem {i+1}" for i in range(len(self.cgpa_history))]
        return semesters, self.cgpa_history
    
    def plot_academic_performance(self):
        """Plot academic performance using matplotlib"""
        if not self.cgpa_history:
            print("No academic records available for plotting.")
            return
        
        semesters, cgpa_values = self.get_cgpa_trend()
        
        plt.figure(figsize=(10, 6))
        plt.plot(semesters, cgpa_values, marker='o', linewidth=2, markersize=8)
        plt.title(f'Academic Performance - {self.name}')
        plt.xlabel('Semester')
        plt.ylabel('CGPA')
        plt.grid(True, alpha=0.3)
        plt.ylim(0, 4.0)
        
        # Add value labels on points
        for i, (sem, cgpa) in enumerate(zip(semesters, cgpa_values)):
            plt.annotate(f'{cgpa:.2f}', (i, cgpa), textcoords="offset points", 
                        xytext=(0,10), ha='center')
        
        plt.tight_layout()
        plt.show()
    
    def view_academic_records(self):
        """View academic records"""
        if not self.academic_records:
            print("No academic records available.")
            return
        
        print(f"\n=== Academic Records for {self.name} ===")
        print(f"{'Semester':<15} {'CGPA':<10} {'Date':<15}")
        print("-" * 40)
        for record in self.academic_records:
            print(f"{record['semester']:<15} {record['cgpa']:<10.2f} {record['date']:<15}")
    
    def to_dict(self):
        """Convert student to dictionary for storage"""
        data = super().to_dict()
        data.update({
            'enrolled_courses': self.enrolled_courses,
            'academic_records': self.academic_records,
            'cgpa_history': self.cgpa_history
        })
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Create student from dictionary"""
        student = cls(data['user_id'], data['username'], '', data['name'])
        student.password = data['password']
        student.created_at = data['created_at']
        student.last_login = data['last_login']
        student.enrolled_courses = data.get('enrolled_courses', [])
        student.academic_records = data.get('academic_records', [])
        student.cgpa_history = data.get('cgpa_history', [])
        return student

class Teacher(User):
    """Teacher class inheriting from User"""
    
    def __init__(self, user_id, username, password, name):
        super().__init__(user_id, username, password, name, "teacher")
        self.qualification = ""
        self.contact = ""
        self.salary = 0
        self.salary_slips = []
        self.courses_teaching = []
    
    def update_personal_info(self, name=None, qualification=None, contact=None):
        """Update personal information"""
        if name:
            self.name = name
        if qualification:
            self.qualification = qualification
        if contact:
            self.contact = contact
        return True
    
    def add_salary_slip(self, month, year, amount):
        """Add salary slip"""
        slip = {
            'month': month,
            'year': year,
            'amount': amount,
            'date': datetime.now().strftime("%Y-%m-%d")
        }
        self.salary_slips.append(slip)
    
    def view_salary_slips(self):
        """View salary slips"""
        if not self.salary_slips:
            print("No salary slips available.")
            return
        
        print(f"\n=== Salary Slips for {self.name} ===")
        print(f"{'Month':<10} {'Year':<8} {'Amount':<12} {'Date':<15}")
        print("-" * 45)
        for slip in self.salary_slips:
            print(f"{slip['month']:<10} {slip['year']:<8} ${slip['amount']:<11,.2f} {slip['date']:<15}")
    
    def to_dict(self):
        """Convert teacher to dictionary for storage"""
        data = super().to_dict()
        data.update({
            'qualification': self.qualification,
            'contact': self.contact,
            'salary': self.salary,
            'salary_slips': self.salary_slips,
            'courses_teaching': self.courses_teaching
        })
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Create teacher from dictionary"""
        teacher = cls(data['user_id'], data['username'], '', data['name'])
        teacher.password = data['password']
        teacher.created_at = data['created_at']
        teacher.last_login = data['last_login']
        teacher.qualification = data.get('qualification', '')
        teacher.contact = data.get('contact', '')
        teacher.salary = data.get('salary', 0)
        teacher.salary_slips = data.get('salary_slips', [])
        teacher.courses_teaching = data.get('courses_teaching', [])
        return teacher

class Admin(User):
    """Admin class inheriting from User"""
    
    def __init__(self, user_id, username, password, name):
        super().__init__(user_id, username, password, name, "admin")
        self.system_logs = []
    
    def add_system_log(self, action, details):
        """Add system log entry"""
        log = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'action': action,
            'details': details
        }
        self.system_logs.append(log)
    
    def view_system_logs(self):
        """View system logs"""
        if not self.system_logs:
            print("No system logs available.")
            return
        
        print(f"\n=== System Logs ===")
        print(f"{'Timestamp':<20} {'Action':<20} {'Details':<30}")
        print("-" * 70)
        for log in self.system_logs[-20:]:  # Show last 20 logs
            print(f"{log['timestamp']:<20} {log['action']:<20} {log['details']:<30}")
    
    def to_dict(self):
        """Convert admin to dictionary for storage"""
        data = super().to_dict()
        data.update({
            'system_logs': self.system_logs
        })
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Create admin from dictionary"""
        admin = cls(data['user_id'], data['username'], '', data['name'])
        admin.password = data['password']
        admin.created_at = data['created_at']
        admin.last_login = data['last_login']
        admin.system_logs = data.get('system_logs', [])
        return admin

class CourseSection:
    """Course section class"""
    
    def __init__(self, course_id, course_name, teacher_id, max_students=30):
        self.course_id = course_id
        self.course_name = course_name
        self.teacher_id = teacher_id
        self.max_students = max_students
        self.enrolled_students = []
        self.is_active = True
    
    def add_student(self, student):
        """Add student to course section"""
        if len(self.enrolled_students) >= self.max_students:
            print(f"Course {self.course_name} is full. Cannot enroll.")
            return False
        if student.user_id not in self.enrolled_students:
            self.enrolled_students.append(student.user_id)
            return True
        return False
    
    def remove_student(self, student):
        """Remove student from course section"""
        if student.user_id in self.enrolled_students:
            self.enrolled_students.remove(student.user_id)
            return True
        return False
    
    def is_full(self):
        """Check if course section is full"""
        return len(self.enrolled_students) >= self.max_students
    
    def get_enrollment_count(self):
        """Get current enrollment count"""
        return len(self.enrolled_students)
    
    def to_dict(self):
        """Convert course section to dictionary"""
        return {
            'course_id': self.course_id,
            'course_name': self.course_name,
            'teacher_id': self.teacher_id,
            'max_students': self.max_students,
            'enrolled_students': self.enrolled_students,
            'is_active': self.is_active
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create course section from dictionary"""
        course = cls(data['course_id'], data['course_name'], data['teacher_id'], data['max_students'])
        course.enrolled_students = data['enrolled_students']
        course.is_active = data['is_active']
        return course

class PortalSystem:
    """Main portal system class"""
    
    def __init__(self):
        self.users = {}
        self.course_sections = {}
        self.current_user = None
        self.data_file = "portal_data.json"
        self.load_data()
    
    def generate_user_id(self, role):
        """Generate unique user ID"""
        prefix = {'student': 'STU', 'teacher': 'TCH', 'admin': 'ADM'}[role]
        return f"{prefix}{str(uuid.uuid4())[:8].upper()}"
    
    def generate_password(self):
        """Generate random password"""
        return str(uuid.uuid4())[:8]
    
    def register_student(self, username, name):
        """Register a new student"""
        if username in [user.username for user in self.users.values()]:
            return None, "Username already exists"
        
        user_id = self.generate_user_id('student')
        password = self.generate_password()
        student = Student(user_id, username, password, name)
        
        self.users[user_id] = student
        self.save_data()
        
        return student, f"Student registered successfully. ID: {user_id}, Password: {password}"
    
    def register_teacher(self, username, name):
        """Register a new teacher"""
        if username in [user.username for user in self.users.values()]:
            return None, "Username already exists"
        
        user_id = self.generate_user_id('teacher')
        password = self.generate_password()
        teacher = Teacher(user_id, username, password, name)
        
        self.users[user_id] = teacher
        self.save_data()
        
        return teacher, f"Teacher registered successfully. ID: {user_id}, Password: {password}"
    
    def login(self, username, password):
        """Login user"""
        for user in self.users.values():
            if user.username == username and user.verify_password(password):
                user.last_login = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.current_user = user
                self.save_data()
                return True
        return False
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
    
    def get_students(self):
        """Get all students"""
        return [user for user in self.users.values() if isinstance(user, Student)]
    
    def get_teachers(self):
        """Get all teachers"""
        return [user for user in self.users.values() if isinstance(user, Teacher)]
    
    def get_admins(self):
        """Get all admins"""
        return [user for user in self.users.values() if isinstance(user, Admin)]
    
    def add_course_section(self, course_id, course_name, teacher_id):
        """Add course section"""
        course = CourseSection(course_id, course_name, teacher_id)
        self.course_sections[course_id] = course
        self.save_data()
        return course
    
    def get_course_sections(self):
        """Get all course sections"""
        return list(self.course_sections.values())
    
    def get_system_statistics(self):
        """Get system statistics"""
        stats = {
            'total_students': len(self.get_students()),
            'total_teachers': len(self.get_teachers()),
            'total_admins': len(self.get_admins()),
            'total_courses': len(self.course_sections),
            'total_enrollments': sum(len(course.enrolled_students) for course in self.course_sections.values())
        }
        return stats
    
    def save_data(self):
        """Save data to file"""
        data = {
            'users': {user_id: user.to_dict() for user_id, user in self.users.items()},
            'course_sections': {course_id: course.to_dict() for course_id, course in self.course_sections.items()}
        }
        
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_data(self):
        """Load data from file"""
        if not os.path.exists(self.data_file):
            self.initialize_default_data()
            return
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Load users
            for user_id, user_data in data.get('users', {}).items():
                if user_data['role'] == 'student':
                    self.users[user_id] = Student.from_dict(user_data)
                elif user_data['role'] == 'teacher':
                    self.users[user_id] = Teacher.from_dict(user_data)
                elif user_data['role'] == 'admin':
                    self.users[user_id] = Admin.from_dict(user_data)
            
            # Load course sections
            for course_id, course_data in data.get('course_sections', {}).items():
                self.course_sections[course_id] = CourseSection.from_dict(course_data)
        
        except Exception as e:
            print(f"Error loading data: {e}")
            self.initialize_default_data()
    
    def initialize_default_data(self):
        """Initialize system with default data"""
        # Create default admin
        admin = Admin("ADM001", "admin", "admin123", "System Administrator")
        self.users["ADM001"] = admin
        
        # Create sample students
        students_data = [
            ("student1", "John Doe", "pass123"),
            ("student2", "Jane Smith", "pass123"),
            ("student3", "Mike Johnson", "pass123"),
            ("student4", "Sarah Wilson", "pass123"),
            ("student5", "David Brown", "pass123"),
            ("student6", "Emily Davis", "pass123"),
            ("student7", "Chris Miller", "pass123"),
            ("student8", "Lisa Garcia", "pass123"),
            ("student9", "Tom Anderson", "pass123"),
            ("student10", "Amy Taylor", "pass123")
        ]
        
        for i, (username, name, password) in enumerate(students_data, 1):
            student = Student(f"STU{i:03d}", username, password, name)
            # Add sample academic records
            student.add_academic_record("Semester 1", 3.2)
            student.add_academic_record("Semester 2", 3.5)
            student.add_academic_record("Semester 3", 3.8)
            self.users[f"STU{i:03d}"] = student
        
        # Create sample teachers
        teachers_data = [
            ("teacher1", "Dr. Robert Wilson", "pass123"),
            ("teacher2", "Prof. Mary Johnson", "pass123"),
            ("teacher3", "Dr. James Davis", "pass123"),
            ("teacher4", "Prof. Linda Brown", "pass123"),
            ("teacher5", "Dr. Michael Smith", "pass123"),
            ("teacher6", "Prof. Patricia Garcia", "pass123"),
            ("teacher7", "Dr. Richard Miller", "pass123"),
            ("teacher8", "Prof. Jennifer Taylor", "pass123"),
            ("teacher9", "Dr. Thomas Anderson", "pass123"),
            ("teacher10", "Prof. Nancy Martinez", "pass123")
        ]
        
        for i, (username, name, password) in enumerate(teachers_data, 1):
            teacher = Teacher(f"TCH{i:03d}", username, password, name)
            # Add sample salary slips
            teacher.add_salary_slip("January", 2024, 5000.00)
            teacher.add_salary_slip("February", 2024, 5000.00)
            teacher.add_salary_slip("March", 2024, 5000.00)
            self.users[f"TCH{i:03d}"] = teacher
        
        # Create sample course sections
        courses_data = [
            ("CS101", "Introduction to Computer Science", "TCH001"),
            ("MATH201", "Calculus I", "TCH002"),
            ("ENG101", "English Composition", "TCH003"),
            ("PHY101", "Physics I", "TCH004"),
            ("CHEM101", "Chemistry I", "TCH005")
        ]
        
        for course_id, course_name, teacher_id in courses_data:
            self.add_course_section(course_id, course_name, teacher_id)
        
        self.save_data()

class StudentMenu:
    """Student menu class"""
    
    def __init__(self, portal_system):
        self.portal = portal_system
    
    def show_menu(self):
        """Show student menu"""
        while True:
            print(f"\n=== Student Portal - Welcome {self.portal.current_user.name} ===")
            print("1. View Academic Records")
            print("2. Plot Academic Performance")
            print("3. Enroll in Course")
            print("4. Unenroll from Course")
            print("5. View Enrolled Courses")
            print("6. View Teacher Profiles")
            print("7. Change Password")
            print("8. Logout")
            print("\n" + "="*50)
            print("By Faris Salman and Muzammil Abbas")
            print("="*50)
            
            choice = input("\nEnter your choice (1-8): ")
            
            if choice == '1':
                self.portal.current_user.view_academic_records()
            elif choice == '2':
                self.portal.current_user.plot_academic_performance()
            elif choice == '3':
                self.enroll_course()
            elif choice == '4':
                self.unenroll_course()
            elif choice == '5':
                self.view_enrolled_courses()
            elif choice == '6':
                self.view_teacher_profiles()
            elif choice == '7':
                self.change_password()
            elif choice == '8':
                self.portal.logout()
                break
            else:
                print("Invalid choice. Please try again.")
    
    def enroll_course(self):
        """Enroll in course"""
        available_courses = [course for course in self.portal.get_course_sections() 
                           if course.is_active and course.course_id not in self.portal.current_user.enrolled_courses]
        
        if not available_courses:
            print("No available courses to enroll.")
            return
        
        print("\nAvailable Courses:")
        for i, course in enumerate(available_courses, 1):
            print(f"{i}. {course.course_name} (ID: {course.course_id}) - {course.get_enrollment_count()}/{course.max_students} enrolled")
        
        try:
            choice = int(input("Enter course number to enroll: ")) - 1
            if 0 <= choice < len(available_courses):
                course = available_courses[choice]
                if self.portal.current_user.enroll_course(course):
                    print(f"Successfully enrolled in {course.course_name}")
                    self.portal.save_data()
                else:
                    print("Failed to enroll in course.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input.")
    
    def unenroll_course(self):
        """Unenroll from course"""
        enrolled_courses = [course for course in self.portal.get_course_sections() 
                          if course.course_id in self.portal.current_user.enrolled_courses]
        
        if not enrolled_courses:
            print("You are not enrolled in any courses.")
            return
        
        print("\nEnrolled Courses:")
        for i, course in enumerate(enrolled_courses, 1):
            print(f"{i}. {course.course_name} (ID: {course.course_id})")
        
        try:
            choice = int(input("Enter course number to unenroll: ")) - 1
            if 0 <= choice < len(enrolled_courses):
                course = enrolled_courses[choice]
                if self.portal.current_user.unenroll_course(course):
                    print(f"Successfully unenrolled from {course.course_name}")
                    self.portal.save_data()
                else:
                    print("Failed to unenroll from course.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input.")
    
    def view_enrolled_courses(self):
        """View enrolled courses"""
        enrolled_courses = [course for course in self.portal.get_course_sections() 
                          if course.course_id in self.portal.current_user.enrolled_courses]
        
        if not enrolled_courses:
            print("You are not enrolled in any courses.")
            return
        
        print(f"\nEnrolled Courses for {self.portal.current_user.name}:")
        print(f"{'Course ID':<12} {'Course Name':<30} {'Teacher':<20}")
        print("-" * 62)
        for course in enrolled_courses:
            teacher = self.portal.users.get(course.teacher_id)
            teacher_name = teacher.name if teacher else "Unknown"
            print(f"{course.course_id:<12} {course.course_name:<30} {teacher_name:<20}")
    
    def view_teacher_profiles(self):
        """View teacher profiles"""
        teachers = self.portal.get_teachers()
        
        if not teachers:
            print("No teachers available.")
            return
        
        print(f"\nTeacher Profiles:")
        print(f"{'ID':<8} {'Name':<25} {'Qualification':<20} {'Contact':<15}")
        print("-" * 68)
        for teacher in teachers:
            print(f"{teacher.user_id:<8} {teacher.name:<25} {teacher.qualification:<20} {teacher.contact:<15}")
    
    def change_password(self):
        """Change password"""
        old_password = input("Enter current password: ")
        new_password = input("Enter new password: ")
        confirm_password = input("Confirm new password: ")
        
        if new_password != confirm_password:
            print("Passwords do not match.")
            return
        
        if self.portal.current_user.change_password(old_password, new_password):
            print("Password changed successfully.")
            self.portal.save_data()
        else:
            print("Current password is incorrect.")

class TeacherMenu:
    """Teacher menu class"""
    
    def __init__(self, portal_system):
        self.portal = portal_system
    
    def show_menu(self):
        """Show teacher menu"""
        while True:
            print(f"\n=== Teacher Portal - Welcome {self.portal.current_user.name} ===")
            print("1. View Salary Slips")
            print("2. Update Personal Information")
            print("3. View Personal Information")
            print("4. Change Password")
            print("5. Logout")
            print("\n" + "="*50)
            print("By Faris Salman and Muzammil Abbas")
            print("="*50)
            
            choice = input("\nEnter your choice (1-5): ")
            
            if choice == '1':
                self.portal.current_user.view_salary_slips()
            elif choice == '2':
                self.update_personal_info()
            elif choice == '3':
                self.view_personal_info()
            elif choice == '4':
                self.change_password()
            elif choice == '5':
                self.portal.logout()
                break
            else:
                print("Invalid choice. Please try again.")
    
    def update_personal_info(self):
        """Update personal information"""
        print("\nCurrent Information:")
        print(f"Name: {self.portal.current_user.name}")
        print(f"Qualification: {self.portal.current_user.qualification}")
        print(f"Contact: {self.portal.current_user.contact}")
        
        print("\nEnter new information (press Enter to keep current):")
        name = input("Name: ").strip()
        qualification = input("Qualification: ").strip()
        contact = input("Contact: ").strip()
        
        name = name if name else None
        qualification = qualification if qualification else None
        contact = contact if contact else None
        
        if self.portal.current_user.update_personal_info(name, qualification, contact):
            print("Personal information updated successfully.")
            self.portal.save_data()
        else:
            print("Failed to update personal information.")
    
    def view_personal_info(self):
        """View personal information"""
        print(f"\nPersonal Information for {self.portal.current_user.name}:")
        print(f"ID: {self.portal.current_user.user_id}")
        print(f"Username: {self.portal.current_user.username}")
        print(f"Name: {self.portal.current_user.name}")
        print(f"Qualification: {self.portal.current_user.qualification}")
        print(f"Contact: {self.portal.current_user.contact}")
        print(f"Created: {self.portal.current_user.created_at}")
        if self.portal.current_user.last_login:
            print(f"Last Login: {self.portal.current_user.last_login}")
    
    def change_password(self):
        """Change password"""
        old_password = input("Enter current password: ")
        new_password = input("Enter new password: ")
        confirm_password = input("Confirm new password: ")
        
        if new_password != confirm_password:
            print("Passwords do not match.")
            return
        
        if self.portal.current_user.change_password(old_password, new_password):
            print("Password changed successfully.")
            self.portal.save_data()
        else:
            print("Current password is incorrect.")

class AdminMenu:
    """Admin menu class"""
    
    def __init__(self, portal_system):
        self.portal = portal_system
    
    def show_menu(self):
        """Show admin menu"""
        while True:
            print(f"\n=== Admin Portal - Welcome {self.portal.current_user.name} ===")
            print("1. Register New Student")
            print("2. Register New Teacher")
            print("3. View All Students")
            print("4. View All Teachers")
            print("5. View System Statistics")
            print("6. View System Logs")
            print("7. Manage Course Sections")
            print("8. Change Password")
            print("9. Logout")
            print("\n" + "="*50)
            print("By Faris Salman and Muzammil Abbas")
            print("="*50)
            
            choice = input("\nEnter your choice (1-9): ")
            
            if choice == '1':
                self.register_student()
            elif choice == '2':
                self.register_teacher()
            elif choice == '3':
                self.view_all_students()
            elif choice == '4':
                self.view_all_teachers()
            elif choice == '5':
                self.view_system_statistics()
            elif choice == '6':
                self.portal.current_user.view_system_logs()
            elif choice == '7':
                self.manage_course_sections()
            elif choice == '8':
                self.change_password()
            elif choice == '9':
                self.portal.logout()
                break
            else:
                print("Invalid choice. Please try again.")
    
    def register_student(self):
        """Register new student"""
        username = input("Enter username: ").strip()
        name = input("Enter full name: ").strip()
        
        if not username or not name:
            print("Username and name are required.")
            return
        
        student, message = self.portal.register_student(username, name)
        if student:
            print(f"Success: {message}")
            self.portal.current_user.add_system_log("Register Student", f"Registered student {username}")
        else:
            print(f"Error: {message}")
    
    def register_teacher(self):
        """Register new teacher"""
        username = input("Enter username: ").strip()
        name = input("Enter full name: ").strip()
        
        if not username or not name:
            print("Username and name are required.")
            return
        
        teacher, message = self.portal.register_teacher(username, name)
        if teacher:
            print(f"Success: {message}")
            self.portal.current_user.add_system_log("Register Teacher", f"Registered teacher {username}")
        else:
            print(f"Error: {message}")
    
    def view_all_students(self):
        """View all students"""
        students = self.portal.get_students()
        
        if not students:
            print("No students found.")
            return
        
        print(f"\nAll Students ({len(students)} total):")
        print(f"{'ID':<8} {'Username':<15} {'Name':<25} {'Enrolled Courses':<15}")
        print("-" * 63)
        for student in students:
            print(f"{student.user_id:<8} {student.username:<15} {student.name:<25} {len(student.enrolled_courses):<15}")
    
    def view_all_teachers(self):
        """View all teachers"""
        teachers = self.portal.get_teachers()
        
        if not teachers:
            print("No teachers found.")
            return
        
        print(f"\nAll Teachers ({len(teachers)} total):")
        print(f"{'ID':<8} {'Username':<15} {'Name':<25} {'Qualification':<20}")
        print("-" * 68)
        for teacher in teachers:
            print(f"{teacher.user_id:<8} {teacher.username:<15} {teacher.name:<25} {teacher.qualification:<20}")
    
    def view_system_statistics(self):
        """View system statistics"""
        stats = self.portal.get_system_statistics()
        
        print(f"\n=== System Statistics ===")
        print(f"Total Students: {stats['total_students']}")
        print(f"Total Teachers: {stats['total_teachers']}")
        print(f"Total Admins: {stats['total_admins']}")
        print(f"Total Courses: {stats['total_courses']}")
        print(f"Total Enrollments: {stats['total_enrollments']}")
    
    def manage_course_sections(self):
        """Manage course sections"""
        while True:
            print(f"\n=== Course Section Management ===")
            print("1. View All Course Sections")
            print("2. Add New Course Section")
            print("3. Back to Admin Menu")
            print("\n" + "="*50)
            print("By Faris Salman and Muzammil Abbas")
            print("="*50)
            
            choice = input("\nEnter your choice (1-3): ")
            
            if choice == '1':
                self.view_course_sections()
            elif choice == '2':
                self.add_course_section()
            elif choice == '3':
                break
            else:
                print("Invalid choice. Please try again.")
    
    def view_course_sections(self):
        """View all course sections"""
        courses = self.portal.get_course_sections()
        
        if not courses:
            print("No course sections found.")
            return
        
        print(f"\nAll Course Sections ({len(courses)} total):")
        print(f"{'Course ID':<12} {'Course Name':<30} {'Teacher':<20} {'Enrolled':<10}")
        print("-" * 72)
        for course in courses:
            teacher = self.portal.users.get(course.teacher_id)
            teacher_name = teacher.name if teacher else "Unknown"
            print(f"{course.course_id:<12} {course.course_name:<30} {teacher_name:<20} {course.get_enrollment_count():<10}")
    
    def add_course_section(self):
        """Add new course section"""
        course_id = input("Enter course ID: ").strip()
        course_name = input("Enter course name: ").strip()
        teacher_id = input("Enter teacher ID: ").strip()
        
        if not course_id or not course_name or not teacher_id:
            print("All fields are required.")
            return
        
        if course_id in self.portal.course_sections:
            print("Course ID already exists.")
            return
        
        if teacher_id not in self.portal.users or not isinstance(self.portal.users[teacher_id], Teacher):
            print("Teacher ID not found or invalid.")
            return
        
        course = self.portal.add_course_section(course_id, course_name, teacher_id)
        print(f"Course section '{course_name}' added successfully.")
        self.portal.current_user.add_system_log("Add Course", f"Added course {course_id}")
    
    def change_password(self):
        """Change password"""
        old_password = input("Enter current password: ")
        new_password = input("Enter new password: ")
        confirm_password = input("Confirm new password: ")
        
        if new_password != confirm_password:
            print("Passwords do not match.")
            return
        
        if self.portal.current_user.change_password(old_password, new_password):
            print("Password changed successfully.")
            self.portal.save_data()
        else:
            print("Current password is incorrect.")

def main():
    """Main function"""
    portal = PortalSystem()
    
    print("=== Student, Teacher, and Administrator Portal System ===")
    print("Welcome to the Portal System!")
    print("\n" + "="*50)
    print("By Faris Salman and Muzammil Abbas")
    print("="*50)
    
    while True:
        print(f"\n{'='*50}")
        print("1. Login")
        print("2. Exit")
        print("\n" + "="*50)
        print("By Faris Salman and Muzammil Abbas")
        print("="*50)
        
        choice = input("\nEnter your choice (1-2): ")
        
        if choice == '1':
            username = input("Username: ")
            password = input("Password: ")
            
            if portal.login(username, password):
                print(f"Welcome, {portal.current_user.name}!")
                
                if isinstance(portal.current_user, Student):
                    student_menu = StudentMenu(portal)
                    student_menu.show_menu()
                elif isinstance(portal.current_user, Teacher):
                    teacher_menu = TeacherMenu(portal)
                    teacher_menu.show_menu()
                elif isinstance(portal.current_user, Admin):
                    admin_menu = AdminMenu(portal)
                    admin_menu.show_menu()
            else:
                print("Invalid username or password.")
        
        elif choice == '2':
            print("Thank you for using the Portal System!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main() 