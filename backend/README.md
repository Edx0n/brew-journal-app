# Brew Journal API

![badge0](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)
![badge1](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

## Overview
This is the backend API for the Brew Journal application, managing coffee recipes and brewing sessions.

## Tech Stack
- Python 3.11
- FastAPI
- Pydantic v2

## Getting Started
1. `pip install -r requirements.txt`
2. `uvicorn app.main:app --reload`

## API Reference
| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /brews | List all logs |
| POST | /brews | Create a new log |
| GET | /brews/{id} | Get detail |
| PUT | /brews/{id} | Update log |
| DELETE | /brews/{id} | Delete log |
| GET | /stats | Get average rating |

## License
MIT

## Author
Built by [@Edx0n](https://github.com/Edx0n)