import sys
def parse_line(parts):
    if len(parts) != 4:
        raise ValueError("Malformed line")

    if parts[1] not in ["INFO", "WARN", "ERROR"]:
        raise ValueError("Invalid level")

    if parts[2].strip() == "":
        raise ValueError("Empty service")

    if not parts[3].isdigit():
        raise ValueError("Invalid response time")

    return parts[1], parts[2], int(parts[3])
 
malformed_lines = []
valid_lines = 0
level_counts = {
    "INFO": 0,
    "WARN": 0,
    "ERROR": 0
}
services = {}

for line_number, line in enumerate(sys.stdin, start=1):
    parts = line.strip().split("|")
    try:
        level, service, response_ms = parse_line(parts)

    except ValueError:
        malformed_lines.append(line_number)
        continue

    valid_lines += 1
    level_counts[level] += 1
    if service not in services:
        services[service] = {
            "requests": 0,
            "total_time": 0,
            "errors": 0
        }
    services[service]["requests"] += 1
    services[service]["total_time"] += response_ms
    
    if level == "ERROR":
        services[service]["errors"] += 1
                
            
            
print(f"Total lines: {valid_lines + len(malformed_lines)}")
print(f"Valid lines: {valid_lines}")
if len(malformed_lines) > 0: 
    print(f"Malformed lines: {', '.join(map(str, malformed_lines))}")
else:
    print("Malformed lines: none")    
    
print(f"Levels: INFO={level_counts['INFO']} WARN={level_counts['WARN']} ERROR={level_counts['ERROR']}")

# print(f"auth: {services['auth']['requests']} requests")
for service in sorted(services):
    average = services[service]["total_time"] / services[service]["requests"]
    print(f"{service}: {services[service]['requests']} requests, avg {average:.1f} ms, {services[service]['errors']} errors")

slowest_service = None
slowest_average = -1

for service in sorted(services):
    average = services[service]["total_time"] / services[service]["requests"]

    if average > slowest_average:
        slowest_average = average
        slowest_service = service
        
if slowest_service is None:
    print(f"Slowest service: none")
else:
    print(f"Slowest service: {slowest_service} ({slowest_average:.1f} ms)")