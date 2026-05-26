dev:
	uv run uvicorn app.main:app --port 8001 --reload

env:
	cp -r .env.example .env