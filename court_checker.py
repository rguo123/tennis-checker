import requests
import json
from datetime import datetime, timedelta
from typing import List, Dict, Tuple

class TennisCourtChecker:
    def __init__(self, auth_cookie=None):
        self.url = "https://rioc.civicpermits.com/Permits/ConflictCheck"
        self.courts = {
            "Court 1": "036dfea4-c487-47b0-b7fe-c9cbe52b7c98",
            "Court 2": "175bdff8-016e-46ab-a9df-829fe40c0754",
            "Court 3": "9bdef00b-afa0-4b6b-bf9a-75899f7f97c7",
            "Court 4": "d311851d-ce53-49fc-9662-42adcda26109",
            "Court 5": "8a5ca8e8-3be0-4145-a4ef-91a69671295b",
            "Court 6": "77c7f42c-8891-4818-a610-d5c1027c62fe"
        }
        # Default cookie from your browser session - you'll need to update this when it expires
        self.auth_cookie = auth_cookie or "_ga=GA1.2.331655178.1752716695; _gid=GA1.2.1385946868.1754586946; .ASPXAUTH=8D1EAEAA0807FD309B1CDFEEB30F05EAC5DFF8320140E89F80978B086205EFA061C1698C2D41A74BB342CB312DD0E3314860D9847C29B954C1D3CC1FE6EE796A6D43128E57885072786127F80FFB7F7A827904327423BAB6EFDA394B44408E318C34BA42F2F16E8ED160CC92E0162FCAABCDC2529DED9324BA3CC7646ED99C8F5874C45619923B4FA7761EFF69A46361824BC263; _ga_7PNE7C8PW6=GS2.2.s1754586946$o4$g1$t1754587928$j60$l0$h0"
        
    def check_availability(self, court_name: str, court_id: str, start_time: str, end_time: str) -> bool:
        """
        Check availability for a specific court and time slot
        Returns True if available (response [1]), False if unavailable (response [0])
        """
        payload = {
            "FacilityNames": ["Tennis Courts"],
            "FacilityIds": [court_id],
            "Dates": [{
                "Start": start_time,
                "Stop": end_time
            }]
        }
        
        headers = {
            "Content-Type": "application/json; charset=UTF-8",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br, zstd",
            "DNT": "1",
            "Connection": "keep-alive",
            "Origin": "https://rioc.civicpermits.com",
            "Referer": "https://rioc.civicpermits.com/Permits/New",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "X-Requested-With": "XMLHttpRequest",
            "sec-ch-ua": '"Not)A;Brand";v="8", "Chromium";v="138"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"macOS"',
            "Cookie": self.auth_cookie
        }
        
        try:
            response = requests.post(self.url, json=payload, headers=headers, timeout=10)
            print(response.text)
            response.raise_for_status()
            
            result = response.json()
            if not isinstance(result, list):
                raise Exception(f"Unexpected response: {result}")
            
            if len(result) == 0:
                return True
            elif result[0] == 0:
                return False
            else:
                raise Exception(f"Unexpected response: {result}")
            
        except requests.RequestException as e:
            print(f"Error checking {court_name} at {start_time}: {e}")
            return False
    
    def generate_time_slots(self, date: str, start_hour: int, end_hour: int) -> List[Tuple[str, str]]:
        """
        Generate hourly time slots for the given date and hour range
        Args:
            date: Date in format 'YYYY-MM-DD'
            start_hour: Starting hour (24-hour format)
            end_hour: Ending hour (24-hour format, exclusive)
        Returns:
            List of (start_time, end_time) tuples in ISO format
        """
        time_slots = []
        base_date = datetime.strptime(date, '%Y-%m-%d')
        
        for hour in range(start_hour, end_hour):
            start_time = base_date.replace(hour=hour, minute=0, second=0)
            end_time = start_time + timedelta(hours=1)
            
            start_iso = start_time.strftime('%Y-%m-%dT%H:%M:%S')
            end_iso = end_time.strftime('%Y-%m-%dT%H:%M:%S')
            
            time_slots.append((start_iso, end_iso))
        
        return time_slots
    
    def check_all_courts(self, date: str, start_hour: int, end_hour: int) -> Dict:
        """
        Check availability for all courts across specified time range
        Args:
            date: Date in format 'YYYY-MM-DD'
            start_hour: Starting hour (24-hour format)
            end_hour: Ending hour (24-hour format, exclusive)
        Returns:
            Dictionary with availability results
        """
        time_slots = self.generate_time_slots(date, start_hour, end_hour)
        results = {}
        
        print(f"Checking availability for {date} from {start_hour}:00 to {end_hour}:00")
        print("-" * 60)
        
        for court_name, court_id in self.courts.items():
            results[court_name] = {}
            print(f"\nChecking {court_name}...")
            
            for start_time, end_time in time_slots:
                # Format time for display
                start_display = datetime.fromisoformat(start_time).strftime('%H:%M')
                end_display = datetime.fromisoformat(end_time).strftime('%H:%M')
                time_range = f"{start_display}-{end_display}"
                
                is_available = self.check_availability(court_name, court_id, start_time, end_time)
                results[court_name][time_range] = is_available
                
                status = "✅ Available" if is_available else "❌ Unavailable"
                print(f"  {time_range}: {status}")
        
        return results
    
    def print_summary(self, results: Dict):
        """Print a summary of available time slots"""
        print("\n" + "="*60)
        print("AVAILABILITY SUMMARY")
        print("="*60)
        
        # Find all available slots
        available_slots = []
        for court_name, time_slots in results.items():
            for time_range, is_available in time_slots.items():
                if is_available:
                    available_slots.append(f"{court_name}: {time_range}")
        
        if available_slots:
            print("Available time slots:")
            for slot in available_slots:
                print(f"  ✅ {slot}")
        else:
            print("❌ No courts available during the specified time range")
    
    def update_auth_cookie(self, new_cookie: str):
        """Update the authentication cookie when the current one expires"""
        self.auth_cookie = new_cookie
        print("Authentication cookie updated successfully!")
    
    def get_cookie_instructions(self):
        """Print instructions for getting a fresh authentication cookie"""
        print("\n" + "="*60)
        print("HOW TO GET A FRESH AUTHENTICATION COOKIE")
        print("="*60)
        print("1. Go to https://rioc.civicpermits.com/Permits/New")
        print("2. Log in to your account")
        print("3. Open Developer Tools (F12)")
        print("4. Go to Network tab")
        print("5. Try to make a reservation or check availability")
        print("6. Find the request to /Permits/ConflictCheck")
        print("7. Copy the entire 'Cookie' header value")
        print("8. Use checker.update_auth_cookie('your_cookie_here') to update it")
        print("="*60)

def main():
    
    checker = TennisCourtChecker()
    
    # Example usage - you can modify these parameters
    date = "2025-08-09"  # Tomorrow's date (YYYY-MM-DD format)
    start_hour = 9       # 9 AM
    end_hour = 12        # 12 PM (exclusive, so checks 9-10, 10-11, 11-12)
    
    print("Tennis Court Availability Checker")
    print("="*40)
    
    # Check availability
    results = checker.check_all_courts(date, start_hour, end_hour)
    
    # Print summary
    checker.print_summary(results)
    
    # Show instructions for updating cookie if needed
    print("\nNote: If you get authentication errors, you may need to update the cookie.")
    print("Run: checker.get_cookie_instructions() for help")

if __name__ == "__main__":
    # You can also run it interactively
    

    checker = TennisCourtChecker()

    print("Ignore if you already have a cookie: ")
    print("="*40)
    checker.get_cookie_instructions()
    print("="*40)

    # Uncomment this to update the cookie if you need to
    #checker.update_auth_cookie("your_cookie_here")
    
    # Get input from user (uncomment to use)
    # date = input("Enter date (YYYY-MM-DD): ")
    # start_hour = int(input("Enter start hour (24-hour format): "))
    # end_hour = int(input("Enter end hour (24-hour format): "))
    
    # Or use predefined values
    date = "2025-08-09"
    start_hour = 7
    end_hour = 10
    
    results = checker.check_all_courts(date, start_hour, end_hour)
    checker.print_summary(results)