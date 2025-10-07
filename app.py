from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from models import db, Vulnerability
from nmap_parser import parse_nmap_xml
from csv_parser import parse_csv
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///al_sahir.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

# Create database tables if they don\\'t exist
with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/vulnerabilities", methods=["GET"])
def get_vulnerabilities():
    vulnerabilities = Vulnerability.query.all()
    return jsonify([v.to_dict() for v in vulnerabilities])

@app.route("/api/vulnerabilities/<int:vuln_id>", methods=["GET"])
def get_vulnerability(vuln_id):
    vulnerability = Vulnerability.query.get_or_404(vuln_id)
    return jsonify(vulnerability.to_dict())

@app.route("/api/vulnerabilities/<int:vuln_id>", methods=["PUT"])
def update_vulnerability(vuln_id):
    vulnerability = Vulnerability.query.get_or_404(vuln_id)
    data = request.get_json()
    vulnerability.status = data.get("status", vulnerability.status)
    vulnerability.mitigation_notes = data.get("mitigation_notes", vulnerability.mitigation_notes)
    db.session.commit()
    return jsonify(vulnerability.to_dict())

@app.route("/api/vulnerabilities/<int:vuln_id>", methods=["DELETE"])
def delete_vulnerability(vuln_id):
    vulnerability = Vulnerability.query.get_or_404(vuln_id)
    db.session.delete(vulnerability)
    db.session.commit()
    return jsonify({"message": "Vulnerability deleted"})

@app.route("/api/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file:
        file_content = file.read().decode("utf-8")
        filename = file.filename.lower()
        parsed_vulnerabilities = []

        if filename.endswith(".xml"):
            try:
                parsed_vulnerabilities = parse_nmap_xml(file_content)
            except Exception as e:
                return jsonify({"error": f"Error parsing Nmap XML: {str(e)}"}), 400
        elif filename.endswith(".csv"):
            try:
                parsed_vulnerabilities = parse_csv(file_content)
            except Exception as e:
                return jsonify({"error": f"Error parsing CSV: {str(e)}"}), 400
        else:
            return jsonify({"error": "Unsupported file type. Only .xml and .csv are supported."}), 400

        new_vulnerabilities_count = 0
        with app.app_context():
            for vuln_data in parsed_vulnerabilities:
                # Check if a similar vulnerability already exists to avoid duplicates
                existing_vuln = Vulnerability.query.filter_by(
                    name=vuln_data["name"],
                    host=vuln_data["host"],
                    port=vuln_data["port"]
                ).first()
                if not existing_vuln:
                    new_vuln = Vulnerability(
                        name=vuln_data["name"],
                        description=vuln_data["description"],
                        severity=vuln_data["severity"],
                        host=vuln_data["host"],
                        port=vuln_data["port"],
                        status=vuln_data["status"],
                        mitigation_notes=vuln_data["mitigation_notes"],
                        cve_id=vuln_data["cve_id"]
                    )
                    db.session.add(new_vuln)
                    new_vulnerabilities_count += 1
            db.session.commit()

        return jsonify({"message": f"Successfully processed file. Added {new_vulnerabilities_count} new vulnerabilities.", "vulnerabilities_found": len(parsed_vulnerabilities)}), 200

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')

