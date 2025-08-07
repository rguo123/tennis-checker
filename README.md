# Tennis Court Availability Checker

A Python tool to check the availability of tennis courts at Roosevelt Island Operating Corporation (RIOC) facilities. This tool automates the process of checking court availability across multiple time slots and courts.

## Features

- Check availability for all 6 tennis courts simultaneously
- Scan multiple time slots in a single run
- Real-time availability status with visual indicators
- Summary report of all available slots
- Easy authentication cookie management

## Prerequisites

- Python 3.6 or higher
- `requests` library

## Installation

1. Clone or download the `court_checker.py` file
2. Install the required dependency:

```bash
pip install requests
```

## Setup

### 1. Get Your Authentication Cookie

Before using the checker, you need to obtain a valid authentication cookie:

1. Go to [RIOC Permits](https://rioc.civicpermits.com/Permits/New)
2. Log in to your account
3. Open Developer Tools (F12 or right-click → Inspect)
4. Go to the **Network** tab
5. Try to make a reservation or check availability on the website
6. Find the request to `/Permits/ConflictCheck`
7. Copy the entire `Cookie` header value

### 2. Update the Cookie

Once you have the cookie, update it in the code:

```python
checker = TennisCourtChecker()
checker.update_auth_cookie("your_cookie_here")
```

## Usage

### Basic Usage

Run the script directly:

```bash
python court_checker.py
```

This will check availability for the default settings (August 9, 2025, 7-10 AM).

### Interactive Usage

You can also use the checker interactively in Python:

```python
from court_checker import TennisCourtChecker

# Create checker instance
checker = TennisCourtChecker()

# Update cookie if needed
checker.update_auth_cookie("your_cookie_here")

# Check availability for a specific date and time range
date = "2025-08-09"  # YYYY-MM-DD format
start_hour = 9       # 9 AM (24-hour format)
end_hour = 12        # 12 PM (exclusive)

results = checker.check_all_courts(date, start_hour, end_hour)
checker.print_summary(results)
```

### Customizing the Check

You can modify the parameters in the `main()` function or create your own script:

```python
# Check different date and time range
date = "2025-08-10"    # Different date
start_hour = 14        # 2 PM
end_hour = 18          # 6 PM (exclusive)

results = checker.check_all_courts(date, start_hour, end_hour)
```

## Understanding the Output

### Real-time Status

The checker provides real-time feedback for each court and time slot:

```
Checking Court 1...
  09:00-10:00: ✅ Available
  10:00-11:00: ❌ Unavailable
  11:00-12:00: ✅ Available
```

### Summary Report

After checking all courts, you'll get a summary:

```
AVAILABILITY SUMMARY
============================================================
Available time slots:
  ✅ Court 1: 09:00-10:00
  ✅ Court 1: 11:00-12:00
  ✅ Court 3: 09:00-10:00
  ✅ Court 5: 10:00-11:00
```

## Court Information

The checker monitors all 6 tennis courts:
- Court 1
- Court 2  
- Court 3
- Court 4
- Court 5
- Court 6

## Troubleshooting

### Authentication Errors

If you encounter authentication errors:

1. **Cookie Expired**: The authentication cookie expires periodically. Get a fresh one following the setup instructions above.

2. **Invalid Cookie**: Make sure you copied the entire cookie value, including all parameters.

3. **Not Logged In**: Ensure you're properly logged into the RIOC website before copying the cookie.

### Network Issues

- **Timeout Errors**: The script has a 10-second timeout. If the website is slow, you may need to increase this.
- **Connection Errors**: Check your internet connection and ensure the RIOC website is accessible.

### Getting Help

If you need help getting a fresh cookie, run:

```python
checker.get_cookie_instructions()
```

This will display step-by-step instructions for obtaining a new authentication cookie.

## Important Notes

- **Cookie Expiration**: Authentication cookies expire regularly. You'll need to update them periodically.
- **Rate Limiting**: Be respectful of the website's resources. Don't run the checker excessively.
- **Accuracy**: This tool provides real-time data from the RIOC website. Availability may change between checks.
- **Reservations**: This tool only checks availability. You'll still need to make reservations through the official website.

## Example Output

```
Tennis Court Availability Checker
========================================
Checking availability for 2025-08-09 from 7:00 to 10:00
------------------------------------------------------------

Checking Court 1...
  07:00-08:00: ✅ Available
  08:00-09:00: ❌ Unavailable
  09:00-10:00: ✅ Available

Checking Court 2...
  07:00-08:00: ❌ Unavailable
  08:00-09:00: ❌ Unavailable
  09:00-10:00: ❌ Unavailable

...

============================================================
AVAILABILITY SUMMARY
============================================================
Available time slots:
  ✅ Court 1: 07:00-08:00
  ✅ Court 1: 09:00-10:00
  ✅ Court 3: 08:00-09:00
  ✅ Court 5: 07:00-08:00
```

## License

This tool is for personal use only. Please respect the terms of service of the RIOC website. 