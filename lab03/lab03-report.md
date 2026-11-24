# Cloud Lab 3 Submission — AWS Storage (S3, EBS, EFS)

- **Student name:** THY PHAROTH
- **Student ID:** e20220886
- **Learner Lab user name:** user5623384
- **Date completed:** 2026-11-24

---

## Task evidence

### Part 1 — Amazon S3 static website

#### S3 bucket

![S3 bucket list](screen_shot/01-s3-bucket-list.png)

The bucket `static-web-bucket-474495693303` was created in **US East (N. Virginia) us-east-1**. Adding the account ID to the name keeps it globally unique.

#### Uploaded objects

![S3 objects](screen_shot/02-s3-objects.png)

The bucket contains the two website files, both in the **Standard** storage class:

- `index.html` (1.4 KB), the home page.
- `error.html` (488 B), the error page.

#### Website in the browser

![S3 static website](screen_shot/03-s3-website.png)

Opening the website endpoint `http://static-web-bucket-474495693303.s3-website-us-east-1.amazonaws.com` shows the "Understanding AWS Storage Options - From Zero to Hero" page from `index.html`. This proves static website hosting is enabled and the objects can be read publicly.

### Part 2 — Amazon EBS

#### Mounting the volume and checking the data

![EBS mount on instance-1](screen_shot/04-ebs-volumes.png)

On `instance-1` (i-08ab1a8b6eb440ada, 172.31.40.235), I unmounted the volume, mounted `/dev/nvme1n1` again at `/mnt/my-ebs-volume`, and listed its contents. `lsblk` shows the 8 GB disk mounted, and `testfile.txt` still reads `This is a test file`, so the data stays on the volume after it is unmounted.

```bash
umount /mnt/my-ebs-volume
mkdir -p /mnt/my-ebs-volume
mount /dev/nvme1n1 /mnt/my-ebs-volume
lsblk
cat /mnt/my-ebs-volume/testfile.txt
```

#### Attached volume seen by `lsblk`

![lsblk on instance-1](screen_shot/05-ebs-lsblk..png)

`lsblk` on `instance-1` lists two disks:

- `nvme0n1` (8 GB), the root volume, mounted at `/`.
- `nvme1n1` (8 GB), the extra EBS volume, attached but not yet mounted.

#### Volume moved to a second instance

![EBS on instance-2](screen_shot/06-ebs-second-instance.png)

I detached the volume from `instance-1` and attached it to `instance-2` (i-0d306f34f54424d9a, 172.31.44.77). After mounting `/dev/nvme1n1` there, `cat testfile.txt` returns `This is a test file`. The data written on the first instance moved with the volume, because an EBS volume is a separate disk that can attach to one instance at a time.

```bash
sudo mkdir /mnt/my-ebs-volume
sudo mount /dev/nvme1n1 /mnt/my-ebs-volume
cat /mnt/my-ebs-volume/testfile.txt
```

### Part 3 — Amazon EFS

#### EFS file system

![EFS file system](screen_shot/07-efs-file-system.png)

The file system `clab-efs` (fs-01ace137785c8e04d) is **Available**, with these settings:

- **Performance mode:** General Purpose
- **Throughput mode:** Elastic
- **Encryption:** encrypted
- **Availability zone:** Regional
- **DNS name:** `fs-01ace137785c8e04d.efs.us-east-1.amazonaws.com`

#### Writing a file from instance-1

![EFS write from instance-1](screen_shot/08-efs-write.png)

On `instance-1` (172.31.40.235), `df -h | grep efs` shows the EFS mounted at `/home/ubuntu/efsmount`. I then wrote `file_from_1.txt` into it, and `ls` lists the new file.

```bash
cd /home/ubuntu/efsmount
df -h | grep efs
echo "Creating a sample file from instance 1" | sudo tee -a file_from_1.txt
ls
```

#### Reading the file from instance-3

![EFS read from instance-3](screen_shot/09-efs-read.png)

On `instance-3` (i-024b99e21e1c7aafa, 172.31.10.100), I mounted the same file system with `amazon-efs-utils`. `ls` and `cat` then show `file_from_1.txt` and its text. Unlike EBS, EFS can be mounted by many instances at the same time, and they all see the same files.

```bash
sudo mkdir -p /home/ubuntu/efsmount/
sudo mount -t efs fs-01ace137785c8e04d efsmount/
cd /home/ubuntu/efsmount
ls
cat file_from_1.txt
```

---

## Questions

<!-- Answer the lab's questions here, in your own words. -->

1. **Question 1**

   Answer.

2. **Question 2**

   Answer.

---

## Problems and how I solved them (optional)

On `instance-3`, after `sudo su`, the command `cd ~/efsmount` failed with `No such file or directory`. As root, `~` means `/root`, not `/home/ubuntu`, so the shortcut pointed at a folder that doesn't exist. Using the full path `cd /home/ubuntu/efsmount` fixed it.

## AI note (optional)

<!-- One suggestion an AI tool gave you and how you checked it. -->

## Clean up

- [x] S3 bucket `static-web-bucket-474495693303` emptied and deleted.
- [x] EBS volume detached and deleted.
- [x] EFS file system `clab-efs` deleted.
- [x] EC2 instances `instance-1`, `instance-2` and `instance-3` terminated.
- [x] Any security groups created for this lab deleted.
