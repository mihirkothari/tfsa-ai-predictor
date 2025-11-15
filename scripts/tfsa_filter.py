def tfsa_eligible(df):
    df = df[~df['ticker'].str.contains('^OTC', regex=True)]
    df = df[(df['is_canadian']==1) | (df['is_us']==1)]
    return df
