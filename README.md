# EvidenceIQ-Crime-Data-Analysis-Platform
# EvidenceIQ – Crime Data Analysis Platform

EvidenceIQ is an interactive data analytics platform built with Python and Streamlit to explore crime-related datasets, identify patterns, and generate meaningful insights through data analysis and visualization.

The project demonstrates data preprocessing, exploratory data analysis (EDA), statistical summaries, and interactive data visualization.

## Features

- **Data Upload:** Upload crime datasets in CSV format.
- **Data Filtering:** Explore records using available filters.
- **Data Analysis:** Perform data exploration and generate descriptive statistics.
- **Interactive Visualizations:** Understand crime trends and patterns through interactive charts.
- **Summary Statistics:** View key metrics and analytical summaries.
- **Data Export:** Download filtered records as CSV files.
- **Sample Dataset:** Explore the platform using the included demonstration dataset.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly

## Project Structure

```text
EvidenceIQ/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── sample_crime_data.csv
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/EvidenceIQ.git
```

### 2. Navigate to the Project Folder

```bash
cd EvidenceIQ
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Dataset Information

The repository includes a synthetic sample crime dataset for demonstration and testing purposes. Users can also upload their own compatible CSV datasets.

**Note:** The included sample data is synthetic and should not be interpreted as actual crime statistics.

## Learning Outcomes

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Descriptive statistical analysis
- Interactive data visualization
- Python-based application development
- Building data-driven dashboards

## Future Enhancements

- Integration of verified public crime datasets
- Advanced statistical analysis
- Geographic crime visualization
- Predictive analytics and machine learning
- Enhanced reporting and dashboard capabilities

## Author

**Prasad Pradeep Shinde**

Computer Engineering Graduate | Data Analytics | Python | AI & Machine Learning

## License

This project is available for educational and learning purposes.
