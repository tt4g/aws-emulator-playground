import logging

import boto3
from botocore.exceptions import ClientError


def main():
    logger = _create_logger()
    try:
        logger.info("Start %s", __name__)

        s3 = boto3.client("s3")
        s3_client = S3Client(s3, "dummy", logger)
        if not s3_client.is_bucket_exist():
            s3_client.create_bucket()

        logger.info("Complete")
    except Exception as e:
        logger.fatal("An error occurred", exc_info=e)
        raise e from None

def _create_logger():
    logger = logging.getLogger("boto3")
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger


class S3Client:
    def __init__(self, client, bucket_name, logger) -> None:
        self._client = client
        self._bucket_name = bucket_name
        self._logger = logger

    def is_bucket_exist(self):
        try:
            response = self._client.head_bucket(Bucket=self._bucket_name)
            self._logger.info("%s is exists. response=%r", self._bucket_name, response)
            return True
        except ClientError as e:
            if e.response['Error']['Code'] == '404':
                self._logger.info("%s does not exist.", self._bucket_name)
                return False
            else:
                self._logger.info("An unexpected error occurred.", exc_info=e)
                raise e from None

    def create_bucket(self):
        response = self._client.create_bucket(Bucket=self._bucket_name)
        self._logger.info(
            "%s has been created. response=%r", self._bucket_name, response
        )


if __name__ == '__main__':
    main()
