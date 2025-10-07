import csv

def parse_csv(csv_content):
    vulnerabilities = []
    # Assuming a simple CSV format for demonstration, e.g., Name,Description,Severity,Host,Port,Status,Mitigation,CVE_ID
    # In a real scenario, this would need to be more robust to handle various CSV formats from Nessus/OpenVAS
    reader = csv.reader(csv_content.splitlines())
    headers = [header.strip() for header in next(reader)] # Read header

    for row in reader:
        if not row: # Skip empty rows
            continue
        
        row_dict = dict(zip(headers, row))
        
        # Basic validation and mapping
        name = row_dict.get("Name", "Unknown Vulnerability")
        description = row_dict.get("Description", "No description provided.")
        severity = row_dict.get("Severity", "Informational")
        host = row_dict.get("Host", "Unknown Host")
        port = int(row_dict.get("Port", 0)) if row_dict.get("Port") else None
        status = row_dict.get("Status", "Discovered")
        mitigation_notes = row_dict.get("Mitigation", "No mitigation notes.")
        cve_id = row_dict.get("CVE_ID", None)

        vulnerabilities.append({
            "name": name,
            "description": description,
            "severity": severity,
            "host": host,
            "port": port,
            "status": status,
            "mitigation_notes": mitigation_notes,
            "cve_id": cve_id
        })
    return vulnerabilities


