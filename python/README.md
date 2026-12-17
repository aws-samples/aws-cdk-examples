# Python Examples

![Language-Support: Stable](https://img.shields.io/badge/language--support-stable-success.svg?style=for-the-badge)

This section contains all the CDK code examples written in Python. For more information on using the CDK in Python, please see the [Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/work-with-cdk-python.html).

## Running Examples

### To run example
1. Ensure CDK is installed
```
$ npm install -g aws-cdk
```

2. Create a Python virtual environment
```
$ python3 -m venv .venv
```

3. Activate virtual environment

_On MacOS or Linux_
```
$ source .venv/bin/activate
```

_On Windows_
```
% .venv\Scripts\activate.bat
```

4. Install the required dependencies.

```
$ pip install -r requirements.txt
```

5. Synthesize (`cdk synth`) or deploy (`cdk deploy`) the example

```
$ cdk deploy
```

### To dispose of the stack afterwards:

```
$ cdk destroy
```

## Table of Contents

| Example | Description |
|---------|-------------|
| [amazon-verified-permissions-rest-api](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/amazon-verified-permissions-rest-api/) | Creating a REST API Gateway with Amazon Verified Permissions for fine-grained authorization |
| [api-cors-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/api-cors-lambda/) | Shows creation of Rest API (GW) with an /example GET endpoint, with CORS enabled |
| [application-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/application-load-balancer/) | Using an AutoScalingGroup with an Application Load Balancer |
| [appsync-graphql-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/appsync-graphql-dynamodb/) | Creating a single GraphQL API with an API Key, and four Resolvers doing CRUD operations over a single DynamoDB |
| [classic-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/classic-load-balancer/) | Using an AutoScalingGroup with a Classic Load Balancer |
| [custom-resource](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/custom-resource/) | Shows adding a Custom Resource to your CDK app |
| [dockerized-app](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/docker-app-with-asg-alb/) | Deploys a containerized app into 3 tiers with userdata in an autoscaling group |
| [ecs-cluster](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/cluster/) | Provision an ECS Cluster with custom Autoscaling Group configuration |
| [ecs-load-balanced-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/ecs-load-balanced-service/) | Starting a container fronted by a load balancer on ECS |
| [ecs-service-with-task-placement](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/ecs-service-with-task-placement/) | Starting a container ECS with task placement specifications |
| [ecs-service-with-advanced-alb-config](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/ecs-service-with-advanced-alb-config/) | Starting a container fronted by a load balancer on ECS with added load balancer configuration |
| [ecs-service-with-task-networking](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/ecs-service-with-task-networking/) | Starting an ECS service with task networking, allowing ingress traffic to the task but blocking for the instance |
| [fargate-load-balanced-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/fargate-load-balanced-service/) | Starting a container fronted by a load balancer on Fargate |
| [fargate-service-with-autoscaling](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs/fargate-service-with-autoscaling/) | Starting an ECS service of FARGATE launch type that auto scales based on average CPU Utilization |
| [lambda-cron](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-cron/) | Running a Lambda on a schedule |
| [lambda-layer](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-layer/) | Running a Lambda with a lambda layer |
| [lambda-s3-trigger](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-s3-trigger/) | S3 trigger for Lambda |
| [rds](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/rds/) | Creating a MySQL RDS database inside its dedicated VPC |
| [s3-object-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/s3-object-lambda/) | Creating an S3 Object Lambda and access point |
| [stepfunctions](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/stepfunctions/) | A simple StepFunctions workflow |
| [url-shortener](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/url-shortener) | Demo from the [Infrastructure ***is*** Code with the AWS CDK](https://youtu.be/ZWCvNFUN-sU) AWS Online Tech Talk |
| [ec2-instance](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ec2/instance/) | Create EC2 Instance in new VPC with Systems Manager enabled |
| [serverless-backend](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/serverless-backend/) | Create a serverless backend with API Gateway, Lambda, S3, DynamoDB, and Cognito |
| [vpc-ec2-local-zones](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/vpc-ec2-local-zones/) | Create a VPC with public and private subnets in AWS Local Zones |
| [amazon-connect](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/amazon-connect/) | This is an example CDK application that deploys an Amazon Connect instance. |
| [api-eventbridge-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/api-eventbridge-lambda/) | Creates an API Gateway API with a POST Method, a Lambda as data Producer, EventBridge that can route to different AWS services based on the Rule, two Lambda... |
| [api-sqs-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/api-sqs-lambda/) | Creates an API Gateway API with a POST Method, a SQS queue, and a Lambda function. |
| [api-stages-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/api-stages-lambda/) | Creates an API Gateway API with 3 deployment stages. Each deployment stage corresponds to a Lambda function alias. |
| [apigw-http-api-lambda-dynamodb-python-cdk](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/apigw-http-api-lambda-dynamodb-python-cdk/) | Creates an AWS Lambda function writing to Amazon DynamoDB and invoked by Amazon API Gateway REST API. |
| [athena-s3-glue](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/athena-s3-glue/) | Store and audit user logs with S3, Glue and Athena SQL queries |
| [backup-s3](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/backup-s3/) | AWS Backup vault and plan that backs up an S3 bucket selected by resource tag |
| [batch](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/batch/) | AWS Batch compute environments on EC2, Fargate and Arm64 instances |
| [cdk-validator-cfnguard](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/cdk-validator-cfnguard/) | Example on how to enable CDK Validator for your CDK stack. |
| [codepipeline-build-deploy](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/codepipeline-build-deploy/) | This AWS Cloud Development Kit (CDK) Python example demonstrates how to configure AWS CodePipeline with CodeCommit, CodeBuild, and CodeDeploy to build and... |
| [codepipeline-build-deploy-github-manual](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/codepipeline-build-deploy-github-manual/) | This AWS Cloud Development Kit (CDK) Python example demonstrates how to configure AWS CodePipeline with GitHub, CodeBuild, and CodeDeploy to build and deploy a... |
| [codepipeline-docker-build](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/codepipeline-docker-build/) | CodePipeline that builds a Docker image and pushes it to Amazon ECR |
| [cross-account-eventbridge-in-organization](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/cross-account-eventbridge-in-organization/) | This AWS CDK sample illustrates how to implement an Event Driven Architecture with Amazon EventBridge that involves multiple accounts in an AWS Organization. |
| [cross-stack-resources](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/cross-stack-resources/) | These two folders contain examples of how to pass resources between stacks. |
| [datasync-s3](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/datasync-s3/) | This repo uses the AWS CDK to enable Data movement among S3 buckets using AWS Datasync service. |
| [ddb](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ddb/) | DynamoDB global table encrypted with a customer managed KMS key |
| [dynamodb-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/dynamodb-lambda/) | Creates an AWS DynamoDB and Lambda function with the Python language bindings for CDK. Lambda function gets triggered from a CloudWatch event every minute. |
| [ec2-alarms-to-opsitem](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ec2-alarms-to-opsitem/) | This example shows how you can use the cdk to automate attaching an alarm to an ec2 instance at launch time, then when the alarm is triggered how it can create... |
| [ec2-cloudwatch](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ec2-cloudwatch/) | EC2 instances with a CloudWatch Events rule that stops them on a schedule, plus AWS Backup |
| [ecs-schedulescaling](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs-schedulescaling/) | This project contains code to deploy ecs cluster with the ability to scale fargate tasks based on day-night schedule. |
| [ecs-serviceconnect](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ecs-serviceconnect/) | This is a CDK example showcasing ECS Service Connect. |
| [emr](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/emr/) | EMR cluster with a Spark step in a new VPC |
| [eventbridge-mesh](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/eventbridge-mesh/) | A CDK way to set up a Event Bridge Mesh(Cross-Account), where you relay the messages from one Event Bridge in a producer account to another Event Bridge in a... |
| [existing-vpc-new-ec2-ebs-userdata](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/existing-vpc-new-ec2-ebs-userdata/) | This is a project to create a new EC2 in an existing VPC on AWS with the AWS Cloud Development Kit. |
| [image-content-search](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/image-content-search/) | The project is an implementation of Image Content Search service which demonstrates a fully working example of AWS CDK in Python. |
| [iot-msk-lambda-pipeline](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/iot-msk-lambda-pipeline/) | Creates an Iot Core topic rule destination and an MSK cluster with the Python language bindings for CDK. The Iot Core message gets routed to an MSK topic. |
| [iotcore](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/iotcore/) | This project is aimed at defining and deploying IoT infrastructure with CDK. |
| [lambda-cloudwatch-dashboard](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-cloudwatch-dashboard/) | This project demonstrates how to setup a CloudWatch Dashboard for Lambda Functions. |
| [lambda-from-container](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-from-container/) | Lambda function deployed from a container image |
| [lambda-nag](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-nag/) | Lambda function checked with cdk-nag, with a nag suppression for a wildcard permission |
| [lambda-triggered-by-existing-kinesis-stream](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-triggered-by-existing-kinesis-stream/) | Lambda function triggered by an existing Kinesis stream |
| [lambda-with-existing-s3-code](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/lambda-with-existing-s3-code/) | Lambda function whose code comes from an existing S3 bucket |
| [my-widget-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/my-widget-service/) | This project uses API Gateway's Service Integrations to expose a CRUD-like API to objects stored in S3. |
| [new-vpc-alb-asg-mysql](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/new-vpc-alb-asg-mysql/) | This is a project to create a new VPC, EC2 Auto Scaling group, and RDS instance on AWS with the AWS Cloud Development Kit. |
| [opensearch](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/opensearch/) | OpenSearch examples: CloudWatch Logs ingestion, DynamoDB zero-ETL and a VPC domain |
| [opensearch-simple-domain](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/opensearch-simple-domain/) | This example creates a public OpenSearch domain, but with HTTP access restricted to a specific list of IP addresses. |
| [pipeline-smoke-test](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/pipeline-smoke-test/) | CodePipeline that runs a smoke test against the stack it just deployed |
| [rekognition-lambda-s3-trigger](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/rekognition-lambda-s3-trigger/) | Rekognition labels will be written to CloudWatch logs, a results folder in the S3 bucket, as well as the DynamoDB table. |
| [rekognition-video-processor](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/rekognition-video-processor/) | Rekognition will detect the celebrities that appear in the video uploaded to S3. |
| [route53-failover](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/route53-failover/) | This sample project demonstrates how to create a Failover DNS record in Route 53 using a CDK application. |
| [s3-eventbridge-ecs](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/s3-eventbridge-ecs/) | EventBridge rule that runs an ECS task when an object is added to or removed from an S3 bucket |
| [s3-sns-sqs-lambda-chain](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/s3-sns-sqs-lambda-chain/) | S3 events fanned out through SNS and SQS to a Lambda function |
| [sagemaker-multimodel-endpoint](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/sagemaker-multimodel-endpoint/) | The following architecture diagram shows the infrastructure consisting of an Amazon S3 bucket, and a SageMaker model accessible through a SageMaker Endpoint. |
| [servicecatalog](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/servicecatalog/) | Service Catalog portfolio with an EC2 product |
| [ssh-into-emr-cluster](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/ssh-into-emr-cluster/) | The goal of this pattern was to provide an easy-to-create and secure EMR cluster that could be used for development purposes, and to provide code which could... |
| [waf](https://github.com/aws-samples/aws-cdk-examples/tree/master/python/waf/) | AWS WAF web ACLs for CloudFront and regional resources |
