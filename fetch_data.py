from pathlib import Path
from urllib.request import urlretrieve


DATASETS = {
    "housing.csv": "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv",
    "insurance.csv": "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/medical_insurance_dataset.csv"
}


if __name__ == "__main__":
    for filename, url in DATASETS.items():
        target = Path(__file__).with_name(filename)
        if not target.exists():
            temporary = target.with_suffix(".download")
            urlretrieve(url, temporary)
            temporary.replace(target)
        print(f"{filename} ({target.stat().st_size:,} bytes)")
