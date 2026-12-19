FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /app
COPY pom.xml .
COPY scheduling-service/pom.xml scheduling-service/pom.xml
RUN mvn -q -f scheduling-service/pom.xml dependency:go-offline
COPY scheduling-service/src scheduling-service/src
RUN mvn -q -f scheduling-service/pom.xml package -DskipTests
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /app/scheduling-service/target/scheduling-service-1.0.0.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java","-jar","/app/app.jar"]
