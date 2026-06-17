# Alpine Python

## Introduction
Alpine based image to run python code

![Screenshot](./img/screenshot-python.png)

## Python App Workdir
* `/app/`

## Python App
- `/app/app.py`
- Serves a small website with Python's standard library HTTP server on port `80`

## Docker Hub
https://hub.docker.com/repository/docker/hackinglab/alpine-python-hl

```bash
services:
  alpine-python-hl:
    build: .
    image: hackinglab/alpine-python-hl:3.2
    environment:
    - AUTHOR=e1
    - HL_USER_USERNAME=hacker
    - HL_USER_PASSWORD=compass
    - PYTHONUNBUFFERED=0
    ports:
      - 80:80
```
