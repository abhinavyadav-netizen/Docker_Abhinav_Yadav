# Docker Assignment - Abhinav Yadav

Full-stack app containerized with Docker and Docker Compose:

- **frontend/** - Node.js + Express app (port 3000). Shows a form (Name, Email) and sends the data to the Flask backend.
- **backend/** - Flask app (port 5000). `POST /submit` saves the form data in MongoDB Atlas, `GET /api` returns the list from `data.json`.

Both services run in the same Docker network (`app-network`). The frontend reaches the backend at `http://backend:5000`.

## Links

- GitHub: https://github.com/abhinavyadav-netizen/Docker_Abhinav_Yadav
- Docker Hub (frontend): https://hub.docker.com/r/abhinavyadavnetizen/docker-frontend
- Docker Hub (backend): https://hub.docker.com/r/abhinavyadavnetizen/docker-backend

## Folder structure

```
Docker_Abhinav_Yadav/
├── backend/
│   ├── app.py
│   ├── data.json
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   └── .env.example
├── frontend/
│   ├── server.js
│   ├── package.json
│   ├── package-lock.json
│   ├── views/form.ejs
│   ├── public/style.css
│   ├── Dockerfile
│   └── .dockerignore
├── docker-compose.yaml
├── .gitignore
└── README.md
```

## How to run

1. Create `backend/.env` from `backend/.env.example` and put your MongoDB Atlas connection string in it.
2. Build and start both containers:

```bash
docker compose up -d --build
```

3. Open http://localhost:3000, fill the form and submit. On success the page shows "Data submitted successfully", otherwise the error is shown on the same page.
4. Backend API: http://localhost:5000/api
5. Stop everything:

```bash
docker compose down
```

## Run using images from Docker Hub

```bash
docker pull abhinavyadavnetizen/docker-backend:latest
docker pull abhinavyadavnetizen/docker-frontend:latest
docker compose up -d
```

## Push images to Docker Hub

```bash
docker login -u abhinavyadavnetizen
docker compose build
docker push abhinavyadavnetizen/docker-backend:latest
docker push abhinavyadavnetizen/docker-frontend:latest
```
