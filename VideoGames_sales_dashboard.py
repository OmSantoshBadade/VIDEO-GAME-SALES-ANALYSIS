"""
Video Games Sales Analysis Dashboard
Designed for Aggregated Video Game Sales Dataset

Installation:
pip install streamlit pandas plotly openpyxl numpy

Run:
streamlit run video_games_dashboard.py

Dataset Structure Expected:
- Name (game title)
- Platform
- Year Released
- Genre
- Publisher
- NA Sales, EU Sales, JP Sales, Other Sales, Global Sales
- Optional: Critic Score, User Score, Developer, Rating
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import warnings
import sys
import os

# Suppress specific warnings
warnings.filterwarnings("ignore", category=UserWarning, module="streamlit")
warnings.filterwarnings("ignore", message=".*ScriptRunContext.*")

# Check if running in Streamlit context
def check_streamlit_context():
    """Check if we're running in proper Streamlit context"""
    try:
        # Try to access Streamlit's session state
        _ = st.session_state
        return True
    except Exception:
        return False

# Page Configuration
st.set_page_config(
    page_title="Video Games Sales Analysis",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Additional configuration to suppress warnings
import logging
logging.getLogger("streamlit").setLevel(logging.ERROR)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .upload-section {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #667eea;
        text-align: center;
        margin: 2rem 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 8px;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Sample Data Generation
@st.cache_data
def generate_sample_data():
    """Generate sample dataset matching the expected structure"""
    games = [
        ("Wii Sports", "Wii", 2006, "Sports", "Nintendo", "Nintendo", "E"),
        ("Super Mario Bros.", "NES", 1985, "Platform", "Nintendo", "Nintendo", "E"),
        ("Mario Kart Wii", "Wii", 2008, "Racing", "Nintendo", "Nintendo", "E"),
        ("Wii Sports Resort", "Wii", 2009, "Sports", "Nintendo", "Nintendo", "E"),
        ("Pokemon Red/Blue", "GB", 1996, "Role-Playing", "Nintendo", "Game Freak", "E"),
        ("Grand Theft Auto V", "PS3", 2013, "Action", "Rockstar Games", "Rockstar North", "M"),
        ("Call of Duty: Modern Warfare 3", "X360", 2011, "Shooter", "Activision", "Infinity Ward", "M"),
        ("The Legend of Zelda: Breath of the Wild", "Switch", 2017, "Action-Adventure", "Nintendo", "Nintendo", "E10+"),
        ("Red Dead Redemption 2", "PS4", 2018, "Action-Adventure", "Rockstar Games", "Rockstar Studios", "M"),
        ("FIFA 18", "PS4", 2017, "Sports", "EA Sports", "EA Canada", "E"),
        ("Minecraft", "PC", 2011, "Sandbox", "Mojang", "Mojang", "E10+"),
        ("The Witcher 3", "PS4", 2015, "Role-Playing", "CD Projekt", "CD Projekt Red", "M"),
        ("Animal Crossing: New Horizons", "Switch", 2020, "Simulation", "Nintendo", "Nintendo", "E"),
        ("Cyberpunk 2077", "PC", 2020, "Role-Playing", "CD Projekt", "CD Projekt Red", "M"),
        ("Elden Ring", "PS5", 2022, "Role-Playing", "Bandai Namco", "FromSoftware", "M"),
    ]
    
    rows = []
    np.random.seed(42)
    
    for name, platform, year, genre, publisher, developer, rating in games:
        # Generate realistic regional sales
        na_sales = round(np.random.uniform(0.5, 45.0), 2)
        eu_sales = round(np.random.uniform(0.3, 30.0), 2)
        jp_sales = round(np.random.uniform(0.1, 15.0), 2)
        other_sales = round(np.random.uniform(0.1, 10.0), 2)
        global_sales = round(na_sales + eu_sales + jp_sales + other_sales, 2)
        
        # Generate scores
        critic_score = np.random.randint(60, 95) if np.random.random() > 0.1 else np.nan
        critic_count = np.random.randint(20, 100) if not pd.isna(critic_score) else np.nan
        user_score = round(np.random.uniform(6.0, 9.5), 1) if np.random.random() > 0.1 else np.nan
        user_count = np.random.randint(50, 500) if not pd.isna(user_score) else np.nan
        
        rows.append({
            "Name": name,
            "Platform": platform,
            "Year Released": year,
            "Genre": genre,
            "Publisher": publisher,
            "NA Sales": na_sales,
            "EU Sales": eu_sales,
            "JP Sales": jp_sales,
            "Other Sales": other_sales,
            "Global Sales": global_sales,
            "Critic Score": critic_score,
            "Critic Count": critic_count,
            "User Score": user_score,
            "User Count": user_count,
            "Developer": developer,
            "Rating": rating
        })
    
    return pd.DataFrame(rows)

# Smart column detection
def detect_columns(df):
    """Detect column mappings"""
    column_mapping = {}
    
    name_cols = ['name', 'title', 'game', 'game_title', 'game_name']
    platform_cols = ['platform', 'console', 'system']
    year_cols = ['year released', 'year', 'release_year', 'yr']
    genre_cols = ['genre', 'category', 'type']
    publisher_cols = ['publisher', 'company']
    
    df_cols_lower = {col.lower(): col for col in df.columns}
    
    for col in name_cols:
        if col in df_cols_lower:
            column_mapping['Name'] = df_cols_lower[col]
            break
    
    for col in platform_cols:
        if col in df_cols_lower:
            column_mapping['Platform'] = df_cols_lower[col]
            break
    
    for col in year_cols:
        if col in df_cols_lower:
            column_mapping['Year Released'] = df_cols_lower[col]
            break
    
    for col in genre_cols:
        if col in df_cols_lower:
            column_mapping['Genre'] = df_cols_lower[col]
            break
    
    for col in publisher_cols:
        if col in df_cols_lower:
            column_mapping['Publisher'] = df_cols_lower[col]
            break
    
    # Sales columns
    sales_mappings = {
        'NA Sales': ['na sales', 'na_sales', 'north america sales', 'north_america_sales'],
        'EU Sales': ['eu sales', 'eu_sales', 'europe sales', 'europe_sales'],
        'JP Sales': ['jp sales', 'jp_sales', 'japan sales', 'japan_sales'],
        'Other Sales': ['other sales', 'other_sales', 'rest sales'],
        'Global Sales': ['global sales', 'global_sales', 'total sales', 'total_sales', 'worldwide sales']
    }
    
    for standard_name, variations in sales_mappings.items():
        for var in variations:
            if var in df_cols_lower:
                column_mapping[standard_name] = df_cols_lower[var]
                break
    
    # Optional columns
    optional_mappings = {
        'Developer': ['developer', 'dev', 'studio'],
        'Rating': ['rating', 'esrb', 'age_rating'],
        'Critic Score': ['critic score', 'critic_score', 'metascore'],
        'User Score': ['user score', 'user_score'],
        'Critic Count': ['critic count', 'critic_count'],
        'User Count': ['user count', 'user_count']
    }
    
    for standard_name, variations in optional_mappings.items():
        for var in variations:
            if var in df_cols_lower:
                column_mapping[standard_name] = df_cols_lower[var]
                break
    
    return column_mapping

# Load data
@st.cache_data
def load_data(uploaded_file=None):
    """Load data from file or generate sample"""
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            elif uploaded_file.name.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(uploaded_file)
            else:
                return None, "Unsupported file format"
            return df, None
        except Exception as e:
            return None, f"Error loading file: {str(e)}"
    else:
        return generate_sample_data(), None

# Main Application
def main():
    # Check Streamlit context
    if not check_streamlit_context():
        st.error("⚠️ This application must be run using: `streamlit run VideoGames_sales_dashboard.py`")
        st.stop()
    
    # Initialize session state
    if 'initialized' not in st.session_state:
        st.session_state.initialized = True
    
    # Header
    st.markdown('<div class="main-header">🎮 Video Games Sales Analysis Dashboard</div>', unsafe_allow_html=True)
    
    st.markdown("### 📊 Comprehensive Sales Analytics Platform")
    
    # File Upload
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("#### 📁 Upload Your Video Game Sales Data")
    st.markdown("Supported formats: **CSV**, **Excel** (.xlsx, .xls)")
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['csv', 'xlsx', 'xls'],
        help="Upload a file with columns: Name, Platform, Year Released, Genre, Publisher, Regional Sales"
    )
    
    if uploaded_file:
        st.success(f"✅ File uploaded: **{uploaded_file.name}**")
    else:
        st.info("💡 No file uploaded. Using sample dataset for demonstration.")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Load data
    df, error = load_data(uploaded_file)
    
    if error:
        st.error(error)
        return
    
    if df is None or df.empty:
        st.error("No data available.")
        return
    
    # Detect columns
    column_mapping = detect_columns(df)
    
    # Column mapping UI
    with st.expander("🔍 Column Detection & Mapping", expanded=not uploaded_file):
        st.markdown("#### Detected Columns:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Required Columns:**")
            required = ['Name', 'Platform', 'Year Released', 'Genre', 'Publisher', 'Global Sales']
            for key in required:
                if key in column_mapping:
                    st.success(f"✅ {key}: `{column_mapping[key]}`")
                else:
                    st.error(f"❌ {key}: Not found")
        
        with col2:
            st.markdown("**Regional Sales:**")
            regional = ['NA Sales', 'EU Sales', 'JP Sales', 'Other Sales']
            for key in regional:
                if key in column_mapping:
                    st.info(f"✓ {key}: `{column_mapping[key]}`")
                else:
                    st.warning(f"- {key}: Not found")
        
        # Manual mapping
        st.markdown("---")
        st.markdown("#### Manual Column Mapping (if needed)")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            name_col = st.selectbox("Game Name", ['Auto'] + list(df.columns), key='name_col')
            platform_col = st.selectbox("Platform", ['Auto'] + list(df.columns), key='platform_col')
        
        with col2:
            year_col = st.selectbox("Year Released", ['Auto'] + list(df.columns), key='year_col')
            genre_col = st.selectbox("Genre", ['Auto'] + list(df.columns), key='genre_col')
        
        with col3:
            publisher_col = st.selectbox("Publisher", ['Auto'] + list(df.columns), key='pub_col')
            global_col = st.selectbox("Global Sales", ['Auto'] + list(df.columns), key='global_col')
        
        if name_col != 'Auto': column_mapping['Name'] = name_col
        if platform_col != 'Auto': column_mapping['Platform'] = platform_col
        if year_col != 'Auto': column_mapping['Year Released'] = year_col
        if genre_col != 'Auto': column_mapping['Genre'] = genre_col
        if publisher_col != 'Auto': column_mapping['Publisher'] = publisher_col
        if global_col != 'Auto': column_mapping['Global Sales'] = global_col
    
    # Validate required columns
    required = ['Name', 'Global Sales']
    missing = [col for col in required if col not in column_mapping]
    
    if missing:
        st.error(f"❌ Missing critical columns: {', '.join(missing)}")
        st.info("💡 At minimum, you need: Game Name and Global Sales columns")
        return
    
    # Rename columns
    rename_dict = {v: k for k, v in column_mapping.items()}
    df = df.rename(columns=rename_dict)
    
    # Data type conversion
    try:
        if 'Year Released' in df.columns:
            df['Year Released'] = pd.to_numeric(df['Year Released'], errors='coerce')
        
        sales_cols = ['NA Sales', 'EU Sales', 'JP Sales', 'Other Sales', 'Global Sales']
        for col in sales_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        if 'Critic Score' in df.columns:
            df['Critic Score'] = pd.to_numeric(df['Critic Score'], errors='coerce')
        if 'User Score' in df.columns:
            df['User Score'] = pd.to_numeric(df['User Score'], errors='coerce')
    except Exception as e:
        st.error(f"Error converting data types: {e}")
        return
    
    # Remove rows with missing critical data
    df = df.dropna(subset=['Name', 'Global Sales'])
    
    if df.empty:
        st.error("No valid data after processing.")
        return
    
    st.success(f"✅ Data loaded successfully! {len(df):,} games found")
    
    # Sidebar Filters
    st.sidebar.header("🎯 Filters")
    
    # Year filter
    if 'Year Released' in df.columns:
        years = sorted([y for y in df['Year Released'].unique() if not pd.isna(y)])
        if years:
            year_range = st.sidebar.slider(
                "Year Released Range",
                int(min(years)),
                int(max(years)),
                (int(min(years)), int(max(years)))
            )
        else:
            year_range = None
    else:
        year_range = None
    
    # Genre filter
    if 'Genre' in df.columns:
        genres = ['All'] + sorted([g for g in df['Genre'].unique() if pd.notna(g)])
        selected_genre = st.sidebar.selectbox("Genre", genres)
    else:
        selected_genre = 'All'
    
    # Platform filter
    if 'Platform' in df.columns:
        platforms = ['All'] + sorted([p for p in df['Platform'].unique() if pd.notna(p)])
        selected_platform = st.sidebar.selectbox("Platform", platforms)
    else:
        selected_platform = 'All'
    
    # Publisher filter
    if 'Publisher' in df.columns:
        publishers = ['All'] + sorted([p for p in df['Publisher'].unique() if pd.notna(p)])
        selected_publisher = st.sidebar.selectbox("Publisher", publishers)
    else:
        selected_publisher = 'All'
    
    # Rating filter
    if 'Rating' in df.columns:
        ratings = ['All'] + sorted([r for r in df['Rating'].unique() if pd.notna(r)])
        selected_rating = st.sidebar.selectbox("Rating", ratings)
    else:
        selected_rating = 'All'
    
    # Sales threshold
    min_sales = st.sidebar.number_input(
        "Min Global Sales (millions)",
        min_value=0.0,
        max_value=float(df['Global Sales'].max()) if 'Global Sales' in df.columns else 100.0,
        value=0.0,
        step=0.1
    )
    
    # Apply filters
    filtered_df = df.copy()
    
    if year_range and 'Year Released' in df.columns:
        filtered_df = filtered_df[
            (filtered_df['Year Released'] >= year_range[0]) &
            (filtered_df['Year Released'] <= year_range[1])
        ]
    
    if selected_genre != 'All' and 'Genre' in df.columns:
        filtered_df = filtered_df[filtered_df['Genre'] == selected_genre]
    
    if selected_platform != 'All' and 'Platform' in df.columns:
        filtered_df = filtered_df[filtered_df['Platform'] == selected_platform]
    
    if selected_publisher != 'All' and 'Publisher' in df.columns:
        filtered_df = filtered_df[filtered_df['Publisher'] == selected_publisher]
    
    if selected_rating != 'All' and 'Rating' in df.columns:
        filtered_df = filtered_df[filtered_df['Rating'] == selected_rating]
    
    filtered_df = filtered_df[filtered_df['Global Sales'] >= min_sales]
    
    if filtered_df.empty:
        st.warning("⚠️ No data matches filters. Adjust selections.")
        return
    
    st.markdown("---")
    
    # Key Metrics
    st.markdown("### 📊 Key Performance Indicators")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    total_games = len(filtered_df)
    total_sales = filtered_df['Global Sales'].sum()
    avg_sales = filtered_df['Global Sales'].mean()
    top_game = filtered_df.nlargest(1, 'Global Sales')['Name'].values[0]
    top_sales = filtered_df['Global Sales'].max()
    
    with col1:
        st.metric("Total Games", f"{total_games:,}")
    with col2:
        st.metric("Total Sales", f"{total_sales:.2f}M")
    with col3:
        st.metric("Avg Sales/Game", f"{avg_sales:.2f}M")
    with col4:
        st.metric("Top Game", top_game[:15] + "..." if len(top_game) > 15 else top_game)
    with col5:
        st.metric("Top Sales", f"{top_sales:.2f}M")
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🏆 Top Games",
        "🌍 Regional Analysis",
        "🎮 Platform & Genre",
        "📅 Year Trends",
        "⭐ Scores Analysis",
        "📋 Data"
    ])
    
    # Tab 1: Top Games
    with tab1:
        st.subheader("Top Selling Games")
        
        top_n = st.slider("Show top N games", 10, 50, 20, key='top_n')
        
        top_games = filtered_df.nlargest(top_n, 'Global Sales')[['Name', 'Global Sales', 'Platform', 'Genre', 'Publisher']]
        
        fig1 = px.bar(
            top_games,
            x='Global Sales',
            y='Name',
            orientation='h',
            title=f'Top {top_n} Games by Global Sales',
            labels={'Global Sales': 'Global Sales (millions)', 'Name': 'Game'},
            color='Global Sales',
            color_continuous_scale='Viridis',
            text='Global Sales'
        )
        fig1.update_traces(texttemplate='%{text:.2f}M', textposition='outside')
        fig1.update_layout(height=max(400, top_n * 20), showlegend=False)
        st.plotly_chart(fig1, use_container_width=True)
        
        # Top games table
        st.markdown("#### Detailed Rankings")
        top_games_display = top_games.copy()
        top_games_display.index = range(1, len(top_games_display) + 1)
        st.dataframe(top_games_display, use_container_width=True)
    
    # Tab 2: Regional Analysis
    with tab2:
        st.subheader("Regional Sales Distribution")
        
        regional_cols = ['NA Sales', 'EU Sales', 'JP Sales', 'Other Sales']
        available_regional = [col for col in regional_cols if col in filtered_df.columns]
        
        if available_regional:
            # Regional totals
            regional_totals = {col.replace(' Sales', ''): filtered_df[col].sum() for col in available_regional}
            
            fig2 = px.pie(
                values=list(regional_totals.values()),
                names=list(regional_totals.keys()),
                title='Global Sales Distribution by Region',
                hole=0.4
            )
            fig2.update_traces(textposition='inside', textinfo='percent+label+value')
            st.plotly_chart(fig2, use_container_width=True)
            
            # Regional bar chart
            st.markdown("#### Regional Sales Comparison")
            
            regional_df = pd.DataFrame({
                'Region': list(regional_totals.keys()),
                'Sales': list(regional_totals.values())
            })
            
            fig3 = px.bar(
                regional_df,
                x='Region',
                y='Sales',
                title='Total Sales by Region',
                color='Sales',
                color_continuous_scale='Blues',
                text='Sales'
            )
            fig3.update_traces(texttemplate='%{text:.2f}M', textposition='outside')
            st.plotly_chart(fig3, use_container_width=True)
            
            # Top games by region
            st.markdown("#### Top Games by Region")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if 'NA Sales' in filtered_df.columns:
                    top_na = filtered_df.nlargest(10, 'NA Sales')[['Name', 'NA Sales']]
                    st.markdown("**North America**")
                    st.dataframe(top_na, use_container_width=True)
            
            with col2:
                if 'EU Sales' in filtered_df.columns:
                    top_eu = filtered_df.nlargest(10, 'EU Sales')[['Name', 'EU Sales']]
                    st.markdown("**Europe**")
                    st.dataframe(top_eu, use_container_width=True)
        else:
            st.info("Regional sales data not available in dataset")
    
    # Tab 3: Platform & Genre
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Sales by Platform")
            if 'Platform' in filtered_df.columns:
                platform_sales = filtered_df.groupby('Platform')['Global Sales'].sum().reset_index()
                platform_sales = platform_sales.sort_values('Global Sales', ascending=False).head(15)
                
                fig4 = px.bar(
                    platform_sales,
                    x='Platform',
                    y='Global Sales',
                    title='Top 15 Platforms by Sales',
                    color='Global Sales',
                    color_continuous_scale='Plasma'
                )
                fig4.update_layout(xaxis_tickangle=-45)
                st.plotly_chart(fig4, use_container_width=True)
                
                # Platform pie
                fig5 = px.pie(
                    platform_sales.head(10),
                    values='Global Sales',
                    names='Platform',
                    title='Platform Market Share (Top 10)'
                )
                st.plotly_chart(fig5, use_container_width=True)
            else:
                st.info("Platform data not available")
        
        with col2:
            st.subheader("Sales by Genre")
            if 'Genre' in filtered_df.columns:
                genre_sales = filtered_df.groupby('Genre')['Global Sales'].sum().reset_index()
                genre_sales = genre_sales.sort_values('Global Sales', ascending=False)
                
                fig6 = px.bar(
                    genre_sales,
                    x='Genre',
                    y='Global Sales',
                    title='Sales by Genre',
                    color='Global Sales',
                    color_continuous_scale='Viridis'
                )
                fig6.update_layout(xaxis_tickangle=-45)
                st.plotly_chart(fig6, use_container_width=True)
                
                # Genre pie
                fig7 = px.pie(
                    genre_sales.head(10),
                    values='Global Sales',
                    names='Genre',
                    title='Genre Market Share (Top 10)'
                )
                st.plotly_chart(fig7, use_container_width=True)
            else:
                st.info("Genre data not available")
    
    # Tab 4: Year Trends
    with tab4:
        st.subheader("Sales Trends Over Years")
        
        if 'Year Released' in filtered_df.columns:
            yearly_sales = filtered_df.groupby('Year Released')['Global Sales'].agg(['sum', 'count', 'mean']).reset_index()
            yearly_sales.columns = ['Year', 'Total Sales', 'Games Released', 'Avg Sales']
            
            # Line chart
            fig8 = px.line(
                yearly_sales,
                x='Year',
                y='Total Sales',
                title='Total Sales by Release Year',
                markers=True,
                labels={'Total Sales': 'Total Sales (millions)'}
            )
            st.plotly_chart(fig8, use_container_width=True)
            
            # Games released per year
            fig9 = px.bar(
                yearly_sales,
                x='Year',
                y='Games Released',
                title='Number of Games Released by Year',
                color='Games Released',
                color_continuous_scale='Blues'
            )
            st.plotly_chart(fig9, use_container_width=True)
            
            # Average sales trend
            fig10 = px.line(
                yearly_sales,
                x='Year',
                y='Avg Sales',
                title='Average Sales per Game by Year',
                markers=True,
                labels={'Avg Sales': 'Avg Sales (millions)'}
            )
            st.plotly_chart(fig10, use_container_width=True)
        else:
            st.info("Year Released data not available")
    
    # Tab 5: Scores Analysis
    with tab5:
        st.subheader("Critic & User Scores Analysis")
        
        has_critic = 'Critic Score' in filtered_df.columns
        has_user = 'User Score' in filtered_df.columns
        
        if has_critic or has_user:
            col1, col2 = st.columns(2)
            
            with col1:
                if has_critic:
                    # Critic score distribution
                    fig11 = px.histogram(
                        filtered_df.dropna(subset=['Critic Score']),
                        x='Critic Score',
                        title='Critic Score Distribution',
                        nbins=20,
                        labels={'Critic Score': 'Critic Score'}
                    )
                    st.plotly_chart(fig11, use_container_width=True)
                    
                    st.metric("Avg Critic Score", f"{filtered_df['Critic Score'].mean():.1f}")
            
            with col2:
                if has_user:
                    # User score distribution
                    fig12 = px.histogram(
                        filtered_df.dropna(subset=['User Score']),
                        x='User Score',
                        title='User Score Distribution',
                        nbins=20,
                        labels={'User Score': 'User Score'}
                    )
                    st.plotly_chart(fig12, use_container_width=True)
                    
                    st.metric("Avg User Score", f"{filtered_df['User Score'].mean():.1f}")
            
            # Critic vs User scores
            if has_critic and has_user:
                st.markdown("#### Critic Score vs User Score")
                
                score_data = filtered_df.dropna(subset=['Critic Score', 'User Score']).copy()
                score_data['User Score Normalized'] = score_data['User Score'] * 10  # Normalize to 0-100
                
                fig13 = px.scatter(
                    score_data,
                    x='Critic Score',
                    y='User Score Normalized',
                    hover_data=['Name'],
                    title='Critic Score vs User Score',
                    labels={'User Score Normalized': 'User Score (0-100)', 'Critic Score': 'Critic Score'},
                    color='Global Sales',
                    size='Global Sales',
                    color_continuous_scale='Viridis'
                )
                fig13.add_shape(type="line", x0=0, y0=0, x1=100, y1=100, line=dict(dash="dash", color="red"))
                st.plotly_chart(fig13, use_container_width=True)
                
                # Top rated games
                st.markdown("#### Top Rated Games")
                top_rated = score_data.nlargest(15, 'Critic Score')[['Name', 'Critic Score', 'User Score', 'Global Sales']]
                st.dataframe(top_rated, use_container_width=True)
        else:
            st.info("Score data not available in dataset")
    
    # Tab 6: Data Explorer
    with tab6:
        st.subheader("Data Explorer")
        
        # Summary statistics
        st.markdown("#### Summary Statistics")
        
        summary_cols = ['Global Sales']
        if 'NA Sales' in filtered_df.columns:
            summary_cols.append('NA Sales')
        if 'EU Sales' in filtered_df.columns:
            summary_cols.append('EU Sales')
        if 'JP Sales' in filtered_df.columns:
            summary_cols.append('JP Sales')
        
        st.dataframe(filtered_df[summary_cols].describe(), use_container_width=True)
        
        st.markdown("---")
        
        # Full data table
        st.markdown("#### Complete Dataset")
        
        search = st.text_input("🔍 Search games", "")
        display_df = filtered_df.sort_values('Global Sales', ascending=False).reset_index(drop=True)
        
        if search:
            mask = display_df.astype(str).apply(lambda x: x.str.contains(search, case=False, na=False)).any(axis=1)
            display_df = display_df[mask]
        
        st.dataframe(display_df, use_container_width=True, height=400)
        
        # Export
        st.markdown("#### 📥 Export Data")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            csv = display_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "Download Filtered CSV",
                csv,
                f'videogames_filtered_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv',
                'text/csv'
            )
        
        with col2:
            # Summary by publisher
            if 'Publisher' in filtered_df.columns:
                pub_summary = filtered_df.groupby('Publisher')['Global Sales'].agg(['sum', 'count', 'mean']).round(2)
                pub_summary.columns = ['Total Sales', 'Games', 'Avg Sales']
                pub_summary = pub_summary.sort_values('Total Sales', ascending=False)
                
                pub_csv = pub_summary.to_csv()
                st.download_button(
                    "Download Publisher Summary",
                    pub_csv,
                    f'publisher_summary_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv',
                    'text/csv'
                )
        
        with col3:
            st.info(f"Showing: {len(display_df):,} games")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p><strong>Video Games Sales Analysis Dashboard</strong></p>
        <p>📊 Regional Insights | 🎮 Platform Analysis | ⭐ Ratings Correlation</p>
        <p style='font-size: 0.9em;'>Coursework Project 2025</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Dataset Info")
    st.sidebar.metric("Total Games", f"{len(df):,}")
    st.sidebar.metric("Filtered Games", f"{len(filtered_df):,}")
    if 'Year Released' in df.columns:
        years = df['Year Released'].dropna()
        if len(years) > 0:
            st.sidebar.metric("Year Range", f"{int(years.min())}-{int(years.max())}")
    
    # Help
    with st.sidebar.expander("ℹ️ Help & Info"):
        st.markdown("""
        **Dataset Structure:**
        - Name: Game title
        - Platform: Gaming platform
        - Year Released: Release year
        - Genre: Game category
        - Publisher: Publishing company
        - Regional Sales: NA, EU, JP, Other
        - Global Sales: Total worldwide
        - Scores: Critic & User ratings
        
        **Tips:**
        - Use filters to narrow analysis
        - Adjust min sales threshold
        - Export filtered data anytime
        - Hover over charts for details
        """)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.info("💡 Please try refreshing the page or restarting the application.")
        st.exception(e)