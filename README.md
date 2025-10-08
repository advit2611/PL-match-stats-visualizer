# Premier League Status

A Python application that fetches and displays current Premier League match information using the ESPN API. This project includes automated deployment to EC2 using GitHub Actions.

<img width="2520" height="1132" alt="image" src="https://github.com/user-attachments/assets/8a83ec18-8983-44d8-a5d4-896a8264759f" />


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

### Live Dahboard updates in realtime

<img width="2559" height="1239" alt="image" src="https://github.com/user-attachments/assets/a4f29a02-2a1d-4087-8298-c4feb76dbe3f" />


