"""Download PVDAQ solar measurements for system 11698."""

from pathlib import Path
import boto3
from botocore.handlers import disable_signing

SYSTEM_ID = "11698"
BUCKET_NAME = "oedi-data-lake"

def main():
    output_folder = Path("data/raw/solar_11698")
    output_folder.mkdir(parents=True, exist_ok=True)

    print("Connecting to the public NREL PVDAQ data lake...")

    s3 = boto3.client("s3")
    s3.meta.events.register("choose-signer.s3.*", disable_signing)

    prefix = f"pvdaq/csv/pvdata/system_id={SYSTEM_ID}/"

    print("Searching for solar measurement files...")

    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=prefix,
        MaxKeys=100
    )

    objects = response.get("Contents", [])

    if not objects:
        print("No files found. Check the system ID and data availability.")
        return

    downloaded = 0

    for obj in objects:
        key = obj["Key"]

        if not key.endswith(".csv"):
            continue

        filename = output_folder / Path(key).name

        print("Downloading:", filename.name)

        s3.download_file(BUCKET_NAME, key, str(filename))
        downloaded += 1

    print("Download complete!")
    print("Files downloaded:", downloaded)
    print("Saved in:", output_folder)


if __name__ == "__main__":
    main()
