import requests
from datetime import datetime

API_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard"

def main():

    resp = requests.get(API_URL)
    data = resp.json()

    print('--------------------------------')

    for event in data['events']:
        
        name_of_match = event['name']
        
        # Assign variables
        match_name = event['name']
        match_date = event['date'].split('T')[0]
        
        # Parse the UTC timestamp and convert to local timezone
        utc_time = datetime.fromisoformat(event['date'].replace('Z', '+00:00'))
        match_time = utc_time.astimezone().strftime('%I:%M %p')
        status = event['competitions'][0]['status']['type']['description']
        home_team = event['competitions'][0]['competitors'][0]['team']['name']
        away_team = event['competitions'][0]['competitors'][1]['team']['name']
        current_score_home = event['competitions'][0]['competitors'][0]['score']
        current_score_away = event['competitions'][0]['competitors'][1]['score']

        # Print organized information
        print(f"Match: {match_name}")
        print(f"Date: {match_date}")
        print(f"Time: {match_time}")
        print(f"Status: {status}")
        print(f"Current Score: {home_team} {current_score_home} - {current_score_away} {away_team}")
        print('--------------------------------')


  

if __name__ == "__main__":
    main()
