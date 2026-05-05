import polars as pl

def filter_date_range(df: pl.DataFrame , date_range: list):
    if len(date_range) != 2:
        return df   
    start, end = date_range
    return df.filter(
        (pl.col("Date") >= pl.lit(start)) & (pl.col("Date") <= pl.lit(end))
    )