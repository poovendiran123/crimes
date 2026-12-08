# Crime Analytics Dashboard

## Overview

Crime Analytics Dashboard is a web-based application developed using Python and Streamlit. It helps users analyze legal case datasets through interactive dashboards and visualizations.
## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Web Application"]
    B --> C["Upload CSV / Excel Dataset"]
    C --> D["Pandas Data Processing"]
    D --> E["Processed Crime Data"]
    E --> F["Dashboard Overview"]
    E --> G["Judgment Analysis"]
    E --> H["Crime Section Analysis"]
    E --> I["Year-wise Analysis"]
    E --> J["Search Records"]
    F --> K["Plotly Interactive Visualizations"]
    G --> K
    H --> K
    I --> K
    J --> L["Download Reports"]
```


## Features

- Upload CSV/Excel datasets
- Dashboard overview
- Judgment analysis
- Crime section analysis
- Year-wise analysis
- Search records
- Download reports
- Interactive charts

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Project Structure

```
Crime-Analytics-Dashboard/
│
├── app.py
├── background.png
├── model.pkl
├── requirements.txt
├── README.md
```

## Future Enhancements

- AI-based crime prediction
- NLP case classification
- Real-time dashboard
- Authentication
- Cloud deployment
