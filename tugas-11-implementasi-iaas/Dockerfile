# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

RUN apt-get update \
    && apt-get install -y --no-install-recommends cron rsync \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh /opt/provision/provision.sh
RUN sed -i 's/\r$//' /opt/provision/provision.sh \
    && chmod +x /opt/provision/provision.sh

ENTRYPOINT ["/opt/provision/provision.sh"]
