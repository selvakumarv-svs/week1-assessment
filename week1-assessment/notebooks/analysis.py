# Exported from notebooks/analysis.ipynb
from pathlib import Path
import sys
ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
sys.path.insert(0, str(ROOT / "src"))
from task3 import create_dirty_data, numpy_work, clean_and_analyse, make_charts

numpy_work()
create_dirty_data()
cleaned, department_summary = clean_and_analyse()
make_charts(cleaned, department_summary)
