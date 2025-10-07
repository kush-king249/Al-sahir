import xml.etree.ElementTree as ET

def parse_nmap_xml(xml_content):
    vulnerabilities = []
    root = ET.fromstring(xml_content)

    for host_elem in root.findall(".//host"):
        address_elem = host_elem.find("address")
        host_address = address_elem.get("addr") if address_elem is not None else "Unknown Host"

        for port_elem in host_elem.findall(".//port"):
            port_id = port_elem.get("portid")
            service_elem = port_elem.find("service")
            service_name = service_elem.get("name") if service_elem is not None else "Unknown Service"

            # Nmap XML doesn't directly provide 'vulnerabilities' in a standard format
            # For demonstration, we'll simulate a vulnerability based on open ports/services
            # In a real scenario, this would involve correlating with a vulnerability database
            # or parsing specific script outputs.
            
            # Example: If a common vulnerable service is found, mark it as a potential vulnerability
            if service_name.lower() in ["http", "ftp", "ssh", "telnet"]:
                vulnerabilities.append({
                    "name": f"Potentially vulnerable {service_name} service",
                    "description": f"Open {service_name} service detected on port {port_id}. This might indicate a potential vulnerability if not properly secured.",
                    "severity": "Medium",
                    "host": host_address,
                    "port": int(port_id),
                    "status": "Discovered",
                    "mitigation_notes": f"Review configuration of {service_name} on {host_address}:{port_id}. Ensure latest patches are applied and strong authentication is used.",
                    "cve_id": None # Placeholder, would require lookup
                })
            else:
                # For other open ports, just list them as information
                vulnerabilities.append({
                    "name": f"Open port {port_id} ({service_name})",
                    "description": f"Port {port_id} with service {service_name} is open.",
                    "severity": "Informational",
                    "host": host_address,
                    "port": int(port_id),
                    "status": "Discovered",
                    "mitigation_notes": "Ensure this port is intentionally open and secured.",
                    "cve_id": None
                })
    return vulnerabilities


