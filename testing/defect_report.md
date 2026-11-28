
# College Admission Management System
## Defect Report

### 1. Introduction

This document records defects and issues identified during the development and testing of the College Admission Management System.

### 2. Defect Log

| Defect ID | Issue | Severity | Resolution | Status |
|---|---|---|---|---|
| DEF01 | HTML template file was not found by Flask | High | Checked and corrected the template folder structure | Retest required |
| DEF02 | Application website was inaccessible when Flask server stopped | Medium | Restarted the Flask development server | Resolved |
| DEF03 | Website initially displayed without CSS styling | Medium | Checked the static folder and CSS loading | Retest required |

### 3. Defect Classification

- High: Issue prevents an important application feature from working.
- Medium: Issue affects application accessibility or appearance.
- Low: Minor visual or usability issue.

### 4. Retesting

After making corrections, the application was tested again.

The student registration, login, application submission, admin login and approval workflows were successfully demonstrated.

### 5. Conclusion

Defects and configuration issues were recorded during development. Corrections were made where applicable, followed by functional testing and retesting.
