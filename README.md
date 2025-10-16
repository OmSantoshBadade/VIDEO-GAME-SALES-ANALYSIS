# 🎮 Video Games Sales Analysis Dashboard

A comprehensive Streamlit-based dashboard for analyzing video game sales data with interactive visualizations and insights.

## 📊 Features

- **Interactive Data Visualization**: Multiple chart types including bar charts, pie charts, line graphs, and scatter plots
- **Advanced Filtering**: Filter by year range, genre, platform, publisher, rating, and sales threshold
- **Regional Analysis**: Breakdown of sales by North America, Europe, Japan, and Other regions
- **Platform & Genre Analysis**: Market share analysis by gaming platforms and genres
- **Year Trends**: Sales trends and patterns over time
- **Score Analysis**: Correlation between critic scores and user scores
- **Data Export**: Download filtered data as CSV files
- **Smart Column Detection**: Automatic detection and mapping of data columns

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Required packages: `streamlit`, `pandas`, `plotly`, `openpyxl`, `numpy`

### Installation

1. Clone the repository:
```bash
git clone https://github.com/OmSantoshBadade/VIDEO-GAME-SALES-ANALYSIS.git
cd VIDEO-GAME-SALES-ANALYSIS
```

2. Install required packages:
```bash
pip install streamlit pandas plotly openpyxl numpy
```

3. Run the application:
```bash
streamlit run VideoGames_sales_dashboard.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 📁 Dataset Structure

The dashboard expects data with the following columns:

### Required Columns:
- **Name**: Game title
- **Global Sales**: Total worldwide sales (in millions)

### Optional Columns:
- **Platform**: Gaming platform (PS4, Xbox, PC, etc.)
- **Year Released**: Release year
- **Genre**: Game category (Action, RPG, Sports, etc.)
- **Publisher**: Publishing company
- **NA Sales**: North America sales (millions)
- **EU Sales**: Europe sales (millions)
- **JP Sales**: Japan sales (millions)
- **Other Sales**: Other regions sales (millions)
- **Critic Score**: Professional critic rating (0-100)
- **User Score**: User rating (0-10)
- **Developer**: Development studio
- **Rating**: ESRB rating (E, T, M, etc.)

## 🎯 Usage

1. **Upload Data**: Use the file uploader to upload your CSV or Excel file
2. **Column Mapping**: The dashboard automatically detects columns, but you can manually map them if needed
3. **Apply Filters**: Use the sidebar filters to narrow down your analysis
4. **Explore Tabs**: Navigate through different analysis sections:
   - 🏆 Top Games: Best-selling games
   - 🌍 Regional Analysis: Sales by region
   - 🎮 Platform & Genre: Market analysis
   - 📅 Year Trends: Time-based trends
   - ⭐ Scores Analysis: Rating correlations
   - 📋 Data: Raw data explorer

## 📈 Dashboard Sections

### Top Games
- Horizontal bar chart of top-selling games
- Detailed rankings table
- Configurable number of games to display

### Regional Analysis
- Pie chart showing global sales distribution
- Regional sales comparison bar chart
- Top games by region tables

### Platform & Genre Analysis
- Platform market share analysis
- Genre popularity charts
- Market share pie charts

### Year Trends
- Sales trends over time
- Games released per year
- Average sales per game trends

### Scores Analysis
- Critic vs user score correlation
- Score distribution histograms
- Top-rated games table

### Data Explorer
- Summary statistics
- Searchable data table
- Export functionality

## 🔧 Technical Details

- **Framework**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas
- **File Support**: CSV, Excel (.xlsx, .xls)
- **Responsive Design**: Mobile-friendly interface

## 📝 Sample Data

The dashboard includes sample data for demonstration purposes. You can:
- Use the sample data to explore features
- Upload your own dataset
- Export filtered results

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Om Santosh Badade**
- GitHub: [@OmSantoshBadade](https://github.com/OmSantoshBadade)

## 🙏 Acknowledgments

- Streamlit team for the amazing framework
- Plotly for interactive visualizations
- Pandas community for data processing tools

---

⭐ If you found this project helpful, please give it a star!
