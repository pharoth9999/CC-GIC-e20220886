# Cloud Lab 8: Getting Started with Cost Estimation (individual report)

- **Student name:** THY PHAROTH
- **Student ID:** e20220886
- **Learner Lab user name:** user5623384
- **Date completed:** 2026-12-26
- **Public estimate link:** https://calculator.aws/#/estimate?id=04569642817aebc397e242501b6d095210fff34d

---

## Task evidence

### 1. Services added

![My Estimate with all three services](images/01-services-added.png)

My Estimate lists Elastic Load Balancing, Amazon EC2 and Amazon RDS for MySQL. This shows that all three parts of the web application were added.

### 2. Load balancer configuration

![Load balancer configuration](images/02-load-balancer.png)

This shows one Application Load Balancer in US West (Oregon) with its LCU values: 0.36 GB per hour processed, 100 new connections per second, 3 minute connections, 400 requests per second and 20 rule evaluations per request.

### 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

This shows a Linux t4g.small instance with On-Demand pricing and 30 GB of gp3 storage. The daily spike workload runs 1 instance normally and 2 at peak, Monday to Friday.

### 4. Estimate summary

![Estimate summary](images/04-summary.png)

The summary shows the estimated cost of each service and the total.

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---|---|
| Application Load Balancer | 51.47 USD | 617.64 USD |
| Amazon EC2 | 32.19 USD | 386.28 USD |
| Amazon RDS for MySQL | 285.07 USD | 3420.84 USD |
| **Total** | 368.73 USD | 4424.76 USD |

### 5. CSV export

![CSV export dialog and downloaded file](images/05-csv-export.png)

This shows the export confirmation and the downloaded CSV file, saved in this folder as `estimate.csv`.

### 6. Share link

![Share dialog with public link](images/06-share-link.png)

The Share dialog confirms that the estimate was saved and gives the public link listed at the top of this report.

---

## Clean up

No AWS resources were created, because this lab only uses AWS Pricing Calculator. There is nothing to delete.