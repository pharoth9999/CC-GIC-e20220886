# Midterm Practical Exam — Variant 10 (Warm-Standby Failover with an Elastic IP and EBS)

- **Student name:** Thy Pharoth
- **Student ID:** e20220886
- **Learner Lab user name:** voclabs/user5623384=THY_PHAROTH
- **Elastic IP address:** 54.164.47.19
- **Date completed:** 2026-12-04

---

## 1. Custom VPC

![ha-vpc subnet and route table](images/01-ha-vpc-subnet.png)

Subnet `ha-pub-a` (subnet-04a318723c7b4b355) is **Available** in `ha-vpc` (vpc-09a0afe016dccef92), with CIDR **10.84.10.0/24** in **us-east-1a** (use1-az6).

Route table `ha-pub-rt` (rtb-065c6199f0a362783) is explicitly associated with `ha-pub-a` and has two active routes:

- `10.84.0.0/16 → local`, for traffic inside the VPC.
- `0.0.0.0/0 → igw-063abb71…` (`ha-igw`), which makes the subnet public.

## 2. Data Volume on the Primary

![site-data mounted by UUID on web-primary](images/02-primary-volume-mounted.png)

On `web-primary` (i-0b709c89a93ce80bd, private IP 10.84.10.174), the `site-data` volume shows up as `nvme1n1` (XFS, UUID `a7a1f641-74d6-4c4b-a723-302154cfd735`). It is mounted at `/var/www/html/site`. `/etc/fstab` mounts it **by UUID** with `defaults,nofail`, so it still mounts if the device name changes, and the instance still boots if the volume is missing. The notices page on the volume contains my name, student ID and creation time (`Fri Dec 4 08:49:55 UTC 2026`).

```text
UUID=a7a1f641-74d6-4c4b-a723-302154cfd735  /var/www/html/site  xfs  defaults,nofail  0  2
```

## 3. Elastic IP on the Primary

![site-eip on web-primary](images/03-eip-on-primary.png)

The Elastic IP `site-eip` (**54.164.47.19**) is associated with `web-primary`. Opening it in a browser shows `Server: web-primary` and the hostname `ip-10-84-10-174.ec2.internal`.

![Notices served by web-primary](images/04-notices-from-primary.png)

`http://54.164.47.19/site/` serves the notices page from the `site-data` volume.

## 4. Failover

![Primary stopped, volume on web-standby](images/05-volume-moved.png)

`web-primary` is **Stopped**. `web-standby` (i-0c4b3c0504f4b07c0) is **Running** with 3/3 status checks passed. Both are t3.micro instances in **us-east-1a**.

The Volumes list shows all three volumes **In-use** in use1-az6 (us-east-1a):

| Volume | Size | Attached to |
|---|---|---|
| vol-0ae2f67c9bff2ce0d (`site-data`) | 4 GiB | i-0c4b3c0504f4b07c0 (`web-standby`) |
| vol-09f13f33e69da3afa (root) | 8 GiB | i-0b709c89a93ce80bd (`web-primary`) |
| vol-028fa4a061f0eaec0 (root) | 8 GiB | i-0c4b3c0504f4b07c0 (`web-standby`) |

The `site-data` volume was detached from the stopped `web-primary` and is now attached to `web-standby`.

![site-eip on web-standby](images/06-eip-on-standby.png)

In the Elastic IP addresses console, `site-eip` (**54.164.47.19**, allocation ID eipalloc-05bfaefed104bec7f) is now associated with `web-standby` (i-0c4b3c0504f4b07c0). Opening the same address in the browser shows `Server: web-standby` with the hostname `ip-10-84-10-138.ec2.internal`. Users keep the same IP, but a different server answers.

![Same notices served by web-standby](images/07-notices-from-standby.png)

`http://54.164.47.19/site/` still serves the same notices (same creation time, `08:49:55 UTC`), so the data moved with the volume rather than being copied.

## 5. Reboot Test

![Volume mounted after reboot](images/08-standby-after-reboot.png)

After rebooting `web-standby` (public IP 54.164.47.19, private IP 10.84.10.138), `uptime` shows `up 0 min`. `findmnt` shows `/dev/nvme1n1` mounted again at `/var/www/html/site`, and the notices file is still readable. The UUID entry in `/etc/fstab` remounted the volume automatically without any manual command.

## 6. README Question

**Why us-east-1a, and what if the whole Availability Zone were lost (1–3 sentences):**

An EBS volume exists in only one Availability Zone and can be attached only to an instance in that same AZ, so web-standby had to be in us-east-1a with site-data (the Elastic IP is regional, so it could move freely). If all of us-east-1a were lost, I would restore the notices from an EBS snapshot of site-data, since snapshots are stored regionally in S3, by creating a new volume from it in another AZ such as us-east-1b, attaching it to a server there, and reassociating site-eip to that server.

## Clean-Up Confirmation

- [x] `site-eip` released, `web-standby`, `web-primary`, `site-data`, `site-sg`, `ha-igw`, and `ha-vpc` deleted.
