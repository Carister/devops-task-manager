**Incident Response Procedure**

**Purpose**  
This document outlines the basic incident response procedures to be followed for the DevOps Task Manager application.

**Monitoring Setup**  
It includes;

1. Prometheus and Node Exporter to collect metrics from the application server  
2. Grafana to display dashboards and define alert rules  
3. Email notifications configured in Grafana to send alert notifications  
4. The application server that hosts the Flask application and PostgreSQL database

**Incident Response Procedure**  
All incidents follow these procedures:

1. **Preparation**

Before anything breaks, a response plan is written.   
For DevOps Task Manager, Prometheus, Grafana, and Node Exporter are running to collect metrics  
Grafana alert rules are configured for server availability, CPU, memory, and disk usage  
Alert notifications are sent to [monginacarister@gmail.com](mailto:monginacarister@gmail.com)  
Runbooks for common failures are written below  
The DevOps Engineer receives the alerts, investigates the issues, resolves them, and documents them

2. **Detection and Analysis**

Receive an alert notification or identify something is wrong on the Grafana dashboard  
Confirm the incident, check the affected service, collect metrics and logs to identify the root cause, and add a severity level.

3. **Containment and Recovery**

Take the appropriate action to restore the affected service or reduce impact  
Monitor the service to ensure the application is healthy, metrics have recovered, and the alert has returned to normal.

4. **Post-incident** 

Document the incident, root cause, action taken, impact, update the runbooks, and the response plan.

**Incident Scenarios**  
**1st Scenario: Application server down**  
Alert: ApplicationServerDown  
Severity: Critical

**Investigation:**  
Check if the server is reachable 
Investigate Node Exporter and connectivity between Prometheus and the server 
Run systemctl status for the application server and PostgreSQL  
Review application logs

**Mitigation:**  
Restart the failed service  
Reboot the app

**Verification:**  
Application /health endpoint returns a response  
Prometheus targets show the target as UP

**2nd Scenario: High CPU Usage**  
Alert: High CPU Usage  
Trigger: CPU utilization exceeds 80% for 5mins  
Severity: Warning

**Investigation:**  
Connect to the server  
Run top command to identify the service consuming excess CPU  
Review application logs for unusual activity

**Mitigation:**  
Restart the affected service  
Optimize or kill slow app operations  
Increase instance capacity if the issue persists

**Verification:**  
CPU utilization is back below the threshold in Grafana  
App response is healthy

**3rd Scenario: High Memory Usage**  
Alert: HighMemoryUsage  
Trigger: Memory utilization exceeds 85% for 5mins  
Severity: Warning

**Investigation:**  
Run free \-h to check available memory  
Identify processes consuming excess memory  
Check for leaks  
Inspect app and container logs

**Mitigation**  
Restart the service  
Increase the instance size  
Optimize application resource usage

**Verification:**  
Memory utilization is back below the threshold in Grafana  
Application health endpoint is healthy

**4th Scenario: High Disk Usage**  
Alert: HighDiskUsage  
Trigger: Disk usage exceeds 90% for 5mins  
Severity: Critical

**Investigation:**  
Run df \-h to check utilization  
Run du \-sh /var/log/\* to check large log directories  
Check database files and app data  
Inspect Docker disk usage

**Mitigation:**  
Clear old logs and temp files  
Rotate logs  
Increase the volume

**Verification:**  
Run df \-h to confirm available space has improved  
Disk utilization is below the threshold in Grafana  
The app and database are functional

