FROM python:3.13-alpine@sha256:7984cf56ceaddebe4fefeb75d64000b9f45d8b77b11a09b24524da6cdc3af0c8
WORKDIR /app
RUN apk add --no-cache tzdata bind-tools
COPY localization.py service.py validation.py campaigns.py campaign_services.py campaign_contacts.py legacy_import.py legacy_quality.py campaigns.json widget.js event-widget.js signup-form.mjs signup-form.css basecoat-forms.css basecoat-LICENSE.md /app/
COPY locales /app/locales
RUN mkdir /data && chown -R 1000:1000 /app /data
USER 1000:1000
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
EXPOSE 8081
CMD ["python", "service.py"]
