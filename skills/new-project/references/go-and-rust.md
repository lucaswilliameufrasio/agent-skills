# Base for plain Go and Rust

`go mod init` and `cargo new` create a manifest and little else. Add only the
parts the program needs, in this order, and use a shared library where one
exists.

## Any service

1. **Configuration:** one typed struct, read once at startup. Fail with the name
   of the missing variable, never its value.
2. **HTTP server:** read, write and idle timeouts, plus a request body limit.
3. **Health:** `GET /health` returns `{"status":"ok"}`.
4. **Errors:** the status code says whether it failed. The body has `message`,
   `error_code` in `UPPER_SNAKE_CASE`, and optional `extra`. See
   `http-api-conventions`.
5. **Shutdown:** on SIGTERM, stop accepting work and drain within a deadline.
   See `graceful-shutdown-drain`.
6. **Logs:** structured, to stdout, with the level set by configuration.

## Go

- Put the entry point in `cmd/<name>/main.go` and the rest in `internal/`.
- Start with `net/http`; add a router only for what `ServeMux` lacks.
- For errors, shutdown and log delivery, import
  [`kit-go`](https://github.com/Forge-Founders/kit-go) instead of writing them:
  `httpjson` (JSON responses and errors), `httpserver` (timeouts and shutdown) and
  `logs` (log delivery to NATS or your own destination). Its README also lists
  packages for sign-in, encryption of stored secrets and notifications. Run
  `go get github.com/Forge-Founders/kit-go@latest`, then read its README for a
  complete `main.go`. Skip it when the project already has its own version.
- Checks: `gofmt -l .`, `go vet ./...`, `go test -race ./...`, `govulncheck ./...`.

## Rust

- Keep `main.rs` thin and put behaviour in `lib.rs`, so tests can call it.
- Add crates with `cargo add`, which resolves the current version.
- Checks: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`,
  `cargo test`, `cargo audit`.

Finish with one test that starts the server, calls `/health`, and shuts it down.
