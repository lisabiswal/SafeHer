# SafeHer
 
**An intelligent women's safety and route recommendation system.**
 
> Status: in development. The features below are planned unless marked as done.
 
## Problem
 
Navigation apps mainly choose routes by distance and travel time. They give little weight to safety conditions such as lighting, public activity or nearby help, which matter when travelling at night or through unfamiliar areas.
 
## Solution
 
SafeHer scores each road segment for relative risk, compares alternative routes and suggests one that balances safety with convenience. It also explains why.
 
## Features
 
- [ ] Risk score for every road segment
- [ ] Safer route recommendation and comparison
- [ ] Reasons behind each route's score
- [ ] GPS tracking and live location sharing with trusted contacts
- [ ] Emergency SOS alerts
- [ ] Nearby police stations and hospitals
- [ ] Community incident reports
 
## How it works
 
1. The user enters a source and destination.
2. The system finds possible routes on the road network.
3. Each segment is scored using available data.
4. Routes are compared by risk, distance and travel time.
5. The user picks a route and can use tracking and SOS while travelling.
 
## Risk factors
 
| Factor | Example source |
|---|---|
| Roads, police stations, hospitals | OpenStreetMap |
| Street lighting | OpenStreetMap, field survey |
| Public activity | Field survey, nearby places |
| Crime history | Available official records |
| Incidents | Community reports |
| Time of day | Trip time |
 
We start with a weighted formula as a baseline, then compare it with Random Forest and XGBoost models trained on collected street ratings.
 
## Tech stack
 
| Part | Tools |
|---|---|
| Frontend | React, Vite, Tailwind CSS, Leaflet |
| Backend | Python, FastAPI, WebSockets |
| Database | PostgreSQL, PostGIS |
| Machine learning | scikit-learn, XGBoost |
| Geospatial and routing | OpenStreetMap, GeoPandas, Shapely, OSMnx, NetworkX |
| Alerts | Firebase Cloud Messaging |
 
## Project structure
 
```
SafeHer/
├── frontend/     # React app
├── backend/      # FastAPI server
├── ml/           # notebooks, training code, models
├── data/         # raw data, processed data, scripts
└── docs/         # report, diagrams, API notes
```
 
## Getting started
 
### Requirements
 
Git, Node.js (LTS), Python 3.11+ and Docker Desktop.
 
### Clone
 
```bash
git clone https://github.com/lisabiswal/SafeHer.git
cd SafeHer
```
 
### Database
 
```bash
docker run --name safeher-db -e POSTGRES_PASSWORD=devpass -e POSTGRES_DB=safeher -p 5432:5432 -d postgis/postgis:16-3.4
```
 
The password is for local development only.
 
### Python environment
 
```bash
python -m venv venv
source venv/Scripts/activate   # Mac/Linux: source venv/bin/activate
pip install -r backend/requirements.txt
```
 
### Backend (once `backend/app/main.py` exists)
 
```bash
cd backend
fastapi dev app/main.py
```
 
### Frontend
 
```bash
cd frontend
npm install
npm run dev
```
 
## Contributing
 
1. Create a branch: `git checkout -b yourname/feature`
2. Commit small, clear changes.
3. Push and open a pull request.
4. Never commit `.env` files, keys or personal location data.
 
## Limitations
 
Results depend on the availability, quality and freshness of the data. Safety scores are guidance only and **cannot guarantee a risk-free journey**. In an emergency in India, call **112**.
 
## Team (Batch C8)
 
- Monalisa Biswal
- P. Pavithra Lakshmi
- P. Tarun
- P. Devendra Venkata Sai
 
**Guide:** Mr. A.V.V. Chakrapani, Assistant Professor
 
Department of Computer Science & Engineering, Vignan's Institute of Information Technology (Autonomous), Visakhapatnam
 
## Acknowledgements
 
Map data © OpenStreetMap contributors.
 