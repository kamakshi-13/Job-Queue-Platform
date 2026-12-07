FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /app
COPY pom.xml .
COPY calendar-service/pom.xml calendar-service/pom.xml
RUN mvn -q -f calendar-service/pom.xml dependency:go-offline
COPY calendar-service/src calendar-service/src
RUN mvn -q -f calendar-service/pom.xml package -DskipTests
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /app/calendar-service/target/calendar-service-1.0.0.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java","-jar","/app/app.jar"]
