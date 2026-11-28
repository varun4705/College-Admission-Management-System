
# College Admission Management System
## Software Testing – Test Case Report

### 1. Registration and Login Testing

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Duplicate registration | Reject existing email | Duplicate email rejected | PASS |
| TC02 | Invalid name | Reject invalid name | Invalid name rejected | PASS |
| TC03 | Invalid email | Reject invalid email | Invalid email rejected | PASS |
| TC04 | Short password | Reject password below 6 characters | Error displayed | PASS |
| TC05 | Incorrect student login | Reject incorrect credentials | Error displayed | PASS |

### 2. Admission Application Testing

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC06 | Invalid phone number | Reject invalid phone | Rejected | PASS |
| TC07 | 11-digit phone number | Reject phone number | Rejected | PASS |
| TC08 | Marks below 0 | Reject marks | Rejected | PASS |
| TC09 | Marks above 100 | Reject marks | Rejected | PASS |
| TC10 | Short address | Reject short address | Rejected | PASS |

### 3. Access Control Testing

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC11 | Access dashboard without login | Redirect to login | Redirected | PASS |
| TC12 | Access admin dashboard without login | Redirect to admin login | Redirected | PASS |
| TC13 | Submit duplicate application | Prevent duplicate application | Prevented | PASS |
| TC14 | Incorrect admin credentials | Reject login | Error displayed | PASS |

### 4. Test Summary

- Total test cases: 14
- Passed: 14
- Failed: 0

### 5. Testing Techniques

1. Functional Testing
2. Negative Testing
3. Boundary Value Analysis
4. Equivalence Partitioning
5. Access Control Testing

### 6. Conclusion

The College Admission Management System was tested using 14 test cases. All recorded test cases passed successfully. The application correctly handles student registration, login, admission submissions and administrator operations.
