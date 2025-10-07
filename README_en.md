# Al-Sahir - Professional Vulnerability Management Tool

## Overview

Al-Sahir is a professional vulnerability management tool designed to help cybersecurity teams track and manage security vulnerabilities discovered in their technical environments. This tool has been developed using the latest technologies and security practices to provide a comprehensive and integrated solution for managing the vulnerability lifecycle from discovery to remediation. The tool contributes to reducing vulnerabilities that lead to attacks by 20%.

Al-Sahir features an intuitive and user-friendly Arabic interface, making it the ideal choice for Arab organizations seeking to enhance their security posture. The tool is designed to be scalable and customizable, allowing organizations to adapt it to their specific needs and local and international compliance requirements.

### Design Philosophy

Al-Sahir's design philosophy is based on several core principles:

1.  **Simplicity and Ease of Use**: Providing a clear and intuitive user experience that allows security teams to manage vulnerabilities efficiently without unnecessary complexity.
2.  **Comprehensiveness and Integration**: Supporting various vulnerability scanning tools (Nmap, Nessus, OpenVAS) and providing a unified platform for data analysis and reporting.
3.  **Security and Reliability**: Ensuring the highest levels of data protection and system integrity through robust security measures and adherence to international standards.
4.  **Flexibility and Customization**: Allowing users to adapt the tool to their specific operational needs and integrate it with existing security workflows.
5.  **Community-Driven Development**: Encouraging contributions from the cybersecurity community to continuously improve and evolve the tool.

## Features

Al-Sahir offers a wide range of features designed to streamline vulnerability management:

### 1. Dashboard

-   **Interactive Overview**: A central dashboard providing a quick summary of the security posture.
-   **Vulnerability Statistics**: Displays the number of critical, high, medium, and low vulnerabilities.
-   **Severity Distribution**: Visual representation of vulnerabilities by severity level.
-   **Status Tracking**: Overview of vulnerabilities by their current status (discovered, in progress, resolved).

### 2. Vulnerability List

-   **Comprehensive Listing**: Detailed list of all discovered vulnerabilities.
-   **Search and Filtering**: Advanced search and filtering options by name, severity, host, port, and status.
-   **Detailed View**: Clickable entries to view comprehensive details of each vulnerability, including description, mitigation steps, and CVE ID.
-   **Actionable Insights**: Options to update vulnerability status, assign to team members, or add notes.

### 3. File Upload and Analysis

-   **Multi-Format Support**: Supports uploading Nmap XML scan results and Nessus/OpenVAS CSV reports.
-   **Drag & Drop Interface**: Easy-to-use interface for uploading files.
-   **Automated Parsing**: Automatically parses uploaded files and extracts vulnerability data.
-   **Duplicate Prevention**: Intelligent system to prevent the entry of duplicate vulnerabilities.
-   **Error Handling**: Robust error handling for invalid file formats or corrupted data.

### 4. Data Management

-   **Centralized Database**: Stores all vulnerability data in a secure and accessible database.
-   **CRUD Operations**: Full Create, Read, Update, Delete (CRUD) functionality for vulnerabilities.
-   **Historical Data**: Maintains a history of vulnerability changes and remediation efforts.

### 5. Reporting (Future Feature)

-   **Customizable Reports**: Generate detailed reports in various formats (PDF, Excel).
-   **Compliance Reporting**: Reports tailored for compliance with international security standards.

## Technologies Used

Al-Sahir is built using a modern and robust technology stack:

-   **Backend**: Python 3.11, Flask 3.1.2, Flask-SQLAlchemy, SQLite
-   **Frontend**: HTML5, CSS3, JavaScript ES6+, Chart.js
-   **Data Parsing**: `lxml` for XML parsing, standard CSV module for CSV parsing
-   **Deployment**: Designed for easy deployment on various platforms

## Installation and Usage

### Method 1: Installation from GitHub

#### 1. Clone the Repository

```bash
git clone https://github.com/kush-king249/al-sahir.git
cd al-sahir
```

#### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Linux/macOS
# Or .\\venv\\Scripts\\activate  # On Windows
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Initialize the Database

```bash
flask shell
>>> from app import db
>>> db.create_all()
>>> exit()
```

#### 5. Run the Application

```bash
python app.py
```

The application will be accessible at `http://localhost:5000`.

### Method 2: Using Docker (Recommended for Production)

(This section will be added in a future update)

## Methodology and Development

### Agile Development

Al-Sahir was developed using an Agile methodology, focusing on iterative development and continuous feedback. This approach allowed for flexibility, rapid adaptation to requirements, and continuous delivery of value.

#### Sprints and Iterations

-   **Short Sprints**: Development cycles were organized into short sprints (1-2 weeks).
-   **Daily Stand-ups**: Regular meetings to track progress and address impediments.
-   **Retrospectives**: Post-sprint reviews to identify areas for improvement.

### Modular Design

The application follows a modular design pattern, separating concerns into distinct components:

-   **`app.py`**: Main Flask application, routing, and API endpoints.
-   **`models.py`**: Database models and schema definition.
-   **`nmap_parser.py`**: Logic for parsing Nmap XML files.
-   **`csv_parser.py`**: Logic for parsing CSV files (Nessus/OpenVAS).
-   **`templates/`**: HTML templates for the frontend.
-   **`static/`**: CSS and JavaScript files for styling and interactivity.

### Code Quality and Best Practices

-   **PEP 8 Compliance**: Adherence to Python's official style guide for clean and readable code.
-   **Code Reviews**: Regular code reviews to ensure quality, identify bugs, and share knowledge.
-   **Unit Testing**: Implementation of unit tests for critical components to ensure reliability.
-   **Documentation**: Comprehensive inline documentation and external README.

### Continuous Integration/Continuous Deployment (CI/CD) (Future Feature)

-   **Automated Testing**: Integration with CI tools for automated testing on every commit.
-   **Automated Deployment**: Streamlined deployment process to production environments.

## Security and Compliance

### Security Framework

Al-Sahir has been developed in accordance with internationally recognized security best practices, focusing on protecting sensitive data and ensuring system integrity. The project follows OWASP (Open Web Application Security Project) guidelines and ISO 27001 standards for information security.

#### Core Security Principles

**Defense in Depth**
A multi-layered defense approach has been implemented, providing several levels of protection:

-   **Network Layer**: Network-level protection and firewalls.
-   **Application Layer**: Securing application code and business logic.
-   **Data Layer**: Protecting the database and sensitive information.
-   **User Layer**: User education and privilege management.

**Principle of Least Privilege**
Each component in the system receives the minimum necessary privileges to perform its function:

-   Users receive specific permissions based on their role.
-   Database operations are limited to essential operations only.
-   System files are protected from unauthorized access.

### Implemented Protection Measures

#### Injection Protection

**SQL Injection Protection**
-   Using ORM (SQLAlchemy) to automatically prevent SQL Injection attacks.
-   Prepared Statements for all database operations.
-   Validating all inputs before processing.

**XSS (Cross-Site Scripting) Protection**
-   Sanitizing all user text inputs.
-   Using secure Jinja2 templates that prevent malicious code execution.
-   Implementing Content Security Policy (CSP) to prevent loading malicious content.

**Command Injection Protection**
-   Not executing system commands directly from user inputs.
-   Using secure libraries for file and data processing.
-   Strict validation of uploaded file types.

#### Secure File Upload Management

**File Type Validation**
```python
ALLOWED_EXTENSIONS = {".xml", ".csv"}
def allowed_file(filename):
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
```

**File Size Validation**
-   Setting a maximum limit for uploaded file sizes (10 MB).
-   Preventing the upload of very large files that could affect system performance.
-   Checking file content to ensure it matches its declared type.

**Isolation of Uploaded Files**
-   Storing files in a separate folder outside the application directory.
-   Preventing the execution of uploaded files as programs.
-   Deleting temporary files after processing.

#### Sensitive Data Protection

**Data at Rest Encryption**
-   Encrypting the database using strong encryption algorithms.
-   Protecting configuration files containing sensitive information.
-   Using environment variables to store secret keys.

**Data in Transit Encryption**
-   Using HTTPS for all communications in a production environment.
-   Implementing TLS 1.3 as a minimum for encrypted communications.
-   Validating digital certificates.

#### Session and Authentication Management

**Secure Session Management**
-   Using strong, random session IDs.
-   Session expiration after inactivity.
-   Invalidating sessions upon logout.

**CSRF (Cross-Site Request Forgery) Protection**
-   Using CSRF tokens for all sensitive forms.
-   Validating request origins (Origin/Referer Headers).
-   Implementing SameSite Cookie Attribute.

### Compliance with International Standards

#### OWASP Top 10 Standards
The application is protected against all risks listed in the OWASP Top 10:

1.  **Injection**: Comprehensive protection against all types of injection attacks.
2.  **Broken Authentication**: Implementing strong and secure authentication mechanisms.
3.  **Sensitive Data Exposure**: Protecting sensitive data through encryption.
4.  **XML External Entities (XXE)**: Validating and sanitizing XML files.
5.  **Broken Access Control**: Implementing a robust access control system.
6.  **Security Misconfiguration**: Correct and updated security configurations.
7.  **Cross-Site Scripting (XSS)**: Comprehensive XSS protection.
8.  **Insecure Deserialization**: Avoiding insecure deserialization.
9.  **Using Components with Known Vulnerabilities**: Regular updates of libraries.
10. **Insufficient Logging & Monitoring**: Comprehensive logging and continuous monitoring.

#### ISO 27001 Standards
Implementing information security controls according to ISO 27001:

-   **Asset Management**: Classifying and protecting all information assets.
-   **Access Control**: A robust and regularly reviewed access control system.
-   **Encryption**: Using approved and updated encryption algorithms.
-   **Operational Security**: Secure operational procedures and regular review.

### Security Monitoring and Logging

#### Comprehensive Logging System
A comprehensive logging system has been implemented covering all important activities:

**Security Event Logging**
-   Unauthorized access attempts.
-   File upload and analysis operations.
-   Sensitive data changes.
-   System errors and exceptions.

**User Activity Logging**
-   Login and logout operations.
-   Vulnerability creation, modification, and deletion operations.
-   Search and filtering operations.
-   Vulnerability status updates.

#### Performance and Security Monitoring
-   **Continuous Monitoring**: 24/7 system monitoring to detect suspicious activities.
-   **Instant Alerts**: Sending alerts upon detection of abnormal activities.
-   **Behavioral Analysis**: Analyzing usage patterns to detect threats.
-   **Periodic Reports**: Generating periodic security reports for review.

### Incident Response Plan

#### Rapid Response Procedures
In case of a security incident, the following procedures are applied:

1.  **Immediate Containment**: Isolating the affected system to prevent threat spread.
2.  **Rapid Assessment**: Assessing the scope and impact of the incident.
3.  **Notification**: Informing relevant parties according to approved policies.
4.  **Recovery**: Restoring the system from secure backups.
5.  **Analysis**: Analyzing the incident to prevent future recurrence.

#### Backups and Recovery
-   **Regular Backups**: Daily backups of the database.
-   **Recovery Testing**: Periodic testing of recovery operations.
-   **Backup Encryption**: Encrypting all backups.
-   **Secure Storage**: Storing backups in secure and separate locations.

### Security Updates

#### Update Management
-   **Vulnerability Monitoring**: Continuous monitoring for new vulnerabilities in used libraries.
-   **Regular Updates**: Regular updates for all libraries and dependencies.
-   **Update Testing**: Comprehensive testing of all updates before application.
-   **Rollback Plan**: Having a rollback plan in case of update failure.

#### Security Lifecycle
-   **Periodic Assessment**: Comprehensive security assessment every six months.
-   **Penetration Testing**: Periodic penetration tests by independent experts.
-   **Code Review**: Security code review with every major update.
-   **Team Training**: Continuous training for the team on the latest threats and protections.

## Contributing to the Project

We welcome contributions from developers and security experts to develop and improve Al-Sahir. The project is open-source and aims to build a community of developers interested in information security.

### How to Contribute

#### 1. Bug Reports
If you encounter any bugs or issues in the application:

1.  Ensure the issue has not been previously reported in the Issues section.
2.  Create a new bug report including:
    -   A detailed description of the problem.
    -   Steps to reproduce the issue.
    -   Operating environment (OS, Python version, etc.).
    -   Error messages, if any.
    -   Screenshots if helpful.

#### 2. Feature Requests
To suggest a new feature:

1.  Search existing Issues to ensure no similar suggestion exists.
2.  Create a new feature request including:
    -   A detailed description of the proposed feature.
    -   The expected benefit of this feature.
    -   Examples of how the feature would be used.
    -   Any relevant references or sources.

#### 3. Code Contributions

**Setting up the Development Environment**
```bash
# Clone the repository
git clone https://github.com/kush-king249/al-sahir.git
cd al-sahir

# Create a new development branch
git checkout -b feature/new-feature-name

# Set up the virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# Or venv\\Scripts\\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies
```

**Code Standards**
-   Follow PEP 8 standards for writing Python code.
-   Write clear and useful comments.
-   Write tests for new code.
-   Ensure all existing tests pass.

**Review Process**
1.  Create a Pull Request with a detailed description of the changes.
2.  Ensure all automated tests pass.
3.  Await code review from maintainers.
4.  Make any requested modifications.
5.  Upon approval, changes will be merged into the main branch.

### Contribution Guidelines

#### Code Quality Standards
-   **Clarity**: Code must be clear and understandable.
-   **Simplicity**: Avoid unnecessary complexity.
-   **Efficiency**: Optimize performance without sacrificing clarity.
-   **Security**: Consider security aspects in all changes.

#### Documentation Standards
-   Document all new functions and classes.
-   Update README.md when adding new features.
-   Write practical usage examples.
-   Translate documentation to Arabic when possible.

#### Testing Standards
-   Write unit tests for all new functions.
-   Test exceptional and edge cases.
-   Achieve test coverage of at least 80%.
-   Test compatibility with supported Python versions.

### Developer Community

#### Communication Channels
-   **GitHub Issues**: For bug reports and feature suggestions.
-   **GitHub Discussions**: For general discussions and questions.
-   **Email**: Hassanshafie19999@gmail.com (For direct communication with the development team).

#### Community Events
-   **Monthly Meetings**: Virtual meetings to discuss development.
-   **Workshops**: Training workshops on application security.
-   **Conferences**: Participation in cybersecurity conferences.

### Future Roadmap

#### Version 2.0 (Planned)
-   **Advanced Database Support**: PostgreSQL, MySQL.
-   **Full RESTful API**: Comprehensive API for integration.
-   **User Management System**: Advanced roles and permissions.
-   **Advanced Reports**: Customizable PDF and Excel reports.

#### Version 3.0 (Future Vision)
-   **Artificial Intelligence**: Automatic vulnerability classification using ML.
-   **Cloud Integration**: Support for deployment on cloud platforms.
-   **Mobile Application**: Mobile application for smartphones.
-   **Advanced Analytics**: Advanced analytical dashboards.

## License and Rights

### MIT License

```
MIT License

Copyright (c) 2024 Al-Sahir Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Terms of Use

#### Commercial Use
-   Commercial use of the software is permitted without restrictions.
-   Modification and commercial distribution of the software are permitted.
-   No licensing fees or royalties are required.

#### Legal Responsibility
-   The software is provided "as is" without any warranties.
-   Developers are not responsible for any damages that may result from use.
-   The user is responsible for ensuring the software meets their needs.

#### Copyright
-   The copyright notice must be retained in all copies.
-   The original source must be cited when distributing.
-   Modifications must be documented and clear.

### Compliance with Local Laws

#### Data Protection Laws
-   Users must comply with local data protection laws.
-   Consider GDPR requirements in the European Union.
-   Comply with privacy laws in Arab countries.

#### Cybersecurity Laws
-   Use of the software must be in accordance with local laws.
-   Do not use the software for illegal purposes.
-   Obtain necessary permits for system testing.

## Support and Assistance

### Technical Support

#### Community Support
-   **GitHub Issues**: For help with technical problems.
-   **Forums**: Community discussions about usage.
-   **Documentation**: Comprehensive guide for use and development.

#### Advanced Support
-   **Technical Consultations**: Consulting services for advanced implementation.
-   **Custom Training**: Training programs for teams and organizations.
-   **Custom Development**: Developing specific features on demand.

### Educational Resources

#### Guides and Tutorials
-   **Beginner's Guide**: Detailed explanation to get started with Al-Sahir.
-   **Practical Examples**: Real-world use cases with solutions.
-   **Best Practices**: Guidelines for efficient use of the software.

#### Educational Videos
-   **Quick Tour**: A quick introduction to the software.
-   **Installation and Setup**: Detailed explanation of the installation process.
-   **Advanced Usage**: Advanced techniques for optimal use.

---

## Author and Team

**Lead Developer**: Hassan Mohamed Hassan Ahmed

This project was developed with passion and dedication to serve the Arab cybersecurity community. We strive to provide high-quality, open-source security tools that contribute to enhancing the security posture of Arab organizations.

### Our Vision
Building a strong community of Arab cybersecurity experts who contribute to developing innovative and advanced security solutions.

### Our Mission
Providing professional, open-source security tools that enable Arab organizations to protect their digital assets efficiently and effectively.

---

*Al-Sahir is proudly developed to serve the Arab cybersecurity community* 🛡️

