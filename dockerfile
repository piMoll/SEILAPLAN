
FROM qgis/qgis:4.4

USER root

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-numpy \
    python3-scipy \
    python3-matplotlib \
    python3-sklearn \
    && rm -rf /var/lib/apt/lists/*


# run once to build
# docker build -t qgis-seilaplan:4 .
