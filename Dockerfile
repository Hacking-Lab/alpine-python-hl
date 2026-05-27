FROM hackinglab/alpine-base-hl:3.2
LABEL maintainer="Ivan Buetler <ivan.buetler@hacking-lab.com>"

# Add the files
ADD root /

WORKDIR /app

# Configure venv location + ensure venv binaries are the default python/pip
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN echo "**** install Python + venv ****" && \
    apk add --no-cache python3 py3-pip py3-virtualenv && \
    if [ ! -e /usr/bin/python ]; then ln -sf python3 /usr/bin/python ; fi && \
    \
    echo "**** create virtualenv ****" && \
    python3 -m venv "$VIRTUAL_ENV" && \
    \
    echo "**** upgrade pip tooling in venv ****" && \
    pip install --no-cache-dir --upgrade pip setuptools wheel && \
    \
    echo "**** install python requirements into venv ****" && \
    pip install --no-cache-dir -r /app/requirements.txt && \
    \
    rm -rf /var/cache/apk/*


