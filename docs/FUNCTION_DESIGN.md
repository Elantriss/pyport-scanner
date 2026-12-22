# Function Design — PyPort Scanner

## 01 — Function Overview

The following table describes the proposed functions, their inputs, and their expected outputs.

| Function | Input | Output |
|---|---|---|
| `parse_args()` | CLI arguments | `argparse.Namespace` |
| `parse_ports()` | Port specification string | `list[int]` |
| `resolve_target()` | String (IP address or hostname) | `str` (IPv4 address) |
| `scan_port()` | IPv4 address, port, timeout | `dict` (individual scan result) |
| `scan_ports()` | IPv4 address, list of ports, timeout | `list[dict]` |
| `generate_summary()` | Scan results and duration | `dict` (summary statistics) |
| `display_report()` | Target, scan results, and summary | `None` |
| `main()` | No required arguments | `None` |

## 02 — Function Responsibilities

### `parse_args()`

Receives and parses the arguments provided by the user through the command-line interface (CLI).

### `parse_ports()`

Parses individual ports and port ranges, validates the input values, and returns an organized list of port numbers.

### `resolve_target()`

Determines whether the target is an IPv4 address or a hostname. If necessary, resolves the hostname and returns the selected IPv4 address.

### `scan_port()`

Attempts to establish a TCP connection to a specific port, classifies the connection result, and returns the corresponding scan information.

### `scan_ports()`

Iterates through the list of ports, calls `scan_port()` for each port, and stores the individual scan results.

### `generate_summary()`

Calculates the number of ports for each state and organizes the scan statistics.

### `display_report()`

Formats and displays the scan results and summary in the terminal.

### `main()`

Coordinates the application workflow by calling the functions in the required execution order.