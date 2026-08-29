# Sonatype Nexus Artifact Repository

## What you can store locally

Nexus Repository supports multiple artifact/package formats, including:

| Artifact             | Nexus repository |
| -------------------- | ---------------- |
| Java `.jar`          | Maven            |
| Node.js packages     | npm              |
| Python packages      | PyPI             |
| Docker/OCI images    | Docker           |
| Helm charts          | Helm             |
| NuGet packages       | NuGet            |
| Raw files            | Raw              |
| APT packages         | APT              |

## Setup Your Local Nexus with Docker

```bash
# confirm you have Docker installed and running
docker version

# create Nexus persistent store volume
docker volume create nexus-data

# run Nexus from the official SonaType image
docker run -d \
  --name nexus \
  -p 8081:8081 \
  -v nexus-data:/nexus-data \
  sonatype/nexus3

# confirm your Nexus is running
docker ps | grep nexus

# check the logs of your running Nexus
docker logs nexus

# access your Nexus at
http://localhost:8081

# obtain your initial Nexus admin password with
docker exec nexus cat /nexus-data/admin.password

# your initial username is `admin`
# ensure to create new password
```
