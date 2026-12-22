FROM python:3.12-slim AS build
WORKDIR /app
ENV SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY src/ src/
COPY tools/ tools/
COPY tests/ tests/
RUN python -m pytest -q && bash tools/build-web.sh

FROM nginx:stable-alpine
COPY --from=build /app/src/build/web/ /usr/share/nginx/html/
EXPOSE 80
