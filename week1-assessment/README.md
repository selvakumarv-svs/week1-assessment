# week1-assessment

## Setup (Windows PowerShell)

```powershell
cd week1-assessment
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Run the tasks

```powershell
python src/task1.py
python src/task2.py
python src/task3.py
jupyter notebook
```

Open `notebooks/analysis.ipynb`. Run the cells from top to bottom. The notebook includes `%timeit` and can be exported with:

```powershell
jupyter nbconvert --to script notebooks/analysis.ipynb --output analysis
```

## Folder structure

- `data/`: source CSV and generated JSON/cleaned CSV files
- `notebooks/`: Jupyter analysis notebook
- `reports/`: summary CSV and four PNG charts
- `src/`: Python task scripts

## Five-line findings summary

1. The source file contains 8 employee records across Sales, HR, IT and Finance.
2. Five employees have salaries above 50,000.
3. Chennai has four employees in the supplied source data.
4. IT has the largest headcount (3) and Finance has one employee.
5. Legal is present in the department reference file but has no employees.

## Git workflow and deliberate README conflict

Create the repository on GitHub, then use these commands from the project folder:

```powershell
git init
git add .
git commit -m "Add assessment project structure and employee data"
git branch -M main
git checkout -b feature/analysis
git add src/task1.py
git commit -m "Implement Python core and OOP task"
git add src/task2.py
git commit -m "Add CSV JSON and API handling"
git add src/task3.py
git commit -m "Add data cleaning and visual analysis"
git add notebooks/analysis.ipynb
git commit -m "Add Jupyter analysis notebook"
git add README.md
git commit -m "Document setup and findings"
```

Push the branch and open a Pull Request on GitHub:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/week1-assessment.git
git push -u origin main
git push -u origin feature/analysis
```

To practise a deliberate conflict, make different edits to the same README line on `main` and `feature/analysis`, commit both, then merge `main` into the feature branch. Edit the conflict markers in README.md, keep the desired final text, and finish with:

```powershell
git add README.md
git commit -m "Resolve README merge conflict"
git push
```

Merge the Pull Request on GitHub. Capture the output of:

```powershell
git log --oneline --graph --all
```

Submit the actual Pull Request URL and a screenshot of that log. A PR and screenshot must be created from your own GitHub account; they cannot be pre-generated in this project.
