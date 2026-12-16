# WILP_ACS_Website

## Run locally

Run `python dev_server.py` and open `http://127.0.0.1:8000/`.

## Deploy to Vercel

Vercel serves `index.html` and the asset folders as static files. The resource
catalog is provided by the Python function at `/api/resources`. The root
`pyproject.toml` identifies the function handler for Vercel's Python runtime.
