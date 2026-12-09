import subprocess
from pathlib import Path

data_dir = Path(__file__).parent / "data"
data_dir.mkdir(exist_ok=True)

subprocess.run(
    ["kaggle", "datasets", "download",
     "-d", "shrutimehta/zomato-restaurants-data",
     "-p", str(data_dir), "--unzip"],
    check=True,
)
print("Data downloaded to", data_dir)