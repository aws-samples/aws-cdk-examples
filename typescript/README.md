# TypeScript Examples

![Language-Support: Stable](https://img.shields.io/badge/language--support-stable-success.svg?style=for-the-badge)

This section contains all the CDK code examples written in Typescript. For more information on using the CDK in Typescript, please see the [Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/work-with-cdk-typescript.html).

## Repository Configuration Files

This directory contains the following configuration files:

- `.gitignore`: Specifies which files and directories should be excluded from Git version control
  - Excludes compiled JavaScript files (except jest.config.js)
  - Excludes TypeScript declaration files (*.d.ts)
  - Excludes node_modules and other build artifacts
  - Excludes CDK staging and output directories
  - Excludes editor/IDE specific files and OS-specific files

- `.npmignore`: Specifies which files and directories should be excluded when publishing to npm
  - Excludes TypeScript source files (but includes declaration files)
  - Excludes test files and directories
  - Excludes configuration files and build artifacts
  - Excludes source control files

These files are used as a reference for the individual example projects. Each example may have its own specific configuration files tailored to its needs.

## Running Examples

To run a Typescript example, execute the following:

```sh
$ npm install -g aws-cdk
$ cd typescript/EXAMPLE_DIRECTORY
$ npm install
$ cdk deploy
```

Then, to dispose of the stack/s afterwards

```
$ cdk destroy
```

## Table of Contents

| Example | Description |
|---------|-------------|
| [api-cors-lambda-crud-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/api-cors-lambda-crud-dynamodb/) | Creating a single API with CORS, and five Lambdas doing CRUD operations over a single DynamoDB |
| [api-websocket-lambda-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/api-websocket-lambda-dynamodb/) | Creating a websocket api with Lambdas, DynamoDB as messaging endpoint |
| [application-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/application-load-balancer/) | Using an AutoScalingGroup with an Application Load Balancer |
| [appsync-graphql-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/appsync-graphql-dynamodb/) | Creating a single GraphQL API with an API Key, and four Resolvers doing CRUD operations over a single DynamoDB |
| [aws-transfer-sftp-server](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/aws-transfer-sftp-server/) | Example for deploying AWS Transfer SFTP Server with public key authentication and IP address allowlist |
| [classic-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/classic-load-balancer/) | Using an AutoScalingGroup with a Classic Load Balancer |
| [custom-resource](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/custom-resource/) | Shows adding a Custom Resource to your CDK app |
| [ec2-ssm-local-zone](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ec2-ssm-local-zone/) | EC2 deployment to AWS Local Zone with AWS Systems Manager support using AWS CDK |
| [elasticbeanstalk](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/elasticbeanstalk/) | Elastic Beanstalk example using L1 with a Blue/Green pipeline (community contributed) |
| [ecs-cluster](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/cluster/) | Provision an ECS Cluster with custom Autoscaling Group configuration |
| [ecs-network-load-balanced-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/ecs-network-load-balanced-service/) | Starting a container fronted by a network load balancer on ECS |
| [ecs-service-with-task-placement](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/ecs-service-with-task-placement/) | Starting a container ECS with task placement specifications |
| [ecs-service-with-advanced-alb-config](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/ecs-service-with-advanced-alb-config/) | Starting a container fronted by a load balancer on ECS with added load balancer configuration |
| [ecs-service-with-task-networking](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/ecs-service-with-task-networking/) | Starting an ECS service with task networking, allowing ingress traffic to the task but blocking for the instance |
| [fargate-application-load-balanced-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/fargate-application-load-balanced-service/) | Starting a container fronted by an application load balancer on Fargate |
| [fargate-service-with-auto-scaling](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/fargate-service-with-auto-scaling/) | Starting an ECS service of FARGATE launch type that auto scales based on average CPU Utilization |
| [ecs-cross-stack-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/cross-stack-load-balancer/) | Shows how to use a single load balancer with services in other stacks |
| [lambda-cron](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-cron/) | Running a Lambda on a schedule |
| [lambda-layer](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-layer/) | Running a Lambda with a lambda layer |
| [my-widget-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/my-widget-service/) | Use Lambda to serve up widgets |
| [resource-overrides](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/resource-overrides/) | Shows how to override generated CloudFormation code |
| [s3-object-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/s3-object-lambda/) | Creating an S3 Object Lambda and access point |
| [static-site](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/static-site/) | A static site using CloudFront |
| [stepfunctions-job-poller](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/stepfunctions-job-poller/) | A simple StepFunctions workflow |
| [ecs-service-with-logging](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/ecs-service-with-logging/) | Starting a container fronted by a load balancer on ECS |
| [fargate-service-with-logging](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/fargate-service-with-logging/) | Starting a container fronted by a load balancer on Fargate |
| [custom-logical-names](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/custom-logical-names/) | Example of how to override logical name allocation |
| [fargate-service-with-efs](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ecs/fargate-service-with-efs/) | Starting a container fronted by an application load balancer on Fargate with an EFS Mount |
| [http-proxy-apigateway](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/http-proxy-apigateway/) | Use ApiGateway to set up a http proxy |
| [aiops-eks-workshop](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/aiops-eks-workshop/) | Amazon EKS cluster for an AIOps workshop |
| [airflow-lambda-dynamodb-approval](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/airflow-lambda-dynamodb-approval/) | Amazon MWAA (Airflow) environment with DAGs that call Lambda and DynamoDB for an approval flow |
| [amazon-mq-rabbitmq-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/amazon-mq-rabbitmq-lambda/) | This example demonstrates how to set up an Amazon MQ RabbitMQ cluster, integrate it with AWS Lambda for message processing, use AWS Secrets Manager for storing... |
| [amplify-console-app](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/amplify-console-app/) | This an example of an Amplify Console App, triggering a build and deploy of a static site on every GitHub Repository master push. |
| [api-gateway-async-lambda-invocation](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/api-gateway-async-lambda-invocation/) | Sample architecture to process events asynchronously using API Gateway and Lambda and store result in DynamoDB. |
| [api-gateway-lambda-token-authorizer](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/api-gateway-lambda-token-authorizer/) | REST API Gateway protected by a Lambda token authorizer |
| [api-gateway-parallel-step-functions](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/api-gateway-parallel-step-functions/) | This an example of an APIGateway with Express Step Functions integrated. The Step Functions invokes two Lambda functions in parallel. |
| [apigw-streaming-lambda-bedrock](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/apigw-streaming-lambda-bedrock/) | This example creates an API Gateway REST API that streams responses from Amazon Bedrock (Claude) via Lambda response streaming, delivering tokens to the client... |
| [appconfig-hosted-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/appconfig-hosted-lambda/) | This example deploys an AWS AppConfig hosted configuration with feature flags, consumed by a Lambda function via the AppConfig Lambda Extension. |
| [appsync-graphql-eventbridge](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/appsync-graphql-eventbridge/) | This an example of an AppSync GraphQL API sending events to Event Bridge and trigerring a rule that invokes a Lambda function |
| [appsync-graphql-http](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/appsync-graphql-http/) | This an example of an AppSync GraphQL API, pointing to four resolvers doing CRUD operations with a single HTTP datasource. |
| [appsync-graphql-typescript-resolver](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/appsync-graphql-typescript-resolver/) | This example shows how to use CDK Bundling to transpile TypeScript source files and use them as AppSync JavaScript resolvers. |
| [aspects](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/aspects/) | Aspects is a CDK feature that allows developers to perform bulk operations across all constructs in a scope. |
| [aws-codepipeline-ecs-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/aws-codepipeline-ecs-lambda/) | This CDK package provides a production-grade template for setting up AWS resources to enable smooth migration from monolithic EC2-based architectures to... |
| [backup-s3](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/backup-s3/) | AWS Backup for S3 using resource tags |
| [batch-ecr-openmp](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/batch-ecr-openmp/) | This example demonstrates how to use AWS Batch with a containerized C++ OpenMP application stored in Amazon ECR, with optional Lambda function for job... |
| [cdkpipeline-ecs](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/cdkpipeline-ecs/) | In this example, CDK pipelines is used to deploy an ApplicationLoadBalancedFargateService, along with build of the application container image. |
| [cloudfront-functions](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/cloudfront-functions/) | This project will create a S3 bucket with simple html files that will serve as our website source code, a CloudFront distribution to serve this content as our... |
| [cloudwatch](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/cloudwatch/) | CloudWatch Evidently client-side evaluation with ECS and Lambda |
| [codepipeline-build-deploy](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/codepipeline-build-deploy/) | This AWS Cloud Development Kit (CDK) TypeScript example demonstrates how to configure AWS CodePipeline with CodeCommit, CodeBuild, and CodeDeploy to build and... |
| [codepipeline-glue-deploy](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/codepipeline-glue-deploy/) | AWS Glue job deployed by an AWS CodePipeline CI/CD pipeline |
| [codewhisperer-cloudwatch](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/codewhisperer-cloudwatch/) | This AWS CDK application deploys a dashboard to Amazon CloudWatch to display metrics on the usage of Amazon CodeWhisperer. |
| [cognito-api-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/cognito-api-lambda/) | This an example of an APIGateway that is protected with a Cognito User Pool, pointing to a Hello World Lambda. |
| [connect-cdk](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/connect-cdk/) | A fully infrastructure-as-code Amazon Connect solution that includes a simple call flow itegrated with Lambda. |
| [custom-resource-provider](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/custom-resource-provider/) | This sample project demonstrates how to define a custom resource using the @aws-cdk/custom-resource package Provider framework. |
| [ddb](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ddb/) | DynamoDB global table encrypted with a customer managed KMS key |
| [ddb-stream-lambda-sns](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ddb-stream-lambda-sns/) | This repository provides both L2 and L3 constructs example usage for working with DynamoDB streams AWS Cloud Development Kit (CDK) with TypeScript. |
| [ec2-instance](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ec2-instance/) | EC2 instance reached with Session Manager, with no open inbound ports |
| [ec2-instance-connect-endpoint](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ec2-instance-connect-endpoint/) | This is a CDK construct that allows you to build EC2 Instance Connect Endpoint in your VPC with a CDK custom resource. |
| [eks](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/eks/) | Amazon EKS cluster |
| [eventbridge-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/eventbridge-lambda/) | This example creates a new EventBridge rule that executes a Lambda function every minute and sends you and email via a lambda that calls a SNS topic |
| [eventbridge-mesh](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/eventbridge-mesh/) | A CDK way to set up a Event Bridge Mesh(Cross-Account), where you relay the messages from one Event Bridge in a producer account to another Event Bridge in a... |
| [fsx-ad](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/fsx-ad/) | This example creates an AWS Managed Microsoft AD and generates an admin password which will be stored in Secrets Manager. |
| [imagebuilder](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/imagebuilder/) | This AWS Cloud Development Kit (CDK) TypeScript example demonstrates how to create a fully functional ImageBuilder pipeline that builds an Amazon Linux 2023... |
| [inspector2](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/inspector2/) | Amazon Inspector creates a finding when it discovers a software vulnerability or network configuration issue. |
| [lambda-api-ci](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-api-ci/) | Lambda function behind API Gateway, deployed by a CI pipeline built from AWS code services |
| [lambda-cloudwatch-dashboard](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-cloudwatch-dashboard/) | This project demonstrates how to setup a CloudWatch Dashboard for Lambda Functions. |
| [lambda-durable-bedrock](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-durable-bedrock/) | This example demonstrates AWS Lambda Durable Functions integrated with Amazon Bedrock to build a multi-step AI content generation workflow with automatic... |
| [lambda-manage-s3-event-notification](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-manage-s3-event-notification/) | This example uses Lambda to manage event notifications for an S3 bucket. |
| [lambda-provisioned-concurrency-autoscaling](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lambda-provisioned-concurrency-autoscaling/) | This example creates Provisioned Concurrency on lambda function and enable autoscaling(target and schedule) configuration with Provisioned Concurrency. |
| [lexbot](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/lexbot/) | This example creates a bot to book hotel rooms and rental cars. |
| [neptune-to-opensearch-serverless](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/neptune-to-opensearch-serverless/) | Amazon Neptune can answer full-text search inside Gremlin and SPARQL queries by keeping a copy of your graph in Amazon OpenSearch Service. |
| [neptune-with-vpc](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/neptune-with-vpc/) | Amazon Neptune cluster in a VPC |
| [opensearch](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/opensearch/) | OpenSearch examples: CloudWatch Logs ingestion and a VPC domain |
| [postgres-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/postgres-lambda/) | A complete AWS CDK example demonstrating bidirectional integration between Aurora PostgreSQL Serverless v2 and AWS Lambda functions. |
| [quicksight](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/quicksight/) | This project demonstrates how to set up Amazon Quicksight. |
| [r53-resolver](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/r53-resolver/) | This is an example of creating a Route 53 Resolver, for in-VPC DNS, with CDK. |
| [rds](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/rds/) | This directory contains constructs for provisioning RDS databases. |
| [rekognition-lambda-s3-trigger](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/rekognition-lambda-s3-trigger/) | Rekognition labels will be written to CloudWatch logs, as well as the DynamoDB table. |
| [route53-resolver-dns-firewall](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/route53-resolver-dns-firewall/) | This an example of Route 53 Resolver DNS firewall with an allowed domain list and blocked domain list. |
| [s3-kms-cross-account-replication](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/s3-kms-cross-account-replication/) | This is a CDK example that shows how to setup Cross Account S3 replication with KMS encryption on both the source and destination buckets. |
| [s3-sns-lambda-chain](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/s3-sns-lambda-chain/) | S3 events sent through SNS and SQS to a Lambda function |
| [s3-vectors-lambda-bedrock](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/s3-vectors-lambda-bedrock/) | This example builds a Retrieval Augmented Generation (RAG) pipeline using Amazon S3 Vectors for vector storage, Amazon Titan Embeddings for vectorization, and... |
| [secrets-manager-rotation](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/secrets-manager-rotation/) | The example will create an secret in AWS SecretsManager that will be used as the auth token in the ElastiCache Redis replication group. |
| [servicecatalog](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/servicecatalog/) | Service Catalog portfolio with an EC2 product |
| [ssm-document-association](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/ssm-document-association/) | An example that shows how to create an SSM document and associate it with targets that meet certain conditions — in this case, based on a tag and value. |
| [static-site-basic](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/static-site-basic/) | This example creates the infrastructure for hosting a static site, which uses an S3 bucket for storing the content. |
| [stepfunction-external-definition](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/stepfunction-external-definition/) | This is a Tyepscript CDK project which enables implementing stepfunctions with external asl(Amazon States Language) file. |
| [waf](https://github.com/aws-samples/aws-cdk-examples/tree/master/typescript/waf/) | AWS WAF web ACL with managed and custom rules |
