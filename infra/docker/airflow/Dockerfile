# Custom Airflow image for data-pipelines repo.
# Extends the official image — adds providers and pipeline libraries.
#
# Why extend instead of starting from scratch?
# The official image handles Airflow internals, user permissions, entrypoint
# scripts, and healthchecks correctly. We just layer our packages on top.

FROM apache/airflow:2.9.3-python3.11

# Switch to root only to install system-level OS packages if needed.
# For pure Python packages we stay as the airflow user (safer).
USER airflow

# Copy and install extra Python requirements.
# Doing this in a single RUN layer keeps the image smaller.
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
