# Password Strength Checker

Rates a password Weak, Medium, or Strong and gives specific advice
for every rule it misses. The password is read with getpass and is
never printed or saved.

## How the score works
Maximum 6 points:
- Length: 2 points for 12+ characters, 1 point for 8-11
- 1 point each for lowercase, uppercase, digit, special character
- Common passwords are capped at 1 point
- A run of 3+ identical characters loses 1 point

Labels: 0-3 Weak, 4-5 Medium, 6 Strong

## How to run
python3 password_checker.py

## Test results
| Password | Score | Strength | Advice |
| --- | --- | --- | --- |
| password123 | 1/6 | Weak | At least 12 characters, add uppercase, add special character, avoid common passwords |
| 123456 | 1/6 | Weak | At least 12 characters, add lowercase, add uppercase, add special character, avoid common passwords |
| hello | 1/6 | Weak | At least 12 characters, add uppercase, add digit, add special character |
| Hello123 | 4/6 | Medium | At least 12 characters, add special character |
| Hello123!World | 6/6 | Strong | None |
| Tr0ub4dor&3xtra! | 6/6 | Strong | None |
| aaaaaaaaaaaaA1! | 5/6 | Medium | Avoid long runs of the same character |
