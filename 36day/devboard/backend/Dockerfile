FROM golang:1.22-alpine AS build


WORKDIR /app

COPY go.mod go.sum ./

RUN go mod download

COPY . ./

RUN CGO_ENABLED=0 GOOS=linux go build -o my-backend .

#Stage 2

FROM alpine:latest

WORKDIR /app

COPY --from=build /app/my-backend .

RUN adduser -D -u 10001 app && chown -R app:app /app
USER app

EXPOSE 8080

CMD ["./my-backend"]
