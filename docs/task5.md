# Task 5: Infrastructure as Code (Terraform)

## Time spent
1 hour 30 minutes on IaC configuration, deployment, and verification  
1 hour on documentation  
Total: **2 hours 30 minutes**

## Technology used
I used Terraform.

I used AI to generate the module using the configuration from the Terraform Registry.  
![Terraform module generated from the Terraform Registry configuration](images/task5-01.png)

Defined `main.tf`, `variables.tf`, `outputs.tf`, and `provider.tf`, and stored my variables, my machine's IP, and the public key path in `terraform.tfvars`.

I reused the existing key pair.

This module launched a new EC2 instance, created a VPC, internet gateway, public subnet, route table and associations, and a security group, searched for the Amazon Linux AMI image, and registered the public SSH key in AWS.

## Deployment
After defining my module, I initialized Terraform by running `terraform init`.  
![terraform init output](images/task5-02.png)

Then I ran `terraform validate` and encountered a module-version compatibility issue for the v6 interface on the security group definition. I modified it and re-ran `terraform validate`.  
![terraform validate output after fixing the security group module](images/task5-03.png)

Then I ran `terraform plan` to see what would be created in AWS. The plan showed 12 to create, 0 to change, and 0 to destroy.  
![terraform plan output (part 1)](images/task5-04.png)  
![terraform plan output (part 2): 12 to add, 0 to change, 0 to destroy](images/task5-05.png)

I carefully reviewed the plan before running `terraform apply` to deploy and create the resources in AWS.  
![terraform apply output](images/task5-06.png)

## Verification
Confirmed the resources have been created in the AWS Console.

**EC2 instance**  
![EC2 instance in the AWS Console](images/task5-07.png)

Tested SSH connectivity to the new instance.  
![SSH connection to the new instance](images/task5-08.png)

**VPC**  
![VPC in the AWS Console](images/task5-09.png)

**Internet gateway**  
![Internet gateway in the AWS Console](images/task5-10.png)

**Route table**  
![Route table in the AWS Console](images/task5-11.png)

**Subnet**  
![Subnet in the AWS Console](images/task5-12.png)

**Security group** with 2 inbound rules for SSH and HTTP  
![Security group with SSH and HTTP inbound rules](images/task5-13.png)

## Challenges faced

- Module-version compatibility issue for the v6 interface on the security group definition
