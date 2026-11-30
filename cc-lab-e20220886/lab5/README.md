# Cloud Lab 5 Submission — AWS Database Options (RDS, Aurora, DynamoDB)

- **Student name:** THY PHAROTH
- **Student ID:** e20220886
- **Learner Lab user name:** user5623384
- **Date completed:** 2026-11-30

---

## Task evidence

### Security group

![Security group](images/01-security-group.png)

`aws-database-options-security-group` (sg-0237d71948333882c) was created in VPC vpc-0ff6f78c6ce054b31 with the description "Security group for aws database options". It has 3 inbound rules and 1 outbound rule:

- **SSH, TCP 22**, so I can connect to the instance.
- **Custom TCP 8000**, for the FastAPI backend.
- **Custom TCP 5173**, for the Vite frontend.

### EC2 instance

![EC2 instance running](images/02-ec2-running.png)

`aws-database-options-lab-instance` (i-0bdc02c576c091498) is **Running** as a **t2.micro** in **us-east-1d**, and **2/2 status checks passed**. It hosts the social media application.

### S3 bucket

![S3 bucket permissions](images/03-s3-bucket.png)

The bucket `clab-imagestore-e20220886-2026` was created in us-east-1 to store the app's images. **Block all public access** is turned **Off** and the bucket policy was saved ("Successfully edited bucket policy"), so the app's images can be read publicly.

### Amazon RDS (MySQL)

![RDS MySQL instance](images/04-rds-sql.png)

`aws-dbo-sql` is a **MySQL Community** DB instance, class **db.t4g.small**, in **us-east-1d**. Its status is **Available**. The banner "Successfully modified aws-dbo-sql" shows the instance settings were updated after creation.

### Amazon Aurora cluster

![Aurora cluster](images/05-aurora-cluster.png)

`aws-dbo-aurora` is an **Aurora MySQL** regional cluster in us-east-1 with 1 instance. Its writer instance `aws-dbo-aurora-instance-1` (db.t4g.medium, us-east-1d) is **Available**. Aurora separates the cluster (shared storage and endpoints) from the instances that do the compute.

### Amazon DynamoDB table

![DynamoDB posts table](images/06-dynamodb-table.png)

The `posts` table is **Active**, with partition key **`post_id` (String)**, no sort key, and no indexes. Unlike RDS, DynamoDB is serverless: there is no instance to choose, only the table and its key.

### Starting the application

![Application start](images/07-app-start.png)

On the EC2 instance (public IP 13.220.88.247, private IP 172.31.21.107), I connected with EC2 Instance Connect and ran `npm start`. It uses `concurrently` to start both parts of the app:

- **Frontend:** Vite v5.3.3, ready in 698 ms, listening on port **5173**.
- **Backend:** FastAPI (Uvicorn) in production mode on `http://0.0.0.0:8000`, with "Application startup complete".

```bash
npm start
# > concurrently "npm run dev:backend" "npm run dev:frontend"
```

### Application in the browser

![App sign-in page](images/08-app-browser.png)

Opening `http://13.220.88.247:5173` shows the app's "Sign in to your account" page. It loads from my own computer, which proves the security group rule for port 5173 works.

### Sign-up and creating a post

![Post created](images/10-signup-post.png)

After signing up and logging in, I created a post from the `/home` page. The post "lazy steav — i dont want to do anything" appears in the feed, which shows the app can write data to its database and read it back.

### Final infrastructure

![Final infrastructure](images/09-final-infrastructure.png)

Summary of all the resources running together at the end of the lab:

| Service | Resource | Status |
|---|---|---|
| EC2 | `aws-database-options-lab-instance` (t2.micro) | Running, 2/2 checks |
| EC2 security group | `aws-database-options-security-group` | Created |
| RDS | `aws-dbo-sql` (MySQL) | Available |
| Aurora | `aws-dbo-aurora` + `aws-dbo-aurora-instance-1` | Available |
| DynamoDB | `posts` | Active |
| S3 | `clab-imagestore-e20220886-2026` | Created |

---

## Questions

<!-- Answer the lab's questions here, in your own words. -->

1. **Question 1**

   Answer.

2. **Question 2**

   Answer.

---

## Problems and how I solved them (optional)

<!-- An error you met, what caused it, and how you fixed it. -->

## AI note (optional)

<!-- One suggestion an AI tool gave you and how you checked it. -->

## Clean up

- [x] EC2 instance `aws-database-options-lab-instance` terminated.
- [x] Aurora instance `aws-dbo-aurora-instance-1` and cluster `aws-dbo-aurora` deleted.
- [x] RDS instance `aws-dbo-sql` deleted.
- [x] DynamoDB table `posts` deleted.
- [x] S3 bucket `clab-imagestore-e20220886-2026` emptied and deleted.
- [x] Security group `aws-database-options-security-group` deleted.
