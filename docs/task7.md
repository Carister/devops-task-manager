# Task 7: Site Reliability Engineering (SRE)

## Time spent
2 hours on Prometheus, Grafana, and Node Exporter configuration and setup  
1 hour on documentation  
1 hour on incident response procedures  
Total: **4 hours**

## Technology used
Prometheus and Node Exporter to collect metrics, Grafana to display dashboards and define alerts.

## Monitoring server
I checked the EC2 instance memory and decided to use another instance for monitoring due to limited memory.

Launched a new monitoring server instance and opened ports 3000 for Grafana, 9090 for Prometheus, and 9100 for Node Exporter on the security group.  
![Monitoring server security group with ports 3000, 9090 and 9100 open](images/task7-01.png)

I used the same security group so both instances could communicate over their private IP addresses.

## Node Exporter
Installed Node Exporter on the application server instance.  
Created a dedicated system user and systemd service file.

Enabled Node Exporter, and the app server started showing the metrics.  
![Node Exporter metrics on the application server](images/task7-02.png)

Connected the monitoring server to Node Exporter, and it could reach it via the private network.  
![Monitoring server reaching Node Exporter over the private network](images/task7-03.png)

## Prometheus
Then I installed Prometheus on the monitoring server. Created a dedicated system user and directories.

Configured Prometheus scraping jobs for Prometheus itself and for the app server to collect metrics through Node Exporter.

Created the Prometheus systemd service, which runs Prometheus under its dedicated user, stores collected metrics in `/var/lib/prometheus`, and listens on port 9090.

The targets on Prometheus are UP.  
![Prometheus targets showing UP](images/task7-04.png)

Metrics were showing when I ran a query.  
![Prometheus query returning metrics](images/task7-05.png)

## Grafana
After that, I added the Grafana repository, then installed Grafana and started it.

I set the Grafana username and password and logged in to Grafana.

Then I connected Grafana to Prometheus.  
![Grafana connected to Prometheus data source](images/task7-06.png)

After successfully connecting Prometheus, I built the Grafana dashboard in the UI and added panels for Disk, Memory, CPU, and Server availability.

**CPU**  
![Grafana CPU panel](images/task7-07.png)

**Memory**  
![Grafana memory panel](images/task7-08.png)

**Disk**  
![Grafana disk panel](images/task7-09.png)

**Server status**  
![Grafana server status panel](images/task7-10.png)

## Alerting
Then I set the contact point to get notifications.  
![Grafana email contact point](images/task7-11.png)

After that, I added alert rules for Disk, CPU, Memory, and App server status.

**App server status**  
![Alert rule: app server status](images/task7-12.png)

**CPU usage**  
![Alert rule: CPU usage](images/task7-13.png)

**Memory usage**  
![Alert rule: memory usage](images/task7-14.png)

**Disk usage**  
![Alert rule: disk usage](images/task7-15.png)
