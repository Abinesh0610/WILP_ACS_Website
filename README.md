# WILP_ACS_Website

## Run locally

Run `python dev_server.py` and open `http://127.0.0.1:8000/`.

## Deploy to Vercel

Vercel serves `index.html` and the asset folders as static files. The resource
catalog is provided by the Python function at `/api/resources`.

`vercel.json` sets `"framework": null` so Vercel treats the project as a static
site with one function in `api/`. Do not add a `[tool.vercel] entrypoint` to a
`pyproject.toml`: that turns the whole site into one Python app, and every page
then returns the resource JSON instead of the website.
