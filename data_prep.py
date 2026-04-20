import pandas as pd

def load_data():
    df = pd.read_csv('owid-covid-data.csv', encoding='utf-8-sig')

    # Pilih kolom yang relevan
    cols = [
        'iso_code', 'continent', 'location', 'date',
        'total_cases', 'new_cases', 'total_deaths',
        'new_deaths', 'total_vaccinations',
        'people_vaccinated_per_hundred', 'population'
    ]
    df = df[cols].copy()

    # Hapus baris agregat (bukan negara spesifik)
    df = df[df['continent'].notna()]

    # Konversi tipe data
    df['date'] = pd.to_datetime(df['date'])

    # Isi nilai kosong dengan 0
    numeric_cols = [
        'total_cases', 'new_cases', 'total_deaths',
        'new_deaths', 'total_vaccinations',
        'people_vaccinated_per_hundred'
    ]
    df[numeric_cols] = df[numeric_cols].fillna(0)

    return df  # ← return ada di paling bawah, bukan di tengah


def get_summary(df):
    latest = df.groupby('location').last().reset_index()
    return {
        'total_countries': latest['location'].nunique(),
        'total_cases': latest['total_cases'].sum(),
        'total_deaths': latest['total_deaths'].sum(),
        'total_vaccinations': latest['total_vaccinations'].sum()
    }


def get_top_countries(df, metric='total_cases', n=10):
    latest = df.groupby('location').last().reset_index()
    return latest.nlargest(n, metric)[['location', metric]]


def get_daily_global(df):
    return df.groupby('date')['new_cases'].sum().reset_index()


def get_continent_summary(df):
    latest = df.groupby(['continent', 'location']).last().reset_index()
    return latest.groupby('continent')['total_cases'].sum().reset_index()