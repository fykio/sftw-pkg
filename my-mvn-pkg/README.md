# My Maven Pkg – Maven JAR Packaging Demo

This project demonstrates how to package a Java application using **Maven** into a **JAR (.jar)** file and install it locally as a native package.

## Project File Structure

```text
my-mvn-pkg/
├── README.md
├── pom.xml         # metadata + dependencies
└── src/            # Java source code
    └── main/
        └── java/
            └── com/
                └── dareyio/
                    └── Pkg.java
└── target/
    └── (generated JAR appears here)
```

## Stepwise Activities Instruction

### 1. Verify Java Environment

```bash
# Ensure Java 21 is installed
java --version

# Ensure Maven is installed
mvn --version
```

### 2. Build the JAR

```bash
mvn clean package
```

This generates a `.jar` file inside the `target/` directory.

### 3. Inspect the Artifact

```bash
ls target/
```

You will see the generated `.jar` file. This JAR file can be shared directly or published to Maven Central, Nexus, or Artifactory.

### 4. Publish to a Local Nexus Repository

Create a Maven hosted repository in Nexus (for example, `maven-releases`) and make sure the Nexus user has permission to upload components. The URL for a local Nexus instance is usually:

```text
http://localhost:8081/repository/maven-releases/
```

Set your Nexus username and password in maven settings.xml. Do not commit credentials to this repository.

```bash
mkdir -p ~/.m2
nano ~/.m2/settings.xml

# Add the following content to settings.xml
```

```xml
<settings>
    <servers>
        <server>
            <id>nexus</id>
            <username>admin</username>
            <password>YOUR_NEXUS_PASSWORD</password>
        </server>
    </servers>
</settings>
```

```bash
# ensure to replace YOUR_NEXUS_PASSWORD with your actual password then save and exit the editor

# protect this file since it contains sensitive information
chmod 600 ~/.m2/settings.xml
```

Upload the JAR with the project POM:

```bash
mvn deploy:deploy-file \
    -DgroupId=com.darey.io \
    -DartifactId=my-mvn-pkg \
    -Dversion=0.1.0 \
    -Dpackaging=jar \
    -Dfile=target/my-mvn-pkg-0.1.0.jar \
    -DrepositoryId=nexus \
    -Durl=http://localhost:8081/repository/maven-releases/
```

Use a separate Nexus hosted repository, such as `maven-snapshots`, for versions ending in `-SNAPSHOT`.

### 5. Pull from Nexus

After publishing, the package can be consumed from Nexus by adding this repository to a consumer project's `pom.xml`:

```xml
<repositories>
    <repository>
        <id>nexus</id>
        <url>http://localhost:8081/repository/maven-releases/</url>
    </repository>
</repositories>
```

The dependency coordinates are:

```xml
<dependency>
    <groupId>com.dareyio</groupId>
    <artifactId>my-mvn-pkg</artifactId>
    <version>0.1.0</version>
</dependency>
```

### 6. Run the Package

```bash
java -jar target/my-mvn-pkg-0.1.0.jar
```

This should print a greeting message to the console:

```text
Hello from My Maven Pkg!
Maven JAR packaging demo works!
```

**Maven** lets us build once and run anywhere - the same JAR across environments

## License

This project is licensed under the MIT License.
