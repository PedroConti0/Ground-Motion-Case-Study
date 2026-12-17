## Data & Repository Notes

This published repository does **not** include all files required to run the code end-to-end because large dataset files are excluded (e.g., via `.gitignore` or GitHub file size limits).

### Expected Local Directory Structure

Place the excluded dataset files under your working directory using the following structure before running the scripts:

```text
<working_directory>/
└── casestudy_limburg_data_2026/
    └── data/
        ├── contextual_data/
        ├── gnss/
        ├── insar/
        └── levelling/
```

### Setup

1. Obtain the required dataset files (`contextual_data`, `gnss`, `insar`, and `levelling`) from your data source or team share.
2. Place them inside `<working_directory>/casestudy_limburg_data_2026/data/` matching the folder names above.
3. Update or verify your working directory path in the scripts if needed, then run your workflow.
