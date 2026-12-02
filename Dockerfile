FROM python:3.12-slim
WORKDIR /lab
COPY . /lab
RUN useradd --create-home --uid 10001 labuser && chown -R labuser:labuser /lab
USER labuser
CMD ["python", "-m", "labbox", "demo", "--workspace", "workspace"]
