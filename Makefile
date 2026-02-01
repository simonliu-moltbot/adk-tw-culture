.PHONY: build run dev

IMAGE_NAME = adk-tw-culture

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -p 8000:8000 --env-file .env $(IMAGE_NAME)

dev:
	# Runs local ADK Web UI with reload
	# Assumes you are in the virtualenv
	adk web . --reload_agents
