# College Admission Management System

## 1. Project Overview

The College Admission Management System is a web-based application developed as part of a Software Testing academic project.

It allows students to register, log in, submit college admission applications and track their application status. Administrators can view applications and approve or reject them.

## 2. Objectives

- Develop a simple online college admission portal.
- Provide student registration and login functionality.
- Allow students to submit admission applications.
- Enable administrators to manage applications.
- Perform different software testing techniques to verify application functionality.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Web page structure |
| CSS | Website styling |
| JavaScript | Client-side interaction |
| SQLite | Database |
| VS Code | Development environment |
| Git and GitHub | Version control |

## 4. Main Features

### Student Module
- Student registration
- Student login
- Admission application submission
- Application status tracking
- Student logout

### Admin Module
- Admin login
- View student applications
- Approve admission applications
- Reject admission applications

## 5. Software Testing

The application was tested using the following techniques:

1. Functional Testing
2. Negative Testing
3. Boundary Value Analysis
4. Equivalence Partitioning
5. Access Control Testing

A total of 14 test cases were recorded and executed.

Refer to the `testing` folder for the test case report and defect report.

## 6. Project Structure

```text
College-Admission-Management-System/
│
├── application/
│   ├── app.py
│   ├── database.py
│   ├── admission.db
│   ├── templates/
│   │   ├── index.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── application.html
│   │   ├── dashboard.html
│   │   └── admin.html
│   │
│   └── static/
│       ├── style.css
│       └── script.js
│
├── testing/
│   ├── test_cases.md
│   └── defect_report.md
│
├── screenshots/
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd College-Admission-Management-System
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source venv/Scripts/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python application/app.py
```

### Step 7: Open in browser

```text
http://127.0.0.1:5000
```

## 8. Admin Login

For this academic demonstration, the default admin credentials are:

- Username: admin
- Password: admin123

These are demonstration credentials and should be changed before any real deployment.

## 9. Testing Results

| Metric | Result |
|---|---:|
| Total test cases | 14 |
| Passed | 14 |
| Failed | 0 |

## 10. Conclusion

The College Admission Management System was developed and tested successfully. The project demonstrates the application of software testing techniques, test case design, defect tracking and functional verification of a web-based application.

## 11. Academic Project

**Subject:** Software Testing

**Project:** College Admission Management System
