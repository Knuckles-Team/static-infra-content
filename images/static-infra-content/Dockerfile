# static-infra-content: the published release from the package index, nothing from source.
ARG VERSION=0.1.0
FROM python:3.14-slim
ARG VERSION
RUN pip install --no-cache-dir "static-infra-content==${VERSION}"
USER 65532:65532
EXPOSE 8000
ENTRYPOINT ["static-infra-content"]
CMD ["--transport", "streamable-http", "--host", "0.0.0.0", "--port", "8000"]
