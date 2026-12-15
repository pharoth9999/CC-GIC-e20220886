# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** THY PHAROTH
- **Student ID:** e20220886
- **Learner Lab user name:** user5623384
- **Date completed:** 2026-11-18

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

I uploaded `hello.pdf`, and the function moved it into the `pdf/` folder. I also tested with other files, such as `cat.png`, while fixing the trigger.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

**1. What happens from the moment you click Upload until the log line appears in CloudWatch?**

1. The AWS console uploads the file to my **Amazon S3** bucket.
2. S3 creates a PUT event and sends it to **AWS Lambda**, with the bucket name and object key.
3. Lambda starts my function using the permissions of `LabRole` (**AWS IAM**).
4. The function reads the file extension, copies the file into the folder for that type, and deletes the original.
5. The function lists the objects in the bucket and counts the files in each folder.
6. The function prints the counts, and Lambda sends this output to **Amazon CloudWatch Logs**.

**2. Why was the trigger limited to PUT events? What would happen with All object create events?**

The function writes to the same bucket that triggers it. An upload from the console here is a PUT event, but the function's own `copy_object` is a Copy event. With PUT only, the copy does not start the function again.

With all object create events, the copy starts the function again. This happened in my lab: the second run received `pdf/hello.pdf`, copied it onto itself, and then deleted it, so my file disappeared. Later runs failed with `NoSuchKey`.

**3. Which two permissions does `LabRole` need for the function to work?**

- Permission to use **Amazon S3**: list the bucket, and read, write and delete objects.
- Permission to write to **CloudWatch Logs**: create log groups and streams, and put log events.

**4. Who runs your code, and what do you pay for?**

AWS Lambda runs my code on servers that AWS manages. For Lambda, I pay for the number of requests and for the running time, based on the memory size. S3 storage and requests, and CloudWatch Logs, are charged separately.

## Problems and how I solved them (optional)

- **Files disappeared and the logs showed `NoSuchKey`:** my trigger was set to all object create events. I deleted it and added a new trigger with PUT only.
- **`NameError: name 's3_bucket' is not defined`:** a line was lost while I edited the code. I restored it and deployed again.
- **Code changes:** I added `unquote_plus` to decode file names with spaces or special characters, and a `print` line to show the event type and key.

## AI note (optional)

An AI tool suggested printing the event type and key in the function. I checked the output in CloudWatch Logs, where `ObjectCreated:Copy` showed that the function's own copy was starting it again. The AI's first guess, spaces in the file name, did not solve my problem.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.