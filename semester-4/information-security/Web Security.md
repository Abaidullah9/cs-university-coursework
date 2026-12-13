
### 1. **What is Web Security?**

* Web security means protecting computer systems, networks, and data from unauthorized access or harm.

---

### 2. **Purpose of Web Security**

* To prevent **security attacks**, mainly:

  * **Passive Attacks** (e.g., eavesdropping)
  * **Active Attacks** (e.g., data modification)
* Ensures business continuity and protection from hackers and malware.

---

### 3. **How to Achieve Web Security**

Key practices include:

* **Web & Network Firewall:** Filters incoming/outgoing data to protect against threats.
* **Update Software & Plugins:** Prevents exploitation of known vulnerabilities.
* **Backup Your Data:** Protects against data loss.
* **Website Cleanliness:** Remove unused apps/files to reduce attack surfaces.
* **Strong Password Policy:** Use complex passwords (≥10 characters, mixed characters).
* **Password Cracking Tools:** For recovering lost or hacked passwords.
* **Vulnerability Scans:** Regular scans to detect weaknesses.
* **Antivirus Software:** Scans for malware and monitors program behavior.

---

### 4. **Web Security Threats**

* **Modification of Message:** Data tampering during transmission.
* **Denial of Service (DoS/DDoS):** Overwhelms server to make it inaccessible.
* **Phishing:** Fake messages/websites to steal user data.
* **SQL Injection:** Inserting malicious SQL into input fields to access databases.
* **Malware:** Harmful software designed to damage or gain access to systems.

---

### 5. **Classification of Web Security Threats**

* **By Type of Attack:**

  * **Passive Attacks**
  * **Active Attacks**
* **By Location:** Source of the threat (internal/external).

---

### 6. **Web Security Approaches**

Based on network layers:

* **Network Level (IPSec):** Works at IP layer; transparent to users; filters selected traffic.
* **Transport Level (SSL/TLS):** Works above TCP; secure transmission; used in browsers.
* **Application Level:** Security features built directly into applications (e.g., login encryption).

---

### 7. **SSL (Secure Socket Layer)**

* Developed by Netscape.
* Purpose: Provides confidentiality, authentication, and integrity.
* Encrypts communication between client and server.
* Replaced by TLS (but often still referred to as SSL).

---

### 8. **SSL Certificate**

* A file installed on the server to enable encryption.
* Used to confirm the website’s identity and establish trust.
* Converts HTTP to HTTPS.

---

### 9. **SSL Architecture & Sub-Protocols**

SSL operates between application and transport layers, consisting of:

* **SSL Handshake Protocol:** Establishes secure connection.
* **SSL Change Cipher Spec:** Activates cipher parameters.
* **SSL Alert Protocol:** Sends error/warning alerts.
* **SSL Record Protocol:** Encrypts and transmits data.

---

### 10. **SSL Handshake Protocol (Detailed Phases)**

* **Phase 1:** Client and server exchange “Hello” messages and cipher preferences.
* **Phase 2:** Server sends certificate; may request client’s certificate.
* **Phase 3:** Key exchange; optional client authentication.
* **Phase 4:** Cipher spec activation and handshake completion.

---

### 11. **SSL Change Cipher Spec Protocol**

* Single-byte message (“1”) that activates pending cipher state for encryption.

---

### 12. **SSL Alert Protocol**

* Reports warnings or fatal errors during SSL communication.
* 2-byte format: 1st byte = alert level (1=warning, 2=fatal), 2nd byte = error code.

---

### 13. **SSL Record Protocol**

Main operations:

* **Fragmentation:** Break message into blocks.
* **Compression:** Optional, lossless.
* **MAC Addition:** Message Authentication Code for integrity.
* **Encryption:** Secure data with symmetric key.
* **Header Addition:** Contains protocol version and data length.

---

### 14. **HTTPS (HyperText Transfer Protocol Secure)**

* Secure version of HTTP, using SSL/TLS.
* Default port: **443**
* Encrypts:

  * URL
  * Page content
  * Form data
  * Cookies
  * HTTP headers

---

### 15. **HTTPS Working Process**

#### a. **Connection Initiation:**

* TLS handshake starts.
* Server shares certificate.
* Client sends encrypted secret key.
* Connection is established.

#### b. **Data Transfer:**

* Encrypted HTTP data is sent using TLS.

#### c. **Connection Closure:**

* Happens on three levels (HTTP, TLS, TCP).
* TLS closure uses `close_notify` alert.
* An improper close can be a sign of attack.

---

### 16. **Difference Between HTTP and HTTPS**

| Feature           | HTTP       | HTTPS                     |
| ----------------- | ---------- | ------------------------- |
| Security          | Unsecured  | Secured with SSL/TLS      |
| Port              | 80         | 443                       |
| Data Transmission | Plain Text | Encrypted                 |
| Trust             | Low        | High (due to certificate) |

