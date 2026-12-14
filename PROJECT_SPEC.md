# Project Specification — 

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## 01 — PROJECT OVERVIEW

### About

PyPort Scanner is a lightweight TCP port scanner inspired by Nmap. It is an educational project designed to explore network fundamentals, TCP connections, and basic cybersecurity concepts.

### Project Goals

The target audience consists of students and technology beginners who want to understand how TCP connections work and how to identify open TCP ports using a simple command-line interface.

The main goal is to provide a practical learning experience through the implementation of a basic network scanning tool in Python.

## 02 — SCOPE

### In Scope

- TCP port scanning using the TCP Connect method.
- IPv4 address input.
- Hostname resolution to IPv4.
- Scanning one or multiple TCP ports.
- Support for individual ports and port ranges.
- Configurable connection timeout.
- Sequential port scanning.
- Terminal output with individual results and a scan summary.
- Input validation and error handling.

### Out of Scope

- UDP scanning.
- SYN scanning.
- IPv6 support.
- Advanced service identification.
- Operating system detection.
- Scanning entire networks.
- Concurrent port scanning.
- External dependencies in the MVP.

## 03 — REQUIREMENTS

### Functional Requirements

|ID|Requirement|
|---|---|
FR-01|The system shall accept an IPv4 address as a target.
FR-02|The system shall accept a hostname and resolve it to an IPv4 address.
FR-03|The system shall use the first IPv4 address returned by the system resolver.
FR-04|The system shall require the -p/--ports argument.
FR-05|The system shall accept individual ports, multiple ports, and port ranges.
FR-06|The system shall validate port numbers within the range of 1 to 65535.
FR-07|The system shall reject scans containing more than 256 distinct ports.
FR-08|The system shall remove duplicate ports and process them in ascending order.
FR-09|The system shall perform TCP connection attempts sequentially.
FR-10|The system shall apply a configurable timeout to each connection attempt.
FR-11|The system shall classify each connection attempt according to its result.
FR-12|The system shall display individual port results and a summary in the terminal.
FR-13|The system shall report hostname resolution and network errors separately from port states.

### Non-Functional Requirements

- The application shall have modular code.

- CLI handling shall be separated from network scanning logic.
- The application shall use Python's standard library in the MVP.
- The default connection timeout shall be 1 second.
- The timeout shall accept positive numerical values.
- The application shall provide understandable error messages.
- The application shall validate all port inputs before starting the scan.
- Each connection socket shall be properly closed after the connection attempt.
- The application shall produce predictable and consistent results.

## 04 — TECHNICAL APPROACH

### How It Works

PyPort Scanner uses the TCP Connect scanning technique.

The application attempts to establish a TCP connection with the specified target and port using Python's socket API.

The operating system handles the TCP connection establishment process, including the three-way handshake.

For each selected port:

1. The application creates a TCP socket.
2. A connection timeout is configured.
3. The application attempts to connect to the target.
4. The connection result is evaluated.
5. The socket is closed.
6. The result is stored for reporting.
7. The process repeats sequentially until all selected ports have been checked.

### CLI Usage

The target address and port selection are required.

Scan a single port:
```
pyport 127.0.0.1 -p 22
```
Scan multiple individual ports:
```
pyport 127.0.0.1 -p 22,80,443
```
Scan a port range:
```
pyport 127.0.0.1 -p 8000-8100
```
Combine individual ports and ranges:
```
pyport 127.0.0.1 -p 22,80,443,8000-8100
```
Configure the connection timeout:
```
pyport 127.0.0.1 -p 22,80,443 --timeout 2.0
```
### Port Input Rules

- Individual ports and ranges shall be separated by commas.
- Port ranges shall use the START-END format.
- Range boundaries shall be inclusive.
- Duplicate ports shall be removed.
- Ports shall be processed in ascending order.
- Invalid port numbers and malformed ranges shall be rejected.
- The entire input shall be validated before scanning starts.
- A maximum of 256 distinct ports shall be accepted per scan.

### Port States and Connection Results

|Connection Result|Reported State|Description
|---|---|---|
Connection established|OPEN|The TCP connection was successfully established.
Connection refused|CLOSED|The target actively refused the connection.
Connection timeout|NO_RESPONSE|No conclusive response was received within the configured timeout.
Other socket or network error|NETWORK_ERROR|An unexpected network error prevented the connection attempt from being completed.

The scanner shall not automatically classify a timeout as FILTERED.

A timeout does not prove that a firewall is filtering the connection.

### Target Resolution

- IPv4 addresses shall be accepted directly.
- Hostnames shall be resolved using the system resolver.
- Only IPv4 addresses shall be considered.
- If multiple IPv4 addresses are returned, the first address shall be selected.
- The selected IPv4 address shall be displayed in the scan report.
- If resolution fails or no IPv4 address is available, the scan shall stop and display a resolution error.

### Timeout Configuration

The default timeout shall be 1 second per connection attempt.

Users shall be able to override this value through the `--timeout argument`.

The timeout must be a positive numerical value.

## 05 — USER INTERFACE

### Proposed CLI Output

The application shall display the target, resolved IPv4 address, individual port results, and a summary.

Example of expected output:
```
PyPort Scanner
Target: localhost
Resolved IPv4: 127.0.0.1

PORT       STATE          TIME
22         OPEN           0.45 ms
80         CLOSED         0.32 ms
443        OPEN           0.28 ms

--------------------------------
SCAN SUMMARY
--------------------------------
Total scanned: 3
Open:          2
Closed:        1
No response:   0
Errors:        0

Scan duration: 1.05 ms
```
The values above are illustrative and do not represent an actual scan.

## 06 — TEST STRATEGY

### Testing Environment

The application shall initially be tested in authorized and controlled environments, including:

- Localhost.
- Local TCP servers.
- Local virtual machines.
- Controlled network environments.

### Expected Results

|Scenario|Preparation|Expected Result|
|---|---|---|
Open port|Local TCP server listening|OPEN
Closed port|Local port with no listening service|CLOSED
Timeout|Controlled environment that does not respond|NO_RESPONSE
Invalid hostname|Non-existent hostname|Resolution error
Invalid port|Port 0 or 65536|Validation error
Invalid range|Reversed or malformed range|Validation error
Too many ports|More than 256 distinct ports|Validation error
Duplicate ports|Repeated port numbers in the input|Each port scanned only once
Multiple ports|Combination of open and closed local ports|Correct result for each port

Both unit tests and integration tests shall be used.

## 07 — LIMITATIONS

### Known Limitations

PyPort Scanner is an educational project inspired by Nmap, not a complete Nmap clone.

The MVP has the following limitations:

- TCP scanning only.
- TCP Connect scanning only.
- IPv4 support only.
- First resolved IPv4 address selected for hostnames.
- Sequential port scanning.
- Maximum of 256 distinct ports per execution.
- Port states limited to the information available through the socket API.
- No reliable identification of filtered ports based solely on connection timeouts.
- No advanced service identification.
- No operating system detection.
- No large-scale network scanning.
- No concurrent scanning.

## 08 — REFERENCES

- [Python 3.14 — Socket Programming](https://docs.python.org/3.14/library/socket.html)
- [Python — Argparse Tutorial](https://docs.python.org/3.14/howto/argparse.html)
- [Python — Unittest](https://docs.python.org/3.14/library/unittest.html)
- [Nmap — TCP Connect Scan](https://nmap.org/book/scan-methods-connect-scan.html)
- [Nmap — Port Scanning Basics](https://nmap.org/book/man-port-scanning-basics.html)
- [IANA — Service Name and Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers)