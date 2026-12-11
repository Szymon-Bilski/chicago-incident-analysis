# Chicago Incident Records

A SQL analysis of recorded incidents across Chicago community areas using the IBM Data Analyst course sample. The notebook combines incident, census, and public school data in SQLite to show incident counts alongside school counts and hardship scores.

## Key findings

- Austin had the highest count in the sample, with 43 of 533 incidents (8.1%).
- The ten areas with the highest counts accounted for 184 incidents (34.5% of the sample).

The ranking is based on incident counts in the course sample. Comparing crime rates across areas would require population figures and a consistent reporting period.

## Run locally

Open the project folder in VS Code with the Python and Jupyter extensions installed. 

### Using uv

1. **Install uv once.** On Windows, open **PowerShell** from the Start menu,
   paste the command below, and press Enter. On macOS or Linux, follow the
   [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

   ```powershell
   winget install --id=astral-sh.uv -e
   ```

2. **Prepare the project.** After installing uv, close and reopen VS Code.
   Open this project folder, choose **Terminal → New Terminal**, and run:

   ```
   uv run setup_data.py
   ```

   This installs the project's Python packages, downloads the datasets,
   and creates `FinalDB.db`.

   
### Open the notebook

The setup script downloads the source files and creates `FinalDB.db`. Open [analysis.ipynb](analysis.ipynb), select the project's `.venv` as the kernel, and click **Run All**. The first query should return 533 records.

## Data

IBM Skills Network provided the Chicago crime, census, and public school datasets for the course. The source URLs are in [setup_data.py](setup_data.py).