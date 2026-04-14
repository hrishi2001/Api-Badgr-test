import requests

# Define your API token and badge ID
access_token = '1NHfS69RZaXzZRaQ56GzgioBTE1rCa'
badge_id = 'K46gXob2RPmV8vIX7pg8HQ'
user_list = ["mdoshi@uab.edu"]  # List of users to award the badge to

# Set the API endpoint
url = "https://beta.badgr.dev/backpack/badges"

# Loop through the user list and send a POST request for each user
for user in user_list:
    data = {
        "badge": badge_id,
        "user": user
    }
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code == 201:
        print(f"Badge awarded to {user} successfully!")
    else:
        print(f"Failed to award badge to {user}: {response.status_code} - {response.text}")

