[aws-emulator](https://github.com/aws/aws-emulator) playground.

# Usage

## Setup

Create `.env.*` files from `.env.*.example` and edit.

```shell
# .env for aws-emulator.
$ cp .env.aws-emulator.example .env.aws-emulator

# .env for AWS clients (SDK, aws-cli, etc).
$ cp .env.aws-client.example .env.aws-client
```

## Run

### Start aws-emulator

Start aws-emulator container.

```shell
# Start aws-emulator.
$ docker compose up -d
```

### StackPort

WEB UI provided by [StackPort](https://github.com/DaviReisVieira/stackport).

Visit: http://localhost:8080

### AWS CLI

You can simulate AWS APIs inside AWS CLI container.

```shell
$ docker compose run --rm aws-cli
```

Example: Verify the connection to aws-emulator.

```shell
$ aws sts get-caller-identity
{
    "UserId": "AIDAH5I7GEMO7ADXNFAZU",
    "Account": "000000000000",
    "Arn": "arn:aws:iam::000000000000:user/emulator"
}
```

### boto3

Launch a container that creates an S3 bucket "dummy" in aws-emulator
using boto3.

```shell
$ docker compose run --rm boto3
```

## Down

Down all containers.

```shell
$ docker compose --profile "*" down --volumes
```

## Rebuild

Since the `aws-emulator` is updated many times a day by AI agents, we recommend
rebuilding the container image daily.

> ## How AWS Emulator keeps improving
>
> AI agents keep the emulator up to date with AWS. The emulator improves
> continuously, with updates many times a day, so it keeps up as AWS services
> change and grow. For what stays the same between releases, see
> [Versions and compatibility in AWS Emulator](https://docs.aws.amazon.com/ja_jp/emulator/latest/userguide/versioning.html).

```shell
$ docker compose build aws-emulator --no-cache
```

# aws-emulator documentation

* [What is AWS Emulator? - AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html)
* [Security in AWS Emulator - AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/security.html)

# Knwon Issues

## TLS certificate error

aws-emulator generates self signed `ca.pem` that includes the following
`X509v3 extensions`:

```
X509v3 extensions:
    X509v3 Subject Alternative Name:
        DNS:localhost, IP Address:127.0.0.1, IP Address:0:0:0:0:0:0:0:1
```

Therefore this certificate is valid only for access via `127.0.0.1` and `localhost`.
If you access aws-emulator container from another container, the certificate
will be deemed invalid.

See: [Containers can't reach the emulator by service name: the TLS certificate covers only localhost and 127\.0\.0\.1 · Issue \#23 · aws/aws\-emulator](https://github.com/aws/aws-emulator/issues/23)
