#!/bin/bash

# Infrastructure as Code: MiniAWS Network Provisioning
set -e # Exit immediately if a command fails

VPC_CIDR="10.2.0.0/16"
SUBNET_CIDR="10.2.1.0/24"

echo "🚀 Starting Network Provisioning..."

# 1. Create VPC
echo "Creating VPC ($VPC_CIDR)..."
VPC_OUTPUT=$(./aws ec2 create-vpc --cidr-block $VPC_CIDR)
echo "$VPC_OUTPUT"

# Extract the VPC ID (assuming output looks like: ✅ created VPC vpc-xxx (10.2.0.0/16))
VPC_ID=$(echo "$VPC_OUTPUT" | grep -o 'vpc-[a-zA-Z0-9]*')
echo "✅ VPC ID: $VPC_ID"

# 2. Create Subnet
echo "Creating Subnet ($SUBNET_CIDR)..."
SUBNET_OUTPUT=$(./aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block $SUBNET_CIDR)
echo "$SUBNET_OUTPUT"

# Extract Subnet ID
SUBNET_ID=$(echo "$SUBNET_OUTPUT" | grep -o 'subnet-[a-zA-Z0-9]*')
echo "✅ Subnet ID: $SUBNET_ID"

# 3. Create Internet Gateway
echo "Creating Internet Gateway..."
IGW_OUTPUT=$(./aws ec2 create-internet-gateway)
echo "$IGW_OUTPUT"

IGW_ID=$(echo "$IGW_OUTPUT" | grep -o 'igw-[a-zA-Z0-9]*')
echo "✅ IGW ID: $IGW_ID"

# 4. Attach IGW to VPC
echo "Attaching IGW to VPC..."
./aws ec2 attach-internet-gateway --vpc-id $VPC_ID --internet-gateway-id $IGW_ID

echo "🎉 Network Provisioning Complete!"
echo "VPC: $VPC_ID | Subnet: $SUBNET_ID | IGW: $IGW_ID"
