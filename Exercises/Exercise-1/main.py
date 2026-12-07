import requests
from pathlib import Path
import zipfile

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]

def main():
    # Make the download folder, if it exists dont throw error
    dowload_dir = Path('downloads')
    dowload_dir.mkdir(parents=True, exist_ok=True)

    for uri in download_uris:
        # the filename is spilt from the last / to extract filename
        file_name = uri.split('/')[-1]
        zip_path = dowload_dir / file_name


        # Download the file, if error occurs then report it
        try:
            response = requests.get(uri, timeout=30)
            response.raise_for_status()

        except requests.exceptions.RequestException as e:
            print(f'Skipping {file_name}: {e}')
            continue

        # save dowloaded bytes to disk as a .zip file
        with open(zip_path,'wb') as f:
            f.write(response.content)
        
        # open the zip and extact only the csv file
        with zipfile.ZipFile(zip_path) as zf:
            for name in zf.namelist():
                if name.endswith('csv') and not name.startswith('__MACOSX'):
                    zf.extract(name, dowload_dir)
                    print(f'    Extracted: {name}')

        # Delete the zip 
        zip_path.unlink()
        
        
        
        

        
        
        




if __name__ == "__main__":
    main()
