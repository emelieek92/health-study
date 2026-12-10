# Health Study – Data Science Project

## Project Overview

A Python-based data science project completed as part of my Data Science education.

The project explores health-related data through statistical analysis, data visualization, simulation, and regression analysis. It investigates factors such as age, gender, blood pressure, cholesterol levels, smoking habits, and disease prevalence.

The project demonstrates practical skills in Python programming, statistical methods, object-oriented programming, and reproducible data analysis.

## Part 1 – Exploratory Data Analysis and Statistics

- Exploratory data analysis (EDA)
- Descriptive statistics
- Data visualization
- Simulation of disease prevalence
- Confidence intervals
- Hypothesis testing

## Part 2 – Advanced Analysis and Data Pipeline

- Functions, modules, and object-oriented programming
- Linear algebra and regression analysis
- Advanced data analysis and visualization
- Development of a reusable HealthAnalyzer class
- Code documentation and reusable components

## Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| NumPy | Numerical computations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| SciPy | Statistical analysis |
| Scikit-learn | Regression analysis |
| Jupyter Notebook | Interactive analysis and documentation |
| Visual Studio Code | Development environment |
| Git & GitHub | Version control |

**Python version:** 3.14.7

## Project Structure

```
health-study/
│
├── data/
│   └── health_study_data.csv
│
├── report_health.ipynb
├── health_utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

- **data/** – Dataset used throughout the analysis.
- **report_health.ipynb** – Complete analysis, visualizations, and documentation for both parts of the project.
- **health_utils.py** – Reusable Python functions and the HealthAnalyzer class.
- **requirements.txt** – Project dependencies.
- **README.md** – Project overview and instructions.
- **.gitignore** – Git configuration for excluded files.

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/emelieek92/health-study.git
cd health-study
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Open `report_health.ipynb` in Visual Studio Code with Jupyter support.

Select the appropriate Python environment and run all notebook cells from top to bottom.

## Dataset

The dataset contains health-related variables, including:

- Age and sex
- Height and weight
- Systolic blood pressure
- Cholesterol levels
- Smoking status
- Disease status

These variables are used to explore statistical patterns and relationships within the dataset.

## Reproducibility

To support reproducible results, the project uses:

- Relative file paths for loading data.
- A fixed random seed (`42`) for simulations.
- A `requirements.txt` file containing package versions.
- A structured Jupyter Notebook designed to run from top to bottom.

## Version Control

The project was developed using Git and GitHub, with separate branches for each part of the assignment.

Both development branches have been merged into the main branch through pull requests. The complete project is now available in `main`, with the development history preserved.

## Skills Developed

Through this project, I developed practical skills in:

- Python programming
- Exploratory data analysis
- Statistical inference and hypothesis testing
- Data visualization
- Regression analysis
- Object-oriented programming
- Modular and reusable code development
- Reproducible data analysis
- Git and GitHub workflows

## Project Status

Completed and approved as part of my Data Science education.
