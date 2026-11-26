import subprocess
import re

# Read the Terraform file
with open('main.tf', 'r') as f:
    tf_code = f.read()

# Extract the VPC CIDR and Subnet CIDR (using Regex)
vpc_cidr = re.search(r'resource "aws_vpc".*?cidr_block\s*=\s*"([^"]+)"', tf_code, re.DOTALL).group(1)
subnet_cidr = re.search(r'resource "aws_subnet".*?cidr_block\s*=\s*"([^"]+)"', tf_code, re.DOTALL).group(1)

print(f"🔍 Found VPC CIDR: {vpc_cidr}")
print(f"🔍 Found Subnet CIDR: {subnet_cidr}")

# Run the aws commands
print("\n🏗️ Creating VPC...")
result = subprocess.run(['aws', 'ec2', 'create-vpc', '--cidr-block', vpc_cidr], capture_output=True, text=True)
print(result.stdout)

# Extract VPC ID from the output
vpc_id = re.search(r'vpc-[a-f0-9]+', result.stdout).group(0)
print(f"✅ VPC ID: {vpc_id}")

print("\n🏗️ Creating Subnet...")
result = subprocess.run(['aws', 'ec2', 'create-subnet', '--vpc-id', vpc_id, '--cidr-block', subnet_cidr], capture_output=True, text=True)
print(result.stdout)
