# Premier League Status

A side project to test and blend things I have been learning into something I love which is watching football or for americans soccer each weekend.

A Python application that fetches and displays current Premier League match information using the ESPN API. This project includes automated deployment to EC2 using GitHub Actions.

<img width="2520" height="1132" alt="image" src="https://github.com/user-attachments/assets/8a83ec18-8983-44d8-a5d4-896a8264759f" />

## Docker Compose Setup

This project includes a Docker Compose configuration for easy local development and monitoring setup.

### Included Services

The Docker Compose setup includes the following services:

- **Prometheus** (`prom/prometheus:latest`): Metrics collection and storage
  - Port: `9090`
  - Configuration: Uses `prometheus.yml` for scraping configuration
  - Data retention: 1 hour (configurable)

- **Pushgateway** (`prom/pushgateway:latest`): Receives metrics from the Python poller
  - Port: `9091`
  - Used by the poller to push Premier League match metrics

- **Grafana** (`grafana/grafana:latest`): Visualization and dashboard
  - Port: `3000`
  - Persistent storage for dashboards and configurations

### How to Run with Docker Compose

1. **Start the monitoring stack inside the root of the Repo**
   ```bash
   docker-compose up -d
   ```

2. **Run the Premier League poller in Virtual enviornment**
   ```bash
   source venv/bin/activate
   
   # Run the poller (it will push metrics to Pushgateway)
   python poller.py
   ```

3. **Access the services:**
   - **Prometheus**: http://localhost:9090
   - **Pushgateway**: http://localhost:9091
   - **Grafana**: http://localhost:3000 (default login: admin/admin)

4. **Stop the services:**
   ```bash
   docker-compose down
   ```

### Environment Variables

The poller uses the following environment variable:
- `PUSHGATEWAY_URL`: URL of the Pushgateway (defaults to `http://localhost:9091`)

### Metrics Collected

The application collects the following Premier League metrics:
- `premier_league_match_score_home`: Home team score
- `premier_league_match_score_away`: Away team score  
- `premier_league_match_status`: Match status (1=live, 0=finished/scheduled)
- `premier_league_match_timestamp`: Match timestamp

All metrics include labels: `match_name`, `home_team`, `away_team`, `match_date`, `status`, `display_clock`

## EC2 Deployment Setup

### Steps to setup:
1. Start EC2 Instance
2. Check for Public IP from AWS console
3. Paste the Public IP into `EC2_HOST` secret variable in github repo actions settings
4. Make sure EC2 key pair name is same as the ssh key
5. If starting new instance run `ssh-keygen -t ed25519 -C "advit214@gmail.com"` to generate a key inside the EC2 instance.
6. Copy the public key by running `cat ~/.ssh/id_ed25519.pub`
7. Paste the public key into SSH keys in github account by generation new SSH key to connect EC2 to github to clone repo
8. Make sure to clone with ssh rather than http as `git clone git@github.com:advit2611/premier-league-status.git`
9. Test with `ssh -T git@github.com`
10. Run workflow or push any code to trigger github action workflow

### Prometheus gateway tracks metrics

<img width="2553" height="973" alt="image" src="https://github.com/user-attachments/assets/9f5ad956-9274-46a7-9257-5917c51e32a5" />

### Prometheus Query

<img width="2558" height="905" alt="image" src="https://github.com/user-attachments/assets/7ebcc484-4dd2-4ab1-abfa-f61f092a4a58" />

### Live Dahboard updates in realtime

<img width="2559" height="1239" alt="image" src="https://github.com/user-attachments/assets/a4f29a02-2a1d-4087-8298-c4feb76dbe3f" />




