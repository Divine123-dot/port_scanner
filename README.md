# Port & Banner Scanner

This is a Python command-line tool I built to learn how network scanning actually works under the hood. It checks if ports on a target are open, tries to grab whatever banner the service sends back, and if it can't get one, it guesses the service based on the port number.

I built this as a learning project it's connected to networking fundamentals (TCP handshakes, sockets) that are relevant to cybersecurity/attack surface management, which is the direction I'm heading in.

## What it does

- Checks if TCP ports on a target are open or closed
- Tries to grab a banner from open ports (e.g. what HTTP server responds with)
- If no banner comes back, guesses the service using a lookup table (FTP, SSH, HTTP, HTTPS, etc.)
- Scans multiple ports at the same time using threading, instead of one at a time — a lot faster
- Takes the target and ports as command-line arguments, instead of me having to edit the code every time

## How to run it

```bash
python3 port_scanner.py <target> [--ports PORTS]
```

Examples:

```bash
# scan the default ports on localhost
python3 port_scanner.py 127.0.0.1

# scan specific ports
python3 port_scanner.py 127.0.0.1 --ports 22,80,443

# scan a different target
python3 port_scanner.py 192.168.1.1 --ports 21,22,80,443,8000
```

If you don't pass `--ports`, it defaults to `21,22,80,443,8000`.

## Example output

```
Starting to scan on 127.0.0.1
The port is closed: 21:CLOSED
The port is closed: 22:CLOSED
The port is closed: 443:CLOSED
The port is open: 8000:OPENED
    Banner: HTTP/1.0 200 OK
scan Complete--
```

## How it works (roughly)

1. For each port, it opens a socket and tries to connect with a 1-second timeout.
2. If the port's open, it tries to read a banner. Some services (like HTTP) need you to send something first before they respond.
3. If nothing comes back, it falls back to guessing the service from a dictionary of common ports.
4. All of this runs across multiple threads at once, with a lock so the print statements don't get jumbled together when two threads finish at the same time.

## What I actually learned building this

- How a TCP connection actually works (the handshake, why `connect_ex()` is better than `connect()` for scanning since it doesn't throw exceptions on every failed port)
- Some services talk first when you connect (like SSH), others wait for you to send something first (like HTTP) had to build around both
- Spent a lot of time debugging indentation bugs Python doesn't use brackets, so getting an `if`/`else`/`try`/`except` to line up correctly took a lot of trial and error, but I got a lot better at reading error messages and tracing which block a line actually belongs to
- Threads printing at the same time can literally scramble your output mid-line — fixed that with a `threading.Lock`
- How to turn a script with hardcoded values into an actual CLI tool using `argparse`

## Known issues / what's not done yet

- Right now the banner-grab probe only fires for a couple of specific ports (80, 8000). Anything else running an HTTP-like service on a random port (like 3000) just times out instead of getting probed. I know this is a limitation and I'm working on fixing it.
- No HTTPS/SSL support port 443 shows as open but I don't grab a banner from it.
- No CIDR range scanning (like scanning a whole `192.168.1.0/24` block) and no JSON/CSV export yet.

## Still to do

- [ ] Fix the banner probing so it works on any open port, not just hardcoded ones
- [ ] Add IP range scanning
- [ ] Add JSON/CSV output

## Heads up

Only run this against things you own or have permission to scan — your own machine, your own network, or something like `scanme.nmap.org` that's meant for this. Scanning stuff you don't have permission for can actually be illegal.
