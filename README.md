# Student, Teacher, and Administrator Portal System

A comprehensive console-based portal system built with Python Object-Oriented Programming (OOP) that includes three user roles: Student, Teacher, and Administrator (Admin).

## Features

### Student Features

- ✅ Enroll in course sections (with capacity restrictions)
- ✅ View academic records and CGPA per semester
- ✅ Plot graphs of academic performance using matplotlib
- ✅ Unenroll from courses
- ✅ Change passwords
- ✅ View teacher profiles
- ✅ 10-15 sample students with unique usernames and passwords

### Teacher Features

- ✅ View salary slips
- ✅ Add, update, and delete personal information (name, qualification, contact)
- ✅ Change passwords
- ✅ 10-15 sample teachers with unique usernames and passwords

### Admin Features

- ✅ Full access to all student and teacher data
- ✅ Auto-generate IDs and passwords for students and teachers during registration
- ✅ View all updates made by teachers
- ✅ Manage enrollments and add/remove users
- ✅ View system statistics (total users, course enrollments, etc.)
- ✅ Access full system logs

## System Requirements

- Python 3.7 or higher
- matplotlib library for plotting
- File handling for data persistence
- Object-Oriented Programming concepts:
  - Inheritance (User → Student, Teacher, Admin)
  - Encapsulation (secure sensitive data)
  - Polymorphism (method overriding where needed)

## Installation

1. **Install Python dependencies:**

   ```bash
   pip install matplotlib
   ```

2. **Run the program:**
   ```bash
   python student_portal_system.py
   ```

## How to Use

### Starting the System

1. Run the program using `python student_portal_system.py`
2. Choose option 1 to login
3. Use the provided sample credentials (see below)

### Sample Login Credentials

#### Admin Account

- **Username:** admin
- **Password:** admin123

#### Student Accounts

- **Username:** student1, **Password:** pass123
- **Username:** student2, **Password:** pass123
- **Username:** student3, **Password:** pass123
- ... (up to student10)

#### Teacher Accounts

- **Username:** teacher1, **Password:** pass123
- **Username:** teacher2, **Password:** pass123
- **Username:** teacher3, **Password:** pass123
- ... (up to teacher10)

### Student Menu Options

1. **View Academic Records** - Display CGPA records by semester
2. **Plot Academic Performance** - Generate matplotlib graphs of CGPA trends
3. **Enroll in Course** - Register for available course sections
4. **Unenroll from Course** - Remove enrollment from courses
5. **View Enrolled Courses** - See all currently enrolled courses
6. **View Teacher Profiles** - Browse teacher information
7. **Change Password** - Update login credentials
8. **Logout** - Exit to main menu

### Teacher Menu Options

1. **View Salary Slips** - Display monthly salary information
2. **Update Personal Information** - Modify name, qualification, contact details
3. **View Personal Information** - Display current profile
4. **Change Password** - Update login credentials
5. **Logout** - Exit to main menu

### Admin Menu Options

1. **Register New Student** - Create new student accounts with auto-generated credentials
2. **Register New Teacher** - Create new teacher accounts with auto-generated credentials
3. **View All Students** - Display all student information
4. **View All Teachers** - Display all teacher information
5. **View System Statistics** - Show system overview (users, courses, enrollments)
6. **View System Logs** - Access administrative activity logs
7. **Manage Course Sections** - Add and manage course offerings
8. **Change Password** - Update login credentials
9. **Logout** - Exit to main menu

## UML Class Diagram

The system includes a comprehensive UML class diagram showing all classes, their relationships, and methods. To view the diagram:

### Option 1: Online PlantUML Viewer

1. Copy the contents of `class_diagram.puml`
2. Go to [PlantUML Online Server](http://www.plantuml.com/plantuml/uml/)
3. Paste the code and view the generated diagram

### Option 2: Local PlantUML Installation

1. Install PlantUML: `pip install plantuml`
2. Install Java (required for PlantUML)
3. Generate the diagram:
   ```bash
   plantuml class_diagram.puml
   ```

### Option 3: VS Code Extension

1. Install the "PlantUML" extension in VS Code
2. Open `class_diagram.puml`
3. Right-click and select "Preview Current Diagram"

## Class Structure

### Core Classes

- **User** - Base class with common user functionality
- **Student** - Inherits from User, manages course enrollments and academic records
- **Teacher** - Inherits from User, manages personal info and salary slips
- **Admin** - Inherits from User, has full system access and logging capabilities

### Supporting Classes

- **CourseSection** - Manages course offerings and student enrollments
- **PortalSystem** - Main system controller handling data persistence and user management
- **StudentMenu/TeacherMenu/AdminMenu** - Role-specific user interfaces

### Key Relationships

- **Inheritance:** Student, Teacher, Admin inherit from User
- **Composition:** PortalSystem manages Users and CourseSections
- **Association:** Students enroll in CourseSections, Teachers teach CourseSections

## Data Persistence

The system uses JSON file storage (`portal_data.json`) to persist:

- User credentials and profiles
- Course data and enrollments
- Academic records
- Salary slips
- System logs

## Security Features

- Password hashing using SHA-256
- Secure password verification
- Role-based access control
- Session management

## Technical Implementation

### OOP Concepts Used

1. **Inheritance:** User base class with specialized Student, Teacher, and Admin subclasses
2. **Encapsulation:** Private attributes with public methods for data access
3. **Polymorphism:** Method overriding in subclasses for role-specific behavior

### Data Structures

- **Lists:** Store academic records, salary slips, enrolled courses
- **Dictionaries:** User management and data persistence
- **Classes:** Object-oriented data modeling

### File Handling

- JSON-based data storage
- Automatic data loading and saving
- Default data initialization

## Sample Data

The system comes pre-loaded with:

- 10 sample students with academic records
- 10 sample teachers with salary slips
- 5 sample course sections
- 1 admin account

## Error Handling

The system includes comprehensive error handling for:

- Invalid login credentials
- Course enrollment conflicts
- Data persistence issues
- User input validation

## Future Enhancements

Potential improvements could include:

- Database integration (SQLite, PostgreSQL)
- Web interface using Flask/Django
- Email notifications
- Advanced reporting features
- Course scheduling system
- Grade management system

## Troubleshooting

### Common Issues

1. **matplotlib not found:** Install with `pip install matplotlib`
2. **Permission errors:** Ensure write permissions in the directory
3. **Data corruption:** Delete `portal_data.json` to reset to default data

### Performance Notes

- The system loads all data into memory for fast access
- For large datasets, consider database implementation
- File I/O operations are optimized for small to medium datasets

## License

This project is created for educational purposes as part of an AI assignment.

**By Faris Salman and Muzammil Abbas**
