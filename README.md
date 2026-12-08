# Software Package Repository

A collection of examples for building and distributing Java, Python, and npm
packages with a local Sonatype Nexus Repository.

## Repository Structure

```text
sftw-pkg/
├── my-mvn-pkg/       # Maven JAR package
├── my-py-pkg/        # Python wheel package
├── npm-test/         # npm package exercise
└── nexus-setup.md    # Local Nexus setup with Docker
```

## Prerequisites

- Java 21 and Maven
- Python 3 and pip
- Node.js and npm
- Docker, for running Nexus

## Maven Package

```bash
cd my-mvn-pkg
mvn clean package
java -jar target/my-mvn-pkg-0.1.0.jar
```

See [my-mvn-pkg/README.md](my-mvn-pkg/README.md) for installation and Nexus
publishing instructions.

## Python Package

```bash
cd my-py-pkg
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python setup.py bdist_wheel
pip install dist/my_pkg-0.1.0-py3-none-any.whl
python -c "from my_pkg.app import greet; greet()"
```

See [my-py-pkg/README.md](my-py-pkg/README.md) for wheel validation and Nexus
publishing instructions.

## Nexus Repository

Start Nexus locally with Docker:

```bash
docker volume create nexus-data
docker run -d --name nexus -p 8081:8081 \
  -v nexus-data:/nexus-data sonatype/nexus3
```

Open `http://localhost:8081` and retrieve the initial administrator password:

```bash
docker exec nexus cat /nexus-data/admin.password
```

Full setup steps are documented in [nexus-setup.md](nexus-setup.md).

## Security

Do not commit Nexus passwords, npm tokens, or other credentials. Use environment
variables or protected local configuration such as `~/.m2/settings.xml`.
