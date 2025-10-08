import requests
from datetime import datetime
from prometheus_client import CollectorRegistry, Gauge, push_to_gateway
import os

API_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard"

# Prometheus configuration
PUSHGATEWAY_URL = os.getenv('PUSHGATEWAY_URL', 'http://localhost:9091')
JOB_NAME = 'premier_league_stats'

def main():
    # Create a new registry for this push
    registry = CollectorRegistry()
    
    # Define Prometheus metrics
    match_score_home = Gauge('premier_league_match_score_home', 'Home team score', 
                            ['match_name', 'home_team', 'away_team', 'match_date', 'status', 'display_clock'], 
                            registry=registry)
    
    match_score_away = Gauge('premier_league_match_score_away', 'Away team score', 
                            ['match_name', 'home_team', 'away_team', 'match_date', 'status', 'display_clock'], 
                            registry=registry)
    
    match_status = Gauge('premier_league_match_status', 'Match status (1=live, 0=finished/scheduled)', 
                        ['match_name', 'home_team', 'away_team', 'match_date', 'status', 'display_clock'], 
                        registry=registry)
    
    match_timestamp = Gauge('premier_league_match_timestamp', 'Match timestamp', 
                           ['match_name', 'home_team', 'away_team', 'match_date', 'status', 'display_clock'], 
                           registry=registry)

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
        display_clock = event['competitions'][0]['status'].get('displayClock', '0: 00')
        home_team = event['competitions'][0]['competitors'][0]['team']['name']
        away_team = event['competitions'][0]['competitors'][1]['team']['name']
        current_score_home = event['competitions'][0]['competitors'][0]['score']
        current_score_away = event['competitions'][0]['competitors'][1]['score']

        # Print organized information
        print(f"Match: {match_name}")
        print(f"Date: {match_date}")
        print(f"Time: {match_time}")
        print(f"Status: {status}")
        print(f"Display Clock: {display_clock}")
        print(f"Current Score: {home_team} {current_score_home} - {current_score_away} {away_team}")
        print('--------------------------------')
        
        # Set Prometheus metrics
        match_score_home.labels(
            match_name=match_name,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
            status=status,
            display_clock=display_clock
        ).set(current_score_home)
        
        match_score_away.labels(
            match_name=match_name,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
            status=status,
            display_clock=display_clock
        ).set(current_score_away)
        
        # Set status metric (1 for live matches, 0 for finished/scheduled)
        status_value = 1 if status.lower() in ['in progress', 'live'] else 0
        match_status.labels(
            match_name=match_name,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
            status=status,
            display_clock=display_clock
        ).set(status_value)
        
        # Set timestamp metric
        match_timestamp.labels(
            match_name=match_name,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
            status=status,
            display_clock=display_clock
        ).set(utc_time.timestamp())
    
    # Push metrics to Pushgateway
    try:
        push_to_gateway(PUSHGATEWAY_URL, job=JOB_NAME, registry=registry)
        print(f"Successfully pushed metrics to Pushgateway at {PUSHGATEWAY_URL}")
    except Exception as e:
        print(f"Failed to push metrics to Pushgateway: {e}")


  

if __name__ == "__main__":
    main()
