FROM hackinglab/alpine-base-hl:latest@sha256:cb19da6ac69c4d43068cb11b1d33b2d0831cf2f1bb833faf44565f2db5cc5aef
LABEL maintainer="Ivan Buetler <ivan.buetler@hacking-lab.com>"

# Inherit shared s6 services and CA certificates from the base.
COPY root/etc/s6-overlay/s6-rc.d/python3/ /etc/s6-overlay/s6-rc.d/python3/
COPY root/flag-deploy-scripts/ /flag-deploy-scripts/
COPY root/app/ /app/

WORKDIR /app

# Configure venv location + ensure venv binaries are the default python/pip
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN echo "**** install Python + venv ****" && \
    ln -s ../../python3 /etc/s6-overlay/s6-rc.d/user/contents.d/python3 && \
    apk upgrade --no-cache && \
    apk add --no-cache python3 py3-pip py3-virtualenv && \
    if [ ! -e /usr/bin/python ]; then ln -sf python3 /usr/bin/python ; fi && \
    \
    echo "**** create virtualenv ****" && \
    python3 -m venv "$VIRTUAL_ENV" && \
    \
    echo "**** upgrade pip tooling in venv ****" && \
    pip install --no-cache-dir --upgrade --upgrade-strategy eager pip setuptools wheel && \
    \
    echo "**** install python requirements into venv ****" && \
    pip install --no-cache-dir -r /app/requirements.txt && \
    pip check && \
    \
    rm -rf /var/cache/apk/*


