import requests
from prometheus_client import CollectorRegistry, Gauge, push_to_gateway

API_URL = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"
PUSHGATEWAY_URL = "https://<your-prometheus-pushgateway-endpoint>"

def main():
    registry = CollectorRegistry()
    status_metric = Gauge('espn_match_status', 'Match status', ['match'], registry=registry)
    score_metric = Gauge('espn_match_score', 'Match score', ['match', 'team'], registry=registry)

    resp = requests.get(API_URL)
    data = resp.json()

    for event in data['events']:
        comp = event['competitions'][0]
        teams = comp['competitors']
        match_name = f"{teams[0]['team']['displayName']} vs {teams[1]['team']['displayName']}"
        status = event['status']['type']['name']  # e.g., STATUS_IN_PROGRESS
        status_val = {"STATUS_SCHEDULED": 0, "STATUS_IN_PROGRESS": 1, "STATUS_FINAL": 2}.get(status, -1)

        status_metric.labels(match=match_name).set(status_val)
        for t in teams:
            score_metric.labels(match=match_name, team=t['team']['displayName']).set(int(t['score']))

    push_to_gateway(PUSHGATEWAY_URL, job='espn_scores', registry=registry)

if __name__ == "__main__":
    main()
